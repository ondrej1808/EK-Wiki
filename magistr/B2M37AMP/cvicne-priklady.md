# Cvičné praktické příklady s výpočty

> [!note] Cvičné otázky (AI)
>
> Všechny příklady na této stránce jsou **cvičné otázky (AI)**, ne zadání od vyučujících. Styl odpovídá zkoušce: zapojení, inicializace, hodnoty registrů, krátký pseudokód. Čísla jsou přepočítaná skriptem. MCU je STM32F401RE ze cvičení, pokud není uvedeno jinak. Zdroj je u každého tvrzení, seznam na konci příkladu.

**Vzorce, které se hodí mít v ruce**

| Co | Vztah | Zdroj |
|---|---|---|
| perioda časovače | $f = \dfrac{f_{TIM}}{(PSC+1)(ARR+1)}$ | [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47) |
| střída PWM mód 1 | $D = \dfrac{CCR}{ARR+1}$ | [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52) |
| UART (16× převzorkování) | $BRR = f_{PCLK}/baud$ (zaokrouhlit, dolní 4 bity = zlomek) | [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519) |
| I²C standard | $CCR = \dfrac{f_{PCLK1}}{2 f_{SCL}}$, $TRISE = f_{PCLK1}[\text{MHz}] \cdot 1 + 1$ | [[22, s. 503]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=503), [[22, s. 504]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=504) |
| ADC převod | $T = (n_{SMP} + 12)/f_{ADC}$ pro 12 bitů | [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222) |
| IWDG | $T = \dfrac{presc \cdot (RLR+1)}{f_{LSI}}$ | [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63) |
| WWDG | $T = \dfrac{4096 \cdot 2^{WDGTB} \cdot (T[5{:}0]+1)}{f_{PCLK1}}$ | [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429) |

> [!important] Takt časovače
>
> Když je předdělička APB jiná než 1, běží časovač na **dvojnásobku** PCLK [[1, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=44), [[3, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=17). F401 při 84 MHz: PCLK1 = 42 MHz, ale TIM2–TIM5 mají 84 MHz [[23, s. 14]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=14).

---

## 1. Servo a stmívání LED (PWM, PSC a ARR)

**Zadání (AI):** $f_{TIM}$ = 84 MHz. (a) servo na PC6 (TIM3_CH1, AF2 [[23, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=47)): 50 Hz, puls 1 až 2 ms [[3, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53), střed 1,5 ms. (b) LED na PB0 přes PWM 20 kHz se střídou 35 %, jaké je rozlišení?

> **⚡ Rychlá odpověď**
>
> 1. **Servo:** krok 1 µs → PSC = 83; perioda 20 ms → ARR = 19 999; střed CCR = 1500 (krajní polohy 1000 a 2000) *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53)*]*.
> 2. **LED:** $84\,000\,000/20\,000 = 4200$ → PSC = 0, ARR = 4199, CCR = 1470; rozlišení asi 12 bitů *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)*]*.
> 3. **Různé časovače**, protože perioda (ARR) je společná pro všechny kanály *[vlastní úvaha]*.
> 4. **Init:** hodiny → pin na AF2 → PSC, ARR, CCR → PWM mód 1 s preloadem → `UG` → `CC1E` → `CEN` [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54).

**📝 Vysvětlení**

**Řešení (a).** Zvolím krok čítače 1 µs: $PSC = 84 - 1 = 83$. Perioda 20 ms = 20 000 kroků, $ARR = 19\,999$. Střed: $CCR = 1500$, krajní polohy 1000 a 2000 *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53)*]*.

**Řešení (b).** $84\,000\,000/20\,000 = 4200$, tedy $PSC = 0$, $ARR = 4199$, $CCR = 0{,}35 \cdot 4200 = 1470$. Rozlišení $\log_2 4200 \approx 12$ bitů *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)*]*. Vyšší frekvence PWM znamená menší ARR a hrubší střídu [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37). Obě úlohy potřebují různou periodu, proto musí být na **různých časovačích** (jeden časovač má pro všechny kanály společné ARR) *[vlastní úvaha]*.

