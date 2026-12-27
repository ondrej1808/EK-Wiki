# 11 – Cvičný písemný test s řešením (AI)

> [!warning] Cvičné otázky (AI)
>
> Test jsem sestavil podle důrazu přednášek. **Není to skutečné zadání**, přednášky žádné vzorové otázky neobsahují. Bodování (60 b.) je vlastní. Doporučený čas 100 minut, jen kalkulačka.

**Parametry procesu** (jako v přednášce 06, pokud není řečeno jinak): $K_N'$ = 110 µA/V², $K_P'$ = 50 µA/V², $V_T$ = 0,55 až 0,85 V, $\lambda_N$ = 0,04 V⁻¹, $\lambda_P$ = 0,05 V⁻¹, L = 1 µm [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14).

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

**Zkratky:** $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²) · $V_{ON}$ = saturační napětí tranzistoru, totéž co $V_{DSAT}$ · $\lambda$ = modulace délky kanálu (1/V) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $V_{TH}$, $V_T$ = prahové napětí

**📝 Vysvětlení**

$W_2=\frac{2\cdot1\cdot50}{200\cdot0{,}04}$ = **12,5 µm**, $W_1$ = **2,5 µm** *[vlastní odvození podle* [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17)*]*. $r_{out}=\frac{1}{0{,}02\cdot50\,\mu}$ = **1 MΩ** *[vlastní odvození podle* [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)*]*, $V_{OUT(min)}$ = **0,2 V**, chyba $\lambda\Delta V_{DS}$ = **2 %** *[vlastní odvození podle* [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7)*]*. Kaskoda: $g_m=\frac{2\cdot50\,\mu}{0{,}2}$ = 500 µS → $r_{out}\approx500\,\mu\cdot(1\,\text{M})^2$ = **500 MΩ**, $V_{OUT(min)}=0{,}5+0{,}4$ = **0,9 V** *[vlastní odvození podle* [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=29)*]*.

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

**Zkratky:** **OTA** = transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · **CMRR** = potlačení souhlasného signálu (Common-Mode Rejection Ratio) · $R_{ss}$ = výstupní odpor zdroje proudu páru · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate)

**📝 Vysvětlení**

Odvození v [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md): $G=Rg_m$ [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6), $CMRR=1+2g_mR_{ss}$ *[vlastní odvození podle* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*]*. Čísla: $g_{m1}=\sqrt{110\cdot10\cdot40}$ = **210 µS** *[vlastní odvození podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)*]*; $r_{out}=\frac{1}{20\,\mu\cdot0{,}09}$ = **556 kΩ** *[vlastní odvození podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15)*]*; $A_v$ = **117** (41,3 dB) *[vlastní odvození podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15)*]*; $GB=\frac{210\,\mu}{2\,\text{p}}$ = 105 Mrad/s = **16,7 MHz** *[vlastní odvození podle* [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)*]*; $SR=\frac{40\,\mu}{2\,\text{p}}$ = **20 V/µs** *[vlastní odvození podle* [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6)*]*; $R_{ss}=\frac{1}{0{,}04\cdot40\,\mu}$ = 625 kΩ → CMRR ≈ **262** (48 dB) *[vlastní odvození podle* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*]*.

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

**Zkratky:** **OZ** = operační zesilovač · $I_5$ = proud zdroje diferenčního páru (M5) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate) · $C_C$ = kompenzační (Millerova) kapacita · $S$ = poměr rozměrů W/L daného tranzistoru · **ICMR** = rozsah souhlasného vstupního napětí (Input Common-Mode Range) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · $I_6$ = proud 2. stupně (M6) · **PM** = fázová bezpečnost (Phase Margin) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci

**📝 Vysvětlení**

Kontrola $C_C$: $0{,}22\cdot5$ = 1,1 pF < 2 pF ✓ *[vlastní odvození podle* [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4)*]*

