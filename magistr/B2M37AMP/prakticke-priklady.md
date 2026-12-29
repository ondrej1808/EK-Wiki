# Praktické příklady ke zkoušce – úplná řešení

Tři vzorová zadání z oficiální stránky zkoušky (<https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start>). U zkoušky budou **dva** podobné příklady: doplnit zapojení MCU s periferními čipy a napsat krátký obslužný pseudokód. Datové listy dostaneš [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).

## Jak postupovat u každého příkladu

1. **Roztřiď vývody** na data, adresy/výběr, zápis (hrana, nebo úroveň), povolení výstupu, reset *[vlastní úvaha]*.
2. **Zapiš polaritu.** Kroužek nebo pruh = aktivní v nule. Hodinový trojúhelník = hrana *[vlastní úvaha]*.
3. **Nezapojený vstup neexistuje:** nepoužité `/MR`, `/OE`, `E2` připoj na VCC nebo GND [[16, s. 14]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=14), [[18, s. 9]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=9).
4. **Na sběrnici mluví vždy jen jeden.** Než povolíš cizí výstup, přepni piny MCU na vstup [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8).
5. **Klidové úrovně nastav dřív než směr pinu** (nejdřív `ODR`/`BSRR`, pak `MODER`) *[vlastní úvaha]*.
6. **Pseudokód:** inicializace (směr, klid) → funkce zápisu/čtení → smyčka *[vlastní úvaha]*. U časovače vždy napiš PSC, ARR a CCR [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), i s výpočtem.

