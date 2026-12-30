# 4 – Diferenční pár

> **⚡ Rychlé shrnutí**
>
> - Zdroj M5 dává stálý proud, pár M1/M2 ho dělí podle $V_{id}$, zrcadlo M3/M4 obě poloviny sečte [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13).
> - Zisk $A_v=g_{m1}(r_{ds2}\parallel r_{ds4})$, $CMRR\approx2g_mR_{ss}$ [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14).
> - $GB=\frac{g_{m1}}{C_L}$, $SR=\frac{I_5}{C_L}$, jediný dominantní pól, proto je OTA stabilní [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).
> - ICMR: dole $V_{DS5(sat)}+V_{GS1}$, nahoře $V_{DD}-\lvert V_{GS3}\rvert+V_{T1}$ [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27).
> - Offset určuje hlavně vstupní pár: velká plocha a slabá inverze [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **CMRR** | potlačení souhlasného signálu (Common-Mode Rejection Ratio) |
| **GB** | součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) |
| **SR** | rychlost přeběhu výstupu, V/µs (Slew Rate) |
| **OTA** | transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud |
| **ICMR** | rozsah souhlasného vstupního napětí (Input Common-Mode Range) |
| **PSRR** | potlačení vlivu napájení (Power Supply Rejection Ratio) |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **CMFB** | zpětná vazba držící souhlasnou úroveň výstupů (Common-Mode Feedback) |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **VDD** | kladné napájení |
| **WI** | slabá inverze (Weak Inversion) |
| **SI** | silná inverze (Strong Inversion) |
| **OZ** | operační zesilovač |
| **GBW** | totéž co GB, součin zisku a šířky pásma |
| **IC** | inverzní koeficient, míra inverze kanálu (Inversion Coefficient) |
| **ICC** | celkový odběr proudu |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |
| **pCM** | PMOS proudové zrcadlo (Current Mirror) |
| **NAIO** | předmět Návrh analogových integrovaných obvodů (B2M34NAIO) |

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Funkce

![Diferenční pár s aktivní zátěží](magistr/B2M34NAIO/img/diferencni-par.svg)

*Překresleno podle: [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)*

- **M5** dodává konstantní $I_{TAIL}$, pár **M1/M2** ho dělí podle $V_{ID}=V_{IN+}-V_{IN-}$ [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13).
- V klidu teče každou větví $I_{TAIL}/2$ *[vlastní úvaha]*.
- **M3/M4** převrátí proud levé větve doprava, takže se na výstupu **sečtou obě poloviny** signálu a výstup je jednoduchý (single-ended) [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13).
- Souhlasný signál jen posouvá společný zdroj, proud se nemění, proto se potlačí [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7).

**Schéma s napětími a proudy:**

![Pětitranzistorový OTA s napětími a proudy](magistr/B2M34NAIO/img/karta-ota5.svg)

*Vlastní obrázek podle [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13); zeleně napětí, červeně proudy*

