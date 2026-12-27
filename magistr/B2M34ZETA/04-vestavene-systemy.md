# 04 Vestavěné systémy a univerzální moduly

> [!important] Co musíš umět
>
> Nakreslit blok systému (modul + HID + komunikace + IO + napájení), zdůvodnit **koupit × navrhnout** modul a rozdělit signály do **pěti skupin** podle nároků na DPS.

> **⚡ Rychlá odpověď**
>
> - **Blokové schéma:** univerzální modul (CPU, DDR, Flash, PMIC, Ethernet PHY) + HID + komunikace + vstupy a výstupy + napájení [[4, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=3), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8).
> - **Vývojová deska:** levná a hned hotová, ale většinou jen pro vývoj [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4) (nezaručená dostupnost, teplota, konektory).
> - **Průmyslový modul (SOM):** rychlé DDR je vyřešené, stačí jednodušší nosná deska; minus cena kusu a závislost na dodavateli *[vlastní úvaha]*.
> - **Vlastní návrh:** nutnost každé firmy [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4); cena v sérii, rozměr, nezávislost; minus dlouhý vývoj, DDR3, víc vrstev, riziko *[vlastní úvaha]*.
> - **Pět skupin signálů** [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)**:**
>   1. pomalé (GPIO, I²C, SPI, CAN, RS485): malá smyčka, ochrana u konektoru [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5)
>   2. napájení: krátké smyčky, šířka, blokování [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)
>   3. rychlé (DDR3, HDMI, LVDS, USB): $Z_0$, stejné délky, souvislá GND [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24), [[6, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=42)
>   4. Ethernet: 100 Ω, oddělená kostra [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51)
>   5. rádio: 50 Ω, pod anténou žádná měď [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74)

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=3), [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8), [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)
- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24), [[6, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=42), [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74)
- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)

## Dřív a dnes

| | Dřív | Dnes |
|---|---|---|
| Displej | znakový | grafický, dotykový |
| Komunikace | RS232, RS485 | Ethernet, USB, WiFi, HDMI |
| Procesor | 8051, ATmega, PIC, ≈ 16 MHz | ARM, ≈ 1 GHz, DDR3 |
| DPS | 2 vrstvy | 4 a více vrstev, řízená impedance *[vlastní úvaha]* |

*Tabulka podle* [[4, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=2)

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=2)

## Blokové schéma

**univerzální modul** (CPU, DDR, Flash, PMIC, Ethernet PHY) + **HID** (displej, dotyk, tlačítka) + **komunikace** + **vstupy a výstupy** + **napájení** [[4, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=3), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8)

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=3), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8)

## Koupit, nebo navrhnout?

| Možnost | Výhody | Nevýhody |
|---|---|---|
| Vývojová deska (Raspberry Pi, BeagleBone) | levná, hned hotová, komunita | většinou **jen pro vývoj** [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4): nezaručená dostupnost, teplota, konektory |
| Průmyslový modul (SOM, např. VAR-SOM-MX6 [[4, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=7), 200pin SODIMM [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8)) | rychlé DDR už je vyřešené, stačí jednodušší nosná deska | cena kusu, závislost na dodavateli |
| Vlastní návrh | cena v sérii, rozměr, nezávislost | dlouhý vývoj, DDR3, víc vrstev, riziko |

*Výhody a nevýhody:* *[vlastní úvaha]*

Slidy zdůrazňují, že pro firmu s vlastní výrobou je zvládnutí **vlastního modulu nutnost** [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4).

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4), [[4, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=7), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8)

## Pět skupin návrhových pravidel

| # | Skupina | Příklady | Hlavní pravidlo | Kapitola |
|---|---|---|---|---|
| 1 | Pomalé | GPIO, I²C, SPI, CAN, RS485, RS232, microSD | malá smyčka, ochrana u konektoru [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5) | [05](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F05-sbernice.md) |
| 2 | Napájení | PMIC, měniče | krátké smyčky, šířka, blokování [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13) | [10](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F10-napajeni.md) |
| 3 | Rychlé | DDR3, HDMI, LVDS, DSI, CSI, USB | $Z_0$, stejné délky, souvislá GND [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24), [[6, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=42) | [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) |
| 4 | Ethernet | PHY–trafo–RJ45 | 100 Ω, oddělená kostra [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51) | [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) |
| 5 | Rádio | BT, WiFi | 50 Ω, pod anténou žádná měď [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74) | [06](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) |

*Tabulka podle* [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)
- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24), [[6, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=42), [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74)
- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)

## Typické chyby

- Levný modul v sériovém výrobku: po dvou letech ho nikdo nevyrábí *[vlastní úvaha]*.
- Všechny signály se vedou stejně, místo aby se rozdělily do skupin [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10).
- Podcenění napájení: ARM potřebuje víc napětí ve správném **pořadí** (viz [10](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F10-napajeni.md)) [[10, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=37), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46).

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)
- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=37), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46)

## Cvičné otázky (AI)

1. **Proč nepoužít Raspberry Pi ve výrobku?** Je určené hlavně pro vývoj [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4), chybí záruka dostupnosti, rozsahu teplot a EMC celku *[vlastní úvaha]*.
2. **Co je SOM?** Modul s CPU, DDR, Flash a PMIC, který se zasune do vlastní nosné desky [[4, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=7), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8).
3. **Kdy se vyplatí vlastní modul?** U větších sérií, zvláštních rozměrů nebo když nechci záviset na dodavateli *[vlastní úvaha]*.
4. **Vyjmenuj skupiny signálů.** Pomalé, napájení, rychlé, Ethernet, rádio [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10).
5. **Které bloky musí mít systém kromě CPU?** HID, komunikaci, IO, napájení [[4, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=3).

**Zdroje ke kapitole**

- [4] ZÁHLAVA, V. *Vestavěné systémy*: [[4, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=3), [[4, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=4), [[4, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=7), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=8), [[4, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P04-vestavene-systemy.pdf&page=10)
