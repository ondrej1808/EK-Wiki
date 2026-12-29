# 05 Sběrnice

> [!important] Co musíš umět
>
> **Srovnávací tabulku** RS232, SPI, I²C, RS485, CAN (vodiče, úrovně, rychlost, délka, terminace). Výpočet **pull-up u I²C**, kam patří **120 Ω**, a proč hlavní zdroj rušení je **plocha smyčky**.

> **⚡ Rychlá odpověď**
>
> - **RS232:** TxD, RxD, GND, bod–bod; **log. 1 = −5 až −15 V**, log. 0 = +5 až +15 V; 2,5 m při 115200 [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5).
> - **SPI:** SCK, MISO, MOSI + SS pro každý slave; CLK 10–100 MHz, ≈ 20 cm; při SS = 1 je výstup ve vysoké impedanci [[5, s. 6–8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6).
> - **I²C:** SCL, SDA, otevřený kolektor, 7bit adresa, max. **400 pF**, nutný pull-up [[5, s. 12–14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=12):
>
> $$\begin{gathered}R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\\[6pt] R_{p,min}=\frac{V_{DD}-V_{OL,max}}{I_{OL}}\end{gathered}$$
>
> *Vztah podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)
>
> - **RS485:** diferenční A, B; 1200 m při 100 kb/s; rychlost × délka ≈ 10⁸ bit/s·m [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21).
> - **CAN:** diferenční; dominantní = 0 = H 3,5 V a L 1,5 V, recesivní = 1 = obě 2,5 V; 40 m při 1 Mb/s [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28).
> - **120 Ω** u RS485 i CAN na **obou fyzických koncích** sběrnice, nikam jinam [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28).
> - **Plocha smyčky** signál–návratový proud je anténa [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1): signál veď těsně nad souvislou GND a nekřiž mezery *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1), [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5), [[5, s. 6–8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6), [[5, s. 12–14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=12), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28)

## Srovnání

| | RS232 [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5) | SPI [[5, s. 6–8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6) | I²C [[5, s. 11–14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11) | RS485 (422) [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24) | CAN [[5, s. 26–28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=26) |
|---|---|---|---|---|---|
| Typ | signál–GND | signál–GND | signál–GND, **otevřený kolektor** | **diferenční** | **diferenční** |
| Vodiče | TxD, RxD, GND | SCK, MISO, MOSI, SS pro každý slave | SCL, SDA | A, B (GND) | CAN_H, CAN_L (GND) |
| Topologie | bod–bod | 1 master, více slave | multimaster, 7bit adresa | sběrnice (422: 1 vysílač) | multimaster, priorita podle ID |
| Duplex | plný | plný | poloviční | poloviční (422 plný) | poloviční |
| Rychlost | desítky kb/s | CLK 10–100 MHz | 100 k, 400 k, 1 M, 3,4 M, 5 Mb/s | do 10 Mb/s i víc | do 1 Mb/s |
| Délka | 900 m při 2400, **2,5 m při 115200** | ≈ 20 cm bez přizpůsobení | ≈ 20 cm, **max. 400 pF** | 10 m při 10 M, **1200 m při 100 k** | **40 m při 1 M**, 560 m při 125 k |
| Terminace | – | sériový R u budiče | pull-up | **120 Ω na obou koncích** | **120 Ω na obou koncích** |

*Duplex, priorita podle ID a sériový odpor u SPI:* *[mimo podklady předmětu]*

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5), [[5, s. 6–8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6), [[5, s. 11–14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 26–28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=26)

## Základ: plocha smyčky

Smyčka signál–návratový proud je anténa. Největší smyčky mívá napájení a sběrnice [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1). Proto signál veď **těsně nad souvislou GND** a nekřiž mezery v ploše [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9).

![Velká a malá smyčka signálu a GND](magistr/B2M34ZETA/img/smycka_gnd.png)

*Vlastní schéma podle* [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1)

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 1]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9)

## RS232

| Úroveň | Vysílač | Přijímač |
|---|---|---|
| log. **1** | −5 až −15 V | −3 až −25 V |
| log. **0** | +5 až +15 V | +3 až +25 V |

*Tabulka podle* [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4)

Pozor, logika je **obrácená** [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4). Převodník (MAX3232) si vyrobí ± napětí **nábojovou pumpou**, její kondenzátory dej hned k IO. RS232 vodiče veď co nejkratší cestou ke konektoru (ESD, burst) [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5).

> [!warning] Oprava popisků u MAX3232
>
> Barevné popisky u MAX3232 jsou prohozené [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5). **DOUT a RIN jsou strana RS232** (vysílač ven, vstup s 5 kΩ k zemi), **DIN a ROUT jsou strana TTL/CMOS**. Plyne to z vnitřního zapojení na témže obrázku *[vlastní odvození podle* [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5)*]*.

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5)

## SPI

![Propojení SPI se dvěma slave](magistr/B2M34ZETA/img/spi.png)

*Obrázek překreslen podle* [[5, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6)

- Každý slave má svůj **#SS**. Při #SS = 1 musí být jeho výstup ve **stavu vysoké impedance**, jinak se výstupy perou [[5, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=8).
- Dlouhé nebo rušené vedení: RC filtr u slave 100 Ω + 100 pF [[5, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=10) ($f_c$ ≈ 16 MHz, takže se hodí jen pro pomalejší CLK) *[vlastní výpočet]*.
- Různá napájení: převodník SN74LVC2T45 [[5, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=7).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6), [[5, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=7), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=8), [[5, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=10)

## I²C

![I2C sběrnice a převodník úrovní s NMOS](magistr/B2M34ZETA/img/i2c.png)

*Obrázek překreslen podle* [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11) *(sběrnice),* [[5, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=13) *(převodník)*

Výstupy umí jen stáhnout k zemi, nahoru táhne $R_p$ [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14). Nahoru se tedy nabíjí RC:

$$\begin{gathered}R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\\[6pt] R_{p,min}=\frac{V_{DD}-V_{OL,max}}{I_{OL}}\end{gathered}$$

*Vztah podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)

$I_{OL}$ = 3 mA (Standard, Fast), 20 mA (Fast Plus) [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14). Kapacita spoje ≈ 40 pF/m plus vstupy, celkem **do 400 pF** [[5, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=12).

**Příklad (AI, ověřeno skriptem):** 3,3 V, 400 kb/s ($t_r$ = 300 ns), $C_b$ = 200 pF, $V_{OL}$ = 0,4 V → $R_p$ od **967 Ω** do **1,77 kΩ**, volím 1,5 kΩ *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*.

**Převodník s NMOS:** gate na nižší napětí (1,8 V), source ke straně 1,8 V, drain ke straně 3,3 V, na obou stranách pull-up [[5, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=13).
- Stáhne-li nízká strana: $U_{GS}$ vzroste, tranzistor sepne a stáhne i vysokou stranu *[vlastní odvození podle* [[5, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=13)*]*.
- Stáhne-li vysoká strana: nejdřív vede body dioda, klesne source, tranzistor sepne *[vlastní odvození podle* [[5, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=13)*]*.

SDA a SCL delší než 10 cm na dvouvrstvé desce prolož zemí. Na čtyřvrstvé s GND plochou to není nutné [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14). Ochrana: sériové $R_s$ do vodičů [[5, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=19).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11), [[5, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=12), [[5, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=13), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[5, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=19)

## Přeslechy

| Deska | Vzdálenost ke GND | Kapacita spoje ke GND |
|---|---|---|
| 2 vrstvy | 1,6 mm | ≈ 0,4 pF/cm |
| 4 vrstvy | 0,13 mm | ≈ 1,2 pF/cm |

*Tabulka podle* [[5, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=15)

Blízká GND trojnásobí vazbu do země [[5, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=15), takže vazba mezi spoji relativně klesne. **4 vrstvy = malý přeslech** [[5, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=17), [[5, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=18).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=15), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=17), [[5, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=18)

## RS485 a RS422

![Terminace diferenční sběrnice a úrovně CAN](magistr/B2M34ZETA/img/diferencni_sbernice.png)

*Obrázek překreslen podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=26) *(terminace),* [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27) *(úrovně CAN)*

- Pravidlo z přednášky: **rychlost × délka ≈ 10⁸ bit/s·m**. Pro 2 Mb/s vyjde asi 50 m (AI) *[vlastní výpočet podle* [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21)*]*.
- RS422: jeden vysílač, 100–120 Ω jen u posledního přijímače [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21). RS485: 120 Ω na **obou** koncích [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24).
- Rozdíl zemí (GPD) řeší sériový odpor v GND (≈ 100 Ω) [[5, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=22) nebo lépe **izolovaný převodník** [[5, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=23), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24).
- Ochrany od konektoru: TVS (SMBJ18CA), ferity, sériové odpory ≈ 20 Ω, pak převodník [[5, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=25).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21), [[5, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=22), [[5, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=23), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=26), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27)

## CAN

| Stav | Logika | CAN_H | CAN_L | Rozdíl |
|---|---|---|---|---|
| recesivní | 1 | 2,5 V | 2,5 V | ≤ 0,5 V |
| **dominantní** | 0 | 3,5 V | 1,5 V | ≥ 0,9 V (typ. 2 V) |

*Tabulka podle* [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27)

| Rychlost | 1 M | 500 k | 125 k | 20 k |
|---|---|---|---|---|
| Délka | 40 m | 130 m | 560 m | 3,3 km |

*Tabulka podle* [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28)

**Dělená terminace:** 2 × 60 Ω a kondenzátor ze středu na GND [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28), tlumí souhlasné rušení *[vlastní úvaha]*. Ochrany: NUP2105L, souhlasná tlumivka [[5, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=29). Izolace: ISO1050 s napájením SN6501 [[5, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=30).

> [!warning] Proč je CAN kratší
>
> Arbitráž: vysílač musí během jednoho bitu slyšet i nejvzdálenější uzel, proto se s rychlostí zkracuje délka. Dominantní 0 přebije recesivní 1, vyhrává nižší ID *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28), [[5, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=29), [[5, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=30)

## Typické chyby

- Terminace v každém uzlu nebo hvězda místo sběrnice [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28).
- I²C bez výpočtu pull-up, nebo spoléhání na slabý interní pull-up [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4).
- Prohozené TxD/RxD a zapomenutá obrácená logika RS232 [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4).
- Sběrnice vedená přes mezeru v zemi [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9)
- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4)

## Cvičné otázky (AI)

1. **Proč I²C potřebuje pull-up?** Výstupy mají otevřený kolektor, úroveň 1 vytvoří jen odpor [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11).
2. **Co omezuje $R_p$ shora a zdola?** Shora doba náběhu ($C_b$), zdola proud výstupu $I_{OL}$ [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14).
3. **Kam dáš 120 Ω u RS485 a CAN?** Na oba fyzické konce sběrnice, nikam jinam [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28).
4. **Proč diferenční sběrnice vydrží dlouhé vedení?** Rušení se naváže stejně na oba vodiče a přijímač vyhodnotí jen rozdíl *[mimo podklady předmětu]*.
5. **Jaké jsou úrovně RS232 pro log. 1?** Záporné, −5 až −15 V na výstupu [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4).
6. **Kolik vodičů má SPI se 3 slave?** SCK, MISO, MOSI + 3× SS = 6 (plus GND) [[5, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=8).
7. **Co je dominantní stav CAN?** Logická 0, H 3,5 V a L 1,5 V [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27).
8. **Co je „rychlá sběrnice“ podle přednášky?** Taková, kde délka spoje je srovnatelná s vlnovou délkou [[5, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=31).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=6), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=8), [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28), [[5, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=31)
