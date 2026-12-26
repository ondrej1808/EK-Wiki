# 2 Model bipolárního tranzistoru

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení).

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=1" target="_blank" rel="noopener">BJT6.pdf</a></small></p>

## Základní prvky (jen jádro) modelu bipolárního tranzistoru (jádro modelu je dáno proudy $i_1$ až $i_9$, toto jádro je společné všem hlavním programům typu SPICE)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=2" target="_blank" rel="noopener">BJT6.pdf, s. 2</a></small></p>

<div style="display:flex;gap:12px;align-items:flex-end;justify-content:space-between"><figure style="flex:0 1 40%;min-width:0;margin:0"><img src="magistr/B2M31IASA/img/bjt_jadro_only.png" alt="" style="width:100%"><figcaption style="text-align:center;font-size:.9em"><em>Jen jádro ($i_1$–$i_9$), tranzistor NPN</em></figcaption></figure><figure style="flex:0 1 56%;min-width:0;margin:0"><img src="magistr/B2M31IASA/img/bjt_jadro.png" alt="" style="width:100%"><figcaption style="text-align:center;font-size:.9em"><em>Celý model (BJT6.pdf, s. 2)</em></figcaption></figure></div>

*Zdroj: [BJT6.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2) (vlevo jen jádro, překresleno)*

*Model BJT – jádro, kvazisaturační a substrátová část*

| Proud | Prvek | Popis |
|---|---|---|
| $i_1$ | dioda b–e | přechod báze-emitor, $i_1 = \frac{i_f}{\beta_F} + i_e$ |
| $i_2$ | dioda b–c | přechod báze-kolektor, $i_2 = \frac{i_r}{\beta_R} + i_c$ |
| $i_3$ | řízený zdroj c–e | **hlavní zdroj** (zesílení), $i_3 = k_i k_v (i_f - i_r)$ |
| $i_4$ | odpor $r_b$ (B–b) | bázový odpor, závisí na proudu báze |
| $i_5$ | odpor $r_C$ (C–c) | sériový odpor kolektoru |
| $i_6$ | odpor $r_E$ (E–e) | sériový odpor emitoru |
| $i_7$ | kapacita b–e | bariérová + difúzní kapacita přechodu B-E |
| $i_8$ | kapacita b–c | vnitřní část kapacity B-C (podíl $X_{CJC}$) |
| $i_9$ | kapacita B–c | vnější část kapacity B-C ($1 - X_{CJC}$) |

Nakreslené jádro je pro tranzistor **NPN** (diody mají anodu na bázi). U PNP jsou obě diody i směr zdroje $i_3$ obrácené (na slidu naznačeno vedle diod). Kvazisaturační část ($i_{12}$–$i_{14}$) a substrátová část ($i_{10}$, $i_{11}$) jsou doplňky, které jádro rozšiřují.

## Základní vztah pro proud hlavním řízeným proudovým zdrojem modelu

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=6" target="_blank" rel="noopener">BJT6.pdf, s. 6–8</a></small></p>

$$
\boldsymbol{i_3 = k_i\,k_v\,(i_f - i_r)}
$$

Proud hlavního zdroje je **rozdíl dopředného $i_f$ a zpětného $i_r$ proudu**, upravený dvěma korekčními činiteli $k_i$ a $k_v$.

