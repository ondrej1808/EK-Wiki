# Otázky ke 2. části zkoušky: 1–20

Znění otázek je přesně podle vyučujícího (`moodle/00_otazky_ke_2_casti_zkousky.txt`). Odpovědi jsou sestavené z přednášek, u každé je zdroj. Co v podkladech není, je označené. Pokračování: [otázky 21–41](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

## 1. Proudový přenos: motivace a srovnání

> **Znění:** Obvody s proudovým přenosem: uveďte motivaci a důvody uplatnění proudového přenosu, zejména v porovnání s napěťovým přenosem. Demonstrujte na základních stavebních blocích – proudové zrcadlo a zesilovací stupeň.

**Co je proudový přenos:** informaci nese proud, napětí uzlů je jen pomocná veličina. Základní myšlenka: velké změně signálového proudu odpovídá malá změna napětí.

**Motivace:**

1. **Nízké napájení.** Digitální technologie šla z 5 V na 3 V a pod 1,5 V. Napěťový signál nemá prostor, proudový ano.
2. **Rychlost.** Uzly mají malou impedanci a malý rozkmit napětí. Parazitní kapacity se nabíjejí málo ($i = C\,du/dt$), proto je velké pásmo i rychlost přeběhu.
3. **Šum a rozlišení.** 16 bitů při malém napájení znamená LSB asi 15 µV, tedy úroveň šumu.
4. **Jednodušší operace.** Sčítání proudů je jen spojení vodičů.
5. **Slučitelnost** s běžnou digitální CMOS (jeden čip).

![Proudové zrcadlo a napěťový zesilovací stupeň](magistr/B2M31IASA/img/cm_vs_stupen.svg)

**Zrcadlo:** vstup $I_1$ vytvoří $U_{BE}$, stejné $U_{BE}$ vytvoří $I_2$.

$$
U_{BE} = nU_T\ln\left(\frac{I_1}{I_{0E}}+1\right),\qquad \frac{I_2}{I_1} = \frac{A_2}{A_1}
$$

Logaritmus a exponenciála se navzájem vyruší: přenos je lineární i pro velký signál. Desetinásobná změna proudu změní $U_{BE}$ jen o 60 mV.

**Zesilovací stupeň:** vstup $U_{BE}$ vytvoří $I_C = I_{0E}\left(e^{U_{BE}/nU_T}-1\right)$, výstup $U_2 = U_{CC}-RI_C$, zisk $A = -g_mR$. Přenos je exponenciální, tedy lineární jen pro signál několika mV. Výstup potřebuje velký rozkmit a na velkém $R$ se pomalu nabíjí kapacita.

| | Napěťový přenos | Proudový přenos |
|---|---|---|
| ideální vstup / výstup | $Z_{in}\to\infty$, $Z_{out}\to0$ | $Z_{in}\to0$, $Z_{out}\to\infty$ |
| sčítání | zesilovač a odpory | uzel |
| rozbočení | uzel | další výstup zrcadla |
| linearita | nutná zpětná vazba | plyne z principu |
| hlavní omezení | napájení, $S$, tranzitní kmitočet | souběh tranzistorů |

U MOS platí totéž slaběji: napětí se mění s **odmocninou** proudu.

*Zdroj:* `IAS-P1_uvod.pdf` s. 2–7, `IAS_uvod_analog_CZ.pdf` s. 7–12, 18. Kapitoly: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md), [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md).

## 2. Typický informatický systém

> **Znění:** Uveďte schéma typického informatického systému, popište blokově jeho hlavní části. Vysvětlete jakým způsobem mohou analogové bloky limitovat výkonnost soudobých systémů pro zpracování informace.

![Blokové schéma informatického systému](magistr/B2M31IASA/img/inf_system.svg)

1. **Měnič na vstupu** (mikrofon, senzor): neelektrická veličina → elektrický signál.
2. **Analogové předzpracování:** zesílení na rozsah převodníku, antialiasingový filtr, vzorkování a **A/D převod**.
3. **Digitální trakt:** přenos, uložení, zpracování (DSP).
4. **Analogové dokončení:** **D/A převod**, rekonstrukční filtr, výkonové zesílení.
5. **Měnič na výstupu** (sluchátko, motor).
6. **Napájecí zdroje** všech částí.

**Jak analogové bloky omezují systém:** chyba vzniklá před převodníkem se už digitálně neopraví. Přesnost analogové části musí odpovídat délce slova:

| Slovo | Dynamika | Dovolená analogová chyba |
|---|---|---|
| 8 bitů | 48 dB | 0,4 % |
| 12 bitů | 72 dB | 0,025 % |
| 16 bitů | 96 dB | 0,0015 % |

- **Šum, offset, zkreslení, nesouběh** omezí skutečný počet bitů (ENOB).
- **Šířka pásma, doba ustálení a rychlost přeběhu** omezí rychlost vzorkování (požadavek: jednotky až desítky MHz, $10^2$ V/µs).
- **Jitter a aliasing** při vzorkování znehodnotí i dokonalý převodník.
- **Napájení a příkon:** nízké napětí zmenší rozkmit, a tím dynamiku.
- **Technologie:** analog se musí vejít na čip v digitální CMOS, kde nejsou přesné odpory a kapacity.

Celkové rozlišení a rychlost proto určuje nejhorší analogový blok, většinou A/D převodník se vstupním obvodem.

*Zdroj:* `IAS_uvod_analog_CZ.pdf` s. 3–8, `IAS-P1_uvod.pdf` s. 2–3. Kapitoly: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md), [19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).

## 3. Obecné schéma soustavy v proudovém módu

> **Znění:** Řešení obvodů v proudovém módu. Uveďte obecné schéma soustavy s proudovým režimem. Vyjmenujte, které parametry v proudovém režimu mohou vycházet výhodněji než v napěťovém režimu?

**Linearizovaný dvojbran:**

![Dvojbran v proudovém módu](magistr/B2M31IASA/img/cm_dvojbran.svg)

$Z_{inK}$ je vstupní impedance, $Z_{outK}$ výstupní impedance, $P_{IK}$ proudový přenos nakrátko: $P_{IK} = \left.\dfrac{I_2}{I_1}\right|_{U_2=0} = \beta_K$. Pomocné zdroje klidových proudů se v lineárním modelu neuvažují.

Vstup i výstup jsou děliče proudu, proto

$$
\boxed{P_I = \frac{I_L}{I_g} = \beta_K\cdot\frac{1}{1+Y_gZ_{inK}}\cdot\frac{1}{1+Y_{outK}Z_L}}
$$

Ideál: $Z_{inK} = 0$, $Z_{outK} = \infty$, pak $P_I = \beta_K$ a nezáleží na zdroji ani zátěži.

**Celá soustava (smíšený mód):**

![Soustava se smíšeným módem](magistr/B2M31IASA/img/cm_smiseny.svg)

