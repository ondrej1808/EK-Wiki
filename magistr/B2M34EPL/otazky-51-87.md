# B2M34EPL – otázky 51–87

Druhá polovina otázek (za semestrálním testem). Odpovědi sestavené z přednášek P07–P13; u každé je uveden zdroj. Přednášky P09 (transport) a P11 (dielektrika) jsou ve verzi 2026, čísla stran odpovídají jim. Otázky 1–50 jsou v samostatné stránce.

## Otázka 51: Kdy vznikají Landauovy hladiny

**📖 Slidy:** [P07, s. 48 – Landauovo kvantování](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48)

> **⚡ Rychlá odpověď**
>
> V **silném magnetickém poli** a při nízké teplotě ($\hbar\omega_c \gg k_BT$, $\omega_c\tau \gg 1$). Cyklotronový pohyb elektronu v rovině kolmé na $\vec B$ se kvantuje:
> $$E_n = \left(n + \tfrac12\right)\hbar\omega_c + \frac{\hbar^2k_z^2}{2m^*},\qquad \omega_c = \frac{eB}{m^*}$$

**📝 Vysvětlení**

V **silném magnetickém poli** $\vec B$ (a při nízké teplotě, kdy $\hbar\omega_c \gg k_BT$ a elektron stihne oběhnout dráhu mezi srážkami, $\omega_c\tau \gg 1$). Lorentzova síla nutí elektrony obíhat po **cyklotronových drahách** v rovině kolmé na $\vec B$ → pohyb v této rovině se kvantuje a spojitá disperze se rozpadne na diskrétní **Landauovy hladiny**:
$$E_n = \left(n + \tfrac12\right)\hbar\omega_c + \frac{\hbar^2 k_z^2}{2m^*},\qquad \omega_c = \frac{eB}{m^*}$$
Ve směru $\vec B$ ($k_z$) zůstává pohyb volný. Důsledky: změna hustoty stavů (ostré maxima), zvětšení efektivní šířky zakázaného pásu o $\hbar\omega_c/2$, Zeemanovo štěpení, kvantový Hallův jev, oscilace de Haas–van Alphen.

![](magistr/B2M34EPL/img/slide-landau.png)

*Zdroj: [P07, s. 48](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48)*

*Zdroj vzorců: [P07, s. 48](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48)*

## Otázka 52: Popište Hallův jev

**📖 Slidy:** [P12, s. 10 – Hallův jev](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10) · [P09, s. 59 – měření](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59)

> **⚡ Rychlá odpověď**
>
> Na nosiče proudu v kolmém magnetickém poli působí **Lorentzova síla** a hromadí je na jedné straně vzorku. Vznikne příčné Hallovo napětí
> $$U_H = \frac{IB}{qnt},\qquad R_H = \frac{1}{qn}$$
> ($t$ = tloušťka). Jeho znaménko určí typ nosičů, velikost jejich koncentraci.

**📝 Vysvětlení**

Vodič/polovodič protékaný proudem $I$ (ve směru $x$) v magnetickém poli $B_z$: na nosiče působí **Lorentzova síla** $\vec F = q\vec v\times\vec B$ → nosiče se hromadí na jedné straně vzorku → vznikne příčné **Hallovo pole** $E_y$, které v rovnováze sílu vyrovná: $qE_y = qv_xB_z$.

Hallovo napětí $U_H = \dfrac{IB}{qnt}$ ($t$ = tloušťka), Hallova konstanta $R_H = \dfrac{E_y}{j_xB_z} = \dfrac{1}{qn}$.

**Využití:** znaménko $U_H$ určí **typ nosičů** (n/p), velikost jejich **koncentraci** $n$, spolu s vodivostí **pohyblivost** $\mu = |R_H|\sigma$; Hallovy sondy pro měření $B$.

**Měření vodivosti a koncentrace v praxi:** měrný odpor $\rho = \dfrac{1}{e(n\mu_n + p\mu_p)}$ se měří **čtyřhrotovou metodou** (plošný odpor $R_s = \rho/t$, jednotka Ω/□), u vzorků libovolného tvaru **metodou van der Pauw**; v kombinaci s Hallovým jevem se určí $n$ i $\mu$.

![](magistr/B2M34EPL/img/slide-hall.png)

*Zdroj: [P12, s. 10](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)*

*Zdroj vzorců: [P12, s. 10 – Hallův jev](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10); [P09, s. 59 – pohyblivost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59); [P09, s. 58 – čtyřhrotová metoda](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=58); [P09, s. 60 – van der Pauw](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=60)*

## Otázka 53: Nakreslete závislost E(k) pro elektrony a díry v Si

**📖 Slidy:** [P07, s. 44 – E(k) Si](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44) · [P08, s. 3 – E(k) Si](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)

> **⚡ Rychlá odpověď**
>
> Si je **nepřímý** polovodič, $E_g \approx 1{,}12$ eV. Maximum valenčního pásu (lehké a těžké díry) je v bodě $\Gamma$ ($k = 0$), minimum vodivostního pásu mimo $\Gamma$ ve směru [100] blízko bodu $X$.
>
> ![](magistr/B2M34EPL/img/slide-Ek-Si-GaAs.png)
>
> *Zdroj: [P07, s. 44](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)*

**📝 Vysvětlení**

Si je **nepřímý** polovodič: maximum valenčního pásu je v bodě $\Gamma$ ($k = 0$), minimum vodivostního pásu leží mimo $\Gamma$ ve směru [100] blízko bodu $X$ (~85 % cesty, 6 ekvivalentních minim – „doliny“). $E_g \approx 1{,}12$ eV (300 K). Ve valenčním pásu v $\Gamma$ degenerují pásy **lehkých a těžkých děr** (+ odštěpený pás). Optický přechod vyžaduje účast fononu.

*Zdroj: [P07, s. 44](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44); [P08, s. 3](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)*

## Otázka 54: Nakreslete závislost E(k) pro elektrony a díry v GaAs

**📖 Slidy:** [P07, s. 44 – E(k) GaAs](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44) · [P08, s. 3 – E(k) GaAs](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)

> **⚡ Rychlá odpověď**
>
> GaAs je **přímý** polovodič, $E_g \approx 1{,}42$ eV. Minimum vodivostního i maximum valenčního pásu (lehké a těžké díry) jsou v bodě $\Gamma$ ($k = 0$). Výš leží boční doliny $L$ a $X$.
>
> ![](magistr/B2M34EPL/img/slide-Ek-Si-GaAs.png)
>
> *Zdroj: [P07, s. 44](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)*

**📝 Vysvětlení**

GaAs je **přímý** polovodič: minimum vodivostního pásu i maximum valenčního pásu jsou v bodě $\Gamma$ ($k = 0$), $E_g \approx 1{,}42$ eV (300 K). Dolina $\Gamma$ je úzká (malá $m^* \approx 0{,}067\,m_0$), výš leží boční doliny $L$ (~0,3 eV nad Γ) a $X$ s velkou efektivní hmotností. Valenční pás: lehké a těžké díry degenerované v $\Gamma$. Přímý přechod → účinná emise světla (LED, lasery).

*Zdroj: [P07, s. 44](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44); [P08, s. 3](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)*

## Otázka 55: Jaké vlastnosti elektronu je možno získat ze závislosti E(k) ve vodivostním pásu polovodiče

**📖 Slidy:** [P07, s. 25 – rychlost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=25) · [P07, s. 26 – zrychlení](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=26) · [P07, s. 27 – efektivní hmotnost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=27)

