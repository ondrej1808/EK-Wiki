# Cvičení 2: GPIO, tlačítka, LED, 74HC595 a přerušení (EXTI / NVIC)

## [Test 2026 – Var. B] Z jakých hardware bloků se skládá jeden GPIO pin? (1 b)

- **Ochranné ESD diody** (proti $V_{\text{DD}}$ a $V_{\text{SS}}$) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20).
- **Interní pull-up / pull-down rezistory** (řízené registrem `PUPDR`) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47).
- **Výstupní budič (PMOS + NMOS)** s volbou *push-pull* / *open-drain* (`OTYPER`) a rychlosti přeběhu (`OSPEEDR`) [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23).
- **Výstupní registry `ODR`, `BSRR` a výstupní multiplexor** (přepíná `ODR` vs. alternativní funkce `AF`) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26).
- **Vstupní cesta:** Schmittův klopný obvod $\rightarrow$ dvoustupňový synchronizér (proti metastabilitě) $\rightarrow$ registr `IDR` (+ odbočka pro vstup `AF`) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=25).
- **Analogová cesta:** Přímé propojení pinu na `ADC`/`DAC` mimo digitální budiče (`MODER = 11`) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23), [[3, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=25), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## [Test 2026 – Var. B] Jaká omezení jsou spojena s periferií EXTI na STM32F4? (1 b)

- **Sdílení linek EXTI0–EXTI15 napříč porty:** Multiplexor `SYSCFG_EXTICR` vybere pro linku $n$ vždy jen **jeden port** (nelze mít současně EXTI na `PA0` i `PB0`) [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41).
- **Sdílené vektory v NVIC:** Jen `EXTI0`–`EXTI4` mají vlastní vektor; linky 5–9 sdílejí `EXTI9_5_IRQn` a 10–15 sdílejí `EXTI15_10_IRQn` (v ISR nutno číst a mazat `EXTI->PR` zápisem `1`) [[22, s. 204]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=204), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211).
- **Pouze hranová detekce** (`RTSR`/`FTSR`), nikoli úrovňová; nutnost povolit hodiny `SYSCFG` v `RCC->APB2ENR` [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 204]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=204), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## [Test 2026 – Var. A] Přerušovací systém a NVIC na ARM Cortex-M (1 b)

- **Hardwarový stacking ($\approx 12$ cyklů):** CPU automaticky uloží 8 registrů (`R0`–`R3`, `R12`, `LR`, `PC`, `xPSR`), přepne *Thread* $\rightarrow$ *Handler mode* (zásobník `MSP`), do `LR` vloží `EXC_RETURN` a skočí dle **vektorové tabulky** (`SCB->VTOR`) [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[3, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=31), [[3, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=32), [[3, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35).
- **NVIC:** Řadí priority (**nižší číslo = vyšší priorita**; STM32F4 implementuje horní 4 bity = 16 úrovní), dělí je na **preempční** (vnořování ISR) a **sub-prioritu** [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=36), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37).
- **Optimalizace latence:** *Tail-chaining* ($\approx 6$ cyklů mezi dvěma ISR) a *late-arrival* [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=39), [[3, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=40).
- **Psaní ISR:** Krátká, smazat příznak v periferii, sdílené proměnné `volatile`, víceslovní data chránit kritickou sekcí (`PRIMASK`/`BASEPRI`) [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=43).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=31), [[3, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=32), [[3, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35), [[3, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=36), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37), [[3, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=39), [[3, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=40), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Procvičovací otázky – Lab 02

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč je zápis do `GPIOx->BSRR` bezpečnější než zápis do `GPIOx->ODR`?
Zápis do `ODR` (`ODR |= mask`) je operace *read-modify-write*, do které může zasáhnout přerušení a vznikne souběh (*race condition*). Registr `BSRR` provede nastavení (bity 0–15) nebo vynulování (bity 16–31) jediným atomickým zápisem bez čtení předchozího stavu [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=24), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi *push-pull* a *open-drain* a proč potřebuje tlačítko proti `GND` pull-up?
*Push-pull* aktivně budí log. 1 i log. 0; *open-drain* umí jen stáhnout na 0 (log. 1 zajistí pull-up, nutné pro sdílené sběrnice typu $\text{I}^2\text{C}$). Bez pull-up rezistoru by rozepnuté tlačítko nechalo vstup „plavat“ (vysoká impedance $\rightarrow$ náhodné rušení) [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) EXTI přerušení na tlačítku `PC13` + atomické přepnutí LED na `PA5`
```c
volatile uint8_t btn_flag = 0;

void EXTI15_10_IRQHandler(void) {
    if (EXTI->PR & (1u << 13)) {
        // smazani priznaku zapisem 1
        EXTI->PR = (1u << 13);
        // kratka ISR, prace v main()
        btn_flag = 1;
    }
}

void init_gpio_exti(void) {
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOCEN;
    // hodiny SYSCFG!
    RCC->APB2ENR |= RCC_APB2ENR_SYSCFGEN;

    // PA5 vystup
    GPIOA->MODER &= ~(3u << 10);
    GPIOA->MODER |= 1u << 10;
    // PC13 vstup
    GPIOC->MODER &= ~(3u << 26);
    // PC13 pull-up
    GPIOC->PUPDR &= ~(3u << 26);
    GPIOC->PUPDR |= 1u << 26;

    // PC13
    SYSCFG->EXTICR[3] &= ~(0xFu << 4);
    SYSCFG->EXTICR[3] |= 2u << 4;
    // sestupna hrana
    EXTI->FTSR |= (1u << 13);
    // odmaskovat linku 13
    EXTI->IMR  |= (1u << 13);
    NVIC_EnableIRQ(EXTI15_10_IRQn);
}
```

Postup (hodiny `SYSCFG`, výběr portu v `EXTICR`, hrana, maska, NVIC) podle [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), rozmístění bitů `EXTICR` podle [[22, s. 143]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=143), mazání příznaku zápisem 1 podle [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211). Zapojení a přepínání příznaku v `main()` jsou *[vlastní návrh]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23), [[3, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=24), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 143]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=143), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
