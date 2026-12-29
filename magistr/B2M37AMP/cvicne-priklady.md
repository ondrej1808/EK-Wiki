# Cvičné praktické příklady s výpočty

> [!note] Cvičné otázky (AI)
>
> Všechny příklady na této stránce jsou **cvičné otázky (AI)**, ne zadání od vyučujících. Styl odpovídá zkoušce: zapojení, inicializace, hodnoty registrů, krátký pseudokód. Čísla jsou přepočítaná skriptem. MCU je STM32F401RE ze cvičení, pokud není uvedeno jinak. Zdroj je u každého tvrzení, seznam na konci příkladu.

**Vzorce, které se hodí mít v ruce**

- **Frekvence časovače** [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47):

$$f = \frac{f_{TIM}}{(PSC+1)(ARR+1)}$$

- **Střída PWM, mód 1** [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52):

$$D = \frac{CCR}{ARR+1}$$

- **UART s 16× převzorkováním** [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519), výsledek zaokrouhlit, dolní 4 bity jsou zlomek:

$$BRR = \frac{f_{PCLK}}{baud}$$

- **I²C, standardní režim** [[22, s. 503]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=503), [[22, s. 504]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=504), u TRISE se $f_{PCLK1}$ dosazuje v MHz:

$$CCR = \frac{f_{PCLK1}}{2 f_{SCL}}$$

$$TRISE = f_{PCLK1} \cdot 1\ \mu s + 1$$

- **Doba převodu ADC pro 12 bitů** [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222):

$$T = \frac{n_{SMP} + 12}{f_{ADC}}$$

- **IWDG** [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63):

$$T = \frac{presc \cdot (RLR+1)}{f_{LSI}}$$

- **WWDG** [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429):

$$T = \frac{4096 \cdot 2^{WDGTB} \cdot (T_{5:0}+1)}{f_{PCLK1}}$$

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

**Krok 1: PSC pro servo**

Hledám předděličku, aby jeden krok čítače trval 1 µs. Délka pulsu pak bude přímo v mikrosekundách [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55).

$$f_{CNT} = \frac{f_{TIM}}{PSC+1}$$

- $f_{CNT}$ = 1 MHz: takt čítače (1 krok = 1 µs)
- $f_{TIM}$ = 84 MHz: vstupní takt časovače
- PSC: předdělička (bez jednotky)

$$PSC = \frac{84\ \text{MHz}}{1\ \text{MHz}} - 1 = 83$$

**Výsledek: PSC = 83** *[vlastní výpočet]*.

**Krok 2: ARR pro servo**

Hledám počet kroků v jedné periodě 20 ms (50 Hz) [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53).

$$ARR = T \cdot f_{CNT} - 1$$

- $T$ = 20 ms: perioda PWM

$$ARR = 0{,}02\ \text{s} \cdot 1\,000\,000\ \text{Hz} - 1 = 19\,999$$

**Výsledek: ARR = 19 999** *[vlastní výpočet]*.

**Krok 3: CCR pro střední polohu**

Hledám počet kroků, po které je výstup v 1 [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53).

$$CCR = t_{puls} \cdot f_{CNT}$$

- $t_{puls}$ = 1,5 ms: délka pulsu

$$CCR = 0{,}0015\ \text{s} \cdot 1\,000\,000\ \text{Hz} = 1500$$

**Výsledek: střed CCR = 1500, kraje 1000 a 2000** *[vlastní výpočet]*.

**Krok 4: LED, perioda PWM**

Hledám PSC a ARR pro 20 kHz [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55).

$$(PSC+1)(ARR+1) = \frac{f_{TIM}}{f_{PWM}}$$

- $f_{PWM}$ = 20 kHz: frekvence PWM

$$\frac{84\,000\,000}{20\,000} = 4200$$

Číslo 4200 se vejde do čítače, předdělička není potřeba.

**Výsledek: PSC = 0, ARR = 4199** *[vlastní výpočet]*.

**Krok 5: LED, střída 35 %**

$$CCR = D \cdot (ARR+1)$$

- $D$ = 0,35: střída [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)

$$CCR = 0{,}35 \cdot 4200 = 1470$$

**Výsledek: CCR = 1470** *[vlastní výpočet]*.

**Krok 6: rozlišení**

Hledám, kolika bitům odpovídá 4200 různých stříd.

$$n = \log_2 (ARR+1) = \log_2 4200 = 12{,}04$$