**Proč ne jednoduchý zesilovač [[4, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2), [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9):** jednoduchý stupeň zesílí i rušení na vstupu a z napájení. Diferenční pár má velký CMRR a PSRR, stejný zisk jako jednoduchý stupeň a stálý odběr. Nevýhoda: víc součástek a nutná shoda, nehodí se pro diskrétní stavbu [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9).

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2), [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7), [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9), [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Odvození z přednášky: pár s odpory

Vstupy $V_{1,2}=V_{cm}\pm\frac{V_{id}}2$, společný zdroj $V_c$, $I_D=k_0\frac WL(V_{GS}-V_t)^2$, $k_0=\frac{\mu C_{ox}}2$, zdroj proudu $2I_d$ [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4).

1. Rozdíl proudů: $a^2-b^2=(a-b)(a+b)$, kde $a-b=V_{id}$ a $a+b=2(V_{cm}-V_c-V_t)$ [[4, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=5):

$$
\Delta V_o=R\,\Delta I=2Rk_0\frac WL(V_{cm}-V_c-V_t)V_{id}
$$

2. Protože $g_m=2k_0\frac WL(V_{GS}-V_t)=2\sqrt{k_0\frac WLI_d}$, vyjde **$G=R\,g_m$** (diferenční výstup, [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6)).
![Pár s odpory a diferenčním výstupem](magistr/B2M34NAIO/img/karta-par-odpory.svg)

*Vlastní obrázek podle [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4); zeleně napětí, červeně proudy*

3. **Souhlasný signál:** oba tranzistory jdou spolu, zdroj má odpor $R_{ss}$ a každá polovina „vidí“ $2R_{ss}$ [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8):

$$
\begin{gathered}\frac{v_o}{v_{cm}}=\frac{R\,g_m}{1+2g_mR_{ss}}\approx\frac{R}{2R_{ss}}\\[6pt] \boxed{CMRR\approx2g_mR_{ss}}\end{gathered}
$$

![Polovina páru pro rozdílový a souhlasný signál](magistr/B2M34NAIO/img/karta-cmrr.svg)

*Vlastní obrázek podle [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7); zeleně napětí, červeně proudy*

![Náhradní obvod pro souhlasný signál](magistr/B2M34NAIO/img/karta-cmrr-nahradni.svg)

*Vlastní obrázek podle [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8); zeleně napětí, červeně proudy*

**Příklad [[4, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=10):** $g_m$ = 1 mS, R = 10 kΩ → G = 10. S aktivní zátěží místo odporů vyjde 100 i víc [[4, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=11), CMRR snadno 1000 (60 dB).

### Druhy zátěže

| Zátěž | Výstup | Vlastnost |
|---|---|---|
| odpory | diferenční | malý zisk, velký úbytek nebo plocha |
| PMOS diody | diferenční | zisk jen $g_{mn}/g_{mp}$, pracovní bod se nastaví sám |
| PMOS proudové zdroje | diferenční | velký zisk, ale výstup nemá určenou úroveň → nutná **CMFB** |
| PMOS zrcadlo | jednoduchý | velký zisk, plný $g_m$; pětitranzistorový OTA |

![Druhy zátěže diferenčního páru](magistr/B2M34NAIO/img/karta-zateze-paru.svg)

*Vlastní obrázek podle [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12)*

PMOS diody, zdroje a zrcadlo [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12), odporová zátěž [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9). Poznámky k zisku diod a k pracovnímu bodu jsou *[vlastní]*.

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4), [[4, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=5), [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6), [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9), [[4, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=10), [[4, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=11), [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Velkosignálová charakteristika

![Převodní charakteristika páru](magistr/B2M34NAIO/img/dif-par-prevod.svg)

*Překresleno podle: [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2) (obr. 3b); mimo přednášky NAIO*

V silné inverzi ([[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), rov. 2; tady pro $K=\frac12\mu C_{ox}\frac WL$):

$$
I_{D1}-I_{D2}=\sqrt{2I_{TAIL}K}\;V_{ID}\sqrt{1-\frac{K}{2I_{TAIL}}V_{ID}^2}
$$

Celý proud se překlopí při $\lvert V_{ID}\rvert=\sqrt{I_{TAIL}/K}=\sqrt2\,(V_{GS}-V_T)$ *[vlastní odvození podle* [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2)*]*. Zkreslení je hlavně 3. harmonická [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3). Linearitu zlepší **degenerační odpory** ve zdrojích: $g_m'=\frac{g_m}{1+g_mR}$ [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4).

Ve slabé inverzi je to $\tanh\!\left(\frac{V_{ID}}{2nU_T}\right)$ [[19, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18), překlopení stačí asi 100–150 mV *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3), [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Diferenční zisk

$$
A_{V1}=g_{m1}\,(r_{o2}\parallel r_{o4})=\left(\frac{g_m}{I_D}\right)_1I_D\,(r_{o2}\parallel r_{o4})
$$

**Odvození:** při vstupu $\pm v_{id}/2$ je společný zdroj střídavá zem. M2 dá do výstupu proud $g_{m2}\frac{v_{id}}{2}$ a M1 přes zrcadlo M3/M4 stejně velký proud ve stejném smyslu. Součet $g_mv_{id}$ teče do $r_{o2}\parallel r_{o4}$ [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14).

![Signálové proudy v páru: proč je zisk plný](magistr/B2M34NAIO/img/karta-par-zisk.svg)

*Vlastní obrázek podle [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13); zeleně napětí, červeně proudy*

![Náhradní obvod OTA (pí model)](magistr/B2M34NAIO/img/karta-ota5-nahradni.svg)

*Vlastní obrázek podle [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14); zeleně napětí, červeně proudy*

**Dvě cesty signálu** [[13, s. 10–11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=10): krátká přímo přes M2, dlouhá přes M1, diodu M3 a M4. Dlouhá cesta má zisk $g_{m1}\left(\frac{1}{g_{m3}}\parallel r_{o1}\right)\cdot g_{m4}(r_{o2}\parallel r_{o4})\approx g_{m1}(r_{o2}\parallel r_{o4})$, tedy stejný. Každá nese polovinu diferenčního vstupu, **zisky se nesčítají na dvojnásobek** [[13, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=11), *[vlastní úvaha]*.

> [!note] Překlep na slidu ze cvičení 007
>
> U dlouhé cesty je $24{,}95\cdot1{,}39\,\mu\cdot(78{,}2\text{k}\parallel10\text{M})=$ „2,29“ [[13, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=11). Správně vychází **2,69** a tomu odpovídá i uvedených 8,6 dB. Celkem 8,6 + 41,4 = 50 dB sedí *[vlastní odvození podle* [[13, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=11)*]*.

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 10–11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=10), [[13, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=11)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Pracovní body a rozsahy

**Rozsah souhlasného vstupu (ICMR), NMOS pár.** Přednáška [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27) s krajními hodnotami prahu:

$$
\begin{gathered}V_{in(min)}=V_{SS}+\sqrt{\frac{I_5}{\beta_1}}+V_{T1max}+V_{DS5(sat)}\\[6pt] V_{in(max)}=V_{DD}-\sqrt{\frac{I_5}{\beta_3}}-\lvert V_{T03}\rvert_{max}+V_{T1min}\end{gathered}
$$

$\beta=K'S$; $\sqrt{I_5/\beta_1}$ je $V_{DSAT}$ jednoho tranzistoru páru, protože jím teče $I_5/2$. Totéž obecně [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27):

$$
\begin{gathered}V_{ICM,min}=V_{SS}+V_{DSAT5}+V_{GS1}\\[6pt] V_{ICM,max}=V_{DD}-\lvert V_{GS3}\rvert-V_{DSAT1}+V_{GS1}\end{gathered}
$$

*Vlastní zobecnění vztahů z [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)*

Dole vypadne ze saturace zdroj M5, nahoře M1 *[vlastní odvození podle* [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)*]*. NMOS pár tedy **nezpracuje signál u země**, PMOS pár u VDD. Oba kraje pokryje jen dvojice komplementárních párů (rail-to-rail vstup) *[mimo podklady předmětu]*.

![Rozsah souhlasného vstupního napětí](magistr/B2M34NAIO/img/ustni-icmr.svg)

*Vlastní obrázek, čísla z příkladu [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)*

**CMRR páru se zrcadlovou zátěží** (*mimo podklady*, zpřesnění):

$$
\begin{gathered}\lvert A_{CM}\rvert\approx\frac{1}{2g_{m3}r_{o5}}\\[6pt] CMRR=\frac{A_{DM}}{A_{CM}}\approx2g_{m1}(r_{o2}\parallel r_{o4})\,g_{m3}r_{o5}\end{gathered}
$$

*Mimo přednášky: vlastní odvození, základ $2g_mR_{ss}$ je na [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*

Proti výsledku přednášky $2g_mR_{ss}$ je navíc činitel $g_{m3}(r_{o2}\parallel r_{o4})$: zrcadlo souhlasné proudy na výstupu ještě odečte. U zkoušky uveď nejdřív $2g_mR_{ss}$. Zlepším ho velkým $r_{o5}$ (dlouhé L, kaskóda) a symetrií páru. Na vyšších kmitočtech klesá, protože $r_{o5}$ přemostí kapacita společného uzlu *[vlastní úvaha]*.

**Vstupní offset** (přednáška [[6, s. 40–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40) má tentýž princip pro kaskódový OTA, viz [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md)):

$$
\begin{gathered}V_{OS}\approx\Delta V_{TH1,2}+\frac{g_{m3}}{g_{m1}}\Delta V_{TH3,4}\\[6pt] +\frac{1}{(g_m/I_D)_1}\left[\left(\frac{\Delta\beta}{\beta}\right)_{1,2}+\left(\frac{\Delta\beta}{\beta}\right)_{3,4}\right]\end{gathered}
$$

*Vlastní odvození, stejný princip jako [[6, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41)*

- **Náhodný:** velká plocha M1/M2, $g_{m3}\ll g_{m1}$ (pár ve WI, zátěž v SI) [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).
- **Systematický:** vznikne, když $V_{DS4}\ne V_{DS3}$. U dvoustupňového OZ se ruší poměrem rozměrů, viz [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md) [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).

**Rychlost přeběhu:** při velkém vstupu teče celý $I_{TAIL}$ do kapacity na výstupu: $SR=I_{TAIL}/C_L$ (obdoba [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)).

**Šířka pásma:** $GBW=\dfrac{g_{m1}}{2\pi C_L}$ [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16), dominantní pól $\dfrac{1}{2\pi(r_{o2}\parallel r_{o4})C_L}$, vedlejší zrcadlový pól asi $\dfrac{g_{m3}}{2\pi\cdot2C_{gs3}}$ s nulou na dvojnásobném kmitočtu [[5, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=22), [[5, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=23).

**Čísla z přednášky:** $r_{out}$ bývá 50–500 kΩ; $g_m$ = 1 mS a 500 kΩ dá G = 500 [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15). Obvod má jeden dominantní pól $\frac{1}{r_{out}C_L}$ a jednotkový zisk na $\omega_T=\frac{g_m}{C_L}$, proto je ve zpětné vazbě **stabilní** [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16). (Na s. 16 je zapsáno $g_m^{-1}C$, to je odpovídající časová konstanta.) *[vlastní úvaha]* Se zpětnou vazbou klesne výstupní odpor na $\frac{r_{out}}{\beta G}$: 500 kΩ, G = 500, $\beta$ = 0,1 → 10 kΩ [[4, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=17). OTA se proto hodí na **kapacitní** zátěž (filtry se spínanými kapacitory), ne na odporovou [[4, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=17).

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16), [[4, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=17)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=22), [[5, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=23), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12), [[6, s. 40–41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## NMOS, nebo PMOS vstup

Celé srovnání je *[mimo podklady předmětu]*.

| | NMOS pár | PMOS pár |
|---|---|---|
| $g_m$ při stejném W/L a I | větší | menší (rozdíl mizí ve WI) |
| Vstupní rozsah | blíž k VDD | blíž k zemi |
| Šum 1/f | větší | obvykle menší |
| Bulk | na substrátu (body efekt) | N-well lze spojit se zdrojem |

## Volby podle cvičení

| Parametr | Volba | Důvod |
|---|---|---|
| IC | ≈ 0,1 (až 0,4) | $g_m/I_D$ ≈ 25–28 V⁻¹, největší zisk na proud |
| $I_D$ | $I_{TAIL}/2$ z rozpočtu ICC | určuje $g_m$, GBW a SR |
| L | 0,4 → 1,6–2 µm | $r_o$ vs. rychlost |

Volby ve cvičení [[12, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=8), [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14), [[12, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=15), [[13, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9).

**Vliv L při pevném W = 14 µm, $I_D$ = 1,4 µA** [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9):

| $L$ [µm] | IC | $g_m/I_D$ [V⁻¹] | $r_{out}$ [MΩ] | $A_{V1}$ |
|---|---|---|---|---|
| 0,4 | 0,1 | 27,6 | 2,6 | 40 dB (≈ 100×) |
| 1,6 | 0,4 | 24,9 | 9,1 | 50 dB (≈ 317×) |
| 2,8 | 0,7 | 23,3 | 15,1 | 53,8 dB (≈ 493×) |

L se zvětší 7×, $g_m/I_D$ klesne jen o 16 %, $r_{out}$ vzroste 5,8× *[vlastní odvození podle* [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)*]*.

**Zdroje ke kapitole**

- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=8), [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14), [[12, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=15)
- [13] BARRI, D. *Operation Amplifier (OpAmp) in ICs*: [[13, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Vlastní řešený příklad (gm/ID)

**Zadání:** VDD = 2,5 V, $I_{TAIL}$ = 2 µA, NMOS HV pár L = 2 µm, $g_m/I_D$ = 25 V⁻¹; pCM W/L = 9,4/10, $g_{m3}$ = 7 µS; zdroj M5 L = 10 µm. Odhady: $V_A$ ≈ 9 V/µm (NMOS), 14 V/µm (PMOS), $V_{TH}$ = 0,6 V pro oba typy, $C_L$ = 2 pF *[vlastní zadání]*.

**1. Transkonduktance páru:** každým tranzistorem teče polovina $I_{TAIL}$, tedy 1 µA.

$$
\begin{aligned}
g_{m1}&=\frac{g_m}{I_D}\,I_D\\[4pt]
&=25\ \mathrm{V}^{-1}\cdot1\ \mu \mathrm{A}\\[4pt]
&=\mathbf{25}\ \mu \mathrm{S}
\end{aligned}
$$

**2. Výstupní odpor** *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*

$$
\begin{aligned}
r_{o2}&=\frac{V_{A2}}{I_D}\\[4pt]
&=\frac{9\cdot2\ \mathrm{V}}{1\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{18}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
r_{o4}&=\frac{V_{A4}}{I_D}\\[4pt]
&=\frac{14\cdot10\ \mathrm{V}}{1\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{140}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
r_{out}&=r_{o2}\parallel r_{o4}\\[4pt]
&=18\parallel140\\[4pt]
&=\mathbf{15{,}9}\ \mathrm{M}\Omega 
\end{aligned}
$$

**3. Zisk** *[vlastní odvození podle* [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14)*]*: omezuje ho menší z odporů, tedy krátký kanál páru.

$$
\begin{aligned}
A_{V1}&=g_{m1}\,r_{out}\\[4pt]
&=25\ \mu \mathrm{S}\cdot15{,}9\ \mathrm{M}\Omega \\[4pt]
&=\mathbf{399}\ (52\ \mathrm{dB})
\end{aligned}
$$

**4. Šířka páru** *[vlastní odvození podle* [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)*]*: pro 25 V⁻¹ vyjde IC = 0,162.

$$
\begin{aligned}
W&=\frac{I_D\,L}{I_\square\,IC}\\[4pt]
&=\frac{1\cdot2}{0{,}3883\cdot0{,}162}\\[4pt]
&=\mathbf{31{,}8}\ \mu \mathrm{m}
\end{aligned}
$$

**5. Potlačení souhlasného signálu** *[vlastní výpočet]*: platí pro ideálně shodný pár, mismatch ho zhorší.

$$
\begin{aligned}
r_{o5}&=\frac{V_{A5}}{I_{TAIL}}\\[4pt]
&=\frac{9\cdot10\ \mathrm{V}}{2\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{45}\ \mathrm{M}\Omega 
\end{aligned}
$$

$$
\begin{aligned}
A_{CM}&=\frac{1}{2\,g_{m3}\,r_{o5}}\\[4pt]
&=\frac{1}{2\cdot7\ \mu \mathrm{S}\cdot45\ \mathrm{M}\Omega }\\[4pt]
&=\mathbf{1}{,}6\cdot10^{-3}
\end{aligned}
$$

$$
\begin{aligned}
CMRR&=\frac{A_{V1}}{A_{CM}}\\[4pt]
&=\frac{399}{1{,}6\cdot10^{-3}}\\[4pt]
&=\mathbf{2}{,}5\cdot10^5\ (108\ \mathrm{dB})
\end{aligned}
$$

**6. Rozsah souhlasného vstupu** *[vlastní odvození podle* [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)*]*: ve slabé inverzi beru $V_{GS1}\approx V_{TH}$ = 0,6 V, dále $\lvert V_{GS3}\rvert$ ≈ 0,86 V.

$$
\begin{aligned}
V_{min}&=V_{DSAT5}+V_{GS1}\\[4pt]
&=0{,}24+0{,}6\\[4pt]
&=\mathbf{0{,}84}\ \mathrm{V}
\end{aligned}
$$

$$
\begin{aligned}
V_{max}&=V_{DD}-\lvert V_{GS3}\rvert-V_{DSAT1}+V_{GS1}\\[4pt]
&=2{,}5-0{,}86-0{,}11+0{,}6\\[4pt]
&=\mathbf{2{,}13}\ \mathrm{V}
\end{aligned}
$$

**7. Rychlost** *[vlastní odvození podle* [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)*]*

$$
\begin{aligned}
GBW&=\frac{g_{m1}}{2\pi\,C_L}\\[4pt]
&=\frac{25\ \mu \mathrm{S}}{2\pi\cdot2\ \mathrm{pF}}\\[4pt]
&=\mathbf{2{,}0}\ \mathrm{MHz}
\end{aligned}
$$

$$
\begin{aligned}
SR&=\frac{I_{TAIL}}{C_L}\\[4pt]
&=\frac{2\ \mu \mathrm{A}}{2\ \mathrm{pF}}\\[4pt]
&=\mathbf{1}\ \mathrm{V}/\mu \mathrm{s}
\end{aligned}
$$

**8. Offset** pro předpoklad $A_{VT}$ = 5 mV·µm *[vlastní odvození podle* [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37)*]*: rozhoduje pár, zátěž skoro nic.

$$
\begin{aligned}
\sigma_{1{,}2}&=\frac{A_{VT}}{\sqrt{W_1L_1}}\\[4pt]
&=\frac{5}{\sqrt{31{,}8\cdot2}}\\[4pt]
&=\mathbf{0{,}63}\ \mathrm{mV}
\end{aligned}
$$

$$
\begin{aligned}
\sigma_{3{,}4}&=\frac{A_{VT}}{\sqrt{W_3L_3}}\\[4pt]
&=\frac{5}{\sqrt{9{,}4\cdot10}}\\[4pt]
&=\mathbf{0{,}52}\ \mathrm{mV}
\end{aligned}
$$

$$
\begin{aligned}
\sigma&=\sqrt{\sigma_{1{,}2}^2+\left(\frac{g_{m3}}{g_{m1}}\,\sigma_{3{,}4}\right)^2}\\[4pt]
&=\sqrt{0{,}63^2+\left(\frac{7}{25}\cdot0{,}52\right)^2}\\[4pt]
&=\mathbf{0{,}64}\ \mathrm{mV}
\end{aligned}
$$

**Zdroje ke kapitole**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