| Veličina | Vzorec | Význam |
|---|---|---|
| $i_f$ | $\boldsymbol{I_S\left(e^{\frac{v_{\mathrm{be}}}{n_F v_T}} - 1\right)}$ | dopředný proud (řízen $v_{\mathrm{be}}$) |
| $i_r$ | $\ldots$ | zpětný proud (řízen $v_{\mathrm{bc}}$); vzorec není v prezentaci |
| $k_i$ | $\dfrac{2}{1 + \left[1 + 4\left(\frac{i_f}{I_{KF}} + \frac{i_r}{I_{KR}}\right)\right]^{n_K}}$ | pokles zesílení při velkých proudech; při malých $k_i \approx 1$ |
| $k_v$ | $1 - \frac{v_{\mathrm{be}}}{V_{AR}} - \frac{v_{\mathrm{bc}}}{V_{AF}}$ | sklon výstupních charakteristik (Earlyho jev) |
| $I_S$ |  | saturační proud |
| $n_F$, $n_R$ |  | emisní koeficienty (dopředný, zpětný) |
| $v_T$ | $kT/q$ | teplotní napětí ($\approx 26$ mV) |
| $I_{KF}$, $I_{KR}$ |  | zlomové proudy („knee“) – začátek vysoké injekce |
| $n_K$ |  | exponent poklesu zesílení ($\approx 0{,}5$) |
| $V_{AF}$, $V_{AR}$ |  | Earlyho napětí (dopředné, zpětné) |
| $i_1$ | $\frac{i_f}{\beta_F} + i_e$ | proud diodou b–e (jádro) |
| $i_2$ | $\frac{i_r}{\beta_R} + i_c$ | proud diodou b–c (jádro) |
| $i_e$ | $I_{SE}\left(e^{\frac{v_{\mathrm{be}}}{n_E v_T}} - 1\right)$ | svodový (rekombinační) proud přechodu b–e |
| $i_c$ | $\ldots$ | svodový proud přechodu b–c; vzorec není v prezentaci |
| $\beta_F$, $\beta_R$ |  | ideální proudové zesílení (dopředné, zpětné) |

## Mechanismus poklesu zesílení bipolárního tranzistoru při malém proudu kolektorem (stačí vyložit pojem „svodový“ (leakage) proud)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=9" target="_blank" rel="noopener">BJT6.pdf, s. 9, 13</a></small></p>

**Co je svodový (leakage) proud:** neideální složka proudu báze, kterou tvoří **rekombinace nosičů v přechodu báze-emitor** (v jeho vyprázdněné oblasti a na povrchu). Tyto nosiče zaniknou dřív, než by prošly bází do kolektoru – proud báze tedy teče, ale kolektorový proud nepřibude. V Gummel–Poonově modelu ho popisují parametry $I_{SE}$ („B–E leakage saturation current“) a $n_E$ („B–E leakage emission coefficient“, výchozí hodnota 1,5).