> **⚡ Rychlá odpověď**
>
> - **efektivní hmotnost** ze zakřivení: $\dfrac{1}{m^*} = \dfrac{1}{\hbar^2}\dfrac{d^2E}{dk^2}$
> - **grupová rychlost** ze sklonu: $v = \dfrac1\hbar\dfrac{dE}{dk}$
> - odezva na sílu: $\hbar\,\dfrac{dk}{dt} = F$
> - poloha a počet minim, $E_g$, přímý/nepřímý polovodič

**📝 Vysvětlení**

- **Efektivní hmotnost** ze zakřivení pásu: $\left(\dfrac{1}{m^*}\right)_{ij} = \dfrac{1}{\hbar^2}\dfrac{\partial^2E}{\partial k_i\partial k_j}$ (v okolí minima parabolická aproximace $E = E_c + \hbar^2k^2/2m^*$).  
- **Grupovou rychlost** elektronu: $\vec v = \dfrac1\hbar\nabla_k E(\vec k)$.  
- **Hybnost krystalu** $\hbar\vec k$ a odezvu na sílu: $\hbar\,\dfrac{d\vec k}{dt} = \vec F$.  
- Polohu minim (přímý/nepřímý polovodič, šířku $E_g$, počet ekvivalentních dolin) → **hustotu stavů** a anizotropii.

*Zdroj: [P07, s. 25 – rychlost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=25); [P07, s. 28 – síla a efektivní hmotnost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28); [P07, s. 27 – parabolický pás](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=27)*

## Otázka 56: Nakreslete průběh Maxwell-Boltzmannovy funkce pro 300 K

**📖 Slidy:** [P08, s. 6 – průběh](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6) · [P08, s. 8 – aproximace F-D](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)

> **⚡ Rychlá odpověď**
>
> $$f_{MB}(E) = \exp\left(-\frac{E - E_F}{k_BT}\right)$$
> Klesající exponenciála, pro $E = E_F$ má hodnotu 1; při 300 K je $k_BT \approx 26$ meV. Použitelná je pro $E - E_F > 3k_BT$ jako aproximace Fermiho-Diracovy funkce.
>
> ![](magistr/B2M34EPL/img/slide-FD-MB.png)
>
> *Zdroj: [P08, s. 8](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)*

**📝 Vysvětlení**

$$f_{MB}(E) = \exp\left(-\frac{E - E_F}{k_BT}\right)$$
Klesající exponenciála (v lineárním měřítku), v semilog. měřítku přímka se sklonem $-1/k_BT$; při 300 K je $k_BT \approx 26$ meV. Pro $E = E_F$ dává 1, pro $E < E_F$ by vycházela > 1 → je to jen aproximace Fermiho-Diracovy funkce pro $E - E_F > 3$–$4\,k_BT$ (nedegenerovaný polovodič). Platí pro rozlišitelné klasické částice.

*Zdroj vzorce: [P08, s. 6](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6); [P08, s. 8 – kdy platí](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)*

## Otázka 57: Nakreslete průběh Fermiho-Diracovy funkce pro 0 K a 300 K

**📖 Slidy:** [P08, s. 7 – průběh 0 K a 293 K](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7) · [P08, s. 8 – T = 0 a T > 0](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)

> **⚡ Rychlá odpověď**
>
> $$f_{FD}(E) = \frac{1}{1 + \exp\left(\frac{E - E_F}{k_BT}\right)}$$
> - **0 K:** schod z 1 na 0 v $E_F$.
> - **300 K:** schod rozmazaný v okolí několika $k_BT$; vždy $f(E_F) = \tfrac12$.
>
> ![](magistr/B2M34EPL/img/slide-rozdelovaci-funkce.png)
>
> *Zdroj: [P08, s. 7](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7)*

**📝 Vysvětlení**

$$f_{FD}(E) = \frac{1}{1 + \exp\left(\frac{E - E_F}{k_BT}\right)}$$
- **0 K:** schod – $f = 1$ pro $E < E_F$, $f = 0$ pro $E > E_F$.
- **300 K:** schod se „rozmaže“ v pásmu několika $k_BT$ (~0,1 eV) kolem $E_F$; vždy $f(E_F) = \tfrac12$, průběh je středově souměrný kolem bodu $(E_F, \tfrac12)$.

*Zdroj vzorce: [P08, s. 6](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6); [P08, s. 7 – průběh](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7)*

## Otázka 58: Co určuje Fermiho-Diracova funkce

**📖 Slidy:** [P08, s. 8 – pravděpodobnost obsazení](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8) · [P08, s. 5 – srovnání statistik](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5)

> **⚡ Rychlá odpověď**
>
> **Pravděpodobnost, že stav s energií $E$ je obsazen elektronem** v termodynamické rovnováze při teplotě $T$. Díra ho obsazuje s pravděpodobností $1 - f(E)$; na Fermiho hladině je $f(E_F) = \tfrac12$.

**📝 Vysvětlení**

**Pravděpodobnost, že stav s energií $E$ je obsazen elektronem** v termodynamické rovnováze při teplotě $T$ (pro fermiony – nerozlišitelné částice se spinem ½, splňující Pauliho princip). $1 - f(E)$ je pravděpodobnost obsazení dírou. Koncentrace nosičů: $n = \int g_c(E)\,f(E)\,dE$, $p = \int g_v(E)\,[1 - f(E)]\,dE$. **Fermiho hladina** $E_F$ = energie, kde $f = \tfrac12$.

*Zdroj: [P08, s. 8 – obsazení hladin](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8); [P08, s. 5 – srovnání statistik](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5); [P08, s. 20 – vztahy pro $n$ a $p$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20)*

## Otázka 59: Napište rovnici proudové hustoty pro elektrony v polovodiči

**📖 Slidy:** [P09, s. 40 – drift a difúze](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40)

> **⚡ Rychlá odpověď**
>
> $$\vec j_n = e\,n\,\mu_n\vec E + e\,D_n\,\nabla n$$
> První člen je **drift** v elektrickém poli, druhý **difúze** způsobená gradientem koncentrace. Platí $D_n = \mu_nk_BT/e$.

**📝 Vysvětlení**

Drift-difúzní aproximace:
$$\vec j_n = e\,n\,\mu_n\vec E + e\,D_n\,\nabla n$$
(driftová + difúzní složka), Einsteinův vztah $D_n = \mu_n k_BT/e$. Ekvivalentně pomocí kvazifermiho hladiny: $\vec j_n = n\,\mu_n\nabla E_{Fn}$. Pro díry: $\vec j_p = e\,p\,\mu_p\vec E - e\,D_p\nabla p$.

Obecně z Boltzmannovy rovnice vychází ještě třetí člen s gradientem teploty elektronů $\nabla T_e$ (Soretův koeficient); v drift-difúzní aproximaci je $T_e = T_L$ = konst., takže **odpadá**.

*Zdroj vzorců: [P09, s. 40 – drift a difúze](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40); [P09, s. 42 – Einsteinův vztah](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=42)*

## Otázka 60: Napište Poissonovu rovnici, co vyjadřuje

**📖 Slidy:** [P09, s. 34 – Poissonova rovnice](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34) · [P09, s. 33 – odvození](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=33)

> **⚡ Rychlá odpověď**
>
> $$\nabla\cdot(\varepsilon\nabla\psi) = -\rho = -e\,(p - n + N_D^+ - N_A^-)$$
> Vyjadřuje vztah mezi rozložením **prostorového náboje** (volné nosiče a ionizované příměsi) a **elektrostatickým potenciálem**.

