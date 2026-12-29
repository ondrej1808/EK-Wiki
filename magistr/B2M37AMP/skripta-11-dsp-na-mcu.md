# Skripta 11: Číslicové zpracování signálů na MCU

Otázky jsou kontrolní otázky ze skript [[1, s. 212]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=217), [[1, s. 213]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=218), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Rozpočet:** $f_{CPU}/f_s$ taktů na vzorek [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8); 168 MHz a 48 kHz dá 3500 *[vlastní výpočet podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)*]*.
> - **float32:** 1 + 8 + 23 bitů, relativní krok $2^{-23} \approx 1{,}19 \cdot 10^{-7}$, neporovnávat `==` [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14).
> - **Qm.n:** $x = X/2^n$, krok $2^{-n}$, rozsah $\langle -2^{m-1};\ 2^{m-1} - 2^{-n} \rangle$ ($m$ včetně znaménka) [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16). $Q_n \times Q_n = Q_{2n}$, posun zpět se zaokrouhlením $+2^{n-1}$, saturace [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19).
> - **FPU** se zapíná překladačem i v `CPACR`. Bez zapnutí HardFault. Lazy stacking rezervuje místo a registry uloží až při první FPU instrukci v ISR [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25).
> - **FIR:** $y[n] = \sum h[k] x[n-k]$, vždy stabilní, lineární fáze, hodně MAC [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=33). **IIR biquad:** málo MAC, může být nestabilní, citlivý na kvantování [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37), [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38).
> - **`__SMLAD`:** dvě násobení Q15 s akumulací za takt [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26). FIR s 81 koeficienty: ruční float bez FPU 6020 taktů na vzorek, CMSIS Q15 20 taktů [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35).
> - **FFT:** $N\log_2 N$ místo $N^2$ [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=41), $\Delta f = f_s/N$, reálná dá $N/2+1$ binů. Okno (Hann) tlumí prosakování, doplnění nulami rozlišení nezvýší [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45), [[12, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46), [[12, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47).
> - **CORDIC:** sin, cos, atan2 posuny a součty [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53). **FMAC:** hardwarový FIR/IIR (STM32G4) [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).
> - **PID:** $u = K_p e + K_i T_s \sum e + K_d \frac{e_k - e_{k-1}}{T_s}$, pevná perioda, anti-windup, derivace z měřené veličiny s filtrem [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262).

---

## 11.1 Proč DSP na MCU

### 1. Proč neposílat syrová data do cloudu

> **⚡ Rychlá odpověď**
>
> Podle skript je to **drahé** (energie), **pomalé**, **často nemožné** (konektivita, bezpečnost) a hlavně **zbytečné**: většina dat je nezajímavá [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7).

**📝 Vysvětlení**

1. **Drahé:** přenos stojí energii, zvlášť u baterie [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7). Vysílání je energeticky řádově náročnější než výpočet [[11, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=10) (Wi-Fi 80–200 mA, LoRa 40–120 mA [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188)).
2. **Pomalé:** odezva přes síť trvá déle, kdežto lokální zpracování dá konstantní latenci 10–200 µs [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8).
3. **Často nemožné:** chybí konektivita nebo to nedovolí bezpečnost [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7). Lokální zpracování dává autonomii a soukromí, data neopouštějí zařízení [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7).
4. **Zbytečné:** většina dat je nezajímavá. „Vibrace na 30 Hz rostou“ je pár bajtů, surový záznam akcelerometru megabajty za hodinu [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7), [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203).

### 2. Rozpočet cyklů na vzorek

> **⚡ Rychlá odpověď**
>
> $N_{cyc} = \dfrac{f_{CPU}}{f_s}$ je počet taktů mezi dvěma vzorky [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8), např. 168 MHz / 48 kHz = **3500** *[vlastní výpočet podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)*]*. Do něj se algoritmus musí vejít [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8).

**📝 Vysvětlení**

Počet taktů procesoru mezi dvěma vzorky: $N_{cyc} = \dfrac{f_{CPU}}{f_s}$. Vzorek musí být zpracován dřív, než přijde další [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8). Pro víc kanálů se rozpočet dělí jejich počtem *[vlastní úvaha]*.

Skripta i slidy uvádějí pro 44,1 kHz a 168 MHz zhruba 3800 taktů [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8). Pro 48 kHz vyjde $168\cdot10^6 / 48\cdot10^3 = 3500$ taktů *[vlastní výpočet podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)*]*. Z toho je nutné odečíst režii (přerušení, DMA, ostatní úlohy) *[vlastní úvaha]*.

### 3. Cortex-M pro real-time DSP

> **⚡ Rychlá odpověď**
>
> **Determinismus** (žádné vrstvy OS, předvídatelné přerušení), **SIMD MAC** a **FPU** (M4F, M7F), sběr dat přes **DMA**, knihovna CMSIS-DSP a nízká spotřeba [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8), [[12, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=9), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27).

**📝 Vysvětlení**

- **DSP/SIMD instrukce** (M4, M7): 2× 16b MAC za takt (`SMLAD`) a saturace [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26),
- **FPU** s jednoduchou přesností (M4F, M7F, M33F) [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22),
- **deterministická latence:** mezi kódem a hardwarem není OS (RTOS je deterministické), na M0 a M3 nehrozí výpadek cache a latence přerušení je předvídatelná [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8),
- vzorky přicházejí přerušením nebo přes **DMA** [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8),
- knihovna **CMSIS-DSP** (filtry, FFT, matice, statistika) [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27),
- nízká spotřeba: jednotky až desítky mA proti stovkám mA u mobilního procesoru [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=9).

### 4. Plovoucí vs. pevná řádová čárka

> **⚡ Rychlá odpověď**
>
> - **Float:** nižší riziko přetečení, pohodlný vývoj; vyžaduje FPU [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 211]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=216), [[12, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=10), [[12, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=61).
> - **Q15/Q31:** funguje i bez FPU, rychlá díky SIMD, úsporná; nutné hlídat rozsah a přetečení [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=10), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16).
> - **Volba:** s FPU float, bez FPU nebo pro maximální propustnost pevná čárka [[1, s. 211]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=216), [[12, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=61).

**📝 Vysvětlení**

- **Plovoucí (float32):** nižší riziko přetečení, lepší přesnost u malých amplitud, velký dynamický rozsah a pohodlný vývoj [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 211]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=216), [[12, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=10), [[12, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=61). **Vyžaduje FPU**, bez ní stojí operace desítky až stovky taktů [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15).
- **Pevná (Q15, Q31):** počítá ji celočíselná ALU **i na jádrech bez FPU**, díky SIMD bývá rychlejší, úspornější a determinističtější [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=10), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16). **Nevýhody:** pevný rozsah, nutnost hlídat přetečení, měřítko a zaokrouhlení [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19).

**Volba** [[1, s. 211]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=216), [[12, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=61): bez FPU (M0, M3) jedině pevná čárka; s FPU pro pohodlí float32 s CMSIS-DSP; pro minimum energie nebo maximální propustnost Q15/Q31 se SIMD; v obsluze přerušení pevná čárka kvůli lazy stackingu; pro velký dynamický rozsah nebo AI float. Často se kombinuje obojí [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=10).

### 5. Proč je ISR s FPU drahá

> **⚡ Rychlá odpověď**
>
> Ukládá se i kontext FPU (S0–S15 a FPSCR, 68 B), rámec má **26 místo 8 slov** [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25). Bez odložení stojí přes sto taktů navíc, zmírňuje to lazy stacking [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25).

**📝 Vysvětlení**

Když je FPU aktivní, patří do rámce výjimky i **kontext FPU**: S0–S15 a FPSCR, tedy 17 slov (**68 B**), zarovnaných na 72 B [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25). Rámec má pak 26 místo 8 slov *[vlastní výpočet podle* [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207)*]*. Ukládání při každém vstupu by stálo přes 100 taktů navíc [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25). V RTOS se při přepnutí úloh ukládají ještě S16–S31 [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77).

Lazy stacking to zmírňuje: místo se rezervuje, ale registry se uloží, jen pokud ISR skutečně použije FPU (pak 20–40 taktů). Proto je vhodné FPU v ISR nepoužívat [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[1, s. 198]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203), [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 211]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=216)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=10)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=7), [[12, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=8), [[12, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=9), [[12, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=10), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27), [[12, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=61)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 11.2 Číselné formáty

### 1. float32; double v embedded

> **⚡ Rychlá odpověď**
>
> **float32:** 1 b znaménko, 8 b exponent (bias 127), 23 b mantisa [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13). **double** je nevhodný, protože FPU na M4F je jen single precision a double se pomalu emuluje [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23).

**📝 Vysvětlení**

![Bity čísla −3,5 ve formátu float32](magistr/B2M37AMP/img/s11-float.svg)

*Vlastní obrázek podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13)*.*

**float32 (IEEE 754):** 1 bit **znaménko**, 8 bitů **exponent** (bias 127), 23 bitů **mantisa** [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13). Hodnota je $(-1)^s \cdot 1.m \cdot 2^{e-127}$ *[mimo podklady předmětu]*, skripta píší znaménko × mantisa × 2 na exponent [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204). Přesnost je asi 7 platných číslic [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26).

**double** (64 b) je v embedded nevhodný: FPU Cortex-M4F je **jen single precision**, takže se double **emuluje softwarem** a je velmi pomalý [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23): sčítání ~130–200 taktů, násobení ~200–350 [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15). Zabírá dvojnásobek paměti. Snadno se do kódu dostane omylem: konstanta `1.0` nebo funkce `sin` bez přípony `f` počítá v double [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13).

### 2. Strojové epsilon a proměnné rozlišení

> **⚡ Rychlá odpověď**
>
> $\varepsilon = 2^{-23} \approx 1{,}19\cdot10^{-7}$ je nejmenší číslo, které po přičtení k 1 ještě změní výsledek; rozlišení je relativní [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14). Důsledky: malé číslo přičtené k velkému **se ztratí** a čísla **nelze porovnávat přes `==`** [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14).

**📝 Vysvětlení**

**Strojové epsilon** je nejmenší číslo, které po přičtení k 1 ještě změní výsledek. Pro float32 je $\varepsilon \approx 1{,}19\cdot10^{-7}$ [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14), tedy $2^{-23}$ podle 23 bitů mantisy *[vlastní výpočet podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)*]*. Krok mezi sousedními čísly roste s jejich velikostí [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14).

**Důsledky:**
1. **Přičítání malého čísla k velkému se ztratí** [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14): např. `16777216.0f + 1.0f == 16777216.0f` *[vlastní výpočet]*. Akumulátor (integrátor, suma) při velké hodnotě přestane růst *[vlastní úvaha]*.
2. **Nelze porovnávat na rovnost** (`==`), místo toho se testuje `fabsf(a-b) < eps` [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14).

> [!note] Příklad ve skriptech neplatí
>
> Skripta i slidy uvádějí, že `1000000.0f + 1.0f` zůstane `1000000.0f` a že krok kolem milionu je 0,125 [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14). Pro 23bitovou mantisu je ale krok kolem $10^6$ jen $2^{19-23} = 0{,}0625$, takže výsledek je přesně 1000001. Jednička se ztratí až od $2^{24} = 16\,777\,216$ *[vlastní výpočet podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)*]*.

