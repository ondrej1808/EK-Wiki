# 14 Výpočtové příklady (AI)

> [!important] Co je to
>
> Zadání vymyslela AI podle témat přednášek, **nejde o úlohy z testu**. Všechny výsledky jsou přepočítané skriptem. Doporučené pořadí: 1, 3, 7, 8, 9, 11, 13. Vzorce viz [tahák](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Ftahak.md).

## 1. Teplota čipu a chladič (k přednášce 11)

**Zadání:** stabilizátor v TO220 ztrácí 5 W, okolí 40 °C, čip max. 125 °C, $R_{jc}$ = 1, pasta 0,1 K/W. Jaký chladič?

$$R_{THsa}\le\frac{125-40}{5}-1-0{,}1=17-1{,}1=\mathbf{15{,}9\ K/W}$$

Bez chladiče: 40 + 5·50 = 290 °C, tedy nutný. Vezmi rezervu, např. 10 K/W → čip 40 + 5·11,1 = **95,5 °C**.

## 2. LDO v SOT223 (11)

**Zadání:** 5 V → 3,3 V, 0,5 A, okolí 50 °C, $R_{THja}$ = 100 K/W.

$P$ = 1,7·0,5 = **0,85 W** → $\vartheta_j$ = 50 + 85 = **135 °C**. Pro mez 125 °C nevyhoví. Největší proud pro 125 °C: 75/100/1,7 = **0,44 A**. Pomůže víc mědi pod pouzdrem.

## 3. LDO × buck (10)

**Zadání:** 12 V → 3,3 V, 1 A. Buck má 89 %.

| | LDO | Buck |
|---|---|---|
| Ztráty | (12 − 3,3)·1 = **8,7 W** | 3,3·(1/0,89 − 1) = **0,41 W** |
| Účinnost | 3,3/12 = **27,5 %** | 89 % |
| Vstupní proud | 1 A | **0,31 A** |
| Chladič (50 → 125 °C, TO220) | ≤ 7,5 K/W | stačí DPS |

## 4. Impedance spoje (06)

**Zadání:** microstrip w = 0,2 mm, h = 0,125 mm, t = 35 µm, $\varepsilon_r$ = 4,5, mezera páru s = 0,4 mm.

$$Z_0=\frac{60}{\sqrt{0{,}475\cdot4{,}5+0{,}67}}\ln\frac{4\cdot0{,}125}{0{,}67(0{,}16+0{,}035)}=\mathbf{48\ \Omega}$$

$$Z_{diff}=2\cdot48(1-0{,}48\,e^{-0{,}96\cdot0{,}4/0{,}125})=\mathbf{94\ \Omega}$$

Stripline w = 0,1, h = 0,3 (mezi plochami), t = 18 µm: **49,8 Ω**.

## 5. Kdy přizpůsobit (06)

**Zadání:** hrana 500 ps, microstrip 50 Ω, délka 10 cm, na něm 4 vstupy po 5 pF.

- Bez zátěže: $L_{max}$ = 500/(2·56) = **4,5 cm** → 10 cm je vedení.
- Kapacita vedení: $C=t_{pd}/Z_0$ = 56 ps / 50 Ω = 1,12 pF/cm. Zátěž $C_d$ = 20 pF/10 cm = 2 pF/cm.
- $\sqrt{1+2/1{,}12}$ = 1,67 → $t'_{pd}$ = **93 ps/cm**, $Z'_0$ = 50/1,67 = **30 Ω**, $L_{max}$ = **2,7 cm**.

**Závěr:** vstupy vedení zpomalí a sníží jeho impedanci, terminace má odpovídat nižší hodnotě.

## 6. Odrazy a terminace (06)

**Zadání:** budič 3,3 V, $R_i$ = 17 Ω, vedení 50 Ω, vysokoimpedanční vstup na konci.

- Vyslaná vlna 3,3·50/67 = **2,46 V**, na otevřeném konci se zdvojnásobí na **4,93 V** (překmit 49 %).
- $\Gamma_S$ = (17 − 50)/67 = −0,49; další hodnoty: 2,50; 3,69; 3,11 V…

| Řešení | Hodnota | Proud v úrovni H |
|---|---|---|
| Sériová | 50 − 17 = **33 Ω** | 0 |
| Paralelní na GND (ideální budič) | 50 Ω | **66 mA** |
| Theveninova 100 Ω + 100 Ω | $R_1\parallel R_2$ = 50 Ω | budič 33 mA, **klidový** odběr děliče 16,5 mA |

## 7. Buck (10)

**Zadání:** 12 V → 3,3 V, 2 A, 500 kHz, zvlnění 30 %.

1. $D$ = 3,3/12 = **0,275**
2. $L=\frac{(12-3{,}3)\cdot0{,}275}{500\text{k}\cdot0{,}6}$ = **8,0 µH** → volím 10 µH
3. $\Delta I$ = 0,48 A, $I_{L,max}$ = **2,24 A** → cívka se saturací ≥ 3 A
4. $\Delta U=\frac{\Delta I}{8fC}$: 22 µF → 5,4 mV; k tomu ESR 10 mΩ → 4,8 mV
5. Dioda 0,45 V: $(1-D)\cdot2\cdot0{,}45$ = **0,65 W**; synchronní tranzistor 20 mΩ: jen 0,06 W