**📝 Vysvětlení**

$$\nabla\cdot(\varepsilon\nabla\psi) = -\rho = -e\,(p - n + N_D^+ - N_A^-)$$
(pro homogenní $\varepsilon$: $\nabla^2\psi = -\rho/\varepsilon$, $\vec E = -\nabla\psi$). Vyplývá z Maxwellovy rovnice $\operatorname{div}\vec D = \rho$. Vyjadřuje vztah mezi **rozložením prostorového náboje** (volné nosiče + ionizované příměsi) a **elektrostatickým potenciálem/polem** v polovodiči – spolu s rovnicemi kontinuity tvoří základ simulace součástek.

*Zdroj vzorců: [P09, s. 34](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34); [P09, s. 33 – odvození](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=33); [P09, s. 32 – Maxwellovy rovnice](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=32)*

## Otázka 61: Čím je určena poloha Fermiho hladiny ve vlastním polovodiči

**📖 Slidy:** [P08, s. 13 – intrinsická hladina](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13)

> **⚡ Rychlá odpověď**
>
> Podmínkou neutrality $n = p$. Fermiho hladina leží **téměř uprostřed zakázaného pásu**, malý posun určuje poměr efektivních hmotností a teplota:
> $$E_F = \frac{E_c + E_v}{2} + \frac34k_BT\ln\frac{m_p^*}{m_n^*}$$

**📝 Vysvětlení**

Z podmínky elektrické neutrality $n = p = n_i$:
$$E_F = E_i = \frac{E_c + E_v}{2} + \frac{k_BT}{2}\ln\frac{N_v}{N_c} = \frac{E_c + E_v}{2} + \frac{3}{4}k_BT\ln\frac{m_p^*}{m_n^*}$$
Leží tedy **téměř uprostřed zakázaného pásu**; posun od středu je dán **poměrem efektivních hmotností** (efektivních hustot stavů) děr a elektronů a teplotou.

*Zdroj vzorců: [P08, s. 13](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13); [P08, s. 11 – hustoty $N_c$, $N_v$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)*

## Otázka 62: Co jsou to kvazifermiho hladiny

**📖 Slidy:** [P08, s. 33 – kvazifermiho hladiny](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=33)

> **⚡ Rychlá odpověď**
>
> Oddělené Fermiho hladiny pro elektrony ($E_{Fn}$) a díry ($E_{Fp}$), které popisují jejich koncentrace v **nerovnovážném stavu** (injekce, osvětlení, napětí):
> $$np = n_i^2\exp\frac{E_{Fn} - E_{Fp}}{k_BT}$$
> V rovnováze splynou: $E_{Fn} = E_{Fp} = E_F$.

**📝 Vysvětlení**

V **nerovnovážném stavu** (injekce, osvětlení, přiložené napětí) už nelze koncentrace popsat jednou Fermiho hladinou. Elektrony ve vodivostním pásu a díry ve valenčním pásu jsou ale každé zvlášť v rovnováze (rychlá relaxace uvnitř pásu) → zavádí se zvlášť $E_{Fn}$ a $E_{Fp}$:
$$n = N_c\exp\frac{E_{Fn} - E_c}{k_BT},\qquad p = N_v\exp\frac{E_v - E_{Fp}}{k_BT},\qquad np = n_i^2\exp\frac{E_{Fn} - E_{Fp}}{k_BT}$$
V rovnováze $E_{Fn} = E_{Fp} = E_F$. Gradient kvazifermiho hladiny je hnací síla proudu: $\vec j_n = n\mu_n\nabla E_{Fn}$.

*Zdroj vzorců: [P08, s. 33](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=33) (zde pro nedegenerovaný polovodič, $\gamma = 1$; součin $np$ je vlastní odvození z nich)*

## Otázka 63: Napište difúzní rovnici pro nadbytečné elektrony v polovodiči typu P

**📖 Slidy:** [P10, s. 48 – rovnice](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48) · [P10, s. 49 – řešení](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)

> **⚡ Rychlá odpověď**
>
> $$\frac{\partial\Delta n_p}{\partial t} = D_n\frac{\partial^2\Delta n_p}{\partial x^2} - \frac{\Delta n_p}{\tau_n} + G$$
> Členy vpravo: difúze, rekombinace, generace. Ustálené řešení bez generace: $\Delta n_p(x) = \Delta n_p(0)\,e^{-x/L_n}$, $L_n = \sqrt{D_n\tau_n}$.

**📝 Vysvětlení**

Rovnice kontinuity + drift-difúze, bez pole (neutralita):
$$\frac{\partial\Delta n_p}{\partial t} = D_n\frac{\partial^2\Delta n_p}{\partial x^2} - \frac{\Delta n_p}{\tau_n} + G$$
kde $\Delta n_p = n_p - n_{p0}$ jsou nadbyteční (minoritní) elektrony, $\tau_n$ jejich doba života. Ustálený stav bez generace: $\Delta n_p(x) = \Delta n_p(0)\,e^{-x/L_n}$, **difúzní délka** $L_n = \sqrt{D_n\tau_n}$.

*Zdroj vzorců: [P10, s. 48 – rovnice](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48); [P10, s. 49 – řešení, tam pro díry v typu N](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)*

## Otázka 64: Na čem závisí rychlost fononové rekombinace elektronů v polovodiči typu P

**📖 Slidy:** [P10, s. 12 – rychlost SRH](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12) · [P10, s. 13 – slabá injekce](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13)

> **⚡ Rychlá odpověď**
>
> Limituje ji záchyt **minoritních elektronů** na rekombinačních centrech:
> $$R = \frac{\Delta n}{\tau_n},\qquad \tau_n = \frac{1}{\sigma_nv_{th}N_t}$$
> Závisí na nadbytečné koncentraci $\Delta n$, koncentraci center $N_t$, jejich záchytném průřezu $\sigma_n$, tepelné rychlosti $v_{th}$ a energetické poloze centra.

**📝 Vysvětlení**

Fononová (SRH) rekombinace přes rekombinační centra. V P-typu při slabé injekci limituje **záchyt minoritních elektronů**:
$$R = \frac{\Delta n}{\tau_n},\qquad \tau_n = \frac{1}{\sigma_n\,v_{th}\,N_t}$$
Závisí tedy na **koncentraci rekombinačních center $N_t$**, jejich **záchytném průřezu pro elektrony $\sigma_n$**, **tepelné rychlosti $v_{th}$** (teplotě), na **nadbytečné koncentraci elektronů $\Delta n$** a na **energetické poloze centra $E_t$** (nejúčinnější jsou hluboká centra blízko středu zakázaného pásu, např. Au v Si).

*Zdroj vzorců: [P10, s. 12 – $\tau_n$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12); [P10, s. 13 – slabá injekce](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13) (tam pro typ N)*

## Otázka 65: Jak se liší vliv pastí od vlivu rekombinačních center v polovodiči

**📖 Slidy:** [P10, s. 9 – podmínka K](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=9) · [P10, s. 10 – centra a pasti](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10)

> **⚡ Rychlá odpověď**
>
> - **Past:** nosič zachytí a po čase ho **uvolní zpět** do téhož pásu; nosič nezaniká, jen se zpozdí. Mělké hladiny u okraje pásu.
> - **Rekombinační centrum:** zachytí elektron i díru, **pár zanikne**; zkracuje dobu života. Hluboké hladiny u středu zakázaného pásu.

