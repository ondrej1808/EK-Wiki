# 11 Operační sítě: základní zapojení a chyby

*Zdroj:* [`IAS_operacni_site_prezentace_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=1) (s. [1–31](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=1)), [`IAS-operacni_site.pdf`](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=1) (s. [1–23](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=1), tj. knižní s. 23–47), [`Obvody_OZ_CZ_new.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=8) (s. [8–23](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=8)).

## Ideální prvek: nulor

Ideální OZ se modeluje dvojicí:

- **nulátor** na vstupu: $u = 0$ a zároveň $i = 0$ (virtuální zkrat bez proudu),
- **norátor** na výstupu: napětí i proud jsou libovolné, určí je okolní obvod.

Platí jen se zápornou zpětnou vazbou a mimo saturaci.

## Základní zapojení (ideální OZ)

| Zapojení | Přenos | Poznámka |
|---|---|---|
| invertující | $-R_2/R_1$ | $R_{in} = R_1$ |
| neinvertující | $1+R_2/R_1$ | $R_{in}\to\infty$ |
| sledovač | 1 | $\beta = 1$ |
| součtový | $-R_F\sum U_i/R_i$ | vstupy se díky virtuální zemi neovlivňují |
| rozdílový | $(U_2-U_1)R_2/R_1$ | $R_{in,dif} = 2R_1$ |
| integrátor | $-1/(sCR)$ | nutný reset nebo ztrátový odpor |
| derivátor | $-sCR$ | sklon k nestabilitě, šumí |
| převodník I→U | $U_o = -R\,I_1$ | |
| převodník U→I | $I_o = U_{in}/R$ | plovoucí zátěž |

![Invertující zesilovač](magistr/B2M31IASA/img/op_inv.svg)

*Překresleno podle: [Obvody_OZ_CZ_new.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=9)*

**Invertující:** v uzlu $-$ je 0 V. $I_1 = U_{in}/R_1$ nemůže téct do OZ, teče tedy přes $R_2$: $U_o = 0 - R_2 I_1 = -\frac{R_2}{R_1}U_{in}$.

![Neinvertující zesilovač](magistr/B2M31IASA/img/op_ninv.svg)

*Překresleno podle: [Obvody_OZ_CZ_new.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=16)*

**Neinvertující:** na $R_1$ je $U_{in}$, proud $U_{in}/R_1$ teče i přes $R_2$: $U_o = U_{in} + \frac{R_2}{R_1}U_{in}$.

![Rozdílový zesilovač](magistr/B2M31IASA/img/op_diff.svg)

*Překresleno podle: [Obvody_OZ_CZ_new.pdf, s. 18](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=18)*

**Rozdílový (superpozice):** $U_o = -\frac{R_2}{R_1}U_1 + \left(1+\frac{R_2}{R_1}\right)\frac{R_2}{R_1+R_2}U_2 = \frac{R_2}{R_1}(U_2-U_1)$.

![Převodník napětí na proud](magistr/B2M31IASA/img/op_ui.svg)

*Překresleno podle: [Obvody_OZ_CZ_new.pdf, s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=21)*

**Převodník U→I:** na $R$ je $U_{in}$, zátěží teče $I_o = U_{in}/R$ nezávisle na $Z_L$ (dokud OZ nesaturuje).

### T-článek ve zpětné vazbě

![Invertující zesilovač s T-článkem](magistr/B2M31IASA/img/op_tclanek.svg)

*Překresleno podle: [IAS_operacni_site_prezentace_CZ.pdf, s. 10](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=10)*

Nahradí velký zpětnovazební odpor malými. Uzel T-článku má napětí $U_T = -\frac{R_1}{R}U_{in}$. Z KCL v uzlu plyne $U_o = U_T\left(1+\frac{R_3}{R_1}+\frac{R_3}{R_2}\right)$, tedy

$$
G_I = -\frac{R_1 + R_3 + \frac{R_1R_3}{R_2}}{R}
$$

*Zdroj: [IAS_operacni_site_prezentace_CZ.pdf, s. 10](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=10)*

**Příklad:** $R = 100$ kΩ, $R_1 = R_3 = 100$ kΩ, $R_2 = 2{,}04$ kΩ → $R_{ekv} \approx 5{,}1$ MΩ, $G \approx -51$. Cena: roste šumový zisk, tedy i offset a šum na výstupu.

## Operační rovnice (skutečný OZ)

