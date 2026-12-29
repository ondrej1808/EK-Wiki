# 06 Návrh rychlých DPS (high speed)

> [!important] Co musíš umět
>
> **Kdy je spoj vedení** ($L_{max}$), vzorec a pravidla pro $Z_0$, šest **terminací**, **skladby vrstev**, vyrovnání délek a pravidla pro USB, Ethernet a DDR3. Je to nejdelší přednáška (78 slidů).

> **⚡ Rychlá odpověď**
>
> $$\begin{gathered}f_{hrany}\approx\frac1{\pi t_r}\\[6pt] L_{max}=\frac{t_r}{2\,t_{pd}}\\[6pt] Z_0=\sqrt{\frac LC}\\[6pt] \Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}\end{gathered}$$
>
> *Vztah podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7) *(hrana),* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18) *(délka),* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19) *(impedance), činitel odrazu* *[mimo podklady předmětu]*
>
> - **Spoj je vedení**, když je delší než $L_{max}$ [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18). Rozhoduje strmost hrany, ne frekvence [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7).
> - **Microstrip** 56 ps/cm, 50 Ω při w = 2h; **stripline** 71 ps/cm, 50 Ω při w = h/3 [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29). $Z_0$ roste s užším spojem, větším h a menším $\varepsilon_r$ [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20).
> - **Terminace:** sériová $R_S=Z_0-R_i$ u vysílače · paralelní $R=Z_0$ na konci · Theveninova $R_1\parallel R_2=Z_0$ · RC · diody · kombinovaná [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18).
> - **4 vrstvy: S–GND–PWR–S.** Každá signálová vrstva sousedí s plochou [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), skladba je symetrická [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14), pravidlo 20H, GND nerozříznout prokovy [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16).
> - **Délky:** rozdíl časů ≈ 5 % $t_r$ [[6, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=32), související spoje do stejné vrstvy [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29).
> - **USB** 90 Ω [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), **LVDS a Ethernet** 100 Ω [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51). Ethernet: PHY → trafo → RJ45, kostra oddělená [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), pod trafem žádná plocha [[6, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=53).
> - **DDR3:** fly-by s $V_{TT}$ na konci [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56), [[6, s. 59]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=59), 1,5 V, $V_{REF}$ = 0,75 V [[6, s. 68]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=68), min. 4 vrstvy [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61), mezery 2w ve třídě a 3w mezi třídami [[6, s. 66]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=66), [[6, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=67).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19), [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21), [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29), [[6, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=32), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=53), [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56), [[6, s. 59]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=59), [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61), [[6, s. 66]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=66), [[6, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=67), [[6, s. 68]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=68)

## 1. Rozhoduje hrana, ne frekvence

$$\begin{gathered}f_{hrany}\approx\frac{1}{\pi t_r}\\[6pt] L_{max}=\frac{t_S}{2\,t'_{pd}}\end{gathered}$$

*Vztah podle* [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7) *(hrana),* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18) *(délka)*

Hrana 3,5 ns (HCMOS) odpovídá ≈ **91 MHz**. Když je spoj delší než $L_{max}$, odraz se vrátí až po skončení hrany a je vidět. Pak je nutné přizpůsobení [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7) [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18).

| Hrana $t_r$ | $L_{max}$ microstrip | $L_{max}$ stripline |
|---|---|---|
| 3,5 ns | 31 cm | 25 cm |
| 500 ps | 4,5 cm | 3,5 cm |
| 200 ps | 1,8 cm | 1,4 cm |

Dopočet pro nezatížený spoj *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*]*. S kapacitou vstupů se $L_{max}$ zkrátí, proto přednáška u CMOS uvádí ≈ 20 cm [[5, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=7), [[5, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=12).

**Zdroje ke kapitole**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=7), [[5, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=12)
- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 2. Parametry vedení

$$\begin{gathered}Z_0=\sqrt{\frac{L}{C}}\\[6pt] v=\frac{c}{\sqrt{\varepsilon_r}}\\[6pt] t'_{pd}=t_{pd}\sqrt{1+\frac{C_d}{C}}\end{gathered}$$

*Vztah podle* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)

![Geometrie microstrip a stripline](magistr/B2M34ZETA/img/geometrie.png)

*Obrázek překreslen podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*, hodnoty* [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

| | Microstrip | Stripline |
|---|---|---|
| Poloha | vnější vrstva | mezi dvěma plochami |
| Zpoždění (FR4, 4,5) | **56 ps/cm** | **71 ps/cm** |
| λ při 1 GHz | 17,8 cm | 14,1 cm |
| 75 Ω | w = h | w = h/8 |
| **50 Ω** | **w = 2h** | **w = h/3** |
| Vyzařování | větší | malé |

*Tabulka podle* [[6, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=10), [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

**Microstrip:**

$$\begin{gathered}K=\sqrt{0{,}475\,\varepsilon_r+0{,}67}\\[6pt] Z_0=\frac{60}{K}\,\ln\frac{4h}{0{,}67(0{,}8w+t)}\\[6pt] Z_{diff}=2Z_0\left(1-0{,}48\,e^{-0{,}96\,s/h}\right)\end{gathered}$$

*Vztah podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*, koeficient 0,475* [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

**Stripline:**

$$\begin{gathered}Z_0=\frac{60}{\sqrt{\varepsilon_r}}\ln\frac{4h}{0{,}67\pi(0{,}8w+t)}\\[6pt] Z_{diff}=2Z_0\left(1-0{,}374\,e^{-2{,}9\,s/h}\right)\end{gathered}$$

*Vztah podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)

($h$ u stripline = vzdálenost obou ploch, na slidu značená $b$.) [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)

> [!warning] Oprava koeficientu na slidu
>
> U microstripu je na jednom slidu koeficient 0,457 [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), na jiném u téhož výrazu **0,475** [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29). Správně je 0,475 (0,457 jsou přehozené číslice). Rozdíl v $Z_0$ je asi 1,5 % *[vlastní úvaha]*.

Zpoždění se liší, proto **související spoje patří do stejné vrstvy** [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29). Na dvouvrstvé desce (h ≈ 1,5 mm) by 50 Ω chtělo spoj ≈ 3 mm široký, prakticky tedy nejde [[6, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=25).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=10), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19), [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 21]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=21), [[6, s. 25]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=25), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 3. Odrazy a terminace

$$\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}$$

*Činitel odrazu* *[mimo podklady předmětu]**, podmínka přizpůsobení* [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)

> [!warning] Činitel odrazu
>
> Vzorec pro Γ na slidech není, přednáška uvádí jen podmínku $Z_S=Z_0=Z_L$ [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17). Otevřený konec Γ = +1, zkrat Γ = −1, přizpůsobení Γ = 0 *[mimo podklady předmětu]*.

![Odrazy na nepřizpůsobeném spoji](magistr/B2M34ZETA/img/odrazy.png)

*Průběhy:* *[vlastní výpočet]**, podmínka přizpůsobení* [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)

![Terminace vedení](magistr/B2M34ZETA/img/terminace.png)

*Obrázek překreslen podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

| Terminace | Hodnota | Plus | Minus |
|---|---|---|---|
| **Sériová** u vysílače | $R_S=Z_0-R_i$ | žádná trvalá spotřeba | jen bod–bod, uprostřed vedení je chvíli poloviční napětí |
| **Paralelní** na konci | $R=Z_0$ | čistý signál po celé délce | trvalý proud (3,3 V / 50 Ω = 66 mA) |
| **Theveninova** | $R_1\parallel R_2=Z_0$ | menší proud budiče, nastaví klid | trvalý odběr z napájení |
| **RC** | $R=Z_0$, C v sérii | bez stejnosměrného proudu | C zatěžuje hranu, závisí na datech |
| **Diody** | na Vcc a GND | není nutné znát $Z_0$ | jen ořeže překmity |
| **Kombinovaná** | místa pro R, C | doladí se měřením | víc součástek |

*Zapojení:* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*, hodnoty odporů jsou vlastní odvození z podmínky přizpůsobení* [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17)

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

## 4. Skladba vrstev

![Skladby vrstev](magistr/B2M34ZETA/img/vrstvy.png)

*Obrázek překreslen podle* [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8)*, 2 a 4 vrstvy* [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9)

- **Každá signálová vrstva sousedí s plochou GND nebo napájení.** Špatně je například S1 S2 G P S3 S4: S1 a S4 nemají plochu [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8).
- Plocha sníží indukčnost spojů asi o 50 % [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8), 4vrstvá deska vyzařuje výrazně méně než 2vrstvá [[6, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=10).
- **Symetrie** skladby a hustoty mědi, jinak se deska prohne [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14).
- **Švýcarský sýr:** řada prokovů rozřízne GND, návratový proud obchází díru a roste smyčka [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16).
- **Pravidlo 20H:** napájecí plocha končí o 20násobek vzdálenosti ploch dřív než GND, nebo se okraj olemuje GND s prokovy [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16).
- Při přechodu páru do jiné vrstvy dej vedle něj **GND prokovy** [[6, s. 27–28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=27).

![Švýcarský sýr: návratový proud a řada otvorů](magistr/B2M34ZETA/img/svycarsky_syr.png)

*Obrázek překreslen podle* [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16)

![Pravidlo 20H](magistr/B2M34ZETA/img/pravidlo_20h.png)

*Obrázek překreslen podle* [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16)

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=8), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=10), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=14), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16), [[6, s. 27–28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=27)

## 5. Diferenční páry a délky

Rozdíl časů má být zlomkem hrany: v tabulce příkladů vychází **Δt = 5 % $t_r$** [[6, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=32), u LVDS a PECL volněji 10 % [[6, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=36), [[6, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=37), [[6, s. 40]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=40).

| Sběrnice | $Z_{diff}$ | Uvnitř páru (P–N) | Mezi páry [[6, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=32) | Další |
|---|---|---|---|---|
| **LVDS** | 100 Ω | 2 mm (20 ps) [[6, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=36) | 1,5–2 mm | 3,5 mA × 100 Ω = 350 mV, střed 1,2 V, práh ±100 mV [[6, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=33), [[6, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=34) |
| **USB 2.0** HS 480 Mb/s | **90 Ω** | 2,5 mm (25 ps) | 4 mm | délka do 4–5″, souvislá GND [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=42) |
| **USB 3.0** 5 Gb/s | 90 Ω | **0,2 mm** (2 ps) | 1,5 mm | do 8″, vazební C 100 nF u konektoru [[6, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=43), [[6, s. 44]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=44) |
| **Ethernet** | **100 Ω** | 1 mm (100M), 0,5 mm (1G) | 9 mm | viz níže [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55) |
| **DDR3-1600** CK, DQS | 80–100 Ω | 5 mils u DQS | 1,3 mm | viz níže [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61), [[6, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=65) |

Páry od sebe víc než 2s, od TTL/CMOS signálů mnohem víc [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24). Povolené rozdíly se mezi slidy mírně liší (jiné předpoklady o hraně), rozhoduje datasheet [[6, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=32).

**USB-C** je symetrický konektor. Orientaci pozná zařízení na **CC1/CC2** a SuperSpeed páry přepne multiplexer [[6, s. 45–47]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=45).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=24), [[6, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=32), [[6, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=33), [[6, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=34), [[6, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=36), [[6, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=37), [[6, s. 40]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=40), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=42), [[6, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=43), [[6, s. 44]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=44), [[6, s. 45–47]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=45), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55), [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61), [[6, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=65)

## 6. Ethernet

Pořadí: MAC → **PHY** → **trafo** → RJ45 [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=53).

![Ethernet: oddělení digitální GND a kostry](magistr/B2M34ZETA/img/ethernet.png)

*Obrázek překreslen podle* [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=50), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=53)

- Digitální GND a **kostra** (chassis GND) jsou oddělené, spojené 1 nF/2 kV a 1 MΩ [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51). Pod trafem žádná plocha [[6, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=53).
- 49,9 Ω rezistory patří **k PHY** [[6, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=50), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), sériové 22 Ω k výstupům RXD u PHY [[6, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55).
- **Bob Smith:** středy vinutí na straně kabelu přes 75 Ω a společný kondenzátor 1 nF/2 kV na kostru [[6, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=50), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 54]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=54).
- 10/100 používá 2 páry [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), **1G všechny 4**; GMII má hodiny 125 MHz [[6, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=52).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=48), [[6, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=50), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 52]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=52), [[6, s. 53]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=53), [[6, s. 54]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=54), [[6, s. 55]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=55)

## 7. DDR3

| | DDR2 | DDR3 |
|---|---|---|
| Adresy a CK | vyvážený strom (T) | **fly-by**: postupně kolem čipů, na konci $V_{TT}$ |
| Důsledek | stejné délky ke všem | řadič vyrovnává čas (write leveling) *[mimo podklady předmětu]* |

*Tabulka podle* [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56)

![Vyvážený strom DDR2 a fly-by DDR3](magistr/B2M34ZETA/img/flyby.png)

*Obrázek překreslen podle* [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56)

- Napájení $V_{DDQ}$ **1,5 V**, $V_{REF}$ = $V_{TT}$ = **0,75 V** [[6, s. 68]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=68), [[6, s. 72]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=72), terminace dat uvnitř čipu (ODT) [[6, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=57), [[6, s. 58]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=58).
- Min. **4 vrstvy**, $Z_0$ 40–50 Ω, $Z_{diff}$ 80–100 Ω, ±10 % [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61).
- Třídy signálů: CK · ADDR/CTRL · DQS0/1 · DQ po bajtech [[6, s. 63]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=63). Uvnitř třídy rozestup **2w**, mezi třídami **3w** [[6, s. 66]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=66), [[6, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=67).
- Délky: DQS–DQ ±25 mils, CK–ADDR ±50 mils, DQS pár 5 mils [[6, s. 64]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=64), [[6, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=65). (1 mil = 0,0254 mm)
- $V_{REF}$: širší spoj (20 mils), 100 nF u každého pinu. $V_{TT}$: plocha, vlastní zdroj (TPS51200) [[6, s. 72]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=72).
- Blokování: každá kulička GND/PWR má **vlastní prokov**, 0402 na opačné straně, kombinace malých a 10 µF [[6, s. 62]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=62).
- Signály DDR nesmí křížit dělení napájecí plochy [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61).

> [!warning] Write leveling
>
> Pojem write leveling a jeho vysvětlení jsou doplněné z obecné znalosti DDR3 *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56), [[6, s. 57]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=57), [[6, s. 58]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=58), [[6, s. 61]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=61), [[6, s. 62]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=62), [[6, s. 63]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=63), [[6, s. 64]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=64), [[6, s. 65]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=65), [[6, s. 66]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=66), [[6, s. 67]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=67), [[6, s. 68]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=68), [[6, s. 72]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=72)

## 8. WiFi a řízená impedance

- Vedení k anténě 50 Ω, **pod anténou žádná měď v žádné vrstvě** [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74).
- Řízená impedance: 1. pošlu pokusná data a popis → 2. výrobce spočítá skladbu a šířky → 3. návrh dokončím s jeho čísly → 4. vyrobí desku [[6, s. 76]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=76), [[6, s. 77]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=77) a změří ji na testovacím kuponu *[mimo podklady předmětu]*. V příkladu 50 Ω ±2,5 % a 100 Ω ±5 % [[6, s. 76]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=76).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 74]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=74), [[6, s. 76]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=76), [[6, s. 77]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=77)

## Typické chyby

- „Mám jen 10 MHz, vedení neřeším.“ Rozhoduje **strmost hrany** [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7).
- Sériový odpor umístěný u přijímače [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18).
- Spoj přes mezeru v GND ploše [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16).
- Vyrovnaná délka páru, ale každý vodič v jiné vrstvě [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=7), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## Cvičné otázky (AI)

1. **Kdy je spoj vedením?** Když je delší než $t_r/(2t_{pd})$ [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18).
2. **Jak zvýším $Z_0$ microstripu?** Užší spoj, větší h, menší $\varepsilon_r$ [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20).
3. **Jak spočítat $R_S$ pro $R_i$ = 17 Ω a $Z_0$ = 50 Ω?** 33 Ω, k vysílači *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*.

   Budič s rezistorem má mít impedanci vedení [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

   $$\begin{gathered}R_S=Z_0-R_i\\[6pt] R_S=50\ \Omega-17\ \Omega=\mathbf{33\ \Omega}\end{gathered}$$

   *[vlastní výpočet]*

4. **Skladba 4 vrstev?** S1–GND–PWR–S2 [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9).
5. **Co je pravidlo 20H?** Napájecí plocha je proti GND zmenšená o 20 H [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16), omezí vyzařování z okraje *[vlastní úvaha]*.
6. **Fly-by a proč?** Sériové vedení adres kolem čipů, nemá dlouhé odbočky, zakončí se na $V_{TT}$ [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56).
7. **$Z_{diff}$ USB, LVDS a Ethernetu?** 90, 100, 100 Ω [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51).
8. **Proč související spoje do stejné vrstvy?** Microstrip má 56 a stripline 71 ps/cm [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29).

**Zdroje ke kapitole**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=9), [[6, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=16), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=22), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=41), [[6, s. 51]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=51), [[6, s. 56]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=56)
