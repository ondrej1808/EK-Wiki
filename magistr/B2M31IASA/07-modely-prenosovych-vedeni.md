# 7 <del>Modely přenosových vedení</del>

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení) [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).

## <del>Braninův model bezeztrátového přenosového vedení, symetrické vztahy</del>

> Podle zadavatele v testu nebude; doplněno pro úplnost podle zdroje [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).

![Braninův model bezeztrátového vedení](magistr/B2M31IASA/img/vedeni_branin.svg)

*Překresleno podle: [[63, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=1)*

Každá brána vedení se nahradí charakteristickou impedancí $Z_0$ v sérii se zdrojem napětí. Zdroj „pamatuje“, co se dělo na druhé bráně před dobou zpoždění $T_D$ [[63, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=1):

$$
\begin{aligned}
v_1(t) &= Z_0\, i_1(t) + v_2(t-T_D) + Z_0\, i_2(t-T_D)\\
v_2(t) &= Z_0\, i_2(t) + v_1(t-T_D) + Z_0\, i_1(t-T_D)
\end{aligned}
$$

[[63, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=3)

- $T_D$ [s] je zpoždění celého vedení, $Z_0$ [Ω] charakteristická impedance; oba proudy tečou **dovnitř** bran [[63, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=1).
- Vztahy jsou **symetrické**: druhý vznikne z prvního záměnou indexů 1 a 2 [[63, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=3).
- S rovnicemi bran $i_1 = (V - v_1)/R_1$ a $i_2 = -v_2/R_2$ jsou to čtyři rovnice pro čtyři neznámé [[63, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=3).
- Model je přesný a rychlý, ale jen pro vedení **beze ztrát** [[63, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=1), *[vlastní úvaha]*.

**Odkud vztah je:** na bezeztrátovém vedení běží vlna vpřed a vzad. Pro vlnu vzad (od brány 2) platí, že veličina $v - Z_0 i$ (proud kladný ve směru 1 → 2) se po cestě nemění. Na bráně 1 je to $v_1 - Z_0 i_1$ v čase $t$, na bráně 2 (kde $i_2$ teče opačně) $v_2 + Z_0 i_2$ v čase $t - T_D$. Rovnost obou dává první rovnici *[vlastní výpočet]*.

**Příklad ze zdroje** [[63, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=2), [[63, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=5): $Z_0 = 50\ \Omega$, $T_D = 1$ ns, $R_1 = 20\ \Omega$, $R_2 = 100\ \Omega$. Činitele odrazu na obou koncích *[vlastní výpočet]*:

$$
\rho_1 = \frac{20-50}{20+50} = -0{,}429
$$

$$
\rho_2 = \frac{100-50}{100+50} = 0{,}333
$$

Vedení je nepřizpůsobené na obou koncích a na výstupu jsou vidět odrazy [[63, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=5).

**Zdroje ke kapitole**

- [63] *Model přenosového vedení*: [[63, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=1), [[63, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=2), [[63, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=3), [[63, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=5)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## <del>Fyzikální LRCG model složený z jednotlivých sekcí</del>

> Podle zadavatele v testu nebude; doplněno pro úplnost podle zdroje [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).

![Model LRCG složený ze sekcí](magistr/B2M31IASA/img/vedeni_lrcg.svg)

*Překresleno podle: [[63, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6)*

Vedení se rozdělí na $n_{sect}$ stejných sekcí s podélnými prvky $l$, $r$ a příčnými $c$, $g$. Krajní podélné prvky jsou poloviční ($l/2$, $r/2$). Model umí i **ztráty**: $r = R_S/n_{sect}$, $g = G_P/n_{sect}$ ($R_S$ celkový podélný odpor, $G_P$ celkový příčný svod) [[63, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6).

### <del>Charakteristická impedance vedení</del>

$$
Z_0(s) = \sqrt{\frac{r + sl}{g + sc}} \quad\xrightarrow{\ r = g = 0\ }\quad Z_0 = \sqrt{\frac{l}{c}}
$$

*Zdroj: [[63, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6)*

### <del>Zpoždění jedné sekce vedení</del>

$$
t_d = \frac{T_D}{n_{sect}} = \sqrt{lc}
$$

$$
l = \frac{T_D}{n_{sect}}\,Z_0
$$

$$
c = \frac{T_D}{n_{sect}}\,\frac{1}{Z_0}
$$

*Zdroj: [[63, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6)*

Kontrola dosazením: $l/c = Z_0^2$ a $lc = (T_D/n_{sect})^2$ *[vlastní výpočet]*.

### <del>Kritérium pro stanovení počtu vnitřních sekcí vedení</del>

Rozhoduje poměr periody nejvyšší význačné harmonické $1/f_{max}$ a zpoždění jedné sekce $t_d$ [[63, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9):

| Kritérium | Požadovaný poměr |
|---|---|
| standardní | o řád, tj. asi 10 [[63, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9) |
| Giacolettovo | nejméně $2\pi$ [[63, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9) |
| praktický kompromis | **8** [[63, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9) |

$$
\frac{1/f_{max}}{T_D/n_{sect}} = 8 \quad\Rightarrow\quad \boxed{n_{sect} = 8\,T_D f_{max}}
$$

*Zdroj: [[63, s. 9–10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9)*

Kontrola: pro čtvrtvlnné vedení je $T_D = 1/(4f_{max})$, takže $n_{sect} = 2$ *[vlastní výpočet]*.

**Příklad** [[63, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=10): $T_D = 1$ ns, $f_{max} = 1$ GHz, $Z_0 = 50\ \Omega$. Počet sekcí a prvky jedné sekce *[vlastní výpočet]*:

$$
n_{sect} = 8\cdot1\ \text{ns}\cdot1\ \text{GHz} = 8
$$

$$
l = \frac{Z_0T_D}{n_{sect}} = \frac{50\ \Omega\cdot1\ \text{ns}}{8} = 6{,}25\ \text{nH}
$$

$$
c = \frac{T_D}{Z_0n_{sect}} = \frac{1\ \text{ns}}{50\ \Omega\cdot8} = 2{,}5\ \text{pF}
$$

**Zdroje ke kapitole**

- [63] *Model přenosového vedení*: [[63, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=6), [[63, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9), [[63, s. 9–10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=9), [[63, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TransmissionLine6.pdf&page=10)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

