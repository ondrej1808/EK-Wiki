# Doplňky ze cvičení: watchdog, spotřeba, testování, CRC, MIDI, RTOS

Látka cvičení 6–11 z veřejných stránek cw, která není v poznámkách Lab 01–09. Test u zkoušky se podle cw ptá i na cvičení.

*Zdroje:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/start>, cvičení 6, 8, 9, 10, 11; skripta podle odkazů.

---

## Cvičení 9: kontrola kódu a watchdog

**Lint** = statická analýza bez spouštění programu. Přeložitelný kód nemusí být správný. MISRA cílí na bezpečnost (safety i security), přenositelnost a spolehlivost; pravidla jsou placená. Volně dostupný je `cppcheck` (`--enable=all`, `-I` hlavičky, `-D` definice, `-i` vynechat složku, `--project=compile_database.json`, doplněk `--addon=misra`). Najde například dereferenci neinicializovaného ukazatele. [Skripta, str. 79](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84)

**Watchdog** je hardwarový časovač, který resetuje MCU, když ho program včas neobnoví.

| | IWDG | WWDG |
|---|---|---|
| Hodiny | vlastní LSI (typ. 32 kHz, skutečně 17–47 kHz) | PCLK1 / 4096 / $2^{WDGTB}$ |
| Kdy resetuje | čítač dojde na 0 | čítač klesne pod `0x40` (bit T6 = 0), nebo obnova **příliš brzy** (čítač > W) |
| Obnova | `KR = 0xAAAA` | zápis T do `CR` (bit T6 musí být 1) |
| Zapnutí | odemknout `0x5555`, `PR`, `RLR`, spustit `0xCCCC` | hodiny v RCC, `CFR`, bit `WDGA` |
| Co odhalí | zaseknutí, výpadek hlavních hodin | zaseknutí i příliš rychlý běh |

**Příklady ze cvičení (přepočítané):**

- IWDG 200 ms: `PR` = /8, `RLR` = 799 → $8 \cdot 800/32\,000 = 0{,}2$ s.
- WWDG při PCLK1 = 16 MHz a děličce 8: krok 2,048 ms, maximum $64 \cdot 2{,}048 = 131$ ms. Okno `W = 31 + 0x40` dovolí obnovu v posledních 65,5 ms.

*Zdroj vzorců:* [Prezentace 10, s. 63](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63) · [Prezentace 10, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62) · mimo přednášky: RM0368, s. 429–431 · [cw, cvičení 9](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/09)

> [!warning] Chyták u WWDG
>
> Zapomenutý bit T6 v zápisu do `CR` způsobí okamžitý reset.

---

## Cvičení 10: PLL a úsporné režimy

**Jak snížit spotřebu:** nižší frekvence, nižší napětí, vypnout hodiny nepoužitých periferií, nepoužité piny do **analogového režimu** (odpojí Schmittův obvod), žádné zbytečné pull-upy, úsporné režimy. [Skripta, str. 182](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187)

**Obecný postup změny hodin:** nastav děličky a zdroj → zapni zdroj → čekej na ustálení → přepni a čekej na přepnutí. Při zvyšování frekvence **nejdřív** wait states Flash, při snižování až potom.

**F401 z HSI 16 MHz na 84 MHz:**

| Krok | Hodnota | Výsledek | Mez |
|---|---|---|---|
| M | 8 | vstup VCO 2 MHz | 1–2 MHz (2 je lepší kvůli jitteru) |
| N | 168 | VCO 336 MHz | 192–432 MHz |
| P | 4 (kód `01`) | SYSCLK 84 MHz | ≤ 84 MHz |
| Q | 7 | USB 48 MHz | ≤ 48 MHz |
| Flash | 2 WS | | při 84 MHz a 3,3 V |
| APB1 | /2 (kód `100`) | 42 MHz | ≤ 42 MHz |

*Zdroj vzorců:* [Skripta, str. 36](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=41) · [Prezentace 2, s. 10](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=10); meze pro F401 mimo přednášky: RM0368, s. 105 a dál · [cw, cvičení 10](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10)

Kód na cw má místo N, P, Q nuly k doplnění a končí čekáním na `PLLRDY`. Na závěr ještě přepni `SW = PLL` a čekej na `SWS`.

**Režimy STM32F4:**

| Režim | Nastavení | Co drží | Probuzení | Naměřeno na cvičení |
|---|---|---|---|---|
| Run | – | vše | – | 7,8 mA |
| Sleep | `SLEEPDEEP = 0`, `WFI` | vše, stojí jen jádro | jakékoli přerušení | 1,59 mA |
| Stop | `SLEEPDEEP = 1`, `PDDS = 0`, `LPDS = 1` | RAM a registry | EXTI (i RTC) | 0,554 mA |
| Standby | `SLEEPDEEP = 1`, `PDDS = 1` | jen backup doména | WKUP, RTC, NRST, IWDG → **reset** | 2,1 µA |

**Otázka ze cvičení: sníží nižší frekvence vždy spotřebu?** Výkon ano, energii na úlohu ne nutně. Úloha trvá déle a statická složka teče po celou dobu, proto bývá lepší doběhnout rychle a spát (race-to-sleep). [Skripta, str. 189](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194)

**Vstup do spánku v RTOS:** `WFI` v idle úloze (idle hook), úlohy musí čekat blokovaně, pro hluboký spánek tickless idle. [Skripta, str. 193](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198)

---

## Cvičení 11: testování a integrita dat

