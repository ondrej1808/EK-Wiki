# 11 – Cvičný písemný test s řešením (AI)

> [!warning] Cvičné otázky (AI)
>
> Test jsem sestavil podle důrazu přednášek. **Není to skutečné zadání**, přednášky žádné vzorové otázky neobsahují. Bodování (60 b.) je vlastní. Doporučený čas 100 minut, jen kalkulačka.

**Parametry procesu** (jako v přednášce 06, pokud není řečeno jinak): $K_N'$ = 110 µA/V², $K_P'$ = 50 µA/V², $V_T$ = 0,55 až 0,85 V, $\lambda_N$ = 0,04 V⁻¹, $\lambda_P$ = 0,05 V⁻¹, L = 1 µm [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **IO** | integrovaný obvod |
| **FPGA** | programovatelné hradlové pole (Field-Programmable Gate Array) |
| **FIFO** | fronta, první dovnitř, první ven (First In, First Out) |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |

## Zadání

**1 (6 b.)** Vyjmenujte kroky návrhu analogového IO od specifikace po test. Nakreslete a pojmenujte pět základních pravidel DRC. Co navíc ověří LVS?

**2 (8 b.)** NMOS zrcadlo 10 µA → 50 µA, $K'$ = 200 µA/V², $V_T$ = 0,5 V, $\lambda$ = 0,02 V⁻¹, L = 1 µm, $V_{ON}$ = 0,2 V. Určete $W_1$, $W_2$, $r_{out}$, $V_{OUT(min)}$ a chybu proudu při rozdílu $V_{DS}$ 1 V. Totéž ($r_{out}$, $V_{OUT(min)}$) pro kaskodu; nakreslete ji.

**3 (8 b.)** Odvoďte diferenční zisk páru s odpory R a jeho CMRR. Potom pro OTA s $S_1$ = 10, $I_5$ = 40 µA, $C_L$ = 2 pF spočítejte $g_{m1}$, $r_{out}$, zisk, GB, SR a $CMRR\approx2g_mR_{ss}$.

**4 (16 b.)** Navrhněte dvoustupňový OZ: $V_{DD}=-V_{SS}$ = 2,5 V, $C_L$ = 5 pF, GB = 5 MHz, SR ≥ 10 V/µs, ICMR −1 až 1,8 V, $A_v$ ≥ 3000, PM ≥ 60°, $P_{diss}$ ≤ 1 mW. Volte $C_C$ = 2 pF. Určete $I_5$, $S_1$ až $S_7$, $I_6$, zisk, výkon, PM a ověřte podmínku nulového systematického offsetu.

**5 (6 b.)** Napište $p_1$, $p_2$, $z_1$ dvoustupňového OZ s Millerovou kapacitou. Vysvětlete rozštěpení pólů a proč vadí nula v pravé polorovině. Co udělá dvojnásobná $C_L$?

**6 (6 b.)** Porovnejte plně zákaznický návrh, standardní buňky, hradlové pole a FPGA. ASIC má fixní náklady 600 000 Kč a 10 Kč/ks, FPGA 10 000 Kč a 250 Kč/ks. Od kolika kusů se vyplatí ASIC?

**7 (5 b.)** Co je assertion a proč nestačí black-box test? Napište v PSL, že se nikdy nečte z prázdné FIFO. Co znamená `req[->2]`?

**8 (5 b.)** Napište Pelgromův vztah včetně vzdálenosti. Pár má mít $\sigma(\Delta V_T)$ = 1 mV, $A_{VT}$ = 6,45 mV·µm, L = 1 µm: jaké W? Kolikrát vzroste plocha pro 0,5 mV? Proč offset neukáží corners?

### Doplňkové úlohy ze cvičení (mimo 60 bodů)

*Konstanty: $I_\square$ = 388,3 nA (N), $n$ = 1,355 [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4), $U_T$ = 25,85 mV, $V_A$ = 9·L (N).* *[vlastní úvaha]*

**D1** NMOS HV, W/L = 20/2 µm, $I_D$ = 2 µA. Určete IC, oblast inverze, $g_m$, $V_{DSAT}$, $r_o$ a vlastní zisk.

**D2** Brokawova buňka: N = 10, $I_1=I_2=4$ µA, $V_{BE1}$ = 0,60 V, $TC=-2{,}0$ mV/K, 300 K. Odvoďte $V_{BGR}$ a spočítejte $R_1$, $R_2$.

**D3** Nakreslete zrcadlo 1 : 4 s dummy v 1D common centroid. Vysvětlete WPE a STI/LOD a uveďte obranu.

**Zdroje k otázce**

- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Řešení

### Řešení 1 – kroky návrhu, DRC a LVS

> **⚡ Rychlá odpověď**
>
> - Specifikace → zapojení a simulace → layout → DRC a LVS → extrakce → post-layout simulace → GDSII → test [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6)
> - DRC: width, space, enclosure, overlap, extension [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)
> - LVS navíc ověří, že layout je **tentýž obvod** jako schéma [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24)

**Zkratky:** **DRC** = kontrola návrhových pravidel (Design Rule Check) · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic) · **GDSII** = formát dat layoutu pro výrobu masek

