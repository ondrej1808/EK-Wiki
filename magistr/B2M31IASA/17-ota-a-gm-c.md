# 17 OTA a filtry gm-C

*Zdroj:* [`IAS-OTA.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1) (s. [1–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1)), OTA_CCII.pdf (jen Moodle) (s. 3–25), Toumazou a kol., kap. 5 (Dupuie, Ismail), s. 181–205.

## Model

![Symbol a model OTA](magistr/B2M31IASA/img/ota_model.svg)

*Překresleno podle: [IAS-OTA.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1)*

$$
I_o = g_m(U_+-U_-),\qquad A_0 = g_mr_o\ (10^2\text{–}10^4)
$$

*Zdroj: [IAS-OTA.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1)*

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

*Podle: OTA_CCII.pdf, s. 9 (jen Moodle)*

- bezeztrátový: $U_o = \dfrac{g_m}{sC}U_{in}$
- ztrátový, KCL na výstupu $g_{m1}U_{in}-g_{m2}U_o = sCU_o$: $\dfrac{U_o}{U_{in}} = \dfrac{g_{m1}}{sC+g_{m2}}$, zisk $g_{m1}/g_{m2}$, $\omega_c = g_{m2}/C$

### Gyrátor (náhrada cívky)

![Gyrátor](magistr/B2M31IASA/img/ota_gyrator.svg)

*Podle: OTA_CCII.pdf, s. 8 (jen Moodle)*

1. První OTA: $U_2 = \frac{g_{m1}U_1}{sC}$
2. Druhý OTA odebírá na vstupu $I_1 = g_{m2}U_2$
3. $$Z_{in} = \frac{U_1}{I_1} = \frac{1}{g_{m1}g_{m2}Z_L} = \frac{sC}{g_{m1}g_{m2}}\quad\Rightarrow\quad\boxed{L = \frac{C}{g_{m1}g_{m2}}}$$

   *Zdroj: OTA_CCII.pdf, s. 8 (jen Moodle)*

**Příklad:** $C = 10$ pF, $g_{m1} = g_{m2} = 100$ µS → $L = 1$ mH. Na čipu by taková cívka nešla vyrobit.

### Bikvad

![Bikvad gm-C](magistr/B2M31IASA/img/ota_biquad.svg)

*Podle: OTA_CCII.pdf, s. 10 (jen Moodle)*

KCL v uzlech: $sC_1U_{PP} = g_{m1}(U_{in}-U_{DP})-g_{m3}U_{PP}$ a $sC_2U_{DP} = g_{m2}U_{PP}$. Vyloučením $U_{PP}$:

$$
\frac{U_{DP}}{U_{in}} = \frac{g_{m1}g_{m2}}{s^2C_1C_2+sC_2g_{m3}+g_{m1}g_{m2}}
$$

$$
\omega_0 = \sqrt{\frac{g_{m1}g_{m2}}{C_1C_2}},\qquad Q = \frac{1}{g_{m3}}\sqrt{\frac{g_{m1}g_{m2}C_1}{C_2}}
$$

*Vlastní odvození pro zapojení z OTA_CCII.pdf, s. 10 (jen Moodle)*

$Q$ se ladí odděleně pomocí $g_{m3}$. **Příklad:** $g_{m1} = g_{m2} = 100$ µS, $C = 10$ pF → $f_0 = 1{,}59$ MHz; pro $g_{m3} = 50$ µS je $Q = 2$.

## Vstupní pár a jeho nelinearita

![Diferenční páry](magistr/B2M31IASA/img/ota_par.svg)

*Podle: [IAS-OTA.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2) (MOS); OTA_CCII.pdf, s. 14 (bipolární, jen Moodle)*

### Bipolární

Z $I_1/I_2 = e^{U_{in}/U_T}$ a $I_1+I_2 = I_0$:

$$
I_o = I_1-I_2 = I_0\tanh\frac{U_{in}}{2U_T},\qquad g_m = \frac{I_0}{2U_T}
$$

*Zdroj: OTA_CCII.pdf, s. 14 (jen Moodle); obdoba ve slabé inverzi: [Micropower_circuits_lecture_1.2.pdf, s. 18](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18)*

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

*Zdroj: [IAS-OTA.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2)*

- $g_m = \sqrt{2I_{SS}K}$ (pro malý signál),
- odchylka od přímky: asi 1 % při $0{,}2\sqrt{I_{SS}/K}$,
- třetí harmonická: rozvojem odmocniny vyjde $HD_3\approx\frac{K U_m^2}{16I_{SS}}$, tedy 1 % při $U_m = 0{,}4\sqrt{I_{SS}/K}$.

**Příklad:** $I_{SS} = 200$ µA, $K = 1$ mA/V²: $g_m = 632$ µS, mez páru 0,447 V, pro 1 % THD jen 0,179 V. Využije se tedy malá část rozsahu.

> [!warning] Kontrola vztahu HD3
>
> Přesný rozvoj odmocniny dává $HD_3 = \frac{KU_m^2}{16I_{SS}}$; numericky (FFT) vyjde pro tento příklad 1,06 %, tedy souhlasí.

## Linearizace

![Degenerace a křížově vázané páry](magistr/B2M31IASA/img/ota_linearizace.svg)

*Překresleno podle: [IAS-OTA.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4); [IAS-OTA.pdf, s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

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

*Zdroj: [IAS-OTA.pdf, s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

Pro $I_{SS1} = 2I_{SS2}$ je $(W/L)_1 = 1{,}26\,(W/L)_2$. Lineární členy se přitom nevyruší úplně.

**Adaptivní předpětí:** do kroku 3 dosadíme $I_{SS} = I_{DC}+k'U^2$: $I_o = U\sqrt{2KI_{DC}+(2Kk'-K^2)U^2}$. Pro $\boxed{k' = K/2}$ závorka zmizí a

$$
I_o = \sqrt{2KI_{DC}}\;U\quad\text{(přesně lineární)}
$$

*Zdroj: [IAS-OTA.pdf, s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

### Simulace: jak se linearita zlepšuje

Všechny čtyři páry dostaly v LTspice stejný vstup. Tečkovaná čára je ideální přímka (tečna v počátku), barevné pásmo ukazuje, kam až se výstup od ní liší nejvýš o 1 %.

| Schéma | Přenosová charakteristika |
|---|---|
| **Základní pár:** bez úpravy, společný zdroj proudu<br>![Schéma: Základní pár](magistr/B2M31IASA/img/ota_sch_par.svg) | ![Přenosová charakteristika: Základní pár](magistr/B2M31IASA/img/ota_ch_par.svg) |
| **Degenerace:** rezistor $R$ v každém sourcu<br>![Schéma: Degenerace](magistr/B2M31IASA/img/ota_sch_degenerace.svg) | ![Přenosová charakteristika: Degenerace](magistr/B2M31IASA/img/ota_ch_degenerace.svg) |
| **Křížově vázané páry:** proudy dvou párů se odečtou<br>![Schéma: Křížově vázané páry](magistr/B2M31IASA/img/ota_sch_krizove.svg) | ![Přenosová charakteristika: Křížově vázané páry](magistr/B2M31IASA/img/ota_ch_krizove.svg) |
| **Adaptivní napájení:** zdroj proudu roste s $U_{in}^2$<br>![Schéma: Adaptivní napájení](magistr/B2M31IASA/img/ota_sch_adaptivni.svg) | ![Přenosová charakteristika: Adaptivní napájení](magistr/B2M31IASA/img/ota_ch_adaptivni.svg) |

*Zdroj: vlastní simulace v LTspice; zapojení a vztahy podle [IAS-OTA.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4); [IAS-OTA.pdf, s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

Lépe je to vidět na strmosti. Lineární zesilovač má $g_m$ stejné pro každé $U_{in}$, tedy vodorovnou čáru:

![Strmost a odchylka od ideální přímky v závislosti na vstupním napětí](magistr/B2M31IASA/img/ota_lin_strmost.svg)

*Zdroj: vlastní simulace v LTspice, zapojení podle [IAS-OTA.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4)*

| Zapojení | $g_m$ v počátku | rozsah s chybou do 1 % | THD při $U_m = 0{,}2$ V | Čím se platí |
|---|---|---|---|---|
| základní pár | 654 µS | ±88 mV | 1,45 % | – |
| degenerace, $R = 1{,}58$ kΩ ($g_mR\approx1$) | 321 µS | ±248 mV | 0,17 % | poloviční $g_m$ |
| degenerace, $R = 4{,}74$ kΩ ($g_mR\approx3$) | 159 µS | ±684 mV | 0,02 % | čtvrtinové $g_m$ |
| křížově vázané páry | 242 µS | ±276 mV | 0,08 % | menší $g_m$, proud 300 µA místo 200 µA |
| adaptivní napájení | 654 µS | ±338 mV | 0,09 % | proud roste se vstupem, složitější obvod |

- **Základní pár:** $g_m$ hned od nuly klesá a u ±0,43 V je nulové, celý proud už teče jednou větví.
- **Degenerace:** čím větší $R$, tím plošší $g_m$, ale také menší.
- **Křížové páry:** kubický člen zmizel, proto je $g_m$ uprostřed ploché. Asi od 0,34 V je menší pár úplně překlopený a linearita se ztratí.
- **Adaptivní napájení:** jako jediné zachová původní $g_m$. S ideálními tranzistory by vyšla přesná přímka, malý ohyb způsobuje modulace délky kanálu ($\lambda$).

> [!warning] Mimo podklady
>
> **Podmínky simulace:** MOS model úrovně 1, $K = 1$ mA/V², $\lambda = 0{,}02$ V⁻¹, $I_{SS} = 200$ µA, ideální zdroje proudu. Křížové páry: 200 µA a 100 µA, $(W/L)_1 = 1{,}26\,(W/L)_2$. Adaptivní zdroj je ideální, $I_{SS} = 200\ \text{µA}+\frac K2U_{in}^2$. Skutečný obvod bude horší hlavně kvůli nesouběhu tranzistorů.

> [!warning] Mimo podklady
>
> **Ladění filtrů:** $g_m/C$ se s teplotou a výrobou mění o desítky procent. Proto se $g_m$ automaticky dolaďuje (smyčka s referenčním oscilátorem nebo filtrem, tzv. master–slave). To je hlavní nevýhoda proti SC obvodům, kde rozhodují poměry kapacit.
