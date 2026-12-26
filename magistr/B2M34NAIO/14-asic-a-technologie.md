# 14 – Typy ASIC a technologie

*Zdroj: přednáška [`02 Postup návrhu` s. 30–73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=30) (úrovně abstrakce, typy ASIC, PLD, FPGA); [`01 Úvod-opakování` s. 13–64](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=13) (technologie, spoje, spotřeba).*

> **⚡ Rychlé shrnutí**
>
> - Typy podle toho, kolik masek je na míru: plně zákaznický a standardní buňky všechny, hradlové pole jen kovy, FPGA žádná.
> - Volba podle počtu kusů: $n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}$.
> - PROM programuje OR, PAL AND, PLA obojí. Paměťový prvek je tranzistor s plovoucím hradlem.
> - Litografii zlepšuje OPC, PSM a EUV. SOI ruší latch-up, FinFET a GAA lépe ovládají kanál.
> - Při zmenšování roste zpoždění spojů, zpoždění hradel klesá.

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

V náplni předmětu ([01 s. 3](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=3)) jsou typy ASIC a jejich **porovnání** výslovně uvedené. Čekej otázku typu „porovnej a vyber“.

## Porovnání typů ASIC

| | Plně zákaznický | Standardní buňky | Hradlové pole | FPGA |
|---|---|---|---|---|
| Co navrhuji | všechny vrstvy | umístění a propojení knihovních buněk | jen propojení (metal) | konfiguraci |
| Co se vyrábí pro mě | všechny masky | všechny masky | jen masky kovů | nic |
| Čas návrhu a výroby | nejdelší | dlouhá výroba | krátká výroba | nejkratší |
| Využití plochy, rychlost | nejlepší | dobré | horší | nejhorší |
| Vyplatí se | velmi velké série, analog | velké série | střední série | malé série, prototyp |
| Typicky | analog, µP, paměti, převodníky | číslicové bloky | 100 až 1 M hradel, ne RAM/ALU | číslicové systémy |

*Zdroj: [02, s. 35–73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35)*

- **Standardní buňka:** jednotná **výška** (napájení na sebe navazuje), knihovna s datasheetem: funkce, plocha, zpoždění, zátěž. Proti hradlovému poli asi **1 : 4** menší plocha.
- **Makrobuňky:** kombinace plně zákaznických bloků (RAM) a standardních buněk; krátký návrh, výroba všech vrstev.
- **Hradlové pole (gate array):** řady tranzistorů a mezi nimi propojovací **kanály**. Dvoufázová výroba: 1. předvyrobené čipy na sklad až po metalizaci, 2. zákaznická metalizace a pouzdření.
- **Sea-of-gates:** pole **bez kanálů**, spoje vedou nad tranzistory; 1 M až 1 G hradel, zvládne i RAM a ALU. Sousední buňky se oddělí oxidem, nebo **trvale zavřeným hradlem** (NMOS na VSS, PMOS na VDD).

> [!note] Úloha ze slidů (02 s. 44–46)
>
> [02, s. 44–46](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=44): dokreslit metalizaci dvou NANDů a klopného obvodu D do pole tranzistorů. Pomůcka: u NAND jsou **NMOS v sérii** (výstup – A – B – VSS) a **PMOS paralelně** (společný výstup uprostřed, oba kraje na VDD). Zkus si to nakreslit.

### Ekonomika (02 s. 73)

**📖 Slidy:** [02, s. 73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)

![Celkové náklady podle počtu kusů](magistr/B2M34NAIO/img/asic-naklady.svg)

*Zdroj: [02, s. 73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)*

$$
N_{celk}(n)=N_{fix}+n\,c,\qquad n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}
$$

*Vlastní zápis grafu z [02, s. 73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)*

$N_{fix}$ jsou jednorázové náklady (NRE: návrh, masky), $c$ cena kusu. Příklad (vlastní čísla): ASIC 400 000 + 8 Kč/ks, FPGA 5 000 + 200 Kč/ks → $n=\frac{395\,000}{192}\approx$ **2060 kusů**.

## Programovatelné obvody (02 s. 53–72)

**📖 Slidy:** [02, s. 53](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53)

Základ je matice AND následovaná maticí OR (součet součinů).

| | Matice AND | Matice OR |
|---|---|---|
| **PROM** | pevná (úplný dekodér) | programovatelná |
| **PAL** | programovatelná | pevná |
| **PLA** | programovatelná | programovatelná |

**Paměťový prvek = tranzistor s plovoucím hradlem.** Elektrony na izolovaném hradle zvednou $V_T$, takže se při běžném čtecím napětí neotevře.

| | Zápis | Mazání | Pozn. |
|---|---|---|---|
| **EPROM** | lavinová injekce, asi 20 V | UV zářením, celý čip | 1 tranzistor na bit |
| **EEPROM** | tunelování tenkým oxidem | elektricky, po bitech či bajtech | $V_T$ se špatně hlídá → 2. (výběrový) tranzistor na bit |
| **Flash** | injekce nebo tunelování | elektricky, po blocích | víc bitů na buňku: SLC 1, MLC 2, TLC 3, QLC 4; 3D vrstvení |

