# Tahák ZETA: 30 minut mezi EPL a testem

> [!important] Pořadí čtení
>
> Teplo (1) → zdroje (2) → rychlé spoje (3) → sběrnice (4) → CE a EMC (5) → zbytek (6). Čísla odpovídají částem taháku. Před testem čti jen tučné.

## 1. Teplo

$$\vartheta_j=\vartheta_a+P(R_{jc}+R_{cs}+R_{sa})\qquad R_{sa}\le\frac{\vartheta_{j,max}-\vartheta_a}{P}-R_{jc}-R_{cs}$$

*Zdroj: [Přednáška 11, s. 37](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37); [Přednáška 11, s. 42](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*

- **$R_{ja}$ [K/W]:** TO220 **50**, D2PAK 60, SO8 100, SOT223 100, TO92 200, SOT23 400. $R_{jc}$ TO220 = 1. Pasta 0,1, podložka 0,4–1.
- Vedení $l/(\lambda S)$, sálání $\varepsilon\sigma A(T_s^4-T_a^4)$ v **K**; černý povrch ε 0,85, leštěný 0,05.
- Impulz: $P=\Delta\vartheta/Z_{TH}$. **Cauer** fyzikální, lze spojovat; **Foster** fit, nelze.

*Zdroj: [Přednáška 11, s. 33](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33); [Přednáška 11, s. 32](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32); [Přednáška 11, s. 46](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46); Cauer × Foster [Přednáška 11, s. 26](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26)*

## 2. Zdroje

| | Vzorec | Pozn. |
|---|---|---|
| Buck | $U_2=DU_1$; $L=(U_1-U_2)D/(f\Delta I)$ | kritická smyčka C1–S–D1 |
| Boost | $U_2=U_1/(1-D)$; $I_L=I_2/(1-D)$ | kritická S–D1–C2; vypnutý propouští |
| Flyback | $U_2=\frac{D}{n(1-D)}U_1$ | izolovaný, do 200 W |
| LDO | $P=(U_1-U_2)I$; $\eta\approx U_2/U_1$ | nízký šum |

*Zdroj: flyback [Přednáška 10, s. 31](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31); zapojení [Přednáška 10, s. 13](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13) a [Přednáška 10, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7). Mimo přednášky: vztahy Power seminář Würth 2015, s. 74 a 76*

- $U_2=U_{REF}(1+R_1/R_2)$; $I_{max}=I+\Delta I/2$ < saturace. **1 cm spoje ≈ 10 nH ≈ 1 V** při 100 A/µs.
- FB z výstupního C, malý uzel SW, společná krátká GND.
- Sekvence: sekvencer nebo PMIC, **ne RC v EN**; vypínat opačně.
- **X** = L–N (rozdílové, bezpečné), **Y** = k PE (souhlasné, úraz). PoE: detekce **25,5 kΩ**, 44–57 V, 15,4/30 W.

## 3. Rychlé spoje

$$L_{max}=\frac{t_r}{2t_{pd}}\qquad\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}\qquad f\approx\frac1{\pi t_r}\qquad Z_0=\sqrt{L/C}$$

*Zdroj: [Přednáška 6, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7); [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18); [Přednáška 6, s. 19](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19). Mimo přednášky: Γ*

- **Microstrip 56 ps/cm, 50 Ω při w = 2h. Stripline 71 ps/cm, w = h/3.** Související spoje do stejné vrstvy.
- Terminace: **sériová** $R_S=Z_0-R_i$ u vysílače · paralelní $Z_0$ na konci · Thevenin · RC · diody.
- Vrstvy: 4 = **S G P S**; každý S vedle plochy; symetrie; 20H; pozor na švýcarský sýr.
- $Z_{diff}$: **USB 90, LVDS a Ethernet 100, CAN a RS485 120 Ω**. DDR3: **fly-by**, 1,5 V, $V_{REF}$ 0,75 V, mezery 2w/3w.
- Pod WiFi anténou žádná měď.

## 4. Sběrnice

| | Vodiče | Max | Pamatuj |
|---|---|---|---|
| RS232 | TxD RxD | 115k / 2,5 m | **log. 1 = záporné napětí** |
| SPI | SCK MISO MOSI SS | 10–100 MHz / 20 cm | SS = 1 → výstup odpojen |
| I²C | SCL SDA | 400 pF | pull-up: $\frac{t_r}{0{,}8473C_b}$ ≥ R ≥ $\frac{V_{DD}-0{,}4}{3\,\text{mA}}$ |
| RS485 | A B | rychlost·délka 10⁸ | **2× 120 Ω na koncích** |
| CAN | H L | 1M/40 m, 125k/560 m | dominantní 0: 3,5/1,5 V |

*Zdroj: [Přednáška 5, s. 14](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14) (I²C); [Přednáška 5, s. 21](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=21) (RS485); [Přednáška 5, s. 28](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=28) a [Přednáška 5, s. 27](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=27) (CAN)*

## 5. CE, EMC, dokumentace

- Výrobce: posouzení shody, **technická dokumentace, prohlášení o shodě, CE, 10 let**, dozor ČOI.
- EMC = **EMI** (ruším) + **EMS** (vydržím). 61000-4-**2** ESD, **3** VF pole, **4** burst, **5** surge, **6** VF po vedení, **11** výpadky. Kritéria A bez vlivu, B samo se obnoví, C zásah.
- RoHS: Pb, Hg, Cd, Cr(VI), PBB, PBDE 0,1 % (Cd 0,01 %). ISO **9001** kvalita, **14001** prostředí.
- Fáze: specifikace → prototyp → vzorky → finální návrh → pokusná série → výroba → podpora.
- Gerber RS-274X (**D01 kresli, D02 přesuň, D03 blikni**), Excellon, BOM (C: hodnota, **napětí, dielektrikum**, tolerance, pouzdro), souřadnice, fiducials.

## 6. IO, HID, převodníky, světlo

- Vstup: ferit → TVS (obojí u konektoru) → R → RC → diody do uzlu **$V_{CL}$** (ne do VCC). Optron: **emitor na GND, signál z kolektoru**.
- **Low-side = sink = OC/OD. High-side = source.** Push-pull obojí.
- TFT: VDD → data → podsvícení, vypnout opačně. Nové LED svítí od 0,1 mA → matice prosvítá.
- PGA: přepínač ke vstupu OZ, $R_{ON}$ nevadí. LSB = $FS/2^N$, SNR = 6,02N + 1,76 dB.
- LED: $R=(U-U_F)/I$, červená 1,8 V, modrá 3 V. Laser: $P=\eta(I-I_{th})$, **APC** přes fotodiodu, měkký start, ESD.

*Zdroj: PGA [Přednáška 8, s. 3](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P08-adda.pdf&page=3); LED odvozeno z [Přednáška 7, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5); laser odvozeno z [Přednáška 13, s. 9](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9). Mimo přednášky: LSB a SNR*
