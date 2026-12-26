# 15 Transimpedanční zesilovač (CFA): odvození a srovnání s VFA

> [!important] Priorita č. 1
>
> Podle poznámky v kapitole 8 bude u zkoušky základní model transimpedančního zesilovače a vztah pro mezní kmitočet. Tady je odvození krok za krokem. Naučte se nakreslit schéma, napsat tři rovnice a dojít k $f_c$.

*Zdroj:* [`TIA_ADS_1.0_present_cz.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3) (s. [3–18](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3)), [`IAS-P2_TIA_ADS.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_TIA_ADS.pdf&page=1) (s. [1–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_TIA_ADS.pdf&page=1)), [`Aktivni_prvky_v2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3) (s. [3–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3)), Toumazou a kol., kap. 16 (D. F. Bowers), s. 580–584. Shrnutí ze zkoušky: [kapitola 8](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F08-zkouska-model-transimpedancniho-zesilovace.md).

**Názvy:** TIA (transimpedance amplifier), CFA nebo CFOA (current feedback operational amplifier) = zesilovač s proudovou zpětnou vazbou. V tomto předmětu jde o totéž. (Pozor: v optoelektronice „TIA“ znamená převodník I→U s fotodiodou.)

## Vnitřní struktura

![Zjednodušená struktura CFA](magistr/B2M31IASA/img/cfa_struktura.svg)

*Překresleno podle: [TIA_ADS_1.0_present_cz.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3), opraveno podle [Aktivni_prvky_v2.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3)*

| Blok | Funkce |
|---|---|
| T1, T2 | zapojené jako diody, posunou napětí +IN (spojené emitory) o $\pm U_{BE}$ na báze T3 a T4 |
| T3, T4 | komplementární výstup sledovače; jejich emitory jsou vstup **−IN** (malý odpor $R_x$) |
| zrcadla PNP a NPN | zkopírují kolektorové proudy T3 a T4 do uzlu A (Z) |
| $R_T \parallel C_C$ | transimpedance: převede rozdílový proud na napětí |
| výstupní sledovač | oddělí uzel A od zátěže |

> [!warning] Chyby na snímku 3 ([`TIA_ADS_1.0_present_cz.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=1))
> - **T2 a T4 jsou nakreslené jako NPN, správně jsou PNP.** T2 jako NPN by měl bázi spojenou s emitorem, tedy $U_{BE} = 0$, a nevedl by. T4 by měl na −IN kolektor a nebyl by sledovačem.
> - **Proud $I_{IN-}$ má šipku dovnitř**, vztah $U_o = Z_TI_-$ ale platí pro proud ven z −IN.
> - Správně je to v [`Aktivni_prvky_v2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3) (s. [3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3), obr. 3.5). Snímek 4 sám mluví o T1, T3 jako o zrcadle N a o T2, T4 jako o zrcadle P. Pomůcka: všechny čtyři emitory míří do středu, na +IN a −IN.

Princip: v klidu $I_{C3} = I_{C4}$ a do uzlu A neteče nic. Když z −IN vytéká proud $I_-$, je $I_{C3}-I_{C4} = I_-$, zrcadla tento rozdíl přivedou do uzlu A a výstup roste:

$$
\boxed{U_o = Z_T\,I_-},\qquad Z_T = \frac{R_T}{1+j\omega R_TC_T}
$$

*Zdroj: [TIA_ADS_1.0_present_cz.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4); [TIA_ADS_1.0_present_cz.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6)*

Typické hodnoty: $R_T$ = 0,1–5 MΩ, $C_T$ jednotky pF, $R_x$ = 10–50 Ω, $S$ = 1000–2000 V/µs.

### Interaktivně: proudy ve struktuře

Přepněte zapojení vstupu a měňte $I_-$. Kroužky v grafu jsou body z LTspice.

<iframe src="magistr/B2M31IASA/applety/tia-struktura.html" class="applet-frame" title="TIA – vnitřní struktura a proudy" loading="lazy" style="width:100%;height:790px;border:0;border-radius:8px"></iframe>

**🟡 Simulace s kuličkami.** Celý zesilovač v uzavřené smyčce: odkud teče I₋ a kdo nabíjí C_C. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=tia" class="applet-frame" title="Kuličky: TIA se zpětnou vazbou" loading="lazy" style="width:100%;height:800px;border:0;border-radius:8px"></iframe>

### Odsimulováno: jednotlivé části

LTspice, tranzistory NPN (β = 150) a PNP (β = 60), $I_B$ = 200 µA, ±15 V, $R_T$ = 4 MΩ, $C_T$ = 5 pF, ideální zrcadla a výstupní sledovač.

| Část | Simulace | Vzorec |
|---|---|---|
| vstup T1–T4: odpor $R_x$ | 55 Ω | $U_T/(I_{C3}+I_{C4})$ = 55 Ω |
| vstup: $U(-IN)-U(+IN)$ v klidu | −1,4 mV | 0 |
| přenos proudu $I_A/I_-$ při ±1 mA | 0,987 až 0,995 | 1 (zmenší ho β) |
| transimpedance $Z_T$ | 3,93 MΩ, pól 8,0 kHz | 4 MΩ, 8,0 kHz |
| smyčka $R_2$ = 1 kΩ, $G$ = 2 | 28,6 MHz | 28,7 MHz |
| smyčka $R_2$ = 1 kΩ, $G$ = 50 | 8,5 MHz | 8,5 MHz |
| skok výstupu o 4 V ($R_2$ = 1 kΩ, $G$ = 2) | 700 V/µs, $I_-$ až 4,4 mA | kdyby proud omezil $I_B$: $I_B/C_T$ = 40 V/µs |

Poslední řádek ukazuje třídu AB: špička $I_-$ je mnohem větší než klidový proud, proto je TIA rychlý.

### Odsimulováno: tři zapojení vstupu

| | T1, T2 jako **diody** (přednáška) | T1, T2 jako **sledovače** | snímek 3 doslova (samé NPN) |
|---|---|---|---|
| kam jde +IN | na emitory T1, T2 | na báze T1 (PNP) a T2 (NPN) | na emitor T1 a kolektor T2 |
| ofset v klidu | −1,4 mV | 20,5 mV | 330 mV |
| proud +IN pro $I_-$ = ±1 mA | −5 až +13 µA | 1,3 až 1,5 µA | asi 200 µA |
| zisk a $f_c$ ($R_2$ = 900 Ω, $G$ = 10) | 9,99; 21,9 MHz | 9,99; 20,3 MHz | nefunguje |
| výstup pro sinus ±2 V | −2,01 až 1,99 V | −1,79 až 2,21 V | 2,3 až 3,3 V, zkreslený |

- **Diody:** T1 a T3 jsou oba NPN, T2 a T4 oba PNP, proto se $U_{BE}$ odečtou a ofset je malý. Vstup ale zatěžují proudy bází T3 a T4.
- **Sledovače:** vstup je lépe oddělený (proud se dělí ještě jednou β), ale odečítá se $U_{BE}$ NPN a PNP, takže zbude ofset $U_T\ln(I_{SN}/I_{SP})$. Je to také funkční TIA, jen **není to zapojení z přednášky**.
- **Samé NPN:** T2 je zavřený, T4 také. Obvod umí proud z −IN jen dodávat, odebírat ne.

> [!note] Mimo podklady
> Varianta se sledovači a čísla v obou tabulkách nejsou z přednášky, jsou z vlastní simulace se zjednodušenými modely tranzistorů.

## Základní model

![Základní model CFA](magistr/B2M31IASA/img/cfa_model.svg)

*Překresleno podle: [TIA_ADS_1.0_present_cz.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6)*

1. Sledovač +IN → X se ziskem 1 (vstup +IN má velkou impedanci).
2. $R_x$: výstupní odpor sledovače = **vstupní odpor −IN**.
3. Proud $I_x$ se zkopíruje do uzlu Z na $R_T\parallel C_T$.
4. Sledovač Z → OUT.

**Ideální CFA není totéž co ideální OZ:** ideální CFA má $R_x = 0$, vstup −IN je nízkoohmový a zpětnou vazbou se nuluje **proud** $I_x$. U OZ se nuluje **napětí** a oba vstupy jsou vysokoohmové.

## Odvození přenosu a mezního kmitočtu (neinvertující zapojení)

![CFA v neinvertujícím zapojení](magistr/B2M31IASA/img/cfa_neinv.svg)

*Překresleno podle: [TIA_ADS_1.0_present_cz.pdf, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

**Krok 1, KCL v uzlu X** ($I_x$ vytéká ze sledovače, $I_2$ teče z výstupu):

$$
I_x + \frac{U_o-U_x}{R_2} = \frac{U_x}{R_1}
$$

**Krok 2, vstupní sledovač s odporem $R_x$:** $\;U_x = U_{in} - R_xI_x$

**Krok 3, transimpedance:** $\;U_o = Z_TI_x \;\Rightarrow\; I_x = U_o/Z_T$

**Krok 4.** Krok 1 vynásobíme $R_2$ a označíme $G = 1+\frac{R_2}{R_1}$:

$$
R_2I_x + U_o = U_x\left(1+\frac{R_2}{R_1}\right) = G\,U_x
$$

**Krok 5.** Dosadíme $U_x$ z kroku 2:

$$
R_2I_x+U_o = G U_{in} - G R_xI_x \;\Rightarrow\; U_o + (R_2+G R_x)I_x = G U_{in}
$$

**Krok 6.** Dosadíme $I_x = U_o/Z_T$:

$$
\boxed{\frac{U_o}{U_{in}} = \frac{G}{1+\dfrac{R_2+G R_x}{Z_T}}}
$$

*Vlastní odvození z: [TIA_ADS_1.0_present_cz.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6); [TIA_ADS_1.0_present_cz.pdf, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

**Krok 7.** Dosadíme $\frac{1}{Z_T} = \frac{1}{R_T}+j\omega C_T$ a označíme $R_e = R_2+G R_x$:

$$
\frac{U_o}{U_{in}} = \frac{G}{1+\frac{R_e}{R_T}+j\omega R_eC_T}
= \frac{G}{1+\frac{R_e}{R_T}}\cdot\frac{1}{1+j\omega\dfrac{R_eC_T}{1+R_e/R_T}}
$$

**Krok 8.** Mezní kmitočet je tam, kde se imaginární část jmenovatele rovná reálné:

$$
\omega_c = \frac{1+R_e/R_T}{R_eC_T} = \frac{1}{R_eC_T}+\frac{1}{R_TC_T}
\;\xrightarrow{\,R_T\gg R_e\,}\;
\boxed{f_c = \frac{1}{2\pi\,(R_2+G R_x)\,C_T}}
$$

*Vlastní odvození z: [TIA_ADS_1.0_present_cz.pdf, s. 14–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

**Závěr:**

- $R_2 \gg G R_x$: $f_c \approx \frac{1}{2\pi R_2C_T}$, **pásmo nezávisí na zisku**. Zisk se nastaví odporem $R_1$, pásmo odporem $R_2$.
- $G R_x \gg R_2$: $f_c\approx\frac{1}{2\pi G R_xC_T}$, CFA se chová jako obyčejný OZ s konstantním součinem $G f_c = \frac{1}{2\pi R_xC_T}$.
- Hranice je $G = R_2/R_x$.
- Statická chyba zisku: $\varepsilon_0 \approx -R_e/R_T$.

### Stejný výsledek přes zpětnou vazbu

Podle zdroje (s. 14–15) se zavede ekvivalentní napěťové zesílení $A = \dfrac{A_bZ_T}{R_x}$ ($A_b$ zisk výstupního sledovače) a

$$
\beta = \frac{R_1\parallel R_x}{R_2+R_1\parallel R_x},\qquad G = G_I\frac{\beta A}{1+\beta A},\quad G_I = 1+\frac{R_2}{R_1},\qquad \omega_c = \omega_0(1+\beta A_0)
$$

*Zdroj: [TIA_ADS_1.0_present_cz.pdf, s. 14–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

Kontrola: $\dfrac{\beta}{R_x} = \dfrac{R_1}{R_1R_x+R_2(R_1+R_x)} = \dfrac{1}{R_2+R_x\left(1+\frac{R_2}{R_1}\right)} = \dfrac{1}{R_2+G R_x}$, takže $\beta A = \dfrac{Z_T}{R_2+G R_x}$. Obě cesty se shodují. ✓

> [!warning] Překlep v podkladech
>
> Snímek 15 uvádí $f_c = \frac{A_b}{2R_FC_C}$. Chybí π; správně je $f_c = \frac{A_b}{2\pi R_FC_C}$ (z $\omega_c = \frac{A_b}{R_FC_C}$).

### Invertující zapojení

+IN na zemi, vstup přes $R_1$ do X. Krok 1 je $I_x+\frac{U_o-U_x}{R_2} = \frac{U_x-U_{in}}{R_1}$, krok 2 $U_x = -R_xI_x$. Vyjde

$$
\frac{U_o}{U_{in}} = -\frac{R_2}{R_1}\cdot\frac{1}{1+\dfrac{R_2+\left(1+\frac{R_2}{R_1}\right)R_x}{Z_T}}
$$

*Vlastní odvození z: [TIA_ADS_1.0_present_cz.pdf, s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=12); [TIA_ADS_1.0_present_cz.pdf, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*

Jmenovatel, a tedy i $f_c$, je **stejný** (v závorce zůstává $1+R_2/R_1$, ne $R_2/R_1$).

## Číselné příklady

| Zadání | $R_e$ | $f_c$ |
|---|---|---|
| G = 10, 45k/5k, $R_x$ = 0, $C_T$ = 5 pF, $R_T$ = 4 MΩ | 45 kΩ | 715 kHz |
| totéž, $R_x$ = 50 Ω | 45,5 kΩ | 708 kHz |
| G = 10, 450/50, $R_x$ = 0 | 450 Ω | 70,7 MHz |
| totéž, $R_x$ = 50 Ω | 950 Ω | 33,5 MHz |

První řádek ručně: $\frac{1}{2\pi\cdot45\,\text{k}\cdot5\,\text{p}} = 707$ kHz, plus $\frac{1}{2\pi R_TC_T} = 8$ kHz.

**Návrh:** chceme G = 10 a $f_c$ = 20 MHz s $C_T$ = 5 pF, $R_x$ = 50 Ω. $R_e = \frac{1}{2\pi\cdot20\,\text{M}\cdot5\,\text{p}} = 1592$ Ω → $R_2 = 1592-500 = 1092$ Ω, $R_1 = R_2/9 = 121$ Ω.

## Rychlost přeběhu

U CFA proud $I_x$ není omezen klidovým proudem: při skoku na vstupu ho dodá výstup sledovače T3/T4 a je úměrný odchylce. Proud do $C_T$ je na začátku $I_x\approx \Delta U_{in}\,G/R_e$, tedy strmost $\frac{G\Delta U_{in}}{R_eC_T}$ roste s velikostí skoku. V ideálním modelu $S\to\infty$, odezva je čistá exponenciála. Skutečné omezení dávají zrcadla a proudové zdroje $I_B$.

U VFA je $S = I_{max}/C_C$ pevné.

## CFA versus VFA

![Šířka pásma v závislosti na zisku](magistr/B2M31IASA/img/cfa_sirka.png)

*Vlastní graf podle: [TIA_ADS_1.0_present_cz.pdf, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*

| | VFA | CFA |
|---|---|---|
| chybová veličina | napětí $U_d$ | **proud $I_x$** |
| vstup −IN | velká impedance | **malá** (10–50 Ω) |
| přenos naprázdno | $A(s)$ [V/V] | $Z_T(s)$ [V/A = Ω] |
| ideální zisk | $1+R_2/R_1$ | $1+R_2/R_1$ (stejný) |
| mezní kmitočet | $f_T/G$ | $\frac{1}{2\pi(R_2+GR_x)C_T}$ |
| co nastaví pásmo | zisk | **$R_2$** |
| rychlost přeběhu | 0,1–100 V/µs | 100–2000 V/µs |
| kapacita ve zpětné vazbě | lze (integrátor) | **ne přímo**, hrozí kmitání |
| offset, CMRR | dobré, 80–120 dB | horší, CMRR asi 60 dB |
| klidové proudy | podobné, kompenzace $R_3$ | **nesouvisí spolu**, $I_{B-}$ velký, kompenzace nefunguje |

**Proč CFA nesnese malé $R_2$ nebo kapacitu:** smyčkový přenos je $Z_T/R_e$. Kondenzátor na vysokých kmitočtech zmenší impedanci zpětné vazby, smyčkový zisk vzroste a na fázi se projeví další póly (zrcadla) → nestabilita. Sledovač s CFA proto **musí mít $R_2$** (ne drát). Integrátor se dělá jinak: s CCII (kapitola 18), nebo s odporem v sérii s −IN.

**CMRR:** Earlyho jev T1–T4 dává podle Bowerse $CMRR = 20\log\frac{U_{AF}}{2U_T}$. Pro $U_{AF} = 100$ V vyjde 65,7 dB.

## Stejnosměrné chyby

$$
U_{OSO} = \pm U_{OS}\left(1+\frac{R_2}{R_1}\right)\pm I_{B+}R_B\left(1+\frac{R_2}{R_1}\right)\pm I_{B-}R_2
$$

*Zdroj: [TIA_ADS_1.0_present_cz.pdf, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=9)*

$R_B$ je odpor zapojený u +IN. Protože $I_{B+}$ a $I_{B-}$ jsou různé (i znaménkem), volba $R_B = R_1\parallel R_2$ chybu spolehlivě nezruší. Ke zmenšení chyby pomáhá malé $R_2$.

> [!important] Osnova odpovědi u zkoušky
>
> 1. Nakreslit model: sledovač – $R_x$ – kopie proudu – $R_T\parallel C_T$ – sledovač.
> 2. Popsat, že chybovou veličinou je proud $I_x$ a $U_o = Z_TI_x$.
> 3. Připojit $R_1$, $R_2$, napsat KCL v X a rovnici $U_x = U_{in}-R_xI_x$.
> 4. Odvodit $\frac{U_o}{U_{in}} = \frac{G}{1+(R_2+GR_x)/Z_T}$ a $f_c = \frac{1}{2\pi(R_2+GR_x)C_T}$.
> 5. Závěr: pásmo řídí $R_2$, zisk $R_1$; při velkém G převáží $GR_x$.
