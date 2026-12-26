# 16 Přidružená (adjungovaná) transformace

*Zdroj:* [`Pridruzena_Transformace.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=1) (22 snímků), [`IAS-P2_CM.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=1) (s. [1](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM.pdf&page=1)).

## K čemu slouží

Převádí obvod pracující v **napěťovém módu** na obvod v **proudovém módu** se **stejnou přenosovou funkcí**:

$$
\boxed{A_u = \frac{U_o}{U_{in}}\ \text{původní sítě} \;=\; A_i = \frac{I_o}{I_{in}}\ \text{přidružené sítě}}
$$

*Zdroj: [Pridruzena_Transformace.pdf, s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*

Osvědčené napěťové filtry se tak dají převést bez nového návrhu.

## Odvození z Tellegenovy věty

1. Tellegenova věta: pro dvě sítě $N$ a $\hat N$ se **stejnou topologií** platí (kvazivýkon)

$$
\sum_k u_k\,\hat i_k = 0,\qquad \sum_k \hat u_k\,i_k = 0
$$

*Zdroj: [Pridruzena_Transformace.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)*

2. Odečtením a oddělením vnějších bran 1 (vstup), 2 (výstup) od vnitřních větví:

$$
\sum_{\text{brány}}(u\hat i-\hat ui) + \sum_{\text{vnitřní}}(u_k\hat i_k-\hat u_ki_k) = 0
$$

3. Prvky přidružené sítě zvolíme tak, aby se **vnitřní součet rovnal nule**. Pro matici $\mathbf u = \mathbf R\,\mathbf i$ to splní $\hat{\mathbf R} = \mathbf R^T$, protože $\mathbf i^T\mathbf R^T\hat{\mathbf i}-\hat{\mathbf i}^T\hat{\mathbf R}^T\mathbf i = 0$.
4. Zůstane $u_1\hat i_1+u_2\hat i_2-\hat u_1i_1-\hat u_2i_2 = 0$.
5. Původní síť: vstup buzen $u_1$, výstup naprázdno ($i_2 = 0$). Přidružená síť: vstup **zkratován** ($\hat u_1 = 0$), výstup buzen proudem $\hat i_2$. Zůstane

$$
u_1\hat i_1 = -u_2\hat i_2 \;\Rightarrow\; \frac{u_2}{u_1} = -\frac{\hat i_1}{\hat i_2}
$$

*Vlastní odvození z: [Pridruzena_Transformace.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)*

Oba proudy jsou orientovány dovnitř bran. Definujeme-li výstupní proud jako tekoucí **ven** do zkratu, znaménko minus zmizí.

## Pravidla převodu

| Původní síť | Přidružená síť |
|---|---|
| zdroj napětí na vstupu | **zkrat**, jeho proud je výstup $I_o$ |
| výstup naprázdno ($U_o$) | **zdroj proudu** $I_{in}$ |
| R, L, C, ideální transformátor | beze změny |
| VCVS (zisk $A$) | **CCCS** (zisk $A$), vstup a výstup prohozené |
| CCCS | **VCVS**, prohozené |
| CCVS ($R_m$) | CCVS, prohozené brány |
| VCCS ($g_m$) | VCCS, prohozené brány |
| nulátor | norátor |
| norátor | nulátor |
| ideální OZ | ideální OZ s prohozeným vstupem a výstupem |
| skutečný napěťový OZ | **proudový OZ (COA)** |

> [!important] Pomůcka
>
> Topologie a pasivní prvky zůstanou. Signál teče opačně: vstup a výstup si vymění místo.

## Příklad 1: dolní propust RC

![Přidružená dvojice RC](magistr/B2M31IASA/img/adj_rc.svg)

*Vlastní příklad podle pravidel: [Pridruzena_Transformace.pdf, s. 12–13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*

- Napěťový mód: $\frac{U_o}{U_{in}} = \frac{1/(sC)}{R+1/(sC)} = \frac{1}{1+sRC}$
- Proudový mód (dělič proudu): $\frac{I_o}{I_{in}} = \frac{1/(sC)}{R+1/(sC)} = \frac{1}{1+sRC}$ ✓

## Příklad 2: neinvertující zesilovač → proudový zesilovač s COA

![Převod neinvertujícího zesilovače](magistr/B2M31IASA/img/adj_neinv.svg)

*Překresleno podle: [Pridruzena_Transformace.pdf, s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*

**Postup:** 1. zdroj $U_{in}$ nahradíme zkratem, jeho proud je $I_o$. 2. Na výstup připojíme zdroj $I_{in}$. 3. $R_F$ a $R_G$ necháme. 4. VCVS (OZ) nahradíme CCCS: řídicí proud $I_e$ se měří tam, kde byl výstup, a zdroj $A I_e$ je mezi bývalými vstupy.

**Ověření pro $A\to\infty$:** $I_e\to0$ a uzel vstupu je virtuální zem.

1. Celý $I_{in}$ teče přes $R_F$: $U_- = -R_FI_{in}$
2. KCL v uzlu $-$: proud z COA je $I_c = \frac{U_-}{R_G}+\frac{U_-}{R_F} = -I_{in}\left(1+\frac{R_F}{R_G}\right)$
3. Druhou svorkou COA teče stejně velký opačný proud:

$$
\frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}
$$

*Zdroj: [Pridruzena_Transformace.pdf, s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*

Stejný zisk jako u napěťového zapojení ✓. Výsledný proudový zesilovač má malý vstupní a velký výstupní odpor.

> [!important] Chytáky
>
> - Zisk se zachová, **impedance ne** (vstupní a výstupní role se prohodí).
> - VCVS se mění na CCCS, ale CCVS a VCCS zůstanou téhož typu.
> - Přidružená síť není duální síť: u duality se mění sériové zapojení na paralelní a L na C, tady nic takového.