Okolí pracuje většinou s napětím. Proto jsou na vstupu převodníky U→I, uvnitř jádro v čistě proudovém módu a na výstupu převodník I→U. Příklad: transimpedanční zesilovač (vstup i výstup napěťový, uvnitř proudový).

**Co vychází výhodněji než v napěťovém módu:**

- **šířka pásma** (malé impedance uzlů, časové konstanty $ZC$ jsou krátké),
- **rychlost přeběhu** (kapacity se nabíjejí na malé napětí),
- **minimální napájecí napětí** a příkon,
- **dynamický rozsah** při nízkém napájení,
- **linearita** velkého signálu (kompenzace logaritmus–exponenciála),
- **složitost a plocha**: sčítání bez zesilovače, není nutný OZ ani přesné odpory,
- **slučitelnost** s digitální CMOS.

**Nevýhody:** přesnost stojí na souběhu tranzistorů, každý odběr potřebuje kopii proudu, konečné $Z_{out}$ způsobuje chybu.

*Zdroj:* `IAS-P1_uvod.pdf` s. 6–7, `IAS_uvod_analog_CZ.pdf` s. 12–18. Kapitola: [12](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F12-proudovy-mod.md).

## 4. Tellegenův teorém a kvazivýkony

> **Znění:** Transformace obvodů z napěťového do proudového módu. Teoretický základ přidružené transformace – Tellegenův teorém, kvazivýkony.

**Tellegenův teorém:** v každém obvodu s $b$ větvemi a spotřebičovou orientací je v každém okamžiku

$$
\sum_{k=1}^{b}u_ki_k = 0
$$

(součet okamžitých výkonů všech větví je nula).

**Odvození:** napětí větví plynou z uzlových napětí, $\mathbf u = \mathbf A^T\mathbf v$ (2. Kirchhoffův zákon), proudy splňují $\mathbf A\mathbf i = 0$ (1. zákon). Pak $\mathbf u^T\mathbf i = \mathbf v^T\mathbf A\mathbf i = 0$. V odvození se nikde neobjevily vlastnosti prvků, jen **topologie** ($\mathbf A$). Platí tedy i pro nelineární a časově proměnné prvky.

**Kvazivýkony:** vezmeme-li napětí ze sítě A a proudy z **jiné** sítě B se stejnou topologií, platí stále

$$
\boxed{\sum_k u_k^A\,i_k^B = 0,\qquad \sum_k u_k^B\,i_k^A = 0}
$$

Součin $u^Ai^B$ není skutečný výkon, proto „kvazivýkon“. Místo dvou sítí to mohou být i dva stavy jedné sítě (jiné buzení, hodnoty prvků).

![Číselné ověření na dvou sítích](magistr/B2M31IASA/img/tellegen.svg)

**Cesta k přidružené síti:** oba součty odečteme a oddělíme brány od vnitřních větví:

$$
\sum_{\text{brány}}(u\hat i-\hat ui)+\sum_{\text{vnitřní}}(u_k\hat i_k-\hat u_ki_k) = 0
$$

Prvky sítě $\hat N$ zvolíme tak, aby vnitřní součet byl nula. Pro $\mathbf u = \mathbf R\mathbf i$ to splní $\boxed{\hat{\mathbf R} = \mathbf R^T}$: pasivní prvky (diagonála) zůstanou, řízené zdroje si prohodí vstup a výstup. Z bran potom vyjde

$$
\frac{U_o}{U_{in}}\bigg|_{N} = \frac{I_o}{I_{in}}\bigg|_{\hat N}
$$

Napěťový přenos se převede na stejný proudový přenos. Zachovají se i citlivosti.

*Zdroj:* `Pridruzena_Transformace.pdf` s. 2–11, 18–19. Maticový důkaz a číselný příklad jsou doplněné. Kapitola: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 5. Přidružená transformace: pravidla

> **Znění:** Přidružená transformace – pravidla a postup transformace obvodu z napěťového do proudového módu a naopak. Uveďte přehledně výsledky transformace známých obvodových prvků a bloků.

**Postup (napěťový → proudový mód):**

1. **Vstup:** zdroj $U_{in}$ nahradíme **zkratem**, proud zkratem je nový výstup $I_o$.
2. **Výstup:** do původního výstupu $U_o$ připojíme **zdroj proudu** $I_{in}$.
3. **Pasivní prvky** i topologii necháme beze změny.
4. **Aktivní prvky** nahradíme přidruženými podle tabulky a **prohodíme jim vstupní a výstupní svorky**.
5. Výsledek: $A_i = I_o/I_{in}$ má stejný tvar jako původní $A_u = U_o/U_{in}$.

| Původní prvek | Přidružený prvek |
|---|---|
| $U_{in}$ (nezávislý zdroj) | zkrat, jeho proud = $I_o$ |
| výstup naprázdno | zdroj proudu $I_{in}$ |
| R, L, C, ideální transformátor | beze změny |
| VCVS se ziskem $A$ | CCCS se ziskem $A$, prohozené brány |
| CCCS | VCVS, prohozené brány |
| CCVS, VCCS | stejný typ, prohozené brány |
| nulátor | norátor |
| norátor | nulátor |
| ideální OZ | ideální OZ s prohozeným vstupem a výstupem |
| skutečný OZ (konečné $A$) | proudový OZ (COA) |

**Naopak (proudový → napěťový mód):** postup je stejný, protože dvojí transpozice vrátí původní síť: $(\mathbf R^T)^T = \mathbf R$. Zdroj $I_{in}$ → výstup naprázdno $U_o$, výstupní zkrat → zdroj $U_{in}$, CCCS → VCVS.

**Nejjednodušší příklad:** článek RC.

![Přidružená dvojice RC](magistr/B2M31IASA/img/adj_rc.svg)

$\dfrac{U_o}{U_{in}} = \dfrac{1}{1+pRC} = \dfrac{I_o}{I_{in}}$ (dělič napětí → dělič proudu).

> [!important] Pozor
>
> Zachová se **přenos a citlivosti**, ne impedance. Přidružená síť není duální síť (R zůstává R, C zůstává C, zapojení se nemění).

*Zdroj:* `Pridruzena_Transformace.pdf` s. 12–17. Kapitola: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 6. Neinvertující zesilovač a jeho adjungovaná varianta

> **Znění:** Přidružená transformace – praktický příklad. Nakreslete schéma napěťového neinvertujícího zesilovače s OZ a jeho adjungované varianty v proudovém režimu. Uveďte základní vztah pro zesílení v napěťovém a proudovém režimu.

![Neinvertující zesilovač a jeho proudová varianta](magistr/B2M31IASA/img/adj_neinv.svg)

**Napěťový režim (vlevo).** Ideální OZ: $U_- = U_{in}$, do vstupu neteče proud, takže $U_{in} = U_o\dfrac{R_G}{R_G+R_F}$ a

