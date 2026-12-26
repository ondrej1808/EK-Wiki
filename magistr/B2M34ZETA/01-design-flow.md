# 01 Design flow: od zadání k sériové výrobě

> [!important] Co musíš umět
>
> Vyjmenovat fáze vývoje ve správném pořadí a u každé říct, **co je jejím cílem a co se na ní testuje**. Vyjmenovat body specifikace. Vysvětlit, proč se EMC a testovatelnost řeší hned na začátku.

> **⚡ Rychlá odpověď**
>
> - **Pořadí fází:** specifikace (marketing) → návrh prototypu → **prototyp** → **vzorky** → návrh finálního produktu → **pokusná série** → sériová výroba → technická podpora.
> - **Prototyp:** funguje to vůbec? Oživení, vyrobitelnost, testovatelnost, první EMC a bezpečnost.
> - **Vzorky:** funguje to vždy? Rozptyl parametrů, zátěžové testy, spolehlivost, náklady, EMC, **certifikace**.
> - **Pokusná série:** umí to výroba? Výrobní postup, testery, balení.
> - **Specifikace, 11 bodů:** vstupy a výstupy, mechanika a design, napájení, ovládání, prostředí, cílová skupina (cena), EMC, bezpečnost, spolehlivost, testovatelnost, balení.
> - **EMC a testovatelnost hned na začátku:** cena opravy s fází roste a volnost řešení klesá; na hotové DPS už není místo na testovací body.

Zdroj: [01_ZET_design_flow.pdf, slidy 2–10](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2); graf nákladů na EMC `Power_Seminar_2015EN.pdf`, strana s číslem slidu 13. Čísla v závorkách níže = přednáška/slide.

## Fáze

![Fáze vývoje výrobku](magistr/B2M34ZETA/img/design_flow.png)

*Překresleno podle: [Přednáška 1, s. 2](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2)*

| Fáze | Smysl | Na co se kouká |
|---|---|---|
| Marketing, požadavky (01/3) | vznikne **specifikace** | trh, cena, cílová skupina, prostředí |
| Návrh prototypu (01/4) | schéma, DPS, SW | vývojové kity, zpětné inženýrství, srovnávací testy, patenty a užitné vzory |
| Prototyp (01/5) | ověřit, že to vůbec jde | vyrobitelnost, oživení, testovatelnost, funkčnost, první EMC a bezpečnost |
| Vzorky (01/6) | ověřit opakovatelnost | náklady, **rozptyl parametrů**, spolehlivost, zátěžové testy (přetížení, teplota), EMC, **certifikace**; navrhují se testovací přípravky |
| Návrh finálního produktu (01/7) | zapracovat výsledky | totéž, co u prototypu, ale s ohledem na cenu a sérii |
| Pokusná série (01/8) | ověřit výrobu | výrobní postup, testery, balení |
| Sériová výroba (01/9) | vyrábět levně a stejně | náklady, kvalita, balení, doprava |
| Technická podpora (01/10) | udržet výrobek v provozu | servis, reklamace, dokumentace |

## Specifikace: 11 bodů (01/3)

vstupy a výstupy · mechanika, rozměry, design · napájení · ovládání · pracovní prostředí · cílová skupina (cena) · EMC · bezpečnost · spolehlivost · testovatelnost · balení

Pomůcka (AI): **„co připojím, kam to dám, kdo to platí, co to musí vydržet“**.

## Prototyp × vzorek × série

| | Prototyp | Vzorky | Pokusná série |
|---|---|---|---|
| Počet (řádově, odhad AI) | 1–5 | 5–50 | 50 a více |
| Hlavní otázka | Funguje to? | Funguje to **vždy**? | Umí to **výroba**? |
| Typický výstup | opravy schématu a DPS | certifikát, testovací přípravky | uvolnění do výroby |

## Proč EMC hned na začátku

Cena opravy roste od vývoje přes prototyp k výrobě a volnost řešení klesá (seminář, slide 13). Ve vývoji stačí jiná skladba vrstev nebo menší smyčka, v sérii už zbývá drahý filtr, stínění nebo nová DPS a nové zkoušky.

## Typické chyby

- Testovací body a programovací konektor se doplní „až potom“, na hotové DPS už na ně není místo.
- Certifikuje se jiný kus než ten, který se pak vyrábí (změna součástky = nové posouzení).
- Vývojový kit se vezme jako hotové řešení, přitom moduly často nemají zaručenou dostupnost ani EMC (viz [04](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F04-vestavene-systemy.md)).

## Cvičné otázky (AI)

1. **Seřaď fáze vývoje.** Specifikace → návrh HW/SW → prototyp → vzorky → návrh finálního produktu → pokusná série → sériová výroba → podpora.
2. **Čím se liší prototyp od vzorku?** Prototyp ověřuje funkci, vzorky opakovatelnost, rozptyl, zátěž a certifikaci.
3. **Kdy začít řešit EMC?** Už ve specifikaci a schématu, protože cena oprav roste s fází projektu.
4. **Co patří do specifikace?** Viz 11 bodů výše.
5. **K čemu je pokusná série?** Ověří výrobní postup, testery a balení před hromadnou výrobou.
6. **Co udělat před vlastním návrhem?** Vyzkoušet vývojový kit, porovnat konkurenci a zkontrolovat patenty a užitné vzory.
