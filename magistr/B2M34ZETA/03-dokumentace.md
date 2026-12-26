# 03 Výrobní dokumentace

> [!important] Co musíš umět
>
> Co předat **výrobci DPS** (Gerber, Excellon, zadání), co **osazovací firmě** (pasta, lepidlo, souřadnice, výkres, BOM) a co musí obsahovat **řádek BOM**. Přečíst jednoduchý úsek Gerberu.

> **⚡ Rychlá odpověď**
>
> - **Výrobce DPS:** Gerber (RS-274X) všech vrstev, masky a potisku, vrtání **Excellon**, obrys a frézování, skladba, technické zadání (počet, materiál, tloušťka, Cu, maska, povrch, termín).
> - **Osazovací firma:** šablona pasty, body lepidla, **souřadnice** (REFDES, hodnota, pouzdro, X, Y, natočení, MIRROR), výkres osazení, **BOM**, fiducials.
> - **Vždy uveď** jednotky, formát čísel (3.4), potlačení nul a zda je průměr otvoru vrták, nebo konečný.
> - **Gerber:** `D01` kresli, `D02` přesuň se, `D03` blikni (ploška), `%ADD10C,…` definice clony, `G54D12` výběr clony, `M02` konec. Ve formátu 3.4 je `X0018348` = 1,8348.
> - **BOM, kondenzátor:** hodnota, **napětí, dielektrikum, tolerance**, pouzdro. **Rezistor:** hodnota, tolerance, výkon, pouzdro. **IO:** úplné objednací číslo.
> - **ODB++, IPC-2581:** vrstvy, netlist i součástky v jednom; Gerber je obraz jedné vrstvy.

Zdroj: [03_ZET_dokumentace.pdf, slidy 2–26](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=2); `PCB_Editor_221_navod.pdf` a `viewmate_navod.pdf` (návody).

## Kdo co dostane (03/10–26)

| Příjemce | Podklady |
|---|---|
| Výroba DPS | motivy spojů, nepájivá maska, potisk, vrtání, obrys a frézování, skladba, technické zadání |
| Osazení | šablona pasty, body lepidla, souřadnice, výkres osazení, **BOM**, zaměřovací značky |
| Oživení a test | postup, testovací body, firmware, očekávané hodnoty, cyklování, zahoření |
| Mechanika | výkresy, 3D model, sestava |
| Balení, certifikace | obal, štítky, protokoly |
| Uživatel, servis | návod, servisní dokumentace |

## Data pro DPS

| Data | Formát | Obsah |
|---|---|---|
| Motivy vrstev | **Extended Gerber (RS-274X)** | spoje, maska, potisk, pasta, lepidlo; clony jsou uvnitř souboru |
| Vrtání | **Excellon** / Sieb & Meyer | souřadnice a nástroje; uveď, zda jde o průměr **vrtáku** nebo **konečný** průměr otvoru |
| Frézování, drážky | gerber ve zvláštní vrstvě | obrys, výřezy, V-drážka |
| Vše v jednom | **ODB++, IPC-2581** | vrstvy, netlist i součástky dohromady |

Vždy uveď **jednotky, formát čísel (např. 3.4) a potlačení nul**.

### Jak číst Gerber (03/12)

| Zápis | Význam |
|---|---|
| `%ADD10C,0.0550*%` | definice clony D10: kruh o průměru 0,055 |
| `G54D12*` | vyber clonu D12 |
| `X0018348Y0033622D02*` | přesuň se na (1,8348; 3,3622) bez svícení (formát 3.4) |
| `…D01*` | jeď se zapnutým světlem = **nakresli spoj** |
| `…D03*` | **blikni** = ploška |
| `M02*` | konec souboru |

Excellon: `T1C0.0300` = nástroj T1 průměr 0,03; `T1` = výměna vrtáku; `M30` = konec.

## Osazení (03/13–18)

- Souřadnice: REFDES, VALUE, pouzdro, X, Y, ROTATE, MIRROR (**YES = spodní strana**).
- **Fiducials** (zaměřovací značky) slouží automatu i sítotisku pasty.
- Lepidlo drží SMD při pájení vlnou: bod pod 0603–1206, 2 body pod SO8–16, 4 pod SOL.

### Správný řádek BOM

| Součástka | Musí obsahovat | Špatně → správně (příklad AI) |
|---|---|---|
| Kondenzátor | hodnota, **napětí, dielektrikum, tolerance**, pouzdro | „100n“ → „100 nF / 50 V / X7R / 10 % / 0603“ |
| Rezistor | hodnota, **tolerance**, pouzdro, výkon | „10k“ → „10 kΩ / 1 % / 0,1 W / 0603“ |
| IO | úplný kód: pouzdro, teplotní rozsah, balení | „MAX3232“ → úplné objednací číslo výrobce |

## Zadání pro výrobce: vzor (03/20)

100 ks (výhled 1000), bezolovnatě, 4 vrstvy FR4, 1,55 mm, Cu 18 µm, zelená maska, HAL, konečné průměry otvorů, potisk TOP+BOT, 15 pracovních dní. K tomu případně panelizace, řízená impedance (viz [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md)), sušení, mytí (03/19).

**Panelizace** (ViewMate návod): rozteč = rozměr desky + mezera. Deska 43,2 × 37,6 mm s mezerou 1,6 mm → rozteč **44,8 × 39,2 mm**.

## Postup v PCB Editoru (návod, seminární část)

padstack → pouzdro (symbol) → netlist (Design Sync) → vrstvy a barvy → **Constraint Manager** (Physical = šířky a prokovy, Spacing = izolační vzdálenosti různých netů, Same Net Spacing = totéž uvnitř netu kvůli technologii) → obrys → rozmístění → fanout a spoje → rozlitá měď → Design Status → NC Drill → Gerber.

Plošku chladiče připoj k mědi **bez termálního můstku** (FULL CONTACT), ostatní plošky s můstkem kvůli pájitelnosti.

## Typické chyby

- Chybí jednotky nebo formát souřadnic: deska vyjde 10× nebo 25,4× jinak.
- Neuvedeno, zda průměr otvoru platí před pokovením nebo po něm.
- V BOM chybí napětí a dielektrikum kondenzátoru.
- Data se neprohlédnou nezávislým prohlížečem (ViewMate) před odesláním.

## Cvičné otázky (AI)

1. **Co pošleš výrobci DPS?** Gerbery všech vrstev, vrtání, obrys, skladbu a technické zadání (materiál, tloušťka, Cu, povrch, maska, počet, termín).
2. **Rozdíl D01, D02, D03?** Kresli, přesuň se, blikni.
3. **Co znamená X0018348 ve formátu 3.4?** 1,8348 (poslední 4 číslice jsou desetinné).
4. **K čemu jsou fiducials?** K zaměření automatu a šablony pasty.
5. **Co má být u kondenzátoru v BOM?** Hodnota, napětí, dielektrikum, tolerance, pouzdro.
6. **Co znamená MIRROR = YES?** Součástka je na spodní straně.
7. **Čím se liší ODB++ od Gerberu?** Nese celou desku (vrstvy, vrtání, netlist, součástky), Gerber jen obraz jedné vrstvy.