**📝 Vysvětlení**

Obojí jsou lokalizované hladiny v zakázaném pásu. Rozhoduje poměr pravděpodobnosti, že zachycený nosič bude **znovu emitován** zpět do pásu (G), nebo že centrum zachytí **nosič opačného typu** (R): $K = R/G$.  
- **Past** ($K < 1$): nosič je zachycen a po čase **uvolněn zpět** do téhož pásu → nosiče nezanikají, jen se zpožďují (pomalé přechodové jevy, snížení pohyblivosti/fotovodivost). Typicky mělké hladiny blízko okraje pásu.  
- **Rekombinační centrum** ($K > 1$): zachytí elektron i díru → **pár zanikne** (zkracuje dobu života). Typicky hluboké hladiny blízko středu $E_g$.

![](magistr/B2M34EPL/img/slide-pasti-centra.png)

*Zdroj: [P10, s. 10](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10)*

*Zdroj: [P10, s. 9 – podmínka K](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=9); [P10, s. 10 – hladiny](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10)*

## Otázka 66: Co je to Augerova rekombinace

**📖 Slidy:** [P10, s. 22 – princip](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22) · [P10, s. 24 – rychlost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=24) · [P10, s. 23 – zákony zachování](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=23)

> **⚡ Rychlá odpověď**
>
> **Třičásticový** proces: energie uvolněná rekombinací elektronu s dírou se předá **třetímu nosiči**. Rychlost $R = C_nn^2p + C_pnp^2$, uplatní se proto při silné dotaci nebo injekci. Opačný proces je nárazová ionizace.

**📝 Vysvětlení**

**Třičásticový** proces: elektron rekombinuje s dírou a uvolněnou energii (~$E_g$) **předá třetímu nosiči** (elektronu nebo díře), který se dostane vysoko do pásu a energii pak ztratí srážkami (teplo). Rychlost $R_{Auger} = C_n n^2p + C_p np^2$ – roste se **třetí mocninou koncentrace**, proto je významná při **silné dotaci** nebo **silné injekci/excitaci** (emitory, lasery). Opačný proces k **nárazové ionizaci**.

![](magistr/B2M34EPL/img/slide-auger.png)

*Zdroj: [P10, s. 22](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22)*

*Zdroj vzorce: [P10, s. 24](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=24); [P10, s. 22 – princip](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22)*

## Otázka 67: Proč dochází k povrchové rekombinaci

**📖 Slidy:** [P10, s. 21 – volné vazby](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=21) · [P10, s. 20 – rychlost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20)

> **⚡ Rychlá odpověď**
>
> Povrch přerušuje periodicitu krystalu. **Nenasycené vazby** a nečistoty vytvoří povrchové stavy v zakázaném pásu, které působí jako rekombinační centra. Popisuje se rychlostí povrchové rekombinace $s$, potlačuje se pasivací (SiO₂).

**📝 Vysvětlení**

Na povrchu je přerušena periodicita krystalu → **nenasycené (volné) vazby**, adsorbované nečistoty a poruchy vytvoří velké množství **povrchových stavů** s energiemi v zakázaném pásu (spojité rozložení). Ty působí jako SRH rekombinační centra. Popisuje se **rychlostí povrchové rekombinace** $s$ (cm/s): tok nosičů do povrchu $= s\cdot\Delta n$. Snižuje se **pasivací** povrchu (SiO₂, H-terminace).

*Zdroj: [P10, s. 21 – volné vazby](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=21); [P10, s. 20 – rychlost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20)*

## Otázka 68: Jaký vztah platí pro koncentrace elektronů a děr v nedegenerovaném polovodiči a proč

**📖 Slidy:** [P08, s. 19 – součin n₀p₀](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19)

> **⚡ Rychlá odpověď**
>
> $$n_0\,p_0 = n_i^2 = N_cN_v\exp\left(-\frac{E_g}{k_BT}\right)$$
> V nedegenerovaném polovodiči platí Maxwellova-Boltzmannova statistika a v součinu $n_0p_0$ se **$E_F$ vykrátí**. Součin proto nezávisí na dotaci, jen na materiálu a teplotě.

**📝 Vysvětlení**

**Zákon působících hmot:** $$n_0\,p_0 = n_i^2 = N_cN_v\exp\left(-\frac{E_g}{k_BT}\right)$$
**Proč:** v nedegenerovaném polovodiči lze Fermiho-Diracovu funkci nahradit Maxwell-Boltzmannovou → $n_0 = N_c e^{-(E_c - E_F)/kT}$, $p_0 = N_v e^{-(E_F - E_v)/kT}$; v součinu se $E_F$ **vykrátí**. Součin tedy nezávisí na dotaci, jen na materiálu ($E_g$, $m^*$) a teplotě. Platí jen v **termodynamické rovnováze**.

*Zdroj vzorců: [P08, s. 19 – součin](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19); [P08, s. 11 – $n_0$ a $p_0$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)*

## Otázka 69: Nakreslete průběh závislosti pohyblivosti elektronů na koncentraci příměsí v křemíku pro 300 K

**📖 Slidy:** [P09, s. 48 – graf pro Si](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48) · [P09, s. 47 – vysvětlení](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=47)

> **⚡ Rychlá odpověď**
>
> Při nízké dotaci konstantní **~1400 cm²/Vs** (rozptyl na fononech), nad ~$10^{16}$ cm⁻³ klesá kvůli **rozptylu na ionizovaných příměsích** až k ~70–90 cm²/Vs. Vodorovná osa (koncentrace) je logaritmická.
>
> ![](magistr/B2M34EPL/img/slide-2026-pohyblivost-dotace.png)
>
> *Zdroj: [P09, s. 48](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48)*

**📝 Vysvětlení**

Při nízké dotaci (< asi $10^{15}$ cm⁻³) je pohyblivost elektronů v Si konstantní **~1400 cm²/Vs** (omezena rozptylem na fononech). Nad ~$10^{16}$ cm⁻³ začne převládat **rozptyl na ionizovaných příměsích** → pohyblivost klesá (esovitá křivka v log-log) k ~**70–90 cm²/Vs** při $10^{19}$–$10^{20}$ cm⁻³. Díry: ~470 → ~45 cm²/Vs. Empiricky Arorův / Caughey-Thomasův model: $\mu = \mu_{min} + \dfrac{\mu_{max} - \mu_{min}}{1 + (N/N_{ref})^\alpha}$.

Vlivy se skládají podle **Matthiessenova pravidla** $\dfrac1\mu = \sum_i\dfrac1{\mu_i}$. S teplotou: rozptyl na příměsích $\mu_I \sim T^{3/2}/N_i$ (nízké $T$), na fononech $\mu_L \sim T^{-3/2}$ (vysoké $T$) → pohyblivost má maximum.

*Zdroj vzorců: [P09, s. 47 – Arorův model](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=47); [P09, s. 44 – Matthiessenovo pravidlo](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=44); [P09, s. 46 – vliv teploty](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=46)*

## Otázka 70: Na čem závisí rychlost fononové rekombinace elektronů v polovodiči typu N

**📖 Slidy:** [P10, s. 12 – rychlost SRH](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12) · [P10, s. 13 – slabá injekce v typu N](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13)