> [!important] Registr (hrana) a latch (úroveň)
>
> - **74273, 74374, 74595:** klopné obvody, data se zapíší **náběžnou hranou** CP [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8), [[21, s. 12]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=12).
> - **74373:** latch, dokud je `LE = 1`, výstup kopíruje vstup; při `LE` 1→0 se data podrží [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8).
> - **74137:** adresový latch s **opačnou polaritou**: při `/LE = 0` je průhledný, při `/LE = 1` drží [[19, s. 1]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=1).
> - `/OE = 1` dává na výstupu Hi-Z (373, 374, 595), obsah registru se nemění [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8), [[21, s. 12]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=12). 74273 `/OE` nemá [[16, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=3).

*Funkce a vývody:* [[16, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=3), [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11), [[17, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=3), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8), [[18, s. 3]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=3), [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), [[19, s. 2]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=2)*. Časy:* [[16, s. 6]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=6), [[17, s. 5]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=5), [[18, s. 5]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=5), [[19, s. 5]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=5), [[19, s. 6]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=6)*. Zadání dává listy Nexperia, jejich hodnoty se mohou mírně lišit.*

| Obvod | Funkce | Zápis | Výstup |
|---|---|---|---|
| 74HC273 | 8× klopný obvod D, reset `/MR` = 0 (1) | CP ↑ (11) | vždy aktivní |
| 74HC374 | 8× D, třístavový | CP ↑ (11) | `/OE` = 0 (1) |
| 74HC373 | 8× latch, třístavový | LE = 1 (11) | `/OE` = 0 (1) |
| 74HC137 | dekodér 3→8 s latchem | `/LE` = 0 (4) | negovaný, `/E1` = 0 a E2 = 1 |

Nejkratší časy v ns (25 °C, 4,5 V), u 373 a 137 k hraně LE ↓ a `/LE` ↑:

| Obvod | $t_{su}$ | $t_h$ | $t_W$ |
|---|---|---|---|
| 74HC273 | 20 | 0 | 16 |
| 74HC374 | 20 | 5 | 16 |
| 74HC373 | 10 | 5 | 16 |
| 74HC137 | 10 | 6 | 10 |

Při 2 V jsou předstih i šířka pulzu 5× delší (273: $t_{su}$ = 100 ns) [[16, s. 6]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=6). Pro 3,3 V datový list přesnou hodnotu nedává, leží mezi těmito sloupci. Při 48 MHz trvá takt 20,8 ns, takže k pulzu z dvou po sobě jdoucích zápisů pro jistotu vlož pár `NOP` *[vlastní výpočet]*.

**Zdroje k otázce**

- [15] *Zkouška* (CourseWare): [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)
- [16] TEXAS INSTRUMENTS. *SNx4HC273*: [[16, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=3), [[16, s. 6]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=6), [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11), [[16, s. 14]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=14)
- [17] TEXAS INSTRUMENTS. *SNx4HC374*: [[17, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=3), [[17, s. 5]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=5), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8)
- [18] TEXAS INSTRUMENTS. *CDx4HC373*: [[18, s. 3]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=3), [[18, s. 5]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=5), [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), [[18, s. 9]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=9)
- [19] TEXAS INSTRUMENTS. *CD74HC137*: [[19, s. 1]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=1), [[19, s. 2]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=2), [[19, s. 5]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=5), [[19, s. 6]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=6)
- [21] TEXAS INSTRUMENTS. *SNx4HC595*: [[21, s. 12]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Příklad 1: Vstupní a výstupní brána (74273 + 74374)

**Zadání:** k mikroprocesoru připoj 8bitovou výstupní a 8bitovou vstupní bránu, napiš čtení a zápis [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** PA0–PA7 společně na D0–D7 obvodu 273 a O0–O7 obvodu 374; řídicí piny CP 273, CP 374 a `/OE` 374; `/MR` na VCC [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
> 2. **Klid:** `/OE` = 1, CP 273 = 1, CP 374 = 0, sběrnice jako vstup *[vlastní úvaha]*.
> 3. **Zápis:** `/OE` = 1 → CP 273 = 0 → sběrnice výstup → data → CP 273 = 1 (náběžná hrana) [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11).
> 4. **Čtení:** sběrnice **vstup** → pulz CP 374 → `/OE` = 0 → počkat → číst `IDR` → `/OE` = 1 [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8).

**📝 Vysvětlení**

![Zapojení výstupní brány 74HC273 a vstupní brány 74HC374 na společné sběrnici D0–D7](magistr/B2M37AMP/img/pr1-74273-74374.svg)

*Překresleno podle* [[15, obr. 1]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*.*

*Přiřazení pinů:* [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*, funkce vývodů:* [[16, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=3), [[17, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=3)*.*

| MCU | Pin | Kam | Klid | Funkce |
|---|---|---|---|---|
| PA0–PA7 | 6–13 | D0–D7 obvodu 273 a O0–O7 obvodu 374 | vstup | společná obousměrná sběrnice |
| PA13 | 19 | CP 74273 (11) | 1 | ↑ zapíše data do výstupní brány |
| PA9 | 17 | CP 74374 (11) | 0 | ↑ zachytí vnější vstupy |
| PA10 | 18 | `/OE` 74374 (1) | **1** | 0 = 374 budí sběrnici |
| – | – | `/MR` 74273 (1) na VCC | – | reset nepoužit |

**Proč právě takhle:** 273 nemá třístavový výstup, proto se hodí jen jako výstupní brána [[16, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=3). 374 má `/OE`, takže se smí připojit na sběrnici [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8). Osm vodičů se tak použije dvakrát a stačí tři řídicí piny [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).

### Příklad 1: časování a pseudokód

![Časování zápisu do 74273 a čtení ze 74374](magistr/B2M37AMP/img/pr1-casovani.svg)

*Vlastní odvození z řešení* [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start) *a z funkčních tabulek* [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8)*. Pseudokód je upravený podle téhož řešení.*

```c
init():
    zapni hodiny GPIOA
    // nejdriv klidove urovne (374 odpojen!)
    PA10 = 1; PA13 = 1; PA9 = 0
    PA9, PA10, PA13 = vystup
    // sbernici nikdo nebudi
    PA[7..0] = vstup

write(data):
    // 374 nesmi budit sbernici
    PA10 = 1
    PA13 = 0
    PA[7..0] = vystup
    // ODR = (ODR & ~0xFF) | data
    PA[7..0] = data
    // nabezna hrana -> Q = D
    PA13 = 1
    // data podrzet aspon t_h (TI: 0 ns),
    // splneno samo

read():
    // PRED /OE = 0, jinak zkrat dvou vystupu
    PA[7..0] = vstup
    // nabezna hrana zachyti vstupy
    PA9 = 1; PA9 = 0
    // 374 vystavi data na sbernici
    PA10 = 0
    // + 2 takty synchronizeru IDR
    cekej t_en (desitky ns, par NOP)
    temp = IDR & 0xFF
    // uvolni sbernici
    PA10 = 1
    return temp
```

### Příklad 1: chyby a obměna

> [!warning] Kde se ztrácejí body
>
> - Chybí **přepnutí směru** PA[7..0] mezi zápisem a čtením (ve vzorovém řešení označeno vykřičníkem) [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
> - `/OE` 374 trvale na GND: 374 by se pral s MCU při každém zápisu [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8).
> - `/MR` 273 nezapojený nebo na GND: výstupy trvale nulové [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11).
> - Čtení 374 bez pulzu CP vrátí starý vzorek [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8).
> - Kód přepíše celý `ODR` a změní i PA9, PA10 a PA13. Zapisuj jen spodních 8 bitů (`BSRR`) [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48).

> [!warning] Pozor: PA13 a PA14 jsou ladicí piny
>
> PA13 a PA14 startují po resetu v alternativní funkci ladicího rozhraní SWD [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21). Zadání PA13 používá [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), takže je to správně, ale po přepnutí na výstup ztratíš ladění přes SWD, dokud neproběhne reset. Kdyby sis mohl vybrat pin, vezmi jiný *[vlastní úvaha]*.

**Obměna:** se 74373 místo 374 jako vstupní bránou stačí `LE = 1` trvale a číst rovnou přes `/OE`; vstup se ale během čtení může měnit [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8). Nejjednodušší vstupní brána bez paměti je třístavový budič 74244/74245 *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21)
- [15] *Zkouška* (CourseWare): [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 1]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 2]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)
- [16] TEXAS INSTRUMENTS. *SNx4HC273*: [[16, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=3), [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11)
- [17] TEXAS INSTRUMENTS. *SNx4HC374*: [[17, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=3), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8)
- [18] TEXAS INSTRUMENTS. *CDx4HC373*: [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Příklad 2: Statický 3× 7segment na FSMC

**Zadání:** tři displeje HDSP-7401 na multiplexované sběrnici `DA[7..0]` řadiče FSMC, báze `0x6000 0000`, rozsah `0x00–0xFF`. Displej musí jít celý zhasnout a rozsvítit beze změny dat. Obvody a hradla libovolné [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).

> **⚡ Rychlá odpověď**
>
> 1. **Adresa:** U4 (latch) ji zachytí signálem `ALE` [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
> 2. **Výběr displeje:** tři hradla NOR, $LE_i = \overline{\overline{CE} + \overline{WE} + A_{i-1}}$ → adresy `0x6000 0006`, `0x6000 0005`, `0x6000 0003` [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
> 3. **Data:** latche U1–U3 drží segmenty [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), společná anoda svítí při 0 [[20, s. 3]](https://docs.broadcom.com/doc/AV02-2553EN#page=3).
> 4. **Zhasnutí:** společné `/OE` z PA0 (1 = zhasnuto), data zůstanou [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8).
> 5. **Program:** PA0 = 1 → zapsat `KOD[]` na tři adresy → PA0 = 0 *[vlastní úvaha]*.

**📝 Vysvětlení**

![Tři statické sedmisegmentovky na multiplexované sběrnici FSMC s adresním latchem a třemi hradly NOR](magistr/B2M37AMP/img/pr2-fsmc-7segment.svg)

*Překresleno podle* [[15, obr. 3]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*. Oblast externí paměti od 0x6000 0000:* [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10)*.*

### Příklad 2: co je FSMC

**FSMC** (Flexible Static Memory Controller) je řadič externí paměti uvnitř mikrokontroléru. Mapuje vnější paměť do adresového prostoru procesoru a sám obsluhuje její časování [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94). V STM32F407 má oblast od `0x6000 0000` a je určený pro SRAM, NOR a NAND [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10). Novější **FMC** umí navíc SDRAM [[5, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=16).

**K čemu je dobrý:** bez něj by program musel přes GPIO postupně nastavit adresu, `/CE`, data a pulz `/WE`. S FSMC stačí jeden zápis do paměti a signály na pinech udělá hardware *[vlastní úvaha]*:

```c
// cislice 1 na LED1
*(volatile uint8_t *)0x60000006 = 0xF9;
```

**Co se při tom zápisu stane na pinech** [[15, obr. 3]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start):

1. `/CE` = 0, začíná přístup do externí paměti [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
2. Na `DA[7..0]` je **adresa** `0x06` a `ALE` = 1. Adresu zachytí latch U4 [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
3. Na stejných vodičích jsou pak **data** `0xF9` a přijde pulz `/WE` = 0 [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
4. `/WE` a `/CE` se vrátí do 1, zápis končí. `/OE` zůstává v 1, používá se jen při čtení [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).

Žádná paměť v zapojení není. Displeje se jen **tváří jako tři paměťové buňky**, proto se obsluhují obyčejným zápisem na adresu *[vlastní úvaha]*.

> [!tip] U zkoušky
>
> Zadání říká, že FSMC je už inicializovaný [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start). Jeho registry tedy nenastavuj, napiš jen zápisy na adresy. STM32F401 ze cvičení FSMC nemá *[mimo podklady předmětu]*, proto v labech nebyl.

### Příklad 2: princip a adresy

**Myšlenka ve třech krocích**

1. Po stejných vodičích jde nejdřív adresa a pak data. **U4 zachytí adresu** signálem `ALE` a drží ji po zbytek cyklu [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
2. **Hradla NOR vyrobí `LE`** pro vybraný displej: $LE_i = \overline{\overline{CE} + \overline{WE} + A_{i-1}}$ [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start). Zapisuje se tedy jen když probíhá zápis do externí paměti **a** příslušný adresový bit je 0.
3. **U1–U3 drží segmenty**, displej svítí staticky. Společné `/OE` z pinu PA0 je odpojí (Hi-Z), LED zhasnou, ale data v latchích zůstanou [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8).

*Adresy: vlastní výpočet z rovnice hradel v řešení* [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*.*

| Displej | Vybírá bit | Adresa (aktivní 0) | Binárně A2 A1 A0 |
|---|---|---|---|
| LED1 (U1) | A0 = 0 | `0x6000 0006` | 1 1 0 |
| LED2 (U2) | A1 = 0 | `0x6000 0005` | 1 0 1 |
| LED3 (U3) | A2 = 0 | `0x6000 0003` | 0 1 1 |
| všechny | A0–A2 = 0 | `0x6000 0000` | 0 0 0 |
| žádný | A0–A2 = 1 | `0x6000 0007` | 1 1 1 |

Bity A3–A7 se nedekódují, proto se adresy v celém rozsahu opakují (zrcadlí) *[vlastní úvaha]*.

![Časování zápisu číslice 1 na LED1 přes FSMC](magistr/B2M37AMP/img/pr2-casovani.svg)

*Vlastní odvození ze zadání* [[15, obr. 3]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start) *a z funkční tabulky latche* [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8)*.*

### Příklad 2: kódy číslic a pseudokód

**Kódy číslic.** HDSP-7401 má **společnou anodu**, segment svítí při **0** [[20, s. 3]](https://docs.broadcom.com/doc/AV02-2553EN#page=3). Pořadí bitů: bit 0 = A, 1 = B, 2 = C, 3 = D, 4 = E, 5 = F, 6 = G, 7 = DP. Kódy v tabulce jsou odvozené z tvaru číslic *[vlastní odvození]*.

| Číslice | spol. anoda (0 svítí) | spol. katoda (1 svítí) |
|---|---|---|
| 0 | C0 | 3F |
| 1 | F9 | 06 |
| 2 | A4 | 5B |
| 3 | B0 | 4F |
| 4 | 99 | 66 |
| 5 | 92 | 6D |
| 6 | 82 | 7D |
| 7 | F8 | 07 |
| 8 | 80 | 7F |
| 9 | 90 | 6F |
| zhasnuto | FF | 00 |

Desetinná tečka u společné anody: `kod & 0x7F`. *[vlastní úvaha]*

```c
#define LED1 (*(volatile uint8_t *)0x60000006)
#define LED2 (*(volatile uint8_t *)0x60000005)
#define LED3 (*(volatile uint8_t *)0x60000003)
KOD[10] = {0xC0, 0xF9, 0xA4, 0xB0, 0x99,
           0x92, 0x82, 0xF8, 0x80, 0x90}

// FSMC uz je inicializovany
main():
    // zhasnuto, dokud v latchich nejsou data
    PA0 = 1; PA0 = vystup
    // obycejny zapis do pameti,
    LED1 = KOD[1]
    // CE/ALE/WE udela FSMC sam
    LED2 = KOD[2]
    LED3 = KOD[3]
    // rozsvit vse najednou
    PA0 = 0

// data v U1-U3 zustavaji
zhasni():  PA0 = 1
rozsvit(): PA0 = 0
```

**Kontrola polarit:** `/CE`, `/WE`, `/OE` jsou aktivní v nule, `ALE` a `LE` v jedničce [[15, obr. 3]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8). `ALE` proto jde do U4 přímo, `/WE` se musí invertovat, což udělá NOR. `MEM_OE` se nezapojuje, z displeje se nečte.

### Příklad 2: jiné řešení a proud segmentů

> [!note] Druhé správné řešení: dekodér 74138
>
> A0–A2 z U4 do vstupů dekodéru, `/CE` na `/G2A`, `/WE` na `/G2B`, G1 = VCC. Výstupy jsou aktivní v 0, `LE` latche je aktivní v 1, proto za každý výstup patří invertor. Adresy pak vyjdou 0, 1, 2 a vejde se až 8 displejů. Varianta s NOR je levnější a umí zapsat všechny displeje naráz, ale spotřebuje jeden adresový bit na displej (nejvýš 8) *[vlastní úvaha]*.

> [!warning] Proud segmentů
>
> **Proud jedním segmentem:**
>
> $$I = \frac{V_{CC} - U_F}{R}$$
>
> - $V_{CC}$: napájecí napětí (V)
> - $U_F$ = 2,0 V: úbytek na žluté LED HDSP-7401 [[20, s. 5]](https://docs.broadcom.com/doc/AV02-2553EN#page=5)
> - $R$ = 56 Ω: odpor ze zadání [[15, obr. 3]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)
>
> Při 3,3 V:
>
> $$I = \frac{3{,}3 - 2{,}0}{56} = 23\ \text{mA}$$
>
> Při 5 V:
>
> $$I = \frac{5 - 2{,}0}{56} = 54\ \text{mA}$$
>
> Segment snese trvale nejvýš 20 mA [[20, s. 4]](https://docs.broadcom.com/doc/AV02-2553EN#page=4), oba proudy jsou tedy moc *[vlastní výpočet]*.
>
> **Osm segmentů najednou při 3,3 V:**
>
> $$8 \cdot 23{,}2\ \text{mA} = 186\ \text{mA}$$
>
> CD74HC373 snese přes VCC/GND nejvýš ±50 mA [[18, s. 4]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=4). V reálné desce dej přibližně 330 Ω nebo budič. U zkoušky zapojení neměň, stačí poznámka.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10), [[5, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=16)
- [15] *Zkouška* (CourseWare): [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 3]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 4]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)
- [18] TEXAS INSTRUMENTS. *CDx4HC373*: [[18, s. 4]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=4), [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8)
- [20] BROADCOM. *HDSP-740x Series*: [[20, s. 3]](https://docs.broadcom.com/doc/AV02-2553EN#page=3), [[20, s. 4]](https://docs.broadcom.com/doc/AV02-2553EN#page=4), [[20, s. 5]](https://docs.broadcom.com/doc/AV02-2553EN#page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Příklad 3: Maticový displej 8×8 (74373 + 74137)

**Zadání:** dynamický displej 8×8, funkce `zobraz(data, col)` pro jeden sloupec a `main`, který nakreslí čtvereček [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** PA0–PA7 na data 373 (řádky), PA0–PA2 i na adresu 137 (sloupce); řídicí piny LE 373, `/LE` 137 a `/OE` 373 [[15, obr. 6]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start).
> 2. **`zobraz`:** zhasni (`/OE` = 1) → data a pulz LE 0-1-0 [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8) → číslo sloupce a pulz `/LE` 1-0-1 [[19, s. 1]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=1) → rozsviť (`/OE` = 0).
> 3. **`main`:** klidové úrovně, směr pinů, pak dokola 8 sloupců po 1 ms (125 Hz) *[vlastní úvaha]*.
> 4. **Čtvereček:** krajní sloupce `0xFF`, vnitřní `0x81` *[vlastní úvaha]*.

**📝 Vysvětlení**

![Maticový displej 8×8: 74HC373 drží data řádků, 74HC137 vybírá sloupec](magistr/B2M37AMP/img/pr3-matice-8x8.svg)

*Překresleno podle* [[15, obr. 5]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 6]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*.*

*Přiřazení pinů:* [[15, obr. 6]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*, funkce vývodů:* [[18, s. 3]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=3), [[19, s. 2]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=2)*.*

| MCU | Pin | Kam | Klid | Funkce |
|---|---|---|---|---|
| PA0–PA7 | 6–13 | D0–D7 obvodu 373; PA0–PA2 i A0–A2 obvodu 137 | 0 | společná sběrnice |
| PA9 | 17 | LE 74373 (11) | 0 | pulz 0-1-0 zachytí data řádků |
| PA10 | 18 | `/LE` 74137 (4) | 1 | pulz 1-0-1 zachytí číslo sloupce |
| PA13 | 19 | `/OE` 74373 (1) | 1 | 1 = zhasnuto (blanking) |
| – | – | `/E1` (5) na GND, E2 (6) na VCC | – | dekodér trvale povolen |

**Princip:** řádky jsou anody, sloupce katody [[15, obr. 5]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start). 74137 má **invertované výstupy**: vybraný sloupec je v 0, ostatní v 1 [[19, s. 2]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=2). LED svítí tam, kde je řádek v 1 a sloupec v 0. V jednu chvíli svítí jen jeden sloupec, oko si obraz spojí.

### Příklad 3: časování a pseudokód

![Časování funkce zobraz(data, col)](magistr/B2M37AMP/img/pr3-casovani.svg)

*Vlastní odvození z řešení* [[15, obr. 6]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start) *a z funkčních tabulek* [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), [[19, s. 2]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=2)*. Pseudokód je upravený podle téhož řešení.*

```c
zobraz(data, col):
    // zhasni (radky Hi-Z)
    PA13 = 1
    PA[7..0] = data
    // 373: LE 0-1-0, data podrzena
    PA9  = 1; PA9  = 0
    // staci bity 0-2
    PA[7..0] = col
    // 137: /LE 1-0-1, sloupec podrzen
    PA10 = 0; PA10 = 1
    PA13 = 0                         // rozsvit

main():
    // klidove urovne
    PA13 = 1; PA10 = 1; PA9 = 0
    PA[7..0], PA9, PA10, PA13 = vystup
    DATA[8] = {0xFF, 0x81, 0x81, 0x81,
               0x81, 0x81, 0x81, 0xFF}
    while (1)
        for i = 0..7
            zobraz(DATA[i], i)
            // doba svitu sloupce
            delay(1 ms)
```

**Obnovovací frekvence:** $f = \frac{1}{8 \cdot 1\ \text{ms}} = 125\ \text{Hz}$ *[vlastní výpočet]*, to nebliká (chce se nad 50–100 Hz) *[mimo podklady předmětu]*. Každý sloupec svítí jen 1/8 času, proto je průměrný jas 8× nižší než špičkový.

**Čtvereček:** krajní sloupce mají rozsvíceno vše (`0xFF`), vnitřní jen první a poslední řádek (`0x81` = bity 7 a 0) *[vlastní úvaha]*.

### Příklad 3: časovač a chyby

> [!tip] Lepší varianta mimo čekání
>
> `delay` blokuje jádro. V praxi se `zobraz()` volá z přerušení časovače po 1 ms (1000 Hz) [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55):
>
> $$(PSC+1)(ARR+1) = \frac{f_{TIM}}{f}$$
>
> $$\frac{48\,000\,000}{1000} = 48\,000$$
>
> - PSC = 47: krok čítače 1 µs
> - ARR = 999: 1000 kroků = 1 ms
>
> **Kontrola:** $48 \cdot 1000 = 48\,000$ *[vlastní výpočet]*.

> [!warning] Kde se ztrácejí body
>
> - Opačná polarita `/LE` u 74137 (373 má `LE` aktivní v 1, 137 v 0) [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), [[19, s. 1]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=1).
> - Chybí zhasnutí během přepisu, vzniknou „duchové“ v sousedním sloupci *[vlastní úvaha]*.
> - Data a číslo sloupce jdou po stejných pinech, takže druhý zápis nesmí přijít před sestupnou hranou LE 373 [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8).
> - Ve sloupci teče proud až osmi LED najednou, výstup 74HC137 to sám neutáhne: dovolených je ±25 mA na výstup [[19, s. 4]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=4). V reálné desce patří do sloupců tranzistory *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55)
- [15] *Zkouška* (CourseWare): [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 5]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), [[15, obr. 6]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)
- [18] TEXAS INSTRUMENTS. *CDx4HC373*: [[18, s. 3]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=3), [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8)
- [19] TEXAS INSTRUMENTS. *CD74HC137*: [[19, s. 1]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=1), [[19, s. 2]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=2), [[19, s. 4]](https://www.ti.com/lit/ds/symlink/cd74hc137.pdf#page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Co může přijít jako obměna

Stránka zkoušky ani přednášky další zadání neuvádějí. Podle materiálů MAM a úloh cvičení se vyplatí umět ještě: posuvné registry 74164/74165/74595, multiplexery, čtení a zápis paralelní paměti ([MAM 2025](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fmam-2025-otazky.md)), časovač/PWM, UART, SPI, I²C, ADC s DMA, WS2812, RTC a watchdog ([cvičné příklady](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fcvicne-priklady.md)) *[vlastní úvaha]*.
