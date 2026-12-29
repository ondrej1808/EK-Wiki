# Cvičení 4: Komunikační sběrnice (UART, SPI, $\text{I}^2\text{C}$) a EEPROM

## [Test 2026 – Var. B] Popište signály rozhraní $\text{I}^2\text{C}$ (1 b)

Synchronní, poloduplexní, 2vodičová on-board sběrnice (+ `GND`) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20):
- **`SDA` (Serial Data):** Obousměrný datový vodič (7/10bitové adresy, R/W, data, `ACK`/`NACK`, `START`/`STOP`) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).
- **`SCL` (Serial Clock):** Hodiny generované masterem (pomalý slave může podržet v 0 – *clock stretching*) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25).

Oba vodiče jsou **open-drain** s externími **pull-up** rezistory $\rightarrow$ **wired-AND** (0 dominantní, 1 recesivní) $\rightarrow$ nedestruktivní arbitráž více masterů a *clock stretching* [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## [Test 2026 – Var. A] Vodiče (dráty) rozhraní UART (1 b)

Asynchronní rozhraní bod-bod **bez vodiče hodin** (shodný *baud rate*, start/stop bit) [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40):
- **Minimálně 3 vodiče:** `TX` (`TxD`), `RX` (`RxD`) – zapojené **kříženě** ($\texttt{TX}_A \rightarrow \texttt{RX}_B$, $\texttt{RX}_A \leftarrow \texttt{TX}_B$) – a společná zem `GND` [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40).
- **Volitelně (HW flow control):** `RTS` a `CTS` (rovněž kříženě) [[22, s. 508]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=508), [[22, s. 544]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=544).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 508]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=508), [[22, s. 544]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=544)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Procvičovací otázky – Lab 04

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Srovnejte sběrnice SPI a $\text{I}^2\text{C}$
- **SPI:** 4 vodiče (`SCK`, `MOSI`, `MISO`, `CS` + další `CS` pro každé zařízení), bez adres v protokolu, *full-duplex*, desítky MHz, bez `ACK` [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29).
- **$\text{I}^2\text{C}$:** 2 sdílené vodiče (`SDA`, `SCL`), 7/10bitové adresy, *half-duplex*, 100 kHz–3,4 MHz, potvrzení `ACK` po každém bajtu, multi-master [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč se u RS-485 / CAN používá diferenciální přenos a zakončovací odpory $120\,\Omega$?
Diferenciální pár (rozdíl napětí dvou vodičů) potlačuje soufázové rušení, protože to působí na oba vodiče stejně [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47). Zakončovací odpory rovné charakteristické impedanci vedení ($120\,\Omega$) na obou koncích brání odrazům signálu [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Výpočet `USART_BRR` a neblokující příjem přes kruhový buffer (FIFO)
**Krok 1: dělič USARTDIV** [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519)

$$USARTDIV = \frac{f_{PCLK}}{16 \cdot baud}$$

- $f_{PCLK}$ = 16 MHz: takt periferie
- 16: vzorků na jeden bit (oversampling)
- $baud$ = 115 200 Bd: přenosová rychlost

$$USARTDIV = \frac{16\,000\,000}{16 \cdot 115\,200} = 8{,}6806$$

**Krok 2: celá část a zlomek**

- celá část (mantisa): $8$ → `0x8`
- zlomek v šestnáctinách: $0{,}6806 \cdot 16 = 10{,}9 \approx 11$ → `0xB`

**Krok 3: složení registru**

Zlomek je v dolních 4 bitech, mantisa nad ním.

**Výsledek: BRR = `0x008B`** *[vlastní výpočet]*.

```c
// mocnina 2 -> rychle modulo maskou (FIFO_SIZE
// - 1)
#define FIFO_SIZE 64
volatile uint8_t rx_buf[FIFO_SIZE];
volatile uint8_t rx_head = 0, rx_tail = 0;

void USART2_IRQHandler(void) {
    if (USART2->SR & USART_SR_RXNE) {
        // ctenim DR se maze RXNE
        uint8_t byte = (uint8_t)USART2->DR;
        uint8_t next = rx_head + 1u;
        next &= FIFO_SIZE - 1u;
        // kontrola preteceni FIFO
        if (next != rx_tail) {
            rx_buf[rx_head] = byte;
            rx_head = next;
        }
    }
}
```

Hodnota BRR je *[vlastní výpočet podle* [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519)*]*. Čtení `DR` maže `RXNE` [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549), kruhový buffer s jedním producentem a jedním konzumentem podle [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 519]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=519), [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