$$
\boxed{A_u = \frac{U_o}{U_{in}} = 1+\frac{R_F}{R_G}}
$$

**Převod:** 1. $U_{in}$ → zkrat, měříme $I_o$. 2. Do bývalého výstupu připojíme $I_{in}$. 3. $R_F$, $R_G$ zůstanou. 4. OZ (VCVS) → proudový OZ (CCCS), jehož vstup je v místě původního výstupu a rozdílový výstup v místě původních vstupů.

**Proudový režim (vpravo).** Pro $A\to\infty$ je vstupní proud COA nulový a jeho vstup je virtuální zem:

1. celý $I_{in}$ teče přes $R_F$, uzel $R_F$–$R_G$ má napětí $U_x = -R_FI_{in}$,
2. přes $R_G$ přitéká ze země $R_FI_{in}/R_G$,
3. výstup COA musí z uzlu odebrat $I_{in}+\frac{R_F}{R_G}I_{in}$; stejný proud teče i druhou svorkou do zkratu:

$$
\boxed{A_i = \frac{I_o}{I_{in}} = 1+\frac{R_F}{R_G}}
$$

**S konečným $A$** platí v obou režimech totéž: $A_{u,i} = \dfrac{A}{1+\beta A}$, $\beta = \dfrac{R_G}{R_G+R_F}$.

| | Napěťový | Proudový |
|---|---|---|
| vstupní odpor | velký | malý (ideálně 0) |
| výstupní odpor | malý | velký (ideálně ∞) |

S nulorovým modelem je vidět pravidlo hned: nulátor na vstupu a norátor na výstupu si jen vymění místo.

*Zdroj:* `Pridruzena_Transformace.pdf` s. 20–21. Kapitola: [16](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F16-pridruzena-transformace.md).

## 7. Translineární princip

> **Znění:** Translineární princip a jeho teoretický základ. Uveďte stručný postup odvození a jeho základní formulaci. Uveďte, jaké jsou možnosti využití TL principu v analýze obvodů realizovaných bipolární, popřípadě CMOS technologií.

**Základ:** $I_C = I_Se^{U_{BE}/U_T}$, tedy $g_m = \dfrac{dI_C}{dU_{BE}} = \dfrac{I_C}{U_T}$. Transkonduktance je **lineární funkcí proudu**, odtud název.

![Translineární smyčky](magistr/B2M31IASA/img/tl_smycka.svg)

**Předpoklady:** uzavřená smyčka přechodů B–E, stejný počet přechodů po směru (CW) a proti směru (CCW) hodinových ručiček, stejná teplota, zanedbané bázové proudy a sériové odpory.

**Odvození:**

1. Kirchhoffův zákon ve smyčce: $\sum_{CW}U_{BE} = \sum_{CCW}U_{BE}$
2. $U_{BE} = U_T\ln\dfrac{I}{J_SA}$ ($J_S$ hustota saturačního proudu, $A$ plocha emitoru)
3. $U_T$ se zkrátí, součet logaritmů je logaritmus součinu, při stejném počtu přechodů se zkrátí i $J_S$:

$$
\boxed{\prod_{CW}\frac{I_i}{A_i} = \prod_{CCW}\frac{I_j}{A_j}}
$$

**Formulace:** v uzavřené smyčce se stejným počtem přechodů v obou směrech se **součin proudových hustot** po směru rovná součinu proti směru. Výsledek nezávisí na teplotě ani na $I_S$ a platí i pro velký signál.

**Využití v analýze:** napíšeme rovnici pro každou smyčku a uzlové rovnice proudů; řešíme algebraicky, bez exponenciál.

- **Bipolární:** násobičky a děličky, kvadrátor, odmocnina, převodník RMS, zesilovače s řízeným ziskem, zrcadla s řízeným poměrem. Základní proudové zrcadlo je nejjednodušší translineární obvod.
- **CMOS, slabá inverze:** závislost je také exponenciální ($I_D\propto e^{U_{GS}/nU_T}$), princip platí beze změny. Cena: malé proudy, malá rychlost, citlivost na $\Delta U_{T0}$.
- **CMOS, silná inverze:** kvadratická obdoba, součiny se změní na součty odmocnin:

$$
\sum_{CW}\sqrt{\frac{I}{W/L}} = \sum_{CCW}\sqrt{\frac{I}{W/L}}
$$

*Zdroj:* `TranslinearCircuits_EN.pdf` s. 1–18, `IAS-P2_CM_FB-TLNB1.pdf` s. 1–6; vztah pro silnou inverzi je doplněný. Kapitola: [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md).

## 8. Funkční blok na translineárním principu

> **Znění:** Základní principy funkčních bloků na bázi translineárního principu – vyberte si jednu násobičkovou nebo funkční buňku (Gilbertova buňka, kvadrátor) a napište TL rovnice platné pro její obvodovou analýzu.

**Volba A: kvadrátor (nejkratší odpověď)**

![Kvadrátor/dělička](magistr/B2M31IASA/img/tl_kvadrator.svg)

1. Smyčka T1–T2–T3–T4: $U_{BE1}+U_{BE2} = U_{BE3}+U_{BE4}$
2. TL rovnice (stejné plochy): $I_1I_2 = I_3I_4$
3. Proudy: $I_1 = I_2 = I_x$, $I_3 = I_u$, $I_4 = I_o$

$$
\boxed{I_o = \frac{I_x^2}{I_u}}
$$

Příklad: $I_x$ = 200 µA, $I_u$ = 100 µA → 400 µA. S různými proudy T1 a T2 je to násobička a dělička $I_o = I_xI_y/I_u$ (jednokvadrantová, proudy musí být kladné).

**Volba B: Gilbertova násobička (čtyřkvadrantová)**

![Gilbertova buňka](magistr/B2M31IASA/img/tl_gilbert.svg)

Vstup $x\in(-1;1)$ přichází přes diody T1, T2 s proudy $I_x(1\pm x)$, vstup $y$ řídí proudy párů $I_y(1\pm y)$.

1. Smyčka T1, T2 a levý pár: $I_{T1}I_{T4} = I_{T2}I_{T3}$. Pár tedy rozdělí proud ve stejném poměru $(1+x):(1-x)$ jako diody.
2. Levý pár: $I_{T3}-I_{T4} = x\,I_y(1+y)$
3. Pravý pár má prohozené báze: $I_{T5}-I_{T6} = -x\,I_y(1-y)$
4. Kolektory jsou spojené křížem, výstupní rozdíl:

$$
\boxed{I_A-I_B = xI_y(1+y)-xI_y(1-y) = 2\,xy\,I_y}
$$

Výsledek je součin se správným znaménkem ve všech čtyřech kvadrantech, nezávislý na teplotě. Bez vstupních diod by místo $x$ bylo $\tanh(U_x/2U_T)$ a obvod by sloužil jako směšovač.

