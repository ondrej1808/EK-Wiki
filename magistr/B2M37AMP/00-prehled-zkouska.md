# B2M37AMP – přehled ke zkoušce

**Zkouška: 5. 1. 2027, 10:00–13:00.** Přednáší S. Vítek; stránku zkoušky na cw naposledy upravil krskajo1 (15. 12. 2026).

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start> a <https://cw.fel.cvut.cz/wiki/courses/amp_mam/start> (stav 22. 12. 2026).

## Forma a body

| Část | Obsah | Max. | Min. |
|---|---|---|---|
| Teorie | test, 20–25 otázek s **otevřenou** odpovědí, z přednášek i cvičení | 25 | **15** |
| Praxe | **2 příklady**: doplnit zapojení MCU s periferními čipy a krátký pseudokód | 15 | **5** |
| Semestr | úlohy 40 (min. 20), test 10, semestrální práce 15 (min. 5); na zápočet aspoň 25 z 50 | 65 | |

Celkem 105 bodů. **A od 90, B 80, C 70, D 60, E 50.**

> [!important] Co se v praxi hodnotí
>
> - Pseudokód vystihuje **klíčové kroky**: které piny jsou výstup a vstup, kanál časovače, pulz na LE. Přeložitelné C se nechce, bitové operace jsou vítané.
> - U časovače na danou frekvenci **musí být hodnoty PSC a ARR**.
> - Datové listy dostaneš, netřeba znát čísla vývodů zpaměti. Musíš v nich umět rychle najít funkční tabulku a polaritu.

## Seznam otázek a kde je odpověď

Oficiální seznam otázek k teorii **neexistuje**. Přípravu tvoří kontrolní otázky ze skript (381), otázky MAM 2025 (odkazuje je přímo stránka zkoušky) a test v semestru.

| Okruh | Poznámka | Počet otázek |
|---|---|---|
| Praktické příklady 1–3 ze cw | [Praktické příklady](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fprakticke-priklady.md) | 3 |
| Registry, multiplexery, paměti, čísla, krátká teorie | [MAM 2025](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fmam-2025-otazky.md) | 56 + příklady |
| Časovač, UART, I²C, SPI, ADC+DMA, EXTI, WS2812, RTC, watchdog | [Cvičné příklady (AI)](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fcvicne-priklady.md) | 9 |
| 1. Od klopného obvodu k procesoru | [kapitola 1](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-01-od-klopneho-obvodu-k-procesoru.md) | 19 |
| 2. Čas, hodiny, GPIO, přerušení, časovače | [kapitola 2](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-02-cas-hodiny-periferie.md) | 24 |
| 3. Od C k obrazu, AAPCS, MISRA, ladění | [kapitola 3](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-03-od-c-k-obrazu.md) | 37 |
| 4. Paměť a sběrnice | [kapitola 4](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-04-pamet-a-sbernice.md) | 24 |
| 5. DMA, DAC, ADC, buffery | [kapitola 5](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-05-dma-prevodniky-buffery.md) | 25 |
| 6. Přístrojové sběrnice | [kapitola 6](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-06-pristrojove-sbernice.md) | 26 |
| 7. Architektury a assembler | [kapitola 7](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-07-architektury-a-assembler.md) | 25 |
| 8. Multicore a akcelerátory | [kapitola 8](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-08-multicore-a-akceleratory.md) | 28 |
| 9. RTOS | [kapitola 9](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-09-rtos.md) | 38 |
| 10. Nízká spotřeba a spolehlivost | [kapitola 10](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-10-nizka-spotreba-spolehlivost.md) | 35 |
| 11. DSP | [kapitola 11](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-11-dsp-na-mcu.md) | 38 |
| 12. TinyML | [kapitola 12](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-12-tinyml.md) | 32 |
| 13. Bezpečnost | [kapitola 13](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-13-bezpecnost.md) | 30 |
| Otázky k zamyšlení ze stránek cvičení | [Otázky ze cvičení](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fotazky-cviceni-cw.md) | 22 |
| Cvičení 6, 8–11 | [Doplňky ze cvičení](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fdoplnky-cviceni.md) | – |
| Test v semestru 2026 | [Semestrální test](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fsemestralni-test.md) | 14 |

## Priority (můj odhad podle podkladů)

1. **Tři příklady ze cw + registry z MAM.** Praxe má minimum 5 bodů a zadání jsou zveřejněná i s řešením.
2. **Periferie: časovače, přerušení, GPIO, DMA/ADC** (kap. 2 a 5). Byly v testu v semestru a potřebuješ je i v praxi.
3. **Sběrnice** (kap. 6): signály, rozdíly, arbitráž.
4. **RTOS** (kap. 9): RMS, inverze priority, PendSV. Má spolu s kap. 11 nejvíc otázek ve skriptech.
5. **Jádro a paměť** (kap. 1, 4, 7) a **spotřeba, watchdog** (kap. 10).