Pro lineární síť je napětí na vstupu OZ $u_d = \alpha u_s + \ldots - \beta u_o$ a výstup $u_o = A u_d$. Odtud

$$
\boxed{G = \frac{u_o}{u_s} = G_I\,\frac{\beta A}{1+\beta A}},\qquad G_I = \frac{\alpha}{\beta}
$$

*Zdroj: [IAS_operacni_site_prezentace_CZ.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16)*

Obecněji (s přímým průchodem $G_0$ při $A\to0$): $G = \dfrac{G_0 + G_I\,\beta A}{1+\beta A}$.

| Síť | $\alpha$ | $\beta$ | $G_I=\alpha/\beta$ | šumový zisk $1/\beta$ |
|---|---|---|---|---|
| neinvertující | 1 | $\frac{R_1}{R_1+R_2}$ | $1+\frac{R_2}{R_1}$ | $1+\frac{R_2}{R_1}$ |
| invertující | $-\frac{R_2}{R_1+R_2}$ | $\frac{R_1}{R_1+R_2}$ | $-\frac{R_2}{R_1}$ | $1+\frac{R_2}{R_1}$ |

> [!important] Chyták
>
> U invertujícího zapojení **zisk signálu není $1/\beta$**. Chyby a šířku pásma ale určuje $1/\beta$. Zisk −1 má proto $1/\beta = 2$ a poloviční pásmo než sledovač.

## Multiplikativní chyba (konečné zesílení)

$$
\varepsilon = \frac{G}{G_I} - 1 = \frac{\beta A}{1+\beta A}-1 = -\frac{1}{1+\beta A} \approx -\frac{1}{\beta A}
$$

*Zdroj: [IAS_operacni_site_prezentace_CZ.pdf, s. 23](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23)*

Statická chyba: $\varepsilon_0 \approx -1/(\beta A_0)$. **Příklad:** $A_0 = 10^5$, $1/\beta = 10$ → $\varepsilon_0 = -0{,}01$ %.

### Mezní kmitočet

Dosadíme $A = A_0\omega_0/(p+\omega_0)$:

$$
G = G_I\frac{\beta A_0\omega_0}{p+\omega_0+\beta A_0\omega_0} \approx \frac{G_I}{1+p/\omega_c},\qquad
\boxed{f_c = f_0(1+\beta A_0) \approx \beta f_T}
$$