> **⚡ Rychlá odpověď**
>
> Limituje ji záchyt **minoritních děr**, protože centra jsou elektrony téměř stále obsazená:
> $$R = \frac{\Delta p}{\tau_p},\qquad \tau_p = \frac{1}{\sigma_pv_{th}N_t}$$
> Závisí na $\Delta p$, koncentraci center $N_t$, záchytném průřezu pro díry $\sigma_p$, tepelné rychlosti $v_{th}$ a energetické poloze centra.

**📝 Vysvětlení**

V N-typu jsou elektrony **majoritní** – rekombinační centra jsou jimi téměř stále obsazená, takže rychlost SRH rekombinace je limitována **záchytem minoritních děr**:
$$R = \frac{\Delta p}{\tau_p},\qquad \tau_p = \frac{1}{\sigma_p\,v_{th}\,N_t}$$
Závisí na **koncentraci center $N_t$**, **záchytném průřezu pro díry $\sigma_p$**, **tepelné rychlosti** (teplotě), **nadbytečné koncentraci minoritních děr $\Delta p$** (= nadbytečných elektronů) a **energetické poloze $E_t$** centra. Na koncentraci majoritních elektronů při slabé injekci prakticky nezávisí.

*Zdroj vzorců: [P10, s. 13](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13); [P10, s. 12 – obecný vztah](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)*

## Otázka 71: Čím se liší nedegenerovaný a degenerovaný polovodič

**📖 Slidy:** [P08, s. 10 – nedegenerovaný](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10) · [P08, s. 20 – degenerovaný](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20)

> **⚡ Rychlá odpověď**
>
> - **Nedegenerovaný:** $E_F$ leží v zakázaném pásu dál než ~$3k_BT$ od okrajů pásů; stačí Maxwellova-Boltzmannova statistika, platí $np = n_i^2$.
> - **Degenerovaný:** silná dotace (~$10^{19}$ cm⁻³), $E_F$ je u okraje pásu nebo přímo v pásu; nutná Fermiho-Diracova statistika, chová se skoro jako kov.

**📝 Vysvětlení**

- **Nedegenerovaný:** $E_F$ leží v zakázaném pásu dál než ~$3k_BT$ od okrajů pásů (střední dotace) → lze použít **Maxwell-Boltzmannovu** statistiku, $n = N_c e^{-(E_c - E_F)/kT}$, platí $np = n_i^2$.  
- **Degenerovaný:** velmi silná dotace (~$10^{19}$ cm⁻³ a víc) → $E_F$ je blízko okraje pásu nebo **přímo v pásu** → nutno použít **Fermiho-Diracovu** statistiku (Fermiho integrál $F_{1/2}$); polovodič se chová skoro jako kov, příměsové hladiny splývají v pás, zužuje se $E_g$ (bandgap narrowing).

*Zdroj: [P08, s. 11 – nedegenerovaný](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11); [P08, s. 19 – součin $np$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19); [P08, s. 20 – degenerovaný](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20)*

## Otázka 72: Nakreslete průběh závislosti rychlosti elektronů v GaAs na intenzitě el. pole

**📖 Slidy:** [P09, s. 52 – GaAs](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52)

> **⚡ Rychlá odpověď**
>
> Lineární růst $v = \mu E$, **maximum ~$2\times10^7$ cm/s** při ~3–4 kV/cm, pak **pokles** a saturace na ~$1\times10^7$ cm/s. Pokles způsobí přechod elektronů z doliny $\Gamma$ do bočních dolin $L$ s velkou efektivní hmotností (Gunnův jev).
>
> ![](magistr/B2M34EPL/img/slide-2026-rychlost-GaAs.png)
>
> *Zdroj: [P09, s. 52](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52)*

**📝 Vysvětlení**

Při malém poli lineární nárůst $v = \mu E$ (velká pohyblivost, ~8500 cm²/Vs). Rychlost dosáhne **maxima ~$2\times10^7$ cm/s** při ~3–4 kV/cm, pak **klesá** (oblast **záporné diferenciální pohyblivosti**) a saturuje na ~$1\times10^7$ cm/s. Důvod: elektrony získají energii a přejdou z úzké doliny $\Gamma$ (malá $m^*$) do bočních dolin $L$ s velkou $m^*$ a malou pohyblivostí (**přenos mezi dolinami**, Gunnův jev). Si pro srovnání roste monotónně do saturace ~$10^7$ cm/s.

*Zdroj: [P09, s. 52 – pokles rychlosti](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52); [P09, s. 51 – saturace](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=51)*

## Otázka 73: Jaké jsou mechanizmy polarizace dielektrika

**📖 Slidy:** [P11, s. 13 – atomová](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=13) · [P11, s. 15 – iontová](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=15) · [P11, s. 17 – orientační](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=17)

> **⚡ Rychlá odpověď**
>
> - **Elektronová (atomová):** posun elektronového obalu vůči jádru.
> - **Iontová:** vzájemný posun kationtů a aniontů.
> - **Orientační (dipólová):** natáčení permanentních dipólů do směru pole; závisí na teplotě, $\alpha_o = \dfrac{p_0^2}{3k_BT}$.

**📝 Vysvětlení**

**1) Posuvná polarizace**
- **Elektronová (atomová)** – deformace elektronového obalu vůči jádru, v polárních i nepolárních látkách, nejrychlejší (do ~$10^{15}$ Hz, UV). $\alpha_e = 4\pi\varepsilon_0R^3$ – roste s 3. mocninou poloměru atomu.
- **Iontová** – vzájemný posun kationtů a aniontů (iontové krystaly, do ~$10^{13}$ Hz, IR), na teplotě nezávisí. $\alpha_i = \dfrac{e^2}{\omega_0^2}\left(\dfrac1m + \dfrac1M\right)$.

**2) Orientační (dipólová) polarizace** – natáčení permanentních dipólů do směru pole (polární látky, H₂O, HCl), pomalejší než iontová, **silně závislá na teplotě**: $\alpha_o = \dfrac{p_0^2}{3k_BT}$.

Celkem (Langevinova–Debyeova rovnice): $\alpha = \alpha_e + \alpha_i + \alpha_o$, $P = P_e + P_i + P_o$.

*Nad rámec přednášky:* prostorová (mezivrstvová, Maxwell-Wagnerova) – hromadění náboje na rozhraních a poruchách, jen nízké frekvence.

![](magistr/B2M34EPL/img/slide-2026-mechanizmy-polarizace.png)

*Zdroj: [P11, s. 12](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12)*

*Zdroj vzorců: [P11, s. 14 – $\alpha_e$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=14); [P11, s. 16 – $\alpha_i$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16); [P11, s. 19 – $\alpha_o$ a součet](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=19)*

## Otázka 74: Jak závisí polarizace na frekvenci vnějšího elektrického pole

**📖 Slidy:** [P11, s. 20 – frekvenční závislost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20)

> **⚡ Rychlá odpověď**
>
> S rostoucí frekvencí **schodovitě klesá**, protože mechanismy postupně přestávají stíhat sledovat pole: nejdřív orientační (MHz–GHz), pak iontová (IR, ~$10^{13}$ Hz), nakonec elektronová (UV, ~$10^{15}$ Hz).

**📝 Vysvětlení**

