# 2 – Postup návrhu, PVT, corners, Monte Carlo a mismatch

> **⚡ Rychlé shrnutí**
>
> - Osm kroků: specifikace, zapojení a simulace, layout, DRC a LVS, extrakce, post-layout simulace, GDSII, test [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6).
> - Absolutní hodnoty na čipu mají chybu desítky %, **poměry** pod 1 %. Proto se navrhuje na poměrech [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5), [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3).
> - **Corners** mění všechny prvky stejně (PVT extrémy), **Monte Carlo** každý zvlášť (offset, výtěžnost) [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10).
> - Pelgrom: $\sigma^2(\Delta V_T)=\frac{A_{VT}^2}{WL}+S^2D^2$ [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14). Poloviční σ stojí čtyřnásobnou plochu *[vlastní odvození podle* [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)*]*.
> - Zrcadlo chce malé $g_m/I_D$, diferenční pár velké [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **PVT** | proces, napětí, teplota (Process, Voltage, Temperature) |
| **DRC** | kontrola návrhových pravidel (Design Rule Check) |
| **LVS** | porovnání layoutu se schématem (Layout vs. Schematic) |
| **GDSII** | formát dat layoutu pro výrobu masek |
| **GB** | součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) |
| **PM** | fázová bezpečnost (Phase Margin) |
| **SR** | rychlost přeběhu výstupu, V/µs (Slew Rate) |
| **ICMR** | rozsah souhlasného vstupního napětí (Input Common-Mode Range) |
| **PDK** | balík dat výrobce: modely, pravidla, buňky (Process Design Kit) |
| **BSIM** | standardní simulační model MOSFETu |
| **DC** | stejnosměrný (Direct Current) |
| **AC** | střídavý, malosignálový (Alternating Current) |
| **HDL** | jazyk pro popis hardwaru (Hardware Description Language) |
| **RF** | vysokofrekvenční obvody (Radio Frequency) |
| **IC** | inverzní koeficient, míra inverze kanálu (Inversion Coefficient) |
| **GBW** | totéž co GB, součin zisku a šířky pásma |
| **OZ** | operační zesilovač |
| **BJT** | bipolární tranzistor |
| **VDD** | kladné napájení |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **TT** | oba typy tranzistorů typické |
| **SS** | NMOS i PMOS pomalé (slow) |
| **FF** | NMOS i PMOS rychlé (fast) |
| **FS** | NMOS rychlý, PMOS pomalý |
| **SF** | NMOS pomalý, PMOS rychlý |
| **MOSFET** | tranzistor řízený polem s izolovaným hradlem (Metal-Oxide-Semiconductor Field-Effect Transistor) |
| **GM** | amplitudová bezpečnost (Gain Margin) |
| **WPE** | vliv blízké hrany jámy na práh (Well Proximity Effect) |
| **STI** | izolační příkop z oxidu (Shallow Trench Isolation) |
| **pCM** | PMOS proudové zrcadlo (Current Mirror) |
| **MOS** | struktura kov, oxid, polovodič; zkráceně i tranzistor MOSFET (Metal-Oxide-Semiconductor) |

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5), [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Postup návrhu analogového bloku

Přednáška [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6) má **osm kroků**. Tohle pořadí se nauč:

![Postup návrhu](magistr/B2M34NAIO/img/postup-navrhu.svg)

*Překresleno podle: [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6)*

1. **Specifikace:** zisk, GB, PM, SR, ICMR, rozkmit výstupu, zátěž, napájení, spotřeba, plocha [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=7).
2. **Návrh zapojení a simulace:** technologii popisuje **PDK** (modely BSIM, pravidla, pCell). Ruční návrh, potom DC, AC, tran, noise, corners a Monte Carlo [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=8).
3. **Layout:** floorplanning → umístění (placement) → propojení (routing) [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=11).
4. **Fyzická verifikace:** DRC a LVS ([kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md)) [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22).
5. **Extrakce parazitních prvků** R a C [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25).
6. **Post-layout simulace**, porovnání se stejnou tabulkou specifikace [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29).
7. **GDSII** (tape-out): data pro masky [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27).
8. **Testování a charakterizace** vyrobených čipů [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28).

Volba technologie a architektury patří v tomto členění do kroků 1 a 2 *[vlastní úvaha]*.

### Proč je analogový návrh těžší než číslicový

| | Číslicový | Analogový |
|---|---|---|
| Signál | dvě úrovně, šumová imunita | spojitý, vadí každé rušení |
| Návrh | z popisu HDL, syntéza | ručně, málo automatizace |
| Kritéria | rychlost, spotřeba, plocha | zisk, šum, linearita, rozkmit, offset, spotřeba… navzájem v rozporu |
| Přenos do nové technologie | snadný | nutný nový návrh |
| Proč ho potřebuju | zpracování a paměť | rozhraní s reálným světem: senzory, napájení, převodníky, RF |

Srovnání vychází z přednášky [[2, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[2, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=3), [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5), zkrácení do tabulky je *[vlastní]*.

### Požadavek → tranzistor

Vztahy jsou z [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26) a [[6, s. 4–8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), seznam parametrů z [[2, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=7). Číslování přednášky, schéma je v [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

| Specifikace | Co určuje |
|---|---|
| SR | $I_5=SR\cdot C_C$ |
| max. ICMR (a zrcadlový pól $p_3$) | M3, M4 |
| GB $=g_{m1}/C_C$ | M1, M2 |
| min. ICMR | M5 |
| max. výstup, $g_{m6}$, rovnost $V_{SG4}=V_{SG6}$ | M6 |
| min. výstup | M7 |
| PM 60° | $C_C\gtrsim0{,}2\,C_L$ |

**Šest kroků na slidech cvičení (gm/ID, [[11, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=22)):** přečíst specifikaci → vykreslit $V_{DSAT}$ a $g_m/I_D$ vs. IC → zvolit $I_D$ → zvolit IC → zvolit L → dopočítat W.

### Co se s čím vyměňuje

| Zlepším | jak | zhorším |
|---|---|---|
| zisk | delší L, menší $I_D$ | šířku pásma, plochu |
| GBW, SR | větší proud | spotřebu, (zisk přes $r_o$) |
| fázovou bezpečnost | větší $C_C$ nebo $g_{m6}$ | GBW nebo spotřebu |
| offset, šum 1/f | větší plocha WL | kapacity, rychlost |
| rozkmit | menší $V_{DSAT}$ | shodu proudů v zrcadlech |

Přehled je *[vlastní shrnutí]* závislostí z [[6, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17) a [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14).

### Co proměnné návrhu dělají s OZ

| Chci | Udělám |
|---|---|
| větší zisk $A_v$ | menší $I_5$, $I_6$; větší $S_{1,2}$, $S_6$; delší L |
| větší GB | větší $I_5$, $S_{1,2}$; menší $C_C$ |
| nulu dál vpravo | větší $I_6$, $S_6$; menší $C_C$ |
| větší SR | větší $I_5$; menší $C_C$ |
| větší $C_L$ | větší $C_C$ |

Směry změn [[6, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17).

**Při škálování všech proudů** ($S$ pevné): $A_v\propto I^{-1}$, $GB\propto\sqrt I$, $SR\propto I$, $P\propto I$, $R_{out}\propto I^{-1}$, $\lvert p_1\rvert\propto I^{1{,}5}$, $\lvert z\rvert\propto\sqrt I$ [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17).

![Vliv proudů na parametry OZ](magistr/B2M34NAIO/img/karta-proudy-oz.svg)

*Vlastní obrázek podle [[6, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17)*

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[2, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=3), [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5), [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=7), [[2, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=8), [[2, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=11), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14), [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25), [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26), [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27), [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4–8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## PVT

**P**rocess, **V**oltage, **T**emperature. Obvod musí splnit specifikaci ve všech kombinacích [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3), *[vlastní úvaha]*.

| Veličina | Typický rozptyl [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3) |
|---|---|
| $\beta$ BJT | ±30 % |
| $\mu$ MOS / $V_{TH}$ | ±10 % / ±100 mV |
| rezistory / kapacity / indukčnosti | ±20 % / ±5 % / ±1 % |
| napájení / teplota ve cvičeních | 1,8–2,5 V / −40 až +125 °C |

> [!important] Základní poučka
>
> **Absolutní** hodnota prvku na čipu je nepřesná (desítky %), **poměr** dvou shodných prvků vedle sebe je přesný (pod 1 %) [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5). Proto analogový návrh stojí na poměrech: zrcadla, $R_1/R_2$ v bandgapu, zpětná vazba *[vlastní úvaha]*.

**Tolerance podle přednášky [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5):** polykřemíkový rezistor absolutně ±25 %, shoda 2,5 %·µm; přesný difúzní rezistor ±10 %, shoda 0,5 %·µm. Cvičení uvádí obecně ±20 % [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3); rozdíl je v typu rezistoru, ne v principu *[vlastní úvaha]*.

**Rozsah corner analýzy v přednášce [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9):** T −30 až 125 °C, VDD 2,4–4,8 V, zátěžový proud 1–25 µA, tranzistory a navíc tolerance R a C.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5), [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Process corners

![Corners a Monte Carlo](magistr/B2M34NAIO/img/corners.svg)

*Vlastní obrázek k [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9) a [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)*

První písmeno = NMOS, druhé = PMOS [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9). Sloupce „co se děje“ a „co kontrolovat“ jsou *[vlastní shrnutí]*.

| Corner | NMOS / PMOS | Co se děje | Co hlavně kontrolovat |
|---|---|---|---|
| **TT** (gpdk180: NN, stat) | typický / typický | nominál | vše |
| **SS** | pomalý / pomalý | vyšší $\lvert V_{TH}\rvert$, nižší $\mu$ | rozkmit při nízkém VDD, GBW |
| **FF** | rychlý / rychlý | nižší $\lvert V_{TH}\rvert$, vyšší $\mu$ | svody, spotřeba, stabilita |
| **FS** | rychlý / pomalý | nesymetrie | pracovní bod, offset, stejnosměrné úrovně |
| **SF** | pomalý / rychlý | nesymetrie opačně | totéž |

**Nejhorší kombinace:** pro rychlost obvykle SS + nízké VDD + vysoká teplota (klesne pohyblivost) *[vlastní úvaha]*; pro svod FF + vysoké VDD + 125 °C. Pro napěťovou rezervu bývá kritická SS + nízké VDD + −40 °C, protože $\lvert V_{TH}\rvert$ s klesající teplotou roste (asi 1 až 2 mV/°C) *[mimo podklady předmětu]*.

**Ukázka ze cvičení 008 [[14, s. 29–30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=29), [[14, s. 33–34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=33):** 5 corners × 4 napětí × 20 teplot = 400 simulací jedním Ocean skriptem. Bandgap se mezi corners lišil o méně než 15 µV, protože $V_{BGR}$ určuje $V_{BE}$ a poměr odporů, ne MOSFETy. Pozor: corners MOSFETů neříkají nic o rozptylu BJT a rezistorů ani o mismatchi *[vlastní úvaha]*.

**Ukázka z přednášky [[6, s. 18–19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), výsledky OZ přes corners:**

| Případ | Podmínky | $A_v$ | GB | PM | GM |
|---|---|---|---|---|---|
| typický | 27 °C, 3,6 V, 10 µA, TT | 101,5 dB | 1,83 MHz | 62,1° | 26,4 dB |
| nejmenší zisk | −30 °C, 2,4 V, 25 µA, FS | **52,7 dB** | | | |
| nejmenší PM | 125 °C, 2,4 V, 25 µA, SS | | 40 kHz | **26,4°** | |
| nejmenší GM | −30 °C, 4,8 V, 10 µA, FF | | | | **21,4 dB** |

Poučení: každý parametr má **jiný** nejhorší corner a typický výsledek o robustnosti nic neříká [[6, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19). Kritické je nízké napájení s velkou zátěží, kdy výstupní tranzistor vypadává ze saturace *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), [[6, s. 18–19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19)
- [14] BARRI, D. *Bandgap Reference (BGR) Theory + Simulation*: [[14, s. 29–30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=29), [[14, s. 33–34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=33)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Monte Carlo a mismatch

| | Corners | Monte Carlo |
|---|---|---|
| Co mění | všechny tranzistory stejně (globálně) | náhodně globálně i **každý prvek zvlášť** |
| Výsledek | pevné krajní případy | rozdělení: střední hodnota, $\sigma$, výtěžnost |
| Hodí se na | rychlost, spotřebu, funkčnost | offset, chybu zrcadla, přesnost reference |

Corners **neukážou offset**: oba tranzistory páru se v nich změní stejně. Srovnání vychází z [[2, s. 9–10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), druhy mismatche z [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27).

**Výtěžnost:** meze ±1σ obsahují 68,3 %, ±2σ 95,4 %, ±3σ 99,7 % kusů *[mimo podklady předmětu]*.

- **Náhodný mismatch:** kolísání počtu dopantů, hran a oxidu [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), *[vlastní úvaha]*. Pomáhá jen **větší plocha** [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14).
- **Systematický mismatch:** gradienty, WPE, STI, úbytky na kovech, různé $V_{DS}$ [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36), [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7). Pomáhá **layout** a symetrie zapojení ([kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md)).

### Pelgromův zákon

Vztah a jeho použití [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14), [[6, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=27), [[6, s. 36–38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36).

$$
\sigma^2(\Delta P)=\frac{A_P^2}{WL}+S_P^2D^2
$$

První člen je náhodný (plocha), druhý systematický: $D$ je **vzdálenost** prvků, $S_P$ citlivost na gradient [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14). Proto shodné tranzistory dělám velké **a** blízko sebe. Pro sousední prvky zůstane [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)

$$
\begin{gathered}\sigma(\Delta V_{TH})=\frac{A_{VT}}{\sqrt{WL}}\\[6pt] \sigma\!\left(\frac{\Delta\beta}{\beta}\right)=\frac{A_\beta}{\sqrt{WL}}\end{gathered}
$$

![Pelgromův vztah: plocha a vzdálenost](magistr/B2M34NAIO/img/karta-pelgrom.svg)

*Vlastní obrázek podle [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)*

> [!important] Rozdíl dvojice, nebo jeden tranzistor?
>
> $A_{VT}/\sqrt{WL}$ je rozptyl **rozdílu dvojice**. Jednomu tranzistoru přísluší $A_{VT}/\sqrt{2WL}$ [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10).

**Příklad z přednášky** [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38): PMOS 18,6/0,64 µm, $A_{VT}$ = 6,45 mV·µm, $A_\beta$ = 1,19 %·µm.

**1. Plocha hradla**

$$
\begin{aligned}
WL&=18{,}6\cdot0{,}64\\[4pt]
&=\mathbf{11{,}9}\ \mu \mathrm{m}^{2}
\end{aligned}
$$

**2. Rozptyl prahu**

$$
\begin{aligned}
\sigma(\Delta V_{TH})&=\frac{A_{VT}}{\sqrt{WL}}\\[4pt]
&=\frac{6{,}45}{\sqrt{11{,}9}}\\[4pt]
&=\mathbf{1{,}87}\ \mathrm{mV}
\end{aligned}
$$

**3. Rozptyl zesílení**

$$
\begin{aligned}
\sigma\!\left(\frac{\Delta\beta}{\beta}\right)&=\frac{A_\beta}{\sqrt{WL}}\\[4pt]
&=\frac{1{,}19}{\sqrt{11{,}9}}\\[4pt]
&=\mathbf{0{,}34}\ \%
\end{aligned}
$$

Pro 180nm uzel bývá $A_{VT}$ řádově 3–5 mV·µm (zhruba 1 mV·µm na 1 nm oxidu) *[mimo podklady předmětu]*; příklady níže počítají s 5 mV·µm a 1 %·µm jako s předpokladem.

Do proudu zrcadla a do vstupního napětí páru se to promítne takto:

$$
\begin{aligned}
\sigma^2\!\left(\frac{\Delta I}{I}\right)&=\left(\frac{g_m}{I_D}\right)^2\sigma^2(\Delta V_{TH})\\[4pt]
&\quad+\sigma^2\!\left(\frac{\Delta\beta}{\beta}\right)\\[8pt]
\sigma^2(V_{OS})&=\sigma^2(\Delta V_{TH})\\[4pt]
&\quad+\frac{\sigma^2(\Delta\beta/\beta)}{(g_m/I_D)^2}
\end{aligned}
$$

*Vlastní odvození z [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37); obdobné vztahy uvádí [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)*

**Důsledek, který si zapamatuj:** zrcadlo chce **malé** $g_m/I_D$ (silnou inverzi), diferenční pár chce **velké** $g_m/I_D$ (slabou inverzi) [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Vlastní příklad 1 (zrcadlo).** pCM 4,7/10 µm, $g_m/I_D$ = 9,3 V⁻¹, $A_{VT}$ = 5 mV·µm, $A_\beta$ = 1 %·µm *[vlastní zadání]*.
- $\sqrt{WL}=\sqrt{47}=6{,}86$ µm → $\sigma(\Delta V_{TH})=0{,}73$ mV, $\sigma(\Delta\beta/\beta)=0{,}15$ % *[vlastní odvození podle* [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37)*]*
- $\sigma(\Delta I/I)=\sqrt{(9{,}3\cdot0{,}73\cdot10^{-3})^2+(0{,}0015)^2}=0{,}69$ %, tedy 3σ ≈ 2,1 % *[vlastní odvození podle* [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)*]*.

**Vlastní příklad 2 (plocha).** Chci poloviční σ → plocha musí být **4× větší** *[vlastní odvození podle* [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37)*]*. Cíl ze slidu (< 0,1 % chyby, [[15, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=26)) proto pouhou plochou vyjde velmi draze.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 9–10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=27), [[6, s. 36–38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36), [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37), [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=26), [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
