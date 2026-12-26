# 06 Návrh rychlých DPS (high speed)

> [!important] Co musíš umět
>
> **Kdy je spoj vedení** ($L_{max}$), vzorec a pravidla pro $Z_0$, šest **terminací**, **skladby vrstev**, vyrovnání délek a pravidla pro USB, Ethernet a DDR3. Je to nejdelší přednáška (78 slidů).

> **⚡ Rychlá odpověď**
>
> $$f_{hrany}\approx\frac1{\pi t_r}\qquad L_{max}=\frac{t_r}{2\,t_{pd}}\qquad Z_0=\sqrt{\frac LC}\qquad\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$$
>
> *Zdroj: [Přednáška 6, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7) (hrana); [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18) (délka); [Přednáška 6, s. 19](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19) (impedance). Mimo přednášky: Γ, obecná teorie vedení*
>
> - **Spoj je vedení**, když je delší než $L_{max}$. Rozhoduje strmost hrany, ne frekvence. (Vzorec pro Γ je mimo podklady.)
> - **Microstrip** 56 ps/cm, 50 Ω při w = 2h; **stripline** 71 ps/cm, 50 Ω při w = h/3. $Z_0$ roste s užším spojem, větším h a menším $\varepsilon_r$.
> - **Terminace:** sériová $R_S=Z_0-R_i$ u vysílače · paralelní $R=Z_0$ na konci · Theveninova $R_1\parallel R_2=Z_0$ · RC · diody · kombinovaná.
> - **4 vrstvy: S–GND–PWR–S.** Každá signálová vrstva sousedí s plochou, skladba je symetrická, pravidlo 20H, GND nerozříznout prokovy.
> - **Délky:** rozdíl časů ≈ 5 % $t_r$, související spoje do stejné vrstvy.
> - **USB** 90 Ω, **LVDS a Ethernet** 100 Ω. Ethernet: PHY → trafo → RJ45, kostra oddělená, pod trafem žádná plocha.
> - **DDR3:** fly-by s $V_{TT}$ na konci, 1,5 V, $V_{REF}$ = 0,75 V, min. 4 vrstvy, mezery 2w ve třídě a 3w mezi třídami.

Zdroj: [06_ZET_High_Speed.pdf, slidy 7–78](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7).

## 1. Rozhoduje hrana, ne frekvence (06/7, 17–18)

