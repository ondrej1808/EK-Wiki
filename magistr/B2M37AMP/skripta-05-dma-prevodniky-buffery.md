# Skripta 5: Datový tok bez procesoru: DMA, převodníky a buffery

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 100](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=105) až 118; [Prezentace 5, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Přenos dat:** polling (100 % CPU), přerušení na vzorek (režie × frekvence), DMA (jedno přerušení na blok).
> - **Overrun:** příjem nestíhá, vzorek se přepíše. **Underrun:** vysílač nemá data.
> - **Deskriptor DMA:** zdroj, cíl, inkrementy, šířka, počet, směr (P2M, M2P, M2M), režim. Na F4 umí M2M jen DMA2.
> - **Cirkulární režim + HT/TC = ping-pong:** CPU zpracovává polovinu, do které DMA právě nezapisuje. Lhůta na zpracování je $\frac{N/2}{f_s}$. ([Prezentace 5, s. 61](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61))
> - **DAC:** binárně vážený nebo R-2R. Major-carry glitch (0111→1000), DNL < −1 LSB znamená nemonotónnost. Za DAC patří rekonstrukční filtr.
> - **DDS:** $f_{out} = \frac{\Delta\varphi}{2^N} f_s$. ([Prezentace 5, s. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44))
> - **SAR ADC:** půlení intervalu, $n$ kroků pro $n$ bitů. $SNR = 6{,}02n + 1{,}76$ dB, $ENOB = \frac{SNR - 1{,}76}{6{,}02}$. Převzorkování $2^k$× přidá $k/2$ bitu. ([Skripta, str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [Prezentace 5, s. 51](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=51), [Skripta, str. 111](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116))
> - **Nyquist:** $f_s > 2 f_{max}$, antialiasingový filtr musí být analogový před ADC. ([Prezentace 5, s. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52), [Skripta, str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114))
> - **Vlastnictví bufferu:** v každém okamžiku nejvýš jeden zapisuje. Kruhový buffer s jedním producentem a konzumentem jde bez zámku. S cache: po příjmu invalidate, před vysíláním clean.

---

## 5.1 Procesor jako úzké hrdlo přenosu dat

*Zdroj:* [Skripta, str. 100](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=105)


### 1. Per-sample přerušení: 10 ksps vs. 1 Msps

> **⚡ Rychlá odpověď**
>
> Jedno přerušení stojí ~50–100 taktů. Při 84 MHz: **10 ksps** ≈ $10^6$ taktů/s ≈ 1,2 % jádra; **1 Msps** ≈ $10^8$ taktů/s, tedy přes 100 %, a data se ztrácejí. Řešením je DMA s jedním přerušením na blok.

**📝 Vysvětlení**

Jedno přerušení stojí vstup (~12 taktů) + obsluhu (~20–50 taktů) + výstup (~10 taktů), dohromady **~50–100 taktů**. Při 84 MHz:
- **10 ksps:** $10^4 \cdot 100 = 10^6$ taktů/s, tedy asi **1,2 %** jádra. Snadno zvládnutelné.
- **1 Msps:** $10^6 \cdot 100 = 10^8$ taktů/s, tedy **přes 100 %** jádra. Nestíhá, data se ztrácejí (overrun) a na nic jiného nezbude čas.

Režie na vzorek je konstantní, takže zatížení roste lineárně s rychlostí. Řešením je DMA, kde procesor zasáhne jen jednou za celý blok.

*Zdroj vzorců:* [Skripta, str. 101](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106)

### 2. Overrun vs. underrun

> **⚡ Rychlá odpověď**
>
> - **Overrun:** při **příjmu** (ADC, UART RX), nová data přepíšou nevyzvednutá.
> - **Underrun:** při **vysílání** (DAC, I2S, UART TX), periferie nemá včas další data a vznikne mezera nebo glitch.

**📝 Vysvětlení**

- **Overrun (přetečení)** nastává u **příjmu** (periferie → paměť, ADC, UART RX). Nová data přijdou dřív, než byla stará vyzvednuta, a stará se přepíší (ztráta vzorku, příznak OVR).
- **Underrun (podtečení)** nastává u **vysílání** (paměť → periferie, DAC, I2S, UART TX). Periferie potřebuje další data, ale ta nejsou připravena, takže na výstupu je mezera, opakovaný vzorek nebo glitch (např. lupnutí ve zvuku).

### 3. Determinismus DMA

> **⚡ Rychlá odpověď**
>
> Přenos spouští **hardwarový požadavek periferie** a provádí samostatný řadič, takže na zátěži jádra ani zakázaných přerušeních nezávisí. Regulační smyčka potřebuje konstantní $T_s$; jitter vnáší chybu a fázové zpoždění a zhoršuje stabilitu.

**📝 Vysvětlení**

DMA přenos spouští **hardwarový požadavek periferie** (např. ADC EOC nebo update časovače) a provádí ho **samostatný řadič** bez účasti jádra. Okamžik přenosu je dán hardwarovou událostí, ne tím, kdy se jádro dostane k obsluze. Vytížené jádro, zakázaná přerušení nebo delší ISR jinde na něj proto nemají vliv. Jediná variabilita je arbitráž na sběrnici (desítky ns).

Pro **regulační smyčku** je to zásadní. Vzorkování musí být přesně periodické, protože jitter vzorkovacích okamžiků vnáší chybu a fázové zpoždění a zhoršuje stabilitu i kvalitu regulace. Diskrétní regulátor navíc předpokládá konstantní $T_s$.

## 5.2 DMA: autonomní přesun dat

*Zdroj:* [Skripta, str. 102](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107)


### 1. Periferie ↔ paměť vs. paměť ↔ paměť

> **⚡ Rychlá odpověď**
>
> - **Periferie → paměť:** zdroj pevná adresa, cíl se inkrementuje, tempo řídí požadavek periferie.
> - **Paměť → paměť:** inkrementují se **obě adresy**, běží plnou rychlostí bez požadavku; na F4 jen DMA2 a ne cirkulárně.

**📝 Vysvětlení**

- **Periferie → paměť** (např. ADC): zdroj je datový registr periferie s **pevnou adresou** (bez inkrementace), cíl je buffer s **inkrementací**. Přenos řídí požadavek periferie (DREQ), jeden prvek pokaždé, když je připraven.
- **Paměť → periferie** (DAC, UART TX): obráceně, zdroj se inkrementuje a cíl je pevný.
- **Paměť → paměť:** **obě adresy se inkrementují** a přenos běží **bez čekání na požadavek**, plnou rychlostí, jakmile se kanál povolí. U STM32F4 umí tento režim jen DMA2 a nelze ho kombinovat s cirkulárním režimem.

### 2. DMA buffer a zásobník v různých bankách SRAM

> **⚡ Rychlá odpověď**
>
> Ve stejné bance soupeří jádro a DMA o jeden slave port a jeden z nich čeká. V různých bankách (SRAM1, SRAM2) běží přístupy přes bus matrix **paralelně**.

**📝 Vysvětlení**

Jádro neustále přistupuje k zásobníku (lokální proměnné, push/pop, ISR) a DMA neustále zapisuje do bufferu. Když jsou ve **stejné bance SRAM**, soupeří o jeden slave port bus matrixu a arbitráž jednoho z nich zdrží (wait states). Jádro se zpomalí a DMA může mít latenci.

V **různých bankách** (SRAM1 vs. SRAM2) běží přístupy přes bus matrix **paralelně**, bez kolizí.

### 3. Half-transfer přerušení

> **⚡ Rychlá odpověď**
>
> **HT** přijde po naplnění první poloviny bufferu: CPU ji zpracuje, zatímco DMA plní druhou (ping-pong). Samotné TC nestačí, protože DMA hned po něm začne přepisovat začátek bufferu.

**📝 Vysvětlení**

**Half-transfer (HT)** přerušení přijde, když DMA naplní **první polovinu** bufferu. Software ji může zpracovat, zatímco DMA plní druhou polovinu. Po **transfer-complete (TC)** se zpracuje druhá polovina, zatímco DMA (v cirkulárním režimu) znovu plní první.

Samotné TC nestačí. V cirkulárním režimu DMA hned po TC začne přepisovat začátek bufferu, takže software by neměl čas zpracovat data, která se mu právě přepisují pod rukama. HT dává **dvojité bufferování** v jednom bufferu (ping-pong) a na zpracování každé poloviny je čas celé poloviny periody.

### 4. Cirkulární režim

> **⚡ Rychlá odpověď**
>
> Po posledním prvku se čítač **NDTR sám obnoví** a adresa se vrátí na začátek bufferu. DMA běží dál bez zásahu CPU, které jen zpracovává poloviny (HT/TC).

**📝 Vysvětlení**

V cirkulárním režimu se po přenosu posledního prvku **čítač (NDTR) automaticky znovu nastaví** na původní počet a **adresa** paměti se vrátí na **začátek bufferu**. DMA pokračuje bez zastavení a bez nutnosti, aby procesor kanál znovu konfiguroval a spouštěl.

Vznikne nekonečný kruhový buffer. Procesor jen průběžně zpracovává poloviny bufferu (HT/TC), takže datový proud běží neomezeně.

## 5.3 Analogové rozhraní: DAC a generování signálu

*Zdroj:* [Skripta, str. 106](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111)


### 1. PWM + RC filtr vs. DAC pro audio

> **⚡ Rychlá odpověď**
>
> Při 12 bitech je nosná PWM $84\text{ MHz}/4096 \approx 20$ kHz, tedy **přímo v audio pásmu**, a RC filtr 1. řádu ji nepotlačí bez útlumu užitečného signálu. DAC dává přímo úroveň vzorku při $f_s$ až MHz a stačí rekonstrukční filtr.

**📝 Vysvětlení**

U PWM je informace ve střídě a filtr musí odstranit nosnou frekvenci PWM. Pro rozlišení $N$ bitů je $f_{PWM} = f_{TIM}/2^N$. Např. 84 MHz / 4096 (12 b) ≈ 20 kHz, tedy nosná **přímo v audio pásmu**.

Jednoduchý RC filtr (1. řádu) má pozvolný sklon a nedokáže nosnou dostatečně potlačit, aniž by zároveň potlačil horní část audio pásma. Zůstává zvlnění a zkreslení a rozlišení a šířka pásma jdou proti sobě.

**DAC** dává přímo napěťovou úroveň každého vzorku (s rozlišením 12 bitů) při vzorkovací frekvenci až MHz. Stačí rekonstrukční filtr s mezním kmitočtem nad audio pásmem.

*Zdroj vzorců:* [Prezentace 5, s. 37](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37) · [Skripta, str. 106](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111)

### 2. Binárně vážený žebřík vs. R-2R

> **⚡ Rychlá odpověď**
>
> Binárně vážený DAC potřebuje pro 12 bitů odpory v poměru 1 : 2048 s velmi přesným MSB, což se na čipu těžko vyrábí. **R-2R** vystačí se **dvěma hodnotami** se snadnou shodou a pravidelnou strukturou.

**📝 Vysvětlení**

**Binárně vážený** DAC potřebuje rezistory $R, 2R, 4R, \ldots, 2^{N-1}R$. Pro 12 bitů je rozptyl hodnot 1 : 2048 a nejvýznamnější rezistor musí mít relativní přesnost lepší než $2^{-N}$. Velké poměry a velmi přesné odpory se na čipu těžko vyrábějí a mají různé teplotní chování, takže je to nepraktické.

**R-2R** používá jen **dvě hodnoty** ($R$ a $2R$, realizované i jako $R$ + $R$). Shoda hodnot (matching) je na čipu snadná. Žebřík dělí proud nebo napětí binárně v každé sekci a struktura je pravidelná a snadno škálovatelná.

### 3. Major-carry glitch a termometrické kódování

> **⚡ Rychlá odpověď**
>
> - **Glitch:** při `0111…1 → 1000…0` se bity nepřepnou současně a vznikne krátká špička.
> - **Nemonotonicita:** kvůli nepřesné váze MSB dá vyšší kód nižší výstup.
> - **Termometrické kódování** jen přidává stejné prvky, takže je vždy monotónní s minimálním glitchem.

**📝 Vysvětlení**

**Major-carry glitch:** při přechodu kódu, kde se mění všechny bity (např. `0111…1` → `1000…0`, uprostřed rozsahu), se bity nepřepnou přesně současně. Krátce vznikne mezikód, např. `0000` nebo `1111`, a na výstupu je velký krátký špičkový puls (glitch).

**Nemonotonicita:** při nepřesnosti vah (MSB váha neodpovídá přesně součtu nižších + 1 LSB) může být výstup pro kód `1000…0` **nižší** než pro `0111…1`. Vyšší kód pak dá nižší napětí, což je v regulační smyčce nebezpečné (změna znaménka zesílení).

**Termometrické kódování:** $2^N-1$ stejných jednotkových prvků, kód $k$ zapne prvních $k$ prvků. Zvýšení kódu vždy jen **přidá** prvky, takže výstup je **zaručeně monotónní** a glitch je minimální (mění se málo prvků). V praxi se používá segmentovaný DAC: MSB termometricky, LSB přes R-2R.

### 4. Co omezuje vzorkovací frekvenci DAC

> **⚡ Rychlá odpověď**
>
> Hlavně **doba ustálení** výstupu na ±½ LSB (slew rate, výstupní zesilovač, kapacitní zátěž), u STM32 řádově µs, tedy kolem 1 Msps. Dále přísun dat přes DMA a glitche.

**📝 Vysvětlení**

- **Doba ustálení (settling time)** výstupu na přesnost ±½ LSB (výstupní zesilovač, slew rate, kapacitní zátěž). U STM32 je to řádově µs s bufferem, takže kolem 1 Msps.
- Rychlost přísunu dat (DMA, sběrnice, časovač).
- Glitche při přepínání.
- Výstupní buffer (OZ) a zátěž.

### 5. Rekonstrukční filtr a anti-aliasing

> **⚡ Rychlá odpověď**
>
> **Rekonstrukční filtr** je dolní propust za DAC: odstraní obrazy spektra kolem násobků $f_s$ a vyhladí schody. **Anti-aliasing** je dolní propust před ADC. Oba omezují signál na pásmo pod $f_s/2$.

**📝 Vysvětlení**

DAC dává **schodovitý signál** (zero-order hold). Spektrum obsahuje kromě užitečného pásma i **obrazy (images)** kolem násobků $f_s$. **Rekonstrukční filtr** (dolní propust za DAC, mezní kmitočet < $f_s/2$) obrazy odstraní a vyhladí schody. Vznikne spojitý signál.

U ADC je **anti-aliasingový filtr** (dolní propust **před** ADC) zrcadlovým protějškem. Zajistí, aby se do vzorkovače nedostaly frekvence nad $f_s/2$, které by se jinak zrcadlily do užitečného pásma. Oba filtry vycházejí z Nyquistova teorému a omezují signál na pásmo $<f_s/2$, jeden na vstupu a druhý na výstupu digitálního systému.

### 6. Změna frekvence bez změny tabulky

> **⚡ Rychlá odpověď**
>
> $f_{out} = f_{trig}/N_{tab}$: stačí změnit **ARR nebo PSC časovače**, který spouští DAC. Jemná změna při pevném $f_s$ se dělá metodou **DDS**.

**📝 Vysvětlení**

Výstupní frekvence je $f_{out} = f_{trig}/N_{tab}$, kde $f_{trig}$ je frekvence spouštění DAC časovačem (TRGO) a $N_{tab}$ je počet vzorků v tabulce. Stačí změnit **ARR (nebo PSC) časovače**, tedy rychlost, jakou DMA posílá vzorky do DAC, a tabulka zůstane stejná. Jemnější a plynulá změna frekvence s pevným $f_s$ se dělá metodou **DDS** (fázový akumulátor s krokem).

*Zdroj vzorců:* [Prezentace 5, s. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44) · [Skripta, str. 108](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113)

## 5.4 Analogové rozhraní: ADC

*Zdroj:* [Skripta, str. 108](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113)


### 1. Lineární doba převodu SAR ADC

> **⚡ Rychlá odpověď**
>
> SAR hledá výsledek **půlením intervalu** od MSB a na **každý bit potřebuje jeden krok** (porovnání DAC se vstupem). Proto $N$ bitů = $N$ taktů, u STM32 plus doba vzorkování.

**📝 Vysvětlení**

SAR (successive approximation register) určuje výsledek **binárním hledáním**: v každém kroku nastaví jeden bit (od MSB), porovná napětí interního DAC se vstupem komparátorem a bit ponechá nebo smaže. Na **každý bit je potřeba jeden krok** (takt), takže $N$ bitů trvá $N$ taktů a doba převodu roste **lineárně** s počtem bitů. U STM32: 12 bitů = 12 taktů ADC + doba vzorkování.

### 2. Aliasing

> **⚡ Rychlá odpověď**
>
> Složka nad $f_s/2$ se po vzorkování jeví jako nižší frekvence $|f - k f_s|$. Její vzorky jsou **identické** se skutečným nízkým kmitočtem, takže je software nerozliší. Pomůže jen analogová dolní propust před ADC nebo vyšší $f_s$.

**📝 Vysvětlení**

**Aliasing:** složka se frekvencí $f > f_s/2$ se po vzorkování jeví jako nižší frekvence $|f - k f_s|$ ve základním pásmu. Například při $f_s = 1~\text{kHz}$ se signál 900 Hz jeví jako 100 Hz.

Softwarově ho po vzorkování **odstranit nelze**. Vzorky aliasované složky jsou **identické** se vzorky skutečného signálu té nižší frekvence. Informace o původní frekvenci se ztratila a v datech je nelze rozlišit. Jediné řešení je analogová dolní propust **před** vzorkováním (anti-aliasing) nebo dostatečně vysoká $f_s$.

*Zdroj vzorců:* [Prezentace 5, s. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52) · [Skripta, str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)

### 3. ADC z časovaného přerušení

> **⚡ Rychlá odpověď**
>
> Latence přerušení kolísá, takže vzorkování má **jitter**, a navíc zatěžuje jádro. Správně spouští ADC **hardwarově časovač (TRGO)** a data odvádí DMA.

**📝 Vysvětlení**

Spuštění ADC softwarem v ISR časovače má **jitter**. Latence přerušení se mění (jiné ISR s vyšší prioritou, kritické sekce, zakázaná přerušení, wait states), takže vzorkovací okamžiky nejsou přesně ekvidistantní. Navíc to zatěžuje jádro.

Místo toho se ADC spouští **hardwarově** výstupem časovače (TRGO nebo CC událost jako externí trigger ADC). Vzorkování je pak přesné bez zásahu jádra a data se odvádějí přes **DMA**.

### 4. Regular vs. injected skupina

> **⚡ Rychlá odpověď**
>
> - **Regular:** běžná sekvence až 16 kanálů, jeden `DR`, obvykle s DMA; průběžný sběr.
> - **Injected:** prioritní, až 4 kanály s vlastními `JDRx`, přeruší regular; měření proudu motoru v přesném okamžiku PWM.

**📝 Vysvětlení**

- **Regular:** běžná sekvence kanálů (až 16), výsledky v jednom datovém registru `DR`, obvykle přes DMA. Použití: průběžný sběr dat, monitorování, audio.
- **Injected:** prioritní skupina (až 4 kanály) s vlastními registry výsledků `JDRx`. Může **přerušit** probíhající regular sekvenci a vložit se do ní (jako přerušení). Použití: časově kritická měření synchronizovaná s událostí, typicky **měření proudu motoru v přesném okamžiku PWM** (trigger z časovače).

### 5. Vysokoimpedanční zdroj a doba vzorkování

> **⚡ Rychlá odpověď**
>
> Vzorkovací kondenzátor se nabíjí s $\tau = (R_{src}+R_{ADC})\,C_{SH}$ a na chybu pod ½ LSB potřebuje $t_s \ge \tau \ln(2^{N+1})$ (12 b: asi $9\tau$). Velký odpor zdroje proto vyžaduje delší `SMPR`, nebo sledovač.

**📝 Vysvětlení**

Při vzorkování se nabíjí vzorkovací kondenzátor ADC ($C_{SH}$ ~ pF) přes odpor zdroje $R_{src}$ a vnitřní odpor spínače. Časová konstanta je $\tau = (R_{src}+R_{ADC})\,C_{SH}$. Aby se kondenzátor nabil s chybou pod ½ LSB, je potřeba čas $t_s \ge \tau \ln(2^{N+1})$ (pro 12 bitů asi $9\tau$).

Při **velké impedanci zdroje** (např. odporový dělič, senzor s vysokým výstupním odporem) je $\tau$ velká, takže musí být delší doba vzorkování (`SMPR`). Alternativou je oddělovací zesilovač (OZ jako sledovač) nebo kondenzátor na vstupu.

*Zdroj vzorců:* [Prezentace 5, s. 57](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57) (přednáška žádá přísněji chybu do ¼ LSB, proto má $\ln 2^{n+2}$ místo zdejšího $\ln 2^{N+1}$ pro ½ LSB) · [Skripta, str. 110](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115) (jen slovně)

### 6. Převzorkování

> **⚡ Rychlá odpověď**
>
> Průměrování $k$ vzorků zmenší nekorelovaný šum $\sqrt{k}$-krát: **každé 4× převzorkování přidá 1 bit**. Cenou je $k$-krát nižší výstupní rychlost; na signálu musí být šum alespoň ~1 LSB.

**📝 Vysvětlení**

Při vzorkování rychlostí $k$-krát vyšší a průměrování (decimaci) $k$ vzorků se nekorelovaný šum zmenší $\sqrt{k}$-krát. **Každé 4× převzorkování přidá 1 bit** efektivního rozlišení: pro $n$ bitů navíc je potřeba $4^n$ vzorků. Výstupní rychlost se tím sníží $k$-krát, takže jde o výměnu **rychlosti za rozlišení**. Podmínka: na signálu musí být šum alespoň ~1 LSB (dithering), jinak průměr nic nepřidá.

*Zdroj vzorců:* [Skripta, str. 111](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116) · [Prezentace 5, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=62)

### 7. Řetězec časovač → ADC → DMA → buffer

> **⚡ Rychlá odpověď**
>
> **Časovač** (TRGO určí $f_s$) → **ADC** (převod, EOC) → **DMA** (`DR` do RAM, cirkulárně) → **buffer** (zpracování po polovinách). Producent je ADC s DMA, konzument je aplikace (CPU).

**📝 Vysvětlení**

1. **Časovač** generuje přesné periodické **TRGO**, a tím určuje vzorkovací frekvenci.
2. **ADC** na trigger provede převod a nastaví EOC, čímž vyšle požadavek na DMA.
3. **DMA** přenese výsledek z `ADC->DR` do bufferu v RAM (cirkulárně, s HT/TC).
4. **Buffer** zpracovává aplikace po polovinách.

**Producent** je ADC (s DMA zapisujícím do bufferu). **Konzument** je aplikace (CPU), která data z bufferu čte a zpracovává.

## 5.5 Správa bufferů a vlastnictví

*Zdroj:* [Skripta, str. 112](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117)


### 1. Proč ne zámek mezi DMA a aplikací

> **⚡ Rychlá odpověď**
>
> DMA je hardware, neumí čekat na mutex. Korektnost zajišťuje **protokol vlastnictví**: HT/TC předají polovinu bufferu CPU, které ji musí zpracovat dřív, než se tam DMA vrátí.

**📝 Vysvětlení**

DMA je **hardware**, který neumí vzít mutex ani čekat na semafor. Zapisuje podle svého rytmu bez ohledu na software a nelze ho „zablokovat“ bez ztráty dat.

Korektnost zajišťuje **protokol vlastnictví** (ownership). Buffer (nebo jeho polovina) patří v daném okamžiku buď DMA, nebo CPU. Předání vlastnictví signalizují hardwarové události (HT/TC přerušení, ukazatel NDTR). CPU smí sahat jen na tu část, kterou DMA právě dokončilo, a musí ji zpracovat dřív, než se tam DMA vrátí (časový rozpočet).

### 2. Indexy kruhového bufferu: `volatile` nestačí

> **⚡ Rychlá odpověď**
>
> Index mění jeden kontext a čte jiný, `volatile` zajistí skutečné čtení z paměti. Nestačí, protože nezaručí **atomicitu** ani **pořadí** (data musí být zapsána před posunem indexu → bariéra). Každý index smí zapisovat jen jedna strana.

**📝 Vysvětlení**

Indexy `head` a `tail` mění jeden kontext (ISR, DMA) a čte druhý (hlavní smyčka). `volatile` zajistí, že překladač index pokaždé skutečně přečte z paměti a necachuje ho v registru.

Samo to **nestačí**:
- **atomicita:** aktualizace indexu musí být jedna nedělitelná operace (32bitový zarovnaný zápis je atomický, ale `head = (head+1) % N` jako read-modify-write není),
- **pořadí:** data musí být zapsána **před** posunutím indexu, jinak konzument přečte neplatná data. Je nutná paměťová bariéra a `volatile` nebrání přeuspořádání vůči ne-`volatile` datům,
- každý index musí **zapisovat jen jedna strana** (single-producer / single-consumer), jinak je nutná kritická sekce.

### 3. Dvojitý buffer s HT + TC

> **⚡ Rychlá odpověď**
>
> DMA plní A, po **HT** pokračuje do B a CPU čte A; po **TC** se vrátí na A a CPU čte B. Okna se nepřekryjí, pokud CPU stihne polovinu dřív, než DMA naplní druhou.

**📝 Vysvětlení**

Buffer je rozdělen na dvě poloviny A a B. DMA plní A, pak vyvolá **HT** a pokračuje do B. CPU po HT zpracovává A. Po **TC** DMA přeskočí zpět na A a CPU zpracovává B.

V každém okamžiku DMA píše do jiné poloviny, než kterou CPU čte. Okna se nepřekryjí, **pokud CPU stihne zpracovat polovinu dřív, než DMA naplní druhou** (časový rozpočet = doba naplnění poloviny). U STM32 lze také použít dvojitý buffer s dvěma adresami (`DBM`, `M0AR`/`M1AR`) a bitem `CT`, který říká, kterou DMA právě plní.

### 4. M7: DMA do cacheovaného bufferu, stará data

> **⚡ Rychlá odpověď**
>
> DMA zapisuje přímo do SRAM a obchází D-cache, takže CPU čte staré řádky z cache. **Náprava:** po příjmu invalidate před čtením, před vysíláním clean, nebo buffer v necacheované oblasti (MPU).

**📝 Vysvětlení**

DMA zapisuje **přímo do SRAM** a obchází D-cache. CPU ale čte buffer přes cache, kde jsou ještě **staré řádky** z dřívějšího přístupu. Cache o změně v paměti neví, takže CPU vidí stará data (nekoherence cache).

**Náprava:**
- po dokončení DMA (příjem) a před čtením **invalidovat** cache pro oblast bufferu (`SCB_InvalidateDCache_by_Addr`),
- při vysílání naopak před spuštěním DMA **vyčistit (clean)** cache, aby se data zapsala do paměti,
- nebo umístit buffer do **necacheované oblasti** (MPU). Pozor: DTCM/CCM není řešení samo o sobě, na F4 je CCM pro DMA nedostupná; buffer musí být v paměti, kterou DMA vidí.

### 5. Zarovnání DMA bufferu na řádek cache

> **⚡ Rychlá odpověď**
>
> Clean a invalidate pracují po celých řádcích (32 B u M7). Když řádek sdílí buffer s jinou proměnnou, invalidace zahodí její změny a clean přepíše data od DMA. Buffer proto zarovnej na 32 B a velikost dej násobek 32 B.

**📝 Vysvětlení**

Invalidace a clean pracují po **celých řádcích cache** (32 B u M7). Pokud buffer nezačíná nebo nekončí na hranici řádku, sdílí řádek s **jinými proměnnými**.

- Invalidace celého řádku **zahodí i platné změny** sousední proměnné, které v cache ještě nebyly zapsány do paměti (ztráta dat).
- Clean sousední proměnné naopak může **přepsat data**, která DMA mezitím zapsalo do bufferu.

Buffer proto musí být zarovnaný na 32 B (`__attribute__((aligned(32)))`) a jeho velikost musí být násobkem 32 B, aby žádný řádek nesdílel s ostatními daty.
