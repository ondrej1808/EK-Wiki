# 10 Napájení

> [!important] Co musíš umět
>
> **Buck, boost, buck-boost, flyback, push-pull, LDO**: vzorec, výhody, kdy použít. Nakreslit **proudové smyčky** bucku a boostu a pravidla layoutu. **Sekvence napájení**, **PoE**, kondenzátory **X a Y**. Nejrozsáhlejší blok spolu s high speed.

> **⚡ Rychlá odpověď**
>
> | Topologie | $U_2$ | Kdy |
> |---|---|---|
> | Buck | $D\,U_1$ | $U_2<U_1$ [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2) |
> | Boost | $U_1/(1-D)$ | $U_2>U_1$; vypnutý neodpojí výstup [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9) |
> | Buck-boost | nahoru i dolů | Li-Ion → 3,3 V [[10, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=16) |
> | Flyback | $\frac{D}{n(1-D)}U_1$ | izolovaný, do ≈ 200 W [[10, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27), [[10, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31) |
> | Push-pull | podle převodu trafa | malé izolované napájení [[10, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=32), [[10, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=33) |
> | LDO | $U_2<U_1$, $\eta\approx U_2/U_1$ | malý rozdíl napětí a proud, nízký šum *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]* |
>
> - **Kritická smyčka:** buck C1–spínač–D1, boost spínač–D1–C2 *[vlastní odvození podle* [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*. 1 cm spoje ≈ 10 nH ≈ 1 V při 100 A/µs [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13).
> - **Layout:** malé smyčky, krátká společná GND, malý uzel SW, FB z výstupního kondenzátoru, pod cívkou nic [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14), [[12, s. 61–64]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).
> - **Sekvence:** sekvencer nebo PMIC [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46), vypínat opačně *[vlastní úvaha]*. RC v EN je špatně, neřeší vypnutí [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42).
> - **PoE:** detekce **25,5 kΩ** [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57) → klasifikace → zapnutí, provoz 44–57 V [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52), 15,4 W (PoE+ 30 W) [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55).
> - **X** = L–N, rozdílové rušení, při průrazu vypadne pojistka. **Y** = k PE, souhlasné rušení, průraz ohrozí člověka [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=16), [[10, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27), [[10, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31), [[10, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=32), [[10, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=33), [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41), [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46), [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49), [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52), [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55), [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 61–64]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2)

## 1. Topologie

![Buck a boost se smyčkami proudu](magistr/B2M34ZETA/img/menice.png)

*Obrázek překreslen podle* [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13) *(buck),* [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7) *(boost)*

| Topologie | $U_2$ (ideální) | Oddělení | Kdy | Účinnost v podkladech |
|---|---|---|---|---|
| **LDO / lineární** | $U_2<U_1$, $\eta\approx U_2/U_1$ | ne | malý rozdíl napětí, malý proud, nízký šum | – |
| **Step-down (buck)** | $D\,U_1$ | ne | $U_2<U_1$ | 85–95 % [[10, s. 22–26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=22) |
| **Step-up (boost)** | $U_1/(1-D)$ | ne | $U_2>U_1$ | 85–92 % [[10, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=10), [[10, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=24) |
| **Buck-boost** | nahoru i dolů | ne | Li-Ion 3,0–4,2 V → 3,3 V [[10, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=16) | – |
| **Flyback** | $\frac{D}{n(1-D)}U_1$ | **ano** | síť, víc výstupů, do ≈ 200 W | – |
| **Push-pull** (SN6505) | podle převodu trafa | **ano** | malé izolované napájení | ≈ 80 % [[10, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=34) |

*Vztahy: buck* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*, boost* [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*, flyback* [[10, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31)*, LDO* *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*

**Synchronní** měnič má místo diody tranzistor, ubude ztráta $U_F I$ [[10, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=17), [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4). V měření: s diodou 90–92 %, synchronní 94–95 % [[10, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=25), [[10, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=26).

**Boost vypnutím neodpojí výstup** (proud teče L1 → D1), proto potřebuje sériový spínač, např. SIP32510 [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9).

**Flyback** je izolovaný buck-boost: energie se v první fázi uloží do **magnetizační indukčnosti**, ve druhé se předá na výstup. Minus: větší trafo, zvlnění, EMI [[10, s. 27–31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27).

![Zapojení flybacku](magistr/B2M34ZETA/img/flyback.png)

*Zapojení překresleno podle* [[10, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27)

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9), [[10, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=10), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=17), [[10, s. 22–26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=22), [[10, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=24), [[10, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=25), [[10, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=26), [[10, s. 27]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27), [[10, s. 27–31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=27), [[10, s. 31]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31), [[10, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=34), [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2)

## 2. LDO × spínaný

Příklad z přednášky: z ≈ 24 V na 9 V, 100 mA: lineární ztratí **1,5 W**, spínaný ≈ **0,3 W** [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49). Lineární pak kvůli chlazení zabere větší plochu [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49).

$$\begin{gathered}P_{LDO}=(U_1-U_2)I\\[6pt] P_{SMPS}=P_{out}\left(\frac1\eta-1\right)\end{gathered}$$

*Vlastní odvození z příkladu* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*, účinnost měřená* [[10, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=25)

Správně navržený step-down ruší málo, problém dělá špatný layout [[10, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=50).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=25), [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49), [[10, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=50)

## 3. Pravidla DPS pro měniče

- Uzel SW: **dU/dt ≈ 1000 V/µs**. Smyčky: **dI/dt ≈ 100 A/µs**. Spoj má ≈ 10 nH/cm, takže **1 cm ≈ 1 V** špičky [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13).
- **Co nejmenší smyčky a krátká společná GND** mezi C1, D1 (nebo U1) a C2 [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
- Žádný citlivý spoj (hlavně FB) u SW a cívky [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
- **FB** ber **z výstupního kondenzátoru** směrem k zátěži, ne od cívky [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
- Pod cívkou nic nevést, GND vrstva hned pod výkonovou, prokovy zdvojit [[12, s. 61–64]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).
- Měnič „kope zpátky“ do vstupu: **ferit + kondenzátor** na vstupu [[10, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38).

![Vedení zpětné vazby FB](magistr/B2M34ZETA/img/layout_fb.png)

*Vlastní schéma podle* [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14)

> [!warning] Která smyčka je nejhorší
>
> Slidy vypisují smyčky s cívkou (C1-L1-C2 a D1-L1-C2) [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14). Proud cívkou je ale spojitý, skokově se mění proud ve smyčce **bez cívky**: u bucku **C1–spínač–D1**, u boostu **spínač–D1–C2**. Tu udělej nejmenší *[vlastní odvození podle* [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*.

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14), [[10, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 61–64]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## 4. Dimenzování

$$\begin{gathered}\text{buck: }D=\frac{U_2}{U_1}\\[6pt] L=\frac{(U_1-U_2)D}{f\,\Delta I}\\[6pt] I_{L,max}=I_2+\frac{\Delta I}{2}\end{gathered}$$

*Vztahy* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*, zapojení* [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)

$$\begin{gathered}\text{boost: }D=1-\frac{U_1}{U_2}\\[6pt] I_L=\frac{I_2}{1-D}\\[6pt] L=\frac{U_1D}{f\,\Delta I}\end{gathered}$$

*Vztahy* [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*, zapojení* [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7)

Zvlnění $\Delta I=r\,I$, volí se $r$ = 0,2–0,5 [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md). Saturační proud cívky musí být větší než $I_{L,max}$ i při náběhu [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md). Pokles L o 10 % je hranice saturace podle Würthu [[12, s. 81]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

**Napětí z děliče:** $U_2=U_{REF}\left(1+\frac{R_1}{R_2}\right)$ [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5). TPS54540 ($U_{REF}$ 0,8 V) s 16k/5k1 → **3,31 V** [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 81]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)

## 5. Zapínání, spínače a sekvence

![Sekvence napájení](magistr/B2M34ZETA/img/sekvence.png)

*Vlastní schéma, zapínací sekvence* [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41)*, řízené vypínání* [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46)

| Řešení | Hodnocení |
|---|---|
| RC článek do EN | **špatně**: neřeší vypínání, u měkkého zdroje se pořadí změní [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=43) |
| PG prvního → EN druhého | lepší, ale PG u měkkého zdroje kmitá [[10, s. 44]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=44), [[10, s. 45]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=45) |
| **Sekvencer** (ADM1086), dohled nad vstupem, µP, integrovaný **PMIC** | správně: řídí zapnutí i **vypnutí** [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46) |

K tomu UVLO (nezapnout, dokud není vstup dost vysoko) a dostatek kapacity na vstupu [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46). Spínače s **řízenou strmostí** (SIP32510, SiP32429) omezí náběhový proud [[10, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=39), [[10, s. 40]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=40).

Náběhový proud: 12 V / (0,05 + 0,5) Ω ≈ **22 A** dokáže zničit ferit na vstupu [[12, s. 43]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=39), [[10, s. 40]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=40), [[10, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41), [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=43), [[10, s. 44]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=44), [[10, s. 45]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=45), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 43]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## 6. Filtrace a EMC

| Typ rušení | Cesta | Lék |
|---|---|---|
| **Rozdílové** (DM) | tam jedním, zpět druhým vodičem | C mezi vodiče, ferit, LC, kondenzátor X |
| **Souhlasné** (CM) | oběma stejně, zpět zemí | proudově kompenzovaná tlumivka, kondenzátor Y |

*Tabulka podle* [[12, s. 31]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 42]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)

Test: nasaď na kabel feritovou klapku. Pomohla → rušení je souhlasné [[12, s. 31]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

$$\begin{gathered}A=20\log\frac{Z_A+Z_F+Z_B}{Z_A+Z_B}\\[6pt] f_0=\frac{1}{2\pi\sqrt{LC}}\approx\frac{f_{sw}}{10}\end{gathered}$$

*Útlum* [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*, mezní kmitočet* [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

Příklad: $Z_A+Z_B$ = 20 Ω, chci 22 dB → ferit ≈ 220 Ω [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md). Topologie: **L patří k nízké impedanci, C k vysoké** [[12, s. 42]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md). V přednášce vstupní filtr snížil rušení o **30 dB** [[10, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38).

Rychlé IO: přívod přes ferit a **100 nF ke každému napájecímu pinu** [[10, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=51).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38), [[10, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=51), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 31]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 42]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## 7. PoE

| Krok | Napětí |
|---|---|
| Detekce (odpor **25,5 kΩ** [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57)) | 2,8–10 V |
| Klasifikace (proud určí třídu) | 15,5–20,5 V |
| Zapnutí | do 42 V |
| Provoz | **44–57 V** [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52) |
| Vypnutí | pod 30 V |

*Tabulka podle* [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55)

| Třída | 0 | 1 | 2 | 3 | 4 (PoE+) |
|---|---|---|---|---|---|
| Výkon zdroje | 15,4 W | 4 W | 7 W | 15,4 W | 30 W |

*Tabulka podle* [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55)

**PSE** napájí, **PD** odebírá. Napájení jde po volných párech (4,5 + a 7,8 −), nebo po datových přes **středy transformátorů** [[10, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=53), [[10, s. 54]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=54). Bez detekce se 48 V nepustí, takže běžný přístroj neshoří. Správný název je Power **over** Ethernet (slidy mají „On“) *[vlastní úvaha]* [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=52), [[10, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=53), [[10, s. 54]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=54), [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55), [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57)

## 8. Síťový filtr, kondenzátory X a Y

![Síťový odrušovací filtr](magistr/B2M34ZETA/img/sitovy_filtr.png)

*Obrázek překreslen podle* [[10, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=65)*, třídy X a Y* [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)

| | **X** | **Y** |
|---|---|---|
| Zapojení | L–N | L nebo N – **PE** |
| Tlumí | rozdílové rušení | souhlasné rušení |
| Při průrazu | zkrat, vypadne pojistka | **napětí na kostře, úraz** |
| Třídy (impulz) | X1 4 kV, X2 2,5 kV, X3 1,2 kV | Y1 8 kV, Y2 5 kV, Y3 nižší |
| Typická hodnota | 100 nF | jednotky nF (omezuje unikající proud) [[10, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=65) |

*Tabulka podle* [[10, s. 67–69]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)

Y smí nahradit X, **opačně ne** *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=65), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67), [[10, s. 67–69]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)

## Typické chyby

- Vstupní kondenzátor bucku daleko od spínače [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
- FB vedený pod cívkou [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
- Cívka vybraná podle $I_{rms}$ bez kontroly saturace [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).
- Kondenzátor X na místě Y [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 80]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## Cvičné otázky (AI)

1. **Napiš $U_2$ bucku a boostu.** $DU_1$; $U_1/(1-D)$ [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2).
2. **Proč boost potřebuje odpojovač?** Přes L a D je výstup trvale spojen se vstupem [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9).
3. **Kde vzít FB?** Na výstupním kondenzátoru u zátěže, daleko od SW [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14).
4. **Kolik voltů udělá 1 cm spoje při 100 A/µs?** 1 V *[vlastní výpočet podle* [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)*]*.

   Spoj má asi 10 nH na centimetr [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13):

   $$\begin{gathered}U=L\,\frac{\Delta I}{\Delta t}\\[6pt] U=10\ \text{nH}\cdot100\ \text{A/µs}=\mathbf{1\ V}\end{gathered}$$

   *[vlastní výpočet]*

5. **Proč nestačí RC v EN?** Neřídí vypnutí a u měkkého vstupu se pořadí rozhodí [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=43).
6. **X × Y?** L–N, bezpečná porucha × k PE, porucha ohrozí člověka [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67).
7. **Jak PoE pozná zařízení?** Naměří 25,5 kΩ při 2,8–10 V, pak klasifikuje [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55), [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57).
8. **Kdy LDO?** Malý úbytek a proud, nebo požadavek na nízký šum [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49), [[10, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=50).

**Zdroje ke kapitole**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7), [[10, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=8), [[10, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=9), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=14), [[10, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=42), [[10, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=43), [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49), [[10, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=50), [[10, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=55), [[10, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=57), [[10, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2)
