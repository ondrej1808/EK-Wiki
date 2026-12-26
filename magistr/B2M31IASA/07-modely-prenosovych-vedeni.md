# 7 <del>Modely přenosových vedení</del>

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení).

## <del>Braninův model bezeztrátového přenosového vedení, symetrické vztahy</del>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/TransmissionLine6.pdf#page=1" target="_blank" rel="noopener">TransmissionLine6.pdf, s. 1–5</a></small></p>

> Podle zadavatele v testu nebude; doplněno pro úplnost podle zdroje.


![Braninův model bezeztrátového vedení](magistr/B2M31IASA/img/vedeni_branin.svg)

*Překresleno podle: [TransmissionLine6.pdf, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=1)*

Každá brána vedení se nahradí charakteristickou impedancí $Z_0$ v sérii se zdrojem napětí. Zdroj „pamatuje“, co se dělo na druhé bráně před dobou zpoždění $T_D$:

$$
\begin{aligned}
v_1(t) &= Z_0\, i_1(t) + v_2(t-T_D) + Z_0\, i_2(t-T_D)\\
v_2(t) &= Z_0\, i_2(t) + v_1(t-T_D) + Z_0\, i_1(t-T_D)
\end{aligned}
$$

- $T_D$ [s] je zpoždění celého vedení, $Z_0$ [Ω] charakteristická impedance; oba proudy tečou **dovnitř** bran.
- Vztahy jsou **symetrické**: druhý vznikne z prvního záměnou indexů 1 a 2.
- S rovnicemi bran $i_1 = (V - v_1)/R_1$ a $i_2 = -v_2/R_2$ jsou to čtyři rovnice pro čtyři neznámé.
- Model je přesný a rychlý, ale jen pro vedení **beze ztrát**.

**Odkud vztah je:** na bezeztrátovém vedení běží vlna vpřed a vzad. Pro vlnu vzad (od brány 2) platí, že veličina $v - Z_0 i$ (proud kladný ve směru 1 → 2) se po cestě nemění. Na bráně 1 je to $v_1 - Z_0 i_1$ v čase $t$, na bráně 2 (kde $i_2$ teče opačně) $v_2 + Z_0 i_2$ v čase $t - T_D$. Rovnost obou dává první rovnici.

**Příklad ze zdroje:** $Z_0 = 50\ \Omega$, $T_D = 1$ ns, $R_1 = 20\ \Omega$, $R_2 = 100\ \Omega$. Činitele odrazu jsou $\rho_1 = (20-50)/(20+50) = -0{,}429$ a $\rho_2 = (100-50)/(100+50) = 0{,}333$, vedení je tedy nepřizpůsobené na obou koncích a na výstupu jsou vidět odrazy.

## <del>Fyzikální LRCG model složený z jednotlivých sekcí</del>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/TransmissionLine6.pdf#page=6" target="_blank" rel="noopener">TransmissionLine6.pdf, s. 6–8</a></small></p>

> Podle zadavatele v testu nebude; doplněno pro úplnost podle zdroje.


![Model LRCG složený ze sekcí](magistr/B2M31IASA/img/vedeni_lrcg.svg)

*Překresleno podle: [TransmissionLine6.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6)*

Vedení se rozdělí na $n_{sect}$ stejných sekcí s podélnými prvky $l$, $r$ a příčnými $c$, $g$. Krajní podélné prvky jsou poloviční ($l/2$, $r/2$). Model umí i **ztráty**: $r = R_S/n_{sect}$, $g = G_P/n_{sect}$ ($R_S$ celkový podélný odpor, $G_P$ celkový příčný svod).

### <del>Charakteristická impedance vedení</del>

$$
Z_0(s) = \sqrt{\frac{r + sl}{g + sc}} \quad\xrightarrow{\ r = g = 0\ }\quad Z_0 = \sqrt{\frac{l}{c}}
$$

*Zdroj: [TransmissionLine6.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6)*

### <del>Zpoždění jedné sekce vedení</del>

$$
t_d = \frac{T_D}{n_{sect}} = \sqrt{lc}
\quad\Rightarrow\quad
l = \frac{T_D}{n_{sect}}\,Z_0, \qquad c = \frac{T_D}{n_{sect}}\,\frac{1}{Z_0}
$$

*Zdroj: [TransmissionLine6.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6)*

Kontrola dosazením: $l/c = Z_0^2$ a $lc = (T_D/n_{sect})^2$.

### <del>Kritérium pro stanovení počtu vnitřních sekcí vedení</del>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/TransmissionLine6.pdf#page=9" target="_blank" rel="noopener">TransmissionLine6.pdf, s. 9–10</a></small></p>


Rozhoduje poměr periody nejvyšší význačné harmonické $1/f_{max}$ a zpoždění jedné sekce $t_d$:

| Kritérium | Požadovaný poměr |
|---|---|
| standardní | o řád, tj. asi 10 |
| Giacolettovo | nejméně $2\pi$ |
| praktický kompromis | **8** |

$$
\frac{1/f_{max}}{T_D/n_{sect}} = 8 \quad\Rightarrow\quad \boxed{n_{sect} = 8\,T_D f_{max}}
$$

*Zdroj: [TransmissionLine6.pdf, s. 9–10](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9)*

Kontrola: pro čtvrtvlnné vedení je $T_D = 1/(4f_{max})$, takže $n_{sect} = 2$. **Příklad:** $T_D = 1$ ns, $f_{max} = 1$ GHz → 8 sekcí, pro 50 Ω je $l = 6{,}25$ nH a $c = 2{,}5$ pF.