**Unit test** ověřuje jednu část kódu, běží obvykle na PC (x86), ne na MCU. Testuj běžné i **krajní** vstupy. Frameworky: Unity, CppUTest, GoogleTest.

| Pojem | Co to je |
|---|---|
| fake | jednodušší, ale funkční náhrada (EEPROM v RAM) |
| stub | prázdná funkce nebo pevná návratová hodnota |
| mock | náhrada řízená testem, kontroluje i to, jak byla volána |

**Metody kontroly integrity:**

| Metoda | Odhalí | Neodhalí |
|---|---|---|
| parita | lichý počet chybných bitů | sudý počet |
| kontrolní součet | jednu chybu | prohozené bajty, vyrušené chyby |
| CRC | všechny jednobitové chyby a shluky do délky stupně polynomu | úmyslnou změnu |
| hash (SHA-2) | i cílenou změnu, když je sám chráněný | kdo ho vytvořil |
| MAC, podpis | změnu i cizí původ | – |

**CRC** je zbytek po dělení polynomu dat generujícím polynomem, místo odčítání se používá XOR. CRC-16-CCITT: $x^{16}+x^{12}+x^5+1$ = `0x1021`.

```c
/** CRC-16 (0x1021, pocatek 0). d = data, n = delka v bajtech. Vraci CRC. */
uint16_t crc16(const uint8_t *d, uint32_t n)
{
    uint16_t c = 0;
    while (n--) {
        c ^= (uint16_t)(*d++ << 8);
        for (int i = 0; i < 8; i++)
            c = (c & 0x8000u) ? (uint16_t)((c << 1) ^ 0x1021u) : (uint16_t)(c << 1);
    }
    return c;
}
```

Kontrola: text `123456789` dá `0x31C3` (s počáteční hodnotou `0xFFFF` je to `0x29B1`). Zrychlení: tabulka 256 hodnot nebo hardware. Periferie CRC v F4 má **pevný** polynom `0x4C11DB7` (Ethernet).

*Zdroj:* [cw, cvičení 11](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11) (polynom a algoritmus) · [Prezentace 6, s. 72](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72)

**Otázka ze cvičení: jaké je CRC bloku, který končí vlastním CRC?** **Nula** (ověřeno výpočtem). Platí to, když se CRC připojí nejvyšším bajtem napřed a výsledek se na konci neinvertuje.

**Šifrování:** symetrické má jeden klíč (AES, ChaCha20, rychlé), asymetrické pár klíčů (RSA, eliptické křivky, pomalé, delší klíč). Režim ECB prozrazuje opakující se bloky. AEAD šifruje a zároveň ověřuje. Řetěz důvěry viz [kapitola 13](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-13-bezpecnost.md).

---

## Cvičení 6: MIDI a časování přehrávání

- Soubor tvoří bloky **chunk**: 4 bajty typ (`MThd` hlavička, `MTrk` stopa) a 4 bajty délka.
- **Příkaz** má bit 7 = 1, **data** mají bit 7 = 0. Podle toho se automat synchronizuje.
- `9n kk vv` stisk, `8n kk vv` uvolnění na kanálu n. Stisk s rychlostí 0 znamená uvolnění.
- **Running status:** opakuje-li se příkaz, vynechá se.
- **Delta čas** má proměnnou délku po 7 bitech, bit 7 znamená „pokračuje“: `83 51` = $3 \cdot 128 + 81 = 465$ tiků.
- **Délka tiku:** $\frac{60}{BPM \cdot division}$ s. Pro 120 BPM a 96 tiků na čtvrťovou notu je to 5,2 ms.
- Rychlost MIDI linky je 31 250 Bd.

*Zdroj:* [cw, cvičení 6](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/06) · [Prezentace 6, s. 66](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=66) (31 250 Bd)

> [!note] Překlep na cw
>
> V tabulce příkladů je u 465 tiků uvedeno `80 51`; správně je `83 51`, jak je i v testovacích datech na téže stránce.

---

## Cvičení 8: mechanismy pod RTOS

- **Při vstupu do přerušení** uloží hardware R0–R3, R12, LR, PC, xPSR; zbytek (R4–R11) ukládá obsluha `PendSV`.
- **`EXC_RETURN` v LR:** `0xFFFFFFF1` návrat do Handler (MSP), `0xFFFFFFF9` Thread s MSP, `0xFFFFFFFD` Thread s PSP. Při použité FPU je vynulovaný bit 4 (např. `0xFFFFFFED`).
- **PRIMASK** zakáže vše kromě NMI a HardFault, **FAULTMASK** i HardFault, **BASEPRI** jen priority od zadané úrovně níž.
- **Privilegovaný režim:** Handler vždy; Thread podle `CONTROL.nPRIV`. Neprivilegovaný kód žádá jádro instrukcí **`SVC`**.
- **Přepínání:** po tiku SysTick, dobrovolně (`yield`), nebo při zablokování. `naked` funkce zabrání překladači přidat vlastní prolog.

> [!warning] Dvě nepřesnosti na stránce cvičení 8
>
> - Typ rámce určuje v `EXC_RETURN` **bit 4**, ne bit 8 (hodnoty `0xFFFFFFFD` a `0xFFFFFFED` se liší právě v něm).
> - Stránka žádá stejnou prioritu pro SysTick i PendSV. Rozhodující je, aby měl **PendSV nejnižší** prioritu v systému; SysTick může mít stejnou. Tak to uvádějí i skripta ([Skripta, str. 176](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=181)).
