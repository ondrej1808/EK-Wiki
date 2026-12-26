# Cvičné praktické příklady s výpočty

> [!note] Cvičné otázky (AI)
>
> Všechny příklady na této stránce jsou **cvičné otázky (AI)**, ne zadání od vyučujících. Styl odpovídá zkoušce: zapojení, inicializace, hodnoty registrů, krátký pseudokód. Čísla jsou přepočítaná skriptem. MCU je STM32F401RE ze cvičení, pokud není uvedeno jinak.

**Vzorce, které se hodí mít v ruce**

| Co | Vztah | Zdroj |
|---|---|---|
| perioda časovače | $f = \dfrac{f_{TIM}}{(PSC+1)(ARR+1)}$ | [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55) |
| střída PWM mód 1 | $D = \dfrac{CCR}{ARR+1}$ | [Skripta, str. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57) |
| UART (16× převzorkování) | $BRR = f_{PCLK}/baud$ (zaokrouhlit, dolní 4 bity = zlomek) | [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) |
| I²C standard | $CCR = \dfrac{f_{PCLK1}}{2 f_{SCL}}$, $TRISE = f_{PCLK1}[\text{MHz}] \cdot 1 + 1$ | mimo přednášky: RM0368, s. 503–504 |
| ADC převod | $T = (n_{SMP} + 12)/f_{ADC}$ pro 12 bitů | [Prezentace 5, s. 49](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49) |
| IWDG | $T = \dfrac{presc \cdot (RLR+1)}{f_{LSI}}$ | [Prezentace 10, s. 63](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63) |
| WWDG | $T = \dfrac{4096 \cdot 2^{WDGTB} \cdot (T[5{:}0]+1)}{f_{PCLK1}}$ | [Prezentace 10, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62) (takt), mimo přednášky: RM0368, s. 429 |

> [!important] Takt časovače
>
> Když je předdělička APB jiná než 1, běží časovač na **dvojnásobku** PCLK. F401 při 84 MHz: PCLK1 = 42 MHz, ale TIM2–TIM5 mají 84 MHz ([Skripta, str. 55](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60)).

---

## 1. Servo a stmívání LED (PWM, PSC a ARR)

**Zadání:** $f_{TIM}$ = 84 MHz. (a) servo na PC6 (TIM3_CH1, AF2): 50 Hz, puls 1 až 2 ms, střed 1,5 ms. (b) LED na PB0 přes PWM 20 kHz se střídou 35 %, jaké je rozlišení?

> **⚡ Rychlá odpověď**
>
> 1. **Servo:** krok 1 µs → PSC = 83; perioda 20 ms → ARR = 19 999; střed CCR = 1500 (krajní polohy 1000 a 2000).
> 2. **LED:** $84\,000\,000/20\,000 = 4200$ → PSC = 0, ARR = 4199, CCR = 1470; rozlišení asi 12 bitů.
> 3. **Různé časovače**, protože perioda (ARR) je společná pro všechny kanály.
> 4. **Init:** hodiny → pin na AF2 → PSC, ARR, CCR → PWM mód 1 s preloadem → `UG` → `CC1E` → `CEN`.

**📝 Vysvětlení**

**Řešení (a).** Zvolím krok čítače 1 µs: $PSC = 84 - 1 = 83$. Perioda 20 ms = 20 000 kroků, $ARR = 19\,999$. Střed: $CCR = 1500$, krajní polohy 1000 a 2000.

**Řešení (b).** $84\,000\,000/20\,000 = 4200$, tedy $PSC = 0$, $ARR = 4199$, $CCR = 0{,}35 \cdot 4200 = 1470$. Rozlišení $\log_2 4200 \approx 12$ bitů. Vyšší frekvence PWM znamená menší ARR a hrubší střídu. Obě úlohy potřebují různou periodu, proto musí být na **různých časovačích** (jeden časovač má pro všechny kanály společné ARR).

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

Servo se napájí z vlastních 5 V, zemi má společnou s MCU.

*Zdroj vzorců:* [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55) · [Skripta, str. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57) · [Prezentace 2, s. 53](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=53) (servo 1–2 ms)

---

## 2. UART a RS-485 (BRR a řízení směru)

