# 14 Výpočtové příklady (AI)

> [!important] Co je to
>
> Zadání vymyslela AI podle témat přednášek, **nejde o úlohy z testu**. Všechny výsledky jsou přepočítané skriptem. Doporučené pořadí: 1, 3, 7, 8, 9, 11, 13. Vzorce viz [tahák](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Ftahak.md).

## 1. Teplota čipu a chladič (k přednášce 11)

> **Znění:** Stabilizátor v TO220 ztrácí 5 W, okolí má 40 °C, čip smí mít nejvýš 125 °C. Tepelný odpor čip–pouzdro je 1 K/W, pasta 0,1 K/W. Jaký chladič?

> **⚡ Rychlá odpověď**
>
> 1. Chladič smí mít nejvýš **15,9 K/W** *[vlastní výpočet podle* [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)*]*
> 2. Bez chladiče by čip měl **290 °C**, chladič je nutný *[vlastní výpočet podle* [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*
> 3. S chladičem 10 K/W má čip **95,5 °C** *[vlastní výpočet podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)*]*

![Tepelný model s chladičem](magistr/B2M34ZETA/img/tepelny_model.png)

*Obrázek překreslen podle* [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37)

**📝 Vysvětlení**

Teplo teče z čipu do okolí přes tři tepelné odpory za sebou: čip–pouzdro, pastu a chladič. Jejich oteplení se sčítají [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37).

**Veličiny**

- $P$ = 5 W, ztrátový výkon
- $\vartheta_a$ = 40 °C, teplota okolí
- $\vartheta_{j,max}$ = 125 °C, největší dovolená teplota čipu
- $R_{jc}$ = 1 K/W, čip–pouzdro
- $R_{cs}$ = 0,1 K/W, pouzdro–chladič (pasta)
- $R_{sa}$ [K/W], chladič–okolí, hledáme

**1. Největší celkový tepelný odpor**

Dovolené oteplení vydělím výkonem [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{celk}=\frac{\vartheta_{j,max}-\vartheta_a}{P}\\[6pt] R_{celk}=\frac{(125-40)\ \text{K}}{5\ \text{W}}=\mathbf{17\ K/W}\end{gathered}$$

*[vlastní výpočet]*

**2. Tepelný odpor chladiče**

Od celku odečtu pouzdro a pastu, zbytek smí mít chladič [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{sa}\le R_{celk}-R_{jc}-R_{cs}\\[6pt] R_{sa}\le(17-1-0{,}1)\ \text{K/W}=\mathbf{15{,}9\ K/W}\end{gathered}$$

*[vlastní výpočet]*

**3. Kontrola bez chladiče**

TO220 má do okolí asi 50 K/W [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35):

$$\begin{gathered}\vartheta_j=\vartheta_a+P\,R_{THja}\\[6pt] \vartheta_j=40+5\cdot50=\mathbf{290\ °C}\end{gathered}$$

Čip by se zničil, chladič je nutný *[vlastní výpočet]*.

**4. Teplota s rezervou**

Vezmu lepší chladič, 10 K/W. Celkem je to 1 + 0,1 + 10 = 11,1 K/W [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37):

$$\begin{gathered}\vartheta_j=\vartheta_a+P\,(R_{jc}+R_{cs}+R_{sa})\\[6pt] \vartheta_j=40+5\cdot11{,}1=\mathbf{95{,}5\ °C}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 35]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=35), [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 37]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=37), [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)

## 2. LDO v SOT223

> **Znění:** LDO dělá z 5 V napětí 3,3 V při 0,5 A. Okolí má 50 °C, pouzdro SOT223 má $R_{THja}$ = 100 K/W, čip smí mít nejvýš 125 °C. Vyhoví? Jaký je největší proud?

