# Cvičení 9: FreeRTOS v praxi, DSP/FFT, Watchdog a nízká spotřeba

## Procvičovací otázky – Lab 09

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Úsporné režimy *Sleep*, *Stop* a *Standby* na STM32 a princip *race-to-sleep*
- **Sleep:** Zastaví se jen hodiny CPU (periferie běží, okamžité probuzení jakýmkoli IRQ, spotřeba mA) [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30).
- **Stop:** Vypnou se hlavní oscilátory a PLL, obsah SRAM a registrů je zachován, probuzení přes EXTI/RTC ($\mu\text{s}$, desítky $\mu\text{A}$) [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32).
- **Standby:** Vypne se napájení jádra i SRAM (kromě backup domény), probuzení odpovídá resetu (jednotky $\mu\text{A}$) [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33).
- **Race-to-sleep:** Provést výpočet co nejrychleji a okamžitě uspat MCU do hlubokého spánku [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi *IWDG* (Independent Watchdog) a *WWDG* (Window Watchdog)
- **IWDG:** Vlastní nezávislý oscilátor LSI ($\approx 32\text{ kHz}$), běží i ve Stop/Standby a přežije výpadek hlavních hodin – resetuje MCU při zpoždění refreshu [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63).
- **WWDG:** Taktován systémovými hodinami (`PCLK1`), vyžaduje refresh v přesném časovém **okně** (ani pozdě, ani příliš brzy – odhalí i rozběhlou smyčku) [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč se před FFT používá okénkování a jaké je frekvenční rozlišení $N$-bodové FFT?
Konečný výřez signálu odpovídá násobení obdélníkovým oknem, což při neceločíselném počtu period vyvolá *spektrální prosakování* (*spectral leakage*); hladké okno (Hann, Hamming) potlačí postranní laloky [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46). Krok jednoho binu [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45):

$$\Delta f = \frac{f_s}{N}$$

- $\Delta f$: rozestup sousedních čar spektra (Hz)
- $f_s$ = 10 240 Hz: vzorkovací frekvence
- $N$ = 1024: počet vzorků

$$\Delta f = \frac{10\,240\ \text{Hz}}{1024} = 10\ \text{Hz}$$

**Výsledek: Δf = 10 Hz** *[vlastní výpočet podle* [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)*]*.

### 4. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Výpočet `IWDG` (2 s) + úsporný režim `WFI`
**Krok 1: RLR pro 2 s** [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63)

$$T = \frac{presc \cdot (RLR+1)}{f_{LSI}}$$

- $T$ = 2 s: doba do resetu
- $presc$ = 32: předdělička (`PR = 3`), krok je pak 1 ms
- $f_{LSI}$ = 32 kHz: oscilátor watchdogu

$$RLR = \frac{2 \cdot 32\,000}{32} - 1 = 1999$$

**Výsledek: RLR = 1999** *[vlastní výpočet]*.

**Krok 2: rozptyl LSI**

LSI má 17 až 47 kHz [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81).

$$T_{min} = \frac{32 \cdot 2000}{47\,000\ \text{Hz}} = 1{,}4\ \text{s}$$

$$T_{max} = \frac{32 \cdot 2000}{17\,000\ \text{Hz}} = 3{,}8\ \text{s}$$

**Výsledek: skutečný čas je 1,4 až 3,8 s** *[vlastní výpočet]*.

```c
volatile uint8_t event_flag = 0;

void iwdg_init_2s(void) {
    // odemknout zapis do PR a RLR
    IWDG->KR  = 0x5555u;
    // preddelicka /32 -> 32 kHz / 32 = 1 kHz
    IWDG->PR  = 3u;
    IWDG->RLR = 1999u;   // 2000 ms = 2 s
    // prvni refresh (nacteni RLR)
    IWDG->KR  = 0xAAAAu;
    // spustit IWDG (nelze jiz vypnout bez
    // resetu)
    IWDG->KR  = 0xCCCCu;
}

int main(void) {
    system_init();
    // RTC/TIM probouzi MCU kazdou 1 s (< 2 s!)
    iwdg_init_2s();

    while (1) {
        if (event_flag) {
            event_flag = 0;
            run_measurement_and_fft();
            // refresh watchdogu po uspesne
            // praci
            IWDG->KR = 0xAAAAu;
        }
        // Wait For Interrupt -> prechod do
        // Sleep/Stop
        __WFI();
    }
}
```

Postup klíčů `0x5555`, `0xAAAA` a `0xCCCC` podle [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63), jednou spuštěný watchdog nelze zastavit [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198). Obnova až po úspěšné práci a uspání instrukcí `WFI` podle [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45), [[12, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
