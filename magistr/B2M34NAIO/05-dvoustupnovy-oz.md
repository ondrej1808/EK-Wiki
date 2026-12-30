# 5 – Dvoustupňový OZ: zisk 60 a 80 dB

Úplný návrh podle přednášky je v [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

> **⚡ Rychlé shrnutí**
>
> - Diferenční stupeň + společný source: $A_v=\frac{g_{m1}}{g_{ds2}+g_{ds4}}\cdot\frac{g_{m6}}{g_{ds6}+g_{ds7}}$. V decibelech se zisky sčítají [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).
> - Dva stupně, protože jeden má strop $\frac{g_m}{I_D}V_A$ *[vlastní odvození podle* [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)*]*. Cena: dva póly, nutná kompenzace [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17).
> - $SR=\frac{I_5}{C_C}$. Neinvertující vstup je M2 [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).
> - Nulový systematický offset: $\frac{S_6}{S_4}=2\frac{S_7}{S_5}$ [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).
> - Malý $R_L$ zničí zisk 2. stupně, délka L nepomůže *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **OZ** | operační zesilovač |
| **SR** | rychlost přeběhu výstupu, V/µs (Slew Rate) |
| **ICMR** | rozsah souhlasného vstupního napětí (Input Common-Mode Range) |
| **GB** | součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) |
| **CMRR** | potlačení souhlasného signálu (Common-Mode Rejection Ratio) |
| **PM** | fázová bezpečnost (Phase Margin) |
| **PSRR** | potlačení vlivu napájení (Power Supply Rejection Ratio) |
| **OTA** | transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **ICC** | celkový odběr proudu |
| **VDD** | kladné napájení |
| **BJT** | bipolární tranzistor |
| **nCM** | NMOS proudové zrcadlo (Current Mirror) |
| **pCM** | PMOS proudové zrcadlo (Current Mirror) |
| **IC** | inverzní koeficient, míra inverze kanálu (Inversion Coefficient) |
| **CMFB** | zpětná vazba držící souhlasnou úroveň výstupů (Common-Mode Feedback) |
| **MI** | střední inverze (Moderate Inversion) |
| **DC** | stejnosměrný (Direct Current) |
| **WI** | slabá inverze (Weak Inversion) |
| **MOS** | struktura kov, oxid, polovodič; zkráceně i tranzistor MOSFET (Metal-Oxide-Semiconductor) |
| **STAGE1** | název uzlu na výstupu prvního stupně |

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Operační zesilovač jako blok

