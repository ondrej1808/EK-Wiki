# 7 – Bandgap reference (Brokawova buňka)

*Zdroj: [cvičení 002, s. 3–23](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3); [cvičení 003, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=4); [cvičení 008, s. 7–35](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=7); domácí úkol hw08 (verze 3).*

> **⚡ Rychlé shrnutí**
>
> - Sečtu napětí, které s teplotou klesá ($V_{BE}$, asi −2 mV/°C), a napětí, které roste ($\Delta V_{BE}=U_T\ln N$).
> - Brokaw: $V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}U_T\ln N\approx1{,}2$ V. Záleží jen na **poměru** odporů.
> - OZ vyrovná kolektorová napětí, tedy proudy. Vstup „+“ patří na kolektor Q1.
> - Zbude parabola $T\ln T$, ve cvičení 12,6 ppm/°C.
> - Druhý stabilní stav je nulový proud, proto startup.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **OZ** | operační zesilovač |
| **CTAT** | s teplotou klesá (Complementary To Absolute Temperature) |
| **PTAT** | roste úměrně absolutní teplotě (Proportional To Absolute Temperature) |
| **TC** | teplotní koeficient |
| **VDD** | kladné napájení |
| **PVT** | proces, napětí, teplota (Process, Voltage, Temperature) |
| **PSRR** | potlačení vlivu napájení (Power Supply Rejection Ratio) |
| **RC** | odpor a kapacita, časová konstanta $RC$ |
| **CMOS** | technologie s NMOS i PMOS na jednom čipu (Complementary MOS) |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **PNP** | bipolární tranzistor PNP |
| **DC** | stejnosměrný (Direct Current) |
| **BJT** | bipolární tranzistor |

## Princip

Čip potřebuje napětí nezávislé na procesu, napájení a teplotě. Sečtou se dvě napětí s opačnou teplotní závislostí:

$$
V_{REF}=\underbrace{V_{BE}}_{\text{CTAT, klesá}}+\underbrace{M\,U_T}_{\text{PTAT, roste}}
$$

*Zdroj: [cvičení 002, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10)*

| | CTAT | PTAT |
|---|---|---|
| Zdroj | $V_{BE}$ jednoho tranzistoru | $\Delta V_{BE}$ dvou tranzistorů s různou proudovou hustotou |
| Teplotní koeficient | ≈ −2,2 mV/°C (slidy; reálně −1,5 až −2,2) | $U_T$: +0,085 mV/°C; $\Delta V_{BE}$: ještě × ln N |

*Zdroj: [cvičení 002, s. 5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=5); [cvičení 002, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8)*

![CTAT, PTAT a výsledná křivost](magistr/B2M34NAIO/img/bgr-teplota.svg)

*Překresleno podle: [cvičení 002, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10); výsledná parabola [cvičení 002, s. 23](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=23)*

### Odvození $\Delta V_{BE}$

$$
V_{BE}=U_T\ln\frac{I_C}{J_SA_E}\ \Rightarrow\ \Delta V_{BE}=V_{BE1}-V_{BE2}=U_T\ln\left(\frac{I_1}{I_2}\cdot\frac{A_2}{A_1}\right)=U_T\ln N
$$

*Zdroj: [cvičení 002, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=8)*

při $I_1=I_2$ a $A_2=N A_1$. Vypadlo $J_S$, tedy veškerá závislost na procesu; zůstala jen $kT/q$ a poměr ploch.

### Proč $V_{BE}$ s teplotou klesá

> [!warning] Mimo podklady
>
> Slidy ([cvičení 002, s. 5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=5)) to zdůvodňují poklesem šířky zakázaného pásu. Přesněji: sám $U_T$ by $V_{BE}$ zvedal, ale **nasycený proud** $I_S\propto T^{4+m}e^{-E_g/kT}$ ($m\approx-1{,}5$) roste s teplotou exponenciálně, takže na stejný proud stačí menší $V_{BE}$:
> $$\frac{\partial V_{BE}}{\partial T}=\frac{V_{BE}-(4+m)U_T-E_g/q}{T}$$
> Pro $V_{BE}$ = 0,75 V je to −1,45 mV/K, pro 0,60 V −1,95 mV/K. Menší proudová hustota = nižší $V_{BE}$ = strmější pokles.
>
> Dosazením do podmínky nulového koeficientu vyjde $V_{REF}\approx E_g/q+(4+m)U_T\approx1{,}2$ V. Odtud název **bandgap** a proto výstup vždy asi 1,2 V.
>
> *Mimo přednášky: vlastní odvození z teplotní závislosti $I_S$; šířka pásu $E_g(T)$ v modelu tranzistoru [Kapitola 4 (IASA), s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=21)*

