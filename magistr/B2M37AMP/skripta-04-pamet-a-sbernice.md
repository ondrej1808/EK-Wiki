# Skripta 4: Paměť a systémové sběrnice

Otázky jsou kontrolní otázky ze skript [[1, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=103), [[1, s. 99]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=104), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Mapa Cortex-M:** Code `0x0000_0000`, SRAM `0x2000_0000`, Peripheral `0x4000_0000`, externí RAM `0x6000_0000`, systém (NVIC, SysTick) `0xE000_0000` [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[5, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=9).
> - **Sekce:** `.text` a `.rodata` ve Flash; `.data` má počáteční hodnoty ve Flash (load adresa) a běží v RAM (run adresa); `.bss` jen v RAM [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23). Startup kopíruje `.data` a nuluje `.bss` [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23).
> - **Device memory:** bez cache a se striktním pořadím [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35). Pro jednotlivé bity atomické registry set/reset místo `|=` [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37).
> - **AMBA:** AHB rychlá, zřetězená, burst; APB jednoduchá a pomalá, za mostem; AXI oddělené kanály a transakce mimo pořadí (M7) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41), [[5, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=48).
> - **Bus matrix:** různé dvojice master–slave běží souběžně, na stejném slave jeden čeká (bus stall) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51).
> - **Wait states:** Flash je pomalejší než jádro, 5 WS při 168 MHz. Zakrývá to prefetch a cache. SRAM 0 WS [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=52), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53).
> - **Cache:** časová a prostorová lokalita [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=56), řádek 32 B (M7) [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119). S DMA hrozí nekoherence [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=58).
> - **Alokace:** `malloc` je nedeterministický a fragmentuje. Náhrady: statická alokace, pool (stejné bloky, konstantní čas), arena (uvolnění naráz) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67).

---

## 4.1 Paměťová mapa: jeden adresový prostor pro všechno

### 1. Výhoda jednoho adresového prostoru