**Bloky [[5, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=8):** diferenční stupeň → druhý ziskový stupeň → (výstupní buffer), k tomu kompenzace a proudové reference. Pohled převodů: **V→I** (pár M1, M2) → **I→V** (zrcadlo M3, M4 a uzel s velkou impedancí) → **V→I** (M6) → **I→V** (M7 jako zátěž) [[5, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=8), *[vlastní úvaha]*.

| Statické parametry [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4) | Dynamické [[5, s. 5–7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=5) |
|---|---|
| zisk $A_v$, vstupní odpor a kapacita, rozsah ICMR | GB, fázová bezpečnost |
| offset $V_{OS}$, vstupní proudy $I_{B1}$, $I_{B2}$, $I_{OS}=I_{B1}-I_{B2}$ | **SR**: strmost při velkém signálu, omezuje ji proud 1. stupně |
| CMRR, šum $e_n$, $i_n$ | **doba ustálení** $T_s$: do zadané tolerance, malý signál, určuje ji GB a PM |
| | $PSRR=\frac{\Delta V_{DD}}{\Delta V_{OUT}}A_v$ |

![Statické chyby operačního zesilovače](magistr/B2M34NAIO/img/karta-oz-chyby.svg)

*Vlastní obrázek podle [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4)*

![Přeběh a ustálení](magistr/B2M34NAIO/img/nis-prebeh-ustaleni.svg)

*Vlastní výpočet, obdoba průběhu na [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6)*

**MOS proti bipolárnímu OZ [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2):** plus: nepatrný vstupní proud, velký vstupní odpor, malý proudový šum. Minus: větší rozptyl offsetu a jeho drift 5–50 µV/°C, větší šum 1/f [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2).

**Zapojení [[5, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=3):** invertující $A=-\frac{R_2}{R_1}$, neinvertující $A=1+\frac{R_2}{R_1}$.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2), [[5, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=3), [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4), [[5, s. 5–7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=5), [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), [[5, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=8)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Dvě číslování téhož obvodu

| Funkce | Přednáška (05, 06) | Cvičení (schéma níže) |
|---|---|---|
| pár, invertující vstup | **M1** | M4 |
| pár, neinvertující vstup | **M2** | M5 |
| zrcadlová zátěž (dioda / výstup) | **M3 / M4** | M9 / M10 |
| zdroj páru | **M5** | M1 |
| 2. stupeň, zesilovací | **M6** | M11 |
| 2. stupeň, zátěž | **M7** | M15 |
| bias (dioda) | **M8** | M2 |

V písemce používej číslování přednášky a schéma vždy nakresli s popisky [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), *[vlastní úvaha]*.

> [!important] Pozor na znaménko vstupů
>
> U samotného OTA z [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md) je neinvertující vstup M1 (strana diody). Druhý stupeň přidá inverzi, takže u celého dvoustupňového OZ je neinvertující **M2** [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), *[vlastní úvaha]*.

![Dvoustupňový operační zesilovač](magistr/B2M34NAIO/img/oz-dvoustupnovy.svg)

*Stejný obvod jako [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), číslování tranzistorů je ze cvičení [[13, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4)*

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Bloky

| Blok | Tranzistory | Úkol |
|---|---|---|
| Bias | M2 + $I_{bias}$ | vytvoří $V_{GS}$ pro NMOS zdroje |
| 1. stupeň | M4/M5, M9/M10, M1 | diferenční vstup, zisk 40–55 dB |
| 2. stupeň | M11 (společný zdroj), M15 | zisk a rozkmit výstupu |
| Kompenzace | $C_C$, $R_Z$ | stabilita, viz [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md) |

**Proč je neinvertující hradlo M2** (číslování přednášky, ve cvičení je to M5):

![Neinvertující vstup krok za krokem](magistr/B2M34NAIO/img/karta-oz2-vstupy.svg)

*Vlastní obrázek podle [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24); zeleně napětí, červeně proudy*

**Neinvertující vstup** celého OZ je hradlo **M5** (strana STAGE1): M5 otevřu → STAGE1 klesne → M11 se otevře víc → OUT stoupne *[vlastní odvození podle* [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)*]*.

$$
\begin{gathered}A_0=A_{V1}A_{V2}\\[6pt] =g_{m4}(r_{o5}\parallel r_{o10})\\[6pt] \cdot g_{m11}(r_{o11}\parallel r_{o15}\parallel R_L)\end{gathered}
$$

Zisk stupňů [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), celkový zisk [[13, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=6). Číslování je ze cvičení.

**Náhradní obvod** (číslování přednášky, $r_{o7}$ je výstupní odpor M7, ve cvičení M15):

![Náhradní obvod dvoustupňového OZ](magistr/B2M34NAIO/img/karta-oz2-nahradni.svg)

*Vlastní obrázek podle [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26); zeleně napětí, červeně proudy*

V decibelech se zisky **sčítají**: 50 dB + 30 dB = 80 dB, tj. 316 · 31,6 = 10⁴ *[vlastní odvození podle* [[13, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=6)*]*.

**Proč dva stupně:** jeden stupeň má strop daný $\frac{g_m}{I_D}V_A$ a při malém napájení se kaskódy nevejdou *[vlastní odvození podle* [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)*]*. Druhý stupeň přidá zisk a rozkmit $V_{DSAT15}$ až $V_{DD}-V_{DSAT11}$. Cenou jsou dva póly s vysokou impedancí, a tedy nutná kompenzace [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17).

**Vzorce přednášky [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26):**

$$
\begin{gathered}A_{v1}=\frac{g_{m1}}{g_{ds2}+g_{ds4}}=\frac{2g_{m1}}{I_5(\lambda_2+\lambda_4)}\\[6pt] A_{v2}=\frac{g_{m6}}{g_{ds6}+g_{ds7}}=\frac{g_{m6}}{I_6(\lambda_6+\lambda_7)}\end{gathered}
$$

$$
SR=\frac{I_5}{C_C}\quad(I_7\gg I_5)
$$

Rychlost přeběhu [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=16), [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Specifikace ve cvičení

| | 60 dB (hw06) | 80 dB (hw07) |
|---|---|---|
| $A_0$ | ≈ 60 dB | ≥ 80 dB |
| ICC | ≤ 5 µA | ≤ 5 µA (druhá verze prezentace 007 a 008 uvádí ≤ 3 µA) |
| VDD | 1,8–2,5 V | 1,8–2,5 V |
| W zrcadel | ≥ 2,5 µm | ≥ 1,5 µm |
| Zátěž | báze BJT v bandgapu, 2 pF (v hw05 $R_L$ = 100 kΩ) | 10 MΩ, 2 pF |

Požadavky na 60 dB [[11, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=26) a na 80 dB [[13, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=5), zátěž [[13, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=14), [[13, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=17). Hodnota $R_L$ = 100 kΩ je ze zadání úkolu hw05.

Zatížení v bandgapu: vstup dvou bází, celkem řádu 100–900 nA, výstup na 1,18 V [[13, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=14).

**Zdroje ke kapitole**

- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=26)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=5), [[13, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=14), [[13, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Kroky návrhu

1. **Proudový rozpočet:** $I_{CC}=I_{bias}+I_{TAIL}+I_{out}$. Slidy: 0,35 + 2,8 + 1,75 = 4,9 µA [[12, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=5).
2. **Rozdělení zisku:** např. 50 + 30 dB (80 dB) nebo 50 + 10 dB (60 dB) *[vlastní úvaha]*.
3. **nCM, pCM:** IC = 10, dlouhé L [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).
4. **Dif. pár:** IC 0,1–0,4, L ≈ 2 µm (kroky 3 až 5: [[13, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4)).
5. **M11:** IC 1–10, $g_m/I_D$ ≈ 10–15 V⁻¹, proud $I_{M15}$ + proud zátěže *[vlastní úvaha]*.
6. **M15:** zrcadlo z $I_{bias}$; pro větší $r_{out}$ delší L nebo **dva tranzistory v sérii** (M15 + M16, efektivně 2·L, [[13, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=17)).

> [!important] Nulový systematický offset
>
> V číslování přednášky: $V_{SG4}=V_{SG6}$ dá $I_6=\frac{S_6}{S_4}I_4$, zrcadlo dá $I_7=\frac{S_7}{S_5}\cdot2I_4$. Z $I_6=I_7$ plyne [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
> $$\boxed{\frac{S_6}{S_4}=2\,\frac{S_7}{S_5}}$$
> M4 je jediný tranzistor, jehož saturace není zapojením vynucená; tahle podmínka ji zajistí [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).
>
> Totéž v číslování cvičení: v klidu má být STAGE1 na stejném napětí jako drain M9, tedy $V_{GS11}=V_{GS9}$. Pak M11 zrcadlí M9 a musí platit *[vlastní odvození podle* [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)*]*
> $$\frac{(W/L)_{11}}{(W/L)_{9}}=\frac{I_{M15}}{I_{TAIL}/2}$$
> Jinak se výstup bez zpětné vazby přilepí k napájení *[vlastní úvaha]*.
>
> *Vlastní přepis podmínky z [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25) do číslování cvičení*

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=5)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4), [[13, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Kaskódování a plně diferenční OZ

**Slabiny jednoduchého OTA:** omezený zisk, stabilita při velké zátěži u dvou stupňů, malý PSRR [[6, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30).

![Kaskódovaný první stupeň](magistr/B2M34NAIO/img/oz-kaskoda.svg)

*Překresleno podle: [[6, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31)*

- **Kaskóda v 1. stupni:** MC1 „stíní“ M2 a MC2 „stíní“ M4, proto $r_{o1}\approx(g_{mC2}r_{dsC2})r_{ds4}\parallel(g_{mC1}r_{dsC1})r_{ds2}$ a zisk $A_{v1}\approx g_{m1}r_{o1}$ vzroste řádově o $g_{mC}r_{dsC}/2$ [[6, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31). Potřebuje předpětí $V_{BN}$, $V_{BP}$ a posun úrovně pro M6 ($V_{O1}$ už neleží o $V_{SG}$ pod VDD) [[6, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31), [[6, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=33).
- **Proč je MC3 jen dole:** vlevo je dioda M3 s malým odporem $1/g_{m3}$, další kaskoda pod ní by zisk nezvýšila. MC3 zisk také nezvyšuje, drží na M1 podobné $V_{DS}$ jako MC1 na M2 *[mimo podklady předmětu]*.
- **Drainy M1 a M2:** při změně souhlasného napětí na vstupu se mění $V_{DS}$ páru. Hlídá ho přidaný tranzistor M9 [[6, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31), [[6, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=32).
- **Znaménka:** pro výstup $V_{O1}$ je M1 vstup **+** a M2 vstup **−** [[6, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31). Za druhým stupněm se vstupy prohodí, protože M6 signál otočí *[vlastní odvození]*.
- Samotný kaskódový stupeň: $p_1\approx-\frac{1}{C_Lr_{o1}}$, $GB\approx\frac{g_{m1}}{C_L}$ [[6, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=32). Kompenzuje ho **zátěž**, ale má malý rozkmit výstupu, proto se přidává druhý stupeň.
- **Kaskóda ve 2. stupni** (MC6, MC5): větší $A_{v2}$, menší rozkmit [[6, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=35).
- **Skládaná kaskóda** (folded cascode): signálový proud se „přeloží“ do větve opačného typu, takže větev páru a výstupní větev nesdílejí stejné napětí. Větší ICMR, větší spotřeba *[mimo podklady předmětu]*.

**Plně diferenční OZ** [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39)**:** dva výstupy, větší dynamický rozsah a odolnost proti rušení. Souhlasnou úroveň výstupů musí držet obvod **CMFB** (Common-Mode Feedback), jinak se výstupy „odplaví“ k napájení [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12).

**Offset plně diferenční skládané kaskody [[6, s. 40–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40)**, M3/M4 a M9/M10 jsou proudové zdroje:

$$
\begin{gathered}v_{os}^2=\sigma_{VT1,2}^2+\left(\frac{I_0}{2g_{m1}}\right)^2\sigma_{\beta1,2}^2\\[6pt] +\sum_{k=3,9}\left(\frac{g_{mk}}{g_{m1}}\right)^2\\[6pt] \left[\sigma_{VTk}^2+\left(\frac{I_k}{g_{mk}}\right)^2\sigma_{\beta k}^2\right]\end{gathered}
$$

Čtení: vstupní pár jde do offsetu celý, zdroje jen v poměru $g_{mk}/g_{m1}$. Kaskódové tranzistory skoro nepřispívají. Postup: odhad vzorcem, potom Monte Carlo [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41).

![Plně diferenční OTA se smyčkou CMFB](magistr/B2M34NAIO/img/nis-fd-ota.svg)

*Překresleno podle: [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39)*

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30), [[6, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31), [[6, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=32), [[6, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=33), [[6, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=35), [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36), [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39), [[6, s. 40–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Příklad A: 60 dB s odporovou zátěží 100 kΩ (hw05)

**1. První stupeň** *[vlastní výsledek, domácí úkol hw05]*: $g_m/I_D$ = 25,42 V⁻¹, $I_D$ = 1 µA. Na výstupu jsou dva odpory tranzistorů paralelně:

$$
\begin{aligned}
r_{out1}&=r_{o2}\parallel r_{o4}\\[4pt]
&=16{,}89\parallel144\\[4pt]
&=\mathbf{15{,}1}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
A_{V1}&=\frac{g_m}{I_D}\,I_D\,r_{out1}\\[4pt]
&=25{,}42\cdot1\ \mu \mathrm{A}\cdot15{,}1\ \mathrm{M}\Omega \\[4pt]
&=\mathbf{384}\ (51{,}7\ \mathrm{dB})
\end{aligned}
$$

**2. Druhý stupeň** *[vlastní výsledek, domácí úkol hw05]*: $g_m/I_D$ = 9,26 V⁻¹, $I_D$ = 2,52 µA. Zátěž 100 kΩ je mnohem menší než odpory tranzistorů, proto $r_{out2}\approx R_L$ = 99 kΩ:

$$
\begin{aligned}
A_{V2}&=\frac{g_m}{I_D}\,I_D\,r_{out2}\\[4pt]
&=9{,}26\cdot2{,}52\ \mu \mathrm{A}\cdot99\ \mathrm{k}\Omega \\[4pt]
&=\mathbf{2{,}31}\ (7{,}3\ \mathrm{dB})
\end{aligned}
$$

**3. Celkem** *[vlastní výsledek, domácí úkol hw05]*: zisky v dB se sčítají.

$$
\begin{aligned}
A_0&=A_{V1}+A_{V2}\\[4pt]
&=51{,}7+7{,}3\\[4pt]
&=\mathbf{59}\ \mathrm{dB}
\end{aligned}
$$

**Poučení:** malý $R_L$ zničí zisk 2. stupně. Prodloužení L u M11 nepomůže, rozhoduje $g_{m11}R_L$ *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Příklad B: 80 dB s $R_L$ = 10 MΩ (na papír)

**Zadání:** VDD = 2,5 V, ICC ≤ 5 µA, $A_0$ ≥ 80 dB, $R_L$ = 10 MΩ. Použij hodnoty páru z tabulky v [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md) pro L = 1,6 µm *[vlastní zadání]*.

**1. Proudy** *[vlastní výpočet]*: $I_{bias}$ = 0,35 µA, $I_{TAIL}$ = 2,8 µA (m = 8), $I_{out}$ = 0,35 µA (m = 1).

$$
\begin{aligned}
I_{CC}&=I_{bias}+I_{TAIL}+I_{out}\\[4pt]
&=0{,}35+2{,}8+0{,}35\\[4pt]
&=\mathbf{3{,}5}\ \mu \mathrm{A}
\end{aligned}
$$

Malý výstupní proud stačí: rozkmit ±1 V na 10 MΩ potřebuje jen 0,1 µA.

**2. První stupeň** [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)

$$
\begin{aligned}
A_{V1}&=\frac{g_m}{I_D}\,I_D\,r_{out1}\\[4pt]
&=24{,}9\cdot1{,}4\ \mu \mathrm{A}\cdot9{,}1\ \mathrm{M}\Omega \\[4pt]
&=\mathbf{317}\ (50\ \mathrm{dB})
\end{aligned}
$$

**3. Co musí dát druhý stupeň:** 80 − 50 = 30 dB, tedy 31,6×.

**4. Výstupní odpor**, L = 17 µm pro M11 i M15 *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*: rozhoduje $R_L$.

$$
\begin{aligned}
r_{o11}&=\frac{V_{A11}}{I_{out}}\\[4pt]
&=\frac{14{,}4\cdot17\ \mathrm{V}}{0{,}35\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{700}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
r_{o15}&=\frac{V_{A15}}{I_{out}}\\[4pt]
&=\frac{9\cdot17\ \mathrm{V}}{0{,}35\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{437}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
R_{out}&=r_{o11}\parallel r_{o15}\parallel R_L\\[4pt]
&=700\parallel437\parallel10\\[4pt]
&=\mathbf{9{,}64}\ \mathrm{M}\Omega 
\end{aligned}
$$

**5. Zisk druhého stupně** pro $g_m/I_D$ = 10 V⁻¹ *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*

$$
\begin{aligned}
g_{m11}&=\frac{g_m}{I_D}\,I_{out}\\[4pt]
&=10\ \mathrm{V}^{-1}\cdot0{,}35\ \mu \mathrm{A}\\[4pt]
&=\mathbf{3{,}5}\ \mu \mathrm{S}
\end{aligned}
$$

$$
\begin{aligned}
A_{V2}&=g_{m11}\,R_{out}\\[4pt]
&=3{,}5\ \mu \mathrm{S}\cdot9{,}64\ \mathrm{M}\Omega \\[4pt]
&=\mathbf{33{,}7}\ (30{,}6\ \mathrm{dB})
\end{aligned}
$$

**6. Celkem** *[vlastní výpočet]*

$$
\begin{aligned}
A_0&=A_{V1}+A_{V2}\\[4pt]
&=50+30{,}6\\[4pt]
&=\mathbf{80{,}6}\ \mathrm{dB}
\end{aligned}
$$

Splněno s malou rezervou. Rezervu přidá M11 ve střední inverzi ($g_m/I_D$ ≈ 20 V⁻¹ dá +6 dB) nebo větší $I_{out}$.

**7. Šířky** *[vlastní odvození podle* [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)*]*, obojí pro IC = 10

$$
\begin{aligned}
W_{nCM}&=\frac{I_D\,L}{I_\square\,IC}\\[4pt]
&=\frac{0{,}35\cdot17}{0{,}3883\cdot10}\\[4pt]
&=\mathbf{1{,}53}\ \mu \mathrm{m}
\end{aligned}
$$

$$
\begin{aligned}
W_{11}&=\frac{I_D\,L}{I_\square\,IC}\\[4pt]
&=\frac{0{,}35\cdot17}{0{,}1058\cdot10}\\[4pt]
&=\mathbf{5{,}6}\ \mu \mathrm{m}
\end{aligned}
$$

Nejmenší dovolená šířka 1,5 µm je splněná.

Domácí úkol se stejnou koncepcí (W₁₁ = 5,38 µm, L = 17 µm) dal v simulaci asi 81 dB a ICC 3,15 µA *[vlastní výsledek, domácí úkol hw07]*.

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Na co si dát pozor v simulaci

- Při $A_0$ = 80 dB stačí **desítky až stovky µV offsetu** a výstup saturuje. V testbenchi se proto DC pracovní bod nastaví zpětnou vazbou přes obří R (1 GΩ) a obří C (1 F), střídavě je smyčka rozpojená *[vlastní úvaha]*.
- Zisk $g_mr_o$ **nezávisí na proudu** při pevném IC a L ($r_o\propto1/I_D$), s výjimkou stupně zatíženého $R_L$: tam zisk roste s proudem *[vlastní odvození podle* [[10, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=13)*]*.
- Teplota: ve WI $\frac{g_m}{I_D}=\frac{1}{nU_T}$ klesá s T, takže zisk s teplotou mírně klesá *[vlastní odvození podle* [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15)*]*. V první verzi hw07 to ukazuje i 2. stupeň při 1,8 V: 36,9 dB při −40 °C, 34,8 dB při 125 °C *[vlastní výsledek, domácí úkol hw07]*.
- **Bez kompenzace** měl hw07 fázovou bezpečnost zápornou. Zadání řešilo jen DC zisk; pro použití ve smyčce je třeba $C_C$ *[vlastní výsledek, domácí úkol hw07]*, [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17).

**Zdroje ke kapitole**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=13), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
