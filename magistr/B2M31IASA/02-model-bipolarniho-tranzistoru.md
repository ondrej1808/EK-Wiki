# 2 Model bipolárního tranzistoru

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení) [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1), [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).

## Základní prvky (jen jádro) modelu bipolárního tranzistoru (jádro modelu je dáno proudy $i_1$ až $i_9$, toto jádro je společné všem hlavním programům typu SPICE)

<div style="display:flex;gap:12px;align-items:flex-end;justify-content:space-between"><figure style="flex:0 1 40%;min-width:0;margin:0"><img src="magistr/B2M31IASA/img/bjt_jadro_only.png" alt="" style="width:100%"><figcaption style="text-align:center;font-size:.9em"><em>Jen jádro ($i_1$–$i_9$), tranzistor NPN</em></figcaption></figure><figure style="flex:0 1 56%;min-width:0;margin:0"><img src="magistr/B2M31IASA/img/bjt_jadro.png" alt="" style="width:100%"><figcaption style="text-align:center;font-size:.9em"><em>Celý model (BJT6.pdf, s. 2)</em></figcaption></figure></div>

*Model BJT – jádro, kvazisaturační a substrátová část* ([[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2) (vlevo jen jádro, překresleno))

| Proud | Prvek | Popis |
|---|---|---|
| $i_1$ | dioda b–e | přechod báze-emitor, $i_1 = \frac{i_f}{\beta_F} + i_e$ [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $i_2$ | dioda b–c | přechod báze-kolektor, $i_2 = \frac{i_r}{\beta_R} + i_c$ [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $i_3$ | řízený zdroj c–e | **hlavní zdroj** (zesílení), $i_3 = k_i k_v (i_f - i_r)$ [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $i_4$ | odpor $r_b$ (B–b) | bázový odpor, závisí na proudu báze [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16) |
| $i_5$ | odpor $r_C$ (C–c) | sériový odpor kolektoru [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2) |
| $i_6$ | odpor $r_E$ (E–e) | sériový odpor emitoru [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2) |
| $i_7$ | kapacita b–e | bariérová + difúzní kapacita přechodu B-E [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32) |
| $i_8$ | kapacita b–c | vnitřní část kapacity B-C (podíl $X_{CJC}$) [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32) |
| $i_9$ | kapacita B–c | vnější část kapacity B-C ($1 - X_{CJC}$) [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32) |

Nakreslené jádro je pro tranzistor **NPN** (diody mají anodu na bázi). U PNP jsou obě diody i směr zdroje $i_3$ obrácené (na slidu naznačeno vedle diod). Kvazisaturační část ($i_{12}$–$i_{14}$) a substrátová část ($i_{10}$, $i_{11}$) jsou doplňky, které jádro rozšiřují [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2).

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8), [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16), [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Základní vztah pro proud hlavním řízeným proudovým zdrojem modelu

$$
\boldsymbol{i_3 = k_i\,k_v\,(i_f - i_r)}
$$

[[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8)

Proud hlavního zdroje je **rozdíl dopředného $i_f$ a zpětného $i_r$ proudu**, upravený dvěma korekčními činiteli $k_i$ a $k_v$ [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8).

| Veličina | Vzorec | Význam |
|---|---|---|
| $i_f$ | $\boldsymbol{I_S\left(e^{\frac{v_{\mathrm{be}}}{n_F v_T}} - 1\right)}$ | dopředný proud (řízen $v_{\mathrm{be}}$) [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6) |
| $i_r$ | $\ldots$ | zpětný proud (řízen $v_{\mathrm{bc}}$); vzorec není v prezentaci [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $k_i$ | $\dfrac{2}{1 + \left[1 + 4\left(\frac{i_f}{I_{KF}} + \frac{i_r}{I_{KR}}\right)\right]^{n_K}}$ | pokles zesílení při velkých proudech; při malých $k_i \approx 1$ [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7) |
| $k_v$ | $1 - \frac{v_{\mathrm{be}}}{V_{AR}} - \frac{v_{\mathrm{bc}}}{V_{AF}}$ | sklon výstupních charakteristik (Earlyho jev) [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7) |
| $I_S$ |  | saturační proud [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6) |
| $n_F$, $n_R$ |  | emisní koeficienty (dopředný, zpětný) [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6) |
| $v_T$ | $kT/q$ | teplotní napětí ($\approx 26$ mV) *[vlastní výpočet]* |
| $I_{KF}$, $I_{KR}$ |  | zlomové proudy („knee“) – začátek vysoké injekce [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=3), [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7) |
| $n_K$ |  | exponent poklesu zesílení ($\approx 0{,}5$) [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7), [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10), [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1) |
| $V_{AF}$, $V_{AR}$ |  | Earlyho napětí (dopředné, zpětné) [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7) |
| $i_1$ | $\frac{i_f}{\beta_F} + i_e$ | proud diodou b–e (jádro) [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $i_2$ | $\frac{i_r}{\beta_R} + i_c$ | proud diodou b–c (jádro) [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $i_e$ | $I_{SE}\left(e^{\frac{v_{\mathrm{be}}}{n_E v_T}} - 1\right)$ | svodový (rekombinační) proud přechodu b–e [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6) |
| $i_c$ | $\ldots$ | svodový proud přechodu b–c; vzorec není v prezentaci [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |
| $\beta_F$, $\beta_R$ |  | ideální proudové zesílení (dopředné, zpětné) [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=3), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8) |

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=3), [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8), [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Mechanismus poklesu zesílení bipolárního tranzistoru při malém proudu kolektorem (stačí vyložit pojem „svodový“ (leakage) proud)

**Co je svodový (leakage) proud:** neideální složka proudu báze, kterou tvoří **rekombinace nosičů v přechodu báze-emitor** (v jeho vyprázdněné oblasti a na povrchu). Tyto nosiče zaniknou dřív, než by prošly bází do kolektoru – proud báze tedy teče, ale kolektorový proud nepřibude. V Gummel–Poonově modelu ho popisují parametry $I_{SE}$ („B–E leakage saturation current“) a $n_E$ („B–E leakage emission coefficient“, výchozí hodnota 1,5) [[67, s. 5]](https://www-physics.lbl.gov/~spieler/Heidelberg_Notes_2001/pdf/V_Amplifying_Devices_and_Microelectronics.pdf#page=5), [[38, s. 301]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=11), [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), *[mimo podklady předmětu]*.

**Proud báze má dvě složky** (dioda $i_1$ jádra): $i_B = \underbrace{i_f/\beta_F}_{\text{užitečná}} + \underbrace{i_e}_{\text{svodová}}$ [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8).

- $i_f/\beta_F$ – ideální část proudu báze, odpovídá kolektorovému proudu ($i_C \approx i_f$, při malém proudu je $k_i \approx k_v \approx 1$, $i_r \approx 0$), tedy $i_f/\beta_F = i_C/\beta_F$ [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12).
- $i_e = I_{SE}\left(e^{\frac{v_{\mathrm{be}}}{n_E v_T}} - 1\right)$ – svodový proud přechodu b–e (**není** to emitorový proud) [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6).

$$
\beta = \frac{i_C}{i_B} = \frac{i_f}{i_f/\beta_F + i_e} = \frac{\beta_F}{1 + \dfrac{i_e}{i_f/\beta_F}}
$$

*[vlastní výpočet podle* [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8)*]*

**Odvození z čísel v prezentaci** ([[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9); poslední dva sloupce dopočítány):

| $v_{\mathrm{be}}$ | $i_f/\beta_F$ | $i_e$ | $i_e/(i_f/\beta_F)$ | $\beta/\beta_F$ |
|---|---|---|---|---|
| 0,4 V | 52,7 pA | 230 pA | 4,36 | **0,19** [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9), *[vlastní výpočet]* |
| 0,5 V | 2,53 nA | 1,59 nA | 0,63 | 0,61 [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9), *[vlastní výpočet]* |
| 0,6 V | 121 nA | 11,0 nA | 0,091 | 0,92 [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9), *[vlastní výpočet]* |
| 0,7 V | 5,80 $\mu$A | 76,2 nA | 0,013 | 0,99 [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9), *[vlastní výpočet]* |
| 0,8 V | 278 $\mu$A | 527 nA | 0,0019 | **1,00** [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9), *[vlastní výpočet]* |

- Na každých 0,1 V vzroste $i_f/\beta_F$ asi $48\times$ ($n_F \approx 1$), ale $i_e$ jen asi $7\times$ $\Rightarrow$ $n_E = \frac{0{,}1}{v_T \ln 6{,}9} \approx 2$. Svod roste pomaleji *[vlastní výpočet podle* [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9)*]*.
- **Malý proud** ($v_{\mathrm{be}} = 0{,}4$ V): svod tvoří většinu proudu báze $\Rightarrow$ zesílení klesne asi na $\frac15 \beta_F$ *[vlastní výpočet podle* [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9)*]*.
- **Velký proud** ($v_{\mathrm{be}} = 0{,}8$ V): svod je zanedbatelný $\Rightarrow$ $\beta \approx \beta_F$ *[vlastní výpočet podle* [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9)*]*.

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[18, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=8), [[18, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12)
- [38] HU, C. *Bipolar Transistor*: [[38, s. 301]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=11)
- [67] SPIELER, H. *Radiation Detectors and Signal Processing – V. Amplifying Devices and Microelectronics*: [[67, s. 5]](https://www-physics.lbl.gov/~spieler/Heidelberg_Notes_2001/pdf/V_Amplifying_Devices_and_Microelectronics.pdf#page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Mechanismus poklesu zesílení bipolárního tranzistoru při velkém proudu kolektorem (znát obrázek „<u>Závislost logaritmu bázového a kolektotvého proudu…</u>“, stačí znát jen přibližné číselné hodnoty pro směrnice (1 a $\frac{1}{2}$))

> **Odpověď:** Při velkém proudu kolektoru (nad zlomovým proudem $I_{KF}$) nastává **vysoká injekce** – v bázi je tolik injektovaných nosičů jako příměsí. Kolektorový proud pak roste s napětím $v_{\mathrm{BE}}$ pomaleji: v grafu (obrázek níže) se směrnice $\ln i_C$ zlomí z **1 na $\frac12$**, kdežto bázový proud roste dál se směrnicí 1. Přímky $\ln i_C$ a $\ln i_B$ se sbližují, a protože jejich vzdálenost je $\ln\beta$, **zesílení $\beta = i_C/i_B$ klesá** [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12), [[38, s. 296]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=6), [[38, s. 301]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=11), [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1).

![Závislost logaritmu bázového a kolektorového proudu na v_BE/v_T ([[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10))](magistr/B2M31IASA/img/bjt_lnIB_lnIC.png)
*Závislost logaritmu bázového a kolektorového proudu na $v_{\mathrm{BE}}/v_T$ ([[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10))*

Graf ukazuje logaritmus bázového a kolektorového proudu v závislosti na $v_{\mathrm{BE}}/v_T$. Exponenciála $e^{v_{\mathrm{BE}}/(n v_T)}$ je v něm přímka se směrnicí $1/n$ ($n$ = emisní koeficient složky proudu, která právě převládá), a svislá vzdálenost přímek $i_C$ a $i_B$ odpovídá $\ln\beta$ [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10).

| Proud | Směrnice $i_C$ | Směrnice $i_B$ | $\beta$ | Proč |
|---|---|---|---|---|
| malý | $1/n_F \approx 1$ | $1/n_E \approx \frac12$ | klesá | v $i_B$ převládá svodový proud $i_e$ [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10), [[18, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=13) |
| střední | $1/n_F \approx 1$ | $1/n_F \approx 1$ | $\beta_F$ (konst.) | přímky rovnoběžné [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10), [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11) |
| velký (nad $I_{KF}$) | $(1-n_K)/n_F \approx \frac12$ | $1/n_F \approx 1$ | klesá | vysoká injekce – $i_C$ roste pomaleji [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12), [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1) |

**Animace – co se děje v bázi NPN při vysoké injekci** (posuň jezdcem $v_{BE}$):

<iframe src="magistr/B2M31IASA/applety/npn-vysoka-injekce.html" class="applet-frame" title="NPN – vysoká injekce" loading="lazy" style="width:100%;height:530px;border:0;border-radius:8px"></iframe>

Dokud je elektronů v bázi málo, každý přírůstek napětí jde celý na elektrony. Když bázi zaplaví, musí si kvůli neutralitě přitáhnout stejně děr navíc – přírůstek napětí se „dělí“ a $i_C$ ztratí půlku tempa (směrnice ½), $i_B$ roste dál ⇒ β klesá. Počty částic jsou ilustrační [[38, s. 296]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=6), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10), [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12), [[18, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=13)
- [38] HU, C. *Bipolar Transistor*: [[38, s. 296]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=6), [[38, s. 301]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=11)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Závislost zesílení bipolárního tranzistoru na přímém proudu, znát obrázek „<u>Závislost logaritmu proudového zesílení…</u>“, opět stačí jen přibližné číselné hodnoty směrnic, tj. $\frac{1}{2}$ a $-1$)

> **Odpověď:** Graf $\ln\beta$ v závislosti na $\ln i_C$ má tvar „kopce“ (navazuje na 2.3 a 2.4) [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11), [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1):
>
> - **malé $i_C$** – zesílení **roste** se směrnicí $1 - n_F/n_E \approx \boldsymbol{\frac12}$; v proudu báze převládá svodový proud (2.3) [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11), [[18, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=13),
>
> - **střední $i_C$** – zesílení je **konstantní**, maximum $\beta \approx \beta_F$ [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11),
>
> - **velké $i_C$** (nad $I_{KF}$) – zesílení **klesá** se směrnicí $-\frac{n_K}{1-n_K} \approx \boldsymbol{-1}$; vysoká injekce (2.4) [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12).

![Závislost logaritmu proudového zesílení na logaritmu kolektorového proudu ([[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11))](magistr/B2M31IASA/img/bjt_ln_beta.png)
*Závislost logaritmu proudového zesílení na logaritmu kolektorového proudu ([[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11))*

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11), [[18, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=12), [[18, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=13)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ <u>Výstupní charakteristiky tranzistoru</u>, Earlyho napětí, detail počátku (kde charakteristiky začínají?)

> **Odpověď:** Nakreslit výstupní charakteristiky $i_C = f(v_{\mathrm{CE}})$ pro několik $i_B$ (obrázek níže). **Pozor: při $v_{\mathrm{CE}} = 0$ je proud $i_C$ záporný** – charakteristiky nezačínají v nule. **Earlyho napětí** $V_{AF}$ udává **sklon charakteristik v aktivním režimu** – zdroj proudu $i_C \approx \beta_F i_B$ není ideální, proud s $v_{\mathrm{CE}}$ mírně roste. Prodloužené přímky se protnou v bodě $-V_{AF}$ na ose $v_{\mathrm{CE}}$, proto **pro větší $i_C$ je sklon větší** [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14), [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), *[vlastní úvaha]*.

![Výstupní charakteristiky tranzistoru a Earlyho napětí](magistr/B2M31IASA/img/bjt_vystupni_early.png)

*Výstupní charakteristiky tranzistoru a Earlyho napětí* ([[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14))

**Vysvětlení:**

- **Výstupní charakteristiky** $i_C = f(v_{\mathrm{CE}})$ pro různé $i_B$ (parametr): po strmém náběhu (saturace) přejdou do aktivní oblasti, kde $i_C \approx \beta_F i_B$ jen mírně roste s $v_{\mathrm{CE}}$ [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14), *[vlastní úvaha]*.
- **Earlyho napětí $V_{AF}$:** mírný sklon je způsoben modulací šířky báze (s rostoucím $v_{\mathrm{CB}}$ se rozšiřuje ochuzená oblast kolektorového přechodu a efektivní báze se zužuje $\Rightarrow$ $i_C$ roste). Prodloužené přímkové části všech charakteristik se protnou v jednom bodě na záporné ose $v_{\mathrm{CE}}$ v $-V_{AF}$. V modelu činitel $k_v = 1 - \frac{v_{\mathrm{be}}}{V_{AR}} - \frac{v_{\mathrm{bc}}}{V_{AF}}$ [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7), [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14), [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14).
- **Detail počátku:** charakteristiky *nezačínají přesně v nule* – při $v_{\mathrm{CE}} = 0$ jsou oba přechody otevřené a teče záporný (zpětný) kolektorový proud, nulou $i_C$ prochází až při malém kladném $v_{\mathrm{CE}}$ (řádově desítky mV, tzv. offsetové napětí) [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14), *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=7), [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)
- [38] HU, C. *Bipolar Transistor*: [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Závislost bázového odporu na proudu báze (znát obrázek „<u>Proudová závislost bázové rezistance</u>“, tři parametry modelu, složitý vzorec samozřejmě není nutný)

> **Odpověď:** Bázový odpor $r_b$ **klesá s rostoucím proudem báze** – monotónně z hodnoty $r_B$ k minimu $r_{Bm}$ (velký proud), viz obrázek níže. **Pro $i_B = 0$ je odpor konstanta $r_B$** – při kreslení musí graf **začínat na ose $r_b$ v bodě $r_B$**. Průběh popisují **tři parametry** $r_B$, $r_{Bm}$, $I_{rB}$ [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16).

![Proudová závislost bázové rezistance](magistr/B2M31IASA/img/bjt_rb_iB.png)

*Proudová závislost bázové rezistance* ([[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16))

| Parametr | Význam |
|---|---|
| $r_B$ | odpor báze při nulovém (malém) proudu – maximální hodnota [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16) |
| $r_{Bm}$ | minimální odpor báze při velkém proudu – asymptota [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=3), [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16) |
| $I_{rB}$ | proud, při kterém $r_b$ klesne zhruba na průměr $\frac{r_B + r_{Bm}}{2}$ [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16) |

**Proč odpor klesá:** příčinou je *vytlačování proudu k okraji emitoru* (current crowding) – úbytek na bázovém odporu způsobí, že se emitor otevírá hlavně na okrajích u bázového kontaktu, proud teče kratší cestou bází $\Rightarrow$ efektivní odpor je menší *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=3), [[18, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Kvazisaturace tranzistoru (znát obrázek), jaká je fyzikální příčina kvazisaturace?

> **Odpověď:** Při **velkých proudech** $i_C$ (velké $i_B$, červená a fialová křivka v obrázku níže) nepřechází charakteristika ze saturace do aktivní oblasti ostře, ale **pozvolna** – mezi nimi je oblast kvazisaturace. Oblasti zleva doprava [[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20):
>
> - **saturace** – strmý náběh u $v_{\mathrm{CE}} \approx 0$ [[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20),
>
> - **ohmická kvazisaturace** – přibližně lineární úsek (úbytek na odporu epitaxní vrstvy kolektoru) [[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20), *[mimo podklady předmětu]*,
>
> - **neohmická kvazisaturace** – zakřivený úsek (báze se rozšiřuje do kolektoru) [[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20), *[mimo podklady předmětu]*,
>
> - **aktivní oblast** – téměř vodorovný průběh. **Fyzikální příčina:** rozšiřování báze do slabě dotované epitaxní oblasti kolektoru – vnitřní přechod B-C se otevře, i když vnější je ještě uzavřený [[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20), *[vlastní úvaha]*.

![Kvazisaturace – výstupní charakteristiky](magistr/B2M31IASA/img/bjt_kvazisaturace.png)

*Kvazisaturace – výstupní charakteristiky* ([[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20))

- **Definice:** kvazisaturace je zvláštní mód činnosti tranzistoru – *vnitřní* přechod báze-kolektor se **otevírá**, zatímco *vnější* přechod zůstává **uzavřen** [[18, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=19).
- **V modelu:** kvazisaturační část (proud $i_{12}$ v epitaxní oblasti, Kullův model, parametry $r_{C0}$, $\gamma$, $V_0$) [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=21).

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=19), [[18, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20), [[18, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ <u>Závislost průletové doby tranzistoru na přímém proudu</u> (znát obrázek, ne vztahy)

> **Odpověď:** **Průletová doba** $\tau_f$ je průměrná doba, za kterou minoritní nosiče injektované z emitoru **projdou bází do kolektoru**. Určuje, kolik náboje je v bázi uloženo ($q_f = k_ik_v\tau_f\, i_f$, difúzní kapacita), a tím i **rychlost tranzistoru** (mezní kmitočet $f_T \approx 1/(2\pi\tau_f)$). Závislost na přímém proudu (obrázek níže): pro **malé a střední proudy je konstantní** $\tau_f = \tau_F$, pro **velké proudy** (nad $I_{\tau F}$) **prudce roste** – tranzistor je pomalejší [[18, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24), [[18, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=26), [[38, s. 306]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=16), [[38, s. 313]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=23).

![Závislost průletové doby tau_f na přímém proudu i_f](magistr/B2M31IASA/img/bjt_tauf_if.png)

*Závislost průletové doby $\tau_f$ na přímém proudu $i_f$* ([[18, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24))

**Vysvětlení:**

- Při **malých a středních proudech** je průletová doba konstantní $\tau_f = \tau_F$ (ideální průletová doba – parametr modelu) [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24).
- Při **velkých proudech** (nad $\approx I_{\tau F}$) průletová doba **prudce roste** – vysoká injekce a Kirkův jev (rozšíření báze do kolektoru), nosiče musí překonat delší oblast $\Rightarrow$ roste difúzní náboj $q_f$ a klesá mezní kmitočet $f_T$ [[18, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24), [[38, s. 308–310]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=18), [[38, s. 313]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=23).
- V bodě $\ln I_{\tau F}$ je nárůst zhruba o $\tau_F/2$; strmost nárůstu určuje $X_{\tau F}$, závislost na $v_{\mathrm{bc}}$ pak $V_{\tau F}$ [[18, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24).

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24), [[18, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=26)
- [38] HU, C. *Bipolar Transistor*: [[38, s. 306]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=16), [[38, s. 308–310]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=18), [[38, s. 313]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Princip dělení bariérových kapacit bipolárního tranzistoru na vnitřní a vnější (zejména pro kolektorovou kapacitu, vědět proč se kapacity v modelu vlastně dělí, není nutné znát podrobnosti)

> **Odpověď:** Přechod B-C leží zčásti pod emitorem (**vnitřní báze**) a zčásti mimo něj (**vnější báze**), obrázek níže. Proto se kapacita $C_{JC}$ **dělí**: podíl $X_{CJC}$ je za odporem $r_b$, zbytek $(1-X_{CJC})$ před ním (obrázek níže). Bez rozdělení by model nesprávně fungoval na **vysokých kmitočtech** [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32), *[vlastní úvaha]*, *[mimo podklady předmětu]*.

![Schematický řez planárním NPN tranzistorem – vnitřní a vnější báze, rozdělení kapacity B-C (vlastní kresba)](magistr/B2M31IASA/img/bjt_rez.png)

*Schematický řez planárním NPN tranzistorem – vnitřní a vnější báze, rozdělení kapacity B-C (vlastní kresba)* (vlastní řez; dělení kapacity podle: [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32))

![Výřez náhradního modelu: vnitřní kapacita i_8 a vnější kapacita i_9 (barvy odpovídají řezu)](magistr/B2M31IASA/img/bjt_kap_bc.png)

*Výřez náhradního modelu: vnitřní kapacita $i_8$ a vnější kapacita $i_9$ (barvy odpovídají řezu)* (překresleno podle: [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2); [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32))

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2), [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Modelování zpoždění mikrovlnných tranzistorů, Besselova funkce (jen vědět, že se touto funkcí zpoždění aproximuje)

**Vysvětlení:**

- U mikrovlnných obvodů se ukázalo, že **změřený fázový posun** kolektorového proudu je *větší*, než předpovídá model se soustředěnými (difúzními a bariérovými) kapacitami [[18, s. 36]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=36).
- Na velmi vysokých kmitočtech se báze chová jako obvod s *rozprostřenými* parametry (krátké přenosové vedení) – rigorózní parciální diferenciální rovnice by ale model neúměrně zkomplikovaly [[18, s. 38]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=38).
- Proto se zpoždění **modeluje pomocí Besselovy funkce** [[18, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=39), [[18, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=40).

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 36]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=36), [[18, s. 38]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=38), [[18, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=39), [[18, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Teplotní závislost proudového zesilovacího činitele bipolárního tranzistoru

> **Odpověď:** Proudové zesílení **s teplotou roste** podle mocninného vztahu s novým parametrem $X_{TB}$ (teplotní exponent zesílení): $\beta_F' = \beta_F\left(\frac{T'}{T}\right)^{X_{TB}}$, stejně $\beta_R$. Přepočítají se i saturační proudy svodových složek $I_{SE}$, $I_{SC}$. Ostatní teplotní závislosti ($I_S$, $\phi_0$, $C_{J0}$, parametr $X_{TI}$, $E_g$) jsou **stejné jako u diody** (otázka 1.7) [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44), *[vlastní úvaha]*.

| Parametr | Teplotní přepočet | Význam | S rostoucí $T$ |
|---|---|---|---|
| $\beta_F$ | $\beta_F' = \beta_F\left(\frac{T'}{T}\right)^{X_{TB}}$ | dopředné zesílení | roste (pro $X_{TB} > 0$) [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44) |
| $\beta_R$ | $\beta_R' = \beta_R\left(\frac{T'}{T}\right)^{X_{TB}}$ | zpětné zesílení | roste (pro $X_{TB} > 0$) [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44) |
| $I_{SE}$ | $I_{SE}' = I_{SE}\,\dfrac{(I_S'/I_S)^{1/n_E}}{(T'/T)^{X_{TB}}}$ | svodový proud B-E | roste [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44) |
| $I_{SC}$ | $I_{SC}' = I_{SC}\,\dfrac{(I_S'/I_S)^{1/n_C}}{(T'/T)^{X_{TB}}}$ | svodový proud B-C | roste [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44) |
| $I_S$ | jako u diody (1.7) | saturační proud | roste [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44), [[60, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=23) |
| $\phi_0$ | jako u diody (1.7) | difúzní napětí | klesá [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44), [[60, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=23) |
| $C_{J0}$ | jako u diody (1.7) | kapacita při 0 V | roste [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44), [[60, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=23) |

$T$ je jmenovitá teplota, $T'$ nová teplota [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44).

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 44]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=44)
- [60] *Model polovodičové diody*: [[60, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## <del>Šumový model bipolárního tranzistoru (znát jen typy šumu, ne náhradní obvod)</del>

> Podle zadavatele v testu nebude; doplněno pro úplnost [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).

| Zdroj šumu | Typ šumu | Spektrální hustota |
|---|---|---|
| kolektorový proud | **výstřelový** | $2qi_C$ [[18, s. 46]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=46) |
| bázový proud | **výstřelový + blikavý + iontový** (iontový, burst, nebývá naprogramován) | $2qi_B + k_F\dfrac{i_B^{a_F}}{f} + k_B\dfrac{i_B^{a_B}}{1+(f/f_B)^2}$ [[18, s. 48]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=48) |
| odpory $r_b$, $r_C$, $r_E$ | **tepelný** | $4kT/r$ [[18, s. 45]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=45), [[60, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=28) |

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 45]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=45), [[18, s. 46]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=46), [[18, s. 48]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=48)
- [60] *Model polovodičové diody*: [[60, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=28)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

