# 14 Výpočtové příklady (AI)

> [!important] Co je to
>
> Zadání vymyslela AI podle témat přednášek, **nejde o úlohy z testu**. Všechny výsledky jsou přepočítané skriptem. Doporučené pořadí: 1, 3, 7, 8, 9, 11, 13. Vzorce viz [tahák](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Ftahak.md).

## 1. Teplota čipu a chladič (k přednášce 11)

> **Znění:** stabilizátor v TO220 ztrácí 5 W, okolí 40 °C, čip max. 125 °C, $R_{jc}$ = 1, pasta 0,1 K/W. Jaký chladič?

> **⚡ Rychlá odpověď**
>
> $$R_{THsa}\le\frac{\vartheta_{j,max}-\vartheta_a}{P}-R_{jc}-R_{cs}=\mathbf{15{,}9\ K/W}$$
>
> *Podle* [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*, dosazení vlastní*
>
> Bez chladiče by čip měl 290 °C. S rezervou 10 K/W vyjde **95,5 °C** *[vlastní výpočet podle* [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*.

**📝 Vysvětlení**

Dovolené oteplení 125 − 40 = 85 K vydělíme výkonem a dostaneme největší celkový odpor. Od něj odečteme přechod čip–pouzdro a pastu, zbytek smí mít chladič [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42).

$$R_{THsa}\le\frac{125-40}{5}-1-0{,}1=17-1{,}1=\mathbf{15{,}9\ K/W}$$

Bez chladiče: 40 + 5·50 = 290 °C, tedy nutný *[vlastní výpočet podle* [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*. Vezmi rezervu, např. 10 K/W → čip 40 + 5·11,1 = **95,5 °C** *[vlastní výpočet podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)*]*.

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)

## 2. LDO v SOT223

> **Znění:** 5 V → 3,3 V, 0,5 A, okolí 50 °C, $R_{THja}$ = 100 K/W.

> **⚡ Rychlá odpověď**
>
> $\vartheta_j=\vartheta_a+(U_1-U_2)\,I\,R_{THja}$ = **135 °C**, pro mez 125 °C nevyhoví. Největší proud **0,44 A** *[vlastní výpočet podle* [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*.

**📝 Vysvětlení**

Na lineárním stabilizátoru zůstane rozdíl napětí, protéká jím celý výstupní proud. Největší proud dostaneme obráceně: dovolené oteplení 75 K / 100 K/W dá výkon 0,75 W a ten dělíme úbytkem 1,7 V *[vlastní odvození podle* [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*.

$P$ = 1,7·0,5 = **0,85 W** → $\vartheta_j$ = 50 + 85 = **135 °C**. Pro mez 125 °C nevyhoví. Největší proud pro 125 °C: 75/100/1,7 = **0,44 A** *[vlastní výpočet podle* [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*. Pomůže víc mědi pod pouzdrem [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49).

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49)

## 3. LDO × buck

> **Znění:** 12 V → 3,3 V, 1 A. Buck má 89 %.

> **⚡ Rychlá odpověď**
>
> $P_{LDO}=(U_1-U_2)\,I$ = **8,7 W**, $\eta=U_2/U_1$ = **27,5 %** *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*
>
> $P_{buck}=P_{out}\left(\frac1\eta-1\right)$ = **0,41 W**, vstupní proud **0,31 A**. LDO potřebuje chladič, buck ne *[vlastní výpočet]*.

**📝 Vysvětlení**

Vstupní proud LDO se rovná výstupnímu. U bucku vyjde z výkonu: 3,3 W / (0,89 · 12 V) *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*.

| | LDO | Buck |
|---|---|---|
| Ztráty | (12 − 3,3)·1 = **8,7 W** | 3,3·(1/0,89 − 1) = **0,41 W** |
| Účinnost | 3,3/12 = **27,5 %** | 89 % |
| Vstupní proud | 1 A | **0,31 A** |
| Chladič (50 → 125 °C, TO220) | ≤ 7,5 K/W | stačí DPS |

*Vlastní odvození z příkladu* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)

## 4. Impedance spoje

> **Znění:** microstrip w = 0,2 mm, h = 0,125 mm, t = 35 µm, $\varepsilon_r$ = 4,5, mezera páru s = 0,4 mm.

> **⚡ Rychlá odpověď**
>
> Samotný spoj a pár [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), koeficient 0,475 [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29):
>
> $$Z_0=\frac{60}{\sqrt{0{,}475\,\varepsilon_r+0{,}67}}\ln\frac{4h}{0{,}67(0{,}8w+t)}=\mathbf{48\ \Omega}$$
>
> $$Z_{diff}=2Z_0\left(1-0{,}48\,e^{-0{,}96\,s/h}\right)=\mathbf{94\ \Omega}$$
>
> *Vztahy pro pár* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*, dosazení vlastní*

**📝 Vysvětlení**

Všechny rozměry dosadíme v mm: 0,8w = 0,16 a t = 0,035. Pro pár použijeme vypočtené $Z_0$ a poměr s/h = 3,2 *[vlastní výpočet]*.

$$Z_0=\frac{60}{\sqrt{0{,}475\cdot4{,}5+0{,}67}}\ln\frac{4\cdot0{,}125}{0{,}67(0{,}16+0{,}035)}=\mathbf{48\ \Omega}$$

$$Z_{diff}=2\cdot48(1-0{,}48\,e^{-0{,}96\cdot0{,}4/0{,}125})=\mathbf{94\ \Omega}$$

*Vztah podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*, koeficient 0,475* [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

Stripline w = 0,1, h = 0,3 (mezi plochami), t = 18 µm: **49,8 Ω** *[vlastní výpočet podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*]*.

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 5. Kdy přizpůsobit

> **Znění:** hrana 500 ps, microstrip 50 Ω, délka 10 cm, na něm 4 vstupy po 5 pF.

> **⚡ Rychlá odpověď**
>
> $L_{max}=\frac{t_r}{2t_{pd}}$ = **4,5 cm**, se zátěží **2,7 cm** → spoj 10 cm je nutné přizpůsobit *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*.
>
> $t'_{pd}=t_{pd}\sqrt{1+C_d/C}$ = **93 ps/cm**, $Z'_0=Z_0/\sqrt{1+C_d/C}$ = **30 Ω** *[vlastní výpočet podle* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*.

**📝 Vysvětlení**

- Bez zátěže: $L_{max}$ = 500/(2·56) = **4,5 cm** → 10 cm je vedení *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*]*.
- Kapacita vedení: $C=t_{pd}/Z_0$ = 56 ps / 50 Ω = 1,12 pF/cm. Zátěž $C_d$ = 20 pF/10 cm = 2 pF/cm *[vlastní odvození podle* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*.
- $\sqrt{1+2/1{,}12}$ = 1,67 → $t'_{pd}$ = **93 ps/cm**, $Z'_0$ = 50/1,67 = **30 Ω**, $L_{max}$ = **2,7 cm** *[vlastní výpočet podle* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*.

**Závěr:** vstupy vedení zpomalí a sníží jeho impedanci, terminace má odpovídat nižší hodnotě [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19).

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 6. Odrazy a terminace

> **Znění:** budič 3,3 V, $R_i$ = 17 Ω, vedení 50 Ω, vysokoimpedanční vstup na konci.

> **⚡ Rychlá odpověď**
>
> - Bez terminace: vyslaná vlna $U\frac{Z_0}{R_i+Z_0}$ = 2,46 V, na konci **4,93 V** (překmit 49 %) *[mimo podklady předmětu]*.
> - **Sériová:** $R_S=Z_0-R_i$ = **33 Ω** u vysílače, trvalý proud 0 *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*.
> - **Paralelní:** $R=Z_0$ = 50 Ω na konci, trvalý proud **66 mA** *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*.

**📝 Vysvětlení**

Výstupní odpor budiče a vedení tvoří dělič. Otevřený konec má Γ = +1, proto se tam napětí zdvojnásobí. Vlna se vrátí k budiči, odrazí se s $\Gamma_S$ a napětí na konci se postupně ustálí na 3,3 V *[mimo podklady předmětu]*.

- Vyslaná vlna 3,3·50/67 = **2,46 V**, na otevřeném konci se zdvojnásobí na **4,93 V** (překmit 49 %) *[vlastní výpočet]*.
- $\Gamma_S$ = (17 − 50)/67 = −0,49; další hodnoty: 2,50; 3,69; 3,11 V… *[vlastní výpočet]*

| Řešení | Hodnota | Proud v úrovni H |
|---|---|---|
| Sériová | 50 − 17 = **33 Ω** | 0 |
| Paralelní na GND (ideální budič) | 50 Ω | **66 mA** |
| Theveninova 100 Ω + 100 Ω | $R_1\parallel R_2$ = 50 Ω | budič 33 mA, **klidový** odběr děliče 16,5 mA |

*Proudy vypočtené, zapojení podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

## 7. Buck

> **Znění:** 12 V → 3,3 V, 2 A, 500 kHz, zvlnění 30 %.

> **⚡ Rychlá odpověď**
>
> - $D=U_2/U_1$ = **0,275** [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
> - $L=\frac{(U_1-U_2)D}{f\,\Delta I}$ = **8,0 µH** → 10 µH *[vlastní výpočet podle* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*
> - $I_{L,max}=I_2+\Delta I/2$ = **2,24 A** → cívka se saturací ≥ 3 A *[vlastní výpočet podle* [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*

**📝 Vysvětlení**

Zvlnění 30 % z 2 A je 0,6 A. Po zaokrouhlení L nahoru se zvlnění zmenší, proto se v bodě 3 počítá znovu *[vlastní výpočet]*.

1. $D$ = 3,3/12 = **0,275** *[vlastní výpočet podle* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2)*]*
2. $L=\frac{(12-3{,}3)\cdot0{,}275}{500\text{k}\cdot0{,}6}$ = **8,0 µH** → volím 10 µH *[vlastní výpočet podle* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2)*]*
3. $\Delta I$ = 0,48 A, $I_{L,max}$ = **2,24 A** → cívka se saturací ≥ 3 A *[vlastní výpočet podle* [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*
4. $\Delta U=\frac{\Delta I}{8fC}$: 22 µF → 5,4 mV; k tomu ESR 10 mΩ → 4,8 mV *[vlastní výpočet podle* [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)*]*
5. Dioda 0,45 V: $(1-D)\cdot2\cdot0{,}45$ = **0,65 W** *[vlastní výpočet podle* [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4)*]*; synchronní tranzistor 20 mΩ: jen 0,06 W *[vlastní výpočet]*

**Zdroje k otázce**

- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4), [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)

## 8. Boost

> **Znění:** 3,3 V → 12 V, 0,3 A, 500 kHz, zvlnění 30 %.

> **⚡ Rychlá odpověď**
>
> - $D=1-U_1/U_2$ = **0,725** [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
> - $I_L=\frac{I_2}{1-D}$ = **1,09 A**, špička ≈ 1,25 A *[vlastní výpočet podle* [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)*]*
> - $L=\frac{U_1D}{f\,\Delta I}$ = **14,6 µH** → 15 µH *[vlastní výpočet podle* [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2)*]*

**📝 Vysvětlení**

Cívkou boostu teče vstupní proud, zvlnění 30 % se proto bere z 1,09 A (0,327 A) [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3).

$D$ = 1 − 3,3/12 = **0,725**; $I_L$ = 0,3/0,275 = **1,09 A** (s účinností 85 % asi 1,28 A); $L=\frac{3{,}3\cdot0{,}725}{500\text{k}\cdot0{,}327}$ = **14,6 µH** → 15 µH; špička ≈ 1,25 A ideálně *[vlastní výpočet podle* [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)*]*. **Past:** cívku a spínač dimenzuj na vstupní proud, ne na 0,3 A [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3).

**Zdroje k otázce**

- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)

## 9. LED

> **⚡ Rychlá odpověď**
>
> - $R=(U-U_F)/I$: červená z 5 V **160 Ω**, modrá z 5 V **190 Ω** *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*.
> - Modrá z 3,3 V přes 330 Ω: jen **0,6 mA** *[vlastní výpočet podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*.
> - Zdroj proudu: $R_E=(U_B-U_{BE})/I$ = **32,5 Ω** *[mimo podklady předmětu]*.
> - 5 LED z 24 V: odpor ztratí **2,55 W** (účinnost 65 %), spínaný budič **0,52 W** *[vlastní výpočet]*.

**📝 Vysvětlení**

| Zadání | Výpočet | Výsledek |
|---|---|---|
| červená 1,8 V, 20 mA, z 5 V | (5 − 1,8)/0,02 | **160 Ω** |
| modrá 3,1 V, 10 mA, z 5 V | (5 − 3,1)/0,01 | **190 Ω** |
| modrá z 3,3 V přes 330 Ω | (3,3 − 3,1)/330 | jen **0,6 mA**, silně kolísá |
| zdroj proudu s NPN, $U_B$ = 1,3 V, 20 mA | (1,3 − 0,65)/0,02 | $R_E$ = **32,5 Ω** |

*Odpory odvozené ze zapojení* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*, zdroj proudu s NPN* *[mimo podklady předmětu]*

**Výkonová větev:** 5 LED po 3,1 V v sérii, 0,3 A, z 24 V *[vlastní výpočet]*:

- Odpor: 8,5 V/0,3 A = 28,3 Ω, ztráta **2,55 W**, účinnost **65 %** *[vlastní výpočet]*.
- Spínaný budič 90 %: ztráta **0,52 W** *[vlastní výpočet]*.

**Zdroje k otázce**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)

## 10. Laser

> **⚡ Rychlá odpověď**
>
> $$I=I_{th}+\frac{P_{opt}}{\eta_d}=\mathbf{46{,}7\ mA}$$
>
> *[vlastní odvození podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*]*

**📝 Vysvětlení**

Vztah $P_{opt}=\eta_d(I-I_{th})$ vyřešíme pro proud *[vlastní odvození podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*]*.

SLD1121VS: $I_{th}$ = 40 mA, η = 0,45 mW/mA, požadavek 3 mW: $I$ = 40 + 3/0,45 = **46,7 mA** *[vlastní výpočet podle* [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)*]*. Při ohřátí se $I_{th}$ posune, proto APC [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).

**Zdroje k otázce**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16)

## 11. Blokovací kondenzátor

> **Znění:** odběr skočí o 0,5 A na 20 ns, dovolený pokles 0,1 V.

> **⚡ Rychlá odpověď**
>
> $$C=\frac{I\,\Delta t}{\Delta U}=\mathbf{100\ nF}$$
>
> *Vlastní odvození z definice kapacity* [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)
>
> Nad rezonancí $f_0=\frac{1}{2\pi\sqrt{LC}}$ rozhoduje indukčnost přívodu, proto krátké spoje a malé pouzdro *[mimo podklady předmětu]*.

**📝 Vysvětlení**

Kondenzátor musí po dobu skoku dodat náboj $I\,\Delta t$ = 10 nC a napětí přitom smí klesnout jen o $\Delta U$ *[vlastní výpočet]*.

$$C=\frac{I\,\Delta t}{\Delta U}=\frac{0{,}5\cdot20\text{n}}{0{,}1}=\mathbf{100\ nF}$$

*Vlastní odvození z definice kapacity* [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)

Vliv přívodu (100 nF) *[vlastní výpočet]*:

| Celková indukčnost | Rezonance | Impedance při 100 MHz (jen L) |
|---|---|---|
| 1 nH (vlastní prokov hned u plošky) | 15,9 MHz | 0,63 Ω |
| 6 nH (+ 5 mm spoje) | 6,5 MHz | **3,8 Ω** |

Nad rezonancí rozhoduje **indukčnost, ne kapacita**. Proto krátké spoje a malé pouzdro *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)

## 12. Šířka a úbytek spoje

> **⚡ Rychlá odpověď**
>
> - 2 A vně, 35 µm, +10 K: šířka **0,78 mm** (IPC-2221) *[mimo podklady předmětu]*.
> - $R=\rho l/S$ = **31 mΩ**, úbytek $RI$ = **61 mV**, ztráta $RI^2$ = 0,12 W *[vlastní odvození podle* [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)*]*.

**📝 Vysvětlení**

> [!warning] Mimo podklady
>
> Přednášky vzorec neuvádějí, ve složce je jen program `proudova_zatez.exe` (neotevřen). Použit vztah z IPC-2221: $I=k\,\Delta T^{0{,}44}A^{0{,}725}$, A v mil², k = 0,048 vně, 0,024 uvnitř *[mimo podklady předmětu]*.

| Proud | Vně, 35 µm, +10 K | Vně, +20 K | Uvnitř, +10 K |
|---|---|---|---|
| 1 A | 0,30 mm | 0,20 mm | 0,78 mm |
| **2 A** | **0,78 mm** | 0,51 mm | 2,0 mm |
| 5 A | 2,8 mm | 1,8 mm | 7,2 mm |

Úbytek: 5 cm × 0,8 mm × 35 µm: $R=\rho l/S$ = **31 mΩ** (čtverec mědi ≈ 0,5 mΩ), při 2 A **61 mV** a 0,12 W *[vlastní odvození podle* [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)*]*.

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)

## 13. Dělič zpětné vazby

> **⚡ Rychlá odpověď**
>
> $$R_2=\frac{R_1}{U_2/U_{REF}-1}=\mathbf{3{,}05\ k\Omega}$$
>
> *Vlastní odvození z zapojení děliče* [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)

**📝 Vysvětlení**

Vychází se z $U_2=U_{REF}(1+R_1/R_2)$, odkud se vyjádří $R_2$ [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5).

$U_{REF}$ = 0,8 V, chci 5 V, $R_1$ = 16 kΩ: $R_2=\frac{16}{5/0{,}8-1}$ = **3,05 kΩ**. Slide to skládá z 3,3k ∥ 39k = 3,04k → 5,01 V [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20).

*Vlastní odvození z zapojení děliče* [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)

## 14. Ferit a LC filtr

> **⚡ Rychlá odpověď**
>
> - $A=20\log\frac{Z_A+Z_F+Z_B}{Z_A+Z_B}$ = **21,6 dB** *[vlastní výpočet podle* [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*
> - $f_0\approx f_{sw}/10$, $L=\frac{1}{(2\pi f_0)^2C}$ = **0,99 µH** *[vlastní výpočet podle* [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*

**📝 Vysvětlení**

Ferit zvětší impedanci smyčky z 20 na 240 Ω. Mezní kmitočet LC filtru volíme desetinu spínacího a z Thomsonova vztahu vyjádříme L [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

- $Z_A+Z_B$ = 20 Ω, ferit 220 Ω: $A=20\log(240/20)$ = **21,6 dB** *[vlastní výpočet podle* [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*.
- $f_{sw}$ = 1,6 MHz → $f_0$ = 160 kHz, C = 1 µF: $L=\frac{1}{(2\pi f_0)^2C}$ = **0,99 µH** *[vlastní výpočet podle* [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*.

**Zdroje k otázce**

- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## 15. Pull-up I²C

> **⚡ Rychlá odpověď**
>
> - $R_{p,min}=\frac{V_{DD}-V_{OL}}{I_{OL}}$ = **967 Ω** *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*
> - $R_{p,max}=\frac{t_r}{0{,}8473\,C_b}$ = **1,77 kΩ** (200 pF) *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*

**📝 Vysvětlení**

Minimum: (3,3 − 0,4) V / 3 mA. Maximum: 300 ns / (0,8473 · 200 pF). Zdola omezuje proud výstupu, shora doba náběhu [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[18, s. 3]](https://www.ti.com/lit/pdf/slva689#page=3).

Viz [05](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F05-sbernice.md): 3,3 V, 400 kb/s, 200 pF → 967 Ω až 1,77 kΩ *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*. Při 400 pF na 400 kb/s by $R_{p,max}$ kleslo na 885 Ω, tedy **pod minimum**: nutný silnější výstup, repeater nebo nižší rychlost *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*.

**Zdroje k otázce**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)
- [18] ARORA, R. *I2C Bus Pullup Resistor Calculation*: [[18, s. 3]](https://www.ti.com/lit/pdf/slva689#page=3)
