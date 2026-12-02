# Cvičení 6: Generování zvuku, DAC, MIDI/DDS a číselné formáty ($Q_{m.n}$)

## [Test 2026 – Var. B] Popište formát čísel $Q_{m.n}$. Jaká čísla vyjádříme Q8.2? (1 b)

Reprezentace reálného čísla s **pevnou řádovou čárkou** uložená jako celé číslo $X$ ($m$ bitů celé části včetně znaménka, $n$ bitů zlomkové části); hodnota $x = X / 2^n$, konstantní krok $\Delta = 2^{-n}$. Počítá se v celočíselné ALU; násobení $Q_n \times Q_n \rightarrow Q_{2n}$ (posun zpět o $n$ se zaokrouhlením $+2^{n-1}$), proti přetečení se používá **saturace**.

**Formát Q8.2** ($m + n = 10$ bitů ve dvojkovém doplňku):
- Krok: $\Delta = 2^{-2} = 0{,}25$
- Rozsah: $[-2^7,\; 2^7 - 2^{-2}] = \mathbf{[-128;\; 127{,}75]}$ ($1024$ hodnot)

*(V alternativní konvenci $1 + 8 + 2 = 11$ bitů: $[-256;\; 255{,}75]$; unsigned UQ8.2: $[0;\; 255{,}75]$.)*

*Zdroje:* [Prezentace 11, s. 16](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16) · [Skripta, kap. 11.2, str. 200](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205)

---

## Procvičovací otázky – Lab 06

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Vysvětlete pojmy *major-carry glitch*, *monotonicita (DNL)* a *rekonstrukční filtr* u DAC
- **Major-carry glitch:** Velký zákmit výstupu při přechodu `0111` $\rightarrow$ `1000`, kdy se všechny bity přepínají současně s různým zpožděním spínačů.
- **Monotonicita (DNL):** Je-li chyba $\text{DNL} < -1\,\text{LSB}$, výstup při růstu kódu klesne (nemonotonicita – řeší segmentované/termometrické kódování).
- **Rekonstrukční filtr:** Protože DAC drží vzorky schodovitě (*zero-order hold*), zařazuje se za něj analogová dolní propust k odstranění spektrálních obrazů.

*Zdroje:* [Prezentace 5, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40) · [Skripta, kap. 5.3, str. 107](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Jak funguje DDS (*Direct Digital Synthesis*) s fázovým akumulátorem a tabulkou (LUT)?
Místo pevného kroku $+1$ v tabulce se při každém taktu $f_s$ přičítá k $N$-bitovému fázovému akumulátoru krok $\Delta\phi$ (*tuning word*) a horními bity akumulátoru se indexuje sinusová LUT. Výstupní frekvence $f_{\text{out}} = \frac{\Delta\phi}{2^N} f_s$ se tak plynule ladí bez změny periody časovače.

*Zdroje:* [Prezentace 5, s. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44) · [Skripta, kap. 5.3, str. 108](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Generování tónu A4 (440 Hz) z LUT (64 vzorků) při $f_{\text{TIM}} = 16\text{ MHz}$
$$f_s = N \cdot f_{\text{out}} = 64 \cdot 440\text{ Hz} = 28\,160\text{ Hz}$$
Při $\text{PSC} = 0$: $\text{ARR} = \text{round}(16\,000\,000 / 28\,160) - 1 = 568 - 1 = \mathbf{567}$ (skutečný tón $440{,}14\text{ Hz}$).

```c
static const uint16_t sin_lut[64] = { /* 64 vzorku 12bitoveho sinu */ };
static uint8_t idx = 0;

void TIMx_IRQHandler(void) {
    if (TIMx->SR & TIM_SR_UIF) {
        TIMx->SR &= ~TIM_SR_UIF;          // smazani priznaku zapisem 0
        DAC->DHR12R1 = sin_lut[idx];      // zapis dalsiho vzorku do DAC
        idx = (idx + 1u) & 63u;           // modulo 64 bitovou maskou
    }
}
```

*Zdroje:* [Prezentace 5, s. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=43) · [Skripta, kap. 5.3, str. 108](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113)