**📝 Vysvětlení**

Specifikace → zapojení a simulace → layout (floorplan, umístění, propojení) → DRC a LVS → extrakce parazit → post-layout simulace → GDSII → test a charakterizace [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6). DRC: width, space, enclosure, overlap, extension [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23) ([kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md)). LVS: stejné součástky, spoje i rozměry (W/L, prsty, odpory) jako ve schématu [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24); vyrobitelný layout ještě nemusí být správný obvod [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 2 – proudové zrcadlo 1 : 5 a kaskoda

> **⚡ Rychlá odpověď**
>
> $W=\frac{2LI}{K'V_{ON}^2}$, $r_{out}=\frac{1}{\lambda I}$ [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17)
>
> - jednoduché: $W_1$ = 2,5 µm, $W_2$ = 12,5 µm, 1 MΩ, minimum 0,2 V, chyba 2 % *[vlastní odvození podle* [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17)*]*
> - kaskoda: $g_mr_{ds}^2$ = 500 MΩ, minimum $V_T+2V_{ON}$ = 0,9 V *[vlastní odvození podle* [[3, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=29), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)*]*

**Zkratky:** $K'$ = technologická konstanta $\mu C_{ox}$ [A/V²] · $V_{ON}$ = saturační napětí tranzistoru, totéž co $V_{DSAT}$ · $\lambda$ = modulace délky kanálu [1/V] · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ [S] · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $V_{TH}$, $V_T$ = prahové napětí

**📝 Vysvětlení**

**1. Šířky** *[vlastní odvození podle* [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17)*]*

$$
\begin{aligned}
W_2&=\frac{2\,L\,I_{OUT}}{K'\,V_{ON}^2}\\[4pt]
&=\frac{2\cdot1\cdot50}{200\cdot0{,}2^2}\\[4pt]
&=\mathbf{12{,}5}\ \mu \mathrm{m}
\end{aligned}
$$

$$
\begin{aligned}
W_1&=\frac{W_2}{5}\\[4pt]
&=\frac{12{,}5}{5}\\[4pt]
&=\mathbf{2{,}5}\ \mu \mathrm{m}
\end{aligned}
$$

**2. Výstupní odpor** *[vlastní odvození podle* [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)*]*

$$
\begin{aligned}
r_{out}&=\frac{1}{\lambda\,I_{OUT}}\\[4pt]
&=\frac{1}{0{,}02\cdot50\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{1}\ \mathrm{M}\Omega 
\end{aligned}
$$

**3. Minimum a chyba** *[vlastní odvození podle* [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7)*]*: $V_{OUT(min)}=V_{ON}$ = 0,2 V.

$$
\begin{aligned}
\frac{\Delta I}{I}&=\lambda\,\Delta V_{DS}\\[4pt]
&=0{,}02\cdot1\\[4pt]
&=\mathbf{2}\ \%
\end{aligned}
$$

**4. Kaskoda** *[vlastní odvození podle* [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=29)*]*

$$
\begin{aligned}
g_m&=\frac{2I_{OUT}}{V_{ON}}\\[4pt]
&=\frac{2\cdot50\ \mu \mathrm{A}}{0{,}2\ \mathrm{V}}\\[4pt]
&=\mathbf{500}\ \mu \mathrm{S}
\end{aligned}
$$

$$
\begin{aligned}
r_{out}&=g_m\,r_{ds}^2\\[4pt]
&=500\ \mu \mathrm{S}\cdot(1\ \mathrm{M}\Omega )^2\\[4pt]
&=\mathbf{500}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
V_{OUT(min)}&=V_T+2V_{ON}\\[4pt]
&=0{,}5+2\cdot0{,}2\\[4pt]
&=\mathbf{0{,}9}\ \mathrm{V}
\end{aligned}
$$

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=29), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 3 – diferenční pár a OTA

> **⚡ Rychlá odpověď**
>
> $G=Rg_m$, $CMRR\approx2g_mR_{ss}$ [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)
>
> - $g_{m1}$ = 210 µS, $r_{out}$ = 556 kΩ, $A_v$ = 117 *[vlastní odvození podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)*]*
> - GB = 16,7 MHz, SR = 20 V/µs, CMRR ≈ 262 (48 dB) *[vlastní odvození podle* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)*]*

**Zkratky:** **OTA** = transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ [S] · **CMRR** = potlačení souhlasného signálu (Common-Mode Rejection Ratio) · $R_{ss}$ = výstupní odpor zdroje proudu páru · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate)

