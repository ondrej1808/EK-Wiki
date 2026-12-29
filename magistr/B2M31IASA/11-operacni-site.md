# 11 Operační sítě: základní zapojení a chyby

## Ideální prvek: nulor

Ideální OZ se modeluje dvojicí:

- **nulátor** na vstupu: $u = 0$ a zároveň $i = 0$ (virtuální zkrat bez proudu) [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6),
- **norátor** na výstupu: napětí i proud jsou libovolné, určí je okolní obvod [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6).

Platí jen se zápornou zpětnou vazbou a mimo saturaci *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Základní zapojení (ideální OZ)
| Zapojení | Přenos | Poznámka |
|---|---|---|
| invertující | $-R_2/R_1$ | $R_{in} = R_1$ [[46, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=9) |
| neinvertující | $1+R_2/R_1$ | $R_{in}\to\infty$ [[46, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=16) |
| sledovač | 1 | $\beta = 1$ [[46, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=17) |
| součtový | $-R_F\sum U_i/R_i$ | vstupy se díky virtuální zemi neovlivňují [[46, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=11), [[12, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=9) |
| rozdílový | $(U_2-U_1)R_2/R_1$ | $R_{in,dif} = 2R_1$ [[46, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=18) |
| integrátor | $-1/(sCR)$ | nutný reset nebo ztrátový odpor [[46, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=13), [[46, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=14) |
| derivátor | $-sCR$ | sklon k nestabilitě, šumí [[46, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=12), *[mimo podklady předmětu]* |
| převodník I→U | $U_o = -R\,I_1$ | [[46, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=8) |
| převodník U→I | $I_o = U_{in}/R$ | plovoucí zátěž [[46, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=21), [[46, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=23) |

![Invertující zesilovač](magistr/B2M31IASA/img/op_inv.svg)

*Překresleno podle: [[46, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=9)*

**Invertující:** v uzlu $-$ je 0 V. $I_1 = U_{in}/R_1$ nemůže téct do OZ, teče tedy přes $R_2$: $U_o = 0 - R_2 I_1 = -\frac{R_2}{R_1}U_{in}$ [[46, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=9).

![Neinvertující zesilovač](magistr/B2M31IASA/img/op_ninv.svg)

*Překresleno podle: [[46, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=16)*

**Neinvertující:** na $R_1$ je $U_{in}$, proud $U_{in}/R_1$ teče i přes $R_2$: $U_o = U_{in} + \frac{R_2}{R_1}U_{in}$ [[46, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=16).

![Rozdílový zesilovač](magistr/B2M31IASA/img/op_diff.svg)

*Překresleno podle: [[46, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=18)*

**Rozdílový (superpozice):** $U_o = -\frac{R_2}{R_1}U_1 + \left(1+\frac{R_2}{R_1}\right)\frac{R_2}{R_1+R_2}U_2 = \frac{R_2}{R_1}(U_2-U_1)$ [[46, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=18).

![Převodník napětí na proud](magistr/B2M31IASA/img/op_ui.svg)

*Překresleno podle: [[46, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=23)*

**Převodník U→I:** na $R$ je $U_{in}$, zátěží teče $I_o = U_{in}/R$ nezávisle na $Z_L$ (dokud OZ nesaturuje) [[46, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=21), [[46, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=23).

### T-článek ve zpětné vazbě

![Invertující zesilovač s T-článkem](magistr/B2M31IASA/img/op_tclanek.svg)

*Překresleno podle: [[12, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=10)*

Nahradí velký zpětnovazební odpor malými. Uzel T-článku má napětí $U_T = -\frac{R_1}{R}U_{in}$. Z KCL v uzlu plyne $U_o = U_T\left(1+\frac{R_3}{R_1}+\frac{R_3}{R_2}\right)$, tedy *[vlastní výpočet podle* [[12, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=10)*]*

$$
G_I = -\frac{R_1 + R_3 + \frac{R_1R_3}{R_2}}{R}
$$

*Zdroj: [[12, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=10)*

**Příklad:** $R = 100$ kΩ, $R_1 = R_3 = 100$ kΩ, $R_2 = 2{,}04$ kΩ *[vlastní výpočet]*:

$$
R_{ekv} = 100+100+\frac{100\cdot100}{2{,}04} \approx 5100\ \text{k}\Omega
$$

$$
G = -\frac{R_{ekv}}{R} \approx -51
$$

Cena: roste šumový zisk, tedy i offset a šum na výstupu *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=9), [[12, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=10)
- [46] ZEMÁNEK, I. *Přednáška 14: Zpětná vazba – pokračování. Obvody s operačními zesilovači*: [[46, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=8), [[46, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=9), [[46, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=11), [[46, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=12), [[46, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=13), [[46, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=14), [[46, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=16), [[46, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=17), [[46, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=18), [[46, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=21), [[46, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Operační rovnice (skutečný OZ)

Pro lineární síť je napětí na vstupu OZ $u_d = \alpha u_s + \ldots - \beta u_o$ a výstup $u_o = A u_d$. Odtud *[vlastní výpočet]*

$$
\boxed{G = \frac{u_o}{u_s} = G_I\,\frac{\beta A}{1+\beta A}},\qquad G_I = \frac{\alpha}{\beta}
$$

*Zdroj: [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16)*

Obecněji (s přímým průchodem $G_0$ při $A\to0$): $G = \dfrac{G_0 + G_I\,\beta A}{1+\beta A}$ [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15).

| Síť | $\alpha$ | $\beta$ | $G_I=\alpha/\beta$ | šumový zisk $1/\beta$ |
|---|---|---|---|---|
| neinvertující | 1 | $\frac{R_1}{R_1+R_2}$ | $1+\frac{R_2}{R_1}$ | $1+\frac{R_2}{R_1}$ [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28) |
| invertující | $-\frac{R_2}{R_1+R_2}$ | $\frac{R_1}{R_1+R_2}$ | $-\frac{R_2}{R_1}$ | $1+\frac{R_2}{R_1}$ [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28) |

> [!important] Chyták
>
> U invertujícího zapojení **zisk signálu není $1/\beta$**. Chyby a šířku pásma ale určuje $1/\beta$. Zisk −1 má proto $1/\beta = 2$ a poloviční pásmo než sledovač [[12, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28), *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16), [[12, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Multiplikativní chyba (konečné zesílení)

$$
\varepsilon = \frac{G}{G_I} - 1 = \frac{\beta A}{1+\beta A}-1 = -\frac{1}{1+\beta A} \approx -\frac{1}{\beta A}
$$

*Zdroj: [[12, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23)*

Statická chyba *[vlastní výpočet podle* [[12, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23)*]*:

$$
\varepsilon_0 \approx -\frac{1}{\beta A_0}
$$

**Příklad:** $A_0 = 10^5$, $1/\beta = 10$ *[vlastní výpočet]*:

$$
\varepsilon_0 = -\frac{10}{10^5} = -0{,}01\ \%
$$

### Mezní kmitočet

Dosadíme $A = A_0\omega_0/(p+\omega_0)$ [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26):

$$
G = G_I\frac{\beta A_0\omega_0}{p+\omega_0+\beta A_0\omega_0} \approx \frac{G_I}{1+p/\omega_c}
$$

$$
\boxed{f_c = f_0(1+\beta A_0) \approx \beta f_T}
$$

*Vlastní odvození z: [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16); [[12, s. 26–27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*

**Příklad:** $f_T = 1$ MHz *[vlastní výpočet]*:

- zisk +10: $1/\beta = 10$, tedy $f_c = 100$ kHz,
- zisk −10: $1/\beta = 11$, tedy $f_c = 90{,}9$ kHz.

Chyba **amplitudy** pro $f \ll f_c$: $|G|/|G_I| = 1/\sqrt{1+(f/f_c)^2} \approx 1 - \frac12\left(\frac{f}{f_c}\right)^2$, tedy *[vlastní výpočet]*

$$
\varepsilon_A(f) \approx -\frac12\left(\frac{f}{f_c}\right)^2
$$

*Zdroj: [[12, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30)*

Pro $f = f_c/10$ je to už −0,5 %. Pokles o 3 dB na $f_c$ je pro přesné obvody příliš optimistický údaj *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16), [[12, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23), [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26), [[12, s. 26–27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26), [[12, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Aditivní chyba (offset)

![Náhradní schéma pro offset a klidové proudy](magistr/B2M31IASA/img/op_offset.svg)

*Vlastní schéma podle: [[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19); [[12, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22)*

$$
\begin{aligned}U_{o,os} =\;& U_{os}\left(1+\frac{R_2}{R_1}\right) + I_B^- R_2\\&- I_B^+ R_3\left(1+\frac{R_2}{R_1}\right)\end{aligned}
$$

*Zdroj: [[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19)*

Odvození superpozicí: $U_{os}$ se zesiluje jako na neinvertujícím vstupu; $I_B^-$ teče jen přes $R_2$ (na $R_1$ je 0 V); $I_B^+$ vytvoří na $R_3$ úbytek, který se zesílí $(1+R_2/R_1)$krát *[vlastní úvaha]*.

**Kompenzace:** chceme, aby se členy s $I_B$ zrušily při $I_B^+ = I_B^-$: $R_2 = R_3(1+R_2/R_1)$, tedy [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20)

$$
\boxed{R_3 = \frac{R_1R_2}{R_1+R_2} = R_1\parallel R_2}
$$

*Zdroj: [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20)*

Zbude $I_{OS}R_2$ [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21).

**Příklad** *[vlastní výpočet podle* [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21)*]*: $R_1 = 10$ kΩ, $R_2 = 100$ kΩ, $U_{os} = 1$ mV, $I_B = 80$ nA, $I_{OS} = 20$ nA. Příspěvky na výstupu:

- $U_{os}$: $1\ \text{mV}\cdot11 = 11$ mV,
- $I_B$ bez kompenzace: $80\ \text{nA}\cdot100\ \text{k}\Omega = 8$ mV,
- s $R_3 = 9{,}09$ kΩ zbude $I_{OS}$: $20\ \text{nA}\cdot100\ \text{k}\Omega = 2$ mV.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19), [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20), [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21), [[12, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Skutečný integrátor

![Integrátor](magistr/B2M31IASA/img/op_int.svg)

*Překresleno podle: [[46, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=13)*

Ideálně $G = -1/(p\tau_i)$, $\tau_i = RC$, $f_i = 1/(2\pi RC)$ (kmitočet jednotkového zisku). Se skutečným OZ vzniknou dva póly [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12), [[33, s. 18]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=18):

$$
G(p) \approx -\frac{A_0}{(1+pA_0\tau_i)(1+p/\omega_T)}
$$

*Vlastní odvození z: [[12, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=29)*

- pod $f_i/A_0$ je zisk konstantní ($A_0$), obvod už neintegruje [[33, s. 18]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=18), [[12, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=29),
- nad $f_T$ přibude druhý pól a fáze se odchýlí od 90° [[33, s. 18]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=18), *[vlastní úvaha]*.

Použitelné pásmo je $f_i/A_0 \ll f \ll f_T$ [[33, s. 19]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=19). **Příklad:** 10 kΩ a 10 nF → $f_i = 1{,}59$ kHz, dolní hranice při $A_0 = 10^5$ je 0,016 Hz *[vlastní výpočet]*. Offset se integruje, proto se integrátor musí nulovat nebo opatřit odporem paralelně k $C$ *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12), [[12, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=29)
- [33] *IAS-operacni_site*: [[33, s. 18]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=18), [[33, s. 19]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=19)
- [46] ZEMÁNEK, I. *Přednáška 14: Zpětná vazba – pokračování. Obvody s operačními zesilovači*: [[46, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Obvody_OZ_CZ_new.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Přechodná odezva a doba ustálení

**Malý signál** (jednopólová odezva): $u_o(t) = U_\infty(1-e^{-t/\tau_c})$, $\tau_c = 1/(2\pi f_c)$. Do chyby $\varepsilon$ [[33, s. 20]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=20):

$$
t_s = \tau_c\ln\frac1\varepsilon = 2{,}303\,\tau_c\log\frac1\varepsilon
$$

Podle [[33, s. 20]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=20)

| $\varepsilon$ | 10 % | 1 % | 0,1 % | 0,01 % | 0,001 % |
|---|---|---|---|---|---|
| $t_s/\tau_c$ | 2,3 | 4,6 | 6,9 | 9,2 | 11,5 |

**Velký signál:** největší strmost exponenciály je na začátku, $U_\infty/\tau_c$. Je-li větší než $S$, výstup nejdřív roste přímkově a pak přejde do exponenciály. Přechod nastane, když je zbývající odchylka $S\tau_c$ (tam má exponenciála strmost právě $S$) [[33, s. 21]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=21):

$$
t_x = \frac{U_\infty}{S}-\tau_c,\qquad
\boxed{t_s = \frac{U_\infty}{S}-\tau_c+\tau_c\ln\frac{S\tau_c}{\varepsilon U_\infty}}
$$

Podle [[33, s. 21]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=21), násobek $\tau_c$ před logaritmem doplněn *[vlastní výpočet]*

![Ustálení s omezenou rychlostí přeběhu](magistr/B2M31IASA/img/op_ustaleni.png)

*Vlastní graf k příkladu z* [[33, s. 21–22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=21)

**Příklad (MAA748, G = 10, skok 1 V, ε = 0,01 %, $f_c$ = 700 kHz, S = 6 V/µs):**

1. Časová konstanta: $\tau_c = \frac{1}{2\pi\cdot 700\ \text{kHz}} = 0{,}227$ µs [[33, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=22), *[vlastní výpočet]*. Bez vlivu $S$ by ustálení trvalo $t_s = 9{,}21\,\tau_c = 2{,}09$ µs *[vlastní výpočet]*.
2. Počáteční strmost $10/0{,}227 = 44$ V/µs > 6 V/µs, uplatní se přeběh [[33, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=22).
3. $t_x = 10/6 - 0{,}227 = 1{,}44$ µs [[33, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=22).
4. $t_s = 1{,}44 + 0{,}227\ln\frac{6\cdot0{,}227}{10^{-4}\cdot10} = 1{,}44+0{,}227\cdot7{,}22 = 3{,}08$ µs *[vlastní výpočet]*.

> [!warning] Chyba v podkladech
>
> Ve skriptu (knižní s. 45–46, vztah 3-72) chybí před logaritmem násobek $\tau_c$ a výsledek je uveden jako 8,66 µs. Rozměrově to nevychází (sčítá se čas a číslo) [[33, s. 21]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=21), [[33, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=22). Správně je 3,08 µs *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [33] *IAS-operacni_site*: [[33, s. 20]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=20), [[33, s. 21]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=21), [[33, s. 21–22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=21), [[33, s. 22]](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

