# 11 Tepelná bilance

> [!important] Co musíš umět
>
> **Tepelný Ohmův zákon**, výpočet teploty čipu bez chladiče i s ním, výběr chladiče, impulzní zatížení přes $Z_{TH}$, rozdíl **Cauer × Foster**. Velmi pravděpodobný početní příklad (odhad AI, není potvrzeno).

> **⚡ Rychlá odpověď**
>
> $$\begin{gathered}\vartheta_j=\vartheta_a+P\,(R_{THjc}+R_{THcs}+R_{THsa})\\[6pt] R_{THsa}\le\frac{\vartheta_{j,max}-\vartheta_a}{P}-R_{THjc}-R_{THcs}\end{gathered}$$
>
> *Vztah podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)*, výběr chladiče* [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)
>
> - **Bez chladiče:** $\vartheta_j=\vartheta_a+P\,R_{THja}$; TO220 50, SO8 100, SOT223 100, SOT23 400 K/W [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36).
> - **Analogie:** výkon = proud, rozdíl teplot = napětí, $R_{TH}$ = odpor, $C_{TH}$ = kapacita [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12), [[11, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=34).
> - **Šíření tepla:** vedení $R_{TH}=\frac{l}{\lambda S}$, proudění $P=hA\,\Delta T$, sálání $P=\varepsilon\sigma A(T_s^4-T_a^4)$ v kelvinech [[11, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=4), [[11, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5), [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33). Černý chladič má ε 0,85, leštěný 0,05 [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32).
> - **Impulz:** místo $R_{THjc}$ se dosadí $Z_{THjc}(t_p,D)$ z datasheetu, $P_{DM}=\frac{\vartheta_j-\vartheta_c}{Z_{THjc}}$ [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46).
> - **Cauer** = kapacity k zemi, uzly jsou skutečné vrstvy, chladič lze připojit. **Foster** = RC články v sérii, proložení křivky $Z_{TH}$, spojovat nelze [[11, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=28).

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=4), [[11, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5), [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12), [[11, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=28), [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33), [[11, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=34), [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42), [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46)

## Analogie

| Tepelná veličina | Elektrická obdoba |
|---|---|
| ztrátový výkon $P$ [W] | proud |
| rozdíl teplot $\Delta\vartheta$ [K] | napětí |
| tepelný odpor $R_{TH}$ [K/W] | odpor |
| tepelná kapacita $C_{TH}$ [J/K] | kapacita |

*Tabulka podle* [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12), [[11, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=34)

![Tepelný model s chladičem](magistr/B2M34ZETA/img/tepelny_model.png)

*Obrázek překreslen podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)

$$\begin{gathered}\boxed{\vartheta_j=\vartheta_a+P\,(R_{THjc}+R_{THcs}+R_{THsa})}\\[6pt] \text{bez chladiče: }\vartheta_j=\vartheta_a+P\,R_{THja}\end{gathered}$$

*Vztah podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)*, bez chladiče* [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12), [[11, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=34), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)

## Šíření tepla

| Způsob | Vztah | Poznámka |
|---|---|---|
| **Vedení** | $R_{TH}=\frac{l}{\lambda S}$ | λ: Cu ≈ 380, Al ≈ 200 W/(m·K) |
| **Proudění** | $P=hA\,\Delta T$ | svislá plocha: $R_{TH}\cdot A$ ≈ 500–550 K·cm²/W; vodorovně o ≈ 30 % horší |
| **Sálání** | $P=\varepsilon\sigma A(T_s^4-T_a^4)$ | σ = 5,67·10⁻⁸, teploty v **kelvinech** |

*Vztah podle vedení* [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)*, proudění* [[11, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5)*, sálání* [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32)

**Emisivita:** leštěný Al 0,05, oxidovaný 0,25, **černěný 0,85** [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32). Proto se chladiče eloxují černě *[vlastní úvaha]*.

$$C_{TH}=c\,\rho\,V$$

*Vztah podle* [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5), [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12), [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)

## Typické hodnoty

| Pouzdro | $R_{THja}$ [K/W] [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35) | $R_{THjc}$ [K/W] [[11, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=38) |
|---|---|---|
| TO92 | 200 | 80 |
| **TO220** | **50** | **1** |
| SOT23 | 400 | 80 |
| SO8 | 100 | 20 |
| SOT223 | 100 | 15 |
| D2PAK | 60 | 2 |

| Rozhraní $R_{THcs}$ [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39) | [K/W] |
|---|---|
| přímo, nasucho | 0,1–0,4 |
| **s pastou** | **0,005–0,1** |
| slída nasucho / s pastou | 0,5–0,9 / 0,4–0,6 |
| teflon | 1 |
| keramika Al₂O₃ | 0,4 |

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=38), [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39)

## Příklad 1: bez chladiče

$P$ = 1,5 W je ztrátový výkon, $\vartheta_a$ = 30 °C okolí, $R_{THja}$ tepelný odpor čip–okolí [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36). K okolí přičtu oteplení [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\vartheta_j=\vartheta_a+P\,R_{THja}$$

**TO220** má 50 K/W, vyhoví [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\vartheta_j=30+1{,}5\cdot50=\mathbf{105\ °C}$$

**SOT223** má 100 K/W, nevyhoví [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\vartheta_j=30+1{,}5\cdot100=\mathbf{180\ °C}$$

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)

## Příklad 2: výběr chladiče

$P$ = 10 W, okolí $\vartheta_a$ = 50 °C, čip max. 125 °C, TO220 ($R_{jc}$ = 1 K/W, pasta $R_{cs}$ = 0,1 K/W) [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42).

Největší celkový tepelný odpor [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{celk}=\frac{\vartheta_{j,max}-\vartheta_a}{P}\\[6pt] R_{celk}=\frac{(125-50)\ \text{K}}{10\ \text{W}}=\mathbf{7{,}5\ K/W}\end{gathered}$$

Na chladič zbude [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{sa}\le R_{celk}-R_{jc}-R_{cs}\\[6pt] R_{sa}\le(7{,}5-1-0{,}1)\ \text{K/W}=\mathbf{6{,}4\ K/W}\end{gathered}$$

*Vztah podle* [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)

Vyhoví SK409 délky 50,8 mm (6,2 K/W) [[11, s. 40]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=40), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42). Na slidu je v čitateli překlep „125 − 5“, výsledek odpovídá 125 − **50** [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42).

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 40]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=40), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)

## Desková plocha jako chladič

$$R_{THsa}=\frac{3{,}3}{\sqrt{\lambda d}}\,C^{0{,}25}+\frac{650}{A}\,C$$

*Vztah podle* [[11, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=41)

λ ve **W/(K·cm)** (Al 2,1; Cu 3,8), d v mm, A v cm². C: vodorovně čistý 1, svisle čistý 0,85, vodorovně černý 0,5, svisle černý 0,43 [[11, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=41).

Al 2 mm, 100 cm², svisle, černý → **4,1 K/W**; vodorovně čistý → 8,1 K/W *[vlastní výpočet podle* [[11, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=41)*]*.

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 41]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=41)

## Nucené chlazení

$R_{THsaF}=\alpha R_{THsa}$: 1 m/s ≈ 0,65, 2 m/s ≈ 0,45, 3 m/s ≈ 0,32 (odečteno z grafu) [[11, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43). Přírodní povrch +10–15 %, vodorovná poloha +15–20 % [[11, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43).

*Vztah podle* [[11, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43)

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43)

## Impulzní zatížení

Krátký impulz ohřeje jen čip *[vlastní úvaha]*. Místo $R_{THjc}$ se dosadí **přechodová impedance** $Z_{THjc}(t_p, D)$ z grafu v datasheetu: [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46)

$$P_{DM}=\frac{\vartheta_j-\vartheta_c}{Z_{THjc}}$$

*Vztah podle* [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46)*, příklad* [[11, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=48)

SPB80P06P, 100 µs, 30 mK/W, 70 K → **2333 W**; s $R_{DS}$ = 33 mΩ je $I=\sqrt{P/R}$ ≈ **266 A** (slide 265 A) [[11, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=48).

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46), [[11, s. 48]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=48)

## Cauer × Foster

| | **Cauer** (kapacity k zemi) | **Foster** (RC články v sérii) |
|---|---|---|
| Uzly | odpovídají skutečným vrstvám | nemají fyzikální význam |
| Získání | z materiálů a rozměrů | proložením změřené křivky $Z_{TH}$ |
| Napojit další díl (chladič) | **ano** | **ne** |
| Vzorec | není jednoduchý | $Z_{TH}(t)=\sum R_i\left(1-e^{-t/\tau_i}\right)$ |

*Vztah podle* [[11, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=17)*, srovnání* [[11, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26)

![Tepelné modely Cauer a Foster](magistr/B2M34ZETA/img/cauer_foster.png)

*Obrázek překreslen podle* [[11, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=13), [[11, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=17)

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=13), [[11, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=17), [[11, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26)

## DPS jako chladič

Měď na desce výrazně pomůže: D2PAK **63 → 34 K/W**, SO8 **100 → 45 K/W** [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49). Čtyřvrstvá deska chladí líp než dvouvrstvá (na termosnímku má stejný zdroj viditelně nižší teplotu). Pod plošku patří tepelné prokovy a plné připojení mědi [[11, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=50) *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49), [[11, s. 50]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=50)

## Typické chyby

- Zapomenutá izolační podložka nebo pasta [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39).
- Sálání počítané ve °C [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32).
- Chladič v uzavřené krabičce počítaný s teplotou místnosti místo teploty uvnitř *[vlastní úvaha]*.
- $R_{THja}$ z datasheetu platí jen pro uvedenou plochu mědi [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49).

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32), [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39), [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49)

## Cvičné otázky (AI)

1. **Teplota čipu: 2 W, SO8 (100 K/W), 25 °C?** 225 °C, nevyhoví *[vlastní výpočet podle* [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*.

   K okolí přičtu oteplení [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

   $$\begin{gathered}\vartheta_j=\vartheta_a+P\,R_{THja}\\[6pt] \vartheta_j=25+2\cdot100=\mathbf{225\ °C}\end{gathered}$$

   *[vlastní výpočet]*

2. **Proč černý chladič?** Emisivita 0,85 místo 0,05, víc odvede sáláním [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32).
3. **Rozdíl Cauer a Foster?** Fyzikální, lze spojovat × matematický fit, spojovat nelze [[11, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=28).
4. **Kdy $Z_{TH}$ místo $R_{TH}$?** Při impulzech kratších než ustálení [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46).
5. **Co sníží $R_{THcs}$?** Pasta [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39), přítlak a rovná plocha *[vlastní úvaha]*.
6. **Největší výkon SOT223 při 50 °C a 150 °C čipu?** 1 W *[vlastní výpočet podle* [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35)*]*.

   Dovolené oteplení vydělím $R_{THja}$ [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

   $$\begin{gathered}P_{max}=\frac{\vartheta_{j,max}-\vartheta_a}{R_{THja}}\\[6pt] P_{max}=\frac{(150-50)\ \text{K}}{100\ \text{K/W}}=\mathbf{1\ W}\end{gathered}$$

   *[vlastní výpočet]*

7. **Jak poloha ovlivní chladič?** Svisle lépe, vodorovně o ≈ 15–30 % horší [[11, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5), [[11, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43).

**Zdroje ke kapitole**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5), [[11, s. 26]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=28), [[11, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32), [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 39]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=39), [[11, s. 43]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43), [[11, s. 46]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46)
