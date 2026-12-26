# Praktické příklady ke zkoušce – úplná řešení

Tři vzorová zadání z oficiální stránky zkoušky (<https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start>). U zkoušky budou **dva** podobné příklady: doplnit zapojení MCU s periferními čipy a napsat krátký obslužný pseudokód. Datové listy dostaneš.

*Zdroje:* zadání a vzorová řešení na cw (Fig. 1–6), datové listy 74HC273, 74HC137 (Nexperia), CD74HC373, SN74HC374 (TI), HDSP-740x (Avago). Schémata jsou překreslená, funkce vývodů je ověřená v datových listech.

## Jak postupovat u každého příkladu

1. **Roztřiď vývody** na data, adresy/výběr, zápis (hrana, nebo úroveň), povolení výstupu, reset.
2. **Zapiš polaritu.** Kroužek nebo pruh = aktivní v nule. Hodinový trojúhelník = hrana.
3. **Nezapojený vstup neexistuje:** nepoužité `/MR`, `/OE`, `E2` připoj na VCC nebo GND.
4. **Na sběrnici mluví vždy jen jeden.** Než povolíš cizí výstup, přepni piny MCU na vstup.
5. **Klidové úrovně nastav dřív než směr pinu** (nejdřív `ODR`/`BSRR`, pak `MODER`).
6. **Pseudokód:** inicializace (směr, klid) → funkce zápisu/čtení → smyčka. U časovače vždy napiš PSC, ARR a CCR i s výpočtem.

> [!important] Registr (hrana) a latch (úroveň)
>
> - **74273, 74374, 74595:** klopné obvody, data se zapíší **náběžnou hranou** CP.
> - **74373:** latch, dokud je `LE = 1`, výstup kopíruje vstup; při `LE` 1→0 se data podrží.
> - **74137:** adresový latch s **opačnou polaritou**: při `/LE = 0` je průhledný, při `/LE = 1` drží.
> - `/OE = 1` dává na výstupu Hi-Z (373, 374, 595), obsah registru se nemění. 74273 `/OE` nemá.

| Obvod | Funkce | Zápis | Reset | Výstup | $t_{su}$ / $t_h$ / $t_W$ (min., 25 °C, 4,5 V) |
|---|---|---|---|---|---|
| 74HC273 | 8× klopný obvod D | CP ↑ (11) | `/MR` = 0 (1) | vždy aktivní | 12 / 3 / 16 ns |
| 74HC374 | 8× D, třístavový | CP ↑ (11) | – | `/OE` = 0 (1) | 20 / 5 / 16 ns |
| 74HC373 | 8× latch, třístavový | LE = 1 (11) | – | `/OE` = 0 (1) | 10 / 5 / 16 ns (k LE ↓) |
| 74HC137 | dekodér 3→8 s latchem | `/LE` = 0 (4) | – | invertovaný, `/E1`=0 a E2=1 | 10 / 6 / 10 ns (k `/LE` ↑) |

Při 2 V jsou časy zhruba 5× delší (273: $t_{su}$ = 60 ns). Pro 3,3 V datový list přesnou hodnotu nedává, leží mezi těmito sloupci. Při 48 MHz trvá takt 20,8 ns, takže k pulzu z dvou po sobě jdoucích zápisů pro jistotu vlož pár `NOP`.

---

## Příklad 1: Vstupní a výstupní brána (74273 + 74374)

**Zadání:** k mikroprocesoru připoj 8bitovou výstupní a 8bitovou vstupní bránu, napiš čtení a zápis.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** PA0–PA7 společně na D0–D7 obvodu 273 a O0–O7 obvodu 374; řídicí piny CP 273, CP 374 a `/OE` 374; `/MR` na VCC.
> 2. **Klid:** `/OE` = 1, CP 273 = 1, CP 374 = 0, sběrnice jako vstup.
> 3. **Zápis:** `/OE` = 1 → CP 273 = 0 → sběrnice výstup → data → CP 273 = 1 (náběžná hrana).
> 4. **Čtení:** sběrnice **vstup** → pulz CP 374 → `/OE` = 0 → počkat → číst `IDR` → `/OE` = 1.

