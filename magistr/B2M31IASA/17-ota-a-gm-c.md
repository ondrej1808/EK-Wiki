# 17 OTA a filtry gm-C

*Zdroj:* [`IAS-OTA.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1) (s. [1–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1)), [`OTA_CCII.pdf`](https://moodle.fel.cvut.cz/pluginfile.php/584319/mod_resource/content/2/Prednasky/4._tyden/OTA_CCII.pdf#page=3) (s. [3–25](https://moodle.fel.cvut.cz/pluginfile.php/584319/mod_resource/content/2/Prednasky/4._tyden/OTA_CCII.pdf#page=3)), Toumazou a kol., kap. 5 (Dupuie, Ismail), s. 181–205.

## Model

![Symbol a model OTA](magistr/B2M31IASA/img/ota_model.svg)

$$
I_o = g_m(U_+-U_-),\qquad A_0 = g_mr_o\ (10^2\text{–}10^4)
$$

OTA (transkonduktanční zesilovač) má velkou vstupní i **výstupní** impedanci. Transkonduktance $g_m$ se ladí klidovým proudem. Většinou pracuje **bez zpětné vazby**, proto je rychlý, ale musí být sám lineární.

## Základní zapojení

| Zapojení | Vztah |
|---|---|
| zesilovač se zátěží R | $U_o = g_mR\,\Delta U$ |
| OTA jako odpor (výstup na $-$) | $R = 1/g_m$ |
| zesilovač s OTA zátěží | $U_o/U_{in} = g_{m1}/g_{m2}$ (poměr, teplota se vyruší) |
| součtový | $U_o = \sum g_{mi}U_i/g_m$ |
| proudový zesilovač | $I_o/I_{in} = g_mR$ |

### Integrátory

![Integrátory gm-C](magistr/B2M31IASA/img/ota_integrator.svg)

- bezeztrátový: $U_o = \dfrac{g_m}{sC}U_{in}$
- ztrátový, KCL na výstupu $g_{m1}U_{in}-g_{m2}U_o = sCU_o$: $\dfrac{U_o}{U_{in}} = \dfrac{g_{m1}}{sC+g_{m2}}$, zisk $g_{m1}/g_{m2}$, $\omega_c = g_{m2}/C$

### Gyrátor (náhrada cívky)

![Gyrátor](magistr/B2M31IASA/img/ota_gyrator.svg)

1. První OTA: $U_2 = \frac{g_{m1}U_1}{sC}$
2. Druhý OTA odebírá na vstupu $I_1 = g_{m2}U_2$
3. $$Z_{in} = \frac{U_1}{I_1} = \frac{1}{g_{m1}g_{m2}Z_L} = \frac{sC}{g_{m1}g_{m2}}\quad\Rightarrow\quad\boxed{L = \frac{C}{g_{m1}g_{m2}}}$$

**Příklad:** $C = 10$ pF, $g_{m1} = g_{m2} = 100$ µS → $L = 1$ mH. Na čipu by taková cívka nešla vyrobit.

### Bikvad

![Bikvad gm-C](magistr/B2M31IASA/img/ota_biquad.svg)

KCL v uzlech: $sC_1U_{PP} = g_{m1}(U_{in}-U_{DP})-g_{m3}U_{PP}$ a $sC_2U_{DP} = g_{m2}U_{PP}$. Vyloučením $U_{PP}$:

$$
\frac{U_{DP}}{U_{in}} = \frac{g_{m1}g_{m2}}{s^2C_1C_2+sC_2g_{m3}+g_{m1}g_{m2}}
$$

$$
\omega_0 = \sqrt{\frac{g_{m1}g_{m2}}{C_1C_2}},\qquad Q = \frac{1}{g_{m3}}\sqrt{\frac{g_{m1}g_{m2}C_1}{C_2}}
$$

$Q$ se ladí odděleně pomocí $g_{m3}$. **Příklad:** $g_{m1} = g_{m2} = 100$ µS, $C = 10$ pF → $f_0 = 1{,}59$ MHz; pro $g_{m3} = 50$ µS je $Q = 2$.

## Vstupní pár a jeho nelinearita

![Diferenční páry](magistr/B2M31IASA/img/ota_par.svg)

### Bipolární

Z $I_1/I_2 = e^{U_{in}/U_T}$ a $I_1+I_2 = I_0$:

$$
I_o = I_1-I_2 = I_0\tanh\frac{U_{in}}{2U_T},\qquad g_m = \frac{I_0}{2U_T}
$$

Odchylka od přímky je pod 1 % jen pro $|U_{in}|<0{,}35U_T$ (asi 9 mV); zdroj doporučuje $\pm0{,}2U_T$, tj. asi 5 mV (odchylka 0,3 %). Pro $I_0 = 100$ µA je $g_m = 1{,}93$ mS.

**🟡 Simulace s kuličkami.** Jak vstupní napětí přelévá proud I₀ mezi oběma větvemi a kde se křivka ohne do tanh. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=difpar" class="applet-frame" title="Kuličky: diferenční pár" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

### MOS (kvadratický model)

Značení zdroje: $K = \frac{\mu C_{ox}}{2(1+\delta)}\frac WL$, $I_D = K(U_{GS}-U_T)^2$.

1. $\sqrt{I_1}-\sqrt{I_2} = \sqrt K\,U_{in}$, $I_1+I_2 = I_{SS}$
2. Umocnění: $I_{SS}-2\sqrt{I_1I_2} = KU_{in}^2$
3. $(I_1-I_2)^2 = I_{SS}^2-4I_1I_2 = I_{SS}^2-(I_{SS}-KU_{in}^2)^2 = 2I_{SS}KU_{in}^2-K^2U_{in}^4$

$$
\boxed{I_o = \sqrt{2I_{SS}K}\;U_{in}\sqrt{1-\frac{KU_{in}^2}{2I_{SS}}}},\qquad |U_{in}|\le\sqrt{\frac{I_{SS}}{K}}
$$

- $g_m = \sqrt{2I_{SS}K}$ (pro malý signál),
- odchylka od přímky: asi 1 % při $0{,}2\sqrt{I_{SS}/K}$,
- třetí harmonická: rozvojem odmocniny vyjde $HD_3\approx\frac{K U_m^2}{16I_{SS}}$, tedy 1 % při $U_m = 0{,}4\sqrt{I_{SS}/K}$.

**Příklad:** $I_{SS} = 200$ µA, $K = 1$ mA/V²: $g_m = 632$ µS, mez páru 0,447 V, pro 1 % THD jen 0,179 V. Využije se tedy malá část rozsahu.

> [!warning] Kontrola vztahu HD3
>
> Přesný rozvoj odmocniny dává $HD_3 = \frac{KU_m^2}{16I_{SS}}$; numericky (FFT) vyjde pro tento příklad 1,06 %, tedy souhlasí.

## Linearizace

![Degenerace a křížově vázané páry](magistr/B2M31IASA/img/ota_linearizace.svg)

| Metoda | Princip | Výsledek |
|---|---|---|
| **degenerace** | odpor v source, místní ZV | $g_m' = \frac{g_m}{1+g_mR}$, rozsah se zvětší asi o $I_{SS}R$; cena: menší $g_m$, víc šumu |
| **křížově vázané páry** | odečtení proudů dvou párů, kubické členy se vyruší | $g_m = g_{m1}-g_{m2}$ |
| **adaptivní předpětí** | klidový proud roste s $U_{in}^2$ | přesně lineární do $\sqrt{2I_{DC}/K}$ |
| **třída AB** | proud dodává napájení přímo, bez pevného $I_{SS}$ | velký rozsah, horší CMRR |

**Křížové páry:** z rozvoje $I_o\approx\sqrt{2I_{SS}K}\,U-\frac{K^{3/2}}{2\sqrt2\sqrt{I_{SS}}}U^3$. Kubické koeficienty se rovnají, když $\frac{K_1^{3/2}}{\sqrt{I_{SS1}}} = \frac{K_2^{3/2}}{\sqrt{I_{SS2}}}$:

$$
\left[\frac{(W/L)_1}{(W/L)_2}\right]^{3/2} = \left(\frac{I_{SS1}}{I_{SS2}}\right)^{1/2}
$$

Pro $I_{SS1} = 2I_{SS2}$ je $(W/L)_1 = 1{,}26\,(W/L)_2$. Lineární členy se přitom nevyruší úplně.

**Adaptivní předpětí:** do kroku 3 dosadíme $I_{SS} = I_{DC}+k'U^2$: $I_o = U\sqrt{2KI_{DC}+(2Kk'-K^2)U^2}$. Pro $\boxed{k' = K/2}$ závorka zmizí a

$$
I_o = \sqrt{2KI_{DC}}\;U\quad\text{(přesně lineární)}
$$

> [!warning] Mimo podklady
>
> **Ladění filtrů:** $g_m/C$ se s teplotou a výrobou mění o desítky procent. Proto se $g_m$ automaticky dolaďuje (smyčka s referenčním oscilátorem nebo filtrem, tzv. master–slave). To je hlavní nevýhoda proti SC obvodům, kde rozhodují poměry kapacit.