## Brokawova buňka

![Brokawova buňka](magistr/B2M34NAIO/img/brokaw.svg)

*Překresleno podle: [cvičení 002, s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=12)*

**Funkce krok za krokem:**
1. OZ řídí báze tak, aby kolektory měly stejné napětí. Protože $R_3=R_4$, je $I_1=I_2=I$.
2. Q2 má 8× větší plochu, tedy menší $V_{BE}$. Rozdíl $\Delta V_{BE}$ zůstane na $R_2$: $I_2=\Delta V_{BE}/R_2$, **proud je PTAT**.
3. Odporem $R_1$ teče $I_1+I_2=2I$: $V_{PTAT}=2IR_1$.

$$
\boxed{V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}\,U_T\ln N}
$$

*Zdroj: [cvičení 002, s. 14–16](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14)*

**Polarita OZ:** vstup „+“ patří na kolektor Q1 (plocha A). Když $V_{BGR}$ stoupne, Q1 bez emitorového odporu přidá proud víc než Q2, jeho kolektor klesne víc, a OZ výstup stáhne. Opačně by byla vazba kladná.

**Proč N = 8:** 8 + 1 = 9 jednotek se dá uspořádat do čtverce 3×3 s Q1 uprostřed (common centroid; *toto zdůvodnění není na slidech*). $\Delta V_{BE}\approx54$ mV je dost velké proti offsetu a $\ln N$ roste pomalu: N = 24 dá jen 1,53× víc při trojnásobné ploše.

## Výpočet ze cvičení

$I_1=I_2=10$ µA, N = 8, $T$ = 27 °C, $TC_{V_{BE}}=-2{,}2$ mV/°C:

| Krok | Výpočet | Výsledek |
|---|---|---|
| $\Delta V_{BE}$ | $25{,}83\text{ mV}\cdot\ln8$ | 53,7 mV |
| $TC_{\Delta V_{BE}}$ | $0{,}085\cdot2{,}079$ | +0,177 mV/°C |
| $R_2$ | $53{,}7\text{ mV}/10\text{ µA}$ | 5,37 kΩ |
| $M=2R_1/R_2$ | $2{,}2/0{,}177$ | 12,4 |
| $R_1$ | $12{,}4\cdot5{,}37/2$ | 33,3 kΩ |

*Zdroj: [cvičení 003, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=4); [cvičení 002, s. 16–18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=16)*

Po simulaci se v domácím úkolu $R_1$ doladilo na **28,2 kΩ** ($R_1/R_2=5{,}3$), což odpovídá skutečnému $TC_{V_{BE}}\approx-1{,}9$ mV/°C. Výsledek 1,184 V, vrchol paraboly u 38 °C, změna 2,5 mV přes −40 až 125 °C, tj. 12,6 ppm/°C.

$$
TC_{ppm}=\frac{V_{max}-V_{min}}{V_{nom}\,(T_{max}-T_{min})}\cdot10^6=\frac{2{,}46\text{ mV}}{1{,}183\text{ V}\cdot165}\cdot10^6=12{,}6\ \text{ppm/°C}
$$

*Vlastní výpočet z výsledku hw08; průběh ve cvičení je na [cvičení 008, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=17)*

## Řešený příklad (jiná čísla)

**Zadání:** N = 8, $I$ = 5 µA na větev, $V_{BE1}$ = 0,62 V při 27 °C, $TC=-1{,}9$ mV/°C. Najdi $R_1$, $R_2$, $V_{BGR}$ a největší $R_3$ pro VDD = 1,8 V.

1. $\Delta V_{BE}$ = 53,7 mV → $R_2=53{,}7/5=10{,}7$ kΩ.
2. $M=1{,}9/0{,}1768=10{,}75$ → $R_1=10{,}75\cdot10{,}74/2=57{,}7$ kΩ.
3. $V_{BGR}=0{,}62+10{,}75\cdot0{,}0537=1{,}197$ V.
4. Aby Q1 a Q2 nešly do saturace, volím $V_C\ge V_B$: $V_{DD}-IR_3\ge1{,}2$ V → $R_3\le0{,}6/5\,\mu=120$ kΩ. Proud je PTAT, při 125 °C bude $5\cdot398/300=6{,}6$ µA, proto $R_3\le$ **90 kΩ**.

> [!important] Napájecí rezerva: ukázka z PVT (hw08)
>
> S $R_3$ = 100 kΩ a 10 µA je na kolektorech jen $V_{DD}-1$ V. Při VDD = 1,8 V vyšla změna přes teplotu 140 mV (761 ppm/°C), při 2,0 V 79 mV, při 2,2 V 25,5 mV, při 2,5 V jen 2,5 mV. Pravděpodobná příčina je saturace bipolárních tranzistorů (v úkolu označená jako neověřená). Náprava: menší $R_3$, $R_4$.

