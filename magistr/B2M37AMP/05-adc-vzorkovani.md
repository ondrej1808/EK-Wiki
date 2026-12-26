# Cvičení 5: ADC převodník, vzorkování, kvantování a bargraf

## [Test 2026 – Var. B] Co limituje maximální frekvenci vzorkování ADC? (1 b)

1. **Celková doba převodu** $T_{\text{conv}} = (N_{\text{SMP}} + N_{\text{bit}}) / f_{\text{ADCCLK}}$: doba nabíjení S/H kondenzátoru (daná výstupní impedancí zdroje $R_{\text{AIN}}$) + doba SAR aproximace (lineární s počtem bitů $n$).
2. **Maximální takt $f_{\text{ADCCLK}}$** (36 MHz na STM32F401 $\implies$ max. 2,4 Msps při 12 bitech).
3. **Počet skenovaných kanálů** (v režimu *scan* se frekvence dělí počtem kanálů) a **rychlost odběru dat** (bez DMA hrozí *overrun*).

*Zdroje:* [Prezentace 5, s. 49](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [s. 57](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57) · [Skripta, kap. 5.4, str. 109–110](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)

---

## [Test 2026 – Var. A] Bargraf se 3 LED a potenciometrem – bitový posun a `ADC_READ` (3 b)

- **Zapojení:** Potenciometr mezi $V_{\text{DD}} = 3{,}3\text{ V}$ a `GND`, běžec na `PA0` (analogový vstup `MODER = 11`); 3 LED přes samostatné předřadné rezistory ($330\,\Omega$) na `PC0`–`PC2`, katody na `GND`.
- **Výpočet bitovým posunem** (12bitový ADC, $0\dots 4095$):
  - `level = adc >> 10;` $\in \{0, 1, 2, 3\}$
  - `mask = (1u << level) - 1u;` $\in \{\texttt{0b000}, \texttt{0b001}, \texttt{0b011}, \texttt{0b111}\}$

```c
volatile uint8_t tick_flag = 0;

void tim_handler(void) { TIM_CLEAR_FLAG(); tick_flag = 1; }

int main(void) {
    GPIO_INIT_ANALOG(GPIOA, PIN0);
    GPIO_INIT_OUTPUT(GPIOC, PIN0 | PIN1 | PIN2);
    ADC_INIT();
    TIM_INIT_PERIODIC(20);
    while (1) {
        if (tick_flag) {
            tick_flag = 0;
            uint8_t  level = ADC_READ() >> 10;
            uint32_t mask  = (1u << level) - 1u;
            GPIOC->BSRR    = (((~mask) & 0x07u) << 16) | (mask & 0x07u);
        }
    }
}
```

*Zdroje:* [Prezentace 5, s. 48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48) · [Skripta, kap. 2.2 & 5.4, str. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [str. 110](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115)

---

## Procvičovací otázky – Lab 05

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Vysvětlete princip SAR ADC, význam *anti-aliasingového filtru* a pojem ENOB
SAR ADC zachytí napětí obvodem *sample-and-hold* a metodou binárního půlení (vnitřní DAC + komparátor) určí kód bit po bitu od MSB k LSB ($n$ kroků). Anti-aliasingový filtr (analogová dolní propust před ADC) odstraňuje složky nad Nyquistovým kmitočtem $f_s/2$. ENOB je efektivní počet bitů odvozený ze skutečného SNR (ideálně $\text{SNR} \approx 6{,}02\,n + 1{,}76\text{ dB}$).

*Zdroje:* [Prezentace 5, s. 48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48), [s. 51](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=51), [s. 53](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53) · [Skripta, kap. 5.4, str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč spouštět ADC triggerem z časovače (`TRGO`) a rozdíl *Regular* vs. *Injected* group?
Softwarové spouštění vnáší časovou nejistotu (*jitter*); časovač zajistí ekvidistantní vzorkování. *Regular group* (až 16 kanálů, `DR` + DMA) slouží pro průběžný sběr; *Injected group* (až 4 prioritní kanály, `JDRx`) umí přerušit regular sekvenci (např. proudová ochrana).

*Zdroje:* [Prezentace 5, s. 55](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55) · [Skripta, kap. 5.4, str. 110](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Jaké napětí odpovídá 12bitové hodnotě ADC `raw = 1024` při $V_{\text{REF}} = 3{,}3\text{ V}$?
$$U = \frac{1024}{4095} \cdot 3{,}3\text{ V} \approx 0{,}825\text{ V} \qquad (1\,\text{LSB} = 3{,}3\text{ V} / 4096 \approx 0{,}806\text{ mV})$$

*Zdroje:* [Prezentace 5, s. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=50), [s. 38](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38) · [Skripta, kap. 5.3–5.4, str. 106](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)