$$f_{hrany}\approx\frac{1}{\pi t_r}\qquad L_{max}=\frac{t_S}{2\,t'_{pd}}$$

*Zdroj: [Přednáška 6, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7) (hrana); [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18) (délka)*

Hrana 3,5 ns (HCMOS) odpovídá ≈ **91 MHz**. Když je spoj delší než $L_{max}$, odraz se vrátí až po skončení hrany a je vidět. Pak je nutné přizpůsobení.

| Hrana $t_r$ | $L_{max}$ microstrip | $L_{max}$ stripline |
|---|---|---|
| 3,5 ns | 31 cm | 25 cm |
| 500 ps | 4,5 cm | 3,5 cm |
| 200 ps | 1,8 cm | 1,4 cm |

(Dopočet AI skriptem pro nezatížený spoj. S kapacitou vstupů se $L_{max}$ zkrátí, proto přednáška u CMOS uvádí ≈ 20 cm.)

## 2. Parametry vedení (06/19–20, 29)

$$Z_0=\sqrt{\frac{L}{C}}\qquad v=\frac{c}{\sqrt{\varepsilon_r}}\qquad t'_{pd}=t_{pd}\sqrt{1+\frac{C_d}{C}}$$

*Zdroj: [Přednáška 6, s. 19](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*

![Geometrie microstrip a stripline](magistr/B2M34ZETA/img/geometrie.png)

*Překresleno podle: [Přednáška 6, s. 20](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20); hodnoty [Přednáška 6, s. 29](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*

**Microstrip:**

$$Z_0=\frac{60}{\sqrt{0{,}475\,\varepsilon_r+0{,}67}}\ln\frac{4h}{0{,}67(0{,}8w+t)}\qquad Z_{diff}=2Z_0\left(1-0{,}48\,e^{-0{,}96\,s/h}\right)$$

*Zdroj: [Přednáška 6, s. 20](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20); koeficient 0,475 [Přednáška 6, s. 29](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*

**Stripline:**

$$Z_0=\frac{60}{\sqrt{\varepsilon_r}}\ln\frac{4h}{0{,}67\pi(0{,}8w+t)}\qquad Z_{diff}=2Z_0\left(1-0{,}374\,e^{-2{,}9\,s/h}\right)$$

*Zdroj: [Přednáška 6, s. 20](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*

($h$ u stripline = vzdálenost obou ploch, na slidu značená $b$.)

> [!warning] Oprava slidu 06/20
>
> U microstripu je na slidu 20 koeficient 0,457, na slidu 29 u téhož výrazu **0,475**. Správně je 0,475 (0,457 jsou přehozené číslice). Rozdíl v $Z_0$ je asi 1,5 %.

| | Microstrip | Stripline |
|---|---|---|
| Poloha | vnější vrstva | mezi dvěma plochami |
| Zpoždění (FR4, 4,5) | **56 ps/cm** | **71 ps/cm** |
| λ při 1 GHz | 17,8 cm | 14,1 cm |
| 75 Ω | w = h | w = h/8 |
| **50 Ω** | **w = 2h** | **w = h/3** |
| Vyzařování | větší | malé |

Zpoždění se liší, proto **související spoje patří do stejné vrstvy**. Na dvouvrstvé desce (h ≈ 1,5 mm) by 50 Ω chtělo spoj ≈ 3 mm široký, prakticky tedy nejde (06/25).

## 3. Odrazy a terminace (06/17–18)

$$\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$$

*Mimo přednášky: obecná teorie vedení; podmínka přizpůsobení [Přednáška 6, s. 17](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)*

> [!warning] Mimo podklady
>
> Vzorec pro Γ na slidech není, přednáška uvádí jen podmínku $Z_S=Z_0=Z_L$. Otevřený konec Γ = +1, zkrat Γ = −1, přizpůsobení Γ = 0.

![Odrazy na nepřizpůsobeném spoji](magistr/B2M34ZETA/img/odrazy.png)

*Vlastní výpočet průběhu; zákmity a podmínka přizpůsobení [Přednáška 6, s. 17](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)*

![Terminace vedení](magistr/B2M34ZETA/img/terminace.png)

*Překresleno podle: [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*

| Terminace | Hodnota | Plus | Minus |
|---|---|---|---|
| **Sériová** u vysílače | $R_S=Z_0-R_i$ | žádná trvalá spotřeba | jen bod–bod, uprostřed vedení je chvíli poloviční napětí |
| **Paralelní** na konci | $R=Z_0$ | čistý signál po celé délce | trvalý proud (3,3 V / 50 Ω = 66 mA) |
| **Theveninova** | $R_1\parallel R_2=Z_0$ | menší proud budiče, nastaví klid | trvalý odběr z napájení |
| **RC** | $R=Z_0$, C v sérii | bez stejnosměrného proudu | C zatěžuje hranu, závisí na datech |
| **Diody** | na Vcc a GND | není nutné znát $Z_0$ | jen ořeže překmity |
| **Kombinovaná** | místa pro R, C | doladí se měřením | víc součástek |

*Zapojení: [Přednáška 6, s. 18](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18); hodnoty odporů jsou vlastní odvození z podmínky přizpůsobení [Přednáška 6, s. 17](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)*

## 4. Skladba vrstev (06/8–16)

![Skladby vrstev](magistr/B2M34ZETA/img/vrstvy.png)

*Překresleno podle: [Přednáška 6, s. 8](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8); 2 a 4 vrstvy [Přednáška 6, s. 9](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9)*

- **Každá signálová vrstva sousedí s plochou GND nebo napájení.** Špatně je například S1 S2 G P S3 S4: S1 a S4 nemají plochu.
- Plocha sníží indukčnost spojů asi o 50 % (06/8), 4vrstvá deska vyzařuje výrazně méně než 2vrstvá (06/10).
- **Symetrie** skladby a hustoty mědi, jinak se deska prohne (06/14).
- **Švýcarský sýr:** řada prokovů rozřízne GND, návratový proud obchází díru a roste smyčka (06/16).
- **Pravidlo 20H:** napájecí plocha končí o 20násobek vzdálenosti ploch dřív než GND, nebo se okraj olemuje GND s prokovy (06/16).
- Při přechodu páru do jiné vrstvy dej vedle něj **GND prokovy** (06/27–28).

## 5. Diferenční páry a délky (06/30–44)

Rozdíl časů má být zlomkem hrany: v tabulce 06/32 vychází **Δt = 5 % $t_r$**, na slidech 36–40 volněji 10 %.

| Sběrnice | $Z_{diff}$ | Uvnitř páru (P–N) | Mezi páry (06/32) | Další |
|---|---|---|---|---|
| **LVDS** | 100 Ω | 2 mm (20 ps, 06/36) | 1,5–2 mm | 3,5 mA × 100 Ω = 350 mV, střed 1,2 V, práh ±100 mV |
| **USB 2.0** HS 480 Mb/s | **90 Ω** | 2,5 mm (25 ps) | 4 mm | délka do 4–5″, souvislá GND |
| **USB 3.0** 5 Gb/s | 90 Ω | **0,2 mm** (2 ps) | 1,5 mm | do 8″, vazební C 100 nF na Tx |
| **Ethernet** | **100 Ω** | 1 mm (100M), 0,5 mm (1G) | 9 mm (100M) | viz níže |
| **DDR3-1600** CK, DQS | 80–100 Ω | 5 mils u DQS | 1,3 mm | viz níže |

Páry od sebe víc než 2s, od TTL/CMOS signálů mnohem víc. Povolené rozdíly se mezi slidy mírně liší (jiné předpoklady o hraně), rozhoduje datasheet.

**USB-C** je symetrický konektor. Orientaci pozná zařízení na **CC1/CC2** a SuperSpeed páry přepne multiplexer (06/45–47).

## 6. Ethernet (06/48–55)

Pořadí: MAC → **PHY** → **trafo** → RJ45.

- Digitální GND a **kostra** (chassis GND) jsou oddělené, spojené 1 nF/2 kV a 1 MΩ. Pod trafem žádná plocha.
- 49,9 Ω rezistory patří **k PHY**, sériové 22 Ω k výstupům RXD u PHY.
- **Bob Smith:** středy vinutí na straně kabelu přes 75 Ω a společný kondenzátor 1 nF/2 kV na kostru.
- 10/100 používá 2 páry, **1G všechny 4**; GMII má hodiny 125 MHz.

## 7. DDR3 (06/56–73)

| | DDR2 | DDR3 |
|---|---|---|
| Adresy a CK | vyvážený strom (T) | **fly-by**: postupně kolem čipů, na konci $V_{TT}$ |
| Důsledek | stejné délky ke všem | řadič vyrovnává čas (write leveling) |

- Napájení $V_{DDQ}$ **1,5 V**, $V_{REF}$ = $V_{TT}$ = **0,75 V**, terminace dat uvnitř čipu (ODT).
- Min. **4 vrstvy**, $Z_0$ 40–50 Ω, $Z_{diff}$ 80–100 Ω, ±10 %.
- Třídy signálů: CK · ADDR/CTRL · DQS0/1 · DQ po bajtech. Uvnitř třídy rozestup **2w**, mezi třídami **3w**.
- Délky: DQS–DQ ±25 mils, CK–ADDR ±50 mils, DQS pár 5 mils. (1 mil = 0,0254 mm)
- $V_{REF}$: širší spoj (20 mils), 100 nF u každého pinu. $V_{TT}$: plocha, vlastní zdroj (TPS51200).
- Blokování: každá kulička GND/PWR má **vlastní prokov**, 0402 na opačné straně, kombinace malých a 10 µF.
- Signály DDR nesmí křížit dělení napájecí plochy.

> [!warning] Mimo podklady
>
> Pojem write leveling a jeho vysvětlení jsou doplněné z obecné znalosti DDR3.

## 8. WiFi a řízená impedance (06/74–78)

- Vedení k anténě 50 Ω, **pod anténou žádná měď v žádné vrstvě**.
- Řízená impedance: 1. pošlu pokusná data a popis → 2. výrobce spočítá skladbu a šířky → 3. návrh dokončím s jeho čísly → 4. vyrobí a změří na testovacím kuponu (kupon je doplněk AI). V příkladu 50 Ω ±2,5 % a 100 Ω ±5 %.

## Typické chyby

- „Mám jen 10 MHz, vedení neřeším.“ Rozhoduje **strmost hrany**.
- Sériový odpor umístěný u přijímače.
- Spoj přes mezeru v GND ploše.
- Vyrovnaná délka páru, ale každý vodič v jiné vrstvě.

## Cvičné otázky (AI)

1. **Kdy je spoj vedením?** Když je delší než $t_r/(2t_{pd})$.
2. **Jak zvýším $Z_0$ microstripu?** Užší spoj, větší h, menší $\varepsilon_r$.
3. **Jak spočítat $R_S$ pro $R_i$ = 17 Ω a 50 Ω?** 33 Ω, k vysílači.
4. **Skladba 4 vrstev?** S1–GND–PWR–S2.
5. **Co je pravidlo 20H?** Napájecí plocha je proti GND zmenšená o 20 H, omezí vyzařování z okraje.
6. **Fly-by a proč?** Sériové vedení adres kolem čipů, nemá dlouhé odbočky, zakončí se na $V_{TT}$.
7. **$Z_{diff}$ USB, LVDS a Ethernetu?** 90, 100, 100 Ω.
8. **Proč související spoje do stejné vrstvy?** Microstrip má 56 a stripline 71 ps/cm.
