# B2M34ZETA – Návrh zakázkové elektroniky: přehled ke zkoušce

> [!important] Test pátek 8. 1. 2027, 12:45–14:15, C3-s143
>
> **Klasifikovaný zápočet** = 2 projekty (odevzdané) + **písemný test**. Tentýž den končí v 11:00 zkouška EPL, na ZETA zbude oběd a asi 30 minut. Uč se proto předem a v pauze projdi jen [tahák](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Ftahak.md).

## Co víme a nevíme

| | Stav |
|---|---|
| Vyučující | Ing. Vít Záhlava, CSc. |
| Rozsah | 2+2, KZ (`00_ZET_Uvodni_slovo.pdf`) |
| Podoba testu | Moodle: „písemný test, tematicky odpovídá obsahu přednášek“. Text zmiňuje i následný pohovor (psaný pro zkoušku), e-mail z 13. 12. mluví jen o testu. Body a povolené pomůcky uvedené nejsou. |
| Seznam otázek | v podkladech není; témata níže jsou osnova přednášek |
| Přednáška 12 | na Moodle není jako slidy; mezi 11 a 13 jsou jen podklady k 3D modelování krabičky. Záznamy přednášek 2026: [YouTube](https://www.youtube.com/playlist?list=PLWibZV3XFjFA) |
| AD/DA převodníky | přednáška 08 obsahuje jen přepínače a digitální potenciometry |
| Literatura | V. Záhlava: Návrh a konstrukce desek plošných spojů, BEN 2011 |

## Témata

| # | Téma | Priorita (odhad AI) | Umíš, když… |
|---|---|---|---|
| 01 | [Design flow](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F01-design-flow.md) | střední | vyjmenuješ 8 fází a 11 bodů specifikace |
| 02 | [Certifikace, CE, EMC](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F02-certifikace-emc-ce.md) | **vysoká** | řekneš povinnosti výrobce a zkoušky 61000-4-x |
| 03 | [Dokumentace](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F03-dokumentace.md) | **vysoká** | sepíšeš podklady pro DPS i osazení |
| 04 | [Vestavěné systémy](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F04-vestavene-systemy.md) | nízká | rozdělíš signály do 5 skupin |
| 05 | [Sběrnice](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F05-sbernice.md) | **vysoká** | vyplníš tabulku 5 sběrnic zpaměti |
| 06 | [High speed](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F06-high-speed.md) | **nejvyšší** | určíš $L_{max}$, terminaci a skladbu |
| 07 | [HID](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F07-hid.md) | nízká | znáš sekvenci TFT a problém LED matice |
| 08 | [Přepínače a převodníky](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F08-adda.md) | nízká | vysvětlíš PGA a S&H |
| 09 | [Vstupy a výstupy](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F09-vstupy-vystupy.md) | střední | nakreslíš chráněný vstup a optron |
| 10 | [Napájení](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F10-napajeni.md) | **nejvyšší** | nakreslíš buck a boost se smyčkami |
| 11 | [Tepelná bilance](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F11-tepelna-bilance.md) | **nejvyšší** | spočítáš chladič do 2 minut |
| 13 | [Laser a LED](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F13-laser-led-budice.md) | střední | vysvětlíš APC |
| – | [Výpočtové příklady (AI)](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F14-vypoctove-priklady.md) | – | |
| – | [Cvičný test (AI)](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F15-cvicny-test.md) | – | aspoň 14 z 20 |

Priorita je odhad podle rozsahu slidů a početních příkladů v nich, **ne informace od vyučujícího**.

## Plán: celkem asi 5 hodin

| Kdy | Co | Čas |
|---|---|---|
| do 3. 1. (kdykoli, 2 × 1 h) | 11 a 10, pak 06 a 05; u každé hned cvičné otázky | 2 h |
| do 5. 1. (večer) | 02, 03, 09, 13, zbytek jen „Co musíš umět“ | 1 h |
| 7. 1. večer | [cvičný test](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F15-cvicny-test.md) 40 min + oprava | 1 h |
| 8. 1. po EPL | [tahák](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Ftahak.md), kartičky, příklady 1, 3 a 7 | 30 min |

## Vzorce, bez kterých to nejde

$$\begin{gathered}\vartheta_j=\vartheta_a+P\sum R_{TH}\\[6pt] U_{buck}=DU_1\\[6pt] U_{boost}=\frac{U_1}{1-D}\\[6pt] L_{max}=\frac{t_r}{2t_{pd}}\end{gathered}$$

*Vztah podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37) *(teplo),* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18) *(délka),* [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) *(měniče)*

$$\begin{gathered}R_S=Z_0-R_i\\[6pt] R_{p,max}=\frac{t_r}{0{,}8473C_b}\\[6pt] R_{LED}=\frac{U-U_F}{I}\\[6pt] P_{LDO}=(U_1-U_2)I\end{gathered}$$

*Vztah podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14) *(pull-up)*; *[vlastní odvození podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]* *($R_S$)*; *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]* *(LED)*; *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]* *(LDO)*

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)
- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)
- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)
- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Chyby nalezené ve slidech

| Kde | Slide | Správně |
|---|---|---|
| [2] kadmium | 0,1 % [[2, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=33) | **0,01 %** [[20, kap. II]](https://www.legislation.gov.uk/eudr/2011/65/annex/II) |
| [2] uchování dokladů | 10 let od uvedení na trh [[2, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=6) × od ukončení výroby [[2, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=9) | slidy si odporují; citované předpisy mají nástupce, viz [02](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F02-certifikace-emc-ce.md) |
| [5] MAX3232 | prohozené popisky TTL a RS232 [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5) | DOUT, RIN = RS232 *[mimo podklady předmětu]* |
| [6] microstrip | koeficient 0,457 [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20) | 0,475 [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29) |
| [10] PoE | Power **On** Ethernet [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52) | Power **over** Ethernet *[mimo podklady předmětu]* |
| [11] výběr chladiče | (125 − 5)/10 [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42) | (125 − 50)/10 = 7,5 *[vlastní výpočet]* |
| [12] Power seminář | text 0,1 mA [[12, s. 53]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md) | výpočet odpovídá 0,1 A *[vlastní výpočet]* |

**Zdroje ke kapitole**

- [2] ZÁHLAVA, V. *Diagnostika, certifikace*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=6), [[2, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=9), [[2, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=33)
- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)
- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52)
- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 53]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [20] EVROPSKÝ PARLAMENT a RADA EU. *Směrnice 2011/65/EU*: [[20, kap. II]](https://www.legislation.gov.uk/eudr/2011/65/annex/II)

## Soubory, které nejsou zpracované

- **Videa OrCAD** (`orcad_00` až `orcad_12`, .mp4): zkratky, padstack, symboly, netlist, rozmístění, routing, rozlitá měď, výrobní data. Užitečná k projektu, pro test méně.
- **Archivy a programy (neotevřené):** `DESIGN_221.zip`, `DPS_pro_krabicky.zip`, `footprint_micro_USB.zip`, `MX_2.zip`, `MX_3.zip`, `OrCAD_samples.zip`, `six.zip`, `step_symbols.zip`, `tuning.zip`, `ViewMate_Setup.zip`, `proudova_zatez.exe`.
