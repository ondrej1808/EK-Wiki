# Doplňky ze cvičení: watchdog, spotřeba, testování, CRC, MIDI, RTOS

Látka cvičení 6–11 z veřejných stránek cw [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06), [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08), [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09), [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10), [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11), která není v poznámkách Lab 01–09. Zkouška se podle cw ptá i na cvičení [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start). Zdroj je u každého tvrzení, seznam na konci oddílu.

---

## Cvičení 9: kontrola kódu a watchdog

**Lint** = statická analýza bez spouštění programu [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85). Přeložitelný kód nemusí být správný. MISRA cílí na bezpečnost (safety i security), přenositelnost a spolehlivost; pravidla jsou placená [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09). Volně dostupný je `cppcheck` (`--enable=all`, `-I` hlavičky, `-D` definice, `-i` vynechat složku, `--project=compile_database.json`, doplněk `--addon=misra`). Najde například dereferenci neinicializovaného ukazatele [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09).

**Watchdog** je hardwarový časovač, který resetuje MCU, když ho program včas neobnoví [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09).

| | IWDG | WWDG |
|---|---|---|
| Hodiny | vlastní LSI (typ. 32 kHz, skutečně 17–47 kHz) | PCLK1 / 4096 / $2^{WDGTB}$ |
| Kdy resetuje | čítač dojde na 0 | čítač klesne pod `0x40` (bit T6 = 0), nebo obnova **příliš brzy** (čítač > W) |
| Obnova | `KR = 0xAAAA` | zápis T do `CR` (bit T6 musí být 1) |
| Zapnutí | odemknout `0x5555`, `PR`, `RLR`, spustit `0xCCCC` | hodiny v RCC, `CFR`, bit `WDGA` |
| Co odhalí | zaseknutí, výpadek hlavních hodin | zaseknutí i příliš rychlý běh |

Tabulka: hodiny a rozptyl LSI podle [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09), [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), okno, bit T6 a zapnutí WWDG podle [[22, s. 428]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=428), [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429), [[22, s. 431]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=431), klíče IWDG podle [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63).

**Příklady ze cvičení (přepočítané):**

**IWDG 200 ms:** `PR` = /8, `RLR` = 799 [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09). Ověřím čas [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63):

$$T = \frac{presc \cdot (RLR+1)}{f_{LSI}}$$

- $presc$ = 8: předdělička
- $f_{LSI}$ = 32 kHz: oscilátor watchdogu

$$T = \frac{8 \cdot 800}{32\,000\ \text{Hz}} = 0{,}2\ \text{s}$$

**Výsledek: 200 ms** *[vlastní výpočet]*.

**WWDG při PCLK1 = 16 MHz a děličce 8** [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429). Délka jednoho kroku:

$$T_{krok} = \frac{4096 \cdot 8}{16\,000\,000\ \text{Hz}} = 2{,}048\ \text{ms}$$

Nejdelší čas do resetu je 64 kroků:

$$T_{max} = 64 \cdot 2{,}048\ \text{ms} = 131\ \text{ms}$$

Okno `W = 31 + 0x40` [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09) dovolí obnovu až v posledních 32 krocích:

$$32 \cdot 2{,}048\ \text{ms} = 65{,}5\ \text{ms}$$

**Výsledek: obnovit v posledních 65,5 ms ze 131 ms** *[vlastní výpočet]*.

