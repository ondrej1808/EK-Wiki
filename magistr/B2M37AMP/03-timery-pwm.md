# Cvičení 3: Časovače (TIMx), SysTick, PWM a analog bez DAC

## [Test 2026 – Var. A] Generování analogového signálu bez DAC (1 b)

1. **PWM + dolní propust (RC filtr):** Obdélníkový signál PWM se střídou $D$ vyhlazený RC článkem s $f_c = \frac{1}{2\pi RC} \ll f_{\text{PWM}}$ dává $U_{\text{out}} = D \cdot V_{\text{DD}} = \frac{\text{CCR}}{\text{ARR}+1} V_{\text{DD}}$. (Kompromis zvlnění vs. doba odezvy.) [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57)
2. **Odporová síť R-2R** (nebo binárně vážený žebřík) na $N$ GPIO pinech (+ sledovač s OZ) [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112).
3. **PDM / Sigma-Delta modulace + RC filtr** (tvarování kvantizačního šumu do vyšších frekvencí) *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## [Test 2026 – Var. B] Zapojení LED a tlačítka, PWM 1 kHz / 25 % při 16 MHz (3 b)

**Krok 1: kolik taktů má perioda** [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47)

$$(PSC+1)(ARR+1) = \frac{f_{TIM}}{f_{PWM}}$$

- $f_{TIM}$ = 16 MHz: takt časovače
- $f_{PWM}$ = 1 kHz: frekvence PWM

$$\frac{16\,000\,000}{1000} = 16\,000$$

**Krok 2: rozdělení na PSC a ARR**

Zvolím krok čítače 1 µs, tedy dělení 16. Zbude 1000 kroků na periodu:

$$16\,000 = 16 \cdot 1000$$

**Výsledek: PSC = 15, ARR = 999** *[vlastní výpočet]*.

**Krok 3: střída 25 %** [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52)

$$CCR = D \cdot (ARR+1) = 0{,}25 \cdot 1000 = 250$$

**Výsledek: CCR = 250** *[vlastní výpočet]*.


- **Zapojení:** Tlačítko `SW_Push` mezi `PC0` (vstup + pull-up [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47)) a `GND`; anody LED přes samostatné předřadné rezistory ($R \approx 330\,\Omega$) na `PC6` (`TIM3_CH1`, AF2 [[23, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=47)), katody na `GND` *[zapojení a hodnota odporu jsou vlastní návrh]*.

```c
static uint8_t pwm_on = 0;

void tim_init(void) {
    RCC_ENABLE_CLOCK(GPIOC);
    RCC_ENABLE_CLOCK(TIM3);
    GPIO_SET_MODE(GPIOC, PIN0, MODE_INPUT);
    GPIO_SET_PULL(GPIOC, PIN0, PULL_UP);
    GPIO_SET_MODE(GPIOC, PIN6, MODE_AF);
    GPIO_SET_AF(GPIOC, PIN6, AF2_TIM3_CH1);

    TIM3->CR1  = 0;
    TIM3->PSC  = 15;
    TIM3->ARR  = 999;
    TIM3->CCR1 = 250;
    TIM3->CNT  = 0;
    TIM3->CCMR1 = PWM_MODE_1 | OC1PE_ENABLE;
    TIM3->CR1  |= ARPE_ENABLE;
    // vystup zakazan -> LED nesviti
    TIM3->CCER &= ~CC1E_ENABLE;
    TIM3->EGR   = UG_UPDATE;
}

void btn_handler(void) {
    pwm_on = !pwm_on;
    if (pwm_on) {
        TIM3->CNT = 0;
        TIM3->CCER |= CC1E_ENABLE;
        TIM3->CR1 |= CEN_ENABLE;
    } else {
        TIM3->CR1 &= ~CEN_ENABLE;
        TIM3->CCER &= ~CC1E_ENABLE;
    }
}
```

Pořadí nastavení (alternativní funkce pinu, `PSC`, `ARR`, `CCR`, režim PWM 1, povolení kanálu, spuštění) odpovídá příkladu ve skriptech [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54); přepínání tlačítkem je *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=47)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Procvičovací otázky – Lab 03

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) K čemu slouží stínové (preload) registry `ARR` (`ARPE`) a `CCRx` (`OCxPE`)?
Zajišťují bezzákmitovou (atomickou) změnu periody či střídy za běhu – nová hodnota se zapíše do vyrovnávacího registru a do aktivního registru se překlopí až při události *update* (UEV) na hranici periody [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=49).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi `SysTick` a `TIMx` a jak se maže příznak `UIF` v `TIMx->SR`?
`SysTick` je 24bitový sestupný čítač přímo v jádře, stejný na všech Cortex-M, a slouží jako časová základna [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44). Příznak `UIF` v `TIMx->SR` se v ISR maže **zápisem 0** (`TIMx->SR = ~TIM_SR_UIF;`) [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=50), na rozdíl od `EXTI->PR`, který se maže zápisem 1 [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211)!

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Jak funguje *Input Capture* a k čemu slouží vnitřní signál `TRGO`?
*Input Capture* hardwarově zachytí okamžitou hodnotu `CNT` do `CCRx` na hraně vstupního signálu, takže měření periody a šířky pulsu nezávisí na latenci programu [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58), [[3, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=59). `TRGO` (*Trigger Output*) umožňuje řetězit časovače (master/slave) nebo periodicky spouštět ADC a DAC bez zásahu CPU [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), [[3, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=60).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44), [[3, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=49), [[3, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=50), [[3, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58), [[3, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=59), [[3, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=60)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
