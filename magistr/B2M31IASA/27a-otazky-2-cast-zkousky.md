# Otázky ke 2. části zkoušky: 1–20

Znění otázek je přesně podle vyučujícího (`moodle/00_otazky_ke_2_casti_zkousky.txt`). Odpovědi jsou sestavené z přednášek, u každé je zdroj. Co v podkladech není, je označené. Pokračování: [otázky 21–41](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

**Jak text používat:** rámeček ⚡ Rychlá odpověď je to, co napsat do testu (u kreslicích otázek i co nakreslit a popsat). Část 📝 Vysvětlení obsahuje schémata, odvození, příklady a na konci zdroj se stranou.

**Simulace s kuličkami** (jak v zapojení tečou proudy): [zrcadla](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md), [diferenční pár](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md), [TIA](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md), [kvadrátor](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md), [nábojová pumpa](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F21-nabojove-pumpy.md), [spínaný kapacitor](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F23-sc-obvody.md), [SI buňka](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F24-si-bunky-a-realne-vlivy.md).

**Značení:** $U_T = kT/q$ je teplotní napětí (25,85 mV při 300 K), $U_{T0}$ prahové napětí tranzistoru MOS, $U_{BE}$ ($U_{EB}$) napětí báze–emitor, $n$ činitel sklonu ve slabé inverzi, $IC$ inverzní faktor, $g_m$ strmost (transkonduktance), $p$ Laplaceův operátor, $f_c$ mezní kmitočet sítě nebo hodinový kmitočet SC obvodů, $f_T$ tranzitní kmitočet, $SR$ rychlost přeběhu (slew rate, největší rychlost změny výstupního napětí $du/dt$, ve V/µs), $G_I$ přenos ideální operační sítě, φ₁ a φ₂ fáze hodin, $D$ vstupní číslo převodníku.

<!-- jen web, PDF blok přeskočí; nechat na jednom řádku --><div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;"><strong>🎧 Audio přehled – BJT vs. MOSFET (saturace, Earlyho jev, modulace délky kanálu, slabá/silná inverze · 6:47)</strong><br><audio controls preload="metadata" style="width:100%;margin-top:0.5em;" src="magistr/B2M31IASA/audio/bjt-vs-mosfet-saturace.m4a">Váš prohlížeč nepodporuje přehrávání audia. <a href="magistr/B2M31IASA/audio/bjt-vs-mosfet-saturace.m4a">Stáhnout audio (.m4a)</a></audio></div>

<div style="margin:0.75em 0 1em;padding:0.75em 1em;border:1px solid #bfdbfe;border-radius:10px;background:#eff6ff;">
<strong>📺 YouTube playlist – IASA zkouškové otázky (#01–#41):</strong> <a href="https://www.youtube.com/playlist?list=PLYhDWPXk-xl8" target="_blank" rel="noopener">IASA – Zkouškové otázky (animovaná videa se schématy, kapitolami a CZ/EN titulky) ↗</a><br>
<strong>🎬 Celovečerák (všech 41 otázek v jednom videu · 3:02:39):</strong> <a href="https://youtu.be/GdoYCeIFxR8" target="_blank" rel="noopener">IASA druhá část zkoušky kolorizováno ↗</a>
</div>

## Připomenutí: bipolární tranzistor (BJT)

**Shockleyho rovnice** (přechod PN): $I = I_S\left(e^{U/nU_T}-1\right)$, $U_T = kT/q \approx$ 26 mV [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4). V propustném směru (nad asi 100 mV) se −1 zanedbá *[vlastní úvaha]*. V tranzistoru se tak chová přechod B–E, výsledný proud ale teče kolektorem ([[18, s. 6–8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6) (zjednodušeno); Earlyho napětí [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)):

$$
I_C = I_S\,e^{U_{BE}/U_T}\left(1+\frac{U_{CE}}{U_A}\right)
$$

Opačně, napětí vyjádřené z proudu *[vlastní výpočet podle* [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6)*]*:

$$
U_{BE} = U_T\ln\frac{I_C}{I_S}
$$

Proud báze v aktivním režimu [[41, s. 5]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=5):

$$
I_C = \beta I_B
$$

$I_S = J_SA$ je saturační proud (roste s plochou emitoru $A$) [[41, s. 10]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=10), $U_A$ Earlyho napětí [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14). $U_{BE}$ bývá 0,6–0,7 V, na desetinásobek proudu vzroste o 60 mV [[38, s. 296]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=6) a s teplotou klesá asi o 2 mV/K [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29).

| Režim (NPN) | Přechod B–E | Přechod B–C | Co platí | Použití |
|---|---|---|---|---|
| **aktivní** | propustně | závěrně | $I_C = \beta I_B$, téměř nezávisí na $U_{CE}$ | zesilovač, zrcadlo [[41, s. 5]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=5), [[41, s. 8]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=8) |
| **saturace** | propustně | propustně | $U_{CE} = U_{CE,sat}\approx$ 0,2 V, $I_C < \beta I_B$ | sepnutý spínač [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14) |
| **závěrný** | závěrně | závěrně | $I_C\approx0$ | rozepnutý spínač *[mimo podklady předmětu]* |
| **inverzní** | závěrně | propustně | prohozený C a E, malé $\beta_R$ | téměř se nepoužívá *[mimo podklady předmětu]* |

![Výstupní charakteristiky BJT](magistr/B2M31IASA/img/prip_bjt.svg)

*Vlastní graf, podle: [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)*

**Malý signál v aktivním režimu.** Strmost (o kolik se změní proud při změně $U_{BE}$) [[38, s. 310]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=20):

$$
g_m = \frac{I_C}{U_T}\approx40\,I_C
$$

Vstupní odpor mezi bází a emitorem [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12):

$$
r_\pi = \frac{\beta}{g_m}
$$

Výstupní odpor mezi kolektorem a emitorem [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12):

$$
r_o = \frac{U_A}{I_C}
$$

**Příklad:** $I_C$ = 1 mA, $\beta$ = 100, $U_A$ = 100 V *[vlastní výpočet]*:

$$
g_m = \frac{1\ \text{mA}}{25{,}85\ \text{mV}} = 39\ \text{mS}
$$

*[vlastní výpočet]*

$$
r_\pi = \frac{100}{38{,}7\ \text{mS}} = 2{,}6\ \text{k}\Omega
$$

$$
r_o = \frac{100\ \text V}{1\ \text{mA}} = 100\ \text{k}\Omega
$$

*[vlastní výpočet]*

**PNP:** totéž s opačnými znaménky napětí a proudů *[mimo podklady předmětu]*.

**Saturační napětí $U_{CE,sat}$** je zbytkové $U_{CE}$ sepnutého tranzistoru, asi **0,1–0,3 V**. Oba přechody vedou a jejich napětí se odečtou *[mimo podklady předmětu]*:

$$
U_{CE,sat} = U_{BE}-U_{BC}
$$

$$
U_{CE,sat} = 0{,}7\ \text V-0{,}5\ \text V = 0{,}2\ \text V
$$

*[mimo podklady předmětu]*

- Je to **nejmenší $U_{CE}$**, při kterém zrcadlo nebo zesilovač ještě funguje; pod ním $I_C$ prudce klesá *[mimo podklady předmětu]*.
- Na $U_{BE}$ skoro nezávisí, s $I_C$ mírně roste. Obdoba u MOSFETu je $U_{DS,sat}$ *[mimo podklady předmětu]*.

**Earlyho jev** (modulace šířky báze): $I_C$ mírně roste s $U_{CE}$, i když se $U_{BE}$ nemění [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14).

![Určení Earlyho napětí z charakteristik](magistr/B2M31IASA/img/prip_early.svg)

*Vlastní graf, podle: [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)*

- **Příčina:** větší $U_{CE}$ → širší vyprázdněná oblast závěrně pólovaného přechodu B–C → užší báze → strmější spád koncentrace elektronů → větší $I_C$ [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), [[38, s. 303]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=13).
- **Earlyho napětí $U_A$:** prodloužené charakteristiky se protnou v $U_{CE} = -U_A$ (typicky 50 V) [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), [[38, s. 303]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=13).
- **MOSFET:** obdobou je modulace délky kanálu, $\lambda\approx1/U_A$; delší kanál ji zmenší [[43, s. 13]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=13).

**Důsledek:** výstupní odpor je konečný. Proto má zrcadlo chybu (řeší ji kaskoda a Wilson) a stupeň má největší možné zesílení *[vlastní výpočet podle* [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12)*]*:

$$
g_mr_o = \frac{I_C}{U_T}\cdot\frac{U_A}{I_C} = \frac{U_A}{U_T}
$$

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 29]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=29)
- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=4), [[18, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[18, s. 6–8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=6), [[18, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=14)
- [20] ŠUBRT, O. *Operační režimy MOS tranzistoru*: [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4)
- [38] HU, C. *Bipolar Transistor*: [[38, s. 296]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=6), [[38, s. 302]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=12), [[38, s. 303]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=13), [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14), [[38, s. 310]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=20)
- [41] DEL ALAMO, J. *The Bipolar Junction Transistor (I): Forward Active Regime*: [[41, s. 5]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=5), [[41, s. 8]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=8), [[41, s. 10]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/f6e04646e02de2f0ebabbc7e3e5adee9_lec17.pdf#page=10)
- [43] DEL ALAMO, J. *MOSFET (II): MOSFET I-V Characteristics (cont.)*: [[43, s. 13]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Připomenutí: MOSFET

Popisují ho **dvě nezávislé otázky:** jak silný je kanál u source (určuje $U_{GS}$ → **inverze**) a jestli kanál sahá až k drainu (určuje $U_{DS}$ → **odporový režim nebo saturace**) [[20, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=2), [[20, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=3).

![](magistr/B2M31IASA/img/prip_mos.svg)

*Vlastní graf, podle: [[1, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=9); [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12)*

| Režim (silná inverze, $K' = \mu C_{ox}$) | Podmínka | Proud | Použití |
|---|---|---|---|
| **odporový** (lineární, triodový) [[43, s. 5]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=5), [[43, s. 6]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=6) | $U_{DS} < U_{GS}-U_{T0}$ | $I_D = K'\frac WL\left[(U_{GS}-U_{T0})U_{DS}-\frac{U_{DS}^2}{2}\right]$ | spínač, řízený odpor |
| **saturace** [[43, s. 6]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=6), [[43, s. 13]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=13) | $U_{DS} \ge U_{GS}-U_{T0}$ | $I_D = \frac{K'}{2}\frac WL(U_{GS}-U_{T0})^2(1+\lambda U_{DS})$ | zesilovač, zrcadlo |

| Inverze (v saturaci) | Slabá | Střední | Silná |
|---|---|---|---|
| $IC = I_D/I_{lim}$ | < 0,1 | 0,1–10 | > 10 [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13) |
| $U_{GS}-U_{T0}$ (pro $n$ = 1,3) | pod −0,07 V | −0,07 až 0,2 V | nad 0,2 V *[vlastní výpočet podle* [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)*]* |
| proud způsobuje | difuze | difuze i drift | drift *[mimo podklady předmětu]* |
| závislost $I_D$ na $U_{GS}$ | exponenciální (jako BJT) | přechod mezi nimi | kvadratická [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10) |
| $g_m$ | $\frac{I_D}{nU_T}$ | mezi nimi | $\frac{2I_D}{U_{GS}-U_{T0}} = \sqrt{2K'\frac WLI_D}$ [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10) |
| saturace od $U_{DS,sat}$ | asi 0,1 V ($4U_T$) | mezi nimi | $U_{GS}-U_{T0}$ [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16) |
| výhoda | největší $g_m/I_D$, malý příkon | kompromis | rychlost, přesná zrcadla [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17) |

- **Inverzní faktor:** $I_{lim} = 2nU_T^2K'\frac WL$ [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13). Režim se volí proudem a poměrem $W/L$.
- **Jeden vzorec pro vše (EKV, saturace):** $I_D = I_{lim}\ln^2\left(1+e^{(U_{GS}-U_{T0})/2nU_T}\right)$ [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7). V tabulce proudů a $g_m$ pro silnou inverzi je $n\approx1$.
- **Nepleť si:** $U_T = kT/q$ je **teplotní** napětí (26 mV při 300 K, roste o 0,086 mV/K), $U_{T0}$ **prahové** napětí (threshold, desetiny voltu, vlastnost tranzistoru) [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4).
- **$U_{DS,sat}$** (saturační napětí, obdoba $U_{CE,sat}$) = nejmenší $U_{DS}$, při kterém je MOSFET v saturaci: kanál se u drainu právě zaškrtí a proud dál skoro neroste [[43, s. 6]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=6). Vzorce a příklad jsou pod seznamem.
- **Hlavní rozdíl:** $U_{CE,sat}$ je skoro pevné (asi 0,2 V), $U_{DS,sat}$ si volí návrhář: širší kanál ($W/L$) nebo menší proud ho zmenší *[vlastní úvaha]*.
- **Pozor na slovo saturace:** u BJT je to sepnutý spínač (malé $U_{CE}$), u MOSFETu naopak zesilovací režim (velké $U_{DS}$). Aktivnímu režimu BJT odpovídá saturace MOSFETu [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14).
- **Závěrný stav:** v jednoduchém modelu je pod $U_{T0}$ proud nulový, ve skutečnosti tam začíná slabá inverze. **PMOS:** opačná znaménka [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4).

**Saturační napětí v silné inverzi** [[43, s. 6]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=6):

$$
U_{DS,sat} = U_{GS}-U_{T0} = \sqrt{\frac{2I_D}{K'W/L}}
$$

**Ve slabé inverzi** [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16):

$$
U_{DS,sat}\approx4U_T\approx0{,}1\ \text V
$$

**Příklad (silná inverze):** $I_D$ = 100 µA, $K'\frac WL$ = 2 mA/V² *[vlastní výpočet]*:

$$
U_{DS,sat} = \sqrt{\frac{2\cdot100\ \mu\text A}{2\ \text{mA/V}^2}} = 0{,}32\ \text V
$$

### Definice prahového napětí $U_{T0}$ (threshold)

Proud při prahu neskočí, roste plynule. Proto je definic víc a na stejném tranzistoru dají hodnoty lišící se o desítky mV [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9).

| Definice | Co říká | Kde se používá |
|---|---|---|
| **Zjednodušená** | $U_{GS}$, od kterého vznikne vodivý kanál a tranzistor „se otevře“ | první přiblížení, spínače [[43, s. 3]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=3) |
| **Fyzikální** (silná inverze) | $U_{GS}$, při kterém je u povrchu stejně indukovaných nosičů, kolik je majoritních nosičů v substrátu; povrchový potenciál je $2\varphi_F$ | teorie, výpočet z technologie [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4) |
| **Modelová** (EKV) | $U_G$, při kterém je pinch-off napětí $U_P\approx\frac{U_G-U_{T0}}{n}$ nulové; střed střední inverze, $IC = \ln^22\approx0{,}5$ | simulace, ruční návrh [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7) |
| **1. Extrapolace v odporovém režimu** | malé $U_{DS}$ (asi 50 mV), tečna k $I_D(U_{GS})$ v místě největšího $g_m$; průsečík s osou minus $U_{DS}/2$ | měření [[39, s. 206]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=12) |
| **2. Extrapolace v saturaci** | přímka proložená $\sqrt{I_D}(U_{GS})$; průsečík s osou | měření, kvadratický model *[mimo podklady předmětu]* |
| **3. Konstantní proud** | $U_{GS}$, při kterém teče smluvený proud, např. $I_D$ = 100 nA · $W/L$ | rychlé výrobní měření [[39, s. 206]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=12), [[40, s. 263]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch7.pdf#page=5) |

![Tři měřicí definice na jednom modelovém tranzistoru se zadaným prahem 0,45 V](magistr/B2M31IASA/img/prip_ut0.svg)

*Mimo přednášky (vlastní graf); náběh proudu kolem prahu: [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9)*

Metoda 1 dá po odečtení $U_{DS}/2$ asi 0,47 V, metoda 2 dá 0,45 V a metoda 3 dá 0,41 V *[vlastní výpočet]*. **U hodnoty prahu proto vždy uveď i metodu.**

**Fyzikální výpočet prahu** [[43, s. 17]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=17):

$$
U_{T0} = U_{FB}+2\varphi_F+\gamma\sqrt{2\varphi_F}
$$

$U_{FB}$ je napětí rovných pásem (V). Fermiho potenciál substrátu $\varphi_F$ (V) [[39, s. 209]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=15):

$$
\varphi_F = U_T\ln\frac{N_A}{n_i}
$$

Substrátový činitel $\gamma$ (V$^{1/2}$) [[39, s. 209]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=15):

$$
\gamma = \frac{\sqrt{2q\varepsilon_{Si}N_A}}{C_{ox}}
$$

$N_A$ je dotace substrátu, $n_i$ vlastní koncentrace nosičů, $C_{ox}$ kapacita oxidu na plochu [[39, s. 209]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=15).

**Skutečný práh $U_{Th}$ není konstanta:**

- **Substrátový jev:** napětí source–substrát ho zvětší, $U_{Th} = U_{T0}+\gamma\left(\sqrt{2\varphi_F+U_{SB}}-\sqrt{2\varphi_F}\right)$. Nula v indexu $U_{T0}$ znamená $U_{SB} = 0$ [[39, s. 208]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=14), [[39, s. 209]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=15).
- **DIBL:** u krátkého kanálu ho zmenší napětí drainu (člen $-\sigma U_{DS}$) [[40, s. 269]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch7.pdf#page=11), [[19, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=7).
- **Teplota:** klesá asi o 1–2 mV/K *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[1, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=9), [[1, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=10), [[1, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12), [[1, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), [[1, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[1, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)
- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)
- [19] *Model tranzistoru MOSFET*: [[19, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=7), [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9)
- [20] ŠUBRT, O. *Operační režimy MOS tranzistoru*: [[20, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=2), [[20, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=3), [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4)
- [38] HU, C. *Bipolar Transistor*: [[38, s. 304]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch8-2.pdf#page=14)
- [39] HU, C. *MOS Transistor*: [[39, s. 206]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=12), [[39, s. 208]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=14), [[39, s. 209]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=15)
- [40] HU, C. *MOSFETs in ICs – Scaling, Leakage, and Other Topics*: [[40, s. 263]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch7.pdf#page=5), [[40, s. 269]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch7.pdf#page=11)
- [43] DEL ALAMO, J. *MOSFET (II): MOSFET I-V Characteristics (cont.)*: [[43, s. 3]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=3), [[43, s. 5]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=5), [[43, s. 6]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=6), [[43, s. 13]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=13), [[43, s. 17]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Připomenutí: základní zapojení tranzistoru
**Název určuje společná elektroda** = ta, na kterou nejde vstup ani z ní výstup; pro signál je uzemněná (zem nebo stálé napětí, i $+U_{CC}$). Tranzistor vždy řídí $U_{BE}$ ($U_{GS}$) a odpovídá proudem $I_C$ ($I_D$), rezistor z proudu udělá napětí. PNP a PMOS jsou stejná zapojení **otočená vzhůru nohama**: emitor (source) je nahoře u $+U_{CC}$ *[mimo podklady předmětu]*.

![Základní zapojení BJT, nahoře NPN, dole PNP](magistr/B2M31IASA/img/prip_zap_bjt.svg)

*[vlastní kresba, mimo podklady předmětu]*

![Základní zapojení MOSFET, nahoře NMOS, dole PMOS](magistr/B2M31IASA/img/prip_zap_mos.svg)

*[vlastní kresba, mimo podklady předmětu]*

Červeně je vstupní signál, modře výstupní. Vstup už obsahuje stejnosměrné předpětí, $U_B$ a $U_G$ jsou stálá napětí *[vlastní úvaha]*.

### Co se v zapojení děje a jaké má vlastnosti

Když **vstupní napětí vzroste:**

| Zapojení | NPN (NMOS) | PNP (PMOS) |
|---|---|---|
| **SE (CS)** | $U_{BE}$ ↑ → $I_C$ ↑ → větší úbytek na $R_C$ → $U_C$ **klesne** | $U_{EB}$ ↓ → $I_C$ ↓ → menší úbytek na $R_C$ (proti zemi) → $U_C$ **klesne** *[vlastní úvaha]* |
| **SC (CD), sledovač** | emitor jde za bází: $U_E = U_B-0{,}7$ V → **vzroste** stejně | $U_E = U_B+0{,}7$ V → **vzroste** stejně [[42, s. 8]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=8) |
| **SB (CG)** | $U_{BE}$ ↓ → $I_C$ ↓ → menší úbytek na $R_C$ → $U_C$ **vzroste** | $U_{EB}$ ↑ → $I_C$ ↑ → větší úbytek na $R_C$ (proti zemi) → $U_C$ **vzroste** *[vlastní úvaha]* |

**Vlastnosti pro malý signál** (stejné pro N i P):

| | SE (CS) | SC (CD) | SB (CG) |
|---|---|---|---|
| Vstup → výstup | B → C (G → D) | B → E (G → S) | E → C (S → D) [[42, s. 3]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=3), [[42, s. 8]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=8), [[42, s. 14]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=14) |
| Napěťové zesílení $A_u$ | $-g_m(R_C\parallel r_o)$, velké, **otáčí fázi** | $\frac{g_mR_E}{1+g_mR_E}\approx1$ | $+g_m(R_C\parallel r_o)$, velké, neotáčí [[42, s. 4]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=4), [[42, s. 9]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=9) |
| Proudové zesílení | $\beta$ | $\beta+1$ | $\alpha = \frac{\beta}{\beta+1}\approx1$ *[mimo podklady předmětu]* |
| Vstupní odpor BJT | $r_\pi$ (střední) | $r_\pi+(\beta+1)R_E$ (**velký**) | $\approx1/g_m$ (**malý**) *[mimo podklady předmětu]* |
| Vstupní odpor MOSFET | ∞ (hradlo) | ∞ (hradlo) | $\approx1/g_m$ (**malý**) [[42, s. 19]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=19) |
| Výstupní odpor | $R_C\parallel r_o$ (velký) | $\approx1/g_m$ (**malý**) | $\approx R_C$ (velký) [[42, s. 19]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=19) |
| Použití | hlavní zesilovací stupeň | oddělení, buzení zátěže | kaskoda, vstup pro proud [[42, s. 19]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=19) |

U MOSFETu platí tytéž vztahy s $R_D$ místo $R_C$ a $R_S$ místo $R_E$ *[vlastní úvaha]*.

| Příklad | SE (CS) | SC (CD) | SB (CG) |
|---|---|---|---|
| **BJT:** $I_C$ = 1 mA, $\beta$ = 100, $U_A$ = 100 V, $R_C = R_E$ = 5 kΩ | $A_u$ = −184, $R_{in}$ = 2,6 kΩ, $R_{out}$ = 4,8 kΩ | $A_u$ = 0,995, $R_{in}\approx$ 0,5 MΩ, $R_{out}\approx$ 25 Ω | $A_u$ = +184, $R_{in}\approx$ 26 Ω *[vlastní výpočet]* |
| **MOSFET:** $I_D$ = 100 µA, $K'\frac WL$ = 2 mA/V², $R_D = R_S$ = 10 kΩ, $r_o\to\infty$ | $A_u$ = −6,3 | $A_u$ = 0,86, $R_{out}$ = 1,4 kΩ | $A_u$ = +6,3, $R_{in}$ = 1,6 kΩ *[vlastní výpočet]* |

**Jak vyšly hodnoty pro BJT.** Strmost *[vlastní výpočet]*:

$$
g_m = \frac{1\ \text{mA}}{25{,}85\ \text{mV}} = 38{,}7\ \text{mS}
$$

Zatěžovací odpor a zesílení zapojení SE *[vlastní výpočet]*:

$$
R_C\parallel r_o = 5\ \text{k}\Omega\parallel100\ \text{k}\Omega = 4{,}76\ \text{k}\Omega
$$

$$
A_u(\text{SE}) = -38{,}7\ \text{mS}\cdot4{,}76\ \text{k}\Omega = -184
$$

*[vlastní výpočet]*

Zesílení a vstupní odpor sledovače SC *[vlastní výpočet]*:

$$
A_u(\text{SC}) = \frac{g_mR_E}{1+g_mR_E} = \frac{193}{194} = 0{,}995
$$

$$
R_{in}(\text{SC}) = r_\pi+(\beta+1)R_E\approx0{,}5\ \text{M}\Omega
$$

**Jak vyšly hodnoty pro MOSFET** *[vlastní výpočet]*:

$$
g_m = \sqrt{2K'\tfrac WL\,I_D} = 0{,}63\ \text{mS}
$$

Zesílení zapojení CS a CD *[vlastní výpočet]*:

$$
A_u(\text{CS}) = -g_mR_D = -6{,}3
$$

$$
A_u(\text{CD}) = \frac{g_mR_S}{1+g_mR_S} = \frac{6{,}3}{7{,}3} = 0{,}86
$$

*[vlastní výpočet]*

- **BJT a MOSFET:** při stejném proudu má BJT mnohem větší $g_m$, proto víc zesiluje a jeho sledovač je bližší jedné. MOSFET zase nebere proud do hradla *[mimo podklady předmětu]*.
- **Sledovač s MOSFETem** má $U_S = U_G-U_{GS}$, kde $U_{GS}$ závisí na proudu. Substrátový jev zesílení ještě trochu zmenší [[42, s. 11]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=11), [[42, s. 12]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=12).
- **Kde to v otázkách potkáš:** SE/CS je zesilovací stupeň OZ (ot. 23), SC výstupní sledovač a SB vstup −IN transimpedančního zesilovače (ot. 17), CG horní tranzistor kaskody (ot. 10) *[vlastní úvaha]*.
- **Paměťová pomůcka:** SE zesílí a otočí, SC jen zopakuje a posílí proud, SB zesílí napětí a neotočí [[42, s. 19]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=19), [[42, s. 20]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=20).

Zkratky SE, SC a SB = společný emitor, kolektor a báze, u MOSFETu CS, CD a CG = common source, drain a gate. SC v této kapitole neznamená spínané kapacitory *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [42] DEL ALAMO, J. *Transistor Amplifiers (II): Other Amplifier Stages*: [[42, s. 3]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=3), [[42, s. 4]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=4), [[42, s. 8]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=8), [[42, s. 9]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=9), [[42, s. 11]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=11), [[42, s. 12]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=12), [[42, s. 14]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=14), [[42, s. 19]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=19), [[42, s. 20]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf#page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## 1. Proudový přenos: motivace a srovnání

> **Znění:** Obvody s proudovým přenosem: uveďte motivaci a důvody uplatnění proudového přenosu, zejména v porovnání s napěťovým přenosem. Demonstrujte na základních stavebních blocích – proudové zrcadlo a zesilovací stupeň.

> **⚡ Rychlá odpověď**
>
> Informaci nese **proud**, napětí uzlů je jen pomocné: velké změně proudu odpovídá malá změna napětí [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9), [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11).
> - **Motivace:** nízké napájení (pod 1,5 V) [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), rychlost díky malým impedancím a rozkmitu napětí [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), slučitelnost s digitální CMOS [[4, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=19), sčítání pouhým spojením vodičů *[vlastní úvaha]*.
>
> **Nakresli** zrcadlo a vedle něj zesilovací stupeň [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9):
>
> ![Proudové zrcadlo a vedle něj napěťový zesilovací stupeň se společným emitorem](magistr/B2M31IASA/img/cm_vs_stupen.svg)
>
> *Podle: [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9)*
>
> **Proudové zrcadlo:** $I_1$ vytvoří $U_{BE}$ a stejné $U_{BE}$ vytvoří $I_2$ [[11, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1):
>
> $$\frac{I_2}{I_1} = \frac{A_2}{A_1}$$
>
> - $A_1$, $A_2$ jsou **plochy emitorů** T1 a T2 [[11, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1). U FETu je místo nich poměr $W/L$ [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3).
> - Logaritmus a exponenciála se vyruší, proto je zrcadlo lineární i pro velký signál [[4, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=10), [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11).
> - Desetinásobný proud změní $U_{BE}$ jen o 60 mV *[vlastní výpočet podle* [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11)*]*.
>
> **Zesilovací stupeň:** $U_{BE}$ řídí proud a ten vytvoří úbytek na $R$ [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9):
>
> $$U_2 = U_{CC}-RI_C$$
>
> $$A_u = -g_mR$$
>
> Závislost je exponenciální, lineární jen pro několik mV. Potřebuje velký rozkmit a je pomalejší [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #01 (3:04 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/u_sNqZZXlM0" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/u_sNqZZXlM0" title="IASA #01 – Proudový přenos: motivace a srovnání" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Motivace:**

1. **Nízké napájení** (z 5 V na 3 V a pod 1,5 V): napěťový signál nemá prostor, proudový ano [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8).
2. **Rychlost:** malá impedance uzlů i rozkmit napětí, kapacity se nabíjejí málo ($i = C\,du/dt$) [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12).
3. **Šum a rozlišení:** 16 bitů při malém napájení znamená LSB asi 15 µV, tedy úroveň šumu [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8).
4. **Jednodušší operace:** sčítání proudů je jen spojení vodičů *[vlastní úvaha]*.
5. **Slučitelnost** s běžnou digitální CMOS (jeden čip) [[4, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=19), [[5, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=3).

**Zrcadlo krok za krokem.** Proud $I_1$ vytvoří na T1 napětí [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9):

$$
U_{BE} = nU_T\ln\left(\frac{I_1}{I_{0E}}+1\right)
$$

Stejné $U_{BE}$ je i na T2 a vytvoří proud $I_2$. Proudy jsou proto v poměru ploch emitorů [[11, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1).

**Zesilovací stupeň krok za krokem.** Vstupní napětí určí proud [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9):

$$
I_C = I_{0E}\left(e^{U_{BE}/nU_T}-1\right)
$$

Proud vytvoří úbytek na $R$, a tím výstupní napětí a zesílení *[vlastní výpočet podle* [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9)*]*:

$$
U_2 = U_{CC}-RI_C
$$

$$
A_u = \frac{\Delta U_2}{\Delta U_{BE}} = -g_mR
$$

Stupeň je lineární jen pro několik mV, potřebuje velký rozkmit a na velkém $R$ se pomalu nabíjí kapacita *[vlastní úvaha]*.

| | Napěťový přenos | Proudový přenos |
|---|---|---|
| ideální vstup / výstup | $Z_{in}\to\infty$, $Z_{out}\to0$ | $Z_{in}\to0$, $Z_{out}\to\infty$ [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12) |
| sčítání | zesilovač a odpory | uzel *[vlastní úvaha]* |
| rozbočení | uzel | další výstup zrcadla *[vlastní úvaha]* |
| linearita | nutná zpětná vazba | plyne z principu [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11) |
| hlavní omezení | napájení, rychlost přeběhu $SR$ (slew rate), tranzitní kmitočet $f_T$ | souběh tranzistorů [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12) |

**Zrcadlo s FETy (MOS).** Proud v saturaci [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3):

$$
I_D = \frac{K'}{2}\frac{W}{L}(U_{GS}-U_{T0})^2
$$

Oba tranzistory mají stejné $U_{GS}$ i $U_{T0}$, závorka se tedy zkrátí [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3):

$$
\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}
$$

Rozhoduje poměr šířky a délky kanálu, ne plocha $W\cdot L$ [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3). Při stejném $L$ stačí poměr šířek $W_2/W_1$. $U_{GS}$ se mění s **odmocninou** proudu [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11).

**Zdroje k otázce**

- [4] ŠUBRT, O. *Analogová technika a její budoucnost*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), [[4, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=9), [[4, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=10), [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11), [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=19)
- [5] *Současná analogová technika; Proudový mód a „smíšený" mód*: [[5, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=3)
- [11] *Proudová zrcadla*: [[11, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1), [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md), [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md).

## 2. Typický informatický systém

> **Znění:** Uveďte schéma typického informatického systému, popište blokově jeho hlavní části. Vysvětlete jakým způsobem mohou analogové bloky limitovat výkonnost soudobých systémů pro zpracování informace.

> **⚡ Rychlá odpověď**
>
> **Nakresli řetězec:** měnič (senzor) → analogové předzpracování (zesílení, antialiasingový filtr, vzorkování) → **A/D** → digitální zpracování → **D/A** → analogové dokončení (rekonstrukční filtr, výkon) → měnič (aktuátor); ke všem částem napájecí zdroje [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4), [[4, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=5).
>
> ![](magistr/B2M31IASA/img/inf_system.svg)
>
> **Omezení analogem:** chyba vzniklá před A/D se už digitálně neopraví *[vlastní úvaha]*. Šum, offset, zkreslení a nesouběh omezí skutečný počet bitů (12 bitů = 72 dB, 1 LSB je $1/2^{12}$ = 0,025 % rozsahu) [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6), pásmo a doba ustálení rychlost, jitter a aliasing vzorkování, nízké napájení dynamiku. Výkonnost určuje nejhorší analogový blok, většinou A/D převodník. Schéma podle [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #02 (2:58 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/Xcf6HzSiF7E" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/Xcf6HzSiF7E" title="IASA #02 – Typický informatický systém a omezení analogovými bloky" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

1. **Měnič na vstupu** (mikrofon, senzor): neelektrická veličina → elektrický signál [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4).
2. **Analogové předzpracování:** zesílení na rozsah převodníku, antialiasingový filtr, vzorkování a **A/D převod** [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4), [[4, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=5).
3. **Digitální trakt:** přenos, uložení, zpracování (DSP) [[4, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=5).
4. **Analogové dokončení:** **D/A převod**, rekonstrukční filtr, výkonové zesílení [[4, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=5).
5. **Měnič na výstupu** (sluchátko, motor) [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4).
6. **Napájecí zdroje** všech částí [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4).

**Jak analogové bloky omezují systém:** chyba vzniklá před převodníkem se už digitálně neopraví. Přesnost analogové části musí odpovídat délce slova [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6):

| Slovo | Dynamika | Analogová chyba odpovídající 1 bitu |
|---|---|---|
| 8 bitů | 48 dB | 0,4 % |
| 12 bitů | 72 dB | 0,025 % |
| 16 bitů | 96 dB | 0,0015 % |

**Analogová chyba** [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6) tu není povolená mez, ale velikost 1 bitu (1 LSB) v procentech plného rozsahu: $\frac{U_{LSB}}{U_{FS}} = \frac{1}{2^N}$; dynamika $20\log 2^N \approx 6{,}02N$ dB. Příklad: 12 bitů, rozsah 5 V → odchylka 1,2 mV posune výsledek o 1 bit. V praxi se obvykle chce chyba do ½ LSB (vzorec, příklad a ½ LSB jsou doplněné) *[vlastní výpočet]*.

- **Šum, offset, zkreslení, nesouběh** omezí skutečný počet bitů (ENOB) *[mimo podklady předmětu]*.
- **Šířka pásma, doba ustálení a rychlost přeběhu** omezí rychlost vzorkování (požadavek: jednotky až desítky MHz, $10^2$ V/µs) [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8).
- **Jitter a aliasing** při vzorkování znehodnotí i dokonalý převodník *[mimo podklady předmětu]*.
- **Napájení a příkon:** nízké napětí zmenší rozkmit, a tím dynamiku [[5, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=4).
- **Technologie:** analog se musí vejít na čip v digitální CMOS, kde nejsou přesné odpory a kapacity [[5, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=3).

Celkové rozlišení a rychlost proto určuje nejhorší analogový blok, většinou A/D převodník se vstupním obvodem *[vlastní úvaha]*.

**Zdroje k otázce**

- [4] ŠUBRT, O. *Analogová technika a její budoucnost*: [[4, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=4), [[4, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=5), [[4, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=6), [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8)
- [5] *Současná analogová technika; Proudový mód a „smíšený" mód*: [[5, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=3), [[5, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P1_uvod.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md), [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 3. Obecné schéma soustavy v proudovém módu
> **Znění:** Řešení obvodů v proudovém módu. Uveďte obecné schéma soustavy s proudovým režimem. Vyjmenujte, které parametry v proudovém režimu mohou vycházet výhodněji než v napěťovém režimu?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** zdroj $I_g$ s $Y_g$ → dvojbran ($Z_{inK}$, řízený zdroj $P_{IK}I_1$, $Z_{outK}$) → zátěž $Z_L$. V celé soustavě: převodníky U→I → jádro v proudovém módu → převodník I→U [[4, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13), [[4, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16).
>
> ![Linearizovaný dvojbran mezi zdrojem a zátěží](magistr/B2M31IASA/img/cm_dvojbran.svg)
>
> *Podle: [[4, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13); zdroj a zátěž: [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)*
>
> ![Celá soustava s převodníky na vstupu a výstupu](magistr/B2M31IASA/img/cm_smiseny.svg)
>
> *Podle: [[4, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16)*
>
> **Proudový přenos** (vstup i výstup je dělič proudu) [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15):
>
> $$P_I = \frac{I_L}{I_g} = \beta_K\cdot\frac{1}{1+Y_gZ_{inK}}\cdot\frac{1}{1+Y_{outK}Z_L}$$
>
> **Ideálně** $Z_{inK} = 0$ a $Z_{outK} = \infty$, oba zlomky jsou 1 [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15):
>
> $$P_I = \beta_K$$
>
> **Výhodnější může být:** šířka pásma, rychlost přeběhu, minimální napájení a příkon, dynamický rozsah při nízkém napájení, linearita velkého signálu, složitost a plocha, slučitelnost s CMOS [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #03 (2:47 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/6v5R0sOktG4" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/6v5R0sOktG4" title="IASA #03 – Obecné schéma soustavy v proudovém módu a porovnání parametrů" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Linearizovaný dvojbran:**

**Co počítám:** jaká část proudu zdroje $I_g$ dojde do zátěže $Z_L$ [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15).

**Krok 1. Vstup je dělič proudu** mezi vnitřní admitancí zdroje $Y_g$ a vstupem $Z_{inK}$ *[vlastní výpočet podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)*]*:

$$
I_1 = I_g\cdot\frac{1}{1+Y_gZ_{inK}}
$$

**Krok 2. Řízený zdroj** proud zesílí přenosem nakrátko [[4, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=14), [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15):

$$
P_{IK} = \left.\frac{I_2}{I_1}\right|_{U_2=0} = \beta_K
$$

**Krok 3. Výstup je zase dělič proudu** mezi $Y_{outK}$ a zátěží $Z_L$ *[vlastní výpočet podle* [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15)*]*:

$$
I_L = \beta_KI_1\cdot\frac{1}{1+Y_{outK}Z_L}
$$

**Výsledek** [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15):

$$
\boxed{P_I = \frac{I_L}{I_g} = \beta_K\cdot\frac{1}{1+Y_gZ_{inK}}\cdot\frac{1}{1+Y_{outK}Z_L}}
$$

| Veličina | Význam | Jednotka |
|---|---|---|
| $I_g$, $Y_g$ | proud a vnitřní admitance zdroje | A, S |
| $Z_{inK}$ | vstupní impedance dvojbranu | Ω |
| $Y_{outK} = 1/Z_{outK}$ | výstupní admitance dvojbranu | S |
| $\beta_K$ | proudový přenos nakrátko | – |
| $I_L$, $Z_L$ | proud a impedance zátěže [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15) | A, Ω |

**Ideál:** $Z_{inK} = 0$, $Z_{outK} = \infty$. Pak $P_I = \beta_K$ a nezáleží na zdroji ani zátěži [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15).

### Celá soustava (smíšený mód) a výhody

Okolí pracuje většinou s napětím. Proto jsou na vstupu převodníky U→I, uvnitř jádro v čistě proudovém módu a na výstupu převodník I→U [[4, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16). Příklad: transimpedanční zesilovač (vstup i výstup napěťový, uvnitř proudový) [[4, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=17).

**Co vychází výhodněji než v napěťovém módu:** **šířka pásma** (malé impedance uzlů, krátké časové konstanty $ZC$), **rychlost přeběhu** (kapacity se nabíjejí na malé napětí) [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18), **minimální napájecí napětí** a příkon [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), **dynamický rozsah** při nízkém napájení, **linearita** velkého signálu (kompenzace logaritmus–exponenciála) [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11), **složitost a plocha** (sčítání bez zesilovače, není nutný OZ ani přesné odpory) [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18), **slučitelnost** s digitální CMOS [[4, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=19).

**Nevýhody:** přesnost stojí na souběhu tranzistorů, každý odběr potřebuje kopii proudu, konečné $Z_{out}$ způsobuje chybu *[vlastní úvaha]*.

**Zdroje k otázce**

- [4] ŠUBRT, O. *Analogová technika a její budoucnost*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=8), [[4, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=11), [[4, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=12), [[4, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=13), [[4, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=14), [[4, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=15), [[4, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=16), [[4, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=17), [[4, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=18), [[4, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_uvod_analog_CZ.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md).

## 4. Tellegenův teorém a kvazivýkony
> **Znění:** Transformace obvodů z napěťového do proudového módu. Teoretický základ přidružené transformace – Tellegenův teorém, kvazivýkony.

> **⚡ Rychlá odpověď**
>
> **Tellegenův teorém** [[6, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=3), [[6, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=9):
>
> $$\sum_k u_ki_k = 0$$
>
> Plyne jen z Kirchhoffových zákonů, tedy z **topologie**. Platí i pro nelineární a časově proměnné prvky [[6, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=3), [[6, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=9).
>
> **Kvazivýkony:** napětí ze sítě A a proudy z jiné sítě B se stejnou topologií [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6):
>
> $$\sum_k u_k^Ai_k^B = 0$$
>
> $$\sum_k u_k^Bi_k^A = 0$$
>
> Není to skutečný výkon [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6).
>
> ![Číselné ověření na dvou sítích](magistr/B2M31IASA/img/tellegen.svg)
>
> *Vlastní příklad podle: [[6, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=8)*
>
> **Přidružená síť** $\hat N$ se zvolí tak, aby zmizel příspěvek vnitřních větví. Pasivní prvky zůstanou, řízené zdroje si prohodí vstup a výstup [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=19):
>
> $$\hat{\mathbf R} = \mathbf R^T$$
>
> Napěťový přenos původní sítě je pak stejný jako proudový přenos přidružené sítě [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12):
>
> $$\frac{U_o}{U_{in}}\Big|_N = \frac{I_o}{I_{in}}\Big|_{\hat N}$$
>

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #04 (4:38 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/yh6G7w5E82M" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/yh6G7w5E82M" title="IASA #04 – Tellegenův teorém, kvazivýkony a přidružená transformace" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Tellegenův teorém:** v každém obvodu s $b$ větvemi a spotřebičovou orientací je v každém okamžiku $\sum_{k=1}^{b}u_ki_k = 0$ (součet okamžitých výkonů všech větví je nula) [[6, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=3), [[6, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=5).

### Odvození

**Krok 1. Napětí větví plynou z uzlových napětí** (2. Kirchhoffův zákon) *[vlastní úvaha]*:

$$
\mathbf u = \mathbf A^T\mathbf v
$$

**Krok 2. Součet proudů v každém uzlu je nula** (1. Kirchhoffův zákon) *[vlastní úvaha]*:

$$
\mathbf A\mathbf i = 0
$$

**Krok 3. Dosadíme do součtu výkonů** *[vlastní úvaha]*:

$$
\mathbf u^T\mathbf i = \mathbf v^T\mathbf A\mathbf i = 0
$$

$\mathbf u$ a $\mathbf i$ jsou napětí a proudy větví, $\mathbf v$ uzlová napětí a $\mathbf A$ incidenční matice (které větve vedou do kterého uzlu). Vlastnosti prvků se nikde neobjevily, jen **topologie** ($\mathbf A$). Platí tedy i pro nelineární a časově proměnné prvky *[vlastní úvaha]*.

### Kvazivýkony a přidružená síť

**Kvazivýkony:** vezmeme-li napětí ze sítě A a proudy z **jiné** sítě B se stejnou topologií, platí stále [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6)

$$
\boxed{\sum_k u_k^A\,i_k^B = 0}
$$

$$
\boxed{\sum_k u_k^B\,i_k^A = 0}
$$

Součin $u^Ai^B$ není skutečný výkon, proto „kvazivýkon“ [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6). Místo dvou sítí to mohou být i dva stavy jedné sítě (jiné buzení, hodnoty prvků) [[6, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=7). (vzorec: [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6))

**Pozor, sítě A a B na obrázku nahoře nejsou transformace.** Mají schválně různé, libovolně zvolené odpory; ukazují jen, že teorému stačí stejná topologie [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6).

**Cesta k přidružené síti:** oba součty odečteme a oddělíme brány od vnitřních větví (odvozeno z [[6, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11)):

$$
\sum_{\text{brány}}(u\hat i-\hat ui)+\sum_{\text{vnitřní}}(u_k\hat i_k-\hat u_ki_k) = 0
$$

Prvky sítě $\hat N$ zvolíme tak, aby vnitřní součet byl nula. Pro $\mathbf u = \mathbf R\mathbf i$ to splní [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=19):

$$
\hat{\mathbf R} = \mathbf R^T
$$

Pasivní prvky (diagonála) zůstanou, řízené zdroje si prohodí vstup a výstup [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14). Z bran potom vyjde [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12):

$$
\frac{U_o}{U_{in}}\Big|_{N} = \frac{I_o}{I_{in}}\Big|_{\hat N}
$$

Napěťový přenos se tedy převede na stejný proudový přenos [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12). Zachovají se i citlivosti [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2).

### Číselný příklad: přidružená síť k síti A

Hodnoty se nehledají, jen opíšou *[vlastní výpočet podle* [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13)*]*:

1. Odpory 2 kΩ, 6 kΩ a 6 kΩ zůstanou [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13).
2. Zdroj 10 V se nahradí zkratem, teče jím $I_o$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).
3. Do výstupního uzlu (napětí na větvi 4) se připojí zdroj $I_{in}$ libovolné velikosti [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).

**Paralelní spojení** dvou odporů *[vlastní výpočet]*:

$$
6\ \text{k}\Omega\parallel6\ \text{k}\Omega = 3\ \text{k}\Omega
$$

**Původní síť je dělič napětí** (10 V → 6 V) *[vlastní výpočet]*:

$$
\frac{U_o}{U_{in}} = \frac{3}{2+3} = 0{,}6
$$

**Přidružená síť je dělič proudu** (10 mA → 6 mA) *[vlastní výpočet]*:

$$
\frac{I_o}{I_{in}} = \frac{3}{2+3} = 0{,}6
$$

Oba přenosy jsou stejné, jak má být [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).

**Zdroje k otázce**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), [[6, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=3), [[6, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=8), [[6, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=9), [[6, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=11), [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 5. Přidružená transformace: pravidla

> **Znění:** Přidružená transformace – pravidla a postup transformace obvodu z napěťového do proudového módu a naopak. Uveďte přehledně výsledky transformace známých obvodových prvků a bloků.

> **⚡ Rychlá odpověď**
>
> 1. Zdroj $U_{in}$ → **zkrat**, jeho proud je výstup $I_o$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).
> 2. Na původní výstup $U_o$ → **zdroj proudu** $I_{in}$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).
> 3. R, L, C a topologie **beze změny** [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13).
> 4. Aktivní prvky → přidružené s **prohozeným vstupem a výstupem**: napěťový zesilovač (VCVS) ↔ proudový zesilovač (CCCS) se stejným $A$; VCCS ($g_m$) a CCVS ($r$) zůstanou stejného typu, jen se otočí [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14); nulátor ↔ norátor [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17); OZ → proudový OZ (COA) [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20).
>
> **Příklad:** článek RC. Dělič napětí se změní na dělič proudu se stejným přenosem *[vlastní výpočet podle* [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*]*:
>
> ![Článek RC a jeho přidružená síť](magistr/B2M31IASA/img/adj_rc.svg)
>
> *Vlastní příklad podle pravidel: [[6, s. 12–13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*
>
> **Výsledek** [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12):
>
> $$\frac{I_o}{I_{in}} = \frac{U_o}{U_{in}}$$
>
> Naopak se postupuje stejně (dvojí transpozice) *[vlastní úvaha]*. Zachová se přenos a citlivosti [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), **ne impedance** *[vlastní úvaha]*.

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #05 (3:34 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/_F5RKw8YJKE" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/_F5RKw8YJKE" title="IASA #05 – Přidružená transformace: pravidla, postup a přehled prvků" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Postup (napěťový → proudový mód):**

1. **Vstup:** zdroj $U_{in}$ nahradíme **zkratem**, proud zkratem je nový výstup $I_o$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).
2. **Výstup:** do původního výstupu $U_o$ připojíme **zdroj proudu** $I_{in}$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).
3. **Pasivní prvky** i topologii necháme beze změny [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13).
4. **Aktivní prvky** nahradíme přidruženými podle tabulky a **prohodíme jim vstupní a výstupní svorky** [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14).
5. Výsledek: $A_i = I_o/I_{in}$ má stejný tvar jako původní $A_u = U_o/U_{in}$ [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12).

| Původní prvek | Přidružený prvek |
|---|---|
| R, L, C, ideální transformátor | beze změny [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13) |
| VCVS (CCCS) se ziskem $A$ | CCCS (VCVS) se ziskem $A$, prohozené brány [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15) |
| CCVS, VCCS | stejný typ, prohozené brány [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15) |
| nulátor, norátor | norátor, nulátor [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17) |
| ideální OZ | ideální OZ s prohozeným vstupem a výstupem [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17), [[6, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=21) |
| skutečný OZ (konečné $A$) | proudový OZ (COA) [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17), [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20) |

**Naopak (proudový → napěťový mód):** postup je stejný, protože dvojí transpozice vrátí původní síť: $(\mathbf R^T)^T = \mathbf R$. Zdroj $I_{in}$ → výstup naprázdno $U_o$, výstupní zkrat → zdroj $U_{in}$, CCCS → VCVS *[vlastní úvaha]*.

**Nejjednodušší příklad:** článek RC (obrázek je v rychlé odpovědi). Dělič napětí se změní na dělič proudu *[vlastní výpočet podle* [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12)*]*:

$$
\frac{U_o}{U_{in}} = \frac{1}{1+pRC} = \frac{I_o}{I_{in}}
$$

**Pozor:** zachová se **přenos a citlivosti** [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), ne impedance *[vlastní úvaha]*. Přidružená síť není duální síť (R zůstává R, C zůstává C, zapojení se nemění) [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13).

### Zkratky a otočení aktivních prvků

**Zkratky řízených zdrojů:** první dvojice písmen říká, čím je zdroj řízen, druhá, co dává. **VC** = voltage-controlled (řízený napětím), **CC** = current-controlled (řízený proudem), **VS** = voltage source (zdroj napětí), **CS** = current source (zdroj proudu) [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15).

| Zkratka | Význam | Co dělá | Po transformaci (otočený) |
|---|---|---|---|
| **VCVS** | zdroj napětí řízený napětím (napěťový zesilovač) | $U_2 = AU_1$ | **CCCS**: snímá proud na bráně 2, dává $A$krát větší proud na bráně 1 [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14) |
| **CCCS** | zdroj proudu řízený proudem (proudový zesilovač) | $I_2 = AI_1$ | **VCVS**: snímá napětí na bráně 2, dává $A$krát větší napětí na bráně 1 [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14) |
| **VCCS** | zdroj proudu řízený napětím (strmost, OTA) | $I_2 = g_mU_1$ | **VCCS** se stejným $g_m$, opačným směrem [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14) |
| **CCVS** | zdroj napětí řízený proudem (transimpedance) | $U_2 = rI_1$ | **CCVS** se stejným $r$, opačným směrem [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14) |
| **OZ** | operační zesilovač | VCVS s velkým $A$ | **COA** [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20) |
| **COA** | current operational amplifier, proudový operační zesilovač | CCCS s velkým $A$ | **OZ** [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20) |

- **Nulátor:** $u = 0$ a zároveň $i = 0$, model vstupu ideálního OZ. **Norátor:** $u$ i $i$ libovolné, model jeho výstupu. Prohodit vstup a výstup proto znamená prohodit nulátor a norátor [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17).
- **Proč se prvky otáčejí:** v přidružené síti se prohodil vstup a výstup celého obvodu, signál tedy musí i aktivním prvkem projít opačně *[vlastní úvaha]*.
- **Co se stane s branou:** snímač napětí (nulový proud) ↔ zdroj proudu, zdroj napětí ↔ snímač proudu (zkrat). Proto z VCVS vznikne CCCS, ale VCCS a CCVS zůstanou stejného typu *[vlastní úvaha]*.
- **Příklad:** zesilovač 1 V → 10 V (VCVS, $A = 10$) se změní na zesilovač 1 mA → 10 mA (CCCS, $A = 10$) zapojený opačně *[vlastní výpočet podle* [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14)*]*.

Znaménka závisí na zvolených směrech. Pravidla jsou ze snímků, vysvětlení bran a příklad jsou doplněné *[vlastní úvaha]*.

**Zdroje k otázce**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=2), [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 12–13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=15), [[6, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=17), [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20), [[6, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 6. Neinvertující zesilovač a jeho adjungovaná varianta

> **Znění:** Přidružená transformace – praktický příklad. Nakreslete schéma napěťového neinvertujícího zesilovače s OZ a jeho adjungované varianty v proudovém režimu. Uveďte základní vztah pro zesílení v napěťovém a proudovém režimu.

> **⚡ Rychlá odpověď**
>
> **Nakresli:**
> - **napěťový:** $U_{in}$ na vstup +, dělič $R_F$ (z výstupu na −) a $R_G$ (z − na zem) [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20),
> - **proudový:** proudový OZ (COA), $I_{in}$ do jeho vstupu, $R_F$ ze vstupu na svorku −, $R_G$ z ní na zem, svorka + zkratovaná na zem, zkratem teče $I_o$ [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20).
>
> ![](magistr/B2M31IASA/img/adj_neinv.svg)
>
> *Podle: [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*
>
> $$A_u = \frac{U_o}{U_{in}} = 1+\frac{R_F}{R_G}$$
>
> $$A_i = \frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}$$
>
> *Zdroj: [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*
>
> Zesílení je stejné. Napěťový má velký vstupní a malý výstupní odpor, proudový naopak [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #06 (3:01 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/OrBPlTV2_yg" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/OrBPlTV2_yg" title="IASA #06 – Neinvertující zesilovač s OZ a jeho adjungovaná varianta (COA)" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Napěťový režim (vlevo).** Ideální OZ: $U_- = U_{in}$, do vstupu neteče proud, takže $U_{in} = U_o\dfrac{R_G}{R_G+R_F}$ [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20) a

$$
\boxed{A_u = \frac{U_o}{U_{in}} = 1+\frac{R_F}{R_G}}
$$

**Převod:** 1. $U_{in}$ → zkrat, měříme $I_o$. 2. Do bývalého výstupu připojíme $I_{in}$. 3. $R_F$, $R_G$ zůstanou. 4. OZ (VCVS) → proudový OZ (CCCS), jehož vstup je v místě původního výstupu a rozdílový výstup v místě původních vstupů [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14).

**Proudový režim (vpravo).** Pro $A\to\infty$ je vstupní proud COA nulový a jeho vstup je virtuální zem [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20):

1. celý $I_{in}$ teče přes $R_F$, uzel $R_F$–$R_G$ má napětí $U_x = -R_FI_{in}$ *[vlastní výpočet podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*]*,
2. přes $R_G$ přitéká ze země $R_FI_{in}/R_G$ *[vlastní výpočet podle* [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)*]*,
3. výstup COA musí z uzlu odebrat $I_{in}+\frac{R_F}{R_G}I_{in}$; stejný proud teče i druhou svorkou do zkratu ([[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20)):

$$
\boxed{A_i = \frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}}
$$

**S konečným $A$** platí v obou režimech totéž: $A_{u,i} = \dfrac{A}{1+\beta A}$, $\beta = \dfrac{R_G}{R_G+R_F}$ *[vlastní výpočet]*.

**Odpory:** napěťový režim má velký vstupní a malý výstupní odpor, proudový naopak malý vstupní (ideálně 0) a velký výstupní (ideálně ∞) *[vlastní úvaha]*.

V nulorovém modelu si nulátor na vstupu a norátor na výstupu jen vymění místo [[6, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=21).

**Zdroje k otázce**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=12), [[6, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=13), [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), [[6, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=20), [[6, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 7. Translineární princip

> **Znění:** Translineární princip a jeho teoretický základ. Uveďte stručný postup odvození a jeho základní formulaci. Uveďte, jaké jsou možnosti využití TL principu v analýze obvodů realizovaných bipolární, popřípadě CMOS technologií.

> **⚡ Rychlá odpověď**
>
> **Základ:** strmost bipolárního tranzistoru je **lineární funkcí proudu**, odtud název *[vlastní výpočet podle* [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3)*]*:
>
> $$g_m = \frac{I_C}{U_T}\approx40\,I_C$$
>
> **Nakresli** uzavřenou smyčku přechodů B–E, polovina po směru (CW) a polovina proti směru (CCW) hodinových ručiček [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5):
>
> ![Translineární smyčky typu A (střídavá) a typu B (vyvážená) ze čtyř přechodů](magistr/B2M31IASA/img/tl_smycka.svg)
>
> *Podle: [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9)*
>
> **Odvození:** 1. Součet napětí ve smyčce je nula [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5):
>
> $$\sum_{CW}U_{BE} = \sum_{CCW}U_{BE}$$
>
> 2. Za každé napětí dosadíme [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7):
>
> $$U_{BE} = U_T\ln\frac{I}{J_SA}$$
>
> 3. Součet logaritmů je logaritmus součinu, $U_T$ a $J_S$ se zkrátí [[8, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=6), [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7):
>
> $$\boxed{\prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}}$$
>
> **Slovně:** při stejném počtu přechodů v obou směrech se součiny proudových hustot rovnají [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7), nezávisle na teplotě [[8, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=4). **Využití:** algebraická analýza násobiček, děliček, kvadrátorů, odmocnin a zrcadel [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4), [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5), [[9, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=6). V CMOS platí stejně ve slabé inverzi [[8, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=17), v silné má jiný tvar [[9, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=6): součty $\sqrt{I/(W/L)}$ *[vlastní úvaha]*.

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #07 (2:57 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/AtlNIQvM164" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/AtlNIQvM164" title="IASA #07 – Translineární princip: základ, odvození a využití v BJT a CMOS" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Základ.** Kolektorový proud závisí na napětí exponenciálně [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3):

$$
I_C = I_Se^{U_{BE}/U_T}
$$

Strmost je derivace proudu podle napětí *[vlastní výpočet podle* [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3)*]*:

$$
g_m = \frac{\partial I_C}{\partial U_{BE}} = \frac{1}{U_T}I_Se^{U_{BE}/U_T} = \frac{I_C}{U_T}
$$

Transkonduktance je tedy **lineární funkcí proudu**, odtud název. Pro 300 K a 1 mA *[vlastní výpočet]*:

$$
g_m = 38{,}7\ \text V^{-1}\cdot1\ \text{mA}\approx40\ \text{mS}
$$

**Předpoklady:** uzavřená smyčka přechodů B–E (obrázek je v rychlé odpovědi), stejný počet přechodů po směru (CW) a proti směru (CCW) hodinových ručiček, stejná teplota, zanedbané bázové proudy a sériové odpory [[8, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=2), [[8, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=4), [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5).

**Odvození:**

**Krok 1. Kirchhoffův zákon ve smyčce** [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3), [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5):

$$
\sum_{CW}U_{BE} = \sum_{CCW}U_{BE}
$$

**Krok 2. Napětí přechodu vyjádříme proudem** [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3), [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7):

$$
U_{BE} = U_T\ln\frac{I}{J_SA}
$$

$J_S$ je hustota saturačního proudu (A/m²), $A$ plocha emitoru (m²), $U_T$ teplotní napětí (V) [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3).

**Krok 3. Dosadíme a $U_T$ zkrátíme** [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7):

$$
\sum_{CW}\ln\frac{I_i}{J_SA_i} = \sum_{CCW}\ln\frac{I_j}{J_SA_j}
$$

**Krok 4. Součet logaritmů je logaritmus součinu.** Na obou stranách je $N$ přechodů, tedy stejný činitel $1/J_S^N$, a zkrátí se i $J_S$ [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7):

$$
\boxed{\prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}}
$$

**Formulace:** v uzavřené smyčce se stejným počtem přechodů v obou směrech se **součin proudových hustot** po směru rovná součinu proti směru [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7). Nezávisí na teplotě ani na $I_S$, platí i pro velký signál *[vlastní úvaha]*.

**Využití v analýze** (algebraické rovnice bez exponenciál):

- **Bipolární:** násobičky [[9, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=2), [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4), kvadrátor a odmocnina [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5), zesilovače s řízeným ziskem [[8, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=8), zrcadla s řízeným poměrem [[10, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=17).
- **CMOS, slabá inverze:** závislost je také exponenciální ($I_D\propto e^{U_{GS}/nU_T}$), princip platí beze změny [[8, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=17). Cena: malé proudy, malá rychlost, citlivost na rozdíl **prahových** napětí $\Delta U_{T0}$ ($U_T$ v exponentu je **teplotní** napětí) *[vlastní úvaha]*.
- **CMOS, silná inverze:** závislost je kvadratická a rovnice má jiný tvar [[9, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=6). Součiny se změní na součty odmocnin *[vlastní výpočet]*:

$$
\sum_{CW}\sqrt{\frac{I}{W/L}} = \sum_{CCW}\sqrt{\frac{I}{W/L}}
$$

**Zdroje k otázce**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=2), [[8, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=3), [[8, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=4), [[8, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=5), [[8, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=6), [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7), [[8, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=8), [[8, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=9), [[8, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=17)
- [9] *Translineární obvody*: [[9, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=2), [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4), [[9, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=5), [[9, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=6)
- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md).

## 8. Funkční blok na translineárním principu

> **Znění:** Základní principy funkčních bloků na bázi translineárního principu – vyberte si jednu násobičkovou nebo funkční buňku (Gilbertova buňka, kvadrátor) a napište TL rovnice platné pro její obvodovou analýzu.

> **⚡ Rychlá odpověď**
>
> **Kvadrátor. Nakresli:** T1 a T2 jako diody v sérii (proud $I_x$), z jejich horního konce báze T3 (proud $I_u$), emitor T3 na bázi T4, kolektor T4 = výstup $I_o$ [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15).
>
> ![Zapojení kvadrátoru: T1 a T2 jako diody, T3 sledovač, T4 výstup](magistr/B2M31IASA/img/tl_kvadrator.svg)
>
> *Podle: [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15)*
>
> **1. Napětí ve smyčce** [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15):
>
> $$U_{BE1}+U_{BE2} = U_{BE3}+U_{BE4}$$
>
> **2. Translineární rovnice** pro stejné plochy [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15):
>
> $$I_1I_2 = I_3I_4$$
>
> **3. Dosadíme** $I_1 = I_2 = I_x$, $I_3 = I_u$, $I_4 = I_o$ [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15):
>
> $$I_x^2 = I_uI_o$$
>
> **Výsledek** [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15):
>
> $$\boxed{I_o = \frac{I_x^2}{I_u}}$$
>
> S různými proudy T1, T2 vznikne násobička $I_o = I_xI_y/I_u$ *[vlastní výpočet podle* [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7)*]*. **Gilbertova buňka** násobí ve 4 kvadrantech [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14), [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16):
>
> $$I_A-I_B = 2xy\,I_y$$
>

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #08 (2:59 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/C72vDuhrywk" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/C72vDuhrywk" title="IASA #08 – Translineární funkční bloky: kvadrátor a Gilbertova násobička" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Volba A: kvadrátor** (zapojení a rovnice výše, nejkratší odpověď) [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15).

**Příklad:** $I_x$ = 200 µA, $I_u$ = 100 µA *[vlastní výpočet podle* [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16)*]*:

$$
I_o = \frac{I_x^2}{I_u} = \frac{(200\ \mu\text A)^2}{100\ \mu\text A} = 400\ \mu\text A
$$

S různými proudy T1 a T2 je to násobička a dělička (jednokvadrantová, proudy musí být kladné) *[vlastní výpočet podle* [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7)*]*:

$$
I_o = \frac{I_xI_y}{I_u}
$$

**Volba B: Gilbertova násobička (4 kvadranty)**

![Gilbertova buňka: dva páry T3 až T6 s kolektory spojenými křížem](magistr/B2M31IASA/img/tl_gilbert.svg)

*Mimo přednášky: Toumazou a kol., kap. 2; jednodušší násobička: [[8, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=13)*

Vstup $x\in(-1;1)$ přichází přes diody T1, T2 s proudy $I_x(1\pm x)$, vstup $y$ řídí proudy párů $I_y(1\pm y)$ *[mimo podklady předmětu]*.

**Krok 1. Smyčka T1, T2 a levý pár** *[vlastní výpočet podle* [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4)*]*:

$$
I_{T1}I_{T4} = I_{T2}I_{T3}
$$

Pár tedy rozdělí proud ve stejném poměru $(1+x):(1-x)$ jako diody *[vlastní výpočet]*.

**Krok 2. Rozdíl proudů levého páru** *[vlastní výpočet podle* [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4)*]*:

$$
I_{T3}-I_{T4} = x\,I_y(1+y)
$$

**Krok 3. Pravý pár má prohozené báze** *[vlastní výpočet podle* [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4)*]*:

$$
I_{T5}-I_{T6} = -x\,I_y(1-y)
$$

**Výsledek:** kolektory jsou spojené křížem, oba rozdíly se sečtou [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14):

$$
I_A-I_B = xI_y(1+y)-xI_y(1-y)
$$

$$
\boxed{I_A-I_B = 2\,xy\,I_y}
$$

Výsledek je součin se správným znaménkem ve všech čtyřech kvadrantech, nezávislý na teplotě. Bez vstupních diod by místo $x$ bylo $\tanh(U_x/2U_T)$ a obvod by sloužil jako směšovač *[vlastní úvaha]*.

**Skutečné chyby:** konečné β, nesouběh $U_{BE}$ (1 mV → 3,9 %), sériové odpory, Earlyho jev *[vlastní úvaha]*.

**Zdroje k otázce**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7), [[8, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=13), [[8, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=14), [[8, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=15), [[8, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=16)
- [9] *Translineární obvody*: [[9, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-TLNB1.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md).

## 9. Základní zrcadla, layout, násobný výstup, racionální poměr

> **Znění:** Bipolární a unipolární proudová zrcadla – základní zrcadlo. Nakreslete schéma a jednoduchý ideový náčrtek layoutu. Jak vypadají zrcadla s násobným výstupem a zrcadla s poměrem daným racionálním číslem?

> **⚡ Rychlá odpověď**
>
> **Nakresli:** T1 (M1) jako dioda se vstupem $I_1$, společná báze (hradlo) s T2 (M2), emitory (sourcy) na zem. **Layout:** dva stejné tranzistory vedle sebe, stejná orientace, společný pás báze (hradla) a emitoru (sourcu), spoj C1–B (D1–G), na krajích dummy [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18), [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23).
>
> | Bipolární | Unipolární |
> |---|---|
> | ![Základní bipolární zrcadlo se dvěma tranzistory NPN](magistr/B2M31IASA/img/cm_zakladni.svg) | ![Základní unipolární zrcadlo se dvěma tranzistory NMOS](magistr/B2M31IASA/img/cm_mos.svg) |
>
> *Podle: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3); [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*
>
> ![Layout MOS zrcadel s dummy tranzistory a legendou vrstev](magistr/B2M31IASA/img/cm_layout.svg)
>
> *Podle: [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18); vrstvy gpdk180 a dummy doplněné*
>
> - Bipolární: $\frac{I_2}{I_1} = \frac{A_2}{A_1}\cdot\frac{1}{1+(1+A_2/A_1)/\beta}$. Unipolární: $\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}$, bez chyby od β [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25).
> - **Násobný výstup:** další tranzistory na stejnou bázi (hradlo), kolektory oddělené; bipolárně $\frac{I_i}{I_0} = \frac{1}{1+(n+1)/\beta}$ [[10, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=5), [[10, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19).
> - **Racionální poměr** $p/q$: $q$ stejných jednotkových tranzistorů paralelně na vstupu, $p$ na výstupu (např. 3:2). $L$ se nemění [[10, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=8), [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #09 (3:16 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/l6nkTSunNwU" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/l6nkTSunNwU" title="IASA #09 – Proudová zrcadla: základní zapojení, násobný výstup, poměr p:q a layout" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

| Bipolární | Unipolární |
|---|---|
| $\dfrac{I_2}{I_1} = \dfrac{A_2}{A_1}\cdot\dfrac{1}{1+(1+A_2/A_1)/\beta}$ | $\dfrac{I_2}{I_1} = \dfrac{(W/L)_2}{(W/L)_1}$ [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25) |
| stejná plocha: $\dfrac{1}{1+2/\beta}$ *[vlastní výpočet podle* [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*]* | hradlem neteče proud, chyba od β není [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25) |
| $R_{in} = U_T/I_1$, $R_{out} = r_{CE}$ | $R_{in} = 1/g_m$ (asi 10× větší), $R_{out} = r_{ds}$ [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25) |

### Násobný výstup a racionální poměr

![Zrcadlo s násobným výstupem a s poměrem 3:2](magistr/B2M31IASA/img/cm_nasobne.svg)

*Podle: [[10, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19); poměr [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21)*

- **Násobný výstup:** další tranzistory se připojí na stejnou bázi (hradlo), kolektory zůstanou oddělené. U bipolárního teče ze vstupu $(n+1)$ bázových proudů: $\dfrac{I_i}{I_0} = \dfrac{1}{1+(n+1)/\beta}$ *[vlastní výpočet podle* [[10, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=5)*]*. V layoutu řada stejných prvků se společným hradlem [[10, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=20).
- **Racionální poměr** $p/q$: na vstup $q$ a na výstup $p$ **stejných jednotkových** tranzistorů paralelně. Příklad: $I_1 = \frac32I_0$ = 2 vstupní a 3 výstupní jednotky, $I_1 = \frac13I_0$ = 3 vstupní a 1 výstupní [[10, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=8), [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21).
- **Libovolný poměr** různou plochou emitoru nebo šířkou $W$ (víceemitorový tranzistor) je menší, ale má **horší souběh**. Nikdy se nemění délka $L$ [[10, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=9), [[10, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=10), [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22).

### Layout zrcadel

**MOS** (obrázek je v rychlé odpovědi, vrstvy jsou pojmenované jako v gpdk180): kanál je tam, kde Poly kříží Oxide: $L$ = šířka Poly, $W$ = výška Oxide. Spoj $D_1$–G je diodové zapojení T1 [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18).

**Bipolární** (obecný náčrtek, ne gpdk180):

![Layout zrcadel NPN a PNP s dummy tranzistory a legendou vrstev](magistr/B2M31IASA/img/cm_layout_bjt.svg)

*Podle: [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4); dummy a PNP doplněné*

$A$ = plocha emitoru. PNP bývá v běžném procesu laterální, tady je pro srovnání nakreslený stejně jako NPN [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [[10, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=7).

**Dummy** = nefunkční krajní tranzistor. T1 i T2 pak mají stejné okolí (leptání, STI). Všechny vývody má na zemi (PMOS, PNP na +U), nesmí zůstat plovoucí *[vlastní úvaha]*.

Zásady: stejné tranzistory vedle sebe, stejná orientace, společná báze (hradlo) a emitor (source), krátké spoje. Přesnost: bipolární 1–10 % (poměr ploch emitorů, rozptyl technologie), MOS 0,2–20 % ($\Delta U_{T0}$ 1–20 mV, rozměry kanálu) [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18).

**Zdroje k otázce**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [[10, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=5), [[10, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=7), [[10, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=8), [[10, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=9), [[10, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=10), [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18), [[10, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=19), [[10, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=20), [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22), [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md), [25](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F25-layout-parovani.md).

## 10. Wilsonovo a kaskádní zrcadlo

> **Znění:** Pokročilá proudová zrcadla – Wilsonovo zrcadlo, kaskádní zrcadlo. Nakreslete obvodové schéma (vyberte si buď bipolární nebo unipolární verzi). U každého schématu vysvětlete, které parametry jsou vylepšené oproti základnímu zrcadlu.

> **⚡ Rychlá odpověď**
>
> **Nakresli (bipolárně):**
> - **Wilson:** T2 jako dioda, T1 s ní tvoří zrcadlo, v sérii s T2 je T3; báze T3 je na kolektoru T1 (vstup $I_1$), kolektor T3 = $I_2$ [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11).
> - **Kaskoda:** dvě zrcadla nad sebou, T1 a T3 jako diody, výstup z kolektoru T4 [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13).
>
> | <span style="display:inline-block;width:110px"></span> | Wilson | Kaskoda |
> |---|---|---|
> | ![Wilson](magistr/B2M34NAIO/img/wilson.svg) | ![Wilsonovo zrcadlo se třemi tranzistory, T2 zapojený jako dioda](magistr/B2M31IASA/img/cm_wilson.svg) | ![Kaskodové zrcadlo se čtyřmi tranzistory, T1 a T3 jako diody](magistr/B2M31IASA/img/cm_kaskoda.svg) |
>
> *Podle: [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11); [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*
>
> **Zlepšení proti základnímu zrcadlu:**
> - **Wilson:** chyba od β z $2/\beta$ na asi $2/\beta^2$, $R_{out}\approx\frac\beta2r_{CE}$, menší vliv Earlyho jevu [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=12).
> - **Kaskoda:** jen výstupní odpor ($\frac\beta2r_{CE}$, u MOS $g_mr_{ds}^2$) a Earlyho jev [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13), [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15); chyba od β je naopak asi $4/\beta$ [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13).
>
> Cena obou: výstup potřebuje aspoň $U_{BE}+U_{CE,sat}$ *[vlastní úvaha]*.

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #10 (2:41 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/3-azf0G5Y-g" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/3-azf0G5Y-g" title="IASA #10 – Pokročilá proudová zrcadla: Wilsonovo a kaskádní zrcadlo" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

| | Wilson | Kaskoda |
|---|---|---|
| přenos | $M = \dfrac{I_2}{I_1} = 1-\dfrac{2}{\beta^2+2\beta+2}$ | $M = \dfrac{1}{1+\frac4\beta+\frac2{\beta^2}}$ [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13) |
| chyba od β (základní $2/\beta$) | asi $2/\beta^2$; pro β = 50 klesne z 3,85 % na 0,077 % | asi $4/\beta$, **nezlepší se**; u MOS odpadá *[vlastní výpočet podle* [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*]* |
| $R_{out}$ (základní $r_{CE}$) | $\frac\beta2r_{CE}$ [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11) | $\frac\beta2r_{CE}$ [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13); u MOS $g_{m4}r_{ds4}r_{ds2}$ *[vlastní úvaha]* |
| min. výstupní napětí (základní $U_{CE,sat}$) | $U_{BE}+U_{CE,sat}$ | $U_{BE}+U_{CE,sat}$ *[vlastní úvaha]* |

**Proč je Wilson lepší:** bázový proud T3 vyrovná bázové proudy T1 a T2 [[10, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=12). Vzroste-li $I_2$, zrcadlo T2–T1 zvětší proud T1, ten ubere proud z báze T3 a $I_2$ klesne (záporná zpětná vazba) → větší $R_{out}$ *[vlastní úvaha]*. Změnu výstupního napětí nese T3, proto se zmenší vliv $U_{CB}$ (**Earlyho jev**) [[10, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=12). T1 a T2 mají $U_{CE}$ rozdílné jen o jedno $U_{BE}$; to odstraní čtvrtý tranzistor v diodovém zapojení *[vlastní úvaha]*.

**Proč je kaskoda lepší:** T4 drží na T2 stálé $U_{CE}$, stejné jako na T1, takže se Earlyho jev téměř neuplatní a proud nezávisí na výstupním napětí [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15). Kaskoda je typická pro CMOS, kde chyba od β není.

**Cena obou:** větší minimální napětí na výstupu i na vstupu ($2U_{BE}$), tedy horší využití nízkého napájení *[vlastní úvaha]*. MOS verze jsou přímé kopie bipolárních (T → M) [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23), [[10, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=24), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25).

**Zdroje k otázce**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=12), [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13), [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15), [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23), [[10, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=24), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md).

## 11. Operační sítě, nulorová dvojice, integrátor a derivátor

> **Znění:** Lineární funkční bloky s operačními zesilovači. Rozdělení operačních sítí. Vysvětlete pojmy ideální operační zesilovač a nulorová dvojice. Nakreslete schéma základní verze integrátoru a derivátoru, uveďte jejich ideální operátorové přenosy.

> **⚡ Rychlá odpověď**
>
> - **Operační síť** = OZ ve zpětnovazebním obvodu. Dělení: paralelní (invertující) a sériové (neinvertující); napěťový nebo proudový výstup; stejnosměrné a střídavé; lineární a nelineární; ideální a reálné [[12, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=2), [[12, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=4).
> - **Ideální OZ:** $A\to\infty$, $R_{in}\to\infty$, $R_{out} = 0$, nekonečné pásmo, bez offsetu a šumu → $u_d = 0$, $i_{in} = 0$ [[12, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=5), [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6).
> - **Nulorová dvojice** je model ideálního OZ: **nulátor** na vstupu ($u = 0$ i $i = 0$), **norátor** na výstupu ($u$, $i$ libovolné) [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6).
>
> **Nakresli** invertující OZ se vstupem + na zemi. **Integrátor** má $R$ na vstupu a $C$ ve zpětné vazbě, **derivátor** naopak [[12, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=8), [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11), [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12).
>
> ![](magistr/B2M31IASA/img/op_int_der.svg)
>
> *Podle: [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11) (derivátor); [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12) (integrátor)*
>
> **Integrátor** [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12):
>
> $$G_I(p) = -\frac{1}{pRC}$$
>
> **Derivátor** [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11):
>
> $$G_I(p) = -pRC$$
>

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #11 (3:27 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/r32fuly4Lbs" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/r32fuly4Lbs" title="IASA #11 – Operační sítě, nulorová dvojice, integrátor a derivátor" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Operační sítě** se dělí na **paralelní** (invertující) a **sériové** (neinvertující) podle připojení signálu na vstupu; s **napěťovým** nebo **proudovým výstupem**; **stejnosměrné** (přenos od 0 Hz) a **střídavé** (od $f_{min}$ do $f_{max}$); **lineární** a **nelineární**; **ideální** (s ideálním OZ) a **reálné** (se skutečnými parametry) [[12, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=2), [[12, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=4).

**Ideální OZ** má se zápornou zpětnou vazbou a konečným výstupem $u_d = 0$ a $i_{in} = 0$ [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6).

| Nulorová dvojice | Význam |
|---|---|
| Zapojení (*podle: [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6)*): ![Nulátor, norátor a model ideálního operačního zesilovače z nich složený](magistr/B2M31IASA/img/nulor.svg) | Přesně popisuje ideální OZ. **Nulátor** na vstupu: $u_1 = 0$ a zároveň $i_1 = 0$ (dvě rovnice, „přeurčený“ prvek). **Norátor** na výstupu: $u_2$ i $i_2$ libovolné (žádná rovnice, „nedourčený“), určí je okolní obvod. Vždy ve dvojici, aby počet rovnic souhlasil s počtem neznámých. |

### Integrátor a derivátor

**Co počítám:** přenos $G_I = U_o/U_{in}$ invertujícího zapojení s ideálním OZ [[12, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=8).

**Krok 1. Vstup − je virtuální zem,** oběma impedancemi teče stejný proud *[vlastní výpočet]*:

$$
\frac{U_{in}}{Z_1} = -\frac{U_o}{Z_2}
$$

**Krok 2. Obecný přenos** *[vlastní výpočet]*:

$$
G_I(p) = -\frac{Z_2(p)}{Z_1(p)}
$$

**Krok 3. Integrátor:** $Z_1 = R$, $Z_2 = \frac{1}{pC}$ [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12):

$$
G_I(p) = -\frac{1}{pRC} = -\frac{1}{p\tau_i}
$$

**Krok 4. Derivátor:** $Z_1 = \frac{1}{pC}$, $Z_2 = R$ [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11):

$$
G_I(p) = -pRC = -p\tau_d
$$

$R$ je odpor (Ω), $C$ kapacita (F), $\tau_i = \tau_d = RC$ časová konstanta (s), $p$ Laplaceův operátor (s⁻¹). Vstupní impedance je $R$ u integrátoru a $1/(pC)$ u derivátoru *[vlastní úvaha]*; [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11) uvádí $pC$, což je admitance.

- **Potíž integrátoru:** integruje offset až do saturace. Pomůže reset nebo odpor paralelně k $C$ *[vlastní úvaha]*.
- **Potíž derivátoru:** zesiluje šum a kmitá. Pomůže malý odpor v sérii s $C$ *[vlastní úvaha]*.

| | Integrátor | Derivátor |
|---|---|---|
| přenos | $-\dfrac{1}{pRC}$ | $-pRC$ [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11), [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12) |
| časově | $u_o = u_o(0)-\frac{1}{RC}\int_0^tu_{in}\,dt$ | $u_o = -RC\frac{du_{in}}{dt}$ [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11), [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12) |
| modul | −20 dB/dek, fáze +90° | +20 dB/dek, fáze −90° *[vlastní výpočet podle* [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11), [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12)*]* |

**Zdroje k otázce**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=2), [[12, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=4), [[12, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=5), [[12, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=6), [[12, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=8), [[12, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=11), [[12, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 12. Reálná operační síť, Blackův vztah, operační rovnice

> **Znění:** Reálná lineární operační síť – zpětná vazba a operační rovnice. Uveďte, jaké jsou základní parametry makromodelu OZ. Napište Blackův vztah pro zpětnou vazbu a základní tvar operační rovnice. Vysvětlete obvodový význam složek operační rovnice.

> **⚡ Rychlá odpověď**
>
> **Makromodel OZ** [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13):
>
> ![Makromodel skutečného operačního zesilovače](magistr/B2M31IASA/img/op_makro.svg)
>
> *Podle: [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13)*
>
> Parametry: zesílení $A(p)$ ($A_0$, $f_0$), impedance $Z_d$, $Z_{cm}$, $Z_o$, rušivé napětí $u_r$ (offset, šum) a rušivé proudy $I_r^\pm$ [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13).
>
> **Blackův vztah** [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4), [[13, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=11):
>
> $$K' = \frac{K}{1+\beta K}$$
>
> Pro velký smyčkový přenos ($\beta K\gg1$) je $K'\to\frac1\beta$ [[13, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=11).
>
> **Operační rovnice** [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16):
>
> $$u_o = u_sG+u_{or}$$
>
> $$G\doteq G_I\frac{\beta A}{1+\beta A}$$
>
> - $u_sG$: užitečný signál [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14),
> - $G_I$: přenos ideální sítě, určují ho jen vnější prvky [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15),
> - $\frac{\beta A}{1+\beta A}$: korekce na konečné zesílení a jeho pokles s kmitočtem [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15),
> - $u_{or}$: rušivá složka nezávislá na signálu (offset, vstupní proudy, šum) [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14), [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #12 (3:32 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/RLfGUsW5q54" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/RLfGUsW5q54" title="IASA #12 – Reálná operační síť, Blackův vztah, operační rovnice" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Parametry makromodelu** (obrázek je v rychlé odpovědi) [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13), [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14):

- $A(p)$: rozdílové zesílení ($A_0$, dominantní pól $f_0$), zdroj $e_o = -Ae_d$ [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13),
- $Z_d$, $Z_{cm}$: rozdílová a souhlasná vstupní impedance [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13),
- $Z_o$: výstupní impedance [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13),
- $u_r$: rušivé napětí (offset $U_{os}$ a šum) [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14),
- $I_r^+$, $I_r^-$: rušivé proudy (klidové vstupní proudy a šum) [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14).

**Blackův vztah krok za krokem.** Zesilovač zesílí odchylku [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4):

$$
y = K\varepsilon
$$

Odchylka je vstup zmenšený o vrácenou část výstupu [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4):

$$
\varepsilon = x-\beta y
$$

Po dosazení [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4):

$$
\boxed{K' = \frac{y}{x} = \frac{K}{1+\beta K}}
$$

Pro $\beta K\gg1$ zbude $K'\to\frac1\beta$ [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4), [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16).

$K$ je zisk přímé větve, $\beta$ přenos zpětné vazby, $\beta K$ smyčkový přenos [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4).

**Operační rovnice** (superpozice všech zdrojů v lineární síti) ([[12, s. 15–16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15)):

$$
\boxed{u_o = u_s\,G+u_{or}}
$$

$$
G = \frac{G_\infty\,\beta A+G_0}{1+\beta A}\ \doteq\ G_I\,\frac{\beta A}{1+\beta A}
$$

**Význam složek** (na snímku 15 chybí v čitateli $\beta$, vztah výše je opravený *[vlastní výpočet podle* [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16)*]*):

- $u_sG$: **signálová složka**, užitečný výstup [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14),
- $G_I\approx G_\infty$: přenos **ideální** sítě ($A\to\infty$), určují ho jen vnější prvky [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16),
- $\dfrac{\beta A}{1+\beta A}$: **korekční činitel**, vliv konečného zesílení (multiplikativní chyba $-\frac{1}{1+\beta A}$) a jeho poklesu s kmitočtem *[vlastní výpočet podle* [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16)*]*,
- $G_0$: **přímý průchod** signálu zpětnovazebním obvodem na výstup při $A\to0$ [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15),
- $u_{or}$: **rušivá složka** od $u_r$, $I_r^\pm$ (aditivní chyba). Nezávisí na signálu, omezuje dynamiku zdola [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17).

**Příklad (invertující zesilovač)** [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28):

$$
G_I = -\frac{R_2}{R_1}
$$

$$
\beta = \frac{R_1}{R_1+R_2}
$$

Chybu a pásmo ale určuje $1/\beta = 1+R_2/R_1$ [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28).

**Zdroje k otázce**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=13), [[12, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=14), [[12, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 15–16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=15), [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16), [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)
- [13] ZEMÁNEK, I. *Přednáška 13: Zpětná vazba*: [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4), [[13, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=11)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md), [9](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F09-zpetna-vazba-a-stabilita.md).

## 13. Chyby operačních sítí a odporové vyvážení

> **Znění:** Chyby reálných operačních sítí. Jaké je základní rozdělení chyb operačních sítí? Nakreslete a vysvětlete obvodové schéma pro odporové vyvážení invertujícího zesilovače s OZ.

> **⚡ Rychlá odpověď**
>
> - **Aditivní** chyby nezávisí na signálu (offset, vstupní proudy, šum), omezují dynamiku zdola [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17).
> - **Multiplikativní** závisí na signálu (konečné $A$, $Z_{in}$, $Z_{out}$, nepřesné odpory), chyba zisku je $E\approx-\frac{1}{\beta A}$ [[12, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23).
> - Obě mají statickou a dynamickou složku [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17).
> - **Vyvážení. Nakresli:** invertující zesilovač $R_1$, $R_2$ a mezi vstupem + a zemí odpor $R_3 = R_1\parallel R_2$ [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20), [[12, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22).
> - **Proč:** oba vstupy vidí stejný odpor, vstupní proudy vytvoří stejné úbytky a jejich vliv se odečte. Místo $I_bR_2$ zbude jen $I_{os}R_2$ a zesílený offset $U_{os}\left(1+\frac{R_2}{R_1}\right)$ [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20), [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21).
>
> ![](magistr/B2M31IASA/img/op_vyvazeni.svg)
>
> *Podle: [[12, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22)*

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #13 (3:46 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/dh2SWDJ_c8I" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/dh2SWDJ_c8I" title="IASA #13 – Chyby operačních sítí a odporové vyvážení" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

| Chyba | Závisí na signálu | Příčina | Projev |
|---|---|---|---|
| **aditivní** | ne | offset $U_{os}$, vstupní proudy $I_b$, šum | posun a šum výstupu, omezí dynamiku **zdola** [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17) |
| **multiplikativní** | ano | $A\ne\infty$, konečné $Z_{in}$, $Z_{out}$, nepřesné odpory | chyba zisku $E = \frac{G}{G_I}-1\approx-\frac{1}{\beta A}$ [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17), [[12, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23) |

Obě mají **statickou** složku (stejnosměrnou) a **dynamickou** (závislou na kmitočtu a čase) [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17). V čase se dynamická projeví jako ustálení a přeběh. Multiplikativní chyba pro $f\ll f_c$ [[12, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30):

- amplitudová: $E_A\approx-\frac12(f/f_c)^2$ [[12, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30),
- fázová: $\varphi\approx-f/f_c$ *[vlastní výpočet podle* [[12, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30)*]*.

**Odporové vyvážení invertujícího zesilovače:** Vstupní proudy bipolárního OZ tečou odpory a tvoří chybové napětí. Superpozicí při $U_{in} = 0$ ([[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19)):

$$
\begin{aligned}U_{o,os} ={}& U_{os}\left(1+\frac{R_2}{R_1}\right)\\&+I_b^-R_2\\&-I_b^+R_3\left(1+\frac{R_2}{R_1}\right)\end{aligned}
$$

- **1. řádek:** offset $U_{os}$ se zesílí jako signál na vstupu + [[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19).
- **2. řádek:** proud $I_b^-$ teče jen přes $R_2$, protože na $R_1$ je nulové napětí *[vlastní úvaha]*.
- **3. řádek:** proud $I_b^+$ vytvoří na $R_3$ úbytek, který se zesílí jako na neinvertujícím vstupu *[vlastní úvaha]*.

Proudové členy se vyruší pro ([[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20))

$$
R_3 = \frac{I_b^-}{I_b^+}\,(R_1\parallel R_2)
$$

Oba proudy bývají skoro stejné, proto [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20)

$$
\boxed{R_3 = R_1\parallel R_2}
$$

Zbude jen rozdíl proudů $I_{os} = I_b^--I_b^+$ [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21):

$$
U_{o,os} = U_{os}\left(1+\frac{R_2}{R_1}\right)+I_{os}R_2
$$

### Číselný příklad

**Zadání:** $R_1$ = 10 kΩ, $R_2$ = 100 kΩ, $I_b$ = 80 nA, $I_{os}$ = 20 nA *[vlastní výpočet podle* [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20), [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21)*]*.

**1. Vyvažovací odpor** *[vlastní výpočet]*:

$$
R_3 = \frac{R_1R_2}{R_1+R_2} = \frac{10\cdot100}{10+100}\ \text{k}\Omega = 9{,}1\ \text{k}\Omega
$$

**2. Chyba od proudu bez vyvážení** *[vlastní výpočet]*:

$$
I_bR_2 = 80\ \text{nA}\cdot100\ \text{k}\Omega = 8\ \text{mV}
$$

**3. Chyba od proudu s vyvážením** *[vlastní výpočet]*:

$$
I_{os}R_2 = 20\ \text{nA}\cdot100\ \text{k}\Omega = 2\ \text{mV}
$$

**Kdy se nepoužije:** u unipolárních vstupů (pA) nemá vyvážení smysl [[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19), u CFOA nefunguje (proudy vstupů spolu nesouvisí) *[vlastní úvaha]*.

**Zdroje k otázce**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=17), [[12, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=19), [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20), [[12, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=21), [[12, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=22), [[12, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=23), [[12, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 14. Kmitočtově závislé zesílení OZ
> **Znění:** Model operačního zesilovače s kmitočtově závislým zesílením. Napište vztah pro operátorový tvar zesílení 1.řádu a vysvětlete jeho význam na asymptotické kmitočtové závislosti zesílení. Jaká přibližná relace platí pro zesílení a šířku pásma v operační síti?

> **⚡ Rychlá odpověď**
>
> **Zesílení 1. řádu** [[12, s. 26–27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26):
>
> $$A(p) = \frac{A_0}{1+p/\omega_0}$$
>
> **Zesílení krát šířka pásma je stálé** [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27):
>
> $$G\cdot f_c\approx A_0f_0 = f_T = \text{konst.}$$
>
> **Nakresli** $|A|$ v dB proti $\log f$: do **dominantního pólu** $f_0$ vodorovně $A_0$, dál pokles −20 dB/dek, který protne 0 dB v **tranzitním kmitočtu** $f_T = A_0f_0$ [[12, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25), [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27). V $f_0$ je skutečný modul o 3 dB níž, fáze −45° *[vlastní výpočet podle* [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*]*.
>
> ![Asymptotická charakteristika](magistr/B2M31IASA/img/oz_asymptoty.svg)
>
> *Podle: [[12, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25); [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)*
>
> **V síti:** $f_c\approx\beta f_T$, průsečík $|A|$ s přímkou $1/\beta$. Desetkrát větší zisk = desetkrát menší pásmo [[12, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25), [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #14 (3:13 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/M4uuCyzON2c" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/M4uuCyzON2c" title="IASA #14 – Kmitočtově závislé zesílení OZ" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

$$
\boxed{A(p) = \frac{A_0}{1+p/\omega_0}}
$$

Totéž pro kmitočet místo operátoru $p$ [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26):

$$
A(jf) = \frac{A_0}{1+jf/f_0}
$$

*Zdroj: [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*

- $A_0$: stejnosměrné zesílení (vodorovná asymptota pro $f<f_0$) [[12, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25), [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26),
- $f_0 = \frac{1}{2\pi\tau_0}$: **dominantní pól**, zlom charakteristiky. Skutečný modul je zde o 3 dB níž, fáze −45° [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27),
- nad $f_0$: pokles **−20 dB/dekádu**, fáze jde k −90°, platí $|A|\approx f_T/f$ *[vlastní výpočet podle* [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*]*,
- $f_T = A_0f_0$: **tranzitní kmitočet**, kde $|A| = 1$ (0 dB) [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27).

**Operační síť:** dosazením do $G = G_I\dfrac{\beta A}{1+\beta A}$ vznikne zase článek 1. řádu *[vlastní výpočet podle* [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16), [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*]*

$$
G(p)\approx\frac{G_I}{1+p/\omega_c}
$$

Mezní kmitočet sítě je *[vlastní výpočet podle* [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16), [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*]*

$$
\boxed{f_c = f_0(1+\beta A_0)\approx\beta f_T}
$$

*odvozeno z [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16); [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26)*

Graficky je $f_c$ průsečík $|A|$ s přímkou $1/\beta$ [[12, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28). Pro neinvertující zapojení $G = 1/\beta$, takže ([[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27))

$$
\boxed{G\cdot f_c\approx f_T = \text{konst.}}
$$

**Součin zesílení a šířky pásma je stálý:** 10× větší zisk = 10× menší pásmo [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27).

### Číselný příklad

**Zadání:** $f_T$ = 1 MHz. Jaké pásmo zbude pro zisk 10 [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27)?

**Neinvertující zapojení, zisk +10:** $1/\beta = G = 10$ [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27):

$$
f_c = \frac{f_T}{G} = \frac{1\ \text{MHz}}{10} = 100\ \text{kHz}
$$

**Invertující zapojení, zisk −10:** $1/\beta = 1+|G| = 11$, pásmo je tedy menší *[vlastní výpočet podle* [[12, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)*]*:

$$
f_c = \frac{f_T}{1+|G|} = \frac{1\ \text{MHz}}{11} = 90{,}9\ \text{kHz}
$$

**Invertující zapojení, zisk −1:** $1/\beta = 2$, pásmo je polovina $f_T$ *[vlastní výpočet podle* [[12, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)*]*.

**Zdroje k otázce**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=16), [[12, s. 24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=24), [[12, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=25), [[12, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26), [[12, s. 26–27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=26), [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27), [[12, s. 28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=28)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 15. Proudový konvejor

> **Znění:** Proudový konvejor (CC): uveďte jaké rozlišujeme základní typy CC a napište k nim definiční vztahy včetně příslušných impedančních poměrů.

> **⚡ Rychlá odpověď**
>
> **Trojbran** se svorkami Y, X, Z (proudy kladné dovnitř) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1):
>
> ![Symbol proudového konvejoru CCII a jeho model se sledovačem napětí a zdrojem proudu](magistr/B2M31IASA/img/ccii.svg)
>
> *Podle: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*
>
> **Definiční vztahy** [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1):
>
> $$U_X = U_Y$$
>
> $$I_Y = \alpha I_X$$
>
> *Zdroj: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*
>
> $$I_Z = \pm I_X$$
>
> - **CCI:** $\alpha = 1$, $I_Y = I_X$, $Z_Y$ malá [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1),
> - **CCII:** $\alpha = 0$, $I_Y = 0$, $Z_Y\to\infty$ (nejpoužívanější) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1),
> - **CCIII:** $\alpha = -1$, $I_Y = -I_X$, $Z_Y$ malá [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1).
>
> U všech $Z_X\to0$ a $Z_Z\to\infty$. Znaménko $I_Z$ rozlišuje CC+ a CC− [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1). CCII = sledovač napětí Y→X a sledovač proudu X→Z.

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #15 (3:16 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/o_QjUme92Ic" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/o_QjUme92Ic" title="IASA #15 – Proudový konvejor" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

Trojbran se svorkami **Y** (vstup, řídicí napětí), **X** (vstup proudu, výstup napětí), **Z** (výstup proudu). Všechny proudy kladné dovnitř [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1).

**Definiční vztahy maticí** (řádky jsou vztahy z rychlé odpovědi) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1):

$$
\begin{pmatrix}I_Y\\U_X\\I_Z\end{pmatrix} = \begin{pmatrix}0&\alpha&0\\1&0&0\\0&\pm1&0\end{pmatrix}\begin{pmatrix}U_Y\\I_X\\U_Z\end{pmatrix}
$$

| Typ | α | Proud Y | $Z_Y$ | $Z_X$ | $Z_Z$ |
|---|---|---|---|---|---|
| **CCI** (1968) | 1 | $I_Y = I_X$ | malá (→ 0) | → 0 | → ∞ [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) |
| **CCII** | 0 | $I_Y = 0$ | → ∞ | → 0 | → ∞ [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) |
| **CCIII** | −1 | $I_Y = -I_X$ | malá (→ 0) | → 0 | → ∞ [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1) |

- Znaménko + u $I_Z$ označuje **CCII+**, − **CCII−** [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1).
- CCI a CCIII mají na Y malou impedanci jen tehdy, když je malá i na X (proud se vnucuje). CCIII se hodí ke snímání proudu v plovoucí větvi *[mimo podklady předmětu]*.
- **CCII** je nejpoužívanější: sledovač napětí Y→X a sledovač proudu X→Z. Chová se jako ideální tranzistor (Y = báze, X = emitor, Z = kolektor) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1).

**Skutečné hodnoty** [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2):

- $R_X$ = 10–50 Ω [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2),
- na bráně Z je $R_T$ = 0,5–5 MΩ paralelně s jednotkami pF [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2),
- přenosy napětí a proudu závisí na kmitočtu [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2).

**Použití bez globální zpětné vazby:** zesilovač $R_2/R_1$, integrátor $1/(pCR)$, převodník U→I [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

![](magistr/B2M31IASA/img/ccii_aplikace.svg)

CCII+ a sledovač napětí = transimpedanční zesilovač (AD844) [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1). (schéma: podle [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md); $R_X$ a $C_Z$ skutečného prvku: [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2))

**Zdroje k otázce**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [15] *Proudové konvejory*: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [18](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F18-proudove-konvejory-cdba-cdta-coa.md).

## 16. Transimpedanční zesilovač: koncepce a zesílení

> **Znění:** Transimpedanční zesilovače (CFOA, TIA): vysvětlete koncepci a proveďte náčrtek obvodového řešení, Zapište základní vztah pro zesílení.

> **⚡ Rychlá odpověď**
>
> **Koncepce:** proudová zpětná vazba. Mezi vstupy je sledovač napětí (+IN velká, −IN malá impedance), chybovou veličinou je proud $I_-$ svorkou −IN. Zrcadla ho zkopírují do uzlu A s velkou impedancí $R_T\parallel C_C$ [[14, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=2), [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4).
>
> **Nakresli:** T1, T2 jako diody se zdroji $I_B$ (spojené emitory = +IN) → báze na báze komplementární sledovač T3, T4 (spojené emitory = −IN) → zrcadla PNP a NPN → uzel A s $R_T\parallel C_C$ → výstupní sledovač [[14, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3).
>
> ![](magistr/B2M31IASA/img/cfa_struktura.svg)
>
> *Podle: [[14, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3), opraveno podle [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3)*
>
> **Základní vztah pro zesílení** (kmitočtová závislost daná $R_T$ a $C_C$) [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4), [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6):
>
> $$\boxed{\frac{U_o}{I_-} = Z_T(j\omega) = \frac{R_T}{1+j\omega R_TC_C}}$$
>
> **Pól** [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6):
>
> $$f_0 = \frac{1}{2\pi R_TC_C}$$
>
> Pod $f_0$ je zisk $R_T$, nad ním klesá o 20 dB/dek a $|Z_T|\approx\frac{1}{\omega C_C}$ *[vlastní výpočet podle* [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6)*]*.

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #16 (3:33 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/89Qh1xVeD7w" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/89Qh1xVeD7w" title="IASA #16 – Transimpedanční zesilovač: koncepce a zesílení" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**T1, T2:** zapojené jako diody, posunou napětí +IN o $\pm U_{BE}$ na báze T3 a T4 (T1 s T3 tvoří zrcadlo N, T2 s T4 zrcadlo P) [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4). **T3, T4:** od bází **emitorový sledovač** (velká impedance +IN), od emitorů **společná báze** (malá impedance −IN) [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4). **Zrcadla PNP a NPN** (PZP a PZN) přenesou rozdíl $I_{C3}-I_{C4} = I_-$ do uzlu A s transimpedancí $R_T\parallel C_C$, za ním je výstupní **sledovač** [[14, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3), [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4).

**Zesílení.** Proud $I_-$ teče **ven** z −IN a na transimpedanci $Z_T$ vytvoří výstupní napětí. Zisk $Z_T$ je tedy v ohmech [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4):

$$
U_o = Z_TI_-
$$

**Napěťové zesílení** z +IN bez zpětné vazby má stejný pól [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4):

$$
A(j\omega) = \frac{Z_T}{R_x} = \frac{R_T/R_x}{1+j\omega R_TC_C}
$$

$R_T$ je transrezistance (Ω), $C_C$ kompenzační kapacita (F), $R_x$ výstupní odpor vstupního sledovače (Ω) [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4).

**Příklad:** $R_T$ = 4 MΩ, $C_C$ = 5 pF *[vlastní výpočet podle* [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6)*]*:

$$
f_0 = \frac{1}{2\pi R_TC_C} = \frac{1}{2\pi\cdot4\ \text{M}\Omega\cdot5\ \text{pF}} = 8\ \text{kHz}
$$

**Chyby na snímku 3:** T2 a T4 jsou tam jako NPN, správně jsou **PNP** (emitory míří do středu), a $I_{IN-}$ má šipku dovnitř místo ven [[14, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3). Správně je obr. 3.5 v [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3) s. [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3).

**Se zpětnou vazbou** (neinvertující, $R_2$ z výstupu na −IN, $R_1$ z −IN na zem) *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*]*:

$$
\frac{U_o}{U_{in}} = \frac{G}{1+\frac{R_2+GR_x}{Z_T}}
$$

Ideální zisk $G$ a mezní kmitočet $f_c$ *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*]*:

$$
G = 1+\frac{R_2}{R_1}
$$

*[vlastní výpočet]*

$$
f_c = \frac{1}{2\pi(R_2+GR_x)C_C}
$$

*[vlastní výpočet]*

Odvození a schéma: [kapitola 15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

**Zdroje k otázce**

- [14] ŠUBRT, O. *Operační zesilovače s proudovou zpětnou vazbou (TIA): modely a obvodové vlastnosti*: [[14, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=2), [[14, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=3), [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4), [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6), [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)
- [16] *Aktivní prvky v současné analogové technice*: [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=3), [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md), [8](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F08-zkouska-model-transimpedancniho-zesilovace.md).

## 17. Zpětná vazba s CFOA a s běžným OZ

> **Znění:** Zpětnovazební obvody s transimpedančními zesilovači. Vysvětlete, jaký je hlavní rozdíl oproti zpětnovazebním obvodům s běžnými OZ (zejména co se týče šířky pásma a zesílení).

> **⚡ Rychlá odpověď**
>
> Ideální zisk je stejný ($1+R_2/R_1$), rozdíl je v chybové veličině: u běžného OZ **napětí** mezi vstupy, u CFOA **proud** do nízkoimpedanční svorky −IN [[14, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=13). (odvozeno z [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27); [[14, s. 14–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14))
>
> **Běžný OZ** [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27):
>
> $$f_c = \frac{f_T}{G}$$
>
> **CFOA** [[14, s. 14–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14):
>
> $$f_c = \frac{1}{2\pi(R_2+GR_x)C_C}$$
>
> Pro $GR_x\ll R_2$ v něm zisk $G$ nehraje roli [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15):
>
> $$f_c\approx\frac{1}{2\pi R_2C_C}$$
>
> ![Graf mezního kmitočtu v závislosti na zesílení pro běžný OZ a CFOA](magistr/B2M31IASA/img/cfa_sirka.png)
>
> *Vlastní graf, podle: [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*
>
> - **Běžný OZ:** součin zisku a pásma je stálý. **CFOA:** pro $GR_x\ll R_2$ pásmo na zisku skoro nezávisí; zisk nastaví $R_1$, pásmo $R_2$. Pro velké zisky se chová jako běžný OZ [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15), [[14, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=16).
> - CFOA má větší rychlost přeběhu, ale předepsané $R_2$ (malé → kmitá) a horší stejnosměrnou přesnost [[14, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=17).

<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #17 (3:09 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/W4cKa5wX8WE" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/W4cKa5wX8WE" title="IASA #17 – Zpětná vazba s CFOA a s běžným OZ" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Hlavní rozdíl:** u běžného OZ (VFA) je chybovou veličinou **napětí** mezi vstupy, u CFOA **proud** do nízkoimpedanční svorky −IN [[14, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=13).

Ideální zisk $1+R_2/R_1$ je stejný. Liší se smyčkový přenos *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*]*.

**Běžný OZ (VFA)** má ve jmenovateli přímo zisk $G$ [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27):

$$
\beta A = \frac{A(p)}{G}
$$

**CFOA** má ve jmenovateli hlavně odpor $R_2$, protože $GR_x$ je pro malé zisky malé [[14, s. 14–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14):

$$
\beta A = \frac{Z_T(p)}{R_2+GR_x}
$$

Pásmo končí tam, kde smyčkový přenos klesne na 1 *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*]*:

$$
\text{VFA:}\quad f_c = \frac{f_T}{G}
$$

$$
\text{CFOA:}\quad f_c = \frac{1}{2\pi(R_2+GR_x)C_C}
$$

- **Malé a střední zisky** ($GR_x\ll R_2$): pásmo CFOA je **přibližně konstantní**. Zisk se nastaví $R_1$, pásmo $R_2$, nezávisle na sobě [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15).
- **Velké zisky** ($GR_x\gg R_2$): CFOA se chová jako běžný OZ, součin zisku a pásma je stálý [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15):

$$
Gf_c = \frac{1}{2\pi R_xC_C} = \text{konst.}
$$

### Číselný příklad

**Zadání:** $C_C$ = 5 pF, $R_x$ = 50 Ω, $R_2$ = 1 kΩ *[vlastní výpočet podle* [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*]*.

**1. Zisk $G$ = 2** *[vlastní výpočet]*:

$$
R_2+GR_x = 1000+2\cdot50 = 1100\ \Omega
$$

$$
f_c = \frac{1}{2\pi\cdot1100\ \Omega\cdot5\ \text{pF}} = 28{,}9\ \text{MHz}
$$

**2. Zisk $G$ = 10** *[vlastní výpočet]*:

$$
R_2+GR_x = 1000+10\cdot50 = 1500\ \Omega
$$

$$
f_c = \frac{1}{2\pi\cdot1500\ \Omega\cdot5\ \text{pF}} = 21{,}2\ \text{MHz}
$$

**Porovnání:** zisk vzrostl pětkrát a pásmo CFOA kleslo jen o čtvrtinu. U VFA by kleslo pětkrát *[vlastní výpočet]*.

| | VFA | CFOA |
|---|---|---|
| vstup −IN | vysokoimpedanční | nízkoimpedanční z principu [[14, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=13) |
| rychlost přeběhu | malá, omezená klidovým proudem ($I_0/C_C$) *[vlastní úvaha]* | velká [[14, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=17), typicky 1000–2000 V/µs [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4) |
| volba $R_2$ | volná | **předepsaná** [[14, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=17); malé $R_2$ → kmitání, i sledovač ho potřebuje *[vlastní úvaha]* |
| kondenzátor ve zpětné vazbě | ano (integrátor) | přímo ne *[vlastní úvaha]* |
| stejnosměrná přesnost, CMRR | lepší | horší [[14, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=17) |

**Zdroje k otázce**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 27]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=27)
- [14] ŠUBRT, O. *Operační zesilovače s proudovou zpětnou vazbou (TIA): modely a obvodové vlastnosti*: [[14, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=13), [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 14–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15), [[14, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=16), [[14, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=17)
- [16] *Aktivní prvky v současné analogové technice*: [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## 18. Modely TIA a rychlost přeběhu

> **Znění:** Modely transimpedančního zesilovače. Vysvětlete model ideálního TIA a nakreslete základní model pro časovou a kmitočtovou oblast. Vysvětlete důvod vysoké rychlosti přeběhu u TIA.

> **⚡ Rychlá odpověď**
>
> - **Ideální TIA:** $Z_T\to\infty$, $Z_{in+}\to\infty$, $Z_{in-} = 0$, $Z_{out} = 0$, bez rušivých zdrojů. Není to ideální OZ, vstup − je nízkoimpedanční [[14, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5).
> - **Kmitočtový model. Nakresli:** sledovač ×1, za ním $R_x$ a svorka −IN; řízený zdroj $I_-$ do $R_T\parallel C_C$; výstupní sledovač $A_b$. $U_o = A_b\frac{R_T}{1+j\omega R_TC_C}I_-$ [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6).
> - **Časový model:** proudový integrátor, $\frac{du_A}{dt} = \frac{I_-}{C_C}$, $u_o = A_bu_A$ [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7).
> - **Rychlost přeběhu:** proud $I_-$ nabíjející $C_C$ není omezen klidovým proudem, roste s velikostí skoku. U běžného OZ je pevně $SR = I_0/C_C$ [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7), [[14, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=8).
>
> | Kmitočtový model | Časový model |
> |---|---|
> | Zapojení: ![Kmitočtový model transimpedančního zesilovače se sledovačem, odporem Rx a transimpedancí](magistr/B2M31IASA/img/cfa_model.svg) | Zapojení: ![Časový model transimpedančního zesilovače jako proudový integrátor](magistr/B2M31IASA/img/cfa_casovy.svg) |
>
> *Podle: [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6); [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7)*


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #18 (3:38 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/vqm_1Z7rNR0" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/vqm_1Z7rNR0" title="IASA #18 – Modely TIA a rychlost přeběhu" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Ideální TIA (ITIA):**

- $Z_T$ nekonečná a reálná na všech kmitočtech [[14, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5),
- $Z_{in+}\to\infty$, $Z_{in-} = 0$, $Z_{out} = 0$ [[14, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5),
- žádné vnitřní rušivé zdroje [[14, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5).

**ITIA není totéž co ideální OZ:** má jeden vstup nízkoimpedanční a mezi vstupy sledovač napětí. Ideální OZ má oba vstupy vysokoimpedanční. Ideální zisk sítě ale vyjde stejný, protože zpětná vazba vynuluje $I_-$ [[14, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5), [[14, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=13).

**Kmitočtový model:** $U_o = A_b\dfrac{R_T}{1+j\omega R_TC_C}\,I_-$. Zahrnuje $R_x$ (= $R_{INV}$), zesílení 1. řádu ($R_T\parallel C_C$) a zisk výstupního sledovače $A_b$. Popisuje pásmo při malých i velkých ziscích, neřeší offset, drift, limitaci a rychlost přeběhu [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6), [[14, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=8).

**Časový model (proudový integrátor):** $\dfrac{du_A}{dt} = \dfrac{I_-(t)}{C_C}$, $\quad u_o = A_b\,u_A$ [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7)

**Proč je rychlost přeběhu vysoká:** proud, který nabíjí $C_C$, **není omezený klidovým proudem** rozdílového stupně. Při skoku dodá T3 nebo T4 (třída AB) proud úměrný odchylce (odvozeno z [[14, s. 7–8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7)):

$$
I_-\approx\frac{G\,\Delta U_{in}}{R_2+GR_x}
$$

$$
\text{strmost}\ \frac{I_-}{C_C}\ \text{roste s velikostí skoku}
$$

Odezva je exponenciála bez přeběhu *[vlastní výpočet podle* [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7)*]*, v modelu $SR\to\infty$ [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7), [[14, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=8). Ve skutečnosti ji omezí zrcadla, proudy $I_B$ a parazitní kapacity *[vlastní úvaha]*, typicky je 1000–2000 V/µs [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4). U běžného OZ je $SR = I_0/C_C$ pevné, protože rozdílový stupeň nedá víc než $I_0$ *[vlastní úvaha]*.

**Zdroje k otázce**

- [14] ŠUBRT, O. *Operační zesilovače s proudovou zpětnou vazbou (TIA): modely a obvodové vlastnosti*: [[14, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=5), [[14, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=6), [[14, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7), [[14, s. 7–8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=7), [[14, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=8), [[14, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=13)
- [16] *Aktivní prvky v současné analogové technice*: [[16, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Aktivni_prvky_v2.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## 19. Transkonduktanční zesilovač (OTA)

> **Znění:** Transkonduktanční zesilovače (OTA): vyjmenujte základní vlastnosti, nakreslete náčrtek modelu a obvodového řešení. Jak můžeme zlepšit linearitu OTA modifikací jeho diferenčního stupně?

> **⚡ Rychlá odpověď**
>
> **OTA** = *Operational Transconductance Amplifier*, operační transkonduktanční zesilovač: $I_o = g_m(U_+-U_-)$, zdroj proudu řízený napětím [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1). Transkonduktance $g_m$ (strmost) = změna výstupního proudu na změnu vstupního napětí; běžný OZ má na výstupu napětí *[vlastní úvaha]*.
>
> - **Vlastnosti:** velká vstupní i výstupní impedance, $g_m$ laditelné klidovým proudem, práce bez zpětné vazby, velké pásmo, malé napájení; lineární jen pro malý vstup [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2).
> - **Nakresli model:** zdroj $g_mU_d$, paralelně $r_o$ a $C_o$. **Obvod:** rozdílový pár M1, M2 se zdrojem $I_0$ a zrcadlo M3, M4, výstup $I_o = I_1-I_2$ [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2).
> - **Linearizace 1, rezistory:** patří **do sourců M1 a M2**. Buď $R$ mezi source a společný zdroj $I_0$, nebo jeden $2R$ **mezi oba sourcy** a dva zdroje $I_0/2$. Větší proud zvedne úbytek na $R$, ten zmenší $U_{GS}$ a růst proudu přibrzdí: $g_m' = \frac{g_m}{1+g_mR}$ [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4).
> - **Linearizace 2 a 3, bez rezistorů:** křížově vázané páry (zruší se 3. harmonická), adaptivní napájení (klidový proud roste s $U_{in}^2$) [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5).
>
> | Symbol a malosignálový model | Jednoduché obvodové řešení |
> |---|---|
> | Zapojení: ![Symbol OTA a jeho malosignálový model se zdrojem proudu, r a C](magistr/B2M31IASA/img/ota_model.svg) <br> **Kam patří rezistory** (linearizace): ![Kam patří degenerační rezistory: R v každém sourcu, nebo 2R mezi sourcy](magistr/B2M31IASA/img/ota_degenerace.svg) | Zapojení: ![Obvod OTA: rozdílový pár M1, M2, zrcadlo M3, M4 a zdroj proudu](magistr/B2M31IASA/img/ota_obvod.svg) |
>
> *Podle: [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1); rezistory [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), tam mají hodnoty $R/2$ a $R$; [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19) (první stupeň)*


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #19 (3:41 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/w2qPvH8aACA" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/w2qPvH8aACA" title="IASA #19 – Transkonduktanční zesilovač (OTA)" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

**Vlastnosti:** $\boxed{I_o = g_m(U_+-U_-)}$, zdroj proudu řízený napětím; velká vstupní i **výstupní** impedance; $g_m$ **se ladí klidovým proudem**; $A_0 = g_mr_o$ = $10^2$–$10^4$ [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1); pracuje většinou **bez zpětné vazby**, proto má velké pásmo (omezuje ho hlavně kapacita na výstupu) [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2); vhodný pro malé napětí a příkon [[7, s. 12]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Hlavní slabina: linearita jen pro malý vstup [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3).

Pár M1, M2 převede napětí na rozdíl proudů, zrcadlo M3, M4 ho odečte na výstupu: $I_o = I_1-I_2$ [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2).

**Nelinearita:**

- bipolární pár: $I_o = I_0\tanh\dfrac{U_{in}}{2U_T}$, $g_m = \dfrac{I_0}{2U_T}$; lineární jen do několika mV [[7, s. 14]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 15]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
- MOS pár: $I_o = \sqrt{2I_0K}\,U_{in}\sqrt{1-\dfrac{K U_{in}^2}{2I_0}}$ pro $|U_{in}|\le\sqrt{I_0/K}$, $K = \dfrac{\mu C_{ox}}{2(1+\delta)}\dfrac WL$ [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2).

### Zlepšení linearity úpravou rozdílového stupně

![](magistr/B2M31IASA/img/ota_linearizace.svg)

*Podle: [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4); [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

| Metoda | Princip | Cena |
|---|---|---|
| **degenerační odpory** v emitorech/sourcech | místní zpětná vazba, $g_m' = \dfrac{g_m}{1+g_mR}$, rozsah vzroste asi o $I_0R$ [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4) | menší $g_m$ [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), víc šumu, hůř se ladí *[vlastní úvaha]* |
| **křížově vázané páry** | proudy dvou různých párů se odečtou tak, že se zruší 3. harmonická: $\left[\frac{(W/L)_1}{(W/L)_2}\right]^{3/2} = \left(\frac{I_{01}}{I_{02}}\right)^{1/2}$ [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5) | odečte se i část $g_m$ [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5), větší spotřeba *[vlastní úvaha]* |
| **adaptivní napájení** | klidový proud roste s $U_{in}^2$: $I_0 = I_{DC}+k'U_{in}^2$, pro $k' = K/2$ je $I_o = \sqrt{2KI_{DC}}\,U_{in}$ přesně lineární [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5) | složitější *[vlastní úvaha]*, citlivé na pohyblivost [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5) |

**Zdroje k otázce**

- [1] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[1, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=19)
- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 12]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 14]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 15]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3), [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md).

## 20. Základní bloky s OTA

> **Znění:** Základní lineární funkční bloky s transkonduktančními zesilovači (OTA). Nakreslete schéma zesilovače napětí a proudu, sumátoru a integrátoru s OTA. Vysvětlete, jaké mají tato zapojení výhody a nevýhody v praktických aplikacích.

> **⚡ Rychlá odpověď**
>
> **Nakresli** (vstup − OTA na zemi):
> - **zesilovač napětí:** odpor $R$ na výstupu, $U_o/U_{in} = g_mR$ [[7, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
> - **zesilovač proudu:** $R$ na vstupu, $I_o/I_{in} = g_mR$ [[7, s. 7]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
> - **sumátor:** spojené výstupy dvou OTA, zátěž je třetí OTA s výstupem na vstupu −, $U_o = \frac{g_{m1}U_1+g_{m2}U_2}{g_m}$ [[7, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md),
> - **integrátor:** $C$ na výstupu, $U_o/U_{in} = \frac{g_m}{pC}$ [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
>
> ![](magistr/B2M31IASA/img/ota_bloky.svg)
>
> *Podle [[7, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 7]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)*
>
> | Vlastnost | + Výhoda | − Nevýhoda |
> |---|---|---|
> | **$g_m$ řídí proud** | zisk i časová konstanta se **ladí elektronicky** [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2) | $g_m$ se mění s **teplotou a výrobou** (desítky %), filtr se musí dolaďovat *[mimo podklady předmětu]* |
> | **bez zpětné vazby** | **velké pásmo** [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), smyčka se nemůže rozkmitat *[vlastní úvaha]* | **malý lineární rozsah** (mV bipolární [[7, s. 15]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), větší u MOS [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)) |
> | **výstupem je proud** | sčítání **pouhým spojením** výstupů [[7, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | **zisk závisí na zátěži** [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), před malou impedanci patří oddělovací stupeň *[vlastní úvaha]* |
> | **stačí OTA a $C$** | **bez odporů**, $C$ na zemi [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), snadná integrace *[vlastní úvaha]* | konečné $r_o$: integrátor je **ztrátový** pod $1/(2\pi r_oC)$ *[vlastní výpočet podle* [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1)*]* |
> | **malý obvod** | malé napájení a **příkon** [[7, s. 12]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | horší **šum a přesnost** než síť s OZ *[vlastní úvaha]* |


<div style="margin:1em 0;padding:0.75em 1em;border:1px solid #e2e8f0;border-radius:10px;background:#f8fafc;max-width:720px;">
<strong>🎬 Videovysvětlení – IASA #20 (3:22 · kapitoly + CZ/EN titulky)</strong> · <a href="https://youtu.be/2gbDGWNTHs8" target="_blank" rel="noopener">YouTube ↗</a>
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;border-radius:8px;margin-top:0.55em;">
<iframe src="https://www.youtube.com/embed/2gbDGWNTHs8" title="IASA #20 – Základní bloky s OTA" loading="lazy" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>
</div>
</div>

**📝 Vysvětlení**

| Blok a odvození | + Výhody | − Nevýhody |
|---|---|---|
| **a) Zesilovač napětí** <br> $I_o = g_mU_{in}$ teče do $R$: <br> $U_o = g_mRU_{in}$ [[7, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | zisk se ladí proudem; vstup nezatěžuje zdroj; prohozením vstupů se otočí znaménko | zátěž je paralelně k $R$ a sníží zisk → oddělovací stupeň; zisk se mění s teplotou jako $g_m$ *[vlastní úvaha]* |
| **b) Zesilovač proudu** <br> $U_R = RI_{in}$, $I_o = g_mU_R$: <br> $I_o = g_mRI_{in}$ [[7, s. 7]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | zisk se ladí proudem; velký výstupní odpor, proto zisk skoro nezávisí na $Z_L$ | vstupní odpor je $R$, ideálně má být nulový; $RI_{in}$ se musí vejít do lineárního rozsahu *[vlastní úvaha]* |
| **c) Sumátor** <br> $g_{m1}U_1+g_{m2}U_2 = g_mU_o$: <br> $U_o = \frac{g_{m1}U_1+g_{m2}U_2}{g_m}$ [[7, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | další vstup = další OTA; každá váha se ladí zvlášť; bez odporů (třetí OTA je $1/g_m$); rozhoduje poměr $g_m$, teplota se vyruší | více OTA: větší příkon, sčítá se šum i ofset; lineární rozsah omezuje vstupy i výstup *[vlastní úvaha]* |
| **d) Integrátor** <br> $g_mU_{in} = pCU_o$: <br> $U_o = \frac{g_m}{pC}U_{in}$ [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | časová konstanta $C/g_m$ se ladí proudem; $C$ je na zemi; bez zpětné vazby pracuje do vysokých kmitočtů | kvůli $r_o$ je ztrátový pod $1/(2\pi r_oC)$; $g_m/C$ kolísá o desítky % → automatické doladění; parazitní kapacity se přičtou k $C$ *[vlastní úvaha]* |

**Ztrátový integrátor:** k integrátoru d) se připojí OTA jako odpor $1/g_{m2}$ z bloku c), přenos je $\frac{g_{m1}}{pC+g_{m2}}$ [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Rozdělení výhod a nevýhod po blocích je vlastní úvaha z vlastností OTA *[vlastní úvaha]*.

**Zdroje k otázce**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 7]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 12]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 15]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Kapitola na wiki: [17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md).

