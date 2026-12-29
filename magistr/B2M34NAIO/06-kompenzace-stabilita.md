# 6 – Kompenzace, stabilita a kompletní návrh OZ

Číslování tranzistorů je z přednášky [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15): M1 (−) a M2 (+) pár, M3/M4 PMOS zrcadlo, M5 zdroj páru, M6 PMOS 2. stupně, M7 jeho zátěž, M8 reference.

![Dvoustupňový OZ: číslování a funkce tranzistorů](magistr/B2M34NAIO/img/oz-cislovani.svg)

*Překresleno podle: [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15), bez číselných hodnot*

> **⚡ Rychlé shrnutí**
>
> - Bez kompenzace dva blízké póly a PM ≈ 0. $C_C$ je **rozštěpí**: $p_1\approx-\frac{1}{g_{m6}R_IR_{II}C_C}$, $p_2\approx-\frac{g_{m6}}{C_L}$ [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20).
> - Nula vpravo $z_1=+\frac{g_{m6}}{C_C}$ zvedá modul a ubírá fázi [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), *[vlastní úvaha]*.
> - $GB=\frac{g_{m1}}{C_C}$, $SR=\frac{I_5}{C_C}$. Pro PM 60°: $g_{m6}=10g_{m1}$ a $C_C\ge0{,}22C_L$ [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).
> - Pořadí návrhu: $C_C$ → $I_5$ → $S_{3,4}$ → $S_{1,2}$ → $S_5$ → $S_6$, $I_6$ → $S_7$ → kontrola zisku a výkonu [[6, s. 4–8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **OZ** | operační zesilovač |
| **PM** | fázová jistota neboli fázová bezpečnost (Phase Margin) |
| **GB** | součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) |
| **SR** | rychlost přeběhu výstupu, V/µs (Slew Rate) |
| **ICMR** | rozsah souhlasného vstupního napětí (Input Common-Mode Range) |
| **VDD** | kladné napájení |
| **VSS** | záporné napájení nebo zem |
| **MOSFET** | tranzistor řízený polem s izolovaným hradlem (Metal-Oxide-Semiconductor Field-Effect Transistor) |
| **PVT** | proces, napětí, teplota (Process, Voltage, Temperature) |
| **GBW** | totéž co GB, součin zisku a šířky pásma |
| **IC** | inverzní koeficient, míra inverze kanálu (Inversion Coefficient) |
| **ICC** | celkový odběr proudu |
| **WI** | slabá inverze (Weak Inversion) |
| **OTA** | transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud |
| **PSRR** | potlačení vlivu napájení (Power Supply Rejection Ratio) |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |

**Tohle je nejdůležitější kapitola předmětu:** dvě přednášky a jediný úplný návrhový příklad *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 4–8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Proč kompenzovat

Přednáška [[5, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=12): $L(s)=-A(s)F(s)$, $\dfrac{V_{OUT}}{V_{IN}}=\dfrac{A}{1+AF}$. Stabilní je obvod, u kterého $\lvert L(j\omega_{0^\circ})\rvert<1$, neboli [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13)

$$
\Phi_M=\arg[-A(j\omega_{0dB})F(j\omega_{0dB})]>0^\circ
$$

Fáze $-AF$ začíná na **180°** a póly ji snižují; $\Phi_M$ je to, co zbude při zisku 0 dB. Běžný zápis $PM=180^\circ+\angle AF$ říká totéž [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13), *[vlastní úvaha]*.

### Co je fázová jistota (Phase Margin)

**Fázová jistota, fázová bezpečnost a Phase Margin (PM, $\Phi_M$) jsou tři názvy téže věci.** Přednáška píše „fázová jistota“ [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13).

> [!tip] Definice jednou větou
>
> Fázová jistota říká, **kolik stupňů fáze chybí do −180° na kmitočtu, kde zisk smyčky klesne na 0 dB** (tedy na 1).

$$
\Phi_M=180^\circ+\angle AF(j\omega_{0dB})
$$

**Proč zrovna −180° a 0 dB:** zpětná vazba má výstup odečítat od vstupu. Když se ale signál ve smyčce zpozdí o 180°, minus se změní na plus a vazba začne vstupu pomáhat. Je-li na tomto kmitočtu zisk smyčky ještě aspoň 1, signál se po každém oběhu neztratí a obvod sám kmitá *[vlastní úvaha]*.

**Jak ji odečíst z Bodeho grafu** *[vlastní postup]***:**

1. V grafu zisku najdi kmitočet, kde křivka protne 0 dB.
2. Na stejném kmitočtu odečti fázi.
3. Přičti 180°.

**Příklad** (hodnoty z grafu v oddílu o Millerově kompenzaci): s $C_C$ je fáze při 0 dB asi −114°, takže $\Phi_M=180-114$ = **66°**. Bez $C_C$ je −178°, zbývají jen **2°** *[vlastní výpočet]*.

**Představa:** je to vzdálenost od okraje útesu. 60° znamená klidné ustálení, 45° mírné zakmitání, několik stupňů dlouhé kmitání a 0° trvalé oscilace. Přednáška chce nejméně 45°, nejlépe 60° [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14).

| PM | Chování |
|---|---|
| < 0° | osciluje |
| 45° | minimum podle přednášky [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14); překmit asi 23 % |
| **60°** | doporučený cíl [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14); překmit asi 9 % |
| ≥ 76° | prakticky bez překmitu |

Překmity platí pro ideální systém 2. řádu *[mimo podklady předmětu]*. Nejhorší případ je **sledovač**, F = 1 [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17).

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=12), [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Nekompenzovaný OZ

| Uzel | Odpor | Kapacita | Pól |
|---|---|---|---|
| dioda M3 | $R_1\approx1/g_{m3}$ | $C_{gs3}+C_{gs4}+C_{bd1}+C_{bd3}$ | vysoko |
| výstup 1. stupně (I) | $R_I=r_{ds2}\parallel r_{ds4}$ | $C_I=C_{gs6}+C_{bd2}+C_{bd4}$ | $p_1'=-\frac{1}{R_IC_I}$ |
| výstup (II) | $R_{II}=r_{ds6}\parallel r_{ds7}$ | $C_{II}=C_L+C_{bd6}+C_{bd7}$ | $p_2'=-\frac{1}{R_{II}C_{II}}$ |

Dva uzly mají velkou impedanci, póly jsou blízko sebe a PM ≈ 0 [[5, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15), [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17).

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15), [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Millerova kompenzace

![Malosignálový model dvoustupňového OZ](magistr/B2M34NAIO/img/oz-maly-signal.svg)

*Překresleno podle: [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19); $R_Z$ je navíc*

Na obrázku $R_1,C_1$ = $R_I,C_I$ a $R_2,C_L$ = $R_{II},C_{II}$ z přednášky [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19).

$C_C$ se Millerovým jevem tváří v uzlu I jako $C_C(1+g_{m6}R_{II})$ *[vlastní odvození podle* [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20)*]*. První pól klesne, druhý stoupne: **rozštěpení pólů** [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20). Z uzlových rovnic [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19):

$$
A(s)=\frac{g_{m1}g_{m6}R_IR_{II}\left(1-\frac{sC_C}{g_{m6}}\right)}{1+as+bs^2}
$$

$$
a=R_I(C_I+C_C)+R_{II}(C_{II}+C_C)+g_{m6}R_IR_{II}C_C\approx g_{m6}R_IR_{II}C_C
$$

Koeficient $b$ ze stejného slidu [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19):

$$
b=R_IR_{II}\left[C_IC_{II}+C_C(C_I+C_{II})\right]
$$

V koeficientu $a$ je na slidu překlep $C_I+C_{II}$ místo $C_I+C_C$ [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19) *[vlastní kontrola]*.

Pro vzdálené póly $p_1\approx-1/a$, $p_2\approx-a/b$; platí-li $C_{II}>C_C>C_I$ [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20):

| Veličina | Vztah [[5, s. 20–22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20) | Poznámka |
|---|---|---|
| Dominantní pól | $p_1\approx-\dfrac{1}{g_{m6}R_IR_{II}C_C}=-\dfrac{(g_{ds2}+g_{ds4})(g_{ds6}+g_{ds7})}{g_{m6}C_C}$ | Hz až kHz |
| Druhý pól | $p_2\approx-\dfrac{g_{m6}}{C_L}$ | výstup |
| Nula | $z_1=+\dfrac{g_{m6}}{C_C}$ | **pravá polorovina** |
| Šířka pásma | $GB=A_v\lvert p_1\rvert=\dfrac{g_{m1}}{C_C}$ | v rad/s, Hz po dělení $2\pi$ |
| Zrcadlový pól a nula | $p_3=-\dfrac{g_{m3}}{C_3}$, $z_3=-\dfrac{2g_{m3}}{C_3}$, $C_3\approx C_{gs3}+C_{gs4}$ | obvykle ≫ GB, malý vliv |

> [!important] Proč je nula vpravo špatná
>
> Nula v pravé polorovině **zvedá zisk, ale fázi ubírá**, jako by to byl pól [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), *[vlastní úvaha]*. Vzniká přímou cestou signálu přes $C_C$ dopředu, která na vysokých kmitočtech převáží invertující M6 *[vlastní úvaha]*.

### Fázová bezpečnost a volba $C_C$

$$
\Phi_M=90^\circ-\arctan\frac{GB}{\lvert p_2\rvert}-\arctan\frac{GB}{z_1}
$$

*Vlastní rozepsání podmínek z [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26) a [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10)*

Chci 60° a nulu desetkrát nad GB ($g_{m6}=10g_{m1}$): $\arctan0{,}1=5{,}7^\circ$, na $p_2$ zbývá 24,3°, tedy $\lvert p_2\rvert\ge2{,}2\,GB$ *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*, [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4):

$$
\boxed{g_{m6}\ge2{,}2\,g_{m1}\frac{C_L}{C_C}}\qquad\text{a s }g_{m6}=10g_{m1}:\quad\boxed{C_C\ge0{,}22\,C_L}
$$

Platí jen tehdy, když jsou ostatní póly nad 10 GB [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).

### Přenos bez kompenzace a s kompenzací

**Bez $C_C$** jsou v přenosu dva blízké póly [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16):

$$
A(s)=\frac{A_v}{\left(1+\frac{s}{\lvert p_1'\rvert}\right)\left(1+\frac{s}{\lvert p_2'\rvert}\right)},\qquad A_v=g_{m1}R_I\,g_{m6}R_{II}
$$

**S $C_C$** se póly rozejdou a přibude nula vpravo [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20):

$$
A(s)\approx\frac{A_v\left(1-\frac{s}{z_1}\right)}{\left(1+\frac{s}{\lvert p_1\rvert}\right)\left(1+\frac{s}{\lvert p_2\rvert}\right)}
$$

![Přenos OZ bez kompenzace a s ní](magistr/B2M34NAIO/img/oz-prenos-kompenzace.svg)

*Vlastní výpočet pro příklad z přednášky; $C_I$ = 0,2 pF je můj odhad*

| | bez $C_C$ | s $C_C$ = 3 pF |
|---|---|---|
| Póly | 136 kHz a 1,07 MHz (jen 8× od sebe) | **640 Hz** a **14 MHz** (22 000× od sebe) |
| Nula vpravo | není | 50 MHz |
| Zisk 0 dB | 33,5 MHz | **4,7 MHz** |
| Fázová bezpečnost | **2°** | **66°** |
| Sledovač | dlouho kmitá, překmit 94 % | ustálí se hned, překmit 3 % |

Hodnoty $g_{m1}$, $g_{m6}$, proudy a $\lambda$ jsou z [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14), zbytek *[vlastní výpočet]*.

**Jak graf číst:** každý pól ubere až 90° fáze. Bez $C_C$ oba póly uberou skoro celých 180° dřív, než zisk klesne na 0 dB, a na bezpečnost nic nezbude. S $C_C$ do 0 dB působí naplno jen první pól, druhý leží až za ním. **Cena je menší šířka pásma,** stejnosměrný zisk zůstane *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 20–22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Návrhový postup přednášky

Vstup: $A_v$, GB, SR, $C_L$, ICMR, rozkmit výstupu, $P_{diss}$, VDD, VSS a parametry $K'$, $V_T$, $\lambda$. $S=W/L$ [[5, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=11), [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).

1. **L** podle $\lambda$ (stejné pro všechny; delší L = větší zisk) [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).
2. **$C_C>0{,}22C_L$** [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).
3. **$I_5=SR\cdot C_C$** (nebo z doby ustálení $I_5\approx10\frac{V_{DD}+\lvert V_{SS}\rvert}{2T_s}C_C$, beru větší; na [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5) činitel $C_C$ chybí, bez něj nesedí jednotky).
4. **$S_3=S_4=\dfrac{I_5}{K_3'\left[V_{DD}-V_{in(max)}-\lvert V_{T03}\rvert_{max}+V_{T1min}\right]^2}$** z max. ICMR [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6).
5. **Kontrola zrcadlového pólu:** $\dfrac{g_{m3}}{2C_{gs3}}>10\,GB$, $C_{gs3}\approx0{,}67W_3L_3C_{ox}$ [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6).
6. **$g_{m1}=GB\cdot C_C$** (GB v rad/s!), $S_1=S_2=\dfrac{g_{m1}^2}{K_1'I_5}$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7).
7. **M5** z min. ICMR: $V_{DS5(sat)}=V_{in(min)}-V_{SS}-\sqrt{\frac{I_5}{K_1'S_1}}-V_{T1max}$, má být aspoň 100 mV; $S_5=\dfrac{2I_5}{K_5'V_{DS5(sat)}^2}$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7).
8. **M6:** $g_{m6}=\max\left(10g_{m1};\ 2{,}2g_{m1}\frac{C_L}{C_C}\right)$, $g_{m4}=\sqrt{2K_4'S_4\frac{I_5}2}$, $S_6=S_4\dfrac{g_{m6}}{g_{m4}}$ (z $V_{SG4}=V_{SG6}$) [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7).
9. **$I_6=\dfrac{g_{m6}^2}{2K_6'S_6}$**; ověřím i max. výstup: $V_{DS6(sat)}=\sqrt{\frac{2I_6}{K_6'S_6}}$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7).
10. **$S_7=\dfrac{I_6}{I_5}S_5$**; ověřím min. výstup [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8).
11. **Zisk a výkon:**

$$
A_v=\frac{2g_{m2}g_{m6}}{I_5(\lambda_2+\lambda_4)\,I_6(\lambda_6+\lambda_7)},\qquad P_{diss}=(I_5+I_6)(V_{DD}+\lvert V_{SS}\rvert)
$$

Zisk a výkon [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8). Na slidu je překlep $\lambda_2+\lambda_3$.

12. **Malý zisk?** Zmenším $I_5$, $I_6$ nebo zvětším $S_2$, $S_6$ a kontroly zopakuji. Nakonec simulace [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8).

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=11)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Příklad z přednášky

![OZ s výslednými rozměry](magistr/B2M34NAIO/img/oz-prednaska.svg)

*Překresleno podle: [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)*

**Zadání:** $A_v$ > 3000, VDD = 2,5 V, VSS = −2,5 V, GB = 5 MHz, SR > 10 V/µs, $C_L$ = 10 pF, PM = 60°, výstup ±2 V, ICMR −1 až 2 V, $P_{diss}$ ≤ 2 mW, L = 1 µm. $K_N'$ = 110, $K_P'$ = 50 µA/V², $V_T$ = 0,55–0,85 V, $\lambda_N$ = 0,04, $\lambda_P$ = 0,05 V⁻¹ [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9).

| Krok | Výpočet | Výsledek |
|---|---|---|
| $C_C$ | $0{,}22\cdot10$ = 2,2 pF | **3 pF** |
| $I_5$ | $10^7\cdot3\cdot10^{-12}$ | **30 µA** |
| $S_3=S_4$ | $\frac{30}{50(2{,}5-2-0{,}85+0{,}55)^2}=\frac{30}{50\cdot0{,}04}$ | **15** |
| $g_{m1}$ | $2\pi\cdot5\cdot10^6\cdot3\cdot10^{-12}$ | **94,25 µS** |
| $S_1=S_2$ | $\frac{94{,}25^2}{110\cdot30}$ = 2,7 (slide 2,79) | **3** |
| $V_{DS5(sat)}$ | $-1+2{,}5-\sqrt{\frac{30}{110\cdot3}}-0{,}85$ | 0,35 V |
| $S_5$ | $\frac{2\cdot30}{110\cdot0{,}35^2}$ | **4,5** |
| $g_{m6}$ | $10g_{m1}$ = 942,5 µS ($2{,}2g_{m1}\frac{C_L}{C_C}$ = 691 µS) | 942,5 µS |
| $g_{m4}$, $S_6$ | $\sqrt{50\cdot15\cdot30}$ = 150 µS; $15\cdot\frac{942{,}5}{150}$ | **94** |
| $I_6$ | $\frac{942{,}5^2}{2\cdot50\cdot94}$ | **95 µA** |
| $S_7$ | $4{,}5\cdot\frac{95}{30}$ = 14,25 | **14** |
| výstup dole | $\sqrt{\frac{2\cdot95}{110\cdot14}}$ = 0,35 V < 0,5 V | ✓ |
| $A_v$ | $\frac{2\cdot94{,}25\cdot942{,}5}{30\cdot0{,}09\cdot95\cdot0{,}09}$ | **7697** (77,7 dB) ✓ |
| $P_{diss}$ | $5\cdot125$ µW | **0,625 mW** ✓ |
| M8 | jako M5, $I_{ref}$ = 30 µA | **4,5** |

Volba $C_C$, $I_5$ a $S_3$ [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10); $g_{m1}$ a $S_1$ [[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11); $S_5$, $g_{m6}$ a $S_6$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12); $I_6$, $P_{diss}$ a $S_7$ [[6, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=13); výstup dole a $A_v$ [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14); M8 [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15).

**Moje kontrola:** GB = 31,4 Mrad/s, $p_2$ = 94 Mrad/s, $z_1$ = 314 Mrad/s → $\Phi_M=90-18{,}4-5{,}7$ = **66°** ✓. Podmínka offsetu: $\frac{S_6}{S_4}=6{,}27$, $\frac{2S_7}{S_5}=6{,}22$ ✓. S větví M8 je odběr 155 µA, tj. 0,775 mW *[vlastní odvození podle* [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*.

### Chyby na slidech

> [!warning] Ať tě nezmatou
>
> - **[[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10):** píše se, že nula má ležet desetkrát *níže* než GB. Musí být **výš** (tak je to i ve vzorcích) *[vlastní úvaha]*.
> - **[[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11):** $p_3$ je uveden 2,81·10⁹ rad/s (448 MHz). S $C_{ox}$ = 0,4 fF/µm² vychází 1,9·10¹⁰ rad/s (asi 3 GHz). Závěr $p_3\gg10\,GB$ platí v obou případech *[vlastní výpočet]*.
> - **[[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14):** v zápisu zisku je 92,45 µS, výsledek 7697 ale odpovídá správným 94,25 µS *[vlastní výpočet]*.
> - Závěr „2×W a 2×L zvýší zisk asi 20×“ [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14) předpokládá, že $\lambda$ klesne až na 0,01. Při $\lambda\propto1/L$ vyjde jen 4× *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10), [[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Nulovací odpor $R_Z$

Nulovací odpor je *[mimo podklady předmětu]*, ale je to běžná doplňující otázka.

V sérii s $C_C$ posune nulu na

$$
z=\frac{1}{C_C\left(\frac{1}{g_{m6}}-R_Z\right)}
$$

*Mimo přednášky: vlastní odvození z modelu na [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), když je $R_Z$ v sérii s $C_C$*

- $R_Z=1/g_{m6}$ → nula v nekonečnu (zmizí) *[vlastní výpočet]*.
- $R_Z>1/g_{m6}$ → nula vlevo, **přidává fázi** *[vlastní výpočet]*.
- $R_Z=\dfrac{C_L+C_C}{g_{m6}C_C}$ → nula vykrátí $p_2$ (citlivé na rozptyl) *[vlastní výpočet]*.

$R_Z$ se dělá MOSFETem v triodové oblasti, který sleduje $g_{m6}$ přes PVT. Alternativy: kaskódová (Ahujova) kompenzace nebo sledovač v cestě $C_C$ *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Souvislost SR a GBW

$$
SR=\frac{I_{TAIL}}{C_C}=\frac{2\cdot2\pi\,GBW}{(g_m/I_D)_1}
$$

*Vlastní odvození z [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*

Pár ve slabé inverzi má největší $g_m$ na proud, ale **nejhorší SR při daném GBW**. Větší SR při stejném GBW dostanu jen menším $g_m/I_D$ páru (větší proud, větší $C_C$) *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Druhý příklad: nízkopříkonový OZ metodou gm/ID (vlastní)

Stejný postup jako v přednášce, jen rozměry počítám přes IC, protože proudy jsou malé a kvadratický zákon tu neplatí *[vlastní úvaha]*.

**Zadání:** VDD = 2,5 V, $C_L$ = 2 pF, GBW ≥ 2 MHz, SR ≥ 1 V/µs, PM ≥ 60°, $A_0$ ≥ 80 dB, ICC ≤ 10 µA. $I_\square$ = 388,3 / 105,8 nA; $n$ = 1,355 / 1,496; $V_A$ ≈ 9·L (N) a 14·L (P) voltů (L v µm) *[vlastní zadání]*.

### Proudy, transkonduktance a PM

1. **$C_C$** ≥ 0,22·2 = 0,44 pF → volím **1 pF** (rezerva na parazity, dobrá shoda) *[vlastní odvození podle* [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4)*]*.
2. **$g_{m1}$** $=2\pi\cdot2\cdot10^6\cdot10^{-12}=12{,}6$ µS *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)*]*.
3. **$I_{TAIL}$** ≥ SR·$C_C$ = **1 µA** → $I_{D1}$ = 0,5 µA → $g_m/I_D$ = 25,1 V⁻¹ (WI, dosažitelné) *[vlastní odvození podle* [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5)*]*.
4. **$g_{m6}$** ≥ $2{,}2\,g_{m1}\frac{C_L}{C_C}=55$ µS → volím **75 µS**, $g_m/I_D$ = 15 V⁻¹ → $I_6$ = **5 µA** *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)*]*.
5. **$R_Z$** = 1/75 µS = **13,3 kΩ** *[mimo podklady předmětu]*.
6. **PM bez $R_Z$:** $\omega_T/p_2=12{,}6/37{,}5$ → 18,5°; $\omega_T/z=12{,}6/75$ → 9,5°; PM ≈ **62°**. S $R_Z$: ≈ **71°** *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*.
7. **Spotřeba:** 0,5 (bias) + 1 + 5 = **6,5 µA** ✓ *[vlastní odvození podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]*.
### Rozměry, zisk a rychlost přeběhu

8. **Rozměry** $W=I_DL/(I_\square IC)$ *[vlastní odvození podle* [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)*]*:

| Tranzistor | $I_D$ | IC | L | W | Pozn. |
|---|---|---|---|---|---|
| M1, M2 (N) | 0,5 µA | 0,16 | 1 µm | 7,9 µm | $g_m/I_D$ = 25 |
| M3, M4 (P) | 0,5 µA | 1,25 | 1 µm | 3,8 µm | stejné IC jako M6 → nulový syst. offset |
| M6 (P) | 5 µA | 1,25 | 1 µm | 38 µm | = 10× M3 |
| M8 (N, ref.) | 0,5 µA | 10 | 10 µm | 1,3 µm | m = 1 |
| M5, M7 (N) | 1 a 5 µA | 10 | 10 µm | 1,3 µm | m = 2 a 10 |

9. **Zisk:** $R_1=18\parallel28=10{,}96$ MΩ → $A_{V1}=138$ (42,8 dB). $R_2=18\parallel2{,}8=2{,}42$ MΩ → $A_{V2}=182$ (45,2 dB). $A_0$ = **88 dB** ✓ *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*.
10. **SR:** vnitřní 1 V/µs; na výstupu $(5-1)/2=2$ V/µs, rozhoduje vnitřní ✓ *[vlastní výpočet]*.
11. **Pól $p_1$** ≈ 80 Hz.

### Kontrola numerickým modelem a oprava

Model počítá s $C_1$ = 0,1 pF *[vlastní výpočet]*:

![Bodeho charakteristika](magistr/B2M34NAIO/img/oz-bode.svg)

*Vlastní výpočet; průběh s kompenzací a bez ní je na [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21)*

| Varianta | $f_T$ | PM |
|---|---|---|
| bez $C_C$ | 10,9 MHz | 1° |
| $C_C$ = 1 pF | 1,89 MHz | 61° |
| + $R_Z$ = 13,3 kΩ | 1,87 MHz | 70° |
| + $R_Z$ = 40 kΩ (vykrácení $p_2$) | 1,98 MHz | 87° |

> [!important] Oprava návrhu
>
> Průchod nulou je kvůli $p_2$ asi o 6 % níž než $g_{m1}/2\pi C_C$, takže **1,87 MHz požadavek 2 MHz těsně nesplní**. Zvýším proto $g_{m1}$ i $I_{TAIL}$ o 10 %: $g_{m1}$ = 13,8 µS, $I_{TAIL}$ = 1,1 µA, W₁ = 8,7 µm. Model pak dá $f_T$ ≈ 2,04 MHz a PM ≈ 69° s $R_Z$. U ruční volby proto počítej GBW s rezervou aspoň 10 % *[vlastní výpočet]*.

### Co zhorší stabilitu

> [!important] Souhrn
>
> Větší $C_L$ (u dvoustupňového OZ $p_2$ klesne, **zatímco u jednostupňového OTA větší $C_L$ stabilitu zlepší**) [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16), menší $g_{m6}$, menší $C_C$, větší $\beta$. Corner: menší $C_C$ a velké $g_{m1}$ [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## PSRR stručně

V přednášce je PSRR jen definováno [[5, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=7), následující rozbor je *[mimo podklady předmětu]*.

U dvoustupňového OZ s PMOS M6 je zdroj M6 na VDD. $C_C$ na vyšších kmitočtech spojí drain a hradlo M6, z tranzistoru je dioda, a zvlnění **VDD prochází na výstup** skoro se ziskem 1 už od nízkých kmitočtů (kolem $p_1$ začíná PSRR⁺ klesat). Pomůže kaskódová kompenzace nebo filtrace napájení *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