### 3. Float bez FPU; důsledky pro filtry

> **⚡ Rychlá odpověď**
>
> Každá operace se **emuluje knihovní funkcí** za desítky až stovky taktů [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15). Filtr s 80 násobeními na vzorek je pak v reálném čase nerealizovatelný, proto se použije pevná čárka [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15).

**📝 Vysvětlení**

Bez FPU se každá float operace **emuluje knihovní funkcí** (`__aeabi_fadd`, `__aeabi_fmul`): sčítání asi 80–120 taktů, násobení 120–200, dělení 300–800, odmocnina 600–1200 [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15). V příkladu generátoru vyšly jednotlivé operace na 18–42 taktů [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=28), záleží tedy na knihovně a operandech *[vlastní úvaha]*.

Pro **filtry** (N MAC na vzorek) to znamená, že float filtr bez FPU snadno **přesáhne rozpočet taktů**; s 80 násobeními na vzorek je nerealizovatelný. To je hlavní důvod pro **pevnou řádovou čárku** [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15).

### 4. Formát Qm.n; $Q_n \times Q_n = Q_{2n}$

> **⚡ Rychlá odpověď**
>
> **Qm.n** má $n$ zlomkových bitů: hodnota = celé číslo$/2^n$, krok $2^{-n}$ [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16).
>
> **Proč 2n:** každý činitel je celé číslo dělené $2^n$, dělitelé se vynásobí:
>
> $\dfrac{a}{2^n}\cdot\dfrac{b}{2^n} = \dfrac{ab}{2^{2n}}$
>
> Součin má tedy **2n zlomkových bitů** a zpět na $n$ se vrací posunem `>> n` (se zaokrouhlením a saturací) [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17).

