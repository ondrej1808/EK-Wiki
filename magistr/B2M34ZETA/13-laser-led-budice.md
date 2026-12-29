# 13 Budiče laserových diod a LED

> [!important] Co musíš umět
>
> L-I charakteristiku laseru a **prahový proud**, proč se reguluje **světelný výkon (APC)** přes monitorovací fotodiodu, požadavky na budič a tři způsoby buzení LED včetně výpočtu R.

> **⚡ Rychlá odpověď**
>
> - **L-I charakteristika:** pod prahem $I_{th}$ svítí jen jako LED, nad prahem výkon roste lineárně: $P_{opt}=\eta_d\,(I-I_{th})$ [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9).
> - **Teplota:** $I_{th}$ roste, takže při stálém proudu výkon klesá; roste i vlnová délka [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=6), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=10).
> - **APC** = regulace na stálý výkon podle proudu monitorovací fotodiody, $I_{MD}=U_{REF}/R_M$ *[vlastní odvození podle* [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)*]*. **ACC** drží jen proud, při ochlazení výkon vzroste a může laser zničit *[vlastní úvaha]*.
> - **Budič laseru:** dost napětí (červený 2–3 V, modrý 5–7 V), regulace podle světla, DC i pulzy, ESD ochrana [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), pomalý náběh bez překmitu, omezení proudu [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).
> - **LED se budí proudem:**
>   - odpor $R=(U_{CC}-U_F)/I$: nejlevnější, proud závisí na napájení *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*
>   - lineární zdroj $I=(U_B-U_{BE})/R_E$: stálý proud, neruší, ztráty *[mimo podklady předmětu]*
>   - spínaný budič $I=U_{SENSE}/R_{SENSE}$: účinný, ale cívka a EMC *[vlastní odvození podle* [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23)*]*

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)
- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=6), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=10), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19), [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23)

## Laserová dioda

Pod prahem $I_{th}$ svítí jen jako LED, nad prahem výkon roste strmě a lineárně [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9):

$$P_{opt}=\eta_d\,(I-I_{th})$$

*Vlastní odvození z charakteristiky* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9) *a strmosti* [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)

