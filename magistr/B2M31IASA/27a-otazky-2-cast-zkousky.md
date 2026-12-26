# Otázky ke 2. části zkoušky: 1–20

Znění otázek je přesně podle vyučujícího (`moodle/00_otazky_ke_2_casti_zkousky.txt`). Odpovědi jsou sestavené z přednášek, u každé je zdroj. Co v podkladech není, je označené. Pokračování: [otázky 21–41](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

**Jak text používat:** rámeček ⚡ Rychlá odpověď je to, co napsat do testu (u kreslicích otázek i co nakreslit a popsat). Část 📝 Vysvětlení obsahuje schémata, odvození, příklady a na konci zdroj se stranou.

**Simulace s kuličkami** (jak v zapojení tečou proudy): [zrcadla](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md), [diferenční pár](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md), [TIA](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md), [kvadrátor](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md), [nábojová pumpa](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F21-nabojove-pumpy.md), [spínaný kapacitor](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F23-sc-obvody.md), [SI buňka](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

**Značení:** $U_T = kT/q$ je teplotní napětí (25,85 mV při 300 K), $U_{T0}$ prahové napětí tranzistoru MOS, $U_{BE}$ ($U_{EB}$) napětí báze–emitor, $n$ činitel sklonu ve slabé inverzi, $IC$ inverzní faktor, $g_m$ strmost (transkonduktance), $p$ Laplaceův operátor, $f_c$ mezní kmitočet sítě nebo hodinový kmitočet SC obvodů, $f_T$ tranzitní kmitočet, $SR$ rychlost přeběhu (slew rate, největší rychlost změny výstupního napětí $du/dt$, ve V/µs), $G_I$ přenos ideální operační sítě, φ₁ a φ₂ fáze hodin, $D$ vstupní číslo převodníku.

<!-- jen web, PDF blok přeskočí; nechat na jednom řádku --><div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;"><strong>🎧 Audio přehled – BJT vs. MOSFET (saturace, Earlyho jev, modulace délky kanálu, slabá/silná inverze · 6:47)</strong><br><audio controls preload="metadata" style="width:100%;margin-top:0.5em;" src="magistr/B2M31IASA/audio/bjt-vs-mosfet-saturace.m4a">Váš prohlížeč nepodporuje přehrávání audia. <a href="magistr/B2M31IASA/audio/bjt-vs-mosfet-saturace.m4a">Stáhnout audio (.m4a)</a></audio></div>

## Připomenutí: bipolární tranzistor (BJT)

**Shockleyho rovnice** (přechod PN): $I = I_S\left(e^{U/nU_T}-1\right)$, $U_T = kT/q \approx$ 26 mV. V propustném směru (nad asi 100 mV) se −1 zanedbá. V tranzistoru se tak chová přechod B–E, výsledný proud ale teče kolektorem ([BJT, s. 6–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6) (zjednodušeno); Earlyho napětí [s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)):

$$
I_C = I_S\,e^{U_{BE}/U_T}\left(1+\frac{U_{CE}}{U_A}\right),\qquad U_{BE} = U_T\ln\frac{I_C}{I_S},\qquad I_C = \beta I_B
$$

$I_S = J_SA$ je saturační proud (roste s plochou emitoru $A$), $U_A$ Earlyho napětí. $U_{BE}$ bývá 0,6–0,7 V, na desetinásobek proudu vzroste o 60 mV a s teplotou klesá asi o 2 mV/K.

| Režim (NPN) | Přechod B–E | Přechod B–C | Co platí | Použití |
|---|---|---|---|---|
| **aktivní** | propustně | závěrně | $I_C = \beta I_B$, téměř nezávisí na $U_{CE}$ | zesilovač, zrcadlo |
| **saturace** | propustně | propustně | $U_{CE} = U_{CE,sat}\approx$ 0,2 V, $I_C < \beta I_B$ | sepnutý spínač |
| **závěrný** | závěrně | závěrně | $I_C\approx0$ | rozepnutý spínač |
| **inverzní** | závěrně | propustně | prohozený C a E, malé $\beta_R$ | téměř se nepoužívá |

| Graf | Malý signál a saturační napětí |
|---|---|
| Graf: ![Výstupní charakteristiky BJT](magistr/B2M31IASA/img/prip_bjt.svg) | **Aktivní režim:** $g_m = I_C/U_T\approx40\,I_C$, $r_\pi = \beta/g_m$, $r_o = U_A/I_C$. Příklad: $I_C$ = 1 mA, $\beta$ = 100, $U_A$ = 100 V → $g_m$ = 39 mS, $r_\pi$ = 2,6 kΩ, $r_o$ = 100 kΩ. **PNP:** totéž s opačnými znaménky napětí a proudů. **$U_{CE,sat}$** (saturační napětí) = zbytkové $U_{CE}$ sepnutého tranzistoru, asi **0,1–0,3 V**. Oba přechody vedou a jejich napětí se odečtou: $U_{CE,sat} = U_{BE}-U_{BC}$, např. 0,7 − 0,5 = 0,2 V. Je to zároveň **nejmenší $U_{CE}$**, při kterém zrcadlo nebo zesilovač ještě funguje; pod ním $I_C$ prudce klesá. Na $U_{BE}$ skoro nezávisí, s $I_C$ mírně roste. Obdoba u MOSFETu: $U_{DS,sat}$. *(vlastní graf, podle: [BJT, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14))* |

**Earlyho jev** (modulace šířky báze): $I_C$ mírně roste s $U_{CE}$, i když se $U_{BE}$ nemění.

| Earlyho napětí | Příčina a důsledky |
|---|---|
| Graf: ![Určení Earlyho napětí z charakteristik](magistr/B2M31IASA/img/prip_early.svg) | **Příčina:** větší $U_{CE}$ → širší vyprázdněná oblast závěrně pólovaného přechodu B–C → užší báze → strmější spád koncentrace elektronů → větší $I_C$. **$U_A$:** prodloužené charakteristiky se protnou v $U_{CE} = -U_A$ (desítky až stovky V). **Důsledek:** konečný $r_o\approx U_A/I_C$, tedy chyba zrcadel (řeší kaskoda, Wilson) a největší zesílení stupně $g_mr_o = U_A/U_T$. **MOSFET:** obdobou je modulace délky kanálu, $\lambda\approx1/U_A$; delší kanál ji zmenší. *(vlastní graf, podle: [BJT, s. 14](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14))* |

*Opakování:* podle kapitol [1](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F01-model-diody.md), [2](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F02-model-bipolarniho-tranzistoru.md) a [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md); tabulka režimů, malosignálové vztahy, $U_{CE,sat}$, důsledky Earlyho jevu a příklad jsou doplněné z obecných znalostí.

## Připomenutí: MOSFET

Popisují ho **dvě nezávislé otázky:** jak silný je kanál u source (určuje $U_{GS}$ → **inverze**) a jestli kanál sahá až k drainu (určuje $U_{DS}$ → **odporový režim nebo saturace**).

![](magistr/B2M31IASA/img/prip_mos.svg)

*Vlastní graf, podle: [Micropower, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=9); [s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12)*

| Režim (silná inverze, $K' = \mu C_{ox}$) | Podmínka | Proud | Použití |
|---|---|---|---|
| **odporový** (lineární, triodový) | $U_{DS} < U_{GS}-U_{T0}$ | $I_D = K'\frac WL\left[(U_{GS}-U_{T0})U_{DS}-\frac{U_{DS}^2}{2}\right]$ | spínač, řízený odpor |
| **saturace** | $U_{DS} \ge U_{GS}-U_{T0}$ | $I_D = \frac{K'}{2}\frac WL(U_{GS}-U_{T0})^2(1+\lambda U_{DS})$ | zesilovač, zrcadlo |

| Inverze (v saturaci) | Slabá | Střední | Silná |
|---|---|---|---|
| $IC = I_D/I_{lim}$ | < 0,1 | 0,1–10 | > 10 |
| $U_{GS}-U_{T0}$ (pro $n$ = 1,3) | pod −0,07 V | −0,07 až 0,2 V | nad 0,2 V |
| proud způsobuje | difuze | difuze i drift | drift |
| závislost $I_D$ na $U_{GS}$ | exponenciální (jako BJT) | přechod mezi nimi | kvadratická |
| $g_m$ | $\frac{I_D}{nU_T}$ | mezi nimi | $\frac{2I_D}{U_{GS}-U_{T0}} = \sqrt{2K'\frac WLI_D}$ |
| saturace od $U_{DS,sat}$ | asi 0,1 V ($4U_T$) | mezi nimi | $U_{GS}-U_{T0}$ |
| výhoda | největší $g_m/I_D$, malý příkon | kompromis | rychlost, přesná zrcadla |

- **Inverzní faktor:** $I_{lim} = 2nU_T^2K'\frac WL$. Režim se volí proudem a poměrem $W/L$.
- **Jeden vzorec pro vše (EKV, saturace):** $I_D = I_{lim}\ln^2\left(1+e^{(U_{GS}-U_{T0})/2nU_T}\right)$. V tabulce proudů a $g_m$ pro silnou inverzi je $n\approx1$.
- **Nepleť si:** $U_T = kT/q$ je **teplotní** napětí (26 mV při 300 K, roste o 0,086 mV/K), $U_{T0}$ **prahové** napětí (threshold, desetiny voltu, vlastnost tranzistoru).
- **$U_{DS,sat}$** (saturační napětí, obdoba $U_{CE,sat}$) = nejmenší $U_{DS}$, při kterém je MOSFET v saturaci: kanál se u drainu právě zaškrtí a proud dál skoro neroste. Silná inverze: $U_{DS,sat} = U_{GS}-U_{T0} = \sqrt{\frac{2I_D}{K'W/L}}$, slabá: asi $4U_T\approx0{,}1$ V. Příklad: $I_D$ = 100 µA, $K'\frac WL$ = 2 mA/V² → 0,32 V.
- **Hlavní rozdíl:** $U_{CE,sat}$ je skoro pevné (asi 0,2 V), $U_{DS,sat}$ si volí návrhář: širší kanál ($W/L$) nebo menší proud ho zmenší.
- **Pozor na slovo saturace:** u BJT je to sepnutý spínač (malé $U_{CE}$), u MOSFETu naopak zesilovací režim (velké $U_{DS}$). Aktivnímu režimu BJT odpovídá saturace MOSFETu.
- **Závěrný stav:** v jednoduchém modelu je pod $U_{T0}$ proud nulový, ve skutečnosti tam začíná slabá inverze. **PMOS:** opačná znaménka.

*Opakování:* podle kapitol [5](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F05-model-mosfet-semiempiricky-ekv-a-bsim-sr.md) a [20](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F20-mikroprikonove-obvody-a-reference.md) a otázky 21; meze $U_{GS}$ jsou spočítané z EKV vzorce, použití a srovnání $U_{DS,sat}$ s $U_{CE,sat}$ je doplněné.

### Definice prahového napětí $U_{T0}$ (threshold)

Proud při prahu neskočí, roste plynule. Proto je definic víc a na stejném tranzistoru dají hodnoty lišící se o desítky mV.

| Definice | Co říká | Kde se používá |
|---|---|---|
| **Zjednodušená** | $U_{GS}$, od kterého vznikne vodivý kanál a tranzistor „se otevře“ | první přiblížení, spínače |
| **Fyzikální** (silná inverze) | $U_{GS}$, při kterém je u povrchu stejně indukovaných nosičů, kolik je majoritních nosičů v substrátu; povrchový potenciál je $2\varphi_F$ | teorie, výpočet z technologie |
| **Modelová** (EKV) | $U_G$, při kterém je pinch-off napětí $U_P\approx\frac{U_G-U_{T0}}{n}$ nulové; střed střední inverze, $IC = \ln^22\approx0{,}5$ | simulace, ruční návrh |
| **1. Extrapolace v odporovém režimu** | malé $U_{DS}$ (asi 50 mV), tečna k $I_D(U_{GS})$ v místě největšího $g_m$; průsečík s osou minus $U_{DS}/2$ | měření |
| **2. Extrapolace v saturaci** | přímka proložená $\sqrt{I_D}(U_{GS})$; průsečík s osou | měření, kvadratický model |
| **3. Konstantní proud** | $U_{GS}$, při kterém teče smluvený proud, např. $I_D$ = 100 nA · $W/L$ | rychlé výrobní měření |

![Tři měřicí definice na jednom modelovém tranzistoru se zadaným prahem 0,45 V](magistr/B2M31IASA/img/prip_ut0.svg)

*Mimo přednášky (vlastní graf); náběh proudu kolem prahu: [MOSFET, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9)*

Metoda 1 dá po odečtení $U_{DS}/2$ asi 0,47 V, metoda 2 dá 0,45 V a metoda 3 dá 0,41 V. **U hodnoty prahu proto vždy uveď i metodu.**

**Fyzikální výpočet:** $U_{T0} = U_{FB}+2\varphi_F+\gamma\sqrt{2\varphi_F}$, kde $U_{FB}$ je napětí rovných pásem, $\varphi_F = U_T\ln\frac{N_A}{n_i}$ Fermiho potenciál substrátu a $\gamma = \frac{\sqrt{2q\varepsilon_{Si}N_A}}{C_{ox}}$ substrátový činitel.

**Skutečný práh $U_{Th}$ není konstanta:**

- **Substrátový jev:** napětí source–substrát ho zvětší, $U_{Th} = U_{T0}+\gamma\left(\sqrt{2\varphi_F+U_{SB}}-\sqrt{2\varphi_F}\right)$. Nula v indexu $U_{T0}$ znamená $U_{SB} = 0$.
- **DIBL:** u krátkého kanálu ho zmenší napětí drainu (člen $-\sigma U_{DS}$).
- **Teplota:** klesá asi o 1–2 mV/K.

*Zdroj:* fyzikální definice [`MOSoperation.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4) s. [4](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4), pinch-off napětí [`EKVvsBSIMoverview26.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7) s. [7](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7), DIBL kapitola [5](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F05-model-mosfet-semiempiricky-ekv-a-bsim-sr.md). **Mimo podklady:** měřicí metody, fyzikální výpočet, substrátový jev a teplota; graf je vypočtený z modelu EKV ($n$ = 1,3).

## Připomenutí: základní zapojení tranzistoru

**Název určuje společná elektroda** = ta, na kterou nejde vstup ani z ní výstup; pro signál je uzemněná (zem nebo stálé napětí, i $+U_{CC}$). Tranzistor vždy řídí $U_{BE}$ ($U_{GS}$) a odpovídá proudem $I_C$ ($I_D$), rezistor z proudu udělá napětí. PNP a PMOS jsou stejná zapojení **otočená vzhůru nohama**: emitor (source) je nahoře u $+U_{CC}$.

![Základní zapojení BJT, nahoře NPN, dole PNP](magistr/B2M31IASA/img/prip_zap_bjt.svg)

*Mimo přednášky*

![Základní zapojení MOSFET, nahoře NMOS, dole PMOS](magistr/B2M31IASA/img/prip_zap_mos.svg)

*Mimo přednášky*

Červeně je vstupní signál, modře výstupní. Vstup už obsahuje stejnosměrné předpětí, $U_B$ a $U_G$ jsou stálá napětí.

### Co se v zapojení děje a jaké má vlastnosti

Když **vstupní napětí vzroste:**

| Zapojení | NPN (NMOS) | PNP (PMOS) |
|---|---|---|
| **SE (CS)** | $U_{BE}$ ↑ → $I_C$ ↑ → větší úbytek na $R_C$ → $U_C$ **klesne** | $U_{EB}$ ↓ → $I_C$ ↓ → menší úbytek na $R_C$ (proti zemi) → $U_C$ **klesne** |
| **SC (CD), sledovač** | emitor jde za bází: $U_E = U_B-0{,}7$ V → **vzroste** stejně | $U_E = U_B+0{,}7$ V → **vzroste** stejně |
| **SB (CG)** | $U_{BE}$ ↓ → $I_C$ ↓ → menší úbytek na $R_C$ → $U_C$ **vzroste** | $U_{EB}$ ↑ → $I_C$ ↑ → větší úbytek na $R_C$ (proti zemi) → $U_C$ **vzroste** |

**Vlastnosti pro malý signál** (stejné pro N i P):

| | SE (CS) | SC (CD) | SB (CG) |
|---|---|---|---|
| Vstup → výstup | B → C (G → D) | B → E (G → S) | E → C (S → D) |
| Napěťové zesílení $A_u$ | $-g_m(R_C\parallel r_o)$, velké, **otáčí fázi** | $\frac{g_mR_E}{1+g_mR_E}\approx1$ | $+g_m(R_C\parallel r_o)$, velké, neotáčí |
| Proudové zesílení | $\beta$ | $\beta+1$ | $\alpha = \frac{\beta}{\beta+1}\approx1$ |
| Vstupní odpor BJT | $r_\pi$ (střední) | $r_\pi+(\beta+1)R_E$ (**velký**) | $\approx1/g_m$ (**malý**) |
| Vstupní odpor MOSFET | ∞ (hradlo) | ∞ (hradlo) | $\approx1/g_m$ (**malý**) |
| Výstupní odpor | $R_C\parallel r_o$ (velký) | $\approx1/g_m$ (**malý**) | $\approx R_C$ (velký) |
| Použití | hlavní zesilovací stupeň | oddělení, buzení zátěže | kaskoda, vstup pro proud |

U MOSFETu platí tytéž vztahy s $R_D$ místo $R_C$ a $R_S$ místo $R_E$.

| Příklad | SE (CS) | SC (CD) | SB (CG) |
|---|---|---|---|
| **BJT:** $I_C$ = 1 mA, $\beta$ = 100, $U_A$ = 100 V, $R_C = R_E$ = 5 kΩ | $A_u$ = −184, $R_{in}$ = 2,6 kΩ, $R_{out}$ = 4,8 kΩ | $A_u$ = 0,995, $R_{in}\approx$ 0,5 MΩ, $R_{out}\approx$ 25 Ω | $A_u$ = +184, $R_{in}\approx$ 26 Ω |
| **MOSFET:** $I_D$ = 100 µA, $K'\frac WL$ = 2 mA/V², $R_D = R_S$ = 10 kΩ, $r_o\to\infty$ | $A_u$ = −6,3 | $A_u$ = 0,86, $R_{out}$ = 1,4 kΩ | $A_u$ = +6,3, $R_{in}$ = 1,6 kΩ |

- **BJT a MOSFET:** při stejném proudu má BJT mnohem větší $g_m$, proto víc zesiluje a jeho sledovač je bližší jedné. MOSFET zase nebere proud do hradla.
- **Sledovač s MOSFETem** má $U_S = U_G-U_{GS}$, kde $U_{GS}$ závisí na proudu. Substrátový jev zesílení ještě trochu zmenší.
- **Kde to v otázkách potkáš:** SE/CS je zesilovací stupeň OZ (ot. 23), SC výstupní sledovač a SB vstup −IN transimpedančního zesilovače (ot. 17), CG horní tranzistor kaskody (ot. 10).
- **Paměťová pomůcka:** SE zesílí a otočí, SC jen zopakuje a posílí proud, SB zesílí napětí a neotočí.

*Opakování:* **mimo podklady**, obecné znalosti; zkratky SE, SC a SB = společný emitor, kolektor a báze, u MOSFETu CS, CD a CG = common source, drain a gate. SC v této kapitole neznamená spínané kapacitory.

## 1. Proudový přenos: motivace a srovnání

> **Znění:** Obvody s proudovým přenosem: uveďte motivaci a důvody uplatnění proudového přenosu, zejména v porovnání s napěťovým přenosem. Demonstrujte na základních stavebních blocích – proudové zrcadlo a zesilovací stupeň.

> **⚡ Rychlá odpověď**
>
> Informaci nese **proud**, napětí uzlů je jen pomocné: velké změně proudu odpovídá malá změna napětí.
> - **Motivace:** nízké napájení (pod 1,5 V), rychlost (malé impedance a rozkmit napětí, $i = C\,du/dt$), sčítání pouhým spojením vodičů, slučitelnost s digitální CMOS.
>
> | Nakresli | Vztahy |
> |---|---|
> | <span style="display:inline-block;width:min(400px,40vw)">Zapojení:</span> ![Proudové zrcadlo a vedle něj napěťový zesilovací stupeň se společným emitorem](magistr/B2M31IASA/img/cm_vs_stupen.svg) | **Zrcadlo:** $I_1\to U_{BE}\to I_2$, $\frac{I_2}{I_1} = \frac{A_2}{A_1}$, kde $A_1$, $A_2$ jsou **plochy emitorů** T1 a T2 (u FETu místo nich poměr $W/L$: $\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}$). Logaritmus a exponenciála se vyruší → lineární i pro velký signál; desetinásobný proud změní $U_{BE}$ jen o 60 mV. **Zesilovací stupeň:** $U_{BE}\to I_C\to U_2 = U_{CC}-RI_C$, zesílení $A_u = -g_mR$. Exponenciální → lineární jen pro mV, potřebuje velký rozkmit, je pomalejší. *(podle: [Úvod, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9))* |

**📝 Vysvětlení**

**Motivace:**

1. **Nízké napájení** (z 5 V na 3 V a pod 1,5 V): napěťový signál nemá prostor, proudový ano.
2. **Rychlost:** malá impedance uzlů i rozkmit napětí, kapacity se nabíjejí málo ($i = C\,du/dt$).
3. **Šum a rozlišení:** 16 bitů při malém napájení znamená LSB asi 15 µV, tedy úroveň šumu.
4. **Jednodušší operace:** sčítání proudů je jen spojení vodičů.
5. **Slučitelnost** s běžnou digitální CMOS (jeden čip).

**Zrcadlo:** $I_1$ vytvoří $U_{BE} = nU_T\ln\left(\frac{I_1}{I_{0E}}+1\right)$, stejné $U_{BE}$ vytvoří $I_2$ ($I_{0E}\sim A$, ploše emitoru). **Stupeň:** $I_C = I_{0E}\left(e^{U_{BE}/nU_T}-1\right)$, $U_2 = U_{CC}-RI_C$, $A_u = -g_mR$. Lineární jen pro několik mV, potřebuje velký rozkmit a na velkém $R$ se pomalu nabíjí kapacita.

| | Napěťový přenos | Proudový přenos |
|---|---|---|
| ideální vstup / výstup | $Z_{in}\to\infty$, $Z_{out}\to0$ | $Z_{in}\to0$, $Z_{out}\to\infty$ |
| sčítání | zesilovač a odpory | uzel |
| rozbočení | uzel | další výstup zrcadla |
| linearita | nutná zpětná vazba | plyne z principu |
| hlavní omezení | napájení, rychlost přeběhu $SR$ (slew rate), tranzitní kmitočet $f_T$ | souběh tranzistorů |

**Zrcadlo s FETy (MOS):** $I_D = \frac{K'}{2}\frac{W}{L}(U_{GS}-U_{T0})^2$ a stejné $U_{GS}$ → $\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}$. Rozhoduje poměr šířky a délky kanálu, ne plocha $W\cdot L$; při stejném $L$ jen šířky, $\frac{I_2}{I_1} = \frac{W_2}{W_1}$. $U_{GS}$ se mění s **odmocninou** proudu.

*Zdroj:* [`IAS-P1_uvod.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=2) s. [2–7](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=2), [`IAS-P2_CM_FB-PZ1.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1) s. [1–3](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1) (poměry $A$ a $W/L$), [`IAS_uvod_analog_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=7) s. [7–12](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=7), [18](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18). Kapitoly: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md), [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md).

## 2. Typický informatický systém

> **Znění:** Uveďte schéma typického informatického systému, popište blokově jeho hlavní části. Vysvětlete jakým způsobem mohou analogové bloky limitovat výkonnost soudobých systémů pro zpracování informace.

> **⚡ Rychlá odpověď**
>
> **Nakresli řetězec:** měnič (senzor) → analogové předzpracování (zesílení, antialiasingový filtr, vzorkování) → **A/D** → digitální zpracování → **D/A** → analogové dokončení (rekonstrukční filtr, výkon) → měnič (aktuátor); ke všem částem napájecí zdroje.
>
> ![](magistr/B2M31IASA/img/inf_system.svg)
>
> **Omezení analogem:** chyba vzniklá před A/D se už digitálně neopraví. Šum, offset, zkreslení a nesouběh omezí skutečný počet bitů (12 bitů = 72 dB, 1 LSB je $1/2^{12}$ = 0,025 % rozsahu), pásmo a doba ustálení rychlost, jitter a aliasing vzorkování, nízké napájení dynamiku. Výkonnost určuje nejhorší analogový blok, většinou A/D převodník. (schéma: podle: [Úvod, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4))

**📝 Vysvětlení**

1. **Měnič na vstupu** (mikrofon, senzor): neelektrická veličina → elektrický signál.
2. **Analogové předzpracování:** zesílení na rozsah převodníku, antialiasingový filtr, vzorkování a **A/D převod**.
3. **Digitální trakt:** přenos, uložení, zpracování (DSP).
4. **Analogové dokončení:** **D/A převod**, rekonstrukční filtr, výkonové zesílení.
5. **Měnič na výstupu** (sluchátko, motor).
6. **Napájecí zdroje** všech částí.

**Jak analogové bloky omezují systém:** chyba vzniklá před převodníkem se už digitálně neopraví. Přesnost analogové části musí odpovídat délce slova:

| Slovo | Dynamika | Analogová chyba odpovídající 1 bitu |
|---|---|---|
| 8 bitů | 48 dB | 0,4 % |
| 12 bitů | 72 dB | 0,025 % |
| 16 bitů | 96 dB | 0,0015 % |

**Analogová chyba** tu není povolená mez, ale velikost 1 bitu (1 LSB) v procentech plného rozsahu: $\frac{U_{LSB}}{U_{FS}} = \frac{1}{2^N}$; dynamika $20\log 2^N \approx 6{,}02N$ dB. Příklad: 12 bitů, rozsah 5 V → odchylka 1,2 mV posune výsledek o 1 bit. V praxi se obvykle chce chyba do ½ LSB (vzorec, příklad a ½ LSB jsou doplněné).

- **Šum, offset, zkreslení, nesouběh** omezí skutečný počet bitů (ENOB).
- **Šířka pásma, doba ustálení a rychlost přeběhu** omezí rychlost vzorkování (požadavek: jednotky až desítky MHz, $10^2$ V/µs).
- **Jitter a aliasing** při vzorkování znehodnotí i dokonalý převodník.
- **Napájení a příkon:** nízké napětí zmenší rozkmit, a tím dynamiku.
- **Technologie:** analog se musí vejít na čip v digitální CMOS, kde nejsou přesné odpory a kapacity.

Celkové rozlišení a rychlost proto určuje nejhorší analogový blok, většinou A/D převodník se vstupním obvodem.

*Zdroj:* [`IAS_uvod_analog_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=3) s. [3–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=3), [`IAS-P1_uvod.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=2) s. [2–3](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=2). Kapitoly: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md), [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 3. Obecné schéma soustavy v proudovém módu

> **Znění:** Řešení obvodů v proudovém módu. Uveďte obecné schéma soustavy s proudovým režimem. Vyjmenujte, které parametry v proudovém režimu mohou vycházet výhodněji než v napěťovém režimu?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** zdroj $I_g$ s $Y_g$ → dvojbran ($Z_{inK}$, řízený zdroj $P_{IK}I_1$, $Z_{outK}$) → zátěž $Z_L$. V celé soustavě: převodníky U→I → jádro v proudovém módu → převodník I→U.
>
> ![Linearizovaný dvojbran mezi zdrojem a zátěží](magistr/B2M31IASA/img/cm_dvojbran.svg)
>
> *Podle: [Úvod, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13); zdroj a zátěž: [s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)*
>
> ![Celá soustava s převodníky na vstupu a výstupu](magistr/B2M31IASA/img/cm_smiseny.svg)
>
> *Podle: [Úvod, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16)*
>
> $P_I = \frac{I_L}{I_g} = \beta_K\cdot\frac{1}{1+Y_gZ_{inK}}\cdot\frac{1}{1+Y_{outK}Z_L}$, ideálně $Z_{inK} = 0$, $Z_{outK} = \infty$ → $P_I = \beta_K$.
>
> **Výhodnější může být:** šířka pásma, rychlost přeběhu, minimální napájení a příkon, dynamický rozsah při nízkém napájení, linearita velkého signálu, složitost a plocha, slučitelnost s CMOS.

**📝 Vysvětlení**

**Linearizovaný dvojbran:**

$Z_{inK}$ je vstupní impedance, $Z_{outK}$ výstupní impedance, $P_{IK}$ proudový přenos nakrátko: $P_{IK} = \left.\dfrac{I_2}{I_1}\right|_{U_2=0} = \beta_K$.

Vstup i výstup jsou děliče proudu, proto ([Úvod, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15))

$$
\boxed{P_I = \frac{I_L}{I_g} = \beta_K\cdot\frac{1}{1+Y_gZ_{inK}}\cdot\frac{1}{1+Y_{outK}Z_L}}
$$

Ideál: $Z_{inK} = 0$, $Z_{outK} = \infty$, pak $P_I = \beta_K$ a nezáleží na zdroji ani zátěži.

### Celá soustava (smíšený mód) a výhody

Okolí pracuje většinou s napětím. Proto jsou na vstupu převodníky U→I, uvnitř jádro v čistě proudovém módu a na výstupu převodník I→U. Příklad: transimpedanční zesilovač (vstup i výstup napěťový, uvnitř proudový).

**Co vychází výhodněji než v napěťovém módu:** **šířka pásma** (malé impedance uzlů, krátké časové konstanty $ZC$), **rychlost přeběhu** (kapacity se nabíjejí na malé napětí), **minimální napájecí napětí** a příkon, **dynamický rozsah** při nízkém napájení, **linearita** velkého signálu (kompenzace logaritmus–exponenciála), **složitost a plocha** (sčítání bez zesilovače, není nutný OZ ani přesné odpory), **slučitelnost** s digitální CMOS.

**Nevýhody:** přesnost stojí na souběhu tranzistorů, každý odběr potřebuje kopii proudu, konečné $Z_{out}$ způsobuje chybu.

*Zdroj:* [`IAS-P1_uvod.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=6) s. [6–7](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=6), [`IAS_uvod_analog_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12) s. [12–18](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12). Kapitola: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md).

## 4. Tellegenův teorém a kvazivýkony

> **Znění:** Transformace obvodů z napěťového do proudového módu. Teoretický základ přidružené transformace – Tellegenův teorém, kvazivýkony.

> **⚡ Rychlá odpověď**
>
> - **Tellegenův teorém:** $\sum_k u_ki_k = 0$. Plyne jen z Kirchhoffových zákonů, tedy z **topologie**; platí i pro nelineární a časově proměnné prvky.
> - **Kvazivýkony:** napětí ze sítě A a proudy z jiné sítě B se stejnou topologií: $\sum_k u_k^Ai_k^B = 0$ a $\sum_k u_k^Bi_k^A = 0$. Není to skutečný výkon.
> - **Přidružená síť** $\hat N$ se zvolí tak, aby zmizel příspěvek vnitřních větví: $\hat{\mathbf R} = \mathbf R^T$ (pasivní prvky zůstanou, řízené zdroje si prohodí vstup a výstup). Pak $\frac{U_o}{U_{in}}\big|_N = \frac{I_o}{I_{in}}\big|_{\hat N}$.

**📝 Vysvětlení**

**Tellegenův teorém:** v každém obvodu s $b$ větvemi a spotřebičovou orientací je v každém okamžiku $\sum_{k=1}^{b}u_ki_k = 0$ (součet okamžitých výkonů všech větví je nula).

**Odvození:** napětí větví plynou z uzlových napětí, $\mathbf u = \mathbf A^T\mathbf v$ (2. Kirchhoffův zákon), proudy splňují $\mathbf A\mathbf i = 0$ (1. zákon). Pak $\mathbf u^T\mathbf i = \mathbf v^T\mathbf A\mathbf i = 0$. V odvození se nikde neobjevily vlastnosti prvků, jen **topologie** ($\mathbf A$). Platí tedy i pro nelineární a časově proměnné prvky.

**Kvazivýkony:** vezmeme-li napětí ze sítě A a proudy z **jiné** sítě B se stejnou topologií, platí stále

$$
\boxed{\sum_k u_k^A\,i_k^B = 0,\qquad \sum_k u_k^B\,i_k^A = 0}
$$

Součin $u^Ai^B$ není skutečný výkon, proto „kvazivýkon“. Místo dvou sítí to mohou být i dva stavy jedné sítě (jiné buzení, hodnoty prvků). (vzorec: [Přidruž. transf., s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6))

![Číselné ověření na dvou sítích](magistr/B2M31IASA/img/tellegen.svg)

**Pozor, sítě A a B nejsou transformace.** Mají schválně různé, libovolně zvolené odpory; ukazují jen, že teorému stačí stejná topologie. (schéma: vlastní příklad podle: [Přidruž. transf., s. 8](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=8))

**Cesta k přidružené síti:** oba součty odečteme a oddělíme brány od vnitřních větví (odvozeno z [Přidruž. transf., s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)):

$$
\sum_{\text{brány}}(u\hat i-\hat ui)+\sum_{\text{vnitřní}}(u_k\hat i_k-\hat u_ki_k) = 0
$$

Prvky sítě $\hat N$ zvolíme tak, aby vnitřní součet byl nula. Pro $\mathbf u = \mathbf R\mathbf i$ to splní $\hat{\mathbf R} = \mathbf R^T$: pasivní prvky (diagonála) zůstanou, řízené zdroje si prohodí vstup a výstup. Z bran potom vyjde $\frac{U_o}{U_{in}}\big|_{N} = \frac{I_o}{I_{in}}\big|_{\hat N}$: napěťový přenos se převede na stejný proudový přenos. Zachovají se i citlivosti.

**Příklad: skutečná přidružená síť k síti A.** Hodnoty se nehledají, jen opíšou: odpory 2 kΩ, 6 kΩ a 6 kΩ zůstanou, zdroj 10 V → zkrat (teče jím $I_o$), do výstupního uzlu (napětí na větvi 4) se připojí zdroj $I_{in}$ libovolné velikosti. S 6 kΩ ∥ 6 kΩ = 3 kΩ vyjde $\frac{U_o}{U_{in}} = \frac{3}{2+3} = 0{,}6$ (10 V → 6 V) a $\frac{I_o}{I_{in}} = \frac{3}{2+3} = 0{,}6$ (10 mA → 6 mA).

*Zdroj:* [`Pridruzena_Transformace.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2) s. [2–11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), [18–19](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=18). Maticový důkaz a číselné příklady jsou doplněné. Kapitola: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 5. Přidružená transformace: pravidla

> **Znění:** Přidružená transformace – pravidla a postup transformace obvodu z napěťového do proudového módu a naopak. Uveďte přehledně výsledky transformace známých obvodových prvků a bloků.

> **⚡ Rychlá odpověď**
>
> 1. Zdroj $U_{in}$ → **zkrat**, jeho proud je výstup $I_o$.
> 2. Na původní výstup $U_o$ → **zdroj proudu** $I_{in}$.
> 3. R, L, C a topologie **beze změny**.
> 4. Aktivní prvky → přidružené s **prohozeným vstupem a výstupem**: napěťový zesilovač (VCVS) ↔ proudový zesilovač (CCCS) se stejným $A$; VCCS ($g_m$) a CCVS ($r$) zůstanou stejného typu, jen se otočí; nulátor ↔ norátor; OZ → proudový OZ (COA).
>
> Výsledek: $\frac{I_o}{I_{in}} = \frac{U_o}{U_{in}}$. Naopak se postupuje stejně (dvojí transpozice). Zachová se přenos a citlivosti, **ne impedance**.

**📝 Vysvětlení**

**Postup (napěťový → proudový mód):**

1. **Vstup:** zdroj $U_{in}$ nahradíme **zkratem**, proud zkratem je nový výstup $I_o$.
2. **Výstup:** do původního výstupu $U_o$ připojíme **zdroj proudu** $I_{in}$.
3. **Pasivní prvky** i topologii necháme beze změny.
4. **Aktivní prvky** nahradíme přidruženými podle tabulky a **prohodíme jim vstupní a výstupní svorky**.
5. Výsledek: $A_i = I_o/I_{in}$ má stejný tvar jako původní $A_u = U_o/U_{in}$.

| Původní prvek | Přidružený prvek |
|---|---|
| R, L, C, ideální transformátor | beze změny |
| VCVS (CCCS) se ziskem $A$ | CCCS (VCVS) se ziskem $A$, prohozené brány |
| CCVS, VCCS | stejný typ, prohozené brány |
| nulátor, norátor | norátor, nulátor |
| ideální OZ | ideální OZ s prohozeným vstupem a výstupem |
| skutečný OZ (konečné $A$) | proudový OZ (COA) |

**Naopak (proudový → napěťový mód):** postup je stejný, protože dvojí transpozice vrátí původní síť: $(\mathbf R^T)^T = \mathbf R$. Zdroj $I_{in}$ → výstup naprázdno $U_o$, výstupní zkrat → zdroj $U_{in}$, CCCS → VCVS.

**Nejjednodušší příklad:** článek RC.

![](magistr/B2M31IASA/img/adj_rc.svg)

*Vlastní příklad podle pravidel: [Přidruž. transf., s. 12–13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*

$\dfrac{U_o}{U_{in}} = \dfrac{1}{1+pRC} = \dfrac{I_o}{I_{in}}$ (dělič napětí → dělič proudu).

**Pozor:** zachová se **přenos a citlivosti**, ne impedance. Přidružená síť není duální síť (R zůstává R, C zůstává C, zapojení se nemění).

### Zkratky a otočení aktivních prvků

**Zkratky řízených zdrojů:** první dvojice písmen říká, čím je zdroj řízen, druhá, co dává. **VC** = voltage-controlled (řízený napětím), **CC** = current-controlled (řízený proudem), **VS** = voltage source (zdroj napětí), **CS** = current source (zdroj proudu).

| Zkratka | Význam | Co dělá | Po transformaci (otočený) |
|---|---|---|---|
| **VCVS** | zdroj napětí řízený napětím (napěťový zesilovač) | $U_2 = AU_1$ | **CCCS**: snímá proud na bráně 2, dává $A$krát větší proud na bráně 1 |
| **CCCS** | zdroj proudu řízený proudem (proudový zesilovač) | $I_2 = AI_1$ | **VCVS**: snímá napětí na bráně 2, dává $A$krát větší napětí na bráně 1 |
| **VCCS** | zdroj proudu řízený napětím (strmost, OTA) | $I_2 = g_mU_1$ | **VCCS** se stejným $g_m$, opačným směrem |
| **CCVS** | zdroj napětí řízený proudem (transimpedance) | $U_2 = rI_1$ | **CCVS** se stejným $r$, opačným směrem |
| **OZ** | operační zesilovač | VCVS s velkým $A$ | **COA** |
| **COA** | current operational amplifier, proudový operační zesilovač | CCCS s velkým $A$ | **OZ** |

- **Nulátor:** $u = 0$ a zároveň $i = 0$, model vstupu ideálního OZ. **Norátor:** $u$ i $i$ libovolné, model jeho výstupu. Prohodit vstup a výstup proto znamená prohodit nulátor a norátor.
- **Proč se prvky otáčejí:** v přidružené síti se prohodil vstup a výstup celého obvodu, signál tedy musí i aktivním prvkem projít opačně.
- **Co se stane s branou:** snímač napětí (nulový proud) ↔ zdroj proudu, zdroj napětí ↔ snímač proudu (zkrat). Proto z VCVS vznikne CCCS, ale VCCS a CCVS zůstanou stejného typu.
- **Příklad:** zesilovač 1 V → 10 V (VCVS, $A = 10$) se změní na zesilovač 1 mA → 10 mA (CCCS, $A = 10$) zapojený opačně.

Znaménka závisí na zvolených směrech. Pravidla jsou ze snímků, vysvětlení bran a příklad jsou doplněné.

*Zdroj:* [`Pridruzena_Transformace.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12) s. [12–17](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12). Kapitola: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 6. Neinvertující zesilovač a jeho adjungovaná varianta

> **Znění:** Přidružená transformace – praktický příklad. Nakreslete schéma napěťového neinvertujícího zesilovače s OZ a jeho adjungované varianty v proudovém režimu. Uveďte základní vztah pro zesílení v napěťovém a proudovém režimu.

> **⚡ Rychlá odpověď**
>
> **Nakresli:**
> - **napěťový:** $U_{in}$ na vstup +, dělič $R_F$ (z výstupu na −) a $R_G$ (z − na zem),
> - **proudový:** proudový OZ (COA), $I_{in}$ do jeho vstupu, $R_F$ ze vstupu na svorku −, $R_G$ z ní na zem, svorka + zkratovaná na zem, zkratem teče $I_o$.
>
> ![](magistr/B2M31IASA/img/adj_neinv.svg)
>
> *Podle: [Přidruž. transf., s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*
>
> $$
> A_u = \frac{U_o}{U_{in}} = 1+\frac{R_F}{R_G},\qquad A_i = \frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}
> $$
>
> *Zdroj: [Přidruž. transf., s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*
>
> Zesílení je stejné. Napěťový má velký vstupní a malý výstupní odpor, proudový naopak.

**📝 Vysvětlení**

**Napěťový režim (vlevo).** Ideální OZ: $U_- = U_{in}$, do vstupu neteče proud, takže $U_{in} = U_o\dfrac{R_G}{R_G+R_F}$ a

$$
\boxed{A_u = \frac{U_o}{U_{in}} = 1+\frac{R_F}{R_G}}
$$

**Převod:** 1. $U_{in}$ → zkrat, měříme $I_o$. 2. Do bývalého výstupu připojíme $I_{in}$. 3. $R_F$, $R_G$ zůstanou. 4. OZ (VCVS) → proudový OZ (CCCS), jehož vstup je v místě původního výstupu a rozdílový výstup v místě původních vstupů.

**Proudový režim (vpravo).** Pro $A\to\infty$ je vstupní proud COA nulový a jeho vstup je virtuální zem:

1. celý $I_{in}$ teče přes $R_F$, uzel $R_F$–$R_G$ má napětí $U_x = -R_FI_{in}$,
2. přes $R_G$ přitéká ze země $R_FI_{in}/R_G$,
3. výstup COA musí z uzlu odebrat $I_{in}+\frac{R_F}{R_G}I_{in}$; stejný proud teče i druhou svorkou do zkratu ([Přidruž. transf., s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)):

$$
\boxed{A_i = \frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}}
$$

**S konečným $A$** platí v obou režimech totéž: $A_{u,i} = \dfrac{A}{1+\beta A}$, $\beta = \dfrac{R_G}{R_G+R_F}$.

**Odpory:** napěťový režim má velký vstupní a malý výstupní odpor, proudový naopak malý vstupní (ideálně 0) a velký výstupní (ideálně ∞).

V nulorovém modelu si nulátor na vstupu a norátor na výstupu jen vymění místo.

*Zdroj:* [`Pridruzena_Transformace.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20) s. [20–21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20). Kapitola: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 7. Translineární princip

> **Znění:** Translineární princip a jeho teoretický základ. Uveďte stručný postup odvození a jeho základní formulaci. Uveďte, jaké jsou možnosti využití TL principu v analýze obvodů realizovaných bipolární, popřípadě CMOS technologií.

> **⚡ Rychlá odpověď**
>
> **Základ:** $I_C = I_Se^{U_{BE}/U_T}$, proto $g_m = \frac{\partial I_C}{\partial U_{BE}} = \frac{I_C}{U_T} \approx 40\,I_C$ (při pokojové teplotě) je lineární funkcí proudu.
>
> **Odvození:** ve smyčce přechodů B–E platí $\sum_{CW}U_{BE} = \sum_{CCW}U_{BE}$; dosadíme $U_{BE} = U_T\ln\frac{I}{J_SA}$, součet logaritmů je logaritmus součinu a $U_T$, $J_S$ se zkrátí: $\ \prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}$.
>
> **Slovně:** při stejném počtu přechodů v obou směrech se součiny proudových hustot rovnají, nezávisle na teplotě. **Využití:** algebraická analýza násobiček, děliček, kvadrátorů, odmocnin, RMS a zrcadel. V CMOS platí stejně ve slabé inverzi, v silné přejde na součty $\sqrt{I/(W/L)}$.

**📝 Vysvětlení**

**Základ:** $I_C = I_Se^{U_{BE}/U_T}$, tedy $g_m = \dfrac{\partial I_C}{\partial U_{BE}} = \dfrac{1}{U_T}I_Se^{U_{BE}/U_T} = \dfrac{I_C}{U_T} \approx 40\,I_C$ (při 300 K je $1/U_T$ = 38,7 V⁻¹; 1 mA → asi 40 mS). Transkonduktance je **lineární funkcí proudu**, odtud název.

| Translineární smyčky | Předpoklady |
|---|---|
| Zapojení: ![Translineární smyčky typu A (střídavá) a typu B (vyvážená) ze čtyř přechodů](magistr/B2M31IASA/img/tl_smycka.svg) | Uzavřená smyčka přechodů B–E, stejný počet přechodů po směru (CW) a proti směru (CCW) hodinových ručiček, stejná teplota, zanedbané bázové proudy a sériové odpory. *(podle: [Translin. obvody, s. 9](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9))* |

**Odvození:**

1. Kirchhoffův zákon ve smyčce: $\sum_{CW}U_{BE} = \sum_{CCW}U_{BE}$
2. $U_{BE} = U_T\ln\dfrac{I}{J_SA}$ ($J_S$ hustota saturačního proudu, $A$ plocha emitoru)
3. $U_T$ se zkrátí, součet logaritmů je logaritmus součinu. Na obou stranách je $N$ přechodů, tedy stejný činitel $1/J_S^N$, a zkrátí se i $J_S$ ([Translin. obvody, s. 7](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7)):

$$
\boxed{\prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}}
$$

**Formulace:** v uzavřené smyčce se stejným počtem přechodů v obou směrech se **součin proudových hustot** po směru rovná součinu proti směru. Nezávisí na teplotě ani na $I_S$, platí i pro velký signál.

**Využití v analýze** (algebraické rovnice bez exponenciál):

- **Bipolární:** násobičky a děličky, kvadrátor, odmocnina, převodník RMS, zesilovače s řízeným ziskem, zrcadla s řízeným poměrem.
- **CMOS, slabá inverze:** závislost je také exponenciální ($I_D\propto e^{U_{GS}/nU_T}$), princip platí beze změny. Cena: malé proudy, malá rychlost, citlivost na rozdíl **prahových** napětí $\Delta U_{T0}$ ($U_T$ v exponentu je **teplotní** napětí).
- **CMOS, silná inverze:** kvadratická obdoba, součiny se změní na součty odmocnin, $\sum_{CW}\sqrt{\frac{I}{W/L}} = \sum_{CCW}\sqrt{\frac{I}{W/L}}$.

*Zdroj:* [`TranslinearCircuits_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=1) s. [1–18](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=1), [`IAS-P2_CM_FB-TLNB1.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=1) s. [1–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=1); vztah pro silnou inverzi je doplněný. Kapitola: [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md).

## 8. Funkční blok na translineárním principu

> **Znění:** Základní principy funkčních bloků na bázi translineárního principu – vyberte si jednu násobičkovou nebo funkční buňku (Gilbertova buňka, kvadrátor) a napište TL rovnice platné pro její obvodovou analýzu.

> **⚡ Rychlá odpověď**
>
> **Kvadrátor. Nakresli:** T1 a T2 jako diody v sérii (proud $I_x$), z jejich horního konce báze T3 (proud $I_u$), emitor T3 na bázi T4, kolektor T4 = výstup $I_o$.
>
> | Zapojení | TL rovnice |
> |---|---|
> | <span style="display:inline-block;width:min(400px,40vw)">Zapojení:</span> ![Zapojení kvadrátoru: T1 a T2 jako diody, T3 sledovač, T4 výstup](magistr/B2M31IASA/img/tl_kvadrator.svg) | Smyčka: $U_{BE1}+U_{BE2} = U_{BE3}+U_{BE4}$. TL rovnice (stejné plochy): $I_1I_2 = I_3I_4$. Proudy: $I_1 = I_2 = I_x$, $I_3 = I_u$, $I_4 = I_o$. Výsledek: $\boxed{I_o = \dfrac{I_x^2}{I_u}}$ *(podle: [Translin. obvody, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15))* |
>
> S různými proudy T1, T2 vznikne násobička $I_o = I_xI_y/I_u$. **Gilbertova buňka** (4 kvadranty): $I_A-I_B = 2xy\,I_y$.

**📝 Vysvětlení**

**Volba A: kvadrátor** (zapojení a rovnice výše, nejkratší odpověď). Příklad: $I_x$ = 200 µA, $I_u$ = 100 µA → 400 µA. S různými proudy T1 a T2 je to násobička a dělička $I_o = I_xI_y/I_u$ (jednokvadrantová, proudy musí být kladné).

| Volba B: Gilbertova násobička (4 kvadranty) | TL rovnice |
|---|---|
| Zapojení: ![Gilbertova buňka: dva páry T3 až T6 s kolektory spojenými křížem](magistr/B2M31IASA/img/tl_gilbert.svg) | Vstup $x\in(-1;1)$ přichází přes diody T1, T2 s proudy $I_x(1\pm x)$, vstup $y$ řídí proudy párů $I_y(1\pm y)$. Smyčka T1, T2 a levý pár: $I_{T1}I_{T4} = I_{T2}I_{T3}$, pár tedy rozdělí proud ve stejném poměru $(1+x):(1-x)$ jako diody. *(mimo přednášky: Toumazou a kol., kap. 2; jednodušší násobička: [Translin. obvody, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=13))* |

1. Levý pár: $I_{T3}-I_{T4} = x\,I_y(1+y)$; pravý má prohozené báze: $I_{T5}-I_{T6} = -x\,I_y(1-y)$
2. Kolektory jsou spojené křížem: $\boxed{I_A-I_B = xI_y(1+y)-xI_y(1-y) = 2\,xy\,I_y}$

Výsledek je součin se správným znaménkem ve všech čtyřech kvadrantech, nezávislý na teplotě. Bez vstupních diod by místo $x$ bylo $\tanh(U_x/2U_T)$ a obvod by sloužil jako směšovač.

**Skutečné chyby:** konečné β, nesouběh $U_{BE}$ (1 mV → 3,9 %), sériové odpory, Earlyho jev.

*Zdroj:* [`TranslinearCircuits_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=1), [`IAS-P2_CM_FB-TLNB1.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=1) s. [1–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=1), Toumazou kap. 2. Kapitola: [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md).

## 9. Základní zrcadla, layout, násobný výstup, racionální poměr

> **Znění:** Bipolární a unipolární proudová zrcadla – základní zrcadlo. Nakreslete schéma a jednoduchý ideový náčrtek layoutu. Jak vypadají zrcadla s násobným výstupem a zrcadla s poměrem daným racionálním číslem?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** T1 (M1) jako dioda se vstupem $I_1$, společná báze (hradlo) s T2 (M2), emitory (sourcy) na zem. **Layout:** dva stejné tranzistory vedle sebe, stejná orientace, společný pás báze (hradla) a emitoru (sourcu), spoj C1–B (D1–G), na krajích dummy.
>
> | Bipolární | Unipolární |
> |---|---|
> | ![Základní bipolární zrcadlo se dvěma tranzistory NPN](magistr/B2M31IASA/img/cm_zakladni.svg) | ![Základní unipolární zrcadlo se dvěma tranzistory NMOS](magistr/B2M31IASA/img/cm_mos.svg) |
>
> *Podle: [Zrcadla, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3); [s. 23](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*
>
> ![Layout MOS zrcadel s dummy tranzistory a legendou vrstev](magistr/B2M31IASA/img/cm_layout.svg)
>
> *Podle: [Zrcadla, s. 18](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18); vrstvy gpdk180 a dummy doplněné*
>
> - Bipolární: $\frac{I_2}{I_1} = \frac{A_2}{A_1}\cdot\frac{1}{1+(1+A_2/A_1)/\beta}$. Unipolární: $\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}$, bez chyby od β.
> - **Násobný výstup:** další tranzistory na stejnou bázi (hradlo), kolektory oddělené; bipolárně $\frac{I_i}{I_0} = \frac{1}{1+(n+1)/\beta}$.
> - **Racionální poměr** $p/q$: $q$ stejných jednotkových tranzistorů paralelně na vstupu, $p$ na výstupu (např. 3:2). $L$ se nemění.

**📝 Vysvětlení**

| Bipolární | Unipolární |
|---|---|
| $\dfrac{I_2}{I_1} = \dfrac{A_2}{A_1}\cdot\dfrac{1}{1+(1+A_2/A_1)/\beta}$ | $\dfrac{I_2}{I_1} = \dfrac{(W/L)_2}{(W/L)_1}$ |
| stejná plocha: $\dfrac{1}{1+2/\beta}$ | hradlem neteče proud, chyba od β není |
| $R_{in} = U_T/I_1$, $R_{out} = r_{CE}$ | $R_{in} = 1/g_m$ (asi 10× větší), $R_{out} = r_{ds}$ |

### Násobný výstup a racionální poměr

![Zrcadlo s násobným výstupem a s poměrem 3:2](magistr/B2M31IASA/img/cm_nasobne.svg)

*Podle: [Zrcadla, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19); poměr [s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21)*

- **Násobný výstup:** další tranzistory se připojí na stejnou bázi (hradlo), kolektory zůstanou oddělené. U bipolárního teče ze vstupu $(n+1)$ bázových proudů: $\dfrac{I_i}{I_0} = \dfrac{1}{1+(n+1)/\beta}$. V layoutu řada stejných prvků se společným hradlem.
- **Racionální poměr** $p/q$: na vstup $q$ a na výstup $p$ **stejných jednotkových** tranzistorů paralelně. Příklad: $I_1 = \frac32I_0$ = 2 vstupní a 3 výstupní jednotky, $I_1 = \frac13I_0$ = 3 vstupní a 1 výstupní.
- **Libovolný poměr** různou plochou emitoru nebo šířkou $W$ (víceemitorový tranzistor) je menší, ale má **horší souběh**. Nikdy se nemění délka $L$.

### Layout zrcadel

**MOS** (obrázek je v rychlé odpovědi, vrstvy jsou pojmenované jako v gpdk180): kanál je tam, kde Poly kříží Oxide: $L$ = šířka Poly, $W$ = výška Oxide. Spoj $D_1$–G je diodové zapojení T1.

**Bipolární** (obecný náčrtek, ne gpdk180):

![Layout zrcadel NPN a PNP s dummy tranzistory a legendou vrstev](magistr/B2M31IASA/img/cm_layout_bjt.svg)

*Podle: [Zrcadla, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4); dummy a PNP doplněné*

$A$ = plocha emitoru. PNP bývá v běžném procesu laterální, tady je pro srovnání nakreslený stejně jako NPN.

**Dummy** = nefunkční krajní tranzistor. T1 i T2 pak mají stejné okolí (leptání, STI). Všechny vývody má na zemi (PMOS, PNP na +U), nesmí zůstat plovoucí.

Zásady: stejné tranzistory vedle sebe, stejná orientace, společná báze (hradlo) a emitor (source), krátké spoje. Přesnost: bipolární 1–10 % (poměr ploch emitorů, rozptyl technologie), MOS 0,2–20 % ($\Delta U_{T0}$ 1–20 mV, rozměry kanálu).

*Zdroj:* [`Current_Mirrors_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3) s. [3–10](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [18–22](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18), [25](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25). Kapitoly: [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md), [25](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F25-layout-parovani.md).

## 10. Wilsonovo a kaskádní zrcadlo

> **Znění:** Pokročilá proudová zrcadla – Wilsonovo zrcadlo, kaskádní zrcadlo. Nakreslete obvodové schéma (vyberte si buď bipolární nebo unipolární verzi). U každého schématu vysvětlete, které parametry jsou vylepšené oproti základnímu zrcadlu.

> **⚡ Rychlá odpověď**
>
> **Nakresli (bipolárně):**
> - **Wilson:** T2 jako dioda, T1 s ní tvoří zrcadlo, v sérii s T2 je T3; báze T3 je na kolektoru T1 (vstup $I_1$), kolektor T3 = $I_2$.
> - **Kaskoda:** dvě zrcadla nad sebou, T1 a T3 jako diody, výstup z kolektoru T4.
>
> | <span style="display:inline-block;width:110px"></span> | Wilson | Kaskoda |
> |---|---|---|
> | ![Wilson](magistr/B2M34NAIO/img/wilson.svg) | ![Wilsonovo zrcadlo se třemi tranzistory, T2 zapojený jako dioda](magistr/B2M31IASA/img/cm_wilson.svg) | ![Kaskodové zrcadlo se čtyřmi tranzistory, T1 a T3 jako diody](magistr/B2M31IASA/img/cm_kaskoda.svg) |
>
> *Podle: [Zrcadla, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11); [s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*
>
> **Zlepšení proti základnímu zrcadlu:**
> - **Wilson:** chyba od β z $2/\beta$ na asi $2/\beta^2$, $R_{out}\approx\frac\beta2r_{CE}$, menší vliv Earlyho jevu.
> - **Kaskoda:** jen výstupní odpor ($\frac\beta2r_{CE}$, u MOS $g_mr_{ds}^2$) a Earlyho jev; chyba od β je naopak asi $4/\beta$.
>
> Cena obou: výstup potřebuje aspoň $U_{BE}+U_{CE,sat}$.

**📝 Vysvětlení**

| | Wilson | Kaskoda |
|---|---|---|
| přenos | $M = \dfrac{I_2}{I_1} = 1-\dfrac{2}{\beta^2+2\beta+2}$ | $M = \dfrac{1}{1+\frac4\beta+\frac2{\beta^2}}$ |
| chyba od β (základní $2/\beta$) | asi $2/\beta^2$; pro β = 50 klesne z 3,85 % na 0,077 % | asi $4/\beta$, **nezlepší se**; u MOS odpadá |
| $R_{out}$ (základní $r_{CE}$) | $\frac\beta2r_{CE}$ | $\frac\beta2r_{CE}$; u MOS $g_{m4}r_{ds4}r_{ds2}$ |
| min. výstupní napětí (základní $U_{CE,sat}$) | $U_{BE}+U_{CE,sat}$ | $U_{BE}+U_{CE,sat}$ |

**Proč je Wilson lepší:** bázový proud T3 vyrovná bázové proudy T1 a T2. Vzroste-li $I_2$, zrcadlo T2–T1 zvětší proud T1, ten ubere proud z báze T3 a $I_2$ klesne (záporná zpětná vazba) → větší $R_{out}$. Změnu výstupního napětí nese T3, proto se zmenší vliv $U_{CB}$ (**Earlyho jev**). T1 a T2 mají $U_{CE}$ rozdílné jen o jedno $U_{BE}$; to odstraní čtvrtý tranzistor v diodovém zapojení.

**Proč je kaskoda lepší:** T4 drží na T2 stálé $U_{CE}$, stejné jako na T1, takže se Earlyho jev téměř neuplatní a proud nezávisí na výstupním napětí. Kaskoda je typická pro CMOS, kde chyba od β není.

**Cena obou:** větší minimální napětí na výstupu i na vstupu ($2U_{BE}$), tedy horší využití nízkého napájení. MOS verze jsou přímé kopie bipolárních (T → M).

*Zdroj:* [`Current_Mirrors_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11) s. [11–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [23–25](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23), [`IAS-P2_CM_FB-PZ1.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1) s. [1–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1); vztah pro MOS kaskodu je doplněný. Kapitola: [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md).

## 11. Operační sítě, nulorová dvojice, integrátor a derivátor

> **Znění:** Lineární funkční bloky s operačními zesilovači. Rozdělení operačních sítí. Vysvětlete pojmy ideální operační zesilovač a nulorová dvojice. Nakreslete schéma základní verze integrátoru a derivátoru, uveďte jejich ideální operátorové přenosy.

> **⚡ Rychlá odpověď**
>
> - **Operační síť** = OZ ve zpětnovazebním obvodu. Dělení: paralelní (invertující) a sériové (neinvertující); napěťový nebo proudový výstup; stejnosměrné a střídavé; lineární a nelineární; ideální a reálné.
> - **Ideální OZ:** $A\to\infty$, $R_{in}\to\infty$, $R_{out} = 0$, nekonečné pásmo, bez offsetu a šumu → $u_d = 0$, $i_{in} = 0$.
> - **Nulorová dvojice** je model ideálního OZ: **nulátor** na vstupu ($u = 0$ i $i = 0$), **norátor** na výstupu ($u$, $i$ libovolné).
> - **Nakresli:** invertující OZ, vstup + na zemi. Integrátor: $R$ na vstupu, $C$ ve zpětné vazbě, $G_I = -\frac{1}{pRC}$. Derivátor: $C$ na vstupu, $R$ ve zpětné vazbě, $G_I = -pRC$.
>
> ![](magistr/B2M31IASA/img/op_int_der.svg)
>
> *Podle: [Op. sítě, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11) (derivátor); [s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12) (integrátor)*

**📝 Vysvětlení**

**Operační sítě** se dělí na **paralelní** (invertující) a **sériové** (neinvertující) podle připojení signálu na vstupu; s **napěťovým** nebo **proudovým výstupem**; **stejnosměrné** (přenos od 0 Hz) a **střídavé** (od $f_{min}$ do $f_{max}$); **lineární** a **nelineární**; **ideální** (s ideálním OZ) a **reálné** (se skutečnými parametry).

**Ideální OZ** má se zápornou zpětnou vazbou a konečným výstupem $u_d = 0$ a $i_{in} = 0$.

| Nulorová dvojice | Význam |
|---|---|
| Zapojení (*podle: [Op. sítě, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6)*): ![Nulátor, norátor a model ideálního operačního zesilovače z nich složený](magistr/B2M31IASA/img/nulor.svg) | Přesně popisuje ideální OZ. **Nulátor** na vstupu: $u_1 = 0$ a zároveň $i_1 = 0$ (dvě rovnice, „přeurčený“ prvek). **Norátor** na výstupu: $u_2$ i $i_2$ libovolné (žádná rovnice, „nedourčený“), určí je okolní obvod. Vždy ve dvojici, aby počet rovnic souhlasil s počtem neznámých. |

**Základní zapojení:** Obecně $G_I(p) = -\dfrac{Z_2(p)}{Z_1(p)}$ (virtuální zem, stejný proud oběma impedancemi). Vstupní impedance je $R$ u integrátoru a $1/(pC)$ u derivátoru. **Potíže:** integrátor integruje offset → saturace (reset nebo odpor paralelně k $C$); derivátor zesiluje šum a kmitá (malý odpor v sérii s $C$).

| | Integrátor | Derivátor |
|---|---|---|
| přenos | $G_I(p) = -\dfrac{1}{pRC} = -\dfrac{1}{p\tau_i}$ | $G_I(p) = -pRC = -p\tau_d$ |
| časově | $u_o = u_o(0)-\frac{1}{RC}\int_0^tu_{in}\,dt$ | $u_o = -RC\frac{du_{in}}{dt}$ |
| modul | −20 dB/dek, fáze +90° | +20 dB/dek, fáze −90° |

*Zdroj:* [`IAS_operacni_site_prezentace_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=2) s. [2–12](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=2), [`IAS-operacni_site.pdf`](https://moodle.fel.cvut.cz/pluginfile.php/584304/mod_resource/content/2/Prednasky/2._tyden/IAS-operacni_site.pdf#page=1). Snímek 11 má místo vstupní impedance derivátoru admitanci $pC$. Kapitola: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 12. Reálná operační síť, Blackův vztah, operační rovnice

> **Znění:** Reálná lineární operační síť – zpětná vazba a operační rovnice. Uveďte, jaké jsou základní parametry makromodelu OZ. Napište Blackův vztah pro zpětnou vazbu a základní tvar operační rovnice. Vysvětlete obvodový význam složek operační rovnice.

> **⚡ Rychlá odpověď**
>
> - **Makromodel:** $A(p)$ ($A_0$, $f_0$), $Z_d$, $Z_{cm}$, $Z_o$, rušivé napětí $u_r$ (offset, šum) a proudy $I_r^\pm$.
> - **Blackův vztah:** $K' = \frac{K}{1+\beta K}\to\frac1\beta$ pro $\beta K\gg1$.
> - **Operační rovnice:** $u_o = u_sG+u_{or}$, $\ G\doteq G_I\frac{\beta A}{1+\beta A}$.
> - **Význam:** $u_sG$ užitečný signál; $G_I$ přenos ideální sítě (jen vnější prvky); $\frac{\beta A}{1+\beta A}$ korekce na konečné zesílení a jeho pokles s kmitočtem; $u_{or}$ rušivá složka nezávislá na signálu (offset, vstupní proudy, šum).

**📝 Vysvětlení**

**Makromodel OZ:**

![](magistr/B2M31IASA/img/op_makro.svg)

*Podle: [Op. sítě, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13)*

Parametry: $A(p)$ rozdílové zesílení ($A_0$, dominantní pól $f_0$; zdroj $e_o = -Ae_d$), $Z_d$ a $Z_{cm}$ rozdílová a souhlasná vstupní impedance, $Z_o$ výstupní impedance, $u_r$ rušivé napětí (offset $U_{os}$ a šum), $I_r^+$ a $I_r^-$ rušivé proudy (klidové vstupní proudy a šum).

**Blackův vztah:** $y = K\varepsilon$, $\varepsilon = x-\beta y$, tedy

$$
\boxed{K' = \frac{y}{x} = \frac{K}{1+\beta K}}\ \xrightarrow{\beta K\gg1}\ \frac1\beta
$$

*Zdroj: [Zpětná vazba, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4); [Op. sítě, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16)*

$K$ je zisk přímé větve, $\beta$ přenos zpětné vazby, $\beta K$ smyčkový přenos.

**Operační rovnice** (superpozice všech zdrojů v lineární síti) ([Op. sítě, s. 15–16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15)):

$$
\boxed{u_o = u_s\,G+u_{or}},\qquad G = \frac{G_\infty\,\beta A+G_0}{1+\beta A}\ \doteq\ G_I\,\frac{\beta A}{1+\beta A}
$$

**Význam složek:**

- $u_sG$: **signálová složka**, užitečný výstup,
- $G_I\approx G_\infty$: přenos **ideální** sítě ($A\to\infty$), určují ho jen vnější prvky,
- $\dfrac{\beta A}{1+\beta A}$: **korekční činitel**, vliv konečného zesílení (multiplikativní chyba $-\frac{1}{1+\beta A}$) a jeho poklesu s kmitočtem,
- $G_0$: **přímý průchod** signálu zpětnovazebním obvodem na výstup při $A\to0$,
- $u_{or}$: **rušivá složka** od $u_r$, $I_r^\pm$ (aditivní chyba). Nezávisí na signálu, omezuje dynamiku zdola.

**Příklad (invertující zesilovač):** $\beta = \dfrac{R_1}{R_1+R_2}$, $G_I = -\dfrac{R_2}{R_1}$. Chybu a pásmo ale určuje $1/\beta$.

*Zdroj:* [`IAS_operacni_site_prezentace_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13) s. [13–16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13), [`Zpetna_vazba_intro_CZ_new.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4) s. [4–10](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4). Kapitoly: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md), [9](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F09-zpetna-vazba-a-stabilita.md).

## 13. Chyby operačních sítí a odporové vyvážení

> **Znění:** Chyby reálných operačních sítí. Jaké je základní rozdělení chyb operačních sítí? Nakreslete a vysvětlete obvodové schéma pro odporové vyvážení invertujícího zesilovače s OZ.

> **⚡ Rychlá odpověď**
>
> - **Aditivní** chyby nezávisí na signálu (offset, vstupní proudy, šum), omezují dynamiku zdola. **Multiplikativní** závisí na signálu (konečné $A$, $Z_{in}$, $Z_{out}$, nepřesné odpory): $E\approx-\frac{1}{\beta A}$. Obě mají statickou a dynamickou složku.
> - **Vyvážení. Nakresli:** invertující zesilovač $R_1$, $R_2$ a mezi vstupem + a zemí odpor $R_3 = R_1\parallel R_2$.
> - **Proč:** oba vstupy vidí stejný odpor, vstupní proudy vytvoří stejné úbytky a jejich vliv se odečte. Místo $I_bR_2$ zbude jen $I_{os}R_2$ a zesílený offset $U_{os}\left(1+\frac{R_2}{R_1}\right)$.
>
> ![](magistr/B2M31IASA/img/op_vyvazeni.svg)
>
> *Podle: [Op. sítě, s. 22](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22)*

**📝 Vysvětlení**

| Chyba | Závisí na signálu | Příčina | Projev |
|---|---|---|---|
| **aditivní** | ne | offset $U_{os}$, vstupní proudy $I_b$, šum | posun a šum výstupu, omezí dynamiku **zdola** |
| **multiplikativní** | ano | $A\ne\infty$, konečné $Z_{in}$, $Z_{out}$, nepřesné odpory | chyba zisku $E = \frac{G}{G_I}-1\approx-\frac{1}{\beta A}$ |

Obě mají **statickou** složku (stejnosměrnou) a **dynamickou** (závislou na kmitočtu, čase). Multiplikativní pro $f\ll f_c$: amplitudová $E_A\approx-\frac12(f/f_c)^2$, fázová $\varphi\approx-f/f_c$. V čase: ustálení, přeběh.

**Odporové vyvážení invertujícího zesilovače:** Vstupní proudy bipolárního OZ tečou odpory a tvoří chybové napětí. Superpozicí při $U_{in} = 0$ ([Op. sítě, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19)):

$$
U_{o,os} = U_{os}\left(1+\frac{R_2}{R_1}\right)+I_b^-R_2-I_b^+R_3\left(1+\frac{R_2}{R_1}\right)
$$

$I_b^-$ teče jen přes $R_2$ (na $R_1$ je nulové napětí), $I_b^+$ vytvoří na $R_3$ úbytek, který se zesílí jako na neinvertujícím vstupu.

Proudové členy se vyruší pro ([Op. sítě, s. 20](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20))

$$
R_3 = \frac{I_b^-}{I_b^+}\,(R_1\parallel R_2)\ \Rightarrow\ \text{obvykle}\ \boxed{R_3 = R_1\parallel R_2}
$$

Zbude rozdíl proudů $I_{os} = I_b^--I_b^+$: $\ U_{o,os} = U_{os}\left(1+\frac{R_2}{R_1}\right)+I_{os}R_2$.

**Příklad:** $R_1$ = 10 kΩ, $R_2$ = 100 kΩ, $I_b$ = 80 nA, $I_{os}$ = 20 nA: proudová složka klesne z 8 mV na 2 mV, $R_3$ = 9,1 kΩ. U unipolárních vstupů (pA) nemá vyvážení smysl, u CFOA nefunguje (proudy vstupů spolu nesouvisí).

*Zdroj:* [`IAS_operacni_site_prezentace_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17) s. [17–23](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17), [30](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30). Kapitola: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 14. Kmitočtově závislé zesílení OZ

> **Znění:** Model operačního zesilovače s kmitočtově závislým zesílením. Napište vztah pro operátorový tvar zesílení 1.řádu a vysvětlete jeho význam na asymptotické kmitočtové závislosti zesílení. Jaká přibližná relace platí pro zesílení a šířku pásma v operační síti?

> **⚡ Rychlá odpověď**
>
> $$
> A(p) = \frac{A_0}{1+p/\omega_0},\qquad G\cdot f_c\approx A_0f_0 = f_T = \text{konst.}
> $$
>
> *Zdroj: [Op. sítě, s. 26–27](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*
>
> **Nakresli** $|A|$ v dB proti $\log f$: do **dominantního pólu** $f_0$ vodorovně $A_0$, dál pokles −20 dB/dek, který protne 0 dB v **tranzitním kmitočtu** $f_T = A_0f_0$. V $f_0$ je skutečný modul o 3 dB níž, fáze −45°.
>
> ![Asymptotická charakteristika](magistr/B2M31IASA/img/oz_asymptoty.svg)
>
> *Podle: [Op. sítě, s. 25](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25); [s. 28](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)*
>
> **V síti:** $f_c\approx\beta f_T$, průsečík $|A|$ s přímkou $1/\beta$. Desetkrát větší zisk = desetkrát menší pásmo.

**📝 Vysvětlení**

$$
\boxed{A(p) = A_0\frac{\omega_0}{p+\omega_0} = \frac{A_0}{1+p/\omega_0} = \frac{A_0}{1+p\tau_0}},\qquad A(jf) = \frac{A_0}{1+jf/f_0}
$$

*Zdroj: [Op. sítě, s. 26](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*

- $A_0$: stejnosměrné zesílení (vodorovná asymptota pro $f<f_0$),
- $f_0 = \frac{1}{2\pi\tau_0}$: **dominantní pól**, zlom charakteristiky. Skutečný modul je zde o 3 dB níž, fáze −45°,
- nad $f_0$: pokles **−20 dB/dekádu**, fáze jde k −90°, platí $|A|\approx f_T/f$,
- $f_T = A_0f_0$: **tranzitní kmitočet**, kde $|A| = 1$ (0 dB).

**Operační síť:** dosazením do $G = G_I\dfrac{\beta A}{1+\beta A}$ vznikne zase článek 1. řádu

$$
G(p)\approx\frac{G_I}{1+p/\omega_c},\qquad \boxed{f_c = f_0(1+\beta A_0)\approx\beta f_T}
$$

*odvozeno z [Op. sítě, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16); [s. 26](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*

Graficky je $f_c$ průsečík $|A|$ s přímkou $1/\beta$. Pro neinvertující zapojení $G = 1/\beta$, takže ([Op. sítě, s. 27](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27))

$$
\boxed{G\cdot f_c\approx f_T = \text{konst.}}
$$

**Součin zesílení a šířky pásma je stálý:** 10× větší zisk = 10× menší pásmo. Příklad: $f_T$ = 1 MHz, zisk +10 → 100 kHz.

U invertujícího zapojení je $1/\beta = 1+|G|$, pásmo je tedy menší: zisk −10 → 90,9 kHz, zisk −1 → polovina $f_T$.

*Zdroj:* [`IAS_operacni_site_prezentace_CZ.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24) s. [24–28](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24). Kapitola: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 15. Proudový konvejor

> **Znění:** Proudový konvejor (CC): uveďte jaké rozlišujeme základní typy CC a napište k nim definiční vztahy včetně příslušných impedančních poměrů.

> **⚡ Rychlá odpověď**
>
> Trojbran se svorkami Y, X, Z (proudy kladné dovnitř): $U_X = U_Y$, $\ I_Y = \alpha I_X$, $\ I_Z = \pm I_X$.
>
> - **CCI:** $\alpha = 1$, $I_Y = I_X$, $Z_Y$ malá,
> - **CCII:** $\alpha = 0$, $I_Y = 0$, $Z_Y\to\infty$ (nejpoužívanější),
> - **CCIII:** $\alpha = -1$, $I_Y = -I_X$, $Z_Y$ malá.
>
> U všech $Z_X\to0$ a $Z_Z\to\infty$. Znaménko $I_Z$ rozlišuje CC+ a CC−. CCII = sledovač napětí Y→X a sledovač proudu X→Z.

**📝 Vysvětlení**

Trojbran se svorkami **Y** (vstup, řídicí napětí), **X** (vstup proudu, výstup napětí), **Z** (výstup proudu). Všechny proudy kladné dovnitř.

| Symbol a model CCII | Definiční vztahy |
|---|---|
| Zapojení: ![Symbol proudového konvejoru CCII a jeho model se sledovačem napětí a zdrojem proudu](magistr/B2M31IASA/img/ccii.svg) | $\begin{pmatrix}I_Y\\U_X\\I_Z\end{pmatrix} = \begin{pmatrix}0&\alpha&0\\1&0&0\\0&\pm1&0\end{pmatrix}\begin{pmatrix}U_Y\\I_X\\U_Z\end{pmatrix}$, slovně: $U_X = U_Y$, $I_Y = \alpha I_X$, $I_Z = \pm I_X$ *(podle: [CCII, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1))* |

| Typ | α | Proud Y | $Z_Y$ | $Z_X$ | $Z_Z$ |
|---|---|---|---|---|---|
| **CCI** (1968) | 1 | $I_Y = I_X$ | malá (→ 0) | → 0 | → ∞ |
| **CCII** (1970) | 0 | $I_Y = 0$ | → ∞ | → 0 | → ∞ |
| **CCIII** (1995) | −1 | $I_Y = -I_X$ | malá (→ 0) | → 0 | → ∞ |

- Znaménko + u $I_Z$ označuje **CCII+**, − **CCII−**.
- CCI a CCIII mají na Y malou impedanci jen tehdy, když je malá i na X (proud se vnucuje). CCIII se hodí ke snímání proudu v plovoucí větvi.
- **CCII** je nejpoužívanější: sledovač napětí Y→X a sledovač proudu X→Z. Chová se jako ideální tranzistor (Y = báze, X = emitor, Z = kolektor).

**Skutečné hodnoty:** $R_X$ = 10–50 Ω, $Z_Y$ a $Z_Z$ stovky kΩ až MΩ paralelně s jednotkami pF, přenosy napětí a proudu o málo menší než 1 a kmitočtově závislé.

**Použití bez globální zpětné vazby:** zesilovač $R_2/R_1$, integrátor $1/(pCR)$, převodník U→I:

![](magistr/B2M31IASA/img/ccii_aplikace.svg)

CCII+ a sledovač napětí = transimpedanční zesilovač (AD844). (schéma: podle: OTA_CCII, s. 33 (Moodle); $R_X$ a $C_Z$ skutečného prvku: [CCII, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2))

*Zdroj:* OTA_CCII.pdf (jen Moodle), s. 27–38, [`CM_FB-CCII.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) s. [1–5](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1). Rok CCIII a slovní popis impedance Y u CCI a CCIII jsou doplněné. Kapitola: [18](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F18-proudove-konvejory-cdba-cdta-coa.md).

## 16. Transimpedanční zesilovač: koncepce a zesílení

> **Znění:** Transimpedanční zesilovače (CFOA, TIA): vysvětlete koncepci a proveďte náčrtek obvodového řešení, Zapište základní vztah pro zesílení.

> **⚡ Rychlá odpověď**
>
> **Koncepce:** proudová zpětná vazba. Mezi vstupy je sledovač napětí (+IN velká, −IN malá impedance), chybovou veličinou je proud $I_-$ svorkou −IN. Zrcadla ho zkopírují do uzlu A s velkou impedancí $R_T\parallel C_C$.
>
> **Nakresli:** T1, T2 jako diody se zdroji $I_B$ (spojené emitory = +IN) → báze na báze komplementární sledovač T3, T4 (spojené emitory = −IN) → zrcadla PNP a NPN → uzel A s $R_T\parallel C_C$ → výstupní sledovač.
>
> ![](magistr/B2M31IASA/img/cfa_struktura.svg)
>
> *Podle: [TIA_ADS, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3), opraveno podle [Aktivní prvky, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3)*
>
> **Základní vztah pro zesílení** (kmitočtová závislost daná $R_T$ a $C_C$): $\boxed{\dfrac{U_o}{I_-} = Z_T(j\omega) = \dfrac{R_T}{1+j\omega R_TC_C}}$, $\quad f_0 = \dfrac{1}{2\pi R_TC_C}$
>
> Pod $f_0$ je zisk $R_T$, nad ním klesá o 20 dB/dek a $|Z_T|\approx\frac{1}{\omega C_C}$.

**📝 Vysvětlení**

**T1, T2:** zapojené jako diody, posunou napětí +IN o $\pm U_{BE}$ na báze T3 a T4 (T1 s T3 tvoří zrcadlo N, T2 s T4 zrcadlo P). **T3, T4:** od bází **emitorový sledovač** (velká impedance +IN), od emitorů **společná báze** (malá impedance −IN). **Zrcadla PNP a NPN** (PZP a PZN) přenesou rozdíl $I_{C3}-I_{C4} = I_-$ do uzlu A s transimpedancí $R_T\parallel C_C$, za ním je výstupní **sledovač**.

**Zesílení:** $U_o = Z_TI_-$, $I_-$ teče **ven** z −IN; zisk $Z_T$ je v ohmech. **Napěťové** zesílení z +IN bez zpětné vazby má stejný pól: $A(j\omega) = \dfrac{Z_T}{R_x} = \dfrac{R_T/R_x}{1+j\omega R_TC_C}$. Příklad: $R_T$ = 4 MΩ, $C_C$ = 5 pF → $f_0$ = 8 kHz.

**Chyby na snímku 3:** T2 a T4 jsou tam jako NPN, správně jsou **PNP** (emitory míří do středu), a $I_{IN-}$ má šipku dovnitř místo ven. Správně je obr. 3.5 v [`Aktivni_prvky_v2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3) s. [3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3).

**Se zpětnou vazbou** (neinvertující, $R_2$ z výstupu na −IN, $R_1$ z −IN na zem): $\dfrac{U_o}{U_{in}} = \dfrac{G}{1+\frac{R_2+GR_x}{Z_T}}$, $\;G = 1+\dfrac{R_2}{R_1}$, $\;f_c = \dfrac{1}{2\pi(R_2+GR_x)C_C}$. Odvození a schéma: [kapitola 15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

*Zdroj:* [`TIA_ADS_1.0_present_cz.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=2) s. [2–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=2), [14–16](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14); že jde o závislost na $R_T$ a $C_C$, řekl Náhlík. Kapitoly s interaktivní simulací: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md), [8](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F08-zkouska-model-transimpedancniho-zesilovace.md).

## 17. Zpětná vazba s CFOA a s běžným OZ

> **Znění:** Zpětnovazební obvody s transimpedančními zesilovači. Vysvětlete, jaký je hlavní rozdíl oproti zpětnovazebním obvodům s běžnými OZ (zejména co se týče šířky pásma a zesílení).

> **⚡ Rychlá odpověď**
>
> Ideální zisk je stejný ($1+R_2/R_1$), rozdíl je v chybové veličině: u běžného OZ **napětí** mezi vstupy, u CFOA **proud** do nízkoimpedanční svorky −IN. (odvozeno z [Op. sítě, s. 27](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27); [TIA_ADS, s. 14–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14))
>
> $$
> \text{běžný OZ: }f_c = \frac{f_T}{G},\qquad \text{CFOA: }f_c = \frac{1}{2\pi(R_2+GR_x)C_C}\approx\frac{1}{2\pi R_2C_C}
> $$
>
> - **Běžný OZ:** součin zisku a pásma je stálý. **CFOA:** pro $GR_x\ll R_2$ pásmo na zisku skoro nezávisí; zisk nastaví $R_1$, pásmo $R_2$. Pro velké zisky se chová jako běžný OZ.
> - CFOA má větší rychlost přeběhu, ale předepsané $R_2$ (malé → kmitá) a horší stejnosměrnou přesnost.

**📝 Vysvětlení**

**Hlavní rozdíl:** u běžného OZ (VFA) je chybovou veličinou **napětí** mezi vstupy, u CFOA **proud** do nízkoimpedanční svorky −IN.

Ideální zisk $1+R_2/R_1$ je stejný. Smyčkový přenos je u VFA $\beta A = \dfrac{A(p)}{G}$, u CFOA $\beta A = \dfrac{Z_T(p)}{R_2+GR_x}$. U VFA je v něm přímo zisk $G$, u CFOA pro malé $GR_x$ rozhoduje jen **$R_2$**. Z toho plyne pásmo (odvozeno z [Op. sítě, s. 27](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27); [TIA_ADS, s. 14–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)):

$$
\text{VFA: }f_c = \frac{f_T}{G},\qquad \text{CFOA: }f_c = \frac{1}{2\pi(R_2+GR_x)C_C}\approx\frac{1}{2\pi R_2C_C}
$$

| Pásmo v závislosti na zisku | Význam |
|---|---|
| Graf: ![Graf mezního kmitočtu v závislosti na zesílení pro běžný OZ a CFOA](magistr/B2M31IASA/img/cfa_sirka.png) | **Malé a střední zisky** ($GR_x\ll R_2$): pásmo CFOA je **přibližně konstantní**. Zisk se nastaví $R_1$, pásmo $R_2$, nezávisle na sobě. **Velké zisky** ($GR_x\gg R_2$): $Gf_c = \frac{1}{2\pi R_xC_C}$ = konst., CFOA se chová jako běžný OZ. **Příklad:** $C_C$ = 5 pF, $R_x$ = 50 Ω, $R_2$ = 1 kΩ: pro $G$ = 2 je $f_c$ = 28,9 MHz, pro $G$ = 10 je 21,2 MHz. VFA by klesl pětkrát. *(vlastní graf, podle: [TIA_ADS, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15))* |

| | VFA | CFOA |
|---|---|---|
| vstup −IN | vysokoimpedanční | nízkoimpedanční z principu |
| rychlost přeběhu | $I_0/C_C$, jednotky až stovky V/µs | $10^2$–$10^3$ V/µs |
| volba $R_2$ | volná | **předepsaná**; malé $R_2$ → kmitání, i sledovač ho potřebuje |
| kondenzátor ve zpětné vazbě | ano (integrátor) | přímo ne |
| stejnosměrná přesnost, CMRR | lepší | horší |

*Zdroj:* [`TIA_ADS_1.0_present_cz.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=12) s. [12–17](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=12). Kapitola: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## 18. Modely TIA a rychlost přeběhu

> **Znění:** Modely transimpedančního zesilovače. Vysvětlete model ideálního TIA a nakreslete základní model pro časovou a kmitočtovou oblast. Vysvětlete důvod vysoké rychlosti přeběhu u TIA.

> **⚡ Rychlá odpověď**
>
> - **Ideální TIA:** $Z_T\to\infty$, $Z_{in+}\to\infty$, $Z_{in-} = 0$, $Z_{out} = 0$, bez rušivých zdrojů. Není to ideální OZ, vstup − je nízkoimpedanční.
> - **Kmitočtový model. Nakresli:** sledovač ×1, za ním $R_x$ a svorka −IN; řízený zdroj $I_-$ do $R_T\parallel C_C$; výstupní sledovač $A_b$. $U_o = A_b\frac{R_T}{1+j\omega R_TC_C}I_-$.
> - **Časový model:** proudový integrátor, $\frac{du_A}{dt} = \frac{I_-}{C_C}$, $u_o = A_bu_A$.
> - **Rychlost přeběhu:** proud $I_-$ nabíjející $C_C$ není omezen klidovým proudem, roste s velikostí skoku. U běžného OZ je pevně $SR = I_0/C_C$.
>
> | Kmitočtový model | Časový model |
> |---|---|
> | Zapojení: ![Kmitočtový model transimpedančního zesilovače se sledovačem, odporem Rx a transimpedancí](magistr/B2M31IASA/img/cfa_model.svg) | Zapojení: ![Časový model transimpedančního zesilovače jako proudový integrátor](magistr/B2M31IASA/img/cfa_casovy.svg) |
>
> *Podle: [TIA_ADS, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6); [s. 7](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7)*

**📝 Vysvětlení**

**Ideální TIA (ITIA):**

- $Z_T$ nekonečná a reálná na všech kmitočtech,
- $Z_{in+}\to\infty$, $Z_{in-} = 0$, $Z_{out} = 0$,
- žádné vnitřní rušivé zdroje.

**ITIA není totéž co ideální OZ:** má jeden vstup nízkoimpedanční a mezi vstupy sledovač napětí. Ideální OZ má oba vstupy vysokoimpedanční. Ideální zisk sítě ale vyjde stejný, protože zpětná vazba vynuluje $I_-$.

**Kmitočtový model:** $U_o = A_b\dfrac{R_T}{1+j\omega R_TC_C}\,I_-$. Zahrnuje $R_x$ (= $R_{INV}$), zesílení 1. řádu ($R_T\parallel C_C$) a zisk výstupního sledovače $A_b$. Popisuje pásmo při malých i velkých ziscích, neřeší offset, drift, limitaci a rychlost přeběhu.

**Časový model (proudový integrátor):** $\dfrac{du_A}{dt} = \dfrac{I_-(t)}{C_C}$, $\quad u_o = A_b\,u_A$

**Proč je rychlost přeběhu vysoká:** proud, který nabíjí $C_C$, **není omezený klidovým proudem** rozdílového stupně. Při skoku dodá T3 nebo T4 (třída AB) proud úměrný odchylce (odvozeno z [TIA_ADS, s. 7–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7)):

$$
I_-\approx\frac{G\,\Delta U_{in}}{R_2+GR_x}\ \Rightarrow\ \text{strmost}\ \frac{I_-}{C_C}\ \text{roste s velikostí skoku}
$$

Odezva je exponenciála bez přeběhu, v modelu $SR\to\infty$. Ve skutečnosti ji omezí zrcadla, proudy $I_B$ a parazitní kapacity (stovky až tisíce V/µs). U běžného OZ je $SR = I_0/C_C$ pevné, protože rozdílový stupeň nedá víc než $I_0$.

*Zdroj:* [`TIA_ADS_1.0_present_cz.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5) s. [5–8](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5). Kapitola: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## 19. Transkonduktanční zesilovač (OTA)

> **Znění:** Transkonduktanční zesilovače (OTA): vyjmenujte základní vlastnosti, nakreslete náčrtek modelu a obvodového řešení. Jak můžeme zlepšit linearitu OTA modifikací jeho diferenčního stupně?

> **⚡ Rychlá odpověď**
>
> **OTA** = *Operational Transconductance Amplifier*, operační transkonduktanční zesilovač: $I_o = g_m(U_+-U_-)$, zdroj proudu řízený napětím. Transkonduktance $g_m$ (strmost) = změna výstupního proudu na změnu vstupního napětí; běžný OZ má na výstupu napětí.
>
> - **Vlastnosti:** velká vstupní i výstupní impedance, $g_m$ laditelné klidovým proudem, práce bez zpětné vazby, velké pásmo, malé napájení; lineární jen pro malý vstup.
> - **Nakresli model:** zdroj $g_mU_d$, paralelně $r_o$ a $C_o$. **Obvod:** rozdílový pár M1, M2 se zdrojem $I_0$ a zrcadlo M3, M4, výstup $I_o = I_1-I_2$.
> - **Linearizace 1, rezistory:** patří **do sourců M1 a M2**. Buď $R$ mezi source a společný zdroj $I_0$, nebo jeden $2R$ **mezi oba sourcy** a dva zdroje $I_0/2$. Větší proud zvedne úbytek na $R$, ten zmenší $U_{GS}$ a růst proudu přibrzdí: $g_m' = \frac{g_m}{1+g_mR}$.
> - **Linearizace 2 a 3, bez rezistorů:** křížově vázané páry (zruší se 3. harmonická), adaptivní napájení (klidový proud roste s $U_{in}^2$).
>
> | Symbol a malosignálový model | Jednoduché obvodové řešení |
> |---|---|
> | Zapojení: ![Symbol OTA a jeho malosignálový model se zdrojem proudu, r a C](magistr/B2M31IASA/img/ota_model.svg) <br> **Kam patří rezistory** (linearizace): ![Kam patří degenerační rezistory: R v každém sourcu, nebo 2R mezi sourcy](magistr/B2M31IASA/img/ota_degenerace.svg) | Zapojení: ![Obvod OTA: rozdílový pár M1, M2, zrcadlo M3, M4 a zdroj proudu](magistr/B2M31IASA/img/ota_obvod.svg) |
>
> *Podle: [IAS-OTA, s. 1](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1); rezistory [s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), tam mají hodnoty $R/2$ a $R$; [Micropower, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19) (první stupeň)*

**📝 Vysvětlení**

**Vlastnosti:** $\boxed{I_o = g_m(U_+-U_-)}$, zdroj proudu řízený napětím; velká vstupní i **výstupní** impedance; $g_m$ **se ladí klidovým proudem**; $A_0 = g_mr_o$ = $10^2$–$10^4$; pracuje většinou **bez zpětné vazby**, proto má velké pásmo (omezuje ho hlavně kapacita na výstupu); vhodný pro malé napětí a příkon. Hlavní slabina: linearita jen pro malý vstup.

Pár M1, M2 převede napětí na rozdíl proudů, zrcadlo M3, M4 ho odečte na výstupu: $I_o = I_1-I_2$.

**Nelinearita:**

- bipolární pár: $I_o = I_0\tanh\dfrac{U_{in}}{2U_T}$, $g_m = \dfrac{I_0}{2U_T}$; lineární jen do několika mV,
- MOS pár: $I_o = \sqrt{2I_0K}\,U_{in}\sqrt{1-\dfrac{K U_{in}^2}{2I_0}}$ pro $|U_{in}|\le\sqrt{I_0/K}$, $K = \dfrac{\mu C_{ox}}{2(1+\delta)}\dfrac WL$.

### Zlepšení linearity úpravou rozdílového stupně

![](magistr/B2M31IASA/img/ota_linearizace.svg)

*Podle: [IAS-OTA, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4); [s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

| Metoda | Princip | Cena |
|---|---|---|
| **degenerační odpory** v emitorech/sourcech | místní zpětná vazba, $g_m' = \dfrac{g_m}{1+g_mR}$, rozsah vzroste asi o $I_0R$ | menší $g_m$, víc šumu, hůř se ladí |
| **křížově vázané páry** | proudy dvou různých párů se odečtou tak, že se zruší 3. harmonická: $\left[\frac{(W/L)_1}{(W/L)_2}\right]^{3/2} = \left(\frac{I_{01}}{I_{02}}\right)^{1/2}$ | odečte se i část $g_m$, větší spotřeba |
| **adaptivní napájení** | klidový proud roste s $U_{in}^2$: $I_0 = I_{DC}+k'U_{in}^2$, pro $k' = K/2$ je $I_o = \sqrt{2KI_{DC}}\,U_{in}$ přesně lineární | složitější, citlivé na souběh a pohyblivost |

*Zdroj:* OTA_CCII.pdf (jen Moodle), s. 2–4, 13–26, [`IAS-OTA.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1) s. [1–6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1). Kapitola: [17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md).

## 20. Základní bloky s OTA

> **Znění:** Základní lineární funkční bloky s transkonduktančními zesilovači (OTA). Nakreslete schéma zesilovače napětí a proudu, sumátoru a integrátoru s OTA. Vysvětlete, jaké mají tato zapojení výhody a nevýhody v praktických aplikacích.

> **⚡ Rychlá odpověď**
>
> **Nakresli** (vstup − OTA na zemi):
> - **zesilovač napětí:** odpor $R$ na výstupu, $U_o/U_{in} = g_mR$,
> - **zesilovač proudu:** $R$ na vstupu, $I_o/I_{in} = g_mR$,
> - **sumátor:** spojené výstupy dvou OTA, zátěž je třetí OTA s výstupem na vstupu −, $U_o = \frac{g_{m1}U_1+g_{m2}U_2}{g_m}$,
> - **integrátor:** $C$ na výstupu, $U_o/U_{in} = \frac{g_m}{pC}$.
>
> ![](magistr/B2M31IASA/img/ota_bloky.svg)
>
> *Podle: OTA_CCII, s. 4, 6–9 (Moodle)*
>
> | Vlastnost | + Výhoda | − Nevýhoda |
> |---|---|---|
> | **$g_m$ řídí proud** | zisk i časová konstanta se **ladí elektronicky** | $g_m$ se mění s **teplotou a výrobou** (desítky %), filtr se musí dolaďovat |
> | **bez zpětné vazby** | **velké pásmo**, smyčka se nemůže rozkmitat | **malý lineární rozsah** (mV bipolární, stovky mV MOS) |
> | **výstupem je proud** | sčítání **pouhým spojením** výstupů | **zisk závisí na zátěži**, před malou impedanci patří oddělovací stupeň |
> | **stačí OTA a $C$** | **bez odporů**, $C$ na zemi, snadná integrace | konečné $r_o$: integrátor je **ztrátový** pod $1/(2\pi r_oC)$ |
> | **malý obvod** | malé napájení a **příkon** | horší **šum a přesnost** než síť s OZ |

**📝 Vysvětlení**

| Blok a odvození | + Výhody | − Nevýhody |
|---|---|---|
| **a) Zesilovač napětí** <br> $I_o = g_mU_{in}$ teče do $R$: <br> $U_o = g_mRU_{in}$ | zisk se ladí proudem; vstup nezatěžuje zdroj; prohozením vstupů se otočí znaménko | zátěž je paralelně k $R$ a sníží zisk → oddělovací stupeň; zisk se mění s teplotou jako $g_m$ |
| **b) Zesilovač proudu** <br> $U_R = RI_{in}$, $I_o = g_mU_R$: <br> $I_o = g_mRI_{in}$ | zisk se ladí proudem; velký výstupní odpor, proto zisk skoro nezávisí na $Z_L$ | vstupní odpor je $R$, ideálně má být nulový; $RI_{in}$ se musí vejít do lineárního rozsahu |
| **c) Sumátor** <br> $g_{m1}U_1+g_{m2}U_2 = g_mU_o$: <br> $U_o = \frac{g_{m1}U_1+g_{m2}U_2}{g_m}$ | další vstup = další OTA; každá váha se ladí zvlášť; bez odporů (třetí OTA je $1/g_m$); rozhoduje poměr $g_m$, teplota se vyruší | více OTA: větší příkon, sčítá se šum i ofset; lineární rozsah omezuje vstupy i výstup |
| **d) Integrátor** <br> $g_mU_{in} = pCU_o$: <br> $U_o = \frac{g_m}{pC}U_{in}$ | časová konstanta $C/g_m$ se ladí proudem; $C$ je na zemi; bez zpětné vazby pracuje do vysokých kmitočtů | kvůli $r_o$ je ztrátový pod $1/(2\pi r_oC)$; $g_m/C$ kolísá o desítky % → automatické doladění; parazitní kapacity se přičtou k $C$ |

**Ztrátový integrátor:** k integrátoru d) se připojí OTA jako odpor $1/g_{m2}$ z bloku c), přenos je $\frac{g_{m1}}{pC+g_{m2}}$. Rozdělení výhod a nevýhod po blocích je vlastní úvaha z vlastností OTA (mimo podklady).

*Zdroj:* OTA_CCII.pdf (jen Moodle), s. 5–8, 10–14, [`IAS-OTA.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1). Kapitola: [17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md).
