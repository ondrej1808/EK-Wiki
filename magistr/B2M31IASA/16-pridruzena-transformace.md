# 16 Přidružená (adjungovaná) transformace

## K čemu slouží

Převádí obvod pracující v **napěťovém módu** na obvod v **proudovém módu** se **stejnou přenosovou funkcí** [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12):

$$
\boxed{\begin{aligned}&A_u = \frac{U_o}{U_{in}}\ \text{původní sítě}\\&=\; A_i = \frac{I_o}{I_{in}}\ \text{přidružené sítě}\end{aligned}}
$$

*Zdroj: [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*

Osvědčené napěťové filtry se tak dají převést bez nového návrhu *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Odvození z Tellegenovy věty

1. Tellegenova věta: pro dvě sítě $N$ a $\hat N$ se **stejnou topologií** platí (kvazivýkon) [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6), [[6, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)

$$
\sum_k u_k\,\hat i_k = 0,\qquad \sum_k \hat u_k\,i_k = 0
$$

*Zdroj: [[6, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)*

2. Odečtením a oddělením vnějších bran 1 (vstup), 2 (výstup) od vnitřních větví *[vlastní výpočet]*:

$$
\sum_{\text{brány}}(u\hat i-\hat ui) + \sum_{\text{vnitřní}}(u_k\hat i_k-\hat u_ki_k) = 0
$$

3. Prvky přidružené sítě zvolíme tak, aby se **vnitřní součet rovnal nule**. Pro matici $\mathbf u = \mathbf R\,\mathbf i$ to splní $\hat{\mathbf R} = \mathbf R^T$, protože $\mathbf i^T\mathbf R^T\hat{\mathbf i}-\hat{\mathbf i}^T\hat{\mathbf R}^T\mathbf i = 0$ [[6, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=19), *[vlastní výpočet]*.
4. Zůstane $u_1\hat i_1+u_2\hat i_2-\hat u_1i_1-\hat u_2i_2 = 0$ *[vlastní výpočet]*.
5. Původní síť: vstup buzen $u_1$, výstup naprázdno ($i_2 = 0$). Přidružená síť: vstup **zkratován** ($\hat u_1 = 0$), výstup buzen proudem $\hat i_2$. Zůstane [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), *[vlastní výpočet]*

$$
u_1\hat i_1 = -u_2\hat i_2 \;\Rightarrow\; \frac{u_2}{u_1} = -\frac{\hat i_1}{\hat i_2}
$$

*Vlastní odvození z: [[6, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)*

Oba proudy jsou orientovány dovnitř bran. Definujeme-li výstupní proud jako tekoucí **ven** do zkratu, znaménko minus zmizí *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6), [[6, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11), [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Pravidla převodu

| Původní síť | Přidružená síť |
|---|---|
| zdroj napětí na vstupu | **zkrat**, jeho proud je výstup $I_o$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=16) |
| výstup naprázdno ($U_o$) | **zdroj proudu** $I_{in}$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=16) |
| R, L, C, ideální transformátor | beze změny [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13) |
| VCVS (zisk $A$) | **CCCS** (zisk $A$), vstup a výstup prohozené [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15) |
| CCCS | **VCVS**, prohozené [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15) |
| CCVS ($R_m$) | CCVS, prohozené brány [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15) |
| VCCS ($g_m$) | VCCS, prohozené brány [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15) |
| nulátor | norátor [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17) |
| norátor | nulátor [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17) |
| ideální OZ | ideální OZ s prohozeným vstupem a výstupem [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17), [[6, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=21) |
| skutečný napěťový OZ | **proudový OZ (COA)** [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20) |

> [!important] Pomůcka
>
> Topologie a pasivní prvky zůstanou. Signál teče opačně: vstup a výstup si vymění místo [[6, s. 12–14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 12–14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15), [[6, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=16), [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17), [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20), [[6, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Příklad 1: dolní propust RC

![Přidružená dvojice RC](magistr/B2M31IASA/img/adj_rc.svg)

*Vlastní příklad podle pravidel: [[6, s. 12–13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*

- Napěťový mód: $\frac{U_o}{U_{in}} = \frac{1/(sC)}{R+1/(sC)} = \frac{1}{1+sRC}$ *[vlastní výpočet]*
- Proudový mód (dělič proudu): $\frac{I_o}{I_{in}} = \frac{1/(sC)}{R+1/(sC)} = \frac{1}{1+sRC}$ ✓ *[vlastní výpočet]*

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 12–13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Příklad 2: neinvertující zesilovač → proudový zesilovač s COA

![Převod neinvertujícího zesilovače](magistr/B2M31IASA/img/adj_neinv.svg)

*Překresleno podle: [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*

**Postup:** 1. zdroj $U_{in}$ nahradíme zkratem, jeho proud je $I_o$. 2. Na výstup připojíme zdroj $I_{in}$. 3. $R_F$ a $R_G$ necháme. 4. VCVS (OZ) nahradíme CCCS: řídicí proud $I_e$ se měří tam, kde byl výstup, a zdroj $A I_e$ je mezi bývalými vstupy [[6, s. 12–14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20).

**Ověření pro $A\to\infty$:** $I_e\to0$ a uzel vstupu je virtuální zem [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20).

1. Celý $I_{in}$ teče přes $R_F$: $U_- = -R_FI_{in}$ *[vlastní výpočet]*
2. KCL v uzlu $-$: proud z COA je $I_c = \frac{U_-}{R_G}+\frac{U_-}{R_F} = -I_{in}\left(1+\frac{R_F}{R_G}\right)$ *[vlastní výpočet]*
3. Druhou svorkou COA teče stejně velký opačný proud [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20):

$$
\frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}
$$

*Zdroj: [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*

Stejný zisk jako u napěťového zapojení ✓. Výsledný proudový zesilovač má malý vstupní a velký výstupní odpor [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20), *[vlastní úvaha]*.

> [!important] Chytáky
>
> - Zisk se zachová, **impedance ne** (vstupní a výstupní role se prohodí) [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), *[vlastní úvaha]*.
> - VCVS se mění na CCCS, ale CCVS a VCCS zůstanou téhož typu [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14).
> - Přidružená síť není duální síť: u duality se mění sériové zapojení na paralelní a L na C, tady nic takového *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), [[6, s. 12–14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

