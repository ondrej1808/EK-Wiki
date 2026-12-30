# B2M34NAIO – přehled ke zkoušce

| | |
|---|---|
| **Termín** | 4. 1. 2027, 14:30–17:00 |
| **Forma** | písemný test, na něj navazuje ústní zkoušení |
| **Body** | zkouška 60 b., **minimum 30 b.**; cvičení 40 b., minimum 20 b.; známka = součet |
| **Známky** | A 90+, B 80–89, C 70–79, D 60–69, E 50–59, F pod 50 |
| **Lidé** | přednášky Jiří Jakovenko, cvičení Dalibor Barri |

Podmínky zkoušky uvádí úvodní přednáška [[1, s. 3–6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=3) a stejně i stránka kurzu v Moodle. U známky C je na obou místech „89–70“, jde zjevně o překlep za 79–70 *[vlastní úvaha]*.

> [!important] Stav podkladů
>
> Zpracováno je **všech 7 přednášek** z Moodle i prezentace ze cvičení. **Seznam zkouškových otázek v žádném slidu není.** Odhad důrazu vychází z rozsahu přednášek. Kde se slidy liší od cvičení, má přednost přednáška a rozdíl je v kapitole vysvětlený; u míst s chybou na slidu je poznámka. **Číslo v citaci je číslo zdroje ze [seznamu literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md) a pořadí strany v PDF**; číslo vytištěné na slidu se může lišit (cvičení, přednáška 06, Kapitola 4).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **MOSFET** | tranzistor řízený polem s izolovaným hradlem (Metal-Oxide-Semiconductor Field-Effect Transistor) |
| **PVT** | proces, napětí, teplota (Process, Voltage, Temperature) |
| **OTA** | transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud |
| **OZ** | operační zesilovač |
| **PM** | fázová bezpečnost (Phase Margin) |
| **ABBA** | prokládání se společným těžištěm obou tranzistorů |
| **BAAB** | prokládání se společným těžištěm, stejné jako ABBA |
| **SKILL** | skriptovací jazyk Cadence |
| **DRC** | kontrola návrhových pravidel (Design Rule Check) |
| **LVS** | porovnání layoutu se schématem (Layout vs. Schematic) |
| **CS** | stupeň se společným sourcem, česky společný zdroj (Common Source) |
| **CD** | stupeň se společným drainem, jinak sledovač (Common Drain) |
| **CG** | stupeň se společným gatem, česky společné hradlo (Common Gate) |
| **ASIC** | zákaznický integrovaný obvod (Application-Specific IC) |
| **PLD** | programovatelný logický obvod (Programmable Logic Device) |
| **FPGA** | programovatelné hradlové pole (Field-Programmable Gate Array) |
| **PSL** | jazyk pro zápis vlastností návrhu (Property Specification Language) |
| **CRV** | náhodné testy s omezením (Constrained Random Verification) |
| **GB** | součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **LV** | nízkonapěťový tranzistor (tenčí oxid) |
| **WPE** | vliv blízké hrany jámy na práh (Well Proximity Effect) |
| **STI** | izolační příkop z oxidu (Shallow Trench Isolation) |
| **CMRR** | potlačení souhlasného signálu (Common-Mode Rejection Ratio) |

## Obsah

| Kapitola | Co umět u tabule | Zdroj |
|---|---|---|
| [1 – MOSFET a gm/ID](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md) | $S$, $K'$, $g_m$, $V_{DS(sat)}$, převod značení | [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4); [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4); [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12) |
| [2 – Postup návrhu, PVT, mismatch](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md) | **8 kroků**, corners, Monte Carlo, Pelgrom | [[2, s. 2–34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[6, s. 16–19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16) |
| [3 – Proudová zrcadla](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md) | **příklad 10 → 100 µA**, kaskoda, Wilson, chyby | [[3, s. 2–31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2) |
| [4 – Diferenční pár](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md) | odvození $G=Rg_m$, $CMRR=2g_mR_{ss}$, OTA | [[4, s. 2–17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2) |
| [5 – Dvoustupňový OZ](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md) | bloky, parametry, podmínka offsetu, kaskody | [[5, s. 2–9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2), [[6, s. 30–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30) |
| [6 – Kompenzace a návrh OZ](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md) | póly, nula, PM, **celý návrh** | [[5, s. 12–27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=12); [[6, s. 4–15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4) |
| [7 – Bandgap reference](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md) | Brokaw, R1 a R2, startup | jen [[9, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=4); [[14, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=7) |
| [8 – Šum](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F08-sum.md) | tepelný a 1/f | skoro nic |
| [9 – Layout](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md) | ABBA/BAAB, dummy, parazity | [[6, s. 20–27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20); [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13) |
| [10 – Verifikace a SKILL](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md) | **5 pravidel DRC**, LVS, test čipu | [[2, s. 21–29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=21), cvičení |
| [13 – Zesilovací stupně](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md) | CS, CD, CG: zisk a odpory | [[3, s. 32–43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=32) |
| [14 – ASIC a technologie](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md) | **porovnání typů ASIC**, PLD, FPGA, litografie | [[2, s. 35–73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35); [[1, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=30) |
| [15 – Assertions](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md) | definice, čtení PSL, pokrytí, CRV | [[7, s. 5–54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5) |
| [11 – Cvičný test (AI)](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F11-cvicny-test.md) | 60 bodů s řešením | vlastní |
| [12 – Ústní otázky (AI)](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F12-ustni-otazky.md) | stručné odpovědi | vlastní |

**Zdroje ke kapitole**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=30)
- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 2–34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[2, s. 21–29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=21), [[2, s. 35–73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35)
- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 2–31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2), [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 32–43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=32)
- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 2–17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2), [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 2–9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2), [[5, s. 12–27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=12)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4–15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 16–19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16), [[6, s. 20–27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20), [[6, s. 30–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30)
- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 5–54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=4)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)
- [14] BARRI, D. *Bandgap Reference (BGR) Theory + Simulation*: [[14, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=7)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Nejdůležitější vzorce přednášek

**Značení:** $S=W/L$, $K'=\mu C_{ox}$ [A/V²], $\lambda$ [1/V], $I_5$ = proud zdroje páru, M1/M2 pár, M3/M4 zrcadlo, M6/M7 druhý stupeň [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9).

$$
\begin{gathered}S=\frac{g_m^2}{2K'I_D}=\frac{2I_D}{K'V_{DS(sat)}^2}\\[6pt] g_m=\sqrt{2K'SI_D}\\[6pt] r_{ds}=\frac1{\lambda I_D}\end{gathered}
$$

Poměr $S$ a saturační napětí [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27), transkonduktance [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), výstupní odpor [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8).

$$
C_C\ge0{,}22C_L,\quad I_5=SR\,C_C,\quad g_{m1}=GB\,C_C,\quad g_{m6}\ge\max\left(10g_{m1};\,2{,}2g_{m1}\tfrac{C_L}{C_C}\right)
$$

Mez $C_C$ [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), proud páru [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), transkonduktance [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12).

$$
S_3=\frac{I_5}{K_3'[V_{DD}-V_{in(max)}-\lvert V_{T03}\rvert_{max}+V_{T1min}]^2},\quad S_6=S_4\frac{g_{m6}}{g_{m4}},\quad \frac{S_6}{S_4}=\frac{2S_7}{S_5}
$$

Zátěž $S_3$ [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), druhý stupeň $S_6$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), podmínka nulového systematického offsetu [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).

$$
A_v=\frac{2g_{m1}g_{m6}}{I_5(\lambda_2+\lambda_4)I_6(\lambda_6+\lambda_7)},\quad p_2=-\frac{g_{m6}}{C_L},\quad z_1=+\frac{g_{m6}}{C_C},\quad CMRR\approx2g_mR_{ss}
$$

Zisk [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), póly a nula [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), potlačení souhlasného signálu [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8).

**Pozor na jednotky:** GB dosazuj v rad/s ($2\pi f$) [[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11).

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)
- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Tahák ze cvičení a doplňky

**MOSFET** ($\beta = \mu C_{ox}$ v A/V²; $U_T = kT/q \approx 25{,}9$ mV při 300 K [[19, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10); $n \approx 1{,}3$ až $1{,}5$ [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4))

$$
IC=\frac{I_D}{I_\square\,W/L},\quad I_\square = 2n\beta U_T^2,\quad W=\frac{I_D L}{I_\square\, IC},\quad \frac{g_m}{I_D}\Big|_{WI}=\frac{1}{nU_T},\quad \frac{g_m}{I_D}\Big|_{SI}=\frac{2}{V_{GS}-V_T}
$$

Inverzní koeficient a $I_\square$ [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16), šířka [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19), slabá inverze [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), silná inverze [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17).

$$
\begin{gathered}r_o=\frac{V_A}{I_D}\ (V_A\propto L)\\[6pt] f_T\approx\frac{g_m}{2\pi (C_{gs}+C_{gd})}\\[6pt] A_i=g_m r_o=\frac{g_m}{I_D}V_A\end{gathered}
$$

Výstupní odpor [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8). Vztahy pro $f_T$ a $A_i$ jsou *[vlastní odvození podle* [[16, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=16), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*.

**Konstanty ze cvičení (gpdk180, W/L = 1/1):** $I_\square$ = 388,3 nA (NMOS HV), 105,8 nA (PMOS HV), 574,2 nA (NMOS LV), 116,3 nA (PMOS LV). Zaokrouhleně 400 a 100 nA [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4).

**Zrcadlo**

$$
\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}\cdot\frac{1+\lambda V_{DS2}}{1+\lambda V_{DS1}},\quad R_{out}=r_o,\quad R_{out,kask}\approx g_m r_o^2,\quad \sigma\!\left(\tfrac{\Delta I}{I}\right)\approx\frac{g_m}{I_D}\cdot\frac{A_{VT}}{\sqrt{WL}}
$$

Poměr a chyba proudů [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), výstupní odpor [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), kaskoda [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31). Rozptyl proudu [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), dosazen je Pelgromův vztah [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37).

**Diferenční pár a OZ**

$$
A_{V1}=g_{m1}(r_{o2}\parallel r_{o4}),\quad A_{V2}=g_{m6}(r_{o6}\parallel r_{o7}\parallel R_L),\quad GBW=\frac{g_{m1}}{2\pi C_C},\quad SR=\frac{I_{TAIL}}{C_C}
$$

Zisky, šířka pásma a rychlost přeběhu [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26). Člen $R_L$ je *[vlastní doplnění]*.

$$
p_1\approx-\frac{1}{g_{m6}R_1R_2C_C},\quad p_2\approx-\frac{g_{m6}}{C_L},\quad z=+\frac{g_{m6}}{C_C},\quad R_Z=\frac{1}{g_{m6}}\Rightarrow z\to\infty
$$

Póly a nula [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20). Odpor $R_Z$ je *[mimo podklady předmětu]*.

**Bandgap (Brokaw)**

$$
\Delta V_{BE}=U_T\ln N,\quad R_2=\frac{\Delta V_{BE}}{I_2},\quad V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}\Delta V_{BE},\quad 2\frac{R_1}{R_2}=\frac{\lvert TC_{VBE}\rvert}{(k/q)\ln N}
$$

Rozdíl napětí [[9, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8), odpor $R_2$ [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18), výstup [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), poměr odporů [[9, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=16), [[10, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=4).

**Šum:** $\overline{v_n^2}/\Delta f = 4kT\gamma/g_m + K_f/(C_{ox}WLf)$ *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*.

**Layout (cvičení):** WPE ≥ 3 µm zrcadla, ≥ 5 µm dif. pár; STI ≥ 2,5 µm; signál 0,4/0,4 µm, napájení 2,0/0,5 µm; ≥ 2 kontakty na via; poměr stran 0,8 až 1,2 [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=47).

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8), [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), [[9, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=16), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=4), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=47)
- [16] *Model tranzistoru MOSFET*: [[16, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=16), [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Pořadí učení (priorita)

1. **Návrh dvoustupňového OZ podle přednášky** (kap. 6): dvě přednášky, jediný úplný příklad. Projdi ho na papíře aspoň dvakrát [[6, s. 9–15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9).
2. **Proudové zrcadlo a kaskoda s čísly** (kap. 3), hned potom **CS, CD, CG** (kap. 13).
3. **Diferenční pár** (kap. 4): odvození zisku a CMRR.
4. **Postup návrhu, typy ASIC, DRC/LVS** (kap. 2, 14, 10): nejdelší přednáška (73 slidů), pojmové otázky, snadné body [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35).
5. **Layout a mismatch** (kap. 9, 2), **assertions** (kap. 15).
6. **Bandgap** (kap. 7) a gm/ID (kap. 1): těžiště cvičení, v přednáškách nejsou. Pro ústní měj připravený vlastní projekt.
7. Šum (kap. 8) jen přečíst.

**Zdroje ke kapitole**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 9–15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Plán opakování

| Dny | Práce |
|---|---|
| 22.–23. 12. | kap. 1 (značení), 3, 13: schémata z paměti, příklady A a B |
| 25.–26. 12. | kap. 4 a 5: odvození bez poznámek |
| 27.–28. 12. | kap. 6: příklad přednášky, potom úloha 4 z testu |
| 29. 12. | kap. 2 a 14 |
| 30. 12. | kap. 9 a 10 |
| 31. 12. | kap. 15 |
| 1. 1. | kap. 7, rychle 8 |
| 2. 1. | kartičky, cvičný test na čas |
| 3. 1. | chyby z testu, kap. 12, znovu návrh OZ |