## Neideality

### Offset OZ

U Brokawovy buňky offset $V_{OS}$ rozváží proudy o $\varepsilon=\frac{V_{OS}}{IR_3}$. Pro 5 mV a $IR_3$ = 1 V je $\varepsilon$ = 0,5 % a $V_{BGR}$ se změní asi o **3,5 mV** (vlastní výpočet pro hodnoty ze cvičení). Velký úbytek na $R_3$ tedy offset potlačí, ale sebere napájecí rezervu.

### Zbytková křivost

> [!warning] Mimo podklady
>
> Lineární část se vyruší, zbyde člen $T\ln T$:
> $$V_{REF}(T)\approx V_{G0}+(\eta-1)U_T\left(1+\ln\frac{T_0}{T}\right)$$
> pro PTAT proud, $\eta\approx3$ až 4, $T_0$ je teplota vrcholu. Pro $T_0$ = 311 K a změřených 2,5 mV vychází $\eta\approx3{,}6$. Korekce vyššího řádu přidá nelineární proud (např. PTAT²) nebo rezistory s různým teplotním koeficientem.
>
> *Mimo přednášky: vlastní odvození; naměřená křivost [cvičení 008, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=17)*

### PSRR

Napájení proniká přes OZ a přes zdroje proudu. Zlepší ho velký zisk OZ, kaskódy, napájení OZ z vlastní reference a RC filtr na výstupu. Na vysokých kmitočtech, kde zisk OZ zmizí, rozhoduje kondenzátor. **Line regulation** (změna výstupu na 1 V napájení) z hw08 při 27 °C: 0,47 mV/V.

### Rezistory

Na **absolutní** hodnotě $R$ závisí jen proud, na výstup má vliv až v druhém řádu. Rozhoduje **poměr** $R_1/R_2$, proto se skládají ze stejných jednotek. Doladění (trimování) mění $R_1$ přepínanými odbočkami.

## Start-up

Bandgap má **dva stabilní stavy**: správný a **nulový proud**. V nulovém stavu jsou obě větve bez proudu, OZ má stejná vstupní napětí a nic ho nenutí obvod spustit.

![CMOS bandgap s PMOS zrcadlem](magistr/B2M34NAIO/img/bgr-cmos.svg)

*Mimo přednášky: běžné zapojení, vlastní schéma; princip sčítání CTAT a PTAT [cvičení 002, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10)*

![Startovací obvod](magistr/B2M34NAIO/img/bgr-startup.svg)

*Mimo přednášky: vlastní schéma; náběh ve cvičení jen v simulaci [cvičení 008, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=18)*

> [!warning] Mimo podklady
>
> Startovací obvod a CMOS varianta s PNP na slidech nejsou. Ve cvičení se náběh řešil jen počáteční podmínkou `ic vbgr = 1.2` a rampou VDD 100 µs ([cvičení 008, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=18); [cvičení 008, s. 21](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=21)). To **neprokazuje**, že se reálný obvod sám rozběhne; ověří to rampa VDD bez počáteční podmínky, pomalá i rychlá, ve všech corners.

**CMOS varianta:** OZ vyrovná $V_X=V_Y$, na $R_1$ je $\Delta V_{BE}$, proud $I=U_T\ln N/R_1$ se zkopíruje do $R_2$ a Q3. $V_{REF}=V_{BE3}+\frac{R_2}{R_1}U_T\ln N$. Záporná vazba (uzel Y s $R_1$) musí převážit nad kladnou (uzel X). Offset OZ se přičítá přímo k $\Delta V_{BE}$ a do výstupu jde zesílený asi $\frac{R_2}{R_1}$ krát: pro N = 8 zhruba 12× ($\Delta V_{BE}$ se nenásobí dvěma jako u Brokawa).

## Kontrolní seznam simulací

1. DC sweep teploty −40 až 125 °C, vrchol uprostřed rozsahu.
2. VDD 1,8–2,5 V.
3. Corners MOS, BJT i rezistorů.
4. Monte Carlo.
5. Start-up bez `ic`.
6. Stabilita smyčky.
7. PSRR a šum.

*Zdroj: teplota [cvičení 008, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=17); napájení a corners [cvičení 008, s. 33–35](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=33); zbytek vlastní*

> [!important] Kam posunout $R_1$, když vrchol není uprostřed
>
> Napětí s teplotou celkově **klesá** (převažuje CTAT, vrchol vlevo) → zvětšit $R_1$. Napětí **roste** (převažuje PTAT, vrchol vpravo) → zmenšit $R_1$.
