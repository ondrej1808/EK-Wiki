# 4 – Diferenční pár

*Zdroj: [cvičení 005, s. 7–28](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=7); `006_OpAmp_60dB.pdf` s. 3–28; [IAS-OTA (IASA), s. 2–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2) (IASA). **Hlavní zdroj:** přednáška [`04 Diferenční pár` s. 2–17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2), ICMR a SR [`05` s. 25–27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).*

> **⚡ Rychlé shrnutí**
>
> - Zdroj M5 dává stálý proud, pár M1/M2 ho dělí podle $V_{id}$, zrcadlo M3/M4 obě poloviny sečte.
> - Zisk $A_v=g_{m1}(r_{ds2}\parallel r_{ds4})$, $CMRR\approx2g_mR_{ss}$.
> - $GB=\frac{g_{m1}}{C_L}$, $SR=\frac{I_5}{C_L}$, jediný dominantní pól, proto je OTA stabilní.
> - ICMR: dole $V_{DS5(sat)}+V_{GS1}$, nahoře $V_{DD}-\lvert V_{GS3}\rvert+V_{T1}$.
> - Offset určuje hlavně vstupní pár: velká plocha a slabá inverze.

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

## Funkce

![Diferenční pár s aktivní zátěží](magistr/B2M34NAIO/img/diferencni-par.svg)

*Zdroj: [04, s. 13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)*

- **M5** dodává konstantní $I_{TAIL}$, pár **M1/M2** ho dělí podle $V_{ID}=V_{IN+}-V_{IN-}$.
- V klidu teče každou větví $I_{TAIL}/2$.
- **M3/M4** převrátí proud levé větve doprava, takže se na výstupu **sečtou obě poloviny** signálu a výstup je jednoduchý (single-ended).
- Souhlasný signál jen posouvá společný zdroj, proud se nemění, proto se potlačí.

**Proč ne jednoduchý zesilovač ([04 s. 2](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=2), 9):** jednoduchý stupeň zesílí i rušení na vstupu a z napájení. Diferenční pár má velký CMRR a PSRR, stejný zisk jako jednoduchý stupeň a stálý odběr. Nevýhoda: víc součástek a nutná shoda, nehodí se pro diskrétní stavbu.

## Odvození z přednášky: pár s odpory (04 s. 4–10)

**📖 Slidy:** [04, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4)

Vstupy $V_{1,2}=V_{cm}\pm\frac{V_{id}}2$, společný zdroj $V_c$, $I_D=k_0\frac WL(V_{GS}-V_t)^2$, $k_0=\frac{\mu C_{ox}}2$, zdroj proudu $2I_d$.

1. Rozdíl proudů: $a^2-b^2=(a-b)(a+b)$, kde $a-b=V_{id}$ a $a+b=2(V_{cm}-V_c-V_t)$:

$$
\Delta V_o=R\,\Delta I=2Rk_0\frac WL(V_{cm}-V_c-V_t)V_{id}
$$

*Zdroj: [04, s. 5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=5)*

2. Protože $g_m=2k_0\frac WL(V_{GS}-V_t)=2\sqrt{k_0\frac WLI_d}$, vyjde **$G=R\,g_m$** (diferenční výstup, [04, s. 6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6)).
3. **Souhlasný signál:** oba tranzistory jdou spolu, zdroj má odpor $R_{ss}$ a každá polovina „vidí“ $2R_{ss}$:

$$
\frac{v_o}{v_{cm}}=\frac{R\,g_m}{1+2g_mR_{ss}}\approx\frac{R}{2R_{ss}},\qquad \boxed{CMRR\approx2g_mR_{ss}}
$$

