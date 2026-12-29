# 20 Mikropříkonové obvody, slabá inverze, napěťové reference

**Značení (podle přednášky):** $U_{T0}$ prahové napětí, $U_T = kT/q$ = 25,9 mV teplotní napětí, $n = 1+C_d/C_{ox}$ (1,2–1,6) strmostní činitel, $\beta = \mu C_{ox}W/L$ (proudový činitel tranzistoru, ne zesílení BJT) [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), *[vlastní výpočet]*.

Zkouškové odpovědi k tomuto tématu: [otázky 21–25](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

## Silná a slabá inverze

| | Silná ($U_{GS}>U_{T0}$) | Slabá ($U_{GS}<U_{T0}$) |
|---|---|---|
| mechanismus | drift | difuze *[mimo podklady předmětu]* |
| proud v saturaci | $\dfrac{\beta}{2n}(U_G-nU_S-U_{T0})^2$ | $I_{D0}\,e^{\frac{U_G}{nU_T}}e^{-\frac{U_S}{U_T}}$ [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10) |
| $g_m$ | $\sqrt{2\beta I_D/n}$ | $\dfrac{I_D}{nU_T}$ [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10) |
| saturace od | $U_{DSsat} = \sqrt{2I_D/(n\beta)}$ | 3–4 $U_T\approx100$ mV [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16) |

$I_{D0}\approx2n\beta U_T^2e^{-U_{T0}/(nU_T)}$. Úplný vztah ve slabé inverzi má místo $e^{-U_S/U_T}$ rozdíl $e^{-U_S/U_T}-e^{-U_D/U_T}$ [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10).

**Odvození $g_m$:** derivace exponenciály podle $U_G$ *[vlastní výpočet]* dá

$$
\boxed{\frac{g_m}{I_D} = \frac{1}{nU_T}}
$$

*Zdroj: [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10)*

Porovnání účinnosti $g_m/I_D$ *[vlastní výpočet]*:

- slabá inverze, $n = 1{,}3$: 29,8 V⁻¹,
- bipolární tranzistor, $1/U_T$: 38,7 V⁻¹,
- silná inverze, $\frac{2}{U_{GS}-U_{T0}}$: např. 10 V⁻¹ při 0,2 V.

Podprahová strmost (minimum při 300 K je 60 mV/dekádu) *[vlastní výpočet]*:

$$
S = nU_T\ln10\approx77\ \text{mV/dekádu}
$$

![Přechod mezi slabou a silnou inverzí](magistr/B2M31IASA/img/slaba_inverze.png)

*Vlastní graf podle: [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12); [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)*

(V grafu je $U_T$ na vodorovné ose vlevo prahové napětí a $U_t$ teplotní.) [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12)

**Inverzní koeficient:**

$$
\boxed{IC = \frac{I_D}{I_{lim}}}
$$

$$
I_{lim} = 2n\beta U_T^2 = \underbrace{2nU_T^2\mu C_{ox}}_{I_{norm}}\cdot\frac WL
$$

*Zdroj: [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13)*

| Oblast | IC | Jak ji nastavit | Vlastnost |
|---|---|---|---|
| slabá | < 0,1 | velké W/L (20/1 µm), malý proud | největší $g_m/I_D$, malá rychlost [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13) |
| střední | 0,1–10 | | dobrý kompromis pro mikropříkon [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), *[vlastní úvaha]* |
| silná | > 10 | malé W/L (1/20 µm) | rychlost, souběh proudů [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13) |

Jeden vztah pro všechny oblasti (EKV): $\dfrac{I_F}{I_{lim}} = \left[\ln\left(1+e^{(U_P-U_S)/2U_T}\right)\right]^2$, $U_P = (U_G-U_{T0})/n$ [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7).

**Příklad:** $n = 1{,}3$, $\mu C_{ox} = 200$ µA/V², W/L = 10, $I_D = 100$ nA *[vlastní výpočet]*:

$$
I_{lim} = 2\cdot1{,}3\cdot(25{,}85\ \text{mV})^2\cdot2\ \text{mA/V}^2 = 3{,}5\ \mu\text{A}
$$

$$
IC = \frac{0{,}1}{3{,}5} = 0{,}03
$$

Je menší než 0,1, tedy slabá inverze *[vlastní výpočet]*.

**Slabá inverze, shrnutí:**

- **+** exponenciála (platí translineární princip), nejmenší $U_{DSsat}$ a $U_{GS}$, největší $g_m/I_D$, nejmenší rozptyl napětí [[1, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17),
- **−** největší rozptyl proudu, malá rychlost $f_T\approx\dfrac{\mu U_T}{2\pi L^2}$, větší proudový šum $S_{Id} = 2nkTg_m$ [[1, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16).

Nastavuje se vždy **proudem**, ne napětím. Pozor na „hump effect“: okrajové parazitní kanály s nižším prahem zhoršují souběh ve slabé inverzi; pomáhá dělení na paralelní jednotky nebo kruhový tranzistor *[vlastní úvaha]*, [[2, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=22).

**Zdroje ke kapitole**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12), [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), [[1, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)
- [2] DELLEA, M. *Weak-Inversion in Analog Design*: [[2, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=22)
- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Meze příkonu

- Číslicové obvody: $P = fCU_{DD}^2$. Analog: statický příkon $U_{DD}I$ [[1, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=6).
- Teoretické minimum na jeden pól: $P_{min} = 8kTf\,\dfrac{U_{DD}}{U_{pp}}\cdot\dfrac SN$. Každých +10 dB odstupu stojí 10× větší příkon, proto má signál co nejdříve dosáhnout plného rozkmitu a architektura má být co nejjednodušší [[2, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=5), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=6)
- [2] DELLEA, M. *Weak-Inversion in Analog Design*: [[2, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Zrcadlo a diferenční pár: který režim

$$
\text{zrcadlo:}\quad\sigma\left(\frac{\Delta I_D}{I_D}\right) = \sqrt{\sigma_\beta^2+\left(\frac{g_m}{I_D}\sigma_T\right)^2}
$$

$$
\text{pár:}\quad\sigma(\Delta U_G) = \sqrt{\sigma_T^2+\left(\frac{I_D}{g_m}\sigma_\beta\right)^2}
$$

*Zdroj: [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15); [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)*

> [!important] Pravidlo
>
> **Proudové zrcadlo → silná inverze** (malé $g_m/I_D$ zmenší chybu proudu). **Diferenční pár → slabá inverze** (velké $g_m/I_D$ zmenší offset a šum) [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

Příklad pro $\sigma_\beta$ = 2 %, $\sigma_T$ = 5 mV: chyba proudu klesá z více než 10 % (IC = 0,01) k 2 % (IC = 100) *[vlastní výpočet]*, [[2, s. 17]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17).

Převodní charakteristika páru:

| Režim | Vztah | Chyba linearity 1 % |
|---|---|---|
| slabá | $I_{od} = I_0\tanh\dfrac{U_{id}}{2nU_T}$ | $U_{id}\approx0{,}35\,nU_T$ [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18) |
| silná | $I_{od} = I_0\,x\sqrt{2-x^2}$, $x = U_{id}/U_{DSsat}$ | $x\approx0{,}2$; rozsah roste s $\sqrt{IC}$ [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18) |

**Zdroje ke kapitole**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17), [[1, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18)
- [2] DELLEA, M. *Weak-Inversion in Analog Design*: [[2, s. 17]](https://moodle.fel.cvut.cz/pluginfile.php/584335/mod_resource/content/2/Weak-inversion_in_analog_design.pdf#page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Millerovský OZ

![Dvoustupňový OZ s Millerovou kompenzací](magistr/B2M31IASA/img/oz_miller.svg)

*Překresleno podle: [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19)*

| Parametr | Vztah |
|---|---|
| zisk | $\dfrac{g_{m1}}{g_{ds2}+g_{ds4}}\cdot\dfrac{g_{m5}}{g_{ds5}+g_{dsb2}}$ [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25) |
| pásmo | $GBW = \dfrac{g_{m1}}{2\pi C_c}$, druhý pól $\dfrac{g_{m5}}{2\pi C_L}$ *[vlastní výpočet]* |
| přeběh | $\dfrac{I_0}{C_c}$ *[vlastní výpočet]* |
| spotřeba | $U_{DD}(I_{bias}+I_0+I_{b2})$ *[vlastní výpočet]* |

- **Vstupní pár M1, M2:** slabá inverze. NMOS pro souhlasné napětí v horní polovině napájení, PMOS v dolní [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17), [[1, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=21).
- **Zrcadla M3, M4 a Mb:** silná inverze. Parazitní pól $g_{m3}/C_{gs3}$ musí být vysoko nad GBW. Dlouhý kanál M4 zvětší zisk a PSRR [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), *[vlastní úvaha]*, *[mimo podklady předmětu]*.
- $C_c$ sníží první pól, posune druhý výš a přidá nulu v pravé polorovině *[mimo podklady předmětu]*.

Podrobný rozbor, příklad a postup návrhu: [otázka 23](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

**Zásady mikropříkonového návrhu:** málo proudových větví, velké odpory nahradit tranzistory nebo SC, spínat bloky jen na dobu měření, třída AB na výstupu, adaptivní předpětí kvůli malému $SR$. Mikropříkonové OZ mají příkon 10 µW až jednotky mW a $f_T$ 0,2–10 kHz ([[45, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=8)) *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17), [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19), [[1, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=20), [[1, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=21), [[1, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=25)
- [45] *Operační zesilovače*: [[45, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1-OA_1b.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Referenční zdroj band-gap

![Blokový diagram a teplotní závislosti](magistr/B2M31IASA/img/bandgap_blok.svg)

*Překresleno podle: [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30)*

$$
\boxed{U_{REF} = U_{EB}+K\,\Delta U_{EB}}
$$

$$
\Delta U_{EB} = \frac{kT}{q}\ln\left(\frac{A_2}{A_1}\cdot\frac{I_{C1}}{I_{C2}}\right)
$$

*Zdroj: [[1, s. 29–30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)*

- $U_{EB}\approx650$ mV při 300 K, **klesá** asi −2 mV/K [[1, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28),
- $\Delta U_{EB}$ **roste**: poměr hustot 10 → 60 mV a +0,198 mV/K; poměr 8 → 53,8 mV a +0,179 mV/K [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29), *[vlastní výpočet]*.

Podmínka nulového teplotního koeficientu pro poměr 8 *[vlastní výpočet]*:

$$
-2+K\cdot0{,}179 = 0
$$

$$
K = \frac{2}{0{,}179} = 11{,}2
$$

$$
U_{REF}\approx0{,}65+11{,}2\cdot0{,}0538 = 1{,}25\ \text V
$$

Hodnota je blízká napětí zakázaného pásu křemíku extrapolovanému na 0 K ($U_{G0}$ = 1,205 V), odtud název [[1, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=27).

**CMOS realizace:**

![CMOS realizace band-gap](magistr/B2M31IASA/img/bandgap_cmos.svg)

*Překresleno podle: [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32)*

OZ vyrovná vstupy, na $R_2$ je $\Delta U_{EB}$, tentýž proud teče přes $R_3$ [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32), *[vlastní výpočet]*:

$$
\boxed{U_{REF} = U_{EB1}+\frac{R_3}{R_2}\,\Delta U_{EB}}
$$

*Zdroj: [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32)*

T1, T2 jsou parazitní vertikální PNP v n-jámě (β ≈ 10, $r_b$ ≈ 1 kΩ, proud 1–100 µA). Teplotní koeficient nastaví poměr $R_3/R_2$, rozptyl odstraní trimování, spotřeba 10–100 µA [[1, s. 31]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=31), [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32).

**Skutečné vlastnosti:** nulový stabilní stav (nutný startovací obvod), zákmity při startu, teplotní závislost odporů, odchylky BJT od ideální exponenciály, parabolické zakřivení $U_{REF}(T)$ [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33).

> [!warning] Mimo podklady
>
> Typická zbytková závislost je 10–50 ppm/K. Hlavní chyba v CMOS bývá offset OZ, zesílí se asi $(1+R_3/R_2)$krát (1 mV → 12 mV). Pod 1,2 V napájení se místo napětí sčítají proudy PTAT a CTAT do odporu *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=27), [[1, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=28), [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29), [[1, s. 29–30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29), [[1, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=30), [[1, s. 31]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=31), [[1, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=32), [[1, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=33)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Zdroj proudu PTAT

![Zdroj proudu PTAT](magistr/B2M31IASA/img/ref_ptat.svg)

*Mimo přednášky (obecné znalosti); princip $\Delta U_{EB}$: [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)* *[mimo podklady předmětu]*

Zrcadlo M3, M4 vnutí oběma větvím stejný proud. T2 má $N$krát větší plochu *[mimo podklady předmětu]*.

1. $U_{BE1} = U_{BE2}+IR$ *[vlastní výpočet]*
2. $IR = U_T\ln\frac{I}{I_S}-U_T\ln\frac{I}{NI_S}$ *[vlastní výpočet]*

$$
\boxed{I = \frac{U_T\ln N}{R}}
$$

*Mimo přednášky (obecné znalosti)* *[mimo podklady předmětu]*

Proud je úměrný absolutní teplotě a **nezávisí na napájení**. Pro $N = 8$ a 10 µA vyjde $R = 5{,}38$ kΩ. I tento obvod má druhý stabilní stav $I = 0$ a potřebuje startovací obvod *[vlastní výpočet]*, *[mimo podklady předmětu]*.

> [!warning] Mimo podklady
>
> Obdoba jen z MOS tranzistorů (**beta multiplier**), $K$ je poměr W/L *[mimo podklady předmětu]*:

![Beta multiplier](magistr/B2M31IASA/img/ref_betamult.svg)

*Mimo přednášky (obecné znalosti)* *[mimo podklady předmětu]*

- slabá inverze: $I = \dfrac{nU_T\ln K}{R}$ (PTAT) *[vlastní výpočet]*, *[mimo podklady předmětu]*,
- silná inverze: $I = \dfrac{2}{\beta R^2}\left(1-\frac{1}{\sqrt K}\right)^2$ a $g_{m1} = \frac2R\left(1-\frac{1}{\sqrt K}\right)$ závisí jen na $R$ (constant-gm) *[vlastní výpočet]*, *[mimo podklady předmětu]*.

> [!important] Chytáky
>
> - Slabá inverze: nejlepší $g_m$ na proud, ale **nejhorší souběh zrcadel**: rozdíl prahových napětí 5 mV změní proud asi o 12,5 % (pro $nU_T$ = 40 mV) [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17), *[vlastní výpočet]*.
> - Klidový proud, ne napětí, určuje režim; W/L ho posouvá [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13).
> - $\Delta U_{EB}$ je PTAT, protože se $I_S(T)$ vykrátí. $U_{EB}$ samotné klesá, protože $I_S$ roste rychleji než $U_T$ [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29), *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17), [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

