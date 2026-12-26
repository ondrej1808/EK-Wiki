# 25 Layout a párování prvků

*Zdroj:* [`Layout02.pdf`](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006) (F. Maloberti, 38 s.), [`Current_Mirrors_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4) (s. [4–10](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [18–22](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18)), [`Weak-inversion_in_analog_design.pdf`](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17) (s. [17](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17), [22–26](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=22)). Zkoušková odpověď: [otázka 9](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27a-otazky-2-cast-zkousky.md).

Analogové obvody stojí na **poměrech** (zrcadla, SC, R–2R, translineární smyčky). Absolutní hodnoty se mění o ±20 %, poměry lze dodržet na 0,1–1 %.

![Prokládání a společné těžiště](magistr/B2M31IASA/img/layout_parovani.svg)

*Podle: Layout02.pdf, s. 14, 18 a 20 (jen Moodle)*

| Technika | Co potlačí |
|---|---|
| **prsty** (fingers) | rozdělí široký tranzistor, zmenší odpor hradla a kapacitu drainu |
| **prokládání** ABBA | lineární gradient v jednom směru |
| **společné těžiště** (common centroid) 2×2 | lineární gradient v obou směrech |
| **dummy prvky** na okrajích | nestejné leptání okrajů |
| stejná orientace a okolí | anizotropii a mechanické napětí |
| stejné spoje a kontakty | rozdíl odporů a kapacit |
| **ochranný prstenec** (guard ring) | proudy v substrátu, rušení, latch-up |
| jednotkové prvky | systematickou chybu rozměru $\Delta W$, $\Delta L$ |

**Proč funguje ABBA:** při lineárním gradientu $P(x) = P_0+gx$ na pozicích 1–4 je součet pro A (1 + 4) $2P_0+5g$ a pro B (2 + 3) také $2P_0+5g$. Uspořádání AABB dá $3g$ proti $7g$.

**Náhodná chyba** klesá s plochou.

> [!warning] Mimo podklady
>
> Pelgromův vztah: $\sigma(\Delta U_T) = \dfrac{A_{VT}}{\sqrt{WL}}$. Pro $A_{VT}$ = 5 mV·µm a plochu 100 µm² je σ = 0,5 mV. Dvojnásobná přesnost stojí čtyřnásobnou plochu.

![Layout zrcadel NMOS a PMOS s dummy, vrstvy podle gpdk180](magistr/B2M31IASA/img/cm_layout.svg)

*Podle: [Current_Mirrors_EN.pdf, s. 18](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18); vrstvy gpdk180 a dummy doplněné*

![Layout zrcadel NPN a PNP s dummy, obecný náčrtek](magistr/B2M31IASA/img/cm_layout_bjt.svg)

*Podle: [Current_Mirrors_EN.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4); dummy a PNP doplněné*

![Násobný výstup a poměr 3:2](magistr/B2M31IASA/img/cm_nasobne.svg)

*Překresleno podle: [Current_Mirrors_EN.pdf, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19); poměr [Current_Mirrors_EN.pdf, s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21)*

**Poměr 3:2** se kreslí jako 3 a 2 stejné jednotkové tranzistory, nikdy jako jeden s 1,5násobnou šířkou. U zrcadel se nikdy nepoužívá různé $L$. Ve slabé inverzi zhoršují souběh okrajové parazitní kanály (hump effect): používají se jen paralelní jednotky, případně kruhové tranzistory.

> [!important] Chytáky
>
> - Společné těžiště neřeší nelineární gradienty ani náhodné odchylky.
> - Přesný poměr kapacit vyžaduje i stejný poměr **obvodu a plochy** (jinak se projeví okrajová kapacita).