**📝 Vysvětlení**

Odvození $G=R\,g_m$ [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6) a $CMRR=1+2g_mR_{ss}$ *[vlastní odvození podle* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*]* je v [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).

**1. Transkonduktance** *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)*]*

$$
\begin{aligned}
g_{m1}&=\sqrt{K'\,S\,I_5}\\[4pt]
&=\sqrt{110\cdot10\cdot40}\\[4pt]
&=\mathbf{210}\ \mu \mathrm{S}
\end{aligned}
$$

**2. Výstupní odpor:** každou větví teče polovina $I_5$, tedy 20 µA *[vlastní odvození podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15)*]*

$$
\begin{aligned}
r_{out}&=\frac{1}{\frac{I_5}{2}(\lambda_2+\lambda_4)}\\[4pt]
&=\frac{1}{20\ \mu \mathrm{A}\cdot0{,}09}\\[4pt]
&=\mathbf{556}\ \mathrm{k}\Omega 
\end{aligned}
$$

**3. Zisk** *[vlastní odvození podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15)*]*

$$
\begin{aligned}
A_v&=g_{m1}\,r_{out}\\[4pt]
&=210\ \mu \mathrm{S}\cdot556\ \mathrm{k}\Omega \\[4pt]
&=\mathbf{117}\ (41{,}3\ \mathrm{dB})
\end{aligned}
$$

**4. Kmitočet jednotkového zisku** *[vlastní odvození podle* [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)*]*

$$
\begin{aligned}
GB&=\frac{g_{m1}}{2\pi\,C_L}\\[4pt]
&=\frac{210\ \mu \mathrm{S}}{2\pi\cdot2\ \mathrm{pF}}\\[4pt]
&=\mathbf{16{,}7}\ \mathrm{MHz}
\end{aligned}
$$

**5. Rychlost přeběhu** *[vlastní odvození podle* [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6)*]*

$$
\begin{aligned}
SR&=\frac{I_5}{C_L}\\[4pt]
&=\frac{40\ \mu \mathrm{A}}{2\ \mathrm{pF}}\\[4pt]
&=\mathbf{20}\ \mathrm{V}/\mu \mathrm{s}
\end{aligned}
$$

**6. CMRR** *[vlastní odvození podle* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*]*

