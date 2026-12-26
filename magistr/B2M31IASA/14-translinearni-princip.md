# 14 Translineární princip

*Zdroj:* [`TranslinearCircuits_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=1) (s. [1–18](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=1)), [`IAS-P2_CM_FB-TLNB1.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=1) (s. [1–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=1)), [`IAS-P2_CM.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=2) (s. [2–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=2)), Toumazou a kol., kap. 2 (B. Gilbert), s. 10–91, vlastní semestrální práce `rms_converter.pdf`.

## Proč „translineární“

Bipolární tranzistor má $I_C = I_S e^{U_{BE}/U_T}$. Jeho transkonduktance $g_m = \dfrac{dI_C}{dU_{BE}} = \dfrac{I_C}{U_T}$ je **lineární funkcí proudu**. Součin proudů se proto dá udělat součtem napětí (logaritmy).

## Odvození translineárního principu

![Dvě základní čtyřprvkové smyčky](magistr/B2M31IASA/img/tl_smycka.svg)

*Překresleno podle: [TranslinearCircuits_EN.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*

Předpoklady: uzavřená smyčka $N$ přechodů B-E, stejná teplota, všechny vodivé, zanedbané bázové proudy a sériové odpory.

1. KVL ve smyčce: $\displaystyle\sum_{CW}U_{BE,i} - \sum_{CCW}U_{BE,j} = 0$
2. $U_{BE} = U_T\ln\frac{I}{I_S}$, kde $I_S = J_S A$ ($J_S$ proudová hustota, $A$ plocha emitoru):

$$
U_T\sum_{CW}\ln\frac{I_i}{J_SA_i} = U_T\sum_{CCW}\ln\frac{I_j}{J_SA_j}
$$

3. $U_T$ se zkrátí. Součet logaritmů je logaritmus součinu:

$$
\prod_{CW}\frac{I_i}{J_SA_i} = \prod_{CCW}\frac{I_j}{J_SA_j}
$$

4. Aby se zkrátilo i $J_S$ (silně závislé na teplotě), musí být **na obou stranách stejný počet přechodů**. $N$ je tedy sudé.

$$
\boxed{\prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}}
\qquad\text{nebo}\qquad
\prod_{CW}I_i = \lambda\prod_{CCW}I_j,\quad \lambda = \frac{\prod_{CW} A_i}{\prod_{CCW} A_j}
$$

*Zdroj: [TranslinearCircuits_EN.pdf, s. 5–7](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5)*

**Slovně:** v uzavřené smyčce se stejným počtem přechodů po směru a proti směru hodinových ručiček se rovnají součiny proudových hustot v obou směrech. Výsledek **nezávisí na teplotě ani na $I_S$**.

**Smyčka se zdrojem napětí $U_x$:** $\prod_{CW} I_i= e^{U_x/U_T}\prod_{CCW} I_j$ (stejné plochy). Teplotní závislost se vrátí, proto má být $U_x$ PTAT. Nesouběh $\Delta U_{BE}$ se chová stejně jako takový zdroj: 1 mV ≈ 3,9 % chyby λ.

## Kvadrátor a dělička

![Translineární kvadrátor/dělička](magistr/B2M31IASA/img/tl_kvadrator.svg)

*Překresleno podle: [TranslinearCircuits_EN.pdf, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15)*

Smyčka: $U_{BE1}+U_{BE2} = U_{BE3}+U_{BE4}$, takže $I_x\cdot I_x = I_u\cdot I_o$:

$$
\boxed{I_o = \frac{I_x^2}{I_u}}
$$

*Zdroj: [TranslinearCircuits_EN.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16)*

**Příklad:** $I_x = 200$ µA, $I_u = 100$ µA → $I_o = 400$ µA. Když do T1 a T2 tečou různé proudy, je to jednokvadrantová **násobička/dělička** $I_o = I_xI_y/I_u$. Prohozením vstupu a výstupu vznikne **odmocnina** $I_o = \sqrt{I_xI_y}$.

**🟡 Simulace s kuličkami.** Jak smyčka přechodů B–E umocní proud na druhou. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=kvadrator" class="applet-frame" title="Kuličky: translineární kvadrátor" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

## Dvoukvadrantová násobička: buňka A

![Buňka typu A](magistr/B2M31IASA/img/tl_typ_a.svg)

*Překresleno podle: [TranslinearCircuits_EN.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*

Proudy: T1 $I_x(1+x)$, T2 $I_x(1-x)$, T4 $I_y(1+w)$, T3 $I_y(1-w)$; $x, w\in(-1,1)$ jsou modulační činitele.

1. Smyčka $U_{BE1}-U_{BE4}+U_{BE3}-U_{BE2}=0$ → $I_1I_3 = I_4I_2$
2. $(1+x)(1-w) = (1+w)(1-x)$
3. $1-w+x-xw = 1-x+w-xw \Rightarrow 2x = 2w \Rightarrow \boxed{w = x}$
4. Výstup: $I_4-I_3 = 2xI_y$, vstup: $I_1-I_2 = 2xI_x$

$$
G_c = \frac{I_4-I_3}{I_1-I_2} = \frac{I_y}{I_x}
$$

*Zdroj: [TranslinearCircuits_EN.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=11)*

Zisk se řídí poměrem dvou klidových proudů a přenos je **přesně lineární pro libovolně velké $x$**. S konečným β je $G_c = (1-\frac1\beta)\frac{I_y}{I_x}$: bázové proudy T3, T4 jsou úměrné vstupním proudům, proto poměr nezkreslí („beta-immune“).

## Buňka B a Gilbertův zesilovací stupeň

![Buňka typu B](magistr/B2M31IASA/img/tl_typ_b.svg)

*Překresleno podle: [TranslinearCircuits_EN.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*

Smyčka od společné báze: $U_{BE1}+U_{BE4} = U_{BE2}+U_{BE3}$ → $(1-x)(1+w) = (1+x)(1-w)$ → opět $w = x$. S konečným β:

$$
w = \frac{x}{1+\frac{2}{\beta}\frac{I_y}{I_x}},\qquad G_c = \frac{1-\frac1\beta}{1+\frac2\beta\frac{I_y}{I_x}}\cdot\frac{I_y}{I_x}
$$

*Zdroj: [TranslinearCircuits_EN.pdf, s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=12)*

Pro velké $I_y/I_x$ chyba roste („beta-allergic“). Když se kolektory vnějších tranzistorů správně přičtou k vnitřním, vznikne **Gilbertův zesilovací stupeň** se ziskem

$$
G_c = 1+\frac{I_y}{I_x}
$$

*Zdroj: [TranslinearCircuits_EN.pdf, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14)*

Stupně jdou řadit přímo za sebe bez zvyšování napájecího napětí a mají pásmo blízké $f_T$ tranzistoru.

| | A | B |
|---|---|---|
| pořadí přechodů | střídavě CW-CCW-CW-CCW | dvojice CW-CW-CCW-CCW |
| citlivost na β | malá | velká při velkém $I_y/I_x$ |
| typické použití | zesilovač s proměnným ziskem | násobičky (jen NPN), Gilbertův stupeň |

## Čtyřkvadrantová násobička (Gilbertova buňka)

![Čtyřkvadrantové jádro](magistr/B2M31IASA/img/tl_gilbert.svg)

*Mimo přednášky: Toumazou a kol., kap. 2; přednáška kreslí jednodušší čtyřkvadrantovou násobičku: [TranslinearCircuits_EN.pdf, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=13)*

Vstup $x$ přichází z diod T1, T2 (předzkreslení, buňka A). Druhý vstup $y$ řídí proudy obou párů.

1. Levý pár: $I_{T3}-I_{T4} = x\,I_y(1+y)$
2. Pravý pár má prohozené báze: $I_{T5}-I_{T6} = -x\,I_y(1-y)$
3. Součet křížem spojených kolektorů:

$$
I_A - I_B = xI_y(1+y) - xI_y(1-y) = \boxed{2\,x\,y\,I_y}
$$

*Zdroj: [TranslinearCircuits_EN.pdf, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14)*

Klidové složky i samotné $x$ a $y$ se vyrušily, zůstal součin pro **všechny čtyři kombinace znamének**. Bez předzkreslovacích diod by $x$ bylo nahrazeno $\tanh(U_x/2U_T)$: obvod pak slouží jako směšovač nebo modulátor.

## Další funkce

- **Velikost vektoru** $\sqrt{x^2+y^2}$: z rovnice $I_w^2 = I_x^2+I_y^2$, tj. $(I_w-I_x)(I_w+I_x) = I_y^2$. Pro 300 a 400 µA vyjde 500 µA.
- **Tvarovač sinu:** $\Delta I_o = I\,\dfrac{x(1-x^2)}{1+x^2}$ aproximuje $\sin(\pi x)$ s chybou do 2,8 % amplitudy (zdroj: 2,7 %).
- **PTAT buňka:** rozdílné plochy ve smyčce dají $\Delta U_{BE} = U_T\ln\frac{A_2}{A_1}$, viz kapitola 20.
- **MOS:** translineární princip platí přesně jen ve **slabé inverzi** (exponenciála). V silné inverzi platí obdoba s odmocninami proudů: $\sum_{CW}\sqrt{\frac{I}{W/L}} = \sum_{CCW}\sqrt{\frac{I}{W/L}}$.

## Převodník efektivní hodnoty (RMS)

![Implicitní převodník RMS](magistr/B2M31IASA/img/rms_blok.svg)

*Mimo přednášky: Toumazou a kol., kap. 2, s. 40 (podle zadání [SemPrac_IAS.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/SemPrac_IAS.pdf&page=1))*

Efektivní hodnota je $U_{ef} = \sqrt{\overline{u^2}}$. **Implicitní** výpočet:

1. Jádro: $I_o = I_x^2/I_w$, kde $I_x = |u_x|/R_x$
2. Filtr: $U_w = R_f\overline{I_o} = R_f\dfrac{\overline{I_x^2}}{I_w}$ ($I_w$ se během průměrování skoro nemění)
3. Zpětná vazba $I_w = U_w/R_w$: $U_w^2 = R_fR_w\overline{I_x^2}$

$$
\boxed{U_w = \frac{\sqrt{R_fR_w}}{R_x}\,U_{x,ef}}
$$

*Vlastní odvození, mimo přednášky: Toumazou a kol., kap. 2*

**Proč implicitně:** přímý výpočet $u^2$ má dvojnásobný dynamický rozsah v dB (60 dB na vstupu → 120 dB za kvadrátorem). Implicitní struktura pracuje jen s poměrem $I_x^2/I_w$, který má stejný dynamický rozsah jako vstup.

- **Usměrnění je nutné**, translineární jádro pracuje v jednom kvadrantu. U malých signálů proud klesá k nule a klesá i pásmo.
- **Činitel výkyvu** $CF = U_m/U_{ef}$: sinus 1,414, trojúhelník 1,732, obdélník 1. Při velkém CF tečou velké špičky a uplatní se emitorové odpory.
- **Ustálení:** $U_w^2$ se ustaluje exponenciálně, tedy $U_w(t) = U_\infty\sqrt{1-e^{-2t/\tau}}$ při časové konstantě $U_w^2$ rovné $\tau/2$; na 1 % je třeba $t = 1{,}96\,\tau$.
- **Příklad ze semestrální práce:** $R = 10$ kΩ, $C_{av} = 1$ µF, $\tau = 10$ ms, chyby simulace: sinus 0,42 %, trojúhelník 0,39 %, PWM −0,56 %; zvlnění při 1 kHz asi 0,8 %.

> [!important] Chytáky
>
> - Počet přechodů ve smyčce musí být sudý a **vyvážený** (polovina CW, polovina CCW), jinak zůstane $I_S(T)$.
> - Plochy jen přidají konstantu λ, teplotní závislost nezpůsobí.
> - Operační zesilovač řídící tranzistor v jádru (log. převodník) má ve smyčce navíc zisk $R/r_e$; stabilizuje se kondenzátorem a emitorovým odporem.
