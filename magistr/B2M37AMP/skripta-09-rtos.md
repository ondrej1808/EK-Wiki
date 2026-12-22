# Skripta 9: RTOS: souběžnost, plánování a vlastnictví zdrojů

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 166](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=171) až 181; [Prezentace 9](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Real-time = včas, ne rychle.** Hard: zmeškání je selhání. Soft: zhorší se kvalita. Rozhoduje nejhorší případ (WCET).
> - **Úloha:** $C$ (doba běhu), $T$ (perioda), $D$ (termín), $\varphi$ (posun). $U = \sum C_i/T_i \le 1$ je nutná podmínka.
> - **RMS:** kratší perioda = vyšší priorita. Postačující mez $U \le n(2^{1/n}-1)$: 1; 0,828; 0,780; … → 0,693.
> - **RTA:** $R_i = C_i + \sum_{j \in hp(i)} \lceil R_i/T_j \rceil C_j$, iteruj od $R_i = C_i$, plánovatelné při $R_i \le D_i$. Nutná i postačující.
> - **EDF:** dynamicky nejbližší termín, zvládne $U = 1$, při přetížení se chová nepředvídatelně.
> - **Stavy:** RUNNING, READY, BLOCKED, SUSPENDED. Preemptivní plánovač spouští vždy nejvyšší připravenou prioritu.
> - **Synchronizace:** mutex (vlastník, dědění priority), semafor (signál, počet zdrojů), fronta (data), notifikace (nejlevnější signál 1:1). V ISR jen varianty `…FromISR`.
> - **Inverze priority:** H čeká na L a M předběhne L. Řešení: dědění, nebo strop priority. **Uváznutí:** 4 Coffmanovy podmínky, stačí porušit jednu (pořadí zámků).
> - **Cortex-M:** SysTick rozhoduje kdy, PendSV (nejnižší priorita) přepíná: uloží R4–R11 na PSP, vymění PSP, obnoví. Zbytek uloží hardware.

---

## 9.1 Proč RTOS

*Zdroj:* [Skripta, str. 166](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=171)


### 1. „Rychlý“ vs. „real-time“ systém

**Rychlý** systém má vysoký **průměrný** výkon a propustnost. **Real-time** systém **zaručuje**, že každá odezva přijde **včas**, tedy do daného termínu (deadline), i v nejhorším případě. Korektnost závisí na správném výsledku **a** na čase jeho doručení. Real-time systém nemusí být rychlý (deadline může být 100 ms), ale musí být **deterministický a předvídatelný**.

### 2. Hard a soft real-time

**Hard** (zmeškání termínu = selhání, škoda, ohrožení):
- **airbag:** nafouknutí musí proběhnout do ~30 ms po nárazu, později je zbytečné nebo nebezpečné,
- **řízení motoru nebo ABS:** pozdní reakce může zničit motor nebo způsobit nehodu, protože regulační smyčka ztratí stabilitu.

**Soft** (zmeškání = zhoršení kvality, systém funguje dál):
- **přehrávání videa nebo audia:** vypadlý snímek je jen nepříjemný,
- **aktualizace displeje a UI:** zpoždění odezvy snižuje komfort, ale nic se nestane.

### 3. Nejhorší případ místo průměru

Plánovatelnost musí zaručit **každou** instanci úlohy. Průměr říká, že většinou se termín stihne, ale v nejhorším případě (souběh přerušení, nejdelší cesta kódem, cache miss) by se zmeškal, což je u hard real-time nepřípustné. Analýza proto používá **WCET** a nejhorší kombinaci aktivací (kritický okamžik).

### 4. Aperiodická vs. sporadická úloha

- **Aperiodická:** aktivuje se v nepředvídatelných okamžicích **bez omezení** četnosti (např. povel obsluhy).
- **Sporadická:** také nepravidelná, ale s **garantovaným minimálním odstupem** mezi aktivacemi (minimal inter-arrival time), např. tlačítko s debouncem.

Pro **analýzu** je rozdíl zásadní. Sporadickou úlohu lze v nejhorším případě modelovat jako **periodickou** s periodou = minimální odstup, a tak zahrnout do testu plánovatelnosti (hard garance). U aperiodické úlohy bez omezení nelze zátěž shora omezit a garanci dát nelze. Řeší se serverem (polling nebo sporadický server) nebo nejnižší prioritou.

### 5. Tři vrstvy souběhu a primitiva RTOS

1. **Plánování (kdo má procesor):** úlohy a priority, **plánovač** (preempce, `vTaskDelay` pro periodu).
2. **Synchronizace a vzájemné vyloučení (sdílené zdroje):** **mutex** (s děděním priority), kritická sekce.
3. **Komunikace a signalizace (předávání dat a událostí):** **fronta** (queue), **semafor** a **notifikace** úlohy, event group.

## 9.2 Úlohy a čas

*Zdroj:* [Skripta, str. 167](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172)


### 1. Časové parametry periodické úlohy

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

### 2. Proč WCET a ne průměr

Hard real-time musí zaručit termín pro **každou** instanci. Pokud by analýza použila průměrnou dobu běhu, delší běh (nejhorší vstup nebo cesta) by mohl způsobit zmeškání, které analýza nepředpověděla. **WCET** je horní mez, takže pokud test projde s WCET, projde vždy.

### 3. Proč je WCET obtížné určit

- **cesty kódem** závislé na datech (větvení, počet iterací smyček),
- **cache, prefetch, pipeline a predikce skoků:** doba instrukce závisí na historii,
- **wait states Flash**, soupeření o sběrnici s DMA a dalšími jádry,
- **přerušení a preempce**, které běh protáhnou,
- volání knihoven s neznámou dobou (`malloc`, `printf`).

Měření pokryje jen testované případy a nemusí zachytit skutečné maximum. Statická analýza je složitá a pesimistická. V praxi se kombinuje měření (DWT `CYCCNT`, profiler) s rezervou a statickou analýzou.

### 4. Kdy superloop přestává stačit

Superloop volá úlohy postupně v jedné smyčce, takže **latence** úlohy = součet doby všech ostatních. S více úlohami s **různými periodami a termíny**:
- úloha s krátkou periodou musí čekat, až doběhne dlouhá úloha (nelze ji přerušit),
- periody se ručně skládají přes čítače a stavové automaty a kód se zamotá,
- dlouhé výpočty se musí ručně rozsekat na kousky,
- přidání úlohy mění časování všech ostatních a timing je křehký a těžko analyzovatelný.

### 5. Foreground/background

**Foreground** = **ISR** (rychlá reakce na události, krátká obsluha, předání dat). **Background** = **hlavní smyčka** (zpracování). Řeší **rychlou odezvu** na události bez čekání na průchod smyčkou.

**Mez:** pozadí je stále jeden sekvenční superloop, takže zpracování (ne odezva) má latenci celé smyčky a nemá priority. ISR musí být krátké, jinak zdržují ostatní. Přesun práce do ISR rozbíjí latenci. Sdílená data mezi ISR a smyčkou vyžadují kritické sekce. S rostoucím počtem úloh s různými termíny se problém superloopu vrací.

## 9.3 Plánovatelnost

*Zdroj:* [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174)


### 1. Utilizace a podmínka $U \le 1$

$U = \sum_{i=1}^{n} \dfrac{C_i}{T_i}$ je podíl času procesoru, který úlohy potřebují.

$U \le 1$ je **nutná podmínka**: pokud $U > 1$, úlohy potřebují víc času, než procesor má, a nelze je stihnout žádným plánovačem. Pro **EDF** (s $D = T$) je to i podmínka postačující. Pro pevné priority (RMS) to nestačí.

### 2. Rate-monotonic a Liuova–Laylandova mez

**Rate-monotonic (RMS):** úloha s **kratší periodou dostane vyšší prioritu** (statické priority). Pro $D = T$ je to optimální přiřazení pevných priorit.

**Liuova–Laylandova mez:** sada $n$ úloh je plánovatelná pomocí RMS, pokud $U \le n(2^{1/n} - 1)$. Pro $n=1$: 1, $n=2$: 0,828, $n=3$: 0,780, a pro $n \to \infty$ mez **konverguje k $\ln 2 \approx 0{,}693$**.

### 3. LL test: postačující podmínka; analýza doby odezvy

Liuův–Laylandův test je **postačující, ne nutná podmínka**. Pokud $U$ je pod mezí, sada je jistě plánovatelná. Pokud je nad mezí (např. 0,85), **nelze rozhodnout**: sada může být plánovatelná (např. harmonické periody jsou plánovatelné až do $U=1$).

**Analýza doby odezvy (RTA)** spočítá přesnou nejhorší dobu odezvy každé úlohy:
$R_i = C_i + \sum_{j \in hp(i)} \left\lceil \dfrac{R_i}{T_j} \right\rceil C_j$
a řeší se iterací od $R_i^{(0)} = C_i$ do ustálení. Sada je plánovatelná, právě když $R_i \le D_i$ pro všechna $i$ (nutná i postačující podmínka pro pevné priority).

**Člen se stropem** $\lceil R_i/T_j \rceil$ je **počet aktivací** úlohy $j$ s vyšší prioritou během intervalu $R_i$. Každá aktivace přeruší úlohu $i$ a přidá interferenci $C_j$. Strop (zaokrouhlení nahoru) zohlední, že i částečně začatá perioda přinese celou instanci.

### 4. Deadline-monotonic

**Deadline-monotonic (DMS):** vyšší priorita pro **kratší relativní termín $D$**. Použije se, když **$D < T$** (termín je kratší než perioda, např. úloha se spouští každých 100 ms, ale musí odpovědět do 10 ms). Pro $D \le T$ je DMS optimální přiřazení pevných priorit a pro $D = T$ splývá s RMS.

Utilizační mez pro $D < T$ neplatí, protože utilizace $C/T$ nezohledňuje, že práci je nutné dokončit v kratším okně $D$. Úloha s malou utilizací může mít velmi těsný termín. Plánovatelnost se proto ověřuje **RTA** ($R_i \le D_i$), případně hustotou $\sum C_i/D_i$ (pesimistické).

### 5. $U = 0{,}9$ s RMS

$U = 0{,}9 \le 1$, takže nutná podmínka je splněná. Ale $0{,}9 > \ln 2 \approx 0{,}69$ (i nad mezí pro malé $n$, např. 0,78 pro $n=3$), takže **LL test nerozhodne**. Sada může, ale nemusí být plánovatelná.

**Přesné ověření:** **analýza doby odezvy** pro každou úlohu (iterace $R_i$ a kontrola $R_i \le D_i$), nebo přesný test (Lehoczky) v bodech plánování. Případně ověřit harmonické periody (pak stačí $U \le 1$). Simulace přes hyperperiodu s kritickým okamžikem (všechny úlohy aktivované současně) je doplněk.

## 9.4 Architektury

*Zdroj:* [Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175)


### 1. Architektury od nejjednodušší

1. **Superloop (polling):** **přínos** je maximální jednoduchost bez režie. **Cena** je latence = délka smyčky, bez priorit a se zamotaným časováním.
2. **Foreground/background (přerušení + smyčka):** **přínos** je rychlá reakce na události. **Cena** jsou kritické sekce, zpracování stále bez priorit a nutnost krátkých ISR.
3. **Kooperativní multitasking:** **přínos** jsou úlohy jako samostatné funkce se stavem a jednoduchá synchronizace (přepíná se jen v definovaných bodech). **Cena:** latence závisí na nejdelší úloze a jedna zaseknutá úloha zablokuje vše.
4. **Preemptivní multitasking (RTOS):** **přínos** jsou priority, deterministická odezva vysokých priorit, analyzovatelnost (RMS/RTA) a modularita. **Cena** je režie přepínání a paměti (zásobník na úlohu), složitost a rizika souběhu (race conditions, inverze priorit, deadlock).

### 2. Kooperativní vs. preemptivní plánování

- **Kooperativní:** úloha se procesoru **vzdá sama** (`yield`, blokování). Plánovač ji nemůže přerušit, takže latence vysoké priority závisí na nejdelším úseku jiné úlohy. Je to méně souběhu a jednodušší sdílení dat.
- **Preemptivní:** plánovač **odebere procesor** běžící úloze, jakmile je připravena úloha s vyšší prioritou (po přerušení nebo tiku). Odezva vysokých priorit nezávisí na nižších úlohách, ale sdílená data vyžadují ochranu (mutex, kritická sekce).

### 3. Úlohy stejné priority

Plánovač je střídá **round-robin s časovým kvantem (time slicing)**. Při každém tiku SysTick (pokud je zapnuto `configUSE_TIME_SLICING`) přepne na další připravenou úlohu stejné priority. Bez time slicingu běží úloha, dokud se sama nezablokuje nebo neuvolní procesor (`taskYIELD`).

### 4. Stavy úlohy a přechody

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

Při vstupu do výjimky (PendSV) **hardware** automaticky uloží na zásobník úlohy (PSP) **R0–R3, R12, LR, PC, xPSR** (případně S0–S15 a FPSCR). Jsou to caller-saved registry podle AAPCS, které by ISR jako C-funkce mohla změnit.

**RTOS** (obsluha PendSV v assembleru) uloží **R4–R11** (případně S16–S31) a uloží **PSP** do TCB. Pro novou úlohu je obnoví.

Rozdělení je dané tím, že hardware ukládá jen to, co je nutné pro každé přerušení (krátká latence). Ostatní registry ukládá jen přepnutí kontextu, které je potřebuje (callee-saved by C-kód obnovil sám, ale při přepnutí úlohy se nikdy nevracíme do stejného kontextu).

## 9.5 Synchronizace a komunikace

*Zdroj:* [Skripta, str. 172](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177)


### 1. Read-modify-write hazard na `count++`

`count++` se přeloží na `LDR` → `ADD` → `STR`. Úloha A načte `count = 5`. Před zápisem ji preemptuje B, která načte 5, zvýší a zapíše 6. A pak dokončí a zapíše také 6. **Jedno zvýšení se ztratilo** (lost update).

**Kritická sekce** (zákaz přerušení nebo preempce, `taskENTER_CRITICAL()`, případně mutex) zajistí, že celá sekvence proběhne **atomicky**, bez přerušení jiným kontextem, který s `count` pracuje.

### 2. Životní cyklus mutexu se dvěma úlohami

1. Úloha A si **vezme mutex** (`xSemaphoreTake`), stane se vlastníkem a vstoupí do kritické sekce.
2. Úloha B (třeba s vyšší prioritou) se pokusí mutex vzít, ale je obsazený, takže B přejde do **Blocked** (čeká ve frontě mutexu). Při dědění priority A dočasně zdědí prioritu B.
3. A dokončí práci a **vrátí mutex** (`xSemaphoreGive`). Jen vlastník ho smí vrátit.
4. Mutex se předá čekající úloze s nejvyšší prioritou: **B přejde do Ready** (a případně hned preemptuje A) a stane se vlastníkem. A se vrátí na původní prioritu.
5. B dokončí a mutex vrátí.

### 3. Inverze priority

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

| | Dědění priority (PIP) | Strop priority (PCP / ICPP) |
|---|---|---|
| Princip | **reaktivní:** vlastník zdědí prioritu nejvyšší úlohy, která na mutex **čeká** | **proaktivní:** každý mutex má strop = max. priorita úloh, které ho používají; vlastník ji dostane **hned při zamčení** |
| Uváznutí | **nebrání** deadlocku (vnořené zámky v opačném pořadí) | **brání** deadlocku i řetězenému blokování |
| Blokování $B_i$ | úloha může být blokována vícekrát (řetězově, jednou na každý zámek) | úloha je blokována **nejvýše jednou**, nejvýše délkou jedné kritické sekce |
| Režie | dynamická, implementována ve FreeRTOS mutexu | nutná statická znalost, kdo co používá |

### 5. Uváznutí (deadlock): Coffmanovy podmínky a prevence

Deadlock vzniká, jen když platí **všechny čtyři** podmínky:
1. **Vzájemné vyloučení:** zdroj může mít jen jeden vlastník. *Prevence:* sdílet bez zámku (lock-free, vlastník a fronta zpráv).
2. **Drž a čekej (hold and wait):** úloha drží zdroj a čeká na další. *Prevence:* brát všechny zdroje najednou, nebo před čekáním uvolnit držené.
3. **Bez odebrání (no preemption):** zdroj nelze násilím odebrat. *Prevence:* `take` s **timeoutem**, při neúspěchu vše uvolnit a zkusit znovu.
4. **Cyklické čekání:** A čeká na B a B na A. *Prevence:* **globální pořadí zámků** (všichni zamykají ve stejném pořadí), případně protokol stropu priority.

### 6. Mutex, binární semafor, fronta, notifikace

- **Mutex:** **vzájemné vyloučení** sdíleného zdroje (sběrnice, struktura). Má vlastníka a dědění priority. Nepoužívá se z ISR.
- **Binární semafor:** **signalizace události**, typicky z ISR do úlohy („data připravena“). Nemá vlastníka ani dědění priority. Signalizuje jeden kontext a čeká jiný.
- **Fronta:** **předávání dat** (kopie zpráv) mezi úlohami nebo z ISR, s bufferováním a blokováním producenta nebo konzumenta. Dává oddělení a vlastnictví dat.
- **Přímá notifikace (task notification):** **nejrychlejší a nejúspornější** signalizace nebo předání jednoho čísla **konkrétní úloze** (jeden příjemce). Nahrazuje binární nebo počítací semafor bez samostatného objektu.

### 7. Odložené zpracování přerušení; API z ISR

**Vzor:** ISR jen **potvrdí příznak, převezme data** (do bufferu) a **signalizuje úlohu** (`xSemaphoreGiveFromISR`, `vTaskNotifyGiveFromISR`, `xQueueSendFromISR`), pak skončí. Obslužná úloha (s vhodnou prioritou) čeká blokovaně a provede náročné zpracování. Volitelně se na konci ISR vyvolá přepnutí kontextu (`portYIELD_FROM_ISR(xHigherPriorityTaskWoken)`), aby se úloha spustila hned po ISR.

**Pravidla:**
- z ISR volat **jen funkce s příponou `FromISR`**, protože neblokují a jsou bezpečné vůči kontextu přerušení,
- **nikdy neblokovat** (žádný timeout, mutex ani `vTaskDelay`),
- priorita ISR, která volá RTOS API, musí být **nižší (číselně vyšší)** než `configMAX_SYSCALL_INTERRUPT_PRIORITY`. Vyšší priority RTOS API volat nesmí, ale nejsou nikdy maskovány (nulová latence).

### 8. Reentrantní funkce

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

- **Dva ukazatele zásobníku MSP a PSP:** jádro a ISR běží na MSP, úlohy na PSP. Každá úloha má vlastní zásobník a přepnutí je jen změna PSP.
- **Thread a Handler mode** (privilegovaný a neprivilegovaný, bit CONTROL): oddělení úloh od jádra RTOS.
- **SysTick:** periodické přerušení (tik), časová základna pro delay, timeouty a time slicing.
- **PendSV:** odložitelné přerušení s nejnižší prioritou, ve kterém se přepíná kontext.
- **SVC:** systémové volání (start první úlohy, přechod do privilegovaného režimu).
- **NVIC** (priority, BASEPRI pro kritické sekce) a **automatické ukládání rámce** při výjimce.

Jsou klíčové, protože přepnutí kontextu = uložení registrů a změna PSP v obsluze výjimky. Hardware polovinu práce udělá sám a priority zajistí, že se přepíná bezpečně.

### 2. Proč přepnutí v PendSV, ne v SysTicku

SysTick (nebo jiné ISR) může přijít, když běží **jiné přerušení** s nižší prioritou. Kdybychom přepnuli kontext přímo v něm, vrátili bychom se do jiné úlohy uprostřed obsluhy přerušení, čímž by se poškodil stack frame (usage fault, rozbitý stav).

**PendSV má nejnižší prioritu**, takže se vykoná, **až všechna ostatní přerušení doběhnou** (tail-chaining). Přepíná se jen při návratu do Thread mode. SysTick, ISR nebo API jen **nastaví pending PendSV** (rozhodne o přepnutí) a samotné přepnutí proběhne bezpečně a jednou, i když přepnutí požadovalo víc zdrojů.

### 3. `stack_ptr` jako první položka TCB

Obsluha PendSV v **assembleru** potřebuje rychle uložit a načíst PSP úlohy. Když je `stack_ptr` **na offsetu 0**, adresa TCB je zároveň adresou uloženého ukazatele zásobníku: `LDR R1, [current_tcb]` → `STR R0, [R1]` (uložit PSP) a `LDR R0, [R1]` (načíst PSP). Odpadají offsety a kód nezávisí na layoutu zbytku struktury, který se v C může měnit.

### 4. Výběr nejvyšší připravené priority v O(1)

RTOS udržuje **bitovou mapu připravených priorit** (`ready_mask`, bit $p$ = 1, pokud existuje připravená úloha priority $p$) a pro každou prioritu seznam úloh. Nejvyšší připravená priorita se najde instrukcí **`CLZ`** (Count Leading Zeros): `prio = 31 - __CLZ(ready_mask)`. Je to jedna instrukce, takže výběr trvá **konstantní čas** nezávisle na počtu úloh a priorit (do 32). Pak se vezme první úloha ze seznamu této priority.

### 5. Registry v PendSV vs. hardware; EXC_RETURN

- **Hardware** při vstupu do PendSV uloží na PSP běžící úlohy **R0–R3, R12, LR, PC, xPSR** (při použití FPU lazy stacking S0–S15 a FPSCR).
- **Obsluha PendSV** uloží **R4–R11** (a při FPU S16–S31) na PSP staré úlohy, uloží PSP do TCB, vybere novou úlohu, načte její PSP a obnoví R4–R11.
- **EXC_RETURN** (hodnota v LR při výjimce, např. `0xFFFFFFFD`) říká hardwaru, **kam a jak se vrátit**: do Thread mode, **se zásobníkem PSP**, s rámcem FPU nebo bez něj. Instrukce `BX LR` s touto hodnotou spustí hardwarové obnovení rámce z (nového) PSP a skok do nové úlohy. U úloh s FPU se EXC_RETURN ukládá do TCB.

### 6. Rozpočet zásobníku úlohy a detekce přetečení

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

- **heap_1:** jen alokace, **žádné `free`**. Deterministické, bez fragmentace, nejjednodušší. Pro systémy, které vše vytvoří při startu.
- **heap_2:** alokace i uvolnění (best-fit), ale **bez slučování** sousedních bloků. Fragmentace při různých velikostech. Zastaralé.
- **heap_4:** first-fit **se slučováním** volných bloků. Omezuje fragmentaci a je univerzální.
- **heap_5:** jako heap_4, ale halda může být složena z **více nesouvislých oblastí** paměti (interní SRAM + externí SDRAM).

**Kritické systémy** volí **statickou alokaci** (`xTaskCreateStatic`, `configSUPPORT_DYNAMIC_ALLOCATION 0`) nebo **heap_1**. Spotřeba paměti je známá při překladu nebo startu, nemůže dojít k fragmentaci ani selhání alokace za běhu, chování je deterministické a ověřitelné, a to vyžadují normy (MISRA, IEC 61508).

### 2. Proč nelze ladit krokováním; statistiky a trasování

Zastavení na breakpointu **mění časování**: ostatní úlohy, přerušení a hardware (časovače, komunikace, motory) běží dál nebo se zastaví nekonzistentně. Chyby souběhu (race condition, deadlock, inverze priorit) jsou **závislé na načasování** a krokováním zmizí nebo se změní (heisenbug). Watchdog navíc resetuje.

**Místo toho:**
- **runtime statistiky:** `vTaskGetRunTimeStats` (podíl CPU na úlohu přes čítač DWT nebo časovač), `uxTaskGetSystemState`, high-water mark zásobníků, volná halda,
- **trasování:** Percepio Tracealyzer, SEGGER SystemView (záznam přepnutí kontextu, přerušení a volání API s časovými značkami na časové ose), trace makra FreeRTOS (`traceTASK_SWITCHED_IN`),
- logování přes **RTT/ITM** s minimálním vlivem, přepínání GPIO pro měření osciloskopem nebo logickým analyzátorem,
- assert, hooky (stack overflow, malloc failed).

### 3. Superloop vs. RTOS

**Kritéria:**
- **počet úloh a různost period a termínů:** málo a jednoduché úlohy → superloop, mnoho s různými termíny → RTOS,
- **požadavky na latenci a determinismus vysokých priorit:** preempce RTOS,
- **blokující operace** (komunikace, čekání na periferie), které by v superloopu zdržovaly,
- **modularita a týmový vývoj**, middleware (TCP/IP, USB, souborový systém) obvykle vyžaduje RTOS,
- **paměť** (RAM na zásobníky) a výkon MCU,
- požadavky na **certifikaci**.

**Režie RTOS:** RAM (zásobník a TCB na každou úlohu, fronty), Flash (jádro ~5–10 kB), čas přepnutí kontextu a tiku (µs), spotřeba (tik budí, řeší tickless).

**Rizika:** souběh a race conditions, inverze priorit, deadlock, přetečení zásobníku úlohy, špatné priority (vyhladovění), nesprávné volání API z ISR, náročnější ladění a analýza.
