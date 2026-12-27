# 01 Design flow: od zadání k sériové výrobě

> [!important] Co musíš umět
>
> Vyjmenovat fáze vývoje ve správném pořadí a u každé říct, **co je jejím cílem a co se na ní testuje**. Vyjmenovat body specifikace. Vysvětlit, proč se EMC a testovatelnost řeší hned na začátku.

> **⚡ Rychlá odpověď**
>
> - **Pořadí fází:** specifikace (marketing) → návrh prototypu → **prototyp** → **vzorky** → návrh finálního produktu → **pokusná série** → sériová výroba → technická podpora [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2).
> - **Prototyp:** funguje to vůbec? Oživení, vyrobitelnost, testovatelnost, první EMC a bezpečnost [[1, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=5).
> - **Vzorky:** funguje to vždy? Rozptyl parametrů, zátěžové testy, spolehlivost, náklady, EMC, **certifikace** [[1, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=6).
> - **Pokusná série:** umí to výroba? Náklady, oživení, rozptyl parametrů, certifikace, balení [[1, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=8).
> - **Specifikace, 11 bodů:** vstupy a výstupy, mechanika a design, napájení, ovládání, prostředí, cílová skupina (cena), EMC, bezpečnost, spolehlivost, testovatelnost, balení [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3).
> - **EMC a testovatelnost hned na začátku:** cena opravy s fází roste a volnost řešení klesá [[12, s. 11]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md); na hotové DPS už není místo na testovací body *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] ZÁHLAVA, V. *Design Flow*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2), [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3), [[1, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=5), [[1, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=6), [[1, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=8)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 11]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Fáze

![Fáze vývoje výrobku](magistr/B2M34ZETA/img/design_flow.png)

*Obrázek překreslen podle* [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2)

| Fáze | Smysl | Na co se kouká |
|---|---|---|
| Marketing, požadavky [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2), [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3) | vznikne **specifikace** | trh, cena, cílová skupina, prostředí |
| Návrh prototypu [[1, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=4) | schéma, DPS, SW | vývojové kity, zpětné inženýrství, srovnávací testy, patenty a užitné vzory |
| Prototyp [[1, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=5) | ověřit, že to vůbec jde | vyrobitelnost, oživení, testovatelnost, funkčnost, první EMC a bezpečnost |
| Vzorky [[1, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=6) | ověřit opakovatelnost | náklady, **rozptyl parametrů**, spolehlivost, zátěžové testy (přetížení, teplota), EMC, **certifikace**; navrhují se testovací přípravky |
| Návrh finálního produktu [[1, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=7) | zapracovat výsledky | totéž, co u vzorků: náklady, oživení, rozptyl, spolehlivost, EMC, certifikace |
| Pokusná série [[1, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=8) | ověřit výrobu | náklady, oživení, rozptyl parametrů, spolehlivost, certifikace, balení |
| Sériová výroba [[1, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=9) | vyrábět levně a stejně | náklady, kvalita, balení, doprava |
| Technická podpora [[1, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=10) | udržet výrobek v provozu | podpora, servis |

**Zdroje ke kapitole**

- [1] ZÁHLAVA, V. *Design Flow*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2), [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3), [[1, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=4), [[1, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=5), [[1, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=6), [[1, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=7), [[1, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=8), [[1, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=9), [[1, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=10)

## Specifikace: 11 bodů

vstupy a výstupy · mechanika, rozměry, design · napájení · ovládání · pracovní prostředí · cílová skupina (cena) · EMC · bezpečnost · spolehlivost · testovatelnost · balení [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3)

Pomůcka (AI): **„co připojím, kam to dám, kdo to platí, co to musí vydržet“** *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] ZÁHLAVA, V. *Design Flow*: [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3)

## Prototyp × vzorek × série

| | Prototyp | Vzorky | Pokusná série |
|---|---|---|---|
| Počet (řádově, odhad AI) | 1–5 | 5–50 | 50 a více |
| Hlavní otázka | Funguje to? | Funguje to **vždy**? | Umí to **výroba**? |
| Typický výstup | opravy schématu a DPS | certifikát, testovací přípravky | uvolnění do výroby |

*[vlastní úvaha]*

## Proč EMC hned na začátku

Cena opravy roste od vývoje přes prototyp k výrobě a volnost řešení klesá [[12, s. 11]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md). Ve vývoji stačí jiná skladba vrstev nebo menší smyčka, v sérii už zbývá drahý filtr, stínění nebo nová DPS a nové zkoušky *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 11]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Typické chyby

- Testovací body a programovací konektor se doplní „až potom“, na hotové DPS už na ně není místo *[vlastní úvaha]*.
- Certifikuje se jiný kus než ten, který se pak vyrábí (změna součástky = nové posouzení) *[vlastní úvaha]*.
- Vývojový kit se vezme jako hotové řešení, přitom většina levných modulů je určená jen pro vývoj [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4) (viz [04](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F04-vestavene-systemy.md)).

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4)

## Cvičné otázky (AI)

1. **Seřaď fáze vývoje.** Specifikace → návrh HW/SW → prototyp → vzorky → návrh finálního produktu → pokusná série → sériová výroba → podpora [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2).
2. **Čím se liší prototyp od vzorku?** Prototyp ověřuje funkci, vzorky opakovatelnost, rozptyl, zátěž a certifikaci [[1, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=5), [[1, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=6).
3. **Kdy začít řešit EMC?** Už ve specifikaci a schématu, protože cena oprav roste s fází projektu [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3), [[1, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=4), [[12, s. 11]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).
4. **Co patří do specifikace?** Viz 11 bodů výše [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3).
5. **K čemu je pokusná série?** Je to poslední zkušební verze: ověří náklady, oživení, rozptyl parametrů, certifikaci a balení před sériovou výrobou [[1, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=8).
6. **Co udělat před vlastním návrhem?** Vyzkoušet vývojový kit, porovnat konkurenci a zkontrolovat patenty a užitné vzory [[1, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=4).

**Zdroje ke kapitole**

- [1] ZÁHLAVA, V. *Design Flow*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2), [[1, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=3), [[1, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=4), [[1, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=5), [[1, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=6), [[1, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=8)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 11]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
