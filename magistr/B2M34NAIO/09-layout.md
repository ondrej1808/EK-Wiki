# 9 – Layout analogových obvodů

*Zdroj: [cvičení 009, s. 13–54](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13); `010_Layout_DP_DRC.pdf` (stejné jádro, navíc postup routingu a verifikace); `Layout02.pdf` (Maloberti) s. 4–38; `HW_09_-_OpAmp_Layout.pdf`, řešení hw10. Přednášky: [`02` s. 11–25](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=11), [`03` s. 10–12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=10), [`06` s. 20–29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20), [`01` s. 40–49](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=40), 58.*

> **⚡ Rychlé shrnutí**
>
> - Shoda: stejná orientace, stejné jednotky, dummy po obvodu, symetrické spoje.
> - **ABBA** (common centroid) vyruší lineární gradient, ABAB ne.
> - Prsty zmenší odpor hradla a kapacitu drainu.
> - WPE a STI posouvají $V_{TH}$ a proud: držet odstup od jámy, souvislá difúze s dummy.
> - Anténní efekt: dioda nebo přeskok do vyššího kovu. Latch-up: husté tapy a guard ringy.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **ABBA** | prokládání se společným těžištěm obou tranzistorů |
| **ABAB** | střídavé prokládání, těžiště se liší |
| **WPE** | vliv blízké hrany jámy na práh (Well Proximity Effect) |
| **STI** | izolační příkop z oxidu (Shallow Trench Isolation) |
| **VSSA** | zem analogové části |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **VDDA** | kladné napájení analogové části |
| **DP** | diferenční pár (Differential Pair) |
| **DUM** | dummy, nefunkční tranzistor na kraji |
| **nCM** | NMOS proudové zrcadlo (Current Mirror) |
| **OZ** | operační zesilovač |
| **IR** | úbytek napětí na odporu vodiče ($I\cdot R$) |
| **OTA** | transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud |
| **LOD** | vliv délky difúze (Length of Diffusion) |
| **SA, SB** | vzdálenosti hradla od hrany STI na obou stranách |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |
| **LV** | nízkonapěťový tranzistor (tenčí oxid) |
| **CM** | proudové zrcadlo (Current Mirror) |
| **SOI** | křemík na izolantu (Silicon on Insulator) |
| **PNP** | bipolární tranzistor PNP |
| **NPN** | bipolární tranzistor NPN |
| **VDD** | kladné napájení |
| **VSS** | záporné napájení nebo zem |
| **ESD** | elektrostatický výboj |
| **PTAP** | kontakt P-substrátu na VSS |
| **NTAP** | kontakt N-jámy na VDD |

## Matching

Přesná zrcadla potřebují chybu poměru pod 0,1 %, zatímco rozptyl procesu přes čip přesahuje 10 % ([cvičení 009, s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=26)). Záchranou je shoda **sousedních** prvků.

**Čtyři zlatá pravidla ([cvičení 009, s. 28](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28)):**
1. **Stejná orientace** a stejný směr proudu (křemík je anizotropní, implantace jde pod úhlem asi 7°, takže source a drain nejsou rovnocenné).
2. **Pole jednotkových buněk**, poměry počtem kusů.
3. **Dummy po obvodu.**
4. **Symetrický routing**, stejné parazitní odpory a kapacity.

![Uspořádání shodných tranzistorů](magistr/B2M34NAIO/img/matching.svg)

*Překresleno podle: [cvičení 009, s. 29–30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29); 2D rozložení [06, s. 21](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21)*

| | Interdigitace ABAB | Common centroid ABBA, 2D |
|---|---|---|
| Těžiště | liší se | shodná |
| Lineární gradient | **zbytková chyba 1. řádu** | vyruší se (v x; 2D i v y) |
| Propoje | krátké, malé parazity | složitější, víc kovů a plochy |

*Zdroj: [cvičení 009, s. 29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29)*

**Důkaz pro gradient:** prvek na pozici $x$ má chybu $g\cdot x$. AABB: A = 0 + 1, B = 2 + 3, rozdíl $4g$. ABAB: A = 0 + 2, B = 1 + 3, rozdíl $2g$. ABBA: A = 0 + 3, B = 1 + 2, rozdíl **0**. Gradienty vyššího řádu common centroid neodstraní.

**Dummy:** krajní prst má jiné okolí (leptání polykřemíku, STI, WPE). Přidám tranzistor, který nepracuje, s hradlem, drainem, sourcem i bulkem na VSSA (PMOS na VDDA). Nesmí zůstat plovoucí a přidává parazitní kapacitu ([cvičení 009, s. 24](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=24); [cvičení 009, s. 30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30)).

