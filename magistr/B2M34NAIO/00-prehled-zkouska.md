# B2M34NAIO – přehled ke zkoušce

| | |
|---|---|
| **Termín** | 4. 1. 2027, 14:30–17:00 |
| **Forma** | písemný test, na něj navazuje ústní zkoušení |
| **Body** | zkouška 60 b., **minimum 30 b.**; cvičení 40 b., minimum 20 b.; známka = součet |
| **Známky** | A 90+, B 80–89, C 70–79, D 60–69, E 50–59, F pod 50 |
| **Lidé** | přednášky Jiří Jakovenko, cvičení Dalibor Barri |

*Zdroj: stránka kurzu v Moodle a přednáška [`01` s. 3–6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=3) (stejné podmínky). U známky C je na obou místech „89–70“, jde zjevně o překlep za 79–70.*

> [!important] Stav podkladů
>
> Zpracováno je **všech 7 přednášek** z Moodle i prezentace ze cvičení. **Seznam zkouškových otázek v žádném slidu není.** Odhad důrazu vychází z rozsahu přednášek. Kde se slidy liší od cvičení, má přednost přednáška a rozdíl je v kapitole vysvětlený; u míst s chybou na slidu je poznámka. **Číslo strany v citaci je pořadí strany v PDF**; číslo vytištěné na slidu se může lišit (cvičení, přednáška 06, Kapitola 4).

## Obsah

