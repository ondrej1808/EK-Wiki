# Skripta 9: RTOS: souběžnost, plánování a vlastnictví zdrojů

Otázky jsou kontrolní otázky ze skript [[1, s. 180]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=185), [[1, s. 181]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=186), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Real-time = včas, ne rychle.** Hard: zmeškání je selhání. Soft: zhorší se kvalita. Rozhoduje nejhorší případ (WCET) [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9).
> - **Úloha:** $C$ (doba běhu), $T$ (perioda), $D$ (termín), $\varphi$ (posun) [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173). $U = \sum C_i/T_i \le 1$ je nutná podmínka [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174).
> - **RMS:** kratší perioda = vyšší priorita. Postačující mez $U \le n(2^{1/n}-1)$: 1; 0,828; 0,780; … → 0,693 [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28).
> - **RTA:** $R_i = C_i + \sum_{j \in hp(i)} \lceil R_i/T_j \rceil C_j$, iteruj od $R_i = C_i$, plánovatelné při $R_i \le D_i$. Nutná i postačující [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32).
> - **EDF:** dynamicky nejbližší termín, zvládne $U = 1$ [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), při přetížení se zpoždění může řetězit (dominový efekt) [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=31).
> - **Stavy:** RUNNING, READY, BLOCKED, SUSPENDED. Preemptivní plánovač spouští vždy nejvyšší připravenou prioritu [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).
> - **Synchronizace:** mutex (vlastník, dědění priority), semafor (signál, počet zdrojů), fronta (data), notifikace (nejlevnější signál 1:1). V ISR jen varianty `…FromISR` [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63).
> - **Inverze priority:** H čeká na L a M předběhne L. Řešení: dědění, nebo strop priority. **Uváznutí:** 4 Coffmanovy podmínky, stačí porušit jednu (pořadí zámků) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59).
> - **Cortex-M:** SysTick rozhoduje kdy, PendSV (nejnižší priorita) přepíná: uloží R4–R11 na PSP, vymění PSP, obnoví. Zbytek uloží hardware [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).

---

## 9.1 Proč RTOS

### 1. „Rychlý“ vs. „real-time“ systém

> **⚡ Rychlá odpověď**
>
> **Rychlý** systém má vysoký průměrný výkon. **Real-time** systém **zaručuje** odezvu do termínu i v nejhorším případě: musí být deterministický a předvídatelný, ne nutně rychlý [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9).

**📝 Vysvětlení**

**Rychlý** systém má vysoký **průměrný** výkon. **Real-time** systém **zaručuje**, že výsledek přijde **včas**, tedy do daného termínu (deadline), i v nejhorším případě. Správnost závisí na hodnotě výsledku **i** na čase jeho doručení [[1, s. 166]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=171), [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9). Real-time systém tedy nemusí být rychlý (termín může být třeba 100 ms), ale musí být **deterministický**.

### 2. Hard a soft real-time

> **⚡ Rychlá odpověď**
>
> - **Hard** (zmeškání = selhání): airbag, řízení motoru nebo ABS [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9).
> - **Soft** (zmeškání = horší kvalita): přehrávání videa nebo audia, aktualizace displeje [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9).

**📝 Vysvětlení**