**Zadání:** spočti BRR pro (a) 9600 Bd z 16 MHz, (b) 115 200 Bd z 42 MHz. Doplň budič RS-485.

> **⚡ Rychlá odpověď**
>
> 1. $BRR = f_{PCLK}/baud$: (a) 1667 = `0x683`, (b) 365 = `0x16D`.
> 2. **Zapojení:** TX → DI, RX ← RO, GPIO → DE a `/RE`, A/B s 120 Ω na obou koncích.
> 3. **Vysílání:** DE = 1 → bajty po `TXE` → počkat na **`TC`** → DE = 0.

**📝 Vysvětlení**

| | $f_{PCLK}/baud$ | BRR | skutečně | chyba |
|---|---|---|---|---|
| (a) | 1666,67 | 1667 = `0x683` | 9598,1 Bd | −0,02 % |
| (b) | 364,58 | 365 = `0x16D` | 115 068 Bd | −0,11 % |

Rámec 8N1 má 10 bitů, takže 9600 Bd přenese 7680 bitů dat za sekundu, tedy 960 bajtů/s.

**Zapojení:** TX → DI, RX ← RO, jeden GPIO → DE a `/RE` spojené dohromady, A/B kroucený pár, 120 Ω na obou koncích.

```c
posli(buf, n):
    DE = 1                         // vysilam, prijimac vypnut
    pro kazdy bajt: cekej na TXE; DR = bajt
    cekej na TC                    // az odejde i posledni STOP bit!
    DE = 0                         // uvolni sbernici
```

> [!warning] Chyták
>
> Čeká se na **TC**, ne na TXE. TXE znamená jen prázdný datový registr, poslední bajt se teprve vysouvá a předčasné `DE = 0` by ho uřízlo.

*Zdroj vzorců:* [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) (BRR) · [Prezentace 6, s. 45](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45) (zapojení) · [Prezentace 6, s. 46](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46) (DE a TC)

---

## 3. I²C paměť EEPROM CAT24C256

**Zadání:** připoj EEPROM, zapiš bajt na adresu `0x1234` a přečti ho zpět. PCLK1 = 42 MHz, 100 kHz.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** SDA a SCL s pull-upy, adresa čipu `0x50` (zápis `0xA0`, čtení `0xA1`).
> 2. **Registry:** CCR = 210, TRISE = 43, FREQ = 42.
> 3. **Zápis:** START, `0xA0`, dva bajty adresy, data, STOP, pak čekat na ACK (max. 5 ms).
> 4. **Čtení:** START, `0xA0`, dva bajty adresy, opakovaný START, `0xA1`, bajt, **NACK**, STOP.

**📝 Vysvětlení**

![EEPROM CAT24C256 na sběrnici I2C s pull-up rezistory](magistr/B2M37AMP/img/cv-i2c-eeprom.svg)

*Vlastní zapojení podle datového listu CAT24C256 (onsemi; adresa čipu s. 5), mimo přednášky. Pull-upy na sběrnici I²C:* [Skripta, str. 121](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126) · [Prezentace 6, s. 20](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20)

**Výpočet:** $CCR = 42\,000\,000/(2 \cdot 100\,000) = 210$, $TRISE = 42 + 1 = 43$, `CR2.FREQ = 42`.

**Adresa:** 7 bitů `1010 A2 A1 A0` = `0x50`, na sběrnici tedy `0xA0` pro zápis a `0xA1` pro čtení. Následují **dva** bajty adresy v paměti (32 768 B = 15 bitů).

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
> - Stránka má **64 B**. Delší zápis se přetočí na začátek téže stránky a přepíše data.
> - Zápis stránky při 400 kHz trvá asi 1,5 ms na sběrnici + až 5 ms v čipu. Celá paměť (512 stránek) tedy asi 3,3 s, po jednotlivých bajtech přes 160 s jen na čekání.
> - Poslední čtený bajt se potvrzuje **NACK**.

*Zdroj vzorců:* CCR a TRISE mimo přednášky: RM0368, s. 503–504 · [cw, cvičení 4](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/04)

---

## 4. SPI: 74HC595 a sériová paměť

