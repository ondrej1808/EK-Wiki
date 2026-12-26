# 3 Model JFET

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení).

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/JFET6.pdf#page=1" target="_blank" rel="noopener">JFET6.pdf</a></small></p>

## Náhradní zapojení modelu, základní parametry

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/JFET6.pdf#page=3" target="_blank" rel="noopener">JFET6.pdf, s. 2–3</a></small></p>

![Model tranzistoru JFET a jeho základní parametry](magistr/B2M31IASA/img/jfet_model.png)

*Zdroj: [JFET6.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=2)*

*Model tranzistoru JFET a jeho základní parametry*

## ⭐ Výstupní charakteristiky (lineární a saturační oblast) a základní proudová rovnice (jen pro lineární oblast a pro případ $\gamma = 1$), umět <u>nakreslit charakteristiky JFET</u>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/JFET6.pdf#page=6" target="_blank" rel="noopener">JFET6.pdf, s. 5–7</a></small></p>

![Základní proudová rovnice a výstupní charakteristiky JFET](magistr/B2M31IASA/img/jfet_vystupni.png)

*Zdroj: [JFET6.pdf, s. 7](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=7)*

*Základní proudová rovnice a výstupní charakteristiky JFET*

**Pro $\gamma = 1$ v lineární oblasti:**

$$
i_1 = (1+\lambda v_{\mathrm{DS}})\,\beta\left[2(v_{\mathrm{GS}} - V_T) - v_{\mathrm{DS}}\right] v_{\mathrm{DS}}
$$

*Zdroj: [JFET6.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=6)*

- **Lineární oblast:** pro malé $v_{\mathrm{DS}}$ se tranzistor chová jako odpor řízený napětím $v_{\mathrm{GS}}$.
- **Saturace:** kanál je u drainu zaškrcen, proud už téměř neroste (jen mírný sklon daný $\lambda$).
- Hranice obou oblastí $v_{\mathrm{DS}} = v_{\mathrm{GS}} - V_T$ je parabola (červeně čárkovaně). Charakteristiky pro $v_{\mathrm{GS}} = 0$ a $v_{\mathrm{GS}} < 0$ – u N-JFET se proud záporným $v_{\mathrm{GS}}$ zmenšuje.

## Zvyklost zadávání prahového napětí (vědět o stále přetrvávající chybě v SPICE)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/JFET6.pdf#page=9" target="_blank" rel="noopener">JFET6.pdf, s. 8–10</a></small></p>

- Podle tradice programů SPICE je **prahové napětí $V_T$ zadáváno záporné pro N-kanálový i pro P-kanálový JFET**.

## ⭐ Teplotní vlastnosti, vědět, že je <u>JFET málo teplotně závislý a proč</u>, případně existence teplotně nezávislého bodu v charakteristikách

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/JFET6.pdf#page=14" target="_blank" rel="noopener">JFET6.pdf, s. 14–15</a></small></p>

![Teplotní závislosti modelu JFET](magistr/B2M31IASA/img/jfet_teplota.png)

*Zdroj: [JFET6.pdf, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=15)*

*Teplotní závislosti modelu JFET*

$$
V_T' = V_T + \mathrm{vttc}\,(T' - T), \qquad
\beta' = \beta \cdot 1{,}01^{\,\mathrm{betatce}\,(T' - T)}
$$

*Zdroj: [JFET6.pdf, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=14)*

- Se změnou teploty se mění **dva jevy**: *pohyblivost nosičů náboje* (s teplotou klesá $\Rightarrow$ proud klesá) a *průřez kanálu* (mění se šířka ochuzené oblasti přechodu gatu, tj. $V_T$ $\Rightarrow$ proud roste).
- Tyto jevy působí svým účinkem **proti sobě** $\Rightarrow$ <u>JFET je málo teplotně závislý</u>.
- V charakteristikách existuje **bod**, který je v relativně širokém intervalu teplot **teplotně nezávislý** – unikátní jev JFETu.

## <del>Šumový model, stačí znát osmitřetinový vztah pro šum kanálu</del>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/JFET6.pdf#page=17" target="_blank" rel="noopener">JFET6.pdf, s. 16–17</a></small></p>

> Podle zadavatele v testu nebude; doplněno pro úplnost.

$$
\overline{i^2_{DS}} = \left(\frac{8}{3}\,kT\,\frac{\partial i_D}{\partial v_{GS}} + k_f\,\frac{i_D^{a_f}}{f}\right)\Delta f
$$

*Zdroj: [JFET6.pdf, s. 17](pdfviewer.html?file=magistr/B2M31IASA/pdf/JFET6.pdf&page=17)*

- První člen je **tepelný šum kanálu**: spektrální hustota $\frac{8}{3}kTg_m$, kde $g_m = \partial i_D/\partial v_{GS}$. Číslo 8/3 vznikne jako $\frac23\cdot 4kTg_m$ (činitel 2/3 platí pro saturaci).
- Druhý člen je **blikavý šum** (1/f).
- Odpory $R_D$ a $R_S$ přidávají tepelný šum $4kT/R$.
