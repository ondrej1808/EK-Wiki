# Skripta 12: Strojové učení na embedded (TinyML)

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 214](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219) až 226; [Prezentace 12](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **TinyML** = nasazení hotových sítí na MCU. Výhody: latence, spotřeba, soukromí, provoz bez sítě. Cena: malý model.
> - **Neuron:** $y = f(\sum w_i x_i + b)$. ReLU je levná (1–2 takty), sigmoid a softmax jen na výstupu.
> - **Konvoluce** sdílí váhy, má řádově méně parametrů než plně propojená vrstva.
> - **Postup:** trénink na PC (float32) → pruning, kvantizace, převod do TFLite → TFLite Micro + CMSIS-NN na MCU.
> - **Kvantizace:** $r = S(q - Z)$. int8 je 4× menší, 2–5× rychlejší, ztráta 1–3 % přesnosti. Váhy symetricky po kanálech, aktivace asymetricky podle kalibrace.
> - **PTQ** po tréninku (rychlé), **QAT** při tréninku (přesnější).
> - **Paměť:** váhy do Flash (50–500 kB), aktivace do RAM (tensor arena, 20–200 kB, podle špičky, ne součtu).
> - **Studie:** klíčová slova (mikrofon → log-mel → CNN), údržba (FFT → autoencoder, chyba nad průměr + 3σ), osoba (96×96, MobileNetV2, ~250 kB, 15 M MAC).
> - Nejdřív zkus příznaky a práh, neuronovou síť až když nestačí.

---

## 12.1 Proč ML na embedded

*Zdroj:* [Skripta, str. 214](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219)


### 1. Co je a co není TinyML

**TinyML** je provoz **inference** natrénovaných modelů strojového učení **přímo na mikrokontrolérech** s omezenými zdroji: stovky kB Flash, desítky až stovky kB RAM, spotřeba v mW, běh z baterie. Typickými úlohami jsou detekce klíčových slov, gest, anomálií a osob.

**Není to:**
- **trénink** na MCU (ten probíhá na PC nebo v cloudu),
- spouštění velkých modelů (LLM, velké CNN), na které je potřeba GPU nebo cloud,
- edge AI na výkonných SoC s Linuxem (Jetson). To je „edge ML“, ne „tiny“.

### 2. Edge inference vs. cloud

**Výhody:**
- **nízká latence** (ms, bez sítě),
- **úspora energie a přenosu** (posílá se jen výsledek, ne syrová data a rádio je drahé),
- **soukromí** (data neopouštějí zařízení),
- **funkčnost bez připojení** (spolehlivost),
- **nižší provozní náklady** (bez cloudu a datového tarifu).

**Cena:**
- **omezená velikost a přesnost modelu** (paměť, výkon, kvantizace),
- složitější vývoj a optimalizace (kvantizace, nasazení),
- aktualizace modelu znamená aktualizaci firmwaru,
- inference zatěžuje MCU a spotřebovává energii lokálně.

### 3. Tři pilíře TinyML

1. **Hardware:** úsporné MCU s DSP/SIMD instrukcemi a případně **NPU** (Cortex-M55 + Ethos-U55, STM32N6). Bez dostatečného výkonu na watt nelze inference provozovat z baterie.
2. **Software a nástroje:** runtime (**TFLite Micro**), optimalizované knihovny jader (**CMSIS-NN**), konverzní nástroje (STM32Cube.AI, Edge Impulse). Bez nich by model nešlo efektivně spustit bez OS a malloc.
3. **Algoritmy a modely:** **malé a efektivní architektury** (MobileNet, DS-CNN), **kvantizace** (int8), pruning. Bez zmenšení by se model do paměti MCU nevešel.

Všechny tři musí fungovat současně (co-design): výkonný HW bez optimalizovaného modelu ani malý model bez rychlých jader nestačí.

### 4. Společný vstup a jeho přenos

Společným vstupem je **proud dat ze senzoru**: časová řada vzorků (zvuk z mikrofonu, zrychlení z akcelerometru, vibrace) nebo snímek z kamery.

Do paměti se přenáší **přes DMA** (z ADC, I2S/SAI, PDM, SPI nebo DCMI) do **(dvojitého) kruhového bufferu** s přerušeními HT/TC, **bez zátěže jádra**. Jádro jen zpracuje hotový blok (předzpracování, příznaky, inference) nebo mezitím spí.

### 5. Ruční klasifikátor vs. naučený model

- **Ruční klasifikátor:** inženýr navrhne **příznaky** (RMS, špičky spektra z FFT) a **prahy** podle znalosti fyziky. Je **jednoduchý, průhledný, levný a vysvětlitelný**, nepotřebuje data. **Selhává**, když je vzor **složitý a mnohorozměrný** (řeč, gesta, obraz), když se příznaky překrývají, prostředí se mění (šum, různé podmínky, různí lidé) nebo jevy nelze snadno popsat prahem.
- **Naučený model:** **naučí se příznaky a hranice z dat**. Zvládne složité nelineární vzory. **Selhává**, když **chybí dostatek reprezentativních dat** (vzácné poruchy), na vstupech mimo trénovací rozložení, kde je potřeba garantovaná a vysvětlitelná odezva, a když je model na MCU příliš velký nebo pomalý.

## 12.2 Inference versus trénink

*Zdroj:* [Skripta, str. 215](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220)


### 1. MAC jako dominantní operace

Každý neuron počítá **vážený součet vstupů** $\sum w_i x_i + b$, tedy řadu operací **MAC**. Plně propojené vrstvy jsou násobení matice vektorem a konvoluce jsou opakované MAC přes okna. **Přes 90 % výpočtu** sítě tvoří MAC, ostatní (aktivace, pooling) jsou zanedbatelné.

**Důsledky:**
- urychlit MAC znamená urychlit celou síť,
- **fixed-point a SIMD** (int8 nebo int16, `SMLAD`: 2–4 MAC za takt na Cortex-M4, Helium MVE na M55 až 8–16 MAC za takt), takže celočíselné kvantizované sítě (CMSIS-NN) jsou rychlé i bez FPU,
- existence **NPU**: specializované pole stovek MAC jednotek optimalizované jen na tuto operaci a tok dat je řádově efektivnější.

### 2. ReLU; drahé aktivace

**ReLU** $= \max(0, x)$ je **extrémně levná** (jedno porovnání nebo saturace, v int8 triviální). Nemá exponenciály ani dělení. Dobře se trénuje (neztrácí gradient pro kladné hodnoty), dává řídké aktivace a lze ji **sloučit (fuse)** s předchozí vrstvou (ořezání rozsahu při requantizaci).

**Drahé aktivace** (sigmoid, tanh, softmax, které obsahují exp a dělení) se dávají jen **tam, kde jsou nutné**: typicky **softmax na výstupu** (pravděpodobnosti tříd, jednou na inferenci, malý počet hodnot), případně v rekurentních vrstvách. Na MCU se aproximují tabulkou nebo po částech lineárně.

### 3. Čtyři typy vrstev

- **Plně propojená (dense, FC):** každý výstup závisí na všech vstupech. **Drahá na parametry** ($N_{in} \times N_{out}$ vah), takže velká Flash. Výpočet je stejný jako počet parametrů.
- **Konvoluční (Conv2D):** filtr klouže po vstupu se sdílenými vahami. **Málo parametrů, ale drahý výpočet** (filtr se aplikuje v každé pozici, $H \cdot W \cdot K^2 \cdot C_{in} \cdot C_{out}$ MAC).
- **Depthwise (separabilní) konvoluce:** každý kanál vlastním filtrem a pak 1×1 (pointwise). **Výrazně méně parametrů i výpočtu** než plná konvoluce.
- **Pooling (max/avg):** zmenšení rozměru. **Bez parametrů** a s **malým výpočtem**.
- (Případně **aktivace a normalizace**, levné a často fúzované do předchozí vrstvy.)

### 4. Sdílené váhy v konvoluci

V konvoluční vrstvě se **stejný malý filtr** (např. 3×3×C vah) aplikuje **na všechny pozice** vstupu. Váhy jsou **sdílené přes prostor**. Plně propojená vrstva by pro každou výstupní pozici potřebovala vlastní sadu vah pro všechny vstupy.

**Úspora:** počet parametrů nezávisí na velikosti vstupu, jen na velikosti filtru a počtu kanálů. Vstup 32×32×3 s 16 filtry 3×3 má ~450 vah, kdežto plně propojené mapování na 32×32×16 výstup by mělo ~50 milionů. Zároveň to vnáší **translační invarianci** (stejný vzor se pozná kdekoli).

### 5. Trénink vs. inference

| | Trénink | Inference |
|---|---|---|
| Místo | PC, GPU, cloud | MCU (edge) |
| Váhy | **mění se** (optimalizace) | **pevné** (jen čtení, ve Flash) |
| Směr | dopředný **i zpětný** průchod (backpropagation, gradienty) | jen **dopředný** průchod |
| Dávka | velké dávky (batch) | jeden vzorek |
| Přesnost | float32 (gradienty potřebují rozsah) | int8 (kvantizace) |
| Paměť | uchovávat všechny aktivace pro zpětný průchod + gradienty + stav optimalizátoru (GB) | jen aktuální aktivace (tensor arena, kB) |

Na MCU běží **jen dopředný průchod**, protože trénink potřebuje řádově víc **paměti** (aktivace všech vrstev, gradienty), **výpočtu** (zpětný průchod, mnoho epoch přes velký dataset), přesnost float a **trénovací data**. Nic z toho MCU nemá.

## 12.3 Workflow TinyML

*Zdroj:* [Skripta, str. 216](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221)


### 1. Tři fáze workflow

1. **Data a trénink (PC nebo cloud):** sběr a anotace dat, předzpracování a příznaky, návrh a **trénink** modelu (TensorFlow, Keras, PyTorch), validace.
2. **Optimalizace a konverze (PC):** **kvantizace** (int8), pruning, převod do formátu pro embedded (`.tflite`, C pole), případně generování kódu (STM32Cube.AI) a ověření přesnosti po kvantizaci.
3. **Nasazení a inference (MCU):** integrace modelu do **firmwaru** s runtime (TFLM, CMSIS-NN), předzpracování na MCU (stejné jako při tréninku), **inference** a rozhodnutí.

**Na MCU běží jen třetí fáze:** inference (a předzpracování).

### 2. Výstup tréninku pro embedded

Jediným výstupem je **soubor modelu** (např. **`.tflite`**, FlatBuffer): **architektura grafu** (operátory, jejich pořadí, tvary tenzorů) + **natrénované (kvantizované) váhy** + kvantizační parametry (scale, zero-point). Do firmwaru se vloží jako konstantní pole bajtů ve Flash (`xxd -i`), nebo se z něj vygeneruje C kód.

### 3. TFLite, TFLite Micro, CMSIS-NN

- **TFLite (converter):** na **PC** převede natrénovaný model na kompaktní `.tflite`, **kvantizuje** ho (PTQ) a optimalizuje graf (fúze).
- **TFLite Micro (TFLM):** **runtime interpret na MCU**: načte `.tflite`, spravuje paměť (tensor arena, bez malloc a OS) a **volá operátory** v pořadí grafu. Je obecný a přenositelný.
- **CMSIS-NN:** **optimalizované implementace operátorů** (konvoluce, FC, pooling, aktivace) pro Cortex-M s SIMD a DSP (příp. Helium). TFLM je používá jako **kernely**, takže kombinace je mnohonásobně rychlejší než referenční C implementace.

### 4. Běh na jádře vs. na NPU

- **Na jádře (CPU):** runtime volá kernel každého operátoru (CMSIS-NN) a jádro samo počítá všechny MAC. Je to pomalejší, jádro je po dobu inference vytížené.
- **Na NPU:** model se **předem zkompiluje** (Vela pro Ethos-U, ST Neural-ART compiler) a podporované operátory se seskupí do **příkazového proudu pro NPU**. Runtime na CPU jen **předá úlohu NPU** (custom operátor nebo ovladač), **NPU počítá samostatně** (vlastní DMA k vahám a aktivacím) a dokončení oznámí **přerušením**. Mezitím CPU může dělat jinou práci nebo spát. **Nepodporované operátory** se vrátí na CPU (fallback), čímž vzniká režie předávání.

### 5. Co automatizují nástroje výrobce (STM32Cube.AI)

- **import** modelů z různých frameworků (TFLite, Keras, ONNX),
- **analýza** paměťových nároků (Flash pro váhy, RAM pro aktivace) a výpočetní složitosti (MACC) a **ověření, zda se model vejde** na vybraný MCU,
- **kvantizace** a optimalizace (fúze vrstev, sdílení bufferů, umístění do pamětí),
- **generování optimalizovaného C kódu** a knihovny se strukturou volání (místo interpretu), integrace do projektu CubeMX,
- **validace** na PC i na cílovém HW (porovnání výstupů s původním modelem, přesnost po kvantizaci),
- **benchmark** a profilování na desce (čas inference po vrstvách), podpora NPU.

## 12.4 Kvantizace

*Zdroj:* [Skripta, str. 217](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222)


### 1. int8 vs. float32; proč síti nevadí a filtru ano

**Výhody int8:** **4× menší** model (Flash) a aktivace (RAM), **4× méně přenosů** dat (energie), **rychlé celočíselné SIMD** (4× int8 MAC) bez FPU, možnost **NPU**.

**Cena:** **ztráta přesnosti** (obvykle malá, ~1 %), nutnost kalibrace a složitější implementace (scale, zero-point, requantizace).

**Proč síti nevadí:** neuronová síť je **robustní vůči šumu**. Natrénovala se na zašuměných datech, výstupem je **rozhodnutí (argmax třídy)**, ne přesná hodnota, a malé chyby vah a aktivací se v mnoha součtech zprůměrují a rozhodnutí nezmění.

**DSP filtru vadí:** filtr má produkovat **přesný průběh signálu**. Kvantizační šum koeficientů posune **póly a nuly** (změní frekvenční charakteristiku), u IIR může způsobit **nestabilitu** nebo limitní cykly a 8 bitů dá jen ~48 dB SNR, což nestačí pro kvalitní audio nebo měření.

### 2. Scale, zero-point; symetrická vs. asymetrická kvantizace

Afinní kvantizace: $r = S\,(q - Z)$
- **scale $S$:** krok (reálná hodnota jednoho LSB), $S = (r_{max} - r_{min})/(q_{max} - q_{min})$,
- **zero-point $Z$:** celé číslo, které reprezentuje reálnou **nulu** (nula musí být reprezentovaná přesně kvůli paddingu a ReLU).

- **Symetrická** ($Z = 0$, rozsah $[-a, a]$): jednodušší a rychlejší výpočet MAC (odpadnou členy se $Z$). Volí se pro **váhy**, které jsou typicky symetricky rozložené kolem 0.
- **Asymetrická** ($Z \ne 0$): lépe využije rozsah pro **nesymetrická data**. Volí se pro **aktivace** (po ReLU jsou jen nezáporné, symetrická kvantizace by promarnila polovinu rozsahu).

### 3. Akumulace do int32; requantizace bez dělení

Součin dvou int8 je až 16bitový a **součet stovek až tisíců** součinů (MAC přes kanály a jádra) by v int8 nebo int16 **přetekl**. Akumuluje se proto do **int32** (dostatečná rezerva) a přičte se i bias (kvantovaný do int32 se scale $S_w S_x$).

**Requantizace:** výsledek je ve scale $S_w S_x$ a je nutné ho převést na výstupní scale $S_y$: $q_y = Z_y + \dfrac{S_w S_x}{S_y}\,acc$. Reálný multiplikátor $M = S_w S_x/S_y$ (typicky v $(0,1)$) se **předem rozloží** na celočíselný **násobitel v pevné čárce** $M_0$ (Q31) a **bitový posun** $n$: $M = M_0 \cdot 2^{-n}$. Requantizace je pak **celočíselné násobení + posun vpravo (se zaokrouhlením)**, **bez dělení a floatu**, nakonec přičtení $Z_y$ a **saturace** na int8 (zároveň realizuje ReLU).

### 4. Per-tensor vs. per-channel; kalibrace aktivací

- **Per-tensor:** jeden scale (a zero-point) pro **celý tenzor** vah vrstvy. Je to jednoduché, ale kanály s velmi různým rozsahem vah ztratí přesnost (malé váhy se zaokrouhlí na 0).
- **Per-channel:** **vlastní scale pro každý výstupní kanál** (filtr). Kvantizace je výrazně přesnější, zvlášť u depthwise konvolucí s velkým rozptylem rozsahů. Režie je malá (pole scale). Standard pro váhy konvolucí v TFLite int8.

**Kalibrace aktivací:** váhy jsou známé předem (jejich rozsah lze přímo změřit), ale **rozsah aktivací závisí na vstupních datech**. Je nutné nechat projít **reprezentativní vzorek dat** (representative dataset) a změřit min a max (nebo percentily) aktivací každé vrstvy. Z nich se určí scale a zero-point. Bez kalibrace by se zvolil špatný rozsah: buď by hodnoty saturovaly, nebo by se promarnilo rozlišení.

### 5. Pruning a layer fusion

- **Pruning (prořezávání):** **odstranění málo významných vah** (malých hodnot, nastavení na 0) nebo celých neuronů, filtrů a kanálů. Strukturovaný pruning skutečně zmenší výpočet. Model je **menší a rychlejší** a obvykle se poté **doladí (fine-tune)** pro obnovení přesnosti.
- **Layer fusion (slučování vrstev):** **sloučení po sobě jdoucích operací do jedné**, např. konvoluce + batch normalizace (BN se vpočítá do vah a biasu) + ReLU (do requantizace). **Odpadnou mezivýsledky** (zápis a čtení tenzorů do paměti) a samostatné průchody, takže inference je rychlejší, potřebuje méně RAM a má menší kvantizační chybu.

### 6. PTQ vs. QAT

- **PTQ (Post-Training Quantization):** kvantizace **až po tréninku** s kalibrací na reprezentativních datech. Je **rychlá a jednoduchá** a nepotřebuje přetrénování. Obvykle stačí (ztráta < 1–2 %).
- **QAT (Quantization-Aware Training):** během tréninku (nebo dotrénování) se **simuluje kvantizace** (fake quantization ve forward průchodu), takže **síť se naučí kompenzovat** kvantizační chybu. Přesnost je vyšší, blízká float, ale potřebuje trénovací pipeline, data a čas.

**Kdy QAT:** když **PTQ způsobí nepřijatelný pokles přesnosti**. Typicky u **malých a kompaktních sítí** (MobileNet, málo parametrů a malá redundance), u depthwise vrstev, při kvantizaci na **méně než 8 bitů** (4 b, binární) a u úloh citlivých na přesnost.

## 12.5 Inference na MCU

*Zdroj:* [Skripta, str. 219](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224)


### 1. Váhy do Flash, aktivace do RAM

**Váhy** jsou při inferenci **konstantní** (jen se čtou) a velké (stovky kB). Flash je **levnější a větší** než RAM a je nevolatilní, takže model přežije reset a nemusí se kopírovat. Čtení z Flash (s cache nebo ART) je dostatečně rychlé.

**Aktivace** (mezivýsledky vrstev, vstupní a výstupní tenzory) se **neustále zapisují a mění** při každé inferenci. Musí být v **zapisovatelné, rychlé RAM**. Flash zapisovat nelze (pomalé, s opotřebením, po blocích).

### 2. Tensor arena; špička vs. součet

**Tensor arena** je **jeden předem alokovaný souvislý blok RAM**, ze kterého runtime (TFLM) přiděluje paměť pro **všechny tenzory aktivací** a mezivýsledky během inference (plus pomocné buffery).

Velikost je **maximum souběžně živých tenzorů**, ne součet všech, protože aktivace mají **omezenou životnost**. Výstup vrstvy $k$ je potřeba jen do doby, než ho spotřebuje vrstva $k+1$. Runtime (memory planner) analyzuje graf a **znovupoužije stejnou paměť** pro tenzory, jejichž životnosti se nepřekrývají. Potřebná velikost je proto dána **nejnáročnějším bodem** grafu (typicky vstup + výstup největší vrstvy současně).

### 3. Statická jednorázová alokace

- **Determinismus:** velikost je známá při překladu nebo inicializaci, takže nedojde k selhání alokace během inference (kritické pro spolehlivost).
- **Žádná fragmentace** haldy při opakovaných inferencích (zařízení běží měsíce).
- **Předvídatelný čas:** `malloc` má proměnlivou dobu, což by narušilo WCET a real-time chování.
- **Ověřitelnost:** spotřebu RAM lze ověřit při sestavení (linker, Cube.AI analýza). MISRA a bezpečnostní normy dynamickou alokaci zakazují.
- TFLM proto `malloc` **vůbec nepoužívá**. Arena je statické pole `uint8_t tensor_arena[N]` (zarovnané) a plánování paměti proběhne jednou při `AllocateTensors()`.

### 4. Operátory a profilování

**Operátory** jsou **základní stavební bloky grafu** modelu: konkrétní operace jedné vrstvy (Conv2D, DepthwiseConv2D, FullyConnected, MaxPool, Add, Reshape, Softmax). Runtime pro každý volá **kernel** (implementaci, např. z CMSIS-NN). Do firmwaru se registrují jen použité operátory (`MicroMutableOpResolver`), což šetří Flash.

**Profilování:** změřit **čas (takty) jednotlivých operátorů a vrstev** (TFLM `MicroProfiler`, čítač DWT `CYCCNT`, Cube.AI benchmark po vrstvách). **Úzké hrdlo** je vrstva s největším podílem času, obvykle velké konvoluce nebo operátor **bez optimalizovaného kernelu** (referenční C implementace, fallback z NPU na CPU). Optimalizuje se tam: jiný operátor nebo architektura, menší kanály, ověření, že se použije CMSIS-NN.

### 5. Determinismus inference; důsledky pro RTOS a real-time

Inference je **pevný a předem známý graf** operací se **statickými tvary tenzorů**. Pro každý vstup proběhne **přesně stejný počet operací** ve stejném pořadí, bez větvení závislého na datech (u běžných dopředných sítí), bez dynamické alokace a se statickou pamětí. Doba běhu je proto **téměř konstantní** (vliv má jen cache nebo soupeření o sběrnici).

**Důsledky:**
- **WCET inference lze změřit** a zahrnout do analýzy plánovatelnosti (RMS, RTA), tedy inferenci lze naplánovat jako **periodickou úlohu RTOS** s pevným rozpočtem a prioritou (typicky nižší než řídicí smyčky),
- je nutné zajistit, aby inference (desítky ms) **nepřekážela** časově kritickým úlohám: preempce vyšší prioritou, rozdělení na kroky, offload na NPU s přerušením,
- rozpočet cyklů a dvojitý buffer (data pro další inferenci se sbírají přes DMA během výpočtu) musí sedět s periodou vstupu (kapitola 11),
- deterministická spotřeba energie na inferenci umožní přesný energetický rozpočet a duty-cycle na baterii.

## 12.6 Případové studie

*Zdroj:* [Skripta, str. 221](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226)


### 1. Společný zpracovatelský řetěz

Všechny tři aplikace sdílejí **senzor → (DMA) buffer → předzpracování a příznaky → model (inference) → rozhodnutí a akce**:
- **Detekce klíčových slov:** mikrofon (PDM/I2S) → **log-mel spektrogram** z FFT oken → malá CNN (DS-CNN) → třída slova a práh pravděpodobnosti, vyhlazení přes několik oken.
- **Prediktivní údržba:** akcelerometr (vibrace, SPI) → **spektrální a statistické příznaky** (FFT, RMS) → **autoencoder** (chyba rekonstrukce) → anomálie ano či ne podle prahu.
- **Detekce osoby:** kamera (**DCMI**) → **zmenšený obraz** (resize, šedotón) → **MobileNet** CNN → osoba ano či ne.

**Liší se** modalita senzoru (1D audio, 1D vibrace, 2D obraz), typ příznaků (spektrální vs. přímo pixely), typ modelu (klasifikátor vs. autoencoder bez učitele), objem dat a paměťová a výpočetní náročnost.

### 2. Log-mel spektrum u klíčových slov; proč ne MFCC

Signál se rozdělí na krátká okna (~30 ms s překryvem), z každého se spočítá **FFT** a výkonové spektrum se sečte do **mel filtrů** (trojúhelníkové filtry rozmístěné podle vnímání výšky tónu člověkem, hustší na nízkých frekvencích). Pak se **zlogaritmuje** (vnímání hlasitosti, komprese dynamiky). Vznikne 2D obraz **čas × mel pásma** (např. 49 × 40).

**MFCC** = log-mel + **DCT** (dekorelace, zachování prvních ~13 koeficientů), což bylo užitečné pro starší klasifikátory (GMM), které potřebovaly dekorelované a kompaktní příznaky. **CNN** si **lokální korelace mezi sousedními pásmy** umí využít sama (konvoluce na 2D obrazu). DCT tuto prostorovou strukturu ničí a ztrácí informaci. Log-mel proto dává CNN **lepší přesnost** a **ušetří výpočet DCT**.

### 3. Autoencoder a práh $\mu + 3\sigma$

**Autoencoder** se trénuje **jen na normálních datech** (bez učitele): síť stlačí vstup do úzkého hrdla (encoder) a pak ho zrekonstruuje (decoder). Naučí se dobře rekonstruovat **jen to, co zná**, tedy normální chování stroje. **Poruchy jsou vzácné** a sbírat jejich příklady je obtížné, drahé (rozbít stroj) a nikdy nepokryje všechny typy.

**Rozhodnutí:** pro každý vstup se spočítá **chyba rekonstrukce** (MSE vstupu a výstupu). Na validačních **normálních** datech se spočítá **průměr $\mu$ a směrodatná odchylka $\sigma$** chyby a práh je $\mu + 3\sigma$ (pro normální rozložení ~99,7 % normálních vzorků leží pod ním). Vstup s chybou nad prahem je **anomálie**: síť ho neumí rekonstruovat, protože se liší od naučené normality. Nepotřebuje to žádné příklady poruch.

### 4. Řetěz detekce osoby; DCMI, DMA, dvojitý buffer

**Kamera** (paralelní výstup pixelů) → **DCMI** (Digital Camera Interface, synchronizace pomocí HSYNC, VSYNC a PIXCLK a převzetí dat) → **DMA** přenese snímek do RAM **bez zátěže jádra** → **předzpracování** (výřez, zmenšení na 96×96, šedotón, normalizace a kvantizace na int8) → **inference** MobileNet → **rozhodnutí** (skóre osoby nad prahem) → akce (LED, zpráva, probuzení dalšího systému).

**Dvojitý buffer:** zatímco DMA zapisuje **nový snímek do jednoho bufferu**, CPU (nebo NPU) zpracovává **předchozí snímek z druhého**. Pak se role vymění (přerušení po dokončení snímku). Zpracování a snímání se překrývají, nehrozí, že se data přepíší během inference (tearing), a dosáhne se plné snímkové frekvence. Za cenu dvojnásobné RAM, která je u obrazu kritická, proto se často snímá rovnou v nízkém rozlišení.

### 5. Inverted residual blok (MobileNetV2)

Skládá se z:
1. **1×1 pointwise konvoluce, expanze:** rozšíří počet kanálů ($t$-krát, typicky 6×), + ReLU6,
2. **3×3 depthwise konvoluce:** prostorová filtrace **každého kanálu zvlášť**, + ReLU6,
3. **1×1 pointwise konvoluce, projekce:** zúží zpět na malý počet kanálů (**lineární**, bez ReLU, tzv. linear bottleneck),
4. **reziduální spojení** (skip) vstupu na výstup, pokud se rozměry shodují.

„Inverted“ znamená úzký → široký → úzký (opak klasického bottlenecku).

**Méně parametrů:** místo plné konvoluce 3×3 přes všechny kanály ($9 C_{in} C_{out}$) se prostorová filtrace dělá **depthwise** ($9C$) a míchání kanálů 1×1 ($C_{in}C_{out}$), což je **8–9× méně** parametrů i MAC. Mezi bloky se předávají jen **úzké tenzory**, takže je i menší paměť aktivací.

**Kompromis a NPU:** depthwise konvoluce má **nízkou aritmetickou intenzitu** (málo MAC na přenesený bajt, žádné znovupoužití napříč kanály). Na CPU šetří výpočet, ale **NPU s velkým MAC polem ji využije špatně**: jednotky nejsou vytížené a úzkým hrdlem je přenos dat. S NPU se proto může vyplatit **plná (běžná) konvoluce** s víc parametry, ale lepším využitím MAC pole a menším počtem vrstev (méně přenosů). Kompromis „méně operací vs. efektivita hardwaru“ se tak posune.

### 6. Klasický DSP vs. TinyML

**Rozhodovací kritérium:** **lze jev spolehlivě popsat jednoduchými příznaky a pravidlem, které inženýr zná?**

- **Klasický DSP (příznaky + práh):** jev je **dobře fyzikálně popsaný** a jednoduchý (překročení úrovně RMS, frekvence špičky, tón dané frekvence, překročení vibrací normy). Je potřeba **vysvětlitelnost, certifikace a garantované chování**, data pro trénink chybí, zdroje jsou minimální.
- **Naučený model (TinyML):** vzor je **složitý, vícerozměrný a těžko popsatelný pravidly** (řeč, gesta, obraz, komplexní vibrační signatury), pravidla selhávají v různých podmínkách a **jsou k dispozici reprezentativní data**. Mírně vyšší nároky na paměť a výkon jsou přijatelné.

Pravidlo: **začni nejjednodušším řešením** (DSP + práh) a k ML sáhni, až když nestačí.