**Výsledek: asi 12 bitů** *[vlastní výpočet]*. Vyšší frekvence PWM znamená menší ARR a hrubší střídu [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37).

Obě úlohy potřebují různou periodu, proto musí být na **různých časovačích**: jeden časovač má pro všechny kanály společné ARR *[vlastní úvaha]*.

**Program pro servo**

```c
init():
    // 1. hodiny a pin
    zapni hodiny GPIOC, TIM3
    // nejdriv cislo funkce
    PC6: AFR = AF2
    PC6: MODER = AF      // pak prepni pin

    // 2. perioda 20 ms, puls 1,5 ms
    TIM3: PSC = 83       // krok 1 us
    TIM3: ARR = 19999    // 20 000 kroku
    TIM3: CCR1 = 1500    // stredni poloha

    // 3. rezim PWM 1 s preloadem
    CCMR1: OC1M = 110    // PWM 1
    // CCR se meni v update
    CCMR1: OC1PE = 1
    CR1: ARPE = 1        // ARR take
    // nacti PSC a ARR hned
    EGR = UG

    // 4. spust vystup a citac
    CCER: CC1E = 1
    CR1: CEN = 1

// st = 0 az 180 stupnu -> puls 1 az 2 ms
uhel(st):
    TIM3: CCR1 = 1000 + st * 1000 / 180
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

**Krok 1: BRR pro 9600 Bd z 16 MHz**

BRR říká, kolik taktů periferie trvá jeden bit [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519).

$$BRR = \frac{f_{PCLK}}{baud}$$

- $f_{PCLK}$ = 16 MHz: takt sběrnice, na které je USART
- $baud$ = 9600 Bd: počet bitů za sekundu

$$BRR = \frac{16\,000\,000}{9600} = 1666{,}67 \approx 1667$$

**Výsledek: BRR = 1667 = `0x683`** *[vlastní výpočet]*.

**Krok 2: chyba rychlosti**

Zaokrouhlením se rychlost trochu změní. Dosadím zpátky:

$$baud_{skut} = \frac{16\,000\,000}{1667} = 9598{,}1\ \text{Bd}$$

$$\delta = \frac{9598{,}1 - 9600}{9600} = -0{,}02\ \%$$

**Výsledek: chyba −0,02 %, přenos bude fungovat** *[vlastní výpočet]*.

**Krok 3: totéž pro 115 200 Bd z 42 MHz**

$$BRR = \frac{42\,000\,000}{115\,200} = 364{,}58 \approx 365$$

$$baud_{skut} = \frac{42\,000\,000}{365} = 115\,068\ \text{Bd}$$

$$\delta = \frac{115\,068 - 115\,200}{115\,200} = -0{,}11\ \%$$

**Výsledek: BRR = 365 = `0x16D`, chyba −0,11 %** *[vlastní výpočet]*.

**Krok 4: kolik dat se přenese**

Rámec 8N1 má 10 bitů, z toho 8 datových [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40).

$$\frac{9600\ \text{bit/s}}{10\ \text{bit/bajt}} = 960\ \text{bajtů/s}$$

**Výsledek: 960 bajtů za sekundu** *[vlastní výpočet]*.

**Zapojení:** TX → DI, RX ← RO, jeden GPIO → DE a `/RE` spojené dohromady, A/B kroucený pár, 120 Ω na obou koncích [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).

**Program**

```c
posli(buf, n):
    // 1. prepni budic na vysilani
    DE = 1

    // 2. posli vsechny bajty
    pro kazdy bajt:
        cekej na TXE = 1   // DR je prazdny
        DR = bajt

    // 3. pockej na konec stop bitu
    cekej na TC = 1

    // 4. uvolni sbernici, zase prijimej
    DE = 0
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

**Krok 1: CCR (rychlost sběrnice)**

CCR je délka poloviny periody SCL v taktech PCLK1 [[22, s. 503]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=503).

$$CCR = \frac{f_{PCLK1}}{2 f_{SCL}}$$

- $f_{PCLK1}$ = 42 MHz: takt periferie I²C
- $f_{SCL}$ = 100 kHz: rychlost sběrnice
- 2: perioda má dvě poloviny, SCL v 1 a v 0

$$CCR = \frac{42\,000\,000}{2 \cdot 100\,000} = 210$$

**Výsledek: CCR = 210** *[vlastní výpočet]*.