**Příklady z řešení úkolu hw09:** DP `DUM A B B A DUM`; nCM `DUM M1 M1 M1 M15 M2 M16 M1 M1 M1 DUM` symetricky kolem reference M2.

**Vzory z přednášek:**

| Struktura | Uspořádání | Slide |
|---|---|---|
| diferenční pár | dvě řady **ABBA / BAAB**, dummy kolem | [06 s. 21](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21) |
| zrcadlo 1 : 2 | dvě řady **B A B / B A B** nebo jedna B A B B A B | [03 s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12), [06 s. 22](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=22) |
| zrcadlo 5 : 1 | jednotky 5 + 1, **ne** jeden široký tranzistor | [06 s. 20](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20) |
| OZ | řada zrcadla M3, M4 a M6; řada páru M1/M2; řada zdrojů M5, M7, M8; $C_C$ vedle | [02 s. 15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=15) |

## Kterou parazitní kapacitu a kde hlídat (06 s. 23–25)

**📖 Slidy:** [06, s. 23](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=23)

| Místo | Opatření |
|---|---|
| uzel s velkou impedancí (výstup 1. stupně) | krátký spoj, malý drain |
| napájení | široký kov, víc prokovů |
| diferenční pár | symetrické spoje obou větví |
| široký tranzistor (M6) | víc prstů |
| cesta přes $C_C$ | krátká |

**Čtvercový (prstencový) tranzistor** má drain uprostřed uzavřeného hradla: menší kapacita drainu. Další tvary (vafle, vlna, elipsa) šetří plochu nebo odpor ([02 s. 16](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=16)).

## Přeslechy a integrita signálu (02 s. 18–19, 01 s. 40–46)

**📖 Slidy:** [02, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=18) · [01, s. 40](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=40)

- **Agresor** (rychle se měnící vodič) přes vazební kapacitu ovlivní **oběť**: impulz na klidném vodiči, zrychlení nebo zpomalení hrany, až logická chyba.
- Obrana: omezit délku souběhu, zvětšit mezery, **stínění** uzemněným vodičem, citlivé uzly daleko od číslicových.
- V moderních technologiích je zpoždění spojů větší než zpoždění hradel.
- **IR drop:** statický z průměrného proudu, dynamický ze špiček. Pravidlo na slidu: maximální dynamický = 2× maximální statický.
- **Elektromigrace:** velká proudová hustota posouvá atomy kovu; proto široké kovy a víc prokovů.

## Vícenásobné prsty

Tranzistor W rozdělím na $n$ prstů šířky $W/n$:

- **Menší odpor hradla:** $R_G\propto\frac{W}{n^2L}$ (*mimo podklady*).
- **Menší kapacita drainu:** sousední prsty sdílejí difúzi. Při 2 prstech s drainem uprostřed je $C_{DB}$ zhruba **poloviční**. Sudý počet prstů: jedna elektroda na obou krajích, na kraj dávám source.
- Lepší tvar buňky a možnost prokládat.

**Kontakty:** mnoho malých místo jednoho velkého (rovnější kov, menší riziko mikrotrhlin a elektromigrace). Cvičení Maloberti s. 7 (kontakt 0,5; mezera 0,4; okraj difúze 0,6 µm): $N=\left\lfloor\dfrac{W-2\cdot0{,}6+0{,}4}{0{,}9}\right\rfloor$ → W = 50: **54**, 52: **56**, 60: **65** kontaktů (vlastní řešení).

**Stack layout (`Layout02.pdf` s. 25–31):** tranzistory dvoustupňového OTA rozdělím do pásů se stejnou šířkou prstu, sdílím difúze, kreslím „stick diagram“ a teprve potom layout. Nekritické rozměry se smí upravit, aby se vešly do pásu.

## Layout Dependent Effects

| | WPE (Well Proximity Effect) | STI / LOD (Length of Diffusion) |
|---|---|---|
| Příčina | ionty se při implantaci jámy odrazí od hrany rezistu a přidají dotaci u kraje | oxid v příkopu tlačí na aktivní oblast |
| Parametr | vzdálenost hradla od hrany jámy | SA, SB = vzdálenost hradla od STI |
| Dopad | posun $V_{TH}$, desítky mV u hrany | NMOS: $\mu_n$ a $I_D$ **klesá**; PMOS: $\mu_p$ a $I_D$ **roste** |
| Citlivější | HV víc než LV | LV víc než HV |
| Obrana | CM ≥ 3 µm, DP ≥ 5 µm od N-well | ≥ 2,5 µm, souvislá difúze s dummy prsty |

