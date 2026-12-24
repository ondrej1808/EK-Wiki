# 14 – Typy ASIC a technologie

*Zdroj: přednáška `02 Postup návrhu` s. 30–73 (úrovně abstrakce, typy ASIC, PLD, FPGA); `01 Úvod-opakování` s. 13–64 (technologie, spoje, spotřeba).*

> **⚡ Rychlé shrnutí**
>
> - Typy podle toho, kolik masek je na míru: plně zákaznický a standardní buňky všechny, hradlové pole jen kovy, FPGA žádná.
> - Volba podle počtu kusů: $n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}$.
> - PROM programuje OR, PAL AND, PLA obojí. Paměťový prvek je tranzistor s plovoucím hradlem.
> - Litografii zlepšuje OPC, PSM a EUV. SOI ruší latch-up, FinFET a GAA lépe ovládají kanál.
> - Při zmenšování roste zpoždění spojů, zpoždění hradel klesá.

V náplni předmětu (01 s. 3) jsou typy ASIC a jejich **porovnání** výslovně uvedené. Čekej otázku typu „porovnej a vyber“.

## Porovnání typů ASIC

| | Plně zákaznický | Standardní buňky | Hradlové pole | FPGA |
|---|---|---|---|---|
| Co navrhuji | všechny vrstvy | umístění a propojení knihovních buněk | jen propojení (metal) | konfiguraci |
| Co se vyrábí pro mě | všechny masky | všechny masky | jen masky kovů | nic |
| Čas návrhu a výroby | nejdelší | dlouhá výroba | krátká výroba | nejkratší |
| Využití plochy, rychlost | nejlepší | dobré | horší | nejhorší |
| Vyplatí se | velmi velké série, analog | velké série | střední série | malé série, prototyp |
| Typicky | analog, µP, paměti, převodníky | číslicové bloky | 100 až 1 M hradel, ne RAM/ALU | číslicové systémy |

- **Standardní buňka:** jednotná **výška** (napájení na sebe navazuje), knihovna s datasheetem: funkce, plocha, zpoždění, zátěž. Proti hradlovému poli asi **1 : 4** menší plocha.
- **Makrobuňky:** kombinace plně zákaznických bloků (RAM) a standardních buněk; krátký návrh, výroba všech vrstev.
- **Hradlové pole (gate array):** řady tranzistorů a mezi nimi propojovací **kanály**. Dvoufázová výroba: 1. předvyrobené čipy na sklad až po metalizaci, 2. zákaznická metalizace a pouzdření.
- **Sea-of-gates:** pole **bez kanálů**, spoje vedou nad tranzistory; 1 M až 1 G hradel, zvládne i RAM a ALU. Sousední buňky se oddělí oxidem, nebo **trvale zavřeným hradlem** (NMOS na VSS, PMOS na VDD).

> [!note] Úloha ze slidů (02 s. 44–46)
>
> Dokreslit metalizaci dvou NANDů a klopného obvodu D do pole tranzistorů. Pomůcka: u NAND jsou **NMOS v sérii** (výstup – A – B – VSS) a **PMOS paralelně** (společný výstup uprostřed, oba kraje na VDD). Zkus si to nakreslit.

### Ekonomika (02 s. 73)

![Celkové náklady podle počtu kusů](magistr/B2M34NAIO/img/asic-naklady.svg)

$$
N_{celk}(n)=N_{fix}+n\,c,\qquad n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}
$$

$N_{fix}$ jsou jednorázové náklady (NRE: návrh, masky), $c$ cena kusu. Příklad (vlastní čísla): ASIC 400 000 + 8 Kč/ks, FPGA 5 000 + 200 Kč/ks → $n=\frac{395\,000}{192}\approx$ **2060 kusů**.

## Programovatelné obvody (02 s. 53–72)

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

Systém → modul → hradlo → obvod → součástka. Na každé úrovni se popisuje **funkce, struktura a geometrie** (Gajskiho diagram Y):

| Osa | Analog | Číslicové |
|---|---|---|
| Funkce | algoritmus → netlist → model BSIM → diferenciální rovnice | algoritmus → RTL → Booleovy rovnice → diferenciální rovnice |
| Struktura | analogový systém → OZ, ADC → dif. pár, zrcadlo → tranzistor | procesor → ALU, registr → hradla → tranzistor |
| Geometrie | floorplan → párové struktury → topologie tranzistoru → polygon | floorplan → standardní buňky → topologie hradel → polygon |

Číslicová cesta má mezi úrovněmi automatické překlady (syntéza, place & route), analogová je z velké části ruční.

## Technologie výroby (01 s. 53–56)

**Základní operace:** příprava monokrystalu a substrátu, litografie, leptání, termická oxidace, difúze, implantace, nanášení vrstev (PVD, CVD), epitaxe, pouzdření.

**Fotolitografický cyklus:** oxidace (vrstva) → nanesení fotorezistu → expozice přes masku → vyvolání → leptání → odstranění rezistu → mytí a sušení → další krok.

**Zlepšení rozlišení (s. 55):**
- **OPC** (Optical Proximity Correction): maska se záměrně předkreslí (rohy, konce čar), aby po difrakci vyšel správný tvar. Od 130 nm.
- **PSM** (Phase Shift Mask; na slidu omylem „Margin“): sousední otvory mají fázi 0° a 180°, světlo se mezi nimi vyruší. Od 90 nm.
- **EUV:** vlnová délka **13,5 nm**, vše ve vakuu, protože záření se pohlcuje; místo čoček zrcadla z vrstev Mo/Si, reflexní maska.

## Tranzistory po planárním MOSFETu (01 s. 30–37, 58–60)

| Řešení | Podstata | Přínos |
|---|---|---|
| **SOI** | tranzistor na izolantu | menší kapacita přechodů a body effect, výkon +25–35 %, bez latch-up, menší svod do substrátu, až 250 °C, odolnost proti záření |
| **FinFET, GAA** | hradlo obklopí kanál ze 3 stran / dokola | lepší ovládání kanálu, menší podprahový proud |
| **Napjatý křemík** | tah (NMOS) nebo tlak (PMOS, SiGe v S/D) | větší pohyblivost, proud +10 % (N) a +30 % (P) |
| **High-k / kovové hradlo** | tlustší dielektrikum se stejnou kapacitou | menší svod hradlem (*důvod mimo podklady*) |
| **3D čipy, TSV** | průchody křemíkem mezi vrstvami čipů | krátké spoje, široká sběrnice, různé technologie v jednom pouzdře |

## Spoje a spotřeba

- **Zpoždění spojů** při zmenšování roste (menší průřez, větší R; menší mezera, větší C), zpoždění hradel klesá. Kolem 0,25 µm se kříží (s. 41). Pomáhá měď místo hliníku a dielektrikum s malým $\kappa$.
- **Snížení dynamické spotřeby** ($P=\alpha CV^2f$): vypínání hodin (clock gating), nižší napětí pro pomalé bloky.
- **Snížení statické spotřeby:** víc prahů $V_{TH}$ (nízký = rychlý, ale až 40× větší svod; dát jen do kritických cest), odpojení napájení celých bloků (s. 38).
- **Pouzdření (s. 50):** čip (die) na lead frame, plošky (pady) spojené drátky; na padech ochrana **ESD**.

**Historie v datech (s. 14–18):** 1947 tranzistor (Bardeen, Brattain, Shockley), 1958 integrovaný obvod (Kilby, Noyce), 1971 Intel 4004: 2 300 tranzistorů, 108 kHz. Dnes 3 nm a kolem 300 milionů tranzistorů na mm².