**Krok 2: TRISE (nejdelší náběžná hrana)**

TRISE je počet taktů, které se vejdou do nejdelší povolené hrany, plus jedna [[22, s. 504]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=504).

$$TRISE = t_{r,max} \cdot f_{PCLK1} + 1$$

- $t_{r,max}$ = 1 µs: nejdelší hrana při 100 kHz

$$TRISE = 1\ \mu s \cdot 42\ \text{MHz} + 1 = 43$$

**Výsledek: TRISE = 43** *[vlastní výpočet]*. Do `CR2.FREQ` se zapíše $f_{PCLK1}$ v MHz, tedy 42.

**Adresa:** 7 bitů `1010 A2 A1 A0` = `0x50`, na sběrnici tedy `0xA0` pro zápis a `0xA1` pro čtení [[24, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=4). Následují **dva** bajty adresy v paměti (32 768 B = 15 bitů) [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6).

**Program**

```c
zapis(adr, d):
    WP = 0               // povol zapis
    // po kazdem bajtu cekej na ACK
    START
    posli 0xA0           // cip 0x50, zapis
    posli adr >> 8       // adresa: horni bajt
    posli adr & 0xFF     // adresa: dolni bajt
    posli d              // data
    STOP
    // cip uvnitr zapisuje max. 5 ms
    opakuj START, 0xA0, dokud neprijde ACK
    WP = 1               // zakaz zapis

cti(adr):
    // 1. "prazdny zapis" nastavi adresu
    START
    posli 0xA0
    posli adr >> 8
    posli adr & 0xFF
    // 2. opakovany START prepne na cteni
    START
    posli 0xA1           // cip 0x50, cteni
    prijmi bajt
    NACK                 // dal uz nectu
    STOP
```

> [!warning] Chytáky z datového listu
>
> - Stránka má **64 B**. Delší zápis se přetočí na začátek téže stránky a přepíše data [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6).
> - Zápis stránky při 400 kHz trvá asi 1,5 ms na sběrnici a až 5 ms v čipu [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3). Paměť má 512 stránek [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6):
>   - po stránkách: $512 \cdot 6{,}5\ \text{ms} = 3{,}3$ s
>   - po bajtech: $32\,768 \cdot 5\ \text{ms} = 164$ s jen na čekání *[vlastní výpočet]*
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

**Program pro 8 LED**

```c
init():
    // 1. hodiny a piny
    zapni hodiny GPIOA, GPIOB, SPI1
    PA5, PA7 = AF5       // SCK, MOSI
    PB6 = vystup, 0      // STCP

    // 2. SPI1: master, mod 0, 8 bitu
    SPI1: MSTR = 1, CPOL = 0, CPHA = 0
    SPI1: BR = 010       // delicka 8
    SPI1: SSM = 1, SSI = 1 // CS ridim sam
    SPI1: SPE = 1        // zapni

led(x):
    // 1. posli bajt
    cekej na TXE = 1
    DR = x
    // 2. pockej, az je cely venku
    cekej na TXE = 1
    cekej na BSY = 0
    // 3. pulz STCP prepise vystupy naraz
    PB6 = 1
    PB6 = 0
```

Bez hardwarového SPI se bity posunou ručně *[vlastní návrh]*:

```c
pro i = 7 az 0:          // MSB prvni
    DS = (x >> i) & 1    // priprav bit
    SHCP = 1             // hrana ho posune
    SHCP = 0
STCP = 1                 // prepis na vystupy
STCP = 0
```

Pro 16 LED zapoj Q7S prvního na DS druhého a pošli 2 bajty (první dojde do vzdálenějšího) [[7, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18), [[21, s. 1]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=1). SPI1 je na PA5 a PA7 jako AF5 [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45).

**Čtení 25LC256** (instrukce READ = `0x03`, WREN = `0x06`, WRITE = `0x02`, RDSR = `0x05`) *[mimo podklady předmětu]*:

```c
cti(adr):
    CS = 0
    spi(0x03)            // READ
    spi(adr >> 8)        // adresa: horni bajt
    spi(adr & 0xFF)      // adresa: dolni bajt
    d = spi(0xFF)        // hodiny pro prijem
    CS = 1

zapis(adr, d):
    // 1. povoleni zapisu, vlastni ramec
    CS = 0
    spi(0x06)            // WREN
    CS = 1
    // 2. vlastni zapis
    CS = 0
    spi(0x02)            // WRITE
    spi(adr >> 8)
    spi(adr & 0xFF)
    spi(d)
    CS = 1
    // 3. cekej na konec zapisu v cipu
    cti RDSR (0x05), dokud WIP = 1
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

![Řetěz časovač, ADC, DMA a buffer rozdělený na dvě poloviny](magistr/B2M37AMP/img/cv-adc-dma.svg)

*Vlastní obrázek podle* [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61)*.*

**Krok 1: nastavení časovače TIM2**

Hledám PSC a ARR, aby časovač spouštěl ADC přesně 10 000× za sekundu [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60).

$$f_s = \frac{f_{TIM}}{(PSC+1)(ARR+1)}$$

- $f_s$ = 10 kHz: vzorkovací frekvence
- $f_{TIM}$ = 84 MHz: takt časovače
- PSC, ARR: předdělička a konec čítání (bez jednotky)

Z toho vyjádřím počet taktů na jeden vzorek:

$$(PSC+1)(ARR+1) = \frac{84\,000\,000}{10\,000} = 8400$$

Číslo 8400 se vejde do čítače, předdělička není potřeba *[vlastní úvaha]*.

**Výsledek: PSC = 0, ARR = 8399** *[vlastní výpočet]*.

**Krok 2: stihne ADC převod?**

Převod musí skončit dřív, než přijde další vzorek [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49).

$$T_{ADC} = \frac{n_{SMP} + 12}{f_{ADC}}$$

- $T_{ADC}$: doba jednoho převodu (µs)
- $n_{SMP}$ = 84 taktů: doba vzorkování [[22, s. 234]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=234)
- 12 taktů: vlastní převod na 12 bitů
- $f_{ADC}$ = 84 MHz / 4 = 21 MHz: takt ADC [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60)

$$T_{ADC} = \frac{84 + 12}{21\ \text{MHz}} = 4{,}57\ \mu s$$

Mezi vzorky je $1/f_s$ = 100 µs.

**Výsledek: 4,57 µs < 100 µs, převod se stihne** *[vlastní výpočet]*.

**Krok 3: kolik času má procesor na polovinu bufferu?**

DMA hlásí HT po první a TC po druhé polovině. Než naplní jednu, musí být druhá zpracovaná [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61).

$$T_{pul} = \frac{N/2}{f_s}$$

- $T_{pul}$: doba plnění poloviny bufferu (ms)
- $N$ = 1024: počet vzorků v bufferu

$$T_{pul} = \frac{512}{10\,000\ \text{Hz}} = 51{,}2\ \text{ms}$$

**Výsledek: na zpracování 512 vzorků je nejvýš 51,2 ms** *[vlastní výpočet]*.

**Krok 4: rozlišení FFT**

Hledám, jak daleko od sebe leží dvě sousední čáry spektra [[1, s. 206]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211).

$$\Delta f = \frac{f_s}{N}$$

- $\Delta f$: rozestup čar spektra (Hz)

$$\Delta f = \frac{10\,000\ \text{Hz}}{1024} = 9{,}77\ \text{Hz}$$

**Výsledek: Δf = 9,77 Hz** *[vlastní výpočet]*. Platí pro FFT ze všech 1024 vzorků. Z jedné poloviny (512) by vyšlo 19,5 Hz *[vlastní výpočet]*.

**Program**

```c
init():
    // 1. pin: analogovy vstup
    PA6 = analog

    // 2. casovac: 10 kHz, zatim stoji
    TIM2: PSC = 0, ARR = 8399
    TIM2: CR2.MMS = 010  // preteceni -> TRGO

    // 3. DMA: z ADC do buf, porad dokola
    DMA2 Stream0, kanal 0:
        PAR  = &ADC1->DR     // odkud
        M0AR = buf           // kam
        NDTR = 1024          // kolik vzorku
        MSIZE = PSIZE = 16 b // sirka vzorku
        MINC = 1             // posun v RAM
        CIRC = 1             // porad dokola
        // preruseni HT, TC
        HTIE = TCIE = 1
        EN = 1

    // 4. ADC: kanal 6, spousti ho TIM2
    ADC1: SQR3 = 6           // mer PA6
    // vzorkuj 84 taktu
    ADC1: SMPR2.SMP6 = 100
    ADC1.CR2:
        EXTSEL = 0110    // spousti TIM2_TRGO
        EXTEN = 01       // nabezna hrana
        DMA = 1, DDS = 1 // vysledky predej DMA
        ADON = 1         // zapni ADC

    // 5. preruseni, nakonec spust casovac
    NVIC: DMA2_Stream0
    TIM2: CEN = 1

// preruseni jen oznami hotovou polovinu
ISR DMA2_Stream0:
    HT: smaz priznak; pripraveno = &buf[0]
    TC: smaz priznak; pripraveno = &buf[512]

// vypocet bezi v hlavni smycce
main:
    kdyz pripraveno != 0:
        p = pripraveno
        pripraveno = 0   // smaz pred vypoctem
        zpracuj 512 vzorku od p
```

Proměnná `pripraveno` musí být `volatile`, protože ji mění přerušení a čte hlavní smyčka *[vlastní úvaha]*.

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

**Výpočet 20 ms na TIM3** [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55):

$$T = \frac{(PSC+1)(ARR+1)}{f_{TIM}}$$

- $f_{TIM}$ = 16 MHz: takt časovače
- PSC = 15 999: krok čítače 1 ms
- ARR = 19: 20 kroků

$$T = \frac{16\,000 \cdot 20}{16\,000\,000\ \text{Hz}} = 20\ \text{ms}$$

**Program**

```c
init():
    // 1. hodiny a piny
    zapni hodiny GPIOA, GPIOB, SYSCFG, TIM3
    PA5 = vystup
    PB5 = vstup, pull-up

    // 2. EXTI linka 5 z portu B
    EXTICR[1] bity 7:4 = 0001
    FTSR bit 5 = 1       // sestupna hrana
    IMR bit 5 = 1        // povol linku

    // 3. TIM3: jednou 20 ms
    PSC = 15999, ARR = 19
    OPM = 1              // jeden pulz
    EGR = UG             // nacti PSC, ARR
    smaz UIF             // nastavil ho UG
    UIE = 1              // povol preruseni

    // 4. povol obe preruseni
    NVIC: EXTI9_5, TIM3

// prvni hrana: spust cekani 20 ms
ISR EXTI9_5:
    PR = 1 << 5          // maze se zapisem 1
    IMR bit 5 = 0        // zakmity ignoruj
    TIM3: CNT = 0, CEN = 1

// po 20 ms: je stisk skutecny?
ISR TIM3:
    SR = ~UIF            // maze se zapisem 0
    kdyz PB5 == 0:       // stale stisknuto
        prepni PA5
    PR = 1 << 5          // smaz stare hrany
    IMR bit 5 = 1        // znovu povol
```

> [!warning] Chytáky
>
> Bez hodin `SYSCFG` se EXTICR nezapíše [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41) a vše poběží z portu A. `UG` nastaví `UIF` [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56), [[22, s. 360]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=360), proto se příznak musí smazat **před** povolením `UIE`, jinak přijde falešné přerušení *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=56)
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

**Krok 1: ARR (délka bitu)**

Hledám počet kroků čítače v jednom bitu [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55).

$$ARR = T_{bit} \cdot f_{CNT} - 1$$

- $T_{bit}$ = 1,25 µs: délka jednoho bitu [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)
- $f_{CNT}$ = 16 MHz: takt čítače, jeden krok trvá 62,5 ns

$$ARR = 1{,}25\ \mu s \cdot 16\ \text{MHz} - 1 = 19$$

**Výsledek: ARR = 19** *[vlastní výpočet]*.

**Krok 2: CCR (jak dlouho je výstup v 1)**

Bit 0 a bit 1 se liší jen délkou úrovně 1. Zkusím počet kroků a ověřím čas podle datového listu [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3).

$$t_H = \frac{CCR}{f_{CNT}}$$

Bit 0, CCR = 5:

$$t_{0H} = \frac{5}{16\ \text{MHz}} = 312{,}5\ \text{ns}$$

Bit 1, CCR = 14:

$$t_{1H} = \frac{14}{16\ \text{MHz}} = 875\ \text{ns}$$

**Výsledek: CCR = 5 pro bit 0 (meze 220–380 ns) a CCR = 14 pro bit 1 (od 750 ns)** *[vlastní výpočet]*.

![Bity WS2812 při ARR 19](magistr/B2M37AMP/img/ws2812-bity.svg)

*Vlastní obrázek podle časů z datového listu* [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3)*.*

**Krok 3: kontrola úrovně 0**

Zbytek bitu je výstup v nule [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3).

$$t_{0L} = 1250 - 312{,}5 = 937{,}5\ \text{ns}$$

$$t_{1L} = 1250 - 875 = 375\ \text{ns}$$

**Výsledek: obojí je v mezích (750–1600 ns a 220–420 ns)** *[vlastní výpočet]*.

**Krok 4: doba přenosu 24 LED**

$$t = n_{LED} \cdot 24 \cdot T_{bit}$$

- $n_{LED}$ = 24: počet LED
- 24: bitů na jednu LED (3 barvy po 8 bitech) [[41, s. 4]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=4)

$$t = 24 \cdot 24 \cdot 1{,}25\ \mu s = 720\ \mu s$$

**Výsledek: 720 µs, s resetem 300 µs asi 1,02 ms** *[vlastní výpočet]*.

**Krok 5: kolik nul udělá reset**

Reset je nula delší než 300 µs [[41, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/ws2812b-datasheet.pdf#page=3). Pošlu periody s CCR = 0:

$$250 \cdot 1{,}25\ \mu s = 312{,}5\ \mu s$$

**Výsledek: 250 nul stačí** *[vlastní výpočet]*.

**Program**

```c
init():
    // 1. PWM na PA7
    PA7 = AF2            // TIM3_CH2
    TIM3: PSC = 0, ARR = 19
    TIM3: OC2M = PWM 1, OC2PE = 1
    TIM3: CC2E = 1

    // 2. DMA zapise pro kazdy bit CCR2
    DMA1 Stream5, kanal 5:
        M0AR = buf         // odkud
        PAR = &TIM3->CCR2  // kam
        16 bitu, MINC = 1
    TIM3: DIER.CC2DE = 1   // zadost o DMA

posli(led[], n):
    // 1. kazdy bit -> hodnota CCR
    pro kazdy bit (G, R, B; MSB prvni):
        buf[k++] = bit ? 14 : 5
    // 2. reset: 250 period v nule
    pridej 250 nul
    // 3. spust a po konci zastav
    NDTR = k
    spust DMA, CEN = 1
    po TC: CEN = 0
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

**(a), krok 1: děličky pro 1 Hz**

RTC má dvě děličky za sebou, asynchronní a synchronní [[22, s. 436]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=436), [[22, s. 437]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=437).

$$f = \frac{f_{LSE}}{(PREDIV_A+1)(PREDIV_S+1)}$$

- $f_{LSE}$ = 32 768 Hz: krystal
- $PREDIV_A$ = 127: asynchronní dělička
- $PREDIV_S$ = 255: synchronní dělička

$$f = \frac{32\,768}{128 \cdot 256} = 1\ \text{Hz}$$

**Výsledek: děličky 127 a 255** *[vlastní výpočet]*.

**(a), krok 2: čas v BCD**

V BCD zabírá každá desítková číslice 4 bity, takže se čas zapíše stejnými číslicemi do hexadecimálního čísla [[22, s. 451]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=451):

$$23{:}59{:}45 \Rightarrow \texttt{0x00235945}$$

**Výsledek: `TR = 0x00235945`** *[vlastní výpočet]*.

**(a), krok 3: probuzení po 10 s**

Čítač buzení dostává 1 Hz a počítá i nulu [[22, s. 438]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=438).

$$WUTR = T \cdot f - 1$$

- $T$ = 10 s: doba mezi probuzeními

$$WUTR = 10\ \text{s} \cdot 1\ \text{Hz} - 1 = 9$$

**Výsledek: WUTR = 9** *[vlastní výpočet]*.

**Program**

```c
init():
    // 1. povol zapis do zalozni domeny
    zapni hodiny PWR
    PWR: DBP = 1

    // 2. krystal 32 768 Hz jako zdroj
    LSEON = 1, cekej na LSERDY
    RTCSEL = LSE, RTCEN = 1

    // 3. odemkni registry RTC
    WPR = 0xCA
    WPR = 0x53

    // 4. delicky a cas
    INIT = 1, cekej na INITF
    PRER = 255           // synchronni
    PRER |= 127 << 16    // asynchronni
    TR = 0x00235945      // 23:59:45
    INIT = 0             // hodiny bezi

    // 5. buzeni kazdych 10 s
    WUTE = 0, cekej na WUTWF
    WUCKSEL = 100        // z 1 Hz
    WUTR = 9
    WUTIE = 1, WUTE = 1

    // 6. preruseni pres EXTI 22
    EXTI linka 22, nabezna hrana
    NVIC: RTC_WKUP
```

**(b)** Adresa `0x32` (7 bitů), na sběrnici `0x64` zápis a `0x65` čtení [[42, s. 62]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=62). Registr `0x10` = sekundy, `0x11` = minuty, v BCD [[42, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/epson_02152021_rx8111ce_applicaiton_manual_en.pdf#page=20).

```c
// 1. nastav cislo registru
START
posli 0x64               // cip 0x32, zapis
posli 0x10               // registr sekund
// 2. precti dva bajty za sebou
START                    // opakovany
posli 0x65               // cip 0x32, cteni
s = cti, ACK             // sekundy
m = cti, NACK            // minuty, konec
STOP
// 3. BCD -> cislo: desitky * 10 + jednotky
sekundy = (s >> 4) * 10 + (s & 0x0F)
```

Příklad převodu: `0x45` má desítky 4 a jednotky 5, tedy $4 \cdot 10 + 5 = 45$ *[vlastní výpočet]*.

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

**(a), krok 1: RLR pro 5 s**

Hledám, od kolika má IWDG odčítat [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63).

$$T = \frac{presc \cdot (RLR+1)}{f_{LSI}}$$

- $T$ = 5 s: doba do resetu
- $presc$ = 64: předdělička
- $f_{LSI}$ = 32 kHz: vlastní oscilátor watchdogu

$$RLR = \frac{T \cdot f_{LSI}}{presc} - 1 = \frac{5 \cdot 32\,000}{64} - 1 = 2499$$

**Výsledek: RLR = 2499** (vejde se do 12 bitů) *[vlastní výpočet]*.

**(a), krok 2: nejhorší případ**

LSI není přesný, podle datového listu má 17 až 47 kHz [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63). Dosadím obě meze:

$$T_{min} = \frac{64 \cdot 2500}{47\,000\ \text{Hz}} = 3{,}4\ \text{s}$$

$$T_{max} = \frac{64 \cdot 2500}{17\,000\ \text{Hz}} = 9{,}4\ \text{s}$$

**Výsledek: 3,4 až 9,4 s, obnovovat častěji než po 3,4 s** *[vlastní výpočet]*.

```c
init():
    LSION = 1, cekej na LSIRDY
    KR = 0x5555          // odemkni PR a RLR
    PR = 4               // delicka 64
    RLR = 2499           // 5 s
    KR = 0xAAAA          // nacti RLR
    // spust, nejde vypnout
    KR = 0xCCCC

hlavni smycka:
    kdyz vsechny ulohy nahlasily, ze bezi:
        KR = 0xAAAA      // obnov
```

**(b), krok 1: délka jednoho kroku WWDG** [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429)

$$T_{krok} = \frac{4096 \cdot 2^{WDGTB}}{f_{PCLK1}}$$

- 4096: pevná předdělička
- $2^{WDGTB}$ = 8: nastavená dělička (WDGTB = 3)
- $f_{PCLK1}$ = 42 MHz: takt sběrnice

$$T_{krok} = \frac{4096 \cdot 8}{42\,000\,000\ \text{Hz}} = 780{,}2\ \mu s$$

**(b), krok 2: nejpozdější obnova**

Reset přijde při přechodu z `0x40` na `0x3F`. Od `0x7F` je to 64 kroků.

$$T_{max} = 64 \cdot 780{,}2\ \mu s = 49{,}9\ \text{ms}$$

**(b), krok 3: nejdřívější obnova**

Obnovit se smí, až čítač klesne na hodnotu okna `W = 0x5F`. Od `0x7F` je to 32 kroků.

$$T_{min} = 32 \cdot 780{,}2\ \mu s = 25{,}0\ \text{ms}$$

**Výsledek: obnova jen mezi 25,0 a 49,9 ms** *[vlastní výpočet]*.

```c
init():
    zapni hodiny WWDG
    CFR = (3 << 7) | 0x5F // delicka 8, okno
    CR = WDGA | 0x7F      // spust od 0x7F

// volat 25,0 az 49,9 ms po minule obnove
obnov():
    CR = WDGA | 0x7F
```

Watchdog se obnovuje v hlavní smyčce na jediném místě [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63). V ISR časovače ne: přerušení běží dál, i když se hlavní program zasekl *[vlastní úvaha]*.

**Zdroje k otázce**

- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 429]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=429)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=81)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