**Zadání:** rozsviť 8 LED přes 74HC595 pomocí hardwarového SPI1. Pak naznač čtení sériové paměti 25LC256.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** MOSI → DS, SCK → SHCP, GPIO → STCP.
> 2. **SPI:** master, mód 0, 8 bitů, MSB první.
> 3. **Zápis LED:** `DR` = data → čekat `TXE` a `BSY` = 0 → pulz STCP přepíše výstupy naráz.
> 4. **25LC256:** čtení CS = 0, `0x03`, adresa (2 B), data, CS = 1; před zápisem samostatný rámec WREN `0x06`.

**📝 Vysvětlení**

![Řízení osmi LED přes posuvný registr 74HC595 z SPI](magistr/B2M37AMP/img/cv-spi-595.svg)

*Vlastní zapojení podle datového listu SN74HC595 (TI), který je na* [cw, cvičení 2](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/02)*. Posuvný registr na SPI a zápis hranou:* [Prezentace 6, s. 18](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18)

595 má dva registry: **posuvný** (hodiny SHCP) a **výstupní** (hodiny STCP). Během posouvání se výstupy nemění, přepíší se naráz hranou STCP. Data bere na náběžné hraně, to je mód 0 (CPOL = 0, CPHA = 0), MSB první, takže MSB skončí na Q7.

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

Bez SPI: `for i = 7..0 { DS = (x >> i) & 1; SHCP = 1; SHCP = 0 }`, pak puls STCP. Pro 16 LED zapoj Q7S prvního na DS druhého a pošli 2 bajty (první dojde do vzdálenějšího).

**Čtení 25LC256** (instrukce READ = `0x03`, WREN = `0x06`, WRITE = `0x02`, RDSR = `0x05`):

```c
cti(adr):  CS = 0; spi(0x03); spi(adr >> 8); spi(adr); d = spi(0xFF); CS = 1
zapis(adr,d): CS = 0; spi(0x06); CS = 1                 // WREN, samostatny ramec!
              CS = 0; spi(0x02); spi(adr >> 8); spi(adr); spi(d); CS = 1
              cekej, dokud RDSR (0x05) hlasi bit WIP = 1
```

> [!warning] Mimo podklady
>
> Paměť 25LC256 v materiálech předmětu není, jde o běžný čip. U zkoušky se řiď přiloženým datovým listem.

---

## 5. ADC s časovačem a DMA

**Zadání:** vzorkuj PA6 (ADC1_IN6) přesně 10 kHz do bufferu 1024 vzorků a zpracuj ho bez ztráty dat. Jaké bude rozlišení FFT?

> **⚡ Rychlá odpověď**
>
> 1. **TIM2:** $84\,\text{MHz}/10\,\text{kHz} = 8400$ → PSC = 0, ARR = 8399, TRGO při update.
> 2. **ADC:** spouštění z TIM2_TRGO, převod 4,57 µs, výsledek přes DMA.
> 3. **DMA:** cirkulární, 1024 × 16 b, přerušení HT a TC; na polovinu bufferu je 51,2 ms.
> 4. **FFT:** $\Delta f = 10\,000/1024 = 9{,}77$ Hz.
> 5. Časovač spustit jako poslední.

**📝 Vysvětlení**

**Výpočet:** $84\,\text{MHz}/10\,\text{kHz} = 8400$, tedy TIM2: $PSC = 0$, $ARR = 8399$, TRGO při update. ADC takt 84/4 = 21 MHz, doba vzorkování 84 cyklů: $T = (84+12)/21\,\text{MHz} = 4{,}57\ \mu s$, to je hluboko pod periodou 100 µs. Přerušení HT/TC přijde každých $512/10\,000 = 51{,}2$ ms, tolik času je na zpracování poloviny. FFT z 1024 bodů: $\Delta f = 10\,000/1024 = 9{,}77$ Hz.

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

Před ADC patří dolní propust s mezní frekvencí pod 5 kHz (Nyquist).

*Zdroj vzorců:* [Prezentace 5, s. 60](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60) (TIM2 → ADC → DMA) · [Prezentace 5, s. 49](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49) (doba převodu) · [Prezentace 5, s. 61](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61) (lhůta HT/TC) · [Skripta, str. 206](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=211) (Δf)

