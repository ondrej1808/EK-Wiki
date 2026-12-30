# 10 – Verifikace, Cadence, SKILL a assertions

> **⚡ Rychlé shrnutí**
>
> - **DRC**: jde to vyrobit? **LVS**: je to tentýž obvod? **PEX**: jaké R a C přidaly spoje [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25)?
> - Pět pravidel DRC: width, space, enclosure, overlap, extension [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23).
> - Po extrakci se opakují simulace, hlídá se hlavně PM, GBW a offset [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29).
> - Tape-out = odevzdání GDSII. Test nejdřív na waferu, potom v pouzdře [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27), [[2, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29).
> - SKILL je jazyk Cadence podobný Lispu *[mimo podklady předmětu]*, příkazy jdou do CIW [[8, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=7).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **SKILL** | skriptovací jazyk Cadence |
| **DRC** | kontrola návrhových pravidel (Design Rule Check) |
| **LVS** | porovnání layoutu se schématem (Layout vs. Schematic) |
| **PEX** | extrakce parazitních R a C (Parasitic Extraction) |
| **PM** | fázová bezpečnost (Phase Margin) |
| **GBW** | totéž co GB, součin zisku a šířky pásma |
| **GDSII** | formát dat layoutu pro výrobu masek |
| **CIW** | příkazové okno Cadence (Command Interpreter Window) |
| **LPE** | totéž co PEX, extrakce z layoutu (Layout Parasitic Extraction) |
| **ERC** | kontrola elektrických pravidel (Electrical Rule Check) |
| **PTAP** | kontakt P-substrátu na VSS |
| **NTAP** | kontakt N-jámy na VDD |
| **VDD** | kladné napájení |
| **VSS** | záporné napájení nebo zem |
| **RC** | odpor a kapacita, časová konstanta $RC$ |
| **AC** | střídavý, malosignálový (Alternating Current) |
| **SR** | rychlost přeběhu výstupu, V/µs (Slew Rate) |
| **PVT** | proces, napětí, teplota (Process, Voltage, Temperature) |
| **MODGEN** | generátor polí součástek v Cadence (Module Generator) |
| **ICMR** | rozsah souhlasného vstupního napětí (Input Common-Mode Range) |
| **CMRR** | potlačení souhlasného signálu (Common-Mode Rejection Ratio) |
| **PSRR** | potlačení vlivu napájení (Power Supply Rejection Ratio) |
| **DC** | stejnosměrný (Direct Current) |

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25), [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26), [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27), [[2, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29)
- [8] BARRI, D. *Introduction Into SKILL (Cadence Program Language)*: [[8, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

## Fyzická verifikace

| Kontrola | Otázka | Vstup | Typická chyba |
|---|---|---|---|
| **DRC** (Design Rule Check) | Jde to vyrobit? | layout + pravidla | mezera kovů, přesah přes kontakt, `StampErrorMult` |
| **LVS** (Layout vs. Schematic) | Je to tentýž obvod? | layout + schéma | zkrat, rozpojení, jiné W/L/m, chybějící pin |
| **PEX / LPE** (Parasitic Extraction) | Jaké R a C přidaly spoje? | layout bez chyb LVS | pokles PM a GBW po layoutu |
| **ERC** | Je elektricky smysluplný? | netlist | plovoucí hradlo nebo jáma |

DRC a LVS [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), extrakce [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25), chyba `StampErrorMult` [[15, s. 46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=46). Ostatní typické chyby jsou *[vlastní shrnutí]*, ERC je *[mimo podklady předmětu]*.

**Pět geometrických pravidel DRC [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)**, nauč se je nakreslit:

| Pravidlo | Co hlídá |
|---|---|
| **width** | nejmenší šířka tvaru (přerušení vodiče) |
| **space** | nejmenší mezera (zkrat) |
| **enclosure** | jedna vrstva obklopuje druhou, např. kov přes kontakt |
| **overlap** | překryv dvou vrstev |
| **extension** | přesah přes hranu, např. poly přes difúzi (jinak zkrat D–S) |

**Nástroje na extrakci [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25):** Quantus, StarRC.

**`PSUB_StampErrorMult`:** substrát je jeden uzel, ale dotýká se ho víc různých sítí, protože PTAP nejsou navzájem propojené. Oprava: všechny PTAP spojit kovem (u N-well totéž s NTAP) [[15, s. 46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=46), *[vlastní úvaha]*.

![Pět pravidel DRC](magistr/B2M34NAIO/img/ustni-drc.svg)

*Vlastní obrázek podle: [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)*

**LVS postup [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24):** rozpoznání součástek z vrstev → určení spojů → netlist z layoutu → porovnání se schématem včetně W/L, odporů a počtu prstů [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24). VDD, VSS a vstupy/výstupy musí mít v layoutu popisky *[vlastní úvaha]*. **DRC clean neznamená LVS clean** a naopak *[vlastní úvaha]*. Dummy a anténní diody musí být i ve schématu, proto vzniká `schematic_be` (backend schéma) [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6).

**Po PEX** se opakují simulace. Nejčastěji se zhorší fázová bezpečnost, GBW, offset (nesymetrické odpory) a přeslechy [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26), *[vlastní úvaha]*.

**Kontrola po layoutu [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29):** DRC, LVS, extrakce RC, potom AC a tran: póly, PM, SR nahoru i dolů, ustálení; PVT a statistika. Výsledek se zapíše do **téže tabulky** specifikace před layoutem a po něm.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24), [[2, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25), [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6), [[15, s. 46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=46)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Tape-out a testování

- **Tape-out:** odevzdání GDSII výrobci, následuje výroba masek [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27).
- **Test na waferu** hroty ještě **před pouzdřením**, aby se nepouzdřily vadné čipy; potom test v pouzdře [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28), [[2, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29), [[1, s. 48]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=48).
- Test se navrhuje **současně s čipem**: testovací plošky a pomocné obvody. Musí být rychlý, čas testeru je součást ceny [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28).
- **Charakterizace:** podrobné měření několika kusů přes teplotu a napájení, porovnání se simulací [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28).

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 48]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=48)
- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27), [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28), [[2, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Od schématu k layoutu

1. Uložit hotové schéma, **odstranit ideální zdroje** a zátěže, proměnné nahradit čísly [[15, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=3), [[15, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=4), [[15, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=5).
2. Vytvořit `schematic_be` s dummy, anténními diodami a počtem prstů [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6).
3. Layout XL: *Connectivity → Update → Components and Nets* (vygeneruje pcell a piny 0,4 × 0,4 µm) [[15, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=9), [[15, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=10).
4. Floorplan, MODGEN (pole, vzor, dummy), tapy, kontakty hradel [[15, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=11), [[15, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=22), [[15, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=23).
5. Routing, DRC, LVS, PEX.

Postup [[15, s. 3–11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=3), MODGEN [[15, s. 22–24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=22), DRC [[15, s. 45–46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=45).

**pCell** = parametrická buňka: layout se generuje z W, L, počtu prstů, volby bodytie a kontaktu hradla [[15, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=20).

**Zdroje ke kapitole**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=3), [[15, s. 3–11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=3), [[15, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=4), [[15, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=5), [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6), [[15, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=9), [[15, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=10), [[15, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=11), [[15, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=20), [[15, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=22), [[15, s. 22–24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=22), [[15, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=23), [[15, s. 45–46]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Simulace a testbench

| Analýza | Co z ní dostanu |
|---|---|
| `dc` | pracovní bod, $V_{DSAT}$, ICMR, offset, sweep teploty |
| `ac` | zisk, GBW, PM, CMRR, PSRR |
| `tran` | SR, ustálení, start-up |
| `noise` | šumová hustota, příspěvky prvků |
| `stb` | stabilita uzavřené smyčky bez jejího rozpojení |
| parametric / corners / Monte Carlo | rozptyl |

Přehled je *[vlastní shrnutí]*, výčet analýz [[2, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=8).

**Open-loop AC u velkého zisku:** DC zpětnou vazbou přes velké R nebo L udržet pracovní bod, pro AC smyčku rozpojit velkým C *[vlastní úvaha]*.

**PVT skriptem (Ocean, [[14, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=26), [[14, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=30)):** `foreach` přes corners mění sekci modelu (`modelFile`), `paramAnalysis` rozmítá teplotu, `value(VT("/vbgr") 200u)` odečte ustálenou hodnotu, `peakToPeak` rozptyl. V domácím úkolu bylo pro sweep nutné spustit `paramRun()`, samotné `run()` ho neprovedlo *[vlastní výsledek, domácí úkol hw08]*. Proměnné rozlišují velikost písmen (`VDD` není `vdd`) *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=8)
- [14] BARRI, D. *Bandgap Reference (BGR) Theory + Simulation*: [[14, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=26), [[14, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## SKILL základy

SKILL je skriptovací jazyk Cadence odvozený od Lispu *[mimo podklady předmětu]*. Příkazy se zadávají do **CIW** (Command Interpreter Window) nebo ze souboru `.il` [[8, s. 7–8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=7).

| Příkaz | Význam |
|---|---|
| `2+3` | CIW vypíše 5 |
| `load("soubor.il")`, `loadi(...)` | spustí soubor; `loadi` pokračuje i přes chyby |
| `geGetSelSet()` | seznam vybraných objektů |
| `obj~>??` | všechny vlastnosti a hodnoty objektu |
| `obj~>layerName = "Metal2"` | změna vlastnosti |
| `hiSetBindKey("Layout" "<Key>w" "leHiCreateWire()")` | klávesová zkratka |
| `hiGetCurrentWindow()` | aktuální okno |
| `geGetEditCellView()` | právě editovaná buňka |

Příkazy [[8, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=8), [[8, s. 12–13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=12), [[8, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=16), [[8, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=18).

```lisp
; Vybrane objekty prepne na Metal2 a nastavi aktivni vrstvu
hiSetBindKey("Layout" "Meta<Key>2"
  "progn(pteSetActiveLpp(\"Metal2 drawing\") geGetSelSet()~>layerName=\"Metal2\")")
```

> [!important] Chyták z úlohy 1
>
> Klávesa Alt se v bindkey jmenuje **Meta**, ne Alt [[8, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=19).

```lisp
; Secte sirky vybranych tranzistoru (hodnoty CDF jsou retezce, napr. "1.5u")
; parametry: zadne, vraci: soucet sirek v metrech
procedure( mySumW()
  let( ((sum 0.0))
    foreach( inst geGetSelSet()
      when( inst~>w
        sum = sum + cdfParseFloatString(inst~>w) ) )
    sum ) )
```

Druhý příklad je *[vlastní (AI), neodzkoušený ve Virtuosu]*. Stavební prvky: `procedure`, `let` (lokální proměnné), `if/then/else`, `when`, `foreach`, `list`, `car`/`cdr`/`nth`, `setof`, `printf`. Pravda je `t`, nepravda `nil`; `t` proto nepoužívej jako název proměnné *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] BARRI, D. *Introduction Into SKILL (Cadence Program Language)*: [[8, s. 7–8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=7), [[8, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=8), [[8, s. 12–13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=12), [[8, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=16), [[8, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=18), [[8, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C01-skill.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Assertions

Vlastní kapitola podle přednášky [[7, s. 5–54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5): [15 – Assertions a verifikace číslicových obvodů](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

**V analogu** *[mimo podklady předmětu]*: Spectre `assert` hlídá $V_{GS}$, $V_{DS}$ a saturaci prvku; v mixed-signal simulaci lze hlídat třeba to, že `power_good` je aktivní jen při platném bandgapu.

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 5–54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