*Zdroje:* [Wikipedia – Gummel–Poon model](https://en.wikipedia.org/wiki/Gummel%E2%80%93Poon_model) (tabulka parametrů ISE, NE); [H. Spieler (LBNL) – Amplifying Devices, s. 5](https://www-physics.lbl.gov/~spieler/Heidelberg_Notes_2001/pdf/V_Amplifying_Devices_and_Microelectronics.pdf#page=5) (pokles zesílení při malém proudu = rekombinace ve vyprázdněné oblasti přechodu B-E).

**Proud báze má dvě složky** (dioda $i_1$ jádra): $i_B = \underbrace{i_f/\beta_F}_{\text{užitečná}} + \underbrace{i_e}_{\text{svodová}}$.

- $i_f/\beta_F$ – ideální část proudu báze, odpovídá kolektorovému proudu ($i_C \approx i_f$, při malém proudu je $k_i \approx k_v \approx 1$, $i_r \approx 0$), tedy $i_f/\beta_F = i_C/\beta_F$.
- $i_e = I_{SE}\left(e^{\frac{v_{\mathrm{be}}}{n_E v_T}} - 1\right)$ – svodový proud přechodu b–e (**není** to emitorový proud).

$$
\beta = \frac{i_C}{i_B} = \frac{i_f}{i_f/\beta_F + i_e} = \frac{\beta_F}{1 + \dfrac{i_e}{i_f/\beta_F}}
$$

**Odvození z čísel v prezentaci** ([BJT6.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=9); poslední dva sloupce dopočítány):

| $v_{\mathrm{be}}$ | $i_f/\beta_F$ | $i_e$ | $i_e/(i_f/\beta_F)$ | $\beta/\beta_F$ |
|---|---|---|---|---|
| 0,4 V | 52,7 pA | 230 pA | 4,36 | **0,19** |
| 0,5 V | 2,53 nA | 1,59 nA | 0,63 | 0,61 |
| 0,6 V | 121 nA | 11,0 nA | 0,091 | 0,92 |
| 0,7 V | 5,80 $\mu$A | 76,2 nA | 0,013 | 0,99 |
| 0,8 V | 278 $\mu$A | 527 nA | 0,0019 | **1,00** |

- Na každých 0,1 V vzroste $i_f/\beta_F$ asi $48\times$ ($n_F \approx 1$), ale $i_e$ jen asi $7\times$ $\Rightarrow$ $n_E = \frac{0{,}1}{v_T \ln 6{,}9} \approx 2$. Svod roste pomaleji.
- **Malý proud** ($v_{\mathrm{be}} = 0{,}4$ V): svod tvoří většinu proudu báze $\Rightarrow$ zesílení klesne asi na $\frac15 \beta_F$.
- **Velký proud** ($v_{\mathrm{be}} = 0{,}8$ V): svod je zanedbatelný $\Rightarrow$ $\beta \approx \beta_F$.

## ⭐ Mechanismus poklesu zesílení bipolárního tranzistoru při velkém proudu kolektorem (znát obrázek „<u>Závislost logaritmu bázového a kolektotvého proudu…</u>“, stačí znát jen přibližné číselné hodnoty pro směrnice (1 a $\frac{1}{2}$))

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=10" target="_blank" rel="noopener">BJT6.pdf, s. 10, 12</a></small></p>

> **Odpověď:** Při velkém proudu kolektoru (nad zlomovým proudem $I_{KF}$) nastává **vysoká injekce** – v bázi je tolik injektovaných nosičů jako příměsí. Kolektorový proud pak roste s napětím $v_{\mathrm{BE}}$ pomaleji: v grafu (obrázek níže) se směrnice $\ln i_C$ zlomí z **1 na $\frac12$**, kdežto bázový proud roste dál se směrnicí 1. Přímky $\ln i_C$ a $\ln i_B$ se sbližují, a protože jejich vzdálenost je $\ln\beta$, **zesílení $\beta = i_C/i_B$ klesá**.

![Závislost logaritmu bázového a kolektorového proudu na v_BE/v_T ([BJT6.pdf, s. 10](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10))](magistr/B2M31IASA/img/bjt_lnIB_lnIC.png)
*Závislost logaritmu bázového a kolektorového proudu na $v_{\mathrm{BE}}/v_T$ ([BJT6.pdf, s. 10](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=10))*

Graf ukazuje logaritmus bázového a kolektorového proudu v závislosti na $v_{\mathrm{BE}}/v_T$. Exponenciála $e^{v_{\mathrm{BE}}/(n v_T)}$ je v něm přímka se směrnicí $1/n$ ($n$ = emisní koeficient složky proudu, která právě převládá), a svislá vzdálenost přímek $i_C$ a $i_B$ odpovídá $\ln\beta$.

| Proud | Směrnice $i_C$ | Směrnice $i_B$ | $\beta$ | Proč |
|---|---|---|---|---|
| malý | $1/n_F \approx 1$ | $1/n_E \approx \frac12$ | klesá | v $i_B$ převládá svodový proud $i_e$ |
| střední | $1/n_F \approx 1$ | $1/n_F \approx 1$ | $\beta_F$ (konst.) | přímky rovnoběžné |
| velký (nad $I_{KF}$) | $(1-n_K)/n_F \approx \frac12$ | $1/n_F \approx 1$ | klesá | vysoká injekce – $i_C$ roste pomaleji |

**Animace – co se děje v bázi NPN při vysoké injekci** (posuň jezdcem $v_{BE}$):

<iframe src="magistr/B2M31IASA/applety/npn-vysoka-injekce.html" class="applet-frame" title="NPN – vysoká injekce" loading="lazy" style="width:100%;height:530px;border:0;border-radius:8px"></iframe>

Dokud je elektronů v bázi málo, každý přírůstek napětí jde celý na elektrony. Když bázi zaplaví, musí si kvůli neutralitě přitáhnout stejně děr navíc – přírůstek napětí se „dělí“ a $i_C$ ztratí půlku tempa (směrnice ½), $i_B$ roste dál ⇒ β klesá. Počty částic jsou ilustrační.

## ⭐ Závislost zesílení bipolárního tranzistoru na přímém proudu, znát obrázek „<u>Závislost logaritmu proudového zesílení…</u>“, opět stačí jen přibližné číselné hodnoty směrnic, tj. $\frac{1}{2}$ a $-1$)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=11" target="_blank" rel="noopener">BJT6.pdf, s. 11</a></small></p>

> **Odpověď:** Graf $\ln\beta$ v závislosti na $\ln i_C$ má tvar „kopce“ (navazuje na 2.3 a 2.4):
>
> - **malé $i_C$** – zesílení **roste** se směrnicí $1 - n_F/n_E \approx \boldsymbol{\frac12}$; v proudu báze převládá svodový proud (2.3),
>
> - **střední $i_C$** – zesílení je **konstantní**, maximum $\beta \approx \beta_F$,
>
> - **velké $i_C$** (nad $I_{KF}$) – zesílení **klesá** se směrnicí $-\frac{n_K}{1-n_K} \approx \boldsymbol{-1}$; vysoká injekce (2.4).

![Závislost logaritmu proudového zesílení na logaritmu kolektorového proudu ([BJT6.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11))](magistr/B2M31IASA/img/bjt_ln_beta.png)
*Závislost logaritmu proudového zesílení na logaritmu kolektorového proudu ([BJT6.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=11))*

## ⭐ <u>Výstupní charakteristiky tranzistoru</u>, Earlyho napětí, detail počátku (kde charakteristiky začínají?)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=14" target="_blank" rel="noopener">BJT6.pdf, s. 14</a></small></p>

> **Odpověď:** Nakreslit výstupní charakteristiky $i_C = f(v_{\mathrm{CE}})$ pro několik $i_B$ (obrázek níže). **Pozor: při $v_{\mathrm{CE}} = 0$ je proud $i_C$ záporný** – charakteristiky nezačínají v nule. **Earlyho napětí** $V_{AF}$ udává **sklon charakteristik v aktivním režimu** – zdroj proudu $i_C \approx \beta_F i_B$ není ideální, proud s $v_{\mathrm{CE}}$ mírně roste. Prodloužené přímky se protnou v bodě $-V_{AF}$ na ose $v_{\mathrm{CE}}$, proto **pro větší $i_C$ je sklon větší**.

![Výstupní charakteristiky tranzistoru a Earlyho napětí](magistr/B2M31IASA/img/bjt_vystupni_early.png)

*Zdroj: [BJT6.pdf, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)*

*Výstupní charakteristiky tranzistoru a Earlyho napětí*

**Vysvětlení:**

- **Výstupní charakteristiky** $i_C = f(v_{\mathrm{CE}})$ pro různé $i_B$ (parametr): po strmém náběhu (saturace) přejdou do aktivní oblasti, kde $i_C \approx \beta_F i_B$ jen mírně roste s $v_{\mathrm{CE}}$.
- **Earlyho napětí $V_{AF}$:** mírný sklon je způsoben modulací šířky báze (s rostoucím $v_{\mathrm{CB}}$ se rozšiřuje ochuzená oblast kolektorového přechodu a efektivní báze se zužuje $\Rightarrow$ $i_C$ roste). Prodloužené přímkové části všech charakteristik se protnou v jednom bodě na záporné ose $v_{\mathrm{CE}}$ v $-V_{AF}$. V modelu činitel $k_v = 1 - \frac{v_{\mathrm{be}}}{V_{AR}} - \frac{v_{\mathrm{bc}}}{V_{AF}}$.
- **Detail počátku:** charakteristiky *nezačínají přesně v nule* – při $v_{\mathrm{CE}} = 0$ jsou oba přechody otevřené a teče záporný (zpětný) kolektorový proud, nulou $i_C$ prochází až při malém kladném $v_{\mathrm{CE}}$ (řádově desítky mV, tzv. offsetové napětí).

## ⭐ Závislost bázového odporu na proudu báze (znát obrázek „<u>Proudová závislost bázové rezistance</u>“, tři parametry modelu, složitý vzorec samozřejmě není nutný)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=15" target="_blank" rel="noopener">BJT6.pdf, s. 15–18</a></small></p>

> **Odpověď:** Bázový odpor $r_b$ **klesá s rostoucím proudem báze** – monotónně z hodnoty $r_B$ k minimu $r_{Bm}$ (velký proud), viz obrázek níže. **Pro $i_B = 0$ je odpor konstanta $r_B$** – při kreslení musí graf **začínat na ose $r_b$ v bodě $r_B$**. Průběh popisují **tři parametry** $r_B$, $r_{Bm}$, $I_{rB}$.

![Proudová závislost bázové rezistance](magistr/B2M31IASA/img/bjt_rb_iB.png)

*Zdroj: [BJT6.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=16)*

*Proudová závislost bázové rezistance*

| Parametr | Význam |
|---|---|
| $r_B$ | odpor báze při nulovém (malém) proudu – maximální hodnota |
| $r_{Bm}$ | minimální odpor báze při velkém proudu – asymptota |
| $I_{rB}$ | proud, při kterém $r_b$ klesne zhruba na průměr $\frac{r_B + r_{Bm}}{2}$ |

**Proč odpor klesá:** příčinou je *vytlačování proudu k okraji emitoru* (current crowding) – úbytek na bázovém odporu způsobí, že se emitor otevírá hlavně na okrajích u bázového kontaktu, proud teče kratší cestou bází $\Rightarrow$ efektivní odpor je menší.

## Kvazisaturace tranzistoru (znát obrázek), jaká je fyzikální příčina kvazisaturace?

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=19" target="_blank" rel="noopener">BJT6.pdf, s. 19–21</a></small></p>

> **Odpověď:** Při **velkých proudech** $i_C$ (velké $i_B$, červená a fialová křivka v obrázku níže) nepřechází charakteristika ze saturace do aktivní oblasti ostře, ale **pozvolna** – mezi nimi je oblast kvazisaturace. Oblasti zleva doprava:
>
> - **saturace** – strmý náběh u $v_{\mathrm{CE}} \approx 0$,
>
> - **ohmická kvazisaturace** – přibližně lineární úsek (úbytek na odporu epitaxní vrstvy kolektoru),
>
> - **neohmická kvazisaturace** – zakřivený úsek (báze se rozšiřuje do kolektoru),
>
> - **aktivní oblast** – téměř vodorovný průběh. **Fyzikální příčina:** rozšiřování báze do slabě dotované epitaxní oblasti kolektoru – vnitřní přechod B-C se otevře, i když vnější je ještě uzavřený.

![Kvazisaturace – výstupní charakteristiky](magistr/B2M31IASA/img/bjt_kvazisaturace.png)

*Zdroj: [BJT6.pdf, s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=20)*

*Kvazisaturace – výstupní charakteristiky*

- **Definice:** kvazisaturace je zvláštní mód činnosti tranzistoru – *vnitřní* přechod báze-kolektor se **otevírá**, zatímco *vnější* přechod zůstává **uzavřen**.
- **V modelu:** kvazisaturační část (proud $i_{12}$ v epitaxní oblasti, Kullův model, parametry $r_{C0}$, $\gamma$, $V_0$).

## ⭐ <u>Závislost průletové doby tranzistoru na přímém proudu</u> (znát obrázek, ne vztahy)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=23" target="_blank" rel="noopener">BJT6.pdf, s. 23–24</a></small></p>

> **Odpověď:** **Průletová doba** $\tau_f$ je průměrná doba, za kterou minoritní nosiče injektované z emitoru **projdou bází do kolektoru**. Určuje, kolik náboje je v bázi uloženo ($q_f = \tau_f\, i_f$, difúzní kapacita), a tím i **rychlost tranzistoru** (mezní kmitočet $f_T \approx 1/(2\pi\tau_f)$). Závislost na přímém proudu (obrázek níže): pro **malé a střední proudy je konstantní** $\tau_f = \tau_F$, pro **velké proudy** (nad $I_{\tau F}$) **prudce roste** – tranzistor je pomalejší.

![Závislost průletové doby tau_f na přímém proudu i_f](magistr/B2M31IASA/img/bjt_tauf_if.png)

*Zdroj: [BJT6.pdf, s. 24](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=24)*

*Závislost průletové doby $\tau_f$ na přímém proudu $i_f$*

**Vysvětlení:**

- Při **malých a středních proudech** je průletová doba konstantní $\tau_f = \tau_F$ (ideální průletová doba – parametr modelu).
- Při **velkých proudech** (nad $\approx I_{\tau F}$) průletová doba **prudce roste** – vysoká injekce a Kirkův jev (rozšíření báze do kolektoru), nosiče musí překonat delší oblast $\Rightarrow$ roste difúzní náboj $q_f = \tau_f i_f$ a klesá mezní kmitočet $f_T$.
- V bodě $\ln I_{\tau F}$ je nárůst zhruba o $\tau_F/2$; strmost nárůstu určuje $X_{\tau F}$, závislost na $v_{\mathrm{bc}}$ pak $V_{\tau F}$.

## Princip dělení bariérových kapacit bipolárního tranzistoru na vnitřní a vnější (zejména pro kolektorovou kapacitu, vědět proč se kapacity v modelu vlastně dělí, není nutné znát podrobnosti)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=31" target="_blank" rel="noopener">BJT6.pdf, s. 31–32</a></small></p>

> **Odpověď:** Přechod B-C leží zčásti pod emitorem (**vnitřní báze**) a zčásti mimo něj (**vnější báze**), obrázek níže. Proto se kapacita $C_{JC}$ **dělí**: podíl $X_{CJC}$ je za odporem $r_b$, zbytek $(1-X_{CJC})$ před ním (obrázek níže). Bez rozdělení by model nesprávně fungoval na **vysokých kmitočtech**.

![Schematický řez planárním NPN tranzistorem – vnitřní a vnější báze, rozdělení kapacity B-C (vlastní kresba)](magistr/B2M31IASA/img/bjt_rez.png)

*Vlastní řez; dělení kapacity podle: [BJT6.pdf, s. 32](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32)*

*Schematický řez planárním NPN tranzistorem – vnitřní a vnější báze, rozdělení kapacity B-C (vlastní kresba)*

![Výřez náhradního modelu: vnitřní kapacita i_8 a vnější kapacita i_9 (barvy odpovídají řezu)](magistr/B2M31IASA/img/bjt_kap_bc.png)

*Překresleno podle: [BJT6.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=2); [BJT6.pdf, s. 32](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=32)*

*Výřez náhradního modelu: vnitřní kapacita $i_8$ a vnější kapacita $i_9$ (barvy odpovídají řezu)*

*Zdroje:* [Qucs – Technical documentation, Gummel–Poon model](https://qucs.github.io/tech/node70.html) (kapacita B-C rozdělena na vnější a vnitřní část, parametr XCJC); [US5525818A – Reducing extrinsic base-collector capacitance](https://patents.google.com/patent/US5525818) (vnitřní a vnější báze a jejich podíl na kapacitě B-C).

## Modelování zpoždění mikrovlnných tranzistorů, Besselova funkce (jen vědět, že se touto funkcí zpoždění aproximuje)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=35" target="_blank" rel="noopener">BJT6.pdf, s. 35–40</a></small></p>

**Vysvětlení:**

- U mikrovlnných obvodů se ukázalo, že **změřený fázový posun** kolektorového proudu je *větší*, než předpovídá model se soustředěnými (difúzními a bariérovými) kapacitami.
- Na velmi vysokých kmitočtech se báze chová jako obvod s *rozprostřenými* parametry (krátké přenosové vedení) – rigorózní parciální diferenciální rovnice by ale model neúměrně zkomplikovaly.
- Proto se zpoždění **modeluje pomocí Besselovy funkce**.

## Teplotní závislost proudového zesilovacího činitele bipolárního tranzistoru

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=44" target="_blank" rel="noopener">BJT6.pdf, s. 44</a></small></p>

> **Odpověď:** Proudové zesílení **s teplotou roste** podle mocninného vztahu s novým parametrem $X_{TB}$ (teplotní exponent zesílení): $\beta_F' = \beta_F\left(\frac{T'}{T}\right)^{X_{TB}}$, stejně $\beta_R$. Přepočítají se i saturační proudy svodových složek $I_{SE}$, $I_{SC}$. Ostatní teplotní závislosti ($I_S$, $\phi_0$, $C_{J0}$, parametr $X_{TI}$, $E_g$) jsou **stejné jako u diody** (otázka 1.7).