```c
init():
    hodiny GPIOC, TIM3
    PC6 = alternativni funkce AF2 (nejdriv AFR, pak MODER)
    TIM3: PSC = 83, ARR = 19999, CCR1 = 1500
          CCMR1: OC1M = 110 (PWM1), OC1PE = 1; CR1: ARPE = 1
          EGR = UG            // nacti PSC/ARR do stinovych registru
          CCER: CC1E = 1; CR1: CEN = 1
uhel(st):                      // 0..180 stupnu
    TIM3->CCR1 = 1000 + st * 1000 / 180
```

Pořadí nastavení odpovídá příkladu [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54), režim PWM 1 je `OC1M = 110` [[22, s. 363]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=363). Servo se napájí z vlastních 5 V, zemi má společnou s MCU *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 363]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=363)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=47)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 2. UART a RS-485 (BRR a řízení směru)

**Zadání (AI):** spočti BRR pro (a) 9600 Bd z 16 MHz, (b) 115 200 Bd z 42 MHz. Doplň budič RS-485.

> **⚡ Rychlá odpověď**
>
> 1. $BRR = f_{PCLK}/baud$: (a) 1667 = `0x683`, (b) 365 = `0x16D` *[vlastní výpočet podle* [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519)*]*.
> 2. **Zapojení:** TX → DI, RX ← RO, GPIO → DE a `/RE`, A/B s 120 Ω na obou koncích [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).
> 3. **Vysílání:** DE = 1 → bajty po `TXE` → počkat na **`TC`** → DE = 0 [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46), [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549).

**📝 Vysvětlení**

| | $f_{PCLK}/baud$ | BRR | skutečně | chyba |
|---|---|---|---|---|
| (a) | 1666,67 | 1667 = `0x683` | 9598,1 Bd | −0,02 % |
| (b) | 364,58 | 365 = `0x16D` | 115 068 Bd | −0,11 % |

Hodnoty v tabulce jsou *[vlastní výpočet podle* [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519)*]*. Rámec 8N1 má 10 bitů [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), takže 9600 Bd přenese 7680 bitů dat za sekundu, tedy 960 bajtů/s.

**Zapojení:** TX → DI, RX ← RO, jeden GPIO → DE a `/RE` spojené dohromady, A/B kroucený pár, 120 Ω na obou koncích [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).

```c
posli(buf, n):
    DE = 1                         // vysilam, prijimac vypnut
    pro kazdy bajt: cekej na TXE; DR = bajt
    cekej na TC                    // az odejde i posledni STOP bit!
    DE = 0                         // uvolni sbernici
```

> [!warning] Chyták
>
> Čeká se na **TC**, ne na TXE. TXE znamená jen prázdný datový registr [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549), poslední bajt se teprve vysouvá a předčasné `DE = 0` by ho uřízlo [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519), [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 3. I²C paměť EEPROM CAT24C256

**Zadání (AI):** připoj EEPROM CAT24C256 z kitu [[32]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/04), zapiš bajt na adresu `0x1234` a přečti ho zpět. PCLK1 = 42 MHz, 100 kHz.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** SDA a SCL s pull-upy, adresa čipu `0x50` (zápis `0xA0`, čtení `0xA1`) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4).
> 2. **Registry:** CCR = 210, TRISE = 43, FREQ = 42 *[vlastní výpočet podle* [[22, s. 503]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=503), [[22, s. 504]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=504)*]*.
> 3. **Zápis:** START, `0xA0`, dva bajty adresy, data, STOP, pak čekat na ACK (max. 5 ms) [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3), [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4), [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6).
> 4. **Čtení:** START, `0xA0`, dva bajty adresy, opakovaný START, `0xA1`, bajt, **NACK**, STOP [[24, s. 8]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=8).

**📝 Vysvětlení**

![EEPROM CAT24C256 na sběrnici I2C s pull-up rezistory](magistr/B2M37AMP/img/cv-i2c-eeprom.svg)

*Vlastní zapojení podle datového listu CAT24C256* [[24, s. 1]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=1), [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4)*, pull-upy na sběrnici I²C podle* [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27)*.*