> [!warning] Chyták u WWDG
>
> Zapomenutý bit T6 v zápisu do `CR` způsobí okamžitý reset [[22, s. 428]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=428), [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 428]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=428), [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429), [[22, s. 431]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=431)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81)
- [40] *Cvičení 9. Watchdog, MISRA* (CourseWare): [[40]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Cvičení 10: PLL a úsporné režimy

**Jak snížit spotřebu:** nižší frekvence, nižší napětí, vypnout hodiny nepoužitých periferií, nepoužité piny do **analogového režimu** (odpojí Schmittův obvod), žádné zbytečné pull-upy, úsporné režimy [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15).

**Obecný postup změny hodin:** nastav děličky a zdroj → zapni zdroj → čekej na ustálení → přepni a čekej na přepnutí [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10). Při zvyšování frekvence **nejdřív** wait states Flash [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43), [[3, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=14), při snižování až potom [[22, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=47).

**F401 z HSI 16 MHz na 84 MHz:**

| Krok | Hodnota | Výsledek | Mez |
|---|---|---|---|
| M | 8 | vstup VCO 2 MHz | 1–2 MHz (2 je lepší kvůli jitteru) |
| N | 168 | VCO 336 MHz | 192–432 MHz |
| P | 4 (kód `01`) | SYSCLK 84 MHz | ≤ 84 MHz |
| Q | 7 | USB 48 MHz | ≤ 48 MHz |
| Flash | 2 WS | | při 84 MHz a 3,3 V |
| APB1 | /2 (kód `100`) | 42 MHz | ≤ 42 MHz |

Hodnoty M, N, P, Q a dělička APB1 podle [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10), [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), [[3, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=10), meze PLL podle [[22, s. 105]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=105), [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106), wait states podle [[22, s. 46]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=46).

Kód na cw má místo N, P, Q nuly k doplnění a končí čekáním na `PLLRDY` [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10). Na závěr ještě přepni `SW = PLL` a čekej na `SWS` [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[22, s. 109]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=109).

**Režimy STM32F4:**

| Režim | Nastavení | Naměřeno na cvičení |
|---|---|---|
| Run | – | 7,8 mA |
| Sleep | `SLEEPDEEP` = 0, `WFI` | 1,59 mA |
| Stop | `SLEEPDEEP` = 1, `PDDS` = 0, `LPDS` = 1 | 0,554 mA |
| Standby | `SLEEPDEEP` = 1, `PDDS` = 1 | 2,1 µA |

| Režim | Co drží | Čím se probudí |
|---|---|---|
| Sleep | vše, stojí jen jádro | jakékoli přerušení |
| Stop | RAM a registry | EXTI (i RTC) |
| Standby | jen backup doména | WKUP, RTC, NRST, IWDG → **reset** |

Nastavení bitů, co režim drží a čím se budí podle [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10), [[22, s. 80–84]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=80), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), naměřené proudy jsou z tabulky na stránce cvičení [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10).

**Otázka ze cvičení** [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10)**: sníží nižší frekvence vždy spotřebu?** Výkon ano, energii na úlohu ne nutně. Úloha trvá déle a statická složka teče po celou dobu, proto bývá lepší doběhnout rychle a spát (race-to-sleep) [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42).

**Vstup do spánku v RTOS:** `WFI` v idle úloze (idle hook) [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46), úlohy musí čekat blokovaně, pro hluboký spánek tickless idle [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41), [[1, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=42), [[1, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=43), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=10), [[3, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=14)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=46)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 46]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=46), [[22, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=47), [[22, s. 80–84]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=80), [[22, s. 105]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=105), [[22, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=106), [[22, s. 109]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=109)
- [35] *Cvičení 10. Úsporné režimy, PLL* (CourseWare): [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Cvičení 11: testování a integrita dat

**Unit test** ověřuje jednu část kódu, běží obvykle na PC (x86), ne na MCU. Testuj běžné i **krajní** vstupy. Frameworky: Unity, CppUTest, GoogleTest [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11).

| Pojem | Co to je |
|---|---|
| fake | jednodušší, ale funkční náhrada (EEPROM v RAM) |
| stub | prázdná funkce nebo pevná návratová hodnota |
| mock | náhrada řízená testem, kontroluje i to, jak byla volána |

Pojmy fake, stub a mock podle [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11); kód nezávislý na hardwaru se s mockem testuje na PC [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81).

**Metody kontroly integrity:**

| Metoda | Odhalí | Neodhalí |
|---|---|---|
| parita | lichý počet chybných bitů | sudý počet |
| kontrolní součet | jednu chybu | prohozené bajty, vyrušené chyby |
| CRC | všechny jednobitové chyby a shluky do délky stupně polynomu | úmyslnou změnu |
| hash (SHA-2) | i cílenou změnu, když je sám chráněný | kdo ho vytvořil |
| MAC, podpis | změnu i cizí původ | – |

Parita, kontrolní součet, CRC a hash podle [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11), [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255), [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72), podpis podle [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238). Která metoda co neodhalí, je zčásti *[vlastní úvaha]*.

**CRC** je zbytek po dělení polynomu dat generujícím polynomem, místo odčítání se používá XOR. CRC-16-CCITT: $x^{16}+x^{12}+x^5+1$ = `0x1021` [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11), [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72).

```c
/** CRC-16 (0x1021, pocatek 0).
 *  d = data, n = delka v bajtech.
 *  Vraci CRC. */
uint16_t crc16(const uint8_t *d, uint32_t n)
{
    uint16_t c = 0;
    while (n--) {
        c ^= (uint16_t)(*d++ << 8);
        for (int i = 0; i < 8; i++)
            if (c & 0x8000u)
                c = (uint16_t)((c << 1)
                               ^ 0x1021u);
            else
                c = (uint16_t)(c << 1);
    }
    return c;
}
```

Kontrola: text `123456789` dá `0x31C3` (s počáteční hodnotou `0xFFFF` je to `0x29B1`) *[vlastní výpočet]*. Zrychlení: tabulka 256 hodnot nebo hardware [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11). Periferie CRC v F4 má **pevný** polynom `0x4C11DB7` (Ethernet) [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11), [[22, s. 68]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=68).

**Otázka ze cvičení** [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11)**: jaké je CRC bloku, který končí vlastním CRC?** **Nula** *[vlastní výpočet]*. Platí to, když se CRC připojí nejvyšším bajtem napřed a výsledek se na konci neinvertuje *[vlastní úvaha]*.

**Šifrování:** symetrické má jeden klíč (AES, ChaCha20), asymetrické pár klíčů (RSA, eliptické křivky) a pro stejnou bezpečnost potřebuje delší klíč. Režim ECB není bezpečný. AEAD šifruje a zároveň ověřuje [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11). Řetěz důvěry viz [kapitola 13](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-13-bezpecnost.md) [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 68]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=68)
- [36] *Cvičení 11. Testování kódu, integrita* (CourseWare): [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Cvičení 6: MIDI a časování přehrávání

- Soubor tvoří bloky **chunk**: 4 bajty typ (`MThd` hlavička, `MTrk` stopa) a 4 bajty délka [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06).
- **Příkaz** má bit 7 = 1, **data** mají bit 7 = 0. Podle toho se automat synchronizuje [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06).
- `9n kk vv` stisk, `8n kk vv` uvolnění na kanálu n. Stisk s rychlostí 0 znamená uvolnění [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06).
- **Running status:** opakuje-li se příkaz, vynechá se [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06).
- **Delta čas** má proměnnou délku po 7 bitech, bit 7 znamená „pokračuje“ [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06): `83 51` = $3 \cdot 128 + 81 = 465$ tiků *[vlastní výpočet]*.
- **Délka tiku:** $\frac{60}{BPM \cdot division}$ s. Pro 120 BPM a 96 tiků na čtvrťovou notu je to 5,2 ms [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06).
- Rychlost MIDI linky je 31 250 Bd [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06), [[7, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=66).

> [!note] Překlep na cw
>
> V tabulce příkladů je u 465 tiků uvedeno `80 51`; správně je `83 51`, jak je i v testovacích datech na téže stránce [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06).

**Zdroje k otázce**

- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=66)
- [38] *Cvičení 6. Audio syntéza (MIDI)* (CourseWare): [[38]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Cvičení 8: mechanismy pod RTOS

- **Při vstupu do přerušení** uloží hardware R0–R3, R12, LR, PC, xPSR; zbytek (R4–R11) ukládá obsluha `PendSV` [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76).
- **`EXC_RETURN` v LR:** `0xFFFFFFF1` návrat do Handler (MSP), `0xFFFFFFF9` Thread s MSP, `0xFFFFFFFD` Thread s PSP [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08), [[27, s. 41]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=41). Při použité FPU je vynulovaný bit 4 (např. `0xFFFFFFED`) [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77), [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08).
- **PRIMASK** zakáže vše kromě NMI a HardFault, **FAULTMASK** i HardFault, **BASEPRI** jen priority od zadané úrovně níž [[27, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=20), [[27, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=21), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22), [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08).
- **Privilegovaný režim:** Handler vždy; Thread podle `CONTROL.nPRIV` [[27, s. 15]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=15), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22), [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08). Neprivilegovaný kód žádá jádro instrukcí **`SVC`** [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78), [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08).
- **Přepínání:** po tiku SysTick, dobrovolně (`yield`), nebo při zablokování. `naked` funkce zabrání překladači přidat vlastní prolog [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08).

> [!warning] Dvě nepřesnosti na stránce cvičení 8
>
> - Typ rámce určuje v `EXC_RETURN` **bit 4** [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77), ne bit 8, jak uvádí stránka [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08) (hodnoty `0xFFFFFFFD` a `0xFFFFFFED` se liší právě v něm).
> - Stránka žádá stejnou prioritu pro SysTick i PendSV [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08). Rozhodující je, aby měl **PendSV nejnižší** prioritu v systému [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72); SysTick může mít stejnou.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 176]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181), [[1, s. 177]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=182)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=72), [[10, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=76), [[10, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=77), [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 15]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=15), [[27, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=20), [[27, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=21), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22), [[27, s. 41]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=41)
- [34] *Cvičení 8. RTOS a vlákna* (CourseWare): [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
