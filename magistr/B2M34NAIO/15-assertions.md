# 15 – Assertions a verifikace číslicových obvodů

*Zdroj: přednáška [Šťastný, s. 5–54](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5) (Ing. Jakub Šťastný, ASICentrum). Hostující přednáška z 9. 11., do zkoušky očekávej jednu pojmovou otázku nebo čtení krátkého zápisu PSL (odhad).*

> **⚡ Rychlé shrnutí**
>
> - **Assertion** je tvrzení v návrhu, které musí vždy platit. Nesyntetizuje se a hlásí chybu hned u zdroje.
> - Black box vidí jen výstupy, white box i vnitřní stavy.
> - PSL: `assert always/never (vlastnost) @rising_edge(clk)`; `cover` měří, že situace nastala.
> - Constrained random: náhodné stimuly v mezích + model + funkční pokrytí + semínko.
> - 100 % code coverage není důkaz správnosti.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **PSL** | jazyk pro zápis vlastností návrhu (Property Specification Language) |
| **RTL** | popis na úrovni registrů (Register Transfer Level) |
| **DUT** | testovaný obvod (Device Under Test) |
| **VHDL** | jazyk pro popis číslicových obvodů |
| **OVL** | knihovna hotových kontrol (Open Verification Library) |
| **IEEE** | organizace vydávající technické normy |
| **SVA** | assertions v SystemVerilogu (SystemVerilog Assertions) |
| **FIFO** | fronta, první dovnitř, první ven (First In, First Out) |
| **SRC** | převodník vzorkovací frekvence (Sample Rate Converter) |
| **IP** | hotový převzatý blok návrhu (Intellectual Property) |
| **CRV** | náhodné testy s omezením (Constrained Random Verification) |
| **FSM** | stavový automat (Finite State Machine) |

## Proč se verifikuje

- Návrh číslicového bloku: asi **30 % RTL, 70 % verifikace** (dnes až 80 %).
- Cena opravy chyby ve specifikaci : návrhu : kvalifikaci : hotovém produktu = **1 : 10 : 100 : 1000** ([Šťastný, s. 5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5)).
- Závěr: chyby hledat co nejdřív a co nejvíc → **design for verification**.

| Dynamická verifikace | Statická (formální) |
|---|---|
| simulace RTL nebo hradel s konkrétními stimuly | matematický důkaz bez stimulů |
| najde jen to, co stimuly vyvolají | ekvivalence (RTL proti netlistu), funkční formální verifikace |

**Testbench:** generátor hodin, resetu a stimulů → DUT a vedle něj **model** → porovnání výstupů → OK/FAIL. Self-checking test se vyhodnotí sám ([Šťastný, s. 6–7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=6)).

## Black box, white box a assertion

**Black box:** sleduji jen výstupy. Chyba uvnitř se musí nejdřív **zpropagovat** na výstup, což trvá dlouho nebo se nestane; potom ji zpětně trasuji. Některé vlastnosti se na funkci neprojeví vůbec (např. nefunkční vypínání hodin; [Šťastný, s. 9](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9)).

**White/gray box:** kontroly přímo uvnitř bloku, lepší **pozorovatelnost** a **řiditelnost** ([Šťastný, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10)).

> [!important] Definice
>
> **Assertion** je tvrzení (predikát) umístěné v návrhu, které musí být v daném místě vždy pravdivé. Zachycuje vlastnost ze specifikace ve spustitelné podobě. **Nesyntetizuje se**, nepřidá žádnou logiku. Princip *fail fast*: ohlásí chybu u zdroje a hned ([Šťastný, s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12)).

**Co se změní v práci:** log řekne místo a čas chyby, odpadne propagace a trasování. Často ji opraví sám návrhář dřív, než se zapojí verifikátor, nebo ji objeví už při psaní ([Šťastný, s. 13–15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=13)).

## Zápis

**Čisté VHDL**, sběrnice v kódu 1 z N (vlastní zápis podle [Šťastný, s. 11](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=11)):

```vhdl
-- pragma synthesis_off
check_sel : process(clk)
  variable n : natural;
begin
  if rising_edge(clk) then
    n := 0;
    for k in sel'range loop
      if sel(k) = '1' then n := n + 1; end if;
    end loop;
    assert n = 1 report "sel neni one-hot" severity failure;
  end if;
end process;
-- pragma synthesis_on
```

**PSL** totéž na jeden řádek: `-- psl assert always onehot(sel) @rising_edge(clk);` ([Šťastný, s. 22](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=22))

| Jazyk | Vlastnosti |
|---|---|
| VHDL `assert`, knihovna OVL | funguje všude, zdlouhavé |
| **PSL** (IEEE 1850) | píše se do komentářů `-- psl`, nástroj bez podpory je přeskočí; součást VHDL-2008 |
| **SVA** (SystemVerilog Assertions) | součást SystemVerilogu |

*Zdroj: [Šťastný, s. 21](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=21)*

### Anatomie PSL (s. 23–26)

**📖 Slidy:** [Šťastný, s. 23](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23)

