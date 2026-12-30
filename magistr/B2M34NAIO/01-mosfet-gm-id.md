# 1 – MOSFET a metodika gm/ID

> **⚡ Rychlé shrnutí**
>
> - Oblast určuje IC: slabá inverze pod 0,1, střední 0,1–10, silná nad 10. **Saturace** je něco jiného: $V_{DS}>V_{DSAT}$ [[19, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), [[3, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=6).
> - Silná inverze: $I_D=\frac{K'}{2}S(V_{GS}-V_T)^2$, $g_m=\sqrt{2K'SI_D}$, $r_{ds}=\frac{1}{\lambda I_D}$ [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7).
> - $g_m/I_D$ má maximum $\frac{1}{nU_T}\approx28$ V⁻¹ ve slabé inverzi, v silné je $\frac{2}{V_{GS}-V_T}$ [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17).
> - Zisk $=\frac{g_m}{I_D}\cdot I_Dr_{out}$: první činitel volí IC, druhý L [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12).
> - Rozměr: $W=\frac{I_DL}{I_\square IC}$ [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **MOSFET** | tranzistor řízený polem s izolovaným hradlem (Metal-Oxide-Semiconductor Field-Effect Transistor) |
| **IC** | inverzní koeficient, míra inverze kanálu (Inversion Coefficient) |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **WI** | slabá inverze (Weak Inversion) |
| **SI** | silná inverze (Strong Inversion) |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **OZ** | operační zesilovač |
| **EKV** | model MOSFETu spojitý přes všechny inverze (Enz, Krummenacher, Vittoz) |
| **MI** | střední inverze (Moderate Inversion) |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |
| **LV** | nízkonapěťový tranzistor (tenčí oxid) |
| **nCM** | NMOS proudové zrcadlo (Current Mirror) |
| **pCM** | PMOS proudové zrcadlo (Current Mirror) |
| **nDP** | NMOS diferenční pár (Differential Pair) |
| **BSIM** | standardní simulační model MOSFETu |

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=6), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Pracovní oblasti

![Výstupní charakteristiky NMOS](magistr/B2M34NAIO/img/mosfet-vystupni.svg)

*Překresleno podle: [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5); [[16, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=12)*

> [!warning] Různé značky pro totéž napětí
>
> **$V_{GS}-V_T$** říká, o kolik je napětí na hradle nad prahovým. V těchto poznámkách se píše takhle, na slidech ale najdeš i:
>
> - **$V_{eff}$** v přednášce o zrcadlech [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)
> - **$V_{OV}$** (anglicky *overdrive voltage*) ve cvičeních [[11, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=13), [[12, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=4)
> - **$V_{DSAT}$, $V_{ON}$**: nejmenší $V_{DS}$ pro saturaci. V silné inverzi se rovná $V_{GS}-V_T$, ve slabé ne: tam je asi 100 mV, i když je $V_{GS}$ pod prahem *[vlastní úvaha]*.
>
> $V_T$ a $V_{TH}$ jsou totéž prahové napětí. Pozor na $U_T=kT/q$, to je **teplotní** napětí, asi 26 mV.

| Oblast | Podmínka | Proud |
|---|---|---|
| Podprahová (slabá inverze, WI) | $V_{GS}<V_T$, $V_{DS}\gtrsim 4U_T$ | $I_D\approx I_0\frac{W}{L}e^{(V_{GS}-V_T)/(nU_T)}$, difúze |
| Lineární (triodová) | $V_{GS}>V_T$, $V_{DS}<V_{GS}-V_T$ | $\mu C_{ox}\frac{W}{L}\left((V_{GS}-V_T)V_{DS}-\frac{V_{DS}^2}{2}\right)$ |
| Saturace (silná inverze, SI) | $V_{DS}\ge V_{GS}-V_T$ | $\frac12\mu C_{ox}\frac{W}{L}(V_{GS}-V_T)^2(1+\lambda V_{DS})$ |

Oblasti [[3, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=6), saturace [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), lineární a podprahová oblast [[16, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=13), [[16, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=14) (tam s korekčními členy modelu BSIM, tady zjednodušeno).

$V_{GS}-V_T$ je napětí hradla nad prahem [V], $\mu$ pohyblivost [m²/Vs], $C_{ox}=\varepsilon_{ox}/t_{ox}$ kapacita oxidu na plochu [F/m²], $\lambda$ modulace délky kanálu [1/V] [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[16, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=12). U PMOS platí totéž s absolutními hodnotami *[vlastní úvaha]*.

> [!important] Chyták
>
> „Saturace“ a „silná inverze“ jsou dvě různé věci. Saturace se týká $V_{DS}$, inverze se týká proudové hustoty (IC). Tranzistor diferenčního páru pracuje ve slabé inverzi **a zároveň v saturaci** [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14), [[12, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=16), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5), [[3, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=6), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=13)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=4), [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14), [[12, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=16)
- [16] *Model tranzistoru MOSFET*: [[16, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=12), [[16, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=13), [[16, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=14)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Značení v přednáškách

Přednášky počítají **kvadratickým zákonem** (silná inverze) [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), cvičení metodou gm/ID [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12). U zkoušky čekej spíš první způsob *[vlastní úvaha]*.

| Přednáška | Zápis | Převod |
|---|---|---|
| [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $I_D=\frac{K'}{2}S(V_{GS}-V_T)^2$, $S=W/L$, $K'=KP=\mu C_{ox}$ | $g_m=\sqrt{2K'SI_D}$ |
| [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4), [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6) | $I_D=k_0\frac WL(V_{GS}-V_t)^2$, $k_0=\frac{\mu C_{ox}}{2}$ | $g_m=2\sqrt{k_0\frac WLI_D}$, tedy $k_0=K'/2$ |
| [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27) | $\beta=K'S$ | $V_{DS(sat)}=\sqrt{2I_D/\beta}$ |
| [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13), [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15) | $r_{ds}=1/g_{ds}=\frac{1}{\lambda I_D}$, $g_s$ místo $g_{mb}$ | $r_{ds}$ = zdejší $r_o$ |
| [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4) / [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5) | proud zdroje páru $2I_d$ / $I_5$ | zdejší $I_{TAIL}$ |

> [!note] Co je $K'$
>
> **Transkonduktanční parametr technologie**, $K'=\mu C_{ox}$ [A/V²]: jak dobře daný typ tranzistoru vede proud, ještě než zvolím rozměry [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4). $K'$ určuje výroba, já volím jen $S=W/L$ *[vlastní úvaha]*. NMOS ho má ve cvičení asi 4× větší než PMOS [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4), proto PMOS potřebuje pro stejný proud i stejné $V_{GS}-V_T$ asi 4× větší $W/L$ *[vlastní úvaha]*.
>
> **Příklad:** $K'$ = 200 µA/V², $S$ = 10, $V_{GS}-V_T$ = 0,2 V *[vlastní výpočet]*:
>
> $$
> \begin{aligned}
> I_D&=\frac{K'}{2}\,S\,(V_{GS}-V_T)^2\\[4pt]
> &=\frac{200}{2}\cdot10\cdot0{,}2^2\\[4pt]
> &=\mathbf{40}\ \mu \mathrm{A}
> \end{aligned}
> $$

> [!note] Co je $g_s$
>
> **Transkonduktance substrátu**, jinde $g_{mb}$: totéž co $g_m$, jen proud řídí bulk místo hradla, $g_s=\frac{\partial I_D}{\partial V_{BS}}$ [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13). Když source stoupne nad bulk, vzroste $V_T$ a proud klesne (*body effect*) *[vlastní úvaha]*.
>
> - **Vypadne**, když jsou source i bulk na stálém napětí ($v_{bs}=0$): společný source, dolní tranzistor zrcadla *[vlastní úvaha]*.
> - **Počítá se**, když se source hýbe a bulk je na zemi: sledovač [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40), společný gate, horní tranzistor kaskody *[vlastní úvaha]*.
>
> Neplést s $g_{ds}=1/r_{ds}=\lambda I_D$, to je vliv $V_{DS}$ na proud [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8).

**Tři vzorce, které stačí na celý ruční návrh OZ** [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7):

$$
\begin{gathered}S=\frac{g_m^2}{2K'I_D}\\[6pt] V_{DS(sat)}=\sqrt{\frac{2I_D}{K'S}}\\[6pt] g_m=\sqrt{2K'SI_D}\end{gathered}
$$

> [!note] Rozdíl v $g_{mb}$
>
> Přednáška [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40) počítá $g_s$ asi 5–10 % $g_m$. Ze změřeného $n$ = 1,355 [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4) vychází $(n-1)g_m$ = 35 % *[vlastní odvození podle* [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)*]*. Zkušební příklad počítej se zadanou hodnotou; kvalitativní závěr je stejný *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)
- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4), [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6), [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Malosignálový model

![Malosignálový model MOSFET](magistr/B2M34NAIO/img/mosfet-maly-signal.svg)

*Překresleno podle: [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13); vliv substrátu [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40); kapacity [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3)*

| Parametr | Definice | Silná inverze | Slabá inverze |
|---|---|---|---|
| $g_m$ [S] | $\partial I_D/\partial V_{GS}$ | $\sqrt{2\mu C_{ox}\frac{W}{L}I_D}=\frac{2I_D}{V_{GS}-V_T}$ | $\frac{I_D}{nU_T}$ |
| $g_{ds}=1/r_o$ [S] | $\partial I_D/\partial V_{DS}$ | $\lambda I_D=I_D/V_A$ | $I_D/V_A$ |
| $g_{mb}$ [S] | $\partial I_D/\partial V_{BS}$ | $(n-1)g_m$ | $(n-1)g_m$ |

Silná inverze [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=29), slabá inverze [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15). Vztah $g_{mb}=(n-1)g_m$ je *[mimo podklady předmětu]*.

Earlyho napětí $V_A=1/\lambda$ [V] je přibližně **úměrné L**, proto $r_o=V_A/I_D$ roste s L a klesá s proudem [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).

![Vlastní zisk podle proudu](magistr/B2M34NAIO/img/ustni-zisk-proud.svg)

*Vlastní výpočet, vstupní vztah [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*

> [!warning] Mimo podklady: kapacity, $f_T$ a vlastní zisk
>
> **Kapacity v saturaci:** $C_{gs}\approx\frac23WLC_{ox}+WC_{ov}$, $C_{gd}\approx WC_{ov}$ (jen přesah hradla): [[16, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=16), rov. 4.4.59, a [[16, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=15), rov. 4.4.55.
>
> **Tranzitní kmitočet** (proudové zesílení nakrátko klesne na 1):
> $f_T=\dfrac{g_m}{2\pi(C_{gs}+C_{gd})}\approx\dfrac{3\mu (V_{GS}-V_T)}{4\pi L^2}$ v silné inverzi *[vlastní odvození podle* [[16, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=16)*]*.
>
> **Vlastní zisk** $A_i=g_mr_o=\frac{g_m}{I_D}V_A$ je největší zisk jednoho tranzistoru s ideální proudovou zátěží *[vlastní odvození podle* [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)*]*.

| Chci | IC | L | Cena |
|---|---|---|---|
| velký zisk | malé (WI) | dlouhé | malé $f_T$, velká plocha |
| vysokou rychlost | velké (SI) | krátké | malý zisk, velké $V_{DSAT}$ |

Kompromis plyne z volby IC a L [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), shrnutí do tabulky je *[vlastní]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13), [[3, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=29), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)
- [16] *Model tranzistoru MOSFET*: [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3), [[16, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=15), [[16, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=16)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## gm/ID a inverzní koeficient

$g_m/I_D$ [1/V] říká, kolik transkonduktance dostanu za 1 A [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12). Zisk stupně se rozpadne na dva nezávislé činitele:

$$
\lvert A_V\rvert=g_m r_{out}=\left(\frac{g_m}{I_D}\right)\cdot I_D\,r_{out}
$$

První volí **IC**, druhý (řádu $V_A$) volí **L** [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).

**Inverzní koeficient** porovnává proud s technologickým proudem $I_{spec}=I_\square\frac{W}{L}$ [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16):

$$
\begin{gathered}IC=\frac{I_D}{I_\square\,\frac{W}{L}}\\[6pt] I_\square=2n\mu_0C_{ox}U_T^2\end{gathered}
$$

![Závislost gm/ID a VDSAT na IC](magistr/B2M34NAIO/img/gmid-ic.svg)

*Vlastní výpočet z modelu EKV pro n = 1,355; naměřený průběh ze simulace je na [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15)*

| Oblast | IC | $g_m/I_D$ | $V_{DSAT}$ | Použití |
|---|---|---|---|---|
| WI | < 0,1 | $\frac{1}{nU_T}\approx$ 25–30 V⁻¹ | ≈ 100 mV | diferenční pár (max. $g_m$ na proud) |
| MI | 0,1–10 | $\approx\frac{1}{nU_T+(V_{GS}-V_T)/2}$, okolo 15–25 | 100–240 mV | kompromis, nízké napájení |
| SI | > 10 | $\frac{2}{V_{GS}-V_T}=\sqrt{\frac{2\mu C_{ox}W/L}{I_D}}$, 6–10 | 200–300 mV | proudová zrcadla |

Oblasti a vztahy pro slabou a střední inverzi [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), silná inverze [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17), hodnoty a použití [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14), volba pro zrcadla [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17).

**Kvadratický zákon selhává ve WI a MI**, proto se návrh nedělá z $V_{GS}-V_T$, ale z nasimulované křivky $g_m/I_D$ [[10, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=14).

**Odvození pro SI:** vydělím $g_m=\mu C_{ox}\frac WL(V_{GS}-V_T)$ proudem $I_D=\frac12\mu C_{ox}\frac WL(V_{GS}-V_T)^2$ a dostanu $\frac{2}{V_{GS}-V_T}$. Odtud pomůcka $V_{DSAT}\approx\frac{2}{g_m/I_D}$ [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17), [[11, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=13).

> [!warning] Mimo podklady: spojitý vztah pro ruční výpočet (EKV)
>
> $$\begin{gathered}\frac{g_m}{I_D}=\frac{1}{nU_T}\cdot\frac{2}{1+\sqrt{1+4\,IC}}\\[6pt] V_{DSAT}\approx U_T\left(2\sqrt{IC+0{,}25}+3\right)\end{gathered}$$
> Pro HV NMOS dává 26,2 V⁻¹ při IC = 0,1 a 7,7 V⁻¹ při IC = 10; na slidech je ze simulace 27,6 a zhruba 9–10 [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15). Jako odhad to stačí *[mimo podklady předmětu]*.
>
> Pomůcka $V_{DSAT}\approx2/(g_m/I_D)$ ve slabé inverzi podhodnocuje (dá 76 mV) *[vlastní odvození podle* [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17)*]*, skutečné minimum je asi $4U_T\approx100$ mV [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16).

**Zdroje ke kapitole**

- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=14), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=13), [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Kam který tranzistor: WI, MI, nebo SI

**Co říká $g_m/I_D$:** kolik $g_m$ dostanu za 1 A [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12). Zároveň o kolik procent se změní proud při změně $V_{GS}$: při 25 V⁻¹ udělá 1 mV změnu o 2,5 % *[vlastní výpočet]*.

**Co říká sklon křivky $g_m/I_D$ podle IC:** o kolik účinnosti přijdu, když tranzistorem stejných rozměrů poženu víc proudu *[vlastní úvaha]*.

| Oblast | Sklon | Význam |
|---|---|---|
| WI | skoro 0 | strop $\frac{1}{nU_T}$, další rozšiřování W už nepomůže |
| MI | postupně roste | přechod: každý posun něco stojí a něco dá |
| SI | $g_m/I_D\propto\frac{1}{\sqrt{IC}}$ | 4× větší IC → poloviční účinnost |

Průběh křivky [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), výklad v tabulce je *[vlastní]*. Pracovní bod nevybírám podle sklonu, ale podle **hodnoty** $g_m/I_D$ a její ceny: $V_{DSAT}$, plocha, rychlost *[vlastní úvaha]*.

**Proč na hraně oblasti, a ne až na kraji:**

- **Diferenční pár, IC ≈ 0,1** [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14): chci největší $g_m/I_D$ a mám 27,6 V⁻¹ [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9) z maxima asi 28,5 V⁻¹ [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4). IC = 0,01 přidá jen pár procent, ale tranzistor je 10× širší a má větší kapacity *[vlastní úvaha]*.
- **Zrcadlo, IC ≈ 10** [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17): chci malé $g_m/I_D$, protože chyba proudu je $\frac{g_m}{I_D}\Delta V_T$ [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15). Ještě větší IC chybu zmenší, ale sebere moc napětí *[vlastní úvaha]*:

| IC | $g_m/I_D$ [V⁻¹] | Chyba proudu při $\Delta V_T$ = 1 mV | $V_{DSAT}$ |
|---|---|---|---|
| 0,1 | 27,6 | 2,8 % | ≈ 100 mV |
| 10 | ≈ 8 | 0,8 % | ≈ 240 mV |
| 100 | ≈ 3 | 0,3 % | ≈ 600 mV |

První řádek $g_m/I_D$ [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9), IC = 10 a 100 je odhad z modelu EKV *[mimo podklady předmětu]*, chyby jsou *[vlastní výpočet podle* [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)*]*.

> [!important] Jak si to pamatovat: je na hradle užitečný signál?
>
> - **Ano, má zesilovat** → velké $g_m$ → **WI**: vstupní pár [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14).
> - **Ne, jen drží nebo kopíruje proud** → $g_m$ by zesilovalo chyby a šum → **SI**: zrcadla [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), zdroj páru, zátěž M3/M4 *[vlastní úvaha]*.
> - **Zesiluje, ale musí být i rychlý** → kompromis → **MI**: typicky M6 ve 2. stupni *[mimo podklady předmětu]*.
>
> **Zesilovač do slabé, zdroj proudu do silné, rychlý zesilovač doprostřed** *[vlastní pomůcka]*.

![Zrcadlo a pár: stejná přímka čtená dvěma směry](magistr/B2M34NAIO/img/ustni-zrcadlo-par.svg)

*Vlastní obrázek, sklon přímky je $g_m/I_D$ [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)*

**Zdroje ke kapitole**

- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4), [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Jak se zjistí n a I□

1. Tranzistor W/L = 1/1, rozmítám $I_D$ (cvičení: 100 aA až 1 mA) a vykreslím $g_m/I_D$ [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=18).
2. Na plochém vrcholu ve WI: $n=\dfrac{1}{(g_m/I_D)_{max}U_T}$ [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15).
3. Ze simulátoru odečtu $\beta$ a spočítám $I_\square=2n\beta U_T^2$ [[10, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=18).

| [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4) | HV NMOS | HV PMOS | LV NMOS | LV PMOS |
|---|---|---|---|---|
| n [–] | 1,355 | 1,496 | 1,365 | 1,413 |
| $I_\square$ [nA] | 388,3 | 105,8 | 574,2 | 116,3 |
| $\beta$ [µA/V²] | 229,2 | 56,6 | 336,5 | 65,9 |

Kontrola: $2\cdot1{,}355\cdot229{,}2\cdot10^{-6}\cdot(0{,}025)^2=388$ nA *[vlastní odvození podle* [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)*]* (slidy počítají s $U_T$ = 25 mV). PMOS má asi 4× menší $I_\square$, protože díry mají menší pohyblivost *[mimo podklady předmětu]*. Pro stejné IC proto potřebuje asi 4× větší W/L *[vlastní výpočet]*.

Křivky pro W/L = 1, 10, 30 mají stejný tvar, jen jsou posunuté vpravo o W/L. **V závislosti na IC splynou v jednu.** *[vlastní odvození podle* [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)*]*

**Zdroje ke kapitole**

- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16), [[10, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=18)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Recept na rozměr tranzistoru

1. **ID** z proudového rozpočtu.
2. **IC** podle funkce.
3. **L** podle zisku a rychlosti.
4. Dopočítám $W=\dfrac{I_DL}{I_\square IC}$.
5. Ověřím simulací a upravím L.

Pořadí kroků a výpočet W [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19), [[11, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=22).

**Příklady ze cvičení** [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19), [[12, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=16):

| Prvek | $I_D$ | IC | L | $W=I_DL/(I_\square IC)$ |
|---|---|---|---|---|
| nCM | 350 nA | 10 | 10 µm | $\frac{350\cdot10}{388\cdot10}=0{,}90$ µm |
| pCM | 1400 nA | 10 | 10 µm | $\frac{1400\cdot10}{105{,}8\cdot10}=13{,}2\to13$ µm |
| nDP | 1400 nA | 0,1 | 0,4 µm | $\frac{1400\cdot0{,}4}{388\cdot0{,}1}=14{,}4\to14$ µm |

> [!important] Časté chyby
>
> - Zapomenuté **L** v čitateli: W se počítá z poměru W/L [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19).
> - Prodloužení L při stejném W **zvýší IC** a tím sníží $g_m/I_D$. Zisk přesto roste, protože $r_o$ roste rychleji (viz [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md)) [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9), *[vlastní úvaha]*.
> - Moc dlouhé L u páru zvětší kapacity a sníží šířku pásma *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19), [[11, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=22)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=16)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