**Skutečné chyby:** konečné β, nesouběh $U_{BE}$ (1 mV → 3,9 %), sériové odpory, Earlyho jev.

*Zdroj:* `TranslinearCircuits_EN.pdf`, `IAS-P2_CM_FB-TLNB1.pdf` s. 1–6, Toumazou kap. 2. Kapitola: [14](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F14-translinearni-princip.md).

## 9. Základní zrcadla, layout, násobný výstup, racionální poměr

> **Znění:** Bipolární a unipolární proudová zrcadla – základní zrcadlo. Nakreslete schéma a jednoduchý ideový náčrtek layoutu. Jak vypadají zrcadla s násobným výstupem a zrcadla s poměrem daným racionálním číslem?

| Bipolární | Unipolární |
|---|---|
| ![Základní bipolární zrcadlo](magistr/B2M31IASA/img/cm_zakladni.svg) | ![Základní MOS zrcadlo](magistr/B2M31IASA/img/cm_mos.svg) |
| $\dfrac{I_2}{I_1} = \dfrac{A_2}{A_1}\cdot\dfrac{1}{1+(1+A_2/A_1)/\beta}$ | $\dfrac{I_2}{I_1} = \dfrac{(W/L)_2}{(W/L)_1}$ |
| stejná plocha: $\dfrac{1}{1+2/\beta}$ | hradlem neteče proud, chyba od β není |
| $R_{in} = U_T/I_1$, $R_{out} = r_{CE}$ | $R_{in} = 1/g_m$ (asi 10× větší), $R_{out} = r_{ds}$ |

**Ideový náčrtek layoutu:**

![Náčrtek layoutu obou zrcadel](magistr/B2M31IASA/img/cm_layout.svg)

Zásady: stejné tranzistory vedle sebe, stejná orientace, společná báze (hradlo) a emitor (source), krátké spoje. Přesnost: bipolární 1–10 % (poměr ploch emitorů, rozptyl technologie), MOS 0,2–20 % ($\Delta U_{T0}$ 1–20 mV, rozměry kanálu).

**Násobný výstup a racionální poměr:**

![Zrcadlo s násobným výstupem a s poměrem 3:2](magistr/B2M31IASA/img/cm_nasobne.svg)

- **Násobný výstup:** další tranzistory se připojí na stejnou bázi (hradlo), kolektory zůstanou oddělené. U bipolárního teče ze vstupu $(n+1)$ bázových proudů: $\dfrac{I_i}{I_0} = \dfrac{1}{1+(n+1)/\beta}$. V layoutu řada stejných prvků se společným hradlem.
- **Racionální poměr** $p/q$: na vstup $q$ a na výstup $p$ **stejných jednotkových** tranzistorů paralelně. Příklad: $I_1 = \frac32I_0$ = 2 vstupní a 3 výstupní jednotky, $I_1 = \frac13I_0$ = 3 vstupní a 1 výstupní.
- **Libovolný poměr** různou plochou emitoru nebo šířkou $W$ (víceemitorový tranzistor) je menší, ale má **horší souběh**. Nikdy se nemění délka $L$.

*Zdroj:* `Current_Mirrors_EN.pdf` s. 3–10, 18–22, 25. Kapitoly: [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md), [25](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F25-layout-parovani.md).

## 10. Wilsonovo a kaskádní zrcadlo

> **Znění:** Pokročilá proudová zrcadla – Wilsonovo zrcadlo, kaskádní zrcadlo. Nakreslete obvodové schéma (vyberte si buď bipolární nebo unipolární verzi). U každého schématu vysvětlete, které parametry jsou vylepšené oproti základnímu zrcadlu.

**Wilsonovo zrcadlo**

![Wilsonovo zrcadlo](magistr/B2M31IASA/img/cm_wilson.svg)

$$
M = \frac{I_2}{I_1} = 1-\frac{2}{\beta^2+2\beta+2},\qquad R_{out}\approx\frac\beta2r_{CE}
$$

Zlepšeno proti základnímu:

- **chyba od konečného β**: ze $2/\beta$ na asi $2/\beta^2$ (β = 50: z 3,85 % na 0,077 %). Bázový proud T3 vyrovná bázové proudy T1 a T2.
- **výstupní odpor** $\beta/2$krát větší. Vzroste-li $I_2$, zrcadlo T2–T1 zvětší proud T1, ten ubere proud z báze T3 a $I_2$ klesne (záporná zpětná vazba).
- **vliv $U_{CB}$ (Earlyho jev)**: změnu výstupního napětí nese T3. T1 a T2 mají $U_{CE}$ jen o jedno $U_{BE}$ rozdílné; to odstraní čtvrtý tranzistor v diodovém zapojení.

**Kaskádní (kaskodové) zrcadlo**

![Kaskodové zrcadlo](magistr/B2M31IASA/img/cm_kaskoda.svg)

$$
M = \frac{1}{1+\frac4\beta+\frac2{\beta^2}},\qquad R_{out}\approx\frac\beta2r_{CE}\ (\text{bipolární}),\quad R_{out}\approx g_{m4}r_{ds4}r_{ds2}\ (\text{MOS})
$$

- **výstupní odpor** a nezávislost na výstupním napětí: T4 drží na T2 stálé $U_{CE}$, stejné jako na T1, takže se Earlyho jev téměř neuplatní.
- **chyba od β se nezlepší**, je dokonce asi dvojnásobná ($4/\beta$). U MOS odpadá, proto je kaskoda typická pro CMOS.

| | základní | Wilson | kaskoda |
|---|---|---|---|
| chyba od β | $2/\beta$ | $2/\beta^2$ | $4/\beta$ |
| $R_{out}$ | $r_{CE}$ | $\frac\beta2r_{CE}$ | $\frac\beta2r_{CE}$ |
| min. výstupní napětí | $U_{CE,sat}$ | $U_{BE}+U_{CE,sat}$ | $U_{BE}+U_{CE,sat}$ |

**Cena obou:** větší minimální napětí na výstupu i na vstupu ($2U_{BE}$), tedy horší využití nízkého napájení. MOS verze jsou přímé kopie bipolárních (T → M).

*Zdroj:* `Current_Mirrors_EN.pdf` s. 11–15, 23–25, `IAS-P2_CM_FB-PZ1.pdf` s. 1–4; vztah pro MOS kaskodu je doplněný. Kapitola: [13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md).

## 11. Operační sítě, nulorová dvojice, integrátor a derivátor

> **Znění:** Lineární funkční bloky s operačními zesilovači. Rozdělení operačních sítí. Vysvětlete pojmy ideální operační zesilovač a nulorová dvojice. Nakreslete schéma základní verze integrátoru a derivátoru, uveďte jejich ideální operátorové přenosy.

