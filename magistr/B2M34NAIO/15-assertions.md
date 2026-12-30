# 15 – Assertions a verifikace číslicových obvodů

Hostující přednáška z listopadu 2025. Ke zkoušce čekám jednu pojmovou otázku nebo čtení krátkého zápisu PSL *[vlastní odhad]*.

> **⚡ Rychlé shrnutí**
>
> - **Assertion** je tvrzení v návrhu, které musí vždy platit. Nesyntetizuje se a hlásí chybu hned u zdroje [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12).
> - Black box vidí jen výstupy, white box i vnitřní stavy [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9), [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10).
> - PSL: `assert always/never (vlastnost) @rising_edge(clk)`; `cover` měří, že situace nastala [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24).
> - Constrained random: náhodné stimuly v mezích + model + funkční pokrytí + semínko [[7, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=37), [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38), [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39), [[7, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41).
> - 100 % code coverage není důkaz správnosti [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43).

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

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9), [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10), [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24), [[7, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=37), [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38), [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39), [[7, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41), [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Proč se verifikuje

- Návrh číslicového bloku: asi **30 % RTL, 70 % verifikace** (dnes až 80 %) [[7, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5).
- Cena opravy chyby ve specifikaci : návrhu : kvalifikaci : hotovém produktu = **1 : 10 : 100 : 1000** [[7, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5).
- Závěr: chyby hledat co nejdřív a co nejvíc → **design for verification** [[7, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5).

| Dynamická verifikace | Statická (formální) |
|---|---|
| simulace RTL nebo hradel s konkrétními stimuly | matematický důkaz bez stimulů |
| najde jen to, co stimuly vyvolají | ekvivalence (RTL proti netlistu), funkční formální verifikace |

Dynamický a statický přístup [[7, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=6).

**Testbench:** generátor hodin, resetu a stimulů → DUT a vedle něj **model** → porovnání výstupů → OK/FAIL. Self-checking test se vyhodnotí sám [[7, s. 6–7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=6).

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5), [[7, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=6), [[7, s. 6–7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Black box, white box a assertion

**Black box:** sleduji jen výstupy. Chyba uvnitř se musí nejdřív **zpropagovat** na výstup, což trvá dlouho nebo se nestane; potom ji zpětně trasuji. Některé vlastnosti se na funkci neprojeví vůbec (např. nefunkční vypínání hodin; [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9)).

**White/gray box:** kontroly přímo uvnitř bloku, lepší **pozorovatelnost** a **řiditelnost** [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10).

> [!important] Definice
>
> **Assertion** je tvrzení (predikát) umístěné v návrhu, které musí být v daném místě vždy pravdivé. Zachycuje vlastnost ze specifikace ve spustitelné podobě. **Nesyntetizuje se**, nepřidá žádnou logiku. Princip *fail fast*: ohlásí chybu u zdroje a hned [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12).

**Co se změní v práci:** log řekne místo a čas chyby, odpadne propagace a trasování. Často ji opraví sám návrhář dřív, než se zapojí verifikátor, nebo ji objeví už při psaní [[7, s. 13–15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=13).

![Black box a white box](magistr/B2M34NAIO/img/ustni-black-white-box.svg)

*Vlastní obrázek podle: [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10)*

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9), [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10), [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12), [[7, s. 13–15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Zápis

**Čisté VHDL**, sběrnice v kódu 1 z N (vlastní zápis podle [[7, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=11)):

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

**PSL** totéž na jeden řádek: `-- psl assert always onehot(sel) @rising_edge(clk);` [[7, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=22)

| Jazyk | Vlastnosti |
|---|---|
| VHDL `assert`, knihovna OVL | funguje všude, zdlouhavé |
| **PSL** (IEEE 1850) | píše se do komentářů `-- psl`, nástroj bez podpory je přeskočí; součást VHDL-2008 |
| **SVA** (SystemVerilog Assertions) | součást SystemVerilogu |

Jazyky [[7, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=21), PSL v komentářích [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23).

### Anatomie PSL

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

Části zápisu [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24), omezení a vzorkování [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24), [[7, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=25).

![Kontrola zápisu do plné fronty](magistr/B2M34NAIO/img/karta-assert-fifo.svg)

*Vlastní obrázek podle [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23)*

**De Morgan:** `never (a and b)` = `always (not a or not b)` *[vlastní výpočet]*.

**Kvíz [[7, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=26):** `assert always (write='1' -> next empty='0')`. Po zápisu nesmí být FIFO v dalším taktu prázdná.

### Sekvence a opakování

| Zápis | Význam |
|---|---|
| `{a; b}` | a, v dalším taktu b |
| `a[*]` / `a[+]` | 0 a víc / 1 a víc opakování po sobě |
| `a[*3]` | přesně 3× po sobě |
| `a[*3:10]`, `a[*3:inf]` | 3 až 10× / aspoň 3× |
| `a[=3]` | 3 výskyty, ne nutně po sobě |
| `a[->3]` | jako předchozí, ale sekvence končí třetím výskytem |

Operátory [[7, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=27), [[7, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=28).

Handshake:

```vhdl
{(req and not ack)[*4]; (req and ack)[*3]; (not req and ack)[*2]; (not req and not ack)[*2]}
```

Samotná sekvence nic nekontroluje, musí se použít v `assert` nebo `cover` [[7, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=27).

> [!warning] Mimo podklady: totéž v SVA a vacuous pass
>
> `assert property (@(posedge clk) req |-> ##[1:3] ack);`: po `req` přijde `ack` do 1 až 3 taktů *[mimo podklady předmětu]*. Když `req` nikdy nenastane, implikace „projde“ naprázdno (*vacuous pass*). Proto se přidává `cover`; stejný smysl má poznámka na [[7, s. 45]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45), že nespuštěná assertion může znamenat problém.

![Tři druhy opakování v PSL](magistr/B2M34NAIO/img/karta-psl-opakovani.svg)

*Vlastní obrázek podle [[7, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=28)*

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=11), [[7, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=21), [[7, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=22), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24), [[7, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=25), [[7, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=26), [[7, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=27), [[7, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=28), [[7, s. 45]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Příklad: kde co hlídat (blok SRC)

| Část | assert | cover |
|---|---|---|
| FIFO | nikdy zápis do plné, čtení z prázdné; hodiny vypnuté v klidu | stav plno i prázdno nastal |
| konfigurační registry | platný index filtru | použity všechny režimy |
| přerušení | neaktivní, když je blok vypnutý | start v klidu i za běhu |

Kontroly a pokrytí [[7, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=17), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=19), převod do tabulky je *[vlastní]*.

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=17), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Výhody a nevýhody

| + | − |
|---|---|
| izolují a lokalizují chybu | musím se je naučit a psát **od začátku** |
| běží v každé simulaci bez ohledu na stimuly | psaní asi 1–3 % času RTL |
| slouží jako spustitelná dokumentace, putují s IP blokem | zpomalí simulaci nejvýš o 15–30 % |
| odhalí nejasnosti ve specifikaci | ve VHDL neohrabané |

Výhody [[7, s. 29–31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=29), nevýhody [[7, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=32).

**IP reuse:** cizí blok hlídá assertion na rozhraní, že ho správně integruji (protokol, reset) [[7, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=30), [[7, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=31).

**Kde začít** [[7, s. 50]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=50)**:** komentáře typu „tady nikdy nenastane…“ přepsat na assertion. Neopisovat RTL (`x <= x+1` nekontroluj) *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 29–31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=29), [[7, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=30), [[7, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=31), [[7, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=32), [[7, s. 50]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=50)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Constrained random verification

Deterministický test ověří jen to, co verifikátora napadlo („klapky na očích“). CRV [[7, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=36), [[7, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40):

1. **Náhodné stimuly s omezením** (platné adresy, rozsahy, pravděpodobnosti) [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39).
2. **Model** běží souběžně s návrhem, komparátor hlídá shodu [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38).
3. **Funkční pokrytí** řekne, co se vyzkoušelo [[7, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=37), [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38).
4. Nepokryté mezní stavy: víc běhů, úprava omezení, nakonec ruční test [[7, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=37).

Výhoda: velký stavový prostor, nečekané okrajové případy. Nevýhoda: složitější prostředí, větší počáteční investice, nehodí se pro první ladění [[7, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40). Opakovatelnost zajistí uložené **semínko (seed)** [[7, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41).

![Náhodná verifikace s omezením](magistr/B2M34NAIO/img/ustni-crv.svg)

*Vlastní obrázek podle: [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38), [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39)*

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=36), [[7, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=37), [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38), [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39), [[7, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40), [[7, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Kdy je hotovo: metriky pokrytí

| Metrika | Otázka | Druh |
|---|---|---|
| počet testů, pokrytí požadavků | kolik je napsáno a ověřeno? | plán |
| code (řádky, bloky) | vykonal se každý řádek? | implementační |
| FSM | navštívil automat všechny stavy a přechody? | implementační |
| expression | rozhodla každá část výrazu? | implementační |
| toggle | přepnul každý vodič 0→1 i 1→0? | implementační |
| **functional** | nastaly všechny důležité situace? | **funkční, píše se ručně** |

Metriky [[7, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42), [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43).

> [!important] Chyták
>
> 100 % code coverage neznamená, že obvod dělá, co má. Implementační metriky neříkají nic o **chybějící** funkci [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43).

**Zdroje ke kapitole**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42), [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