> **⚡ Rychlá odpověď**
>
> Paměť i periferie se ovládají stejnými `LDR`/`STR`, jádro nepotřebuje zvláštní I/O instrukce [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[5, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=7). Rozložení je dané architekturou, takže je kód přenositelný mezi čipy a výrobci [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[5, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=8). V C je ovladač jen práce s ukazateli na struktury registrů [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=34).

**📝 Vysvětlení**

Paměti (Flash, SRAM) i periferie mají adresy ve stejném 32bitovém prostoru (4 GB) a přistupuje se k nim stejnými instrukcemi `LDR`/`STR`. Výhody [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[5, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=7):
- **jednodušší jádro i překladač:** žádné speciální I/O instrukce jako `IN`/`OUT` na x86 [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=34),
- s registry periferií lze pracovat jako s proměnnými v C (struktury, ukazatele, bez assembleru), [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=11), [[5, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=34)
- **přenositelnost:** rozložení určuje architektura, ne výrobce, takže překladač i ladicí nástroje vědí, kde co hledat [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[5, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=8),
- DMA přenáší mezi pamětí a periferií stejně jako mezi adresami [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108),
- ochrana MPU platí pro paměť i periferie; oblastem přiřadí typ paměti a práva [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=19). I samo jádro (NVIC, SysTick, MPU) se nastavuje zápisem na adresu [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=17).

### 2. Startup kód, `.data` a `.bss`

> **⚡ Rychlá odpověď**
>
> Startup zkopíruje **`.data` z Flash do RAM**, vynuluje **`.bss`**, zavolá `SystemInit` a pak `main`. Počáteční hodnoty musí být ve Flash, protože obsah RAM není po zapnutí definovaný [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23).

**📝 Vysvětlení**

![Kopie .data z Flash do RAM a nulování .bss](magistr/B2M37AMP/img/s04-data-bss.svg)

*Vlastní obrázek podle* [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23)*.*

Startup kód (`Reset_Handler`) před `main()`:
1. **zkopíruje `.data`** (inicializované globální proměnné) z Flash do RAM, [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23)
2. **vynuluje `.bss`** (neinicializované a nulové globální proměnné), [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23)
3. zavolá `SystemInit` (hodiny, FPU) a pak `main` [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93).

Počáteční hodnoty `.data` musí ležet v trvalé paměti, tedy ve **Flash**, protože obsah RAM se po resetu nedefinuje. Flash je ale jen pro čtení, takže proměnná musí za běhu žít v RAM, kam ji startup zkopíruje [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23).

### 3. VTOR a bootloader

> **⚡ Rychlá odpověď**
>
> Bez nastavení `SCB->VTOR` by přerušení aplikace končila v **obsluhách bootloaderu** [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93). Postup: nastavit VTOR, MSP z prvního slova tabulky aplikace a skočit na její `Reset_Handler` (druhé slovo) [[5, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=15).

**📝 Vysvětlení**

Po resetu jádro čte tabulku vektorů od adresy 0 (zrcadlená Flash) [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=8), kde je tabulka **bootloaderu**. Aplikace leží výš (např. `0x0800 8000`) a má vlastní tabulku vektorů [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93).

Bez nastavení `SCB->VTOR` na adresu tabulky aplikace by NVIC četl vektory ze staré adresy a každé přerušení aplikace by skončilo v **obsluze bootloaderu** [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93). VTOR se proto před skokem přesměruje (tabulka zarovnaná na 512 B), nastaví se MSP z prvního slova tabulky aplikace a skočí se na adresu z druhého slova, tedy na její `Reset_Handler` [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=15).

### 4. DMA a CCM RAM

> **⚡ Rychlá odpověď**
>
> **CCM RAM** je připojená přímo na jádro, mimo bus matrix, takže k ní **DMA nemá přístup** [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42). Hodí se pro data, se kterými pracuje jen jádro [[5, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=14).

**📝 Vysvětlení**

**CCM RAM** (64 kB u STM32F407) je připojená **přímo na D-Code sběrnici jádra**, mimo bus matrix [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42). Má nulové čekání, ale **DMA k ní nemá přístup** a buffer v ní nikdy nenaplní [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=14), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42); přenos skončí chybou (transfer error) *[vlastní úvaha]*. CCM se hodí pro pracovní data jádra, např. buffer výpočtu FFT [[5, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=14).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=7), [[5, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=8), [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10), [[5, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=11), [[5, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=14), [[5, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=15), [[5, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=17), [[5, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=19), [[5, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=23), [[5, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=34), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 4.2 Linker a umístění v paměti

### 1. Úloha linkeru a linker script

> **⚡ Rychlá odpověď**
>
> Linker sloučí stejnojmenné sekce, vyřeší odkazy mezi moduly a přiřadí jim adresy [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=22). **Linker script** definuje oblasti (`MEMORY`), umístění sekcí (`SECTIONS`) a symboly pro startup (`_sdata`, `_edata`) [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95), [[5, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=24).

**📝 Vysvětlení**

Kompilátor a assembler vyrobí objektové soubory, které mají sekce (`.text`, `.data`, `.bss`, `.rodata`) s relativními či symbolickými odkazy a nevědí, kam do paměti patří [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94). Linker:
- **slučuje** stejnojmenné sekce ze všech objektů a knihoven, [[5, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=22)
- **rozmístí je do paměti** podle linker scriptu a dosadí konečné adresy (relokace) [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=22),
- vyřeší symboly (odkazy na funkce a proměnné v jiných souborech), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=22)
- vytvoří výstup (ELF → BIN/HEX) [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=22). Nepoužité sekce může vyhodit; tabulku vektorů před tím chrání `KEEP` [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95).

**Linker script** (`.ld`) definuje paměťové oblasti (`MEMORY { FLASH: ORIGIN=0x08000000, LENGTH=512K; RAM: ... }`) a v bloku `SECTIONS` určuje, kam se která sekce umístí: `.isr_vector` na začátek Flash, `.text` do Flash, `.data` do RAM s obrazem ve Flash (`> RAM AT> FLASH`) [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95), [[5, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=24). Exportuje také symboly pro startup (`_sdata`, `_edata`, `_sidata`, `_sbss`, `_ebss`) a začátek haldy `_end` [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95), [[5, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=24).

### 2. Load vs. run adresa `.data`

> **⚡ Rychlá odpověď**
>
> - **Run adresa (VMA)** je v RAM, protože tam program proměnné čte a mění [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94).
> - **Load adresa (LMA)** je ve Flash, kde je uložená počáteční hodnota (trvalá) [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94).
>
> Kopii provede **startup kód** (`Reset_Handler`) před `main` pomocí symbolů z linker scriptu (`_sidata` → `_sdata`..`_edata`) [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=24).

**📝 Vysvětlení**

![Kopie .data z Flash do RAM a nulování .bss](magistr/B2M37AMP/img/s04-data-bss.svg)

*Vlastní obrázek podle* [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[5, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=24)*.*

### 3. Automatická registrace ovladačů přes vlastní sekci

> **⚡ Rychlá odpověď**
>
> Každý ovladač vloží záznam do vlastní sekce (`section(".drivers")`) [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67). Linker je seskupí mezi symboly `_drivers_start` a `_drivers_end` (s `KEEP()`) a program pole projde. Nový ovladač se přidá jediným záznamem v jeho vlastním souboru [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95).

**📝 Vysvětlení**

Každý ovladač definuje záznam (jméno a inicializační funkci) s atributem `__attribute__((section(".drivers")))` [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67). Linker script všechny tyto záznamy z různých objektů seskupí za sebe do jedné sekce a ohraničí je symboly `_drivers_start` a `_drivers_end` (s `KEEP()`, aby je neodstranil) [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95).

Program pak projde pole mezi těmito symboly a inicializuje všechny ovladače. Nový ovladač se přidá **bez úpravy centrálního seznamu**. Vzor (linker-set, init array) používá Linux, Zephyr i řada RTOS [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95).

### 4. Varianta libc

> **⚡ Rychlá odpověď**
>
> - **newlib:** úplná libc, 100–200 kB [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26).
> - **newlib-nano:** zlomek velikosti, zmenšené printf/scanf (float jen na vyžádání) [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26).
> - Kompromis **velikost vs. funkčnost**; velikost libc je rozpočtová položka ve Flash, proto se na MCU volí nano [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26).

**📝 Vysvětlení**

- **newlib:** úplná libc (stdio, malloc), 100–200 kB, vyžaduje systémová volání [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26).
- **newlib-nano:** odlehčená, asi 30 kB, `printf` bez float; pro MCU výchozí volba [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26). Zapíná se `--specs=nano.specs` [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=29).
- **picolibc:** velmi malá, spojení newlib a avr-libc; **microlib:** minimální knihovna pro ARM/Keil [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26).

Jde o kompromis **velikost kódu vs. funkčnost**: na MCU s omezenou Flash se volí odlehčené varianty [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26).

### 5. Syscall na bare-metal; `printf` na UART

> **⚡ Rychlá odpověď**
>
> Bez OS musí nízkoúrovňové funkce libc (`_write`, `_read`, `_sbrk`) dodat aplikace [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=27). `printf` se napojí na UART implementací **`_write()`**, která odešle `len` bajtů a vrátí `len` [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=31).

**📝 Vysvětlení**

Na bare-metal není operační systém, takže funkce libc jako `printf` končí voláním nízkoúrovňových funkcí `_write`, `_read`, `_sbrk`. Ty musí dodat aplikace, jinak linker hlásí chybu (`undefined reference to '_write'`). S `-lnosys` se přilinkují prázdné stuby: sestavení projde, ale `printf` nic nevypíše [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=27), [[5, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=30), [[5, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=31).

`printf` se napojí na UART implementací `_write`:

```c
int _write(int fd, char *buf, int len) {
    // nebo HAL_UART_Transmit
    for (int i = 0; i < len; i++)
        uart_putc(buf[i]);
    return len;
}
```

Podobně `_sbrk` posouvá hranici haldy nad symbolem `_end` z linker scriptu, odkud bere paměť `malloc` [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96), [[5, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=28).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[1, s. 88]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=93), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[1, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=95), [[1, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=22), [[5, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=24), [[5, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=26), [[5, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=28), [[5, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=29), [[5, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=30), [[5, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=31)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 4.3 Memory-mapped I/O: periferie jako adresy

### 1. SRAM buňka vs. registr periferie; `volatile`

> **⚡ Rychlá odpověď**
>
> Buňka SRAM je pasivní: opakované čtení vrátí totéž. Registr periferie je aktivní: čtení `DR` odebere přijatý bajt a zápis do `ODR` přepne pin [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35). Bez `volatile` by překladač přístupy vynechal nebo sloučil [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=36).

**📝 Vysvětlení**

- **SRAM je pasivní:** co se do ní zapíše, v ní zůstane, a opakované čtení vrátí totéž [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35).
- **Registr periferie je aktivní:** každý přístup může mít vedlejší účinek. Čtení `USART->DR` odebere přijatý bajt, zápis do `GPIO->ODR` přepne pin, a na pořadí přístupů záleží [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35). Hodnotu navíc může kdykoli **změnit hardware** [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[2, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=64).

Bez `volatile` by překladač předpokládal běžnou paměť: dva zápisy do `ODR` by směl sloučit do jednoho a čtení stavového registru ve smyčce nahradit jediným [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=36). Ovladač by pak selhal [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97).

### 2. Device memory

> **⚡ Rychlá odpověď**
>
> **Device memory** je typ paměti pro periferie: bez cache a se striktním pořadím, každý přístup skutečně proběhne na sběrnici [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35). Z cache by jádro četlo starou kopii stavového registru *[vlastní úvaha]*.

**📝 Vysvětlení**

**Device memory** je paměťový typ (v ARM paměťovém modelu) pro periferie: bez cache, přístupy se nesmí vynechat, sloučit ani přeskupit [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35). Typ *Strongly-ordered* navíc čeká na dokončení přístupu; u typu Device si dokončení zápisu vynutí bariéra `DSB` [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18).

Periferie se cacheovat nesmí, protože mají vedlejší účinky a každý přístup musí proběhnout na sběrnici [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35). Cache by vracela starou kopii stavového registru a zápis by v ní mohl zůstat *[vlastní úvaha]*. Oblast periferií je ve výchozí mapě typu Device [[27, s. 27]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=27), typ paměti lze po regionech změnit v MPU [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[5, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=19).

### 3. Read-modify-write hazard na ODR

> **⚡ Rychlá odpověď**
>
> `ODR |= …` je `LDR` → `ORR` → `STR`; změna z ISR mezi čtením a zápisem se ztratí. Zápis do **BSRR** je jeden zápis bez čtení, proto je atomický [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37).

**📝 Vysvětlení**

![Ztracená změna při čti–uprav–zapiš](magistr/B2M37AMP/img/s02-odr-soubeh.svg)

*Vlastní obrázek podle* [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37)*.*

`GPIOA->ODR |= (1<<5);` se rozloží na `LDR` (čti ODR) → `ORR` → `STR` (zapiš). Pokud mezi čtením a zápisem přijde ISR, která změní jiný bit ODR (např. pin 6), hlavní program pak zapíše **starou kopii** a změnu z ISR zruší [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37).

**BSRR:** zápis `GPIOA->BSRR = (1<<5)` nastaví pin 5 a `GPIOA->BSRR = (1<<(5+16))` ho vynuluje [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37). Je to jediný zápis bez předchozího čtení, nuly nic nemění, takže hazard zmizí [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=64)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=18), [[5, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=19), [[5, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=35), [[5, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=36), [[5, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=37)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 27]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=27)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 4.4 AMBA a bus matrix: jak je čip propojen

### 1. Proč víc protokolů AMBA

> **⚡ Rychlá odpověď**
>
> - **AXI:** nejvyšší propustnost, složitá (Cortex-A/M7). **AHB:** zřetězená, burst (paměti, DMA). **APB:** jednoduchá a úsporná (UART, I2C, TIM) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41).
> - Jediný protokol by byl zbytečně složitý pro periferie, nebo pomalý pro paměti [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41).

**📝 Vysvětlení**

Paměť a rychlá periferie potřebují propustnost, pomalá periferie jednoduchost a nízkou spotřebu; jeden protokol nesplní obojí optimálně [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41):
- **AXI:** vícekanálová, nejvyšší propustnost. Má oddělené kanály (AW, W, B, AR, R), více transakcí současně a dokončování mimo pořadí. Pro výkonná jádra (Cortex-M7) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41), [[5, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=48).
- **AHB:** zřetězená, burst přenosy. Střední složitost, pro paměti, DMA a rychlé periferie [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41), [[5, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=44).
- **APB:** jednoduchá, bez zřetězení, nízká spotřeba a malá plocha. Pro pomalé registrové periferie (UART, I2C, TIM) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41), [[5, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=46).

Cortex-M4 používá AHB-Lite a APB propojené mostem [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41); každý blok tak dostane vhodné rozhraní.

### 2. Bus matrix a souběh

> **⚡ Rychlá odpověď**
>
> **Bus matrix** je crossbar mezi více mastery a slave zařízeními; přenosy různými cestami běží **současně** (jádro čte Flash, DMA zapisuje do SRAM2). Souběh zmizí, když dva mastery chtějí **stejný slave**: jeden čeká [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42), [[5, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=43).

**📝 Vysvětlení**

![Bus matrix a souběžné přenosy](magistr/B2M37AMP/img/s01-bus-matrix.svg)

*Vlastní obrázek podle* [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42)*.*

Bus matrix je **křížový přepínač** (crossbar) mezi více mastery (jádro přes I-Code, D-Code a S-bus, DMA1, DMA2, u F407 i Ethernet a USB) a více slave zařízeními (Flash, SRAM1, SRAM2, AHB periferie a mosty na APB) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42). Když jádro čte Flash a DMA zapisuje do SRAM2, jdou přenosy různými cestami **současně** [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42).

Souběh **zmizí**, když dva mastery přistupují ke **stejnému slave** (např. jádro i DMA do stejné banky SRAM) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=43). Arbitr pak pustí jednoho a druhý čeká (bus stall) [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51). Proto se buffery rozdělují do různých bank [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=43).

### 3. Zřetězená AHB

> **⚡ Rychlá odpověď**
>
> Zatímco běží **datová fáze** jednoho přenosu, na adresních vodičích už je **adresa dalšího**. Sběrnice tak předává slovo prakticky každý takt [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=44).

**📝 Vysvětlení**

![Zřetězená adresní a datová fáze na AHB](magistr/B2M37AMP/img/s04-ahb.svg)

*Vlastní obrázek podle* [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=44)*.*

AHB přenos má **adresní fázi** a **datovou fázi**. Zřetězení znamená, že se překrývají: během dat prvního přenosu už master klade adresu druhého. Sběrnice tak předává **slovo prakticky každý takt** [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=44). Navíc umí burst, souvislý blok 4, 8 nebo 16 slov s předvídatelnými adresami [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[5, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=44).

### 4. Drahý přístup k APB

> **⚡ Rychlá odpověď**
>
> Přístup jde přes **most AHB→APB**, který stojí několik taktů a rozdělí burst na jednotlivé přenosy [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=47). APB není zřetězená (nejméně 2 takty) a běží na nižší frekvenci [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=46). Rychlé datové proudy proto patří na AHB [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=47).

**📝 Vysvětlení**

Přístup jde přes **most AHB→APB**, který přeloží protokol a překlene rozdíl frekvencí. To stojí několik taktů a burst se rozpadne na jednotlivé přenosy [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=47). APB není zřetězená, každý přenos má fáze setup a access, tedy nejméně 2 takty [[5, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=46). Navíc běží na **nižší frekvenci**: u STM32F4 APB1 42 MHz a APB2 84 MHz proti 168 MHz na AHB [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=46).

**Důsledek:** rychlé datové proudy (vysokorychlostní SPI, paměť) patří na AHB, pomalé (UART, I2C) klidně na APB [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=47). I DMA k periferiím na APB je pomalejší než k AHB [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=47). GPIO je u STM32F4 přímo na AHB1 [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10), [[5, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=41), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42), [[5, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=43), [[5, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=44), [[5, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=46), [[5, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=47), [[5, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=48), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 4.5 Arbitráž, wait states, paměťová zeď a cache

### 1. Fixní priorita vs. round-robin

> **⚡ Rychlá odpověď**
>
> - **Fixní priorita:** jednoduchá, deterministická pro kritický master; hrozí **vyhladovění** ostatních [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51).
> - **Round-robin:** spravedlivý, nikdo nehladoví, ale latence je méně předvídatelná [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51).

**📝 Vysvětlení**

- **Fixní priorita:** vyšší priorita vždy vyhraje. Je to jednoduché a kritický master má přednost (např. zvuk před logováním). Riziko: nižší priorita může **hladovět** (starvation) [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51).
- **Round-robin:** masteři se střídají. Je to **spravedlivé** a nikdo nehladoví. Riziko: latence je méně předvídatelná a kritický master nemá přednost [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51).

Kombinací je **vážený round-robin**, kde vyšší priorita dostane víc slotů [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51). Bus matrix STM32F4 přiděluje přístup round-robin; nastavitelná priorita DMA (`PL`) určuje jen pořadí streamů uvnitř jednoho řadiče DMA [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51). (Skripta na s. 95 uvádějí u STM32 fixní priority [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), manuál potvrzuje round-robin [[22, s. 38]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=38).)

### 2. Wait states Flash vs. SRAM; prefetch a cache

> **⚡ Rychlá odpověď**
>
> Flash je mnohem pomalejší než jádro (řádově 25–30 MHz proti 168 MHz), proto potřebuje wait states; SRAM běží s 0 WS [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=52), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53). Zmírňuje to **široké čtení** (128 b), **prefetch** a malá **cache** u Flash (ART) [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53).

**📝 Vysvětlení**

Flash je výrazně pomalejší než jádro na plné frekvenci (řádově 25–30 MHz proti 168 MHz), takže se při čtení vkládají **wait states**: na STM32F4 při 168 MHz jich je 5 [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=52). SRAM běží na rychlosti jádra, tedy s 0 WS [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53).

Zmírnění:
- **široké čtení** (128 bitů = 4 instrukce najednou), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53)
- **prefetch** (načítá instrukce dopředu) [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53),
- malá **instrukční a datová cache** u Flash. Prefetch s cache tvoří ART akcelerátor; u lineárního kódu má úspěšnost nad 95 %, takže se 5 WS prakticky skryje [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53).

### 3. Paměťová zeď a cache

> **⚡ Rychlá odpověď**
>
> **Paměťová zeď:** procesory zrychlovaly mnohem víc než paměti, takže výkon omezuje čekání na data. **Cache** drží kopie u jádra a využívá **časovou lokalitu** (totéž znovu) a **prostorovou lokalitu** (sousední adresy) [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=55), [[5, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=56).

**📝 Vysvětlení**

**Paměťová zeď (memory wall):** výkon jader rostl desítky let mnohem rychleji než rychlost hlavní paměti. Bez protiopatření by procesor většinu času čekal na data, místo aby počítal [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=55).

**Cache** je malá rychlá paměť blízko jádra, která drží kopie často používaných dat. Funguje díky **principu lokality** [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=56):
- **časová lokalita:** program přistupuje opakovaně k týmž místům [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=56) (smyčky, proměnné),
- **prostorová lokalita:** přistupuje i k sousedním adresám [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=56) (sekvenční kód, pole). Proto se načítá celý řádek cache, u M7 32 B [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119).

Malá cache tak zachytí velkou část přístupů a pomalou paměť skryje [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100).

### 4. Datová cache u M0–M4 vs. M7

> **⚡ Rychlá odpověď**
>
> M0–M4 mají SRAM s 0 WS a jejich determinismus stojí na stálé době přístupu; Flash řeší prefetch [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57). M7 s cache získá výkon, ale platí za něj **koherencí s DMA** (clean/invalidate) a menší předvídatelností [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57), [[5, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=58).

**📝 Vysvětlení**

M0–M4 nemají datovou cache: přístup do SRAM trvá vždy stejně (0 WS), na čemž stojí jejich **determinismus**, a pomalou Flash řeší prefetch [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57). Datová cache by u nich jen přidala plochu a spotřebu *[vlastní úvaha]*.

M7 (např. STM32H7) má oddělenou I-cache a D-cache, čímž získá výkon [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57). **Platí za to:**
- **koherencí s DMA:** DMA cache nevidí, takže je nutné clean/invalidate nebo necacheované oblasti přes MPU, [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=58)
- **horší předvídatelností:** víc skryté latence znamená méně předvídatelnosti [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57); výpadek cache mění dobu běhu, a tím i WCET [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16),
- zarovnáním bufferů na řádek cache a nastavením oblastí v MPU [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101).

Pro data a kód se stálou dobou přístupu má M7 paměť **TCM** připojenou přímo k jádru; u STM32F4 jí odpovídá CCM [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=51), [[5, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=52), [[5, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=53), [[5, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=55), [[5, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=56), [[5, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=57), [[5, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=58)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 38]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=38)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 4.6 Dynamická alokace

### 1. Jak pracuje `malloc`/`free`

> **⚡ Rychlá odpověď**
>
> `malloc` prohledá **seznam volných bloků** a z nalezeného bloku oddělí část, `free` ho vrátí a případně sloučí se sousedy. Doba závisí na stavu haldy, proto je proměnlivá [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).

**📝 Vysvětlení**

Halda je souvislá oblast paměti (roste přes `_sbrk`). Alokátor udržuje **seznam volných bloků**, každý blok má hlavičku (velikost, příznak obsazení) [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=28), [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).

- `malloc(n)` **prohledá seznam**, najde dost velký souvislý blok, oddělí z něj část a vrátí ukazatel; při neúspěchu vrátí `NULL` [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).
- `free` blok vrátí do seznamu a **sloučí ho** se sousedními volnými bloky (koalescence) [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).

Doba běhu je **proměnlivá**, protože jde o lineární hledání v seznamu a závisí na stavu haldy [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).

### 2. Fragmentace

> **⚡ Rychlá odpověď**
>
> **Fragmentace** = volná paměť je rozdrobená na malé nesouvislé bloky (externí) nebo je blok větší než požadavek (interní). Při běhu bez restartu narůstá, až alokace náhle **selže**, i když součet volné paměti stačí [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63).

**📝 Vysvětlení**

![Fragmentovaná halda](magistr/B2M37AMP/img/s04-fragmentace.svg)

*Vlastní obrázek podle* [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63)*.*

**Fragmentace** znamená, že volná paměť je rozdrobená na mnoho malých nesouvislých bloků mezi obsazenými [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63).
- **Vnější:** celkově je volné paměti dost, ale žádný souvislý blok není dost velký [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63).
- **Vnitřní:** přidělený blok je větší než požadavek (zarovnání, hlavičky) *[mimo podklady předmětu]*.

V dlouho běžícím zařízení (měsíce až roky bez restartu) fragmentace postupně **narůstá**. Po dlouhé době alokace náhle **selže**, i když součet volné paměti stačí. Taková chyba se nepozná při testu a projeví se nepředvídatelně v provozu [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63).

### 3. `malloc` v kritickém kódu jako riziko

> **⚡ Rychlá odpověď**
>
> - **Determinismus:** neomezitelná doba běhu [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64).
> - **Paměť:** fragmentace, úniky, nelze staticky ověřit, že vystačí [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64).
> - **Selhání:** `NULL` za běhu bez rozumné možnosti zotavení [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64).

**📝 Vysvětlení**

- **Determinismus:** doba běhu závisí na stavu haldy a nelze pro ni stanovit horní mez (WCET) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64); nesmí se volat z ISR [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68).
- **Paměť:** fragmentace a režie hlaviček [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64). Nelze staticky dokázat, že paměť vystačí [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64).
- **Selhání:** `malloc` může vrátit `NULL` za běhu a program se z nedostatku paměti často nemůže zotavit [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64). MISRA dynamickou alokaci v kritickém kódu zakazuje (pravidlo 21.3) [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64). Hrozí i chyby programátora: zapomenuté uvolnění, použití po uvolnění, dvojí uvolnění *[mimo podklady předmětu]*.

### 4. Pool vs. arena

> **⚡ Rychlá odpověď**
>
> - **Pool:** bloky pevné velikosti, O(1), bez vnější fragmentace, uvolňují se jednotlivě (rámce paketů, struktury úloh) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66).
> - **Arena:** posun ukazatele, O(1), libovolné velikosti, uvolní se vše najednou (dočasná data) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67).
> - Proti `malloc`: deterministický čas a předem známá spotřeba [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67).

**📝 Vysvětlení**

- **Pool:** bloky **pevné velikosti** předem v poli, volné bloky ve spojovém seznamu. Alokace i uvolnění je **O(1)**, **bez vnější fragmentace**, a bloky lze uvolňovat jednotlivě. Použití: objekty stejné velikosti (rámce paketů, struktury úloh) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66).
- **Arena (bump):** alokace jen posouvá ukazatel. Je **O(1)**, velikosti jsou libovolné, ale uvolňuje se **všechno najednou** (reset areny). Použití: data se společným koncem života (zpracování jednoho snímku nebo zprávy) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67).

Oproti `malloc` obojí zaručuje **deterministickou dobu** a **předem danou paměť** bez fragmentace [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=28), [[5, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62), [[5, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=63), [[5, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=64), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
