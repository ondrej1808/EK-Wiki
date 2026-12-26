# Cvičení 9: FreeRTOS v praxi, DSP/FFT, Watchdog a nízká spotřeba

## Procvičovací otázky – Lab 09

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Úsporné režimy *Sleep*, *Stop* a *Standby* na STM32 a princip *race-to-sleep*
- **Sleep:** Zastaví se jen hodiny CPU (periferie běží, okamžité probuzení jakýmkoli IRQ, spotřeba mA).
- **Stop:** Vypnou se hlavní oscilátory a PLL, obsah SRAM a registrů je zachován, probuzení přes EXTI/RTC ($\mu\text{s}$, desítky $\mu\text{A}$).
- **Standby:** Vypne se napájení jádra i SRAM (kromě backup domény), probuzení odpovídá resetu (jednotky $\mu\text{A}$).
- **Race-to-sleep:** Provést výpočet co nejrychleji a okamžitě uspat MCU do hlubokého spánku.

*Zdroje:* [Prezentace 10, s. 30](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [s. 42](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42) · [Skripta, kap. 10.3 & 10.5, str. 186, 190](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi *IWDG* (Independent Watchdog) a *WWDG* (Window Watchdog)
- **IWDG:** Vlastní nezávislý oscilátor LSI ($\approx 32\text{ kHz}$), běží i ve Stop/Standby a přežije výpadek hlavních hodin – resetuje MCU při zpoždění refreshu.
- **WWDG:** Taktován systémovými hodinami (`PCLK1`), vyžaduje refresh v přesném časovém **okně** (ani pozdě, ani příliš brzy – odhalí i rozběhlou smyčku).

*Zdroje:* [Prezentace 10, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62) · [Skripta, kap. 10.6, str. 192](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč se před FFT používá okénkování a jaké je frekvenční rozlišení $N$-bodové FFT?
Konečný výřez signálu odpovídá násobení obdélníkovým oknem, což při neceločíselném počtu period vyvolá *spektrální prosakování* (*spectral leakage*); hladké okno (Hann, Hamming) potlačí postranní laloky. Frekvenční krok jednoho binu je:

$$\Delta f = \frac{f_s}{N} \qquad (\text{např. } f_s = 10\,240\text{ Hz},\; N = 1024 \implies \Delta f = 10\text{ Hz})$$

*Zdroje:* [Prezentace 11, s. 46](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46), [s. 47](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47) · [Skripta, kap. 11.5, str. 206](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)

### 4. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Výpočet `IWDG` (2 s) + úsporný režim `WFI`
Pro $f_{\text{LSI}} = 32\text{ kHz}$:

$$T_{\text{IWDG}} = \frac{\text{prescaler} \cdot (\text{RLR} + 1)}{f_{\text{LSI}}}$$

Zvolíme $\text{prescaler} = 32$ (`PR = 3`, $f_{\text{cnt}} = 1\text{ kHz}$) $\implies$ **$\text{RLR} = 1999$** ($T_{\text{IWDG}} = 2{,}0\text{ s}$).

```c
volatile uint8_t event_flag = 0;

void iwdg_init_2s(void) {
    IWDG->KR  = 0x5555u; // odemknout zapis do PR a RLR
    IWDG->PR  = 3u;      // preddelicka /32 -> 32 kHz / 32 = 1 kHz
    IWDG->RLR = 1999u;   // 2000 ms = 2 s
    IWDG->KR  = 0xAAAAu; // prvni refresh (nacteni RLR)
    IWDG->KR  = 0xCCCCu; // spustit IWDG (nelze jiz vypnout bez resetu)
}

int main(void) {
    system_init();
    iwdg_init_2s();      // RTC/TIM probouzi MCU kazdou 1 s (< 2 s!)

    while (1) {
        if (event_flag) {
            event_flag = 0;
            run_measurement_and_fft();
            IWDG->KR = 0xAAAAu; // refresh watchdogu po uspesne praci
        }
        __WFI(); // Wait For Interrupt -> prechod do Sleep/Stop
    }
}
```

*Zdroje:* [Prezentace 10, s. 63](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63) · [Skripta, kap. 10.5–10.6, str. 190, 192](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195)