| Veličina a zdroj vztahu | Výpočet (vlastní) | Volba |
|---|---|---|
| $I_5$ [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5) | $10^7\cdot2\cdot10^{-12}$ | **20 µA** |
| $S_3=S_4$ [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6) | $\frac{20}{50(2{,}5-1{,}8-0{,}85+0{,}55)^2}$ = 2,5 | **3** |
| $g_{m1}$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $2\pi\cdot5\cdot10^6\cdot2\cdot10^{-12}$ | **62,8 µS** |
| $S_1=S_2$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $\frac{62{,}8^2}{110\cdot20}$ = 1,8 | **2** |
| $V_{DS5(sat)}$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $1{,}5-\sqrt{\frac{20}{110\cdot2}}-0{,}85$ | 0,35 V |
| $S_5$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $\frac{40}{110\cdot0{,}348^2}$ | **3** |
| $g_{m6}$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12) | $\max(628;\ 2{,}2\cdot62{,}8\cdot2{,}5=346)$ | **628 µS** |
| $S_6$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $g_{m4}=\sqrt{50\cdot3\cdot20}$ = 54,8 µS; $3\cdot\frac{628}{54{,}8}$ | **34** |
| $I_6$ [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) | $\frac{628^2}{2\cdot50\cdot34}$ | **116 µA** |
| $S_7$ [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8) | $3\cdot\frac{116}{20}$ = 17,4 | **17** |

$A_v=\frac{2\cdot62{,}8\cdot628}{20\cdot0{,}09\cdot116\cdot0{,}09}$ ≈ **4200** (72,5 dB) ✓ *[vlastní odvození podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]*; $P=5\cdot136\,\mu$ = **0,68 mW** ✓ *[vlastní odvození podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)*]*; $\Phi_M=90-\arctan\frac{31{,}4}{125{,}7}-\arctan0{,}1$ = **70°** ✓ *[vlastní odvození podle* [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21)*]*; offset: $\frac{34}{3}=11{,}3=\frac{2\cdot17}{3}$ ✓ *[vlastní odvození podle* [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)*]*.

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

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $R_I$, $R_{II}$ = odpor na výstupu 1. a 2. stupně · $C_C$ = kompenzační (Millerova) kapacita · $C_L$ = zatěžovací kapacita na výstupu · **PM** = fázová bezpečnost (Phase Margin) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth)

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

Srovnání typů [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35) je v [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md). $n=\frac{600\,000-10\,000}{250-10}$ = **2459 kusů** (zaokrouhleno nahoru) *[vlastní úvaha]*.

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

**Zkratky:** $V_{TH}$, $V_T$ = prahové napětí · $A_{VT}$ = Pelgromova konstanta technologie (mV·µm)

**📝 Vysvětlení**

$\sigma^2=\frac{A_{VT}^2}{WL}+S_{VT}^2D^2$ [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14). $WL=6{,}45^2$ = 41,6 µm² → W = **41,6 µm**; pro 0,5 mV **4×** větší plocha *[vlastní odvození podle* [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)*]*. Corners posunou oba tranzistory stejně, rozdíl ukáže až Monte Carlo [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Řešení doplňkových úloh

### Řešení D1 – IC, gm a vlastní zisk

> **⚡ Rychlá odpověď**
>
> $IC=\frac{I_D}{I_\square W/L}$ = 0,515, střední inverze; $g_m$ = 41,5 µS, $V_{DSAT}$ = 123 mV, $r_o$ = 9 MΩ, zisk 51,5 dB *[vlastní odvození podle* [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)*]*

**Zkratky:** **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $I_\square$ = technologický proud pro W/L = 1 · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

$IC=\frac{2}{0{,}3883\cdot10}=0{,}515$ → střední inverze *[vlastní odvození podle* [[10, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=16)*]*. $\frac{g_m}{I_D}=28{,}55\cdot\frac{2}{1+1{,}749}=20{,}8$ V⁻¹ → $g_m$ = **41,5 µS** *[mimo podklady předmětu]*. $V_{DSAT}=25{,}85(2\cdot0{,}875+3)$ = **123 mV** *[mimo podklady předmětu]*. $r_o=18/2\,\mu$ = **9 MΩ** *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*. $A_i=374$ = **51,5 dB** *[vlastní odvození podle* [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)*]*.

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

Odvození v [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md). $\Delta V_{BE}=25{,}85\cdot\ln10$ = 59,5 mV → $R_2$ = **14,9 kΩ** *[vlastní odvození podle* [[9, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)*]*. TC = 0,1985 mV/K → $M=2/0{,}1985=10{,}08$ → $R_1=M R_2/2$ = **75,0 kΩ** *[vlastní odvození podle* [[9, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=16), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)*]*. $V_{BGR}=0{,}60+10{,}08\cdot0{,}0595$ = **1,200 V** *[vlastní odvození podle* [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14)*]*.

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