**Výpočet:** $CCR = 42\,000\,000/(2 \cdot 100\,000) = 210$, $TRISE = 42 + 1 = 43$, `CR2.FREQ = 42` *[vlastní výpočet podle* [[22, s. 503]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=503), [[22, s. 504]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=504)*]*.

**Adresa:** 7 bitů `1010 A2 A1 A0` = `0x50`, na sběrnici tedy `0xA0` pro zápis a `0xA1` pro čtení [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4). Následují **dva** bajty adresy v paměti (32 768 B = 15 bitů) [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6).

```c
zapis(adr, d):
    WP = 0
    START, 0xA0, ACK?, adr >> 8, ACK?, adr & 0xFF, ACK?, d, ACK?, STOP
    opakuj START, 0xA0 dokud neprijde ACK      // cip interne pise max. 5 ms
    WP = 1
cti(adr):
    START, 0xA0, adr >> 8, adr & 0xFF          // "prazdny zapis" nastavi adresu
    opakovany START, 0xA1, prijmi bajt, NACK, STOP
```

> [!warning] Chytáky z datového listu
>
> - Stránka má **64 B**. Delší zápis se přetočí na začátek téže stránky a přepíše data [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6).
> - Zápis stránky při 400 kHz trvá asi 1,5 ms na sběrnici + až 5 ms v čipu [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3). Celá paměť (512 stránek [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6)) tedy asi 3,3 s, po jednotlivých bajtech přes 160 s jen na čekání *[vlastní výpočet podle* [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3), [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6)*]*.
> - Poslední čtený bajt se potvrzuje **NACK** [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4), [[24, s. 8]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=8).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 503]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=503), [[22, s. 504]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=504)
- [24] ONSEMI. *CAT24C256*: [[24, s. 1]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=1), [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3), [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4), [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6), [[24, s. 8]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=8)
- [32] *Cvičení 4. Komunikace mezi čipy* (CourseWare): [[32]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/04)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 4. SPI: 74HC595 a sériová paměť