**📝 Vysvětlení**

![Zapojení výstupní brány 74HC273 a vstupní brány 74HC374 na společné sběrnici D0–D7](magistr/B2M37AMP/img/pr1-74273-74374.svg)

*Překresleno podle: [cw, stránka zkoušky](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), příklad 1, Fig. 1 a 2 (mimo přednášky).*

| MCU | Pin | Kam | Klid | Funkce |
|---|---|---|---|---|
| PA0–PA7 | 6–13 | D0–D7 obvodu 273 a O0–O7 obvodu 374 | vstup | společná obousměrná sběrnice |
| PA13 | 19 | CP 74273 (11) | 1 | ↑ zapíše data do výstupní brány |
| PA9 | 17 | CP 74374 (11) | 0 | ↑ zachytí vnější vstupy |
| PA10 | 18 | `/OE` 74374 (1) | **1** | 0 = 374 budí sběrnici |
| – | – | `/MR` 74273 (1) na VCC | – | reset nepoužit |

**Proč právě takhle:** 273 nemá třístavový výstup, proto se hodí jen jako výstupní brána. 374 má `/OE`, takže se smí připojit na sběrnici. Osm vodičů se tak použije dvakrát a stačí tři řídicí piny.

### Příklad 1: časování a pseudokód

![Časování zápisu do 74273 a čtení ze 74374](magistr/B2M37AMP/img/pr1-casovani.svg)

