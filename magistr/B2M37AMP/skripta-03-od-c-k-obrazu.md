# Skripta 3: Od C k běžícímu obrazu

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 58](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=63) až 85; [Prezentace 3](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Cesta kódu:** preprocesor → překladač (`.c` → `.o`) → linker (`.elf`) → `.bin`/`.hex`.
> - **Makra:** závorkuj argumenty i celý výraz, víc příkazů balí `do { } while (0)`. Lepší je `static inline` (typy, žádné dvojí vyhodnocení).
> - **`volatile`:** překladač nesmí přístup vynechat ani držet v registru. Nezaručuje atomicitu ani pořadí vůči jiným masterům.
> - **Optimalizace:** `-O0` ladění, `-O2` rychlost, `-Os` velikost, `-Og` ladění s optimalizací. Chyba, která se objeví až s `-O2`, bývá nedefinované chování nebo chybějící `volatile`.
> - **AAPCS:** R0–R3 argumenty a návratová hodnota, R4–R11 zachovává volaná funkce, R12, LR nezachovává. Zásobník zarovnaný na 8 B.
> - **Vrstvy:** aplikace → ovladač → HAL/registry. Dolů se volá, nahoru se signalizuje (příznak, callback). Ovladač přes handle, `static` skryje vnitřek modulu.
> - **MISRA-C:** kategorie mandatory (bez výjimky), required (odchylka jen s dokladem), advisory. Vynucuje statická analýza.
> - **Ladění:** SWD = 2 vodiče (SWDIO, SWCLK) + volitelně SWO. FPB breakpointy, DWT watchpointy a čítač taktů `CYCCNT`, ITM výpis přes SWO.

---

## 3.2 Preprocesor: od konstant po složité konstrukce

*Zdroj:* [Skripta, str. 60](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65)


### 1. Úrovně abstrakce přístupu k periferiím

1. **Přímé adresy** (`*(volatile uint32_t*)0x40020014`): maximální kontrola, ale nečitelné a náchylné k chybám.
2. **Registrové struktury CMSIS** (`GPIOA->ODR`): čitelné, bez režie. Stále vyžadují znalost registrů.
3. **LL (Low-Layer) knihovna:** tenké inline funkce, téměř bez režie, částečně přenositelné.
4. **HAL:** vysoká přenositelnost a rychlý vývoj, ale větší kód a režie a menší kontrola nad časováním.
5. **RTOS ovladače / middleware:** abstrakce zařízení (souborový systém, sokety).

Každá úroveň vyměňuje **výkon a kontrolu** za **přenositelnost a pohodlí**.

### 2. Síla a nebezpečí textové substituce

Preprocesor neví nic o typech a syntaxi C, jen nahrazuje text před překladem.

**Síla:** umí generovat kód, který by v C nešel. Operátor `##` slepuje tokeny, takže `#define IRQ(n) n##_IRQHandler` vytvoří jméno funkce. Dále jde o podmíněný překlad pro různé platformy a X-makra (jedna tabulka generuje enum i řetězce).

**Nebezpečí:** chybí typová kontrola, argument se vyhodnotí vícekrát (`MAX(i++, j)`), chyby v rozvinutém textu jsou nesrozumitelné a debugger makra nevidí. Slepením lze vytvořit neexistující identifikátor, který se odhalí až při linkování, nebo nechtěně trefit jiné jméno.

### 3. Závorky v makrech

Protože jde o textovou náhradu, priorita operátorů se aplikuje až na rozvinutý text:

```c
#define SQ(x) x*x
SQ(a+1)      // -> a+1*a+1 = 2a+1, ne (a+1)^2
#define DBL(x) (x)+(x)
10*DBL(3)    // -> 10*(3)+(3) = 33, ne 60
```

Správně je `#define SQ(x) ((x)*(x))`. Závorky kolem argumentu chrání vnitřek, závorky kolem celého výrazu chrání okolí.

### 4. Požadavky na ISR; rychlá ISR + odložené zpracování

ISR má být:
- **krátká a deterministická:** blokuje přerušení se stejnou a nižší prioritou a prodlužuje jejich latenci,
- **neblokující:** žádné čekání, `printf`, `malloc` ani `HAL_Delay`,
- **reentrantně bezpečná:** sdílená data jen jako `volatile` a atomicky,
- **musí smazat příznak** přerušení.

**Vzor:** ISR jen převezme data (např. bajt z UART do kruhového bufferu), nastaví příznak nebo pošle zprávu do fronty a skončí. Náročné zpracování (parsování, výpočty) proběhne v hlavní smyčce nebo v RTOS úloze (deferred processing, „bottom half“). Latence ostatních přerušení tak zůstane nízká.

### 5. `static inline` místo parametrického makra

`static inline` funkce:
- má **typovou kontrolu** argumentů a návratové hodnoty,
- vyhodnotí každý argument **jednou** (žádné vedlejší efekty `i++`),
- má vlastní rozsah proměnných a jde krokovat v debuggeru,
- s optimalizací vygeneruje stejný kód jako makro, tedy bez režie volání.

MISRA-C (směrnice Directive 4.9) doporučuje funkci místo makra všude, kde to jde.

## 3.3 Kompilátor: překlad a optimalizace

*Zdroj:* [Skripta, str. 63](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68)


### 1. Fáze překladu

1. **Preprocesor:** rozvine `#include` a `#define`, provede podmíněný překlad. Výstupem je čistý C (`.i`).
2. **Překladač:** syntaktická a sémantická analýza, optimalizace a generování assembleru (`.s`).
3. **Assembler:** převod na strojový kód. Vznikne objektový soubor (`.o`) s relokacemi a tabulkou symbolů.
4. **Linker:** spojí objekty a knihovny, vyřeší odkazy na symboly a podle linker skriptu umístí sekce na adresy (Flash, RAM). Výsledek je ELF a z něj bin/hex.

Oddělení umožňuje překládat soubory nezávisle (inkrementální překlad), kombinovat jazyky (C + asm) a používat předkompilované knihovny.

### 2. Prolog a epilog na `-O0`

**Prolog:** `push {r7, lr}`, alokace rámce (`sub sp, #n`), nastavení frame pointeru (`add r7, sp, #0`) a uložení argumentů z r0–r3 do rámce na zásobníku.

**Epilog:** uvolnění rámce, `pop {r7, pc}` (návrat).

Na zásobník se ukládá **LR** (jinak by vnořené volání ztratilo návratovou adresu), callee-saved registry, které funkce použije, a na `-O0` **všechny lokální proměnné**. Každá proměnná žije v paměti, aby ji debugger vždy našel, takže kód je pomalý, ale věrně odpovídá zdrojáku.

### 3. Transformace `-O2` u `sum()`

```c
int sum(const int *a, int n) { int s = 0; for (int i = 0; i < n; i++) s += a[i]; return s; }
```

- **Alokace do registrů:** `s`, `i` a ukazatel žijí v registrech, žádné load/store do zásobníku.
- **Strength reduction / ukazatelová aritmetika:** místo `a + i*4` se ukazatel inkrementuje (post-increment adresování `ldr r3, [r0], #4`).
- **Rozvinutí smyčky (unrolling)** a odstranění režie podmínky: méně skoků a lepší využití pipeline.
- **Odpočet k nule:** `subs` nastaví příznak, takže odpadne samostatné `cmp`.
- Případně **vektorizace** (SIMD).

Výsledek má méně instrukcí na prvek a méně přístupů do paměti i skoků.

### 4. `volatile` u čekací smyčky

```c
while (!(USART2->SR & USART_SR_TXE)) { }
```

Bez `volatile` by překladač registr přečetl **jednou** (z jeho pohledu se hodnota v cyklu nemění) a smyčku přeložil jako nekonečnou nebo ji úplně odstranil. Registr ale mění hardware. `volatile` vynutí nové čtení z adresy při každém průchodu (definice registrů v CMSIS jsou `__IO` = `volatile`).

### 5. `volatile` vs. bariéra vs. kritická sekce

- **`volatile`:** zákaz optimalizace přístupu pro **překladač** (každý přístup se provede). Řeší viditelnost změn z HW nebo ISR. Neřeší atomicitu ani pořadí vůči jiným proměnným.
- **Paměťová bariéra** (`__DMB`, `__DSB`, `__ISB`): zaručí **pořadí** a dokončení paměťových operací v hardwaru (write buffer, sběrnice), např. před spuštěním DMA nebo po změně konfigurace. Kompilátorová bariéra brání přeskládání překladačem.
- **Kritická sekce** (zákaz přerušení, mutex): zaručí **atomicitu** a vzájemné vyloučení posloupnosti operací (read-modify-write, konzistentní struktura).

## 3.4 Volací konvence (AAPCS)

*Zdroj:* [Skripta, str. 70](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75)


### 1. ABI

**ABI (Application Binary Interface)** je dohoda o binární úrovni: předávání argumentů a návratových hodnot, které registry se zachovávají, zarovnání a uspořádání datových typů a struktur, formát zásobníku a objektových souborů.

Musí ho dodržet všechny moduly, protože se spojují **až v binární podobě** linkerem. Funkce přeložená jiným překladačem, knihovna (libc, CMSIS-DSP) nebo assemblerový kód musí očekávat argumenty tam, kam je volající uložil. Jinak volání selže, aniž by si toho překladač všiml.

### 2. Caller-saved vs. callee-saved

- **Caller-saved (volatile, scratch):** volaná funkce je smí přepsat. Potřebuje-li volající jejich hodnotu po volání, musí si ji uložit sám. V AAPCS jsou to **R0–R3, R12** (a LR, xPSR, S0–S15).
- **Callee-saved:** volaná funkce je musí před návratem obnovit. V AAPCS jsou to **R4–R11** (a SP, S16–S31).

Rozdělení minimalizuje ukládání: krátké listové funkce vystačí se scratch registry.

### 3. Pevná konvence pro argumenty

Volající a volaný se překládají nezávisle, takže obě strany se musí shodnout bez vzájemné znalosti. V AAPCS:
- první **4 celočíselné argumenty** jdou v **R0–R3**, další na zásobník,
- 64bitové hodnoty jdou v páru registrů (R0:R1, zarovnané na sudý registr),
- **návratová hodnota** je v **R0**, případně v R0:R1 pro 64 bitů. Větší struktury vrací volaný přes skrytý ukazatel.
- Při hard-float ABI jdou float argumenty v S0–S15.

### 4. Osmibajtové zarovnání zásobníku

Na **rozhraní funkcí** (při volání veřejné funkce) musí být SP dělitelný 8. Instrukce LDRD/STRD a `double` (8 B) vyžadují zarovnání a knihovny s ním počítají. Přístup k `double` na nezarovnané adrese by byl pomalejší nebo by selhal.

`push {r4}` posune SP o 4 B, takže SP přestane být násobkem 8. Překladač proto ukládá sudý počet registrů (`push {r4, lr}`) nebo doplní výplň. Hardware při vstupu do výjimky zarovnání zajistí sám (bit `STKALIGN`).

### 5. Rámec zásobníku a hlídání přetečení

Zásobník roste dolů. Typický rámec od vyšších adres:
1. argumenty nad 4 (uložené volajícím),
2. návratová adresa (LR) a uložené callee-saved registry (R4–R11), případně frame pointer,
3. lokální proměnné,
4. výplň pro zarovnání a prostor pro argumenty dalšího volání.

**Hlídání přetečení:**
- **vzorek (canary/watermark):** dno zásobníku se vyplní známou hodnotou a kontroluje se, zda nebyla přepsána,
- **MPU region** pod zásobníkem (guard) vyvolá fault při zápisu,
- registr **PSPLIM/MSPLIM** (ARMv8-M),
- **statická analýza** hloubky (`-fstack-usage`, call graph).

## 3.5 Členění kódu: moduly, knihovny a ovladače

*Zdroj:* [Skripta, str. 72](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77)


### 1. Kompilační jednotka

Kompilační jednotka je **jeden `.c` soubor po zpracování preprocesorem**, tedy s rozvinutými hlavičkami. Překládá se samostatně do `.o`.

Jednotky komunikují jen přes **externí symboly** (funkce a globální proměnné bez `static`). Hlavička deklaruje rozhraní a linker přiřadí odkazy definicím. To je základ modularity: jednotka zveřejní rozhraní a skryje implementaci, dá se nezávisle překládat, testovat a nahradit.

### 2. Hlavička vs. zdroj; include guard; `static`

- **Hlavička (`.h`):** veřejné rozhraní, tedy prototypy funkcí, typy, konstanty, makra, `extern` deklarace. Žádné definice proměnných a kódu (kromě `static inline`).
- **Zdroj (`.c`):** definice funkcí a proměnných a vnitřní (privátní) části.
- **Include guard** (`#ifndef X_H / #define X_H / #endif` nebo `#pragma once`) brání vícenásobnému vložení hlavičky v jedné jednotce, a tím chybám redefinice.
- **`static` u funkce nebo globální proměnné** omezí viditelnost na jednu jednotku (interní linkage). Jde o zapouzdření, žádné kolize jmen a překladač může funkci lépe optimalizovat (inlining).

### 3. Neprůhledný typ (opaque handle)

V hlavičce je jen deklarace `typedef struct uart_s *uart_handle_t;` a struktura je definovaná až v `.c`. Uživatel pracuje jen s ukazatelem a ke členům se nedostane.

Modul tím získá:
- **zapouzdření:** volající nemůže měnit vnitřní stav obcházením API,
- **stabilní rozhraní:** změna struktury nevyžaduje změnu ani překlad volajícího kódu,
- možnost **více instancí** (více UARTů) se stejným API.

### 4. Skrytý stav a návratové kódy

Když ovladač skrývá vnitřní stav, volající nemůže zapsat nekonzistentní data ani přeskočit inicializaci a ovladač si invarianty hlídá sám. Volající závisí jen na rozhraní, takže implementaci lze měnit.

**Návratové kódy** (`enum { OK, BUSY, TIMEOUT, ERR_PARAM }`) dávají explicitní, jednotné a kontrolovatelné hlášení chyb bez výjimek. Volající může na chybu reagovat (opakovat, degradovat, zalogovat) a MISRA vyžaduje návratovou hodnotu testovat. Kód je robustnější a čitelnější.

### 5. Asynchronní ovladač: fronta a callback

- **Fronta:** ISR uloží přijatá data nebo událost do (kruhové) fronty a aplikace si je vyzvedne, až má čas (polling nebo blokující čtení v RTOS). Producent a konzument jsou oddělení.
- **Callback:** aplikace zaregistruje funkci a ovladač ji zavolá při dokončení (např. `HAL_UART_RxCpltCallback`). Pozor, callback běží v kontextu ISR, takže musí být krátký.

Obojí je realizace vzoru **„rychlá ISR + odložené zpracování“**: ISR jen předá data nebo signál a těžká práce proběhne mimo přerušení.

### 6. Oddělení HW vrstvy (HAL / BSP)

Logika aplikace volá abstraktní rozhraní (`led_set()`, `sensor_read()`). Přístup k registrům je soustředěný v tenké HW vrstvě.

- **Přenositelnost:** při změně MCU nebo desky se přepíše jen HW vrstva.
- **Testovatelnost:** HW vrstvu lze nahradit mockem nebo stubem a aplikační logiku testovat na PC (unit testy, CI) bez hardwaru.
- Lepší čitelnost a rozdělení práce.

## 3.6 Limity vestavného prostředí

*Zdroj:* [Skripta, str. 76](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81)


### 1. Velikost kódu a RAM jako rozpočet

MCU má pevnou Flash (stovky kB) a RAM (desítky kB) bez virtuální paměti a swapu. Přetečení znamená, že se program nevejde nebo za běhu spadne, a větší čip zvýší cenu při sériové výrobě.

**Sledování:**
- výstup `arm-none-eabi-size` (sekce text, data, bss),
- **map soubor** linkeru (co kolik zabírá),
- `-fstack-usage` a analýza call grafu pro zásobník, watermark haldy,
- kontroly v CI (alarm při překročení limitu).

### 2. WCET

**WCET (Worst-Case Execution Time)** je nejdelší možná doba běhu kódu přes všechny vstupy a stavy. Real-time systém musí stihnout deadline **vždy**, ne v průměru: jedno pozdní řízení airbagu nebo motoru je selhání.

Konstrukce, které WCET zhoršují nebo znemožňují jeho odhad:
- neomezené smyčky (čekání bez timeoutu),
- rekurze,
- `malloc`/`free` (nedeterministická doba),
- cache a predikce (proměnná doba),
- sdílené zdroje s blokováním (inverze priorit),
- dlouhé ISR a zákaz přerušení.

### 3. Proč ne `malloc`

- **Fragmentace haldy:** po dlouhém běhu alokace selže, i když je volné paměti dost.
- **Nedeterministická doba** alokace (WCET).
- Selhání se těžko řeší (není kam hlásit), hrozí únik paměti.
- Není thread-safe bez zámků a nesmí se volat z ISR.
- MISRA (pravidlo 21.3) ho zakazuje.

**Náhrady:**
- **statická alokace** (globální pole, struktury),
- **memory pool** s bloky pevné velikosti (O(1), bez fragmentace),
- alokace jen při inicializaci (nikdy se neuvolňuje),
- statické vytváření objektů RTOS.

### 4. Rekurze a přetečení zásobníku

Rekurze má hloubku závislou na datech, takže nelze staticky omezit spotřebu zásobníku. Zásobník je malý a bez ochrany přetečení tiše přepíše jiná data. Rekurzi navíc nezvládne statická analýza ani výpočet WCET. MISRA (pravidlo 17.2) ji zakazuje a nahrazuje se iterací.

**Hlídání:** vzorek nebo watermark (vyplnit vzorem a kontrolovat), MPU guard region, MSPLIM/PSPLIM, kontrola v RTOS (`configCHECK_FOR_STACK_OVERFLOW`) a statický výpočet hloubky.

### 5. Přetečení znaménkového vs. bezznaménkového čísla

- **Bezznaménkové** přetečení je v C **definované**: aritmetika modulo $2^n$ (wrap-around). Je předvídatelné a využívá se (časové rozdíly `now - start`).
- **Znaménkové** přetečení je **nedefinované chování (UB)**. Překladač smí předpokládat, že nenastane, a optimalizovat podle toho, např. odstranit kontrolu `if (x + 1 < x)` nebo vytvořit nekonečnou smyčku. Výsledek je nepředvídatelný a liší se podle optimalizace.

### 6. Vrstvy robustnosti

1. **Defenzivní programování:** kontrola parametrů a návratových kódů, `assert`, rozsahy, timeouty u všech čekání.
2. **Statická analýza a MISRA:** odhalí chyby před během.
3. **Hardwarová ochrana:** MPU (ochrana paměti a zásobníku), fault handlery (HardFault, MemManage, BusFault) s logováním a bezpečným stavem.
4. **Watchdog** (IWDG/WWDG): reset při zaseknutí.
5. **Bezpečný stav a obnova:** fail-safe výstupy, CRC paměti a konfigurace, brown-out reset, redundance.

## 3.7 MISRA-C: pravidla, vynucování a důsledky

*Zdroj:* [Skripta, str. 79](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84)


### 1. Co je MISRA-C

**MISRA-C** (Motor Industry Software Reliability Association) je soubor pravidel pro bezpečnou podmnožinu jazyka C pro kritické systémy. Normativně, případně jako de-facto požadavek, se vyžaduje v automotive (ISO 26262), železnici (EN 50128), letectví (DO-178C), zdravotnictví (IEC 62304) a průmyslu (IEC 61508).

Vyhýbá se třem kategoriím chování:
1. **nedefinované** (undefined behavior),
2. **nespecifikované** (unspecified, např. pořadí vyhodnocení argumentů),
3. **implementačně definované** (implementation-defined, např. velikost `int`, posun záporných čísel).

K tomu přidává omezení konstrukcí náchylných k chybám.

### 2. Kategorie pravidel a odchylka

- **Mandatory:** musí se dodržet vždy, odchylka není povolena.
- **Required:** musí se dodržet. Výjimka je možná jen formální odchylkou.
- **Advisory:** doporučení, dodržuje se podle uvážení a nedodržení se nemusí formálně dokumentovat.

**Odchylka (deviation)** je dokumentované a schválené porušení pravidla. Obsahuje pravidlo, místo, zdůvodnění (proč je to nutné a bezpečné), posouzení rizika a schválení (review). Zaznamená se v kódu (komentář nebo suppress) i v dokumentaci shody (compliance matrix).

### 3. Vynucování; statická analýza

Vynucuje se **nástroji statické analýzy** (PC-lint, Polyspace, Cppcheck MISRA addon, Helix QAC, LDRA) v CI, code review a kompilátorovými varováními (`-Wall -Wextra -Werror`).

Statická analýza je levnější, protože:
- prověří **všechny cesty kódem** bez spuštění a bez hardwaru,
- najde chybu brzy, kdy je oprava levná (cena opravy roste exponenciálně s fází),
- je automatická a opakovatelná.

Ladění na cíli najde jen chyby, které se náhodou projeví při testu, a vyžaduje HW i čas.

### 4. Ariane 5 a konverze

Ariane 5 (1996) se rozpadla 37 s po startu. Software inerciální navigace převzatý z Ariane 4 převáděl 64bitový `float` (horizontální rychlost) na **16bitové znaménkové celé číslo**. Hodnota byla u Ariane 5 vyšší, takže převod přetekl, vznikla neošetřená výjimka a selhaly obě redundantní jednotky (stejný kód).

Pravidla MISRA o **konverzích** (essential type model, zákaz implicitních zužujících konverzí, kontrola rozsahu) řeší třídu chyb **ztráty informace a přetečení při převodu typů**.

### 5. MISRA jako disciplína návrhu

Pravidla nutí psát kód **jednoduše, explicitně a analyzovatelně**: explicitní typy a konverze, jeden výstup z funkce, žádná rekurze ani dynamická paměť, ošetřené všechny větve, kontrola návratových hodnot. Takový kód má předvídatelné chování, je čitelný, testovatelný a ověřitelný nástroji.

Smysl není „splnit checklist“, ale navrhovat software tak, aby určité třídy chyb **nemohly vzniknout**. Proces odchylek navíc vede k vědomému zdůvodnění výjimek.

## 3.8 Ladění a vhled do běžícího čipu

*Zdroj:* [Skripta, str. 81](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86)


### 1. JTAG vs. SWD

- **JTAG:** standard IEEE 1149.1 s 4–5 vodiči (TCK, TMS, TDI, TDO, nTRST). Umožňuje boundary scan a řetězení více čipů.
- **SWD (Serial Wire Debug):** ARM rozhraní se **2 vodiči** (SWDIO obousměrný, SWCLK), volitelně SWO pro trace. Poskytuje stejný přístup k ladicím prostředkům (přes DAP).

SWD je standardem na Cortex-M, protože šetří piny (u malých MCU zásadní), má jednodušší konektor a stejný výkon pro ladění. Obvykle je dostupné i přes levné sondy (ST-LINK).

### 2. Breakpoint (FPB) vs. watchpoint (DWT)

- **Breakpoint (FPB, Flash Patch and Breakpoint):** zastaví jádro při **vykonání instrukce** na dané adrese. Použije se ke krokování a k zastavení na řádku kódu. Ve Flash jsou jen hardwarové, typicky 6.
- **Watchpoint (DWT, Data Watchpoint and Trace):** zastaví nebo zaznamená při **přístupu k datové adrese** (čtení nebo zápis). Použije se, když nevíte, **kdo** přepisuje proměnnou (přetečení bufferu, divoký ukazatel). DWT umí i čítač taktů `CYCCNT` pro měření času.

### 3. Trace (ITM/SWO, ETM)

Trace sleduje program **za běhu bez zastavení** jádra. To je zásadní u real-time systému, kde zastavení změní chování (motor, komunikace, časování).

- **ITM/SWO:** nenáročný `printf` (stimulus porty), sledování přerušení, vzorkování PC (profilování), změny proměnných z DWT.
- **ETM:** úplný záznam instrukčního toku. Umožňuje rekonstruovat přesnou cestu programem (co se stalo před pádem), měřit pokrytí kódu a profilovat.

Breakpoint ukáže jen statický stav v jednom okamžiku a naruší časování.

### 4. Semihosting vs. RTT

- **Semihosting:** jádro provede `BKPT 0xAB`, **zastaví se**, debugger obslouží požadavek (printf, soubor) a jádro pustí dál. Každé volání trvá ms a zcela rozbije real-time chování. Bez připojeného debuggeru program na BKPT spadne do HardFault.
- **RTT (Segger Real-Time Transfer):** data se zapisují do kruhového bufferu v RAM a debugger je čte přes SWD na pozadí, **bez zastavení jádra**. Zápis trvá µs a vliv na běh je minimální.

### 5. Analýza HardFault

1. V handleru zjistit, který zásobník byl aktivní (bit 2 v `EXC_RETURN` v LR: MSP nebo PSP), a přečíst **uložený rámec**: **PC** = adresa instrukce, která chybu způsobila (nebo následující), LR = odkud byla funkce volána, plus xPSR a R0–R3.
2. Přečíst **registry chyb v SCB:**
   - `CFSR` (UFSR/BFSR/MMFSR) říká **příčinu**: dělení nulou, nezarovnaný přístup, neplatná instrukce, bus error, porušení MPU,
   - `HFSR` (FORCED = eskalovaná chyba),
   - `MMFAR` / `BFAR` = **adresa dat**, která chybu způsobila (pokud je platná).
3. Adresu PC dohledat v map souboru nebo pomocí `addr2line` a najít řádek kódu. Případně uložit informace do noinit RAM a vypsat je po resetu.
