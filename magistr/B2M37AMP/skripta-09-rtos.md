# Skripta 9: RTOS: souběžnost, plánování a vlastnictví zdrojů

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 166](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=171) až 181; [Prezentace 9, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Real-time = včas, ne rychle.** Hard: zmeškání je selhání. Soft: zhorší se kvalita. Rozhoduje nejhorší případ (WCET).
> - **Úloha:** $C$ (doba běhu), $T$ (perioda), $D$ (termín), $\varphi$ (posun). $U = \sum C_i/T_i \le 1$ je nutná podmínka. ([Skripta, str. 168](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174))
> - **RMS:** kratší perioda = vyšší priorita. Postačující mez $U \le n(2^{1/n}-1)$: 1; 0,828; 0,780; … → 0,693. ([Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [Prezentace 9, s. 28](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28))
> - **RTA:** $R_i = C_i + \sum_{j \in hp(i)} \lceil R_i/T_j \rceil C_j$, iteruj od $R_i = C_i$, plánovatelné při $R_i \le D_i$. Nutná i postačující. ([Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175), [Prezentace 9, s. 32](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32))
> - **EDF:** dynamicky nejbližší termín, zvládne $U = 1$, při přetížení se chová nepředvídatelně. ([Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174))
> - **Stavy:** RUNNING, READY, BLOCKED, SUSPENDED. Preemptivní plánovač spouští vždy nejvyšší připravenou prioritu.
> - **Synchronizace:** mutex (vlastník, dědění priority), semafor (signál, počet zdrojů), fronta (data), notifikace (nejlevnější signál 1:1). V ISR jen varianty `…FromISR`.
> - **Inverze priority:** H čeká na L a M předběhne L. Řešení: dědění, nebo strop priority. **Uváznutí:** 4 Coffmanovy podmínky, stačí porušit jednu (pořadí zámků).
> - **Cortex-M:** SysTick rozhoduje kdy, PendSV (nejnižší priorita) přepíná: uloží R4–R11 na PSP, vymění PSP, obnoví. Zbytek uloží hardware.

---

## 9.1 Proč RTOS

*Zdroj:* [Skripta, str. 166](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=171)


### 1. „Rychlý“ vs. „real-time“ systém

> **⚡ Rychlá odpověď**
>
> **Rychlý** systém má vysoký průměrný výkon. **Real-time** systém **zaručuje** odezvu do termínu i v nejhorším případě: musí být deterministický a předvídatelný, ne nutně rychlý.

**📝 Vysvětlení**

**Rychlý** systém má vysoký **průměrný** výkon a propustnost. **Real-time** systém **zaručuje**, že každá odezva přijde **včas**, tedy do daného termínu (deadline), i v nejhorším případě. Korektnost závisí na správném výsledku **a** na čase jeho doručení. Real-time systém nemusí být rychlý (deadline může být 100 ms), ale musí být **deterministický a předvídatelný**.

### 2. Hard a soft real-time

> **⚡ Rychlá odpověď**
>
> - **Hard** (zmeškání = selhání): airbag, řízení motoru nebo ABS.
> - **Soft** (zmeškání = horší kvalita): přehrávání videa nebo audia, aktualizace displeje.

**📝 Vysvětlení**

**Hard** (zmeškání termínu = selhání, škoda, ohrožení):
- **airbag:** nafouknutí musí proběhnout do ~30 ms po nárazu, později je zbytečné nebo nebezpečné,
- **řízení motoru nebo ABS:** pozdní reakce může zničit motor nebo způsobit nehodu, protože regulační smyčka ztratí stabilitu.

**Soft** (zmeškání = zhoršení kvality, systém funguje dál):
- **přehrávání videa nebo audia:** vypadlý snímek je jen nepříjemný,
- **aktualizace displeje a UI:** zpoždění odezvy snižuje komfort, ale nic se nestane.

### 3. Nejhorší případ místo průměru

> **⚡ Rychlá odpověď**
>
> Termín se musí stihnout u **každé** instance. Průměr nic nezaručí, protože v nejhorším případě (souběh přerušení, nejdelší cesta, cache miss) by se termín zmeškal. Proto se počítá s **WCET**.

**📝 Vysvětlení**

Plánovatelnost musí zaručit **každou** instanci úlohy. Průměr říká, že většinou se termín stihne, ale v nejhorším případě (souběh přerušení, nejdelší cesta kódem, cache miss) by se zmeškal, což je u hard real-time nepřípustné. Analýza proto používá **WCET** a nejhorší kombinaci aktivací (kritický okamžik).

### 4. Aperiodická vs. sporadická úloha

> **⚡ Rychlá odpověď**
>
> - **Aperiodická:** nepravidelná bez omezení četnosti, garanci nelze dát.
> - **Sporadická:** nepravidelná s **minimálním odstupem**, v analýze se bere jako periodická s periodou rovnou tomuto odstupu.

**📝 Vysvětlení**

- **Aperiodická:** aktivuje se v nepředvídatelných okamžicích **bez omezení** četnosti (např. povel obsluhy).
- **Sporadická:** také nepravidelná, ale s **garantovaným minimálním odstupem** mezi aktivacemi (minimal inter-arrival time), např. tlačítko s debouncem.

Pro **analýzu** je rozdíl zásadní. Sporadickou úlohu lze v nejhorším případě modelovat jako **periodickou** s periodou = minimální odstup, a tak zahrnout do testu plánovatelnosti (hard garance). U aperiodické úlohy bez omezení nelze zátěž shora omezit a garanci dát nelze. Řeší se serverem (polling nebo sporadický server) nebo nejnižší prioritou.

### 5. Tři vrstvy souběhu a primitiva RTOS

> **⚡ Rychlá odpověď**
>
> 1. **Plánování (kdo má procesor):** úlohy a priority, **plánovač** (preempce, `vTaskDelay` pro periodu).
> 2. **Synchronizace a vzájemné vyloučení (sdílené zdroje):** **mutex** (s děděním priority), kritická sekce.
> 3. **Komunikace a signalizace (předávání dat a událostí):** **fronta** (queue), **semafor** a **notifikace** úlohy, event group.

## 9.2 Úlohy a čas

*Zdroj:* [Skripta, str. 167](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172)


### 1. Časové parametry periodické úlohy

> **⚡ Rychlá odpověď**
>
> **$C$** = doba běhu (WCET), **$T$** = perioda, **$D$** = relativní termín, **$\varphi$** = posun první aktivace. Instance aktivovaná v $\varphi+kT$ musí spotřebovat $C$ do $\varphi+kT+D$.

**📝 Vysvětlení**

- **$C$:** doba běhu (WCET) jedné instance,
- **$T$:** perioda, tedy čas mezi aktivacemi,
- **$D$:** relativní termín (deadline) od aktivace, typicky $D \le T$, často $D = T$,
- **$\varphi$:** fáze (offset) první aktivace.

Aktivace nastávají v časech $\varphi, \varphi+T, \varphi+2T, \ldots$. Každá instance aktivovaná v $\varphi+kT$ musí doběhnout (spotřebovat $C$) do $\varphi+kT+D$.

```
 aktivace        deadline     další aktivace
   |<---- D ------->|              |
   |<-------------- T ------------>|
   [== C ==]                        [== C ==]
 φ                               φ+T
```

*Zdroj vzorců:* [Skripta, str. 168](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173) · [Prezentace 9, s. 23](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=23)

### 2. Proč WCET a ne průměr

> **⚡ Rychlá odpověď**
>
> Hard real-time musí zaručit termín pro **každou** instanci. Pokud by analýza použila průměrnou dobu běhu, delší běh (nejhorší vstup nebo cesta) by mohl způsobit zmeškání, které analýza nepředpověděla. **WCET** je horní mez, takže pokud test projde s WCET, projde vždy.

### 3. Proč je WCET obtížné určit

> **⚡ Rychlá odpověď**
>
> Doba běhu závisí na datech (větve, smyčky), cache a pipeline, wait states a soupeření o sběrnici, přerušeních a knihovnách. Měření nemusí zachytit maximum a statická analýza je složitá a pesimistická.

**📝 Vysvětlení**

- **cesty kódem** závislé na datech (větvení, počet iterací smyček),
- **cache, prefetch, pipeline a predikce skoků:** doba instrukce závisí na historii,
- **wait states Flash**, soupeření o sběrnici s DMA a dalšími jádry,
- **přerušení a preempce**, které běh protáhnou,
- volání knihoven s neznámou dobou (`malloc`, `printf`).

Měření pokryje jen testované případy a nemusí zachytit skutečné maximum. Statická analýza je složitá a pesimistická. V praxi se kombinuje měření (DWT `CYCCNT`, profiler) s rezervou a statickou analýzou.

### 4. Kdy superloop přestává stačit

> **⚡ Rychlá odpověď**
>
> Když mají úlohy **různé periody a termíny**: latence úlohy je součet doby všech ostatních a dlouhou úlohu nelze přerušit. Časování je křehké a každá nová úloha ho změní.

**📝 Vysvětlení**

Superloop volá úlohy postupně v jedné smyčce, takže **latence** úlohy = součet doby všech ostatních. S více úlohami s **různými periodami a termíny**:
- úloha s krátkou periodou musí čekat, až doběhne dlouhá úloha (nelze ji přerušit),
- periody se ručně skládají přes čítače a stavové automaty a kód se zamotá,
- dlouhé výpočty se musí ručně rozsekat na kousky,
- přidání úlohy mění časování všech ostatních a timing je křehký a těžko analyzovatelný.

### 5. Foreground/background

> **⚡ Rychlá odpověď**
>
> **Foreground** = ISR (rychlá reakce), **background** = hlavní smyčka (zpracování). Řeší rychlou odezvu na událost. Mez: zpracování je dál jedna smyčka bez priorit s latencí celého průchodu.

**📝 Vysvětlení**

**Foreground** = **ISR** (rychlá reakce na události, krátká obsluha, předání dat). **Background** = **hlavní smyčka** (zpracování). Řeší **rychlou odezvu** na události bez čekání na průchod smyčkou.

**Mez:** pozadí je stále jeden sekvenční superloop, takže zpracování (ne odezva) má latenci celé smyčky a nemá priority. ISR musí být krátké, jinak zdržují ostatní. Přesun práce do ISR rozbíjí latenci. Sdílená data mezi ISR a smyčkou vyžadují kritické sekce. S rostoucím počtem úloh s různými termíny se problém superloopu vrací.

## 9.3 Plánovatelnost

*Zdroj:* [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174)


### 1. Utilizace a podmínka $U \le 1$

> **⚡ Rychlá odpověď**
>
> $U = \sum C_i/T_i$ je podíl času procesoru, který úlohy potřebují. Při $U > 1$ je nestihne žádný plánovač, proto je $U \le 1$ **nutná** podmínka. Postačující je jen pro EDF s $D = T$, pro RMS ne.

**📝 Vysvětlení**

$U = \sum_{i=1}^{n} \dfrac{C_i}{T_i}$ je podíl času procesoru, který úlohy potřebují.

$U \le 1$ je **nutná podmínka**: pokud $U > 1$, úlohy potřebují víc času, než procesor má, a nelze je stihnout žádným plánovačem. Pro **EDF** (s $D = T$) je to i podmínka postačující. Pro pevné priority (RMS) to nestačí.

*Zdroj vzorců:* [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174)

### 2. Rate-monotonic a Liuova–Laylandova mez

> **⚡ Rychlá odpověď**
>
> **Kratší perioda = vyšší priorita** (statická). Mez: $U \le n(2^{1/n} - 1)$, tedy 1; 0,828; 0,780; … a pro $n \to \infty$ konverguje k $\ln 2 \approx 0{,}693$.

**📝 Vysvětlení**

**Rate-monotonic (RMS):** úloha s **kratší periodou dostane vyšší prioritu** (statické priority). Pro $D = T$ je to optimální přiřazení pevných priorit.

**Liuova–Laylandova mez:** sada $n$ úloh je plánovatelná pomocí RMS, pokud $U \le n(2^{1/n} - 1)$. Pro $n=1$: 1, $n=2$: 0,828, $n=3$: 0,780, a pro $n \to \infty$ mez **konverguje k $\ln 2 \approx 0{,}693$**.

*Zdroj vzorců:* [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174) · [Prezentace 9, s. 28](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28)

### 3. LL test: postačující podmínka; analýza doby odezvy

> **⚡ Rychlá odpověď**
>
> - LL test je **postačující, ne nutný**: nad mezí nelze rozhodnout.
> - **RTA** (nutná i postačující): $R_i = C_i + \sum_{j \in hp(i)} \left\lceil \dfrac{R_i}{T_j} \right\rceil C_j$, iterace od $C_i$, podmínka $R_i \le D_i$.
> - Strop = **počet aktivací** úlohy $j$ s vyšší prioritou během $R_i$.

**📝 Vysvětlení**

Liuův–Laylandův test je **postačující, ne nutná podmínka**. Pokud $U$ je pod mezí, sada je jistě plánovatelná. Pokud je nad mezí (např. 0,85), **nelze rozhodnout**: sada může být plánovatelná (např. harmonické periody jsou plánovatelné až do $U=1$).

**Analýza doby odezvy (RTA)** spočítá přesnou nejhorší dobu odezvy každé úlohy:
$R_i = C_i + \sum_{j \in hp(i)} \left\lceil \dfrac{R_i}{T_j} \right\rceil C_j$
a řeší se iterací od $R_i^{(0)} = C_i$ do ustálení. Sada je plánovatelná, právě když $R_i \le D_i$ pro všechna $i$ (nutná i postačující podmínka pro pevné priority).

**Člen se stropem** $\lceil R_i/T_j \rceil$ je **počet aktivací** úlohy $j$ s vyšší prioritou během intervalu $R_i$. Každá aktivace přeruší úlohu $i$ a přidá interferenci $C_j$. Strop (zaokrouhlení nahoru) zohlední, že i částečně začatá perioda přinese celou instanci.

*Zdroj vzorců:* [Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175) · [Prezentace 9, s. 32](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=32)

### 4. Deadline-monotonic

> **⚡ Rychlá odpověď**
>
> **Kratší relativní termín $D$ = vyšší priorita**; použije se, když $D < T$. Utilizace $C/T$ nezohlední kratší okno $D$, proto se plánovatelnost ověřuje přes **RTA**.

**📝 Vysvětlení**

**Deadline-monotonic (DMS):** vyšší priorita pro **kratší relativní termín $D$**. Použije se, když **$D < T$** (termín je kratší než perioda, např. úloha se spouští každých 100 ms, ale musí odpovědět do 10 ms). Pro $D \le T$ je DMS optimální přiřazení pevných priorit a pro $D = T$ splývá s RMS.

Utilizační mez pro $D < T$ neplatí, protože utilizace $C/T$ nezohledňuje, že práci je nutné dokončit v kratším okně $D$. Úloha s malou utilizací může mít velmi těsný termín. Plánovatelnost se proto ověřuje **RTA** ($R_i \le D_i$), případně hustotou $\sum C_i/D_i$ (pesimistické).

*Zdroj vzorců:* [Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175) · [Prezentace 9, s. 35](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=35)

### 5. $U = 0{,}9$ s RMS

> **⚡ Rychlá odpověď**
>
> $0{,}9 \le 1$, ale je nad LL mezí, takže test **nerozhodne**: sada může i nemusí být plánovatelná. Přesně to ověří **analýza doby odezvy** ($R_i \le D_i$ pro každou úlohu); u harmonických period stačí $U \le 1$.

**📝 Vysvětlení**

$U = 0{,}9 \le 1$, takže nutná podmínka je splněná. Ale $0{,}9 > \ln 2 \approx 0{,}69$ (i nad mezí pro malé $n$, např. 0,78 pro $n=3$), takže **LL test nerozhodne**. Sada může, ale nemusí být plánovatelná.

**Přesné ověření:** **analýza doby odezvy** pro každou úlohu (iterace $R_i$ a kontrola $R_i \le D_i$), nebo přesný test (Lehoczky) v bodech plánování. Případně ověřit harmonické periody (pak stačí $U \le 1$). Simulace přes hyperperiodu s kritickým okamžikem (všechny úlohy aktivované současně) je doplněk.

*Zdroj vzorců:* [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174) · [Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175)

## 9.4 Architektury

*Zdroj:* [Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175)


### 1. Architektury od nejjednodušší

> **⚡ Rychlá odpověď**
>
> 1. **Superloop:** jednoduchý; latence celé smyčky, bez priorit.
> 2. **Foreground/background:** rychlá reakce; kritické sekce, zpracování bez priorit.
> 3. **Kooperativní:** samostatné úlohy; zaseknutá úloha zablokuje vše.
> 4. **Preemptivní (RTOS):** priority a determinismus; režie, zásobník na úlohu, rizika souběhu.

**📝 Vysvětlení**

1. **Superloop (polling):** **přínos** je maximální jednoduchost bez režie. **Cena** je latence = délka smyčky, bez priorit a se zamotaným časováním.
2. **Foreground/background (přerušení + smyčka):** **přínos** je rychlá reakce na události. **Cena** jsou kritické sekce, zpracování stále bez priorit a nutnost krátkých ISR.
3. **Kooperativní multitasking:** **přínos** jsou úlohy jako samostatné funkce se stavem a jednoduchá synchronizace (přepíná se jen v definovaných bodech). **Cena:** latence závisí na nejdelší úloze a jedna zaseknutá úloha zablokuje vše.
4. **Preemptivní multitasking (RTOS):** **přínos** jsou priority, deterministická odezva vysokých priorit, analyzovatelnost (RMS/RTA) a modularita. **Cena** je režie přepínání a paměti (zásobník na úlohu), složitost a rizika souběhu (race conditions, inverze priorit, deadlock).

### 2. Kooperativní vs. preemptivní plánování

> **⚡ Rychlá odpověď**
>
> - **Kooperativní:** úloha se procesoru vzdá sama; latence závisí na nejdelším úseku jiné úlohy, sdílení dat je jednodušší.
> - **Preemptivní:** plánovač procesor odebere, jakmile je připravena vyšší priorita; sdílená data vyžadují ochranu.

**📝 Vysvětlení**

- **Kooperativní:** úloha se procesoru **vzdá sama** (`yield`, blokování). Plánovač ji nemůže přerušit, takže latence vysoké priority závisí na nejdelším úseku jiné úlohy. Je to méně souběhu a jednodušší sdílení dat.
- **Preemptivní:** plánovač **odebere procesor** běžící úloze, jakmile je připravena úloha s vyšší prioritou (po přerušení nebo tiku). Odezva vysokých priorit nezávisí na nižších úlohách, ale sdílená data vyžadují ochranu (mutex, kritická sekce).

### 3. Úlohy stejné priority

> **⚡ Rychlá odpověď**
>
> Plánovač je střídá **round-robin s časovým kvantem (time slicing)**. Při každém tiku SysTick (pokud je zapnuto `configUSE_TIME_SLICING`) přepne na další připravenou úlohu stejné priority. Bez time slicingu běží úloha, dokud se sama nezablokuje nebo neuvolní procesor (`taskYIELD`).

### 4. Stavy úlohy a přechody

> **⚡ Rychlá odpověď**
>
> - **Running, Ready, Blocked** (čeká na událost), **Suspended** (`vTaskSuspend`).
> - Ready ↔ Running (výběr / preempce), Running → Blocked (čekání), Blocked → Ready (událost nebo timeout).
> - **Preempci** vyvolá přechod **Blocked → Ready** úlohy s vyšší prioritou, než má běžící.

**📝 Vysvětlení**

- **Running:** právě běží (jen jedna na jádro).
- **Ready:** připravena, čeká na procesor.
- **Blocked:** čeká na událost (delay, semafor, fronta, mutex), s timeoutem nebo bez.
- **Suspended:** explicitně pozastavena (`vTaskSuspend`), nečeká na událost.

Přechody:
- Ready → Running (plánovač vybral),
- Running → Ready (preempce nebo yield),
- Running → Blocked (čekání),
- Blocked → Ready (událost nebo timeout),
- jakýkoli stav → Suspended → Ready (resume).

**Preempci může vyvolat přechod Blocked → Ready** (případně Suspended → Ready nebo vytvoření úlohy) úlohy s **vyšší prioritou**, než má běžící úloha. Plánovač pak běžící úlohu přesune Running → Ready a spustí novou.

### 5. Registry při přepnutí kontextu: HW vs. RTOS

> **⚡ Rychlá odpověď**
>
> - **Hardware:** R0–R3, R12, LR, PC, xPSR (caller-saved, nutné při každém přerušení).
> - **RTOS v PendSV:** R4–R11 a PSP do TCB.
> - Důvod: krátká latence přerušení; zbytek je potřeba jen při přepnutí úlohy.

**📝 Vysvětlení**

Při vstupu do výjimky (PendSV) **hardware** automaticky uloží na zásobník úlohy (PSP) **R0–R3, R12, LR, PC, xPSR** (případně S0–S15 a FPSCR). Jsou to caller-saved registry podle AAPCS, které by ISR jako C-funkce mohla změnit.

**RTOS** (obsluha PendSV v assembleru) uloží **R4–R11** (případně S16–S31) a uloží **PSP** do TCB. Pro novou úlohu je obnoví.

Rozdělení je dané tím, že hardware ukládá jen to, co je nutné pro každé přerušení (krátká latence). Ostatní registry ukládá jen přepnutí kontextu, které je potřebuje (callee-saved by C-kód obnovil sám, ale při přepnutí úlohy se nikdy nevracíme do stejného kontextu).

## 9.5 Synchronizace a komunikace

*Zdroj:* [Skripta, str. 172](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177)


### 1. Read-modify-write hazard na `count++`

> **⚡ Rychlá odpověď**
>
> `count++` je `LDR` → `ADD` → `STR`. Preempce mezi čtením a zápisem způsobí, že obě úlohy zapíší stejnou hodnotu a **jedno zvýšení se ztratí**. Kritická sekce (`taskENTER_CRITICAL()`, mutex) zajistí nedělitelnost.

**📝 Vysvětlení**

`count++` se přeloží na `LDR` → `ADD` → `STR`. Úloha A načte `count = 5`. Před zápisem ji preemptuje B, která načte 5, zvýší a zapíše 6. A pak dokončí a zapíše také 6. **Jedno zvýšení se ztratilo** (lost update).

**Kritická sekce** (zákaz přerušení nebo preempce, `taskENTER_CRITICAL()`, případně mutex) zajistí, že celá sekvence proběhne **atomicky**, bez přerušení jiným kontextem, který s `count` pracuje.

### 2. Životní cyklus mutexu se dvěma úlohami

> **⚡ Rychlá odpověď**
>
> 1. A vezme mutex a stane se vlastníkem.
> 2. B ho chce také → **Blocked**; A případně zdědí prioritu B.
> 3. A mutex vrátí (smí jen vlastník) a priorita se vrátí na původní.
> 4. B přejde do **Ready**, stane se vlastníkem a po dokončení mutex vrátí.

**📝 Vysvětlení**

1. Úloha A si **vezme mutex** (`xSemaphoreTake`), stane se vlastníkem a vstoupí do kritické sekce.
2. Úloha B (třeba s vyšší prioritou) se pokusí mutex vzít, ale je obsazený, takže B přejde do **Blocked** (čeká ve frontě mutexu). Při dědění priority A dočasně zdědí prioritu B.
3. A dokončí práci a **vrátí mutex** (`xSemaphoreGive`). Jen vlastník ho smí vrátit.
4. Mutex se předá čekající úloze s nejvyšší prioritou: **B přejde do Ready** (a případně hned preemptuje A) a stane se vlastníkem. A se vrátí na původní prioritu.
5. B dokončí a mutex vrátí.

### 3. Inverze priority

> **⚡ Rychlá odpověď**
>
> L drží mutex, H na něj čeká a **M (mutex nepotřebuje) preemptuje L**. L nemůže mutex uvolnit, takže H nepřímo čeká na M a doba blokování je neomezená (Mars Pathfinder).

**📝 Vysvětlení**

Tři úlohy: **H** (vysoká), **M** (střední), **L** (nízká). L má mutex, H ho potřebuje.

```
čas →
L: [lock]==        ......(stojí)......      ==[unlock]
H:        [chce mutex → blokována ..................][běží]
M:              [=========== běží dlouho ===========]
```

1. L vezme mutex.
2. Aktivuje se H a preemptuje L. H potřebuje mutex, takže se zablokuje (čeká na L).
3. Aktivuje se M (nepotřebuje mutex) a **preemptuje L**, protože má vyšší prioritu.
4. Dokud M běží, L nemůže dokončit a uvolnit mutex, takže **H nepřímo čeká na M**, úlohu s nižší prioritou. Doba blokování H je neomezená (Mars Pathfinder, 1997).

### 4. Dědění priority vs. protokol stropu priority

> **⚡ Rychlá odpověď**
>
> - **Dědění:** reaktivní, vlastník zdědí prioritu až čekající úlohy; uváznutí nebrání, blokování i vícekrát.
> - **Strop:** proaktivní, vlastník dostane strop mutexu hned při zamčení; brání uváznutí, blokování **nejvýše jednou** o jednu kritickou sekci.

**📝 Vysvětlení**

| | Dědění priority (PIP) | Strop priority (PCP / ICPP) |
|---|---|---|
| Princip | **reaktivní:** vlastník zdědí prioritu nejvyšší úlohy, která na mutex **čeká** | **proaktivní:** každý mutex má strop = max. priorita úloh, které ho používají; vlastník ji dostane **hned při zamčení** |
| Uváznutí | **nebrání** deadlocku (vnořené zámky v opačném pořadí) | **brání** deadlocku i řetězenému blokování |
| Blokování $B_i$ | úloha může být blokována vícekrát (řetězově, jednou na každý zámek) | úloha je blokována **nejvýše jednou**, nejvýše délkou jedné kritické sekce |
| Režie | dynamická, implementována ve FreeRTOS mutexu | nutná statická znalost, kdo co používá |

### 5. Uváznutí (deadlock): Coffmanovy podmínky a prevence

> **⚡ Rychlá odpověď**
>
> 1. **Vzájemné vyloučení** → sdílet bez zámku, fronta zpráv.
> 2. **Drž a čekej** → brát vše najednou.
> 3. **Bez odebrání** → `take` s timeoutem a uvolnit držené.
> 4. **Cyklické čekání** → globální pořadí zámků.

**📝 Vysvětlení**

Deadlock vzniká, jen když platí **všechny čtyři** podmínky:
1. **Vzájemné vyloučení:** zdroj může mít jen jeden vlastník. *Prevence:* sdílet bez zámku (lock-free, vlastník a fronta zpráv).
2. **Drž a čekej (hold and wait):** úloha drží zdroj a čeká na další. *Prevence:* brát všechny zdroje najednou, nebo před čekáním uvolnit držené.
3. **Bez odebrání (no preemption):** zdroj nelze násilím odebrat. *Prevence:* `take` s **timeoutem**, při neúspěchu vše uvolnit a zkusit znovu.
4. **Cyklické čekání:** A čeká na B a B na A. *Prevence:* **globální pořadí zámků** (všichni zamykají ve stejném pořadí), případně protokol stropu priority.

### 6. Mutex, binární semafor, fronta, notifikace

> **⚡ Rychlá odpověď**
>
> - **Mutex:** ochrana sdíleného zdroje, vlastník a dědění priority, ne z ISR.
> - **Binární semafor:** signál události, typicky ISR → úloha.
> - **Fronta:** předávání dat s bufferováním.
> - **Notifikace:** nejrychlejší signál jedné konkrétní úloze.

**📝 Vysvětlení**

- **Mutex:** **vzájemné vyloučení** sdíleného zdroje (sběrnice, struktura). Má vlastníka a dědění priority. Nepoužívá se z ISR.
- **Binární semafor:** **signalizace události**, typicky z ISR do úlohy („data připravena“). Nemá vlastníka ani dědění priority. Signalizuje jeden kontext a čeká jiný.
- **Fronta:** **předávání dat** (kopie zpráv) mezi úlohami nebo z ISR, s bufferováním a blokováním producenta nebo konzumenta. Dává oddělení a vlastnictví dat.
- **Přímá notifikace (task notification):** **nejrychlejší a nejúspornější** signalizace nebo předání jednoho čísla **konkrétní úloze** (jeden příjemce). Nahrazuje binární nebo počítací semafor bez samostatného objektu.

### 7. Odložené zpracování přerušení; API z ISR

> **⚡ Rychlá odpověď**
>
> ISR smaže příznak, převezme data a signalizuje úlohu (`xSemaphoreGiveFromISR`), která provede zpracování. Pravidla: jen funkce **`…FromISR`**, **nikdy neblokovat** a priorita ISR musí být číselně vyšší (nižší naléhavost) než `configMAX_SYSCALL_INTERRUPT_PRIORITY`.

**📝 Vysvětlení**

**Vzor:** ISR jen **potvrdí příznak, převezme data** (do bufferu) a **signalizuje úlohu** (`xSemaphoreGiveFromISR`, `vTaskNotifyGiveFromISR`, `xQueueSendFromISR`), pak skončí. Obslužná úloha (s vhodnou prioritou) čeká blokovaně a provede náročné zpracování. Volitelně se na konci ISR vyvolá přepnutí kontextu (`portYIELD_FROM_ISR(xHigherPriorityTaskWoken)`), aby se úloha spustila hned po ISR.

**Pravidla:**
- z ISR volat **jen funkce s příponou `FromISR`**, protože neblokují a jsou bezpečné vůči kontextu přerušení,
- **nikdy neblokovat** (žádný timeout, mutex ani `vTaskDelay`),
- priorita ISR, která volá RTOS API, musí být **nižší (číselně vyšší)** než `configMAX_SYSCALL_INTERRUPT_PRIORITY`. Vyšší priority RTOS API volat nesmí, ale nejsou nikdy maskovány (nulová latence).

### 8. Reentrantní funkce

> **⚡ Rychlá odpověď**
>
> **Reentrantní** funkci lze bezpečně zavolat znovu před skončením předchozího volání: žádný nechráněný statický ani globální stav. **Nereentrantní:** `strtok`, `rand`, `localtime`, `malloc`, `printf`. **Řešení:** varianty `_r`, mutex, gatekeeper úloha.

**📝 Vysvětlení**

**Reentrantní** funkce je funkce, kterou lze bezpečně volat **znovu dřív, než předchozí volání skončilo** (z jiné úlohy nebo ISR). Pracuje jen s lokálními proměnnými a argumenty, nemá statický ani globální stav (nebo ho chrání) a nevolá nereentrantní funkce.

**Nereentrantní knihovní funkce:** `strtok` (vnitřní statický ukazatel), `rand` (stav), `asctime`/`localtime` (statický buffer), `malloc`/`free` (globální halda), `printf` (sdílený výstup a buffer), funkce nastavující `errno`.

**Řešení v RTOS:**
- používat reentrantní varianty (`strtok_r`, `localtime_r`),
- chránit volání **mutexem** (wrapper kolem `printf`),
- vlastní úloha jako jediný vlastník (gatekeeper task: logování přes frontu),
- newlib reentrance (`configUSE_NEWLIB_REENTRANT`, `_reent` struktura v TCB),
- thread-safe alokátor (FreeRTOS `pvPortMalloc`).

## 9.6 Stavba RTOS na Cortex-M

*Zdroj:* [Skripta, str. 175](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180)


### 1. Hardwarové bloky Cortex-M pro RTOS

> **⚡ Rychlá odpověď**
>
> - **MSP a PSP:** jádro a ISR vs. úlohy. **Thread/Handler mode:** oddělení úloh od jádra.
> - **SysTick:** tik. **PendSV:** přepnutí kontextu. **SVC:** start první úlohy, systémová volání.
> - **NVIC** a automatické ukládání rámce: polovinu přepnutí udělá hardware.

**📝 Vysvětlení**

- **Dva ukazatele zásobníku MSP a PSP:** jádro a ISR běží na MSP, úlohy na PSP. Každá úloha má vlastní zásobník a přepnutí je jen změna PSP.
- **Thread a Handler mode** (privilegovaný a neprivilegovaný, bit CONTROL): oddělení úloh od jádra RTOS.
- **SysTick:** periodické přerušení (tik), časová základna pro delay, timeouty a time slicing.
- **PendSV:** odložitelné přerušení s nejnižší prioritou, ve kterém se přepíná kontext.
- **SVC:** systémové volání (start první úlohy, přechod do privilegovaného režimu).
- **NVIC** (priority, BASEPRI pro kritické sekce) a **automatické ukládání rámce** při výjimce.

Jsou klíčové, protože přepnutí kontextu = uložení registrů a změna PSP v obsluze výjimky. Hardware polovinu práce udělá sám a priority zajistí, že se přepíná bezpečně.

### 2. Proč přepnutí v PendSV, ne v SysTicku

> **⚡ Rychlá odpověď**
>
> SysTick může přerušit jinou ISR a přepnutí uprostřed ní by poškodilo rámec. **PendSV má nejnižší prioritu**, takže proběhne až po všech přerušeních; SysTick jen nastaví jeho pending bit.

**📝 Vysvětlení**

SysTick (nebo jiné ISR) může přijít, když běží **jiné přerušení** s nižší prioritou. Kdybychom přepnuli kontext přímo v něm, vrátili bychom se do jiné úlohy uprostřed obsluhy přerušení, čímž by se poškodil stack frame (usage fault, rozbitý stav).

**PendSV má nejnižší prioritu**, takže se vykoná, **až všechna ostatní přerušení doběhnou** (tail-chaining). Přepíná se jen při návratu do Thread mode. SysTick, ISR nebo API jen **nastaví pending PendSV** (rozhodne o přepnutí) a samotné přepnutí proběhne bezpečně a jednou, i když přepnutí požadovalo víc zdrojů.

### 3. `stack_ptr` jako první položka TCB

> **⚡ Rychlá odpověď**
>
> Na offsetu 0 je adresa TCB zároveň adresou uloženého PSP. Assembler v PendSV tak nepotřebuje offsety a nezávisí na zbytku struktury.

**📝 Vysvětlení**

Obsluha PendSV v **assembleru** potřebuje rychle uložit a načíst PSP úlohy. Když je `stack_ptr` **na offsetu 0**, adresa TCB je zároveň adresou uloženého ukazatele zásobníku: `LDR R1, [current_tcb]` → `STR R0, [R1]` (uložit PSP) a `LDR R0, [R1]` (načíst PSP). Odpadají offsety a kód nezávisí na layoutu zbytku struktury, který se v C může měnit.

### 4. Výběr nejvyšší připravené priority v O(1)

> **⚡ Rychlá odpověď**
>
> RTOS drží **bitovou mapu připravených priorit** a nejvyšší najde jednou instrukcí: `prio = 31 - __CLZ(ready_mask)`. Čas je konstantní bez ohledu na počet úloh.

**📝 Vysvětlení**

RTOS udržuje **bitovou mapu připravených priorit** (`ready_mask`, bit $p$ = 1, pokud existuje připravená úloha priority $p$) a pro každou prioritu seznam úloh. Nejvyšší připravená priorita se najde instrukcí **`CLZ`** (Count Leading Zeros): `prio = 31 - __CLZ(ready_mask)`. Je to jedna instrukce, takže výběr trvá **konstantní čas** nezávisle na počtu úloh a priorit (do 32). Pak se vezme první úloha ze seznamu této priority.

### 5. Registry v PendSV vs. hardware; EXC_RETURN

> **⚡ Rychlá odpověď**
>
> - **Hardware:** R0–R3, R12, LR, PC, xPSR na PSP. **PendSV:** R4–R11 a výměna PSP v TCB.
> - **EXC_RETURN** (např. `0xFFFFFFFD`) říká, kam se vrátit: Thread mode, zásobník PSP, rámec s FPU nebo bez.

**📝 Vysvětlení**

- **Hardware** při vstupu do PendSV uloží na PSP běžící úlohy **R0–R3, R12, LR, PC, xPSR** (při použití FPU lazy stacking S0–S15 a FPSCR).
- **Obsluha PendSV** uloží **R4–R11** (a při FPU S16–S31) na PSP staré úlohy, uloží PSP do TCB, vybere novou úlohu, načte její PSP a obnoví R4–R11.
- **EXC_RETURN** (hodnota v LR při výjimce, např. `0xFFFFFFFD`) říká hardwaru, **kam a jak se vrátit**: do Thread mode, **se zásobníkem PSP**, s rámcem FPU nebo bez něj. Instrukce `BX LR` s touto hodnotou spustí hardwarové obnovení rámce z (nového) PSP a skok do nové úlohy. U úloh s FPU se EXC_RETURN ukládá do TCB.

### 6. Rozpočet zásobníku úlohy a detekce přetečení

> **⚡ Rychlá odpověď**
>
> - **Rozpočet:** nejhlubší volání + rámec výjimky (8 slov, s FPU 26) + kontext RTOS (R4–R11) + rezerva.
> - **Canary:** kontrola vzoru na dně při přepnutí. **High-water mark:** změří nevyužitou rezervu.
> - **MPU:** guard region vyvolá fault ihned při přetečení.

**📝 Vysvětlení**

**Rozpočet:**
- nejhlubší zanoření volání (lokální proměnné, uložené registry, argumenty) přes všechny cesty,
- **rámec výjimky** (8 slov, nebo 26 s FPU) při přerušení nebo přepnutí kontextu,
- **kontext uložený RTOS** (R4–R11, případně S16–S31),
- případné vnořené ISR, pokud běží na PSP (na Cortex-M jdou na MSP),
- bezpečnostní rezerva.

**Detekce:**
- **vzorek (canary):** na dně zásobníku je známý vzor (`0xA5A5A5A5`) a při přepnutí kontextu se kontroluje, zda nebyl přepsán (`configCHECK_FOR_STACK_OVERFLOW = 2`),
- **high-water mark:** zásobník se vyplní vzorem a měří se, kolik zůstalo nepřepsáno (`uxTaskGetStackHighWaterMark`), takže víme minimální rezervu za běhu,
- **MPU:** guard region pod zásobníkem bez přístupu znamená, že přetečení okamžitě vyvolá MemManage fault (hardwarově a ihned, ne až při kontrole). Na ARMv8-M je to `PSPLIM`.

### 7. Minimalistické API vs. FreeRTOS

> **⚡ Rychlá odpověď**
>
> - `task_create` → `xTaskCreate`, `task_sleep` → `vTaskDelay`, `mutex_lock` → `xSemaphoreTake`, `queue_send` → `xQueueSend`.
> - FreeRTOS přidává timeouty, dědění priority, semafory a notifikace, softwarové časovače, `FromISR`, tickless idle, hooky a schémata haldy.

**📝 Vysvětlení**

| Minimalistický RTOS | FreeRTOS |
|---|---|
| vytvoření úlohy (`task_create`) | `xTaskCreate` / `xTaskCreateStatic` |
| uspání (`task_sleep`) | `vTaskDelay` / `vTaskDelayUntil` |
| zamčení mutexu (`mutex_lock`) | `xSemaphoreTake(mutex, timeout)` |
| odeslání do fronty (`queue_send`) | `xQueueSend` / `xQueueSendFromISR` |

**FreeRTOS přidává:**
- timeouty na všech blokujících voláních,
- dědění priority u mutexů, rekurzivní mutexy,
- semafory, event groups, notifikace úloh, stream a message buffery,
- **softwarové časovače** (timer task),
- varianty `FromISR`, tickless idle (nízká spotřeba),
- hooky (idle, tick, malloc failed, stack overflow),
- více schémat haldy a statickou alokaci,
- runtime statistiky a trace, MPU port, SMP, rozsáhlé portování a certifikovanou variantu (SafeRTOS).

## 9.7 FreeRTOS, paměť a nasazení

*Zdroj:* [Skripta, str. 178](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183)


### 1. Schémata haldy

> **⚡ Rychlá odpověď**
>
> - **heap_1:** jen alokace. **heap_2:** s `free`, bez slučování. **heap_4:** se slučováním. **heap_5:** více oblastí paměti.
> - Kritické systémy: **statická alokace** nebo heap_1; spotřeba je známá předem a nehrozí fragmentace ani selhání za běhu.

**📝 Vysvětlení**

- **heap_1:** jen alokace, **žádné `free`**. Deterministické, bez fragmentace, nejjednodušší. Pro systémy, které vše vytvoří při startu.
- **heap_2:** alokace i uvolnění (best-fit), ale **bez slučování** sousedních bloků. Fragmentace při různých velikostech. Zastaralé.
- **heap_4:** first-fit **se slučováním** volných bloků. Omezuje fragmentaci a je univerzální.
- **heap_5:** jako heap_4, ale halda může být složena z **více nesouvislých oblastí** paměti (interní SRAM + externí SDRAM).

**Kritické systémy** volí **statickou alokaci** (`xTaskCreateStatic`, `configSUPPORT_DYNAMIC_ALLOCATION 0`) nebo **heap_1**. Spotřeba paměti je známá při překladu nebo startu, nemůže dojít k fragmentaci ani selhání alokace za běhu, chování je deterministické a ověřitelné, a to vyžadují normy (MISRA, IEC 61508).

### 2. Proč nelze ladit krokováním; statistiky a trasování

> **⚡ Rychlá odpověď**
>
> Breakpoint **mění časování**, takže chyby souběhu zmizí nebo se změní (heisenbug). Místo toho runtime statistiky (`vTaskGetRunTimeStats`, high-water mark), trasování (Tracealyzer, SystemView) a log přes RTT/ITM.

**📝 Vysvětlení**

Zastavení na breakpointu **mění časování**: ostatní úlohy, přerušení a hardware (časovače, komunikace, motory) běží dál nebo se zastaví nekonzistentně. Chyby souběhu (race condition, deadlock, inverze priorit) jsou **závislé na načasování** a krokováním zmizí nebo se změní (heisenbug). Watchdog navíc resetuje.

**Místo toho:**
- **runtime statistiky:** `vTaskGetRunTimeStats` (podíl CPU na úlohu přes čítač DWT nebo časovač), `uxTaskGetSystemState`, high-water mark zásobníků, volná halda,
- **trasování:** Percepio Tracealyzer, SEGGER SystemView (záznam přepnutí kontextu, přerušení a volání API s časovými značkami na časové ose), trace makra FreeRTOS (`traceTASK_SWITCHED_IN`),
- logování přes **RTT/ITM** s minimálním vlivem, přepínání GPIO pro měření osciloskopem nebo logickým analyzátorem,
- assert, hooky (stack overflow, malloc failed).

### 3. Superloop vs. RTOS

> **⚡ Rychlá odpověď**
>
> - **RTOS:** více úloh s různými termíny, nízká latence vysokých priorit, blokující operace, middleware. Jinak **superloop**.
> - **Režie:** RAM na zásobníky a TCB, Flash ~5–10 kB, přepínání a tik.
> - **Rizika:** race conditions, inverze priorit, deadlock, přetečení zásobníku.

**📝 Vysvětlení**

**Kritéria:**
- **počet úloh a různost period a termínů:** málo a jednoduché úlohy → superloop, mnoho s různými termíny → RTOS,
- **požadavky na latenci a determinismus vysokých priorit:** preempce RTOS,
- **blokující operace** (komunikace, čekání na periferie), které by v superloopu zdržovaly,
- **modularita a týmový vývoj**, middleware (TCP/IP, USB, souborový systém) obvykle vyžaduje RTOS,
- **paměť** (RAM na zásobníky) a výkon MCU,
- požadavky na **certifikaci**.

**Režie RTOS:** RAM (zásobník a TCB na každou úlohu, fronty), Flash (jádro ~5–10 kB), čas přepnutí kontextu a tiku (µs), spotřeba (tik budí, řeší tickless).

**Rizika:** souběh a race conditions, inverze priorit, deadlock, přetečení zásobníku úlohy, špatné priority (vyhladovění), nesprávné volání API z ISR, náročnější ladění a analýza.