---

## 6. Tlačítko přes EXTI s ošetřením zákmitů

**Zadání:** tlačítko mezi PB5 a GND přepíná LED na PA5. Zákmity do 10 ms, bez čekání v ISR.

> **⚡ Rychlá odpověď**
>
> 1. **Zapojení:** PB5 vstup s pull-up, stisk = sestupná hrana.
> 2. **Init:** hodiny i pro `SYSCFG`, `EXTICR` linka 5 = port B, `FTSR`, `IMR`, TIM3 jednorázově 20 ms.
> 3. **ISR EXTI:** smazat `PR`, zakázat linku, spustit TIM3.
> 4. **ISR TIM3:** smazat `UIF`; když je PB5 stále 0, přepnout LED; smazat `PR` a linku znovu povolit.

**📝 Vysvětlení**

**Zapojení:** PB5 vstup s vnitřním pull-up, sestupná hrana = stisk. EXTI linka 5 sdílí vektor `EXTI9_5`.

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
> Bez hodin `SYSCFG` se EXTICR nezapíše a vše poběží z portu A. `UG` nastaví `UIF`, proto se příznak musí smazat **před** povolením `UIE`, jinak přijde falešné přerušení.

*Zdroj vzorců:* [Skripta, str. 48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53) (EXTI) · [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55) (časovač)

---

## 7. LED WS2812 časovačem a DMA

**Zadání:** WS2812B na PA7 (TIM3_CH2, AF2), takt čítače 16 MHz. Urči ARR a CCR a dobu přenosu 24 LED.

> **⚡ Rychlá odpověď**
>
> 1. Bit 1,25 µs při 16 MHz → **ARR = 19**, bit 0: **CCR = 5** (312,5 ns), bit 1: **CCR = 14** (875 ns).
> 2. 24 LED × 24 bitů × 1,25 µs = **720 µs**, s resetem asi 1,02 ms.
> 3. PWM na TIM3_CH2, DMA při každém bitu přepisuje `CCR2`; pořadí G, R, B, MSB první.
> 4. Na konec 250 nul = reset.

**📝 Vysvětlení**

**Z datového listu:** bit má asi 1,25 µs. T0H 220–380 ns, T1H 750 ns–1,6 µs, T0L 750 ns–1,6 µs, T1L 220–420 ns, reset > 300 µs v nule. Pořadí **G, R, B**, MSB první.

$ARR = 16\,\text{MHz} \cdot 1{,}25\ \mu s - 1 = 19$, $CCR_0 = 5$ (312,5 ns), $CCR_1 = 14$ (875 ns).

![Bity WS2812 při ARR 19](magistr/B2M37AMP/img/ws2812-bity.svg)