**Zadání (AI):** rozsviť 8 LED přes 74HC595 pomocí hardwarového SPI1. Pak naznač čtení sériové paměti 25LC256.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** MOSI → DS, SCK → SHCP, GPIO → STCP [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1), [[21, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=3).
> 2. **SPI:** master, mód 0, 8 bitů, MSB první [[7, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=13), [[7, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=15).
> 3. **Zápis LED:** `DR` = data → čekat `TXE` a `BSY` = 0 → pulz STCP přepíše výstupy naráz [[22, s. 572]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=572), [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1).
> 4. **25LC256:** čtení CS = 0, `0x03`, adresa (2 B), data, CS = 1; před zápisem samostatný rámec WREN `0x06` *[mimo podklady předmětu]*.

**📝 Vysvětlení**

![Řízení osmi LED přes posuvný registr 74HC595 z SPI](magistr/B2M37AMP/img/cv-spi-595.svg)

*Vlastní zapojení podle datového listu SN74HC595* [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1), [[21, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=3)*. Posuvný registr na SPI a zápis hranou:* [[7, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18)*.*

595 má dva registry: **posuvný** (hodiny SHCP, v listu SRCLK) a **výstupní** (hodiny STCP, v listu RCLK). Během posouvání se výstupy nemění, přepíší se naráz hranou STCP [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1). Data bere na náběžné hraně, to je mód 0 (CPOL = 0, CPHA = 0) [[7, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=13), [[7, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=14), MSB první, takže MSB skončí na Q7 *[vlastní úvaha]*.

```c
init():
    hodiny GPIOA, GPIOB, SPI1
    PA5, PA7 = AF5; PB6 = vystup, 0
    SPI1: master, mod 0, 8 bitu, MSB first, SSM = 1, SSI = 1, delicka /8, SPE = 1
led(x):
    cekej TXE; DR = x
    cekej TXE; cekej BSY = 0          // bajt cely venku
    PB6 = 1; PB6 = 0                  // STCP: prepis na vystupy
```

Bez SPI: `for i = 7..0 { DS = (x >> i) & 1; SHCP = 1; SHCP = 0 }`, pak puls STCP *[vlastní návrh]*. Pro 16 LED zapoj Q7S prvního na DS druhého a pošli 2 bajty (první dojde do vzdálenějšího) [[7, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18), [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1). SPI1 je na PA5 a PA7 jako AF5 [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45).

**Čtení 25LC256** (instrukce READ = `0x03`, WREN = `0x06`, WRITE = `0x02`, RDSR = `0x05`) *[mimo podklady předmětu]*:

```c
cti(adr):  CS = 0; spi(0x03); spi(adr >> 8); spi(adr); d = spi(0xFF); CS = 1
zapis(adr,d): CS = 0; spi(0x06); CS = 1                 // WREN, samostatny ramec!
              CS = 0; spi(0x02); spi(adr >> 8); spi(adr); spi(d); CS = 1
              cekej, dokud RDSR (0x05) hlasi bit WIP = 1
```

> [!warning] Mimo podklady
>
> Paměť 25LC256 v materiálech předmětu není, jde o běžný čip. U zkoušky se řiď přiloženým datovým listem.

**Zdroje k otázce**

- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=13), [[7, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=14), [[7, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=15), [[7, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18)
- [21] TEXAS INSTRUMENTS. *SNx4HC595*: [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1), [[21, s. 3]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=3)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 572]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=572)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 5. ADC s časovačem a DMA

**Zadání (AI):** vzorkuj PA6 (ADC1_IN6 [[23, s. 40]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=40)) přesně 10 kHz do bufferu 1024 vzorků a zpracuj ho bez ztráty dat. Jaké bude rozlišení FFT?

> **⚡ Rychlá odpověď**
>
> 1. **TIM2:** $84\,\text{MHz}/10\,\text{kHz} = 8400$ → PSC = 0, ARR = 8399, TRGO při update *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60)*]*.
> 2. **ADC:** spouštění z TIM2_TRGO, převod 4,57 µs, výsledek přes DMA [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60).
> 3. **DMA:** cirkulární, 1024 × 16 b, přerušení HT a TC; na polovinu bufferu je 51,2 ms [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).
> 4. **FFT:** $\Delta f = 10\,000/1024 = 9{,}77$ Hz *[vlastní výpočet podle* [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)*]*.
> 5. Časovač spustit jako poslední [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60).

**📝 Vysvětlení**

**Výpočet:** $84\,\text{MHz}/10\,\text{kHz} = 8400$, tedy TIM2: $PSC = 0$, $ARR = 8399$, TRGO při update [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60). ADC takt 84/4 = 21 MHz [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60), doba vzorkování 84 cyklů [[22, s. 234]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=234): $T = (84+12)/21\,\text{MHz} = 4{,}57\ \mu s$, to je hluboko pod periodou 100 µs *[vlastní výpočet podle* [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49)*]*. Přerušení HT/TC přijde každých $512/10\,000 = 51{,}2$ ms, tolik času je na zpracování poloviny *[vlastní výpočet podle* [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61)*]*. FFT z 1024 bodů: $\Delta f = 10\,000/1024 = 9{,}77$ Hz *[vlastní výpočet podle* [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)*]*.

```c
init():
    PA6 = analog
    TIM2: PSC = 0, ARR = 8399, CR2.MMS = 010 (update -> TRGO)
    DMA2 Stream0 kanal 0: PAR = &ADC1->DR, M0AR = buf, NDTR = 1024
         16 b / 16 b, MINC, CIRC, HTIE, TCIE, EN
    ADC1: SQR3 = 6, SMPR2 pro kanal 6 = 100 (84 cyklu)
          CR2: EXTSEL = 0110 (TIM2_TRGO), EXTEN = 01, DMA = 1, DDS = 1, ADON = 1
    NVIC: DMA2_Stream0
    TIM2: CEN = 1                      // spoustet jako posledni
ISR DMA2_Stream0:
    HT: smaz priznak; pripraveno = &buf[0]
    TC: smaz priznak; pripraveno = &buf[512]
main:
    kdyz pripraveno != 0: zpracuj 512 vzorku; pripraveno = 0
```

Před ADC patří dolní propust s mezní frekvencí pod 5 kHz (Nyquist) [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53), [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 234]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=234)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 40]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 6. Tlačítko přes EXTI s ošetřením zákmitů

**Zadání (AI):** tlačítko mezi PB5 a GND přepíná LED na PA5. Zákmity do 10 ms, bez čekání v ISR.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** PB5 vstup s pull-up, stisk = sestupná hrana [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41).
> 2. **Init:** hodiny i pro `SYSCFG`, `EXTICR` linka 5 = port B, `FTSR`, `IMR`, TIM3 jednorázově 20 ms [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), [[22, s. 142]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=142).
> 3. **ISR EXTI:** smazat `PR`, zakázat linku, spustit TIM3 [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211).
> 4. **ISR TIM3:** smazat `UIF`; když je PB5 stále 0, přepnout LED; smazat `PR` a linku znovu povolit [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[3, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=50).

**📝 Vysvětlení**

**Zapojení:** PB5 vstup s vnitřním pull-up [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), sestupná hrana = stisk. EXTI linka 5 sdílí vektor `EXTI9_5` [[22, s. 204]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=204). Ošetření zákmitů jednorázovým časovačem je *[vlastní návrh]*, režim jednoho pulzu nastaví bit `OPM` [[22, s. 353]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=353).

```c
init():
    hodiny GPIOA, GPIOB, SYSCFG, TIM3
    PA5 = vystup; PB5 = vstup, pull-up
    SYSCFG->EXTICR[1] bity 7:4 = 0001        // linka 5 = port B
    EXTI: FTSR bit 5 = 1, IMR bit 5 = 1
    TIM3 (16 MHz): PSC = 15999, ARR = 19, OPM = 1, UG, smaz UIF, UIE = 1   // 20 ms
    NVIC: EXTI9_5, TIM3
ISR EXTI9_5:
    PR = 1 << 5                              // maze se zapisem 1
    IMR bit 5 = 0                            // dalsi zakmity ignoruj
    TIM3: CNT = 0, CEN = 1
ISR TIM3:
    SR = ~UIF                                // maze se zapisem 0
    kdyz PB5 == 0: prepni PA5                // stisk trva i po 20 ms
    PR = 1 << 5; IMR bit 5 = 1               // znovu povol
```

> [!warning] Chytáky
>
> Bez hodin `SYSCFG` se EXTICR nezapíše [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41) a vše poběží z portu A. `UG` nastaví `UIF` [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[22, s. 360]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=360), proto se příznak musí smazat **před** povolením `UIE`, jinak přijde falešné přerušení *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42), [[3, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=50)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 142]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=142), [[22, s. 204]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=204), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211), [[22, s. 353]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=353), [[22, s. 360]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=360)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 7. LED WS2812 časovačem a DMA

**Zadání (AI, podle domácí úlohy** [[43]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/homeworks/06)**):** WS2812B na PA7 (TIM3_CH2, AF2 [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45)), takt čítače 16 MHz. Urči ARR a CCR a dobu přenosu 24 LED.

> **⚡ Rychlá odpověď**
>
> 1. Bit 1,25 µs při 16 MHz → **ARR = 19**, bit 0: **CCR = 5** (312,5 ns), bit 1: **CCR = 14** (875 ns) *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*]*.
> 2. 24 LED × 24 bitů × 1,25 µs = **720 µs**, s resetem asi 1,02 ms *[vlastní výpočet podle* [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*]*.
> 3. PWM na TIM3_CH2, DMA při každém bitu přepisuje `CCR2`; pořadí G, R, B, MSB první [[41, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=4), [[22, s. 170]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=170).
> 4. Na konec 250 nul = reset *[vlastní výpočet podle* [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*]*.

**📝 Vysvětlení**

**Z datového listu:** bit má asi 1,25 µs. T0H 220–380 ns, T1H 750 ns–1,6 µs, T0L 750 ns–1,6 µs, T1L 220–420 ns, reset > 300 µs v nule [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3). Pořadí **G, R, B**, MSB první [[41, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=4).

$ARR = 16\,\text{MHz} \cdot 1{,}25\ \mu s - 1 = 19$, $CCR_0 = 5$ (312,5 ns), $CCR_1 = 14$ (875 ns) *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*]*.

![Bity WS2812 při ARR 19](magistr/B2M37AMP/img/ws2812-bity.svg)

*Vlastní obrázek podle časů z datového listu* [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*.*

Kontrola spodních časů: bit 0 má v nule 937,5 ns, bit 1 má 375 ns, obojí je v mezích *[vlastní výpočet podle* [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*]*.

**Doba přenosu:** $24 \cdot 24 \cdot 1{,}25\ \mu s = 720\ \mu s$, s resetem asi 1,02 ms *[vlastní výpočet podle* [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*]*.

```c
init():
    PA7 = AF2; TIM3: PSC = 0, ARR = 19, CCMR1 OC2 = PWM1 + preload, CC2E = 1
    DMA1 Stream5 kanal 5 (TIM3_CH2): M0AR = buf, PAR = &TIM3->CCR2, 16 b, MINC; DIER: CC2DE
posli(led[], n):
    pro kazdy bit (G,R,B; MSB prvni): buf[k++] = bit ? 14 : 5
    pridej 250 nul                    // 250 * 1,25 us = 312 us v nule = reset
    NDTR = k; spust DMA, CEN = 1; po TC: CEN = 0
```

Žádost TIM3_CH2 má na DMA1 stream 5, kanál 5 [[22, s. 170]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=170). Proč DMA: při 16 MHz je na bit jen 20 taktů, softwarové přepínání by rozbilo každé přerušení *[vlastní úvaha]*. Data z 3,3 V MCU do LED napájené 5 V chtějí převodník úrovní (např. 74HCT125) *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 170]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=170)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45)
- [41] *WS2812B datasheet*: [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3), [[41, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=4)
- [43] *6. Ovládání LED WS2812* (CourseWare): [[43]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/homeworks/06)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 8. Hodiny reálného času

**Zadání (AI):** (a) vnitřní RTC z krystalu 32 768 Hz, probuzení každých 10 s, nastav 23:59:45. (b) přečti sekundy a minuty z externího RX8111CE, který je na kitu [[44]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/homeworks/07).

> **⚡ Rychlá odpověď**
>
> 1. **(a)** Děličky 127 a 255 dají z 32 768 Hz 1 Hz; čas v BCD `TR = 0x00235945`; `WUTR` = 9 pro 10 s *[vlastní výpočet podle* [[22, s. 436]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=436), [[22, s. 437]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=437), [[22, s. 451]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=451)*]*.
> 2. Postup: `DBP` → LSE → odemknout `WPR` → `INIT` → `PRER`, `TR` → konec `INIT` → wakeup → EXTI 22 [[22, s. 73]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=73), [[22, s. 439]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=439), [[22, s. 440]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=440), [[22, s. 450]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=450).
> 3. **(b)** START, `0x64`, `0x10`, opakovaný START, `0x65`, sekundy (ACK), minuty (NACK), STOP [[42, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=20), [[42, s. 62]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=62), [[42, s. 63]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=63).
> 4. Převod z BCD: $(s \gg 4)\cdot 10 + (s\ \&\ 15)$ *[vlastní výpočet podle* [[42, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=20)*]*.

**📝 Vysvětlení**

**(a)** $f_{1Hz} = \frac{32\,768}{(127+1)(255+1)} = 1$ Hz, tedy asynchronní dělička 127 a synchronní 255 [[22, s. 436]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=436), [[22, s. 437]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=437). Čas je v **BCD** [[22, s. 451]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=451): `TR = 0x00235945`. Wakeup z 1 Hz: `WUTR = 10 − 1 = 9` *[vlastní výpočet podle* [[22, s. 438]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=438)*]*.

```c
init():
    PWR hodiny, DBP = 1               // povol zapis do backup domeny
    LSEON, cekej LSERDY; RTCSEL = LSE; RTCEN = 1
    RTC->WPR = 0xCA, 0x53             // odemkni
    INIT = 1, cekej INITF; PRER = 255, pak PRER |= 127 << 16
    TR = 0x00235945; INIT = 0
    WUTE = 0, cekej WUTWF; WUCKSEL = 100 (ck_spre 1 Hz); WUTR = 9
    WUTIE = 1, WUTE = 1; EXTI linka 22 nabezna, NVIC RTC_WKUP
```

**(b)** Adresa `0x32` (7 bitů), na sběrnici `0x64` zápis a `0x65` čtení [[42, s. 62]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=62). Registr `0x10` = sekundy, `0x11` = minuty, v BCD [[42, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=20).

```c
START, 0x64, 0x10, opakovany START, 0x65, s = cti(ACK), m = cti(NACK), STOP
sekundy = (s >> 4) * 10 + (s & 0x0F)
```

Sekundy a minuty čti **jedním** přenosem, jinak může mezi nimi přeskočit minuta *[vlastní úvaha]*. Probuzení z RTC vede přes linku EXTI 22 [[22, s. 450]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=450), [[11, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=38).

**Zdroje k otázce**

- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=38)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 73]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=73), [[22, s. 436]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=436), [[22, s. 437]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=437), [[22, s. 438]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=438), [[22, s. 439]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=439), [[22, s. 440]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=440), [[22, s. 450]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=450), [[22, s. 451]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=451)
- [42] SEIKO EPSON. *RX8111CE Application Manual*: [[42, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=20), [[42, s. 62]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=62), [[42, s. 63]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=63)
- [44] *7. RTC hodiny* (CourseWare): [[44]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/homeworks/07)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## 9. Watchdog

**Zadání (AI):** (a) IWDG kolem 5 s, najdi i nejhorší případ. (b) WWDG z PCLK1 = 42 MHz, dělička 8, smí se obnovit nejdřív po polovině periody.

> **⚡ Rychlá odpověď**
>
> 1. **IWDG:** dělička 64 → 500 Hz, **RLR = 2499** pro 5 s; kvůli rozptylu LSI 3,4 až 9,4 s, krmit častěji než po 3,4 s *[vlastní výpočet podle* [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63), [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81)*]*.
> 2. Postup: `0x5555` → `PR`, `RLR` → `0xAAAA` → `0xCCCC` [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63).
> 3. **WWDG:** krok 780,2 µs, start `0x7F`, okno `W = 0x5F` → obnova mezi **25,0 a 49,9 ms** *[vlastní výpočet podle* [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429)*]*.
> 4. Obnovovat z hlavní smyčky [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63), ne z ISR časovače *[vlastní úvaha]*.

**📝 Vysvětlení**

**(a)** Dělička 64: $32\,000/64 = 500$ Hz, $RLR = 5 \cdot 500 - 1 = 2499$ *[vlastní výpočet podle* [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63)*]*. LSI má podle datového listu 17 až 47 kHz [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63), skutečný čas je tedy **3,4 až 9,4 s**. Program musí krmit častěji než po 3,4 s *[vlastní výpočet podle* [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81)*]*.

```c
RCC->CSR: LSION, cekej LSIRDY
IWDG->KR = 0x5555; PR = 4 (/64); RLR = 2499; KR = 0xAAAA; KR = 0xCCCC
hlavni smycka: kdyz vsechny ulohy nahlasily zivot: KR = 0xAAAA
```

**(b)** Jeden krok trvá $4096 \cdot 8/42\,\text{MHz} = 780{,}2\ \mu s$. Z `0x7F` po `0x3F` je 64 kroků = **49,9 ms**. Okno `W = 0x5F`: obnovit se smí až po 32 krocích = **25,0 ms** *[vlastní výpočet podle* [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429)*]*.

```c
hodiny WWDG
CFR = WDGTB 3 (/8) | 0x5F
CR  = WDGA | 0x7F
obnova (v case 25,0 az 49,9 ms): CR = 0x7F
```

Watchdog se obnovuje v hlavní smyčce na jediném místě [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63). V ISR časovače ne: přerušení běží dál, i když se hlavní program zasekl *[vlastní úvaha]*.

**Zdroje k otázce**

- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
