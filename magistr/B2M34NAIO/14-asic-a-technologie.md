# 14 – Typy ASIC a technologie

> **⚡ Rychlé shrnutí**
>
> - Typy podle toho, kolik masek je na míru: plně zákaznický a standardní buňky všechny, hradlové pole jen kovy, FPGA žádná [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68).
> - Volba podle počtu kusů: $n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}$ *[vlastní odvození podle* [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)*]*.
> - PROM programuje OR, PAL AND, PLA obojí [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67). Paměťový prvek je tranzistor s plovoucím hradlem [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).
> - Litografii zlepšuje OPC, PSM a EUV [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55), [[1, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56). SOI ruší latch-up [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58), FinFET a GAA lépe ovládají kanál *[mimo podklady předmětu]*.
> - Při zmenšování roste zpoždění spojů, zpoždění hradel klesá [[1, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **ASIC** | zákaznický integrovaný obvod (Application-Specific IC) |
| **FPGA** | programovatelné hradlové pole (Field-Programmable Gate Array) |
| **PROM** | programovatelná paměť, volí se matice OR (Programmable Read-Only Memory) |
| **PAL** | programovatelná jen matice AND (Programmable Array Logic) |
| **PLA** | programovatelné obě matice (Programmable Logic Array) |
| **OPC** | předkreslení masky proti difrakci (Optical Proximity Correction) |
| **PSM** | matice spínačů v FPGA (Programmable Switch Matrix); v litografii maska s posuvem fáze (Phase Shift Mask) |
| **EUV** | extrémní ultrafialové záření, litografie 13,5 nm |
| **SOI** | křemík na izolantu (Silicon on Insulator) |
| **GAA** | hradlo kolem celého kanálu (Gate-All-Around) |
| **RAM** | paměť pro čtení i zápis (Random Access Memory) |
| **ALU** | aritmeticko-logická jednotka |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **VSS** | záporné napájení nebo zem |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **VDD** | kladné napájení |
| **NAND** | hradlo s negovaným součinem (NOT AND) |
| **NRE** | jednorázové náklady na vývoj (Non-Recurring Engineering) |
| **EPROM** | paměť mazaná UV zářením (Erasable PROM) |
| **UV** | ultrafialové záření |
| **EEPROM** | elektricky mazatelná paměť (Electrically Erasable PROM) |
| **SLC** | 1 bit na buňku (Single-Level Cell) |
| **MLC** | 2 bity na buňku (Multi-Level Cell) |
| **TLC** | 3 bity na buňku (Triple-Level Cell) |
| **QLC** | 4 bity na buňku (Quad-Level Cell) |
| **CLB** | konfigurovatelný logický blok FPGA |
| **BSIM** | standardní simulační model MOSFETu |
| **RTL** | popis na úrovni registrů (Register Transfer Level) |
| **OZ** | operační zesilovač |
| **ADC** | analogově-číslicový převodník |
| **PVD** | fyzikální nanášení vrstev z par (Physical Vapor Deposition) |
| **CVD** | chemické nanášení vrstev z par (Chemical Vapor Deposition) |
| **MOSFET** | tranzistor řízený polem s izolovaným hradlem (Metal-Oxide-Semiconductor Field-Effect Transistor) |
| **TSV** | svislý průchod křemíkem (Through-Silicon Via) |
| **ESD** | elektrostatický výboj |

V náplni předmětu [[1, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=3) jsou typy ASIC a jejich **porovnání** výslovně uvedené. Čekej otázku typu „porovnej a vyber“ *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=3), [[1, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41), [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55), [[1, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56), [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)
- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56), [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Porovnání typů ASIC

| | Plně zákaznický | Standardní buňky | Hradlové pole | FPGA |
|---|---|---|---|---|
| Co navrhuji | všechny vrstvy | umístění a propojení knihovních buněk | jen propojení (metal) | konfiguraci |
| Co se vyrábí pro mě | všechny masky | všechny masky | jen masky kovů | nic |
| Čas návrhu a výroby | nejdelší | dlouhá výroba | krátká výroba | nejkratší |
| Využití plochy, rychlost | nejlepší | dobré | horší | nejhorší |
| Vyplatí se | velmi velké série, analog | velké série | střední série | malé série, prototyp |
| Typicky | analog, µP, paměti, převodníky | číslicové bloky | 100 až 1 M hradel, ne RAM/ALU | číslicové systémy |

Plně zákaznický návrh [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), standardní buňky [[2, s. 47–49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), hradlové pole [[2, s. 38–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), FPGA [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68). Slovní stupnice v tabulce je *[vlastní shrnutí]*.

- **Standardní buňka:** jednotná **výška** (napájení na sebe navazuje), knihovna s datasheetem: funkce, plocha, zpoždění, zátěž. Proti hradlovému poli asi **1 : 4** menší plocha [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=49).
- **Makrobuňky:** kombinace plně zákaznických bloků (RAM) a standardních buněk; krátký návrh, výroba všech vrstev [[2, s. 51]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=51).
- **Hradlové pole (gate array):** řady tranzistorů a mezi nimi propojovací **kanály**. Dvoufázová výroba: 1. předvyrobené čipy na sklad až po metalizaci, 2. zákaznická metalizace a pouzdření [[2, s. 38–40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38).
- **Sea-of-gates:** pole **bez kanálů**, spoje vedou nad tranzistory; 1 M až 1 G hradel, zvládne i RAM a ALU [[2, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=41). Sousední buňky se oddělí oxidem, nebo **trvale zavřeným hradlem** (NMOS na VSS, PMOS na VDD) *[mimo podklady předmětu]*.

> [!note] Úloha ze slidů
>
> [[2, s. 44–46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=44): dokreslit metalizaci dvou NANDů a klopného obvodu D do pole tranzistorů. Pomůcka: u NAND jsou **NMOS v sérii** (výstup – A – B – VSS) a **PMOS paralelně** (společný výstup uprostřed, oba kraje na VDD). Zkus si to nakreslit *[vlastní úvaha]*.

![Hradlové pole s kanály a sea-of-gates](magistr/B2M34NAIO/img/karta-sea-of-gates.svg)

*Vlastní obrázek podle [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=41)*

### Ekonomika

![Celkové náklady podle počtu kusů](magistr/B2M34NAIO/img/asic-naklady.svg)

*Vlastní obrázek podle [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)*

$$
\begin{gathered}N_{celk}(n)=N_{fix}+n\,c\\[6pt] n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}\end{gathered}
$$

*Vlastní zápis grafu z [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)*

$N_{fix}$ jsou jednorázové náklady (NRE: návrh, masky), $c$ cena kusu.

**Příklad** s vlastními čísly *[vlastní výpočet]*: ASIC 400 000 Kč + 8 Kč/ks, FPGA 5 000 Kč + 200 Kč/ks.

$$
\begin{aligned}
n&=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}\\[4pt]
&=\frac{400\,000-5\,000}{200-8}\\[4pt]
&=\frac{395\,000}{192}\\[4pt]
&=\mathbf{2060}\ \text{kusů}
\end{aligned}
$$

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38–40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 38–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=41), [[2, s. 44–46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=44), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 47–49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=49), [[2, s. 51]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=51), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Programovatelné obvody

Základ je matice AND následovaná maticí OR (součet součinů) [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53).

| | Matice AND | Matice OR |
|---|---|---|
| **PROM** | pevná (úplný dekodér) | programovatelná |
| **PAL** | programovatelná | pevná |
| **PLA** | programovatelná | programovatelná |

![Struktura PROM pro dva vstupy](magistr/B2M34NAIO/img/nis-prom.svg)

*Zjednodušeno podle: [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65)*

![Struktura PAL pro dva vstupy](magistr/B2M34NAIO/img/nis-pal.svg)

*Zjednodušeno podle: [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67)*

![Struktura PLA pro dva vstupy](magistr/B2M34NAIO/img/nis-pla.svg)

*Zjednodušeno podle: [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62)*

**Paměťový prvek = tranzistor s plovoucím hradlem.** Elektrony na izolovaném hradle zvednou $V_T$, takže se při běžném čtecím napětí neotevře [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).

| | Zápis | Mazání | Pozn. |
|---|---|---|---|
| **EPROM** | lavinová injekce, asi 20 V | UV zářením, celý čip | 1 tranzistor na bit |
| **EEPROM** | tunelování tenkým oxidem | elektricky, po bitech či bajtech | $V_T$ se špatně hlídá → 2. (výběrový) tranzistor na bit |
| **Flash** | injekce nebo tunelování | elektricky, po blocích | víc bitů na buňku: SLC 1, MLC 2, TLC 3, QLC 4; 3D vrstvení |

Zápis a mazání [[2, s. 56–59]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56). Mazání po bajtech a blocích a počty bitů SLC až QLC jsou *[mimo podklady předmětu]*.

![Řez strukturou EPROM](magistr/B2M34NAIO/img/nis-eprom.svg)

*Překresleno podle: [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56)*

![Řez strukturou EEPROM](magistr/B2M34NAIO/img/nis-eeprom.svg)

*Překresleno podle: [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57)*

![Buňka EEPROM se dvěma tranzistory](magistr/B2M34NAIO/img/ustni-eeprom-bunka.svg)

*Vlastní obrázek podle: [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58)*

**FPGA:** pole konfigurovatelných logických bloků (**CLB**: tabulky, klopné obvody), mezi nimi propojovací kanály s maticemi spínačů (**PSM**) a po obvodu I/O bloky [[2, s. 69]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=69), [[2, s. 71]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=71). Výhoda: návrh během dnů, změna v hotovém zařízení. Nevýhoda: programovatelné spoje mají R a C, takže nižší hodinový kmitočet, větší plocha a spotřeba než ASIC [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53), [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56), [[2, s. 56–59]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57), [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58), [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), [[2, s. 69]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=69), [[2, s. 71]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=71)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Úrovně abstrakce

Systém → modul → hradlo → obvod → součástka. Na každé úrovni se popisuje **funkce, struktura a geometrie** (Gajskiho diagram Y) [[2, s. 31–34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=31):

| Osa | Analog | Číslicové |
|---|---|---|
| Funkce | algoritmus → netlist → model BSIM → diferenciální rovnice | algoritmus → RTL → Booleovy rovnice → diferenciální rovnice |
| Struktura | analogový systém → OZ, ADC → dif. pár, zrcadlo → tranzistor | procesor → ALU, registr → hradla → tranzistor |
| Geometrie | floorplan → párové struktury → topologie tranzistoru → polygon | floorplan → standardní buňky → topologie hradel → polygon |

Číslicová cesta má mezi úrovněmi automatické překlady (syntéza, place & route), analogová je z velké části ruční *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 31–34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=31)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Technologie výroby

**Základní operace:** příprava monokrystalu a substrátu, litografie, leptání, termická oxidace, difúze, implantace, nanášení vrstev (PVD, CVD), epitaxe, pouzdření [[1, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=53).

**Fotolitografický cyklus:** oxidace (vrstva) → nanesení fotorezistu → expozice přes masku → vyvolání → leptání → odstranění rezistu → mytí a sušení → další krok [[1, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=54).

**Zlepšení rozlišení [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55):**
- **OPC** (Optical Proximity Correction): maska se záměrně předkreslí (rohy, konce čar), aby po difrakci vyšel správný tvar. Od 130 nm [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55).
- **PSM** (Phase Shift Mask; na slidu omylem „Margin“): sousední otvory mají fázi 0° a 180°, světlo se mezi nimi vyruší. Od 90 nm [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55).
- **EUV:** vlnová délka **13,5 nm**, vše ve vakuu, protože záření se pohlcuje; místo čoček zrcadla z vrstev Mo/Si, reflexní maska [[1, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56).

![Fotolitografický cyklus](magistr/B2M34NAIO/img/karta-litografie.svg)

*Vlastní obrázek podle [[1, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=54)*

![Maska a výsledný tvar bez OPC a s ním](magistr/B2M34NAIO/img/ustni-opc.svg)

*Vlastní obrázek podle: [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55)*

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=53), [[1, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=54), [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55), [[1, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Tranzistory po planárním MOSFETu

| Řešení | Podstata | Přínos |
|---|---|---|
| **SOI** | tranzistor na izolantu | menší kapacita přechodů a body effect, výkon +25–35 %, bez latch-up, menší svod do substrátu, až 250 °C, odolnost proti záření |
| **FinFET, GAA** | hradlo obklopí kanál ze 3 stran / dokola | lepší ovládání kanálu, menší podprahový proud |
| **Napjatý křemík** | tah (NMOS) nebo tlak (PMOS, SiGe v S/D) | větší pohyblivost, proud +10 % (N) a +30 % (P) |
| **High-k / kovové hradlo** | tlustší dielektrikum se stejnou kapacitou | menší svod hradlem (*důvod mimo podklady*) |
| **3D čipy, TSV** | průchody křemíkem mezi vrstvami čipů | krátké spoje, široká sběrnice, různé technologie v jednom pouzdře |

SOI [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58), víceúrovňové hradlo [[1, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=31), [[1, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=33), napjatý křemík [[1, s. 59]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=59), [[1, s. 60]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=60), 3D čipy [[1, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=36), [[1, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=37). Vysvětlení u FinFET a GAA je *[mimo podklady předmětu]*.

![Řez běžným čipem a SOI](magistr/B2M34NAIO/img/ustni-soi.svg)

*Vlastní obrázek podle: [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)*

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=31), [[1, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=33), [[1, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=36), [[1, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=37), [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58), [[1, s. 59]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=59), [[1, s. 60]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=60)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Spoje a spotřeba

- **Zpoždění spojů** při zmenšování roste (menší průřez, větší R; menší mezera, větší C), zpoždění hradel klesá. Kolem 0,25 µm se kříží [[1, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41). Pomáhá měď místo hliníku a dielektrikum s malým $\kappa$ [[1, s. 44]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=44), *[mimo podklady předmětu]*.
- **Snížení dynamické spotřeby** ($P=\alpha CV^2f$): vypínání hodin (clock gating), nižší napětí pro pomalé bloky [[1, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=38), [[1, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=57).
- **Snížení statické spotřeby:** víc prahů $V_{TH}$ (nízký = rychlý, ale až 40× větší svod; dát jen do kritických cest), odpojení napájení celých bloků [[1, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=38).
- **Pouzdření** [[1, s. 50]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=50)**:** čip (die) na lead frame, plošky (pady) spojené drátky; na padech ochrana **ESD** [[1, s. 49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=49).

**Historie v datech [[1, s. 14–18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=14):** 1947 tranzistor (Bardeen, Brattain, Shockley), 1958 integrovaný obvod (Kilby, Noyce), 1971 Intel 4004: 2 300 tranzistorů, 108 kHz. Dnes 3 nm a kolem 300 milionů tranzistorů na mm² [[1, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=11), [[1, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=25).

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=11), [[1, s. 14–18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=14), [[1, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=25), [[1, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=38), [[1, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41), [[1, s. 44]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=44), [[1, s. 49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=49), [[1, s. 50]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=50), [[1, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=57)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
