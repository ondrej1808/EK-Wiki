# Cvičení 6: Generování zvuku, DAC, MIDI/DDS a číselné formáty ($Q_{m.n}$)

## [Test 2026 – Var. B] Popište formát čísel $Q_{m.n}$. Jaká čísla vyjádříme Q8.2? (1 b)

Reprezentace reálného čísla s **pevnou řádovou čárkou** uložená jako celé číslo $X$ ($m$ bitů celé části včetně znaménka, $n$ bitů zlomkové části); hodnota $x = X / 2^n$, konstantní krok $\Delta = 2^{-n}$ [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16). Počítá se v celočíselné ALU; násobení $Q_n \times Q_n \rightarrow Q_{2n}$ (posun zpět o $n$ se zaokrouhlením $+2^{n-1}$) [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19), proti přetečení se používá **saturace** [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18).

**Formát Q8.2** ($m + n = 10$ bitů ve dvojkovém doplňku):
- Krok: $\Delta = 2^{-2} = 0{,}25$ *[vlastní výpočet podle* [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16)*]*
- Rozsah: $[-2^7,\; 2^7 - 2^{-2}] = \mathbf{[-128;\; 127{,}75]}$ ($1024$ hodnot) *[vlastní výpočet podle* [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16)*]*

*(V alternativní konvenci $1 + 8 + 2 = 11$ bitů: $[-256;\; 255{,}75]$; unsigned UQ8.2: $[0;\; 255{,}75]$.)* *[vlastní úvaha]*

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Procvičovací otázky – Lab 06

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Vysvětlete pojmy *major-carry glitch*, *monotonicita (DNL)* a *rekonstrukční filtr* u DAC
- **Major-carry glitch:** Velký zákmit výstupu při přechodu `0111` $\rightarrow$ `1000`, kdy se všechny bity přepínají současně s různým zpožděním spínačů [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).
- **Monotonicita (DNL):** Je-li chyba $\text{DNL} < -1\,\text{LSB}$, výstup při růstu kódu klesne (nemonotonicita – řeší segmentované/termometrické kódování) [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).
- **Rekonstrukční filtr:** Protože DAC drží vzorky schodovitě (*zero-order hold*), zařazuje se za něj analogová dolní propust k odstranění spektrálních obrazů [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=41).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Jak funguje DDS (*Direct Digital Synthesis*) s fázovým akumulátorem a tabulkou (LUT)?
Místo pevného kroku $+1$ v tabulce se při každém taktu $f_s$ přičítá k $N$-bitovému fázovému akumulátoru krok $\Delta\phi$ (*tuning word*) a horními bity akumulátoru se indexuje sinusová LUT. Výstupní frekvence $f_{\text{out}} = \frac{\Delta\phi}{2^N} f_s$ se tak plynule ladí bez změny periody časovače [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Generování tónu A4 (440 Hz) z LUT (64 vzorků) při $f_{\text{TIM}} = 16\text{ MHz}$
**Krok 1: jak často posílat vzorky** [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=43)

$$f_s = N \cdot f_{out}$$

- $N$ = 64: vzorků v jedné periodě sinu
- $f_{out}$ = 440 Hz: tón A4

$$f_s = 64 \cdot 440\ \text{Hz} = 28\,160\ \text{Hz}$$

**Krok 2: ARR časovače při PSC = 0** [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55)

$$ARR = \frac{f_{TIM}}{f_s} - 1$$

- $f_{TIM}$ = 16 MHz: takt časovače

$$ARR = \frac{16\,000\,000}{28\,160} - 1 = 568{,}2 - 1 \approx 567$$

**Výsledek: PSC = 0, ARR = 567** *[vlastní výpočet]*.

**Krok 3: skutečný tón po zaokrouhlení**

$$f_{out} = \frac{16\,000\,000}{568 \cdot 64} = 440{,}14\ \text{Hz}$$

**Výsledek: chyba 0,14 Hz** *[vlastní výpočet]*.

```c
static const uint16_t sin_lut[64] = {
    /* 64 vzorku 12bitoveho sinu */
};
static uint8_t idx = 0;

void TIMx_IRQHandler(void) {
    if (TIMx->SR & TIM_SR_UIF) {
        // smazani priznaku zapisem 0
        TIMx->SR &= ~TIM_SR_UIF;
        // zapis dalsiho vzorku do DAC
        DAC->DHR12R1 = sin_lut[idx];
        // modulo 64 bitovou maskou
        idx = (idx + 1u) & 63u;
    }
}
```

Zápis dalšího vzorku v přerušení časovače je nejjednodušší varianta *[vlastní návrh]*; bez zátěže jádra to dělá časovač s DMA [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=43).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40), [[6, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=41), [[6, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=43), [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