$$
\begin{aligned}
R_{ss}&=\frac{1}{\lambda\,I_5}\\[4pt]
&=\frac{1}{0{,}04\cdot40\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{625}\ \mathrm{k}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
CMRR&=2\,g_{m1}\,R_{ss}\\[4pt]
&=2\cdot210\ \mu \mathrm{S}\cdot625\ \mathrm{k}\Omega \\[4pt]
&=\mathbf{262}\ (48\ \mathrm{dB})
\end{aligned}
$$

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 4 – návrh dvoustupňového OZ

> **⚡ Rychlá odpověď**
>
> $I_5=SR\,C_C$ → $S_{3,4}$ z max. ICMR → $g_{m1}=GB\,C_C$ → $S_5$ z min. ICMR → $g_{m6}=10g_{m1}$ → $S_6$, $I_6$ → $S_7$ [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)
>
> - $I_5$ = 20 µA, $I_6$ = 116 µA; $S_{1,2}$ = 2, $S_{3,4}$ = 3, $S_5$ = 3, $S_6$ = 34, $S_7$ = 17 *[vlastní odvození podle* [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]*
> - $A_v$ ≈ 4200, P = 0,68 mW, PM = 70°, offset ✓ *[vlastní odvození podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]*, [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)

**Zkratky:** **OZ** = operační zesilovač · $I_5$ = proud zdroje diferenčního páru (M5) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate) · $C_C$ = kompenzační (Millerova) kapacita · $S$ = poměr rozměrů W/L daného tranzistoru · **ICMR** = rozsah souhlasného vstupního napětí (Input Common-Mode Range) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ [S] · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · $I_6$ = proud 2. stupně (M6) · **PM** = fázová bezpečnost (Phase Margin) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci

**📝 Vysvětlení**

**1. Kontrola $C_C$** *[vlastní odvození podle* [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4)*]*: zadané 2 pF stačí ✓

$$
\begin{aligned}
C_{C(min)}&=0{,}22\,C_L\\[4pt]
&=0{,}22\cdot5\\[4pt]
&=\mathbf{1{,}1}\ \mathrm{pF}
\end{aligned}
$$

**2. Proud páru** *[vlastní odvození podle* [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5)*]*

$$
\begin{aligned}
I_5&=SR\cdot C_C\\[4pt]
&=10^7\cdot2\cdot10^{-12}\\[4pt]
&=\mathbf{20}\ \mu \mathrm{A}
\end{aligned}
$$

**3. Zátěž M3, M4** *[vlastní odvození podle* [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6)*]*

$$
\begin{aligned}
S_{3{,}4}&=\frac{I_5}{K_P'\,(V_{DD}-V_{in(max)}-\lvert V_{T3}\rvert+V_{T1})^2}\\[4pt]
&=\frac{20}{50\,(2{,}5-1{,}8-0{,}85+0{,}55)^2}\\[4pt]
&=\mathbf{2{,}5}\to\mathbf{3}
\end{aligned}
$$

**4. Pár M1, M2** *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)*]*

$$
\begin{aligned}
g_{m1}&=2\pi\,GB\,C_C\\[4pt]
&=2\pi\cdot5\cdot10^6\cdot2\cdot10^{-12}\\[4pt]
&=\mathbf{62{,}8}\ \mu \mathrm{S}
\end{aligned}
$$

$$
\begin{aligned}
S_{1{,}2}&=\frac{g_{m1}^2}{K_N'\,I_5}\\[4pt]
&=\frac{62{,}8^2}{110\cdot20}\\[4pt]
&=\mathbf{1{,}8}\to\mathbf{2}
\end{aligned}
$$

**5. Zdroj M5** *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)*]*