**Operační síť** = operační zesilovač ve zpětnovazebním obvodu. Dělí se na:

- **paralelní** (invertující) a **sériové** (neinvertující), podle připojení signálu na vstupu,
- s **napěťovým** nebo **proudovým výstupem**,
- **stejnosměrné** (přenos od 0 Hz do $f_{max}$) a **střídavé** (od $f_{min}$ do $f_{max}$),
- **lineární** a **nelineární**,
- **ideální** (s ideálním OZ) a **reálné** (se skutečnými statickými i dynamickými parametry).

**Ideální OZ:** $A\to\infty$, $R_{in}\to\infty$, $R_{out} = 0$, nekonečné pásmo, žádný offset ani šum. Při konečném výstupu a záporné zpětné vazbě je pak $u_d = 0$ a $i_{in} = 0$.

**Nulorová dvojice** přesně popisuje ideální OZ:

![Nulátor, norátor a model ideálního OZ](magistr/B2M31IASA/img/nulor.svg)

- **nulátor** na vstupu: $u_1 = 0$ a zároveň $i_1 = 0$ (dvě rovnice, „přeurčený“ prvek),
- **norátor** na výstupu: $u_2$ i $i_2$ libovolné (žádná rovnice, „nedourčený“ prvek), určí je okolní obvod.

Musí být vždy ve dvojici, aby počet rovnic souhlasil s počtem neznámých.

**Integrátor a derivátor:**

![Základní integrátor a derivátor](magistr/B2M31IASA/img/op_int_der.svg)

Obecně $G_I(p) = -\dfrac{Z_2(p)}{Z_1(p)}$ (virtuální zem, stejný proud oběma impedancemi):

| | Integrátor | Derivátor |
|---|---|---|
| přenos | $G_I(p) = -\dfrac{1}{pRC} = -\dfrac{1}{p\tau_i}$ | $G_I(p) = -pRC = -p\tau_d$ |
| časově | $u_o = u_o(0)-\dfrac{1}{RC}\displaystyle\int_0^tu_{in}\,dt$ | $u_o = -RC\dfrac{du_{in}}{dt}$ |
| modul | −20 dB/dek, fáze +90° | +20 dB/dek, fáze −90° |
| vstupní impedance | $R$ | $1/(pC)$ |
| praktický problém | integruje offset → saturace; reset nebo odpor paralelně k $C$ | šum a sklon ke kmitání; malý odpor do série s $C$ |

*Zdroj:* `IAS_operacni_site_prezentace_CZ.pdf` s. 2–12, `IAS-operacni_site.pdf`. Snímek 11 uvádí vstupní impedanci derivátoru jako $pC$, to je ale admitance. Kapitola: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 12. Reálná operační síť, Blackův vztah, operační rovnice

> **Znění:** Reálná lineární operační síť – zpětná vazba a operační rovnice. Uveďte, jaké jsou základní parametry makromodelu OZ. Napište Blackův vztah pro zpětnou vazbu a základní tvar operační rovnice. Vysvětlete obvodový význam složek operační rovnice.

**Makromodel OZ:**

![Makromodel reálného OZ](magistr/B2M31IASA/img/op_makro.svg)

| Parametr | Význam |
|---|---|
| $A(p)$ | rozdílové zesílení ($A_0$, dominantní pól $f_0$), zdroj $e_o = -Ae_d$ |
| $Z_d$, $Z_{cm}$ | rozdílová a souhlasná vstupní impedance |
| $Z_o$ | výstupní impedance |
| $u_r$ | rušivé napětí: offset $U_{os}$ a šum |
| $I_r^+$, $I_r^-$ | rušivé proudy: klidové vstupní proudy a šum |

**Blackův vztah:** $y = K\varepsilon$, $\varepsilon = x-\beta y$, tedy

$$
\boxed{K' = \frac{y}{x} = \frac{K}{1+\beta K}}\ \xrightarrow{\beta K\gg1}\ \frac1\beta
$$

$K$ je zisk přímé větve, $\beta$ přenos zpětné vazby, $\beta K$ smyčkový přenos.

**Operační rovnice** (superpozice všech zdrojů v lineární síti):

$$
\boxed{u_o = u_s\,G+u_{or}},\qquad G = \frac{G_\infty\,\beta A+G_0}{1+\beta A}\ \doteq\ G_I\,\frac{\beta A}{1+\beta A}
$$

**Význam složek:**

- $u_sG$: **signálová složka**, užitečný výstup,
- $G_I\approx G_\infty$: přenos **ideální** sítě ($A\to\infty$), určují ho jen vnější prvky,
- $\dfrac{\beta A}{1+\beta A}$: **korekční činitel**, vliv konečného zesílení (multiplikativní chyba $-\frac{1}{1+\beta A}$) a jeho poklesu s kmitočtem,
- $G_0$: **přímý průchod** signálu zpětnovazebním obvodem na výstup při $A\to0$; významný až na vysokých kmitočtech,
- $u_{or}$: **rušivá složka** od $u_r$, $I_r^\pm$ (aditivní chyba). Nezávisí na signálu, omezuje dynamiku zdola.

**Příklad (invertující zesilovač):** $\beta = \dfrac{R_1}{R_1+R_2}$, $G_I = -\dfrac{R_2}{R_1}$. Zisk signálu tedy není $1/\beta$, ale chybu a pásmo určuje $1/\beta$.

*Zdroj:* `IAS_operacni_site_prezentace_CZ.pdf` s. 13–16, `Zpetna_vazba_intro_CZ_new.pdf` s. 4–10. Kapitoly: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md), [9](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F09-zpetna-vazba-a-stabilita.md).

## 13. Chyby operačních sítí a odporové vyvážení

> **Znění:** Chyby reálných operačních sítí. Jaké je základní rozdělení chyb operačních sítí? Nakreslete a vysvětlete obvodové schéma pro odporové vyvážení invertujícího zesilovače s OZ.

| Chyba | Závisí na signálu | Příčina | Projev |
|---|---|---|---|
| **aditivní** | ne | offset $U_{os}$, vstupní proudy $I_b$, šum | posun a šum výstupu, omezí dynamiku **zdola** |
| **multiplikativní** | ano | $A\ne\infty$, konečné $Z_{in}$, $Z_{out}$, nepřesné odpory | chyba zisku $E = \frac{G}{G_I}-1\approx-\frac{1}{\beta A}$ |

Obě mají **statickou** složku (stejnosměrnou) a **dynamickou** (závislou na kmitočtu, čase). Multiplikativní pro $f\ll f_c$: amplitudová $E_A\approx-\frac12(f/f_c)^2$, fázová $\varphi\approx-f/f_c$. V časové oblasti: doba ustálení, rychlost přeběhu. Dále nelineární chyby (saturace, přeběh).

**Odporové vyvážení invertujícího zesilovače:**