S rostoucí frekvencí jednotlivé mechanismy **přestávají stíhat** sledovat pole a „vypadávají“ → $\varepsilon_r(\omega)$ klesá **schodovitě**: nejprve prostorová (Hz–kHz), pak orientační (relaxační průběh v MHz–GHz, Debyeův model, maximum ztrát $\varepsilon''$), pak iontová (rezonance v IR, ~$10^{13}$ Hz), nakonec elektronová (rezonance v UV, ~$10^{15}$ Hz). Nad UV zůstává $\varepsilon_r \to 1$. U relaxačních mechanismů je pokles plynulý s maximem ztrát, u rezonančních (iontová, elektronová) je rezonanční „zákmit“.

![](magistr/B2M34EPL/img/slide-2026-polarizace-frekvence.png)

*Zdroj: [P11, s. 20](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20)*

*Zdroj: [P11, s. 20](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20); [P11, s. 16 – mez iontové polarizace](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16) (ostatní frekvence doplněny)*

## Otázka 75: Nakreslete hysterezní křivku feroelektrika, vyznačte významné hodnoty

**📖 Slidy:** [P11, s. 30 – hysterezní smyčka](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30)

> **⚡ Rychlá odpověď**
>
> Smyčka $P(E)$ pod Curieovou teplotou. Vyznačíme:
> - **$P_s$** – saturační polarizace,
> - **$P_r$** – remanentní polarizace (při $E = 0$),
> - **$E_c$** – koercitivní pole (při $P = 0$),
> - panenskou křivku z počátku.
>
> <!-- pdf:obrHystereze -->
>
> ![](magistr/B2M34EPL/img/tikz-hystereze.svg)
>
> <!-- /pdf -->
>
> *Překresleno podle: [P11, s. 30](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30)*

**📝 Vysvětlení**

Závislost polarizace $P$ na intenzitě pole $E$ je **hysterezní smyčka** (pod Curieovou teplotou). Významné hodnoty:
- **$P_s$ – saturační polarizace** (všechny dipóly orientovány stejným směrem; přesně se odečítá extrapolací nasyceného úseku na $E = 0$ = spontánní polarizace),
- **$P_r$ – remanentní polarizace** (při $E = 0$ po předchozí polarizaci),
- **$E_c$ – koercitivní pole** (pole potřebné ke zrušení polarizace, $P = 0$).
Při prvním zapnutí pole vychází z počátku **panenská křivka**. Plocha smyčky = ztráty na cyklus. Nad $T_C$ zaniká (paraelektrikum). Příklady: BaTiO₃, PZT.

*Zdroj: [P11, s. 30 – smyčka](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30); [P11, s. 25 – domény](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=25); [P11, s. 26 – Curieova teplota](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=26); panenská křivka doplněna*

## Otázka 76: Popište piezoelektrický jev

**📖 Slidy:** [P11, s. 32 – jev](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32) · [P11, s. 33 – koeficienty](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=33)

> **⚡ Rychlá odpověď**
>
> - **Přímý jev:** mechanické namáhání krystalu vytvoří polarizaci, a tím náboj na plochách: $P = d\cdot\sigma$.
> - **Nepřímý jev:** přiložené elektrické pole krystal deformuje.
>
> Podmínkou je krystal **bez středu symetrie** (křemen, PZT, BaTiO₃).

**📝 Vysvětlení**

**Přímý jev:** mechanické namáhání (tlak, tah) krystalu bez středu symetrie → posun iontů → změna polarizace → na plochách vzniká **elektrický náboj/napětí**: $P = d\cdot\sigma$ ($d$ = piezoelektrický koeficient).
**Nepřímý (obrácený) jev:** přiložené elektrické pole → **mechanická deformace** krystalu.
Podmínka: krystal **bez středu souměrnosti** (20 z 32 bodových grup). Materiály: křemen (SiO₂), PZT, BaTiO₃, ZnO, AlN. Každé feroelektrikum je piezoelektrické, ne naopak. Využití: senzory tlaku a zrychlení, krystalové oscilátory, ultrazvuk, aktuátory, SAW filtry.

Obecně $P_i = \sum_{j=1}^{6} d_{ij}X_j$ ($j$ = 1–3 tah/tlak, 4–6 smyk); u tetragonálních krystalů (4mm) jsou nezávislé jen $d_{31}, d_{33}, d_{15}$. Nezaměňovat s **elektrostrikcí** – ta je ve všech dielektrikách a směr deformace **nezávisí na polaritě** napětí.

*Zdroj: [P11, s. 32 – jev](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32); [P11, s. 33 – vzorec](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=33); [P11, s. 34 – koeficienty](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=34); [P11, s. 24 – elektrostrikce](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=24)*

## Otázka 77: Jaké jsou mechanizmy průrazu dielektrika

**📖 Slidy:** [P11, s. 43 – mechanizmy](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43) · [P11, s. 45 – srovnání](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=45)

> **⚡ Rychlá odpověď**
>
> - **Tepelný:** ztráty zahřívají materiál, roste vodivost i ztráty.
> - **Lavinový (elektrický):** nárazová ionizace urychlenými elektrony.
> - **Výbojový:** částečné výboje v dutinách erodují materiál.
> - **Elektrolytický:** pohyb iontů a vlhkost vytvoří vodivé cesty.
> - **Elektromechanický:** přitažlivá síla elektrod izolant stlačí.

**📝 Vysvětlení**

Při velmi vysoké intenzitě pole se dielektrikum stane vodivým:
- **Tepelný** – ztráty zahřívají materiál → roste vodivost (iontová) → ještě víc tepla (kladná zpětná vazba).
- **Lavinový (elektrický)** – urychlené elektrony nárazovou ionizací uvolní další elektrony → lavina.
- **Výbojový** – částečné výboje v dutinách/pórech postupně erodují materiál („stromečky“).
- **Elektrolytický (elektrochemický)** – pohybem iontů a vlivem vlhkosti se postupně tvoří vodivé cesty.
- **Elektromechanický** – elektrostatická přitažlivá síla mezi elektrodami mechanicky stlačí a ztenčí měkčí izolant.

Podle doby namáhání: lavinový, elektromechanický a tepelný jsou rychlé (ns–ms, vysoká pole), výbojový a elektrolytický pomalé (až roky, nižší pole).

Elektrická pevnost závisí na homogenitě, geometrii, typu namáhání (DC/AC/puls) a okolí (vlhkost, teplota).

![](magistr/B2M34EPL/img/slide-2026-prurazy.png)

*Zdroj: [P11, s. 45](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=45)*

*Zdroj: [P11, s. 43 – mechanizmy](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43); [P11, s. 45 – doba namáhání](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=45); [P11, s. 42 – elektrická pevnost](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=42)*

## Otázka 78: Jaký je vztah mezi elektrickou a tepelnou vodivostí kovů

**📖 Slidy:** [P12, s. 6 – odvození](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=6) · [P12, s. 7 – Lorenzovo číslo](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=7)

> **⚡ Rychlá odpověď**
>
> **Wiedemannův-Franzův zákon:** náboj i teplo přenášejí volné elektrony, proto
> $$\frac{\kappa}{\sigma} = L\,T,\qquad L = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2 \approx 2{,}45\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}$$

**📝 Vysvětlení**

**Wiedemannův-Franzův zákon:** v kovech přenášejí náboj i teplo hlavně **volné elektrony**, proto je poměr tepelné (elektronové) a elektrické vodivosti úměrný teplotě:
$$\frac{\kappa}{\sigma} = L\,T,\qquad L = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2 \approx 2{,}45\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}$$
($L$ = Lorenzovo číslo). Dobré elektrické vodiče jsou i dobré tepelné vodiče (Ag, Cu).

