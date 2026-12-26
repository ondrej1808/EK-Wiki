# 18 Proudové konvejory, CDBA, CDTA, COA, FVF

*Zdroj:* [`CM_FB-CCII.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) (s. [1–5](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)), OTA_CCII.pdf (jen Moodle) (s. 26–42), [`Aktivni_prvky_v2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=1) (s. [1–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=1)), `Nove_obvodove_prvky-ER04.pdf`, `LV-LP_CMOS_CDBA.pdf`, `Low_Voltage_Current_Differencing_Transconductance_Amplifier.pdf`, `The_Flipped_Voltage_Follower.pdf` (s. 1–3).

## Proudový konvejor

![CCII: symbol a model](magistr/B2M31IASA/img/ccii.svg)

*Překresleno podle: [CM_FB-CCII.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*

$$
\begin{pmatrix} I_Y\\ U_X\\ I_Z\end{pmatrix} =
\begin{pmatrix} 0 & \alpha & 0\\ 1 & 0 & 0\\ 0 & \pm1 & 0\end{pmatrix}
\begin{pmatrix} U_Y\\ I_X\\ U_Z\end{pmatrix}
$$

*Zdroj: [CM_FB-CCII.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*

| Generace | α | Význam |
|---|---|---|
| CCI (Smith, Sedra 1968) | 1 | do Y teče stejný proud jako do X |
| **CCII** (1970) | 0 | Y má velkou impedanci (nejpoužívanější) |
| CCIII | −1 | proud Y opačný než X |

- **Y**: napěťový vstup, **X**: napětí kopíruje Y, je to proudový vstup s malým $R_X$ (10–50 Ω), **Z**: proudový výstup s velkou impedancí.
- CCII+ má $I_Z = +I_X$, CCII− má $I_Z = -I_X$ (oba proudy kladné dovnitř).
- Pomůcka: CCII se chová jako „ideální tranzistor“ (Y = báze, X = emitor, Z = kolektor), proto název *diamond transistor* (OPA660/OPA860).
- **CCII+ následovaný sledovačem = CFA** (kapitola 15). AD844 má vyvedený uzel Z, lze ho použít jako CCII.

### Aplikace

![Zesilovač a integrátor s CCII+](magistr/B2M31IASA/img/ccii_aplikace.svg)

*Podle: OTA_CCII.pdf, s. 33 (jen Moodle); $R_X$ a $C_Z$ skutečného prvku: [CM_FB-CCII.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2)*

1. $U_X = U_{in}$, odporem na zem teče $U_{in}/R$, tedy $I_X = -U_{in}/R$ (kladný dovnitř).
2. $I_Z = I_X$ (dovnitř), do zátěže proto vytéká $U_{in}/R$.
3. $U_o = Z\,U_{in}/R$: s odporem $R_2/R_1$, s kondenzátorem $\frac{1}{sCR}$.

| Obvod | Zapojení | Přenos |
|---|---|---|
| převodník U→I | R na X | $I_o = U_{in}/R$ |
| zesilovač napětí | $R_1$ na X, $R_2$ na Z | $R_2/R_1$ |
| integrátor | R na X, C na Z | $1/(sCR)$ |
| derivátor | C na X, R na Z | $sCR$ |
| zesilovač proudu | Y na zem přes $R_1$ (vstup), X přes $R_2$ | $R_1/R_2$ |

Vše **bez globální zpětné vazby**, proto pásmo nezávisí na zisku (jen na $R_X$, $C_Z$). Integrátor má uzemněný kondenzátor (výhodné na čipu). Chyba: $R_X$ se přičítá k $R$.

## COA (proudový operační zesilovač)

- vstup: malá impedance, dva výstupy s velkou impedancí a opačnými proudy, zisk $A_I\to\infty$,
- je to přidružený prvek k napěťovému OZ (kapitola 16),
- realizace: vstup typu CCII + transimpedanční uzel + OTA na výstupu: $A_I = Z_Tg_m$, případně $\frac{Z_T}{2R_{IN}}$ podle provedení výstupu.

## CDBA a CDTA

![CDBA a CDTA](magistr/B2M31IASA/img/cdba_cdta.svg)

*Podle: OTA_CCII.pdf, s. 38 (jen Moodle)*

| | CDBA | CDTA |
|---|---|---|
| název | current differencing buffered amplifier | current differencing transconductance amplifier |
| vstupy p, n | virtuální zem: $U_p = U_n = 0$ | stejně |
| svorka z | $I_z = I_p-I_n$ | $I_z = I_p-I_n$ |
| výstup | napětí $U_w = U_z$ | proudy $I_x = \pm g_mU_z$ |
| vhodné pro | smíšený a napěťový výstup | **čistý proudový mód** |

Se zátěží $Z$ na svorce z je u CDTA $I_x = g_mZ(I_p-I_n)$. Pro $Z\to\infty$ je to COA.

Údaje z článků: CMOS CDBA ±0,6 V, 0,18 µm, $R_{p,n}$ = 56,4 Ω, $R_z$ = 157 kΩ. CMOS CDTA ±0,75 V, vstupní odpor 24,4 Ω, pásmo desítky MHz.

### Bikvad se dvěma CDTA

![Bikvad v proudovém módu](magistr/B2M31IASA/img/cdta_biquad.svg)

*Podle: OTA_CCII.pdf, s. 40 (jen Moodle)*

1. $sC_1U_{z1} = I_{in}-I_{x1}-I_{x2}$, $I_{x1} = g_{m1}U_{z1}$
2. $sC_2U_{z2} = I_{x1}$, $I_{x2} = g_{m2}U_{z2}$
3. Dosazením $I_{x1} = \frac{sC_2}{g_{m2}}I_{x2}$ a $U_{z1} = I_{x1}/g_{m1}$:

$$
\frac{I_{DP}}{I_{in}} = \frac{I_{x2}}{I_{in}} = \frac{g_{m1}g_{m2}}{s^2C_1C_2+sC_2g_{m1}+g_{m1}g_{m2}}
$$

$$
\omega_0 = \sqrt{\frac{g_{m1}g_{m2}}{C_1C_2}},\qquad Q = \sqrt{\frac{C_1g_{m2}}{C_2g_{m1}}}
$$

*Vlastní odvození pro zapojení z OTA_CCII.pdf, s. 40 (jen Moodle)*

Jen dva aktivní prvky, dva uzemněné kondenzátory, žádný odpor. $I_{x1}/I_{in}$ je pásmová propust.

## FVF (flipped voltage follower)

![Flipped voltage follower](magistr/B2M31IASA/img/fvf.svg)

*Podle: [CM_FB-CCII.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3) (tranzistory M7–M9); [IAS-OTA.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6)*

Sledovač, u kterého M1 vede **stálý proud $I_B$** a výstupní proud dodává M2 v místní zpětné vazbě.

1. Vzroste-li odběr z výstupu, $U_o$ mírně klesne, $U_{GS1}$ vzroste, M1 stáhne napětí hradla M2 a M2 ubere proud.
2. Smyčka zmenší výstupní odpor obyčejného sledovače $1/g_{m1}$ zesílením smyčky $g_{m2}r_{o1}$:

$$
R_{out}\approx\frac{1}{g_{m1}g_{m2}r_{o1}}\quad(\text{typicky }20\text{–}100\ \Omega)
$$

*Zdroj: OTA_CCII.pdf, s. 31 (jen Moodle)*

- minimální napájení asi $U_T+2U_{DS,sat}$ (0,95 V v technologii 0,35 µm),
- stabilita: druhý pól musí být nad dvojnásobkem GBW smyčky,
- omezení: proud do zátěže (sourcing) je nejvýš $I_B$, odebírat (sinking) může mnohem víc,
- použití: vstup X konvejorů, vstupy p, n u CDBA, proudové snímače, páry třídy AB.

> [!important] Porovnání jednou větou
>
> OTA: napětí → proud. CCII: sledovač + kopie proudu. CFA: CCII + sledovač. CDBA: rozdíl proudů → napětí. CDTA: rozdíl proudů → napětí na z → proud. COA: proud → proud s nekonečným ziskem.
