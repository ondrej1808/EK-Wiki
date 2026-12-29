# Cvičení 7: DMA (Direct Memory Access) a správa bufferů

## [Test 2026 – Var. B] Co je systém DMA a k čemu jej lze využít? (1 b)

**DMA** je samostatný **sběrnicový master**, který podle deskriptoru (zdroj/cíl, inkrementy, šířka, počet, směr, režim) **autonomně přesouvá bloky dat bez účasti CPU** [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=9), [[6, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=24).

**Využití:**
- **P2M:** vzorkování ADC, příjem UART/SPI/$\text{I}^2\text{S}$ [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[6, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=23).
- **M2P:** generování signálu z LUT do DAC/PWM, odesílání po UART/SPI [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=23).
- **M2M:** rychlá kopie v paměti (na STM32F4 jen `DMA2`) [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25).
- **Cirkulární režim + HT/TC (dvojitý buffer):** CPU je vyrušeno jen 1× na blok [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=9), [[6, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=23), [[6, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=24), [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25), [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Procvičovací otázky – Lab 07

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Normální vs. cirkulární režim DMA a dvojitý buffer (*ping-pong*) s HT a TC
V normálním režimu DMA přenese `NDTR` prvků a vypne se; v cirkulárním režimu se čítač i adresa v paměti obnoví a přenos běží dál [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27). Při *Half-Transfer* (HT) zpracovává CPU první polovinu bufferu, zatímco DMA plní druhou; při *Transfer-Complete* (TC) zpracovává CPU druhou polovinu, zatímco DMA přepisuje první [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69). Oba tak pracují vždy s jinou polovinou, pokud CPU stihne lhůtu jedné poloviny [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Co je *bus matrix* a kdy vzniká *bus stall* mezi CPU a DMA?
*Bus matrix* je křížový přepínač (crossbar) propojující více masterů (CPU, DMA1, DMA2) s více slave bloky (Flash, SRAM1, SRAM2, APB most). Přistupují-li k různým slave, běží souběžně; zacílí-li na týž slave, arbitr jeden přístup pozdrží (*bus stall*) [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[6, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=28).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Konfigurace `TIM2` $\rightarrow$ `ADC1` $\rightarrow$ `DMA2` (cirkulární ping-pong)
```c
uint16_t adc_buf[256];

void dma_adc_init(void) {
    // nejprve zakazat stream
    DMA2_Stream0->CR   = 0;
    // zdroj: pevny registr ADC
    DMA2_Stream0->PAR  = (uint32_t)&ADC1->DR;
    // cil: pole v SRAM
    DMA2_Stream0->M0AR = (uint32_t)adc_buf;
    // pocet prvku
    DMA2_Stream0->NDTR = 256;
    // kanal 0 = ADC1
    DMA2_Stream0->CR   = (0u << CHSEL_Pos)
                       | DMA_PSIZE_16BIT
                       | DMA_MSIZE_16BIT
                       // inkrementovat jen
                       // pamet!
                       | DMA_MINC
                       // periferie -> pamet
                       | DMA_DIR_P2M
                       // cirkularni rezim
                       | DMA_CIRC
                       // preruseni HT a TC
                       | DMA_HTIE | DMA_TCIE
                       // spustit stream
                       | DMA_EN;
}

void DMA2_Stream0_IRQHandler(void) {
    if (DMA2->LISR & DMA_LISR_HTIF0) {
        DMA2->LIFCR = DMA_LIFCR_CHTIF0;
        // zpracuj 1. polovinu
        process_block(&adc_buf[0], 128);
    }
    if (DMA2->LISR & DMA_LISR_TCIF0) {
        DMA2->LIFCR = DMA_LIFCR_CTCIF0;
        // zpracuj 2. polovinu
        process_block(&adc_buf[128], 128);
    }
}
```

Řetěz časovač, ADC a DMA podle [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61), přiřazení ADC1 na DMA2 Stream 0, kanál 0 [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60). Kód ukazuje jen nastavení DMA, časovač a ADC se nastaví zvlášť.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=98), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27), [[6, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=28), [[6, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=60), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
