# Cvičení 5: ADC převodník, vzorkování, kvantování a bargraf

## [Test 2026 – Var. B] Co limituje maximální frekvenci vzorkování ADC? (1 b)

1. **Celková doba převodu** $T_{\text{conv}} = (N_{\text{SMP}} + N_{\text{bit}}) / f_{\text{ADCCLK}}$ [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222), [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49): doba nabíjení S/H kondenzátoru, daná výstupním odporem zdroje $R_{\text{AIN}}$ [[23, s. 107]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=107), [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57), a doba SAR aproximace, lineární s počtem bitů $n$ [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48).
2. **Maximální takt $f_{\text{ADCCLK}}$:** 36 MHz na STM32F401 [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106), tedy nejvýš 2,4 Msps při 12 bitech [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49).
3. **Počet skenovaných kanálů**, protože se převádějí postupně [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), a **rychlost odběru dat**; nepřečtený výsledek se přepíše (*overrun*) [[22, s. 225]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=225).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48), [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222), [[22, s. 225]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=225)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106), [[23, s. 107]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=107)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## [Test 2026 – Var. A] Bargraf se 3 LED a potenciometrem – bitový posun a `ADC_READ` (3 b)

- **Zapojení:** Potenciometr mezi $V_{\text{DD}} = 3{,}3\text{ V}$ a `GND`, běžec na `PA0` (analogový vstup `MODER = 11`); 3 LED přes samostatné předřadné rezistory ($330\,\Omega$) na `PC0`–`PC2`, katody na `GND` *[vlastní úvaha]*.
- **Výpočet bitovým posunem** (12bitový ADC, $0\dots 4095$):
- `level = adc >> 10;` $\in \{0, 1, 2, 3\}$ *[vlastní odvození pro 12bitový ADC* [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221)*]*
- `mask = (1u << level) - 1u;` $\in \{\texttt{0b000}, \texttt{0b001}, \texttt{0b011}, \texttt{0b111}\}$ *[vlastní odvození]*

```c
volatile uint8_t tick_flag = 0;

void tim_handler(void) {
    TIM_CLEAR_FLAG();
    tick_flag = 1;
}

int main(void) {
    GPIO_INIT_ANALOG(GPIOA, PIN0);
    GPIO_INIT_OUTPUT(GPIOC,
                     PIN0 | PIN1 | PIN2);
    ADC_INIT();
    TIM_INIT_PERIODIC(20);
    while (1) {
        if (tick_flag) {
            tick_flag = 0;
            uint8_t  level = ADC_READ() >> 10;
            uint32_t mask = (1u << level) - 1u;
            uint32_t zhas = ~mask & 0x07u;
            GPIOC->BSRR = (zhas << 16)
                        | (mask & 0x07u);
        }
    }
}
```

Zápis masky do `BSRR` nastaví a vynuluje LED jedinou atomickou operací [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26), převod spouští program po příznaku od časovače *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Procvičovací otázky – Lab 05

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Vysvětlete princip SAR ADC, význam *anti-aliasingového filtru* a pojem ENOB
SAR ADC zachytí napětí obvodem *sample-and-hold* a půlením intervalu (vnitřní DAC a komparátor) určí kód bit po bitu od MSB k LSB ($n$ kroků) [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48). Anti-aliasingový filtr (analogová dolní propust před ADC) odstraňuje složky nad Nyquistovým kmitočtem $f_s/2$ [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53). ENOB je efektivní počet bitů odvozený ze skutečného SNR (ideálně $\text{SNR} \approx 6{,}02\,n + 1{,}76\text{ dB}$) [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=51).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč spouštět ADC triggerem z časovače (`TRGO`) a rozdíl *Regular* vs. *Injected* group?
Softwarové spouštění vnáší časovou nejistotu (*jitter*) [[6, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=54); časovač zajistí pravidelné vzorkování [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115). *Regular group* (až 16 kanálů, `DR` a DMA) slouží pro průběžný sběr; *injected group* (až 4 prioritní kanály, `JDRx`) umí přerušit regular sekvenci [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Jaké napětí odpovídá 12bitové hodnotě ADC `raw = 1024` při $V_{\text{REF}} = 3{,}3\text{ V}$?
**Krok 1: velikost jednoho kroku (LSB)** [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)

$$U_{LSB} = \frac{U_{ref}}{2^n}$$

- $U_{ref}$ = 3,3 V: referenční napětí
- $n$ = 12: počet bitů převodníku

$$U_{LSB} = \frac{3{,}3\ \text{V}}{4096} = 0{,}806\ \text{mV}$$

**Krok 2: napětí pro raw = 1024**

$$U = raw \cdot U_{LSB} = 1024 \cdot 0{,}806\ \text{mV} = 0{,}825\ \text{V}$$

**Výsledek: 0,825 V**, tedy přesně čtvrtina rozsahu, protože $1024 = 4096/4$.

Dosazeno do vztahu $1\,\text{LSB} = U_{ref}/2^n$ *[vlastní výpočet podle* [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)*]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=51), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53), [[6, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=54), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
