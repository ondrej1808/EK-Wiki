# Zkouška: základní model transimpedančního zesilovače (CFA, AD844)

> [!important] Bude u zkoušky
> Náhlík říká, že **u zkoušky bude chtít základní model transimpedančního zesilovače** (zesilovač s proudovou zpětnou vazbou, CFA, např. AD844) a **frekvenční vztah** pro mezní kmitočet.

![Základní model transimpedančního zesilovače (tabule)](magistr/B2M31IASA/img/cfa_model_tabule.webp)

*Foto ze cvičení; stejný model: [TIA_ADS_1.0_present_cz.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6)*

## Model

| Prvek | Funkce |
|---|---|
| **E1** | napěťový sledovač (zisk 1): napětí na vstupu +IN se přenese na invertující vstup X |
| **Vc** | zdroj 0 V v sérii s výstupem E1 (DC = 0), jen **snímá proud** $I_X$ vstupem X |
| **Rx** | vstupní odpor invertujícího vstupu X (u AD844 řádově desítky Ω) |
| **F** | proudem řízený zdroj proudu (CCCS), kopíruje $I_X$ do uzlu Z (TZ) |
| **Rt ‖ Ct** | transimpedance v uzlu Z – $R_T$ (jednotky MΩ) a $C_T$ (jednotky pF) |
| **E2** | výstupní napěťový sledovač Z → OUT |

**Základní vztah pro zesílení** (otázka 16; Náhlík chce kmitočtovou závislost na $R_T$ a $C_T$):

$$
\boxed{\frac{V_{OUT}}{I_X} = Z_T(j\omega) = R_T\parallel\frac{1}{j\omega C_T} = \frac{R_T}{1+j\omega R_TC_T}},\qquad f_0 = \frac{1}{2\pi R_TC_T}
$$

*Zdroj: [TIA_ADS_1.0_present_cz.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4); [TIA_ADS_1.0_present_cz.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6); [Aktivni_prvky_v2.pdf, s. 3–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3)*

Pro $R_T$ = 4 MΩ a $C_T$ = 5 pF je $f_0$ = 8 kHz (v LTspice také 8,0 kHz).

## Frekvenční vztah (neinvertující zapojení)

Zpětná vazba: R2 z OUT do X, R1 z X na zem, zesílení $G = 1 + \frac{R_2}{R_1}$.

$$
\omega_c = \frac{1}{(R_2 + G\,R_x)\,C_T}
\qquad\Rightarrow\qquad
f_c = \frac{1}{2\pi\,(R_2 + G\,R_x)\,C_T}
$$

*Vlastní odvození z: [TIA_ADS_1.0_present_cz.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6); [TIA_ADS_1.0_present_cz.pdf, s. 14–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

- Šířku pásma určuje hlavně **R2**, ne zesílení G → u CFA lze měnit zisk pomocí R1 bez ztráty šířky pásma.
- Pro $R_x \to 0$: $f_c = \frac{1}{2\pi R_2 C_T}$.
- Při malém R2 začne převažovat člen $G\,R_x$ a šířka pásma klesá.

## Interaktivně: šířka pásma

Tlačítka nastaví případy odsimulované v LTspice, posuvníky libovolné hodnoty. Červeně je pro srovnání běžný OZ.

<iframe src="magistr/B2M31IASA/applety/tia-sirka-pasma.html" class="applet-frame" title="TIA – šířka pásma a skok" loading="lazy" style="width:100%;height:600px;border:0;border-radius:8px"></iframe>

Vnitřní struktura s proudy a simulace jednotlivých částí: [kapitola 15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## Ověření simulací (LTspice, $R_T$ = 4 MΩ, $C_T$ = 5 pF, G = 10)

| R2 / R1 | fc (Rx = 0) | fc (Rx = 50 Ω) |
|---|---|---|
| 45k / 5k | 715 kHz | 708 kHz |
| 450 / 50 | 70,7 MHz | 33,5 MHz |

Pro srovnání makromodel AD844: 656 kHz a 44,7 MHz.