![Odporové vyvážení](magistr/B2M31IASA/img/op_vyvazeni.svg)

Vstupní proudy bipolárního OZ tečou odpory a tvoří chybové napětí. Superpozicí při $U_{in} = 0$:

$$
U_{o,os} = U_{os}\left(1+\frac{R_2}{R_1}\right)+I_b^-R_2-I_b^+R_3\left(1+\frac{R_2}{R_1}\right)
$$

- $I_b^-$ teče jen přes $R_2$ (na $R_1$ je nulové napětí),
- $I_b^+$ vytvoří na $R_3$ úbytek, který se zesílí jako na neinvertujícím vstupu.

Proudové členy se vyruší pro

$$
R_3 = \frac{I_b^-}{I_b^+}\,(R_1\parallel R_2)\ \Rightarrow\ \text{obvykle}\ \boxed{R_3 = R_1\parallel R_2}
$$

**Slovně:** oba vstupy vidí do obvodu stejný odpor, stejné proudy vytvoří stejné úbytky a rozdíl je nula. Zbude rozdíl proudů $I_{os} = I_b^--I_b^+$:

$$
U_{o,os} = U_{os}\left(1+\frac{R_2}{R_1}\right)+I_{os}R_2
$$

**Příklad:** $R_1$ = 10 kΩ, $R_2$ = 100 kΩ, $I_b$ = 80 nA, $I_{os}$ = 20 nA: proudová složka klesne z 8 mV na 2 mV, $R_3$ = 9,1 kΩ. U unipolárních vstupů (pA) nemá vyvážení smysl, u CFOA nefunguje (proudy vstupů spolu nesouvisí).

*Zdroj:* `IAS_operacni_site_prezentace_CZ.pdf` s. 17–23, 30. Kapitola: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 14. Kmitočtově závislé zesílení OZ

> **Znění:** Model operačního zesilovače s kmitočtově závislým zesílením. Napište vztah pro operátorový tvar zesílení 1.řádu a vysvětlete jeho význam na asymptotické kmitočtové závislosti zesílení. Jaká přibližná relace platí pro zesílení a šířku pásma v operační síti?

$$
\boxed{A(p) = A_0\frac{\omega_0}{p+\omega_0} = \frac{A_0}{1+p/\omega_0} = \frac{A_0}{1+p\tau_0}},\qquad A(jf) = \frac{A_0}{1+jf/f_0}
$$

![Asymptotická charakteristika](magistr/B2M31IASA/img/oz_asymptoty.svg)

- $A_0$: stejnosměrné zesílení (vodorovná asymptota pro $f<f_0$),
- $f_0 = \frac{1}{2\pi\tau_0}$: **dominantní pól**, zlom charakteristiky. Skutečný modul je zde o 3 dB níž, fáze −45°,
- nad $f_0$: pokles **−20 dB/dekádu**, fáze jde k −90°, platí $|A|\approx f_T/f$,
- $f_T = A_0f_0$: **tranzitní kmitočet**, kde $|A| = 1$ (0 dB).

**Operační síť:** dosazením do $G = G_I\dfrac{\beta A}{1+\beta A}$ vznikne zase článek 1. řádu

$$
G(p)\approx\frac{G_I}{1+p/\omega_c},\qquad \boxed{f_c = f_0(1+\beta A_0)\approx\beta f_T}
$$

Graficky je $f_c$ průsečík $|A|$ s přímkou $1/\beta$. Pro neinvertující zapojení $G = 1/\beta$, takže

$$
\boxed{G\cdot f_c\approx f_T = \text{konst.}}
$$

**Součin zesílení a šířky pásma je stálý:** 10× větší zisk = 10× menší pásmo. Příklad: $f_T$ = 1 MHz, zisk +10 → 100 kHz.

U invertujícího zapojení je $1/\beta = 1+|G|$, pásmo je tedy menší: zisk −10 → 90,9 kHz, zisk −1 → polovina $f_T$.

*Zdroj:* `IAS_operacni_site_prezentace_CZ.pdf` s. 24–28. Kapitola: [11](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F11-operacni-site.md).

## 15. Proudový konvejor

> **Znění:** Proudový konvejor (CC): uveďte jaké rozlišujeme základní typy CC a napište k nim definiční vztahy včetně příslušných impedančních poměrů.

Trojbran se svorkami **Y** (vstup, řídicí napětí), **X** (vstup proudu, výstup napětí), **Z** (výstup proudu). Všechny proudy kladné dovnitř.

![Symbol a model CCII](magistr/B2M31IASA/img/ccii.svg)

$$
\begin{pmatrix}I_Y\\U_X\\I_Z\end{pmatrix} = \begin{pmatrix}0&\alpha&0\\1&0&0\\0&\pm1&0\end{pmatrix}\begin{pmatrix}U_Y\\I_X\\U_Z\end{pmatrix}
$$

Slovně: $U_X = U_Y$, $I_Y = \alpha I_X$, $I_Z = \pm I_X$.

| Typ | α | Vztahy | Impedance Y | Impedance X | Impedance Z |
|---|---|---|---|---|---|
| **CCI** (1968) | 1 | $U_X = U_Y$, $I_Y = I_X$, $I_Z = \pm I_X$ | malá (→ 0) | → 0 | → ∞ |
| **CCII** (1970) | 0 | $U_X = U_Y$, $I_Y = 0$, $I_Z = \pm I_X$ | → ∞ | → 0 | → ∞ |
| **CCIII** (1995) | −1 | $U_X = U_Y$, $I_Y = -I_X$, $I_Z = \pm I_X$ | malá (→ 0) | → 0 | → ∞ |

- Znaménko + označuje **CCII+**, − **CCII−**.
- CCI a CCIII mají na Y malou impedanci jen tehdy, když je malá i na X (proud se vnucuje). CCIII se hodí ke snímání proudu v plovoucí větvi.
- **CCII** je nejpoužívanější: sledovač napětí Y→X a sledovač proudu X→Z. Chová se jako ideální tranzistor (Y = báze, X = emitor, Z = kolektor).

**Skutečné hodnoty:** $R_X$ = 10–50 Ω, $Z_Y$ a $Z_Z$ stovky kΩ až MΩ paralelně s jednotkami pF, přenosy napětí a proudu o málo menší než 1 a kmitočtově závislé.

**Použití bez globální zpětné vazby:** zesilovač $R_2/R_1$, integrátor $1/(pCR)$, převodník U→I:

![Aplikace CCII+](magistr/B2M31IASA/img/ccii_aplikace.svg)

CCII+ a sledovač napětí = transimpedanční zesilovač (AD844).

*Zdroj:* `OTA_CCII.pdf` s. 27–38, `CM_FB-CCII.pdf` s. 1–5. Rok CCIII a slovní popis impedance Y u CCI a CCIII jsou doplněné. Kapitola: [18](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F18-proudove-konvejory-cdba-cdta-coa.md).