*Mimo přednášky: časy podle datového listu WS2812B, úloha* [cw, domácí úkol 6](https://cw.fel.cvut.cz/wiki/courses/amp_mam/homeworks/06)*. Vztah pro ARR a střídu:* [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55) · [Skripta, str. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)

Kontrola spodních časů: bit 0 má v nule 937,5 ns, bit 1 má 375 ns, obojí je v mezích.

**Doba přenosu:** $24 \cdot 24 \cdot 1{,}25\ \mu s = 720\ \mu s$, s resetem asi 1,02 ms.

```c
init():
    PA7 = AF2; TIM3: PSC = 0, ARR = 19, CCMR1 OC2 = PWM1 + preload, CC2E = 1
    DMA1 Stream5 kanal 5 (TIM3_CH2): M0AR = buf, PAR = &TIM3->CCR2, 16 b, MINC; DIER: CC2DE
posli(led[], n):
    pro kazdy bit (G,R,B; MSB prvni): buf[k++] = bit ? 14 : 5
    pridej 250 nul                    // 250 * 1,25 us = 312 us v nule = reset
    NDTR = k; spust DMA, CEN = 1; po TC: CEN = 0
```

Proč DMA: při 16 MHz je na bit jen 20 taktů, softwarové přepínání by rozbilo každé přerušení. Data z 3,3 V MCU do LED napájené 5 V chtějí převodník úrovní (např. 74HCT125).

---

## 8. Hodiny reálného času

**Zadání:** (a) vnitřní RTC z krystalu 32 768 Hz, probuzení každých 10 s, nastav 23:59:45. (b) přečti sekundy a minuty z externího RX8111CE.

> **⚡ Rychlá odpověď**
>
> 1. **(a)** Děličky 127 a 255 dají z 32 768 Hz 1 Hz; čas v BCD `TR = 0x00235945`; `WUTR` = 9 pro 10 s.
> 2. Postup: `DBP` → LSE → odemknout `WPR` → `INIT` → `PRER`, `TR` → konec `INIT` → wakeup → EXTI 22.
> 3. **(b)** START, `0x64`, `0x10`, opakovaný START, `0x65`, sekundy (ACK), minuty (NACK), STOP.
> 4. Převod z BCD: $(s \gg 4)\cdot 10 + (s\ \&\ 15)$.

**📝 Vysvětlení**

**(a)** $f_{1Hz} = \frac{32\,768}{(127+1)(255+1)} = 1$ Hz, tedy asynchronní dělička 127 a synchronní 255. Čas je v **BCD**: `TR = 0x00235945`. Wakeup z 1 Hz: `WUTR = 10 − 1 = 9`.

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

**(b)** Adresa `0x32` (7 bitů), na sběrnici `0x64` zápis a `0x65` čtení. Registr `0x10` = sekundy, `0x11` = minuty, v BCD.

```c
START, 0x64, 0x10, opakovany START, 0x65, s = cti(ACK), m = cti(NACK), STOP
sekundy = (s >> 4) * 10 + (s & 0x0F)
```

Sekundy a minuty čti **jedním** přenosem, jinak může mezi nimi přeskočit minuta.

*Zdroj vzorců:* [Prezentace 10, s. 38](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=38) (probuzení RTC) · děličky 1 Hz mimo přednášky: RM0368, s. 436–437

---

## 9. Watchdog

**Zadání:** (a) IWDG kolem 5 s, najdi i nejhorší případ. (b) WWDG z PCLK1 = 42 MHz, dělička 8, smí se obnovit nejdřív po polovině periody.

> **⚡ Rychlá odpověď**
>
> 1. **IWDG:** dělička 64 → 500 Hz, **RLR = 2499** pro 5 s; kvůli rozptylu LSI 3,4 až 9,4 s, krmit častěji než po 3,4 s.
> 2. Postup: `0x5555` → `PR`, `RLR` → `0xAAAA` → `0xCCCC`.
> 3. **WWDG:** krok 780,2 µs, start `0x7F`, okno `W = 0x5F` → obnova mezi **25,0 a 49,9 ms**.
> 4. Obnovovat z hlavní smyčky, ne z ISR časovače.

**📝 Vysvětlení**

**(a)** Dělička 64: $32\,000/64 = 500$ Hz, $RLR = 5 \cdot 500 - 1 = 2499$. LSI má podle datového listu 17 až 47 kHz, skutečný čas je tedy **3,4 až 9,4 s**. Program musí krmit častěji než po 3,4 s.

```c
RCC->CSR: LSION, cekej LSIRDY
IWDG->KR = 0x5555; PR = 4 (/64); RLR = 2499; KR = 0xAAAA; KR = 0xCCCC
hlavni smycka: kdyz vsechny ulohy nahlasily zivot: KR = 0xAAAA
```

**(b)** Jeden krok trvá $4096 \cdot 8/42\,\text{MHz} = 780{,}2\ \mu s$. Z `0x7F` po `0x3F` je 64 kroků = **49,9 ms**. Okno `W = 0x5F`: obnovit se smí až po 32 krocích = **25,0 ms**.

```c
hodiny WWDG
CFR = WDGTB 3 (/8) | 0x5F
CR  = WDGA | 0x7F
obnova (v case 25,0 az 49,9 ms): CR = 0x7F
```

Watchdog se neobnovuje v ISR časovače: přerušení běží dál, i když se hlavní program zasekl.

*Zdroj vzorců:* [Prezentace 10, s. 63](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63) (IWDG) · [Prezentace 10, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62) (IWDG a WWDG) · krok a okno WWDG mimo přednášky: RM0368, s. 429–431