*Vlastní odvození z: [IAS_operacni_site_prezentace_CZ.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16); [IAS_operacni_site_prezentace_CZ.pdf, s. 26–27](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*

**Příklad:** $f_T = 1$ MHz, zisk +10 → $f_c = 100$ kHz; zisk −10 ($1/\beta = 11$) → $f_c = 90{,}9$ kHz.

Chyba **amplitudy** pro $f \ll f_c$: $|G|/|G_I| = 1/\sqrt{1+(f/f_c)^2} \approx 1 - \frac12\left(\frac{f}{f_c}\right)^2$, tedy

$$
\varepsilon_A(f) \approx -\frac12\left(\frac{f}{f_c}\right)^2
$$

*Zdroj: [IAS_operacni_site_prezentace_CZ.pdf, s. 30](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30)*

Pro $f = f_c/10$ je to už −0,5 %. Pokles o 3 dB na $f_c$ je pro přesné obvody příliš optimistický údaj.

## Aditivní chyba (offset)

![Náhradní schéma pro offset a klidové proudy](magistr/B2M31IASA/img/op_offset.svg)

*Vlastní schéma podle: [IAS_operacni_site_prezentace_CZ.pdf, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19); [IAS_operacni_site_prezentace_CZ.pdf, s. 22](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22)*

$$
U_{o,os} = U_{os}\left(1+\frac{R_2}{R_1}\right) + I_B^- R_2 - I_B^+ R_3\left(1+\frac{R_2}{R_1}\right)
$$

*Zdroj: [IAS_operacni_site_prezentace_CZ.pdf, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19)*

Odvození superpozicí: $U_{os}$ se zesiluje jako na neinvertujícím vstupu; $I_B^-$ teče jen přes $R_2$ (na $R_1$ je 0 V); $I_B^+$ vytvoří na $R_3$ úbytek, který se zesílí $(1+R_2/R_1)$krát.

**Kompenzace:** chceme, aby se členy s $I_B$ zrušily při $I_B^+ = I_B^-$: $R_2 = R_3(1+R_2/R_1)$, tedy

$$
\boxed{R_3 = \frac{R_1R_2}{R_1+R_2} = R_1\parallel R_2}
$$

*Zdroj: [IAS_operacni_site_prezentace_CZ.pdf, s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20)*

Zbude $I_{OS}R_2$. **Příklad:** $R_1 = 10$ kΩ, $R_2 = 100$ kΩ, $U_{os} = 1$ mV, $I_B = 80$ nA, $I_{OS} = 20$ nA: příspěvek $U_{os}$ je 11 mV, $I_B$ bez kompenzace 8 mV, s $R_3 = 9{,}09$ kΩ jen 2 mV.

## Skutečný integrátor

![Integrátor](magistr/B2M31IASA/img/op_int.svg)

*Překresleno podle: [Obvody_OZ_CZ_new.pdf, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=13)*

Ideálně $G = -1/(p\tau_i)$, $\tau_i = RC$, $f_i = 1/(2\pi RC)$ (kmitočet jednotkového zisku). Se skutečným OZ vzniknou dva póly:

$$
G(p) \approx -\frac{A_0}{(1+pA_0\tau_i)(1+p/\omega_T)}
$$

*Vlastní odvození z: [IAS_operacni_site_prezentace_CZ.pdf, s. 29](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=29)*

- pod $f_i/A_0$ je zisk konstantní ($A_0$), obvod už neintegruje,
- nad $f_T$ přibude druhý pól a fáze se odchýlí od 90°.

Použitelné pásmo je $f_i/A_0 \ll f \ll f_T$. **Příklad:** 10 kΩ a 10 nF → $f_i = 1{,}59$ kHz, dolní hranice při $A_0 = 10^5$ je 0,016 Hz. Offset se integruje, proto se integrátor musí nulovat nebo opatřit odporem paralelně k $C$.

## Přechodná odezva a doba ustálení

**Malý signál** (jednopólová odezva): $u_o(t) = U_\infty(1-e^{-t/\tau_c})$, $\tau_c = 1/(2\pi f_c)$. Do chyby $\varepsilon$:

$$
t_s = \tau_c\ln\frac1\varepsilon = 2{,}303\,\tau_c\log\frac1\varepsilon
$$

*Zdroj: IAS-operacni_site.pdf, s. 20 (jen Moodle)*

| $\varepsilon$ | 10 % | 1 % | 0,1 % | 0,01 % | 0,001 % |
|---|---|---|---|---|---|
| $t_s/\tau_c$ | 2,3 | 4,6 | 6,9 | 9,2 | 11,5 |

**Velký signál:** největší strmost exponenciály je na začátku, $U_\infty/\tau_c$. Je-li větší než $S$, výstup nejdřív roste přímkově a pak přejde do exponenciály. Přechod nastane, když je zbývající odchylka $S\tau_c$ (tam má exponenciála strmost právě $S$):

$$
t_x = \frac{U_\infty}{S}-\tau_c,\qquad
\boxed{t_s = \frac{U_\infty}{S}-\tau_c+\tau_c\ln\frac{S\tau_c}{\varepsilon U_\infty}}
$$

*Zdroj: IAS-operacni_site.pdf, s. 21–22 (jen Moodle)*

![Ustálení s omezenou rychlostí přeběhu](magistr/B2M31IASA/img/op_ustaleni.png)

*Vlastní graf k příkladu z IAS-operacni_site.pdf, s. 21–22 (jen Moodle)*

**Příklad (MAA748, G = 10, skok 1 V, ε = 0,01 %, $f_c$ = 700 kHz, S = 6 V/µs):**

1. $\tau_c = 1/(2\pi\cdot 700\,\text{k}) = 0{,}227$ µs; bez vlivu $S$ by bylo $t_s = 9{,}21\cdot0{,}227 = 2{,}09$ µs.
2. Počáteční strmost $10/0{,}227 = 44$ V/µs > 6 V/µs, uplatní se přeběh.
3. $t_x = 10/6 - 0{,}227 = 1{,}44$ µs.
4. $t_s = 1{,}44 + 0{,}227\ln\frac{6\cdot0{,}227}{10^{-4}\cdot10} = 1{,}44+0{,}227\cdot7{,}22 = 3{,}08$ µs.

> [!warning] Chyba v podkladech
>
> Ve skriptu (knižní s. 45–46, vztah 3-72) chybí před logaritmem násobek $\tau_c$ a výsledek je uveden jako 8,66 µs. Rozměrově to nevychází (sčítá se čas a číslo). Správně je 3,08 µs.
