# Skripta 5: Datový tok bez procesoru: DMA, převodníky a buffery

Otázky jsou kontrolní otázky ze skript [[1, s. 117]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=122), [[1, s. 118]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=123), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Přenos dat:** polling (100 % CPU), přerušení na vzorek (režie × frekvence), DMA (jedno přerušení na blok) [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106), [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[6, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=17).
> - **Overrun:** příjem nestíhá, vzorek se přepíše. **Underrun:** vysílač nemá data [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).
> - **Deskriptor DMA:** zdroj, cíl, inkrementy, šířka, počet, směr (P2M, M2P, M2M), režim [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108). Na F4 umí M2M jen DMA2 [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110).
> - **Cirkulární režim + HT/TC = ping-pong:** CPU zpracovává polovinu, do které DMA právě nezapisuje [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118). Lhůta na zpracování je $\frac{N/2}{f_s}$ [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).
> - **DAC:** binárně vážený nebo R-2R. Major-carry glitch (0111→1000), DNL < −1 LSB znamená nemonotónnost. Za DAC patří rekonstrukční filtr [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).
> - **DDS:** $f_{out} = \frac{\Delta\varphi}{2^N} f_s$. ([Prezentace 5, s. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44)) [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44)
> - **SAR ADC:** půlení intervalu, $n$ kroků pro $n$ bitů. $SNR = 6{,}02n + 1{,}76$ dB [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), $ENOB = \frac{SNR - 1{,}76}{6{,}02}$ [[6, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=51). Průměr $2^k$ vzorků přidá až $k/2$ bitu [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116).
> - **Nyquist:** $f_s > 2 f_{max}$, antialiasingový filtr musí být analogový před ADC. ([Prezentace 5, s. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52), [Skripta, str. 109](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)) [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52)
> - **Vlastnictví bufferu:** v každém okamžiku nejvýš jeden vlastník s právem zápisu [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118). Kruhový buffer s jedním producentem a konzumentem jde bez zámku [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117). S cache: po příjmu invalidate, před vysíláním clean [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119).

---

## 5.1 Procesor jako úzké hrdlo přenosu dat

### 1. Per-sample přerušení: 10 ksps vs. 1 Msps

> **⚡ Rychlá odpověď**
>
> Jedno přerušení stojí ≈ 40 taktů [[6, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=14). Při 168 MHz jen přesun vzorků zabere:
>
> - **1 Msps:** $10^6 \cdot 40 = 4\cdot10^7$ taktů/s ≈ **24 %** jádra [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15)
> - **10 ksps:** $10^4 \cdot 40 = 4\cdot10^5$ taktů/s ≈ **0,24 %** *[vlastní výpočet podle* [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15)*]*
>
> Řešením je DMA s jedním přerušením na blok [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

**📝 Vysvětlení**

Jedno přerušení stojí vstup (≈ 12 taktů), obsluhu (≈ 15 taktů) a výstup (≈ 10 taktů), dohromady **≈ 40 taktů** [[6, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=14). Hledám, jakou část jádra to zabere:

$$z = \frac{f_s \cdot n}{f_{CPU}}$$

- $z$: zatížení jádra (bez jednotky)
- $f_s$: počet vzorků za sekundu
- $n$ = 40: taktů na jedno přerušení
- $f_{CPU}$ = 168 MHz: takt jádra

**10 ksps:**

$$z = \frac{10^4 \cdot 40}{168 \cdot 10^6} = 0{,}24\ \%$$

Snadno zvládnutelné. Při 84 MHz je to 0,5 % *[vlastní výpočet podle* [[6, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15)*]*.

**1 Msps** [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15):

$$z = \frac{10^6 \cdot 40}{168 \cdot 10^6} = 24\ \%$$

Při 84 MHz je to 48 % *[vlastní výpočet]*, a to se ještě nic nezpracovalo. Delší obsluha nebo vyšší kadence jádro zahltí [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

Režie na vzorek je konstantní, takže zatížení roste lineárně s rychlostí [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15). Řešením je DMA, kde procesor zasáhne jen jednou za celý blok nebo jeho polovinu [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

### 2. Overrun vs. underrun

> **⚡ Rychlá odpověď**
>
> - **Overrun:** při **příjmu** (ADC, UART RX), nová data přepíšou nevyzvednutá [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).
> - **Underrun:** při **vysílání** (DAC, I2S, UART TX), periferie nemá včas další data a vznikne mezera nebo glitch [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

**📝 Vysvětlení**

- **Overrun (přetečení)** nastává u **příjmu** (periferie → paměť, ADC, UART RX). Nová data přijdou dřív, než byla stará vyzvednuta, a stará se přepíší [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106); u ADC to hlásí příznak OVR [[22, s. 225]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=225).
- **Underrun (podtečení)** nastává u **vysílání** (paměť → periferie, DAC, I2S, UART TX). Periferie potřebuje další data, ale ta nejsou připravena, takže na výstupu je mezera, opakovaný vzorek nebo glitch (např. lupnutí ve zvuku) [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

### 3. Determinismus DMA

> **⚡ Rychlá odpověď**
>
> Přenos spouští **hardwarový požadavek periferie** a provádí samostatný řadič, takže nezávisí na tom, co dělá software [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107). Regulační smyčka potřebuje konstantní $T_s$; nepravidelné vzorkování vnáší chybu.

**📝 Vysvětlení**

DMA přenos spouští **hardwarový požadavek periferie** (např. ADC nebo update časovače) a provádí ho **samostatný řadič** bez účasti jádra [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110). Časování přenosu je proto pevné a nezávislé na zatížení jádra [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), nezastaví ho ani zákaz přerušení [[6, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=65). Jediná variabilita je arbitráž na sběrnici, přístup DMA se jen nepatrně zpozdí [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109).

Pro **regulační smyčku** je to zásadní. Nepravidelné rozestupy vzorků (jitter) vnášejí šum a zkreslení [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115). Diskrétní regulátor navíc předpokládá konstantní periodu vzorkování [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106), [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[1, s. 210]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=215)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15), [[6, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=65)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 225]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=225)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 5.2 DMA: autonomní přesun dat

### 1. Periferie ↔ paměť vs. paměť ↔ paměť

> **⚡ Rychlá odpověď**
>
> - **Periferie → paměť:** zdroj pevná adresa, cíl se inkrementuje, tempo řídí požadavek periferie [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25).
> - **Paměť → paměť:** inkrementují se **obě adresy**, běží plnou rychlostí bez požadavku; na F4 jen DMA2 a ne cirkulárně [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25).

**📝 Vysvětlení**

- **Periferie → paměť** (např. ADC): zdroj je datový registr periferie s **pevnou adresou** (bez inkrementace), cíl je buffer s **inkrementací**. Přenos řídí požadavek periferie (DREQ), jeden prvek pokaždé, když je připraven [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25).
- **Paměť → periferie** (DAC, UART TX): obráceně, zdroj se inkrementuje a cíl je pevný [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25).
- **Paměť → paměť:** **obě adresy se inkrementují** [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108) a přenos běží **bez čekání na požadavek**, plnou rychlostí. U STM32F4 umí tento režim jen DMA2 a nelze ho kombinovat s cirkulárním režimem [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25), [[22, s. 174]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=174).

### 2. DMA buffer a zásobník v různých bankách SRAM

> **⚡ Rychlá odpověď**
>
> Ve stejné bance soupeří jádro a DMA o jeden slave port a jeden z nich čeká. V různých bankách (SRAM1, SRAM2) běží přístupy přes bus matrix **paralelně** [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109).

**📝 Vysvětlení**

Jádro stále přistupuje k zásobníku a DMA do bufferu. Když jsou ve **stejné bance SRAM**, soupeří o jeden slave a arbitr jednoho z nich zdrží (bus stall), obvykle DMA [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[6, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=28).

V **různých bankách** (SRAM1 a SRAM2) běží přístupy přes bus matrix **souběžně** a navzájem se nezdrží [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109). Platí pro STM32F407; F401 ze cvičení má jedinou SRAM, takže ji DMA a jádro sdílejí vždy [[6, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=29).

### 3. Half-transfer přerušení

> **⚡ Rychlá odpověď**
>
> **HT** přijde po naplnění první poloviny bufferu: CPU ji zpracuje, zatímco DMA plní druhou (ping-pong). Samotné TC nestačí, protože DMA hned po něm začne přepisovat začátek bufferu [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118).

**📝 Vysvětlení**

![Ping-pong buffer s přerušením HT a TC](magistr/B2M37AMP/img/s05-pingpong.svg)

*Vlastní obrázek podle* [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110)*.*

**Half-transfer (HT)** přerušení přijde, když DMA naplní **první polovinu** bufferu. Software ji může zpracovat, zatímco DMA plní druhou polovinu. Po **transfer-complete (TC)** se zpracuje druhá polovina, zatímco DMA (v cirkulárním režimu) znovu plní první [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118).

Samotné TC nestačí. V cirkulárním režimu DMA hned po TC začne přepisovat začátek bufferu [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108). Bez HT by software čekal na celý blok, latence by se zdvojnásobila a souběh by zmizel [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69). HT dává **dvojité bufferování** v jednom bufferu (ping-pong) a na zpracování poloviny je čas $(N/2)/f_s$ [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).

### 4. Cirkulární režim

> **⚡ Rychlá odpověď**
>
> Po posledním prvku se čítač **NDTR sám obnoví** a adresa se vrátí na začátek bufferu. DMA běží dál bez zásahu CPU, které jen zpracovává poloviny (HT/TC) [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=26).

**📝 Vysvětlení**

![Ping-pong buffer s přerušením HT a TC](magistr/B2M37AMP/img/s05-pingpong.svg)

*Vlastní obrázek podle* [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=26)*.*

V cirkulárním režimu se po přenosu posledního prvku **čítač (NDTR) automaticky znovu nastaví** na původní počet a **adresa** paměti se vrátí na **začátek bufferu**. DMA pokračuje bez zastavení a bez nutnosti, aby procesor kanál znovu konfiguroval a spouštěl [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=26).

Vznikne nekonečný kruhový buffer. Procesor jen průběžně zpracovává poloviny bufferu (HT/TC), takže datový proud běží neomezeně [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=25), [[6, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=26), [[6, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=28), [[6, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=29), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 174]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=174)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 5.3 Analogové rozhraní: DAC a generování signálu

### 1. PWM + RC filtr vs. DAC pro audio

> **⚡ Rychlá odpověď**
>
> Při 12 bitech je nosná PWM $84\text{ MHz}/4096 \approx 20{,}5$ kHz [[6, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37), tedy **na okraji zvukového pásma**, a RC filtr ji nepotlačí bez útlumu užitečného signálu. DAC převede kód přímo na úroveň [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111) a stačí rekonstrukční filtr [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112).

**📝 Vysvětlení**

U PWM je informace ve střídě a filtr musí odstranit nosnou frekvenci PWM [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57). Pro rozlišení $N$ bitů je $f_{PWM} = f_{TIM}/2^N$, např. 84 MHz / 4096 (12 b) ≈ 20,5 kHz, tedy nosná **na okraji zvukového pásma** [[6, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37).

RC filtr zanáší zpoždění a zvlnění a rozlišení je svázané s nosnou frekvencí [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111). Filtr 1. řádu má pozvolný sklon a nosnou nepotlačí, aniž by zároveň potlačil horní část zvukového pásma *[vlastní odvození]*.

**DAC** převede číslicový kód přímo na úměrné napětí s rozlišením 12 bitů [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111) při vzorkovací frekvenci až asi 1 Msps [[6, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=46). Za něj stačí rekonstrukční filtr [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112).

### 2. Binárně vážený žebřík vs. R-2R

> **⚡ Rychlá odpověď**
>
> Binárně vážený DAC potřebuje pro 12 bitů odpory v poměru 1 : 2048 s velmi přesným MSB, což se na čipu těžko vyrábí. **R-2R** vystačí se **dvěma hodnotami** se snadnou shodou a pravidelnou strukturou [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38).

**📝 Vysvětlení**

![Čtyřbitový převodník R-2R](magistr/B2M37AMP/img/s05-r2r.svg)

*Vlastní obrázek podle* [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38)*.*

**Binárně vážený** DAC potřebuje rezistory $R, 2R, 4R, \ldots, 2^{N-1}R$. Pro 12 bitů je rozptyl hodnot 1 : 2048, což nelze vyrobit dostatečně přesně [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38); váha MSB musí sedět asi na 0,05 % [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).

**R-2R** používá jen **dvě hodnoty** ($R$ a $2R$) [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111) a snadno se vyrábí [[6, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38). Shoda stejných odporů je na čipu snazší než přesný velký poměr a struktura je pravidelná *[vlastní úvaha]*.

### 3. Major-carry glitch a termometrické kódování

> **⚡ Rychlá odpověď**
>
> - **Glitch:** při `0111…1 → 1000…0` se bity nepřepnou současně a vznikne krátká špička [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).
> - **Nemonotonicita:** kvůli nepřesné váze MSB dá vyšší kód nižší výstup [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).
> - **Termometrické kódování** jen přidává stejné prvky, takže je vždy monotónní s minimálním glitchem [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).

**📝 Vysvětlení**

![Glitch při přechodu 0111 na 1000](magistr/B2M37AMP/img/s05-glitch.svg)

*Vlastní obrázek podle* [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40)*.*

**Major-carry glitch:** při přechodu kódu, kde se mění všechny bity (např. `0111…1` → `1000…0`, uprostřed rozsahu), se bity nepřepnou přesně současně. Krátce vznikne mezikód, např. `0000` nebo `1111`, a na výstupu je velký krátký špičkový puls (glitch) [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).

**Nemonotonicita:** když váha MSB nesedí na součet nižších vah, může být výstup pro kód `1000…0` **nižší** než pro `0111…1` (DNL < −1 LSB). V regulační smyčce je to závažná vada [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).

**Termometrické kódování:** kód $k$ zapne prvních $k$ stejných jednotkových prvků. Zvýšení kódu vždy jen **přidá** prvky, takže nehrozí velký glitch ani nemonotonicita. Prakticky se používá segmentovaný DAC: horní bity termometricky, zbytek binárně [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40).

### 4. Co omezuje vzorkovací frekvenci DAC

> **⚡ Rychlá odpověď**
>
> Hlavně **doba ustálení** výstupu spolu s glitchem [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), u STM32F4 ≈ 3 µs, tedy asi 1 Msps [[6, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=46). Dále přísun dat přes DMA.

**📝 Vysvětlení**

- **Doba ustálení (settling time)** výstupu v pásmu kolem cílové hodnoty [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112). U STM32F4 je ≈ 3 µs, takže asi 1 Msps [[6, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=46).
- Rychlost přísunu dat (DMA, sběrnice, časovač); chybějící vzorek hlásí příznak `DMAUDR1` [[6, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=46).
- Glitche při přepínání [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112).
- Výstupní buffer (OZ) a zátěž *[vlastní úvaha]*.

### 5. Rekonstrukční filtr a anti-aliasing

> **⚡ Rychlá odpověď**
>
> **Rekonstrukční filtr** je dolní propust za DAC: odstraní obrazy spektra kolem násobků $f_s$ a vyhladí schody [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112). **Anti-aliasing** je dolní propust před ADC [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114). Je to tatáž teorie v opačném směru.

**📝 Vysvětlení**

![Schody z DAC a průběh za filtrem](magistr/B2M37AMP/img/s05-rekonstrukce.svg)

*Vlastní obrázek podle* [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112)*.*

DAC dává **schodovitý signál** (zero-order hold). Spektrum obsahuje kromě užitečného pásma i **obrazy (images)** kolem násobků $f_s$. **Rekonstrukční filtr** (dolní propust za DAC, mezní kmitočet < $f_s/2$) obrazy odstraní a vyhladí schody. Vznikne spojitý signál [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[6, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=41).

U ADC je **anti-aliasingový filtr** (dolní propust **před** ADC) zrcadlovým protějškem [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114). Utlumí složky nad $f_s/2$, které by se jinak přeložily do užitečného pásma [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53). Oba filtry vycházejí z Nyquistova teorému, jeden na vstupu a druhý na výstupu digitálního systému.

### 6. Změna frekvence bez změny tabulky

> **⚡ Rychlá odpověď**
>
> $f_{out} = f_s/N_{tab}$: stačí změnit **periodu časovače**, který udává takt. Jemně se při pevném $f_s$ ladí metodou **DDS** [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44).

**📝 Vysvětlení**

![Tabulka, DMA, DAC a časovač](magistr/B2M37AMP/img/s05-dac-retez.svg)

*Vlastní obrázek podle* [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44)*.*

Výstupní frekvence je $f_{out} = f_s/N_{tab}$, kde $f_s$ udává časovač a $N_{tab}$ je počet vzorků v tabulce. Stačí změnit **periodu časovače** (ARR nebo PSC) a tabulka zůstane stejná [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=43), [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44). Jemnější změna s pevným $f_s$ se dělá metodou **DDS** (fázový akumulátor s krokem) [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112), [[1, s. 108]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=113), [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37), [[6, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=38), [[6, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=40), [[6, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=41), [[6, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=43), [[6, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=44), [[6, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=46), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 5.4 Analogové rozhraní: ADC

### 1. Lineární doba převodu SAR ADC

> **⚡ Rychlá odpověď**
>
> SAR hledá výsledek **půlením intervalu** od MSB a na **každý bit potřebuje jeden krok** [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114). Proto $N$ bitů = $N$ taktů, u STM32 plus doba vzorkování [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49).

**📝 Vysvětlení**

![Postupné půlení rozsahu u SAR](magistr/B2M37AMP/img/s05-sar.svg)

*Vlastní obrázek podle* [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49)*.*

SAR (successive approximation register) určuje výsledek **binárním hledáním**: v každém kroku nastaví jeden bit (od MSB), porovná napětí interního DAC se vstupem a bit ponechá nebo smaže. Na **každý bit je potřeba jeden krok**, takže doba převodu roste **lineárně** s počtem bitů [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48). U STM32: 12 bitů = 12 taktů ADC + doba vzorkování [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222).

### 2. Aliasing

> **⚡ Rychlá odpověď**
>
> Složka nad $f_s/2$ se po vzorkování jeví jako nižší frekvence $|f - k f_s|$. Její vzorky jsou **identické** se skutečným nízkým kmitočtem, takže je software nerozliší. Pomůže jen analogová dolní propust před ADC nebo vyšší $f_s$ [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52).

**📝 Vysvětlení**

![Signál 900 Hz vzorkovaný 1 kHz vypadá jako 100 Hz](magistr/B2M37AMP/img/s05-aliasing.svg)

*Vlastní obrázek podle* [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52)*.*

**Aliasing:** složka s frekvencí $f > f_s/2$ se po vzorkování jeví jako nižší frekvence $|f - k f_s|$ v základním pásmu [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52). Například při $f_s = 1~\text{kHz}$ se signál 900 Hz jeví jako 100 Hz *[vlastní výpočet]*.

Softwarově ho po vzorkování **odstranit nelze**. Vzorky aliasované složky jsou **identické** se vzorky skutečného signálu té nižší frekvence. Informace o původní frekvenci se ztratila a v datech je nelze rozlišit. Jediné řešení je analogová dolní propust **před** vzorkováním (anti-aliasing) nebo dostatečně vysoká $f_s$ [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53).

### 3. ADC z časovaného přerušení

> **⚡ Rychlá odpověď**
>
> Latence přerušení kolísá, takže vzorkování má **jitter**, a navíc zatěžuje jádro. Správně spouští ADC **hardwarově časovač (TRGO)** a data odvádí DMA [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=54).

**📝 Vysvětlení**

Spuštění ADC softwarem v ISR časovače má **jitter**: okamžik kolísá s latencí přerušení a kritickými sekcemi o desítky až stovky ns, takže vzorky nejsou ekvidistantní [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=54). Přerušení na každý vzorek navíc zatěžuje jádro [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

Místo toho se ADC spouští **hardwarově** výstupem časovače (TRGO) jako externím triggerem. Vzorkování je pak přesné bez zásahu jádra [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=54) a data se odvádějí přes **DMA** [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116).

### 4. Regular vs. injected skupina

> **⚡ Rychlá odpověď**
>
> - **Regular:** běžná sekvence až 16 kanálů, jeden `DR`, obvykle s DMA; průběžný sběr [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55).
> - **Injected:** prioritní, až 4 kanály s vlastními `JDRx`, přeruší regular; měření proudu motoru v přesném okamžiku PWM [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55).

**📝 Vysvětlení**

- **Regular:** běžná sekvence kanálů (až 16), výsledky v jednom datovém registru `DR`, obvykle přes DMA. Použití: průběžný sběr dat, monitorování, audio [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55).
- **Injected:** prioritní skupina (až 4 kanály) s vlastními registry výsledků `JDRx`. Může **přerušit** probíhající regular sekvenci a vložit se do ní (jako přerušení). Použití: časově kritická měření synchronizovaná s událostí, typicky **měření proudu motoru v přesném okamžiku PWM** (trigger z časovače) [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55).

### 5. Vysokoimpedanční zdroj a doba vzorkování

> **⚡ Rychlá odpověď**
>
> Vzorkovací kondenzátor se nabíjí s $\tau = (R_{src}+R_{ADC})\,C_{ADC}$ a na chybu pod ¼ LSB potřebuje $t_{vz} \ge \tau \ln 2^{n+2}$ (12 b: asi $9{,}7\tau$) [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57). Velký odpor zdroje proto vyžaduje delší `SMPR` [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), nebo sledovač.

**📝 Vysvětlení**

![Nabíjení vzorkovacího kondenzátoru přes odpor zdroje](magistr/B2M37AMP/img/s05-adc-vstup.svg)

*Vlastní obrázek podle* [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57)*.*

Při vzorkování se přes odpory nabíjí vzorkovací kondenzátor [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57). Jak rychle, určuje časová konstanta:

$$\tau = (R_{src}+R_{ADC})\,C_{ADC}$$

- $\tau$: časová konstanta (s)
- $R_{src}$: odpor zdroje signálu (Ω)
- $R_{ADC}$ ≈ 6 kΩ: odpor spínače uvnitř ADC [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106)
- $C_{ADC}$ ≈ 4 pF: vzorkovací kondenzátor [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106)

Kondenzátor se napětí jen přibližuje. Pro chybu pod ¼ LSB musí vzorkování trvat aspoň [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57), [[23, s. 108]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=108):

$$t_{vz} \ge \tau \ln 2^{n+2}$$

- $n$ = 12: počet bitů

$$t_{vz} \ge \tau \ln 2^{14} = 9{,}7\,\tau$$

**Příklad:** pro $R_{src}$ = 10 kΩ:

$$\tau = 16\ \text{k}\Omega \cdot 4\ \text{pF} = 64\ \text{ns}$$

$$t_{vz} \ge 9{,}7 \cdot 64\ \text{ns} = 0{,}62\ \mu s$$

Při $f_{ADC}$ = 21 MHz je to 13,0 taktu, tedy nastavit nejbližší vyšší počet *[vlastní výpočet]*.

Při **velké impedanci zdroje** musí být delší doba vzorkování (`SMPR`), jinak vznikne systematická chyba [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115). Alternativou je oddělovací zesilovač (OZ jako sledovač) nebo kondenzátor na vstupu *[mimo podklady předmětu]*.

### 6. Převzorkování

> **⚡ Rychlá odpověď**
>
> Průměrování $2^k$ vzorků přidá až $k/2$ bitu [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), tedy **každé 4× převzorkování přidá 1 bit**. Cenou je nižší výstupní rychlost; na signálu musí být šum alespoň ~1 LSB [[6, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=62).

**📝 Vysvětlení**

Průměrováním (decimací) $2^k$ vzorků získáme až $k/2$ efektivních bitů navíc [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116). **Každé 4× převzorkování tedy přidá 1 bit**, pro $n$ bitů navíc je potřeba $4^n$ vzorků, protože nekorelovaný šum klesá s odmocninou z počtu vzorků *[vlastní odvození]*. Je to výměna **rychlosti za rozlišení**, např. 12 b při 2,4 Msps → 16 b při ≈ 9,4 ksps. Podmínka: na signálu musí být šum alespoň ~1 LSB, jinak průměr vrací stále tentýž kód [[6, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=62).

### 7. Řetězec časovač → ADC → DMA → buffer

> **⚡ Rychlá odpověď**
>
> **Časovač** (TRGO určí $f_s$) → **ADC** (převod, EOC) → **DMA** (`DR` do RAM, cirkulárně) → **buffer** (zpracování po polovinách). Producent je ADC s DMA, konzument je aplikace (CPU) [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61).

**📝 Vysvětlení**

![Časovač, ADC, DMA, buffer a procesor](magistr/B2M37AMP/img/s05-adc-retez.svg)

*Vlastní obrázek podle* [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61)*.*

1. **Časovač** generuje přesné periodické **TRGO**, a tím určuje vzorkovací frekvenci [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116).
2. **ADC** na trigger provede převod a nastaví EOC, čímž vyšle požadavek na DMA [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116).
3. **DMA** přenese výsledek z `ADC->DR` do bufferu v RAM (cirkulárně, s HT/TC) [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116).
4. **Buffer** zpracovává aplikace po polovinách [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116).

**Producent** je ADC (s DMA zapisujícím do bufferu). **Konzument** je aplikace (CPU), která data z bufferu čte a zpracovává [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48), [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[6, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=52), [[6, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=53), [[6, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=54), [[6, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=55), [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57), [[6, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=61), [[6, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=62)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106), [[23, s. 108]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=108)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 5.5 Správa bufferů a vlastnictví

### 1. Proč ne zámek mezi DMA a aplikací

> **⚡ Rychlá odpověď**
>
> DMA je hardware, neumí čekat na mutex. Korektnost zajišťuje **protokol vlastnictví**: HT/TC předají polovinu bufferu CPU, které ji musí zpracovat dřív, než se tam DMA vrátí [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=65).

**📝 Vysvětlení**

DMA je **hardware**, zámky a mutexy na něj nemají vliv. Zapisuje podle čítače NDTR v taktu periferie a nezastaví ho ani zákaz přerušení [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[6, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=65).

Korektnost zajišťuje **protokol vlastnictví** (ownership). Buffer (nebo jeho polovina) patří v daném okamžiku buď DMA, nebo CPU a předání signalizují přerušení HT/TC [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118). CPU smí pracovat jen s tou částí, kterou DMA právě nepoužívá [[6, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=65), a musí ji zpracovat dřív, než se tam DMA vrátí [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).

### 2. Indexy kruhového bufferu: `volatile` nestačí

> **⚡ Rychlá odpověď**
>
> Index mění jeden kontext a čte jiný, `volatile` zajistí skutečné čtení z paměti [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117). Nestačí, protože nezaručí **pořadí** (data musí být zapsána před posunem indexu → bariéra) [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68) ani **atomicitu** [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74). Každý index smí zapisovat jen jedna strana [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117).

**📝 Vysvětlení**

Indexy `head` a `tail` mění jeden kontext (ISR, DMA) a čte druhý (hlavní smyčka). `volatile` zajistí, že překladač index pokaždé skutečně přečte z paměti a necachuje ho v registru [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117).

Samo to **nestačí**:
- **atomicita:** posun indexu je čtení–úprava–zápis a ty `volatile` nedělí [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74); zarovnaný 32bitový zápis sám atomický je *[mimo podklady předmětu]*,
- **pořadí:** data musí být zapsána **před** posunutím indexu [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68), jinak konzument přečte neplatná data. Pořadí zaručí bariéra `__DMB()`, která brání i přeuspořádání překladačem [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68),
- každý index musí **zapisovat jen jedna strana** (single-producer / single-consumer) [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68), jinak je nutná kritická sekce *[vlastní úvaha]*.

### 3. Dvojitý buffer s HT + TC

> **⚡ Rychlá odpověď**
>
> DMA plní A, po **HT** pokračuje do B a CPU čte A; po **TC** se vrátí na A a CPU čte B. Okna se nepřekryjí, pokud CPU stihne polovinu dřív, než DMA naplní druhou [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).

**📝 Vysvětlení**

![Ping-pong buffer s přerušením HT a TC](magistr/B2M37AMP/img/s05-pingpong.svg)

*Vlastní obrázek podle* [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69)*.*

Buffer je rozdělen na dvě poloviny A a B. DMA plní A, pak vyvolá **HT** a pokračuje do B. CPU po HT zpracovává A. Po **TC** DMA přeskočí zpět na A a CPU zpracovává B [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).

V každém okamžiku DMA píše do jiné poloviny, než kterou CPU čte [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118). Okna se nepřekryjí, **pokud CPU stihne zpracovat polovinu do lhůty** $(N/2)/f_s$ [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69). U STM32 lze také použít dvojitý buffer s dvěma adresami (`DBM`, `M0AR`/`M1AR`) a bitem `CT`, který říká, kterou DMA právě plní [[22, s. 176]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=176).

### 4. M7: DMA do cacheovaného bufferu, stará data

> **⚡ Rychlá odpověď**
>
> DMA zapisuje přímo do SRAM a obchází D-cache, takže CPU čte staré řádky z cache. **Náprava:** po příjmu invalidate před čtením, před vysíláním clean, nebo buffer v necacheované oblasti (MPU) [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71).

**📝 Vysvětlení**

![DMA zapíše do SRAM, procesor čte starou kopii z cache](magistr/B2M37AMP/img/s05-cache.svg)

*Vlastní obrázek podle* [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71)*.*

DMA zapisuje **přímo do SRAM** a obchází D-cache. CPU ale čte buffer přes cache, kde jsou ještě **staré řádky** z dřívějšího přístupu. Cache o změně v paměti neví, takže CPU vidí stará data (nekoherence cache) [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71).

**Náprava:**
- po dokončení DMA (příjem) a před čtením **invalidovat** cache pro oblast bufferu (`SCB_InvalidateDCache_by_Addr`) [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71); slidy ji invalidují i před spuštěním DMA, aby se změněný řádek nezapsal zpět přes nová data [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72),
- při vysílání naopak před spuštěním DMA **vyčistit (clean)** cache, aby se data zapsala do paměti, [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71)
- nebo umístit buffer do **necacheované oblasti** (MPU) [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72). Buffer musí být v paměti, kterou DMA vidí: na některých čipech na DTCM/CCM nemá přístup [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), na F407 to platí pro CCM [[6, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=29).

### 5. Zarovnání DMA bufferu na řádek cache

> **⚡ Rychlá odpověď**
>
> Clean a invalidate pracují po celých řádcích (32 B u M7). Když řádek sdílí buffer s jinou proměnnou, invalidace zahodí její změny a clean přepíše data od DMA. Buffer proto zarovnej na 32 B a velikost dej násobek 32 B [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72).

**📝 Vysvětlení**

Invalidace a clean pracují po **celých řádcích cache** (32 B u M7). Pokud buffer nezačíná nebo nekončí na hranici řádku, sdílí řádek s **jinými proměnnými** [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72).

- Invalidace celého řádku **zahodí i platné změny** sousední proměnné, které v cache ještě nebyly zapsány do paměti (ztráta dat) [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119).
- Clean řádku s bufferem naopak může **přepsat data**, která DMA mezitím zapsalo do paměti *[vlastní odvození podle* [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72)*]*.

Buffer proto musí být zarovnaný na 32 B (`__attribute__((aligned(32)))`) a jeho velikost musí být násobkem 32 B, aby žádný řádek nesdílel s ostatními daty [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119), [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 112]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=117), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[1, s. 114]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=119)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=29), [[6, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=65), [[6, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=68), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71), [[6, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=72)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 176]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=176)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
