# 9 – Layout analogových obvodů

> **⚡ Rychlé shrnutí**
>
> - Shoda: stejná orientace, stejné jednotky, dummy po obvodu, symetrické spoje [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28).
> - **ABBA** (common centroid) vyruší lineární gradient, ABAB ne [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29).
> - Prsty zmenší odpor hradla a kapacitu drainu [[23, s. 10]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 11]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006).
> - WPE a STI posouvají $V_{TH}$ a proud: držet odstup od jámy, souvislá difúze s dummy [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36).
> - Anténní efekt: dioda nebo přeskok do vyššího kovu. Latch-up: husté tapy a guard ringy [[20]](https://en.wikipedia.org/wiki/Antenna_effect), [[21]](https://en.wikipedia.org/wiki/Latch-up).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **ABBA** | prokládání se společným těžištěm obou tranzistorů |
| **ABAB** | střídavé prokládání, těžiště se liší |
| **WPE** | vliv blízké hrany jámy na práh (Well Proximity Effect) |
| **STI** | izolační příkop z oxidu (Shallow Trench Isolation) |
| **VSSA** | zem analogové části |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **VDDA** | kladné napájení analogové části |
| **DP** | diferenční pár (Differential Pair) |
| **DUM** | dummy, nefunkční tranzistor na kraji |
| **nCM** | NMOS proudové zrcadlo (Current Mirror) |
| **OZ** | operační zesilovač |
| **IR** | úbytek napětí na odporu vodiče ($I\cdot R$) |
| **OTA** | transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud |
| **LOD** | vliv délky difúze (Length of Diffusion) |
| **SA, SB** | vzdálenosti hradla od hrany STI na obou stranách |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |
| **LV** | nízkonapěťový tranzistor (tenčí oxid) |
| **CM** | proudové zrcadlo (Current Mirror) |
| **SOI** | křemík na izolantu (Silicon on Insulator) |
| **PNP** | bipolární tranzistor PNP |
| **NPN** | bipolární tranzistor NPN |
| **VDD** | kladné napájení |
| **VSS** | záporné napájení nebo zem |
| **ESD** | elektrostatický výboj |
| **PTAP** | kontakt P-substrátu na VSS |
| **NTAP** | kontakt N-jámy na VDD |
| **AABB** | stejné prsty vedle sebe, těžiště se liší |
| **BAAB** | prokládání se společným těžištěm, stejné jako ABBA |
| **GND** | zem |

**Zdroje ke kapitole**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)
- [20] *Antenna effect*: [[20]](https://en.wikipedia.org/wiki/Antenna_effect)
- [21] *Latch-up*: [[21]](https://en.wikipedia.org/wiki/Latch-up)
- [23] MALOBERTI, F. *Layout of Analog CMOS Integrated Circuit. Part 2: Transistors and Basic Cells Layout*: [[23, s. 10]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 11]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Matching

Přesná zrcadla potřebují chybu poměru pod 0,1 %, zatímco rozptyl procesu přes čip přesahuje 10 % [[15, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=26). Záchranou je shoda **sousedních** prvků *[vlastní úvaha]*.

**Čtyři zlatá pravidla [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28):**
1. **Stejná orientace** a stejný směr proudu [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28) (implantace jde pod úhlem asi 7°, takže source a drain nejsou rovnocenné) [[23, s. 9]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006).
2. **Pole jednotkových buněk**, poměry počtem kusů [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28).
3. **Dummy po obvodu.**
4. **Symetrický routing**, stejné parazitní odpory a kapacity [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28).

![Uspořádání shodných tranzistorů](magistr/B2M34NAIO/img/matching.svg)

*Překresleno podle: [[15, s. 29–30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29); 2D rozložení [[6, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21)*

| | Interdigitace ABAB | Common centroid ABBA, 2D |
|---|---|---|
| Těžiště | liší se | shodná |
| Lineární gradient | **zbytková chyba 1. řádu** | vyruší se (v x; 2D i v y) |
| Propoje | krátké, malé parazity | složitější, víc kovů a plochy |

Srovnání [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29).

**Důkaz pro gradient:** prvek na pozici $x$ má chybu $g\cdot x$. AABB: A = 0 + 1, B = 2 + 3, rozdíl $4g$. ABAB: A = 0 + 2, B = 1 + 3, rozdíl $2g$. ABBA: A = 0 + 3, B = 1 + 2, rozdíl **0**. Gradienty vyššího řádu common centroid neodstraní *[vlastní výpočet]*.

**Dummy:** krajní prst má jiné okolí (leptání polykřemíku, STI, WPE) [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34). Přidám tranzistor, který nepracuje, s hradlem, drainem, sourcem i bulkem na VSSA (PMOS na VDDA). Nesmí zůstat plovoucí a přidává parazitní kapacitu [[15, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=24), [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30).

**Příklady z řešení úkolu hw09:** DP `DUM A B B A DUM`; nCM `DUM M1 M1 M1 M15 M2 M16 M1 M1 M1 DUM` symetricky kolem reference M2 *[vlastní výsledek, domácí úkol hw09]*.

**Vzory z přednášek:**

| Struktura | Uspořádání | Slide |
|---|---|---|
| diferenční pár | dvě řady **ABBA / BAAB**, dummy kolem | [[6, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21) |
| zrcadlo 1 : 2 | dvě řady **B A B / B A B** nebo jedna B A B B A B | [[3, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12), [[6, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=22) |
| zrcadlo 5 : 1 | jednotky 5 + 1, **ne** jeden široký tranzistor | [[6, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20) |
| OZ | řada zrcadla M3, M4 a M6; řada páru M1/M2; řada zdrojů M5, M7, M8; $C_C$ vedle | [[2, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=15) |

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=15)
- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20), [[6, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21), [[6, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=22)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=24), [[15, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=26), [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 29–30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34)
- [23] MALOBERTI, F. *Layout of Analog CMOS Integrated Circuit. Part 2: Transistors and Basic Cells Layout*: [[23, s. 9]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Kterou parazitní kapacitu a kde hlídat

| Místo | Opatření |
|---|---|
| uzel s velkou impedancí (výstup 1. stupně) | krátký spoj, malý drain |
| napájení | široký kov, víc prokovů |
| diferenční pár | symetrické spoje obou větví |
| široký tranzistor (M6) | víc prstů |
| cesta přes $C_C$ | krátká |

Přehled opatření [[6, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23), [[6, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=24).

**Čtvercový (prstencový) tranzistor** má drain uprostřed uzavřeného hradla: menší kapacita drainu. Další tvary (vafle, vlna, elipsa) šetří plochu nebo odpor [[2, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=16), [[6, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=25).

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=16)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23), [[6, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=24), [[6, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Přeslechy a integrita signálu

- **Agresor** (rychle se měnící vodič) přes vazební kapacitu ovlivní **oběť**: impulz na klidném vodiči, zrychlení nebo zpomalení hrany, až logická chyba [[2, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=18).
- Obrana: omezit délku souběhu, zvětšit mezery, **stínění** uzemněným vodičem, citlivé uzly daleko od číslicových [[2, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=19).
- V moderních technologiích je zpoždění spojů větší než zpoždění hradel [[1, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41).
- **IR drop:** statický z průměrného proudu, dynamický ze špiček. Pravidlo na slidu: maximální dynamický = 2× maximální statický [[1, s. 46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=46).
- **Elektromigrace:** velká proudová hustota posouvá atomy kovu *[mimo podklady předmětu]*; proto široké kovy a víc prokovů [[6, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23).

![Přeslech mezi vodiči a stínění](magistr/B2M34NAIO/img/karta-preslech.svg)

*Vlastní obrázek podle [[2, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=18), [[2, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=19)*

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41), [[1, s. 46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=46)
- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=18), [[2, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=19)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Vícenásobné prsty

Tranzistor W rozdělím na $n$ prstů šířky $W/n$:

- **Menší odpor hradla:** $R_G\propto\frac{W}{n^2L}$ [[23, s. 10]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006).
- **Menší kapacita drainu:** sousední prsty sdílejí difúzi. Při 2 prstech s drainem uprostřed je $C_{DB}$ zhruba **poloviční**. Sudý počet prstů: jedna elektroda na obou krajích, na kraj dávám source [[23, s. 11]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), *[vlastní úvaha]*.
- Lepší tvar buňky a možnost prokládat *[vlastní úvaha]*.

![Rozdělení tranzistoru na prsty](magistr/B2M34NAIO/img/karta-prsty.svg)

*Vlastní obrázek podle [[6, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23)*

**Kontakty:** mnoho malých místo jednoho velkého (rovnější kov, menší riziko mikrotrhlin a elektromigrace) *[vlastní úvaha]*. Cvičení [[23, s. 7]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006) (kontakt 0,5; mezera 0,4; okraj difúze 0,6 µm): $N=\left\lfloor\dfrac{W-2\cdot0{,}6+0{,}4}{0{,}9}\right\rfloor$ → W = 50: **54**, 52: **56**, 60: **65** kontaktů *[vlastní řešení]*.

**Stack layout:** tranzistory dvoustupňového OTA rozdělím do pásů se stejnou šířkou prstu, sdílím difúze, kreslím „stick diagram“ a teprve potom layout. Nekritické rozměry se smí upravit, aby se vešly do pásu [[23, s. 25]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 29]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006).

**Zdroje ke kapitole**

- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23)
- [23] MALOBERTI, F. *Layout of Analog CMOS Integrated Circuit. Part 2: Transistors and Basic Cells Layout*: [[23, s. 7]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 10]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 11]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 25]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006), [[23, s. 29]](https://moodle.fel.cvut.cz/mod/resource/view.php?id=405006)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Layout Dependent Effects

| | WPE (Well Proximity Effect) | STI / LOD (Length of Diffusion) |
|---|---|---|
| Příčina | ionty se při implantaci jámy odrazí od hrany rezistu a přidají dotaci u kraje | oxid v příkopu tlačí na aktivní oblast |
| Parametr | vzdálenost hradla od hrany jámy | SA, SB = vzdálenost hradla od STI |
| Dopad | posun $V_{TH}$, desítky mV u hrany | NMOS: $\mu_n$ a $I_D$ **klesá**; PMOS: $\mu_p$ a $I_D$ **roste** |
| Citlivější | HV víc než LV | LV víc než HV |
| Obrana | CM ≥ 3 µm, DP ≥ 5 µm od N-well | ≥ 2,5 µm, souvislá difúze s dummy prsty |

WPE [[15, s. 32–33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), STI/LOD [[15, s. 34–35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), obrana [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36).

Podle orientačních grafů [[15, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=33) a [[15, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=35): WPE ve vzdálenosti 0,2 µm až ~50 mV, nad 3 µm ≈ 0; LOD při 0,2 µm řádu ±15 %, nad 5 µm ≈ 0.

![Odraz iontů a posun prahu u hrany jámy](magistr/B2M34NAIO/img/ustni-wpe.svg)

*Vlastní obrázek, hodnoty podle [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=33), tvar křivky je jen přibližný*

![Tlak oxidu STI na kanál a vzdálenosti SA, SB](magistr/B2M34NAIO/img/karta-lod.svg)

*Vlastní obrázek podle [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=35)*

**Zdroje ke kapitole**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 32–33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=33), [[15, s. 34–35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=35), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Anténní efekt

![Anténní efekt a obrana](magistr/B2M34NAIO/img/antenna.svg)

*Mimo přednášky: vlastní schéma; ve cvičení je jen pravidlo [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13)*

Při plazmovém leptání kovu se na dlouhém vodiči hromadí náboj [[20]](https://en.wikipedia.org/wiki/Antenna_effect). Je-li vodič připojený **jen k hradlu**, náboj projde tenkým oxidem a poškodí ho (posun $V_{TH}$, svod, průraz) [[20]](https://en.wikipedia.org/wiki/Antenna_effect). Kontroluje se **poměr plochy kovu k ploše hradla** [[20]](https://en.wikipedia.org/wiki/Antenna_effect).

Obrana: **anténní dioda** u hradla (v normálním provozu v závěru, odvede náboj do substrátu) [[20]](https://en.wikipedia.org/wiki/Antenna_effect), *[mimo podklady předmětu]*, **přeskok do vyššího kovu** těsně u hradla [[20]](https://en.wikipedia.org/wiki/Antenna_effect), kratší vodiče. Ve cvičení: `ndio` na obou vstupech páru, protože vedou ven dlouhou sběrnicí [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6), *[vlastní výsledek, domácí úkol hw09]*.

**Zdroje ke kapitole**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6), [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13)
- [20] *Antenna effect*: [[20]](https://en.wikipedia.org/wiki/Antenna_effect)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Latch-up

![Latch-up a náhradní tyristor](magistr/B2M34NAIO/img/latch-up.svg)

*Mimo přednášky: vlastní schéma; zmínka o latch-upu [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)*

> [!warning] Mimo podklady
>
> Přednáška [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58) latch-up jen zmiňuje jako jev, kterému technologie **SOI** zabrání (tranzistor je na izolantu, tyristor nevznikne). V domácích úkolech je jen pravidlo gpdk180, že source/drain má mít tap do 10 µm *[vlastní výsledek, domácí úkol hw09]*.

Parazitní PNP (P+ v jámě / N-well / substrát) a NPN (N+ / substrát / N-well) tvoří tyristor mezi VDD a VSS [[21]](https://en.wikipedia.org/wiki/Latch-up). Spustí ho proud do substrátu (ESD, překmit na vstupu/výstupu nad VDD), který na $R_{sub}$ nebo $R_{well}$ vytvoří asi 0,6 V *[mimo podklady předmětu]*. Sepnutý zůstane, dokud se nevypne napájení, a může čip zničit [[21]](https://en.wikipedia.org/wiki/Latch-up).

**Obrana:** husté tapy (PTAP na VSS, NTAP na VDD) blízko tranzistorů [[21]](https://en.wikipedia.org/wiki/Latch-up), guard ringy, větší odstup N a P, epitaxní substrát nebo hluboká jáma *[mimo podklady předmětu]*.

**Guard ring:** prstenec tapů kolem bloku. *Většinový* (P+ v P-substrátu na VSS) sníží odpor substrátu a odvede rušení. *Menšinový* (N+ nebo N-well na VDD v P-substrátu) sbírá injektované elektrony *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)
- [21] *Latch-up*: [[21]](https://en.wikipedia.org/wiki/Latch-up)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Floorplan a routing: pravidla cvičení

| Téma | Pravidlo |
|---|---|
| Tvar a plocha | poměr stran ≈ 1 (0,8–1,2), nevyužitá plocha asi 20 % |
| Piny | vstupy vlevo, výstup vpravo, VDD nahoře, GND dole |
| Signál | w = 0,4 µm, s = 0,4 µm (0,8 µm u citlivých) |
| Napájení | w = 2,0 µm, s = 0,5 µm |
| Vrstvy | poly zakázáno, M1 libovolně, M2 svisle, M3 vodorovně, M4 vyhrazen pro TOP |
| Via a kontakty | nejméně 2 řezy |
| Přes aktivní oblast | ano, ale nad citlivými prvky homogenně |

Pravidla [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=43), [[15, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=47), [[15, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=54).

**Pořadí routingu:** napájení a zem s PTAP/NTAP → bulk → zrcadla → diferenční pár → celý OZ [[15, s. 52]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=52).

**Úbytek na napájení (IR drop):** source shodných tranzistorů spojit širokým symetrickým kovem; různý úbytek se v zrcadle chová jako rozdíl $V_{GS}$ [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36), [[15, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=43), [[15, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=47), [[15, s. 52]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=52), [[15, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=54)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Řešený příklad: zrcadlo 1 : 4

**Zadání:** reference R, výstup O, poměr 1 : 4, jedna řada, 1D common centroid, dummy *[vlastní zadání]*.

`DUM O O R O O DUM`: pozice výstupu 0, 1, 3, 4 → průměr 2 = pozice reference ✓ *[vlastní odvození podle* [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29)*]*.

Pro poměr **1 : 2 a 1 : 4 zároveň** (výstupy P, Q): `DUM Q Q P R P Q Q DUM`: P na 2 a 4, Q na 0, 1, 5, 6, R na 3 → všechna těžiště v bodě 3 ✓ *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