*Zdroj vzorců: [P12, s. 5 – zákon](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5); [P12, s. 6 – odvození $L$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=6)*

## Otázka 79: Popište Harissonovu konstrukci Fermiho ploch kovů

**📖 Slidy:** [P12, s. 14 – Harrisonova konstrukce](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14) · [P12, s. 13 – zóny](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=13)

> **⚡ Rychlá odpověď**
>
> 1. Kolem **každého bodu reciproké mřížky** opíšeme Fermiho kouli o poloměru $k_F = (3\pi^2n)^{1/3}$.
> 2. Body ležící uvnitř alespoň $n$ koulí patří do **$n$-té Brillouinovy zóny** (obsazené stavy v $n$-tém pásu).
> 3. Části ploch přeneseme o vektory $\vec G$ do 1. zóny.

**📝 Vysvětlení**

Konstrukce Fermiho ploch v **modelu téměř volných elektronů**: kolem **každého bodu reciproké mřížky** se opíše **Fermiho koule** o poloměru $k_F$ (daném koncentrací valenčních elektronů, $k_F = (3\pi^2n)^{1/3}$). Bod $\vec k$, který leží **uvnitř alespoň $n$ koulí, patří do $n$-té Brillouinovy zóny** (je obsazen v $n$-tém pásu). Části ploch v jednotlivých zónách se pak posunutím o vektory $\vec G$ přenesou do 1. BZ (redukované schéma). Vznikají tak „kapsy“ elektronů a děr.

![](magistr/B2M34EPL/img/slide-harrison.png)

*Zdroj: [P12, s. 14](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14)*

*Zdroj: [P12, s. 14 – konstrukce](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14); [P12, s. 13 – zóny](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=13); $k_F$ mimo přednášky (Kittel, volný elektronový plyn)*

## Otázka 80: Naznačte odvození Langevinova vztahu pro diamagnetickou susceptibilitu

**📖 Slidy:** [P12, s. 27 – Langevinův vztah](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)

> **⚡ Rychlá odpověď**
>
> 1. Pole $B$ vyvolá Larmorovu precesi elektronů, $\omega_L = \dfrac{eB}{2m}$.
> 2. $Z$ elektronů vytvoří proud $I = -Ze\dfrac{\omega_L}{2\pi}$ a moment $\mu = I\pi\langle\rho^2\rangle$, kde $\langle\rho^2\rangle = \tfrac23\langle r^2\rangle$.
> 3. Pro $N$ atomů v objemu:
>
> $$\chi = \frac{\mu_0N\mu}{B} = -\frac{\mu_0NZe^2}{6m}\langle r^2\rangle$$

**📝 Vysvětlení**

V magnetickém poli $B$ konají elektrony atomu **Larmorovu precesi** s $\omega_L = \dfrac{eB}{2m}$. $Z$ elektronů tak vytváří proud $I = -Ze\dfrac{\omega_L}{2\pi} = -\dfrac{Ze^2B}{4\pi m}$.
Magnetický moment proudové smyčky $\mu = I\cdot\pi\langle\rho^2\rangle = -\dfrac{Ze^2B}{4m}\langle\rho^2\rangle$, kde $\langle\rho^2\rangle = \langle x^2 + y^2\rangle = \tfrac23\langle r^2\rangle$ (sférická symetrie).
Pro $N$ atomů v objemu: $$\chi = \frac{\mu_0 N\mu}{B} = -\frac{\mu_0 N Z e^2}{6m}\langle r^2\rangle$$
**Záporná**, malá (~$10^{-6}$) a **nezávislá na teplotě** – indukovaný moment působí proti poli (Lenzovo pravidlo).

*Zdroj vzorců: [P12, s. 27](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27) (na slidu chybí minus u výsledku a zlomek 2/3 je obráceně)*

## Otázka 81: Uveďte Curieův zákon pro susceptibilitu paramagnetik

**📖 Slidy:** [P12, s. 40 – Curieův zákon](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=40)

> **⚡ Rychlá odpověď**
>
> $$\chi = \frac{C}{T}$$
> Susceptibilita paramagnetik je kladná a **nepřímo úměrná teplotě**, protože tepelný pohyb ruší natočení magnetických momentů do směru pole.

**📝 Vysvětlení**

$$\chi = \frac{C}{T},\qquad C = \frac{\mu_0 N\mu_{eff}^2}{3k_B},\quad \mu_{eff} = g_J\sqrt{J(J+1)}\,\mu_B$$
Susceptibilita paramagnetika je **kladná** a **nepřímo úměrná teplotě** – tepelný pohyb ruší uspořádání permanentních magnetických momentů do směru pole. (Pro feromagnetika nad $T_C$: **Curieův-Weissův** zákon $\chi = C/(T - T_C)$.)

*Zdroj vzorce: [P12, s. 40](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=40) (tam molární susceptibilita bez $\mu_0$, zde objemová v SI)*

## Otázka 82: Uveďte mechanismy výměnné interakce u feromagnetických látek

**📖 Slidy:** [P12, s. 49 – přímá](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=49) · [P12, s. 50 – supervýměna](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=50) · [P12, s. 51 – vodivostními elektrony](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=51)

> **⚡ Rychlá odpověď**
>
> - **Přímá výměna:** přímý překryv vlnových funkcí sousedních atomů.
> - **Supervýměna:** přes nemagnetický aniont (O²⁻).
> - **RKKY:** přes vodivostní elektrony, dalekodosahová, osciluje se vzdáleností.

**📝 Vysvětlení**

Výměnná interakce je kvantový jev (Pauliho princip + Coulomb), Heisenbergův hamiltonián $\hat H = -2\sum J_{ij}\hat S_i\cdot\hat S_j$ ($J > 0$ feromagnetické, $J < 0$ antiferomagnetické uspořádání):  
- **Přímá výměna** – přímý překryv vlnových funkcí sousedních atomů, krátkodosahová (3d kovy Fe, Co, Ni).  
- **Nepřímá – supervýměna (superexchange)** – zprostředkovaná nemagnetickým aniontem (O²⁻) mezi magnetickými ionty (oxidy, ferity; často antiferomagnetická).  
- **Nepřímá – RKKY** – zprostředkovaná **vodivostními elektrony**, dalekodosahová, oscilující se vzdáleností (vzácné zeminy 4f).  
(+ dvojná výměna – double exchange v manganitech.)

*Zdroj: [P12, s. 48 – hamiltonián](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=48); [P12, s. 49 – přímá](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=49); [P12, s. 50 – supervýměna](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=50); [P12, s. 51 – RKKY](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=51)*

## Otázka 83: Jaké typy rozhraní mezi doménami se vyskytují ve feromagnetických materiálech

**📖 Slidy:** [P12, s. 56 – Blochova a Néelova stěna](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56)

> **⚡ Rychlá odpověď**
>
> - **Blochova stěna:** magnetizace se stáčí v rovině stěny; objemové materiály.
> - **Néelova stěna:** magnetizace se stáčí v rovině kolmé ke stěně; tenké vrstvy.

**📝 Vysvětlení**

Doménová stěna = přechodová oblast, ve které se směr magnetizace postupně stáčí (~stovky atomových vzdáleností; kompromis mezi výměnnou a anizotropní energií).  
- **Blochova stěna** – magnetizace se stáčí **v rovině stěny** (rotuje kolem normály stěny) → nevznikají magnetické póly na stěně; typická pro objemové materiály.  
- **Néelova stěna** – magnetizace se stáčí **v rovině kolmé ke stěně** (v rovině vzorku); výhodná v **tenkých vrstvách**.  
Podle úhlu mezi doménami: 180° a 90° stěny.