```vhdl
-- psl plny_zapis : assert never (write='1' and full='1')
--     report "Zapis do plne FIFO" @rising_edge(clk);
```

| Část | Význam |
|---|---|
| `plny_zapis :` | návěští, uvidím ho ve vlnách a logu |
| `assert` | kontroluj; `cover` měř výskyt; `assume` předpoklad pro formální nástroj; `restrict` omezení |
| `never` / `always` | nikdy / v každém taktu |
| `(...)` | sledovaná vlastnost |
| `report` | text do logu |
| `@rising_edge(clk)` | vzorkování hranou; brání falešným hlášením z hazardů |

**De Morgan:** `never (a and b)` = `always (not a or not b)`.

**Kvíz ([Šťastný, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=26)):** `assert always (write='1' -> next empty='0')`. Po zápisu nesmí být FIFO v dalším taktu prázdná.

### Sekvence a opakování (s. 27–28)

**📖 Slidy:** [Šťastný, s. 27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=27)

| Zápis | Význam |
|---|---|
| `{a; b}` | a, v dalším taktu b |
| `a[*]` / `a[+]` | 0 a víc / 1 a víc opakování po sobě |
| `a[*3]` | přesně 3× po sobě |
| `a[*3:10]`, `a[*3:inf]` | 3 až 10× / aspoň 3× |
| `a[=3]` | 3 výskyty, ne nutně po sobě |
| `a[->3]` | jako předchozí, ale sekvence končí třetím výskytem |

Handshake:

```vhdl
{(req and not ack)[*4]; (req and ack)[*3]; (not req and ack)[*2]; (not req and not ack)[*2]}
```

Samotná sekvence nic nekontroluje, musí se použít v `assert` nebo `cover`.

> [!warning] Mimo podklady: totéž v SVA a vacuous pass
>
> `assert property (@(posedge clk) req |-> ##[1:3] ack);`: po `req` přijde `ack` do 1 až 3 taktů. Když `req` nikdy nenastane, implikace „projde“ naprázdno (*vacuous pass*). Proto se přidává `cover`; stejný smysl má poznámka na [Šťastný, s. 45](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45), že nespuštěná assertion může znamenat problém.

## Příklad: kde co hlídat (blok SRC, s. 17–19)

**📖 Slidy:** [Šťastný, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=17)

| Část | assert | cover |
|---|---|---|
| FIFO | nikdy zápis do plné, čtení z prázdné; hodiny vypnuté v klidu | stav plno i prázdno nastal |
| konfigurační registry | platný index filtru | použity všechny režimy |
| přerušení | neaktivní, když je blok vypnutý | start v klidu i za běhu |

## Výhody a nevýhody

| + | − |
|---|---|
| izolují a lokalizují chybu | musím se je naučit a psát **od začátku** |
| běží v každé simulaci bez ohledu na stimuly | psaní asi 1–3 % času RTL |
| slouží jako spustitelná dokumentace, putují s IP blokem | zpomalí simulaci nejvýš o 15–30 % |
| odhalí nejasnosti ve specifikaci | ve VHDL neohrabané |

*Zdroj: výhody [Šťastný, s. 29–31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=29); nevýhody [Šťastný, s. 32](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=32)*

**IP reuse:** cizí blok hlídá assertion na rozhraní, že ho správně integruji (protokol, reset).

**Kde začít** ([Šťastný, s. 50](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=50))**:** komentáře typu „tady nikdy nenastane…“ přepsat na assertion. Neopisovat RTL (`x <= x+1` nekontroluj).

## Constrained random verification (s. 36–41)

**📖 Slidy:** [Šťastný, s. 36](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=36)

Deterministický test ověří jen to, co verifikátora napadlo („klapky na očích“). CRV:

1. **Náhodné stimuly s omezením** (platné adresy, rozsahy, pravděpodobnosti).
2. **Model** běží souběžně s návrhem, komparátor hlídá shodu.
3. **Funkční pokrytí** řekne, co se vyzkoušelo.
4. Nepokryté mezní stavy: víc běhů, úprava omezení, nakonec ruční test.

Výhoda: velký stavový prostor, nečekané okrajové případy. Nevýhoda: složitější prostředí, větší počáteční investice, nehodí se pro první ladění. Opakovatelnost zajistí uložené **semínko (seed)**.

## Kdy je hotovo: metriky pokrytí (s. 42–45)

**📖 Slidy:** [Šťastný, s. 42](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42)

| Metrika | Otázka | Druh |
|---|---|---|
| počet testů, pokrytí požadavků | kolik je napsáno a ověřeno? | plán |
| code (řádky, bloky) | vykonal se každý řádek? | implementační |
| FSM | navštívil automat všechny stavy a přechody? | implementační |
| expression | rozhodla každá část výrazu? | implementační |
| toggle | přepnul každý vodič 0→1 i 1→0? | implementační |
| **functional** | nastaly všechny důležité situace? | **funkční, píše se ručně** |

> [!important] Chyták
>
> 100 % code coverage neznamená, že obvod dělá, co má. Implementační metriky neříkají nic o **chybějící** funkci.