Kapitoly 8, 12 a 13 stačí na úrovni „Jádro kapitoly“ a kartiček. Přednáška 13 je až 4. 1. 2027, den před zkouškou.

## Tahák vzorců

| Téma | Vztah | Zdroj |
|---|---|---|
| Maximální frekvence | $f_{max} = 1/(t_{cq} + t_{logika} + t_{su})$ | [Skripta, str. 4](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [str. 5](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10) |
| PLL | $f = f_{in}/M \cdot N/P$ | [Skripta, str. 36](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41) |
| Časovač | $f = \dfrac{f_{TIM}}{(PSC+1)(ARR+1)}$, $D = \dfrac{CCR}{ARR+1}$ | [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [Skripta, str. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57) |
| UART | $BRR \approx f_{PCLK}/baud$ | [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) |
| Morse | $T_{dit} = 1200/WPM$ ms | mimo přednášky: konvence slova PARIS |
| ADC | $1\,LSB = U_{ref}/2^n$, $SNR = 6{,}02n + 1{,}76$ dB | [Skripta, str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [Prezentace 5, s. 38](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38) |
| Vzorkování | $f_s > 2f_{max}$, $\Delta f = f_s/N$ | [Prezentace 5, s. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52), [Skripta, str. 206](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211) |
| DDS | $f_{out} = \Delta\varphi \cdot f_s / 2^N$ | [Prezentace 5, s. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44) |
| Qm.n | $x = X/2^n$, rozsah $\langle -2^{m-1};\ 2^{m-1}-2^{-n} \rangle$ | [Skripta, str. 200](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205) |
| Amdahl | $S = \dfrac{1}{(1-p) + p/N}$ | [Skripta, str. 155](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=160) |
| RMS | $\sum C_i/T_i \le n(2^{1/n}-1)$ | [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174) |
| Doba odezvy | $R_i = C_i + \sum \lceil R_i/T_j \rceil C_j$ | [Skripta, str. 170](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=175) |
| Spotřeba | $P = CV^2f + I_{leak}V$, $t = Q_{bat}/I_{avg}$ | [Skripta, str. 183](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [Skripta, str. 191](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196) |
| IWDG | $T = presc \cdot (RLR+1)/f_{LSI}$ | [Prezentace 10, s. 63](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63) |
| WWDG | $T = 4096 \cdot 2^{WDGTB} \cdot (T_{5:0}+1)/f_{PCLK1}$ | [Prezentace 10, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62) (takt), mimo přednášky: RM0368, s. 429 |
| Kvantizace | $r = S(q - Z)$ | [Skripta, str. 217](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222) |
| Bit-banding | $alias = base + 32 \cdot byte + 4 \cdot bit$ | [Prezentace 1, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62) |

## Polarity, které se pletou

| Signál | Aktivní |
|---|---|
| 74273 a 74374 CP, 74595 SHCP a STCP | náběžná hrana |
| 74373 LE | 1 (průhledný), zachytí 1→0 |
| 74137 `/LE` | 0 (průhledný), zachytí 0→1 |
| 74137, 74138 výstupy Y | 0 |
| `/OE`, `/CE`, `/WE`, `/CS`, `/MR` | 0 |
| ALE | 1 |
| 7segment se společnou anodou | segment svítí při 0 |
| příznak `EXTI->PR` | maže se zápisem 1 |
| příznak `TIMx->SR` | maže se zápisem 0 |

## Plán opakování

| Den | Co |
|---|---|
| 22.–23. 12. | tři příklady ze cw ručně na papír, bez dívání; registry a multiplexery z MAM |
| 26.–27. 12. | kap. 1, 2, 4; cvičné příklady 1, 2, 6 |
| 28.–29. 12. | kap. 5, 6; cvičné příklady 3, 4, 5, 7 |
| 30. 12. | kap. 9, 10; cvičné příklady 8, 9; doplňky ze cvičení |
| 31. 12.–1. 1. | kap. 3, 7, 11 |
| 2.–3. 1. | kap. 8, 12, 13 jen jádra; MAM teorie a čísla |
| 4. 1. | přednáška 13, kartičky, znovu tři příklady na čas (25 minut každý) |

## Co v podkladech chybí

- Žádné ukázkové zadání teoretického testu z letošního roku. Není známo, jak dlouho trvá která část.
- Řešení teoretických otázek a čísel v souboru MAM 2025, odpovědi jsou vlastní.
- Jaké čipy se v praxi objeví kromě těch ze tří vzorových příkladů.