> **⚡ Rychlá odpověď**
>
> 1. Ztrátový výkon: **0,85 W** *[vlastní výpočet podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*
> 2. Teplota čipu: **135 °C**, nevyhoví *[vlastní výpočet podle* [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*
> 3. Největší proud: **0,44 A** *[vlastní výpočet podle* [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36)*]*

**📝 Vysvětlení**

Na lineárním stabilizátoru zůstane rozdíl napětí a teče jím celý výstupní proud [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49).

**Veličiny**

- $U_1$ = 5 V, $U_2$ = 3,3 V, vstupní a výstupní napětí
- $I$ = 0,5 A, výstupní proud; $\vartheta_a$ = 50 °C, teplota okolí
- $R_{THja}$ = 100 K/W, tepelný odpor čip–okolí; $P$ [W], ztrátový výkon

**1. Ztrátový výkon**

Úbytek napětí krát proud *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*:

$$\begin{gathered}P=(U_1-U_2)\,I\\[6pt] P=(5-3{,}3)\ \text{V}\cdot0{,}5\ \text{A}=\mathbf{0{,}85\ W}\end{gathered}$$

*[vlastní výpočet]*

**2. Teplota čipu**

K teplotě okolí přičtu oteplení [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\begin{gathered}\vartheta_j=\vartheta_a+P\,R_{THja}\\[6pt] \vartheta_j=50+0{,}85\cdot100=\mathbf{135\ °C}\end{gathered}$$

Mez je 125 °C, nevyhoví *[vlastní výpočet]*.

**3. Největší dovolený výkon**

Ze stejného vztahu vyjádřím výkon [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36):

$$\begin{gathered}P_{max}=\frac{\vartheta_{j,max}-\vartheta_a}{R_{THja}}\\[6pt] P_{max}=\frac{(125-50)\ \text{K}}{100\ \text{K/W}}=\mathbf{0{,}75\ W}\end{gathered}$$

*[vlastní výpočet]*

**4. Největší proud**

Výkon vydělím úbytkem napětí *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*:

$$\begin{gathered}I_{max}=\frac{P_{max}}{U_1-U_2}\\[6pt] I_{max}=\frac{0{,}75\ \text{W}}{1{,}7\ \text{V}}=\mathbf{0{,}44\ A}\end{gathered}$$

*[vlastní výpočet]*

Větší plocha mědi pod pouzdrem tepelný odpor sníží [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49).

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)
- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 36]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=36), [[11, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=49)

## 3. LDO × buck

> **Znění:** Z 12 V potřebuješ 3,3 V a 1 A. Porovnej LDO a buck s účinností 89 %.

> **⚡ Rychlá odpověď**
>
> | | LDO | Buck |
> |---|---|---|
> | Ztráty | **8,7 W** | **0,41 W** |
> | Účinnost | **27,5 %** | 89 % |
> | Vstupní proud | 1 A | **0,31 A** |
>
> LDO potřebuje chladič, buck ne *[vlastní výpočet podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*.

**📝 Vysvětlení**

Vstupní proud LDO se rovná výstupnímu, zbytek napětí se mění v teplo. Buck odebírá ze vstupu menší proud *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*.

**Veličiny**

- $U_1$ = 12 V, $U_2$ = 3,3 V, vstupní a výstupní napětí
- $I_2$ = 1 A, výstupní proud
- $\eta$ [–], účinnost: výstupní výkon ku vstupnímu

**1. Ztráty LDO**

Úbytek napětí krát proud *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*:

$$\begin{gathered}P_{LDO}=(U_1-U_2)\,I_2\\[6pt] P_{LDO}=(12-3{,}3)\ \text{V}\cdot1\ \text{A}=\mathbf{8{,}7\ W}\end{gathered}$$

*[vlastní výpočet]*

**2. Účinnost LDO**

Proud na vstupu a výstupu je stejný, proto se zkrátí *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*:

$$\begin{gathered}\eta=\frac{U_2\,I_2}{U_1\,I_2}=\frac{U_2}{U_1}\\[6pt] \eta=\frac{3{,}3\ \text{V}}{12\ \text{V}}=0{,}275=\mathbf{27{,}5\ \%}\end{gathered}$$

*[vlastní výpočet]*

**3. Výstupní výkon bucku**

Napětí krát proud na zátěži *[vlastní výpočet]*:

$$\begin{gathered}P_2=U_2\,I_2\\[6pt] P_2=3{,}3\ \text{V}\cdot1\ \text{A}=\mathbf{3{,}3\ W}\end{gathered}$$

*[vlastní výpočet]*

**4. Ztráty bucku**

Ztráta je rozdíl vstupního a výstupního výkonu *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*:

$$\begin{gathered}P_{buck}=P_2\left(\frac{1}{\eta}-1\right)\\[6pt] P_{buck}=3{,}3\ \text{W}\cdot\left(\frac{1}{0{,}89}-1\right)=\mathbf{0{,}41\ W}\end{gathered}$$

*[vlastní výpočet]*

**5. Vstupní proud bucku**

Vstupní výkon vydělím vstupním napětím *[vlastní odvození podle* [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)*]*:

$$\begin{gathered}I_1=\frac{P_2}{\eta\,U_1}\\[6pt] I_1=\frac{3{,}3\ \text{W}}{0{,}89\cdot12\ \text{V}}=\mathbf{0{,}31\ A}\end{gathered}$$

*[vlastní výpočet]*

**6. Chladič pro LDO**

Pro 50 °C okolí, 125 °C čip a TO220 s pastou [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42):

$$\begin{gathered}R_{sa}\le\frac{\vartheta_{j,max}-\vartheta_a}{P_{LDO}}-R_{jc}-R_{cs}\\[6pt] R_{sa}\le\frac{75\ \text{K}}{8{,}7\ \text{W}}-1-0{,}1=\mathbf{7{,}5\ K/W}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 49]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49)
- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 42]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=42)

## 4. Impedance spoje

> **Znění:** Microstrip má šířku 0,2 mm, výšku nad plochou 0,125 mm, tloušťku mědi 35 µm a $\varepsilon_r$ = 4,5. Druhý spoj páru je ve vzdálenosti 0,4 mm. Jaká je impedance spoje a páru?

> **⚡ Rychlá odpověď**
>
> 1. Jeden spoj: $Z_0$ = **48 Ω** *[vlastní výpočet podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*]*
> 2. Pár: $Z_{diff}$ = **94 Ω** *[vlastní výpočet podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*]*

![Geometrie microstrip a stripline](magistr/B2M34ZETA/img/geometrie.png)

*Obrázek překreslen podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)

**📝 Vysvětlení**

Impedance závisí jen na poměru rozměrů a na materiálu, proto stačí všechno dosadit v milimetrech [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20).

**Veličiny**

- $w$ = 0,2 mm, šířka spoje
- $h$ = 0,125 mm, výška nad plochou
- $t$ = 0,035 mm, tloušťka mědi
- $s$ = 0,4 mm, mezera mezi spoji páru
- $\varepsilon_r$ = 4,5, relativní permitivita desky

Vztah rozdělím na odmocninu $K$ a zlomek v logaritmu $q$, aby se dal počítat po částech.

**1. Odmocnina s materiálem**

Koeficient 0,475 je ze slidu [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29):

$$\begin{gathered}K=\sqrt{0{,}475\,\varepsilon_r+0{,}67}\\[6pt] K=\sqrt{0{,}475\cdot4{,}5+0{,}67}=\mathbf{1{,}676}\end{gathered}$$

*[vlastní výpočet]*

**2. Zlomek s rozměry**

Z rozměrů spoje [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20):

$$\begin{gathered}q=\frac{4h}{0{,}67\,(0{,}8w+t)}\\[6pt] q=\frac{4\cdot0{,}125}{0{,}67\cdot(0{,}16+0{,}035)}=\mathbf{3{,}83}\end{gathered}$$

*[vlastní výpočet]*

**3. Impedance jednoho spoje**

Obě části spojím [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20):

$$\begin{gathered}Z_0=\frac{60}{K}\,\ln q\\[6pt] Z_0=\frac{60}{1{,}676}\cdot\ln3{,}83=\mathbf{48\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**4. Impedance páru**

Blízký druhý spoj impedanci trochu sníží [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20):

$$\begin{gathered}Z_{diff}=2Z_0\left(1-0{,}48\,e^{-0{,}96\,s/h}\right)\\[6pt] Z_{diff}=2\cdot48\cdot\left(1-0{,}48\,e^{-3{,}07}\right)=\mathbf{94\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

Stripline se šířkou 0,1 mm mezi plochami vzdálenými 0,3 mm a mědí 18 µm má **49,8 Ω** *[vlastní výpočet podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20)*]*.

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=20), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 5. Kdy přizpůsobit

