# Skripta 4: Paměť a systémové sběrnice

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 86](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91) až 99; [Prezentace 4, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Mapa Cortex-M:** Code `0x0000_0000`, SRAM `0x2000_0000`, Peripheral `0x4000_0000`, externí RAM `0x6000_0000`, systém (NVIC, SysTick) `0xE000_0000`.
> - **Sekce:** `.text` a `.rodata` ve Flash; `.data` má adresu uložení (LMA) ve Flash a běhu (VMA) v RAM; `.bss` jen v RAM. Startup kopíruje `.data` a nuluje `.bss`.
> - **Device memory:** bez cache, bez spekulace a přeskupování. Pro jednotlivé bity atomické registry set/reset místo `|=`.
> - **AMBA:** AHB rychlá, zřetězená, burst; APB jednoduchá a pomalá, za mostem; AXI oddělené kanály a transakce mimo pořadí (M7).
> - **Bus matrix:** různé dvojice master–slave běží souběžně, na stejném slave jeden čeká (bus stall).
> - **Wait states:** Flash je pomalejší než jádro, 5 WS při 168 MHz. Zakrývá to prefetch a cache. SRAM 0 WS.
> - **Cache:** časová a prostorová lokalita, řádek 32 B (M7). S DMA hrozí nekoherence.
> - **Alokace:** `malloc` je nedeterministický a fragmentuje. Náhrady: statická alokace, pool (stejné bloky, konstantní čas), arena (uvolnění naráz).

---

## 4.1 Paměťová mapa: jeden adresový prostor pro všechno

*Zdroj:* [Skripta, str. 86](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91)


### 1. Výhoda jednoho adresového prostoru

> **⚡ Rychlá odpověď**
>
> Paměť i periferie se ovládají stejnými `LDR`/`STR`. Jádro nepotřebuje I/O instrukce, s registry se v C pracuje jako s proměnnými, všechny adresovací režimy fungují všude a DMA i MPU zacházejí s pamětí a periferiemi jednotně.

**📝 Vysvětlení**

Paměti (Flash, SRAM) i periferie mají adresy ve stejném 32bitovém prostoru (4 GB) a přistupuje se k nim stejnými instrukcemi `LDR`/`STR`. Výhody:
- **jednodušší ISA a jádro:** žádné speciální I/O instrukce ani zvláštní adresní prostor,
- s registry periferií lze pracovat jako s proměnnými v C (struktury, ukazatele, bez assembleru),
- všechny adresovací režimy jsou použitelné i pro periferie,
- DMA může přenášet mezi pamětí a periferií jednotně,
- bit-banding a ochrana MPU fungují stejně pro paměť i periferie.

### 2. Startup kód, `.data` a `.bss`

> **⚡ Rychlá odpověď**
>
> Startup zkopíruje **`.data` z Flash do RAM**, vynuluje **`.bss`**, zavolá `SystemInit` a pak `main`. Počáteční hodnoty musí být ve Flash, protože RAM je volatilní a po zapnutí má náhodný obsah.

**📝 Vysvětlení**

Startup kód (`Reset_Handler`) před `main()`:
1. **zkopíruje `.data`** (inicializované globální proměnné) z Flash do RAM,
2. **vynuluje `.bss`** (neinicializované a nulové globální proměnné),
3. zavolá `SystemInit` (hodiny, FPU), konstruktory a pak `main`.

Počáteční hodnoty `.data` musí ležet ve **Flash**, protože RAM je **volatilní** a po zapnutí obsahuje náhodný obsah. Jediné trvalé místo je Flash: odtud je startup při každém resetu zkopíruje do RAM, kde se proměnné mohou měnit.

### 3. VTOR a bootloader

> **⚡ Rychlá odpověď**
>
> Bez nastavení `SCB->VTOR` by přerušení v aplikaci skočilo do **handlerů bootloaderu** (špatná obsluha, HardFault). Postup: nastavit VTOR, MSP z prvního slova tabulky aplikace a skočit na její `Reset_Handler`.

**📝 Vysvětlení**

Po resetu jádro čte tabulku vektorů od adresy 0x0 (zrcadlená Flash), kde je tabulka **bootloaderu**. Aplikace leží výš (např. `0x0800 8000`) a má vlastní tabulku vektorů.

Bez nastavení `SCB->VTOR` na adresu tabulky aplikace by každé přerušení v aplikaci skočilo do **handleru bootloaderu**. Výsledkem je špatná obsluha, pád nebo HardFault, případně zacyklení. Aplikace (nebo bootloader před skokem) proto musí VTOR přesměrovat, nastavit MSP z prvního slova tabulky aplikace a skočit na její `Reset_Handler`.

### 4. DMA a CCM RAM

> **⚡ Rychlá odpověď**
>
> **CCM RAM** je připojená přímo na D-bus jádra, mimo bus matrix, takže k ní **DMA nemá přístup** (transfer error). Hodí se pro zásobník a data zpracovávaná jen jádrem.

**📝 Vysvětlení**

**CCM RAM** (Core-Coupled Memory, 64 kB u STM32F4) je připojená **přímo na D-bus jádra**, ne přes bus matrix. Má nulové čekání a nesoutěží s DMA, ale **DMA k ní nemá přístup** (chybí cesta ze sběrnice DMA). DMA buffer v CCM by DMA nemohlo číst ani zapisovat (transfer error). CCM se hodí pro zásobník, proměnné RTOS a data zpracovávaná jen jádrem.

## 4.2 Linker a umístění v paměti

*Zdroj:* [Skripta, str. 89](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94)


### 1. Úloha linkeru a linker script

> **⚡ Rychlá odpověď**
>
> Linker sloučí stejnojmenné sekce, přiřadí jim absolutní adresy, vyřeší symboly a vyhodí nepoužité sekce. **Linker script** definuje oblasti (`MEMORY`), umístění sekcí (`SECTIONS`) a symboly pro startup (`_sdata`, `_estack`).

**📝 Vysvětlení**

Každý objektový soubor má vlastní sekce (`.text`, `.data`, `.bss`, `.rodata`) s relativními adresami a nevyřešenými odkazy na symboly. Linker:
- **slučuje** stejnojmenné sekce ze všech objektů a knihoven,
- **přiřadí absolutní adresy** a provede relokace,
- vyřeší symboly (odkazy na funkce a proměnné v jiných souborech),
- vyhodí nepoužité sekce (`--gc-sections`).

**Linker script** (`.ld`) definuje paměťové oblasti (`MEMORY { FLASH: ORIGIN=0x08000000, LENGTH=512K; RAM: ... }`) a v bloku `SECTIONS` určuje, kam se která sekce umístí (`.isr_vector` na začátek Flash, `.text` do Flash, `.data` do RAM s kopií ve Flash `> RAM AT> FLASH`). Exportuje také symboly pro startup (`_sdata`, `_edata`, `_sidata`, `_estack`).

### 2. Load vs. run adresa `.data`

> **⚡ Rychlá odpověď**
>
> - **Run adresa (VMA)** je v RAM, protože tam program proměnné čte a mění.
> - **Load adresa (LMA)** je ve Flash, kde je uložená počáteční hodnota (trvalá).
>
> Kopii z LMA do VMA provede **startup kód** (`Reset_Handler`) před `main` pomocí symbolů z linker scriptu (`_sidata` → `_sdata`..`_edata`).

### 3. Automatická registrace ovladačů přes vlastní sekci

> **⚡ Rychlá odpověď**
>
> Každý ovladač vloží popisovač do vlastní sekce (`section(".drivers")`). Linker je seskupí mezi symboly `__drivers_start` a `__drivers_end` (s `KEEP()`) a program pole projde. Nový ovladač se přidá **jen přilinkováním**.

**📝 Vysvětlení**

Každý ovladač definuje strukturu (popisovač) s atributem `__attribute__((section(".drivers"), used))`. Linker script všechny takové struktury z různých objektů seskupí za sebe do jedné sekce a obklopí je symboly `__drivers_start` a `__drivers_end` (s `KEEP()`, aby je nevyhodil).

Program pak projde pole mezi těmito symboly a inicializuje všechny ovladače. Nový ovladač se přidá **jen přilinkováním**, bez úpravy centrálního seznamu (stejný princip jako `.init_array` u konstruktorů a Linux initcalls).

### 4. Varianta libc

> **⚡ Rychlá odpověď**
>
> - **Plná newlib:** úplné funkce, desítky kB kódu, víc RAM.
> - **newlib-nano:** zlomek velikosti, zmenšené printf/scanf (float jen na vyžádání).
> - Kompromis **velikost vs. funkčnost**; u malé Flash nano.

**📝 Vysvětlení**

- **Plná newlib:** úplná funkčnost (printf s float, locale, reentrance), ale velký kód (desítky kB) a větší RAM.
- **newlib-nano:** zmenšené printf/scanf (float jen na vyžádání `-u _printf_float`), malloc optimalizovaný na velikost. Zlomek velikosti.
- Případně vlastní minimální implementace nebo picolibc.

Jde o kompromis **velikost kódu a RAM vs. funkčnost a kompatibilita**: u MCU s malou Flash se volí nano.

### 5. Syscall na bare-metal; `printf` na UART

> **⚡ Rychlá odpověď**
>
> Bez OS musí nízkoúrovňové funkce libc (`_write`, `_read`, `_sbrk`) dodat aplikace. `printf` se napojí na UART implementací **`_write()`**, která odešle `len` bajtů a vrátí `len`.

**📝 Vysvětlení**

Na bare-metal není operační systém, takže funkce libc jako `printf` končí voláním nízkoúrovňových **syscall stubů** (`_write`, `_read`, `_sbrk`, `_close`, ...). Ty musí dodat aplikace (`syscalls.c`), jinak linker hlásí chybu nebo se použijí prázdné stuby.

`printf` se napojí na UART implementací `_write`:

```c
int _write(int fd, char *buf, int len) {
    for (int i = 0; i < len; i++) uart_putc(buf[i]);  // nebo HAL_UART_Transmit
    return len;
}
```

Podobně `_sbrk` určuje, odkud roste halda pro `malloc`.

## 4.3 Memory-mapped I/O: periferie jako adresy

*Zdroj:* [Skripta, str. 91](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=96)


### 1. SRAM buňka vs. registr periferie; `volatile`

> **⚡ Rychlá odpověď**
>
> SRAM se mění jen zápisem programu. Registr periferie může měnit hardware, čtení může mít vedlejší efekt (čtení `DR` smaže RXNE) a zápis spouští akci. Bez `volatile` by překladač přístupy vynechal, sloučil nebo přeházel.

**📝 Vysvětlení**

- **SRAM:** hodnota se mění jen zápisem programu, čtení nemá vedlejší efekt a zápis je jen uložení.
- **Registr periferie:** hodnotu může **měnit hardware** sám (stavové bity, přijatá data). **Čtení může mít vedlejší efekt** (přečtení `DR` smaže příznak RXNE) a zápis spouští akci (start převodu).

Bez `volatile` by překladač předpokládal běžnou paměť: cachoval by hodnotu v registru, vynechal „zbytečné“ zápisy nebo je slučoval a měnil jejich pořadí. Hardware by pak nedostal požadované přístupy.

### 2. Device memory

> **⚡ Rychlá odpověď**
>
> **Device memory** je typ paměti pro periferie: přístupy se neslučují, nespekulují, nepřeskupují a necacheují. Z cache by jádro četlo starou kopii stavového registru a zápis by do periferie nemusel dorazit.

**📝 Vysvětlení**

**Device memory** je paměťový typ (v ARM paměťovém modelu) pro periferie. Přístupy se neslučují, nespekulují ani nepřeskupují, provedou se přesně v daném počtu a velikosti a nejsou **cacheovatelné**, takže se nečtou z prefetch. Zápis se smí na cestě zdržet ve write bufferu (to zakazuje až typ *Strongly-ordered*); když na jeho dokončení záleží, vlož `DSB`.

Periferie se cacheovat nesmí: cache by vracela starou kopii stavového registru místo aktuální hodnoty z HW a zápis by mohl zůstat v cache a do periferie by vůbec nedorazil, nebo by dorazil později a jinak. Na Cortex-M7 se to zajistí atributy MPU, oblast periferií je standardně Device.

### 3. Read-modify-write hazard na ODR

> **⚡ Rychlá odpověď**
>
> `ODR |= …` je `LDR` → `ORR` → `STR`; změnu z ISR mezi čtením a zápisem přepíše stará kopie. Zápis do **BSRR** je jeden atomický zápis bez čtení, který ostatní piny nemění.

**📝 Vysvětlení**

`GPIOA->ODR |= (1<<5);` se rozloží na `LDR` (čti ODR) → `ORR` → `STR` (zapiš). Pokud mezi čtením a zápisem přijde ISR, která změní jiný bit ODR (např. pin 6), hlavní program pak zapíše **starou kopii** a změnu z ISR zruší.

**BSRR:** zápis `GPIOA->BSRR = (1<<5)` nastaví pin 5 a `GPIOA->BSRR = (1<<(5+16))` ho vynuluje. Je to jediný atomický zápis bez čtení, nuly nic nemění a ostatní piny zůstanou nedotčené, takže hazard zmizí.

## 4.4 AMBA a bus matrix: jak je čip propojen

*Zdroj:* [Skripta, str. 93](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98)


### 1. Proč víc protokolů AMBA

> **⚡ Rychlá odpověď**
>
> - **AXI:** nejvyšší propustnost, složitá (Cortex-A/M7). **AHB:** zřetězená, burst (paměti, DMA). **APB:** jednoduchá a úsporná (UART, I2C, TIM).
> - Jediný protokol by byl zbytečně složitý pro periferie, nebo pomalý pro paměti.

**📝 Vysvětlení**

Různé bloky mají různé požadavky na výkon, plochu a spotřebu:
- **AXI:** nejvyšší propustnost (oddělené kanály, více transakcí současně, out-of-order). Je složitá a velká, používá se pro Cortex-A/M7 a paměti.
- **AHB:** zřetězená, burst přenosy. Střední složitost, pro paměti, DMA a rychlé periferie.
- **APB:** jednoduchá, bez zřetězení, nízká spotřeba a malá plocha. Pro pomalé registrové periferie (UART, I2C, TIM).

Univerzální protokol by byl buď zbytečně složitý pro jednoduché periferie, nebo pomalý pro paměti. Hierarchie (AXI/AHB → most → APB) dá každému bloku vhodné rozhraní.

### 2. Bus matrix a souběh

> **⚡ Rychlá odpověď**
>
> **Bus matrix** je crossbar mezi více mastery a slave zařízeními; přenosy různými cestami běží **současně** (jádro čte Flash, DMA zapisuje do SRAM2). Souběh zmizí, když dva mastery chtějí **stejný slave**: jeden čeká.

**📝 Vysvětlení**

Bus matrix je **multiplexovaná propojovací síť** (crossbar) mezi více mastery (I-bus, D-bus a S-bus jádra, DMA1, DMA2, Ethernet, USB) a více slave zařízeními (Flash, SRAM1, SRAM2, AHB a APB periferie). Když jádro čte Flash a DMA zapisuje do SRAM2, jdou přenosy různými cestami **současně**.

Souběh **zmizí**, když dva mastery přistupují ke **stejnému slave** (např. jádro i DMA do SRAM1, nebo dvě DMA na stejný APB most). Pak arbitr pustí jednoho a druhý čeká. Proto se buffery rozdělují do různých bank.

### 3. Zřetězená AHB

> **⚡ Rychlá odpověď**
>
> Během datové fáze přenosu N už probíhá **adresní fáze přenosu N+1**. Propustnost je až 1 přenos za takt, i když jeden přenos trvá dva takty.

**📝 Vysvětlení**

AHB přenos má **adresní fázi** a **datovou fázi**. Zřetězení znamená, že během datové fáze přenosu N už probíhá adresní fáze přenosu N+1. Ustálená propustnost je tak až **1 přenos za takt**, i když jeden přenos trvá dva takty. Burst přenosy (INCR4, ...) navíc využijí sekvenční adresy.

### 4. Drahý přístup k APB

> **⚡ Rychlá odpověď**
>
> Přístup jde přes **most AHB→APB**, APB není zřetězená (setup + access, alespoň 2 takty) a běží na nižší frekvenci. Rychlé proudy dat proto patří na AHB/APB2 a přes **DMA**, ne polling.

**📝 Vysvětlení**

Přístup jde přes **most AHB→APB**. Přidává zpoždění (synchronizace, APB nemá zřetězení, každý přenos má fáze setup a access, tedy alespoň 2 takty APB). APB navíc obvykle běží na **nižší frekvenci** (předdělička, APB1 = HCLK/4) a přístup se tak prodlouží o několik taktů jádra.

**Důsledek:** rychlé datové proudy (vysokorychlostní ADC, SPI, GPIO bit-bang) je lepší mít na AHB nebo APB2 (rychlejší) a přenášet je přes **DMA**, ne pollingem z jádra. Rychlé přepínání pinů se dělá přes GPIO na AHB1.

## 4.5 Arbitráž, wait states, paměťová zeď a cache

*Zdroj:* [Skripta, str. 95](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100)


### 1. Fixní priorita vs. round-robin

> **⚡ Rychlá odpověď**
>
> - **Fixní priorita:** jednoduchá, deterministická pro kritický master; hrozí **vyhladovění** ostatních.
> - **Round-robin:** spravedlivý, latence shora omezená; kritický master nemá přednost.

**📝 Vysvětlení**

- **Fixní priorita:** vyhraje vždy master s nejvyšší prioritou. Je to jednoduché a deterministické pro kritický master (např. DMA audio). Riziko: **vyhladovění** (starvation) nízkých priorit při trvalém zatížení.
- **Round-robin:** přístup se střídá cyklicky. Je to **spravedlivé** a bez vyhladovění a latence každého mastera je shora omezená (počet masterů × délka přenosu). Riziko: kritický master nedostane přednost, a jeho latence je proto horší a závisí na ostatních.

V praxi se kombinují (priority skupiny + round-robin uvnitř skupiny).

### 2. Wait states Flash vs. SRAM; prefetch a cache

> **⚡ Rychlá odpověď**
>
> Flash má přístup ~30–40 ns, proto při vysokém taktu potřebuje wait states; SRAM stihne přístup v jednom taktu (0 WS). Zmírňuje to **široké čtení** (128 b), **prefetch** a **instrukční cache** (ART).

**📝 Vysvětlení**

Flash má delší přístupovou dobu (~30–40 ns, plovoucí hradla a čtení přes snímací zesilovače) než perioda jádra. Při vysokém taktu proto potřebuje **wait states**. SRAM je z klopných buněk na stejném procesu jako logika a stihne přístup v jednom taktu (0 WS).

Zmírnění:
- **široké čtení** (128 bitů = 4 instrukce najednou),
- **prefetch buffer** (načte dopředu další řádek, sekvenční kód tak WS téměř nevidí),
- **instrukční cache** a ART akcelerátor (smyčky a skoky zpět se čtou z cache bez čekání).

### 3. Paměťová zeď a cache

> **⚡ Rychlá odpověď**
>
> **Paměťová zeď:** procesory zrychlovaly mnohem víc než paměti, takže výkon omezuje čekání na data. **Cache** drží kopie u jádra a využívá **časovou lokalitu** (totéž znovu) a **prostorovou lokalitu** (sousední adresy).

**📝 Vysvětlení**

**Paměťová zeď (memory wall):** rychlost procesorů rostla mnohem rychleji než rychlost pamětí (DRAM, Flash). Procesor tak většinu času čeká na data a výkon omezuje paměť, ne výpočet.

**Cache** je malá rychlá paměť blízko jádra, která drží kopie často používaných dat. Funguje díky **principu lokality**:
- **časová lokalita:** co bylo použito, bude brzy použito znovu (smyčky, proměnné),
- **prostorová lokalita:** použijí se i sousední adresy (sekvenční kód, pole). Proto se načítá celý řádek cache (32 B).

Úspěšnost (hit rate) přes 90 % skryje latenci pomalé paměti.

### 4. Datová cache u M0–M4 vs. M7

> **⚡ Rychlá odpověď**
>
> M0–M4 mají SRAM s 0 WS, datová cache by jen přidala plochu, spotřebu a nedeterminismus. M7 je rychlejší a používá externí paměti, takže se vyplatí. Platí za to **koherencí s DMA** (clean/invalidate) a horší predikovatelností WCET.

**📝 Vysvětlení**

M0–M4 běží na nižších frekvencích (do ~200 MHz) s rychlou interní SRAM (0 WS), takže datová cache by nic nezrychlila. Přidala by plochu, spotřebu a **nedeterminismus** (doba přístupu závisí na hit/miss). Flash řeší jednodušší akcelerátor (ART).

M7 (do 600 MHz+, externí SDRAM) má I-cache i D-cache, které výkon výrazně zvýší. **Platí za to:**
- **koherencí s DMA:** DMA cache nevidí, takže je nutné clean/invalidate nebo necacheované oblasti přes MPU,
- **horší predikovatelností WCET:** cache miss mění dobu běhu,
- větší složitostí (MPU atributy, zarovnání bufferů) a plochou a spotřebou.

Proto má M7 navíc **TCM** (tightly-coupled memory) pro deterministický kód a data.

## 4.6 Dynamická alokace

*Zdroj:* [Skripta, str. 96](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101)


### 1. Jak pracuje `malloc`/`free`

> **⚡ Rychlá odpověď**
>
> `malloc` prohledá **seznam volných bloků** (first-fit, best-fit) a blok případně rozdělí, `free` ho vrátí a sloučí se sousedy. Doba závisí na délce seznamu a fragmentaci (O(n)), proto je proměnlivá.

**📝 Vysvětlení**

Halda je souvislá oblast paměti (roste přes `_sbrk`). Alokátor udržuje **seznam volných bloků**, každý blok má hlavičku (velikost, příznak obsazení).

- `malloc(n)` **prohledá seznam** a najde vhodný volný blok (first-fit, best-fit), případně ho rozdělí.
- `free` blok vrátí do seznamu a **sloučí ho** se sousedními volnými bloky (koalescence).

Doba běhu je **proměnlivá**, protože závisí na délce seznamu volných bloků a stupni fragmentace (prohledávání O(n)), na nutnosti dělit nebo slučovat bloky a případně na zvětšení haldy.

### 2. Fragmentace

> **⚡ Rychlá odpověď**
>
> **Fragmentace** = volná paměť je rozdrobená na malé nesouvislé bloky (externí) nebo je blok větší než požadavek (interní). Při běhu bez restartu narůstá, až alokace náhle **selže**, i když součet volné paměti stačí.

**📝 Vysvětlení**

**Fragmentace** znamená, že volná paměť je rozdrobená na mnoho malých nesouvislých bloků mezi obsazenými.
- **Externí:** celkově je volné paměti dost, ale žádný souvislý blok není dost velký.
- **Interní:** přidělený blok je větší než požadavek (zarovnání, hlavičky).

V dlouho běžícím zařízení (měsíce až roky bez restartu) fragmentace postupně **narůstá**. Po dlouhé době alokace náhle **selže**, i když součet volné paměti stačí. Taková chyba se nepozná při testu a projeví se nepředvídatelně v provozu.

### 3. `malloc` v kritickém kódu jako riziko

> **⚡ Rychlá odpověď**
>
> - **Determinismus:** neomezitelná doba běhu.
> - **Paměť:** fragmentace, úniky, nelze staticky ověřit, že vystačí.
> - **Selhání:** `NULL` kdykoli za běhu bez rozumné reakce, use-after-free, double free.

**📝 Vysvětlení**

- **Determinismus:** proměnlivá a těžko omezitelná doba běhu (WCET), zámky v RTOS, nevhodné pro ISR.
- **Paměť:** fragmentace, únik paměti (zapomenutý `free`), režie hlaviček. Nelze staticky ověřit, že paměť vždy vystačí.
- **Selhání:** `malloc` může vrátit `NULL` kdykoli za běhu a v embedded často není rozumná reakce (není uživatel ani swap). Hrozí use-after-free a double free, tedy poškození haldy s nepředvídatelnými následky. MISRA dynamickou alokaci zakazuje.

### 4. Pool vs. arena

> **⚡ Rychlá odpověď**
>
> - **Pool:** bloky pevné velikosti, O(1), bez externí fragmentace, uvolňují se jednotlivě (zprávy, pakety).
> - **Arena:** posun ukazatele, O(1), libovolné velikosti, uvolní se vše najednou (dočasná data).
> - Proti `malloc`: deterministický čas a předem známá spotřeba.

**📝 Vysvětlení**

- **Pool (memory pool):** bloky **pevné velikosti** předem v poli, volné bloky ve spojovém seznamu. Alokace i uvolnění je **O(1)**, **bez externí fragmentace** a jednotlivé bloky lze uvolňovat. Použití: objekty stejného typu s nezávislou životností (zprávy, pakety, deskriptory).
- **Arena (bump/region allocator):** alokace jen posouvá ukazatel. Je **O(1)**, velikosti jsou libovolné, ale uvolňuje se **všechno najednou** (reset areny). Použití: data se společnou životností (zpracování jednoho rámce nebo požadavku, inicializace, dočasné výpočty).

Oproti `malloc` obojí zaručuje **deterministický čas** a **předem známou spotřebu paměti** bez fragmentace.
