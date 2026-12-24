# 12 – Typické ústní otázky s odpovědí (AI)

> [!warning] Cvičné otázky (AI)
>
> Otázky jsou odhad podle náplně předmětu, ne seznam od zkoušejících. Odpověz nejdřív nahlas a s tužkou, potom porovnej. Ústní navazuje na písemku: připrav si hlavně vysvětlení toho, co ti v testu nevyšlo.

**Jak číst odpovědi:** rychlá odpověď je to, co řekneš hned, vysvětlení je rozbor pro doplňující dotaz. Zdroj „06 s. 4“ znamená přednášku 06, stranu 4.

## Postup návrhu a ASIC (přednášky 01, 02)

### Projdi kroky návrhu analogového IO.

> **⚡ Rychlá odpověď**
>
> Specifikace → zapojení a simulace → layout → DRC a LVS → extrakce parazit → post-layout simulace → GDSII → test. U každého řekni, proč se dá vrátit zpět.

**📝 Vysvětlení**

- Vracím se vždy tam, kde chyba vznikla: špatná PM po extrakci znamená úpravu layoutu nebo zapojení, chyba LVS opravu spojů.
- Layout má tři části: floorplanning, umístění, propojení.
- Post-layout simulace se porovnává se **stejnou tabulkou** specifikace jako simulace schématu.
- Čím později se chyba najde, tím je dražší. Po GDSII se platí nové masky.

