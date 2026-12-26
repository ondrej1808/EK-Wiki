# Cvičení 2: GPIO, tlačítka, LED, 74HC595 a přerušení (EXTI / NVIC)

## [Test 2026 – Var. B] Z jakých hardware bloků se skládá jeden GPIO pin? (1 b)

- **Ochranné ESD diody** (proti $V_{\text{DD}}$ a $V_{\text{SS}}$).
- **Interní pull-up / pull-down rezistory** (řízené registrem `PUPDR`).
- **Výstupní budič (PMOS + NMOS)** s volbou *push-pull* / *open-drain* (`OTYPER`) a rychlosti přeběhu (`OSPEEDR`).
- **Výstupní registry `ODR`, `BSRR` a výstupní multiplexor** (přepíná `ODR` vs. alternativní funkce `AF`).
- **Vstupní cesta:** Schmittův klopný obvod $\rightarrow$ dvoustupňový synchronizér (proti metastabilitě) $\rightarrow$ registr `IDR` (+ odbočka pro vstup `AF`).
- **Analogová cesta:** Přímé propojení pinu na `ADC`/`DAC` mimo digitální budiče (`MODER = 11`).

*Zdroje:* [Prezentace 2, s. 20](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20) · [Skripta, kap. 2.2, str. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45)

---

## [Test 2026 – Var. B] Jaká omezení jsou spojena s periferií EXTI na STM32F4? (1 b)

- **Sdílení linek EXTI0–EXTI15 napříč porty:** Multiplexor `SYSCFG_EXTICR` vybere pro linku $n$ vždy jen **jeden port** (nelze mít současně EXTI na `PA0` i `PB0`).
- **Sdílené vektory v NVIC:** Jen `EXTI0`–`EXTI4` mají vlastní vektor; linky 5–9 sdílejí `EXTI9_5_IRQn` a 10–15 sdílejí `EXTI15_10_IRQn` (v ISR nutno číst a mazat `EXTI->PR` zápisem `1`).
- **Pouze hranová detekce** (`RTSR`/`FTSR`), nikoli úrovňová; nutnost povolit hodiny `SYSCFG` v `RCC->APB2ENR`.

*Zdroje:* [Prezentace 2, s. 41](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41) · [Skripta, kap. 2.3, str. 48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53)

---

## [Test 2026 – Var. A] Přerušovací systém a NVIC na ARM Cortex-M (1 b)

- **Hardwarový stacking ($\approx 12$ cyklů):** CPU automaticky uloží 8 registrů (`R0`–`R3`, `R12`, `LR`, `PC`, `xPSR`), přepne *Thread* $\rightarrow$ *Handler mode* (zásobník `MSP`), do `LR` vloží `EXC_RETURN` a skočí dle **vektorové tabulky** (`SCB->VTOR`).
- **NVIC:** Řadí priority (**nižší číslo = vyšší priorita**; STM32F4 implementuje horní 4 bity = 16 úrovní), dělí je na **preempční** (vnořování ISR) a **sub-prioritu**.
- **Optimalizace latence:** *Tail-chaining* ($\approx 6$ cyklů mezi dvěma ISR) a *late-arrival*.
- **Psaní ISR:** Krátká, smazat příznak v periferii, sdílené proměnné `volatile`, víceslovní data chránit kritickou sekcí (`PRIMASK`/`BASEPRI`).

*Zdroje:* [Prezentace 2, s. 35](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35) · [Skripta, kap. 2.3, str. 44–48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=49)

---

## Procvičovací otázky – Lab 02

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč je zápis do `GPIOx->BSRR` bezpečnější než zápis do `GPIOx->ODR`?
Zápis do `ODR` (`ODR |= mask`) je operace *read-modify-write*, do které může zasáhnout přerušení a vznikne souběh (*race condition*). Registr `BSRR` provede nastavení (bity 0–15) nebo vynulování (bity 16–31) jediným atomickým zápisem bez čtení předchozího stavu.

*Zdroje:* [Prezentace 2, s. 24](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=24), [s. 26](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26) · [Skripta, kap. 2.2, str. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi *push-pull* a *open-drain* a proč potřebuje tlačítko proti `GND` pull-up?
*Push-pull* aktivně budí log. 1 i log. 0; *open-drain* umí jen stáhnout na 0 (log. 1 zajistí pull-up, nutné pro sdílené sběrnice typu $\text{I}^2\text{C}$). Bez pull-up rezistoru by rozepnuté tlačítko nechalo vstup „plavat“ (vysoká impedance $\rightarrow$ náhodné rušení).

*Zdroje:* [Prezentace 2, s. 22](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22) · [Skripta, kap. 2.2, str. 41–42](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) EXTI přerušení na tlačítku `PC13` + atomické přepnutí LED na `PA5`
```c
volatile uint8_t btn_flag = 0;

void EXTI15_10_IRQHandler(void) {
    if (EXTI->PR & (1u << 13)) {
        EXTI->PR = (1u << 13); // smazani priznaku zapisem 1
        btn_flag = 1;          // kratka ISR, prace v main()
    }
}

void init_gpio_exti(void) {
    RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN | RCC_AHB1ENR_GPIOCEN;
    RCC->APB2ENR |= RCC_APB2ENR_SYSCFGEN;                     // hodiny SYSCFG!

    GPIOA->MODER = (GPIOA->MODER & ~(3u << 10)) | (1u << 10); // PA5 vystup
    GPIOC->MODER &= ~(3u << 26);                              // PC13 vstup
    GPIOC->PUPDR = (GPIOC->PUPDR & ~(3u << 26)) | (1u << 26); // PC13 pull-up

    SYSCFG->EXTICR[3] = (SYSCFG->EXTICR[3] & ~(0xFu << 4)) | (2u << 4); // PC13
    EXTI->FTSR |= (1u << 13);   // sestupna hrana
    EXTI->IMR  |= (1u << 13);   // odmaskovat linku 13
    NVIC_EnableIRQ(EXTI15_10_IRQn);
}
```

*Zdroje:* [Prezentace 2, s. 41](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41) · [Skripta, kap. 2.3, str. 48–49](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53)
