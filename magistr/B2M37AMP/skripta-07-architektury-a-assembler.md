# Skripta 7: Architektury procesorů a assembler

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 132](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137) až 152; [Prezentace 7, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **ISA** je kontrakt mezi SW a HW, **mikroarchitektura** jeho realizace. M4 (3 stupně, ~1,25 DMIPS/MHz) a M7 (6 stupňů, superskalární, ~2,14 DMIPS/MHz) mají stejnou ISA ARMv7E-M.
> - **Zrychlení jádra:** pipeline, forwarding, predikce skoků, cache, superskalární vydávání, běh mimo pořadí, přejmenování registrů.
> - **RISC:** pevná délka, load-store, hodně registrů, jednoduché řízení. **CISC:** proměnná délka, operace s pamětí, mikrokód. Dnešní x86 instrukce překládá na mikrooperace podobné RISC.
> - **Profily ARM:** M (MCU, NVIC, jen Thumb-2), R (bezpečnost, lockstep, ECC), A (OS, MMU, mimo pořadí).
> - **Assembler:** `LDR/STR`, `ADDS` nastaví příznaky, barrel shifter `ADD R0, R1, R2, LSL #2`, podmínky přes `IT`, `CBZ`, `BL` ukládá návrat do LR.
> - **Příznaky:** N záporný, Z nula, C přenos, V přetečení se znaménkem, Q saturace.
> - **Pořadí optimalizace:** změř → lepší algoritmus → `-O2` → intrinsics → teprve ruční assembler.
> - **RISC-V:** otevřená modulární ISA, základ RV32I 47 instrukcí, 32 registrů, `x0 = 0`, rozšíření M, A, F, D, C.

---

## 7.1 ISA a mikroarchitektura

*Zdroj:* [Skripta, str. 132](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137)


### 1. ISA vs. mikroarchitektura (analogie s API)

> **⚡ Rychlá odpověď**
>
> **ISA** je rozhraní procesoru: instrukce, registry, adresovací režimy, výjimky (**co** umí). **Mikroarchitektura** je jeho implementace: pipeline, cache, predikce (**jak**). Jako jedno API s více implementacemi: ARMv7-M v M3, M4 a M7.

**📝 Vysvětlení**

- **ISA (Instruction Set Architecture)** je **rozhraní (API)** procesoru: instrukce, registry, datové typy, adresovací režimy, model výjimek a paměti. Říká, **co** procesor umí a jak se programuje.
- **Mikroarchitektura** je **implementace** tohoto rozhraní: pipeline, cache, predikce skoků, počet výkonných jednotek, out-of-order. Říká, **jak** se to provede.

Stejně jako jedno API může mít více implementací knihovny, jednu ISA (ARMv7-M) implementují různé mikroarchitektury (Cortex-M3, M4, M7) s různým výkonem a spotřebou. Program napsaný proti ISA na nich běží beze změny.

### 2. Core i3 (2010) a i9 (2023) bez překompilování

> **⚡ Rychlá odpověď**
>
> Oba implementují **stejnou ISA x86-64** se zpětnou kompatibilitou: nové instrukce se přidávají, staré zůstávají. Změnila se jen mikroarchitektura, kterou binární program nevidí.

**📝 Vysvětlení**

Oba procesory implementují **stejnou ISA x86-64** a nová generace zachovává **zpětnou kompatibilitu**: nové instrukce přidává, staré neodebírá. Mikroarchitektura se změnila zásadně (víc jader, hlubší pipeline, lepší predikce, větší cache, vyšší IPC), ale binární program vidí jen ISA, takže běží (a rychleji). Nové instrukce (AVX-512) využije jen nově přeložený software.

### 3. Společná kostra pipeline

> **⚡ Rychlá odpověď**
>
> Každá instrukce musí projít stejnými kroky: **fetch** (načtení podle PC), **decode** (dekódování, čtení registrů), **execute** (ALU), **memory** (load/store), **writeback** (zápis výsledku). Fáze lze zřetězit.

**📝 Vysvětlení**

Každá instrukce v jakékoli ISA musí projít stejnými logickými kroky. Proto mají všechny procesory podobnou kostru:
1. **Fetch:** načtení instrukce z paměti podle PC, posun PC.
2. **Decode:** dekódování opkódu, čtení zdrojových registrů, generování řídicích signálů.
3. **Execute:** výpočet v ALU (aritmetika, porovnání, výpočet adresy nebo cíle skoku).
4. **Memory:** přístup do datové paměti (load/store).
5. **Writeback:** zápis výsledku do cílového registru.

Rozdělení na fáze umožní **zřetězení**: každá fáze zpracovává jinou instrukci současně. Tak jsou procesory postavené od RISC (MIPS) až po x86, kde se složité instrukce rozloží na mikrooperace.

### 4. RISC-V vs. ARM a x86

> **⚡ Rychlá odpověď**
>
> Je **otevřená a bez licenčních poplatků**, **modulární** (malý základ RV32I + rozšíření), bez historické zátěže a dovoluje vlastní instrukce.

**📝 Vysvětlení**

- **Otevřená ISA zdarma:** bez licenčních poplatků (ARM licencuje, x86 je fakticky uzavřená). Kdokoli může navrhnout vlastní procesor.
- **Modularita:** malé základní jádro (RV32I, ~40 instrukcí) a volitelná rozšíření (M, A, F, D, C, V). Lze si složit přesně to, co je potřeba.
- **Čistý návrh bez historické zátěže:** jednoduchý a pravidelný formát instrukcí, žádná zpětná kompatibilita s desítkami let.
- Možnost vlastních (custom) instrukcí pro akcelerátory.

Je to zajímavé pro výzkum, výuku, startupy, specializované a embedded čipy a technologickou nezávislost.

### 5. Přechod na novou ISA

> **⚡ Rychlá odpověď**
>
> Binárky nejsou přenositelné, takže je nutné přeložit a otestovat **celý ekosystém** (OS, překladače, knihovny, ovladače, aplikace). Uzavřený software musí přeložit výrobce, nebo se emuluje (Rosetta 2).

**📝 Vysvětlení**

Software je přeložen pro konkrétní ISA, takže **binárky nejsou přenositelné**. Přechod vyžaduje přeložit a otestovat **celý ekosystém**: operační systém, překladače, knihovny, ovladače, aplikace, nástroje a ladicí prostředky. Uzavřený software bez zdrojů musí přeložit výrobce, nebo se musí emulovat a překládat (Rosetta 2 u Apple M1).

Investice do ekosystému je obrovská a jen málokdy se přechod podaří: Apple 68k → PowerPC → x86 → ARM. Proto ISA přežívají desítky let.

## 7.2 RISC versus CISC: válka, která skončila smírem

*Zdroj:* [Skripta, str. 137](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142)


### 1. Dobové reálie CISC

> **⚡ Rychlá odpověď**
>
> Paměť byla **drahá a malá** (kompaktní kód), **kompilátory slabé** a hodně se psalo v assembleru, snaha přiblížit ISA vyšším jazykům (semantic gap) a mikroprogramování, které dovolilo složité instrukce levně přidávat.

**📝 Vysvětlení**

V 60.–70. letech:
- **paměť byla drahá a malá:** kompaktní kód s **mnoha složitými instrukcemi** proměnné délky šetřil místo,
- **kompilátory byly slabé** a hodně se psalo v assembleru: výkonné instrukce blízké vyšším jazykům (cykly, práce s řetězci, volání procedur) usnadňovaly programování,
- **semantic gap:** snaha přiblížit ISA vyšším jazykům, aby hardware dělal víc práce za jednu instrukci,
- mikroprogramování umožnilo levně přidávat složité instrukce.

Výsledkem je např. VAX a x86.

### 2. Pravidlo 80/20

> **⚡ Rychlá odpověď**
>
> Programy tráví ~80 % času v ~20 % instrukcí, a to jednoduchých (load/store, sčítání, skoky). RISC proto zrychlil časté jednoduché instrukce a ušetřenou plochu dal registrům, pipeline a cache.

**📝 Vysvětlení**

Měření (IBM, Berkeley, Stanford) ukázala, že programy tráví **~80 % času jen ~20 % instrukcí**: jednoduché load/store, sčítání, skoky. Složité instrukce kompilátory používaly zřídka.

To podpořilo RISC: hardware optimalizovat na **rychlé provedení častých jednoduchých instrukcí**, vyhodit složité a vzácné (lze je složit z jednoduchých) a ušetřenou plochu čipu využít na registry, pipeline a cache.

### 3. Zásady RISC a jejich přínos

> **⚡ Rychlá odpověď**
>
> - **Jednoduché instrukce pevné délky:** rychlý decode, snadné zřetězení.
> - **Load/store:** jednodušší pipeline. **Mnoho registrů:** méně přístupů do paměti.
> - **Obvodový řadič:** rychlost. **Optimalizace v kompilátoru:** jednodušší hardware.

**📝 Vysvětlení**

- **Jednoduché instrukce, jedna za takt:** krátká a rovnoměrná pipeline, vysoká frekvence.
- **Pevná délka instrukcí** (32 b): jednoduchý a rychlý fetch a decode, snadné zřetězení.
- **Load/store architektura** (paměť jen přes LD/ST, aritmetika jen nad registry): jednodušší pipeline, předvídatelné časování.
- **Mnoho registrů** (32): méně přístupů do paměti a lepší alokace v kompilátoru.
- **Málo jednoduchých adresovacích režimů:** jednodušší hardware.
- **Obvodový (hardwired) řadič** místo mikroprogramu: rychlost.
- **Optimalizace přesunuté do kompilátoru** (plánování instrukcí): jednodušší hardware.

### 4. Kompilátor skryje datový hazard přeskupením

> **⚡ Rychlá odpověď**
>
> Když instrukce potřebuje výsledek právě načítaný `LDR`, pipeline čeká (load-use stall). Kompilátor mezi ně **přesune nezávislou instrukci**, která čekací slot vyplní; výsledek je stejný.

**📝 Vysvětlení**

```
LDR R1, [R0]      ; načtení
ADD R2, R1, R3    ; potřebuje R1 hned → load-use stall
SUB R4, R5, R6    ; nezávislá
```

Kompilátor nezávislou instrukci **přesune mezi** load a jeho použití:

```
LDR R1, [R0]
SUB R4, R5, R6    ; vyplní čekací slot
ADD R2, R1, R3    ; R1 už je k dispozici
```

Pipeline nemusí čekat (stall) a výsledek je stejný. To je statické plánování instrukcí (instruction scheduling) a u některých RISC i vyplnění delay slotu skoku.

### 5. Obě architektury vyhrály

> **⚡ Rychlá odpověď**
>
> x86 si navenek drží CISC ISA, ale uvnitř dekóduje na **RISC-like mikrooperace**. RISC zase převzal kompaktní kódování (Thumb-2), SIMD a složitější instrukce.

**📝 Vysvětlení**

- **Moderní x86** navenek zachovává CISC ISA (kompatibilita), ale uvnitř **dekóduje instrukce na jednoduché RISC-like mikrooperace (µops)**, které vykonává RISC jádro s pipeline, out-of-order a superskalaritou.
- **RISC procesory** naopak přidaly složitější prvky: kompaktní kódování (Thumb-2, RV-C), SIMD, složitější instrukce (DSP, kryptografie) a podmíněné vykonávání.

Zvítězily principy RISC (pipeline, load/store uvnitř) i výhoda CISC (kompaktní kód, kompatibilita). Rozdíl je dnes spíš ve spotřebě dekodéru a v ekosystému než ve výkonu.

## 7.3 Architektura ARM: od skromných začátků k vašemu Macu

*Zdroj:* [Skripta, str. 140](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145)


### 1. Původ ARM a ARM1

> **⚡ Rychlá odpověď**
>
> Z britské firmy **Acorn** (BBC Micro) v polovině 80. let, inspirace RISC z Berkeley. ARM1: 32bitový RISC s jen ~25 000 tranzistory a **velmi nízkou spotřebou**; **podmíněné vykonávání všech instrukcí a barrel shifter**.

**📝 Vysvětlení**

ARM vzešel z britské firmy **Acorn Computers** (počítač BBC Micro) v polovině 80. let. Inspiroval se výzkumem RISC v Berkeley a filozofií malého týmu a jednoduchého návrhu. Hledali levný a výkonný procesor pro nový počítač. ARM = Acorn (později Advanced) RISC Machine.

Výjimečná rozhodnutí ARM1 (1985):
- **32bitová RISC architektura** s velmi malým počtem tranzistorů (~25 000) a tím **extrémně nízkou spotřebou**. Čip údajně běžel i bez připojeného napájení, jen ze svodových proudů vstupů.
- **Podmíněné vykonávání všech instrukcí** (4bitová podmínka v každé instrukci) a **barrel shifter** u druhého operandu (posun zdarma v jedné instrukci).

(Později se k tomu přidal licenční obchodní model: ARM čipy nevyrábí, ale licencuje IP.)

### 2. Tři profily Cortex (M/R/A)

> **⚡ Rychlá odpověď**
>
> - **M:** nízká spotřeba, deterministická přerušení (NVIC), bez MMU → MCU.
> - **R:** výkon a tvrdý determinismus, ECC, lockstep → automotive, disky.
> - **A:** maximální výkon, MMU, plný OS → telefony, servery.

**📝 Vysvětlení**

- **Cortex-M (Microcontroller):** nízká spotřeba, malá plocha, **deterministická a nízká latence přerušení** (NVIC), jen Thumb-2, bez MMU (jen MPU). Pro MCU, IoT, řízení.
- **Cortex-R (Real-time):** vysoký výkon **a** tvrdý determinismus a spolehlivost (ECC, lockstep, TCM). Pro řadiče disků, modemy, automotive safety.
- **Cortex-A (Application):** **maximální výkon**, MMU a virtuální paměť pro plné OS (Linux, Android, iOS), cache, out-of-order, multicore. Vyšší spotřeba a menší determinismus. Pro telefony, počítače, servery.

Každý profil volí jiný bod kompromisu **spotřeba × výkon × determinismus**.

### 3. Thumb-2 jako jediná sada Cortex-M

> **⚡ Rychlá odpověď**
>
> Míchá **16bitové** (kompaktní) a **32bitové** (plná funkčnost) instrukce bez přepínání režimu. Dává hustotu kódu blízkou Thumb (~30 % menší než ARM) při výkonu blízkém ARM a jádru stačí jeden dekodér.

**📝 Vysvětlení**

Thumb-2 kombinuje **16bitové instrukce** (časté operace, kompaktní kód) a **32bitové instrukce** (plná funkčnost: velké konstanty, všechny registry, podmíněné bloky IT, bitové operace, DSP) v jednom proudu, bez přepínání režimů.

„Sweet spot“: **hustota kódu** blízko původního Thumb (~30 % menší než ARM, tedy méně Flash a lepší využití fetch) při **výkonu** blízkém plné 32bitové sadě ARM. Pro MCU s omezenou Flash je to ideální a jádro nepotřebuje dekodér klasické ARM sady (menší plocha a spotřeba).

### 4. Register banking a FIQ

> **⚡ Rychlá odpověď**
>
> Režim FIQ má **vlastní kopie registrů R8–R14**, takže obsluha nemusí ukládat kontext na zásobník. Princip: méně ukládání = kratší latence, za cenu plochy registrů navíc.

**📝 Vysvětlení**

V klasickém ARM (ARMv4–v7-A) má režim **FIQ** (Fast Interrupt) vlastní **bankované kopie registrů R8–R14**. Při vstupu do FIQ se hardwarově přepne na tyto registry, takže obsluha je může používat **bez ukládání a obnovy** kontextu přerušeného programu na zásobník. FIQ vektor je navíc poslední v tabulce, takže kód může začínat přímo na vektoru bez skoku.

**Princip:** méně ukládání kontextu = kratší latence přerušení. Platí se za to plochou registrů navíc. Cortex-M místo toho ukládá rámec hardwarově (paralelně s načítáním vektoru) a používá tail-chaining.

### 5. Podmíněné příznaky a podmíněné vykonávání

> **⚡ Rychlá odpověď**
>
> Příznaky **N, Z, C, V** nastavují instrukce s příponou **S** (`ADDS`) a porovnání (`CMP`, `TST`). Čtou je podmíněné instrukce a skoky (`ADDEQ`, `BEQ`, blok IT). Krátké if/else se tak obejde bez skoku.

**📝 Vysvětlení**

Příznaky **N, Z, C, V** (v CPSR, u Cortex-M v APSR/xPSR) **nastavují** aritmetické a logické instrukce s příponou **S** (`ADDS`, `SUBS`) a porovnávací instrukce (`CMP`, `CMN`, `TST`, `TEQ`), které výsledek neukládají, jen nastaví příznaky.

**Čtou** je podmíněné instrukce s kódem podmínky (`EQ`, `NE`, `GT`, `LT`, `CS`, `MI`...): `ADDEQ R0, R1, R2` se provede, jen když Z = 1. Jinak se chová jako NOP. Podmíněné skoky (`BEQ`) a v Thumb-2 instrukce v bloku **IT**. Krátké if/else se tak obejdou bez skoku a bez vyprázdnění pipeline.

## 7.4 Programování v ARM assembleru

*Zdroj:* [Skripta, str. 144](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149)


### 1. `-mthumb` u Cortex-M

> **⚡ Rychlá odpověď**
>
> Cortex-M umí **jen Thumb-2**; ARM instrukce by skončily chybou (UsageFault, INVSTATE). ARM má pevných 32 bitů a podmínku v každé instrukci, Thumb-2 míchá 16 a 32 bitů a podmínky řeší blokem **IT**.

**📝 Vysvětlení**

Cortex-M umí **jen Thumb (Thumb-2)**, klasickou 32bitovou sadu ARM vůbec nedekóduje. Bez `-mthumb` by překladač generoval ARM instrukce a jádro by při pokusu o jejich vykonání (resp. přepnutí do ARM stavu, bit T = 0) vyvolalo **UsageFault/HardFault** (INVSTATE). Adresy funkcí musí mít nastavený nejnižší bit (Thumb bit).

**Thumb-2 vs. ARM:** ARM má **pevných 32 bitů**, podmínku v každé instrukci a barrel shifter všude. Thumb-2 **míchá 16 a 32bitové** instrukce (hustší kód) a podmíněné vykonávání řeší blokem **IT**.

### 2. Pre-index vs. post-index adresování

> **⚡ Rychlá odpověď**
>
> - **Pre-index:** `LDR R1, [R0, #4]` čte z R0+4, s `!` navíc R0 předem posune.
> - **Post-index:** `LDR R1, [R0], #4` čte z R0 a **pak** R0 += 4.
> - Pro průchod polem od začátku je přirozený post-index.

**📝 Vysvětlení**

- **Pre-index:** `LDR R1, [R0, #4]` čte z adresy R0+4. S **writeback** `LDR R1, [R0, #4]!` se R0 aktualizuje na R0+4 **před** přístupem, takže se čte z nové adresy.
- **Post-index:** `LDR R1, [R0], #4` čte **z R0**, **pak** R0 += 4.

Průchod polem:

```
loop:  LDR  R1, [R0], #4   ; načti prvek a posuň ukazatel na další
       ADD  R2, R2, R1
       SUBS R3, R3, #1
       BNE  loop
```

Post-index je přirozený pro průchod od začátku (první prvek se přečte z počáteční adresy). Pre-index s writeback se hodí, když ukazatel začíná před prvním prvkem (nebo pro `PUSH`, kde SP klesá před zápisem).

### 3. `BL` a LR

> **⚡ Rychlá odpověď**
>
> `BL` uloží **návratovou adresu do LR** a skočí; návrat je `BX LR`. Když funkce volá další, musí LR uložit (`PUSH {LR}`) a vrátit se `POP {PC}`.

**📝 Vysvětlení**

`BL label` (Branch with Link) **uloží návratovou adresu** (adresa následující instrukce, s Thumb bitem) do **LR (R14)** a skočí na `label`. Volaná funkce se vrací `BX LR`, který nastaví PC = LR.

Pokud volaná funkce sama volá další funkci, musí LR nejdřív **uložit na zásobník** (`PUSH {LR}`), protože další `BL` by ho přepsal, a vrátit se `POP {PC}`. Listové funkce LR na zásobník ukládat nemusí, což je rychlé.

### 4. Blok IT

> **⚡ Rychlá odpověď**
>
> **`IT`** nastaví podmínku až pro **4 následující instrukce**. Krátké if/else proběhne bez skoku, tedy bez vyprázdnění pipeline. Nahrazuje podmínku v každé instrukci z původní sady ARM.

**📝 Vysvětlení**

Thumb-2 nemá v 16bitovém kódování místo pro podmínku v každé instrukci. **`IT` (If-Then)** proto nastaví podmínku pro **až 4 následující instrukce** (`ITTE EQ`: první dvě se provedou při EQ, třetí při NE).

**Výkon:** krátká podmíněná sekvence se provede **bez skoku**, takže nedojde k vyprázdnění pipeline ani chybné predikci. Instrukce s nesplněnou podmínkou se chovají jako NOP. To je výhodné pro krátké if/else, min/max a abs.

**Historie:** IT nahrazuje plné **podmíněné vykonávání** klasické ARM sady (podmínka v každé instrukci od ARM1) v kompaktnějším Thumb-2. V ARMv8 (AArch64) bylo podmíněné vykonávání omezeno na `CSEL` a podobné instrukce.

### 5. Načti–uprav–ulož (inkrement na adrese v R1)

> **⚡ Rychlá odpověď**
>
> ```
>     LDR  R0, [R1]       ; načti hodnotu z adresy v R1
>     ADDS R0, R0, #1     ; uprav (inkrement)
>     STR  R0, [R1]       ; ulož zpět
> ```
>
> Na load/store architektuře nelze inkrementovat přímo v paměti. Sekvence **není atomická**: pro sdílenou proměnnou je potřeba kritická sekce nebo `LDREX`/`STREX`.

### 6. Kdy ruční assembler; proč intrinsics

> **⚡ Rychlá odpověď**
>
> - **Assembler:** startup a přepnutí kontextu, instrukce, které C nevyjádří (`WFI`, `MSR`, bariéry), časově kritická jádra.
> - **Intrinsics** (`__WFI()`, `__SMLAD()`) jsou lepší: kompilátor dál optimalizuje okolí, kód je čitelnější, přenositelnější a s typovou kontrolou.

**📝 Vysvětlení**

Ruční assembler se vyplatí:
1. **Startup a nízkoúrovňové části:** reset handler, inicializace zásobníku, **přepnutí kontextu v RTOS** (PendSV, práce s PSP), fault handlery.
2. **Speciální instrukce**, které C neumí vyjádřit: `WFI`, `CPSID`, bariéry `DMB/DSB/ISB`, přístup ke speciálním registrům (`MSR`, `MRS`), `LDREX/STREX`.
3. **Časově kritická jádra** s přesně spočítanými takty nebo maximálním výkonem, kde kompilátor nestačí (DSP smyčky, bit-bang protokolu s přesným časováním).

**Intrinsics** (`__WFI()`, `__DSB()`, `__SMLAD()`, `__get_PSP()`) jsou obvykle lepší: jsou to C funkce mapované na jednu instrukci, takže **kompilátor dál optimalizuje** okolní kód (alokace registrů, inlining, plánování). Kód je čitelnější, přenositelnější (CMSIS) a typově kontrolovaný, a obvykle se nemusí ručně řešit ABI. Celá funkce v asm brání optimalizaci a hůř se udržuje.

## 7.5 RISC-V: jiná sada kompromisů

*Zdroj:* [Skripta, str. 149](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154)


### 1. Tři návrhová rozhodnutí RISC-V

> **⚡ Rychlá odpověď**
>
> - **Modulární ISA:** minimální plocha; software řeší kombinace rozšíření.
> - **Žádné příznaky:** snazší out-of-order; přenos a přetečení stojí víc instrukcí.
> - **Pevný pravidelný formát:** jednoduchý a rychlý dekodér.

**📝 Vysvětlení**

1. **Modulární ISA** (malá báze RV32I + rozšíření M/A/F/D/C/V): jádro obsahuje jen potřebné části, takže je minimální plocha a spotřeba. Software ale musí řešit kombinace rozšíření (profily).
2. **Žádné příznaky (flags):** podmíněné skoky porovnávají registry přímo (`BEQ rs1, rs2`). Odpadá závislost na registru příznaků, takže je snazší out-of-order a superskalarita. Detekce přenosu a přetečení (multi-precision) ale vyžaduje víc instrukcí (`SLTU`).
3. **Pevný a pravidelný formát instrukcí** (zdrojové registry vždy na stejném místě, znaménkový bit imm vždy bit 31): jednoduchý a rychlý dekodér, čtení registrů paralelně s dekódováním.

Dalšími rozhodnutími jsou registr x0 = 0 a absence podmíněného vykonávání.

### 2. Registr x0

> **⚡ Rychlá odpověď**
>
> `x0` je vždy 0 a zápis se zahodí. Běžné operace jsou pak jen zvláštní případy obecných instrukcí (`MV`, `LI`, `NOP`, `BEQZ`, `J`, `NEG`), takže ISA je menší a dekodér jednodušší.

**📝 Vysvětlení**

`x0` je vždy 0 a zápis do něj se zahodí. Spousta operací se tak vyjádří obecnými instrukcemi bez zvláštních opkódů:
- `MV rd, rs` = `ADDI rd, rs, 0` a `LI rd, imm` = `ADDI rd, x0, imm` (načtení konstanty),
- `NOP` = `ADDI x0, x0, 0`,
- `BEQZ rs, label` = `BEQ rs, x0, label` (porovnání s nulou),
- `J label` = `JAL x0, label` (skok bez uložení návratové adresy, výsledek se zahodí),
- `NEG rd, rs` = `SUB rd, x0, rs`.

ISA je tak menší a dekodér jednodušší.

### 3. Modularita RISC-V pro embedded

> **⚡ Rychlá odpověď**
>
> Výrobce vezme jen potřebná rozšíření (např. RV32IMC bez FPU) nebo přidá vlastní instrukce. Výsledkem je **minimální plocha, spotřeba a cena** a přitom standardní toolchain.

**📝 Vysvětlení**

Výrobce si zvolí jen potřebná rozšíření: malý řadič RV32IMC (nebo RV32E se 16 registry) bez FPU, nebo s F/P (DSP) pro zpracování signálu, případně vlastní instrukce pro akcelerátor.

Pro embedded je to cenné: **minimální plocha čipu, spotřeba a cena** přesně podle aplikace, žádný nepotřebný hardware, a přesto standardní toolchain (GCC, LLVM) pro celou rodinu.

### 4. Co RISC-V vynechává oproti ARM

> **⚡ Rychlá odpověď**
>
> - **Vynechává:** podmíněné vykonávání a IT, příznaky NZCV, složité adresování, load/store multiple, hardwarové ukládání kontextu.
> - **Důsledek:** jednodušší a menší hardware, ale delší kód (zmírní rozšíření C) a vyšší latence přerušení.

**📝 Vysvětlení**

- **Podmíněné vykonávání a blok IT:** větvení jen skoky (spoléhá na predikci, nebo rozšíření Zicond).
- **Příznaky NZCV.**
- **Složité adresovací režimy:** pre/post-index s writeback, posun registru v adrese, barrel shifter u operandu.
- **Instrukce load/store multiple** (`PUSH/POP` seznamu registrů, `LDM/STM`).
- **Hardwarové ukládání kontextu** při přerušení (u Cortex-M automatický rámec + NVIC; u RISC-V ukládá software, pokud není CLIC nebo rozšíření).

**Důsledek:** **jednodušší a menší hardware** (dekodér, pipeline), vyšší frekvence a snazší implementace. **Kód je ale delší** (víc instrukcí na prolog a epilog, adresování, podmínky), což zmírňuje kompresní rozšíření C a Zc (např. `cm.push`/`cm.pop`). Přerušení mají vyšší latenci bez HW podpory.