![](magistr/B2M34EPL/img/slide-domenove-steny.png)

*Zdroj: [P12, s. 56](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56)*

*Zdroj: [P12, s. 56](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56)*

## Otázka 84: Uveďte základní charakteristiky supravodivého stavu

**📖 Slidy:** [P13, s. 3 – nulový odpor](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=3) · [P13, s. 12 – ideální diamagnetismus](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=12)

> **⚡ Rychlá odpověď**
>
> Pod kritickou teplotou $T_c$:
> - **nulový elektrický odpor**,
> - **ideální diamagnetismus** (Meissnerův jev, $\chi = -1$): pole je vytlačeno z objemu,
> - Cooperovy páry a zakázaný pás $2\Delta$, kvantování magnetického toku $\Phi_0 = h/2e$.

**📝 Vysvětlení**

Pod **kritickou teplotou $T_c$**:  
- **Ideální vodivost** – nulový stejnosměrný elektrický odpor (perzistentní proudy).  
- **Ideální diamagnetismus – Meissnerův-Ochsenfeldův jev** – vnější magnetické pole je vytlačeno z objemu ($\chi = -1$), nezávisle na historii (odlišnost od pouhého ideálního vodiče); pole proniká jen do hloubky $\lambda_L$ (Londonova hloubka vniku).  
- Existence **zakázaného pásu $2\Delta$** v energetickém spektru a **Cooperových párů** (BCS), **kvantování magnetického toku** $\Phi_0 = h/2e$, Josephsonovy jevy, skok měrného tepla v $T_c$.

*Zdroj: [P13, s. 1 – přehled](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=1); [P13, s. 3 – nulový odpor](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=3); [P13, s. 13 – $\chi = -1$, hloubka vniku](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=13); [P13, s. 54 – pás $2\Delta$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=54); [P13, s. 40 – kvantum toku](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=40)*

## Otázka 85: Na jakých veličinách závisí existence supravodivého stavu konkrétního materiálu

**📖 Slidy:** [P13, s. 16 – kritické parametry](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16) · [P13, s. 17 – kritický povrch](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=17)

> **⚡ Rychlá odpověď**
>
> Na třech veličinách, žádná nesmí překročit kritickou hodnotu:
> - **teplota** $T < T_c$
> - **magnetické pole** $B < B_c(T) = B_c(0)\left[1 - (T/T_c)^2\right]$
> - **proudová hustota** $J < J_c$

**📝 Vysvětlení**

Supravodivý stav existuje jen uvnitř oblasti ohraničené třemi **kritickými parametry** (kritická plocha v prostoru $T$–$B$–$J$):  
- **teplota** $T < T_c$,  
- **magnetické pole** $B < B_c(T)$, přibližně $B_c(T) = B_c(0)\left[1 - (T/T_c)^2\right]$,  
- **proudová hustota** $J < J_c$.  
Po překročení kterékoli z nich přejde materiál do normálního stavu. (Ovlivňuje to i tlak, složení, izotop – izotopový jev $T_c \sim M^{-1/2}$.)

*Zdroj: [P13, s. 16 – kritické parametry](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16); [P13, s. 22 – křivka $H_c(T)$](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=22); [P13, s. 38 – izotopový jev](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=38); vzorec pro $B_c(T)$ mimo přednášky (Kittel)*

## Otázka 86: Porovnejte supravodiče 1. a 2. druhu

**📖 Slidy:** [P13, s. 21 – srovnání](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21) · [P13, s. 8 – I. typ](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8) · [P13, s. 18 – II. typ](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=18)

> **⚡ Rychlá odpověď**
>
> - **1. druhu:** většina čistých kovů (Hg, Pb, Al); jedno, nízké kritické pole $H_c$. Pod ním dokonalý diamagnetismus, nad ním skokem normální stav.
> - **2. druhu:** slitiny a sloučeniny (NbTi, Nb₃Sn, YBCO); dvě kritická pole. Mezi $H_{c1}$ a $H_{c2}$ je **smíšený stav**, pole proniká v kvantovaných vírech. Vysoké $H_{c2}$, vhodné pro magnety.

**📝 Vysvětlení**

- **1. druhu:** většina čistých kovů (Hg, Pb, Sn, Al…), nízká $T_c$ a nízké kritické pole $H_c$. **Dokonalý diamagnetismus** až do $H_c$, pak skokem přechod do normálního stavu. Proud teče jen v povrchové vrstvě. Prakticky nevyužitelné.
- **2. druhu:** slitiny a sloučeniny, z čistých kovů Nb a V (NbTi, Nb₃Sn, YBCO – vysokoteplotní). Dvě kritická pole: pod $H_{c1}$ Meissnerův stav, mezi $H_{c1}$ a $H_{c2}$ **smíšený (vírový) stav** – pole proniká v kvantovaných **vírech** (Abrikosovova mříž, tok $\Phi_0$), nad $H_{c2}$ normální stav. $H_{c2}$ může být velmi vysoké → **supravodivé magnety** (MRI, LHC). Rozlišení podle Ginzburgova-Landauova parametru $\kappa = \lambda/\xi$ ($< 1/\sqrt2$ → 1. druh).

![](magistr/B2M34EPL/img/slide-supravodice-I-II.png)

*Zdroj: [P13, s. 21](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21)*

*Zdroj: [P13, s. 21 – srovnání](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21); [P13, s. 8 – I. typ](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8); [P13, s. 18 – II. typ](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=18); [P13, s. 19 – smíšený stav](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=19); [P13, s. 23 – hodnoty](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23)*

## Otázka 87: Popište stejnosměrný a střídavý Josephsonův jev

**📖 Slidy:** [P13, s. 55 – stejnosměrný](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55) · [P13, s. 56 – střídavý](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)

> **⚡ Rychlá odpověď**
>
> Cooperovy páry tunelují tenkou bariérou mezi dvěma supravodiči.
> - **Stejnosměrný:** bez napětí teče supravodivý proud $I = I_c\sin\varphi$.
> - **Střídavý:** při konstantním napětí $V$ proud osciluje s frekvencí $f = \dfrac{2eV}{h}$ (483,6 GHz/mV).

**📝 Vysvětlení**

Josephsonův přechod: dva supravodiče oddělené tenkou bariérou (izolant ~1 nm). **Cooperovy páry tunelují** a vlnové funkce na obou stranách jsou korelované (fázový rozdíl $\varphi$).  
- **Stejnosměrný jev:** **bez přiloženého napětí** teče supravodivý proud $I = I_c\sin\varphi$ až do kritického proudu $I_c$.  
- **Střídavý jev:** při **konstantním napětí $V$** se fáze mění $\dfrac{d\varphi}{dt} = \dfrac{2eV}{\hbar}$ → proud **osciluje** s frekvencí $f = \dfrac{2eV}{h} \approx 483{,}6$ GHz/mV (vyzařování).  
Využití: SQUID (měření velmi slabých mag. polí), napěťový etalon, supravodivé qubity.

![](magistr/B2M34EPL/img/slide-josephson-dc.png)

*Zdroj: [P13, s. 55](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55)*

*Zdroj vzorců: [P13, s. 55 – stejnosměrný](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55); [P13, s. 56 – střídavý](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56) (na slidu má být 483,5 MHz při 1 µV, ne 1 mV)*