*Zdroj: WPE [cvičení 009, s. 32–33](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32); STI/LOD [cvičení 009, s. 34–35](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34); obrana [cvičení 009, s. 36](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)*

Podle orientačních grafů [cvičení 009, s. 33](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=33) a [cvičení 009, s. 35](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=35): WPE ve vzdálenosti 0,2 µm až ~50 mV, nad 3 µm ≈ 0; LOD při 0,2 µm řádu ±15 %, nad 5 µm ≈ 0.

## Anténní efekt

![Anténní efekt a obrana](magistr/B2M34NAIO/img/antenna.svg)

*Mimo přednášky: vlastní schéma; ve cvičení je jen pravidlo [cvičení 009, s. 13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13)*

Při plazmovém leptání kovu se na dlouhém vodiči hromadí náboj. Je-li vodič připojený **jen k hradlu**, náboj projde tenkým oxidem a poškodí ho (posun $V_{TH}$, svod, průraz). Kontroluje se **poměr plochy kovu k ploše hradla**.

Obrana: **anténní dioda** u hradla (v normálním provozu v závěru, odvede náboj do substrátu), **přeskok do vyššího kovu** těsně u hradla, kratší vodiče. Ve cvičení: `ndio` na obou vstupech páru, protože vedou ven dlouhou sběrnicí.

## Latch-up

![Latch-up a náhradní tyristor](magistr/B2M34NAIO/img/latch-up.svg)

*Mimo přednášky: vlastní schéma; zmínka o latch-upu [01, s. 58](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)*

> [!warning] Mimo podklady
>
> [Přednáška 01 (s. 58)](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58) latch-up jen zmiňuje jako jev, kterému technologie **SOI** zabrání (tranzistor je na izolantu, tyristor nevznikne). V domácích úkolech je jen pravidlo gpdk180, že source/drain má mít tap do 10 µm.

Parazitní PNP (P+ v jámě / N-well / substrát) a NPN (N+ / substrát / N-well) tvoří tyristor mezi VDD a VSS. Spustí ho proud do substrátu (ESD, překmit na vstupu/výstupu nad VDD), který na $R_{sub}$ nebo $R_{well}$ vytvoří asi 0,6 V. Sepnutý zůstane, dokud se nevypne napájení, a může čip zničit.

**Obrana:** husté tapy (PTAP na VSS, NTAP na VDD) blízko tranzistorů, guard ringy, větší odstup N a P, epitaxní substrát nebo hluboká jáma.

**Guard ring:** prstenec tapů kolem bloku. *Většinový* (P+ v P-substrátu na VSS) sníží odpor substrátu a odvede rušení. *Menšinový* (N+ nebo N-well na VDD v P-substrátu) sbírá injektované elektrony.

## Floorplan a routing: pravidla cvičení

| Téma | Pravidlo |
|---|---|
| Tvar a plocha | poměr stran ≈ 1 (0,8–1,2), nevyužitá plocha asi 20 % |
| Piny | vstupy vlevo, výstup vpravo, VDD nahoře, GND dole |
| Signál | w = 0,4 µm, s = 0,4 µm (0,8 µm u citlivých) |
| Napájení | w = 2,0 µm, s = 0,5 µm |
| Vrstvy | poly zakázáno, M1 libovolně, M2 svisle, M3 vodorovně, M4 vyhrazen pro TOP |
| Via a kontakty | nejméně 2 řezy |
| Přes aktivní oblast | ano, ale nad citlivými prvky homogenně |

*Zdroj: [cvičení 009, s. 13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13); [cvičení 009, s. 47](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=47); [cvičení 009, s. 54](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=54)*

**Pořadí routingu:** napájení a zem s PTAP/NTAP → bulk → zrcadla → diferenční pár → celý OZ ([cvičení 009, s. 52](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=52)).

**Úbytek na napájení (IR drop):** source shodných tranzistorů spojit širokým symetrickým kovem; různý úbytek se v zrcadle chová jako rozdíl $V_{GS}$.

## Řešený příklad: zrcadlo 1 : 4

**Zadání:** reference R, výstup O, poměr 1 : 4, jedna řada, 1D common centroid, dummy.

`DUM O O R O O DUM`: pozice výstupu 0, 1, 3, 4 → průměr 2 = pozice reference ✓.

Pro poměr **1 : 2 a 1 : 4 zároveň** (výstupy P, Q): `DUM Q Q P R P Q Q DUM`: P na 2 a 4, Q na 0, 1, 5, 6, R na 3 → všechna těžiště v bodě 3 ✓.