*Vlastní odvození z řešení na* [cw, stránka zkoušky](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*, příklad 1, a z datových listů 74HC273 a SN74HC374 (mimo přednášky).*

```c
init():
    zapni hodiny GPIOA
    PA10 = 1; PA13 = 1; PA9 = 0      // nejdriv klidove urovne (374 odpojen!)
    PA9, PA10, PA13 = vystup
    PA[7..0] = vstup                 // sbernici nikdo nebudi

write(data):
    PA10 = 1                         // 374 nesmi budit sbernici
    PA13 = 0
    PA[7..0] = vystup
    PA[7..0] = data                  // ODR = (ODR & ~0xFF) | data
    PA13 = 1                         // nabezna hrana -> Q = D
    // data podrzet aspon t_h (3 ns), splneno samo

read():
    PA[7..0] = vstup                 // PRED /OE = 0, jinak zkrat dvou vystupu
    PA9 = 1; PA9 = 0                 // nabezna hrana zachyti vstupy
    PA10 = 0                         // 374 vystavi data na sbernici
    cekej t_en (desitky ns, par NOP) // + 2 takty synchronizeru IDR
    temp = IDR & 0xFF
    PA10 = 1                         // uvolni sbernici
    return temp
```

### Příklad 1: chyby a obměna

> [!warning] Kde se ztrácejí body
>
> - Chybí **přepnutí směru** PA[7..0] mezi zápisem a čtením (ve vzorovém řešení označeno vykřičníkem).
> - `/OE` 374 trvale na GND: 374 by se pral s MCU při každém zápisu.
> - `/MR` 273 nezapojený nebo na GND: výstupy trvale nulové.
> - Čtení 374 bez pulzu CP vrátí starý vzorek.
> - Kód přepíše celý `ODR` a změní i PA9, PA10 a PA13. Zapisuj jen spodních 8 bitů (`BSRR`).

> [!warning] Mimo podklady: PA13 a PA14
>
> PA13 je po resetu `SWDIO` a PA14 `SWCLK`. Zadání PA13 používá, takže je to správně, ale po přepnutí na výstup ztratíš ladění přes SWD (dokud neběží reset s držením `NRST`). Kdyby sis mohl vybrat pin, vezmi jiný.

**Obměna:** se 74373 místo 374 jako vstupní bránou stačí `LE = 1` trvale a číst rovnou přes `/OE`; vstup se ale během čtení může měnit. Nejjednodušší vstupní brána bez paměti je třístavový budič 74244/74245.

---

## Příklad 2: Statický 3× 7segment na FSMC

**Zadání:** tři displeje HDSP-7401 na multiplexované sběrnici `DA[7..0]` řadiče FSMC, báze `0x6000 0000`, rozsah `0x00–0xFF`. Displej musí jít celý zhasnout a rozsvítit beze změny dat. Obvody a hradla libovolné.

> **⚡ Rychlá odpověď**
>
> 1. **Adresa:** U4 (latch) ji zachytí signálem `ALE`.
> 2. **Výběr displeje:** tři hradla NOR, $LE_i = \overline{\overline{CE} + \overline{WE} + A_{i-1}}$ → adresy `0x6000 0006`, `0x6000 0005`, `0x6000 0003`.
> 3. **Data:** latche U1–U3 drží segmenty, společná anoda svítí při 0.
> 4. **Zhasnutí:** společné `/OE` z PA0 (1 = zhasnuto), data zůstanou.
> 5. **Program:** PA0 = 1 → zapsat `KOD[]` na tři adresy → PA0 = 0.

**📝 Vysvětlení**

![Tři statické sedmisegmentovky na multiplexované sběrnici FSMC s adresním latchem a třemi hradly NOR](magistr/B2M37AMP/img/pr2-fsmc-7segment.svg)

*Překresleno podle: [cw, stránka zkoušky](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), příklad 2, Fig. 3 a 4 (mimo přednášky). Oblast FSMC od 0x6000 0000:* [Prezentace 4, s. 10](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=10) · [Skripta, str. 87](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92)

### Příklad 2: princip a adresy

**Myšlenka ve třech krocích**

1. Po stejných vodičích jde nejdřív adresa a pak data. **U4 zachytí adresu** signálem `ALE` a drží ji po zbytek cyklu.
2. **Hradla NOR vyrobí `LE`** pro vybraný displej: $LE_i = \overline{\overline{CE} + \overline{WE} + A_{i-1}}$. Zapisuje se tedy jen když probíhá zápis do externí paměti **a** příslušný adresový bit je 0.
3. **U1–U3 drží segmenty**, displej svítí staticky. Společné `/OE` z pinu PA0 je odpojí (Hi-Z), LED zhasnou, ale data v latchích zůstanou.

| Displej | Vybírá bit | Adresa (aktivní 0) | Binárně A2 A1 A0 |
|---|---|---|---|
| LED1 (U1) | A0 = 0 | `0x6000 0006` | 1 1 0 |
| LED2 (U2) | A1 = 0 | `0x6000 0005` | 1 0 1 |
| LED3 (U3) | A2 = 0 | `0x6000 0003` | 0 1 1 |
| všechny | A0–A2 = 0 | `0x6000 0000` | 0 0 0 |
| žádný | A0–A2 = 1 | `0x6000 0007` | 1 1 1 |

Bity A3–A7 se nedekódují, proto se adresy v celém rozsahu opakují (zrcadlí).

![Časování zápisu číslice 1 na LED1 přes FSMC](magistr/B2M37AMP/img/pr2-casovani.svg)

*Vlastní odvození ze zadání na* [cw, stránka zkoušky](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*, příklad 2, a z datového listu CD74HC373 (mimo přednášky).*

### Příklad 2: kódy číslic a pseudokód

**Kódy číslic.** HDSP-7401 má **společnou anodu**, segment svítí při **0**. Pořadí bitů: bit 0 = A, 1 = B, 2 = C, 3 = D, 4 = E, 5 = F, 6 = G, 7 = DP.

| Číslice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | zhasnuto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| spol. anoda (0 svítí) | C0 | F9 | A4 | B0 | 99 | 92 | 82 | F8 | 80 | 90 | FF |
| spol. katoda (1 svítí) | 3F | 06 | 5B | 4F | 66 | 6D | 7D | 07 | 7F | 6F | 00 |

Desetinná tečka u společné anody: `kod & 0x7F`.

```c
#define LED1 (*(volatile uint8_t *)0x60000006)
#define LED2 (*(volatile uint8_t *)0x60000005)
#define LED3 (*(volatile uint8_t *)0x60000003)
KOD[10] = {0xC0,0xF9,0xA4,0xB0,0x99,0x92,0x82,0xF8,0x80,0x90}

main():                              // FSMC uz je inicializovany
    PA0 = 1; PA0 = vystup            // zhasnuto, dokud v latchich nejsou data
    LED1 = KOD[1]                    // obycejny zapis do pameti,
    LED2 = KOD[2]                    // CE/ALE/WE udela FSMC sam
    LED3 = KOD[3]
    PA0 = 0                          // rozsvit vse najednou

zhasni():  PA0 = 1                   // data v U1-U3 zustavaji
rozsvit(): PA0 = 0
```

**Kontrola polarit:** `/CE`, `/WE`, `/OE` jsou aktivní v nule, `ALE` a `LE` v jedničce. `ALE` proto jde do U4 přímo, `/WE` se musí invertovat, což udělá NOR. `MEM_OE` se nezapojuje, z displeje se nečte.

### Příklad 2: jiné řešení a proud segmentů

> [!note] Druhé správné řešení: dekodér 74138
>
> A0–A2 z U4 do vstupů dekodéru, `/CE` na `/G2A`, `/WE` na `/G2B`, G1 = VCC. Výstupy jsou aktivní v 0, `LE` latche je aktivní v 1, proto za každý výstup patří invertor. Adresy pak vyjdou 0, 1, 2 a vejde se až 8 displejů. Varianta s NOR je levnější a umí zapsat všechny displeje naráz, ale spotřebuje jeden adresový bit na displej (nejvýš 8).

> [!warning] Mimo podklady: proud segmentů
>
> $I = (V_{CC} - U_F)/R$. Pro žlutý HDSP-7401 je $U_F$ typ. 2,2 V, takže s 56 Ω vychází asi 20 mA při 3,3 V a 50 mA při 5 V, a 8 segmentů má dohromady kolem 157 mA (3,3 V). CD74HC373 snese přes VCC/GND nejvýš ±50 mA. Odpory 56 Ω jsou dané zadáním, v reálné desce dej přibližně 330 Ω nebo budič. U zkoušky zapojení neměň, stačí poznámka.

---

## Příklad 3: Maticový displej 8×8 (74373 + 74137)

**Zadání:** dynamický displej 8×8, funkce `zobraz(data, col)` pro jeden sloupec a `main`, který nakreslí čtvereček.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** PA0–PA7 na data 373 (řádky), PA0–PA2 i na adresu 137 (sloupce); řídicí piny LE 373, `/LE` 137 a `/OE` 373.
> 2. **`zobraz`:** zhasni (`/OE` = 1) → data a pulz LE 0-1-0 → číslo sloupce a pulz `/LE` 1-0-1 → rozsviť (`/OE` = 0).
> 3. **`main`:** klidové úrovně, směr pinů, pak dokola 8 sloupců po 1 ms (125 Hz).
> 4. **Čtvereček:** krajní sloupce `0xFF`, vnitřní `0x81`.

**📝 Vysvětlení**

![Maticový displej 8×8: 74HC373 drží data řádků, 74HC137 vybírá sloupec](magistr/B2M37AMP/img/pr3-matice-8x8.svg)

*Překresleno podle: [cw, stránka zkoušky](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start), příklad 3, Fig. 5 a 6 (mimo přednášky).*

| MCU | Pin | Kam | Klid | Funkce |
|---|---|---|---|---|
| PA0–PA7 | 6–13 | D0–D7 obvodu 373; PA0–PA2 i A0–A2 obvodu 137 | 0 | společná sběrnice |
| PA9 | 17 | LE 74373 (11) | 0 | pulz 0-1-0 zachytí data řádků |
| PA10 | 18 | `/LE` 74137 (4) | 1 | pulz 1-0-1 zachytí číslo sloupce |
| PA13 | 19 | `/OE` 74373 (1) | 1 | 1 = zhasnuto (blanking) |
| – | – | `/E1` (5) na GND, E2 (6) na VCC | – | dekodér trvale povolen |

**Princip:** řádky jsou anody, sloupce katody. 74137 má **invertované výstupy**: vybraný sloupec je v 0, ostatní v 1. LED svítí tam, kde je řádek v 1 a sloupec v 0. V jednu chvíli svítí jen jeden sloupec, oko si obraz spojí.

### Příklad 3: časování a pseudokód

![Časování funkce zobraz(data, col)](magistr/B2M37AMP/img/pr3-casovani.svg)

*Vlastní odvození z řešení na* [cw, stránka zkoušky](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start)*, příklad 3, a z datových listů CD74HC373 a 74HC137 (mimo přednášky).*

```c
zobraz(data, col):
    PA13 = 1                         // zhasni (radky Hi-Z)
    PA[7..0] = data
    PA9  = 1; PA9  = 0               // 373: LE 0-1-0, data podrzena
    PA[7..0] = col                   // staci bity 0-2
    PA10 = 0; PA10 = 1               // 137: /LE 1-0-1, sloupec podrzen
    PA13 = 0                         // rozsvit

main():
    PA13 = 1; PA10 = 1; PA9 = 0      // klidove urovne
    PA[7..0], PA9, PA10, PA13 = vystup
    DATA[8] = {0xFF,0x81,0x81,0x81,0x81,0x81,0x81,0xFF}
    while (1)
        for i = 0..7
            zobraz(DATA[i], i)
            delay(1 ms)              // doba svitu sloupce
```

**Obnovovací frekvence:** $f = \frac{1}{8 \cdot 1\ \text{ms}} = 125\ \text{Hz}$, to nebliká (chce se nad 50–100 Hz). Každý sloupec svítí jen 1/8 času, proto je průměrný jas 8× nižší než špičkový.

**Čtvereček:** krajní sloupce mají rozsvíceno vše (`0xFF`), vnitřní jen první a poslední řádek (`0x81` = bity 7 a 0).

### Příklad 3: časovač a chyby

> [!tip] Lepší varianta mimo čekání
>
> `delay` blokuje jádro. V praxi se `zobraz()` volá z přerušení časovače po 1 ms. Při 48 MHz: PSC = 47, ARR = 999, protože $48\,000\,000/(48 \cdot 1000) = 1000$ Hz.
>
> *Zdroj vzorce:* [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55)

> [!warning] Kde se ztrácejí body
>
> - Opačná polarita `/LE` u 74137 (373 má `LE` aktivní v 1, 137 v 0).
> - Chybí zhasnutí během přepisu, vzniknou „duchové“ v sousedním sloupci.
> - Data a číslo sloupce jdou po stejných pinech, takže druhý zápis nesmí přijít před sestupnou hranou LE 373.
> - Ve sloupci teče proud až osmi LED najednou, výstup 74HC137 to sám neutáhne. V reálné desce patří do sloupců tranzistory (mimo podklady).

---

## Co může přijít jako obměna

Stránka zkoušky ani přednášky další zadání neuvádějí. Podle materiálů MAM a úloh cvičení se vyplatí umět ještě: posuvné registry 74164/74165/74595, multiplexery, čtení a zápis paralelní paměti ([MAM 2025](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fmam-2025-otazky.md)), časovač/PWM, UART, SPI, I²C, ADC s DMA, WS2812, RTC a watchdog ([cvičné příklady](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fcvicne-priklady.md)).