| Typ | λ | $I_{th}$ / $I_{op}$ | $U_{op}$ | Strmost η |
|---|---|---|---|---|
| RLD-78 [[13, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=4) | 785 nm | 25 / 45 mA | 1,9 V | 0,2 mW/mA |
| SLD1121VS [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8) | 670 nm | 40 / 50 mA | 2,2 V | 0,45 mW/mA |
| SLD3237VF [[13, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=14) | 405 nm | 50 / 260 mA (150 mW) | 5,5 V | 1,6 mW/mA |

- **S teplotou roste $I_{th}$** (při stejném proudu klesne výkon) a roste vlnová délka (≈ 0,2–0,25 nm/K, odečteno z grafů) [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=6), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=10).
- V pouzdru bývá **monitorovací fotodioda (MD)**, její proud je úměrný výkonu [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3).
- Laser je **velmi citlivý**: snese v závěru jen ≈ 2 V [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=7) a nadproud ho zničí i během krátké špičky *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=4), [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=6), [[13, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=7), [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=10), [[13, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=14)

## ACC × APC

![Teplotní závislost laseru a regulace APC](magistr/B2M34ZETA/img/laser_apc.png)

*Obrázek překreslen podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9) *(charakteristika), regulace zjednodušená z* [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

| | ACC (konstantní proud) | **APC (konstantní výkon)** |
|---|---|---|
| Reguluje | $I_{LD}$ | $I_{MD}$, tedy světlo |
| Teplota | výkon kolísá | výkon stálý |
| Riziko | při ochlazení výkon **vzroste** a může zničit zrcadla *[vlastní úvaha]* | při poruše MD roste proud, nutný **limit proudu** *[vlastní úvaha]* |

*Tabulka podle* [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

Odpor $R_M$ u fotodiody nastaví výkon: $I_{MD}=U_{REF}/R_M$ [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).

*Vlastní odvození z zapojení* [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

**Zdroje ke kapitole**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

## Požadavky na budič

1. Dost napětí: červený laser 2–3 V, **modrý 5–7 V** [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).
2. Regulace podle světelného výkonu [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).
3. DC i pulzní provoz [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).
4. **Pomalý náběh** bez překmitu, omezení proudu [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).
5. ESD ochrana [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16); na stole zkratuj vývody *[vlastní úvaha]*.

Příklady iC-Haus [[13, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=17): iC-WJB ($R_{SET}$, $C_I$ 470 nF, hlídání, měkký start), iC-WKL, WKM, WKP [[13, s. 18–21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18). Liší se podle zapojení LD a MD v pouzdru (**typy N, P, M** = společná katoda, anoda nebo kombinace) [[13, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=2), [[13, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=17), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).

**Zdroje ke kapitole**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=2), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=17), [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 18–21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

## Buzení LED

![Tři způsoby buzení LED](magistr/B2M34ZETA/img/led_buzeni.png)

*Obrázek překreslen podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5) *(a),* [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23) *(c), (b) obecné zapojení zdroje proudu* *[mimo podklady předmětu]*

LED se budí **proudem**: malá změna napětí udělá velkou změnu proudu [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5) a $U_F$ s teplotou klesá *[mimo podklady předmětu]*.

| Způsob | Vztah | Plus | Minus |
|---|---|---|---|
| Předřadný odpor | $I=(U_{CC}-U_F)/R$ | nejlevnější | proud závisí na $U_{CC}$, ztráty |
| Lineární zdroj proudu | $I=(U_B-U_{BE})/R_E$ | stálý proud, neruší | ztráty na tranzistoru |
| **Spínaný budič** | $I=U_{SENSE}/R_{SENSE}$ | účinný, výkonové LED | cívka, EMC |

*Vlastní odvození ze zapojení: odpor* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*, spínaný budič* [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23)*, zdroj proudu s tranzistorem* *[mimo podklady předmětu]*

| Obvod | Topologie | Hodnoty ze slidu |
|---|---|---|
| CAV4201 [[13, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=22) | buck | $R_{SET}$ 10k → 300 mA, L 33 µH |
| MAX16822 [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23) | hysterezní buck, snímání v kladné větvi | DIM, NTC |
| ZXLD1370 [[13, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=24), [[13, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=25) | buck / boost / buck-boost | $R_S$ 0,1 Ω, 1 A, termistor |

- **Stmívání PWM** zachová barvu (LED má vždy jmenovitý proud). Analogové je bez blikání, ale barva se mírně posune *[mimo podklady předmětu]*.
- **Termistor** má být **tepelně spojený s LED**, při přehřátí budič sníží proud [[13, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=24).
- LED v **sérii** mají stejný proud; paralelně jen s vlastním odporem nebo zdrojem *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)
- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=22), [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23), [[13, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=24), [[13, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=25)

## Typické chyby

- Laser z laboratorního zdroje bez pomalého náběhu [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18).
- Záměna typu pouzdra N/P a budiče [[13, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=2), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).
- Boost budič bez ochrany proti rozpojené LED: výstupní napětí vyletí nahoru *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 2]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=2), [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

## Cvičné otázky (AI)

1. **Proč APC?** Prahový proud závisí na teplotě, při stálém proudu by výkon kolísal [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).
2. **K čemu je MD?** Měří světelný výkon pro zpětnou vazbu [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).
3. **Proud SLD1121VS pro 3 mW?** 46,7 mA *[vlastní výpočet podle* [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)*]*.

   Práh $I_{th}$ = 40 mA, strmost $\eta_d$ = 0,45 mW/mA [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8):

   $$\begin{gathered}I=I_{th}+\frac{P_{opt}}{\eta_d}\\[6pt] I=40\ \text{mA}+\frac{3\ \text{mW}}{0{,}45\ \text{mW/mA}}=\mathbf{46{,}7\ mA}\end{gathered}$$

   *[vlastní výpočet]*

4. **R pro červenou LED 1,8 V, 20 mA, 5 V?** 160 Ω *[vlastní výpočet podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*.

   Na odporu je rozdíl napájení a úbytku LED *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*:

   $$\begin{gathered}R=\frac{U-U_F}{I}\\[6pt] R=\frac{(5-1{,}8)\ \text{V}}{0{,}02\ \text{A}}=\mathbf{160\ \Omega}\end{gathered}$$

   *[vlastní výpočet]*

5. **Proč modrý laser potřebuje víc než 5 V?** Úbytek 5–7 V [[13, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=14), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).
6. **PWM × analogové stmívání?** PWM drží barvu, analogové nebliká *[mimo podklady předmětu]*.
7. **Co musí mít budič laseru?** Měkký start, limit proudu, ESD ochranu, regulaci výkonu [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)
- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=3), [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8), [[13, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=14), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=18), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)