## 16. Transimpedanční zesilovač: koncepce a zesílení

> **Znění:** Transimpedanční zesilovače (CFOA, TIA): vysvětlete koncepci a proveďte náčrtek obvodového řešení, Zapište základní vztah pro zesílení.

**Koncepce:** zesilovač s **proudovou zpětnou vazbou**. Mezi vstupy je napěťový sledovač: +IN má velkou, −IN malou impedanci. Chybovou veličinou je **proud** $I_-$ tekoucí svorkou −IN. Zrcadla ho zkopírují do vysokoimpedančního uzlu A, kde na $Z_T$ vznikne napětí, které výstupní sledovač předá na výstup.

![Zjednodušené vnitřní zapojení](magistr/B2M31IASA/img/cfa_struktura.svg)

- **T1, T2:** vstupní tranzistory (diody nebo sledovače) s proudy $I_B$, posouvají napětí o $\pm U_{BE}$,
- **T3, T4:** komplementární emitorový sledovač, spojené emitory = −IN,
- **zrcadlo PNP a NPN:** přenesou rozdíl $I_{C3}-I_{C4} = I_-$ do uzlu A,
- **$R_T\parallel C_C$:** transimpedance, **sledovač** na výstupu.

$$
\boxed{U_o = Z_T\,I_-},\qquad Z_T = \frac{R_T}{1+j\omega R_TC_C}\ [\Omega]
$$

**Zesílení zpětnovazebního obvodu (neinvertující):**

![CFOA v neinvertujícím zapojení](magistr/B2M31IASA/img/cfa_neinv.svg)

1. uzel X: $I_x+\dfrac{U_o-U_x}{R_2} = \dfrac{U_x}{R_1}$
2. sledovač: $U_x = U_{in}-R_xI_x$
3. $I_x = U_o/Z_T$

$$
\boxed{\frac{U_o}{U_{in}} = \frac{1+\frac{R_2}{R_1}}{1+\dfrac{R_2+\left(1+\frac{R_2}{R_1}\right)R_x}{Z_T}}}\ \xrightarrow{Z_T\to\infty}\ 1+\frac{R_2}{R_1}
$$

Ideální zisk je stejný jako u běžného OZ. **Mezní kmitočet** ($G = 1+R_2/R_1$):

$$
\boxed{f_c = \frac{1}{2\pi(R_2+GR_x)C_C}}
$$

*Zdroj:* `TIA_ADS_1.0_present_cz.pdf` s. 2–4, 14–16. Kapitoly: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md), [8](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F08-zkouska-model-transimpedancniho-zesilovace.md).

## 17. Zpětná vazba s CFOA a s běžným OZ

> **Znění:** Zpětnovazební obvody s transimpedančními zesilovači. Vysvětlete, jaký je hlavní rozdíl oproti zpětnovazebním obvodům s běžnými OZ (zejména co se týče šířky pásma a zesílení).

**Hlavní rozdíl:** u běžného OZ (VFA) je chybovou veličinou **napětí** mezi vstupy, u CFOA **proud** do nízkoimpedanční svorky −IN.

Smyčkové přenosy:

$$
\text{VFA: }\beta A = \frac{A(p)}{G},\qquad \text{CFOA: }\beta A = \frac{Z_T(p)}{R_2+GR_x}
$$

U VFA je zisk $G$ přímo ve smyčkovém přenosu. U CFOA pro malé $GR_x$ rozhoduje jen **$R_2$**. Z toho plyne pásmo:

$$
\text{VFA: }f_c = \frac{f_T}{G},\qquad \text{CFOA: }f_c = \frac{1}{2\pi(R_2+GR_x)C_C}\approx\frac{1}{2\pi R_2C_C}
$$

![Pásmo v závislosti na zisku](magistr/B2M31IASA/img/cfa_sirka.png)

- **Malé a střední zisky** ($GR_x\ll R_2$): pásmo CFOA je **přibližně konstantní**. Zisk se nastaví $R_1$, pásmo $R_2$, nezávisle na sobě.
- **Velké zisky** ($GR_x\gg R_2$): $Gf_c = \frac{1}{2\pi R_xC_C}$ = konst., CFOA se chová jako běžný OZ.

**Příklad:** $C_C$ = 5 pF, $R_x$ = 50 Ω, $R_2$ = 1 kΩ. Pro $G$ = 2 je $f_c$ = 28,9 MHz, pro $G$ = 10 je 21,2 MHz. VFA by klesl pětkrát.

| | VFA | CFOA |
|---|---|---|
| ideální zisk | $1+R_2/R_1$ | stejný |
| vstup −IN | vysokoimpedanční; malá impedance vzniká až zpětnou vazbou | nízkoimpedanční z principu |
| pásmo | $f_T/G$ | určuje $R_2$ |
| rychlost přeběhu | $I_0/C_C$, jednotky až stovky V/µs | $10^2$–$10^3$ V/µs |
| volba $R_2$ | volná | **předepsaná**; malé $R_2$ → kmitání, i sledovač ho potřebuje |
| kondenzátor ve zpětné vazbě | ano (integrátor) | přímo ne |
| stejnosměrná přesnost, CMRR | lepší | horší |

Pozor na název: „proudová zpětná vazba“ se používá i pro snímání výstupního proudu v obecné teorii zpětné vazby; tady jde o proudovou chybovou veličinu na vstupu.

*Zdroj:* `TIA_ADS_1.0_present_cz.pdf` s. 12–17. Kapitola: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## 18. Modely TIA a rychlost přeběhu

> **Znění:** Modely transimpedančního zesilovače. Vysvětlete model ideálního TIA a nakreslete základní model pro časovou a kmitočtovou oblast. Vysvětlete důvod vysoké rychlosti přeběhu u TIA.

**Ideální TIA (ITIA):**

- $Z_T$ nekonečná a reálná na všech kmitočtech,
- $Z_{in+}\to\infty$, $Z_{in-} = 0$, $Z_{out} = 0$,
- žádné vnitřní rušivé zdroje.

**ITIA není totéž co ideální OZ:** má jeden vstup nízkoimpedanční a mezi vstupy sledovač napětí. Ideální OZ má oba vstupy vysokoimpedanční. Ideální zisk sítě ale vyjde stejný, protože zpětná vazba vynuluje $I_-$.

**Model pro kmitočtovou oblast:**

![Kmitočtový model](magistr/B2M31IASA/img/cfa_model.svg)

Zahrnuje $R_x$ (= $R_{INV}$), zesílení 1. řádu ($R_T\parallel C_C$), zisk výstupního sledovače $A_b$. Popisuje pásmo při malých i velkých ziscích. Neřeší offset, drift, limitaci a rychlost přeběhu.

$$
U_o = A_b\frac{R_T}{1+j\omega R_TC_C}\,I_-
$$