| Kapitola | Co umět u tabule | Přednáška |
|---|---|---|
| [1 – MOSFET a gm/ID](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md) | $S$, $K'$, $g_m$, $V_{DS(sat)}$, převod značení | [03, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4); [04, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4); [cvičení 003, s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12) |
| [2 – Postup návrhu, PVT, mismatch](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md) | **8 kroků**, corners, Monte Carlo, Pelgrom | [02, s. 2–34](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [06 s. 16–19](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16) |
| [3 – Proudová zrcadla](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md) | **příklad 10 → 100 µA**, kaskoda, Wilson, chyby | [03, s. 2–31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2) |
| [4 – Diferenční pár](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md) | odvození $G=Rg_m$, $CMRR=2g_mR_{ss}$, OTA | [04, s. 2–17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2) |
| [5 – Dvoustupňový OZ](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md) | bloky, parametry, podmínka offsetu, kaskody | [05, s. 2–9](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2), [06 s. 30–41](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30) |
| [6 – Kompenzace a návrh OZ](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md) | póly, nula, PM, **celý návrh** | [05, s. 12–27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=12); [06, s. 4–15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4) |
| [7 – Bandgap reference](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md) | Brokaw, R1 a R2, startup | jen [cvičení 002, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=4); [cvičení 008, s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=7) |
| [8 – Šum](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F08-sum.md) | tepelný a 1/f | skoro nic |
| [9 – Layout](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md) | ABBA/BAAB, dummy, parazity | [06, s. 20–27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20); [cvičení 009, s. 13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13) |
| [10 – Verifikace a SKILL](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md) | **5 pravidel DRC**, LVS, test čipu | [02 s. 21–29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=21), cvičení |
| [13 – Zesilovací stupně](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md) | CS, CD, CG: zisk a odpory | [03, s. 32–43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=32) |
| [14 – ASIC a technologie](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md) | **porovnání typů ASIC**, PLD, FPGA, litografie | [02, s. 35–73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35); [01, s. 30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=30) |
| [15 – Assertions](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md) | definice, čtení PSL, pokrytí, CRV | [Šťastný, s. 5–54](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5) |
| [11 – Cvičný test (AI)](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F11-cvicny-test.md) | 60 bodů s řešením | vlastní |
| [12 – Ústní otázky (AI)](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F12-ustni-otazky.md) | stručné odpovědi | vlastní |

## Nejdůležitější vzorce přednášek

**Značení:** $S=W/L$, $K'=\mu C_{ox}$ (A/V²), $\lambda$ (1/V), $I_5$ = proud zdroje páru, M1/M2 pár, M3/M4 zrcadlo, M6/M7 druhý stupeň.

$$
S=\frac{g_m^2}{2K'I_D}=\frac{2I_D}{K'V_{DS(sat)}^2},\qquad g_m=\sqrt{2K'SI_D},\qquad r_{ds}=\frac1{\lambda I_D}
$$

*Zdroj: [05, s. 27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27); [06, s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7); [03, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)*

$$
C_C\ge0{,}22C_L,\quad I_5=SR\,C_C,\quad g_{m1}=GB\,C_C,\quad g_{m6}\ge\max\left(10g_{m1};\,2{,}2g_{m1}\tfrac{C_L}{C_C}\right)
$$

*Zdroj: [06, s. 4–7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4); [06, s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)*

$$
S_3=\frac{I_5}{K_3'[V_{DD}-V_{in(max)}-\lvert V_{T03}\rvert_{max}+V_{T1min}]^2},\quad S_6=S_4\frac{g_{m6}}{g_{m4}},\quad \frac{S_6}{S_4}=\frac{2S_7}{S_5}
$$

*Zdroj: [06, s. 6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6); [06, s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7); [05, s. 25](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)*

$$
A_v=\frac{2g_{m1}g_{m6}}{I_5(\lambda_2+\lambda_4)I_6(\lambda_6+\lambda_7)},\quad p_2=-\frac{g_{m6}}{C_L},\quad z_1=+\frac{g_{m6}}{C_C},\quad CMRR\approx2g_mR_{ss}
$$

*Zdroj: [06, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8); [05, s. 19](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19); [05, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26); [04, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*

**Pozor na jednotky:** GB dosazuj v rad/s ($2\pi f$).

## Tahák ze cvičení a doplňky

**MOSFET** ($\beta = \mu C_{ox}$ v A/V²; $U_T = kT/q \approx 25{,}9$ mV při 300 K; $n \approx 1{,}3$ až $1{,}5$)

$$
IC=\frac{I_D}{I_\square\,W/L},\quad I_\square = 2n\beta U_T^2,\quad W=\frac{I_D L}{I_\square\, IC},\quad \frac{g_m}{I_D}\Big|_{WI}=\frac{1}{nU_T},\quad \frac{g_m}{I_D}\Big|_{SI}=\frac{2}{V_{OV}}
$$

*Zdroj: [cvičení 003, s. 16](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16) (IC, $I_\square$); [cvičení 004, s. 19](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19) ($W$); [cvičení 003, s. 15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15); [cvičení 003, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17) ($2/V_{OV}$)*

$$
r_o=\frac{V_A}{I_D}\ (V_A\propto L),\qquad f_T\approx\frac{g_m}{2\pi (C_{gs}+C_{gd})},\qquad A_i=g_m r_o=\frac{g_m}{I_D}V_A
$$

*Zdroj: [cvičení 004, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18); [03, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8) ($r_o$). $f_T$ a $A_i$ jsou vlastní odvození, kapacity viz [Kapitola 4 (IASA), s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=16)*

**Konstanty ze cvičení (gpdk180, W/L = 1/1):** $I_\square$ = 388,3 nA (NMOS HV), 105,8 nA (PMOS HV), 574,2 nA (NMOS LV), 116,3 nA (PMOS LV). Zaokrouhleně 400 a 100 nA ([cvičení 004, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)).

**Zrcadlo**

$$
\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}\cdot\frac{1+\lambda V_{DS2}}{1+\lambda V_{DS1}},\quad R_{out}=r_o,\quad R_{out,kask}\approx g_m r_o^2,\quad \sigma\!\left(\tfrac{\Delta I}{I}\right)\approx\frac{g_m}{I_D}\cdot\frac{A_{VT}}{\sqrt{WL}}
$$

*Zdroj: [03, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4); [03, s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7); [03, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8); [03, s. 24](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24). Rozptyl proudu je vlastní odvození z [06, s. 37](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37)*

**Diferenční pár a OZ**

$$
A_{V1}=g_{m1}(r_{o2}\parallel r_{o4}),\quad A_{V2}=g_{m6}(r_{o6}\parallel r_{o7}\parallel R_L),\quad GBW=\frac{g_{m1}}{2\pi C_C},\quad SR=\frac{I_{TAIL}}{C_C}
$$

*Zdroj: [05, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26); [04, s. 13–16](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)*

$$
p_1\approx-\frac{1}{g_{m6}R_1R_2C_C},\quad p_2\approx-\frac{g_{m6}}{C_L},\quad z=+\frac{g_{m6}}{C_C},\quad R_Z=\frac{1}{g_{m6}}\Rightarrow z\to\infty
$$

*Zdroj: [05, s. 19–20](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19); [05, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26). $R_Z$ je mimo přednášky*

**Bandgap (Brokaw)**

$$
\Delta V_{BE}=U_T\ln N,\quad R_2=\frac{\Delta V_{BE}}{I_2},\quad V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}\Delta V_{BE},\quad 2\frac{R_1}{R_2}=\frac{\lvert TC_{VBE}\rvert}{(k/q)\ln N}
$$

*Zdroj: [cvičení 002, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8); [cvičení 002, s. 14–18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14); [cvičení 003, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=4)*

**Šum:** $\overline{v_n^2}/\Delta f = 4kT\gamma/g_m + K_f/(C_{ox}WLf)$. Vlastní odvození z [Kapitola 4 (IASA), s. 23](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23).

**Layout (cvičení):** WPE ≥ 3 µm zrcadla, ≥ 5 µm dif. pár; STI ≥ 2,5 µm; signál 0,4/0,4 µm, napájení 2,0/0,5 µm; ≥ 2 kontakty na via; poměr stran 0,8 až 1,2 ([cvičení 009, s. 13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13); [cvičení 009, s. 47](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=47)).

## Pořadí učení (priorita)

1. **Návrh dvoustupňového OZ podle přednášky** (kap. 6): dvě přednášky, jediný úplný příklad. Projdi ho na papíře aspoň dvakrát.
2. **Proudové zrcadlo a kaskoda s čísly** (kap. 3), hned potom **CS, CD, CG** (kap. 13).
3. **Diferenční pár** (kap. 4): odvození zisku a CMRR.
4. **Postup návrhu, typy ASIC, DRC/LVS** (kap. 2, 14, 10): nejdelší přednáška (73 slidů), pojmové otázky, snadné body.
5. **Layout a mismatch** (kap. 9, 2), **assertions** (kap. 15).
6. **Bandgap** (kap. 7) a gm/ID (kap. 1): těžiště cvičení, v přednáškách nejsou. Pro ústní měj připravený vlastní projekt.
7. Šum (kap. 8) jen přečíst.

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