**📝 Vysvětlení**

**Qm.n:** číslo uložené jako celé číslo s **m bity celé části (včetně znaménka)** a **n zlomkovými** bity. Hodnota = celé číslo / $2^n$, krok je $2^{-n}$ [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16) a rozsah $\langle -2^{m-1};\ 2^{m-1} - 2^{-n} \rangle$ *[vlastní výpočet podle* [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205)*]*. Například **Q15** (Q1.15 v 16 bitech): rozsah $\langle -1;\ 1)$, krok $2^{-15}$ [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16).

**Pravidlo:** při násobení $\dfrac{a}{2^n}\cdot\dfrac{b}{2^n} = \dfrac{ab}{2^{2n}}$ má celočíselný součin **2n zlomkových bitů**, tedy Q15 × Q15 = Q30. Zpět na Q15 se dostaneme **posunem vpravo o n** (`>> 15`). Proto se akumuluje do širšího typu a teprve na konci se výsledek ořízne [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17).

### 5. Saturace vs. wrap-around; zaokrouhlení vs. ořezání

> **⚡ Rychlá odpověď**
>
> - **Wrap-around** přeskočí na opačný konec rozsahu (velká chyba), **saturace** jen ořízne špičku [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18).
> - **Ořezání** zaokrouhluje vždy dolů a vnáší zápornou chybu; **zaokrouhlení** (přičíst $2^{n-1}$) má střední chybu nula [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19).

**📝 Vysvětlení**

![Přetečení wrap-around a saturace](magistr/B2M37AMP/img/s11-saturace.svg)

*Vlastní obrázek podle* [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18)*.*

**Wrap-around:** při přetečení výsledek přeskočí na opačný konec rozsahu (maximum plus jedna se stane minimem). V signálu je to **obrovská náhlá chyba** a filtr se rozkmitá. **Saturace** výsledek omezí na maximum nebo minimum, takže chyba zůstane omezená a předvídatelná [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18). Instrukce `QADD` a `SSAT` saturují hardwarově [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18).