$$
\begin{aligned}
V_{DS5}&=V_{in(min)}-V_{SS}-\sqrt{\frac{I_5}{K_N'S_1}}-V_{T1}\\[4pt]
&=1{,}5-\sqrt{\frac{20}{110\cdot2}}-0{,}85\\[4pt]
&=\mathbf{0{,}35}\ \mathrm{V}
\end{aligned}
$$

$$
\begin{aligned}
S_5&=\frac{2I_5}{K_N'\,V_{DS5}^2}\\[4pt]
&=\frac{2\cdot20}{110\cdot0{,}348^2}\\[4pt]
&=\mathbf{3}
\end{aligned}
$$

**6. Druhý stupeň** *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)*]*: druhá podmínka $2{,}2\,g_{m1}C_L/C_C$ chce jen 346 µS.

$$
\begin{aligned}
g_{m6}&=10\,g_{m1}\\[4pt]
&=10\cdot62{,}8\\[4pt]
&=\mathbf{628}\ \mu \mathrm{S}
\end{aligned}
$$

$$
\begin{aligned}
g_{m4}&=\sqrt{K_P'\,S_4\,I_5}\\[4pt]
&=\sqrt{50\cdot3\cdot20}\\[4pt]
&=\mathbf{54{,}8}\ \mu \mathrm{S}
\end{aligned}
$$

$$
\begin{aligned}
S_6&=S_4\,\frac{g_{m6}}{g_{m4}}\\[4pt]
&=3\cdot\frac{628}{54{,}8}\\[4pt]
&=\mathbf{34}
\end{aligned}
$$

$$
\begin{aligned}
I_6&=\frac{g_{m6}^2}{2K_P'\,S_6}\\[4pt]
&=\frac{628^2}{2\cdot50\cdot34}\\[4pt]
&=\mathbf{116}\ \mu \mathrm{A}
\end{aligned}
$$

**7. Zdroj M7** *[vlastní odvození podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]*

$$
\begin{aligned}
S_7&=S_5\,\frac{I_6}{I_5}\\[4pt]
&=3\cdot\frac{116}{20}\\[4pt]
&=\mathbf{17{,}4}\to\mathbf{17}
\end{aligned}
$$

**8. Kontrola zisku a příkonu** *[vlastní odvození podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]* ✓

$$
\begin{aligned}
A_v&=\frac{2\,g_{m1}\,g_{m6}}{I_5(\lambda_N+\lambda_P)\,I_6(\lambda_N+\lambda_P)}\\[4pt]
&=\frac{2\cdot62{,}8\cdot628}{20\cdot0{,}09\cdot116\cdot0{,}09}\\[4pt]
&=\mathbf{4200}\ (72{,}5\ \mathrm{dB})
\end{aligned}
$$

$$
\begin{aligned}
P&=(V_{DD}-V_{SS})(I_5+I_6)\\[4pt]
&=5\cdot136\ \mu \mathrm{W}\\[4pt]
&=\mathbf{0{,}68}\ \mathrm{mW}
\end{aligned}
$$

**9. Kontrola fázové jistoty** *[vlastní odvození podle* [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21)*]* ✓

$$
\begin{aligned}
\Phi_M&=90^\circ-\arctan\frac{GB}{p_2}-\arctan\frac{GB}{z_1}\\[4pt]
&=90^\circ-\arctan\frac{31{,}4}{125{,}7}-\arctan0{,}1\\[4pt]
&=\mathbf{70}^\circ
\end{aligned}
$$

**10. Kontrola offsetu** *[vlastní odvození podle* [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)*]* ✓

$$
\frac{S_6}{S_4}=\frac{34}{3}=11{,}3\qquad\frac{2S_7}{S_5}=\frac{2\cdot17}{3}=11{,}3
$$

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 5 – póly, nula a rozštěpení

> **⚡ Rychlá odpověď**
>
> $p_1=-\frac{1}{g_{m6}R_IR_{II}C_C}$, $p_2=-\frac{g_{m6}}{C_L}$, $z_1=+\frac{g_{m6}}{C_C}$ [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20)
>
> Dvojnásobná $C_L$: $p_2$ na polovinu, PM klesne, GB skoro stejné *[vlastní odvození podle* [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21)*]*.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ [S] · $R_I$, $R_{II}$ = odpor na výstupu 1. a 2. stupně · $C_C$ = kompenzační (Millerova) kapacita · $C_L$ = zatěžovací kapacita na výstupu · **PM** = fázová bezpečnost (Phase Margin) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth)

**📝 Vysvětlení**

$p_1=-\frac{1}{g_{m6}R_IR_{II}C_C}$, $p_2=-\frac{g_{m6}}{C_L}$, $z_1=+\frac{g_{m6}}{C_C}$ [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20). $C_C$ se Millerovým jevem zvětší v uzlu 1. stupně (pól dolů), na vysokých kmitočtech udělá z M6 diodu s odporem $1/g_{m6}$ (pól nahoru) *[vlastní úvaha]*. Nula vpravo zvedá modul a ubírá fázi *[vlastní úvaha]*. Dvojnásobná $C_L$: $p_2$ na polovinu, PM klesne, GB se skoro nezmění; musím zvětšit $C_C$ nebo $g_{m6}$ [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 6 – typy ASIC a bod zvratu

> **⚡ Rychlá odpověď**
>
> Méně masek na míru = levnější a rychlejší návrh, ale dražší a pomalejší kus [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68). ASIC se vyplatí od **2459 kusů** *[vlastní úvaha]*.

**Zkratky:** **ASIC** = zákaznický integrovaný obvod (Application-Specific IC)

**📝 Vysvětlení**

Srovnání typů [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35) je v [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md). Bod zvratu *[vlastní úvaha]*, zaokrouhleno nahoru:

$$
\begin{aligned}
n&=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}\\[4pt]
&=\frac{600\,000-10\,000}{250-10}\\[4pt]
&=\mathbf{2459}\ \text{kusů}
\end{aligned}
$$

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35), [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 7 – assertion a PSL

> **⚡ Rychlá odpověď**
>
> - Assertion: vždy platné tvrzení uvnitř návrhu, nesyntetizuje se [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12)
> - `assert never (read='1' and empty='1') @rising_edge(clk)` *[vlastní odvození podle* [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23)*]*
> - `req[->2]` končí druhým výskytem `req` [[7, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=28)

**Zkratky:** **PSL** = jazyk pro zápis vlastností návrhu (Property Specification Language)

**📝 Vysvětlení**

Assertion: vždy platné tvrzení uvnitř návrhu, nesyntetizuje se, hlásí chybu u zdroje [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12), [[7, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=29). Black box najde jen chybu, která se zpropaguje na výstup [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10). `-- psl assert never (read='1' and empty='1') @rising_edge(clk);` *[vlastní odvození podle* [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23)*]*. `req[->2]`: sekvence, která končí druhým výskytem `req` (mezi nimi mohou být taktové mezery) [[7, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=28).

**Zdroje k otázce**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10), [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=28), [[7, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení 8 – Pelgromův vztah

> **⚡ Rychlá odpověď**
>
> $\sigma^2(\Delta V_T)=\frac{A_{VT}^2}{WL}+S_{VT}^2D^2$ [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
>
> - W = 41,6 µm; pro 0,5 mV plocha 4× *[vlastní odvození podle* [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)*]*
> - corners posunou oba tranzistory stejně, offset ukáže až Monte Carlo [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), *[vlastní úvaha]*

**Zkratky:** $V_{TH}$, $V_T$ = prahové napětí · $A_{VT}$ = Pelgromova konstanta technologie [mV·µm]

**📝 Vysvětlení**

**1. Vztah** [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14); druhý člen je vzdálenost, u sousedů ho zanedbám.

$$
\sigma^2=\frac{A_{VT}^2}{WL}+S_{VT}^2D^2
$$

**2. Plocha pro σ = 1 mV** *[vlastní odvození podle* [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)*]*

$$
\begin{aligned}
WL&=\frac{A_{VT}^2}{\sigma^2}\\[4pt]
&=\frac{6{,}45^2}{1^2}\\[4pt]
&=\mathbf{41{,}6}\ \mu \mathrm{m}^{2}
\end{aligned}
$$

S L = 1 µm je tedy W = 41,6 µm. Pro 0,5 mV vyjde plocha **4×** větší.

**3. Corners** posunou oba tranzistory stejně, rozdíl ukáže až Monte Carlo [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Řešení doplňkových úloh

### Řešení D1 – IC, gm a vlastní zisk

> **⚡ Rychlá odpověď**
>
> $IC=\frac{I_D}{I_\square W/L}$ = 0,515, střední inverze; $g_m$ = 41,5 µS, $V_{DSAT}$ = 123 mV, $r_o$ = 9 MΩ, zisk 51,5 dB *[vlastní odvození podle* [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)*]*

**Zkratky:** **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $I_\square$ = technologický proud pro W/L = 1 · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ [S] · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

**1. Inverzní koeficient** *[vlastní odvození podle* [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)*]*: vychází střední inverze.

$$
\begin{aligned}
IC&=\frac{I_D}{I_\square\,W/L}\\[4pt]
&=\frac{2}{0{,}3883\cdot10}\\[4pt]
&=\mathbf{0{,}515}
\end{aligned}
$$

**2. Transkonduktance** *[mimo podklady předmětu]*

$$
\begin{aligned}
\frac{g_m}{I_D}&=\frac{1}{nU_T}\cdot\frac{2}{1+\sqrt{1+4IC}}\\[4pt]
&=28{,}55\cdot\frac{2}{1+1{,}749}\\[4pt]
&=\mathbf{20{,}8}\ \mathrm{V}^{-1}
\end{aligned}
$$

$$
\begin{aligned}
g_m&=\frac{g_m}{I_D}\,I_D\\[4pt]
&=20{,}8\cdot2\ \mu \mathrm{A}\\[4pt]
&=\mathbf{41{,}5}\ \mu \mathrm{S}
\end{aligned}
$$

**3. Saturační napětí** *[mimo podklady předmětu]*

$$
\begin{aligned}
V_{DSAT}&=U_T\left(2\sqrt{IC+0{,}25}+3\right)\\[4pt]
&=25{,}85\,(2\cdot0{,}875+3)\\[4pt]
&=\mathbf{123}\ \mathrm{mV}
\end{aligned}
$$

**4. Výstupní odpor** *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*

$$
\begin{aligned}
r_o&=\frac{V_A}{I_D}\\[4pt]
&=\frac{18\ \mathrm{V}}{2\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{9}\ \mathrm{M}\Omega 
\end{aligned}
$$

**5. Vlastní zisk** *[vlastní odvození podle* [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)*]*

$$
\begin{aligned}
A_i&=g_m\,r_o\\[4pt]
&=41{,}5\ \mu \mathrm{S}\cdot9\ \mathrm{M}\Omega \\[4pt]
&=\mathbf{374}\ (51{,}5\ \mathrm{dB})
\end{aligned}
$$

**Zdroje k otázce**

- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení D2 – Brokawova buňka

> **⚡ Rychlá odpověď**
>
> $V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}U_T\ln N$ = 1,200 V; $R_2$ = 14,9 kΩ, $R_1$ = 75,0 kΩ *[vlastní odvození podle* [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)*]*

**Zkratky:** $V_{BE}$ = napětí báze–emitor · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $N$ = poměr ploch bipolárních tranzistorů · $\Delta V_{BE}$ = rozdíl napětí báze–emitor dvou tranzistorů · **TC** = teplotní koeficient

**📝 Vysvětlení**

Odvození je v [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).

**1. Odpor $R_2$** *[vlastní odvození podle* [[9, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)*]*

$$
\begin{aligned}
\Delta V_{BE}&=U_T\ln N\\[4pt]
&=25{,}85\ \mathrm{mV}\cdot\ln10\\[4pt]
&=\mathbf{59{,}5}\ \mathrm{mV}
\end{aligned}
$$

$$
\begin{aligned}
R_2&=\frac{\Delta V_{BE}}{I}\\[4pt]
&=\frac{59{,}5\ \mathrm{mV}}{4\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{14{,}9}\ \mathrm{k}\Omega 
\end{aligned}
$$

**2. Odpor $R_1$** *[vlastní odvození podle* [[9, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=16), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)*]*

$$
\begin{aligned}
M&=\frac{\lvert TC_{V_{BE}}\rvert}{TC_{\Delta V_{BE}}}\\[4pt]
&=\frac{2}{0{,}1985}\\[4pt]
&=\mathbf{10{,}08}
\end{aligned}
$$

$$
\begin{aligned}
R_1&=\frac{M\,R_2}{2}\\[4pt]
&=\frac{10{,}08\cdot14{,}9\ \mathrm{k}\Omega }{2}\\[4pt]
&=\mathbf{75{,}0}\ \mathrm{k}\Omega 
\end{aligned}
$$

**3. Výstupní napětí** *[vlastní odvození podle* [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14)*]*

$$
\begin{aligned}
V_{BGR}&=V_{BE1}+M\,\Delta V_{BE}\\[4pt]
&=0{,}60+10{,}08\cdot0{,}0595\\[4pt]
&=\mathbf{1{,}200}\ \mathrm{V}
\end{aligned}
$$

**Zdroje k otázce**

- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8), [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), [[9, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=16), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

### Řešení D3 – zrcadlo 1 : 4, WPE a STI

> **⚡ Rychlá odpověď**
>
> `DUM O O R O O DUM`; proti WPE odstup od jámy, proti STI souvislá difúze s dummy [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)

**Zkratky:** **WPE** = vliv blízké hrany jámy na práh (Well Proximity Effect) · **STI** = izolační příkop z oxidu (Shallow Trench Isolation) · **DUM** = dummy, nefunkční tranzistor na kraji · $V_{TH}$, $V_T$ = prahové napětí · **CM** = proudové zrcadlo (Current Mirror) · **DP** = diferenční pár (Differential Pair) · **LOD** = vliv délky difúze (Length of Diffusion) · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$

**📝 Vysvětlení**

`DUM O O R O O DUM` [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30). WPE: dotace navíc u hrany jámy posune $V_{TH}$ → odstup ≥ 3 µm (CM), ≥ 5 µm (DP) [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32). STI/LOD: tlak oxidu, $I_{D}$ NMOS klesá, PMOS roste → souvislá difúze s dummy, ≥ 2,5 µm [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36).

**Zdroje k otázce**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
