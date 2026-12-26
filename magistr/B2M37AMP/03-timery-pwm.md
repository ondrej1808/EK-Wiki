# Cvičení 3: Časovače (TIMx), SysTick, PWM a analog bez DAC

## [Test 2026 – Var. A] Generování analogového signálu bez DAC (1 b)

1. **PWM + dolní propust (RC filtr):** Obdélníkový signál PWM se střídou $D$ vyhlazený RC článkem s $f_c = \frac{1}{2\pi RC} \ll f_{\text{PWM}}$ dává $U_{\text{out}} = D \cdot V_{\text{DD}} = \frac{\text{CCR}}{\text{ARR}+1} V_{\text{DD}}$. (Kompromis zvlnění vs. doba odezvy.)
2. **Odporová síť R-2R** (nebo binárně vážený žebřík) na $N$ GPIO pinech (+ sledovač s OZ).
3. **PDM / Sigma-Delta modulace + RC filtr** (tvarování kvantizačního šumu do vyšších frekvencí).

*Zdroje:* [Prezentace 5, s. 37](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37) · [Skripta, kap. 5.3, str. 106](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111)

---

## [Test 2026 – Var. B] Zapojení LED a tlačítka, PWM 1 kHz / 25 % při 16 MHz (3 b)

Pro $f_{\text{TIM}} = 16\text{ MHz}$, $f_{\text{PWM}} = 1\text{ kHz}$ a $D = 25\,\%$ platí $(\text{PSC}+1)(\text{ARR}+1) = 16\,000$:
- **$\text{PSC} = 15$** ($f_{\text{CNT}} = 1\text{ MHz}$), **$\text{ARR} = 999$** ($f_{\text{PWM}} = 1\text{ kHz}$), **$\text{CCR} = 250$** ($D = 250/1000 = 25\,\%$).
- **Zapojení:** Tlačítko `SW_Push` mezi `PC0` (vstup + pull-up) a `GND`; anody LED přes samostatné předřadné rezistory ($R \approx 330\,\Omega$) na `PC6` (`TIM3_CH1`, AF2), katody na `GND`.

```c
static uint8_t pwm_on = 0;

void tim_init(void) {
    RCC_ENABLE_CLOCK(GPIOC); RCC_ENABLE_CLOCK(TIM3);
    GPIO_SET_MODE(GPIOC, PIN0, MODE_INPUT); GPIO_SET_PULL(GPIOC, PIN0, PULL_UP);
    GPIO_SET_MODE(GPIOC, PIN6, MODE_AF);    GPIO_SET_AF(GPIOC, PIN6, AF2_TIM3_CH1);

    TIM3->CR1  = 0; TIM3->PSC = 15; TIM3->ARR = 999; TIM3->CCR1 = 250; TIM3->CNT = 0;
    TIM3->CCMR1 = PWM_MODE_1 | OC1PE_ENABLE;
    TIM3->CR1  |= ARPE_ENABLE;
    TIM3->CCER &= ~CC1E_ENABLE; // vystup zakazan -> LED nesviti
    TIM3->EGR   = UG_UPDATE;
}

void btn_handler(void) {
    pwm_on = !pwm_on;
    if (pwm_on) { TIM3->CNT = 0; TIM3->CCER |=  CC1E_ENABLE; TIM3->CR1 |=  CEN_ENABLE; }
    else        { TIM3->CR1 &= ~CEN_ENABLE; TIM3->CCER &= ~CC1E_ENABLE; }
}
```

*Zdroje:* [Prezentace 2, s. 47](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47), [s. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52), [s. 54](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54) · [Skripta, kap. 2.4, str. 52–53](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)

---

## Procvičovací otázky – Lab 03

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) K čemu slouží stínové (preload) registry `ARR` (`ARPE`) a `CCRx` (`OCxPE`)?
Zajišťují bezzákmitovou (atomickou) změnu periody či střídy za běhu – nová hodnota se zapíše do vyrovnávacího registru a do aktivního registru se překlopí až při události *update* (UEV) na hranici periody.

*Zdroje:* [Prezentace 2, s. 49](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=49) · [Skripta, kap. 2.4, str. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi `SysTick` a `TIMx` a jak se maže příznak `UIF` v `TIMx->SR`?
`SysTick` je 24bitový sestupný čítač přímo v jádře Cortex-M (nepotřebuje hodiny v RCC, stejný na všech Cortex-M, jen časová základna bez PWM/capture). Příznak `UIF` v `TIMx->SR` se v ISR maže **zápisem 0** (`TIMx->SR &= ~TIM_SR_UIF;`), na rozdíl od `EXTI->PR`, který se maže zápisem 1!

*Zdroje:* [Prezentace 2, s. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44) · [Skripta, kap. 2.3–2.4, str. 49, 51–52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Jak funguje *Input Capture* a k čemu slouží vnitřní signál `TRGO`?
*Input Capture* hardwarově zachytí okamžitou hodnotu `CNT` do `CCRx` na hraně vstupního signálu (přesné měření periody/šířky pulsu bez latence SW). `TRGO` (*Trigger Output*) umožňuje řetězit časovače (master/slave) nebo periodicky spouštět ADC/DAC bez zásahu CPU.

*Zdroje:* [Prezentace 2, s. 58–60](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=58) · [Skripta, kap. 2.4, str. 54–55](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=59)
