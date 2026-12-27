# 18 Proudové konvejory, CDBA, CDTA, COA, FVF

## Proudový konvejor
![CCII: symbol a model](magistr/B2M31IASA/img/ccii.svg)

*Překresleno podle: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*

$$
\begin{pmatrix} I_Y\\ U_X\\ I_Z\end{pmatrix} =
\begin{pmatrix} 0 & \alpha & 0\\ 1 & 0 & 0\\ 0 & \pm1 & 0\end{pmatrix}
\begin{pmatrix} U_Y\\ I_X\\ U_Z\end{pmatrix}
$$

*Zdroj: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*

| Generace | α | Význam |
|---|---|---|
| CCI (Smith, Sedra 1968 [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)) | 1 | do Y teče stejný proud jako do X [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) |
| **CCII** (1970 [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2)) | 0 | Y má velkou impedanci (nejpoužívanější) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) |
| CCIII | −1 | proud Y opačný než X [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) |

- **Y**: napěťový vstup, **X**: napětí kopíruje Y, je to proudový vstup s malým $R_X$ (10–50 Ω), **Z**: proudový výstup s velkou impedancí [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2).
- CCII+ má $I_Z = +I_X$, CCII− má $I_Z = -I_X$ (oba proudy kladné dovnitř) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1).
- Pomůcka: CCII se chová jako „ideální tranzistor“ (Y = báze, X = emitor, Z = kolektor), proto název *diamond transistor* (OPA660/OPA860) [[7, s. 27]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), *[mimo podklady předmětu]*.
- **CCII+ následovaný sledovačem = CFA** (kapitola 15). AD844 má vyvedený uzel Z, lze ho použít jako CCII [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[7, s. 27]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

### Aplikace

![Zesilovač a integrátor s CCII+](magistr/B2M31IASA/img/ccii_aplikace.svg)

*Podle: [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md); $R_X$ a $C_Z$ skutečného prvku: [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2)*

1. $U_X = U_{in}$, odporem na zem teče $U_{in}/R$, tedy $I_X = -U_{in}/R$ (kladný dovnitř) [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
2. $I_Z = I_X$ (dovnitř), do zátěže proto vytéká $U_{in}/R$ [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
3. $U_o = Z\,U_{in}/R$: s odporem $R_2/R_1$, s kondenzátorem $\frac{1}{sCR}$ [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*.

| Obvod | Zapojení | Přenos |
|---|---|---|
| převodník U→I | R na X | $I_o = U_{in}/R$ *[vlastní výpočet]* |
| zesilovač napětí | $R_1$ na X, $R_2$ na Z | $R_2/R_1$ *[vlastní výpočet]* |
| integrátor | R na X, C na Z | $1/(sCR)$ [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| derivátor | C na X, R na Z | $sCR$ *[vlastní výpočet]* |
| zesilovač proudu | Y na zem přes $R_1$ (vstup), X přes $R_2$ | $R_1/R_2$ *[vlastní výpočet]* |

Vše **bez globální zpětné vazby**, proto pásmo nezávisí na zisku (jen na $R_X$, $C_Z$). Integrátor má uzemněný kondenzátor (výhodné na čipu). Chyba: $R_X$ se přičítá k $R$ *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 27]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [15] *Proudové konvejory*: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2)
- [56] BIOLEK, D.; SENANI, R.; BIOLKOVÁ, V. a KOLKA, Z. Active elements for analog signal processing: classification, review, and new proposals. *Radioengineering*: [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## COA (proudový operační zesilovač)

- vstup: malá impedance, dva výstupy s velkou impedancí a opačnými proudy, zisk $A_I\to\infty$ [[53, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
- je to přidružený prvek k napěťovému OZ (kapitola 16) [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20),
- realizace: vstup typu CCII + transimpedanční uzel + OTA na výstupu: $A_I = Z_Tg_m$, případně $\frac{Z_T}{2R_{IN}}$ podle provedení výstupu *[vlastní úvaha]*, [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)
- [53] BIOLEK, D. a GUBEK, T. Nové obvodové prvky pro zpracování signálů v proudovém módu. *Elektrorevue*: [[53, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## CDBA a CDTA
![CDBA a CDTA](magistr/B2M31IASA/img/cdba_cdta.svg)

*Podle: [[7, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)*

| | CDBA | CDTA |
|---|---|---|
| název | current differencing buffered amplifier | current differencing transconductance amplifier [[51, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| vstupy p, n | virtuální zem: $U_p = U_n = 0$ | stejně [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| svorka z | $I_z = I_p-I_n$ | $I_z = I_p-I_n$ [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| výstup | napětí $U_w = U_z$ | proudy $I_x = \pm g_mU_z$ [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| vhodné pro | smíšený a napěťový výstup | **čistý proudový mód** [[53, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní úvaha]* |

Se zátěží $Z$ na svorce z je u CDTA $I_x = g_mZ(I_p-I_n)$. Pro $Z\to\infty$ je to COA [[7, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

Údaje z článků: CMOS CDBA ±0,6 V, 0,18 µm, $R_{p,n}$ = 56,4 Ω, $R_z$ = 157 kΩ. CMOS CDTA ±0,75 V, vstupní odpor 24,4 Ω, pásmo desítky MHz [[51, s. 7]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[52, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[52, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

### Bikvad se dvěma CDTA

![Bikvad v proudovém módu](magistr/B2M31IASA/img/cdta_biquad.svg)

*Podle: [[7, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)*

1. $sC_1U_{z1} = I_{in}-I_{x1}-I_{x2}$, $I_{x1} = g_{m1}U_{z1}$ *[vlastní výpočet]*
2. $sC_2U_{z2} = I_{x1}$, $I_{x2} = g_{m2}U_{z2}$ *[vlastní výpočet]*
3. Dosazením $I_{x1} = \frac{sC_2}{g_{m2}}I_{x2}$ a $U_{z1} = I_{x1}/g_{m1}$ *[vlastní výpočet]*, [[7, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

$$
\frac{I_{DP}}{I_{in}} = \frac{I_{x2}}{I_{in}} = \frac{g_{m1}g_{m2}}{s^2C_1C_2+sC_2g_{m1}+g_{m1}g_{m2}}
$$

$$
\omega_0 = \sqrt{\frac{g_{m1}g_{m2}}{C_1C_2}},\qquad Q = \sqrt{\frac{C_1g_{m2}}{C_2g_{m1}}}
$$

*[vlastní výpočet podle [[7, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)]*

Jen dva aktivní prvky, dva uzemněné kondenzátory, žádný odpor. $I_{x1}/I_{in}$ je pásmová propust [[7, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [51] CAKIR, C.; MINAEI, S. a CICEKOGLU, O. Low voltage low power CMOS current differencing buffered amplifier. *Analog Integrated Circuits and Signal Processing*: [[51, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[51, s. 7]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [52] YILMAZER, U. *Low voltage current differencing transconductance amplifier*: [[52, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[52, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [53] BIOLEK, D. a GUBEK, T. Nové obvodové prvky pro zpracování signálů v proudovém módu. *Elektrorevue*: [[53, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## FVF (flipped voltage follower)
![Flipped voltage follower](magistr/B2M31IASA/img/fvf.svg)

*Podle: [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3) (tranzistory M7–M9); [[17, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6)*

Sledovač, u kterého M1 vede **stálý proud $I_B$** a výstupní proud dodává M2 v místní zpětné vazbě [[50, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

1. Vzroste-li odběr z výstupu, $U_o$ mírně klesne, $U_{GS1}$ vzroste, M1 stáhne napětí hradla M2 a M2 ubere proud *[vlastní úvaha]*.
2. Smyčka zmenší výstupní odpor obyčejného sledovače $1/g_{m1}$ zesílením smyčky $g_{m2}r_{o1}$ [[50, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

$$
R_{out}\approx\frac{1}{g_{m1}g_{m2}r_{o1}}\quad(\text{typicky }20\text{–}100\ \Omega)
$$

*Zdroj: [[7, s. 31]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)*

- minimální napájení asi $U_T+2U_{DS,sat}$ (0,95 V v technologii 0,35 µm) [[50, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
- stabilita: druhý pól musí být nad dvojnásobkem GBW smyčky [[50, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
- omezení: proud do zátěže (sourcing) je nejvýš $I_B$, odebírat (sinking) může mnohem víc [[50, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní úvaha]*,
- použití: vstup X konvejorů, vstupy p, n u CDBA, proudové snímače, páry třídy AB [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3), [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[50, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[50, s. 5]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

> [!important] Porovnání jednou větou
>
> OTA: napětí → proud. CCII: sledovač + kopie proudu. CFA: CCII + sledovač. CDBA: rozdíl proudů → napětí. CDTA: rozdíl proudů → napětí na z → proud. COA: proud → proud s nekonečným ziskem [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 31]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [15] *Proudové konvejory*: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6)
- [50] CARVAJAL, R. G. aj. The flipped voltage follower: a useful cell for low-voltage low-power circuit design. *IEEE Transactions on Circuits and Systems I: Regular Papers*: [[50, s. 1]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[50, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[50, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[50, s. 5]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [51] CAKIR, C.; MINAEI, S. a CICEKOGLU, O. Low voltage low power CMOS current differencing buffered amplifier. *Analog Integrated Circuits and Signal Processing*: [[51, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [53] BIOLEK, D. a GUBEK, T. Nové obvodové prvky pro zpracování signálů v proudovém módu. *Elektrorevue*: [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

