# 13 – Základní zesilovací stupně CMOS

Značení: $r_{ds}=1/g_{ds}$, $g_s$ = vliv substrátu ($g_{mb}$) [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40).

> **⚡ Rychlé shrnutí**
>
> - **CS:** zisk $-g_{m1}(r_{ds1}\parallel r_{ds2})$, velký vstupní i výstupní odpor. Hlavní zesilovací stupeň [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36).
> - **CD (sledovač):** zisk pod 1 hlavně kvůli body efektu, malý výstupní odpor $\approx\frac{1}{g_m+g_s}$. Buffer [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40).
> - **CG:** zisk kladný, malý vstupní odpor $\approx\frac{1}{g_m+g_s}$. Kaskoda, proudový vstup [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43).
> - Aktivní zátěž dá velký odpor při malém úbytku [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **CMOS** | technologie s NMOS i PMOS na jednom čipu (Complementary MOS) |
| **CS** | stupeň se společným sourcem, česky společný zdroj (Common Source) |
| **CD** | stupeň se společným drainem, jinak sledovač (Common Drain) |
| **CG** | stupeň se společným gatem, česky společné hradlo (Common Gate) |
| **OZ** | operační zesilovač |

![Tři zesilovací stupně](magistr/B2M34NAIO/img/zesilovaci-stupne.svg)

*Překresleno podle: [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35), [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38), [[3, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42)*

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13), [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35), [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36), [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40), [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41), [[3, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Přehled

| | CS (společný source) | CD (společný drain, sledovač) | CG (společný gate) |
|---|---|---|---|
| Vstup / výstup | gate / drain | gate / source | source / drain |
| Napěťový zisk | $-g_{m1}(r_{ds1}\parallel r_{ds2})$ | $\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds1}+g_{ds2}}<1$ | velký, kladný |
| Vstupní odpor | velmi velký | velmi velký | **malý**, asi $\frac{1}{g_{m1}+g_{s1}}$ |
| Výstupní odpor | velký, $r_{ds1}\parallel r_{ds2}$ | **malý**, asi $\frac{1}{g_{m1}+g_{s1}}$ | velký |
| Použití | hlavní zisk, 2. stupeň OZ | napěťový buffer, posun úrovně | zakončení vedení 50 Ω, proudový vstup, kaskoda |

CS [[3, s. 33–36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), CD [[3, s. 37–40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), CG [[3, s. 41–43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41). Výstupní odpor CD a vstupní odpor CG jsou zjednodušené, *[vlastní úprava]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 33–36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [[3, s. 37–40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), [[3, s. 41–43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Společný source a proč aktivní zátěž

Motivace [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33): odpor 1 MΩ s proudem 100 µA by potřeboval úbytek $10^6\cdot10^{-4}$ = **100 V**. Tranzistor v saturaci dá velký dynamický odpor $r_{ds2}$ při úbytku jen $V_{DSAT}$ *[vlastní úvaha]*.

**Aktivní zátěž je M2.** Tvoří zrcadlo s M3, který je zapojený jako dioda a teče jím $I_{ref}$. Ten určí klidový proud stupně [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35).

**Odvození:** zdroj M1 i M2 je signálově na zemi, hradlo M2 má stálé napětí (drží ho M3). Proud $g_{m1}v_{in}$ teče do $r_{ds1}\parallel r_{ds2}$ [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36):

$$
A_V=-g_{m1}(r_{ds1}\parallel r_{ds2})=-\frac{g_{m1}}{g_{ds1}+g_{ds2}}
$$

![Společný source s napětími a proudy](magistr/B2M34NAIO/img/karta-cs.svg)

*Vlastní obrázek podle [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35); zeleně napětí, červeně proudy*

![Náhradní obvod společného source](magistr/B2M34NAIO/img/karta-cs-nahradni.svg)

*Vlastní obrázek podle [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36); zeleně napětí, červeně proudy*

Protože $g_{m1}\propto\sqrt I$ a $r_{ds}\propto1/I$, zisk s proudem **klesá** jako $1/\sqrt I$ *[vlastní odvození podle* [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)*]*. Oba tranzistory musí být v saturaci: rozkmit od $V_{DSAT1}$ do $V_{DD}-V_{DSAT2}$ *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35), [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Společný drain (sledovač)

**Odvození:** $v_{gs}=v_{in}-v_{out}$ a zdroj substrátu dává $-g_{s1}v_{out}$. Rovnice výstupního uzlu [[3, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=39), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40):

$$
\begin{gathered}g_{m1}(v_{in}-v_{out})-g_{s1}v_{out}-(g_{ds1}+g_{ds2})v_{out}=0\ \\[6pt] \Rightarrow\ A_V=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds1}+g_{ds2}}\end{gathered}
$$

![Sledovač s napětími a proudy](magistr/B2M34NAIO/img/karta-cd.svg)

*Vlastní obrázek podle [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38); zeleně napětí, červeně proudy*

![Náhradní obvod sledovače](magistr/B2M34NAIO/img/karta-cd-nahradni.svg)

*Vlastní obrázek podle [[3, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=39); zeleně napětí, červeně proudy*

- $g_{s1}$ je podle přednášky 5–10 % $g_{m1}$ a $g_{ds}$ asi desetina $g_{s1}$. **Hlavní důvod zisku pod 1 je tedy body effect.** [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)
- Výstup leží stejnosměrně o $V_{GS1}$ níž než vstup [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), *[vlastní úvaha]*.
- Proudové zesílení ≫ 1 [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37).
- Body effect odstraní spojení bulku se source, což jde jen v oddělené jámě *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38), [[3, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=39), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Společný gate

**$R_L$ je zátěž na drainu M1.** Je to výstupní odpor aktivní zátěže M2, tedy $R_L=r_{ds2}$ [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43). Vstupní odpor pak je:

$$
r_{in}=\frac{1+R_L/r_{ds1}}{g_{m1}+g_{s1}+g_{ds1}}\approx\frac{1}{g_{m1}+g_{s1}}\left(1+\frac{R_L}{r_{ds1}}\right)
$$

*Vlastní vyjádření ze jmenovatele zisku na [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)*

![Společný gate s napětími a proudy](magistr/B2M34NAIO/img/karta-cg.svg)

*Vlastní obrázek podle [[3, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42); zeleně napětí, červeně proudy*

![Náhradní obvod společného gate](magistr/B2M34NAIO/img/karta-cg-nahradni.svg)

*Vlastní obrázek podle [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43); zeleně napětí, červeně proudy*

Zisk od zdroje signálu s vodivostí $G_S$, $G_L=1/R_L$ [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43):

$$
A_V=\underbrace{\frac{G_S}{G_S+\dfrac{g_{m1}+g_{s1}+g_{ds1}}{1+g_{ds1}/G_L}}}_{\text{vstupní dělič}}\cdot\frac{g_{m1}+g_{s1}+g_{ds1}}{G_L+g_{ds1}}
$$

> [!important] Chyták
>
> S aktivní zátěží $R_L\approx r_{ds1}$ je $r_{in}$ **dvojnásobný**, asi $2/g_m$, ne $1/g_m$ *[vlastní odvození podle* [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)*]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Vlastní příklad

$g_{m1}$ = 1 mS, $g_{s1}$ = 0,1 mS, $r_{ds1}=r_{ds2}$ = 100 kΩ *[vlastní zadání]*.

**1. Společný source (CS)** *[vlastní odvození podle* [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)*]*

$$
\begin{aligned}
A_V&=-g_{m1}\,(r_{ds1}\parallel r_{ds2})\\[4pt]
&=-1\ \mathrm{mS}\cdot50\ \mathrm{k}\Omega \\[4pt]
&=\mathbf{-50}\ (34\ \mathrm{dB})
\end{aligned}
$$

**2. Společný drain (CD)** *[vlastní odvození podle* [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)*]*: bez body efektu by vyšlo 0,98.

$$
\begin{aligned}
A_V&=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds1}+g_{ds2}}\\[4pt]
&=\frac{1}{1+0{,}1+0{,}01+0{,}01}\\[4pt]
&=\mathbf{0{,}89}
\end{aligned}
$$

**3. Společný gate (CG)** *[vlastní odvození podle* [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)*]*: pro 50 Ω bych potřeboval $g_m$ kolem 20 mS a malou zátěž.

$$
\begin{aligned}
r_{in}&=\frac{2}{g_{m1}+g_{s1}}\\[4pt]
&=\frac{2}{1{,}1\ \mathrm{mS}}\\[4pt]
&=\mathbf{1{,}8}\ \mathrm{k}\Omega 
\end{aligned}
$$

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