**Ořezání (truncation)** posunem `>> n` zahodí spodní bity, tedy zaokrouhlí **vždy dolů**. Vznikne **systematická záporná chyba** (stejnosměrný posun) [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19), která se ve zpětnovazebním filtru hromadí [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19). **Zaokrouhlení** (přičíst $2^{n-1}$ před posunem) stojí o instrukci víc, ale chyba má **střední hodnotu nula** [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13), [[12, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=14), [[12, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17), [[12, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=18), [[12, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=19), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23), [[12, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=28)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 11.3 FPU a DSP instrukce

### 1. Registrový soubor FPU a FPSCR

> **⚡ Rychlá odpověď**
>
> **32 registrů S0–S31**, dvojice tvoří D0–D15 [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23). **FPSCR** nese výsledek porovnání N, Z, C, V, režim zaokrouhlení, flush-to-zero a příznaky výjimek [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23).

**📝 Vysvětlení**

FPU (Cortex-M4F) má **32 registrů S0–S31** po 32 bitech, dvojice tvoří 64bitové D0–D15. Je to koprocesor, data se mezi ním a jádrem přesouvají explicitně (`VLDR`, `VSTR`, `VMOV`) [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23). Při přerušení se ukládají S0–S15 [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25), registry S16–S31 ukládá až přepnutí úloh [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77).

**FPSCR** (stavový a řídicí registr) obsahuje [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23):
- výsledek **porovnání** `VCMP` v bitech N, Z, C, V [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23),
- **režim zaokrouhlení** (pole RMode) [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23),
- **kumulativní příznaky výjimek**: IOC (neplatná operace), DZC (dělení nulou), OFC (přetečení), UFC (podtečení), IXC (nepřesný výsledek), IDC (denormální vstup); zůstávají nastavené, dokud je software nevynuluje [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207),
- **flush-to-zero** (FZ): denormální čísla převede na nulu, což je rychlejší, ale ztrácí přesnost u nejmenších amplitud [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23).

### 2. Podmínky pro použití FPU; CPACR

> **⚡ Rychlá odpověď**
>
> 1. **Překlad pro FPU** (`-mfpu=fpv4-sp-d16 -mfloat-abi=hard`), jinak softwarová emulace [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22).
> 2. **Povolení CP10/CP11 v `SCB->CPACR`** za běhu [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24).
>
> Bez povolení skončí první FPU instrukce výjimkou **HardFault** [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24).

**📝 Vysvětlení**

1. **Překlad pro FPU:** kompilátor musí generovat FPU instrukce (`-mfloat-abi=hard -mfpu=fpv4-sp-d16`), jinak se použije softwarová emulace [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22). Ověří se v assembleru: má tam být `vadd.f32`, ne `bl __aeabi_fadd` [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22).
2. **Povolení FPU za běhu:** přístup ke koprocesorům CP10 a CP11 v registru **`SCB->CPACR`** (`CPACR |= (0xF << 20)`), obvykle v `SystemInit` [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24).

Pokud **povolení v CPACR chybí**, skončí první instrukce FPU výjimkou **HardFault** [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24).

### 3. Co FPU umí a neumí

> **⚡ Rychlá odpověď**
>
> - **Umí:** sčítání, odčítání a násobení (~1 takt), MAC (~3 takty); dělení a odmocninu pomalu (~14 taktů) [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24).
> - **Neumí:** goniometrické funkce (`sinf` je knihovní funkce za stovky taktů) [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24), na M4F ani double [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23).
> - **Důsledky:** vyhýbat se dělení a odmocnině, trigonometrii řešit tabulkou nebo CORDICem [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55).

**📝 Vysvětlení**

**Umí (hardwarově):** `VADD`, `VSUB`, `VMUL` kolem 1 taktu, `VMLA` (MAC) 3 takty. **Dělení `VDIV`** a **odmocninu `VSQRT`** také, ale **pomalu** (~14 taktů) [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24).

**Neumí:** goniometrické funkce. `sinf` a `cosf` jsou **knihovní funkce** za stovky taktů [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24). Double FPU na M4F nemá, M7F ano [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23).

**Důsledky:**
- **dělení** nahradit **násobením převrácenou hodnotou** *[vlastní úvaha podle* [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207)*]*,
- **odmocninu** používat jen tam, kde je nutná (porovnávat kvadráty) *[vlastní úvaha podle* [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207)*]*,
- **trigonometrii** řešit **tabulkou** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=29) nebo **CORDICem** (STM32G4) [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52).

### 4. Lazy stacking

> **⚡ Rychlá odpověď**
>
> Při vstupu do ISR hardware pro registry FPU **jen rezervuje místo** a uloží je, až když ISR provede FPU instrukci. Když FPU nepoužije, latence zůstane 12 taktů [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25).

**📝 Vysvětlení**

Při vstupu do přerušení, když je FPU aktivní, hardware **jen rezervuje místo** na zásobníku pro rozšířený rámec (S0–S15, FPSCR), ale **registry FPU neuloží**. Uloží je, až když ISR **skutečně provede FPU instrukci**, s režií 20–40 taktů [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25).

Pokud ISR FPU nepoužije, uložení se nikdy nespustí a obsluha zůstane levná. Řídí to bit `LSPEN` ve `FPCCR`; při vypnutí se S0–S15 ukládají při každém vstupu (přes 100 taktů navíc) [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25).

### 5. `__SMLAD` a CMSIS-DSP

> **⚡ Rychlá odpověď**
>
> Vynásobí dvě dvojice 16bitových hodnot a oba součiny přičte k akumulátoru: **2 MAC za takt**. Ruční SIMD je křehké, do produkce patří CMSIS-DSP [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27).

**📝 Vysvětlení**

`__SMLAD(x, y, acc)` vezme dvojice **16bitových** hodnot zabalené v 32bitových registrech `x` a `y`, vynásobí **obě dvojice současně** a oba součiny přičte k akumulátoru. To jsou **2 MAC za 1 takt** (SIMD), bez saturace [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26).

**Ruční SIMD** (zabalení dvou Q15 vzorků do slova, `__SMLAD`, závěrečné `__SSAT`) je křehké. **CMSIS-DSP** dělá totéž uvnitř, volí nejlepší instrukce a má funkce pro `_f32`, `_q31` i `_q15` [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27), [[12, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=34). Pravidlo: algoritmus napsat jednou ručně, abychom mu rozuměli, a **do produkce použít CMSIS-DSP** [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27).

### 6. Generátor v Q15 vs. float bez FPU

> **⚡ Rychlá odpověď**
>
> Float se bez FPU emuluje (**195 taktů** na vzorek), Q15 je jen několik celočíselných instrukcí (**15 taktů**). Rozdíl je **13×** na tomtéž jádře [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=28), [[12, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=29).

**📝 Vysvětlení**

Na jádře **bez FPU** je každá ze šesti float operací na vzorek volání emulace (dělení fáze 42 taktů, násobení 28, převod na index 24…), celkem ~**195 taktů** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=28). V **Q15** je fázový akumulátor celé číslo, jehož horních 8 bitů je přímo index tabulky, a přetečení zajistí zabalení fáze zdarma. Zbude několik celočíselných instrukcí, ~**15 taktů**, tedy **13× méně** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=29).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=22), [[12, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=23), [[12, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=24), [[12, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=25), [[12, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=26), [[12, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=27), [[12, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=28), [[12, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=29), [[12, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=34), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 11.4 Číslicová filtrace

### 1. FIR filtr

> **⚡ Rychlá odpověď**
>
> $y[n] = \sum_{k=0}^{N-1} h[k]\, x[n-k]$: zpožďovací linka s $N$ vzorky, násobení koeficienty a součet [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=33). **Vždy stabilní**, **lineární fáze** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209).

**📝 Vysvětlení**

![Struktura filtru FIR](magistr/B2M37AMP/img/s11-fir.svg)

*Vlastní obrázek podle* [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=33)*.*

$y[n] = \sum_{k=0}^{N-1} h[k]\, x[n-k]$

**Struktura:** **zpožďovací linka** drží posledních $N$ vstupních vzorků, každý se násobí svým **koeficientem** $h[k]$ a součiny se **sečtou** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=33). Výstup závisí jen na vstupech, bez zpětné vazby [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37). Impulsní odezva je konečná, filtr je **vždy stabilní** a má **lineární fázi** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208) (ta platí pro symetrické koeficienty *[mimo podklady předmětu]*).

### 2. Cena filtru s N tapy

> **⚡ Rychlá odpověď**
>
> Na vzorek **N operací MAC** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=33); musí platit $N \cdot c_{MAC} + \text{režie} \le f_{CPU}/f_s$ *[vlastní úvaha podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208)*]*. Rozpočet tak přímo omezuje délku filtru.

**📝 Vysvětlení**

Na každý výstupní vzorek je potřeba **N operací MAC** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208).

$$MAC/s = N \cdot f_s$$

- $N$ = 81: počet koeficientů
- $f_s$ = 44 kHz: vzorkovací frekvence

$$81 \cdot 44\,000 = 3{,}6 \cdot 10^6$$

**Výsledek: 3,6 milionu MAC za sekundu** [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[12, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=39).

**Kolik koeficientů se vejde do rozpočtu?** *[vlastní úvaha podle* [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208)*]*

$$N \cdot c_{MAC} + \text{režie} \le \frac{f_{CPU}}{f_s}$$

- $c_{MAC}$: taktů na jednu operaci MAC
- $f_{CPU}/f_s$ = 3500: taktů na jeden vzorek

Ruční float bez FPU stojí 6020 taktů na 81 koeficientů [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35):

$$c_{MAC} = \frac{6020}{81} = 74\ \text{taktů}$$

$$N = \frac{3500}{74} \approx 47$$

Ruční float s FPU stojí 335 taktů:

$$c_{MAC} = \frac{335}{81} = 4{,}1\ \text{taktu}$$

$$N = \frac{3500}{4{,}1} \approx 850$$

**Výsledek: bez FPU asi 47 koeficientů, s FPU přes 800** *[vlastní výpočet podle* [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209)*]*.

### 3. Ruční float bez FPU vs. CMSIS Q15

> **⚡ Rychlá odpověď**
>
> Zhruba **300×** (6020 proti 20 taktům na vzorek) [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35). Rozhoduje aritmetika a optimalizovaná knihovna, ne „lepší kód“ [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35).

**📝 Vysvětlení**

Ruční float FIR **na jádře bez FPU** volá pro každé násobení i sčítání emulaci. **CMSIS `arm_fir_q15`** používá celočíselné **SIMD** (2 MAC za takt), schová zpožďovací linku a zpracovává bloky [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=34), [[12, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=36).

Pro filtr s 81 koeficienty uvádějí skripta **6020 taktů** (STM32F103, ruční float bez FPU) a **20 taktů** (STM32F407, CMSIS Q15), tedy zhruba **300×** [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35). Část rozdílu jde za jiným jádrem: tentýž ruční float s FPU na STM32F407 stojí 335 taktů [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35).

> [!note] Procenta CPU v tabulce skript nesedí
>
> Tabulka uvádí při 44,1 kHz zátěž 37 % (6020 taktů) a 0,05 % (20 taktů) [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35). Přepočet dává desetkrát víc: $6020 \cdot 44\,100 / 72\,\text{MHz} = 369\ \%$ a $20 \cdot 44\,100 / 168\,\text{MHz} = 0{,}53\ \%$ *[vlastní výpočet podle* [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209)*]*. Float filtr bez FPU se tedy při 44,1 kHz nestíhá vůbec, což odpovídá i tvrzení skript o 80 násobeních na vzorek [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205). Poměr 300× platí.

### 4. Zpracování po blocích a DMA

> **⚡ Rychlá odpověď**
>
> Režie volání se rozloží na celý blok a lépe se využije pipeline [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=36). Navazuje na DMA: po HT/TC se jedním voláním zpracuje hotový blok [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=36).

**📝 Vysvětlení**

Zpracování vzorek po vzorku má **režii** volání na každý vzorek. **Blokové zpracování** (`BLOCK_SIZE` vzorků najednou) ji rozloží na celý blok a lépe využije pipeline [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=36).

Navazuje to přímo na **DMA**: ADC plní blok (přerušení HT/TC), CMSIS-DSP ho zpracuje jedním voláním a výsledek jde dál, bez zátěže jádra mezi vzorky [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=36). Větší blok je efektivnější, ale přidá latenci *[vlastní úvaha]*.

### 5. FIR vs. IIR

> **⚡ Rychlá odpověď**
>
> - **FIR:** vždy stabilní, lineární fáze, ale mnoho koeficientů [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37).
> - **IIR:** řádově méně koeficientů, ale nelineární fáze a riziko nestability; skládá se z biquadů [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37), [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38).
> - **Volba:** FIR, když je nutná lineární fáze a jistá stabilita a výkon stačí; IIR, když rozhoduje úspora výpočtu a fáze nevadí (řízení, ekvalizér) [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209), [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37).

**📝 Vysvětlení**

| | FIR | IIR |
|---|---|---|
| Zpětná vazba | ne | ano (rekurzivní) |
| Stabilita | vždy stabilní | může být nestabilní (póly, kvantizace koeficientů) |
| Fáze | lineární (symetrické koef.) | nelineární |
| Řád pro danou strmost | vysoký (desítky až stovky tapů) | nízký (2.–8. řád), řádově levnější |
| Citlivost na čárku | malá | velká (biquad kaskády, Q31 nebo float) |

Vlastnosti v tabulce uvádějí skripta [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209) i slidy [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37), [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38). **FIR** zvolíme pro **lineární fázi** a bezpodmínečnou stabilitu, když výkon stačí. **IIR** zvolíme pro **výpočetní úspornost**, když fáze nevadí (řízení, ekvalizér) [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209). Implementuje se jako kaskáda biquadů, protože filtr vysokého řádu je citlivý na kvantizaci koeficientů [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 204]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=33), [[12, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=34), [[12, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=35), [[12, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=36), [[12, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=37), [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38), [[12, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=39)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 11.5 FFT a spektrální analýza

### 1. DFT vs. FFT

> **⚡ Rychlá odpověď**
>
> DFT prochází pro každý z $N$ binů celý vstup: **O(N²)**, pro 1024 přes milion komplexních násobení. **FFT** využívá symetrie: **O(N log N)**, asi 10 000 operací, tedy ~100× méně [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=41).

**📝 Vysvětlení**

Přímá DFT $X[k] = \sum_{n=0}^{N-1} x[n] e^{-j2\pi kn/N}$ vyžaduje pro každý z $N$ binů $N$ komplexních násobení, tedy složitost **O(N²)**. Pro $N = 1024$ je to ~1 milion komplexních MAC, což je na MCU v reálném čase nepoužitelné [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=41).

**FFT** využije symetrie a rozdělí DFT rekurzivně na menší. Složitost je **O(N log N)**, pro $N = 1024$ asi 10 000 operací, tedy **~100× méně** [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=41), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42).

### 2. Radix-2, butterfly, twiddle faktor

> **⚡ Rychlá odpověď**
>
> - **Radix-2:** DFT se dělí na sudé a liché vzorky; pro 1024 je to 10 stupňů po 512 motýlcích [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42).
> - **Butterfly:** $a' = a + W b$, $b' = a - W b$ [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42).
> - **Twiddle faktor:** $W_N^k = e^{-j2\pi k/N}$ [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42).

**📝 Vysvětlení**

![Motýlek FFT](magistr/B2M37AMP/img/s11-butterfly.svg)

*Vlastní obrázek podle* [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42)*.*

**Radix-2 (decimace v čase):** DFT délky $N$ (mocnina 2) se rozdělí na DFT **sudých** a **lichých** vzorků délky $N/2$ a rekurzivně až na DFT délky 2. Je to $\log_2 N$ stupňů, každý s $N/2$ motýlky [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42).

**Butterfly (motýlek):** základní operace, která ze dvou vstupů $a, b$ vytvoří dva výstupy: $a' = a + W b$, $b' = a - W b$ [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42). Jeho součin s $W$ je komplexní *[vlastní úvaha]*.

**Twiddle faktor:** komplexní činitel $W_N^k = e^{-j2\pi k/N}$, který znamená jen rotaci v komplexní rovině [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42). V knihovnách je předpočítaný v tabulce [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44).

### 3. Dvě pasti ruční FFT a CMSIS-DSP

> **⚡ Rychlá odpověď**
>
> 1. **Twiddle faktory počítané za běhu:** `sinf` a `cosf` stojí 100–200 taktů; CMSIS je má v tabulce [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=43), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44).
> 2. **Komplexní sčítání bez FPU** (30–50 taktů); CMSIS má motýlek v assembleru a SIMD, případně Q31 [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=43), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44).

**📝 Vysvětlení**

1. **Twiddle faktory počítané za běhu:** `sinf` a `cosf` stojí 100–200 taktů a při tisících twiddle faktorů jsou to statisíce taktů. CMSIS-DSP je má **předpočítané v tabulce** [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=43), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44).
2. **Cena bez FPU:** každé komplexní sčítání v motýlku stojí 30–50 taktů emulace. CMSIS-DSP má motýlek v ručním assembleru se SIMD a nabízí i celočíselnou variantu Q31 [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[12, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=43), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44).

Výsledek pro 1024 bodů na STM32F407: ručně 410 000 taktů (2,44 ms), CMSIS float32 3 190 taktů a Q31 2 350 taktů, tedy asi 128× rychleji [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=43), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44). Ruční FFT v pevné čárce navíc musí hlídat růst hodnot mezi stupni a bitově obrácené pořadí vzorků *[mimo podklady předmětu]*.

### 4. N/2+1 binů u reálného signálu; okénkování

> **⚡ Rychlá odpověď**
>
> Spektrum reálného signálu je symetrické, $X[N-k] = X^*[k]$, takže druhá polovina nenese nic nového. Spektrální únik vznikne při necelém počtu period v bloku, protože konce na sebe nenavazují. **Okénkování** plynule utlumí okraje bloku k nule, a tím skok odstraní; cenou je širší hlavní lalok [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45), [[12, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46).

**📝 Vysvětlení**

![Skok na hranici bloku a jeho potlačení oknem](magistr/B2M37AMP/img/s11-okno.svg)

*Vlastní obrázek podle* [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45)*.*

Pro **reálný** vstup je spektrum **hermitovsky symetrické**: $X[N-k] = X^*[k]$. Druhá polovina je komplexně sdružené zrcadlo první a nenese novou informaci. Stačí **N/2+1** binů, od stejnosměrné složky po $f_s/2$. Reálná FFT (`arm_rfft_fast_f32`) je proto zhruba dvakrát rychlejší [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45).

**Spektrální únik:** FFT předpokládá, že blok je **jedna perioda** opakovaného signálu. Pokud se do něj nevejde celý počet period, konce na sebe nenavazují a energie jednoho tónu se rozlije do okolních binů. **Okénkování** (Hann, Hamming, Blackman) vynásobí blok funkcí, která **plynule utlumí okraje k nule**. Cenou je širší hlavní lalok, tedy horší rozlišení blízkých frekvencí [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46).

### 5. Frekvenční rozlišení; zero-padding

> **⚡ Rychlá odpověď**
>
> $\Delta f = \dfrac{f_s}{N}$ je dáno **délkou měření**. Doplnění nulami spektrum jen interpoluje, skutečné rozlišení nepřidá [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47).

**📝 Vysvětlení**

**Rozlišení** $\Delta f = \dfrac{f_s}{N}$ je dané **délkou okna v čase** ($N/f_s$ sekund). Lepší rozlišení vyžaduje víc vzorků nebo nižší $f_s$, vždy tedy delší měření [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47).

**Zero-padding** (doplnění nulami) spektrum **jen hladce interpoluje**. Křivka vypadá hladší, ale dvě frekvence bližší než $f_s/N$ skutečných vzorků nikdy nerozliší; o tom rozhoduje jen délka reálného měření [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47).

### 6. Spektrogram (STFT)

> **⚡ Rychlá odpověď**
>
> STFT počítá FFT z krátkých překrývajících se okénkovaných úseků a ukazuje **frekvenci v čase**. Krátké okno = dobré časové, špatné frekvenční rozlišení; dlouhé okno naopak [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=48).

**📝 Vysvětlení**

**STFT (Short-Time Fourier Transform):** FFT se počítá z **klouzavých, překrývajících se oken** (typicky 50 %) a spektra se skládají vedle sebe do matice **čas × frekvence**, spektrogramu. Ukazuje, kdy která frekvence zněla [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=48).

**Kompromis:** **krátké okno** dává dobré **časové**, ale hrubé **frekvenční** rozlišení, **dlouhé okno** naopak. Obojí současně nejde [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211), [[12, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47), [[12, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=48).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 205]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=210), [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=41), [[12, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=42), [[12, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=43), [[12, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=44), [[12, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=45), [[12, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=46), [[12, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=47), [[12, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=48)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 11.6 Matematické akcelerátory (STM32G4)

### 1. Úzká hrdla a princip

> **⚡ Rychlá odpověď**
>
> 1. **Trigonometrie** (`sinf`, `cosf`, `atan2`) → **CORDIC** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52).
> 2. **Násobení s akumulací** (konvoluce filtru) → **FMAC** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).
>
> Princip: vyhrazený hardware jako periferie na sběrnici vedle jádra, s DMA a deterministickou latencí [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).

**📝 Vysvětlení**

1. **Trigonometrie** (sin a cos v generátoru, twiddle faktory ve FFT, atan2 u fáze): FPU ji neumí. Řeší ji **CORDIC** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52).
2. **Násobení s akumulací** (konvoluce filtrů): SIMD pomůže, ale jádro pořád počítá. Řeší ho **FMAC** (Filter Math Accelerator) [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).

**Princip:** **vyhrazený hardware jako periferie na sběrnici**, tedy stejná specializace jako u akcelerátorů z kapitoly 8, jen o úroveň níž [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52). Jádro zapíše vstupy nebo je předá **DMA** a výsledek si vyzvedne; latence je deterministická a jádro zůstává volné [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=54), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).

### 2. Princip CORDIC

> **⚡ Rychlá odpověď**
>
> Natáčí vektor o klesající úhly $\arctan(2^{-i})$, takže stačí **posuny a součty**; přesnost je dána počtem iterací. V hardwaru je levný, protože nepotřebuje násobičku [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53).

**📝 Vysvětlení**

![Natáčení vektoru v algoritmu CORDIC](magistr/B2M37AMP/img/s11-cordic.svg)

*Vlastní obrázek podle* [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53)*.*

**CORDIC (COordinate Rotation DIgital Computer)** počítá funkce **iterativním otáčením vektoru** o předem dané úhly $\arctan(2^{-i})$. Každá rotace se vyjádří **jen sčítáním, odčítáním a posuny** (násobení $2^{-i}$ je posun) [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53):

$$x_{i+1} = x_i - d_i\, y_i\, 2^{-i}$$

$$y_{i+1} = y_i + d_i\, x_i\, 2^{-i}$$

$$z_{i+1} = z_i - d_i \arctan(2^{-i})$$

- $x_i$, $y_i$: souřadnice vektoru po $i$ krocích
- $z_i$: úhel, který ještě zbývá natočit
- $d_i = \pm 1$: směr natočení [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212)

**Příklad z obrázku**, cíl 35° *[vlastní výpočet]*:

- $i = 0$: 0° + 45,0° = 45,0° (moc, příště zpět)
- $i = 1$: 45,0° − 26,6° = 18,4° (málo)
- $i = 2$: 18,4° + 14,0° = 32,5° (málo)
- $i = 3$: 32,5° + 7,1° = 39,6° (moc)

Po N iteracích je $\cos\theta = x_N$ a $\sin\theta = y_N$; **přesnost je přímo počet iterací** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53). Vektor se přitom prodlouží o konstantu $K \approx 1{,}647$, která se vykompenzuje předem *[mimo podklady předmětu]*.

V hardwaru je **levný a deterministický**: **žádná násobička**, každá iterace je jen posun a součet na složku [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53). Na STM32G4 má latenci v jednotkách taktů, vstupy a výstupy v Q1.31 nebo Q1.15 a umí DMA [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=54).

### 3. Rotační vs. vektorový mód

> **⚡ Rychlá odpověď**
>
> - **Rotační:** vstup úhel, výstup **cos a sin** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53).
> - **Vektorový:** vstup (x, y), výstup **modul a fáze (atan2)** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53).

**📝 Vysvětlení**

- **Rotační mód:** vstupem je **úhel**, který se sráží k nule. Výstup: **$\cos\theta$ a $\sin\theta$** [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53). Použití: generátor, Parkova transformace [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55), [[12, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=56).
- **Vektorový mód:** vstupem je **vektor (x, y)**. Výstup: **modul** $\sqrt{x^2+y^2}$ a **úhel** $\operatorname{atan2}(y,x)$, tedy převod kartézských souřadnic na polární [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53), [[12, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=57). Vektor se přitom natáčí k ose x *[mimo podklady předmětu]*.

### 4. CORDIC místo tabulkového generátoru

> **⚡ Rychlá odpověď**
>
> CORDIC z fáze přímo spočítá sin i cos. Odpadá **paměť na tabulku** (2–4 kB) i interpolační chyba a jádro zůstává volné [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55).

**📝 Vysvětlení**

Fázový akumulátor zůstává, jen místo indexace **tabulky (LUT)** pošle úhel do CORDICu a dostane $\sin$ i $\cos$ naráz [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55).

**Výhody:**
- **žádná paměť** pro tabulku (LUT zabírá 2–4 kB) [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55),
- **žádná interpolační chyba** [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55),
- **nastavitelná přesnost** (pole `PRECISION`, počet iterací) [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=54), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55),
- současně $\sin$ i $\cos$ v jednom průchodu [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55),
- s **DMA** běží bez zatížení jádra [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=54).

### 5. CORDIC a FOC

> **⚡ Rychlá odpověď**
>
> FOC každou periodu PWM (desítky kHz) potřebuje sin a cos úhlu rotoru pro Parkovu a inverzní Parkovu transformaci. CORDIC je dodá v pevném počtu taktů, takže se smyčka do periody vejde [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=56).

**📝 Vysvětlení**

**FOC (Field-Oriented Control)** je vektorové řízení synchronního nebo BLDC motoru. V každé periodě PWM (desítky kHz) provádí [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=56):
- **Parkovu a inverzní Parkovu transformaci** mezi statorovým a rotujícím souřadným systémem, která potřebuje sin a cos úhlu rotoru [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=56),
- **PI regulátory proudů** a modulaci na PWM [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=56).

Softwarové `sinf` stojí 100–200 taktů, CORDIC dodá sin i cos naráz za jednotky taktů [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[12, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=54). Smyčka běží v obsluze přerušení deterministicky a **spolehlivě se vejde do periody PWM**; přesně proto řada STM32G4 vznikla [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213).

### 6. FMAC

> **⚡ Rychlá odpověď**
>
> **FMAC** je hardwarová MAC jednotka pro **FIR a IIR** v Q1.15 s vlastní pamětí (256 × 16 bitů) a DMA. S CORDICem přesune trigonometrii i filtraci z jádra do periferií [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).

**📝 Vysvětlení**

**FMAC (Filter Math Accelerator)** je hardwarová jednotka **násobení s akumulací** pro **filtry FIR a IIR** v Q1.15 s **vlastní pamětí** 256 × 16 bitů. Konvoluci počítá hardware, jádro jen dodává a odebírá vzorky, ideálně přes **DMA**. Latence je deterministická [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58).

**Spolu s CORDICem** řeší obě úzká hrdla: trigonometrie i filtrace se přesunou z jádra do periferií [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58). **Jádro je volné** pro zbytek aplikace [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58), [[12, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=59).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 207]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212), [[1, s. 208]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=213), [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=52), [[12, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=53), [[12, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=54), [[12, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=55), [[12, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=56), [[12, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=57), [[12, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=58), [[12, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=59)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 11.7 Číslicový PID regulátor

### 1. Tři členy PID; trvalá odchylka P

> **⚡ Rychlá odpověď**
>
> - **P** reaguje na velikost odchylky, **I** odstraní trvalou odchylku, **D** reaguje na rychlost změny a tlumí [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215).
> - Samotný P má $u = K_p e$: k nenulovému zásahu potřebuje $e \ne 0$, proto zbude **trvalá odchylka** [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260).

**📝 Vysvětlení**

![Regulační smyčka s PID](magistr/B2M37AMP/img/s11-pid.svg)

*Vlastní obrázek podle* [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214)*.*

$u(t) = K_p e(t) + K_i \int e\,dt + K_d \dfrac{de}{dt}$, kde $e = w - y$ [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214).
- **P (proporcionální):** akční zásah úměrný **aktuální** odchylce [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214). Vyšší $K_p$ zrychlí reakci, ale přibližuje smyčku k nestabilitě [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260).
- **I (integrační):** sčítá odchylku v čase, takže i malou trvalou odchylku **postupně vynuluje**, za cenu sklonu k překmitu [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260).
- **D (derivační):** reaguje na **rychlost změny** (trend) odchylky a smyčku tlumí, ale zesiluje šum [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260).

**Samotný P** potřebuje k nenulovému zásahu nenulovou odchylku ($u = K_p e$). Aby držel žádanou hodnotu např. proti trvalému zatížení motoru, musí být $u \ne 0$, a tedy $e \ne 0$. Zbude **trvalá regulační odchylka**, kterou zvýšení $K_p$ jen zmenší, za cenu stability [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260).

### 2. Diskrétní PID v přerušení časovače

> **⚡ Rychlá odpověď**
>
> - integrál je součet: $I_k = I_{k-1} + K_i T_s e_k$ [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260)
> - derivace je rozdíl: $D_k = K_d \dfrac{e_k - e_{k-1}}{T_s}$ [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260)
> - výstup: $u_k = K_p e_k + I_k + D_k$ [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215)
> - $T_s$ musí být **konstantní** a dost malá vůči dynamice procesu, proto ISR časovače [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261).

**📝 Vysvětlení**

Regulátor běží v **ISR časovače** s pevnou periodou **$T_s$** (vzorkovací perioda) [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215):
**Integrál** se nahradí součtem [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260):

$$I_k = I_{k-1} + K_i\, T_s\, e_k$$

**Derivace** se nahradí rozdílem dvou vzorků [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260):

$$D_k = K_d\, \frac{e_k - e_{k-1}}{T_s}$$

**Výstup** je součet tří členů [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215):

$$u_k = K_p\, e_k + I_k + D_k$$

- $e_k$: odchylka v kroku $k$ (žádaná − měřená hodnota)
- $T_s$: vzorkovací perioda (s)
- $K_p$, $K_i$, $K_d$: zesílení jednotlivých členů
- $u_k$: akční zásah

Druhou možností je **přírůstkový (rychlostní) tvar**, který počítá jen změnu výstupu. Skládá se ze tří částí:

- $\Delta P = K_p(e_k - e_{k-1})$
- $\Delta I = K_i T_s e_k$
- $\Delta D = \dfrac{K_d}{T_s}(e_k - 2e_{k-1} + e_{k-2})$

Výstup je $u_k = u_{k-1} + \Delta P + \Delta I + \Delta D$. Nemá výslovný integrátor, takže se přirozeně brání windupu [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261).

**Role $T_s$:** musí být **konstantní**, protože kolísání periody vnáší chybu do derivace i integrálu. Má být **10–20× kratší** než nejrychlejší dynamika procesu. PID proto patří do přerušení časovače, ne do hlavní smyčky [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261).

### 3. Integrální windup a anti-windup

> **⚡ Rychlá odpověď**
>
> Při nasycení akčního členu integrátor dál roste a po otočení odchylky vznikne **velký překmit**. **Anti-windup:** zastavit integraci při nasycení, omezit integrátor nebo zpětný přepočet [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262).

**📝 Vysvětlení**

![Překmit bez ochrany a s anti-windupem](magistr/B2M37AMP/img/s11-windup.svg)

*Vlastní obrázek podle* [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215)*.*

**Windup:** když je akční člen **v nasycení** (PWM 100 %, ventil naplno), zásah už růst nemůže, ale **integrátor sčítá dál**. Jakmile odchylka změní znaménko, musí se nahromaděný integrál nejdřív odbourat, což trvá dlouho a způsobí **velký překmit** [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261).

**Anti-windup:**
- **podmíněná integrace:** integruje se jen tehdy, když výstup není nasycený, nebo když by integrace nasycení zmenšovala [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262),
- **omezení integrátoru** (clamping) na rozsah, který odpovídá nenasycenému výstupu [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261),
- **zpětný přepočet (back-calculation):** rozdíl mezi žádaným a skutečným (oříznutým) zásahem se se zesílením $K_t$ vrací do integrátoru [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262).

### 4. Derivace měřené veličiny a filtrace derivace

> **⚡ Rychlá odpověď**
>
> Skok žádané hodnoty by v derivaci odchylky vytvořil ráz (**derivative kick**), proto se derivuje −y. Derivace zesiluje šum, proto se filtruje dolní propustí 1. řádu [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262).

**📝 Vysvětlení**

**Derivace odchylky** $e = w - y$ při **skokové změně žádané hodnoty** $w$ teoreticky vyletí do nekonečna a vytvoří prudký krátký zásah, tzv. **derivative kick**. Derivuje se proto **měřená veličina**, která se skokem nemění: $D_k = -K_d \dfrac{y_k - y_{k-1}}{T_s}$ [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262).

**Filtrace derivace:** derivace **zesiluje vysoké frekvence**, tedy i šum čidla. Filtruje se proto **dolní propustí 1. řádu**; míru určuje koeficient $N$, typicky 8 až 20 [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262). Zápis přenosem $D(s) = \dfrac{K_d s}{1 + s T_f}$, $T_f = T_d/N$ je *[mimo podklady předmětu]*.

### 5. PID v pevné řádové čárce

> **⚡ Rychlá odpověď**
>
> Zesílení ve formátu Q, **široký akumulátor integrátoru** (int32/int64), **saturace** v každém kroku a posun zpět se zaokrouhlením [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262), [[1, s. 258]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=263).

**📝 Vysvětlení**

- **Zesílení ve formátu Q:** $K_p$, $K_i$, $K_d$ se uloží jako celá čísla v pevném měřítku (např. Q16), aby se vešla malá i velká zesílení [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262). Malý součin $K_i T_s$ by se v hrubém formátu ztratil *[vlastní úvaha]*.
- **Široký akumulátor integrálu:** sčítá se po dlouhou dobu, takže potřebuje `int32` nebo `int64`, jinak přeteče, a to třeba až po minutách provozu [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 258]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=263).
- **Saturace** výstupu i integrátoru v každém kroku místo přetečení, což je zároveň součást anti-windupu [[1, s. 258]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=263).
- **Zaokrouhlování při posunu:** po násobení a posunu zpět se přičítá polovina kroku, aby se nehromadila systematická chyba [[1, s. 258]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=263).
- **Stálá perioda:** u regulace je důležitější než syrová rychlost [[1, s. 258]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=263).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 209]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214), [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215), [[1, s. 255]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=260), [[1, s. 256]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=261), [[1, s. 257]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=262), [[1, s. 258]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=263)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