*Zdroj: 02 s. 6, [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Proč se analogový návrh nedá automatizovat jako číslicový?

> **⚡ Rychlá odpověď**
>
> Hodně protichůdných kritérií, spojité veličiny, citlivost na parazity a shodu, silná závislost na technologii.

**📝 Vysvětlení**

- Číslicový signál má dvě úrovně a šumovou imunitu, proto stačí popis v HDL a syntéza.
- V analogu se vyměňuje zisk za šířku pásma, šum za plochu a rozkmit za přesnost. Neexistuje jedno číslo, které by šlo optimalizovat.
- Do nové technologie se číslicový blok přeloží znovu, analogový se musí navrhnout znovu.

*Zdroj: 02 s. 2–5, [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Které typy ASIC znáš a kdy který zvolíš?

> **⚡ Rychlá odpověď**
>
> - **Plně zákaznický:** analog, obří série
> - **Standardní buňky:** velké série
> - **Hradlové pole:** střední série, vyrábí se jen kovy
> - **FPGA:** malé série, prototyp
>
> Rozhoduje poměr fixních nákladů a ceny kusu: $n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}$.

**📝 Vysvětlení**

- Rozdíl je v tom, **kolik masek se vyrábí pro mě**: všechny (plně zákaznický i standardní buňky), jen kovy (hradlové pole), žádná (FPGA).
- Ve stejném pořadí klesá čas a cena návrhu, ale zhoršuje se využití plochy a rychlost.
- FPGA má programovatelné spoje s větším R a C, proto je pomalejší a má větší spotřebu.

*Zdroj: 02 s. 30–73, [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

### Rozdíl PLA, PAL, PROM?

> **⚡ Rychlá odpověď**
>
> Která matice je programovatelná: **PLA** obě; **PAL** jen AND; **PROM** jen OR.

**📝 Vysvětlení**

Základ je vždy součet součinů, tedy matice AND a za ní matice OR. PROM má v AND pevný úplný dekodér (všechny kombinace vstupů) a programuje se, které se sečtou. PAL má pevné OR, takže každý výstup má daný počet součinů.

*Zdroj: 02 s. 53–72, [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

### Proč má EEPROM dva tranzistory na bit?

> **⚡ Rychlá odpověď**
>
> Prahové napětí po tunelování se špatně hlídá, buňku proto odděluje výběrový tranzistor.

**📝 Vysvětlení**

- Bit je náboj na plovoucím hradle, který posune $V_T$. Elektrony přidané na hradlo práh zvednou, odebrané ho sníží.
- Při mazání tunelováním se může odebrat moc náboje. Tranzistor pak vede i nevybraný a zkazil by čtení celého sloupce.
- EPROM stačí jeden tranzistor, maže se ale celá UV zářením.

*Zdroj: 02 s. 53–72, [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md); přemazání buňky je mimo podklady.*

### Co přináší SOI?

> **⚡ Rychlá odpověď**
>
> Menší parazitní kapacity a body effect, nižší napájení, žádný latch-up.

**📝 Vysvětlení**

Tranzistor leží na izolantu. Zmizí velká kapacita přechodu do substrátu, zmenší se svod a nevznikne parazitní tyristor PNPN. Přednáška uvádí výkon o 25–35 % vyšší, provoz až do 250 °C a odolnost proti záření.

*Zdroj: 01 s. 58, [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

### K čemu je OPC a PSM?

> **⚡ Rychlá odpověď**
>
> Zlepšují rozlišení litografie: **OPC** předkreslí masku, **PSM** využije interferenci s opačnou fází.

**📝 Vysvětlení**

- Tvary jsou menší než vlnová délka světla, takže difrakce zakulatí rohy a zkrátí konce čar. OPC to na masce dopředu vykompenzuje (od 130 nm).
- U PSM mají sousední otvory fázi 0° a 180° a světlo se mezi nimi vyruší (od 90 nm).
- Další krok je EUV s vlnovou délkou 13,5 nm.

*Zdroj: 01 s. 55, [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

## Zesilovací stupně (přednáška 03)

### Proč aktivní zátěž?

> **⚡ Rychlá odpověď**
>
> Velký odpor při malém úbytku; 1 MΩ při 100 µA by jinak potřeboval 100 V.

**📝 Vysvětlení**

Tranzistor v saturaci má dynamický odpor $r_{ds}=\frac{1}{\lambda I_D}$, ale stejnosměrně mu stačí $V_{DSAT}$. Zisk stupně CS je pak $-\frac{g_{m1}}{g_{ds1}+g_{ds2}}$. Cena: rozkmit je omezený z obou stran a zisk s proudem klesá jako $1/\sqrt I$.

*Zdroj: 03 s. 33, [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

### Proč má sledovač zisk pod 1?

> **⚡ Rychlá odpověď**
>
> Hlavně kvůli body efektu:
> $$A_V=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds}}<1$$

**📝 Vysvětlení**

- Výstup je na source, bulk na zemi. Když výstup stoupne, stoupne $V_{SB}$, tím i práh, a tranzistor se přivírá.
- $g_{s1}$ je 5–10 % $g_{m1}$, $g_{ds}$ ještě asi desetkrát menší.
- S $g_{s1}=0{,}1g_{m1}$ vyjde zisk asi 0,9. Pomůže spojit bulk se source v oddělené jámě (*mimo podklady*).

*Zdroj: 03 s. 32–43, [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

### K čemu je stupeň se společným gatem?

> **⚡ Rychlá odpověď**
>
> Malý vstupní odpor $\approx1/g_m$: zakončení vedení, proudový vstup, kaskoda.

**📝 Vysvětlení**

Signál vstupuje do source, výstup je na drainu, zisk je kladný. **Chyták:** vstupní odpor závisí na zátěži, $r_{in}\approx\frac{1}{g_m+g_s}\left(1+\frac{R_L}{r_{ds}}\right)$. S aktivní zátěží $R_L\approx r_{ds}$ je dvojnásobný, asi $2/g_m$.

*Zdroj: 03 s. 32–43, [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

## MOSFET a gm/ID

### Proč se navrhuje přes gm/ID a ne přes $V_{OV}$?

> **⚡ Rychlá odpověď**
>
> Kvadratický zákon platí jen v silné inverzi. $g_m/I_D$ je spojité přes všechny oblasti, bere se ze simulace a přímo vstupuje do zisku.

**📝 Vysvětlení**

- Zisk se rozpadne na dva činitele: $\lvert A_V\rvert=\frac{g_m}{I_D}\cdot I_Dr_{out}$. První volí IC, druhý délka L.
- Postup: $I_D$ z rozpočtu, IC podle funkce, L podle zisku, potom $W=\frac{I_DL}{I_\square IC}$.
- Přednášky počítají kvadratickým zákonem ($g_m=\sqrt{2K'SI_D}$), metoda gm/ID je ze cvičení. Umět oboje.

*Zdroj: cvičení 003 s. 8–24, [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).*

### Jaké je maximum $g_m/I_D$ a proč?

> **⚡ Rychlá odpověď**
>
> $\frac{1}{nU_T}$, u HV NMOS asi 28 V⁻¹, dosažené ve slabé inverzi. BJT má $\frac{1}{U_T}\approx38{,}7$ V⁻¹.

**📝 Vysvětlení**

Ve slabé inverzi je proud exponenciální jako u BJT, ale hradlo ovládá povrchový potenciál jen z části ($1/n$), protože tvoří kapacitní dělič s ochuzenou vrstvou. Proto $g_m=\frac{I_D}{nU_T}$. V silné inverzi už jen $\frac{g_m}{I_D}=\frac{2}{V_{OV}}$, tedy 6–10 V⁻¹.

*Zdroj: cvičení 004 s. 2–7, [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).*

### Závisí vlastní zisk na proudu?

> **⚡ Rychlá odpověď**
>
> Při stálém IC a L ne: $A_i=\frac{g_m}{I_D}V_A$. Při stálém W/L s proudem klesá, protože roste IC.

**📝 Vysvětlení**

$A_i=g_mr_o$ a $r_o=V_A/I_D$. Při stálém IC je $g_m\propto I_D$ a proud se vykrátí. Při stálém W/L v silné inverzi je $g_m\propto\sqrt{I_D}$, takže zisk klesá jako $1/\sqrt{I_D}$. Větší zisk dá delší L, protože $V_A\propto L$.

*Zdroj: [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md), tabulka malosignálových parametrů.*

### Rozdíl mezi saturací a silnou inverzí?

> **⚡ Rychlá odpověď**
>
> **Saturace** se týká napětí: $V_{DS}>V_{DSAT}$. **Silná inverze** se týká proudové hustoty: IC > 10.

**📝 Vysvětlení**

Jsou to dvě nezávislé věci. Tranzistor diferenčního páru pracuje ve **slabé inverzi a zároveň v saturaci**. Ve slabé inverzi je $V_{DSAT}\approx4U_T\approx100$ mV, v silné zhruba $V_{OV}$, tedy 200–300 mV.

*Zdroj: cvičení 004 s. 2–7, [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).*

## Proudová zrcadla

### Proč zrcadlo v silné inverzi a pár ve slabé?

> **⚡ Rychlá odpověď**
>
> Chyba proudu zrcadla je $\frac{g_m}{I_D}\Delta V_{TH}$, chci $g_m/I_D$ **malé**. Vstupní offset páru z proudové chyby je $\frac{\Delta I/I}{g_m/I_D}$, chci $g_m/I_D$ **velké**.

**📝 Vysvětlení**

- Zrcadlo má na vstupu stejné $V_{GS}$ a vadí mu rozdíl proudů. Příklad: 1 mV při 25 V⁻¹ dá 2,5 %, při 8 V⁻¹ jen 0,8 %.
- U páru se chyba přepočítává na vstupní napětí. Navíc velké $g_m/I_D$ dá největší zisk na proud.
- Cena silné inverze: větší $V_{DSAT}$, tedy menší napěťová rezerva.

*Zdroj: 06 s. 36–39, [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Proč poměr nedělat délkou L?

> **⚡ Rychlá odpověď**
>
> Efektivní L se liší o konstantu a $V_{TH}$ závisí na L, takže poměr nesedí. Stejné jednotky se zkreslí stejně.

**📝 Vysvětlení**

Skutečný rozměr je $L-\Delta L$. Pro L = 1 a 2 µm a $\Delta L$ = 0,1 µm vyjde poměr $1{,}9/0{,}9=2{,}11$ místo 2. Pět stejných jednotek proti jedné má poměr přesně 5, protože se $\Delta W$ i $\Delta L$ vykrátí.

*Zdroj: `Current_Mirrors_EN.pdf` s. 22, [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).*

### Co se stane, když $V_{OUT}$ zrcadla klesne pod minimum?

> **⚡ Rychlá odpověď**
>
> Kaskoda nebo výstupní tranzistor přejde do triody, $R_{out}$ se zhroutí a proud klesá.

**📝 Vysvětlení**

Minimum jednoduchého zrcadla je $V_{DSAT}=\sqrt{\frac{2I_D}{K'S}}$, kaskody $V_T+2V_{ON}$. U kaskody nejdřív vypadne horní tranzistor. Zrcadlo se pak chová jako jednoduché, a teprve při dalším poklesu proud výrazně spadne.

*Zdroj: 03 s. 13–14 a 20–31, [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).*

### Porovnej jednoduché, kaskódové a Wilsonovo zrcadlo.

> **⚡ Rychlá odpověď**
>
> | Zrcadlo | $r_{out}$ | $V_{OUT,min}$ |
> |---|---|---|
> | jednoduché | $r_{ds}$ | $V_{ON}$ |
> | kaskódové | $g_mr_{ds}^2$ | $V_T+2V_{ON}$ |
> | Wilsonovo | řádově totéž, asi polovina | $V_T+2V_{ON}$ (tabulka přednášky píše $2V_{ON}$) |

**📝 Vysvětlení**

- Kaskoda drží na dolním tranzistoru stálé $V_{DS}$, proto má malou chybu z $\lambda$.
- Wilson dosahuje velkého odporu zápornou zpětnou vazbou: dioda M2 snímá výstupní proud a řídí M1.
- Na zdroji výstupního tranzistoru Wilsona leží celé $V_{GS2}=V_T+V_{ON}$, proto ze zapojení plyne $V_T+2V_{ON}$. U zkoušky ukaž odvození a zmiň i hodnotu z tabulky.

*Zdroj: 03 s. 20–31, [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).*

### Co se stane s proudem reference z odporu, když VDD vzroste o 10 %?

> **⚡ Rychlá odpověď**
>
> Vzroste taky asi o 10 % (citlivost ≈ 1), proto se dělá bandgap.

**📝 Vysvětlení**

$I_{REF}=\frac{V_{DD}-V_{GS}}{R}$. Protože se $V_{GS}$ skoro nemění, je skutečná citlivost dokonce $\frac{V_{DD}}{V_{DD}-V_{GS}}$, tedy o něco **větší** než 1. Pro 2,5 V a $V_{GS}$ = 0,7 V vyjde asi 14 %. K tomu se přidá rozptyl odporu ±20 %.

*Zdroj: 03 s. 8, [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md); číselný příklad je vlastní.*

### Jak vznikne poměr 1 : 0,5?

> **⚡ Rychlá odpověď**
>
> Dva stejné tranzistory v sérii se společným hradlem se chovají jako jeden s délkou 2L.

**📝 Vysvětlení**

Dolní tranzistor je v triodě, horní v saturaci a dohromady mají $W/(2L)$, tedy poloviční proud. Zůstávají přitom stejné jednotky, takže shoda je dobrá. Druhá možnost: dvě jednotky v referenci a jedna na výstupu, ta ale stojí dvojnásobný proud reference.

*Zdroj: [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md), část Poměry a násobitel m.*

## Diferenční pár a OZ

### Odkud se bere plný zisk $g_mr_{out}$ u jednoduchého výstupu?

> **⚡ Rychlá odpověď**
>
> Zrcadlo převrátí proud druhé větve a přičte ho; bez něj by byl zisk poloviční.

**📝 Vysvětlení**

Při vstupu $\pm\frac{v_{id}}{2}$ je společný zdroj střídavá zem. M2 dá do výstupu $g_m\frac{v_{id}}2$ a M1 přes M3/M4 stejný proud ve stejném smyslu. Součet $g_mv_{id}$ teče do $r_{ds2}\parallel r_{ds4}$:

$$
A_v=g_{m1}(r_{ds2}\parallel r_{ds4})=\frac{2g_{m1}}{I_5(\lambda_2+\lambda_4)}
$$

*Zdroj: 04 s. 11–13, 05 s. 26, [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Co omezuje ICMR?

> **⚡ Rychlá odpověď**
>
> Dole $V_{DSAT}$ zdroje a $V_{GS}$ páru, nahoře $V_{GS}$ zátěže a saturace páru.

**📝 Vysvětlení**

$$
V_{in(min)}=V_{SS}+V_{DS5(sat)}+V_{GS1},\qquad V_{in(max)}=V_{DD}-\lvert V_{GS3}\rvert+V_{T1}
$$

Do meze dosazuji nejhorší prahy: dole $V_{T1max}$, nahoře $\lvert V_{T3}\rvert_{max}$ a $V_{T1min}$. NMOS pár proto nezpracuje signál u země, PMOS pár u VDD.

*Zdroj: 05 s. 27, [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Odvoď CMRR.

> **⚡ Rychlá odpověď**
>
> Pro souhlasný signál má každá polovina ve zdroji $2R_{ss}$, zisk je $\frac{Rg_m}{1+2g_mR_{ss}}$. Diferenční zisk je $Rg_m$ a poměr dá
> $$CMRR\approx2g_mR_{ss}$$

**📝 Vysvětlení**

- Zdroj $R_{ss}$ nese proud obou polovin, proto ho každá vidí jako dvojnásobný.
- Diferenční signál společným zdrojem nehýbe, $R_{ss}$ se tam neuplatní.
- Zlepší ho větší odpor zdroje (delší L, kaskoda) a symetrie. Na vyšších kmitočtech klesá, protože zdroj přemostí parazitní kapacita.

*Zdroj: 04 s. 4–10, [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Proč je pětitranzistorový OTA stabilní bez kompenzace?

> **⚡ Rychlá odpověď**
>
> Má jediný uzel s velkou impedancí; dominantní pól dělá $C_L$.

**📝 Vysvětlení**

Dominantní pól je $\frac{1}{r_{out}C_L}$ a jednotkový zisk leží na $\omega_T=\frac{g_m}{C_L}$. Zrcadlový pól $\frac{g_{m3}}{2C_{gs3}}$ je mnohem výš, protože dioda M3 má malý odpor $1/g_{m3}$. Větší $C_L$ tedy stabilitu zlepší.

*Zdroj: 04 s. 13–17, [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Kdy potřebuji CMFB?

> **⚡ Rychlá odpověď**
>
> U plně diferenčního výstupu se zátěží z proudových zdrojů, jehož souhlasná úroveň není ničím určená.

**📝 Vysvětlení**

Horní a dolní proudové zdroje se nikdy přesně neshodnou. Rozdíl teče do velkého $r_{out}$ a oba výstupy odplavou k napájení. CMFB změří průměr výstupů, porovná ho s referencí a doladí proud zátěže. Diodová nebo zrcadlová zátěž si úroveň nastaví sama.

*Zdroj: 04 s. 12, 06 s. 30–41, [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Proč se 2. stupeň s malým $R_L$ nedá zachránit délkou L?

> **⚡ Rychlá odpověď**
>
> $r_{out}\approx R_L$. Pomůže větší $g_m$ (proud) nebo výstupní sledovač.

**📝 Vysvětlení**

$A_{v2}=g_{m6}(r_{ds6}\parallel r_{ds7}\parallel R_L)$ a nejmenší odpor rozhoduje. Ve cvičení s $R_L$ = 100 kΩ měl 2. stupeň zisk jen 2,3 (7,3 dB), ačkoli samotné tranzistory by daly mnohem víc.

*Zdroj: domácí úkol hw05, [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Jak vznikne systematický offset?

> **⚡ Rychlá odpověď**
>
> $V_{GS}$ 2. stupně neodpovídá napětí na diodě zátěže. Řeší se stejnou proudovou hustotou M6 a M3/M4:
> $$\frac{S_6}{S_4}=2\,\frac{S_7}{S_5}$$

**📝 Vysvětlení**

V klidu má být $V_{SG6}=V_{SG4}$. Pak je $I_6=\frac{S_6}{S_4}\cdot\frac{I_5}{2}$ a zároveň $I_7=\frac{S_7}{S_5}I_5$. Z rovnosti $I_6=I_7$ plyne podmínka. Když neplatí, výstup bez zpětné vazby se přilepí k napájení. Vzniká i bez mismatche, na rozdíl od náhodného offsetu.

*Zdroj: 05 s. 25, [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Kde je na OZ neinvertující vstup?

> **⚡ Rychlá odpověď**
>
> Na straně páru, která vede přímo do STAGE1 (dvě inverze za sebou). V číslování přednášky je to **M2**.

**📝 Vysvětlení**

Hradlo M2 nahoru → výstup 1. stupně klesne → PMOS M6 se otevře víc → výstup stoupne. **Pozor:** u samotného OTA bez druhého stupně je to naopak, neinvertující je strana diody (M1).

*Zdroj: 05 s. 25–27, [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Který požadavek určuje který tranzistor?

> **⚡ Rychlá odpověď**
>
> - SR → $I_5$
> - GB → M1, M2
> - max. ICMR → M3, M4
> - min. ICMR → M5
> - PM a max. výstup → M6
> - min. výstup → M7

**📝 Vysvětlení**

- $I_5=SR\cdot C_C$ a $g_{m1}=GB\cdot C_C$, odtud $S_1=\frac{g_{m1}^2}{K_1'I_5}$. GB dosazuj v rad/s.
- $C_C>0{,}22C_L$ a $g_{m6}=10g_{m1}$ zajistí PM 60°.
- $S_6=S_4\frac{g_{m6}}{g_{m4}}$ a $S_7=\frac{I_6}{I_5}S_5$ drží nulový systematický offset.

*Zdroj: 02 s. 7, 06 s. 4–8, [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Jak zvětšíš zisk, aniž bys přidal stupeň?

> **⚡ Rychlá odpověď**
>
> Menší $I_5$ a $I_6$, větší $S_{1}$ a $S_6$, delší L, kaskody.

**📝 Vysvětlení**

$$
A_v=\frac{2g_{m2}g_{m6}}{I_5(\lambda_2+\lambda_4)\,I_6(\lambda_6+\lambda_7)}
$$

Při pevných rozměrech je $g_m\propto\sqrt I$, takže $A_v\propto I^{-1}$. Menší proud ale sníží GB ($\propto\sqrt I$) i SR ($\propto I$). Delší L zmenší $\lambda$, přidá však kapacity. Kaskoda ubere rozkmit.

*Zdroj: 06 s. 16–17 a 30–35, [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

## Kompenzace

### Vysvětli rozštěpení pólů.

> **⚡ Rychlá odpověď**
>
> $C_C$ se Millerovým jevem zvětší v uzlu 1. stupně (pól dolů) a na vysokých kmitočtech propojí drain a hradlo M6, takže výstup vidí odpor $1/g_{m6}$ (pól nahoru):
> $$p_1\approx-\frac{1}{g_{m6}R_IR_{II}C_C},\qquad p_2\approx-\frac{g_{m6}}{C_L}$$

**📝 Vysvětlení**

- Bez kompenzace mají oba uzly velký odpor, póly leží blízko sebe a PM ≈ 0.
- V uzlu I se $C_C$ jeví jako $C_C(1+g_{m6}R_{II})$.
- Po rozštěpení je do průchodu nulou jen jeden pól a $GB=A_v\lvert p_1\rvert=\frac{g_{m1}}{C_C}$.

*Zdroj: 05 s. 15–22, [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Proč vadí nula v pravé polorovině?

> **⚡ Rychlá odpověď**
>
> Zvedá modul a ubírá fázi, tedy posune průchod nulou dál a zmenší PM. Leží na $z_1=+\frac{g_{m6}}{C_C}$.

**📝 Vysvětlení**

Vzniká přímou cestou signálu přes $C_C$ dopředu, která jde proti invertujícímu M6. Na kmitočtu nuly se oba proudy vyrovnají. Obrana podle přednášky: $g_{m6}=10g_{m1}$, nula je pak desetkrát nad GB a ubere jen 5,7°. Běžně se přidá i odpor $R_Z=1/g_{m6}$ v sérii s $C_C$ (*mimo podklady*).

*Zdroj: 05 s. 20–24, [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Co udělá větší $C_L$ s jednostupňovým a dvoustupňovým OZ?

> **⚡ Rychlá odpověď**
>
> - **Jednostupňový:** na $C_L$ je dominantní pól; PM roste, GBW klesá.
> - **Dvoustupňový:** klesne $p_2$; PM klesá.

**📝 Vysvětlení**

U jednostupňového je $GB=\frac{g_{m1}}{C_L}$, takže se průchod nulou vzdálí od vedlejších pólů. U dvoustupňového je $GB=\frac{g_{m1}}{C_C}$ a na $C_L$ skoro nezávisí, ale $p_2=-\frac{g_{m6}}{C_L}$ se k němu přiblíží. Oprava: větší $C_C$ nebo $g_{m6}$.

*Zdroj: 04 s. 13–17, 05 s. 20–22, [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Proč ne prostě větší $C_C$?

> **⚡ Rychlá odpověď**
>
> Klesne GBW i SR a roste plocha.

**📝 Vysvětlení**

$GB=\frac{g_{m1}}{C_C}$ a $SR=\frac{I_5}{C_C}$. Abych je udržel, musím zvětšit $g_{m1}$ i $I_5$, tedy spotřebu. Proto volím $C_C$ těsně nad mezí $0{,}22C_L$ s rezervou na parazity.

*Zdroj: 06 s. 4–8, [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

## Bandgap (cvičení)

### Proč vyjde vždy asi 1,2 V?

> **⚡ Rychlá odpověď**
>
> Nulový teplotní koeficient nastane, když se součet rovná extrapolovanému napětí zakázaného pásu křemíku plus malý člen s $U_T$.

**📝 Vysvětlení**

$V_{REF}=V_{BE}+M\,U_T$. $V_{BE}$ klesá asi o 2 mV/°C a při extrapolaci k 0 K míří k $E_g/q$. PTAT člen přidá přesně tolik, kolik ubylo, takže součet zůstane u hodnoty pro 0 K. Vychází $V_{REF}\approx\frac{E_g}{q}+(4+m)U_T\approx1{,}2$ V (*vztah je mimo podklady*).

*Zdroj: cvičení 002 s. 3–23, [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).*

### Co dělá OZ v bandgapu?

> **⚡ Rychlá odpověď**
>
> Vyrovná kolektorová napětí, a tím proudy.

**📝 Vysvětlení**

Se stejnými odpory $R_3=R_4$ znamená stejné kolektorové napětí stejné proudy. Potom platí $\Delta V_{BE}=U_T\ln N$ a tohle napětí leží na $R_2$. Vstup „+“ patří na kolektor Q1 (menší plocha), jinak by vazba byla kladná. Offset OZ proudy rozváží a přejde do výstupu.

*Zdroj: cvičení 002 s. 3–23, [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).*

### K čemu je startup?

> **⚡ Rychlá odpověď**
>
> Obvod má i stabilní stav s nulovým proudem. Startup ho z něj vyvede a potom se odpojí.

**📝 Vysvětlení**

Bez proudu jsou obě větve stejné, OZ vidí nulový rozdíl a nic ho nenutí se pohnout. Ve cvičení se náběh řešil jen počáteční podmínkou v simulaci, což rozběh skutečného čipu **neprokazuje**. Ověřuje se rampou VDD bez počáteční podmínky, pomalou i rychlou, ve všech corners.

*Zdroj: [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md), startovací obvod je mimo podklady.*

### Závisí výstup na absolutní hodnotě odporů?

> **⚡ Rychlá odpověď**
>
> V prvním řádu ne, jen na poměru. Mění se proud a s ním slabě $V_{BE}$.

**📝 Vysvětlení**

$$
V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}U_T\ln N
$$

Změna všech odporů o +20 % sníží proud o 17 %, a $V_{BE}$ tedy klesne o $U_T\ln1{,}2\approx4{,}7$ mV. Odpory se skládají ze stejných jednotek, aby seděl poměr.

*Zdroj: cvičení 002 s. 3–23, [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md); číselný odhad je vlastní.*

### Proč je teplotní křivka bandgapu parabola?

> **⚡ Rychlá odpověď**
>
> Vyruší se jen lineární člen, v $V_{BE}$ zůstane $T\ln T$.

**📝 Vysvětlení**

Vrchol leží tam, kde se sklony CTAT a PTAT právě rovnají. Ve cvičení vyšel u 38 °C se změnou 2,5 mV přes −40 až 125 °C, tedy 12,6 ppm/°C. Když vrchol není uprostřed: výstup s teplotou klesá → zvětšit $R_1$, roste → zmenšit $R_1$.

*Zdroj: cvičení 008 s. 7–35 a hw08, [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md); člen $T\ln T$ je mimo podklady.*

## Šum, layout, verifikace

### Jak snížit 1/f šum?

> **⚡ Rychlá odpověď**
>
> Větší WL, PMOS vstup, chopper.

**📝 Vysvětlení**

Hustota je $\frac{K_f}{C_{ox}WL}\cdot\frac1f$, takže rozhoduje **plocha**, ne proud. PMOS mívá menší $K_f$. Chopper přesune signál na vyšší kmitočet, kde už 1/f šum není, a tím potlačí i offset. Tepelný šum se naopak snižuje větším $g_m$ vstupu.

*Zdroj: mimo podklady, [kap. 8](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F08-sum.md).*

### Co ABBA neodstraní?

> **⚡ Rychlá odpověď**
>
> Náhodný mismatch a gradienty vyššího řádu.

**📝 Vysvětlení**

ABBA má shodná těžiště, takže se vyruší lineární gradient: pozice A = 0 + 3, B = 1 + 2. Kvadratický gradient už ne ($0+9\ne1+4$). Náhodný mismatch klesá jen s plochou, $\sigma(\Delta V_{TH})=\frac{A_{VT}}{\sqrt{WL}}$: poloviční σ stojí čtyřnásobnou plochu.

*Zdroj: cvičení 009 s. 26–28, 02 s. 10, [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### Proč dummy a kam připojit?

> **⚡ Rychlá odpověď**
>
> Stejné okolí krajních prstů; na VSS/VDD, aby byly zavřené a neplavaly.

**📝 Vysvětlení**

Krajní prst se jinak leptá a má jiné mechanické napětí od STI. Dummy tuhle roli převezme. NMOS dummy má všechny vývody na VSSA, PMOS na VDDA. Musí být i ve schématu, jinak neprojde LVS. Cena je plocha a trocha parazitní kapacity.

*Zdroj: cvičení 009 s. 28, [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### Kde je u anténního efektu chyba a jak ji opravíš?

> **⚡ Rychlá odpověď**
>
> Dlouhý kov připojený jen k hradlu; dioda nebo přeskok do vyššího kovu u hradla.

**📝 Vysvětlení**

Při plazmovém leptání sbírá kov náboj a ten projde tenkým oxidem. Kontroluje se poměr plochy kovu k ploše hradla. Přeskok pomůže proto, že v době leptání nižšího kovu ještě dlouhá část k hradlu připojená není. Dioda je v provozu v závěru a náboj odvede do substrátu.

*Zdroj: cvičení 009, [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### Co je WPE a proč víc vadí páru?

> **⚡ Rychlá odpověď**
>
> Posun $V_{TH}$ u hrany jámy; u páru jde rozdíl $V_{TH}$ přímo do offsetu.

**📝 Vysvětlení**

Ionty se při implantaci jámy odrazí od hrany rezistu a přidají dotaci u kraje. Ve vzdálenosti 0,2 µm je posun až asi 50 mV, nad 3 µm skoro nula. Ve cvičení proto zrcadla drží odstup aspoň 3 µm a diferenční pár 5 µm.

*Zdroj: cvičení 009 s. 33 a 35, [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### DRC je čisté, LVS ne. Co to znamená?

> **⚡ Rychlá odpověď**
>
> Layout je vyrobitelný, ale není to obvod ze schématu: hledej zkrat, rozpojení, parametry, piny.

**📝 Vysvětlení**

DRC zná jen geometrii, schéma nevidí. LVS rozpozná součástky z vrstev, sestaví netlist a porovná ho se schématem včetně W/L a počtu prstů. Častá příčina je dummy nebo anténní dioda, která ve schématu chybí, a chybějící popisek pinu.

*Zdroj: 02 s. 23–24, [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

### Co ti ukáže post-layout simulace?

> **⚡ Rychlá odpověď**
>
> Vliv parazitních R a C: menší PM a GBW, offset, přeslechy.

**📝 Vysvětlení**

Kapacita na výstupu 1. stupně a na výstupu OZ posune póly, nesymetrické odpory v přívodech source přidají offset. Opakuje se AC i tran: póly, PM, SR nahoru i dolů, ustálení. Výsledek se zapíše do stejné tabulky jako před layoutem.

*Zdroj: 06 s. 29, [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

### Corners, nebo Monte Carlo?

> **⚡ Rychlá odpověď**
>
> Corners pro globální extrémy, Monte Carlo pro mismatch a výtěžnost. Potřebuji obojí.

**📝 Vysvětlení**

- Corner změní všechny tranzistory stejně, takže **offset neukáže**.
- Monte Carlo mění každý prvek zvlášť a dá rozdělení: ±3σ obsahuje 99,7 % kusů.
- Každý parametr má jiný nejhorší corner. V přednášce klesl zisk ze 101,5 na 52,7 dB při −30 °C, 2,4 V a FS, zatímco nejmenší PM 26,4° vyšla při 125 °C a SS.

*Zdroj: 06 s. 18–19, [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Pět pravidel DRC?

> **⚡ Rychlá odpověď**
>
> Width, space, enclosure, overlap, extension.

**📝 Vysvětlení**

- **width:** nejmenší šířka, jinak se vodič přeruší
- **space:** nejmenší mezera, jinak zkrat
- **enclosure:** kov obklopuje kontakt ze všech stran
- **overlap:** překryv dvou vrstev
- **extension:** poly přesahuje přes difúzi, jinak zkrat drain–source

*Zdroj: 02 s. 23, [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

### Proč se testuje už na waferu?

> **⚡ Rychlá odpověď**
>
> Vadné čipy se nepouzdří, pouzdro a test něco stojí.

**📝 Vysvětlení**

Měří se hroty na testovacích ploškách, dobré čipy se po zapouzdření testují znovu. Test se navrhuje současně s čipem a musí být rychlý, protože čas testeru je součást ceny. Charakterizace je něco jiného: podrobné měření několika kusů přes teplotu a napájení.

*Zdroj: 02 s. 27–29, 01 s. 48, [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

## Assertions (přednáška Šťastný)

### Co je assertion a co s ní udělá syntéza?

> **⚡ Rychlá odpověď**
>
> Vždy platné tvrzení v návrhu; syntéza ho ignoruje.

**📝 Vysvětlení**

Zachycuje vlastnost ze specifikace ve spustitelné podobě a hlásí porušení hned u zdroje (*fail fast*). Příklad v PSL: `-- psl assert never (write='1' and full='1') @rising_edge(clk);`. Nepřidá žádnou logiku ani plochu, jen zpomalí simulaci nejvýš o 15–30 %.

*Zdroj: Šťastný s. 5–26, [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Black box proti white box?

> **⚡ Rychlá odpověď**
>
> Black box vidí jen výstupy, chyba se tam musí dostat. White box kontroluje vnitřní stavy.

**📝 Vysvětlení**

Chyba uvnitř se na výstup může dostat pozdě nebo vůbec, a potom se musí zpětně trasovat. Některé se na funkci neprojeví nikdy, třeba nefunkční vypínání hodin. White box zlepší pozorovatelnost a řiditelnost.

*Zdroj: Šťastný s. 5–19, [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Jaký je rozdíl mezi `assert`, `assume` a `cover`?

> **⚡ Rychlá odpověď**
>
> - `assert`: kontroluj
> - `assume`: předpokládej (formální nástroj)
> - `cover`: změř, že se to stalo

**📝 Vysvětlení**

U FIFO: `assert` hlídá, že se nezapisuje do plné; `assume` řekne formálnímu nástroji, že okolí takový zápis nepošle; `cover` ověří, že stav „plno“ vůbec nastal. Bez `cover` může assertion projít jen proto, že se nikdy nespustila.

*Zdroj: Šťastný s. 17–26, [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Je 100 % code coverage důkaz správnosti?

> **⚡ Rychlá odpověď**
>
> Ne, říká jen, že se kód vykonal. Chybějící funkci neodhalí; k tomu je funkční pokrytí.

**📝 Vysvětlení**

Code, FSM, expression a toggle coverage měří **implementaci** a nástroj je spočítá sám. Funkční pokrytí se píše ručně podle specifikace a ptá se, zda nastaly všechny důležité situace. Vykonaný řádek navíc nemusel nikdo zkontrolovat.

*Zdroj: Šťastný s. 42–45, [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Co je constrained random verification?

> **⚡ Rychlá odpověď**
>
> Náhodné stimuly v povolených mezích, model a komparátor, funkční pokrytí; opakovatelnost přes semínko.

**📝 Vysvětlení**

Deterministický test ověří jen to, co verifikátora napadlo. Náhodné stimuly najdou i nečekané okrajové případy. Pokrytí řekne, co se ještě nevyzkoušelo; pak přidám běhy, upravím omezení nebo dopíšu ruční test. Nevýhoda je složitější prostředí a větší počáteční investice.

*Zdroj: Šťastný s. 36–41, [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

## Kreslení z paměti (samokontrola)

1. Malosignálový model MOS.
2. Jednoduché, kaskódové a Wilsonovo zrcadlo.
3. Pětitranzistorový OTA.
4. Dvoustupňový OZ s $C_C$ a $R_Z$.
5. Bode bez kompenzace a s ní.
6. Brokawova buňka se správnou polaritou OZ.
7. ABBA s dummy.
8. Řez CMOS s parazitním tyristorem.
9. Stupně CS, CD, CG.
10. Pět pravidel DRC.
