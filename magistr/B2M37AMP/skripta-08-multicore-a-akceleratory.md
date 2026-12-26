# Skripta 8: Multicore a specializovaný hardware

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 153](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158) až 165; [Prezentace 8, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Dennardovo škálování** skončilo kolem 2005: $P \approx C V^2 f$, napětí už nejde snižovat, takt narazil na výkonovou zeď. Mooreův zákon (počet tranzistorů) platí dál. ([Skripta, str. 154](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159))
> - **Paralelismus:** ILP (hardware), DLP (SIMD, GPU), TLP (víc jader).
> - **Amdahl:** $S = \frac{1}{(1-p) + p/N}$, strop $\frac{1}{1-p}$; pro $p = 0{,}9$ nejvýš 10×. **Gustafson:** $S = (1-p) + pN$ pro rostoucí úlohu. ([Skripta, str. 155](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [Prezentace 8, s. 21](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21))
> - **SMP:** jeden OS, rovnocenná jádra, koherentní paměť. **AMP:** každé jádro vlastní firmware (STM32H7 M7 + M4). **big.LITTLE:** stejná ISA, různý výkon.
> - **Koherence:** MESI. **False sharing:** nezávislé proměnné na jednom řádku cache.
> - **Synchronizace:** LDREX/STREX, spinlock, mutex, bariéry DMB/DSB/ISB, mailbox (HSEM).
> - **Efektivita:** CPU < DSP < GPU < FPGA < ASIC, pružnost opačně. Čtení z DRAM stojí řádově víc energie než výpočet.
> - **NPU:** přes 90 % inference je MAC, systolické pole $N \times N$ udělá $N^2$ MAC za takt a šetří pohyb dat, int8.

---

## 8.1 Konec škálování jednoho jádra

*Zdroj:* [Skripta, str. 153](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158)


### 1. Mooreův zákon vs. Dennardovo škálování

> **⚡ Rychlá odpověď**
>
> - **Moore:** počet tranzistorů se zdvojnásobí asi každé 2 roky, zatím platí.
> - **Dennard:** při zmenšení klesá i napětí a proud, hustota výkonu je konstantní. Skončilo kolem **2005** (prahové napětí, svody).
> - **Důsledek:** power wall, takt stojí a výkon roste paralelismem a specializací.

**📝 Vysvětlení**

- **Mooreův zákon:** počet tranzistorů na čipu se zdvojnásobí přibližně každé 2 roky. Pomalu stále (s obtížemi) platí.
- **Dennardovo škálování:** při zmenšení tranzistorů se úměrně sníží napětí i proud, takže **hustota výkonu zůstává konstantní**. Menší tranzistory mohou běžet rychleji bez růstu spotřeby na plochu.

Dennardovo škálování **skončilo kolem roku 2005**. Napětí nelze dál snižovat (prahové napětí, svodové proudy rostou exponenciálně). Výsledkem je **„power wall“**: tranzistorů přibývá, ale nelze je všechny současně provozovat na vysokém taktu (dark silicon). Takt přestal růst (~3–5 GHz) a výkon se získává **paralelismem (multicore)** a **specializací**.

### 2. Proč nelze libovolně zvyšovat takt ($P \approx C V^2 f$)

> **⚡ Rychlá odpověď**
>
> Vyšší $f$ vyžaduje i vyšší $V$, takže $P \approx C V^2 f \sim f^3$: dvojnásobný takt znamená asi osminásobný příkon a teplo nelze odvést. Dvě pomalejší jádra dají teoreticky stejný výkon za zlomek energie.

**📝 Vysvětlení**

Dynamický výkon roste lineárně s $f$. Vyšší frekvence ale vyžaduje rychlejší přepínání tranzistorů, a tedy **vyšší napětí** $V$ (přibližně $V \sim f$ v rozumném rozsahu). Proto $P \sim C V^2 f \sim f^3$: dvojnásobný takt znamená asi **osminásobný příkon**. Teplo z čipu nelze odvést (omezení chlazení, ~100 W/cm²) a spotřeba baterie neúměrně roste.

Naopak dvě jádra na poloviční frekvenci a nižším napětí dají teoreticky stejný výkon za zlomek energie. To je hlavní argument pro multicore.

*Zdroj vzorců:* [Skripta, str. 154](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159) · [Prezentace 8, s. 9](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9)

### 3. Proč nepomohlo zvyšovat ILP

> **⚡ Rychlá odpověď**
>
> ILP omezují datové závislosti a skoky na typicky 2–4 instrukce za takt. Hardware na jeho hledání roste kvadraticky a zisk je malý, takže tranzistory se lépe využijí v dalších jádrech a akcelerátorech.

**📝 Vysvětlení**

Paralelismus na úrovni instrukcí (superskalarita, out-of-order, spekulace) narazil na **meze**:
- skutečný ILP v běžném kódu je omezený datovými závislostmi a skoky, typicky 2–4 instrukce za takt,
- hardware na jeho hledání (široké okno, přejmenování registrů, predikce, reorder buffer) **roste kvadraticky** v ploše a spotřebě, ale přináší jen malý zisk (klesající výnosy),
- chybná spekulace plýtvá energií.

Investice tranzistorů do dalších jader nebo akcelerátorů je efektivnější.

### 4. Pohyb dat jako hlavní cena

> **⚡ Rychlá odpověď**
>
> Sčítání stojí ~0,1 pJ, SRAM ~5 pJ, externí DRAM ~640 pJ, takže energii i výkon určuje přesun dat. V embedded o to víc: baterie, malé cache, pomalá externí paměť a omezené chlazení.

**📝 Vysvětlení**

Samotná aritmetická operace je dnes levná, kdežto **přesun dat** stojí řádově víc energie a času. 32bitové sčítání stojí ~0,1 pJ, čtení z SRAM ~5 pJ a přístup do externí DRAM ~640 pJ, tedy **tisíckrát víc**. Výkon i energii proto určuje, kolikrát a odkud se data čtou (paměťová zeď).

V **embedded** je to ještě naléhavější: zařízení běží z **baterie** (energie na operaci přímo určuje výdrž), mají malé cache a omezenou paměť, externí paměť je drahá a pomalá a teplo nelze odvádět. Algoritmy a akcelerátory se proto navrhují tak, aby **minimalizovaly přesuny** (lokalita, znovupoužití dat, výpočet v paměti, kvantizace).

## 8.2 Paralelismus: principy a meze

*Zdroj:* [Skripta, str. 154](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159)


### 1. ILP, DLP, TLP

> **⚡ Rychlá odpověď**
>
> - **ILP:** instrukce jednoho vlákna, zajišťuje hardware (a kompilátor).
> - **DLP:** stejná operace nad mnoha daty (SIMD, GPU), zajišťuje programátor nebo kompilátor.
> - **TLP:** vlákna na více jádrech, zajišťuje programátor a OS.

**📝 Vysvětlení**

- **ILP (Instruction-Level Parallelism):** více nezávislých instrukcí jednoho vlákna současně. Zajišťuje **hardware** (pipeline, superskalarita, out-of-order) a částečně kompilátor (plánování).
- **DLP (Data-Level Parallelism):** stejná operace nad mnoha daty (SIMD, vektory, GPU). Zajišťuje **programátor nebo kompilátor** (vektorizace, intrinsics, DSP instrukce) a hardware (SIMD jednotky).
- **TLP (Thread-Level Parallelism):** více nezávislých vláken nebo úloh na více jádrech (nebo SMT). Zajišťuje **programátor a OS** (rozdělení na vlákna, synchronizace, plánovač).

### 2. Amdahlův zákon pro $p = 0{,}9$

> **⚡ Rychlá odpověď**
>
> $S(N) = \dfrac{1}{(1-p) + p/N}$. Pro $N \to \infty$ je $S_{max} = \dfrac{1}{1-p} = \dfrac{1}{0{,}1} = 10$.
>
> I s nekonečným počtem jader je zrychlení nejvýše **10×**, protože sériových 10 % zůstává. Pro 8 jader: $S = 1/(0{,}1 + 0{,}9/8) \approx 4{,}7$.

*Zdroj vzorců:* [Skripta, str. 155](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160) · [Prezentace 8, s. 19](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19)

### 3. Gustafsonův pohled

> **⚡ Rychlá odpověď**
>
> Amdahl má **pevnou úlohu**, Gustafson **úlohu rostoucí s počtem jader** za stejný čas: $S(N) = (1-p) + pN$, téměř lineárně. Platí tam, kde roste objem dat (vyšší rozlišení, větší simulace).

**📝 Vysvětlení**

Amdahl předpokládá **pevnou velikost úlohy** (strong scaling). Gustafson říká, že s více jádry obvykle řešíme **větší úlohu** za stejný čas (weak scaling): sériová část zůstává konstantní, paralelní roste s $N$. Pak $S(N) = (1-p) + pN$ a zrychlení roste **téměř lineárně**.

Platí pro **úlohy, kde objem dat roste** s výkonem: vyšší rozlišení obrazu, více vzorků, větší simulace, větší neuronová síť.

*Zdroj vzorců:* [Prezentace 8, s. 21](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21) · [Skripta, str. 155](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160) (slovně)

### 4. Proč skutečné zrychlení zaostává

> **⚡ Rychlá odpověď**
>
> - **synchronizace** (zámky, bariéry, čekání),
> - **komunikace a sdílení dat** (koherence cache, false sharing, propustnost sběrnice a paměti),
> - **nevyváženost zátěže** (některá jádra dřív skončí a čekají),
> - **režie** vytvoření a plánování vláken a přepínání kontextu,
> - soupeření o sdílené zdroje (paměť, sběrnice, cache).

### 5. Granularita

> **⚡ Rychlá odpověď**
>
> Granularita je **velikost úloh** (množství výpočtu) mezi body synchronizace nebo komunikace.
> - **Jemná:** mnoho malých úloh. Dobré vyvážení zátěže a paralelismus, ale velká **režie** synchronizace a komunikace vůči výpočtu.
> - **Hrubá:** málo velkých úloh. Malá režie, ale horší vyvážení a méně využitelného paralelismu.
>
> Kompromis tedy leží mezi **režií komunikace a vyvážením zátěže**.

## 8.3 Multicore v embedded

*Zdroj:* [Skripta, str. 156](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161)


### 1. SMP vs. AMP

> **⚡ Rychlá odpověď**
>
> - **SMP:** jeden OS plánuje vlákna na stejná jádra se sdílenou koherentní pamětí (Linux, Cortex-A); automatické vyvážení zátěže.
> - **AMP:** každé jádro má vlastní SW a komunikuje přes sdílený buffer a mailbox (STM32H7, STM32MP1); determinismus a izolace.

**📝 Vysvětlení**

| | SMP (symetrický) | AMP (asymetrický) |
|---|---|---|
| Řízení | **jeden OS** plánuje vlákna na všechna (stejná) jádra | **každé jádro vlastní SW** (RTOS, bare-metal, Linux) |
| Paměť | sdílená, koherentní cache | oddělené oblasti + sdílený buffer a mailbox (IPC) |
| Použití | výkonné aplikační procesory (Linux, Cortex-A) | embedded: real-time jádro (M4) + aplikační jádro (A7/M7), STM32MP1, H7 dual-core |

AMP dává determinismus a izolaci real-time části. SMP dává jednoduché programování a automatické vyvážení zátěže.

### 2. Koherence cache (MESI)

> **⚡ Rychlá odpověď**
>
> Řádek cache je **Modified, Exclusive, Shared, nebo Invalid** a cache sledují sběrnici. Před zápisem do sdíleného řádku se kopie ostatních **invalidují**; další čtenář dostane aktuální data od vlastníka.

**📝 Vysvětlení**

Každý řádek cache má stav: **Modified** (jen tady, změněný), **Exclusive** (jen tady, čistý), **Shared** (i jinde, čistý) nebo **Invalid**. Řadiče cache **odposlouchávají (snooping)** sběrnici nebo používají adresář.

Když jádro chce **zapsat** do řádku ve stavu S, pošle **invalidaci** ostatním cache. Jejich kopie přejdou do I a zapisující má řádek v M. Když jiné jádro pak čte, dostane aktuální data od vlastníka (ten je zapíše zpět nebo předá). Žádné jádro tak nemůže číst zastaralou kopii.

### 3. False sharing

> **⚡ Rychlá odpověď**
>
> Dvě jádra zapisují **různé proměnné ve stejném řádku cache**, a ten se mezi nimi přehazuje. **Prevence:** oddělit proměnné na samostatné řádky (padding, `alignas(64)`) a akumulovat lokálně.

**📝 Vysvětlení**

Dvě jádra zapisují do **různých proměnných**, které ale leží ve **stejném řádku cache**. Koherence pracuje po řádcích, takže každý zápis invaliduje řádek u druhého jádra a řádek se přehazuje mezi cache (ping-pong). Výkon dramaticky klesá, i když data logicky sdílená nejsou.

**Prevence:** proměnné různých jader **zarovnat a oddělit na samostatné řádky cache** (padding, `alignas(64)`, per-core struktury), seskupovat data podle vlastníka a omezit zápisy (akumulovat lokálně, zapsat jednou).

### 4. LDREX/STREX

> **⚡ Rychlá odpověď**
>
> `LDREX` přečte hodnotu a označí adresu, `STREX` zapíše jen pokud mezitím nikdo nezapsal (0 = úspěch). Selže po zápisu jiného jádra nebo po přerušení či přepnutí kontextu; celá sekvence se pak opakuje.

**📝 Vysvětlení**

```
retry: LDREX R1, [R0]      ; načti a označ adresu (exkluzivní monitor)
       ADD   R1, R1, #1
       STREX R2, R1, [R0]  ; ulož jen pokud monitor stále platí; R2 = 0 OK, 1 selhání
       CMP   R2, #0
       BNE   retry         ; selhalo → opakuj
```

`LDREX` nastaví exkluzivní monitor pro adresu. `STREX` zápis **provede jen tehdy**, když od `LDREX` nikdo jiný na adresu nezapsal a monitor nebyl zrušen. Vrací úspěch nebo neúspěch.

**Selhat může**, když mezitím zapsalo jiné jádro (u sdílené paměti přes globální monitor; zápis DMA lokální monitor Cortex-M nezachytí), nastalo **přerušení nebo přepnutí kontextu** (výjimka maže monitor, `CLREX`), nebo jiný `LDREX`/`STREX`. Pak se celá sekvence opakuje. Jde o lock-free optimistický přístup.

### 5. Paměťová bariéra v paralelním kódu

> **⚡ Rychlá odpověď**
>
> Procesor i kompilátor mohou přeuspořádat přístupy, takže jiné jádro uvidí příznak `ready` dřív než data. **`DMB`** zaručí, že operace před ní budou viditelné dřív než operace po ní.

**📝 Vysvětlení**

Procesor (write buffer, out-of-order, cache) i kompilátor mohou **přeuspořádat** paměťové operace. Jiné jádro pak může vidět zápisy v jiném pořadí, než jsou v programu. Klasicky: producent zapíše data a pak příznak `ready = 1`, ale konzument vidí `ready` dřív než data.

**Bariéra** (`DMB`) zaručí, že všechny paměťové operace před ní jsou viditelné dřív než ty po ní. Je nutná při předávání dat mezi jádry nebo s DMA, za zámkem, v lock-free strukturách. `DSB` navíc čeká na dokončení a `ISB` vyprázdní pipeline.

## 8.4 Specializovaný hardware

*Zdroj:* [Skripta, str. 158](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163)


### 1. Proč obecné jádro spotřebuje víc energie

> **⚡ Rychlá odpověď**
>
> Aritmetika tvoří u CPU pod 10 % energie instrukce, zbytek je **režie obecnosti** (fetch, decode, registrové pole, řízení). Specializovaná jednotka má operaci pevně zapojenou a data tečou přímo mezi bloky (10–1000× efektivnější).

**📝 Vysvětlení**

U obecného CPU tvoří samotná aritmetika jen **malý zlomek energie** instrukce (pod 10 %). Většinu spotřebuje **režie obecnosti**:
- fetch a decode instrukce z paměti,
- čtení a zápis registrového pole,
- řízení pipeline, predikce, cache, plánování.

Specializovaná jednotka má operaci **pevně zapojenou**: data tečou přímo mezi funkčními bloky (bez registrového pole a instrukcí), s paralelismem a znovupoužitím dat v lokálních registrech. Je řádově (10–1000×) efektivnější.

### 2. CPU, DSP, GPU, FPGA, ASIC: flexibilita vs. efektivita

> **⚡ Rychlá odpověď**
>
> **CPU → DSP → GPU → FPGA → ASIC**: od nejflexibilnějšího k nejefektivnějšímu.

**📝 Vysvětlení**

Od **nejflexibilnějšího a nejméně efektivního** po **nejméně flexibilní a nejefektivnější**:

**CPU → DSP → GPU → FPGA → ASIC**

- **CPU:** cokoli, sekvenční řízení.
- **DSP:** optimalizované MAC, smyčky, adresování pro signály.
- **GPU:** masivně paralelní datové výpočty (SIMT).
- **FPGA:** přeprogramovatelný hardware, vlastní datová cesta.
- **ASIC:** pevná funkce v křemíku (NPU, kryptografie), maximální efektivita, ale nelze měnit a návrh je drahý.

### 3. DSP „rozpuštěné do jádra“ Cortex-M4

> **⚡ Rychlá odpověď**
>
> M4 nemá DSP koprocesor, schopnosti jsou **přímo v instrukční sadě**: jednocyklové MAC, SIMD nad 8/16 bity (`SMLAD`), saturace (`QADD`, `SSAT`), volitelně FPU. DSP a řídicí kód jsou jeden program bez přesouvání dat.

**📝 Vysvětlení**

M4 nemá samostatný DSP koprocesor. DSP schopnosti jsou **přímo v instrukční sadě a datové cestě jádra** (DSP extension):
- **jednocyklové MAC** (`MLA`, `SMLAL`),
- **SIMD nad 8/16bitovými daty** v jednom 32bitovém registru (`SMLAD` = dvě 16b MAC najednou, `QADD8`),
- **saturační aritmetika** (`QADD`, `SSAT`),
- volitelně **FPU** single precision.

Program je jeden proud instrukcí, bez komunikace mezi procesory a přesouvání dat. DSP operace se míchají s řídicím kódem a využívá se CMSIS-DSP.

### 4. Pevná funkce vs. FPGA

> **⚡ Rychlá odpověď**
>
> - **Pevná funkce:** stabilní standard (AES, CRC, USB), velké série, minimální spotřeba a cena za kus.
> - **FPGA:** malé série, prototypy, měnící se funkce, vlastní paralelní logika s tvrdým časováním.

**📝 Vysvětlení**

- **Pevná funkce (ASIC, HW blok v SoC):** funkce je **stabilní a standardní** (AES, CRC, video kodek, USB, NPU), **velké série** (náklady na návrh se rozpustí), požaduje se **minimální spotřeba, plocha a cena** na kus.
- **FPGA:** **malé série**, prototypy, funkce se **mění nebo vyvíjí** (nové algoritmy, protokoly, aktualizace v poli), potřeba **vlastní paralelní logiky** nebo nestandardních rozhraní s tvrdým časováním (průmyslové sběrnice, zpracování obrazu), krátký time-to-market.

### 5. Akcelerátory a přístupy do paměti

> **⚡ Rychlá odpověď**
>
> Přístup do paměti stojí řádově víc energie než MAC a její propustnost omezuje, kolik jednotek lze živit. Akcelerátor proto **maximalizuje znovupoužití dat** v lokálních bufferech.

**📝 Vysvětlení**

Výpočetní jednotky akcelerátoru jsou levné a lze jich mít mnoho. Energie a propustnost jsou ale dány hlavně **přísunem dat**: přístup do paměti (zvlášť DRAM) stojí řádově víc energie než operace MAC. Šířka pásma paměti omezuje, kolik jednotek lze reálně živit.

Efektivní akcelerátor proto **maximalizuje znovupoužití dat** (data reuse) v lokálních registrech a bufferech (systolická pole, tiling, weight-stationary, dataflow) a minimalizuje přístupy do vzdálené paměti. Metrikou je **aritmetická intenzita** (operace na bajt přenesených dat).

## 8.5 AI akcelerátory (NPU)

*Zdroj:* [Skripta, str. 160](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165)


### 1. Základní operace inference

> **⚡ Rychlá odpověď**
>
> **MAC:** $y = \sum w_i x_i + b$ (násobení matic, konvoluce). Vhodná, protože jde o jedinou opakovanou operaci s předvídatelným tokem dat, masivně paralelní a s velkým znovupoužitím vah a aktivací.

**📝 Vysvětlení**

Inference neuronové sítě se redukuje na **MAC (multiply-accumulate)**: $y = \sum w_i x_i + b$, tedy násobení matic a vektorů (plně propojené vrstvy) a konvoluce (lze převést na násobení matic), plus jednoduché nelinearity (ReLU).

Je to vhodné pro specializaci, protože jde o **jedinou opakovanou operaci** s **pravidelným a předvídatelným tokem dat** (žádné větvení), masivně paralelní (miliony nezávislých MAC) a s velkým **znovupoužitím vah i aktivací**. Lze ji tak realizovat polem jednoduchých MAC jednotek s lokální pamětí.

*Zdroj vzorců:* [Skripta, str. 160](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165)

### 2. CPU a GPU pro inferenci na okraji

> **⚡ Rychlá odpověď**
>
> - **CPU:** málo MAC jednotek a režie instrukcí na každou operaci.
> - **GPU:** výkonné, ale desítky až stovky W, velké dávky a DRAM; pro jeden vzorek s nízkou latencí na baterii nevhodné.

**📝 Vysvětlení**

- **CPU:** málo paralelních MAC jednotek a velká režie instrukcí (fetch, decode) na každou operaci, takže je pomalé a energeticky neefektivní.
- **GPU:** paralelní a výkonné, ale navržené pro velkou propustnost s **vysokou spotřebou** (desítky až stovky W), velkými dávkami (batch) a velkou pamětí (DRAM). Pro inferenci jednoho vzorku s nízkou latencí na baterii (edge, IoT) je to příliš drahé, velké a spotřebovává moc energie. Je také optimalizované na float a obecné shadery.

### 3. Systolické pole a weight-stationary

> **⚡ Rychlá odpověď**
>
> **Systolické pole** je mřížka MAC buněk, které si data předávají sousedům, takže jednou načtená data se použijí mnohokrát. **Weight-stationary:** váhy zůstávají v buňkách a protékají jen aktivace, takže se váhy nečtou opakovaně z paměti.

**📝 Vysvětlení**

**Systolické pole** je 2D mřížka jednoduchých MAC buněk (PE). Data „pulzují“ rytmicky od souseda k sousedovi: každá buňka vezme vstup od souseda, provede MAC a předá data i dílčí součet dál. Data načtená jednou z paměti se tak **znovu použijí v mnoha buňkách** bez dalšího čtení z paměti. Propojení je jen lokální, což je ideální pro násobení matic (Google TPU).

**Weight-stationary:** **váhy se nahrají do buněk jednou a zůstanou tam** (lokální registr) a jen aktivace protékají polem. Váhy (často největší objem dat) se nemusí opakovaně číst z paměti, takže je potřeba nejméně přístupů do drahé paměti a spotřeba energie je minimální.

### 4. Kvantizace na int8

> **⚡ Rychlá odpověď**
>
> - **Získá:** 4× menší model i přenosy, menší a úspornější MAC jednotky, běh bez FPU.
> - **Ztratí:** přesnost (typicky ~0,5–2 %) a dynamický rozsah; nutná kalibrace nebo QAT.

**📝 Vysvětlení**

**Získá:**
- **4× menší model** (32 b float → 8 b) a méně paměti,
- **4× menší přenosy dat** (energie, šířka pásma),
- **jednodušší a menší MAC jednotky** (int8 násobička je zlomek float násobičky), takže víc jednotek na plochu a nižší spotřebu,
- možnost běhu na MCU bez FPU (SIMD int8, CMSIS-NN).

**Ztratí:** **přesnost** (kvantizační chyba, typicky pokles o ~0,5–2 %, u některých sítí víc). Je potřeba **kalibrace** rozsahů (scale, zero-point) nebo trénink s ohledem na kvantizaci (QAT) a omezený dynamický rozsah (riziko saturace).

### 5. Proč je NPU řádově úspornější; role kvantizace

> **⚡ Rychlá odpověď**
>
> NPU nemá režii instrukcí, počítá v masivně paralelním poli MAC a **minimalizuje pohyb dat** (10–100× efektivnější než CPU). Kvantizace zmenší přenosy, buffery i energii na operaci.

**📝 Vysvětlení**

NPU odstraňuje režii obecnosti (žádný fetch a decode na každou MAC), má **masivně paralelní pole MAC** a hlavně **minimalizuje pohyb dat**: lokální buffery, weight-stationary, dataflow, znovupoužití. Je tak 10–100× efektivnější než CPU.

**Kvantizace** to násobí: menší data znamenají méně přenosů a menší buffery a celočíselné jednotky mají několikanásobně menší energii na operaci i plochu, takže se jich vejde víc. Bez kvantizace by NPU musela mít float jednotky a 4× větší paměťový provoz.

## 8.6 Heterogenní SoC

*Zdroj:* [Skripta, str. 162](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167)


### 1. Mapování úlohy na jednotky

> **⚡ Rychlá odpověď**
>
> - Řízení, protokoly, OS → **CPU**. Filtrace, FFT, audio → **DSP**.
> - Inference sítě → **NPU**. Obraz a grafika → **GPU** (ISP pro kameru).
> - Rozhoduje charakter výpočtu, real-time požadavky a energie.

**📝 Vysvětlení**

Podle **charakteru výpočtu**: řídicí a sekvenční logika, paralelní data, pevná funkce, real-time požadavky, energie.
- **Řízení, rozhodování, protokoly, OS → CPU** (Cortex-A pro Linux/UI, Cortex-M pro real-time řízení).
- **Filtrace signálu, FFT, audio kodek → DSP** (MAC, nízká latence, deterministický stream).
- **Inference neuronové sítě (rozpoznání obrazu nebo hlasu) → NPU**.
- **Zpracování obrazu a grafika, masivně paralelní operace nad pixely → GPU**, případně ISP pro kameru.

Příklad (chytrá kamera): ISP upraví obraz, NPU detekuje objekty, CPU rozhoduje a komunikuje.

### 2. Pohyb dat jako úzké hrdlo

> **⚡ Rychlá odpověď**
>
> Jednotky počítají rychle, ale data mezi nimi jdou přes **sdílenou paměť a propojení**: latence, omezená šířka pásma, energie DRAM a synchronizace. Pomáhají on-chip buffery, zero-copy a DMA.

**📝 Vysvětlení**

Každá jednotka je ve svém výpočtu velmi rychlá, ale data mezi nimi musí putovat přes **sdílenou paměť a propojení** (DRAM, sběrnice). Přenos stojí čas (latence, omezená šířka pásma), **energii** (přístup do DRAM je dražší než výpočet) a synchronizaci (kopie, koherence cache, předání vlastnictví).

Jakmile je výpočetních jednotek dost, celkový výkon určuje, **jak rychle a úsporně lze data dopravit** mezi nimi. Proto se používají sdílené on-chip buffery, zero-copy, DMA a fúze kroků zpracování.

### 3. Programovací model „CPU jako dirigent“

> **⚡ Rychlá odpověď**
>
> CPU nepočítá, ale **koordinuje**: připraví data a deskriptor, spustí akcelerátor, dělá jinou práci nebo spí a po přerušení převezme výsledek a spustí další krok.

**📝 Vysvětlení**

CPU nedělá těžké výpočty samo, ale **řídí a koordinuje** akcelerátory:
1. připraví data a popis úlohy (deskriptor) v paměti,
2. akcelerátor (DMA, NPU, DSP, GPU) **spustí** přes registry nebo frontu příkazů,
3. zatímco akcelerátor pracuje, CPU dělá jinou práci nebo spí,
4. dokončení se oznámí **přerušením** nebo zprávou (mailbox) a CPU převezme výsledek a spustí další krok.

Je to asynchronní řízení přes fronty, deskriptory a callbacky.

### 4. Izolace (MPU, TrustZone)

> **⚡ Rychlá odpověď**
>
> Paměť sdílí části s různou důvěryhodností; bez izolace chyba nebo útok přepíše cizí data, ukradne klíče nebo ovládne zařízení. **MPU** omezí přístupy úlohy, **TrustZone** oddělí zabezpečený svět od nezabezpečeného.

**📝 Vysvětlení**

V heterogenním SoC sdílí paměť a periferie mnoho jader a akcelerátorů s různou úrovní důvěryhodnosti a kritičnosti (real-time řízení vs. síťový stack vs. aplikace třetích stran).

**Bez izolace:** chyba (přetečení bufferu, divoký ukazatel) nebo **útok** v jedné části může **přepsat data nebo kód jiné části**: zhroutit real-time řízení, ukrást klíče nebo převzít kontrolu nad celým zařízením (eskalace).

**MPU** omezuje, ke které paměti smí úloha nebo jádro přistupovat. **TrustZone** odděluje zabezpečený svět (klíče, kryptografie, bootloader) od nezabezpečeného, a to i pro periferie a DMA (u masterů je nutná také izolace DMA přes MPU nebo SAU a firewall).
