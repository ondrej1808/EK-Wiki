# 3 Model JFET

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení) [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).

## Náhradní zapojení modelu, základní parametry

![Model tranzistoru JFET a jeho základní parametry](magistr/B2M31IASA/img/jfet_model.png)

*Model tranzistoru JFET a jeho základní parametry* ([[61, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=2))

**Zdroje ke kapitole**

- [61] *Model tranzistoru JFET*: [[61, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Výstupní charakteristiky (lineární a saturační oblast) a základní proudová rovnice (jen pro lineární oblast a pro případ $\gamma = 1$), umět <u>nakreslit charakteristiky JFET</u>

![Základní proudová rovnice a výstupní charakteristiky JFET](magistr/B2M31IASA/img/jfet_vystupni.png)

*Základní proudová rovnice a výstupní charakteristiky JFET* ([[61, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=7))

**Pro $\gamma = 1$ v lineární oblasti:**

$$
i_1 = (1+\lambda v_{\mathrm{DS}})\,\beta\left[2(v_{\mathrm{GS}} - V_T) - v_{\mathrm{DS}}\right] v_{\mathrm{DS}}
$$

*Zdroj: [[61, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=6)*

- **Lineární oblast:** pro malé $v_{\mathrm{DS}}$ se tranzistor chová jako odpor řízený napětím $v_{\mathrm{GS}}$ [[61, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=7), *[vlastní úvaha]*.
- **Saturace:** kanál je u drainu zaškrcen, proud už téměř neroste (jen mírný sklon daný $\lambda$) [[61, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=6), [[61, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=7).
- Hranice obou oblastí $v_{\mathrm{DS}} = v_{\mathrm{GS}} - V_T$ je parabola (červeně čárkovaně). Charakteristiky pro $v_{\mathrm{GS}} = 0$ a $v_{\mathrm{GS}} < 0$ – u N-JFET se proud záporným $v_{\mathrm{GS}}$ zmenšuje [[61, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=6), [[61, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=7).

**Zdroje ke kapitole**

- [61] *Model tranzistoru JFET*: [[61, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=6), [[61, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Zvyklost zadávání prahového napětí (vědět o stále přetrvávající chybě v SPICE)

- Podle tradice programů SPICE je **prahové napětí $V_T$ zadáváno záporné pro N-kanálový i pro P-kanálový JFET** [[61, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=8).
- To je chyba: fyzikálně musí být prahové napětí N-kanálového JFET záporné, ale **P-kanálového kladné** [[61, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=9).

**Zdroje ke kapitole**

- [61] *Model tranzistoru JFET*: [[61, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=8), [[61, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=9)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Teplotní vlastnosti, vědět, že je <u>JFET málo teplotně závislý a proč</u>, případně existence teplotně nezávislého bodu v charakteristikách

![Teplotní závislosti modelu JFET](magistr/B2M31IASA/img/jfet_teplota.png)

*Teplotní závislosti modelu JFET* ([[61, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=15))

$$
V_T' = V_T + \mathrm{vttc}\,(T' - T), \qquad
\beta' = \beta \cdot 1{,}01^{\,\mathrm{betatce}\,(T' - T)}
$$

*Zdroj: [[61, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=14)*

- Se změnou teploty se mění **dva jevy**: *pohyblivost nosičů náboje* (s teplotou klesá $\Rightarrow$ proud klesá) a *průřez kanálu* (mění se šířka ochuzené oblasti přechodu gatu, tj. $V_T$ $\Rightarrow$ proud roste) [[61, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=15), *[mimo podklady předmětu]*.
- Tyto jevy působí svým účinkem **proti sobě** $\Rightarrow$ <u>JFET je málo teplotně závislý</u> [[61, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=15), [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).
- V charakteristikách existuje **bod**, který je v relativně širokém intervalu teplot **teplotně nezávislý** – unikátní jev JFETu [[61, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=15).

**Zdroje ke kapitole**

- [61] *Model tranzistoru JFET*: [[61, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=14), [[61, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=15)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## <del>Šumový model, stačí znát osmitřetinový vztah pro šum kanálu</del>

> Podle zadavatele v testu nebude; doplněno pro úplnost [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).

$$
\overline{i^2_{DS}} = \left(\frac{8}{3}\,kT\,\frac{\partial i_D}{\partial v_{GS}} + k_f\,\frac{i_D^{a_f}}{f}\right)\Delta f
$$

*Zdroj: [[61, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=17)*

- První člen je **tepelný šum kanálu**: spektrální hustota $\frac{8}{3}kTg_m$, kde $g_m = \partial i_D/\partial v_{GS}$. Číslo 8/3 vznikne jako $\frac23\cdot 4kTg_m$ (činitel 2/3 platí pro saturaci) [[61, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=17), [[64, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23).
- Druhý člen je **blikavý šum** (1/f) [[61, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=17).
- Odpory $R_D$ a $R_S$ přidávají tepelný šum $4kT/R$ [[61, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=16).

**Zdroje ke kapitole**

- [61] *Model tranzistoru JFET*: [[61, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=16), [[61, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=17)
- [64] *Model MOSFET*: [[64, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

