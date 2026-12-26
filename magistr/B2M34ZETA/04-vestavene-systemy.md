# 04 Vestavěné systémy a univerzální moduly

> [!important] Co musíš umět
>
> Nakreslit blok systému (modul + HID + komunikace + IO + napájení), zdůvodnit **koupit × navrhnout** modul a rozdělit signály do **pěti skupin** podle nároků na DPS.

> **⚡ Rychlá odpověď**
>
> - **Blokové schéma:** univerzální modul (CPU, DDR, Flash, PMIC, Ethernet PHY) + HID + komunikace + vstupy a výstupy + napájení.
> - **Vývojová deska:** levná a hned hotová, ale většinou jen pro vývoj (nezaručená dostupnost, teplota, konektory).
> - **Průmyslový modul (SOM):** rychlé DDR je vyřešené, stačí jednodušší nosná deska; minus cena kusu a závislost na dodavateli.
> - **Vlastní návrh:** cena v sérii, rozměr, nezávislost; minus dlouhý vývoj, DDR3, víc vrstev, riziko.
> - **Pět skupin signálů:**
>   1. pomalé (GPIO, I²C, SPI, CAN, RS485): malá smyčka, ochrana u konektoru
>   2. napájení: krátké smyčky, šířka, blokování
>   3. rychlé (DDR3, HDMI, LVDS, USB): $Z_0$, stejné délky, souvislá GND
>   4. Ethernet: 100 Ω, oddělená kostra
>   5. rádio: 50 Ω, pod anténou žádná měď

Zdroj: [04_ZET_Emb.pdf, slidy 2–10](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=2).

## Dřív a dnes (04/2)

| | Dřív | Dnes |
|---|---|---|
| Displej | znakový | grafický, dotykový |
| Komunikace | RS232, RS485 | Ethernet, USB, WiFi, HDMI |
| Procesor | 8051, ATmega, PIC, ≈ 16 MHz | ARM, ≈ 1 GHz, DDR3 |
| DPS | 2 vrstvy | 4 a více vrstev, řízená impedance |

## Blokové schéma (04/3)

**univerzální modul** (CPU, DDR, Flash, PMIC, Ethernet PHY) + **HID** (displej, dotyk, tlačítka) + **komunikace** + **vstupy a výstupy** + **napájení**

## Koupit, nebo navrhnout? (04/4–8)

| Možnost | Výhody | Nevýhody |
|---|---|---|
| Vývojová deska (Raspberry Pi, BeagleBone) | levná, hned hotová, komunita | většinou **jen pro vývoj**: nezaručená dostupnost, teplota, konektory |
| Průmyslový modul (SOM, např. VAR-SOM-MX6, 200pin SODIMM) | rychlé DDR už je vyřešené, stačí jednodušší nosná deska | cena kusu, závislost na dodavateli |
| Vlastní návrh | cena v sérii, rozměr, nezávislost | dlouhý vývoj, DDR3, víc vrstev, riziko |

Slidy zdůrazňují, že pro firmu s vlastní výrobou je zvládnutí **vlastního modulu nutnost** (04/4).

## Pět skupin návrhových pravidel (04/9–10)

| # | Skupina | Příklady | Hlavní pravidlo | Kapitola |
|---|---|---|---|---|
| 1 | Pomalé | GPIO, I²C, SPI, CAN, RS485, RS232, microSD | malá smyčka, ochrana u konektoru | [05](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F05-sbernice.md) |
| 2 | Napájení | PMIC, měniče | krátké smyčky, šířka, blokování | [10](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F10-napajeni.md) |
| 3 | Rychlé | DDR3, HDMI, LVDS, DSI, CSI, USB | $Z_0$, stejné délky, souvislá GND | [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) |
| 4 | Ethernet | PHY–trafo–RJ45 | 100 Ω, oddělená kostra | [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) |
| 5 | Rádio | BT, WiFi | 50 Ω, pod anténou žádná měď | [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) |

## Typické chyby

- Levný modul v sériovém výrobku: po dvou letech ho nikdo nevyrábí.
- Všechny signály se vedou stejně, místo aby se rozdělily do skupin.
- Podcenění napájení: ARM potřebuje víc napětí ve správném **pořadí** (viz [10](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F10-napajeni.md)).

## Cvičné otázky (AI)

1. **Proč nepoužít Raspberry Pi ve výrobku?** Je určené hlavně pro vývoj, chybí záruka dostupnosti, rozsahu teplot a EMC celku.
2. **Co je SOM?** Modul s CPU, DDR, Flash a PMIC, který se zasune do vlastní nosné desky.
3. **Kdy se vyplatí vlastní modul?** U větších sérií, zvláštních rozměrů nebo když nechci záviset na dodavateli.
4. **Vyjmenuj skupiny signálů.** Pomalé, napájení, rychlé, Ethernet, rádio.
5. **Které bloky musí mít systém kromě CPU?** HID, komunikaci, IO, napájení.