*Zdroj: [04, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*

**Příklad ([04, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=10)):** $g_m$ = 1 mS, R = 10 kΩ → G = 10. S aktivní zátěží místo odporů vyjde 100 i víc ([04, s. 11](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=11)), CMRR snadno 1000 (60 dB).

### Druhy zátěže (04 s. 12)

**📖 Slidy:** [04, s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12)

| Zátěž | Výstup | Vlastnost |
|---|---|---|
| odpory | diferenční | malý zisk, velký úbytek nebo plocha |
| PMOS diody | diferenční | zisk jen $g_{mn}/g_{mp}$, pracovní bod se nastaví sám |
| PMOS proudové zdroje | diferenční | velký zisk, ale výstup nemá určenou úroveň → nutná **CMFB** |
| PMOS zrcadlo | jednoduchý | velký zisk, plný $g_m$; pětitranzistorový OTA |

## Velkosignálová charakteristika

![Převodní charakteristika páru](magistr/B2M34NAIO/img/dif-par-prevod.svg)

*Překresleno podle: [IAS-OTA (IASA), s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2) (obr. 3b); mimo přednášky NAIO*

V silné inverzi ([IAS-OTA (IASA), s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), rov. 2; tady pro $K=\frac12\mu C_{ox}\frac WL$):

$$
I_{D1}-I_{D2}=\sqrt{2I_{TAIL}K}\;V_{ID}\sqrt{1-\frac{K}{2I_{TAIL}}V_{ID}^2}
$$

*Zdroj: [IAS-OTA (IASA), s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), rov. 2*

Celý proud se překlopí při $\lvert V_{ID}\rvert=\sqrt{I_{TAIL}/K}=\sqrt2\,V_{OV}$. Zkreslení je hlavně 3. harmonická ([IAS-OTA (IASA), s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)). Linearitu zlepší **degenerační odpory** ve zdrojích: $g_m'=\frac{g_m}{1+g_mR}$ ([IAS-OTA (IASA), s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4)).

Ve slabé inverzi je to $\tanh\!\left(\frac{V_{ID}}{2nU_T}\right)$, překlopení stačí asi 100–150 mV (*mimo podklady*).

## Diferenční zisk

$$
A_{V1}=g_{m1}\,(r_{o2}\parallel r_{o4})=\left(\frac{g_m}{I_D}\right)_1I_D\,(r_{o2}\parallel r_{o4})
$$

*Zdroj: [04, s. 13–15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13); [05, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*

**Odvození:** při vstupu $\pm v_{id}/2$ je společný zdroj střídavá zem. M2 dá do výstupu proud $g_{m2}\frac{v_{id}}{2}$ a M1 přes zrcadlo M3/M4 stejně velký proud ve stejném smyslu. Součet $g_mv_{id}$ teče do $r_{o2}\parallel r_{o4}$.

**Dvě cesty signálu** ([cvičení 007, s. 10–11](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=10); cvičení 006 s. 28): krátká přímo přes M2, dlouhá přes M1, diodu M3 a M4. Dlouhá cesta má zisk $g_{m1}\left(\frac{1}{g_{m3}}\parallel r_{o1}\right)\cdot g_{m4}(r_{o2}\parallel r_{o4})\approx g_{m1}(r_{o2}\parallel r_{o4})$, tedy stejný. Každá nese polovinu diferenčního vstupu, **zisky se nesčítají na dvojnásobek**.

> [!note] Překlep na slidu 006 s. 28 (a 007 s. 11)
>
> U dlouhé cesty je $24{,}95\cdot1{,}39\,\mu\cdot(78{,}2\text{k}\parallel10\text{M})=$ „2,29“. Správně vychází **2,69** a tomu odpovídá i uvedených 8,6 dB. Celkem 8,6 + 41,4 = 50 dB sedí.

## Pracovní body a rozsahy

**Rozsah souhlasného vstupu (ICMR), NMOS pár.** [Přednáška 05 (s. 27)](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27) s krajními hodnotami prahu:

$$
V_{in(min)}=V_{SS}+\sqrt{\frac{I_5}{\beta_1}}+V_{T1max}+V_{DS5(sat)},\qquad V_{in(max)}=V_{DD}-\sqrt{\frac{I_5}{\beta_3}}-\lvert V_{T03}\rvert_{max}+V_{T1min}
$$

*Zdroj: [05, s. 27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)*

$\beta=K'S$; $\sqrt{I_5/\beta_1}$ je $V_{DSAT}$ jednoho tranzistoru páru, protože jím teče $I_5/2$. Totéž obecně:

$$
V_{ICM,min}=V_{SS}+V_{DSAT5}+V_{GS1},\qquad V_{ICM,max}=V_{DD}-\lvert V_{GS3}\rvert-V_{DSAT1}+V_{GS1}
$$

*Vlastní zobecnění vztahů z [05, s. 27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)*

Dole vypadne ze saturace zdroj M5, nahoře M1. NMOS pár tedy **nezpracuje signál u země**, PMOS pár u VDD. Oba kraje pokryje jen dvojice komplementárních párů (rail-to-rail vstup).

**CMRR páru se zrcadlovou zátěží** (*mimo podklady*, zpřesnění):

$$
\lvert A_{CM}\rvert\approx\frac{1}{2g_{m3}r_{o5}},\qquad CMRR=\frac{A_{DM}}{A_{CM}}\approx2g_{m1}(r_{o2}\parallel r_{o4})\,g_{m3}r_{o5}
$$

*Mimo přednášky: vlastní odvození, základ $2g_mR_{ss}$ je na [04, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*

Proti výsledku přednášky $2g_mR_{ss}$ je navíc činitel $g_{m3}(r_{o2}\parallel r_{o4})$: zrcadlo souhlasné proudy na výstupu ještě odečte. U zkoušky uveď nejdřív $2g_mR_{ss}$. Zlepším ho velkým $r_{o5}$ (dlouhé L, kaskóda) a symetrií páru. Na vyšších kmitočtech klesá, protože $r_{o5}$ přemostí kapacita společného uzlu.

**Vstupní offset** (přednáška [06 s. 40–41](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40) má tentýž princip pro kaskódový OTA, viz [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md)):

$$
V_{OS}\approx\Delta V_{TH1,2}+\frac{g_{m3}}{g_{m1}}\Delta V_{TH3,4}+\frac{1}{(g_m/I_D)_1}\left[\left(\frac{\Delta\beta}{\beta}\right)_{1,2}+\left(\frac{\Delta\beta}{\beta}\right)_{3,4}\right]
$$

*Vlastní odvození, stejný princip jako [06, s. 41](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41)*

- **Náhodný:** velká plocha M1/M2, $g_{m3}\ll g_{m1}$ (pár ve WI, zátěž v SI).
- **Systematický:** vznikne, když $V_{DS4}\ne V_{DS3}$. U dvoustupňového OZ se ruší poměrem rozměrů, viz [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).

**Rychlost přeběhu:** při velkém vstupu teče celý $I_{TAIL}$ do kapacity na výstupu: $SR=I_{TAIL}/C_L$ (obdoba [05, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)).

**Šířka pásma:** $GBW=\dfrac{g_{m1}}{2\pi C_L}$, dominantní pól $\dfrac{1}{2\pi(r_{o2}\parallel r_{o4})C_L}$, vedlejší zrcadlový pól asi $\dfrac{g_{m3}}{2\pi\cdot2C_{gs3}}$ s nulou na dvojnásobném kmitočtu.

**[Přednáška 04 (s. 13–17)](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13):** $r_{out}$ bývá 50–500 kΩ; $g_m$ = 1 mS a 500 kΩ dá G = 500. Obvod má jeden dominantní pól $\frac{1}{r_{out}C_L}$ a jednotkový zisk na $\omega_T=\frac{g_m}{C_L}$, proto je ve zpětné vazbě **stabilní**. (Na s. 16 je zapsáno $g_m^{-1}C$, to je odpovídající časová konstanta.) Se zpětnou vazbou klesne výstupní odpor na $\frac{r_{out}}{\beta G}$: 500 kΩ, G = 500, $\beta$ = 0,1 → 10 kΩ. OTA se proto hodí na **kapacitní** zátěž (filtry se spínanými kapacitory), ne na odporovou.

## NMOS, nebo PMOS vstup

*Mimo podklady.*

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

*Zdroj: [cvičení 005, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=8); [cvičení 005, s. 15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=15); [cvičení 007, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=4)*

**Vliv L při pevném W = 14 µm, $I_D$ = 1,4 µA** ([cvičení 007, s. 9](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C07-oz-80db.pdf&page=9); cvičení 006 s. 17):

| $L$ (µm) | IC | $g_m/I_D$ (V⁻¹) | $r_{out}$ (MΩ) | $A_{V1}$ |
|---|---|---|---|---|
| 0,4 | 0,1 | 27,6 | 2,6 | 40 dB (≈ 100×) |
| 1,6 | 0,4 | 24,9 | 9,1 | 50 dB (≈ 317×) |
| 2,8 | 0,7 | 23,3 | 15,1 | 53,8 dB (≈ 493×) |

L se zvětší 7×, $g_m/I_D$ klesne jen o 16 %, $r_{out}$ vzroste 5,8×.

## Vlastní řešený příklad (gm/ID)

**Zadání:** VDD = 2,5 V, $I_{TAIL}$ = 2 µA, NMOS HV pár L = 2 µm, $g_m/I_D$ = 25 V⁻¹; pCM W/L = 9,4/10, $g_{m3}$ = 7 µS; zdroj M5 L = 10 µm. Odhady: $V_A$ ≈ 9 V/µm (NMOS), 14 V/µm (PMOS), $V_{TH}$ = 0,6 V pro oba typy, $C_L$ = 2 pF.

1. $I_D=1$ µA, $g_{m1}=25$ µS.
2. $r_{o2}=18/1\,\mu=18$ MΩ, $r_{o4}=140$ MΩ → paralelně 15,9 MΩ.
3. $A_{V1}=25\cdot15{,}9=399$ → **52 dB**. Zisk omezuje kratší z tranzistorů, tedy pár.
4. W páru: IC pro 25 V⁻¹ vyjde 0,16 → $W=\frac{1\cdot2}{0{,}3883\cdot0{,}162}=31{,}8$ µm.
5. $r_{o5}=90/2\,\mu=45$ MΩ, $A_{CM}=\frac{1}{2\cdot7\,\mu\cdot45\,\text{M}}=1{,}6\cdot10^{-3}$ → **CMRR ≈ 108 dB** (ideálně shodný pár; mismatch ho zhorší).
6. $V_{ICM,min}=0{,}24+0{,}6=0{,}84$ V; $V_{ICM,max}=2{,}5-0{,}86-0{,}11+0{,}6=2{,}13$ V ($V_{GS1}\approx V_{TH}$ ve WI, $\lvert V_{GS3}\rvert\approx0{,}86$ V).
7. $GBW=\frac{25\,\mu}{2\pi\cdot2\,\text{p}}=2{,}0$ MHz, $SR=\frac{2\,\mu}{2\,\text{p}}=1$ V/µs.
8. Offset pro $A_{VT}$ = 5 mV·µm (předpoklad): pár $5/\sqrt{31{,}8\cdot2}=0{,}63$ mV, zátěž $5/\sqrt{9{,}4\cdot10}=0{,}52$ mV, celkem $\sigma\approx\sqrt{0{,}63^2+(0{,}52\cdot\frac{7}{25})^2}=0{,}64$ mV. Rozhoduje vstupní pár, zátěž skoro nic.
