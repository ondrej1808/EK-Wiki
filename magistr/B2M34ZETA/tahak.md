# Tahák ZETA: 30 minut mezi EPL a testem

> [!important] Pořadí čtení
>
> Teplo (1) → zdroje (2) → rychlé spoje (3) → sběrnice (4) → CE a EMC (5) → zbytek (6). Čísla odpovídají částem taháku. Před testem čti jen tučné.

## 1. Teplo

Se součtem odporů [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37), chladič [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}\vartheta_j=\vartheta_a+P(R_{jc}+R_{cs}+R_{sa})\\[6pt] R_{sa}\le\frac{\vartheta_{j,max}-\vartheta_a}{P}-R_{jc}-R_{cs}\end{gathered}$$

- **$R_{ja}$ [K/W]:** TO220 **50**, D2PAK 60, SO8 100, SOT223 100, TO92 200, SOT23 400 [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35). $R_{jc}$ TO220 = 1 [[11, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=38). Pasta 0,1, podložka 0,4–1 [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39).
- Vedení $l/(\lambda S)$ [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33), sálání $\varepsilon\sigma A(T_s^4-T_a^4)$ v **K**; černý povrch ε 0,85, leštěný 0,05 [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32).
- Impulz: $P=\Delta\vartheta/Z_{TH}$ [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46). **Cauer** fyzikální, lze spojovat [[11, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=13); **Foster** fit, nelze [[11, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=17), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=28).

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=13), [[11, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=17), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=28), [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33), [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37), [[11, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=38), [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42), [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46)

## 2. Zdroje

| | Vzorec | Pozn. |
|---|---|---|
| Buck | $U_2=DU_1$; $L=(U_1-U_2)D/(f\Delta I)$ | kritická smyčka C1–S–D1 *[vlastní odvození podle* [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]* |
| Boost | $U_2=U_1/(1-D)$; $I_L=I_2/(1-D)$ | kritická S–D1–C2 *[vlastní odvození podle* [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*; vypnutý propouští [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9) |
| Flyback | $U_2=\frac{D}{n(1-D)}U_1$ | izolovaný, do 200 W [[10, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27), [[10, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31) |
| LDO | $P=(U_1-U_2)I$; $\eta\approx U_2/U_1$ | odvozeno z příkladu [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49) |

*Vztahy bucku také* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*, boostu* [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)*.*

- $U_2=U_{REF}(1+R_1/R_2)$ [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5); $I_{max}=I+\Delta I/2$ < saturace [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3). **1 cm spoje ≈ 10 nH ≈ 1 V** při 100 A/µs [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13).
- FB z výstupního C, malý uzel SW, společná krátká GND [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
- Sekvence: sekvencer [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41) nebo PMIC [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46), **ne RC v EN** [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=43); vypínat opačně *[vlastní úvaha]*.
- **X** = L–N (rozdílové, bezpečné), **Y** = k PE (souhlasné, úraz) [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67). PoE: detekce **25,5 kΩ** [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57), 44–57 V [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52), 15,4/30 W [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14), [[10, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27), [[10, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31), [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41), [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=43), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46), [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49), [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52), [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55), [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)

## 3. Rychlé spoje

$$\begin{gathered}L_{max}=\frac{t_r}{2t_{pd}}\qquad \Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}\\[6pt] f\approx\frac1{\pi t_r}\qquad  Z_0=\sqrt{L/C}\end{gathered}$$

*Délka* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*, kmitočet hrany* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7)*, impedance* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*, činitel odrazu Γ* *[mimo podklady předmětu]*

- **Microstrip 56 ps/cm [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29), 50 Ω při w = 2h [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21). Stripline 71 ps/cm, w = h/3** [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21). Související spoje do stejné vrstvy [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29).
- Terminace: **sériová** $R_S=Z_0-R_i$ u vysílače · paralelní $Z_0$ na konci · Thevenin · RC · diody [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18).
- Vrstvy: 4 = **S G P S**; každý S vedle plochy [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9); symetrie [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14); 20H; pozor na švýcarský sýr [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16).
- $Z_{diff}$: **USB 90 [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), LVDS a Ethernet 100 [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), CAN a RS485 120 Ω** [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28). DDR3: **fly-by** [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56), 1,5 V, $V_{REF}$ 0,75 V [[6, s. 68]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=68), mezery 2w/3w [[6, s. 66]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=66), [[6, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=67).
- Pod WiFi anténou žádná měď [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19), [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21), [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56), [[6, s. 66]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=66), [[6, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=67), [[6, s. 68]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=68), [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74)

## 4. Sběrnice

| | Vodiče | Max | Pamatuj |
|---|---|---|---|
| RS232 | TxD RxD | 115k / 2,5 m | **log. 1 = záporné napětí** [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5) |
| SPI | SCK MISO MOSI SS | 10–100 MHz / 20 cm | SS = 1 → výstup odpojen [[5, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=7), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=8) |
| I²C | SCL SDA | 400 pF | pull-up: $\frac{t_r}{0{,}8473C_b}$ ≥ R ≥ $\frac{V_{DD}-0{,}4}{3\,\text{mA}}$ [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14) |
| RS485 | A B | rychlost·délka 10⁸ | **2× 120 Ω na koncích** [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24) |
| CAN | H L | 1M/40 m, 125k/560 m | dominantní 0: 3,5/1,5 V [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28) |

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=4), [[5, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=5), [[5, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=7), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=8), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=24), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28)

## 5. CE, EMC, dokumentace

- Výrobce: posouzení shody, **technická dokumentace, prohlášení o shodě, CE, 10 let** [[2, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=6), dozor ČOI [[2, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=9).
- EMC = **EMI** (ruším) + **EMS** (vydržím) [[2, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=14). 61000-4-**2** ESD, **3** VF pole, **4** burst, **5** surge [[2, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=18), **6** VF po vedení [[2, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=30), **11** výpadky [[2, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=32). Kritéria A bez vlivu, B samo se obnoví, C zásah [[19, s. 10]](https://www.ti.com/lit/pdf/snla466#page=10).
- RoHS: Pb, Hg, Cd, Cr(VI), PBB, PBDE 0,1 % [[2, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=33) (Cd 0,01 %) [[20, kap. II]](https://www.legislation.gov.uk/eudr/2011/65/annex/II). ISO **9001** kvalita, **14001** prostředí [[2, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=34).
- Fáze: specifikace → prototyp → vzorky → finální návrh → pokusná série → výroba → podpora [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2).
- Gerber RS-274X (**D01 kresli, D02 přesuň, D03 blikni**) [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12), Excellon [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), BOM (C: hodnota, **napětí, dielektrikum**, tolerance, pouzdro) [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18), souřadnice, fiducials [[3, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=16).

**Zdroje ke kapitole**

- [1] ZÁHLAVA, V. *Design Flow*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P01-design-flow.pdf&page=2)
- [2] ZÁHLAVA, V. *Diagnostika, certifikace*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=6), [[2, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=9), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=14), [[2, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=18), [[2, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=30), [[2, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=32), [[2, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=33), [[2, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P02-certifikace.pdf&page=34)
- [3] ZÁHLAVA, V. *Dokumentace, mechanický návrh*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=11), [[3, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=12), [[3, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=13), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=16), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P03-dokumentace.pdf&page=18)
- [19] LIN, H. *Optimizing EMC Performance*: [[19, s. 10]](https://www.ti.com/lit/pdf/snla466#page=10)
- [20] EVROPSKÝ PARLAMENT a RADA EU. *Směrnice 2011/65/EU*: [[20, kap. II]](https://www.legislation.gov.uk/eudr/2011/65/annex/II)

## 6. IO, HID, převodníky, světlo

- Vstup: ferit → TVS (obojí u konektoru) → R → RC → diody do uzlu **$V_{CL}$** (ne do VCC) [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5). Optron: **emitor na GND, signál z kolektoru** [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).
- **Low-side = sink = OC/OD. High-side = source.** Push-pull obojí [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12).
- TFT: VDD → data → podsvícení, vypnout opačně [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19). Nové LED svítí od 0,1 mA → matice prosvítá [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7).
- PGA: přepínač ke vstupu OZ, $R_{ON}$ nevadí [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3). LSB = $FS/2^N$, SNR = 6,02N + 1,76 dB *[mimo podklady předmětu]*.
- LED: $R=(U-U_F)/I$, červená 1,8 V, modrá 3 V *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*. Laser: $P=\eta(I-I_{th})$ *[vlastní odvození podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*]*, **APC** přes fotodiodu [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), měkký start [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), ESD [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19)
- [8] ZÁHLAVA, V. *„AD/DA“*: [[8, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3)
- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5), [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8), [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12)
- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18)
