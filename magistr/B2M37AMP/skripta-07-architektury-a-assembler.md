# Skripta 7: Architektury procesorů a assembler

Otázky jsou kontrolní otázky ze skript [[1, s. 151]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=156), [[1, s. 152]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=157), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **ISA** je kontrakt mezi SW a HW, **mikroarchitektura** jeho realizace. M4 (3 stupně, ~1,25 DMIPS/MHz) a M7 (6 stupňů, superskalární, ~2,14 DMIPS/MHz) mají stejnou ISA ARMv7E-M [[1, s. 132]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137), [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[8, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=7), [[8, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=8).
> - **Zrychlení jádra:** pipeline, forwarding, predikce skoků, cache, superskalární vydávání, běh mimo pořadí, přejmenování registrů [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12), [[8, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=14), [[8, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=15), [[8, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=16), [[8, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=17), [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18).
> - **RISC:** pevná délka, load-store, hodně registrů [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23). **CISC:** proměnná délka, operace s pamětí, mikrokód [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=24). Dnešní x86 překládá instrukce na mikrooperace podobné RISC [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=25).
> - **Profily ARM:** M (MCU, NVIC, jen Thumb-2), R (bezpečnost, lockstep, ECC), A (OS, více jader, mimo pořadí) [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32).
> - **Assembler:** `ADDS` nastaví příznaky, barrel shifter `ADD R0, R1, R2, LSL #2` [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[8, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=47), podmínky přes `IT` [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51), `CBZ` a `BL` (uloží návrat do LR) [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49).
> - **Příznaky:** N záporný, Z nula, C přenos, V přetečení se znaménkem, Q saturace [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49).
> - **Pořadí optimalizace:** změř → lepší algoritmus → `-O2` → intrinsics → teprve ruční assembler [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=60).
> - **RISC-V:** otevřená modulární ISA, malý základ RV32I (47 instrukcí podle skript [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), 40 podle slidů [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63)), 32 registrů, `x0 = 0`, rozšíření M, A, F, D, C, V [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63).

---

## 7.1 ISA a mikroarchitektura

### 1. ISA vs. mikroarchitektura (analogie s API)

> **⚡ Rychlá odpověď**
>
> **ISA** je rozhraní procesoru: instrukce, registry, adresovací režimy, výjimky (**co** umí). **Mikroarchitektura** je jeho implementace: pipeline, cache, predikce (**jak**). Jako jedno API s více implementacemi: ARMv7-M v M3, M4 a M7 [[1, s. 132]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137), [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[8, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=7), [[8, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=8).

**📝 Vysvětlení**

- **ISA (Instruction Set Architecture)** je **rozhraní (API)** procesoru: instrukce, registry, paměťový model, formát instrukcí, výjimky. Říká, **co** procesor umí [[1, s. 132]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137), [[8, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=7).
- **Mikroarchitektura** je **implementace** tohoto rozhraní v křemíku: počet stupňů pipeline, cache, běh mimo pořadí. Říká, **jak** se to provede [[1, s. 132]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137), [[8, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=7).

Stejně jako jedno API může mít více implementací knihovny, jednu ISA implementují různé mikroarchitektury (Cortex-M3, M4, M7) s různým výkonem. Program napsaný proti ISA na nich běží beze změny [[1, s. 132]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137), [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[8, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=8). (M4 a M7 mají proti M3 navíc instrukce DSP, tedy ARMv7E-M [[8, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=8).)

### 2. Core i3 (2010) a i9 (2023) bez překompilování

> **⚡ Rychlá odpověď**
>
> Oba implementují **stejnou ISA** (x86-64). Změnila se jen mikroarchitektura, kterou binární program nevidí [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138). Architektura x86 drží zpětnou kompatibilitu už od roku 1978 [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145).

**📝 Vysvětlení**

Oba procesory implementují **stejnou ISA x86-64** a ISA je stabilní rozhraní, za kterým se hardware může libovolně měnit [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138). Mikroarchitektura se změnila zásadně (víc jader, hlubší pipeline, lepší predikce, větší cache), ale binární program vidí jen ISA, takže běží, jen rychleji *[vlastní úvaha podle* [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139)*]*. x86 navíc zachovává zpětnou kompatibilitu [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=26); instrukce přidané později využije jen nově přeložený software *[vlastní úvaha]*.

### 3. Společná kostra pipeline

> **⚡ Rychlá odpověď**
>
> Každá instrukce musí projít stejnými kroky: **fetch** (načtení podle PC), **decode** (dekódování, čtení registrů), **execute** (ALU), **memory** (load/store), **writeback** (zápis výsledku). Fáze lze zřetězit [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9), [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12).

**📝 Vysvětlení**

![Tři instrukce v pětistupňové pipeline](magistr/B2M37AMP/img/s07-pipeline.svg)

*Vlastní obrázek podle* [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9)*.*

Každá instrukce v jakékoli ISA musí projít stejnými logickými kroky. Proto mají moderní procesory podobnou kostru [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9):
1. **Fetch:** načtení instrukce z paměti podle PC, posun PC [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9).
2. **Decode:** dekódování opkódu, čtení zdrojových registrů, generování řídicích signálů [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9).
3. **Execute:** výpočet v ALU (aritmetika, porovnání, výpočet adresy nebo cíle skoku) [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9).
4. **Memory:** přístup do datové paměti (load/store) [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9).
5. **Writeback:** zápis výsledku do cílového registru [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9).

Rozdělení na fáze umožní **zřetězení**: každá fáze zpracovává jinou instrukci současně [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12). Stejnou kostru má i x86, kde se složité instrukce napřed rozloží na mikrooperace [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9).

### 4. RISC-V vs. ARM a x86

> **⚡ Rychlá odpověď**
>
> Je **otevřená a bez licenčních poplatků**, **modulární** (malý základ RV32I + rozšíření), bez historické zátěže a dovoluje vlastní instrukce [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=10), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).
>
> ARM i x86 jsou proprietární. Zajímavé je to proto, že vlastní čip může navrhnout kdokoli a výrobce není vázaný na jednoho dodavatele [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).

**📝 Vysvětlení**

- **Otevřená ISA zdarma:** bez licenčních poplatků, zatímco ARM i x86 jsou proprietární. Kdokoli může navrhnout vlastní procesor [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).
- **Modularita:** malý povinný základ RV32I (skripta 47 instrukcí [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), slidy 40 [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62)) a volitelná rozšíření (M, A, F, D, C, V) [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63). Čip obsahuje jen to, co aplikace potřebuje [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).
- **Čistý návrh** z roku 2010 bez ohledu na zpětnou kompatibilitu [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).
- Možnost vlastních instrukcí, např. pro DSP, kryptografii nebo umělou inteligenci [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63).

Prosazuje se od mikrokontrolérů (ESP32-C3, CH32V) po výzkumné superpočítače a výrobce není vázaný na jednoho dodavatele [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=10).

### 5. Přechod na novou ISA

> **⚡ Rychlá odpověď**
>
> Binárky nejsou přenositelné, software je nutné **přeložit znovu**, nebo pomalu emulovat (Rosetta 2) [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=11). Týká se to celého ekosystému: OS, překladačů, knihoven, ovladačů i aplikací *[vlastní úvaha]*.

**📝 Vysvětlení**

Software je přeložený pro konkrétní ISA, takže binárka pro ARM na x86 nepoběží. Je nutné ji přeložit znovu, nebo pomalu emulovat; Apple proto u přechodu na ARM dodal překladovou vrstvu Rosetta [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=11). Přeložit a otestovat se musí celý ekosystém: operační systém, překladače, knihovny, ovladače i aplikace, u uzavřeného softwaru to může udělat jen výrobce *[vlastní úvaha]*.

Příkladem zvládnutého přechodu je Apple, který v roce 2020 přešel z x86 na vlastní procesory ARM [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=33). Kvůli ceně takového přechodu ISA přežívají desítky let, x86 od roku 1978 [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 132]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=137), [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=7), [[8, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=8), [[8, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=9), [[8, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=10), [[8, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=11), [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12), [[8, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=26), [[8, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=33), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 7.2 RISC versus CISC: válka, která skončila smírem

### 1. Dobové reálie CISC

> **⚡ Rychlá odpověď**
>
> Paměť byla **drahá a malá** (kompaktní kód), **kompilátory slabé** a hodně se psalo v assembleru, snaha přiblížit ISA vyšším jazykům (semantic gap) a mikroprogramování, které dovolilo složité instrukce levně přidávat [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20).

**📝 Vysvětlení**

Zásady CISC vycházely z podmínek 70. let [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20):
- **paměť byla drahá a malá:** kompaktní kód s **mnoha složitými instrukcemi** proměnné délky šetřil místo, [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20)
- **kompilátory byly slabé** a hodně se psalo v assembleru: výkonné instrukce blízké vyšším jazykům (cykly, práce s řetězci, volání procedur) usnadňovaly programování, [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20)
- **semantic gap:** snaha přiblížit ISA vyšším jazykům, aby hardware dělal víc práce za jednu instrukci, [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20)
- mikroprogramování umožnilo levně přidávat složité instrukce [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20).

Výsledkem je např. VAX a x86 [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20).

### 2. Pravidlo 80/20

> **⚡ Rychlá odpověď**
>
> Programy tráví ~80 % času v ~20 % instrukcí [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=21). RISC proto omezil sadu na rychlé jednotné instrukce a optimalizaci přenechal překladači [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=21).

**📝 Vysvětlení**

Analýza reálných programů ukázala, že procesor tráví **~80 % času v ~20 % instrukcí**. Složité instrukce se používaly zřídka a často byly pomalejší než sekvence jednoduchých [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=21).

To podpořilo RISC: omezit sadu na minimum rychlých jednotných instrukcí a zbytek nechat na kompilátoru. Procesory pak běžely rychleji s méně tranzistory [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=21).

### 3. Zásady RISC a jejich přínos

> **⚡ Rychlá odpověď**
>
> - **Jednoduché instrukce pevné délky:** rychlý decode, snadné zřetězení [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22).
> - **Load/store:** jednodušší pipeline. **Mnoho registrů:** méně přístupů do paměti [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23).
> - **Optimalizace v kompilátoru:** jednodušší hardware [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23). **Obvodový řadič:** rychlost [[1, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=19), [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21).

**📝 Vysvětlení**

- **Jednoduché instrukce:** aritmetika trvá 1 cyklus, latence je předvídatelná a stupně pipeline trvají podobně dlouho [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22). Jednodušší hardware dovolí vyšší frekvenci [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=28).
- **Pevná délka instrukcí** (32 b): pole jsou na známých pozicích, takže se dekódují paralelně, a `PC += 4` platí vždy [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22).
- **Load/store architektura** (paměť jen přes load a store, aritmetika jen nad registry): předvídatelná latence a oddělená paměťová fáze pipeline [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22).
- **Mnoho registrů** (typicky 32): méně přístupů do paměti a předávání parametrů bez zásobníku [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23).
- **Málo jednoduchých adresovacích režimů:** opak bohatých režimů CISC [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=24), jednodušší hardware *[vlastní úvaha]*.
- **Obvodový (hardwired) řadič** místo mikroprogramu: rychlost [[1, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=19), [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21).
- **Optimalizace přesunuté do kompilátoru** (plánování instrukcí): jednodušší hardware [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23).

### 4. Kompilátor skryje datový hazard přeskupením

> **⚡ Rychlá odpověď**
>
> Když instrukce potřebuje výsledek právě načítaný `LDR`, pipeline čeká (load-use stall). Kompilátor mezi ně **přesune nezávislou instrukci**, která čekací slot vyplní; výsledek je stejný [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23).
>
> ```
> LDR R1, [R0]
> ; přesunutá instrukce, na R1 nečeká
> SUB R4, R5, R6
> ; R1 už je k dispozici
> ADD R2, R1, R3
> ```

**📝 Vysvětlení**

![Čekání po LDR a jeho odstranění přeskupením](magistr/B2M37AMP/img/s07-hazard.svg)

*Vlastní obrázek podle* [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23)*.*

```
LDR R1, [R0]      ; načtení
; potřebuje R1 hned → load-use stall
ADD R2, R1, R3
SUB R4, R5, R6    ; nezávislá
```

Když výsledek `LDR` potřebuje hned další instrukce, nepomůže ani forwarding a pipeline čeká [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23). Kompilátor proto nezávislou instrukci **přesune mezi** load a jeho použití [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23):

```
LDR R1, [R0]
SUB R4, R5, R6    ; vyplní čekací slot
ADD R2, R1, R3    ; R1 už je k dispozici
```

Pipeline nemusí čekat (stall) a výsledek je stejný. To je statické plánování instrukcí (instruction scheduling) [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23).

### 5. Obě architektury vyhrály

> **⚡ Rychlá odpověď**
>
> x86 si navenek drží CISC ISA, ale uvnitř dekóduje na **mikrooperace podobné RISC** [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=25). RISC zase převzal smíšené kódování (Thumb-2) [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=34) a složitější instrukce (SIMD, DSP) [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145).

**📝 Vysvětlení**

- **Moderní x86** navenek zachovává CISC ISA, ale uvnitř **překládá instrukce na jednoduché mikrooperace (µops)** a ty vykonává jádrem ve stylu RISC [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=25).
- **RISC procesory** naopak přidaly složitější prvky: SIMD a DSP [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), kompaktní kódování (Thumb-2 [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=34), rozšíření C u RISC-V [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63)), superskalární vydávání a běh mimo pořadí [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[8, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=25).

Mikroarchitektury se sblížily; viditelným rozdílem zůstává ISA a s ní hustota kódu, energetická efektivita a ekosystém [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145). Spotřebu výkonných jader určuje hlavně mikroarchitektura a výrobní proces, u malých jader se jednodušší dekodér projeví [[8, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=25).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=19), [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[1, s. 134]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=139), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 138]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=143), [[1, s. 139]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=144), [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=20), [[8, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=21), [[8, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=22), [[8, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=23), [[8, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=24), [[8, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=25), [[8, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=28), [[8, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=34), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 7.3 Architektura ARM: od skromných začátků k vašemu Macu

### 1. Původ ARM a ARM1

> **⚡ Rychlá odpověď**
>
> Z britské firmy **Acorn Computers** (od 1983), inspirace výzkumem RISC v Berkeley a Stanfordu [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30). ARM1 (1985, ~25 000 tranzistorů) byl výjimečný tím, že měl **32 bitů od začátku** a **podmíněné vykonávání každé instrukce** [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30).

**📝 Vysvětlení**

ARM vzešel z britské firmy **Acorn Computers**, která v roce 1983 hledala procesor pro své domácí počítače a žádný jí nevyhovoval. Inspirovala se výzkumem RISC v Berkeley a Stanfordu a navrhla vlastní Acorn RISC Machine. Cílem byl jednoduchý a energeticky efektivní procesor [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30).

Výjimečná rozhodnutí ARM1 (1985):
- **32 bitů od začátku**, zatímco většina konkurence byla 8/16bitová [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30). Čip měl jen ~25 000 tranzistorů, a tím **velmi nízkou spotřebu**: první vzorek prý běžel i bez připojeného napájení jádra, z proudu tekoucího signálovými vstupy [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30).
- **Podmíněné vykonávání každé instrukce** (4bitová podmínka v instrukci), které obchází krátké skoky [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30). K tomu architektura load-store a žádná cache [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30); pro ARM je typický i **barrel shifter** u druhého operandu (posun bez taktu navíc) [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=37), [[8, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=38).

Později se přidal licenční obchodní model: firma ARM procesory nevyrábí, ale licencuje jejich návrh [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=31).

### 2. Tři profily Cortex (M/R/A)

> **⚡ Rychlá odpověď**
>
> - **M:** nízká spotřeba, deterministická přerušení (NVIC), bez MMU → MCU [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32).
> - **R:** výkon a tvrdý determinismus, ECC, lockstep → automotive, disky [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32).
> - **A:** maximální výkon, běh mimo pořadí, více jader, plný OS → telefony, servery [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32).

**📝 Vysvětlení**

- **Cortex-M (Microcontroller):** velmi nízká spotřeba, **deterministická latence přerušení** (~12 cyklů, NVIC), jen Thumb-2. Pro mikrokontroléry a senzory [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32). Paměť chrání MPU [[8, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=42), izolaci procesů jednotkou MMU nemá [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232).
- **Cortex-R (Real-time):** bezpečnostně kritické systémy, deterministická cache, paměti s ECC, dvě jádra v lockstepu. Pro airbagy, ABS, řadiče disků [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32).
- **Cortex-A (Application):** **výkon** a běh operačního systému: vykonávání mimo pořadí, více jader, big.LITTLE. Pro telefony, tablety, servery [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32). Platí za to předvídatelností: Cortex-M je in-order a bez spekulace, protože determinismus je v reálném čase cennější než špičkový výkon [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142).

Každý profil volí jiný bod kompromisu **spotřeba × výkon × determinismus** [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[1, s. 151]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=156).

### 3. Thumb-2 jako jediná sada Cortex-M

> **⚡ Rychlá odpověď**
>
> Jediná sada stačí, protože v jednom proudu míchá **16bitové** (kompaktní) a **32bitové** (plná funkčnost) instrukce. Nemusí se přepínat režim *[mimo podklady předmětu]*. **Sweet spot:** kód má asi 74 % velikosti sady ARM (čistý Thumb 65 %) a přitom úplnou sadu instrukcí [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=34).

**📝 Vysvětlení**

Thumb-2 kombinuje **16bitové instrukce** pro běžné operace a **32bitové instrukce** pro komplexní [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44) v jednom proudu, bez přepínání režimů *[mimo podklady předmětu]*.

„Sweet spot“: **hustota kódu** blízko původnímu Thumbu (74 % velikosti kódu ARM, Thumb 65 %) a přitom plná schopnost 32bitových instrukcí tam, kde je potřeba [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=34). Pro MCU s omezenou Flash je to výhodné a jádru stačí dekodér jediné sady *[vlastní úvaha]*.

### 4. Register banking a FIQ

> **⚡ Rychlá odpověď**
>
> Režim FIQ má **vlastní kopie registrů R8–R14**, takže obsluha nemusí ukládat kontext na zásobník. Princip: méně ukládání = kratší latence, za cenu plochy registrů navíc [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=36).

**📝 Vysvětlení**

Klasický ARM má sedm režimů a některé mají vlastní fyzické kopie registrů pod stejným jménem. Režim **FIQ** (Fast Interrupt) má vlastní **R8–R14**, takže obsluha rychlého přerušení tyto registry **nemusí ukládat na zásobník** [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=36).

**Princip:** méně ukládání kontextu = kratší vstup do přerušení [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=36). Platí se za to registry navíc *[vlastní úvaha]*. Cortex-M místo toho ukládá část kontextu (R0–R3, R12, LR, PC, xPSR) hardwarem a zdvojený má jen ukazatel zásobníku [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=36); mezi obsluhami přechází tail-chainingem [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[8, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=40).

### 5. Podmíněné příznaky a podmíněné vykonávání

> **⚡ Rychlá odpověď**
>
> Příznaky **N, Z, C, V** nastavují instrukce s příponou **S** (`ADDS`) [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35) a porovnání `CMP` [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51). Čtou je podmíněné skoky (`BEQ`) a podmíněné instrukce (`ADDGT`, blok IT) [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51). Krátké if/else se tak obejde bez skoku [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151).

**📝 Vysvětlení**

Příznaky **N, Z, C, V** (v CPSR, u Cortex-M v xPSR/APSR) **nastavují** aritmetické instrukce s příponou **S** (`ADDS`, `SUBS`) [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49) a porovnání `CMP`, které výsledek neukládá [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51), [[27, s. 96]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=96).

**Čtou** je podmíněné instrukce s kódem podmínky (`EQ`, `NE`, `GT`, `LT`…) a podmíněné skoky (`BEQ`) [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49), [[8, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=50). `ADDGT` se provede jen při splněné podmínce; v Thumb-2 to jde jen v bloku **IT** [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51). Krátké if/else se tak obejde bez skoku, a tedy bez chybné predikce a vyprázdnění pipeline [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[1, s. 141]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=146), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[1, s. 151]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=156), [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=30), [[8, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=31), [[8, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=32), [[8, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=34), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=36), [[8, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=37), [[8, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=38), [[8, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=40), [[8, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=42), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49), [[8, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=50), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 96]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=96)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 7.4 Programování v ARM assembleru

### 1. `-mthumb` u Cortex-M

> **⚡ Rychlá odpověď**
>
> Cortex-M umí **jen Thumb-2**, proto musí překladač generovat tuto sadu [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44). ARM má pevných 32 bitů a podmínku v každé instrukci [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=37), Thumb-2 míchá 16 a 32 bitů a podmínky řeší blokem **IT** [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51).

**📝 Vysvětlení**

Cortex-M vykonává **výhradně Thumb-2**, proto je `-mthumb` při překladu povinný [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44). Pokus přejít do stavu jiné instrukční sady skončí chybou **UsageFault** s příznakem INVSTATE [[27, s. 43]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=43). Adresy funkcí v Thumbu mají bit 0 nastavený na 1 [[8, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=52).

**Thumb-2 vs. ARM:** ARM má **pevných 32 bitů** a pole podmínky v každé instrukci [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[8, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=37). Thumb-2 **míchá 16 a 32bitové** instrukce, takže má hustší kód [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44), a podmíněné vykonávání řeší blokem **IT** [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51).

### 2. Pre-index vs. post-index adresování

> **⚡ Rychlá odpověď**
>
> - **Offset a pre-index:** `LDR R1, [R0, #4]` čte z R0+4 a R0 nemění; pre-index s `!` navíc R0 předem posune [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=48).
> - **Post-index:** `LDR R1, [R0], #4` čte z R0 a **pak** R0 += 4 [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=48).
> - Pro průchod polem od začátku je přirozený post-index [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=48), [[8, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=54).

**📝 Vysvětlení**

- **Pre-index:** `LDR R1, [R0, #4]!` nejdřív posune R0 o 4 a pak čte z nové adresy. Bez `!` jde o pouhý offset: `LDR R1, [R0, #4]` čte z R0+4 a R0 nemění [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=48).
- **Post-index:** `LDR R1, [R0], #4` čte **z R0**, **pak** R0 += 4 [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=48).

Průchod polem:
Smyčka načte prvek a zároveň posune ukazatel, čítač jde dolů k nule [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[8, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=54).

```
; načti prvek a posuň ukazatel na další
loop:  LDR  R1, [R0], #4
       ADD  R2, R2, R1
       SUBS R3, R3, #1
       BNE  loop
```

Post-index je přirozený pro průchod od začátku, první prvek se přečte z počáteční adresy [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[8, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=54). Pre-index se hodí, když ukazatel začíná před prvním prvkem *[vlastní úvaha]*, a stejný princip má `PUSH`: SP se nejdřív sníží a pak se zapisuje [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28).

### 3. `BL` a LR

> **⚡ Rychlá odpověď**
>
> `BL` (Branch with Link, volání funkce) uloží **návratovou adresu do LR** (Link Register, R14) a skočí; návrat je `BX LR` [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49). Když funkce volá další, musí LR uložit (`PUSH {…, LR}`) a vrátit se `POP {…, PC}` [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38).

**📝 Vysvětlení**

`BL label` (Branch with Link) **uloží návratovou adresu** (adresa následující instrukce, s Thumb bitem) do **LR (R14)** a skočí na `label`. Volaná funkce se vrací `BX LR`, který nastaví PC = LR [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49).

Pokud volaná funkce sama volá další funkci, musí LR nejdřív **uložit na zásobník** (`PUSH {…, LR}`), protože další `BL` by ho přepsal [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), a vrátit se `POP {…, PC}` [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38). Funkce, která nic nevolá, LR ukládat nemusí a vrátí se rovnou `BX LR` [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[8, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=54).

### 4. Blok IT

> **⚡ Rychlá odpověď**
>
> **`IT`** nastaví podmínku až pro **4 následující instrukce**. Krátké if/else proběhne bez skoku, tedy bez vyprázdnění pipeline. Nahrazuje podmínku v každé instrukci z původní sady ARM [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51).

**📝 Vysvětlení**

V sadě Thumb-2 už každá instrukce pole podmínky nenese a podmíněné vykonávání zůstalo jen přes blok IT [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51). **`IT` (If-Then)** nastaví podmínku pro **až 4 následující instrukce**; např. `ITE GT` provede první při GT a druhou při opačné podmínce [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51).

**Výkon:** krátká podmíněná sekvence se provede **bez skoku**, takže nedojde k chybné predikci ani vyprázdnění pipeline [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151). To je výhodné pro krátké if/else, `max` [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51) a `abs` [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151).

**Historie:** IT nahrazuje plné **podmíněné vykonávání** klasické sady ARM (podmínka v každé instrukci od ARM1) [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51). V 64bitovém ARMv8 bylo všeobecné podmíněné vykonávání odstraněno, protože u širokých jader mimo pořadí překáží [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=33); zůstal podmíněný výběr `CSEL` [[8, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=33).

### 5. Načti–uprav–ulož (inkrement na adrese v R1)

> **⚡ Rychlá odpověď**
>
> ```
> ; načti hodnotu z adresy v R1
> LDR  R0, [R1]
> ; uprav: přičti 1
> ADDS R0, R0, #1
> ; ulož zpět
> STR  R0, [R1]
> ```
>
> Vzor plyne z load/store architektury: aritmetika běží jen mezi registry [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[8, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=45). Sekvence **není atomická**: pro sdílenou proměnnou je potřeba kritická sekce [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86) nebo `LDREX`/`STREX` [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38).

### 6. Kdy ruční assembler; proč intrinsics

> **⚡ Rychlá odpověď**
>
> - **Assembler se vyplatí:** pro instrukce, které kompilátor z C nevytvoří (DSP/SIMD, saturace, `CLZ`, `RBIT`), pro kód s přesným počtem taktů a pro velmi těsnou horkou smyčku [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55).
> - **Intrinsics** (`__CLZ()`, `__SSAT()`) jsou lepší: jedna instrukce v čitelném zápisu a kompilátor kolem ní dál plánuje [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55).

**📝 Vysvětlení**

Ruční assembler (nebo intrinsics) zrychlí kód jen ve třech situacích [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55):
1. **Kompilátor z přenositelného C nevytvoří speciální instrukci:** DSP/SIMD (`SMLAD`), saturace (`SSAT`), obrácení bitů (`RBIT`), počítání nul (`CLZ`) [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55), [[8, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=56).
2. **Kód s přesným počtem taktů:** časované smyčky, bit-banging protokolu [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55).
3. **Velmi těsná horká smyčka** (jádro DSP), kde rozhoduje každý takt [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55).

Mimo zrychlování se bez assembleru neobejde startup kód a atomické sekvence [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), v RTOS přepnutí kontextu [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76). **Intrinsics** jsou obvykle lepší než celá funkce v asm: jediná instrukce, ale čitelná a kompilátor kolem ní dál plánuje [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55). Jsou přenositelné v rámci jádra [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=60) a s `-O2` ruční assembler kompilátor většinou nepřekoná [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55). MISRA navíc assembler bere jako výjimku vyžadující zdůvodnění [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=60).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[1, s. 143]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=148), [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 146]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=151), [[1, s. 147]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=152), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=33), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=37), [[8, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=44), [[8, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=45), [[8, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=48), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49), [[8, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=51), [[8, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=52), [[8, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=54), [[8, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=55), [[8, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=56), [[8, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=60)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=38)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 43]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 7.5 RISC-V: jiná sada kompromisů

### 1. Tři návrhová rozhodnutí RISC-V

> **⚡ Rychlá odpověď**
>
> - **Otevřenost:** kdokoli si postaví vlastní čip a přidá instrukce, bez vazby na dodavatele [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).
> - **Modularita:** malý základ + rozšíření; platí se jen za to, co se použije [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63).
> - **Záměrná minimalizace:** jednodušší dekodér a hardware, ale víc instrukcí na úlohu [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).

**📝 Vysvětlení**

1. **Otevřenost:** ISA je dostupná bez licenčních poplatků. Kdokoli může postavit vlastní křemík, přidat vlastní instrukce a není vázán na jednoho dodavatele [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).
2. **Modularita:** malý povinný základ plus volitelná rozšíření. Tatáž ISA škáluje od čipu za dolar po superpočítač a návrhář platí jen za to, co použije [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63).
3. **Záměrná minimalizace:** malý základ a registr `x0` natvrdo nulový. Dekodér a hardware jsou jednodušší, ale na úlohu je potřeba o něco víc instrukcí; složitost se přesouvá do kompilátoru a rozšíření [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).

K minimalizaci patří i to, že RISC-V **nemá příznaky** (podmíněný skok porovnává registry přímo, `blt a0, a1, cil`) ani podmíněné vykonávání [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64), a pravidelný formát, kde jsou pole instrukce na známých pozicích [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[8, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=26).

### 2. Registr x0

> **⚡ Rychlá odpověď**
>
> `x0` je vždy 0 a zápis se zahodí. Běžné operace jsou pak jen zvláštní případy obecných instrukcí (`MV`, `LI`, `NOP`, `BEQZ`, `J`, `NEG`), takže ISA je menší a dekodér jednodušší [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=65).
>
> Příklady: `MV rd, rs` = `ADDI rd, rs, 0`; `NOP` = `ADDI x0, x0, 0`; `NEG rd, rs` = `SUB rd, x0, rs` [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154).

**📝 Vysvětlení**

`x0` je vždy 0 [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62) a zápis do něj se zahodí *[mimo podklady předmětu]*. Spousta operací se tak vyjádří obecnými instrukcemi bez zvláštních opkódů [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154):
- `MV rd, rs` = `ADDI rd, rs, 0` [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154); načtení malé konstanty `LI rd, imm` = `ADDI rd, x0, imm` *[mimo podklady předmětu]*,
- `NOP` = `ADDI x0, x0, 0` [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154),
- `BNEZ rs, label` = `BNE rs, x0, label` (porovnání s nulou) [[8, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=65),
- skok bez uložení návratové adresy `J label` = `JAL x0, label` *[mimo podklady předmětu]*,
- negace `NEG rd, rs` = `SUB rd, x0, rs` [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154).

ISA je tak menší a dekodér jednodušší [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154).

### 3. Modularita RISC-V pro embedded

> **⚡ Rychlá odpověď**
>
> Výrobce vezme jen potřebná rozšíření (např. RV32IMC bez FPU) nebo přidá vlastní instrukce. Výsledkem je **minimální plocha, spotřeba a cena** a přitom standardní toolchain [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63).

**📝 Vysvětlení**

Výrobce si zvolí jen potřebná rozšíření: mikrokontrolér RV32IMC (základ, násobení, komprimované instrukce), aplikační jádro RV64GC s plovoucí čárkou [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63). Nejmenší čipy mají jen 16 registrů (CH32V003, RV32EC) [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62).

Pro embedded je nejcennější možnost **doménově specifických rozšíření**, vlastních instrukcí pro DSP, kryptografii nebo strojové učení, bez zásahu do zbytku ISA [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63). Čip obsahuje jen to, co aplikace potřebuje [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), což šetří plochu, spotřebu i cenu *[vlastní úvaha]*.

### 4. Co RISC-V vynechává oproti ARM

> **⚡ Rychlá odpověď**
>
> - **Vynechává:** podmíněné vykonávání a IT, příznaky NZCV, barrel shifter a postindexaci [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).
> - **Důsledek:** jednodušší dekodér a hardware, ale o něco delší kód [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64); délku zmírní rozšíření C [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).

**📝 Vysvětlení**

- **Podmíněné vykonávání a blok IT:** větvení jen skoky (spoléhá na predikci, nebo rozšíření Zicond) [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).
- **Příznaky NZCV:** porovnání je přímo ve skoku [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).
- **Barrel shifter a postindexace:** posun i úprava ukazatele jsou zvláštní instrukce [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).

**Důsledek:** **jednodušší dekodér a hardware** za cenu o něco delšího kódu [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64). Např. smyčka součtu pole má na ARM 4 instrukce na prvek a na RISC-V 5, protože ukazatel se posouvá zvlášť [[8, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=65). Velikost kódu zmírňuje rozšíření C s 16bitovými instrukcemi [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 140]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=145), [[1, s. 149]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=154), [[1, s. 150]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=155)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=26), [[8, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=62), [[8, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=63), [[8, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=64), [[8, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=65)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