> **Znění:** Hrana trvá 500 ps. Microstrip 50 Ω je dlouhý 10 cm a jsou na něm 4 vstupy po 5 pF. Je nutné přizpůsobení?

> **⚡ Rychlá odpověď**
>
> 1. Bez zátěže je mezní délka **4,5 cm**, spoj 10 cm je nutné přizpůsobit *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)*]*
> 2. Se zátěží klesne mezní délka na **2,7 cm** *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*
> 3. Impedance se zátěží klesne z 50 na **30 Ω** *[vlastní výpočet podle* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*

**📝 Vysvětlení**

Vstupy přidají k vedení kapacitu. Signál se tím zpomalí a impedance klesne [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19).

**Veličiny**

- $t_r$ = 500 ps, doba hrany
- $t_{pd}$ = 56 ps/cm, zpoždění microstripu [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)
- $Z_0$ = 50 Ω, impedance nezatíženého vedení
- $C$ [pF/cm], vlastní kapacita vedení na centimetr
- $C_d$ [pF/cm], kapacita vstupů rozpočtená na centimetr

**1. Mezní délka bez zátěže**

Odraz se musí vrátit dřív, než hrana skončí [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

$$\begin{gathered}L_{max}=\frac{t_r}{2\,t_{pd}}\\[6pt] L_{max}=\frac{500\ \text{ps}}{2\cdot56\ \text{ps/cm}}=\mathbf{4{,}5\ cm}\end{gathered}$$

Spoj má 10 cm, přizpůsobení je nutné *[vlastní výpočet]*.

**2. Vlastní kapacita vedení**

Plyne ze zpoždění a impedance *[vlastní odvození podle* [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19)*]*:

$$\begin{gathered}C=\frac{t_{pd}}{Z_0}\\[6pt] C=\frac{56\ \text{ps/cm}}{50\ \Omega}=\mathbf{1{,}12\ pF/cm}\end{gathered}$$

*[vlastní výpočet]*

**3. Kapacita vstupů na centimetr**

Kapacitu všech vstupů rozdělím po délce [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19):

$$\begin{gathered}C_d=\frac{4\cdot C_{vst}}{l}\\[6pt] C_d=\frac{4\cdot5\ \text{pF}}{10\ \text{cm}}=\mathbf{2\ pF/cm}\end{gathered}$$

*[vlastní výpočet]*

**4. Činitel zpomalení**

Označím ho $k$ [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19):

$$\begin{gathered}k=\sqrt{1+\frac{C_d}{C}}\\[6pt] k=\sqrt{1+\frac{2}{1{,}12}}=\mathbf{1{,}67}\end{gathered}$$

*[vlastní výpočet]*

**5. Zpoždění se zátěží**

Zpoždění se $k$-krát zvětší [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19):

$$\begin{gathered}t'_{pd}=k\,t_{pd}\\[6pt] t'_{pd}=1{,}67\cdot56\ \text{ps/cm}=\mathbf{93\ ps/cm}\end{gathered}$$

*[vlastní výpočet]*

**6. Impedance se zátěží**

Impedance se $k$-krát zmenší [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19):

$$\begin{gathered}Z'_0=\frac{Z_0}{k}\\[6pt] Z'_0=\frac{50\ \Omega}{1{,}67}=\mathbf{30\ \Omega}\end{gathered}$$

Terminace má odpovídat této nižší hodnotě *[vlastní výpočet]*.

**7. Mezní délka se zátěží**

Do vztahu z kroku 1 dám nové zpoždění [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

$$\begin{gathered}L'_{max}=\frac{t_r}{2\,t'_{pd}}\\[6pt] L'_{max}=\frac{500\ \text{ps}}{2\cdot93\ \text{ps/cm}}=\mathbf{2{,}7\ cm}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=19), [[6, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=29)

## 6. Odrazy a terminace

> **Znění:** Budič 3,3 V má výstupní odpor 17 Ω, vedení má 50 Ω a na konci je vstup s velkou impedancí. Jaké napětí je na konci bez terminace? Navrhni sériovou a paralelní terminaci.

> **⚡ Rychlá odpověď**
>
> 1. Bez terminace je na konci **4,93 V**, překmit 49 % *[mimo podklady předmětu]*
> 2. Sériová terminace: **33 Ω** u vysílače, trvalý proud 0 *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*
> 3. Paralelní terminace: **50 Ω** na konci, trvalý proud **66 mA** *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*

![Odrazy na nepřizpůsobeném spoji](magistr/B2M34ZETA/img/odrazy.png)

*Vlastní výpočet průběhu* *[vlastní výpočet]*

**📝 Vysvětlení**

Výstupní odpor budiče a vedení tvoří dělič, do vedení tedy vstoupí jen část napětí. Na otevřeném konci se vlna odrazí celá a napětí se tam zdvojnásobí *[mimo podklady předmětu]*.

**Veličiny**

- $U$ = 3,3 V, napětí budiče
- $R_i$ = 17 Ω, výstupní odpor budiče
- $Z_0$ = 50 Ω, impedance vedení
- $\Gamma_S$ [–], činitel odrazu na straně budiče

**1. Vlna vyslaná do vedení**

Odporový dělič $R_i$ a $Z_0$ *[mimo podklady předmětu]*:

$$\begin{gathered}U_v=U\,\frac{Z_0}{R_i+Z_0}\\[6pt] U_v=3{,}3\ \text{V}\cdot\frac{50}{17+50}=\mathbf{2{,}46\ V}\end{gathered}$$

*[vlastní výpočet]*

**2. Napětí na otevřeném konci**

Vyslaná a odražená vlna se sečtou *[mimo podklady předmětu]*:

$$\begin{gathered}U_k=2\,U_v\\[6pt] U_k=2\cdot2{,}46\ \text{V}=\mathbf{4{,}93\ V}\end{gathered}$$

To je o 49 % víc než 3,3 V *[vlastní výpočet]*.

**3. Odraz zpátky u budiče**

Vlna se vrátí a odrazí se znovu, tentokrát s opačným znaménkem *[mimo podklady předmětu]*:

$$\begin{gathered}\Gamma_S=\frac{R_i-Z_0}{R_i+Z_0}\\[6pt] \Gamma_S=\frac{17-50}{17+50}=\mathbf{-0{,}49}\end{gathered}$$

Napětí na konci proto kmitá: 4,93; 2,50; 3,69; 3,11 V a ustálí se na 3,3 V *[vlastní výpočet]*.

**4. Sériová terminace**

Budič s rezistorem má mít dohromady $Z_0$ [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

$$\begin{gathered}R_S=Z_0-R_i\\[6pt] R_S=50\ \Omega-17\ \Omega=\mathbf{33\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**5. Paralelní terminace**

Rezistor na konci má hodnotu $Z_0$ a teče jím trvalý proud [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18):

$$\begin{gathered}I=\frac{U}{Z_0}\\[6pt] I=\frac{3{,}3\ \text{V}}{50\ \Omega}=\mathbf{66\ mA}\end{gathered}$$

*[vlastní výpočet]*

**Theveninova terminace** 100 Ω na napájení a 100 Ω na GND má paralelně také 50 Ω. Budič dodává jen 33 mA, ale dělič odebírá 16,5 mA i v klidu *[vlastní výpočet podle* [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)*]*.

**Zdroje k otázce**

- [6] ZÁHLAVA, V. *High Speed Digital Design*: [[6, s. 17]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=17), [[6, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P06-high-speed.pdf&page=18)

## 7. Buck

> **Znění:** Navrhni snižující měnič: 12 V → 3,3 V, 2 A, 500 kHz, zvlnění proudu cívkou 30 %. Výstupní kondenzátor 22 µF má ESR 10 mΩ, dioda úbytek 0,45 V.

> **⚡ Rychlá odpověď**
>
> 1. Střída: $D$ = **0,275** [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
> 2. Cívka: $L$ = **8,0 µH**, zvolím 10 µH *[vlastní výpočet podle* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*
> 3. Špička proudu cívkou: $I_{L,max}$ = **2,24 A**, zvolím cívku se saturací aspoň 3 A *[vlastní výpočet podle* [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*

![Zapojení bucku a vypočtený proud cívkou](magistr/B2M34ZETA/img/buck_priklad.png)

*Zapojení překresleno podle* [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)*, průběh proudu* *[vlastní výpočet]*

**📝 Vysvětlení**

Když je spínač S sepnutý, je na cívce napětí $U_1-U_2$ a proud roste. Po rozepnutí je na ní $-U_2$, proud klesá a teče přes diodu D1 [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4).

**Veličiny**

- $U_1$ = 12 V, vstupní napětí
- $U_2$ = 3,3 V, výstupní napětí
- $I_2$ = 2 A, výstupní proud
- $f$ = 500 kHz, spínací kmitočet
- $D$ [–], střída: část periody, kdy je S sepnutý [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2)
- $\Delta I$ [A], zvlnění proudu cívkou od minima do maxima [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2)
- $L$ [H], indukčnost cívky

**1. Střída D**

Výstupní napětí je průměr napětí v uzlu SW, proto [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2):

$$\begin{gathered}D=\frac{U_2}{U_1}\\[6pt] D=\frac{3{,}3\ \text{V}}{12\ \text{V}}=\mathbf{0{,}275}\end{gathered}$$

*[vlastní výpočet]*

**2. Dovolené zvlnění proudu ΔI**

Zvlnění se volí jako část výstupního proudu, tady 30 % [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3):

$$\begin{gathered}\Delta I=0{,}3\,I_2\\[6pt] \Delta I=0{,}3\cdot2\ \text{A}=\mathbf{0{,}6\ A}\end{gathered}$$

*[vlastní výpočet]*

**3. Indukčnost L**

Čím větší cívka, tím pomaleji proud roste [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3):

$$\begin{gathered}L=\frac{(U_1-U_2)\,D}{f\,\Delta I}\\[6pt] L=\frac{(12-3{,}3)\ \text{V}\cdot0{,}275}{500\cdot10^{3}\ \text{Hz}\cdot0{,}6\ \text{A}}=\mathbf{8{,}0\ \mu H}\end{gathered}$$

Zvolím nejbližší vyšší hodnotu z řady, **10 µH** *[vlastní výpočet podle* [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*.

**4. Skutečné zvlnění s cívkou 10 µH**

Větší cívka zvlnění zmenší, proto ho počítám znovu [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2):

$$\begin{gathered}\Delta I=\frac{(U_1-U_2)\,D}{f\,L}\\[6pt] \Delta I=\frac{8{,}7\ \text{V}\cdot0{,}275}{500\cdot10^{3}\ \text{Hz}\cdot10\cdot10^{-6}\ \text{H}}=\mathbf{0{,}48\ A}\end{gathered}$$

*[vlastní výpočet]*

**5. Špička proudu cívkou**

Proud kolísá kolem $I_2$ o polovinu zvlnění nahoru a dolů [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3):

$$\begin{gathered}I_{L,max}=I_2+\frac{\Delta I}{2}\\[6pt] I_{L,max}=2\ \text{A}+\frac{0{,}48\ \text{A}}{2}=\mathbf{2{,}24\ A}\end{gathered}$$

Saturační proud cívky musí být větší, zvolím aspoň 3 A *[vlastní výpočet podle* [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3)*]*.

**6. Zvlnění výstupního napětí**

Kondenzátor $C$ se zvlněním proudu nabíjí a vybíjí [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5):

$$\begin{gathered}\Delta U_C=\frac{\Delta I}{8\,f\,C}\\[6pt] \Delta U_C=\frac{0{,}48\ \text{A}}{8\cdot500\cdot10^{3}\ \text{Hz}\cdot22\cdot10^{-6}\ \text{F}}=\mathbf{5{,}4\ mV}\end{gathered}$$

*[vlastní výpočet]*

Na jeho sériovém odporu ESR vznikne další úbytek [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5):

$$\begin{gathered}\Delta U_{ESR}=\Delta I\cdot ESR\\[6pt] \Delta U_{ESR}=0{,}48\ \text{A}\cdot10\ \text{m}\Omega=\mathbf{4{,}8\ mV}\end{gathered}$$

*[vlastní výpočet]*

**7. Ztráta na diodě**

Dioda vede jen po rozepnutí spínače, tedy po část periody $1-D$ [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4):

$$\begin{gathered}P_D=(1-D)\,I_2\,U_F\\[6pt] P_D=0{,}725\cdot2\ \text{A}\cdot0{,}45\ \text{V}=\mathbf{0{,}65\ W}\end{gathered}$$

*[vlastní výpočet]*

Tranzistor s odporem 20 mΩ místo diody ztratí mnohem méně *[vlastní odvození podle* [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4)*]*:

$$\begin{gathered}P_T=(1-D)\,I_2^2\,R_{DS}\\[6pt] P_T=0{,}725\cdot(2\ \text{A})^2\cdot0{,}02\ \Omega=\mathbf{0{,}06\ W}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 74]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 2]](https://www.ti.com/lit/pdf/slva477#page=2), [[16, s. 3]](https://www.ti.com/lit/pdf/slva477#page=3), [[16, s. 4]](https://www.ti.com/lit/pdf/slva477#page=4), [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)

## 8. Boost

> **Znění:** Navrhni zvyšující měnič: 3,3 V → 12 V, 0,3 A, 500 kHz, zvlnění proudu cívkou 30 %.

> **⚡ Rychlá odpověď**
>
> 1. Střída: $D$ = **0,725** [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
> 2. Proud cívkou: **1,09 A**, špička **1,25 A** *[vlastní výpočet podle* [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)*]*
> 3. Cívka: **14,6 µH**, zvolím 15 µH *[vlastní výpočet podle* [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2)*]*

![Zapojení boostu a vypočtený proud cívkou](magistr/B2M34ZETA/img/boost_priklad.png)

*Zapojení překresleno podle* [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7)*, průběh proudu* *[vlastní výpočet]*

**📝 Vysvětlení**

Cívkou boostu teče vstupní proud. Ten je větší než výstupní, protože vstupní napětí je menší a výkon zůstává stejný [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3). **Past:** cívku a spínač dimenzuj na vstupní proud, ne na 0,3 A.

**Veličiny**

- $U_1$ = 3,3 V, $U_2$ = 12 V, vstupní a výstupní napětí; $I_2$ = 0,3 A, výstupní proud; $f$ = 500 kHz, spínací kmitočet; $D$ [–], střída: část periody, kdy je S sepnutý [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2)
- $I_L$ [A], střední proud cívkou; $\Delta I$ [A], jeho zvlnění

**1. Střída D**

Z rovnováhy napětí na cívce [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2):

$$\begin{gathered}D=1-\frac{U_1}{U_2}\\[6pt] D=1-\frac{3{,}3\ \text{V}}{12\ \text{V}}=\mathbf{0{,}725}\end{gathered}$$

*[vlastní výpočet]*

**2. Střední proud cívkou**

Výstup dostává proud jen po část periody $1-D$ [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}I_L=\frac{I_2}{1-D}\\[6pt] I_L=\frac{0{,}3\ \text{A}}{1-0{,}725}=\mathbf{1{,}09\ A}\end{gathered}$$

S účinností 85 % by to bylo asi 1,28 A *[vlastní výpočet]*.

**3. Dovolené zvlnění**

Tady 30 % z proudu cívkou [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}\Delta I=0{,}3\,I_L\\[6pt] \Delta I=0{,}3\cdot1{,}09\ \text{A}=\mathbf{0{,}327\ A}\end{gathered}$$

*[vlastní výpočet]*

**4. Indukčnost L**

Při sepnutém S je na cívce celé $U_1$ [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3):

$$\begin{gathered}L=\frac{U_1\,D}{f\,\Delta I}\\[6pt] L=\frac{3{,}3\ \text{V}\cdot0{,}725}{500\cdot10^{3}\ \text{Hz}\cdot0{,}327\ \text{A}}=\mathbf{14{,}6\ \mu H}\end{gathered}$$

Zvolím 15 µH, zvlnění pak bude 0,32 A *[vlastní výpočet]*.

**5. Špička proudu**

K střednímu proudu přičtu polovinu zvlnění [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3):

$$\begin{gathered}I_{L,max}=I_L+\frac{\Delta I}{2}\\[6pt] I_{L,max}=1{,}09\ \text{A}+\frac{0{,}32\ \text{A}}{2}=\mathbf{1{,}25\ A}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 76]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)
- [17] HAUKE, B. *Basic Calculation of a Boost Converter's Power Stage*: [[17, s. 2]](https://www.ti.com/lit/pdf/slva372#page=2), [[17, s. 3]](https://www.ti.com/lit/pdf/slva372#page=3)

## 9. LED

> **Znění:** Navrhni předřadný odpor pro červenou LED (1,8 V, 20 mA) a modrou LED (3,1 V, 10 mA) z 5 V. Co se stane s modrou LED z 3,3 V? Porovnej ztráty odporu a spínaného budiče pro 5 LED v sérii, 0,3 A, z 24 V.

> **⚡ Rychlá odpověď**
>
> 1. Červená z 5 V: **160 Ω**, modrá z 5 V: **190 Ω** *[vlastní výpočet podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*
> 2. Modrá z 3,3 V přes 330 Ω: jen **0,6 mA** *[vlastní výpočet podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*
> 3. Pět LED z 24 V: odpor ztratí **2,55 W**, spínaný budič **0,52 W** *[vlastní výpočet]*

![Tři způsoby buzení LED](magistr/B2M34ZETA/img/led_buzeni.png)

*Zapojení podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23)*, zdroj proudu* *[mimo podklady předmětu]*

**📝 Vysvětlení**

Na odporu zůstane rozdíl napájení a úbytku LED. Čím menší je tento rozdíl, tím víc proud kolísá s rozptylem LED *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*.

**Veličiny**

- $U$ [V], napájecí napětí; $U_F$ [V], úbytek na LED v propustném směru; $I$ [A], proud LED; $R$ [Ω], předřadný odpor

**1. Červená LED z 5 V**

Odpor z Ohmova zákona *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*:

$$\begin{gathered}R=\frac{U-U_F}{I}\\[6pt] R=\frac{(5-1{,}8)\ \text{V}}{0{,}02\ \text{A}}=\mathbf{160\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**2. Modrá LED z 5 V**

Stejný vztah, větší úbytek *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*:

$$\begin{gathered}R=\frac{U-U_F}{I}\\[6pt] R=\frac{(5-3{,}1)\ \text{V}}{0{,}01\ \text{A}}=\mathbf{190\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**3. Modrá LED z 3,3 V přes 330 Ω**

Na odporu zbude jen 0,2 V *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*:

$$\begin{gathered}I=\frac{U-U_F}{R}\\[6pt] I=\frac{(3{,}3-3{,}1)\ \text{V}}{330\ \Omega}=\mathbf{0{,}6\ mA}\end{gathered}$$

LED skoro nesvítí a proud silně kolísá *[vlastní výpočet]*.

**4. Zdroj proudu s NPN**

Na bázi je 1,3 V, chci 20 mA. Napětí na $R_E$ je o $U_{BE}$ = 0,65 V nižší *[mimo podklady předmětu]*:

$$\begin{gathered}R_E=\frac{U_B-U_{BE}}{I}\\[6pt] R_E=\frac{(1{,}3-0{,}65)\ \text{V}}{0{,}02\ \text{A}}=\mathbf{32{,}5\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**5. Pět LED z 24 V přes odpor**

LED mají dohromady 5 · 3,1 = 15,5 V, zbytek je na odporu *[vlastní výpočet]*:

$$\begin{gathered}P_R=(U-5\,U_F)\,I\\[6pt] P_R=(24-15{,}5)\ \text{V}\cdot0{,}3\ \text{A}=\mathbf{2{,}55\ W}\end{gathered}$$

Účinnost je 15,5/24 = 65 % *[vlastní výpočet]*.

**6. Pět LED se spínaným budičem**

LED odebírají 15,5 V · 0,3 A = 4,65 W, účinnost budiče je 90 % *[vlastní výpočet]*:

$$\begin{gathered}P_b=P_{LED}\left(\frac{1}{\eta}-1\right)\\[6pt] P_b=4{,}65\ \text{W}\cdot\left(\frac{1}{0{,}9}-1\right)=\mathbf{0{,}52\ W}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)
- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=23)

## 10. Laser

> **Znění:** Laserová dioda SLD1121VS má prahový proud 40 mA a strmost 0,45 mW/mA. Jaký proud dá výkon 3 mW?

> **⚡ Rychlá odpověď**
>
> Proud **46,7 mA** *[vlastní výpočet podle* [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)*]*. Při ohřátí se práh posune, proto se reguluje výkon (APC) [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16).

![Teplotní závislost laseru a regulace APC](magistr/B2M34ZETA/img/laser_apc.png)

*Charakteristika podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*, regulace zjednodušená z* [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

**📝 Vysvětlení**

Do prahového proudu laser téměř nesvítí. Nad prahem roste výkon přímo úměrně proudu [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9).

**Veličiny**

- $P_{opt}$ = 3 mW, požadovaný světelný výkon
- $I_{th}$ = 40 mA, prahový proud [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)
- $\eta_d$ = 0,45 mW/mA, strmost nad prahem [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8)
- $I$ [mA], proud diodou, hledáme

**1. Výkon nad prahem**

Rovnice přímky z charakteristiky *[vlastní odvození podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*]*:

$$\begin{gathered}P_{opt}=\eta_d\,(I-I_{th})\\[6pt] I-I_{th}=\frac{P_{opt}}{\eta_d}=\frac{3\ \text{mW}}{0{,}45\ \text{mW/mA}}=\mathbf{6{,}7\ mA}\end{gathered}$$

*[vlastní výpočet]*

**2. Celkový proud**

K prahu přičtu proud nad prahem *[vlastní odvození podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9)*]*:

$$\begin{gathered}I=I_{th}+\frac{P_{opt}}{\eta_d}\\[6pt] I=40\ \text{mA}+6{,}7\ \text{mA}=\mathbf{46{,}7\ mA}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [13] ZÁHLAVA, V. *Řídicí obvody pro LASER a LED*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=5), [[13, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=8), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=9), [[13, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=16), [[13, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P13-laser-led-budice.pdf&page=19)

## 11. Blokovací kondenzátor

> **Znění:** Odběr obvodu skočí o 0,5 A na 20 ns. Napájení smí klesnout o 0,1 V. Jaký kondenzátor?

> **⚡ Rychlá odpověď**
>
> 1. Kapacita: **100 nF** *[vlastní výpočet podle* [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)*]*
> 2. Umístění: co nejblíž napájecímu pinu. Na vysokých kmitočtech rozhoduje indukčnost přívodu, ne kapacita *[mimo podklady předmětu]*

![Blokovací kondenzátor u integrovaného obvodu](magistr/B2M34ZETA/img/blokovani.png)

*Vlastní schéma* *[vlastní úvaha]*

**📝 Vysvětlení**

Zdroj je daleko a jeho přívod má indukčnost, proto nestihne proud zvýšit. Náboj musí po dobu skoku dodat kondenzátor u obvodu *[vlastní úvaha]*.

**Veličiny**

- $I$ = 0,5 A, skok proudu
- $\Delta t$ = 20 ns, doba skoku
- $\Delta U$ = 0,1 V, dovolený pokles napětí
- $L_p$ [H], indukčnost kondenzátoru a spojů k němu

**1. Potřebný náboj**

Proud krát čas *[vlastní výpočet]*:

$$\begin{gathered}Q=I\,\Delta t\\[6pt] Q=0{,}5\ \text{A}\cdot20\ \text{ns}=\mathbf{10\ nC}\end{gathered}$$

*[vlastní výpočet]*

**2. Kapacita**

Z definice kapacity *[vlastní odvození podle* [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)*]*:

$$\begin{gathered}C=\frac{Q}{\Delta U}\\[6pt] C=\frac{10\ \text{nC}}{0{,}1\ \text{V}}=\mathbf{100\ nF}\end{gathered}$$

*[vlastní výpočet]*

**3. Rezonance s přívodem**

Pro krátký přívod s indukčností 1 nH *[mimo podklady předmětu]*:

$$\begin{gathered}f_0=\frac{1}{2\pi\sqrt{L_p\,C}}\\[6pt] f_0=\frac{1}{2\pi\sqrt{1\ \text{nH}\cdot100\ \text{nF}}}=\mathbf{15{,}9\ MHz}\end{gathered}$$

*[vlastní výpočet]*

**4. Impedance nad rezonancí**

Při 100 MHz už rozhoduje jen indukčnost *[mimo podklady předmětu]*:

$$\begin{gathered}X_L=2\pi f\,L_p\\[6pt] X_L=2\pi\cdot100\ \text{MHz}\cdot1\ \text{nH}=\mathbf{0{,}63\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

Delší přívod o 5 mm přidá asi 5 nH a výsledek zhorší:

| Indukčnost | Rezonance | Impedance při 100 MHz |
|---|---|---|
| 1 nH | 15,9 MHz | 0,63 Ω |
| 6 nH | 6,5 MHz | **3,8 Ω** |

*[vlastní výpočet]*

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=12)

## 12. Šířka a úbytek spoje

> **Znění:** Spojem na vnější vrstvě s mědí 35 µm teče 2 A a smí se ohřát o 10 K. Jak má být široký? Jaký úbytek a ztrátu má spoj dlouhý 5 cm a široký 0,8 mm?

> **⚡ Rychlá odpověď**
>
> 1. Šířka: **0,78 mm** (vzorec IPC-2221) *[mimo podklady předmětu]*
> 2. Odpor: **31 mΩ**, úbytek **61 mV**, ztráta **0,12 W** *[vlastní výpočet podle* [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)*]*

**📝 Vysvětlení**

Přednášky vzorec pro šířku neuvádějí, použil jsem vztah z normy IPC-2221 *[mimo podklady předmětu]*.

**Veličiny**

- $I$ = 2 A, proud
- $\Delta T$ = 10 K, dovolené oteplení spoje
- $k$ = 0,048, konstanta pro vnější vrstvu (uvnitř desky 0,024) *[mimo podklady předmětu]*
- $A$ [mil²], průřez spoje; 1 mil² = 6,45·10⁻⁴ mm²
- $\rho$ = 1,72·10⁻⁸ Ω·m, měrný odpor mědi *[mimo podklady předmětu]*

**1. Průřez spoje**

Ze vztahu $I=k\,\Delta T^{0{,}44}A^{0{,}725}$ vyjádřím $A$ *[mimo podklady předmětu]*:

$$\begin{gathered}A=\left(\frac{I}{k\,\Delta T^{0{,}44}}\right)^{1/0{,}725}\\[6pt] A=\left(\frac{2}{0{,}048\cdot2{,}75}\right)^{1{,}38}=\mathbf{42\ mil^2}\end{gathered}$$

To je 0,0274 mm² *[vlastní výpočet]*.

**2. Šířka spoje**

Průřez vydělím tloušťkou mědi *[vlastní výpočet]*:

$$\begin{gathered}w=\frac{A}{t}\\[6pt] w=\frac{0{,}0274\ \text{mm}^2}{0{,}035\ \text{mm}}=\mathbf{0{,}78\ mm}\end{gathered}$$

*[vlastní výpočet]*

**3. Odpor spoje**

Délka krát měrný odpor, děleno průřezem *[vlastní odvození podle* [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)*]*:

$$\begin{gathered}R=\frac{\rho\,l}{w\,t}\\[6pt] R=\frac{1{,}72\cdot10^{-8}\cdot0{,}05}{0{,}8\cdot10^{-3}\cdot35\cdot10^{-6}}=\mathbf{31\ m\Omega}\end{gathered}$$

*[vlastní výpočet]*

**4. Úbytek napětí**

Ohmův zákon *[vlastní výpočet]*:

$$\begin{gathered}\Delta U=R\,I\\[6pt] \Delta U=31\ \text{m}\Omega\cdot2\ \text{A}=\mathbf{61\ mV}\end{gathered}$$

Počítáno s nezaokrouhleným odporem 30,7 mΩ *[vlastní výpočet]*.

**5. Ztrátový výkon**

Úbytek krát proud *[vlastní výpočet]*:

$$\begin{gathered}P=\Delta U\,I\\[6pt] P=0{,}061\ \text{V}\cdot2\ \text{A}=\mathbf{0{,}12\ W}\end{gathered}$$

*[vlastní výpočet]*

Stejně vyjdou další šířky podle IPC-2221:

| Proud | Vně, +10 K | Vně, +20 K | Uvnitř, +10 K |
|---|---|---|---|
| 1 A | 0,30 mm | 0,20 mm | 0,78 mm |
| **2 A** | **0,78 mm** | 0,51 mm | 2,0 mm |
| 5 A | 2,8 mm | 1,8 mm | 7,2 mm |

*[mimo podklady předmětu]*

**Zdroje k otázce**

- [11] ZÁHLAVA, V. *Tepelná bilance*: [[11, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P11-tepelna-bilance.pdf&page=33)

## 13. Dělič zpětné vazby

> **Znění:** Měnič má referenci 0,8 V a horní odpor děliče 16 kΩ. Jaký dolní odpor nastaví výstup 5 V?

> **⚡ Rychlá odpověď**
>
> $R_2$ = **3,05 kΩ** *[vlastní výpočet podle* [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5), [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)*]*

![Dělič zpětné vazby](magistr/B2M34ZETA/img/delic_fb.png)

*Zapojení podle* [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)

**📝 Vysvětlení**

Regulátor mění střídu tak, aby na vývodu FB bylo napětí $U_{REF}$. Výstup je proto větší v poměru děliče *[vlastní odvození podle* [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)*]*.

**Veličiny**

- $U_2$ = 5 V, výstupní napětí
- $U_{REF}$ = 0,8 V, referenční napětí [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)
- $R_1$ = 16 kΩ, odpor z výstupu do FB
- $R_2$ [kΩ], odpor z FB na GND, hledáme

**1. Výstupní napětí**

Vztah pro odporový dělič [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5):

$$\begin{gathered}U_2=U_{REF}\left(1+\frac{R_1}{R_2}\right)\\[6pt] \frac{R_1}{R_2}=\frac{U_2}{U_{REF}}-1=\frac{5}{0{,}8}-1=\mathbf{5{,}25}\end{gathered}$$

*[vlastní výpočet]*

**2. Dolní odpor**

Vyjádřím $R_2$ *[vlastní odvození podle* [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)*]*:

$$\begin{gathered}R_2=\frac{R_1}{5{,}25}\\[6pt] R_2=\frac{16\ \text{k}\Omega}{5{,}25}=\mathbf{3{,}05\ k\Omega}\end{gathered}$$

*[vlastní výpočet]*

Slide ho skládá paralelně z 3,3 kΩ a 39 kΩ, to je 3,04 kΩ a výstup 5,01 V [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20).

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)
- [16] HAUKE, B. *Basic Calculation of a Buck Converter's Power Stage*: [[16, s. 5]](https://www.ti.com/lit/pdf/slva477#page=5)

## 14. Ferit a LC filtr

> **Znění:** Obvod rušení má impedanci 20 Ω, vložíš ferit 220 Ω. Jaký je útlum? Měnič spíná na 1,6 MHz, filtr má kondenzátor 1 µF. Jaká cívka?

> **⚡ Rychlá odpověď**
>
> 1. Útlum feritu: **21,6 dB** *[vlastní výpočet podle* [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*
> 2. Cívka filtru: **0,99 µH** *[vlastní výpočet podle* [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)*]*

![Ferit v obvodu rušení a LC filtr](magistr/B2M34ZETA/img/ferit_lc.png)

*Vlastní schéma podle* [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[10, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38)

**📝 Vysvětlení**

Ferit přidá do cesty rušení velkou impedanci, proud rušení proto klesne [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md). Mezní kmitočet LC filtru volíme desetkrát nižší než spínací [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md).

**Veličiny**

- $Z_A+Z_B$ = 20 Ω, impedance zdroje rušení a zátěže
- $Z_F$ = 220 Ω, impedance feritu na kmitočtu rušení
- $A$ [dB], útlum
- $f_{sw}$ = 1,6 MHz, spínací kmitočet
- $C$ = 1 µF, kondenzátor filtru

**1. Útlum feritu**

Poměr impedance s feritem a bez něj [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}A=20\log\frac{Z_A+Z_F+Z_B}{Z_A+Z_B}\\[6pt] A=20\log\frac{240\ \Omega}{20\ \Omega}=\mathbf{21{,}6\ dB}\end{gathered}$$

*[vlastní výpočet]*

**2. Mezní kmitočet filtru**

Desetina spínacího kmitočtu [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}f_0=\frac{f_{sw}}{10}\\[6pt] f_0=\frac{1{,}6\ \text{MHz}}{10}=\mathbf{160\ kHz}\end{gathered}$$

*[vlastní výpočet]*

**3. Indukčnost**

Z Thomsonova vztahu vyjádřím $L$ [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md):

$$\begin{gathered}L=\frac{1}{(2\pi f_0)^2\,C}\\[6pt] L=\frac{1}{(2\pi\cdot160\ \text{kHz})^2\cdot1\ \mu\text{F}}=\mathbf{0{,}99\ \mu H}\end{gathered}$$

*[vlastní výpočet]*

**Zdroje k otázce**

- [10] ZÁHLAVA, V. *„Power Management“*: [[10, s. 38]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38)
- [12] FÖLKEL, L. *Power Converter Seminar 2015*: [[12, s. 35]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 38]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md), [[12, s. 57]](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2Fliteratura.md)

## 15. Pull-up I²C

> **Znění:** Sběrnice I²C běží na 3,3 V a 400 kb/s, kapacita je 200 pF. Výstup stáhne 3 mA při 0,4 V, náběh smí trvat 300 ns. Jaký pull-up?

> **⚡ Rychlá odpověď**
>
> Od **967 Ω** do **1,77 kΩ**, zvolím 1,5 kΩ *[vlastní výpočet podle* [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)*]*.

![I²C sběrnice s pull-up odpory](magistr/B2M34ZETA/img/i2c.png)

*Obrázek překreslen podle* [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11)

**📝 Vysvětlení**

Zdola omezuje odpor proud výstupu, shora doba náběhu [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[18, s. 3]](https://www.ti.com/lit/pdf/slva689#page=3).

**Veličiny**

- $V_{DD}$ = 3,3 V, napájení sběrnice
- $V_{OL}$ = 0,4 V, největší napětí úrovně 0
- $I_{OL}$ = 3 mA, proud, který výstup stáhne
- $t_r$ = 300 ns, největší doba náběhu
- $C_b$ = 200 pF, kapacita sběrnice

**1. Nejmenší odpor**

Výstup musí stáhnout proud odporu až na $V_{OL}$ [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14):

$$\begin{gathered}R_{p,min}=\frac{V_{DD}-V_{OL}}{I_{OL}}\\[6pt] R_{p,min}=\frac{(3{,}3-0{,}4)\ \text{V}}{3\ \text{mA}}=\mathbf{967\ \Omega}\end{gathered}$$

*[vlastní výpočet]*

**2. Největší odpor**

Odpor musí stihnout nabít kapacitu [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14), [[18, s. 3]](https://www.ti.com/lit/pdf/slva689#page=3):

$$\begin{gathered}R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\\[6pt] R_{p,max}=\frac{300\ \text{ns}}{0{,}8473\cdot200\ \text{pF}}=\mathbf{1{,}77\ k\Omega}\end{gathered}$$

*[vlastní výpočet]*

**3. Kapacita 400 pF**

Dvojnásobná kapacita dá poloviční odpor [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14):

$$\begin{gathered}R_{p,max}=\frac{t_r}{0{,}8473\,C_b}\\[6pt] R_{p,max}=\frac{300\ \text{ns}}{0{,}8473\cdot400\ \text{pF}}=\mathbf{885\ \Omega}\end{gathered}$$

To je pod minimem 967 Ω, odpor zvolit nejde. Pomůže silnější výstup, repeater nebo nižší rychlost *[vlastní výpočet]*.

**Zdroje k otázce**

- [5] ZÁHLAVA, V. *Sběrnice a komunikační rozhraní*: [[5, s. 11]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=11), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P05-sbernice.pdf&page=14)
- [18] ARORA, R. *I2C Bus Pullup Resistor Calculation*: [[18, s. 3]](https://www.ti.com/lit/pdf/slva689#page=3)