| Parametr | Teplotní přepočet | Význam | S rostoucí $T$ |
|---|---|---|---|
| $\beta_F$ | $\beta_F' = \beta_F\left(\frac{T'}{T}\right)^{X_{TB}}$ | dopředné zesílení | roste (pro $X_{TB} > 0$) |
| $\beta_R$ | $\beta_R' = \beta_R\left(\frac{T'}{T}\right)^{X_{TB}}$ | zpětné zesílení | roste (pro $X_{TB} > 0$) |
| $I_{SE}$ | $I_{SE}' = I_{SE}\,\dfrac{(I_S'/I_S)^{1/n_E}}{(T'/T)^{X_{TB}}}$ | svodový proud B-E | roste |
| $I_{SC}$ | $I_{SC}' = I_{SC}\,\dfrac{(I_S'/I_S)^{1/n_C}}{(T'/T)^{X_{TB}}}$ | svodový proud B-C | roste |
| $I_S$ | jako u diody (1.7) | saturační proud | roste |
| $\phi_0$ | jako u diody (1.7) | difúzní napětí | klesá |
| $C_{J0}$ | jako u diody (1.7) | kapacita při 0 V | roste |

$T$ je jmenovitá teplota, $T'$ nová teplota.

## <del>Šumový model bipolárního tranzistoru (znát jen typy šumu, ne náhradní obvod)</del>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/BJT6.pdf#page=45" target="_blank" rel="noopener">BJT6.pdf, s. 45–48</a></small></p>

> Podle zadavatele v testu nebude; doplněno pro úplnost.

| Zdroj šumu | Typ šumu | Spektrální hustota |
|---|---|---|
| kolektorový proud | **výstřelový** | $2qi_C$ |
| bázový proud | **výstřelový + blikavý + iontový** (iontový, burst, nebývá naprogramován) | $2qi_B + k_F\dfrac{i_B^{a_F}}{f} + k_B\dfrac{i_B^{a_B}}{1+(f/f_B)^2}$ |
| odpory $r_b$, $r_C$, $r_E$ | **tepelný** | $4kT/r$ |
