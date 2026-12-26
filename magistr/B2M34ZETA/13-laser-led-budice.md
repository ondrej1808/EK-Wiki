# 13 Budiče laserových diod a LED

> [!important] Co musíš umět
>
> L-I charakteristiku laseru a **prahový proud**, proč se reguluje **světelný výkon (APC)** přes monitorovací fotodiodu, požadavky na budič a tři způsoby buzení LED včetně výpočtu R.

> **⚡ Rychlá odpověď**
>
> - **L-I charakteristika:** pod prahem $I_{th}$ svítí jen jako LED, nad prahem výkon roste lineárně: $P_{opt}=\eta_d\,(I-I_{th})$.
> - **Teplota:** $I_{th}$ roste, takže při stálém proudu výkon klesá; roste i vlnová délka.
> - **APC** = regulace na stálý výkon podle proudu monitorovací fotodiody, $I_{MD}=U_{REF}/R_M$. **ACC** drží jen proud, při ochlazení výkon vzroste a může laser zničit.
> - **Budič laseru:** dost napětí (červený 2–3 V, modrý 5–7 V), regulace podle světla, DC i pulzy, pomalý náběh bez překmitu, omezení proudu, ESD ochrana.
> - **LED se budí proudem:**
>   - odpor $R=(U_{CC}-U_F)/I$: nejlevnější, proud závisí na napájení
>   - lineární zdroj $I=(U_B-U_{BE})/R_E$: stálý proud, neruší, ztráty
>   - spínaný budič $I=U_{SENSE}/R_{SENSE}$: účinný, ale cívka a EMC

Zdroj: [13_ZET_laser_led_drv.pdf, slidy 2–25](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=2).

## Laserová dioda (13/2–15)

Pod prahem $I_{th}$ svítí jen jako LED, nad prahem výkon roste strmě a lineárně:

$$P_{opt}=\eta_d\,(I-I_{th})$$

*Vlastní odvození z charakteristiky [Přednáška 13, s. 9](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9) a strmosti [Přednáška 13, s. 8](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)*

| Typ | λ | $I_{th}$ / $I_{op}$ | $U_{op}$ | Strmost η |
|---|---|---|---|---|
| RLD-78 | 785 nm | 25 / 45 mA | 1,9 V | 0,2 mW/mA |
| SLD1121VS | 670 nm | 40 / 50 mA | 2,2 V | 0,45 mW/mA |
| SLD3237VF | 405 nm | 50 / 260 mA (150 mW) | 5,5 V | 1,6 mW/mA |

- **S teplotou roste $I_{th}$** (při stejném proudu klesne výkon) a roste vlnová délka (≈ 0,2–0,25 nm/K, odečteno z grafů).
- V pouzdru bývá **monitorovací fotodioda (MD)**, její proud je úměrný výkonu.
- Laser je **velmi citlivý**: snese v závěru jen ≈ 2 V a nadproud ho zničí i během krátké špičky.

## ACC × APC

![Teplotní závislost laseru a regulace APC](magistr/B2M34ZETA/img/laser_apc.png)

*Překresleno podle: [Přednáška 13, s. 9](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9) (charakteristika); regulace zjednodušená z [Přednáška 13, s. 19](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)*

| | ACC (konstantní proud) | **APC (konstantní výkon)** |
|---|---|---|
| Reguluje | $I_{LD}$ | $I_{MD}$, tedy světlo |
| Teplota | výkon kolísá | výkon stálý |
| Riziko | při ochlazení výkon **vzroste** a může zničit zrcadla | při poruše MD roste proud, nutný **limit proudu** |

Odpor $R_M$ u fotodiody nastaví výkon: $I_{MD}=U_{REF}/R_M$.

*Vlastní odvození z zapojení [Přednáška 13, s. 19](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)*

## Požadavky na budič (13/16)

1. Dost napětí: červený laser 2–3 V, **modrý 5–7 V**.
2. Regulace podle světelného výkonu.
3. DC i pulzní provoz.
4. **Pomalý náběh** bez překmitu, omezení proudu.
5. ESD ochrana (na stole zkratuj vývody).

Příklady iC-Haus (13/17–21): iC-WJB ($R_{SET}$, $C_I$ 470 nF, hlídání, měkký start), iC-WKL, WKM, WKP. Liší se podle zapojení LD a MD v pouzdru (**typy N, P, M** = společná katoda, anoda nebo kombinace).

## Buzení LED (13/22–25)

![Tři způsoby buzení LED](magistr/B2M34ZETA/img/led_buzeni.png)

*Překresleno podle: [Přednáška 7, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5) (a); [Přednáška 13, s. 23](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23) (c). Mimo přednášky: (b) obecné zapojení zdroje proudu*

LED se budí **proudem**: malá změna napětí udělá velkou změnu proudu a $U_F$ s teplotou klesá.

| Způsob | Vztah | Plus | Minus |
|---|---|---|---|
| Předřadný odpor | $I=(U_{CC}-U_F)/R$ | nejlevnější | proud závisí na $U_{CC}$, ztráty |
| Lineární zdroj proudu | $I=(U_B-U_{BE})/R_E$ | stálý proud, neruší | ztráty na tranzistoru |
| **Spínaný budič** | $I=U_{SENSE}/R_{SENSE}$ | účinný, výkonové LED | cívka, EMC |

*Vlastní odvození ze zapojení: odpor [Přednáška 7, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5); spínaný budič [Přednáška 13, s. 23](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23). Mimo přednášky: zdroj proudu s tranzistorem*

| Obvod | Topologie | Hodnoty ze slidu |
|---|---|---|
| CAV4201 | buck | $R_{SET}$ 10k → 300 mA, L 33 µH |
| MAX16822 | hysterezní buck, snímání v kladné větvi | DIM, NTC |
| ZXLD1370 | buck / boost / buck-boost | $R_S$ 0,1 Ω, 1 A, termistor |

- **Stmívání PWM** zachová barvu (LED má vždy jmenovitý proud). Analogové je bez blikání, ale barva se mírně posune (mimo podklady).
- **Termistor** má být **tepelně spojený s LED**, při přehřátí budič sníží proud.
- LED v **sérii** mají stejný proud; paralelně jen s vlastním odporem nebo zdrojem.

## Typické chyby

- Laser z laboratorního zdroje bez pomalého náběhu.
- Záměna typu pouzdra N/P a budiče.
- Boost budič bez ochrany proti rozpojené LED: výstupní napětí vyletí nahoru.

## Cvičné otázky (AI)

1. **Proč APC?** Prahový proud závisí na teplotě, při stálém proudu by výkon kolísal.
2. **K čemu je MD?** Měří světelný výkon pro zpětnou vazbu.
3. **Proud SLD1121VS pro 3 mW?** 40 + 3/0,45 ≈ 46,7 mA.
4. **R pro červenou LED 1,8 V, 20 mA, 5 V?** 160 Ω.
5. **Proč modrý laser potřebuje víc než 5 V?** Úbytek 5–7 V.
6. **PWM × analogové stmívání?** PWM drží barvu, analogové nebliká.
7. **Co musí mít budič laseru?** Měkký start, limit proudu, ESD ochranu, regulaci výkonu.
