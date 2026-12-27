# 03 Výrobní dokumentace

> [!important] Co musíš umět
>
> Co předat **výrobci DPS** (Gerber, Excellon, zadání), co **osazovací firmě** (pasta, lepidlo, souřadnice, výkres, BOM) a co musí obsahovat **řádek BOM**. Přečíst jednoduchý úsek Gerberu.

> **⚡ Rychlá odpověď**
>
> - **Výrobce DPS:** Gerber (RS-274X) všech vrstev, masky a potisku, vrtání **Excellon**, obrys a frézování, skladba, technické zadání (počet, materiál, tloušťka, Cu, maska, povrch, termín) [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20).
> - **Osazovací firma:** šablona pasty, body lepidla, **souřadnice** (REFDES, hodnota, pouzdro, X, Y, natočení, MIRROR), výkres osazení, **BOM**, fiducials [[3, s. 13–18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13).
> - **Vždy uveď** jednotky, formát čísel (3.4), potlačení nul a zda je průměr otvoru vrták, nebo konečný [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11).
> - **Gerber:** `D01` kresli, `D02` přesuň se, `D03` blikni (ploška), `%ADD10C,…` definice clony, `G54D12` výběr clony, `M02` konec [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12). Ve formátu 3.4 je `X0018348` = 1,8348 *[vlastní odvození podle* [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)*]*.
> - **BOM, kondenzátor:** hodnota, **napětí, dielektrikum, tolerance**, pouzdro [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18). **Rezistor:** hodnota, tolerance, výkon, pouzdro. **IO:** úplné objednací číslo *[vlastní úvaha]*.
> - **ODB++, IPC-2581:** vrstvy, netlist i součástky v jednom; Gerber je obraz jedné vrstvy *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12), [[3, s. 13–18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20)

## Kdo co dostane

| Příjemce | Podklady |
|---|---|
| Výroba DPS [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20) | motivy spojů, nepájivá maska, potisk, vrtání, obrys a frézování, skladba, technické zadání |
| Osazení [[3, s. 13–18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13) | šablona pasty, body lepidla, souřadnice, výkres osazení, **BOM**, zaměřovací značky |
| Oživení a test [[3, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=21) | postup, testovací body, firmware, očekávané hodnoty, cyklování, zahoření |
| Mechanika [[3, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=22) | výkresy, 3D model, sestava |
| Balení, certifikace [[3, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=23), [[3, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=24) | obal, štítky, protokoly |
| Uživatel, servis [[3, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=25), [[3, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=26) | návod, servisní dokumentace |

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 13–18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=21), [[3, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=23), [[3, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=24), [[3, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=25), [[3, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=26)

## Data pro DPS

| Data | Formát | Obsah |
|---|---|---|
| Motivy vrstev | **Extended Gerber (RS-274X)** | spoje, maska, potisk, pasta, lepidlo; clony jsou uvnitř souboru [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12) |
| Vrtání | **Excellon** / Sieb & Meyer | souřadnice a nástroje; uveď, zda jde o průměr **vrtáku** nebo **konečný** průměr otvoru [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11) |
| Frézování, drážky | gerber ve zvláštní vrstvě | obrys, výřezy, V-drážka [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11) |
| Vše v jednom | **ODB++, IPC-2581** | vrstvy, netlist i součástky dohromady [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), obsah *[mimo podklady předmětu]* |

Vždy uveď **jednotky, formát čísel (např. 3.4) a potlačení nul** [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11).

### Jak číst Gerber

| Zápis | Význam |
|---|---|
| `%ADD10C,0.0550*%` | definice clony D10: kruh o průměru 0,055 |
| `G54D12*` | vyber clonu D12 |
| `X0018348Y0033622D02*` | přesuň se na (1,8348; 3,3622) bez svícení (formát 3.4) |
| `…D01*` | jeď se zapnutým světlem = **nakresli spoj** |
| `…D03*` | **blikni** = ploška |
| `M02*` | konec souboru |

*Tabulka podle* [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)

Excellon: `T1C0.0300` = nástroj T1 průměr 0,03; `T1` = výměna vrtáku; `M30` = konec [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12).

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)

## Osazení

- Souřadnice: REFDES, VALUE, pouzdro, X, Y, ROTATE, MIRROR [[3, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=16); **YES = spodní strana** *[vlastní úvaha]*.
- **Fiducials** (zaměřovací značky) slouží automatu i sítotisku pasty [[3, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=15), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=16).
- Lepidlo drží SMD při pájení vlnou *[mimo podklady předmětu]*: bod pod 0603–1206, 2 body pod SO8–16, 4 pod SOL [[3, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=14).

### Správný řádek BOM

| Součástka | Musí obsahovat | Špatně → správně (příklad AI) |
|---|---|---|
| Kondenzátor | hodnota, **napětí, dielektrikum, tolerance**, pouzdro | „100n“ → „100 nF / 50 V / X7R / 10 % / 0603“ [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18) |
| Rezistor | hodnota, **tolerance**, pouzdro, výkon | „10k“ → „10 kΩ / 1 % / 0,1 W / 0603“ [[3, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=16), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18) |
| IO | úplný kód: pouzdro, teplotní rozsah, balení | „MAX3232“ → úplné objednací číslo výrobce *[vlastní úvaha]* |

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=14), [[3, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=15), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=16), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18)

## Zadání pro výrobce: vzor

100 ks (výhled 1000), bezolovnatě, 4 vrstvy FR4, 1,55 mm, Cu 18 µm, zelená maska, HAL, konečné průměry otvorů, potisk TOP+BOT, 15 pracovních dní [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20). K tomu případně panelizace, řízená impedance (viz [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md)), sušení, mytí [[3, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=19).

**Panelizace:** rozteč = rozměr desky + mezera. Deska 43,2 × 37,6 mm s mezerou 1,6 mm → rozteč **44,8 × 39,2 mm** [[15, s. 7]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=19), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20)
- [15] ZÁHLAVA, V. *ViewMate*: [[15, s. 7]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Postup v PCB Editoru (návod, seminární část)

padstack → pouzdro (symbol) [[14, s. 1–8]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → netlist (Design Sync) [[14, s. 9–12]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → vrstvy a barvy [[14, s. 18–21]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → **Constraint Manager** (Physical = šířky a prokovy, Spacing = izolační vzdálenosti různých netů, Same Net Spacing = totéž uvnitř netu kvůli technologii) [[14, s. 24]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 25]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → obrys [[14, s. 28]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → rozmístění [[14, s. 26]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 30]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → fanout a spoje [[14, s. 31]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 32]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → rozlitá měď [[14, s. 37]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → Design Status [[14, s. 41]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → NC Drill [[14, s. 43]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) → Gerber [[14, s. 44]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

Plošku chladiče připoj k mědi **bez termálního můstku** (FULL CONTACT), ostatní plošky s můstkem kvůli pájitelnosti [[14, s. 40]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

**Zdroje ke kapitole**

- [14] *PCB Editor 22.1: návod*: [[14, s. 1–8]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 9–12]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 18–21]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 24]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 25]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 26]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 28]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 30]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 31]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 32]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 37]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 40]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 41]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 43]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[14, s. 44]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Typické chyby

- Chybí jednotky nebo formát souřadnic: deska vyjde 10× nebo 25,4× jinak *[vlastní úvaha]*.
- Neuvedeno, zda průměr otvoru platí před pokovením nebo po něm [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11).
- V BOM chybí napětí a dielektrikum kondenzátoru [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18).
- Data se neprohlédnou nezávislým prohlížečem (ViewMate) před odesláním [[15, s. 1]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18)
- [15] ZÁHLAVA, V. *ViewMate*: [[15, s. 1]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Cvičné otázky (AI)

1. **Co pošleš výrobci DPS?** Gerbery všech vrstev, vrtání, obrys, skladbu a technické zadání (materiál, tloušťka, Cu, povrch, maska, počet, termín) [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20).
2. **Rozdíl D01, D02, D03?** Kresli, přesuň se, blikni [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12).
3. **Co znamená X0018348 ve formátu 3.4?** 1,8348 (poslední 4 číslice jsou desetinné) *[vlastní odvození podle* [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12)*]*.
4. **K čemu jsou fiducials?** K zaměření automatu a šablony pasty [[3, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=15).
5. **Co má být u kondenzátoru v BOM?** Hodnota, napětí, dielektrikum, tolerance, pouzdro [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18).
6. **Co znamená MIRROR = YES?** Součástka je na spodní straně *[vlastní úvaha]*.
7. **Čím se liší ODB++ od Gerberu?** Nese celou desku (vrstvy, vrtání, netlist, součástky), Gerber jen obraz jedné vrstvy *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12), [[3, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=15), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=20)