**Hard** (zmeškání termínu = selhání, škoda, ohrožení):
- **airbag:** opožděné nafouknutí je k ničemu, zmeškaný termín je selhání systému [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9),
- **řízení motoru nebo ABS:** zmeškaný termín je selhání [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9); kolísání okamžiků navíc zhoršuje stabilitu regulace [[10, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=15).

**Soft** (zmeškání = zhoršení kvality, systém funguje dál):
- **přehrávání zvuku nebo videa:** občas vynechaný snímek nikoho neohrozí [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172); slidy řadí snímek videa k firm real-time, opožděný výsledek se zahodí [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9),
- **uživatelské rozhraní, displej:** zpoždění odezvy zhorší kvalitu, ale systém běží dál [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9).

### 3. Nejhorší případ místo průměru

> **⚡ Rychlá odpověď**
>
> Termín se musí stihnout u **každé** instance. Průměr nic nezaručí, protože selhání nastane právě v nejhorším okamžiku [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172). Proto se počítá s **WCET** [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16).

**📝 Vysvětlení**

Plánovatelnost musí zaručit **každou** instanci úlohy [[10, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=25). Průměr říká, že většinou se termín stihne, ale v nejhorším případě (přerušení, nejdelší cesta kódem, výpadek cache) by se zmeškal, což je u hard real-time nepřípustné [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173). Analýza proto používá **WCET** [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16) a nejhorší kombinaci aktivací, kdy se všechny úlohy aktivují současně (kritický okamžik) [[10, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=18).

### 4. Aperiodická vs. sporadická úloha

> **⚡ Rychlá odpověď**
>
> - **Aperiodická:** nepravidelná bez omezení četnosti, garanci nelze dát [[10, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=10), [[10, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=36).
> - **Sporadická:** nepravidelná s **minimálním odstupem**, v analýze se bere jako periodická s periodou rovnou tomuto odstupu [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=36).

**📝 Vysvětlení**

- **Aperiodická:** aktivuje se v nepředvídatelných okamžicích **bez omezení** četnosti (např. povel obsluhy) [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=10).
- **Sporadická:** také reaguje na událost, ale s **garantovaným minimálním odstupem** mezi aktivacemi [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=10), např. tlačítko, u kterého se odstup vynutí v ISR [[10, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=36).

Pro **analýzu** je rozdíl zásadní. Sporadickou úlohu lze v nejhorším případě modelovat jako **periodickou** s periodou = minimální odstup, a tak zahrnout do testu plánovatelnosti [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=36). Aperiodická úloha bez zaručeného odstupu garanci nemá; běží s nejnižší prioritou nebo v rámci rozpočtu periodického serveru [[10, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=36).

### 5. Tři vrstvy souběhu a primitiva RTOS

> **⚡ Rychlá odpověď**
>
> 1. **Plánování (kdo má procesor):** úlohy a priority, **plánovač** (preempce, `vTaskDelay` pro periodu) [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=11).
> 2. **Synchronizace a vzájemné vyloučení (sdílené zdroje):** **mutex** (s děděním priority), kritická sekce [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=11).
> 3. **Komunikace a signalizace (předávání dat a událostí):** **fronta** (queue), **semafor** a **notifikace** úlohy, event group [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=11), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 166]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=171), [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9), [[10, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=10), [[10, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=11), [[10, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16), [[10, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=18), [[10, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=25), [[10, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=36), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 9.2 Úlohy a čas

### 1. Časové parametry periodické úlohy

> **⚡ Rychlá odpověď**
>
> **$C$** = doba běhu (WCET), **$T$** = perioda, **$D$** = relativní termín, **$\varphi$** = posun první aktivace. Instance aktivovaná v $\varphi+kT$ musí spotřebovat $C$ do $\varphi+kT+D$ [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14).
>
> ![Časová osa periodické úlohy s parametry C, T, D a φ](magistr/B2M37AMP/img/s09-cas-ulohy.svg)
>
> *Vlastní obrázek podle* [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14)*.*

**📝 Vysvětlení**

- **$C$:** doba běhu (WCET) jedné instance, [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14)
- **$T$:** perioda, tedy čas mezi aktivacemi, [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14)
- **$D$:** relativní termín (deadline) od aktivace, typicky $D \le T$, často $D = T$, [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14)
- **$\varphi$:** fáze (offset) první aktivace [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14).

Aktivace nastávají v časech $\varphi, \varphi+T, \varphi+2T, \ldots$. Každá instance aktivovaná v $\varphi+kT$ musí doběhnout (spotřebovat $C$) do $\varphi+kT+D$ [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14).

### 2. Proč WCET a ne průměr

> **⚡ Rychlá odpověď**
>
> Hard real-time musí zaručit termín pro **každou** instanci. Kdyby analýza použila průměrnou dobu běhu, delší běh by mohl způsobit zmeškání, které analýza nepředpověděla. **WCET** je horní mez, takže s ní záruka platí [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16).

### 3. Proč je WCET obtížné určit

> **⚡ Rychlá odpověď**
>
> Doba běhu závisí na datech (větvení), výpadcích cache, čekacích taktech paměti a přerušeních [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16). Měření nemusí zachytit maximum, je to jen dolní odhad WCET [[10, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=17).

**📝 Vysvětlení**

- **cesty kódem** závislé na datech (větvení, počet iterací smyček), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16)
- **výpadky cache:** přístup do pomalé paměti trvá mnohem déle než zásah do cache [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173),
- **čekací takty Flash** (STM32F407 při 168 MHz: 5 taktů) [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16) a soupeření o sběrnici s DMA [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109),
- **přerušení a preempce**, které běh protáhnou, [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16)
- konstrukce s neznámou dobou: `malloc`, rekurze, smyčky bez pevné meze [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16).

Měření (DWT `CYCCNT`) pokryje jen projité cesty, naměřené maximum je proto **dolní odhad** WCET [[10, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=17). Statická analýza hledá nejdelší cestu přeloženým kódem s modelem procesoru [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16). V praxi se obojí kombinuje a přidává se rezerva *[vlastní úvaha]*.

### 4. Kdy superloop přestává stačit

> **⚡ Rychlá odpověď**
>
> Když mají úlohy **různé periody a termíny**: dlouhá nebo blokující úloha zdrží všechny ostatní, okamžik startu kolísá a chybí priority [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20).

**📝 Vysvětlení**

Superloop volá úlohy postupně v jedné smyčce, takže odezva = doba oběhu smyčky [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39). S více úlohami s **různými periodami a termíny**:
- úloha s krátkou periodou musí čekat, až doběhne dlouhá úloha (nelze ji přerušit), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20)
- doba oběhu kolísá podle větví, které se právě vykonají (jitter) [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20),
- blokující čekání uprostřed smyčky zastaví všechny úlohy [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20),
- priority jsou dány pořadím ve smyčce a každá jejich změna znamená úpravu struktury smyčky [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20).

### 5. Foreground/background

> **⚡ Rychlá odpověď**
>
> **Foreground** = ISR (rychlá reakce), **background** = hlavní smyčka (zpracování). Řeší rychlou odezvu na událost. Mez: zpracování je dál jedna smyčka bez priorit s latencí celého průchodu [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39).

**📝 Vysvětlení**

**Foreground** = **ISR** (rychlá reakce na události, krátká obsluha, předání dat). **Background** = **hlavní smyčka** (zpracování). Řeší **rychlou odezvu** na události bez čekání na průchod smyčkou [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=19).

**Mez:** pozadí je stále jedna smyčka, takže zpracování má odezvu celého oběhu a priority dané jen pořadím [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39). ISR musí být krátké, jinak zdržují ostatní [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39). Sdílená data mezi ISR a smyčkou vyžadují kritické sekce [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74). S rostoucím počtem úloh s různými termíny vzor přestává stačit [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=14), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=17), [[10, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=19), [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 9.3 Plánovatelnost

### 1. Utilizace a podmínka $U \le 1$

> **⚡ Rychlá odpověď**
>
> $U = \sum C_i/T_i$ je podíl času procesoru, který úlohy potřebují. Při $U > 1$ je nestihne žádný plánovač, proto je $U \le 1$ **nutná** podmínka [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=25). Postačující je jen pro EDF s $D = T$, pro RMS ne [[10, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=31).

**📝 Vysvětlení**

$U = \sum_{i=1}^{n} \dfrac{C_i}{T_i}$ je podíl času procesoru, který úlohy potřebují [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=25).

$U \le 1$ je **nutná podmínka**: pokud $U > 1$, úlohy potřebují víc času, než procesor má, a nelze je stihnout žádným plánovačem [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=25). Pro **EDF** (s $D = T$) je to i podmínka postačující [[10, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=31). Pro pevné priority (RMS) to obecně nestačí [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174).

### 2. Rate-monotonic a Liuova–Laylandova mez

> **⚡ Rychlá odpověď**
>
> **Kratší perioda = vyšší priorita** (statická). Mez: $U \le n(2^{1/n} - 1)$, tedy 1; 0,828; 0,780; … a pro $n \to \infty$ konverguje k $\ln 2 \approx 0{,}693$ [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28).

**📝 Vysvětlení**

**Rate-monotonic (RMS):** úloha s **kratší periodou dostane vyšší prioritu** (statické priority). Pro $D = T$ je to optimální přiřazení pevných priorit [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=27).

**Liuova–Laylandova mez:** sada $n$ úloh je plánovatelná pomocí RMS, pokud $U \le n(2^{1/n} - 1)$. Pro $n=1$: 1, $n=2$: 0,828, $n=3$: 0,780, a pro $n \to \infty$ mez **konverguje k $\ln 2 \approx 0{,}693$** [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28).

### 3. LL test: postačující podmínka; analýza doby odezvy

> **⚡ Rychlá odpověď**
>
> - LL test je **postačující, ne nutný**: nad mezí nelze rozhodnout [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28).
> - **RTA** (nutná i postačující): $R_i = C_i + \sum_{j \in hp(i)} \left\lceil \dfrac{R_i}{T_j} \right\rceil C_j$, iterace od $C_i$, podmínka $R_i \le D_i$ [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32).
> - Strop = **počet aktivací** úlohy $j$ s vyšší prioritou během $R_i$ [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32).

**📝 Vysvětlení**

![Doba odezvy nejnižší úlohy](magistr/B2M37AMP/img/s09-rta.svg)

*Vlastní obrázek podle* [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32)*.*

Liuův–Laylandův test je **postačující, ne nutná podmínka**. Pokud je $U$ pod mezí, sada je jistě plánovatelná. Pokud je nad mezí, **test nerozhodne** [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28). Např. harmonické periody jsou při RMS plánovatelné až do $U=1$ [[10, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=29).

**Analýza doby odezvy (RTA)** spočítá přesnou nejhorší dobu odezvy každé úlohy [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32):

$$R_i = C_i + \sum_{j \in hp(i)} \left\lceil \frac{R_i}{T_j} \right\rceil C_j$$

- $R_i$: nejhorší doba odezvy úlohy $i$
- $C_i$: její vlastní doba běhu
- $hp(i)$: úlohy s vyšší prioritou
- $T_j$, $C_j$: jejich perioda a doba běhu

$R_i$ je na obou stranách, proto se dosazuje opakovaně od $R_i = C_i$, dokud se výsledek nepřestane měnit. Sada je plánovatelná, právě když $R_i \le D_i$ pro všechna $i$ (nutná i postačující podmínka pro pevné priority) [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32).

**Příklad z obrázku:** $(C, T)$ = (1, 4), (2, 6), (3, 12), hledám $R_3$ *[vlastní výpočet]*.

- $R = 3$: $3 + 1\cdot1 + 1\cdot2 = 6$
- $R = 6$: $3 + 2\cdot1 + 1\cdot2 = 7$
- $R = 7$: $3 + 2\cdot1 + 2\cdot2 = 9$
- $R = 9$: $3 + 3\cdot1 + 2\cdot2 = 10$
- $R = 10$: $3 + 3\cdot1 + 2\cdot2 = 10$, už se nemění

**Výsledek:** $R_3 = 10 \le 12$, úloha termín stihne.

**Člen se stropem** $\lceil R_i/T_j \rceil$ je **počet aktivací** úlohy $j$ s vyšší prioritou během intervalu $R_i$ [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32). Každá aktivace přeruší úlohu $i$ a přidá interferenci $C_j$. Zaokrouhluje se nahoru, protože i částečně začatá perioda přinese celou instanci *[vlastní úvaha]*.

### 4. Deadline-monotonic

> **⚡ Rychlá odpověď**
>
> **Kratší relativní termín $D$ = vyšší priorita**; použije se, když $D < T$. Utilizace $C/T$ nezohlední kratší okno $D$, proto se plánovatelnost ověřuje přes **RTA** [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=35).

**📝 Vysvětlení**

**Deadline-monotonic (DM):** vyšší priorita pro **kratší relativní termín $D$**. Použije se, když **$D < T$**, např. výstup regulátoru musí být hotový dřív, než přijde další vzorek [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=35). Pro $D \le T$ je DM optimální přiřazení pevných priorit a pro $D = T$ splývá s RMS [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=35).

Utilizační mez pro $D < T$ neplatí a záruku dá právě **RTA** ($R_i \le D_i$) [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=35). Důvod: utilizace $C/T$ nezohledňuje, že práci je nutné dokončit v kratším okně $D$, takže i úloha s malou utilizací může mít velmi těsný termín *[vlastní úvaha]*.

### 5. $U = 0{,}9$ s RMS

> **⚡ Rychlá odpověď**
>
> $0{,}9 \le 1$, ale je nad LL mezí (pro $n \ge 2$), takže test **nerozhodne**: sada může i nemusí být plánovatelná [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28). Přesně to ověří **analýza doby odezvy** ($R_i \le D_i$ pro každou úlohu) [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32); u harmonických period stačí $U \le 1$ [[10, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=29).

**📝 Vysvětlení**

$U = 0{,}9 \le 1$, takže nutná podmínka je splněná. Ale $0{,}9 > \ln 2 \approx 0{,}69$ (i nad mezí pro malé $n$, např. 0,828 pro $n=2$), takže **LL test nerozhodne**. Sada může, ale nemusí být plánovatelná [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28).

**Přesné ověření:** **analýza doby odezvy** pro každou úlohu (iterace $R_i$ a kontrola $R_i \le D_i$) [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32), [[10, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=33). Rychlejší kontroly: harmonické periody (pak stačí $U \le 1$) nebo hyperbolická mez [[10, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=29). Doplněk je časový průběh od kritického okamžiku, kdy se všechny úlohy aktivují současně [[10, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=34).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=25), [[10, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=27), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28), [[10, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=29), [[10, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=31), [[10, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32), [[10, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=33), [[10, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=34), [[10, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=35)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 9.4 Architektury

### 1. Architektury od nejjednodušší

> **⚡ Rychlá odpověď**
>
> 1. **Superloop:** jednoduchý; latence celé smyčky, bez priorit [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39).
> 2. **Foreground/background:** rychlá reakce; kritické sekce, zpracování bez priorit [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39).
> 3. **Kooperativní:** samostatné úlohy; zaseknutá úloha zablokuje vše [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40).
> 4. **Preemptivní (RTOS):** priority a determinismus; režie, zásobník na úlohu, rizika souběhu [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39).

**📝 Vysvětlení**

1. **Superloop (polling):** **přínos** je jednoduchost. **Cena** je odezva = doba oběhu smyčky, kolísání a chybějící priority [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39).
2. **Foreground/background (přerušení + smyčka):** **přínos** je rychlá reakce na události. **Cena** je zpracování ve smyčce s prioritami danými jen pořadím a nutnost krátkých ISR [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39).
3. **Kooperativní multitasking:** **přínos** je jednoduchost a přepínání jen v předvídatelných bodech. **Cena:** jedna dlouhá nebo zaseknutá úloha zablokuje vše [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40).
4. **Preemptivní multitasking (RTOS):** **přínos** jsou priority a analyzovatelná odezva, nezávislá na úlohách nižší priority [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40). **Cena** je režie přepínání a paměti (zásobník na úlohu), složitost a rizika souběhu [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91).

### 2. Kooperativní vs. preemptivní plánování

> **⚡ Rychlá odpověď**
>
> - **Kooperativní:** úloha se procesoru vzdá sama; latence závisí na nejdelším úseku jiné úlohy, sdílení dat je jednodušší [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40).
> - **Preemptivní:** plánovač procesor odebere, jakmile je připravena vyšší priorita; sdílená data vyžadují ochranu [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40).

**📝 Vysvětlení**

![Kooperativní a preemptivní plánování](magistr/B2M37AMP/img/s09-koop-preempt.svg)

*Vlastní obrázek podle* [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40)*.*

- **Kooperativní:** úloha se procesoru **vzdá sama** (`yield`, blokování). Plánovač ji nemůže přerušit, takže latence vysoké priority závisí na nejdelším úseku jiné úlohy. Je to méně souběhu a jednodušší sdílení dat [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40).
- **Preemptivní:** plánovač **odebere procesor** běžící úloze, jakmile je připravena úloha s vyšší prioritou (po přerušení nebo tiku). Odezva vysokých priorit nezávisí na nižších úlohách, ale sdílená data vyžadují ochranu (mutex, kritická sekce) [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40).

### 3. Úlohy stejné priority

> **⚡ Rychlá odpověď**
>
> Plánovač je střídá **round-robin s časovým kvantem** [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=41). Ve FreeRTOS je kvantum jeden tik (typicky 1 ms) [[10, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=41) a střídání zapíná `configUSE_TIME_SLICING` [[10, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=86). Procesor lze úloze stejné priority předat i dobrovolně voláním `taskYIELD()` [[10, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=42).

### 4. Stavy úlohy a přechody

> **⚡ Rychlá odpověď**
>
> - **Running, Ready, Blocked** (čeká na událost), **Suspended** (`vTaskSuspend`) [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).
> - Ready ↔ Running (výběr / preempce), Running → Blocked (čekání), Blocked → Ready (událost nebo timeout) [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).
> - **Preempci** vyvolá přechod **Blocked → Ready** úlohy s vyšší prioritou, než má běžící [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).

**📝 Vysvětlení**

![Stavy úlohy a přechody mezi nimi](magistr/B2M37AMP/img/s09-stavy.svg)

*Vlastní obrázek podle* [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44)*.*

- **Running:** právě běží (jen jedna na jádro) [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).
- **Ready:** připravena, čeká na procesor [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).
- **Blocked:** čeká na událost (delay, semafor, fronta, mutex), s timeoutem nebo bez [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).
- **Suspended:** explicitně pozastavena (`vTaskSuspend`), nečeká na událost [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).

Přechody [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44):
- Ready → Running (plánovač vybral),
- Running → Ready (preempce nebo yield),
- Running → Blocked (čekání),
- Blocked → Ready (událost nebo timeout),
- jakýkoli stav → Suspended → Ready (resume) [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44).

**Preempci vyvolá přechod Blocked → Ready** úlohy s **vyšší prioritou**, než má běžící úloha [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44). Plánovač pak běžící úlohu přesune Running → Ready a spustí novou. Stejně působí i probuzení ze Suspended *[vlastní úvaha]*.

### 5. Registry při přepnutí kontextu: HW vs. RTOS

> **⚡ Rychlá odpověď**
>
> - **Hardware:** R0–R3, R12, LR, PC, xPSR (caller-saved, nutné při každém přerušení) [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45).
> - **RTOS v PendSV:** R4–R11 a PSP do TCB [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).
> - Důvod: krátká latence přerušení; zbytek je potřeba jen při přepnutí úlohy *[vlastní úvaha podle* [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177)*]*.

**📝 Vysvětlení**

Při vstupu do výjimky (PendSV) **hardware** automaticky uloží na zásobník úlohy (PSP) **R0–R3, R12, LR, PC, xPSR** [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45) (u úlohy s FPU i S0–S15 a FPSCR [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77)). Jsou to caller-saved registry podle AAPCS, takže ISR může být obyčejná funkce v C [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50).

**RTOS** (obsluha PendSV v assembleru) uloží **R4–R11** (u úlohy s FPU i S16–S31 [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77)) a uloží **PSP** do TCB. Pro novou úlohu je obnoví [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).

Hardware tedy ukládá jen to, co potřebuje každé přerušení, a latence zůstává krátká. Registry R4–R11 jsou callee-saved [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32): volaná funkce v C je sama obnoví, ale při přepnutí úlohy se jádro vrací do jiného kontextu, a proto je musí uložit RTOS *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[1, s. 170]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=20), [[10, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=39), [[10, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=40), [[10, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=41), [[10, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=42), [[10, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=44), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76), [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77), [[10, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=86), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 9.5 Synchronizace a komunikace

### 1. Read-modify-write hazard na `count++`

> **⚡ Rychlá odpověď**
>
> `count++` je `LDR` → `ADD` → `STR`. Preempce mezi čtením a zápisem způsobí, že se **jedno zvýšení ztratí** [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49). Kritická sekce pod zámkem [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), nebo krátké maskování přerušení (`taskENTER_CRITICAL()`) [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180) tomu zabrání.

**📝 Vysvětlení**

![Ztracené zvýšení při count++](magistr/B2M37AMP/img/s09-count-soubeh.svg)

*Vlastní obrázek podle* [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49)*.*

`count++` se přeloží na `LDR` → `ADD` → `STR` [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49). Příklad: úloha A načte `count = 5`. Před zápisem ji preemptuje B, která načte 5, zvýší a zapíše 6. A pak dokončí a zapíše také 6. **Jedno zvýšení se ztratilo** (lost update) *[vlastní příklad podle* [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178)*]*.

**Kritická sekce** zajistí, že celá sekvence proběhne nedělitelně vůči ostatním, kdo s `count` pracují. Mezi úlohami ji chrání mutex [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), u několika instrukcí a při sdílení s ISR maskování přerušení (`taskENTER_CRITICAL()`) [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=66). Jedinou proměnnou lze zvýšit i atomicky přes `LDREX`/`STREX` [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49).

### 2. Životní cyklus mutexu se dvěma úlohami

> **⚡ Rychlá odpověď**
>
> 1. A vezme mutex a stane se vlastníkem [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51).
> 2. B ho chce také → **Blocked** [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51); A případně zdědí prioritu B [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).
> 3. A mutex vrátí (smí jen vlastník) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51) a priorita se vrátí na původní [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).
> 4. B přejde do **Ready**, stane se vlastníkem a po dokončení mutex vrátí [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51).

**📝 Vysvětlení**

1. Úloha A si **vezme mutex** (`xSemaphoreTake`), stane se vlastníkem a vstoupí do kritické sekce [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51), [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52).
2. Úloha B (třeba s vyšší prioritou) se pokusí mutex vzít, ale je obsazený, takže B přejde do **Blocked** a zařadí se mezi čekatele [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51). Při dědění priority A dočasně zdědí prioritu B [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).
3. A dokončí práci a **vrátí mutex** (`xSemaphoreGive`). Jen vlastník ho smí vrátit [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51), [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52).
4. Mutex dostane čekající úloha s nejvyšší prioritou: **B přejde do Ready** a stane se vlastníkem [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51). Má-li B vyšší prioritu, hned A preemptuje [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176). A se vrátí na původní prioritu [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).
5. B dokončí a mutex vrátí [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51).

### 3. Inverze priority

> **⚡ Rychlá odpověď**
>
> L drží mutex, H na něj čeká a **M (mutex nepotřebuje) preemptuje L**. L nemůže mutex uvolnit, takže H nepřímo čeká na M a doba blokování je neomezená (Mars Pathfinder) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53).
>
> ![Inverze priority: H čeká na mutex, který drží L, a M nepustí L k procesoru](magistr/B2M37AMP/img/s09-inverze.svg)
>
> *Vlastní obrázek podle* [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53)*.*

**📝 Vysvětlení**

Tři úlohy: **H** (vysoká), **M** (střední), **L** (nízká). L má mutex, H ho potřebuje [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53).

1. L vezme mutex [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53).
2. Aktivuje se H a preemptuje L. H potřebuje mutex, takže se zablokuje (čeká na L) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53).
3. Aktivuje se M (nepotřebuje mutex) a **preemptuje L**, protože má vyšší prioritu [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53).
4. Dokud M běží, L nemůže dokončit a uvolnit mutex, takže **H nepřímo čeká na M**, úlohu s nižší prioritou. Doba blokování H je neomezená (Mars Pathfinder, 1997) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53).

### 4. Dědění priority vs. protokol stropu priority

> **⚡ Rychlá odpověď**
>
> - **Dědění:** reaktivní, vlastník zdědí prioritu až čekající úlohy [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179); uváznutí samo nebrání, blokování až jednou od každé úlohy s nižší prioritou [[10, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=56).
> - **Strop:** proaktivní, vlastník dostane strop mutexu hned při zamčení; brání uváznutí, blokování **nejvýše jednou** o jednu kritickou sekci [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=55), [[10, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=56).

**📝 Vysvětlení**

![Dědění priority a strop priority](magistr/B2M37AMP/img/s09-dedeni.svg)

*Vlastní obrázek podle* [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=56)*.*

| | Dědění priority (PIP) | Strop priority (PCP / ICPP) |
|---|---|---|
| Princip | **reaktivní:** vlastník zdědí prioritu nejvyšší úlohy, která na mutex **čeká** | **proaktivní:** každý mutex má strop = max. priorita úloh, které ho používají; vlastník ji dostane **hned při zamčení** |
| Uváznutí | samo mu **nebrání** (vnořené zámky v opačném pořadí) | **vylučuje** ho |
| Blokování $B_i$ | každá úloha nižší priority může blokovat nejvýše jednou, $B_i$ je **součet** jejich nejdelších kritických sekcí | úloha je blokována **nejvýše jednou**, $B_i$ je **nejdelší jediná** kritická sekce |
| Použití | mutex ve FreeRTOS | OSEK/AUTOSAR OS; strop je nutné znát předem |

Princip obou protokolů je ve skriptech [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), blokování $B_i$ a použití na slidech [[10, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=55), [[10, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=56). Že dědění uváznutí nebrání, plyne z příkladu dvou zámků v opačném pořadí [[10, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=58) *[vlastní úvaha]*.

### 5. Uváznutí (deadlock): Coffmanovy podmínky a prevence

> **⚡ Rychlá odpověď**
>
> 1. **Vzájemné vyloučení** → sdílet bez zámku, frontou zpráv [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179).
> 2. **Drž a čekej** → zámek s timeoutem (po vypršení uvolnit držené), nebo nedržet víc než jeden mutex [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=60).
> 3. **Bez odebrání** → RTOS mutex vlastníkovi neodebere [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59), proto se obchází předchozím bodem.
> 4. **Cyklické čekání** → globální pořadí zámků [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=60).

**📝 Vysvětlení**

![Dvě úlohy čekají na sebe navzájem](magistr/B2M37AMP/img/s09-deadlock.svg)

*Vlastní obrázek podle* [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=60)*.*

Deadlock vzniká, jen když platí **všechny čtyři** podmínky [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59):
1. **Vzájemné vyloučení:** zdroj drží nejvýše jedna úloha [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59). *Prevence:* nesdílet paměť, ale posílat zprávy frontou [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179).
2. **Drž a čekej (hold and wait):** úloha drží zdroj a čeká na další [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59). *Prevence:* zámek s **timeoutem** (při neúspěchu úloha uvolní držené zdroje a zkusí to znovu), jeden hrubší zámek místo dvou, nebo nedržet víc než jeden mutex naráz [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=60).
3. **Bez odebrání (no preemption):** zdroj nelze úloze odebrat [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59). *Prevence:* RTOS mutex násilím neodebere [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59), úloha se ho tedy musí vzdát sama po vypršení timeoutu.
4. **Kruhové čekání:** A čeká na B a B na A [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=58), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59). *Prevence:* **globální pořadí zámků** (všichni zamykají ve stejném pořadí), případně protokol stropu priority [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=60).

### 6. Mutex, binární semafor, fronta, notifikace

> **⚡ Rychlá odpověď**
>
> - **Mutex:** ochrana sdíleného zdroje, vlastník a dědění priority, ne z ISR [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57).
> - **Binární semafor:** signál události, typicky ISR → úloha [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57).
> - **Fronta:** předávání dat s bufferováním [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62).
> - **Notifikace:** nejrychlejší signál jedné konkrétní úloze [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63).

**📝 Vysvětlení**

- **Mutex:** **vzájemné vyloučení** sdíleného zdroje (sběrnice, struktura). Má vlastníka a dědění priority [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57). Nepoužívá se z ISR, protože obsluha přerušení nemůže čekat [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52).
- **Binární semafor:** **signalizace události**, typicky z ISR do úlohy („data připravena“). Nemá vlastníka ani dědění priority. Signalizuje jeden kontext a čeká jiný [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57).
- **Fronta:** **předávání dat** (kopie zpráv) mezi úlohami nebo z ISR, s bufferováním a blokováním producenta nebo konzumenta. Dává oddělení a vlastnictví dat [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62).
- **Přímá notifikace (task notification):** nejlevnější signál nebo předání jedné hodnoty **konkrétní úloze** (jediný příjemce) [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63). Nahrazuje binární nebo čítací semafor bez samostatného objektu a podle dokumentace FreeRTOS je až o 45 % rychlejší [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63).

### 7. Odložené zpracování přerušení; API z ISR

> **⚡ Rychlá odpověď**
>
> ISR smaže příznak a signalizuje úlohu (`…GiveFromISR`), která provede zpracování [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65). Pravidla: jen funkce **`…FromISR`**, **nikdy neblokovat** [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180) a priorita ISR musí být číselně ≥ `configMAX_SYSCALL_INTERRUPT_PRIORITY` (stejně nebo méně naléhavá) [[10, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=43), [[10, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=47), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65).

**📝 Vysvětlení**

![Krátká ISR probudí úlohu](magistr/B2M37AMP/img/s09-odlozene.svg)

*Vlastní obrázek podle* [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65)*.*

**Vzor:** ISR jen **potvrdí příznak** a **signalizuje úlohu** (`vTaskNotifyGiveFromISR`, `xSemaphoreGiveFromISR`, `xQueueSendFromISR`), pak skončí [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65). Obslužná úloha čeká blokovaně a provede náročné zpracování [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65). Na konci ISR může `portYIELD_FROM_ISR(woken)` vyvolat přepnutí, aby se úloha spustila hned a nečekala na tik [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65).

**Pravidla:**
- z ISR volat **jen funkce s příponou `FromISR`**, protože neblokují a jsou bezpečné vůči kontextu přerušení, [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65)
- **nikdy neblokovat** (žádný timeout, mutex ani `vTaskDelay`), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51)
- priorita ISR, která volá RTOS API, musí být **číselně ≥** `configMAX_SYSCALL_INTERRUPT_PRIORITY` [[10, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=47), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65). Naléhavější přerušení (nižší číslo) RTOS API volat nesmí, ale kritická sekce je nemaskuje [[10, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=43), [[10, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=66).

### 8. Reentrantní funkce

> **⚡ Rychlá odpověď**
>
> **Reentrantní** funkci lze bezpečně zavolat znovu před skončením předchozího volání: žádný nechráněný statický ani globální stav. **Nereentrantní:** `strtok`, sdílené `errno`, `malloc`. **Řešení:** varianta `_r`, zámek, nebo volat jen z jedné úlohy [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67).

**📝 Vysvětlení**

**Reentrantní** funkce je funkce, kterou lze bezpečně volat **znovu dřív, než předchozí volání skončilo** (z jiné úlohy nebo ISR). Pracuje jen s lokálními proměnnými a argumenty, nemá statický ani globální stav (nebo ho chrání) a nevolá nereentrantní funkce [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67).

**Nereentrantní knihovní funkce:** `strtok`, funkce používající sdílené `errno` a `malloc`/`free` (globální halda) [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67). Podobně `rand`, `localtime` a `printf` *[mimo podklady předmětu]*.

**Řešení v RTOS:**
- používat reentrantní varianty (`strtok_r`) [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67),
- chránit volání **mutexem** (wrapper kolem `printf`), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67)
- volat funkci jen z jedné úlohy [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67), např. logování přes frontu do jediné úlohy,
- newlib reentrance (`configUSE_NEWLIB_REENTRANT`, `_reent` struktura v TCB), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67)
- ochrana haldy háčky `__malloc_lock()` / `__malloc_unlock()` [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=43), [[10, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=47), [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49), [[10, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=51), [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54), [[10, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=55), [[10, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=56), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57), [[10, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=58), [[10, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=59), [[10, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=60), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65), [[10, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=66), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 9.6 Stavba RTOS na Cortex-M

### 1. Hardwarové bloky Cortex-M pro RTOS

> **⚡ Rychlá odpověď**
>
> - **MSP a PSP:** jádro a ISR vs. úlohy [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71).
> - **SysTick:** tik. **PendSV:** přepnutí kontextu [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71). **SVC:** start první úlohy [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78).
> - Automatické ukládání rámce: část přepnutí udělá hardware [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177).

**📝 Vysvětlení**

- **Dva ukazatele zásobníku MSP a PSP:** jádro a ISR běží na MSP, úlohy na PSP [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71). Každá úloha má vlastní zásobník a přepnutí vymění PSP [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177).
- **Registr CONTROL:** vybírá, který zásobník se používá [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71); úlohy běží v režimu Thread, jádro a obsluhy v režimu Handler [[10, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=43).
- **SysTick:** periodické přerušení (tik), odměřuje systémový čas a pohání plánovač [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71), [[10, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=79).
- **PendSV:** odložitelné přerušení s nejnižší prioritou, ve kterém se přepíná kontext [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71).
- **SVC:** výjimka, jejímž návratem se spustí první úloha [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78).
- **BASEPRI** pro krátké kritické sekce [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=66) a **automatické ukládání rámce** při výjimce [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177).

Jsou klíčové, protože přepnutí kontextu = uložení registrů a změna PSP v obsluze výjimky. Hardware část práce udělá sám [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177) a nejnižší priorita PendSV zajistí, že se přepíná až po doběhnutí obsluh periferií [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181).

### 2. Proč přepnutí v PendSV, ne v SysTicku

> **⚡ Rychlá odpověď**
>
> SysTick může přerušit jinou ISR a přepnutí uprostřed ní by skončilo výjimkou UsageFault [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72). **PendSV má nejnižší prioritu**, takže proběhne až po všech přerušeních; SysTick jen nastaví jeho příznak [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72).

**📝 Vysvětlení**

![PendSV přepne kontext až po všech přerušeních](magistr/B2M37AMP/img/s09-pendsv.svg)

*Vlastní obrázek podle* [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72)*.*

Požadavek na přepnutí může vzniknout, když běží **jiné přerušení**. Kdybychom přepnuli kontext přímo v něm, vrátili bychom se do režimu Thread s rozpracovanou obsluhou a nastala by výjimka UsageFault [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72). Přepnutí by navíc bylo drahou operací uvnitř obsluhy přerušení [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183).

**PendSV má nejnižší prioritu**, takže se vykoná, **až všechna ostatní přerušení doběhnou**, zpravidla řetězením (tail-chaining) [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72). SysTick, ISR nebo API jen **nastaví příznak PendSV** a samotné přepnutí proběhne bezpečně [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=42), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72), a to jednou, i když ho požadovalo víc zdrojů *[vlastní úvaha]*.

### 3. `stack_ptr` jako první položka TCB

> **⚡ Rychlá odpověď**
>
> Na offsetu 0 je adresa TCB zároveň adresou uloženého PSP. Assembler v PendSV tak nepotřebuje offsety a nezávisí na zbytku struktury [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=73).

**📝 Vysvětlení**

Obsluha PendSV v **assembleru** potřebuje rychle uložit a načíst PSP úlohy. Když je `stack_ptr` **na offsetu 0**, adresa TCB je zároveň adresou uloženého ukazatele zásobníku: `LDR r2, [r3]` (current_tcb) → `STR r0, [r2]` (uložit PSP) a `LDR r0, [r2]` (načíst PSP) [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76). Odpadá offset a kód nezávisí na rozložení zbytku struktury [[10, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=73).

### 4. Výběr nejvyšší připravené priority v O(1)

> **⚡ Rychlá odpověď**
>
> RTOS drží **bitovou mapu připravených priorit** a nejvyšší najde jednou instrukcí: `prio = 31 - __CLZ(ready_mask)`. Čas je konstantní bez ohledu na počet úloh [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=74).

**📝 Vysvětlení**

RTOS udržuje **bitovou mapu připravených priorit** (bit $p$ = 1, pokud existuje připravená úloha priority $p$) a pro každou prioritu seznam úloh. Nejvyšší připravená priorita se najde instrukcí **`CLZ`** (Count Leading Zeros): `prio = 31 - __CLZ(ready_bitmap)`. Výběr proto trvá **konstantní čas** nezávisle na počtu úloh [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=74). Bitmapa má 32 bitů, tedy nejvýš 32 priorit [[10, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=74). Pak se vezme další úloha ze seznamu této priority (round robin) [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=74).

### 5. Registry v PendSV vs. hardware; EXC_RETURN

> **⚡ Rychlá odpověď**
>
> - **Hardware:** R0–R3, R12, LR, PC, xPSR na PSP. **PendSV:** R4–R11 a výměna PSP v TCB [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).
> - **EXC_RETURN** (např. `0xFFFFFFFD`) říká, kam se vrátit: režim Thread, zásobník PSP [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76), rámec s FPU nebo bez [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77).

**📝 Vysvětlení**

![Co uloží při výjimce hardware a co software](magistr/B2M37AMP/img/s02-ramec-vyjimky.svg)

*Vlastní obrázek podle* [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45)*.*

- **Hardware** při vstupu do PendSV uloží na PSP běžící úlohy **R0–R3, R12, LR, PC, xPSR** [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45) (při použití FPU i S0–S15 a FPSCR [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77)).
- **Obsluha PendSV** uloží **R4–R11** (při FPU i S16–S31 [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77)) na PSP staré úlohy, uloží PSP do TCB, vybere novou úlohu, načte její PSP a obnoví R4–R11 [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).
- **EXC_RETURN** (hodnota v LR při výjimce, např. `0xFFFFFFFD`) říká hardwaru, **kam a jak se vrátit**: do režimu Thread **se zásobníkem PSP** [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76); bit 4 rozlišuje rámec s FPU a bez ní [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77). Instrukce `BX LR` s touto hodnotou spustí hardwarové obnovení rámce z (nového) PSP a skok do nové úlohy [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182). U úloh s FPU se EXC_RETURN ukládá pro každou úlohu zvlášť [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77).

### 6. Rozpočet zásobníku úlohy a detekce přetečení

> **⚡ Rychlá odpověď**
>
> - **Rozpočet:** nejhlubší volání [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183) + rámec výjimky (8 slov, s FPU 26) + kontext RTOS (dalších 9 slov) [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80) + rezerva [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183).
> - **Canary:** kontrola vzoru na dně při přepnutí. **High-water mark:** změří nevyužitou rezervu [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81).
> - **MPU:** guard region vyvolá fault ihned při přetečení [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81).

**📝 Vysvětlení**

**Rozpočet:**
- nejhlubší zanoření volání (lokální proměnné, uložené registry, argumenty) přes všechny cesty, [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80)
- **rámec výjimky** (8 slov, nebo 26 s FPU) při přerušení nebo přepnutí kontextu, [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80)
- **kontext uložený RTOS** při přepnutí: dalších 9 slov [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80), u úlohy s FPU i S16–S31 [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77),
- vnořená přerušení zásobník úlohy nezatěžují, běží na MSP [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80),
- bezpečnostní rezerva [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80).

**Detekce:**
- **vzorek (canary):** na dně zásobníku je známý vzor (`0xA5A5A5A5`) a při přepnutí kontextu se kontroluje, zda nebyl přepsán (`configCHECK_FOR_STACK_OVERFLOW = 2`), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81)
- **high-water mark:** zásobník se vyplní vzorem a měří se, kolik zůstalo nepřepsáno (`uxTaskGetStackHighWaterMark`), takže víme minimální rezervu za běhu, [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81)
- **MPU:** guard region pod zásobníkem bez přístupu znamená, že přetečení okamžitě vyvolá MemManage fault (hardwarově a ihned, ne až při kontrole). Na ARMv8-M je to `PSPLIM` [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81).

### 7. Minimalistické API vs. FreeRTOS

> **⚡ Rychlá odpověď**
>
> - `task_create` → `xTaskCreate`, `task_sleep` → `vTaskDelay`, `mutex_lock` → `xSemaphoreTake`, `queue_send` → `xQueueSend` [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=85).
> - FreeRTOS přidává správu paměti (heap_1 až heap_5), softwarové časovače, skupiny událostí, notifikace a tickless idle [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=85).

**📝 Vysvětlení**

| Minimalistický RTOS | FreeRTOS |
|---|---|
| vytvoření úlohy (`task_create`) | `xTaskCreate` / `xTaskCreateStatic` |
| uspání (`task_sleep`) | `vTaskDelay` / `vTaskDelayUntil` |
| zamčení mutexu (`mutex_lock`) | `xSemaphoreTake(mutex, timeout)` |
| odeslání do fronty (`queue_send`) | `xQueueSend` / `xQueueSendFromISR` |

Protějšky uvádějí skripta a slidy [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=85); statická varianta `xTaskCreateStatic` [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88) a zápis do fronty z ISR [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62).

**FreeRTOS přidává:**
- timeout zámku [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52) i operací s frontou [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62),
- dědění priority u mutexů [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), rekurzivní mutexy [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52),
- skupiny událostí a notifikace úloh [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63), [[10, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=64),
- **softwarové časovače** (timer task), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=85)
- varianty `FromISR` [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65), tickless idle (nízká spotřeba) [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46),
- hooky: idle [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46), selhání alokace [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88),
- více schémat haldy a statickou alokaci, [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88)
- runtime statistiky a trasování [[10, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=90), portace na desítky architektur [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), varianta s MPU [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91) a odvozený certifikovaný SafeRTOS [[10, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=92).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=43), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45), [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46), [[10, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=52), [[10, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=62), [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63), [[10, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=64), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65), [[10, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=66), [[10, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=71), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72), [[10, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=73), [[10, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=74), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76), [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77), [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78), [[10, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=79), [[10, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=80), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81), [[10, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=85), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88), [[10, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=90), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91), [[10, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=92)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 9.7 FreeRTOS, paměť a nasazení

### 1. Schémata haldy

> **⚡ Rychlá odpověď**
>
> - **heap_1:** jen alokace. **heap_2:** s `free`, bez slučování. **heap_4:** se slučováním. **heap_5:** více oblastí paměti [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87).
> - Kritické systémy: **statická alokace** nebo heap_1; spotřeba je známá předem a nehrozí fragmentace ani selhání za běhu [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88).

**📝 Vysvětlení**

- **heap_1:** jen alokace, **žádné `free`**. Deterministické, bez fragmentace, nejjednodušší. Pro systémy, které vše vytvoří při startu [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87).
- **heap_2:** alokace i uvolnění (best-fit), ale **bez slučování** sousedních bloků. Fragmentace při různých velikostech. Zastaralé [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87).
- **heap_4:** first-fit **se slučováním** volných bloků. Omezuje fragmentaci a je univerzální [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87).
- **heap_5:** jako heap_4, ale halda může být složena z **více nesouvislých oblastí** paměti (interní SRAM + externí SDRAM) [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87).

**Kritické systémy** volí **statickou alokaci** (`xTaskCreateStatic`) nebo **heap_1** [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88). Spotřeba paměti je známá po sestavení, běh je deterministický a nehrozí selhání alokace za běhu [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88).

### 2. Proč nelze ladit krokováním; statistiky a trasování

> **⚡ Rychlá odpověď**
>
> Zastavení **mění časování**, takže chyby souběhu se při krokování obvykle neprojeví [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89). Místo toho runtime statistiky (`vTaskGetRunTimeStats` [[10, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=90), high-water mark) a trasování přes ITM/SWO nebo RTT (Tracealyzer, SystemView) [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89).

**📝 Vysvětlení**

Zastavení na breakpointu **mění časování**: jádro stojí, ale periferie běží dál a přicházejí přerušení [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89). Chyby souběhu (race condition, uváznutí, inverze priorit) jsou **závislé na načasování**, a proto se při krokování obvykle neprojeví [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89).

**Místo toho:**
- **runtime statistiky:** podíl CPU na úlohu (`vTaskGetRunTimeStats`, měří samostatný čítač) [[10, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=90), high-water mark zásobníků, minimum volné haldy a stavy úloh: trvale BLOCKED ukazuje na uváznutí, trvale READY na hladovění [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89),
- **trasování:** Tracealyzer, SystemView: záznam přepnutí, blokování a probuzení s časovou značkou na ose [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89), makra FreeRTOS (`traceTASK_SWITCHED_IN`) [[10, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=90),
- vyvedení událostí přes **ITM/SWO** nebo **RTT** bez zásahu do běhu [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89), přepínání GPIO měřené logickým analyzátorem [[10, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=17),
- hooky: přetečení zásobníku [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81), selhání alokace [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88).

### 3. Superloop vs. RTOS

> **⚡ Rychlá odpověď**
>
> - **RTOS:** více úloh s různými termíny, nízká latence vysokých priorit, blokující operace, middleware. Jinak **superloop** [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91).
> - **Režie:** RAM na zásobníky a TCB, Flash 6–12 kB, přepínání [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91).
> - **Rizika:** chyby souběhu a uváznutí [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91), inverze priorit [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), přetečení zásobníku [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183).

**📝 Vysvětlení**

**Kritéria:**
- **počet úloh a různost period a termínů:** málo a jednoduché úlohy → superloop, mnoho s různými termíny → RTOS, [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91)
- **požadavky na latenci a determinismus vysokých priorit:** preempce RTOS, [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184)
- **blokující operace** (komunikace, čekání na periferie), které by v superloopu zdržovaly, [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91)
- **oddělení nezávislých částí** aplikace; izolaci paměti úloh zajistí teprve RTOS s MPU [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91),
- **paměť** na jádro a zásobník každé úlohy [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91),
- požadavky na **certifikaci**, např. SafeRTOS nebo ThreadX [[10, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=92).

**Režie RTOS:** RAM (zásobník a TCB na každou úlohu), Flash (jádro 6–12 kB) [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91), čas přepnutí kontextu (řádově 100 taktů, méně než 1 µs při 168 MHz) [[10, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=82) a spotřeba (periodický tik budí jádro, řeší to tickless idle) [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46).

**Rizika:** chyby souběhu a uváznutí [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91), inverze priorit [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), přetečení zásobníku úlohy [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), hladovění [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89), nesprávné volání API z ISR [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65) a náročnější ladění [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=17), [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46), [[10, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=65), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81), [[10, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=82), [[10, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=87), [[10, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=88), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89), [[10, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=90), [[10, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=91), [[10, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=92)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