*Mazání po bajtech a blocích je mimo podklady.*

**FPGA:** pole konfigurovatelných logických bloků (**CLB**: tabulky, klopné obvody), mezi nimi propojovací kanály s maticemi spínačů (**PSM**) a po obvodu I/O bloky. Výhoda: návrh během dnů, změna v hotovém zařízení. Nevýhoda: programovatelné spoje mají R a C, takže nižší hodinový kmitočet, větší plocha a spotřeba než ASIC.

## Úrovně abstrakce (02 s. 31–34)

**📖 Slidy:** [02, s. 31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=31)

Systém → modul → hradlo → obvod → součástka. Na každé úrovni se popisuje **funkce, struktura a geometrie** (Gajskiho diagram Y):

| Osa | Analog | Číslicové |
|---|---|---|
| Funkce | algoritmus → netlist → model BSIM → diferenciální rovnice | algoritmus → RTL → Booleovy rovnice → diferenciální rovnice |
| Struktura | analogový systém → OZ, ADC → dif. pár, zrcadlo → tranzistor | procesor → ALU, registr → hradla → tranzistor |
| Geometrie | floorplan → párové struktury → topologie tranzistoru → polygon | floorplan → standardní buňky → topologie hradel → polygon |

Číslicová cesta má mezi úrovněmi automatické překlady (syntéza, place & route), analogová je z velké části ruční.

## Technologie výroby (01 s. 53–56)

**📖 Slidy:** [01, s. 53](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=53)

**Základní operace:** příprava monokrystalu a substrátu, litografie, leptání, termická oxidace, difúze, implantace, nanášení vrstev (PVD, CVD), epitaxe, pouzdření.

**Fotolitografický cyklus:** oxidace (vrstva) → nanesení fotorezistu → expozice přes masku → vyvolání → leptání → odstranění rezistu → mytí a sušení → další krok.

**Zlepšení rozlišení ([01, s. 55](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55)):**
- **OPC** (Optical Proximity Correction): maska se záměrně předkreslí (rohy, konce čar), aby po difrakci vyšel správný tvar. Od 130 nm.
- **PSM** (Phase Shift Mask; na slidu omylem „Margin“): sousední otvory mají fázi 0° a 180°, světlo se mezi nimi vyruší. Od 90 nm.
- **EUV:** vlnová délka **13,5 nm**, vše ve vakuu, protože záření se pohlcuje; místo čoček zrcadla z vrstev Mo/Si, reflexní maska.

## Tranzistory po planárním MOSFETu (01 s. 30–37, 58–60)

**📖 Slidy:** [01, s. 30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=30)

| Řešení | Podstata | Přínos |
|---|---|---|
| **SOI** | tranzistor na izolantu | menší kapacita přechodů a body effect, výkon +25–35 %, bez latch-up, menší svod do substrátu, až 250 °C, odolnost proti záření |
| **FinFET, GAA** | hradlo obklopí kanál ze 3 stran / dokola | lepší ovládání kanálu, menší podprahový proud |
| **Napjatý křemík** | tah (NMOS) nebo tlak (PMOS, SiGe v S/D) | větší pohyblivost, proud +10 % (N) a +30 % (P) |
| **High-k / kovové hradlo** | tlustší dielektrikum se stejnou kapacitou | menší svod hradlem (*důvod mimo podklady*) |
| **3D čipy, TSV** | průchody křemíkem mezi vrstvami čipů | krátké spoje, široká sběrnice, různé technologie v jednom pouzdře |

## Spoje a spotřeba

- **Zpoždění spojů** při zmenšování roste (menší průřez, větší R; menší mezera, větší C), zpoždění hradel klesá. Kolem 0,25 µm se kříží ([01, s. 41](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=41)). Pomáhá měď místo hliníku a dielektrikum s malým $\kappa$.
- **Snížení dynamické spotřeby** ($P=\alpha CV^2f$): vypínání hodin (clock gating), nižší napětí pro pomalé bloky.
- **Snížení statické spotřeby:** víc prahů $V_{TH}$ (nízký = rychlý, ale až 40× větší svod; dát jen do kritických cest), odpojení napájení celých bloků ([01, s. 38](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=38)).
- **Pouzdření** ([01, s. 50](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=50))**:** čip (die) na lead frame, plošky (pady) spojené drátky; na padech ochrana **ESD**.

**Historie v datech ([01, s. 14–18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=14)):** 1947 tranzistor (Bardeen, Brattain, Shockley), 1958 integrovaný obvod (Kilby, Noyce), 1971 Intel 4004: 2 300 tranzistorů, 108 kHz. Dnes 3 nm a kolem 300 milionů tranzistorů na mm².
