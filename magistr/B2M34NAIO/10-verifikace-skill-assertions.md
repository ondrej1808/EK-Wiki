# 10 – Verifikace, Cadence, SKILL a assertions

*Zdroj: `001_CDN_SKILL_intro-1.pdf` s. 3–19; `008_BGR.pdf` s. 10–35; `009_Layout_CMs_OpAmp.pdf` s. 3–11, 40–54; řešení úkolu SKILL; `HW_09_-_OpAmp_Layout.pdf`; přednáška [`02 Postup návrhu` s. 21–29](https://moodle.fel.cvut.cz/mod/resource/view.php?id=432984&redirect=1#page=21). Assertions mají vlastní [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

> **⚡ Rychlé shrnutí**
>
> - **DRC**: jde to vyrobit? **LVS**: je to tentýž obvod? **PEX**: jaké R a C přidaly spoje?
> - Pět pravidel DRC: width, space, enclosure, overlap, extension.
> - Po extrakci se opakují simulace, hlídá se hlavně PM, GBW a offset.
> - Tape-out = odevzdání GDSII. Test nejdřív na waferu, potom v pouzdře.
> - SKILL je jazyk Cadence podobný Lispu, příkazy jdou do CIW.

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

## Fyzická verifikace

| Kontrola | Otázka | Vstup | Typická chyba |
|---|---|---|---|
| **DRC** (Design Rule Check) | Jde to vyrobit? | layout + pravidla | mezera kovů, přesah přes kontakt, `StampErrorMult` |
| **LVS** (Layout vs. Schematic) | Je to tentýž obvod? | layout + schéma | zkrat, rozpojení, jiné W/L/m, chybějící pin |
| **PEX / LPE** (Parasitic Extraction) | Jaké R a C přidaly spoje? | layout bez chyb LVS | pokles PM a GBW po layoutu |
| **ERC** | Je elektricky smysluplný? | netlist | plovoucí hradlo nebo jáma |

**Pět geometrických pravidel DRC ([02 s. 23](https://moodle.fel.cvut.cz/mod/resource/view.php?id=432984&redirect=1#page=23))**, nauč se je nakreslit:

| Pravidlo | Co hlídá |
|---|---|
| **width** | nejmenší šířka tvaru (přerušení vodiče) |
| **space** | nejmenší mezera (zkrat) |
| **enclosure** | jedna vrstva obklopuje druhou, např. kov přes kontakt |
| **overlap** | překryv dvou vrstev |
| **extension** | přesah přes hranu, např. poly přes difúzi (jinak zkrat D–S) |

**Nástroje na extrakci ([02 s. 25](https://moodle.fel.cvut.cz/mod/resource/view.php?id=432984&redirect=1#page=25)):** Quantus, StarRC.

**`PSUB_StampErrorMult`:** substrát je jeden uzel, ale dotýká se ho víc různých sítí, protože PTAP nejsou navzájem propojené. Oprava: všechny PTAP spojit kovem (u N-well totéž s NTAP).

**LVS postup ([02 s. 24](https://moodle.fel.cvut.cz/mod/resource/view.php?id=432984&redirect=1#page=24)):** rozpoznání součástek z vrstev → určení spojů → netlist z layoutu → porovnání se schématem včetně W/L, odporů a počtu prstů. VDD, VSS a vstupy/výstupy musí mít v layoutu popisky. **DRC clean neznamená LVS clean** a naopak. Dummy a anténní diody musí být i ve schématu, proto vzniká `schematic_be` (backend schéma).

**Po PEX** se opakují simulace. Nejčastěji se zhorší fázová bezpečnost, GBW, offset (nesymetrické odpory) a přeslechy.

**Kontrola po layoutu ([06 s. 29](https://moodle.fel.cvut.cz/mod/resource/view.php?id=434543&redirect=1#page=29)):** DRC, LVS, extrakce RC, potom AC a tran: póly, PM, SR nahoru i dolů, ustálení; PVT a statistika. Výsledek se zapíše do **téže tabulky** specifikace před layoutem a po něm.

## Tape-out a testování (02 s. 27–29, 01 s. 48)

**📖 Slidy:** [02, s. 27](https://moodle.fel.cvut.cz/mod/resource/view.php?id=432984&redirect=1#page=27) · [01, s. 48](https://moodle.fel.cvut.cz/mod/resource/view.php?id=432983&redirect=1#page=48)

- **Tape-out:** odevzdání GDSII výrobci, následuje výroba masek.
- **Test na waferu** hroty ještě **před pouzdřením**, aby se nepouzdřily vadné čipy; potom test v pouzdře.
- Test se navrhuje **současně s čipem**: testovací plošky a pomocné obvody. Musí být rychlý, čas testeru je součást ceny.
- **Charakterizace:** podrobné měření několika kusů přes teplotu a napájení, porovnání se simulací.

## Od schématu k layoutu

1. Uložit hotové schéma, **odstranit ideální zdroje** a zátěže, proměnné nahradit čísly.
2. Vytvořit `schematic_be` s dummy, anténními diodami a počtem prstů.
3. Layout XL: *Connectivity → Update → Components and Nets* (vygeneruje pcell a piny 0,4 × 0,4 µm).
4. Floorplan, MODGEN (pole, vzor, dummy), tapy, kontakty hradel.
5. Routing, DRC, LVS, PEX.

**pCell** = parametrická buňka: layout se generuje z W, L, počtu prstů, volby bodytie a kontaktu hradla.

## Simulace a testbench

| Analýza | Co z ní dostanu |
|---|---|
| `dc` | pracovní bod, $V_{DSAT}$, ICMR, offset, sweep teploty |
| `ac` | zisk, GBW, PM, CMRR, PSRR |
| `tran` | SR, ustálení, start-up |
| `noise` | šumová hustota, příspěvky prvků |
| `stb` | stabilita uzavřené smyčky bez jejího rozpojení |
| parametric / corners / Monte Carlo | rozptyl |

**Open-loop AC u velkého zisku:** DC zpětnou vazbou přes velké R nebo L udržet pracovní bod, pro AC smyčku rozpojit velkým C.

**PVT skriptem (Ocean):** `foreach` přes corners mění sekci modelu (`modelFile`), `paramAnalysis` rozmítá teplotu, `value(VT("/vbgr") 200u)` odečte ustálenou hodnotu, `peakToPeak` rozptyl. V domácím úkolu bylo pro sweep nutné spustit `paramRun()`, samotné `run()` ho neprovedlo. Proměnné rozlišují velikost písmen (`VDD` není `vdd`).

## SKILL základy

SKILL je skriptovací jazyk Cadence odvozený od Lispu. Příkazy se zadávají do **CIW** (Command Interpreter Window) nebo ze souboru `.il`.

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

```lisp
; Vybrane objekty prepne na Metal2 a nastavi aktivni vrstvu
hiSetBindKey("Layout" "Meta<Key>2"
  "progn(pteSetActiveLpp(\"Metal2 drawing\") geGetSelSet()~>layerName=\"Metal2\")")
```

> [!important] Chyták z úlohy 1
>
> Klávesa Alt se v bindkey jmenuje **Meta**, ne Alt (001 s. 19).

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

*Druhý příklad je vlastní (AI) a není odzkoušený ve Virtuosu.* Stavební prvky: `procedure`, `let` (lokální proměnné), `if/then/else`, `when`, `foreach`, `list`, `car`/`cdr`/`nth`, `setof`, `printf`. Pravda je `t`, nepravda `nil`; `t` proto nepoužívej jako název proměnné.

## Assertions

Vlastní kapitola podle přednášky Ing. Šťastného: [15 – Assertions a verifikace číslicových obvodů](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

**V analogu** (*mimo podklady*): Spectre `assert` hlídá $V_{GS}$, $V_{DS}$ a saturaci prvku; v mixed-signal simulaci lze hlídat třeba to, že `power_good` je aktivní jen při platném bandgapu.
