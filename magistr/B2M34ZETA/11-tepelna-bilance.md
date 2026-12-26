# 11 Tepelná bilance

> [!important] Co musíš umět
>
> **Tepelný Ohmův zákon**, výpočet teploty čipu bez chladiče i s ním, výběr chladiče, impulzní zatížení přes $Z_{TH}$, rozdíl **Cauer × Foster**. Velmi pravděpodobný početní příklad (odhad AI, není potvrzeno).

> **⚡ Rychlá odpověď**
>
> $$\vartheta_j=\vartheta_a+P\,(R_{THjc}+R_{THcs}+R_{THsa})\qquad R_{THsa}\le\frac{\vartheta_{j,max}-\vartheta_a}{P}-R_{THjc}-R_{THcs}$$
>
> *Zdroj: [Přednáška 11, s. 37](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37); výběr chladiče [Přednáška 11, s. 42](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*
>
> - **Bez chladiče:** $\vartheta_j=\vartheta_a+P\,R_{THja}$; TO220 50, SO8 100, SOT223 100, SOT23 400 K/W.
> - **Analogie:** výkon = proud, rozdíl teplot = napětí, $R_{TH}$ = odpor, $C_{TH}$ = kapacita.
> - **Šíření tepla:** vedení $R_{TH}=\frac{l}{\lambda S}$, proudění $P=hA\,\Delta T$, sálání $P=\varepsilon\sigma A(T_s^4-T_a^4)$ v kelvinech. Černý chladič má ε 0,85, leštěný 0,05.
> - **Impulz:** místo $R_{THjc}$ se dosadí $Z_{THjc}(t_p,D)$ z datasheetu, $P_{DM}=\frac{\vartheta_j-\vartheta_c}{Z_{THjc}}$.
> - **Cauer** = kapacity k zemi, uzly jsou skutečné vrstvy, chladič lze připojit. **Foster** = RC články v sérii, proložení křivky $Z_{TH}$, spojovat nelze.

Zdroj: [11_ZET_Tepelna_bilance.pdf, slidy 3–50](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=3).

## Analogie

| Tepelná veličina | Elektrická obdoba |
|---|---|
| ztrátový výkon $P$ [W] | proud |
| rozdíl teplot $\Delta\vartheta$ [K] | napětí |
| tepelný odpor $R_{TH}$ [K/W] | odpor |
| tepelná kapacita $C_{TH}$ [J/K] | kapacita |

![Tepelný model s chladičem](magistr/B2M34ZETA/img/tepelny_model.png)

*Překresleno podle: [Přednáška 11, s. 37](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)*

$$\boxed{\vartheta_j=\vartheta_a+P\,(R_{THjc}+R_{THcs}+R_{THsa})}\qquad\text{bez chladiče: }\vartheta_j=\vartheta_a+P\,R_{THja}$$

*Zdroj: [Přednáška 11, s. 37](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37); bez chladiče [Přednáška 11, s. 36](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*

## Šíření tepla (11/4–8, 32–33)

| Způsob | Vztah | Poznámka |
|---|---|---|
| **Vedení** | $R_{TH}=\frac{l}{\lambda S}$ | λ: Cu ≈ 380, Al ≈ 200 W/(m·K) |
| **Proudění** | $P=hA\,\Delta T$ | svislá plocha: $R_{TH}\cdot A$ ≈ 500–550 K·cm²/W; vodorovně o ≈ 30 % horší |
| **Sálání** | $P=\varepsilon\sigma A(T_s^4-T_a^4)$ | σ = 5,67·10⁻⁸, teploty v **kelvinech** |

*Zdroj: vedení [Přednáška 11, s. 33](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33); proudění [Přednáška 11, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=5); sálání [Přednáška 11, s. 32](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=32)*

**Emisivita:** leštěný Al 0,05, oxidovaný 0,25, **černěný 0,85**. Proto se chladiče eloxují černě.

$$C_{TH}=c\,\rho\,V$$

*Zdroj: [Přednáška 11, s. 12](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)*

## Typické hodnoty

| Pouzdro | $R_{THja}$ [K/W] (11/35) | $R_{THjc}$ [K/W] (11/38) |
|---|---|---|
| TO92 | 200 | 80 |
| **TO220** | **50** | **1** |
| SOT23 | 400 | 80 |
| SO8 | 100 | 20 |
| SOT223 | 100 | 15 |
| D2PAK | 60 | 2 |

| Rozhraní $R_{THcs}$ (11/39) | [K/W] |
|---|---|
| přímo, nasucho | 0,1–0,4 |
| **s pastou** | **0,005–0,1** |
| slída nasucho / s pastou | 0,5–0,9 / 0,4–0,6 |
| teflon | 1 |
| keramika Al₂O₃ | 0,4 |

## Příklad 1: bez chladiče (11/36)

$P$ = 1,5 W, okolí 30 °C:
- TO220: 30 + 1,5·50 = **105 °C**, vyhoví.
- SOT223: 30 + 1,5·100 = **180 °C**, nevyhoví.

## Příklad 2: výběr chladiče (11/42)

$P$ = 10 W, okolí 50 °C, čip max. 125 °C, TO220 ($R_{jc}$ = 1, pasta 0,1):

$$R_{celk}=\frac{125-50}{10}=7{,}5\qquad R_{THsa}\le7{,}5-1-0{,}1=\mathbf{6{,}4\ K/W}$$

*Zdroj: [Přednáška 11, s. 42](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*

Vyhoví SK409 délky 50,8 mm (6,2 K/W). Na slidu je v čitateli překlep „125 − 5“, výsledek odpovídá 125 − **50**.

## Desková plocha jako chladič (11/41)

$$R_{THsa}=\frac{3{,}3}{\sqrt{\lambda d}}\,C^{0{,}25}+\frac{650}{A}\,C$$

*Zdroj: [Přednáška 11, s. 41](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=41)*

λ ve **W/(K·cm)** (Al 2,1; Cu 3,8), d v mm, A v cm². C: vodorovně čistý 1, svisle čistý 0,85, vodorovně černý 0,5, svisle černý 0,43.

Al 2 mm, 100 cm², svisle, černý → **4,1 K/W**; vodorovně čistý → 8,1 K/W (AI, ověřeno).

## Nucené chlazení (11/43–44)

$R_{THsaF}=\alpha R_{THsa}$: 1 m/s ≈ 0,65, 2 m/s ≈ 0,45, 3 m/s ≈ 0,32 (odečteno z grafu). Přírodní povrch +10–15 %, vodorovná poloha +15–20 %.

*Zdroj: [Přednáška 11, s. 43](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=43)*

## Impulzní zatížení (11/46–48)

Krátký impulz ohřeje jen čip. Místo $R_{THjc}$ se dosadí **přechodová impedance** $Z_{THjc}(t_p, D)$ z grafu v datasheetu:

$$P_{DM}=\frac{\vartheta_j-\vartheta_c}{Z_{THjc}}$$

*Zdroj: [Přednáška 11, s. 46](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=46); příklad [Přednáška 11, s. 48](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=48)*

SPB80P06P, 100 µs, 30 mK/W, 70 K → **2333 W**; s $R_{DS}$ = 33 mΩ je $I=\sqrt{P/R}$ ≈ **266 A** (slide 265 A).

## Cauer × Foster (11/17–28)

| | **Cauer** (kapacity k zemi) | **Foster** (RC články v sérii) |
|---|---|---|
| Uzly | odpovídají skutečným vrstvám | nemají fyzikální význam |
| Získání | z materiálů a rozměrů | proložením změřené křivky $Z_{TH}$ |
| Napojit další díl (chladič) | **ano** | **ne** |
| Vzorec | není jednoduchý | $Z_{TH}(t)=\sum R_i\left(1-e^{-t/\tau_i}\right)$ |

*Zdroj: [Přednáška 11, s. 17](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=17); srovnání [Přednáška 11, s. 26](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=26)*

## DPS jako chladič (11/49–50)

Měď na desce výrazně pomůže: D2PAK **63 → 34 K/W**, SO8 **100 → 45 K/W**. Čtyřvrstvá deska chladí líp než dvouvrstvá (na termosnímku má stejný zdroj viditelně nižší teplotu). Pod plošku patří tepelné prokovy a plné připojení mědi.

## Typické chyby

- Zapomenutá izolační podložka nebo pasta.
- Sálání počítané ve °C.
- Chladič v uzavřené krabičce počítaný s teplotou místnosti místo teploty uvnitř.
- $R_{THja}$ z datasheetu platí jen pro uvedenou plochu mědi.

## Cvičné otázky (AI)

1. **Teplota čipu: 2 W, SO8 (100 K/W), 25 °C?** 225 °C, nevyhoví.
2. **Proč černý chladič?** Emisivita 0,85 místo 0,05, víc odvede sáláním.
3. **Rozdíl Cauer a Foster?** Fyzikální, lze spojovat × matematický fit, spojovat nelze.
4. **Kdy $Z_{TH}$ místo $R_{TH}$?** Při impulzech kratších než ustálení.
5. **Co sníží $R_{THcs}$?** Pasta, přítlak, rovná plocha.
6. **Největší výkon SOT223 při 50 °C a 150 °C čipu?** 100/100 = 1 W.
7. **Jak poloha ovlivní chladič?** Svisle lépe, vodorovně o ≈ 15–30 % horší.
