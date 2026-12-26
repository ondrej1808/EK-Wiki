# 05 Sběrnice

> [!important] Co musíš umět
>
> **Srovnávací tabulku** RS232, SPI, I²C, RS485, CAN (vodiče, úrovně, rychlost, délka, terminace). Výpočet **pull-up u I²C**, kam patří **120 Ω**, a proč hlavní zdroj rušení je **plocha smyčky**.

> **⚡ Rychlá odpověď**
>
> - **RS232:** TxD, RxD, GND, bod–bod; **log. 1 = −5 až −15 V**, log. 0 = +5 až +15 V; 2,5 m při 115200.
> - **SPI:** SCK, MISO, MOSI + SS pro každý slave; CLK 10–100 MHz, ≈ 20 cm; při SS = 1 je výstup ve vysoké impedanci.
> - **I²C:** SCL, SDA, otevřený kolektor, 7bit adresa, max. **400 pF**, nutný pull-up:
>
> $$R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\qquad R_{p,min}=\frac{V_{DD}-V_{OL,max}}{I_{OL}}$$
>
> *Zdroj: [Přednáška 5, s. 14](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*
>
> - **RS485:** diferenční A, B; 1200 m při 100 kb/s; rychlost × délka ≈ 10⁸ bit/s·m.
> - **CAN:** diferenční; dominantní = 0 = H 3,5 V a L 1,5 V, recesivní = 1 = obě 2,5 V; 40 m při 1 Mb/s.
> - **120 Ω** u RS485 i CAN na **obou fyzických koncích** sběrnice, nikam jinam.
> - **Plocha smyčky** signál–návratový proud je anténa: signál veď těsně nad souvislou GND a nekřiž mezery.

Zdroj: [05_ZET_sbernice.pdf, slidy 1–31](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=1).

## Srovnání (05/4–30)

| | RS232 | SPI | I²C | RS485 (422) | CAN |
|---|---|---|---|---|---|
| Typ | signál–GND | signál–GND | signál–GND, **otevřený kolektor** | **diferenční** | **diferenční** |
| Vodiče | TxD, RxD, GND | SCK, MISO, MOSI, SS pro každý slave | SCL, SDA | A, B (GND) | CAN_H, CAN_L (GND) |
| Topologie | bod–bod | 1 master, více slave | multimaster, 7bit adresa | sběrnice (422: 1 vysílač) | multimaster, priorita podle ID |
| Duplex | plný | plný | poloviční | poloviční (422 plný) | poloviční |
| Rychlost | desítky kb/s | CLK 10–100 MHz | 100 k, 400 k, 1 M, 3,4 M, 5 Mb/s | do 10 Mb/s i víc | do 1 Mb/s |
| Délka | 900 m při 2400, **2,5 m při 115200** | ≈ 20 cm bez přizpůsobení | ≈ 20 cm, **max. 400 pF** | 10 m při 10 M, **1200 m při 100 k** | **40 m při 1 M**, 560 m při 125 k |
| Terminace | – | sériový R u budiče | pull-up | **120 Ω na obou koncích** | **120 Ω na obou koncích** |

## Základ: plocha smyčky (05/1)

Smyčka signál–návratový proud je anténa. Největší smyčky mívá napájení a sběrnice. Proto signál veď **těsně nad souvislou GND** a nekřiž mezery v ploše.

## RS232 (05/4–5)

| Úroveň | Vysílač | Přijímač |
|---|---|---|
| log. **1** | −5 až −15 V | −3 až −25 V |
| log. **0** | +5 až +15 V | +3 až +25 V |

Pozor, logika je **obrácená**. Převodník (MAX3232) si vyrobí ± napětí **nábojovou pumpou**, její kondenzátory dej hned k IO. RS232 vodiče veď co nejkratší cestou ke konektoru (ESD, burst).

> [!warning] Oprava slidu 05/5
>
> Barevné popisky u MAX3232 jsou prohozené. **DOUT a RIN jsou strana RS232** (vysílač ven, vstup s 5 kΩ k zemi), **DIN a ROUT jsou strana TTL/CMOS**. Plyne to z vnitřního zapojení na témže obrázku.

## SPI (05/6–10)

- Každý slave má svůj **#SS**. Při #SS = 1 musí být jeho výstup ve **stavu vysoké impedance**, jinak se výstupy perou.
- Dlouhé nebo rušené vedení: RC filtr u slave 100 Ω + 100 pF ($f_c$ ≈ 16 MHz, takže se hodí jen pro pomalejší CLK).
- Různá napájení: převodník SN74LVC2T45.

## I²C (05/11–19)

![I2C sběrnice a převodník úrovní s NMOS](magistr/B2M34ZETA/img/i2c.png)

*Překresleno podle: [Přednáška 5, s. 11](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11) (sběrnice); [Přednáška 5, s. 13](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=13) (převodník)*

Výstupy umí jen stáhnout k zemi, nahoru táhne $R_p$. Nahoru se tedy nabíjí RC:

$$R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\qquad R_{p,min}=\frac{V_{DD}-V_{OL,max}}{I_{OL}}$$

*Zdroj: [Přednáška 5, s. 14](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*

$I_{OL}$ = 3 mA (Standard, Fast), 20 mA (Fast Plus). Kapacita spoje ≈ 40 pF/m plus vstupy, celkem **do 400 pF**.

**Příklad (AI, ověřeno skriptem):** 3,3 V, 400 kb/s ($t_r$ = 300 ns), $C_b$ = 200 pF, $V_{OL}$ = 0,4 V → $R_p$ od **967 Ω** do **1,77 kΩ**, volím 1,5 kΩ.

**Převodník s NMOS:** gate na nižší napětí (1,8 V), source ke straně 1,8 V, drain ke straně 3,3 V, na obou stranách pull-up.
- Stáhne-li nízká strana: $U_{GS}$ vzroste, tranzistor sepne a stáhne i vysokou stranu.
- Stáhne-li vysoká strana: nejdřív vede body dioda, klesne source, tranzistor sepne.

SDA a SCL delší než 10 cm na dvouvrstvé desce prolož zemí. Na čtyřvrstvé s GND plochou to není nutné. Ochrana: sériové $R_s$ do vodičů.

## Přeslechy (05/15)

| Deska | Vzdálenost ke GND | Kapacita spoje ke GND |
|---|---|---|
| 2 vrstvy | 1,6 mm | ≈ 0,4 pF/cm |
| 4 vrstvy | 0,13 mm | ≈ 1,2 pF/cm |

Blízká GND trojnásobí vazbu do země, takže vazba mezi spoji relativně klesne. **4 vrstvy = malý přeslech.**

## RS485 a RS422 (05/20–25)

![Terminace diferenční sběrnice a úrovně CAN](magistr/B2M34ZETA/img/diferencni_sbernice.png)

*Překresleno podle: [Přednáška 5, s. 26](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=26) (terminace); [Přednáška 5, s. 27](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27) (úrovně CAN)*

- Pravidlo z přednášky: **rychlost × délka ≈ 10⁸ bit/s·m**. Pro 2 Mb/s vyjde asi 50 m (AI).
- RS422: jeden vysílač, 100–120 Ω jen u posledního přijímače. RS485: 120 Ω na **obou** koncích.
- Rozdíl zemí (GPD) řeší sériový odpor v GND (≈ 100 Ω) nebo lépe **izolovaný převodník**.
- Ochrany od konektoru: TVS (SMBJ18CA), ferity, sériové odpory ≈ 20 Ω, pak převodník.

## CAN (05/26–30)

| Stav | Logika | CAN_H | CAN_L | Rozdíl |
|---|---|---|---|---|
| recesivní | 1 | 2,5 V | 2,5 V | ≤ 0,5 V |
| **dominantní** | 0 | 3,5 V | 1,5 V | ≥ 0,9 V (typ. 2 V) |

| Rychlost | 1 M | 500 k | 125 k | 20 k |
|---|---|---|---|---|
| Délka | 40 m | 130 m | 560 m | 3,3 km |

**Dělená terminace:** 2 × 60 Ω a kondenzátor ze středu na GND, tlumí souhlasné rušení. Ochrany: NUP2105L, souhlasná tlumivka. Izolace: ISO1050 s napájením SN6501.

> [!warning] Mimo podklady: proč je CAN kratší
>
> Arbitráž: vysílač musí během jednoho bitu slyšet i nejvzdálenější uzel, proto se s rychlostí zkracuje délka. Dominantní 0 přebije recesivní 1, vyhrává nižší ID.

## Typické chyby

- Terminace v každém uzlu nebo hvězda místo sběrnice.
- I²C bez výpočtu pull-up, nebo spoléhání na slabý interní pull-up.
- Prohozené TxD/RxD a zapomenutá obrácená logika RS232.
- Sběrnice vedená přes mezeru v zemi.

## Cvičné otázky (AI)

1. **Proč I²C potřebuje pull-up?** Výstupy mají otevřený kolektor, úroveň 1 vytvoří jen odpor.
2. **Co omezuje $R_p$ shora a zdola?** Shora doba náběhu ($C_b$), zdola proud výstupu $I_{OL}$.
3. **Kam dáš 120 Ω u RS485 a CAN?** Na oba fyzické konce sběrnice, nikam jinam.
4. **Proč diferenční sběrnice vydrží dlouhé vedení?** Rušení se naváže stejně na oba vodiče a přijímač vyhodnotí jen rozdíl.
5. **Jaké jsou úrovně RS232 pro log. 1?** Záporné, −5 až −15 V na výstupu.
6. **Kolik vodičů má SPI se 3 slave?** SCK, MISO, MOSI + 3× SS = 6 (plus GND).
7. **Co je dominantní stav CAN?** Logická 0, H 3,5 V a L 1,5 V.
8. **Co je „rychlá sběrnice“ podle 05/31?** Taková, kde délka spoje je srovnatelná s vlnovou délkou.
