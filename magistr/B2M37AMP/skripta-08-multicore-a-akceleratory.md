# Skripta 8: Multicore a specializovaný hardware

Otázky jsou kontrolní otázky ze skript [[1, s. 164]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=169), [[1, s. 165]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=170), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Dennardovo škálování** skončilo kolem 2005: $P \approx C V^2 f$, napětí už nejde snižovat, takt narazil na výkonovou zeď [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9). Mooreův zákon (počet tranzistorů) zhruba platí dál [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8).
> - **Paralelismus:** ILP (hardware), DLP (SIMD, GPU), TLP (víc jader) [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16).
> - **Amdahl:** $S = \frac{1}{(1-p) + p/N}$, strop $\frac{1}{1-p}$; pro $p = 0{,}9$ nejvýš 10× [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19). **Gustafson:** $S = (1-p) + pN$ pro rostoucí úlohu [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21).
> - **SMP:** jeden OS, rovnocenná jádra, koherentní paměť. **AMP:** každé jádro vlastní firmware (STM32H7 M7 + M4). **big.LITTLE:** stejná ISA, různý výkon [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=27), [[9, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=30), [[9, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=31).
> - **Koherence:** MESI. **False sharing:** nezávislé proměnné na jednom řádku cache [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=34), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37).
> - **Synchronizace:** LDREX/STREX, spinlock, mutex, bariéry DMB/DSB/ISB, mailbox (HSEM) [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38), [[9, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=39), [[9, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=40).
> - **Efektivita:** CPU < DSP < GPU < FPGA < ASIC, pružnost opačně. Čtení z DRAM stojí řádově víc energie než výpočet [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=45), [[9, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=50).
> - **NPU:** přes 90 % inference je MAC, systolické pole $N \times N$ udělá $N^2$ MAC za takt a šetří pohyb dat, int8 [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57).

---

## 8.1 Konec škálování jednoho jádra

### 1. Mooreův zákon vs. Dennardovo škálování

> **⚡ Rychlá odpověď**
>
> - **Moore:** počet tranzistorů se zdvojnásobí asi každé 2 roky, zatím platí [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8).
> - **Dennard:** při zmenšení klesá i napětí a proud, hustota výkonu je konstantní. Skončilo kolem **2005** (prahové napětí, svody) [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8).
> - **Důsledek:** power wall, takt stojí a výkon roste paralelismem a specializací [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9), [[9, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=13).

**📝 Vysvětlení**

- **Mooreův zákon:** počet tranzistorů na čipu se zdvojnásobí přibližně každé 2 roky. Pomalu stále (s obtížemi) platí [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8).
- **Dennardovo škálování:** při zmenšení tranzistorů se úměrně sníží napětí i proud, takže **hustota výkonu zůstává konstantní**. Menší tranzistory mohou běžet rychleji bez růstu spotřeby na plochu [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8).

Dennardovo škálování **skončilo kolem roku 2005**. Napětí nelze dál snižovat, protože tranzistor by přestal spolehlivě spínat [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158) a prudce rostou svodové proudy [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8). Výsledkem je **výkonová zeď**: tranzistorů přibývá, ale nelze je všechny současně napájet a chladit (dark silicon) [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10). Takt se zastavil na 3–5 GHz [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9) a výkon se získává **více jádry** a **specializací** [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=13).

### 2. Proč nelze libovolně zvyšovat takt ($P \approx C V^2 f$)

> **⚡ Rychlá odpověď**
>
> Vyšší $f$ vyžaduje i vyšší $V$ [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9), takže při $V \sim f$ je $P \sim f^3$: dvojnásobný takt znamená asi osminásobný příkon *[vlastní výpočet podle* [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9)*]* a teplo nelze odvést [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159). Dvě pomalejší jádra dají teoreticky stejný výkon za zlomek energie *[vlastní úvaha]*.

**📝 Vysvětlení**

Dynamický výkon je [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9):

$$P \approx C \cdot V^2 \cdot f$$

- $P$: příkon (W)
- $C$: spínaná kapacita (F)
- $V$: napájecí napětí (V)
- $f$: takt (Hz)

Vyšší takt obvykle vyžaduje i **vyšší napětí** [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9). Když napětí roste stejně jako takt ($V \sim f$):

$$P \sim f^2 \cdot f = f^3$$

Dvojnásobný takt pak znamená:

$$2^3 = 8$$

**Výsledek: asi osminásobný příkon** *[vlastní výpočet podle* [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9)*]*. Celý se mění na teplo, takže by se čip přehřál, nebo by vyčerpal baterii [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159).

Naopak dvě jádra na poloviční frekvenci a nižším napětí dají teoreticky stejný výkon za zlomek energie *[vlastní úvaha podle* [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159)*]*. Víc jader je proto jednou ze dvou cest dál [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=13).

### 3. Proč nepomohlo zvyšovat ILP

> **⚡ Rychlá odpověď**
>
> Běžný kód má omezené množství nezávislých instrukcí. Hledání dalšího ILP znamená rychle rostoucí složitost a spotřebu za stále menší zisk [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10), takže se tranzistory lépe využijí v dalších jádrech a akcelerátorech [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=13).

**📝 Vysvětlení**

Paralelismus na úrovni instrukcí (superskalarita, běh mimo pořadí, spekulace) narazil na **meze** [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10):
- běžný kód má omezené množství nezávislosti [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10), brání datové závislosti a skoky [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142),
- hardware na jeho hledání (spekulace, přeskupovací logika) **rychle roste** ve složitosti a spotřebě, ale přináší stále menší zisk [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10),
- chybná spekulace zahodí hotovou práci [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18), a tím plýtvá energií *[vlastní úvaha]*.

Část čipu navíc musí zůstat vypnutá, aby se vešel do výkonového rozpočtu (dark silicon). Tranzistory je proto lepší dát dalším jádrům nebo akcelerátorům [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10), [[9, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=13).

### 4. Pohyb dat jako hlavní cena

> **⚡ Rychlá odpověď**
>
> Sčítání stojí ~0,1 pJ, SRAM ~5 pJ, externí DRAM ~640 pJ [[9, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=11), takže energii i výkon určuje přesun dat [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=11). V embedded o to víc: baterie a pasivní chlazení [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=12).

**📝 Vysvětlení**

Samotná aritmetická operace je dnes levná, kdežto **přesun dat** stojí řádově víc energie a času [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=11). 32bitové sčítání stojí 0,1 pJ, čtení slova z malé SRAM 5 pJ a z externí DRAM 640 pJ, tedy **6400×** víc než sčítání (technologie 45 nm) [[9, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=11). Výkon i energii proto určuje, kolikrát a odkud se data čtou [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=11).

V **embedded** je to ještě naléhavější: energie z **baterie** je zásadní omezení, chlazení je pasivní a čip musí být malý a levný; výkon se měří v operacích na watt [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[9, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=12). Algoritmy a akcelerátory se proto navrhují tak, aby **minimalizovaly přesuny**: data a mezivýsledky držet na čipu, používat je opakovaně, kvantizovat [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57), [[9, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=59).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 153]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=158), [[1, s. 154]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=159), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=8), [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9), [[9, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=10), [[9, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=11), [[9, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=12), [[9, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=13), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57), [[9, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=59)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 8.2 Paralelismus: principy a meze

### 1. ILP, DLP, TLP

> **⚡ Rychlá odpověď**
>
> - **ILP:** instrukce jednoho vlákna, zajišťuje hardware (a kompilátor) [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16).
> - **DLP:** stejná operace nad mnoha daty (SIMD, GPU), zajišťuje programátor nebo kompilátor [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16).
> - **TLP:** vlákna na více jádrech, zajišťuje programátor a OS [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16).

**📝 Vysvětlení**

- **ILP (Instruction-Level Parallelism):** více nezávislých instrukcí jednoho vlákna současně. Zajišťuje ho **hardware** sám (pipeline, superskalarita, běh mimo pořadí) [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16), kompilátor pomáhá pořadím instrukcí [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142).
- **DLP (Data-Level Parallelism):** stejná operace nad mnoha daty (SIMD, vektory, GPU). Musí ho vyjádřit **programátor** [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16), např. intrinsic `__SMLAD` [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=57).
- **TLP (Thread-Level Parallelism):** nezávislá vlákna nebo úlohy na více jádrech. Vyjádří je **programátor** [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16), na jádra je rozdělí plánovač OS [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=28).

### 2. Amdahlův zákon pro $p = 0{,}9$

> **⚡ Rychlá odpověď**
>
> $S(N) = \dfrac{1}{(1-p) + p/N}$, kde $p$ je podíl, který lze počítat souběžně, a $N$ počet jader [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19).
>
> - $N \to \infty$: člen $p/N$ zmizí, $S_{max} = \dfrac{1}{1-0{,}9} = 10$ [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19)
> - $N = 8$: $S = \dfrac{1}{0{,}1 + 0{,}9/8} \approx 4{,}7$ [[9, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19)
>
> I s nekonečným počtem jader je zrychlení nejvýše **10×**, protože sériových 10 % zůstává [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=18).

**📝 Vysvětlení**

![Zrychlení podle Amdahla pro p = 0,9](magistr/B2M37AMP/img/s08-amdahl.svg)

*Vlastní obrázek podle* [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19)*.*

### 3. Gustafsonův pohled

> **⚡ Rychlá odpověď**
>
> Amdahl má **pevnou úlohu**, Gustafson **úlohu rostoucí s počtem jader** za stejný čas: $S(N) = (1-p) + pN$, téměř lineárně [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21). Platí tam, kde roste objem dat, např. vyšší rozlišení obrazu [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21).

**📝 Vysvětlení**

Amdahl předpokládá **pevnou velikost úlohy**. Gustafson říká, že s více jádry obvykle řešíme **větší úlohu** za stejný čas: paralelní práce roste s objemem dat, sériová část ne [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21). Pak $S(N) = (1-p) + pN$ a zrychlení roste **téměř lineárně**; např. 4 jádra a 10 % sériového času dají $0{,}1 + 0{,}9 \cdot 4 = 3{,}7$ [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21).

Platí pro **velké, datově nezávislé úlohy**: obraz, signál, neuronové sítě [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161). Ve vestavném systému je velikost úlohy často daná (perioda regulace, délka bloku vzorků), tam platí spíš Amdahlův pohled [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21).

### 4. Proč skutečné zrychlení zaostává

> **⚡ Rychlá odpověď**
>
> - **synchronizace** (zámky, bariéry, čekání), [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=22)
> - **komunikace a sdílení dat**, tedy drahý pohyb dat [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=22) (koherence cache, false sharing [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=36), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37)),
> - **nevyváženost zátěže** (některá jádra dřív skončí a čekají), [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=22)
> - **režie** vytváření a přepínání vláken *[vlastní úvaha]*,
> - soupeření o sdílené zdroje (paměť, sběrnice, cache) [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=22).

### 5. Granularita

> **⚡ Rychlá odpověď**
>
> Granularita je **velikost úloh** (množství výpočtu) mezi body synchronizace nebo komunikace [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=23).
> - **Jemná:** mnoho malých úloh. Dobré vyvážení zátěže a paralelismus, ale velká **režie** synchronizace a komunikace vůči výpočtu [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=23).
> - **Hrubá:** málo velkých úloh. Malá režie, ale horší vyvážení a méně využitelného paralelismu [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=23).
>
> Kompromis tedy leží mezi **režií a vyvážením zátěže**: kusy dost velké, aby se režie vyplatila, a dost malé, aby žádné jádro nezůstalo nevyužité [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=23).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 155]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160), [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=57)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=16), [[9, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=18), [[9, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=19), [[9, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=21), [[9, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=22), [[9, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=23), [[9, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=28), [[9, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=36), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 8.3 Multicore v embedded

### 1. SMP vs. AMP

> **⚡ Rychlá odpověď**
>
> - **SMP:** jeden OS plánuje vlákna na stejná jádra se sdílenou koherentní pamětí (Linux, Cortex-A); automatické vyvážení zátěže [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=27), [[9, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=28).
> - **AMP:** každé jádro má vlastní SW a komunikuje přes sdílenou paměť a mailbox (STM32H7 M7 + M4); determinismus a izolace [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=27), [[9, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=29), [[9, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=30).

**📝 Vysvětlení**

| | SMP (symetrický) | AMP (asymetrický) |
|---|---|---|
| Řízení | **jeden OS** plánuje vlákna na všechna (stejná) jádra | **každé jádro vlastní SW** (RTOS, bare-metal, Linux) |
| Paměť | sdílená, koherentní cache | oddělené oblasti + sdílený buffer a mailbox (IPC) |
| Použití | výkonné aplikační procesory (Linux, Cortex-A) | embedded: jádro pro reálný čas + aplikační jádro, např. STM32H7 (M7 + M4) |

AMP dává izolaci a předvídatelnost části pro reálný čas [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=29), ale paměť se spravuje ručně [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[9, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=27). SMP je pohodlné, vlákna na jádra rozděluje plánovač, vyžaduje však koherentní cache [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=28).

### 2. Koherence cache (MESI)

> **⚡ Rychlá odpověď**
>
> Řádek cache je **Modified, Exclusive, Shared, nebo Invalid** a cache sledují sběrnici. Před zápisem do sdíleného řádku se kopie ostatních **invalidují**; další čtenář dostane aktuální data od vlastníka [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=34), [[9, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=35).

**📝 Vysvětlení**

![Stavy řádku MESI při zápisu a čtení](magistr/B2M37AMP/img/s08-mesi.svg)

*Vlastní obrázek podle* [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=34)*.*

Každý řádek cache má stav: **Modified** (jen tady, změněný, paměť je zastaralá), **Exclusive** (jen tady, shodný s pamětí), **Shared** (i jinde, shodný s pamětí) nebo **Invalid**. Řadiče cache **odposlouchávají (snooping)** sběrnici nebo používají adresář [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=34), [[9, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=35).

Když jádro chce **zapsat** do řádku ve stavu S, pošle **invalidaci** ostatním cache. Jejich kopie přejdou do I a zapisující má řádek v M. Když jiné jádro pak čte, vlastník řádek nejprve zapíše zpět, takže se zastaralá hodnota nepřečte [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=35), [[9, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=36).

### 3. False sharing

> **⚡ Rychlá odpověď**
>
> Dvě jádra zapisují **různé proměnné ve stejném řádku cache**, a ten se mezi nimi přehazuje [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37). **Prevence:** proměnné zarovnat na samostatné řádky, `alignas(32)` u Cortex-M7, 64 B u výkonných procesorů [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37).

**📝 Vysvětlení**

![Dvě proměnné v jednom řádku cache a jejich oddělení](magistr/B2M37AMP/img/s08-false-sharing.svg)

*Vlastní obrázek podle* [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37)*.*

Dvě jádra zapisují do **různých proměnných**, které ale leží ve **stejném řádku cache**. Koherence pracuje po řádcích, takže každý zápis invaliduje řádek u druhého jádra a řádek se přehazuje mezi cache (ping-pong). Výkon dramaticky klesá, i když data logicky sdílená nejsou [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37).

**Prevence:** proměnné různých jader **zarovnat na samostatné řádky cache** (`alignas`), řádek má u Cortex-M7 32 B, u výkonných procesorů 64 B [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37). Pomůže i akumulovat lokálně a zapsat jednou *[vlastní úvaha]*.

### 4. LDREX/STREX

> **⚡ Rychlá odpověď**
>
> `LDREX` přečte hodnotu a označí adresu, `STREX` zapíše jen pokud mezitím nikdo nezasáhl (0 = úspěch). Selže po zápisu jiného jádra nebo po přerušení či přepnutí kontextu; celá sekvence se pak opakuje [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38).

**📝 Vysvětlení**

```
; načti a označ adresu (exkluzivní monitor)
retry: LDREX R1, [R0]
       ADD   R1, R1, #1
       ; ulož jen pokud monitor stále platí; R2
       ; = 0 OK, 1 selhání
       STREX R2, R1, [R0]
       CMP   R2, #0
       BNE   retry         ; selhalo → opakuj
```

`LDREX` nastaví exkluzivní monitor pro adresu. `STREX` zápis **provede jen tehdy**, když od `LDREX` nikdo jiný na adresu nezapsal a monitor nebyl zrušen. Vrací úspěch nebo neúspěch [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38).

**Selhat může**, když mezitím zapsalo jiné jádro (jen u paměti s globálním monitorem; STM32H745/H747 ho nemá, proto používá HSEM), nastala **výjimka nebo přepnutí kontextu**, nebo se provedlo `CLREX` [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38). Pak se celá sekvence opakuje [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38). Zápis z DMA lokální monitor jádra nehlídá *[vlastní úvaha]*.

### 5. Paměťová bariéra v paralelním kódu

> **⚡ Rychlá odpověď**
>
> Procesor i kompilátor mohou přeuspořádat přístupy, takže jiné jádro uvidí příznak `ready` dřív než data. **`DMB`** zaručí, že operace před ní budou viditelné dřív než operace po ní [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=39).

**📝 Vysvětlení**

Jádro, vyrovnávací paměti zápisů a sběrnice **mění pořadí** přístupů kvůli výkonu. Druhé jádro pak může vidět zápisy v jiném pořadí, než v jakém je první provedlo [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=39). Klasicky: producent zapíše data a pak příznak `ready = 1`, ale konzument vidí `ready` dřív než data *[vlastní úvaha]*. Přeskupovat smí i kompilátor [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58).

**Bariéra** `DMB` vynutí pořadí přístupů před ní a za ní, `DSB` navíc pozastaví vykonávání, dokud se přístupy nedokončí [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=39), a `ISB` zajistí, že další instrukce poběží už s novým nastavením [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18). Je nutná při předávání dat mezi jádry [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=39) nebo s DMA [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 156]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=161), [[1, s. 157]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=162), [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=27), [[9, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=28), [[9, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=29), [[9, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=30), [[9, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=34), [[9, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=35), [[9, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=36), [[9, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=37), [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38), [[9, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=39)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 8.4 Specializovaný hardware

### 1. Proč obecné jádro spotřebuje víc energie

> **⚡ Rychlá odpověď**
>
> U obecného jádra spotřebuje většinu energie **režie univerzálnosti** (načtení, dekódování, registry, predikce), aritmetika je jen zlomek. Specializovaná jednotka má datový tok pevně zapojený a dává desítky až stovky násobků výkonu na watt [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44).

**📝 Vysvětlení**

U obecného CPU tvoří samotná aritmetika jen **malý zlomek energie** instrukce: sčítání stojí asi 0,1 pJ, celá instrukce řádově desítky pJ [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44). Většinu spotřebuje **režie univerzálnosti** [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44):
- fetch a decode instrukce z paměti, [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44)
- čtení a zápis registrového pole, [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44)
- řízení pipeline, predikce, cache, plánování [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44).

Specializovaná jednotka má operaci **pevně zapojenou**, režii instrukcí odstraní a pro danou úlohu dá desítky až stovky násobků výkonu na watt [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44).

### 2. CPU, DSP, GPU, FPGA, ASIC: flexibilita vs. efektivita

> **⚡ Rychlá odpověď**
>
> **CPU → DSP → GPU → FPGA → ASIC**: od nejflexibilnějšího k nejefektivnějšímu [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=45).

**📝 Vysvětlení**

Od **nejflexibilnějšího a nejméně efektivního** po **nejméně flexibilní a nejefektivnější** [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=45):

**CPU → DSP → GPU → FPGA → ASIC**

- **CPU:** cokoli, sekvenční řízení [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=45).
- **DSP:** optimalizované MAC, smyčky, adresování pro signály [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=46).
- **GPU:** masivně paralelní datové výpočty (SIMT) [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=47).
- **FPGA:** přeprogramovatelný hardware, vlastní datová cesta [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=49).
- **ASIC:** pevná funkce v křemíku (kodeky, kryptografie, NPU), maximální efektivita, nulová flexibilita [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=45), [[9, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=48); návrh se vyplatí až ve velké sérii [[9, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=49).

### 3. DSP „rozpuštěné do jádra“ Cortex-M4

> **⚡ Rychlá odpověď**
>
> M4 nemá samostatný DSP čip, schopnosti jsou **přímo v instrukční sadě**: `SMLAD` (dvě MAC), `SSAT` a `QADD` (saturace) [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=46). DSP a řídicí kód jsou jeden program bez přesouvání dat *[vlastní úvaha]*.

**📝 Vysvětlení**

M4 nemá zvláštní DSP čip. DSP schopnosti jsou **přímo v instrukční sadě jádra**, specializace tedy nemusí být samostatná jednotka [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=46):
- **MAC v jednom taktu** (`MLA`) [[8, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=46),
- **SIMD nad 8/16bitovými daty** v jednom 32bitovém registru (`SMLAD` = dvě 16b MAC najednou, `QADD8`), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=41), [[8, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=57)
- **saturační aritmetika** (`QADD`, `SSAT`), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=58)
- jednotka **FPU** [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32).

Program je jeden proud instrukcí, bez komunikace mezi procesory a přesouvání dat *[vlastní úvaha]*. Hotové filtry a FFT dodává knihovna CMSIS-DSP [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[9, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=46).

### 4. Pevná funkce vs. FPGA

> **⚡ Rychlá odpověď**
>
> - **Pevná funkce:** stabilní standard (AES, CRC, USB), velké série, minimální spotřeba a cena za kus [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=48).
> - **FPGA:** malé série, prototypy, měnící se funkce, vlastní paralelní logika s tvrdým časováním [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=49).

**📝 Vysvětlení**

- **Pevná funkce (HW blok, ASIC):** úloha je **stálá a častá** (AES, video kodek, CRC). Dává maximální efektivitu, ale nulovou flexibilitu [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=48); vlastní ASIC vyžaduje velký objem výroby [[9, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=49).
- **FPGA:** **malé série**, vyvíjející se standardy a velmi paralelní pevné zpracování, pro které neexistuje hotový blok. Cenou je nižší takt než ASIC, vyšší spotřeba, vyšší cena za kus a náročný návrh v HDL [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=49).

### 5. Akcelerátory a přístupy do paměti

> **⚡ Rychlá odpověď**
>
> Čtení z DRAM stojí asi 200× víc energie než jeden MAC [[9, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=50) a propustnost paměti omezuje, kolik jednotek lze živit [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=58). Akcelerátor proto **maximalizuje znovupoužití dat** na čipu [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=59).

**📝 Vysvětlení**

Spočítat něco je levné, dostat k tomu data drahé [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=50). Proti jedné operaci MAC stojí čtení ze SRAM na čipu asi 6× a z externí DRAM asi 200× víc energie [[9, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=50) (skripta uvádějí 5–50× a 200–1000× [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165)). Propustnost paměti navíc omezuje, kolik jednotek MAC se skutečně využije [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=58).

Efektivní akcelerátor proto **maximalizuje znovupoužití dat**: drží váhy a mezivýsledky na čipu a každý bajt použije vícekrát [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=59). Metrikou je **aritmetická intenzita** (operace na bajt načtený z paměti) [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=58).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32), [[8, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=41), [[8, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=46), [[8, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=57), [[8, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=58)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44), [[9, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=45), [[9, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=46), [[9, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=47), [[9, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=48), [[9, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=49), [[9, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=50), [[9, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=58), [[9, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=59)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 8.5 AI akcelerátory (NPU)

### 1. Základní operace inference

> **⚡ Rychlá odpověď**
>
> **MAC:** $y = \sum w_i x_i + b$ (násobení matic, konvoluce). Vhodná, protože jde o jedinou opakovanou operaci s předvídatelným tokem dat, masivně paralelní a s velkým znovupoužitím vah a aktivací [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53).

**📝 Vysvětlení**

Inference neuronové sítě je z více než 90 % maticové násobení a konvoluce a obojí se rozpadá na **MAC (multiply-accumulate)**: $y = \sum w_i x_i + b$, následované jednoduchou nelineární funkcí [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53).

Je to vhodné pro specializaci, protože jde o **jedinou opakovanou operaci** s **pravidelným a předvídatelným tokem dat** (málo větvení) a velkým datovým paralelismem [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53). Jednou načtenou váhu lze použít pro mnoho operací, takže stačí pole MAC jednotek s malým počtem čtení z paměti [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=55), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56).

### 2. CPU a GPU pro inferenci na okraji

> **⚡ Rychlá odpověď**
>
> - **CPU:** málo MAC jednotek a režie instrukcí na každou operaci [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=54).
> - **GPU:** paralelismus zvládne, ale je univerzální a energeticky náročná; pro baterii předimenzovaná [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=54).

**📝 Vysvětlení**

- **CPU:** málo paralelních MAC jednotek a velká režie instrukcí (fetch, decode) na každou operaci, takže je pomalé a energeticky neefektivní [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=54).
- **GPU:** paralelismus využije, ale je univerzální, optimalizovaná na **propustnost, ne na latenci** jednoho výsledku [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=47), a **energeticky náročná**, takže pro bateriové zařízení předimenzovaná [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=54). Obě jednotky navíc opakovaně načítají váhy a aktivace z paměti, a tím narážejí na cenu pohybu dat [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=54).

### 3. Systolické pole a weight-stationary

> **⚡ Rychlá odpověď**
>
> **Systolické pole** je mřížka MAC buněk, které si data předávají sousedům, takže jednou načtená data se použijí mnohokrát. **Weight-stationary:** váhy zůstávají v buňkách a protékají jen aktivace, takže se váhy nečtou opakovaně z paměti [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=55), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56).

**📝 Vysvětlení**

![Systolické pole s vahami v buňkách](magistr/B2M37AMP/img/s08-systolic.svg)

*Vlastní obrázek podle* [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=55)*.*

**Systolické pole** je mřížka jednoduchých MAC buněk, kterou data protékají v rytmu hodin: vstupy zleva, mezisoučty shora dolů. Každá buňka předává data jen sousedům, takže není potřeba dlouhá sběrnice, a pole $N \times N$ udělá $N^2$ operací MAC za takt [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=55), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56). Příkladem je Google TPU [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56).

**Weight-stationary:** **váha se nahraje do buňky jednou a zůstane tam**, polem protékají jen vstupy. Jedno načtení váhy tak poslouží mnoha operacím MAC a z paměti se čte málo [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=55), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56).

### 4. Kvantizace na int8

> **⚡ Rychlá odpověď**
>
> - **Získá:** 4× menší váhy i přenosy, mnohem levnější MAC [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57).
> - **Ztratí:** trochu přesnosti, obvykle méně než 1 % při dobré kalibraci [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57).

**📝 Vysvětlení**

**Získá:**
- **4× menší model** (32 b float → 8 b) a méně paměti, [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57)
- **4× méně dat z paměti**, která je úzkým hrdlem [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57),
- **levnější MAC jednotky**: násobení int8 stojí asi 0,2 pJ proti 3,7 pJ u float32 [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57), úspora je i v ploše křemíku [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166),
- možnost běhu na MCU s knihovnou CMSIS-NN, která na Cortex-M4 používá `SMLAD` [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57).

**Ztratí:** **přesnost**, ale jen málo, je-li kvantizace rozumná [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166); obvykle méně než 1 % při kalibraci na reprezentativních datech [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57). Menší je i rozsah hodnot, výsledek se musí převést zpět na int8 se saturací [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57).

### 5. Proč je NPU řádově úspornější; role kvantizace

> **⚡ Rychlá odpověď**
>
> NPU nemá režii instrukcí, počítá v masivně paralelním poli MAC a **minimalizuje pohyb dat** [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56). Kvantizace zmenší přenosy i energii na operaci [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57).

**📝 Vysvětlení**

NPU odstraňuje režii univerzálnosti (žádné načtení a dekódování na každou MAC), má **masivně paralelní pole MAC** a hlavně **minimalizuje pohyb dat**: usazené váhy, lokální komunikace, málo přístupů do DRAM [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56). Specializace tak dává desítky až stovky násobků výkonu na watt [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44).

**Kvantizace** to násobí: čtyřikrát menší data znamenají méně přenosů a násobení int8 stojí zlomek energie proti float32 [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57). Proto mají NPU jednotky MAC pro int8, float je v embedded inferenci spíš výjimka [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=44), [[9, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=47), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53), [[9, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=54), [[9, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=55), [[9, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=56), [[9, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=57)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 8.6 Heterogenní SoC

### 1. Mapování úlohy na jednotky

> **⚡ Rychlá odpověď**
>
> - Řízení, protokoly, OS → **CPU**. Filtrace, FFT, audio → **DSP** [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).
> - Inference sítě → **NPU**. Obraz a grafika → **GPU**. Video kodek a AES → **pevná funkce** [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).
> - Rozhoduje, která jednotka úlohu zvládne **za nejméně energie** [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).

**📝 Vysvětlení**

Pro každou část úlohy se vybere jednotka, která ji zvládne s nejmenší spotřebou energie [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).
- **Řízení, rozhodování, protokoly, OS → CPU** (Cortex-A pro Linux/UI, Cortex-M pro real-time řízení) [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).
- **Filtrace signálu, FFT, regulace → DSP**, nebo CPU s instrukcemi DSP [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).
- **Inference neuronové sítě (rozpoznání obrazu nebo hlasu) → NPU** [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65).
- **Paralelní obraz a grafika → GPU** [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65), předzpracování ze snímače kamery → ISP [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=48).

Příklad (chytrá kamera): ISP upraví obraz, NPU detekuje objekty, CPU rozhoduje a komunikuje *[vlastní úvaha podle* [[9, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=64), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65)*]*.

### 2. Pohyb dat jako úzké hrdlo

> **⚡ Rychlá odpověď**
>
> Jednotky počítají rychle, ale data mezi nimi jdou přes **sdílenou paměť**; každý přesun stojí čas i energii [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=66). Pomáhá omezit kopie a přenášet přes DMA [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=66).

**📝 Vysvětlení**

Když je výpočetních jednotek dost, limit se přesune na pohyb dat mezi nimi: ze senzoru přes DMA do bufferu, odtud do NPU a výsledek k CPU. Každý přesun přes paměť stojí **energii i čas** a řeší se u něj koherence a vlastnictví bufferu [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=66).

Návrh heterogenního systému je proto z velké části **návrh datového toku**: kdo kam zapisuje, kdo vlastní buffer a jak omezit kopie [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=66).

### 3. Programovací model „CPU jako dirigent“

> **⚡ Rychlá odpověď**
>
> CPU nepočítá, ale **koordinuje**: připraví data a deskriptor, spustí akcelerátor, dělá jinou práci nebo spí a po přerušení převezme výsledek a spustí další krok [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67).

**📝 Vysvětlení**

CPU těžké výpočty samo nedělá, ale **řídí a koordinuje** akcelerátory [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67):
1. připraví data a popis úlohy (deskriptor) v paměti, [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67)
2. akcelerátor (DMA, NPU, DSP, GPU) **spustí** přes registry nebo frontu příkazů, [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67)
3. zatímco akcelerátor pracuje, CPU dělá jinou práci nebo spí, [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67)
4. dokončení se oznámí **přerušením** nebo zprávou (mailbox) a CPU převezme výsledek a spustí další krok [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67).

Je to stejný vzor jako u DMA (nastav, spusť, dělej něco jiného, zpracuj přerušení), jen „periferií“ je celá výpočetní jednotka [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67).

### 4. Izolace (MPU, TrustZone)

> **⚡ Rychlá odpověď**
>
> Paměť sdílí víc jader a akcelerátorů; bez izolace se chyba nebo útok z jedné části rozšíří do druhé. **MPU** omezí přístupy úlohy, **TrustZone** oddělí zabezpečený svět od nezabezpečeného [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=68).

**📝 Vysvětlení**

V heterogenním SoC sdílí paměť víc jader a akcelerátorů [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=68) s různou kritičností, např. regulace v reálném čase vedle síťové aplikace [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=41). Heterogenita zvyšuje výkon, ale i počet cest, kudy se může chyba nebo útok šířit [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=68).

**Bez izolace** může chyba nebo **útok** v jedné části **poškodit data jiné části** [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168): zhroutit regulaci [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=41) nebo se dostat ke klíčům *[vlastní úvaha]*.

**MPU** nebo MMU zpřístupní každému jádru a úloze jen jeho část paměti. **TrustZone** odděluje zabezpečený svět (klíče, kryptografie) od nezabezpečeného a firewally na sběrnici brání akcelerátoru v přístupu do nepovolených oblastí [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=68).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[1, s. 159]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=164), [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=41), [[9, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=48), [[9, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=64), [[9, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=65), [[9, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=66), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67), [[9, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=68)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
