# 25 Layout a párování prvků

Analogové obvody stojí na **poměrech** (zrcadla, SC, R–2R, translineární smyčky). Absolutní hodnoty se mění o ±20 %, poměry lze dodržet na 0,1–1 % *[mimo podklady předmětu]*.

![Prokládání a společné těžiště](magistr/B2M31IASA/img/layout_parovani.svg)

*Podle:* [[35, s. 14]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=14), [[35, s. 18]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=18), [[35, s. 20]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=20)

| Technika | Co potlačí |
|---|---|
| **prsty** (fingers) | rozdělí široký tranzistor, zmenší odpor hradla a kapacitu drainu [[35, s. 10]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=10), [[35, s. 11]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=11) |
| **prokládání** ABBA | lineární gradient v jednom směru [[35, s. 13]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=13), [[35, s. 14]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=14) |
| **společné těžiště** (common centroid) 2×2 | lineární gradient v obou směrech [[35, s. 17]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=17), [[35, s. 18]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=18) |
| **dummy prvky** na okrajích | jiné okolí krajních prvků (nestejné leptání) [[35, s. 20]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=20), *[mimo podklady předmětu]* |
| stejná orientace a okolí | anizotropii a mechanické napětí [[35, s. 8]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=8), [[35, s. 9]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=9), *[mimo podklady předmětu]* |
| stejné spoje a kontakty | rozdíl odporů a kapacit [[35, s. 21]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=21) |
| **ochranný prstenec** (guard ring) | proudy v substrátu, rušení, latch-up [[35, s. 3]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=3), *[mimo podklady předmětu]* |
| jednotkové prvky | systematickou chybu rozměru $\Delta W$, $\Delta L$ [[10, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=10), *[vlastní úvaha]* |

**Proč funguje ABBA:** při lineárním gradientu $P(x) = P_0+gx$ na pozicích 1–4 je součet pro A (1 + 4) $2P_0+5g$ a pro B (2 + 3) také $2P_0+5g$. Uspořádání AABB dá $3g$ proti $7g$ *[vlastní výpočet podle* [[35, s. 14]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=14)*]*.

**Náhodná chyba** klesá s odmocninou z plochy [[65, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=8).

> [!note] Číselný příklad
>
> Pelgromův vztah: $\sigma(\Delta U_T) = \dfrac{A_{VT}}{\sqrt{WL}}$. Pro $A_{VT}$ = 5 mV·µm a plochu 100 µm² je σ = 0,5 mV. Dvojnásobná přesnost stojí čtyřnásobnou plochu [[65, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=8), *[vlastní výpočet]*.

![Layout zrcadel NMOS a PMOS s dummy, vrstvy podle gpdk180](magistr/B2M31IASA/img/cm_layout.svg)

*Podle: [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18); vrstvy gpdk180 a dummy doplněné*

![Layout zrcadel NPN a PNP s dummy, obecný náčrtek](magistr/B2M31IASA/img/cm_layout_bjt.svg)

*Podle: [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4); dummy a PNP doplněné*

![Násobný výstup a poměr 3:2](magistr/B2M31IASA/img/cm_nasobne.svg)

*Překresleno podle: [[10, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19); poměr [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21)*

**Poměr 3:2** se kreslí jako 3 a 2 stejné jednotkové tranzistory, nikdy jako jeden s 1,5násobnou šířkou. U zrcadel se nepoužívá různé $L$ [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22). 

Ve slabé inverzi zhoršují souběh okrajové parazitní kanály (hump effect): používají se jen paralelní jednotky, případně kruhové tranzistory [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), *[vlastní úvaha]* [[2, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=22), [[2, s. 26]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=26).

> [!important] Chytáky
>
> - Společné těžiště vyrovná gradient jen v prvním přiblížení [[35, s. 17]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=17), neřeší náhodné odchylky *[vlastní úvaha]*.
> - Přesný poměr kapacit vyžaduje i stejný poměr **obvodu a plochy** (jinak se projeví okrajová kapacita) *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [2] DELLEA, M. *Weak-Inversion in Analog Design*: [[2, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=22), [[2, s. 26]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=26)
- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [[10, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=10), [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18), [[10, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19), [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22)
- [35] MALOBERTI, F. *Layout of Analog CMOS Integrated Circuit. Part 2: Transistors and Basic Cells Layout*: [[35, s. 3]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=3), [[35, s. 8]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=8), [[35, s. 9]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=9), [[35, s. 10]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=10), [[35, s. 11]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=11), [[35, s. 13]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=13), [[35, s. 14]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=14), [[35, s. 17]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=17), [[35, s. 18]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=18), [[35, s. 20]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=20), [[35, s. 21]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006#page=21)
- [65] BUCHER, M., LALLEMENT, C., ENZ, C., THÉODOLOZ, F. a KRUMMENACHER, F. *The EPFL-EKV MOSFET Model Equations for Simulation: Model Version 2.6, Revision II*: [[65, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

