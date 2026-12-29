# 14 Translineární princip

## Proč „translineární“

Bipolární tranzistor má $I_C = I_S e^{U_{BE}/U_T}$. Jeho transkonduktance $g_m = \dfrac{dI_C}{dU_{BE}} = \dfrac{I_C}{U_T}$ je **lineární funkcí proudu**. Součin proudů se proto dá udělat součtem napětí (logaritmy) [[47, s. 11]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 13]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 15]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 11]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 13]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 15]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Odvození translineárního principu

![Dvě základní čtyřprvkové smyčky](magistr/B2M31IASA/img/tl_smycka.svg)

*Překresleno podle: [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*

Předpoklady: uzavřená smyčka $N$ přechodů B-E, stejná teplota, všechny vodivé, zanedbané bázové proudy a sériové odpory [[8, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=2), [[8, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=4), [[47, s. 29]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 30]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

1. KVL ve smyčce: $\displaystyle\sum_{CW}U_{BE,i} - \sum_{CCW}U_{BE,j} = 0$ [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3)
2. $U_{BE} = U_T\ln\frac{I}{I_S}$, kde $I_S = J_S A$ ($J_S$ proudová hustota, $A$ plocha emitoru) [[8, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=4), [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7):

$$
U_T\sum_{CW}\ln\frac{I_i}{J_SA_i} = U_T\sum_{CCW}\ln\frac{I_j}{J_SA_j}
$$

3. $U_T$ se zkrátí. Součet logaritmů je logaritmus součinu [[8, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=6):

$$
\prod_{CW}\frac{I_i}{J_SA_i} = \prod_{CCW}\frac{I_j}{J_SA_j}
$$

4. Aby se zkrátilo i $J_S$ (silně závislé na teplotě), musí být **na obou stranách stejný počet přechodů**. $N$ je tedy sudé [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5), [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7).

$$
\boxed{\prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}}
$$

$$
\text{nebo}\quad\prod_{CW}I_i = \lambda\prod_{CCW}I_j
$$

$$
\lambda = \frac{\prod_{CW} A_i}{\prod_{CCW} A_j}
$$

*Zdroj: [[8, s. 5–7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5)*

**Slovně:** v uzavřené smyčce se stejným počtem přechodů po směru a proti směru hodinových ručiček se rovnají součiny proudových hustot v obou směrech. Výsledek **nezávisí na teplotě ani na $I_S$** [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7), [[47, s. 26]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Smyčka se zdrojem napětí $U_x$:** $\prod_{CW} I_i= e^{U_x/U_T}\prod_{CCW} I_j$ (stejné plochy). Teplotní závislost se vrátí, proto má být $U_x$ PTAT. Nesouběh $\Delta U_{BE}$ se chová stejně jako takový zdroj: 1 mV ≈ 3,9 % chyby λ [[8, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=8), [[47, s. 26]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 27]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=2), [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=4), [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5), [[8, s. 5–7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=6), [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7), [[8, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=8), [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 26]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 27]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 29]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 30]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Kvadrátor a dělička

![Translineární kvadrátor/dělička](magistr/B2M31IASA/img/tl_kvadrator.svg)

*Překresleno podle: [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15)*

Smyčka: $U_{BE1}+U_{BE2} = U_{BE3}+U_{BE4}$, takže $I_x\cdot I_x = I_u\cdot I_o$ [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16), [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5):

$$
\boxed{I_o = \frac{I_x^2}{I_u}}
$$

*Zdroj: [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16)*

**Příklad:** $I_x = 200$ µA, $I_u = 100$ µA *[vlastní výpočet]*:

$$
I_o = \frac{200^2}{100} = 400\ \mu\text{A}
$$

Další funkce stejného zapojení *[vlastní výpočet]*, [[47, s. 47]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

- různé proudy do T1 a T2: jednokvadrantová **násobička/dělička** $I_o = \frac{I_xI_y}{I_u}$,
- prohozený vstup a výstup: **odmocnina** $I_o = \sqrt{I_xI_y}$.

**🟡 Simulace s kuličkami.** Jak smyčka přechodů B–E umocní proud na druhou. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=kvadrator" class="applet-frame" title="Kuličky: translineární kvadrátor" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15), [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16)
- [9] *Translineární obvody*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 47]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Dvoukvadrantová násobička: buňka A

![Buňka typu A](magistr/B2M31IASA/img/tl_typ_a.svg)

*Překresleno podle: [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*

Proudy: T1 $I_x(1+x)$, T2 $I_x(1-x)$, T4 $I_y(1+w)$, T3 $I_y(1-w)$; $x, w\in(-1,1)$ jsou modulační činitele [[8, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=11), [[9, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=3), [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4).

1. Smyčka $U_{BE1}-U_{BE4}+U_{BE3}-U_{BE2}=0$ → $I_1I_3 = I_4I_2$ [[8, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=10)
2. $(1+x)(1-w) = (1+w)(1-x)$ [[47, s. 56]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
3. Roznásobení: $1-w+x-xw = 1-x+w-xw$ *[vlastní výpočet]*
4. Zbude $2x = 2w$, tedy $\boxed{w = x}$ *[vlastní výpočet]*
5. Výstup: $I_4-I_3 = 2xI_y$, vstup: $I_1-I_2 = 2xI_x$ [[8, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=11)

$$
G_c = \frac{I_4-I_3}{I_1-I_2} = \frac{I_y}{I_x}
$$

*Zdroj: [[8, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=11)*

Zisk se řídí poměrem dvou klidových proudů a přenos je **přesně lineární pro libovolně velké $x$**. S konečným β je $G_c = (1-\frac1\beta)\frac{I_y}{I_x}$: bázové proudy T3, T4 jsou úměrné vstupním proudům, proto poměr nezkreslí („beta-immune“) [[8, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=12), [[47, s. 56–58]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9), [[8, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=10), [[8, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=11), [[8, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=12)
- [9] *Translineární obvody*: [[9, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=3), [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 56]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 56–58]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Buňka B a Gilbertův zesilovací stupeň

![Buňka typu B](magistr/B2M31IASA/img/tl_typ_b.svg)

*Překresleno podle: [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*

Smyčka od společné báze: $U_{BE1}+U_{BE4} = U_{BE2}+U_{BE3}$ → $(1-x)(1+w) = (1+x)(1-w)$ → opět $w = x$. S konečným β [[8, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=10), *[vlastní výpočet]*:

$$
w = \frac{x}{1+\frac{2}{\beta}\frac{I_y}{I_x}},\qquad G_c = \frac{1-\frac1\beta}{1+\frac2\beta\frac{I_y}{I_x}}\cdot\frac{I_y}{I_x}
$$

*Zdroj: [[8, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=12)*

Pro velké $I_y/I_x$ chyba roste („beta-allergic“). Když se kolektory vnějších tranzistorů správně přičtou k vnitřním, vznikne **Gilbertův zesilovací stupeň** se ziskem [[47, s. 62]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 63]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

$$
G_c = 1+\frac{I_y}{I_x}
$$

*Zdroj: [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14)*

Stupně jdou řadit za sebe a jsou širokopásmové [[47, s. 62]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 64]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

| | A | B |
|---|---|---|
| pořadí přechodů | střídavě CW-CCW-CW-CCW | dvojice CW-CW-CCW-CCW [[8, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=10), [[47, s. 55]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| citlivost na β | malá | velká při velkém $I_y/I_x$ [[47, s. 58]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 62]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| typické použití | zesilovač s proměnným ziskem | násobičky (jen NPN), Gilbertův stupeň [[47, s. 56]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 59]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 63]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9), [[8, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=10), [[8, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=12), [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 55]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 56]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 58]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 59]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 62]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 63]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 64]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Čtyřkvadrantová násobička (Gilbertova buňka)

![Čtyřkvadrantové jádro](magistr/B2M31IASA/img/tl_gilbert.svg)

*Mimo přednášky: Toumazou a kol., kap. 2; přednáška kreslí jednodušší čtyřkvadrantovou násobičku: [[8, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=13)* *[mimo podklady předmětu]*

Vstup $x$ přichází z diod T1, T2 (předzkreslení, buňka A). Druhý vstup $y$ řídí proudy obou párů [[47, s. 69]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

1. Levý pár: $I_{T3}-I_{T4} = x\,I_y(1+y)$ *[vlastní výpočet]*
2. Pravý pár má prohozené báze: $I_{T5}-I_{T6} = -x\,I_y(1-y)$ *[vlastní výpočet]*
3. Součet křížem spojených kolektorů *[vlastní výpočet]*:

$$
I_A - I_B = xI_y(1+y) - xI_y(1-y) = \boxed{2\,x\,y\,I_y}
$$

*Zdroj: [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14)*

Klidové složky i samotné $x$ a $y$ se vyrušily, zůstal součin pro **všechny čtyři kombinace znamének**. Bez předzkreslovacích diod by $x$ bylo nahrazeno $\tanh(U_x/2U_T)$: obvod pak slouží jako směšovač nebo modulátor *[vlastní výpočet]*, *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=13), [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 69]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Další funkce

- **Velikost vektoru** $\sqrt{x^2+y^2}$: z rovnice $I_w^2 = I_x^2+I_y^2$, tj. $(I_w-I_x)(I_w+I_x) = I_y^2$. Pro 300 a 400 µA vyjde 500 µA [[47, s. 47]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 48]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*.
- **Tvarovač sinu:** $\Delta I_o = I\,\dfrac{x(1-x^2)}{1+x^2}$ aproximuje $\sin(\pi x)$ [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16) s chybou nejvýš 2,7 % [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5); vlastní přepočet dává 2,8 % *[vlastní výpočet]*.
- **PTAT buňka:** rozdílné plochy ve smyčce dají $\Delta U_{BE} = U_T\ln\frac{A_2}{A_1}$, viz kapitola 20 [[47, s. 74]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 75]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
- **MOS:** translineární princip platí přesně jen ve **slabé inverzi** (exponenciála). V silné inverzi platí obdoba s odmocninami proudů: $\sum_{CW}\sqrt{\frac{I}{W/L}} = \sum_{CCW}\sqrt{\frac{I}{W/L}}$ [[8, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=17), [[9, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=6), *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16), [[8, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=17)
- [9] *Translineární obvody*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5), [[9, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=6)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 47]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 48]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 74]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 75]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Převodník efektivní hodnoty (RMS)

![Implicitní převodník RMS](magistr/B2M31IASA/img/rms_blok.svg)

*Mimo přednášky: Toumazou a kol., kap. 2, s. 40 (podle zadání [[49, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/SemPrac_IAS.pdf&page=1))* *[mimo podklady předmětu]*

Efektivní hodnota je $U_{ef} = \sqrt{\overline{u^2}}$. **Implicitní** výpočet [[47, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

1. Jádro: $I_o = I_x^2/I_w$, kde $I_x = |u_x|/R_x$ [[47, s. 37]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
2. Filtr: $U_w = R_f\overline{I_o} = R_f\dfrac{\overline{I_x^2}}{I_w}$ ($I_w$ se během průměrování skoro nemění) [[47, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*
3. Zpětná vazba $I_w = U_w/R_w$: $U_w^2 = R_fR_w\overline{I_x^2}$ [[47, s. 41]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*

$$
\boxed{U_w = \frac{\sqrt{R_fR_w}}{R_x}\,U_{x,ef}}
$$

*Vlastní odvození, mimo přednášky: Toumazou a kol., kap. 2* *[vlastní výpočet]* *[mimo podklady předmětu]*

**Proč implicitně:** přímý výpočet $u^2$ má dvojnásobný dynamický rozsah v dB (60 dB na vstupu → 120 dB za kvadrátorem). Implicitní struktura pracuje jen s poměrem $I_x^2/I_w$, který má stejný dynamický rozsah jako vstup [[47, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*.

- **Usměrnění je nutné**, translineární jádro pracuje v jednom kvadrantu. U malých signálů proud klesá k nule a klesá i pásmo [[47, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
- **Činitel výkyvu** $CF = U_m/U_{ef}$: sinus 1,414, trojúhelník 1,732, obdélník 1. Při velkém CF tečou velké špičky a uplatní se emitorové odpory [[47, s. 41]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), *[vlastní výpočet]*.
- **Ustálení:** $U_w^2$ se ustaluje exponenciálně, tedy $U_w(t) = U_\infty\sqrt{1-e^{-2t/\tau}}$ při časové konstantě $U_w^2$ rovné $\tau/2$; na 1 % je třeba $t = 1{,}96\,\tau$ *[vlastní výpočet]*.
- **Příklad ze semestrální práce:** $R = 10$ kΩ, $C_{av} = 1$ µF, $\tau = 10$ ms, chyby simulace: sinus 0,42 %, trojúhelník 0,39 %, PWM −0,56 %; zvlnění při 1 kHz asi 0,8 % *[vlastní výpočet]*.

> [!important] Chytáky
>
> - Počet přechodů ve smyčce musí být sudý a **vyvážený** (polovina CW, polovina CCW), jinak zůstane $I_S(T)$ [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5).
> - Plochy jen přidají konstantu λ, teplotní závislost nezpůsobí [[48, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=3).
> - Operační zesilovač řídící tranzistor v jádru (log. převodník) má ve smyčce navíc zisk $R/r_e$; stabilizuje se kondenzátorem a emitorovým odporem [[47, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5)
- [47] GILBERT, B. Current-mode circuits from a translinear viewpoint: a tutorial. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[47, s. 37]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 40]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[47, s. 41]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [48] *Obvody v proudovém módu*: [[48, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=3)
- [49] *Návrhy zadání semestrálních prací pro předmět IAS*: [[49, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/SemPrac_IAS.pdf&page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