**Model pro časovou oblast:** proudový integrátor.

![Časový model](magistr/B2M31IASA/img/cfa_casovy.svg)

$$
\frac{du_A}{dt} = \frac{I_-(t)}{C_C},\qquad u_o = A_b\,u_A
$$

**Proč je rychlost přeběhu vysoká:** proud, který nabíjí $C_C$, **není omezený klidovým proudem** rozdílového stupně. Při skoku dodá T3 nebo T4 (třída AB) proud úměrný odchylce:

$$
I_-\approx\frac{G\,\Delta U_{in}}{R_2+GR_x}\ \Rightarrow\ \text{strmost}\ \frac{I_-}{C_C}\ \text{roste s velikostí skoku}
$$

Odezva je exponenciála bez přeběhu, v modelu $SR\to\infty$. Ve skutečnosti ji omezí zrcadla, proudy $I_B$ a parazitní kapacity (stovky až tisíce V/µs). U běžného OZ je $SR = I_0/C_C$ pevné, protože rozdílový stupeň nedá víc než $I_0$.

*Zdroj:* `TIA_ADS_1.0_present_cz.pdf` s. 5–8. Kapitola: [15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md).

## 19. Transkonduktanční zesilovač (OTA)

> **Znění:** Transkonduktanční zesilovače (OTA): vyjmenujte základní vlastnosti, nakreslete náčrtek modelu a obvodového řešení. Jak můžeme zlepšit linearitu OTA modifikací jeho diferenčního stupně?

$$
\boxed{I_o = g_m(U_+-U_-)}
$$

**Vlastnosti:** zdroj proudu řízený napětím; velká vstupní i **výstupní** impedance; $g_m$ **se ladí klidovým proudem**; $A_0 = g_mr_o$ = $10^2$–$10^4$; pracuje většinou **bez zpětné vazby**, proto má dobré kmitočtové vlastnosti (omezuje je hlavně kapacita na výstupu); vhodný pro malé napětí a příkon. Hlavní slabina: linearita jen pro malý vstup.

![Symbol a model OTA](magistr/B2M31IASA/img/ota_model.svg)

![Jednoduché obvodové řešení OTA](magistr/B2M31IASA/img/ota_obvod.svg)

Rozdílový pár M1, M2 převede napětí na rozdíl proudů, zrcadlo M3, M4 ho odečte na výstupu: $I_o = I_1-I_2$.

**Nelinearita:**

- bipolární pár: $I_o = I_0\tanh\dfrac{U_{in}}{2U_T}$, $g_m = \dfrac{I_0}{2U_T}$; lineární jen do několika mV,
- MOS pár: $I_o = \sqrt{2I_0K}\,U_{in}\sqrt{1-\dfrac{K U_{in}^2}{2I_0}}$ pro $|U_{in}|\le\sqrt{I_0/K}$, $K = \dfrac{\mu C_{ox}}{2(1+\delta)}\dfrac WL$.

**Zlepšení linearity úpravou rozdílového stupně:**

![Degenerace a křížové páry](magistr/B2M31IASA/img/ota_linearizace.svg)

| Metoda | Princip | Cena |
|---|---|---|
| **degenerační odpory** v emitorech/sourcech | místní zpětná vazba, $g_m' = \dfrac{g_m}{1+g_mR}$, rozsah vzroste asi o $I_0R$ | menší $g_m$, víc šumu, hůř se ladí |
| **křížově vázané páry** | proudy dvou různých párů se odečtou tak, že se zruší 3. harmonická: $\left[\frac{(W/L)_1}{(W/L)_2}\right]^{3/2} = \left(\frac{I_{01}}{I_{02}}\right)^{1/2}$ | odečte se i část $g_m$, větší spotřeba |
| **adaptivní napájení** | klidový proud roste s $U_{in}^2$: $I_0 = I_{DC}+k'U_{in}^2$, pro $k' = K/2$ je $I_o = \sqrt{2KI_{DC}}\,U_{in}$ přesně lineární | složitější, citlivé na souběh a pohyblivost |

*Zdroj:* `OTA_CCII.pdf` s. 2–4, 13–26, `IAS-OTA.pdf` s. 1–6. Kapitola: [17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md).

## 20. Základní bloky s OTA

> **Znění:** Základní lineární funkční bloky s transkonduktančními zesilovači (OTA). Nakreslete schéma zesilovače napětí a proudu, sumátoru a integrátoru s OTA. Vysvětlete, jaké mají tato zapojení výhody a nevýhody v praktických aplikacích.

![Zesilovač napětí a proudu, sumátor, integrátor](magistr/B2M31IASA/img/ota_bloky.svg)

| Blok | Odvození | Přenos |
|---|---|---|
| a) zesilovač napětí | $I_o = g_mU_{in}$ teče do $R$ | $\dfrac{U_o}{U_{in}} = g_mR$ |
| b) zesilovač proudu | $U_R = RI_{in}$, $I_o = g_mU_R$ | $\dfrac{I_o}{I_{in}} = g_mR$ |
| c) sumátor | $g_{m1}U_1+g_{m2}U_2 = g_mU_o$ | $U_o = \dfrac{g_{m1}U_1+g_{m2}U_2}{g_m}$ |
| d) integrátor | $g_mU_{in} = pCU_o$ | $\dfrac{U_o}{U_{in}} = \dfrac{g_m}{pC}$ |

V sumátoru nahrazuje zatěžovací odpor OTA s výstupem spojeným se vstupem „−“ ($R = 1/g_m$). Proudy se sčítají prostým spojením výstupů. Připojením takového OTA k integrátoru vznikne ztrátový integrátor $\dfrac{g_{m1}}{pC+g_{m2}}$.

**Výhody:**

- **elektronické ladění** zisku i časové konstanty proudem ($g_m$),
- **bez zpětné vazby**: velké pásmo, žádný problém se stabilitou smyčky,
- **bez odporů** (jen OTA a C), kondenzátor je uzemněný → snadná integrace,
- se zátěží OTA závisí zisk jen na poměru $g_{m1}/g_{m2}$, teplota se vyruší,
- nízké napájení a příkon.

**Nevýhody:**

- **omezená linearita**, malý vstupní rozsah (mV u bipolárních, stovky mV u MOS),
- $g_m$ závisí na **teplotě a technologii** (desítky procent) → filtry potřebují automatické doladění,
- velký výstupní odpor: zisk **závisí na zátěži**, pro další stupeň s malou vstupní impedancí je nutný oddělovací stupeň,
- konečné $r_o$ a parazitní kapacity: integrátor je ztrátový pod $1/(2\pi r_oC)$,
- horší šum a stejnosměrná přesnost než síť s OZ.

*Zdroj:* `OTA_CCII.pdf` s. 5–8, 10–14, `IAS-OTA.pdf`. Kapitola: [17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md).
