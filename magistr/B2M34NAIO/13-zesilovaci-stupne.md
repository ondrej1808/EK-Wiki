# 13 – Základní zesilovací stupně CMOS

*Zdroj: přednáška [`03 Proudové zrcadlo` s. 32–43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=32) (Jakovenko). Značení: $r_{ds}=1/g_{ds}$, $g_s$ = vliv substrátu ($g_{mb}$).*

> **⚡ Rychlé shrnutí**
>
> - **CS:** zisk $-g_{m1}(r_{ds1}\parallel r_{ds2})$, velký vstupní i výstupní odpor. Hlavní zesilovací stupeň.
> - **CD (sledovač):** zisk pod 1 hlavně kvůli body efektu, malý výstupní odpor $\approx\frac{1}{g_m+g_s}$. Buffer.
> - **CG:** zisk kladný, malý vstupní odpor $\approx\frac{1}{g_m+g_s}$. Kaskoda, proudový vstup.
> - Aktivní zátěž dá velký odpor při malém úbytku.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **CMOS** | technologie s NMOS i PMOS na jednom čipu (Complementary MOS) |
| **CS** | stupeň se společným sourcem |
| **CD** | stupeň se společným drainem (sledovač) |
| **CG** | stupeň se společným gatem |
| **OZ** | operační zesilovač |

![Tři zesilovací stupně](magistr/B2M34NAIO/img/zesilovaci-stupne.svg)

*Zdroj: [03, s. 35](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35); [03, s. 38](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38); [03, s. 42](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42)*

## Přehled

| | CS (společný source) | CD (společný drain, sledovač) | CG (společný gate) |
|---|---|---|---|
| Vstup / výstup | gate / drain | gate / source | source / drain |
| Napěťový zisk | $-g_{m1}(r_{ds1}\parallel r_{ds2})$ | $\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds1}+g_{ds2}}<1$ | velký, kladný |
| Vstupní odpor | velmi velký | velmi velký | **malý**, asi $\frac{1}{g_{m1}+g_{s1}}$ |
| Výstupní odpor | velký, $r_{ds1}\parallel r_{ds2}$ | **malý**, asi $\frac{1}{g_{m1}+g_{s1}}$ | velký |
| Použití | hlavní zisk, 2. stupeň OZ | napěťový buffer, posun úrovně | zakončení vedení 50 Ω, proudový vstup, kaskoda |

*Zdroj: CS [03, s. 33–36](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33); CD [03, s. 37–40](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37); CG [03, s. 41–43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41)*

## Společný source a proč aktivní zátěž

Motivace ([03, s. 33](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33)): odpor 1 MΩ s proudem 100 µA by potřeboval úbytek $10^6\cdot10^{-4}$ = **100 V**. Tranzistor v saturaci dá velký dynamický odpor $r_{ds2}$ při úbytku jen $V_{DSAT}$.

**Odvození:** zdroj M1 i M2 je signálově na zemi, hradlo M2 má stálé napětí. Proud $g_{m1}v_{in}$ teče do $r_{ds1}\parallel r_{ds2}$:

$$
A_V=-g_{m1}(r_{ds1}\parallel r_{ds2})=-\frac{g_{m1}}{g_{ds1}+g_{ds2}}
$$

*Zdroj: [03, s. 36](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)*

Protože $g_{m1}\propto\sqrt I$ a $r_{ds}\propto1/I$, zisk s proudem **klesá** jako $1/\sqrt I$. Oba tranzistory musí být v saturaci: rozkmit od $V_{DSAT1}$ do $V_{DD}-V_{DSAT2}$.

## Společný drain (sledovač)

**Odvození:** $v_{gs}=v_{in}-v_{out}$ a zdroj substrátu dává $-g_{s1}v_{out}$. Rovnice výstupního uzlu:

$$
g_{m1}(v_{in}-v_{out})-g_{s1}v_{out}-(g_{ds1}+g_{ds2})v_{out}=0\ \Rightarrow\ A_V=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds1}+g_{ds2}}
$$

*Zdroj: [03, s. 40](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)*

- $g_{s1}$ je podle přednášky 5–10 % $g_{m1}$ a $g_{ds}$ asi desetina $g_{s1}$. **Hlavní důvod zisku pod 1 je tedy body effect.**
- Výstup leží stejnosměrně o $V_{GS1}$ níž než vstup.
- Proudové zesílení ≫ 1.
- Body effect odstraní spojení bulku se source, což jde jen v oddělené jámě (*mimo podklady*).

## Společný gate

Vstupní odpor při zátěži $R_L$ (= $r_{ds2}$):

$$
r_{in}=\frac{1+R_L/r_{ds1}}{g_{m1}+g_{s1}+g_{ds1}}\approx\frac{1}{g_{m1}+g_{s1}}\left(1+\frac{R_L}{r_{ds1}}\right)
$$

*Vlastní vyjádření ze jmenovatele zisku na [03, s. 43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)*

Zisk od zdroje signálu s vodivostí $G_S$, $G_L=1/R_L$:

$$
A_V=\underbrace{\frac{G_S}{G_S+\dfrac{g_{m1}+g_{s1}+g_{ds1}}{1+g_{ds1}/G_L}}}_{\text{vstupní dělič}}\cdot\frac{g_{m1}+g_{s1}+g_{ds1}}{G_L+g_{ds1}}
$$

*Zdroj: [03, s. 43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)*

> [!important] Chyták
>
> S aktivní zátěží $R_L\approx r_{ds1}$ je $r_{in}$ **dvojnásobný**, asi $2/g_m$, ne $1/g_m$.

## Vlastní příklad

$g_{m1}$ = 1 mS, $g_{s1}$ = 0,1 mS, $r_{ds1}=r_{ds2}$ = 100 kΩ.

- **CS:** $A_V=-1\,\text{m}\cdot50\,\text{k}$ = **−50** (34 dB).
- **CD:** $A_V=\frac{1}{1+0{,}1+0{,}01+0{,}01}$ = **0,89**; bez body efektu by bylo 0,98.
- **CG:** $r_{in}\approx\frac{2}{1{,}1\,\text{m}}$ = **1,8 kΩ**. Pro 50 Ω bych potřeboval $g_m$ kolem 20 mS a malou zátěž.
