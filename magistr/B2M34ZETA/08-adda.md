# 08 Analogové přepínače, digitální potenciometry (a převodníky)

> [!important] Co musíš umět
>
> Parametry a použití **analogového přepínače** ($R_{ON}$, svod, rozsah), princip **programovatelného zesílení**, **sample & hold** a **digitální potenciometr**. K tomu základní tabulku AD převodníků.

> **⚡ Rychlá odpověď**
>
> - **Analogový přepínač:** $R_{ON}$ (ADG72x ≈ 4 Ω, DG442 ≈ 20 Ω) [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4) tvoří dělič se zátěží → za něj vysoká impedance. Svod × odpor zdroje = offset *[vlastní úvaha]*. Signál jen v rozsahu napájení [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4).
> - **PGA:** $A=R_{celk}/R_{odbočka\to GND}$; dělič 90k/5k/4k/1k dá zisky 1, 10, 20, 100. Přepínač je v sérii se vstupem OZ bez proudu, proto na $R_{ON}$ nezáleží [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3).
> - **Sample & hold:** spínač nabije C, rozpojí se, sledovač drží [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3). Chyby: doba nabíjení $R_{ON}C$, pokles svodem, injekce náboje *[mimo podklady předmětu]*.
> - **Digitální potenciometr:** MAX5400 SPI, 256 kroků; MCP4018 I²C, 128 kroků [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6). Použití: nastavení proudu laserového budiče [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6).
> - **ADC:** $LSB=\frac{FS}{2^N}$, $SNR=6{,}02N+1{,}76$ dB, $f_s>2f_{max}$. Flash nejrychlejší, SAR střed, sigma-delta nejpřesnější a pomalý *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] ZÁHLAVA, V. *„AD/DA“*: [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4), [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6)

## Analogové přepínače

| | DG442 | ADG72x |
|---|---|---|
| Napájení (jednoduché) | 2,7–12 V | 1,8–5,5 V |
| $R_{ON}$ | ≈ 20 Ω | ≈ 4 Ω |
| Svodový proud | ≈ 1 nA | ≈ 50 pA |
| Signál | jen v rozsahu napájení | 0 až VDD |

*Tabulka podle* [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4)

Další: ADG725 = dvojitý 16kanálový multiplexor ovládaný přes SPI [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4).

- $R_{ON}$ tvoří dělič se zátěží, proto za přepínač patří vstup s **vysokou impedancí** *[vlastní úvaha]*.
- Svod × odpor zdroje = chyba offsetu. Příklad (AI): 1 nA × 100 kΩ = 0,1 mV *[vlastní výpočet]*.

### Programovatelný zesilovač (PGA)

Dělič 90k / 5k / 4k / 1k (celkem 100 kΩ) ve zpětné vazbě neinvertujícího zesilovače:

$$\begin{gathered}A=\frac{R_{celk}}{R_{odbočka\to GND}}\\[6pt] \frac{100}{100}=1,\quad\frac{100}{10}=10\\[6pt] \frac{100}{5}=20,\quad\frac{100}{1}=100\end{gathered}$$

*Vztah podle* [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3)

Přepínač je zapojený v sérii se **vstupem OZ, kudy neteče proud**, proto se $R_{ON}$ neuplatní a přesnost určují jen odpory [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3).

### Sample & hold

Spínač nabije kondenzátor na vstupní napětí, pak se rozpojí a sledovač drží hodnotu [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3). Chyby: konečná doba nabíjení ($R_{ON}C$), pokles svodem, injekce náboje spínače *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] ZÁHLAVA, V. *„AD/DA“*: [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4)

## Digitální potenciometry

| | MAX5400/5401 | MCP4018 |
|---|---|---|
| Rozhraní | SPI | I²C |
| Kroků | 256 | 128 |
| Odpor | 50k / 100k | 5k–100k |
| Napájení | 2,7–5,5 V | 1,8–5,5 V |

*Tabulka podle* [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6)

Použití ze slidu: nastavení proudu laserového budiče [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6) (vstup ISET, iC-WJB, viz [13](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F13-laser-led-budice.md)). Celkový odpor má toleranci řádu desítek procent, **poměr** je přesný, proto ho používej jako dělič *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] ZÁHLAVA, V. *„AD/DA“*: [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6)

## AD převodníky

> [!warning] Mimo podklady
>
> Celá tato část je doplněná z obecné znalosti, na slidech není *[mimo podklady předmětu]*.

$$\begin{gathered}LSB=\frac{FS}{2^N}\\[6pt] SNR_{max}=6{,}02N+1{,}76\ \text{dB}\\[6pt] f_s>2f_{max}\end{gathered}$$

*Obecná teorie A/D převodu* *[mimo podklady předmětu]*

12 bitů, FS 3,3 V → LSB **0,81 mV**, SNR **74 dB** *[vlastní výpočet]*.

| Topologie | Rozlišení | Rychlost | Princip | Použití |
|---|---|---|---|---|
| **Flash** | 6–8 b | GS/s | $2^N-1$ komparátorů najednou | osciloskopy |
| **Pipeline** | 8–16 b | 10 MS/s – GS/s | několik stupňů za sebou, latence | video, rádio |
| **SAR** | 8–18 b | do jednotek MS/s | půlení intervalu, N kroků | mikrokontroléry, měření |
| **Sigma-delta** | 16–24 b (32) | do stovek kS/s | převzorkování + tvarování šumu + číslicový filtr | váhy, audio, teplota |
| **Integrační** | 12–22 b | jednotky až desítky S/s | měří čas integrace, potlačí 50 Hz | multimetry |

*[mimo podklady předmětu]*

| DAC | Princip |
|---|---|
| R-2R | odporová síť, jen dvě hodnoty odporů |
| řetězec odporů (string) | vždy monotónní |
| PWM + RC | nejlevnější, pomalý |
| proudové zdroje | nejrychlejší |

*[mimo podklady předmětu]*

## Typické chyby

- Signál mimo napájení přepínače (otevřou se ochranné diody) [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4).
- Přepínač zapojený v proudové větvi zpětné vazby místo ve vstupu OZ [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3).
- Záměna **rozlišení** a **přesnosti** *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [8] ZÁHLAVA, V. *„AD/DA“*: [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=4)

## Cvičné otázky (AI)

1. **Proč na $R_{ON}$ v PGA nezáleží?** Je v sérii se vstupem OZ bez proudu [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3).
2. **Jaké zisky dá dělič 90k/5k/4k/1k?** 1, 10, 20, 100 [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3).
3. **Chyby sample & hold?** Doba nabití, pokles svodem, injekce náboje *[mimo podklady předmětu]*.
4. **Kdy sigma-delta a kdy SAR?** Pomalé přesné měření × střední rychlost s malou latencí *[mimo podklady předmětu]*.
5. **LSB 10bit ADC s referencí 2,5 V?** 2,44 mV *[vlastní výpočet]*.

   Rozsah $FS$ rozdělím na $2^N$ kroků *[mimo podklady předmětu]*:

   $$\begin{gathered}LSB=\frac{FS}{2^N}\\[6pt] LSB=\frac{2{,}5\ \text{V}}{1024}=\mathbf{2{,}44\ mV}\end{gathered}$$

   *[vlastní výpočet]*

6. **Čím se liší MAX5400 a MCP4018?** SPI a 256 kroků × I²C a 128 kroků [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6).

**Zdroje ke kapitole**

- [8] ZÁHLAVA, V. *„AD/DA“*: [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3), [[8, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=6)
