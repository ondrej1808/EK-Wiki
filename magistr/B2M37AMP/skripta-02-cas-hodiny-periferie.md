# Skripta 2: Čas, hodiny a periferie

Otázky jsou kontrolní otázky ze skript [[1, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=61), [[1, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=62), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Zdroje hodin:** HSI 16 MHz RC (±1–2 %, náběh µs), HSE krystal (±30 ppm, ms), LSI ~32 kHz (±5 %), LSE 32 768 Hz (±20 ppm, až 2 s) [[1, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=40), [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43).
> - **PLL:** $f = \frac{f_{in}}{M} \cdot N / P$ [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41). Příklad 16/8 · 168/4 = 84 MHz *[vlastní výpočet]*. Před zvýšením taktu nastav Flash wait states [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43), vzor „zapni ON → čekej na RDY → přepni“ [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42).
> - **Každá periferie potřebuje hodiny v RCC**, jinak zápisy do registrů nemají účinek [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44).
> - **GPIO:** `MODER` (00 vstup, 01 výstup, 10 AF, 11 analog), `OTYPER`, `OSPEEDR`, `PUPDR` [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), `IDR`, `ODR`, `BSRR`, `AFR`. `BSRR` je atomický, dolních 16 bitů nastavuje, horních 16 nuluje, při shodě vyhrává nastavení [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48).
> - **Přerušení:** hardware uloží 8 registrů (~12 taktů), skok přes vektorovou tabulku, návrat přes `EXC_RETURN` [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50). Nižší číslo = vyšší priorita [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51). Tail-chaining ~6 taktů [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52).
> - **EXTI:** linka = číslo pinu, port vybírá `SYSCFG_EXTICR`. Příznak se maže zápisem **1** do `PR` [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54).
> - **Časovač:** $f = \frac{f_{TIM}}{(PSC+1)(ARR+1)}$, $D = \frac{CCR}{ARR+1}$. `UIF` se maže zápisem **0** [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57). Takt časovače je 2× PCLK, když je předdělička APB > 1 [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55).
> - **Stínové registry** (ARPE, OCxPE) mění periodu a střídu až při update, bez zákmitu [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57). **Dead-time** brání sepnutí obou tranzistorů můstku [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58). **Input Capture** uloží CNT na hraně [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59).

> [!note] Registry podle rodiny
>
> Ukázky ve skriptech míchají pojmenování rodin L4 a F4 *[vlastní zjištění]*. Na STM32F401 ze cvičení platí `RCC->AHB1ENR` (ne `AHB2ENR`) [[22, s. 118]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=118), `EXTI->IMR` a `EXTI->PR` (ne `IMR1`, `PR1`) [[22, s. 209]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=209), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211).

---

## 2.1 Zdroje času a hodinový systém

### 1. Proč nejdřív povolit hodiny periferie?

> **⚡ Rychlá odpověď**
>
> Periferie je synchronní logika a po resetu má hodiny v RCC **vypnuté** kvůli spotřebě [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60). Bez povolení (`AHB1ENR`, `APB1ENR`, `APB2ENR`) zápisy do jejích registrů nemají účinek a periferie tiše nefunguje.

**📝 Vysvětlení**

Periferie je synchronní logika: bez hodinového signálu se její klopné obvody (registry) nemění [[1, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=39). Po resetu jsou hodiny většiny periferií v RCC **vypnuté** [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), protože periferie bez hodin nemá dynamickou spotřebu (clock gating) [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44).

Když povolení vynecháte, zápisy do registrů periferie nemají účinek a čtení často skončí chybou sběrnice (HardFault) [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44), [[3, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=18). Pokud program nespadne, „jen nefunguje“, takže se chyba těžko hledá *[vlastní úvaha]*. Povolení se dělá bitem v `RCC->AHB1ENR`, `APB1ENR` nebo `APB2ENR` [[22, s. 118]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=118), [[22, s. 119]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=119), [[22, s. 122]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=122).

### 2. RC oscilátor vs. krystal; volba pro USB

> **⚡ Rychlá odpověď**
>
> - **RC (HSI):** přesnost ~1 %, náběh µs, zdarma na čipu [[1, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=40).
> - **Krystal (HSE):** ~10–50 ppm, náběh ms, externí součástky [[1, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=40).
> - **USB:** krystal, protože Full-Speed vyžaduje toleranci ±0,25 % [[1, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=40).

**📝 Vysvětlení**

| | Interní RC (HSI) | Krystal (HSE) |
|---|---|---|
| Přesnost | ~1 % (závisí na teplotě a napětí) | ~10–50 ppm |
| Náběh | rychlý (µs) | pomalý (ms) |
| Cena | zdarma, na čipu | externí součástka + kondenzátory |

Pro **USB** zvolíme **krystal**. USB Full-Speed vyžaduje toleranci taktu ±0,25 %, kterou RC oscilátor nesplní [[1, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=40), a pro 48 MHz z PLL potřebujeme přesný vstup [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41). Některé MCU mají místo toho HSI48 s dolaďováním podle SOF paketů (CRS) *[mimo podklady předmětu]*.

### 3. Vzor „ON → RDY“

> **⚡ Rychlá odpověď**
>
> Bit `HSEON` oscilátor jen spustí, krystal se ustaluje řádově ms. Hardware počítá stabilní periody a pak nastaví `HSERDY`; teprve potom smí software (s timeoutem) přepnout hodiny. Stejně `PLLON` → `PLLRDY` [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43).

**📝 Vysvětlení**

Nastavení bitu `HSEON` oscilátor jen **spustí**. Krystal ale potřebuje čas, než se rozkmitá a ustálí (0,5–5 ms) [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43). Kdybychom hned spustili PLL, generovala by nestabilní SYSCLK a procesor by se choval nepředvídatelně [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42).

Hardware stabilitu hlídá vlastním čítačem: po určitém počtu stabilních period nastaví příznak `HSERDY` [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[3, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=12). Software čeká na `RDY` a teprve pak pokračuje, stejný vzor platí pro PLL (`PLLON` → `PLLRDY`, detektor zámku) [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43). Timeout v čekací smyčce je *[vlastní doporučení]*.

### 4. Řetězec PLL M / N / P

> **⚡ Rychlá odpověď**
>
> - **M** sníží vstup na 1–2 MHz, **N** násobí: oscilátor VCO kmitá na $f_{in}\cdot N$ [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41).
> - **Proč se na konci zase dělí:** VCO umí kmitat jen ve svém rozsahu 192–432 MHz [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106), jádro ale potřebuje nižší takt. Proto **P** dělí na SYSCLK a **Q** na USB [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41).
> - Za M: $8/8 = 1$ MHz
> - VCO: $1\cdot 336 = 336$ MHz
> - SYSCLK: $336/2 = 168$ MHz
> - USB: $336/7 = 48$ MHz [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), [[3, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=10)

**📝 Vysvětlení**

![Děličky a násobička PLL s frekvencemi](magistr/B2M37AMP/img/s02-pll.svg)

*Vlastní obrázek podle* [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106)*.*

1. **Dělí M:** vstup PLL (fázový závěs) potřebuje kvůli stabilitě frekvenci 1–2 MHz [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), doporučeny jsou 2 MHz kvůli jitteru [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106).
2. **Násobí N:** VCO kmitá na $f_{VCO} = f_{in}\cdot N$ [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41) a u STM32F401 musí být v rozsahu 192–432 MHz [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106).
3. **Dělí P:** z VCO se získá systémový takt (a přes Q takt pro USB) [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41).

**Výpočet pro 168 MHz** [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), [[3, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=10)

$$f_{SYSCLK} = \frac{f_{HSE}}{M} \cdot \frac{N}{P}$$

- $f_{HSE}$ = 8 MHz: krystal
- M = 8, N = 336, P = 2, Q = 7: děličky a násobička (bez jednotky)

Vstup PLL a VCO:

$$\frac{8\ \text{MHz}}{8} = 1\ \text{MHz}$$

$$1\ \text{MHz} \cdot 336 = 336\ \text{MHz}$$

VCO je v povoleném rozsahu. Výstupy:

$$f_{SYSCLK} = \frac{336\ \text{MHz}}{2} = 168\ \text{MHz}$$

$$f_{USB} = \frac{336\ \text{MHz}}{7} = 48\ \text{MHz}$$

### 5. Wait states Flash

> **⚡ Rychlá odpověď**
>
> Čtení z Flash trvá při 168 MHz několik taktů. **Wait states** přidají čekací takty (5 WS při 168 MHz), jinak jádro čte dřív, než Flash data dodá, a program havaruje. Nastavují se **před** přepnutím na vyšší frekvenci [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43), [[3, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=14); ztrátu tlumí prefetch a cache [[22, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=47), [[22, s. 49]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=49).

**📝 Vysvětlení**

Perioda jádra na 168 MHz je jen asi 6 ns *[vlastní výpočet]*, čtení z Flash trvá několik takových taktů, takže data nejsou do jednoho taktu k dispozici [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43).

**Wait states** (`FLASH->ACR LATENCY`) přidají čekací takty, např. 5 WS při 168 MHz. Bez nich by jádro četlo instrukci dřív, než ji Flash stačí dodat, a program by havaroval [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43).

Zpomalení kompenzuje **ART akcelerátor** (prefetch + instrukční cache) a širší čtení, 128 bitů najednou [[22, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=47). WS je nutné nastavit **před** zvýšením frekvence [[22, s. 46]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=46), [[3, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=14).

### 6. Clock Security System (CSS)

> **⚡ Rychlá odpověď**
>
> CSS hlídá HSE: při výpadku krystalu hardware přepne na HSI a vyvolá **NMI** [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44), HSE i PLL vypne [[22, s. 99]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=99). Je to princip **fail-safe**: detekce poruchy, záložní zdroj a hlášení chyby.

**📝 Vysvětlení**

CSS hlídá HSE. Pokud krystal přestane kmitat, hardware automaticky přepne systémové hodiny na interní HSI a vyvolá **NMI** [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44), [[3, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=15), HSE i PLL z něj napájenou vypne [[22, s. 99]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=99). V obsluze NMI může software chybu zaznamenat, přejít do bezpečného režimu nebo řízeně resetovat [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44).

Ztělesňuje princip **fail-safe / graceful degradation** *[pojmenování mimo podklady předmětu]*: detekce poruchy, automatický přechod na záložní zdroj a hlášení chyby. Systém tiše nezamrzne a běží dál, jen s nižší přesností [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=39), [[1, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=40), [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43), [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=10), [[3, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=12), [[3, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=14), [[3, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=15), [[3, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=18)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 46]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=46), [[22, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=47), [[22, s. 49]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=49), [[22, s. 99]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=99), [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106), [[22, s. 118]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=118), [[22, s. 119]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=119), [[22, s. 122]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=122)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 2.2 Periferie a GPIO

### 1. Registry konfigurace GPIO pinu

> **⚡ Rychlá odpověď**
>
> - **MODER:** režim (00 vstup, 01 výstup, 10 AF, 11 analog) [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21).
> - **OTYPER:** push-pull / open-drain. **OSPEEDR:** strmost hran. **PUPDR:** pull-up / pull-down [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47).
> - Registrů je víc, protože pin má víc nezávislých bloků (budič, pull rezistory, vstup, multiplexor) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45).

**📝 Vysvětlení**

![Vnitřní zapojení pinu GPIO a jeho registry](magistr/B2M37AMP/img/s02-gpio.svg)

*Vlastní obrázek podle* [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21)*.*

Pin má několik nezávislých hardwarových bloků (budič, pull rezistory, vstupní cesta, multiplexor) a každý se nastavuje zvlášť [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20):
- **MODER** (2 b/pin): režim. 00 = vstup, 01 = výstup, 10 = alternativní funkce, 11 = analog [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21).
- **OTYPER** (1 b): typ výstupu, push-pull nebo open-drain [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22).
- **OSPEEDR** (2 b): rychlost přeběhu hran (strmost, EMI, spotřeba) [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23).
- **PUPDR** (2 b): interní pull-up, pull-down nebo nic [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23).

Dále jsou to IDR a ODR (data) [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), BSRR (atomické nastavení), AFR (výběr alternativní funkce) [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48) a LCKR (zamčení konfigurace) [[22, s. 162]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=162).

### 2. Push-pull vs. open-drain; I2C

> **⚡ Rychlá odpověď**
>
> - **Push-pull** aktivně budí 1 i 0; **open-drain** jen 0 a jedničku dělá pull-up [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46).
> - **I2C** potřebuje open-drain kvůli wired-AND: více zařízení na lince bez zkratu, ACK, arbitráž a clock stretching [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126).

**📝 Vysvětlení**

![Výstup push-pull a open-drain](magistr/B2M37AMP/img/s02-push-pull.svg)

*Vlastní obrázek podle* [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46)*.*

- **Push-pull:** aktivně táhne do 1 (PMOS) i do 0 (NMOS), je rychlý [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22). Dva takové výstupy na jednom vodiči mohou udělat zkrat *[vlastní úvaha]*.
- **Open-drain:** aktivně táhne jen do 0 (NMOS). Úroveň 1 zajišťuje externí pull-up rezistor [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22).

**I2C** vyžaduje open-drain, protože na SDA a SCL je víc zařízení najednou [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47). Open-drain vytváří **wired-AND**: kdokoli může linku stáhnout do 0 a nikdy nevznikne zkrat. Na tom stojí arbitráž více masterů, ACK od slave i clock stretching (slave drží SCL v 0) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).

### 3. Read-modify-write do ODR vs. BSRR

> **⚡ Rychlá odpověď**
>
> `ODR |= …` je čtení, úprava a zápis; přerušení uprostřed způsobí, že se jeho změna přepíše starou kopií. **BSRR** nastaví (dolních 16 b) nebo vynuluje (horních 16 b) piny jedním **atomickým** zápisem, nuly nic nemění [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48).

**📝 Vysvětlení**

![Ztracená změna při čti–uprav–zapiš](magistr/B2M37AMP/img/s02-odr-soubeh.svg)

*Vlastní obrázek podle* [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)*.*

`GPIOA->ODR |= (1<<5)` se skládá ze tří instrukcí: přečti ODR, uprav bit, zapiš. Když mezi čtení a zápis přijde přerušení, které změní jiný bit téhož ODR, hlavní program pak zapíše starou kopii a změnu z přerušení **přepíše** (lost update) [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=24).

**BSRR** je jen pro zápis. Horních 16 bitů pin nuluje (reset), dolních 16 bitů ho nastavuje (set) a zapsaná 0 nic nemění. Jeden zápis `GPIOA->BSRR = (1<<5)` je **atomický** a ovlivní jen vybrané piny, takže souběh nehrozí [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26).

### 4. Režim po resetu; nejnižší spotřeba

> **⚡ Rychlá odpověď**
>
> Po resetu je pin **vstup**, takže nic aktivně nebudí a nehrozí zkrat ani nechtěné sepnutí. Nejnižší spotřebu má **analogový režim**: vypne Schmittův obvod, takže plovoucí vstup nezpůsobí příčný proud [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46).

**📝 Vysvětlení**

Po resetu jsou piny ve stavu **vstup** s vysokou impedancí, kromě pinů ladicího rozhraní SWD/JTAG. Je to bezpečné, protože výstupní budič je vypnutý a žádný pin nechtěně nebudí připojený obvod [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21). Nehrozí tak nechtěné sepnutí motoru nebo relé dřív, než software pin nastaví *[vlastní příklad]*.

Nejnižší spotřebu má **analogový režim**. Odpojí se Schmittův klopný obvod, takže plovoucí vstup s napětím blízko prahu nezpůsobí příčný proud. Nepoužité piny se proto dávají do analogového režimu [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21).

### 5. Alternativní funkce

> **⚡ Rychlá odpověď**
>
> Alternativní funkce připojí pin přes multiplexor k interní periferii (TIM, UART, SPI): MODER = 10 a číslo AF v `AFRL`/`AFRH`. Bez ní by signál periferie zůstal uvnitř čipu a pin by řídil jen ODR [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48).

**📝 Vysvětlení**

![Vnitřní zapojení pinu GPIO a jeho registry](magistr/B2M37AMP/img/s02-gpio.svg)

*Vlastní obrázek podle* [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)*.*

Výstup pinu může řídit buď registr ODR (software), nebo signál interní periferie (TIM, UART, SPI). Multiplexor pinu se přepne na periferii nastavením MODER = 10 a výběrem čísla AF v registru AFRL nebo AFRH [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=27).

Bez toho by se signál periferie (např. PWM výstup časovače, TX linka UART) na fyzický pin nedostal [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46). Pin by poslouchal jen ODR a PWM bychom museli generovat softwarově, s jitterem a zátěží CPU *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23), [[3, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=24), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26), [[3, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=27)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 162]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=162)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 2.3 Přerušovací systém

### 1. ISR vs. běžné volání funkce

> **⚡ Rychlá odpověď**
>
> - **Funkce:** volá ji program instrukcí `BL` (Branch with Link: uloží návratovou adresu do registru LR a skočí) [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), kontext řeší volající podle ABI, návrat `BX LR` [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51).
> - **ISR:** spustí ji hardware kdykoli přes tabulku vektorů, rámec uloží automaticky, běží v Handler mode na MSP a vrací se přes `EXC_RETURN` [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51).

**📝 Vysvětlení**

| | Volání funkce | Obsluha přerušení (ISR) |
|---|---|---|
| Spuštění | instrukce `BL` v programu (synchronně) | hardwarová událost (asynchronně, kdykoli) |
| Kontext | volající ukládá podle ABI | hardware automaticky uloží rámec |
| Režim | Thread mode | Handler mode, privilegovaný, MSP |
| Návrat | `BX LR` (návratová adresa) | `BX LR` s hodnotou `EXC_RETURN` (obnoví rámec) |

Adresu ISR hardware vezme z **tabulky vektorů** [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[3, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35).

Srovnání v tabulce podle [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[3, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=33).

### 2. Automaticky ukládané registry

> **⚡ Rychlá odpověď**
>
> Hardware uloží **R0–R3, R12, LR, PC, xPSR**, tedy caller-saved registry podle AAPCS, stav a návratovou adresu. R4–R11 si ukládá překladač, proto může být ISR obyčejná C-funkce [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51).

**📝 Vysvětlení**

![Co uloží při výjimce hardware a co software](magistr/B2M37AMP/img/s02-ramec-vyjimky.svg)

*Vlastní obrázek podle* [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50)*.*

Hardware uloží **R0–R3, R12, LR, PC, xPSR** (8 slov) [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[3, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=32), u jádra s FPU případně i její registry [[27, s. 40]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=40). Jsou to přesně ty registry, které podle AAPCS smí volaná funkce změnit (caller-saved), plus stav procesoru a návratová adresa [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51).

Registry R4–R11 jsou callee-saved: pokud je ISR použije, uloží si je překladač sám v prologu funkce, stejně jako u každé C-funkce. ISR proto může být **obyčejná C-funkce** bez speciálních atributů a assemblerové obálky. Návrat přes `EXC_RETURN` v LR vyvolá hardwarové obnovení [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51).

### 3. Preempce, tail-chaining, late-arrival

> **⚡ Rychlá odpověď**
>
> - **Preempce:** přerušení s vyšší prioritou (nižším číslem) přeruší běžící ISR s nižší prioritou. Urgentní událost tak nečeká, latence vysokých priorit je omezená [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37), [[3, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=38).
> - **Tail-chaining:** pokud po skončení ISR čeká další přerušení, přejde se do něj rovnou, bez obnovení a nového uložení kontextu (asi 6 taktů místo 12 + 12) [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=39).
> - **Late-arrival:** přijde-li během ukládání kontextu přerušení s vyšší prioritou, uložený rámec se použije pro něj a obslouží se jako první [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=40).
>
> Všechny tři mechanismy jsou v hardwaru NVIC, takže latence je krátká (12 taktů) a **deterministická** [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53).

**📝 Vysvětlení**

![Preempce, tail-chaining a late-arrival na časové ose](magistr/B2M37AMP/img/s02-nvic.svg)

*Vlastní obrázek podle* [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37)*.*

### 4. `volatile` a kritická sekce

> **⚡ Rychlá odpověď**
>
> - Bez `volatile` může překladač hodnotu držet v registru a smyčka změnu z ISR neuvidí [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54).
> - `volatile` nezaručí atomicitu: `count++`, 64bitové proměnné a struktury, konzistence více proměnných [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83).
> - Pak je nutná **kritická sekce** (`__disable_irq()`, BASEPRI) nebo LDREX/STREX [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83).

**📝 Vysvětlení**

Bez `volatile` může překladač hodnotu načíst jednou do registru a ve smyčce `while(!flag);` ji už znovu nečíst, takže by hlavní smyčka změnu z ISR nikdy neviděla [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=43). `volatile` vynutí skutečné čtení a zápis při každém přístupu [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74).

`volatile` **nestačí**, když operace není atomická [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83):
- read-modify-write (`count++`),
- vícebajtové proměnné, které nelze přečíst jednou instrukcí (64bitové, struktury), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83)
- konzistence více proměnných najednou.

Pak je nutná **kritická sekce** (`__disable_irq()` / `__enable_irq()` nebo maskování přes BASEPRI) [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), případně atomické instrukce LDREX/STREX [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83).

### 5. EXTI mezi pinem a NVIC; příznak

> **⚡ Rychlá odpověď**
>
> GPIO pin je jen datový vstup: neumí detekovat hranu ani žádat o přerušení [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41). **EXTI** detekuje hranu (`RTSR`/`FTSR`), má masku `IMR` a příznak `PR` a žádá NVIC o přerušení; port vybírá `SYSCFG->EXTICR`. Na konci ISR smaž příznak zápisem 1 (`EXTI->PR = 1<<x`), jinak se ISR spouští stále dokola [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54).

**📝 Vysvětlení**

![Cesta události z pinu do obsluhy přerušení](magistr/B2M37AMP/img/s02-exti.svg)

*Vlastní obrázek podle* [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41)*.*

GPIO pin je jen datový vstup a sám neumí detekovat hranu ani žádat o přerušení. **EXTI** (External Interrupt Controller) obsahuje detektory hran (`RTSR` náběžná, `FTSR` sestupná), masku (`IMR`) a příznak (`PR`). Přes `SYSCFG->EXTICR` se vybere, který port je připojený k lince EXTIx. Při detekci hrany EXTI nastaví pending bit a pošle požadavek do NVIC [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41).

Na konci obsluhy se **musí smazat příznak** (`EXTI->PR = (1<<x)`, zápisem 1). Jinak požadavek trvá a po návratu se ISR okamžitě spustí znovu, takže program uvízne v nekonečné smyčce přerušení [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42).

### 6. SysTick vs. TIMx

> **⚡ Rychlá odpověď**
>
> **SysTick** je 24bitový čítač dolů, součást jádra Cortex-M, stejný na všech čipech [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54). Je proto přenositelnou časovou základnou pro RTOS a HAL. TIMx jsou specifické pro výrobce, ale umějí PWM, capture a DMA.

**📝 Vysvětlení**

SysTick je **součást jádra Cortex-M**, ne periferie výrobce. Je to 24bitový čítač dolů s autoreload, s jednoduchým rozhraním (`LOAD`, `VAL`, `CTRL`) a vlastním výjimkovým vektorem. Je na každém Cortex-M stejný [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44).

Díky tomu je **přenositelný**: funguje stejně bez ohledu na výrobce a tvoří tik plánovače RTOS [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54). HAL na něm staví `HAL_Delay` a `HAL_GetTick` *[mimo podklady předmětu]*.

Časovače TIMx jsou periferie na sběrnici s bohatšími funkcemi (PWM, capture, více kanálů, spouštění DMA) [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[3, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=51), TIM2 a TIM5 mají 32bitový čítač [[22, s. 316]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=316). SysTick je naproti tomu záměrně minimalistický [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=32), [[3, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=33), [[3, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37), [[3, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=38), [[3, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=39), [[3, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=40), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=43), [[3, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44), [[3, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=51)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 316]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=316)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 40]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 2.4 Časovače a PWM

### 1. Perioda přetečení; PSC/ARR pro 1 ms

> **⚡ Rychlá odpověď**
>
> Čítač projde hodnoty 0 až ARR, to je $ARR+1$ kroků. Jeden krok trvá $(PSC+1)/f_{TIM}$. Vynásobením:
>
> $T_{upd} = \dfrac{(PSC+1)(ARR+1)}{f_{TIM}}$ [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47)
>
> Pro 1 ms při 84 MHz:
>
> - $(PSC+1)(ARR+1) = 84\,000\,000 \cdot 0{,}001 = 84\,000$
> - **PSC = 83:** krok trvá 1 µs
> - **ARR = 999:** 1000 kroků = 1 ms [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47)
> - jiná možnost: PSC = 8399 (10 kHz) a ARR = 9 [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55)

**📝 Vysvětlení**

![Čítač čítá od 0 do ARR a přeteče](magistr/B2M37AMP/img/s02-citac.svg)

*Vlastní obrázek podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47)*.*

### 2. Střída PWM a plynulá změna

> **⚡ Rychlá odpověď**
>
> $D = \dfrac{CCR}{ARR+1}$ (PWM mód 1). Plynulou změnu zajistí **preload** (`OCxPE`, `ARPE`): nová hodnota se převezme až při update události na začátku další periody [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57).

**📝 Vysvětlení**

![Čítač, hodnota CCR a výstup PWM](magistr/B2M37AMP/img/s02-pwm.svg)

*Vlastní obrázek podle* [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)*.*

$D = \dfrac{CCR}{ARR+1}$ (PWM mód 1, hranové zarovnání) [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52). Např. ARR = 999 a CCR = 250 dává 25 % [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58).

Změnu bez zákmitu zajistí **preload** (stínové registry, bit `OCxPE` pro CCR a `ARPE` pro ARR). Software zapisuje do preload registru a hardware hodnotu převezme až při update události, tedy na začátku další periody. Nevznikne tak zkrácený nebo dvojitý puls uprostřed periody [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=49).

### 3. Hranově vs. středově zarovnaná PWM

> **⚡ Rychlá odpověď**
>
> - **Hranově:** čítač jen nahoru, puls začíná na začátku periody [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58).
> - **Středově:** nahoru a dolů, pulsy symetrické kolem středu [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), poloviční frekvence při stejném ARR.
> - **Motory → středově:** sousední kanály spínají souměrně a rušení je menší [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58); proud ve středu periody je ustálený, vhodný pro ADC.

**📝 Vysvětlení**

![Hranově a středově zarovnaná PWM](magistr/B2M37AMP/img/s02-pwm-stred.svg)

*Vlastní obrázek podle* [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)*.*

- **Hranově zarovnaná (edge-aligned):** čítač počítá jen nahoru a puls je na začátku periody [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=55), všechny kanály se tedy zapínají současně.
- **Středově zarovnaná (center-aligned):** čítač počítá nahoru a pak dolů a pulsy jsou symetrické kolem středu periody [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=55). Frekvence je při stejném ARR přibližně poloviční *[vlastní odvození]*.

Pro motory se hodí center-aligned:
- sousední kanály spínají souměrně, takže rušení je menší [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=55),
- spektrum harmonických je symetrické, *[mimo podklady předmětu]*
- ve středu (nebo vrcholu) periody jsou proudy ustálené, což je ideální chvíle pro synchronní vzorkování proudu pomocí ADC *[mimo podklady předmětu]*.

### 4. Mrtvý čas (dead-time)

> **⚡ Rychlá odpověď**
>
> **Mrtvý čas** (`BDTR DTG`) je pauza mezi vypnutím jednoho a zapnutím druhého tranzistoru polomůstku. Tranzistor nevypíná okamžitě a bez pauzy by oba krátce vedly a zkratovaly napájení (shoot-through) [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=56).

**📝 Vysvětlení**

![Mrtvý čas mezi sepnutím dvou tranzistorů](magistr/B2M37AMP/img/s02-dead-time.svg)

*Vlastní obrázek podle* [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=56)*.*

V polomůstku (dva tranzistory nad sebou) řídí komplementární výstupy CH a CHN horní a dolní spínač [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59). Tranzistor ale nevypne okamžitě. Kdyby se druhý zapnul současně, byly by chvíli oba sepnuté a vznikl by **zkrat napájení přes můstek** (shoot-through) [[3, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=56), který vede k přehřátí a zničení *[vlastní úvaha]*.

**Mrtvý čas** (registr `BDTR DTG`) vloží mezi vypnutí jednoho a zapnutí druhého krátkou pauzu, kdy jsou oba vypnuté [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=56).

### 5. Input capture a měření periody

> **⚡ Rychlá odpověď**
>
> Na hraně hardware uloží čítač do CCR; perioda je $(CCR_n - CCR_{n-1})/f_{cnt}$, pozor na přetečení čítače [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59). Dále je důležitá volba PSC a zákmity (filtr `ICxF`) [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58).

**📝 Vysvětlení**

![Měření periody pomocí input capture](magistr/B2M37AMP/img/s02-capture.svg)

*Vlastní obrázek podle* [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58)*.*

Na hraně vstupního signálu hardware uloží aktuální hodnotu čítače do CCR (a může vyvolat přerušení nebo DMA). Perioda je $(CCR_n - CCR_{n-1})/f_{cnt}$ [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58).

Pozor na:
- **přetečení čítače** mezi dvěma hranami [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59): použít rozdíl v bezznaménkové aritmetice (funguje při nejvýše jednom přetečení) nebo počítat přetečení *[vlastní úvaha]*. Lze také čítač při capture resetovat, tedy slave režim reset [[22, s. 266]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=266).
- rozlišení a rozsah, tedy volbu PSC; pro dlouhé periody je vhodný 32bitový TIM2 nebo TIM5 [[22, s. 316]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=316),
- zákmity a šum: použít vstupní filtr `ICxF` [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58).

### 6. TRGO a master–slave

> **⚡ Rychlá odpověď**
>
> Master časovač při události (update, compare) vyšle **TRGO**, který spustí, resetuje nebo taktuje slave časovač, ADC či DAC. Časově kritická koordinace tak běží v hardwaru, bez CPU a bez jitteru [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60).

**📝 Vysvětlení**

![TRGO spouští další periferie](magistr/B2M37AMP/img/s02-trgo.svg)

*Vlastní obrázek podle* [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59)*.*

Časovač (master) může při určité události (update, compare) vyslat interní signál **TRGO**. Jiný časovač (slave, přes `SMCR TS`) ho může použít jako start, reset, hodiny nebo gate. Stejný signál může spustit převod ADC nebo DAC (externí trigger) [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), [[3, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=60).

Vzniká tak hardwarově propojený řetězec, který běží **bez zásahu procesoru**, s přesným časováním a bez jitteru ISR [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60).

**Princip:** přesunout časově kritickou koordinaci z softwaru do hardwaru. Řetěz časovač → TRGO → DMA → ADC/DAC běží úplně bez jádra [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60).

### 7. Režim enkodéru

> **⚡ Rychlá odpověď**
>
> Pořadí hran signálů A a B posunutých o 90° určuje směr; časovač (`SMS = 011`) podle něj sám čítá nahoru nebo dolů (×4). Poloha je přímo v CNT, takže přerušení nepotřebuje a neztratí puls [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60).

**📝 Vysvětlení**

![Signály A a B enkodéru a směr čítání](magistr/B2M37AMP/img/s02-enkoder.svg)

*Vlastní obrázek podle* [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60)*.*

Kvadraturní signály A a B jsou posunuté o 90°. Pořadí hran (která fáze vede) určuje směr otáčení. Časovač v režimu enkodéru (`SMS = 011`) přímo z hran A a B čítá nahoru nebo dolů (×4 rozlišení) a registr CNT tak přímo obsahuje polohu [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), [[3, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=61).

Přerušení nepotřebuje, protože vyhodnocení dělá hardware a software si jen občas přečte CNT [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), [[3, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=61). Neztratí se tak žádný puls ani při vysokých otáčkách, kdy by přerušení na každou hranu procesor zahltila *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47), [[3, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=49), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52), [[3, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=55), [[3, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=56), [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58), [[3, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=60), [[3, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=61)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 266]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=266), [[22, s. 316]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=316)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