## 8. Boost (10)

**Zadání:** 3,3 V → 12 V, 0,3 A, 500 kHz, zvlnění 30 %.

$D$ = 1 − 3,3/12 = **0,725**; $I_L$ = 0,3/0,275 = **1,09 A** (s účinností 85 % asi 1,28 A); $L=\frac{3{,}3\cdot0{,}725}{500\text{k}\cdot0{,}327}$ = **14,6 µH** → 15 µH; špička ≈ 1,26 A ideálně. **Past:** cívku a spínač dimenzuj na vstupní proud, ne na 0,3 A.

## 9. LED (07, 13)

| Zadání | Výpočet | Výsledek |
|---|---|---|
| červená 1,8 V, 20 mA, z 5 V | (5 − 1,8)/0,02 | **160 Ω** |
| modrá 3,1 V, 10 mA, z 5 V | (5 − 3,1)/0,01 | **190 Ω** |
| modrá z 3,3 V přes 330 Ω | (3,3 − 3,1)/330 | jen **0,6 mA**, silně kolísá |
| zdroj proudu s NPN, $U_B$ = 1,3 V, 20 mA | (1,3 − 0,65)/0,02 | $R_E$ = **32,5 Ω** |

**Výkonová větev:** 5 LED po 3,1 V v sérii, 0,3 A, z 24 V.
- Odpor: 8,5 V/0,3 A = 28,3 Ω, ztráta **2,55 W**, účinnost **65 %**.
- Spínaný budič 90 %: ztráta **0,52 W**.

## 10. Laser (13)

SLD1121VS: $I_{th}$ = 40 mA, η = 0,45 mW/mA, požadavek 3 mW: $I$ = 40 + 3/0,45 = **46,7 mA**. Při ohřátí se $I_{th}$ posune, proto APC.

## 11. Blokovací kondenzátor (06, 10)

**Zadání:** odběr skočí o 0,5 A na 20 ns, dovolený pokles 0,1 V.

$$C=\frac{I\,\Delta t}{\Delta U}=\frac{0{,}5\cdot20\text{n}}{0{,}1}=\mathbf{100\ nF}$$

Vliv přívodu (100 nF):

| Celková indukčnost | Rezonance | Impedance při 100 MHz (jen L) |
|---|---|---|
| 1 nH (vlastní prokov hned u plošky) | 15,9 MHz | 0,63 Ω |
| 6 nH (+ 5 mm spoje) | 6,5 MHz | **3,8 Ω** |

Nad rezonancí rozhoduje **indukčnost, ne kapacita**. Proto krátké spoje a malé pouzdro.

## 12. Šířka a úbytek spoje

> [!warning] Mimo podklady
>
> Přednášky vzorec neuvádějí, ve složce je jen program `proudova_zatez.exe` (neotevřen). Použit vztah z IPC-2221: $I=k\,\Delta T^{0{,}44}A^{0{,}725}$, A v mil², k = 0,048 vně, 0,024 uvnitř.

| Proud | Vně, 35 µm, +10 K | Vně, +20 K | Uvnitř, +10 K |
|---|---|---|---|
| 1 A | 0,30 mm | 0,20 mm | 0,78 mm |
| **2 A** | **0,78 mm** | 0,51 mm | 2,0 mm |
| 5 A | 2,8 mm | 1,8 mm | 7,2 mm |

Úbytek: 5 cm × 0,8 mm × 35 µm: $R=\rho l/S$ = **31 mΩ** (čtverec mědi ≈ 0,5 mΩ), při 2 A **61 mV** a 0,12 W.

## 13. Dělič zpětné vazby (10/20)

$U_{REF}$ = 0,8 V, chci 5 V, $R_1$ = 16 kΩ: $R_2=\frac{16}{5/0{,}8-1}$ = **3,05 kΩ**. Slide to skládá z 3,3k ∥ 39k = 3,04k → 5,01 V.

## 14. Ferit a LC filtr (Power seminář, strany PDF 38 a 57)

- $Z_A+Z_B$ = 20 Ω, ferit 220 Ω: $A=20\log(240/20)$ = **21,6 dB**.
- $f_{sw}$ = 1,6 MHz → $f_0$ = 160 kHz, C = 1 µF: $L=\frac{1}{(2\pi f_0)^2C}$ = **0,99 µH**.

## 15. Pull-up I²C

Viz [05](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F05-sbernice.md): 3,3 V, 400 kb/s, 200 pF → 967 Ω až 1,77 kΩ. Při 400 pF na 400 kb/s by $R_{p,max}$ kleslo na 885 Ω, tedy **pod minimum**: nutný silnější výstup, repeater nebo nižší rychlost.
