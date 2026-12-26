# Cvičení 4: Komunikační sběrnice (UART, SPI, $\text{I}^2\text{C}$) a EEPROM

## [Test 2026 – Var. B] Popište signály rozhraní $\text{I}^2\text{C}$ (1 b)

Synchronní, poloduplexní, 2vodičová on-board sběrnice (+ `GND`):
- **`SDA` (Serial Data):** Obousměrný datový vodič (7/10bitové adresy, R/W, data, `ACK`/`NACK`, `START`/`STOP`).
- **`SCL` (Serial Clock):** Hodiny generované masterem (pomalý slave může podržet v 0 – *clock stretching*).

Oba vodiče jsou **open-drain** s externími **pull-up** rezistory $\rightarrow$ **wired-AND** (0 dominantní, 1 recesivní) $\rightarrow$ nedestruktivní arbitráž více masterů a *clock stretching*.

*Zdroje:* [Prezentace 6, s. 20](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20) · [Skripta, kap. 6.2, str. 121](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126)

---

## [Test 2026 – Var. A] Vodiče (dráty) rozhraní UART (1 b)

Asynchronní rozhraní bod-bod **bez vodiče hodin** (shodný *baud rate*, start/stop bit):
- **Minimálně 3 vodiče:** `TX` (`TxD`), `RX` (`RxD`) – zapojené **kříženě** ($\texttt{TX}_A \rightarrow \texttt{RX}_B$, $\texttt{RX}_A \leftarrow \texttt{TX}_B$) – a společná zem `GND`.
- **Volitelně (HW flow control):** `RTS` a `CTS` (rovněž kříženě).

*Zdroje:* [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) · [Skripta, kap. 6.4, str. 124](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129)

---

## Procvičovací otázky – Lab 04

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Srovnejte sběrnice SPI a $\text{I}^2\text{C}$
- **SPI:** 4 vodiče (`SCK`, `MOSI`, `MISO`, `CS` + další `CS` pro každé zařízení), bez adres v protokolu, *full-duplex*, desítky MHz, bez `ACK`.
- **$\text{I}^2\text{C}$:** 2 sdílené vodiče (`SDA`, `SCL`), 7/10bitové adresy, *half-duplex*, 100 kHz–3,4 MHz, potvrzení `ACK` po každém bajtu, multi-master.

*Zdroje:* [Prezentace 6, s. 12 & 20](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12) · [Skripta, kap. 6.2, str. 120–122](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Proč se u RS-485 / CAN používá diferenciální přenos a zakončovací odpory $120\,\Omega$?
Diferenciální pár (rozdíl napětí dvou vodičů) potlačuje soufázové rušení (*common-mode*) a rozdíly zemních potenciálů. Zakončovací odpory rovné charakteristické impedanci vedení ($Z_0 \approx 120\,\Omega$) na obou koncích pohlcují energii hrany a brání odrazům signálu.

*Zdroje:* [Prezentace 6, s. 45](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [s. 47](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47) · [Skripta, kap. 6.4, str. 124–125](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Výpočet `USART_BRR` a neblokující příjem přes kruhový buffer (FIFO)
Pro $f_{\text{PCLK}} = 16\text{ MHz}$, oversampling $16\times$ a rychlost $115\,200\text{ Bd}$:

$$\text{USARTDIV} = \frac{16\,000\,000}{16 \cdot 115\,200} = 8{,}6806 \implies \text{Mantisa} = 8,\quad \text{Zlomek} = \text{round}(0{,}6806 \cdot 16) = 11 = \texttt{0xB} \implies \texttt{BRR = 0x008B}$$

```c
#define FIFO_SIZE 64 // mocnina 2 -> rychle modulo maskou (FIFO_SIZE - 1)
volatile uint8_t rx_buf[FIFO_SIZE];
volatile uint8_t rx_head = 0, rx_tail = 0;

void USART2_IRQHandler(void) {
    if (USART2->SR & USART_SR_RXNE) {
        uint8_t byte = (uint8_t)USART2->DR; // ctenim DR se maze RXNE
        uint8_t next = (rx_head + 1u) & (FIFO_SIZE - 1u);
        if (next != rx_tail) {              // kontrola preteceni FIFO
            rx_buf[rx_head] = byte;
            rx_head = next;
        }
    }
}
```

*Zdroje:* [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) · [Skripta, kap. 5.5 & 6.4, str. 112, 124](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117)
