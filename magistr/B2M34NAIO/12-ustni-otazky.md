# 12 – Typické ústní otázky s odpovědí (AI)

> [!warning] Cvičné otázky (AI)
>
> Otázky jsou odhad podle náplně předmětu, ne seznam od zkoušejících. Odpověz nejdřív nahlas a s tužkou, potom porovnej. Ústní navazuje na písemku: připrav si hlavně vysvětlení toho, co ti v testu nevyšlo.

**Jak číst odpovědi:** rychlá odpověď je to, co řekneš hned, vysvětlení je rozbor pro doplňující dotaz. Zdroj „06 s. 4“ znamená přednášku 06, stranu 4.

## Postup návrhu a ASIC (přednášky 01, 02)

### Projdi kroky návrhu analogového IO.

**📖 Slidy:** [02, s. 6 – postup návrhu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6) · [02, s. 13 – layout](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=13) · [02, s. 26 – post-layout simulace](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26) · [02, s. 27 – GDSII](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27)

> **⚡ Rychlá odpověď**
>
> Specifikace → zapojení a simulace → layout → DRC a LVS → extrakce parazit → post-layout simulace → GDSII → test. U každého řekni, proč se dá vrátit zpět.

**Zkratky:** **IO** = integrovaný obvod · **DRC** = kontrola návrhových pravidel (Design Rule Check) · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic) · **GDSII** = formát dat layoutu pro výrobu masek · **PM** = fázová bezpečnost (Phase Margin)

**📝 Vysvětlení**

- Vracím se vždy tam, kde chyba vznikla: špatná PM po extrakci znamená úpravu layoutu nebo zapojení, chyba LVS opravu spojů.
- Layout má tři části: floorplanning, umístění, propojení.
- Post-layout simulace se porovnává se **stejnou tabulkou** specifikace jako simulace schématu.
- Čím později se chyba najde, tím je dražší. Po GDSII se platí nové masky.

*Zdroj: [02 s. 6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Proč se analogový návrh nedá automatizovat jako číslicový?

**📖 Slidy:** [02, s. 2 – analog a číslicové](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2) · [02, s. 3 – rozdíly](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=3) · [02, s. 5 – výzvy](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5)

> **⚡ Rychlá odpověď**
>
> Hodně protichůdných kritérií, spojité veličiny, citlivost na parazity a shodu, silná závislost na technologii.

**Zkratky:** **HDL** = jazyk pro popis hardwaru (Hardware Description Language)

**📝 Vysvětlení**

- Číslicový signál má dvě úrovně a šumovou imunitu, proto stačí popis v HDL a syntéza.
- V analogu se vyměňuje zisk za šířku pásma, šum za plochu a rozkmit za přesnost. Neexistuje jedno číslo, které by šlo optimalizovat.
- Do nové technologie se číslicový blok přeloží znovu, analogový se musí navrhnout znovu.

*Zdroj: [02 s. 2–5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Které typy ASIC znáš a kdy který zvolíš?

**📖 Slidy:** [02, s. 35 – přehled ASIC](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35) · [02, s. 38 – hradlové pole](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38) · [02, s. 47 – standardní buňky](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47) · [02, s. 68 – FPGA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68) · [02, s. 73 – jak vybrat](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)

> **⚡ Rychlá odpověď**
>
> - **Plně zákaznický:** analog, obří série
> - **Standardní buňky:** velké série
> - **Hradlové pole:** střední série, vyrábí se jen kovy
> - **FPGA:** malé série, prototyp
>
> Rozhoduje poměr fixních nákladů a ceny kusu: $n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}$.

**Zkratky:** **ASIC** = zákaznický integrovaný obvod (Application-Specific IC) · **FPGA** = programovatelné hradlové pole (Field-Programmable Gate Array)

**📝 Vysvětlení**

- Rozdíl je v tom, **kolik masek se vyrábí pro mě**: všechny (plně zákaznický i standardní buňky), jen kovy (hradlové pole), žádná (FPGA).
- Ve stejném pořadí klesá čas a cena návrhu, ale zhoršuje se využití plochy a rychlost.
- FPGA má programovatelné spoje s větším R a C, proto je pomalejší a má větší spotřebu.

*Zdroj: [02 s. 30–73](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=30), [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

### Rozdíl PLA, PAL, PROM?

**📖 Slidy:** [02, s. 53 – PLD](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53) · [02, s. 62 – PLA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62) · [02, s. 65 – PROM](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65) · [02, s. 67 – PAL](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67)

> **⚡ Rychlá odpověď**
>
> Která matice je programovatelná: **PLA** obě; **PAL** jen AND; **PROM** jen OR.

**Zkratky:** **PLA** = programovatelné obě matice (Programmable Logic Array) · **PAL** = programovatelná jen matice AND (Programmable Array Logic) · **PROM** = programovatelná paměť, volí se matice OR (Programmable Read-Only Memory)

**📝 Vysvětlení**

Základ je vždy součet součinů, tedy matice AND a za ní matice OR. PROM má v AND pevný úplný dekodér (všechny kombinace vstupů) a programuje se, které se sečtou. PAL má pevné OR, takže každý výstup má daný počet součinů.

*Zdroj: [02 s. 53–72](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53), [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

### Proč má EEPROM dva tranzistory na bit?

**📖 Slidy:** [02, s. 57 – struktura EEPROM](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57) · [02, s. 58 – buňka se dvěma tranzistory](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58)

> **⚡ Rychlá odpověď**
>
> Prahové napětí po tunelování se špatně hlídá, buňku proto odděluje výběrový tranzistor.

**Zkratky:** **EEPROM** = elektricky mazatelná paměť (Electrically Erasable PROM) · $V_{TH}$, $V_T$ = prahové napětí · **EPROM** = paměť mazaná UV zářením (Erasable PROM) · **UV** = ultrafialové záření

**📝 Vysvětlení**

- Bit je náboj na plovoucím hradle, který posune $V_T$. Elektrony přidané na hradlo práh zvednou, odebrané ho sníží.
- Při mazání tunelováním se může odebrat moc náboje. Tranzistor pak vede i nevybraný a zkazil by čtení celého sloupce.
- EPROM stačí jeden tranzistor, maže se ale celá UV zářením.

*Zdroj: [02 s. 53–72](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53), [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md); přemazání buňky je mimo podklady.*

### Co přináší SOI?

**📖 Slidy:** [01, s. 58 – SOI](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)

> **⚡ Rychlá odpověď**
>
> Menší parazitní kapacity a body effect, nižší napájení, žádný latch-up.

**Zkratky:** **SOI** = křemík na izolantu (Silicon on Insulator) · **PNPN** = čtyřvrstvá struktura, parazitní tyristor

**📝 Vysvětlení**

Tranzistor leží na izolantu. Zmizí velká kapacita přechodu do substrátu, zmenší se svod a nevznikne parazitní tyristor PNPN. Přednáška uvádí výkon o 25–35 % vyšší, provoz až do 250 °C a odolnost proti záření.

*Zdroj: [01 s. 58](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58), [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

### K čemu je OPC a PSM?

**📖 Slidy:** [01, s. 55 – OPC a PSM](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55) · [01, s. 56 – EUV](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56)

> **⚡ Rychlá odpověď**
>
> Zlepšují rozlišení litografie: **OPC** předkreslí masku, **PSM** využije interferenci s opačnou fází.

**Zkratky:** **OPC** = předkreslení masky proti difrakci (Optical Proximity Correction) · **PSM** = maska s posuvem fáze (Phase Shift Mask) · **EUV** = extrémní ultrafialové záření, litografie 13,5 nm

**📝 Vysvětlení**

- Tvary jsou menší než vlnová délka světla, takže difrakce zakulatí rohy a zkrátí konce čar. OPC to na masce dopředu vykompenzuje (od 130 nm).
- U PSM mají sousední otvory fázi 0° a 180° a světlo se mezi nimi vyruší (od 90 nm).
- Další krok je EUV s vlnovou délkou 13,5 nm.

*Zdroj: [01 s. 55](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55), [kap. 14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).*

## Zesilovací stupně (přednáška 03)

### Proč aktivní zátěž?

**📖 Slidy:** [03, s. 33 – stupeň CS](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33) · [03, s. 35 – aktivní zátěž](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35) · [03, s. 36 – malý signál](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)

> **⚡ Rychlá odpověď**
>
> Velký odpor při malém úbytku; 1 MΩ při 100 µA by jinak potřeboval 100 V.

**Zkratky:** $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $\lambda$ = modulace délky kanálu (1/V) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · **CS** = stupeň se společným sourcem · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $g_{ds}$ = výstupní vodivost tranzistoru, $1/r_{ds}$

**📝 Vysvětlení**

Tranzistor v saturaci má dynamický odpor $r_{ds}=\frac{1}{\lambda I_D}$, ale stejnosměrně mu stačí $V_{DSAT}$. Zisk stupně CS je pak $-\frac{g_{m1}}{g_{ds1}+g_{ds2}}$. Cena: rozkmit je omezený z obou stran a zisk s proudem klesá jako $1/\sqrt I$.

*Zdroj: [03 s. 33](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

### Proč má sledovač zisk pod 1?

**📖 Slidy:** [03, s. 37 – sledovač](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37) · [03, s. 39 – malý signál](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=39) · [03, s. 40 – zisk a body effect](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)

> **⚡ Rychlá odpověď**
>
> Hlavně kvůli body efektu:
> $$A_V=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds}}<1$$

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $g_s$ = transkonduktance substrátu (body effect) · $g_{ds}$ = výstupní vodivost tranzistoru, $1/r_{ds}$

**📝 Vysvětlení**

- Výstup je na source, bulk na zemi. Když výstup stoupne, stoupne $V_{SB}$, tím i práh, a tranzistor se přivírá.
- $g_{s1}$ je 5–10 % $g_{m1}$, $g_{ds}$ ještě asi desetkrát menší.
- S $g_{s1}=0{,}1g_{m1}$ vyjde zisk asi 0,9. Pomůže spojit bulk se source v oddělené jámě (*mimo podklady*).

*Zdroj: [03 s. 32–43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=32), [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

### K čemu je stupeň se společným gatem?

**📖 Slidy:** [03, s. 41 – malý vstupní odpor](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41) · [03, s. 43 – malý signál a zisk](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)

> **⚡ Rychlá odpověď**
>
> Malý vstupní odpor $\approx1/g_m$: zakončení vedení, proudový vstup, kaskoda.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $g_s$ = transkonduktance substrátu (body effect) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

Signál vstupuje do source, výstup je na drainu, zisk je kladný. **Chyták:** vstupní odpor závisí na zátěži, $r_{in}\approx\frac{1}{g_m+g_s}\left(1+\frac{R_L}{r_{ds}}\right)$. S aktivní zátěží $R_L\approx r_{ds}$ je dvojnásobný, asi $2/g_m$.

*Zdroj: [03 s. 32–43](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=32), [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

## MOSFET a gm/ID

### Proč se navrhuje přes gm/ID a ne přes $V_{OV}$?

> **⚡ Rychlá odpověď**
>
> Kvadratický zákon platí jen v silné inverzi. $g_m/I_D$ je spojité přes všechny oblasti, bere se ze simulace a přímo vstupuje do zisku.

**Zkratky:** $V_{OV}$ = překročení prahu, $V_{GS}-V_{TH}$ · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $I_\square$ = technologický proud pro W/L = 1 · $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²)

**📝 Vysvětlení**

- Zisk se rozpadne na dva činitele: $\lvert A_V\rvert=\frac{g_m}{I_D}\cdot I_Dr_{out}$. První volí IC, druhý délka L.
- Postup: $I_D$ z rozpočtu, IC podle funkce, L podle zisku, potom $W=\frac{I_DL}{I_\square IC}$.
- Přednášky počítají kvadratickým zákonem ($g_m=\sqrt{2K'SI_D}$), metoda gm/ID je ze cvičení. Umět oboje.

*Zdroj: [cvičení 003, s. 12–17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).*

### Jaké je maximum $g_m/I_D$ a proč?

> **⚡ Rychlá odpověď**
>
> $\frac{1}{nU_T}$, u HV NMOS asi 28 V⁻¹, dosažené ve slabé inverzi. BJT má $\frac{1}{U_T}\approx38{,}7$ V⁻¹.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $n$ = sklonový součinitel ve slabé inverzi, asi 1,3–1,5 · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · **HV** = vysokonapěťový tranzistor (tlustší oxid) · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **BJT** = bipolární tranzistor · $V_{OV}$ = překročení prahu, $V_{GS}-V_{TH}$

**📝 Vysvětlení**

Ve slabé inverzi je proud exponenciální jako u BJT, ale hradlo ovládá povrchový potenciál jen z části ($1/n$), protože tvoří kapacitní dělič s ochuzenou vrstvou. Proto $g_m=\frac{I_D}{nU_T}$. V silné inverzi už jen $\frac{g_m}{I_D}=\frac{2}{V_{OV}}$, tedy 6–10 V⁻¹.

*Zdroj: [cvičení 003, s. 15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15); [cvičení 004, s. 4](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4), [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).*

### Závisí vlastní zisk na proudu?

> **⚡ Rychlá odpověď**
>
> Při stálém IC a L ne: $A_i=\frac{g_m}{I_D}V_A$. Při stálém W/L s proudem klesá, protože roste IC.

**Zkratky:** **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_A$ = Earlyho napětí, $1/\lambda$ · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

$A_i=g_mr_o$ a $r_o=V_A/I_D$. Při stálém IC je $g_m\propto I_D$ a proud se vykrátí. Při stálém W/L v silné inverzi je $g_m\propto\sqrt{I_D}$, takže zisk klesá jako $1/\sqrt{I_D}$. Větší zisk dá delší L, protože $V_A\propto L$.

*Zdroj: [cvičení 004, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18); [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md), tabulka malosignálových parametrů.*

### Rozdíl mezi saturací a silnou inverzí?

> **⚡ Rychlá odpověď**
>
> **Saturace** se týká napětí: $V_{DS}>V_{DSAT}$. **Silná inverze** se týká proudové hustoty: IC > 10.

**Zkratky:** $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $V_{OV}$ = překročení prahu, $V_{GS}-V_{TH}$

**📝 Vysvětlení**

Jsou to dvě nezávislé věci. Tranzistor diferenčního páru pracuje ve **slabé inverzi a zároveň v saturaci**. Ve slabé inverzi je $V_{DSAT}\approx4U_T\approx100$ mV, v silné zhruba $V_{OV}$, tedy 200–300 mV.

*Zdroj: [03, s. 6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=6); [cvičení 003, s. 15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [kap. 1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).*

## Proudová zrcadla

### Proč zrcadlo v silné inverzi a pár ve slabé?

**📖 Slidy:** [03, s. 7 – chyby zrcadla](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7) · [06, s. 38 – výpočet rozptylu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)

> **⚡ Rychlá odpověď**
>
> Chyba proudu zrcadla je $\frac{g_m}{I_D}\Delta V_{TH}$, chci $g_m/I_D$ **malé**. Vstupní offset páru z proudové chyby je $\frac{\Delta I/I}{g_m/I_D}$, chci $g_m/I_D$ **velké**.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_{TH}$, $V_T$ = prahové napětí · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci

**📝 Vysvětlení**

- Zrcadlo má na vstupu stejné $V_{GS}$ a vadí mu rozdíl proudů. Příklad: 1 mV při 25 V⁻¹ dá 2,5 %, při 8 V⁻¹ jen 0,8 %.
- U páru se chyba přepočítává na vstupní napětí. Navíc velké $g_m/I_D$ dá největší zisk na proud.
- Cena silné inverze: větší $V_{DSAT}$, tedy menší napěťová rezerva.

*Zdroj: [06 s. 36–39](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36), [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Proč poměr nedělat délkou L?

**📖 Slidy:** [03, s. 11 – vliv layoutu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11) · [03, s. 12 – poměr 1 : 2](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12) · [06, s. 20 – zrcadlo 5 : 1](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=20)

> **⚡ Rychlá odpověď**
>
> Efektivní L se liší o konstantu a $V_{TH}$ závisí na L, takže poměr nesedí. Stejné jednotky se zkreslí stejně.

**Zkratky:** $V_{TH}$, $V_T$ = prahové napětí

**📝 Vysvětlení**

Skutečný rozměr je $L-\Delta L$. Pro L = 1 a 2 µm a $\Delta L$ = 0,1 µm vyjde poměr $1{,}9/0{,}9=2{,}11$ místo 2. Pět stejných jednotek proti jedné má poměr přesně 5, protože se $\Delta W$ i $\Delta L$ vykrátí.

*Zdroj: `Current_Mirrors_EN.pdf` s. 22, [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).*

### Co se stane, když $V_{OUT}$ zrcadla klesne pod minimum?

**📖 Slidy:** [03, s. 8 – minimum výstupu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8) · [03, s. 23 – kaskoda](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)

> **⚡ Rychlá odpověď**
>
> Kaskoda nebo výstupní tranzistor přejde do triody, $R_{out}$ se zhroutí a proud klesá.

**Zkratky:** $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²) · $V_{TH}$, $V_T$ = prahové napětí · $V_{ON}$ = saturační napětí tranzistoru, totéž co $V_{DSAT}$

**📝 Vysvětlení**

Minimum jednoduchého zrcadla je $V_{DSAT}=\sqrt{\frac{2I_D}{K'S}}$, kaskody $V_T+2V_{ON}$. U kaskody nejdřív vypadne horní tranzistor. Zrcadlo se pak chová jako jednoduché, a teprve při dalším poklesu proud výrazně spadne.

*Zdroj: [03 s. 13–14](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13); [03, s. 20–31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20), [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).*

### Porovnej jednoduché, kaskódové a Wilsonovo zrcadlo.

**📖 Slidy:** [03, s. 31 – srovnání](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31) · [03, s. 21 – kaskoda](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21) · [03, s. 30 – Wilson](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30)

> **⚡ Rychlá odpověď**
>
> | Zrcadlo | $r_{out}$ | $V_{OUT,min}$ |
> |---|---|---|
> | jednoduché | $r_{ds}$ | $V_{ON}$ |
> | kaskódové | $g_mr_{ds}^2$ | $V_T+2V_{ON}$ |
> | Wilsonovo | řádově totéž, asi polovina | $V_T+2V_{ON}$ (tabulka přednášky píše $2V_{ON}$) |

**Zkratky:** $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $V_{ON}$ = saturační napětí tranzistoru, totéž co $V_{DSAT}$ · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_{TH}$, $V_T$ = prahové napětí · $\lambda$ = modulace délky kanálu (1/V)

**📝 Vysvětlení**

- Kaskoda drží na dolním tranzistoru stálé $V_{DS}$, proto má malou chybu z $\lambda$.
- Wilson dosahuje velkého odporu zápornou zpětnou vazbou: dioda M2 snímá výstupní proud a řídí M1.
- Na zdroji výstupního tranzistoru Wilsona leží celé $V_{GS2}=V_T+V_{ON}$, proto ze zapojení plyne $V_T+2V_{ON}$. U zkoušky ukaž odvození a zmiň i hodnotu z tabulky.

*Zdroj: [03 s. 20–31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20), [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).*

### Co se stane s proudem reference z odporu, když VDD vzroste o 10 %?

**📖 Slidy:** [03, s. 8 – proud reference](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)

> **⚡ Rychlá odpověď**
>
> Vzroste taky asi o 10 % (citlivost ≈ 1), proto se dělá bandgap.

**Zkratky:** **VDD** = kladné napájení

**📝 Vysvětlení**

$I_{REF}=\frac{V_{DD}-V_{GS}}{R}$. Protože se $V_{GS}$ skoro nemění, je skutečná citlivost dokonce $\frac{V_{DD}}{V_{DD}-V_{GS}}$, tedy o něco **větší** než 1. Pro 2,5 V a $V_{GS}$ = 0,7 V vyjde asi 14 %. K tomu se přidá rozptyl odporu ±20 %.

*Zdroj: [03 s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md); číselný příklad je vlastní.*

### Jak vznikne poměr 1 : 0,5?

> **⚡ Rychlá odpověď**
>
> Dva stejné tranzistory v sérii se společným hradlem se chovají jako jeden s délkou 2L.

**📝 Vysvětlení**

Dolní tranzistor je v triodě, horní v saturaci a dohromady mají $W/(2L)$, tedy poloviční proud. Zůstávají přitom stejné jednotky, takže shoda je dobrá. Druhá možnost: dvě jednotky v referenci a jedna na výstupu, ta ale stojí dvojnásobný proud reference.

*Zdroj: [cvičení 004, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10); [kap. 3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md), část Poměry a násobitel m.*

## Diferenční pár a OZ

### Odkud se bere plný zisk $g_mr_{out}$ u jednoduchého výstupu?

**📖 Slidy:** [04, s. 13 – rozdíl proudů](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13) · [04, s. 15 – zisk OTA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=15) · [05, s. 26 – vzorce](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

> **⚡ Rychlá odpověď**
>
> Zrcadlo převrátí proud druhé větve a přičte ho; bez něj by byl zisk poloviční.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $I_5$ = proud zdroje diferenčního páru (M5) · $\lambda$ = modulace délky kanálu (1/V)

**📝 Vysvětlení**

Při vstupu $\pm\frac{v_{id}}{2}$ je společný zdroj střídavá zem. M2 dá do výstupu $g_m\frac{v_{id}}2$ a M1 přes M3/M4 stejný proud ve stejném smyslu. Součet $g_mv_{id}$ teče do $r_{ds2}\parallel r_{ds4}$:

$$
A_v=g_{m1}(r_{ds2}\parallel r_{ds4})=\frac{2g_{m1}}{I_5(\lambda_2+\lambda_4)}
$$

*Zdroj: [04 s. 11–13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=11), [05 s. 26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Co omezuje ICMR?

**📖 Slidy:** [05, s. 27 – ICMR](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)

> **⚡ Rychlá odpověď**
>
> Dole $V_{DSAT}$ zdroje a $V_{GS}$ páru, nahoře $V_{GS}$ zátěže a saturace páru.

**Zkratky:** **ICMR** = rozsah souhlasného vstupního napětí (Input Common-Mode Range) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · $V_{TH}$, $V_T$ = prahové napětí · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · **VDD** = kladné napájení

**📝 Vysvětlení**

$$
V_{in(min)}=V_{SS}+V_{DS5(sat)}+V_{GS1},\qquad V_{in(max)}=V_{DD}-\lvert V_{GS3}\rvert+V_{T1}
$$

Do meze dosazuji nejhorší prahy: dole $V_{T1max}$, nahoře $\lvert V_{T3}\rvert_{max}$ a $V_{T1min}$. NMOS pár proto nezpracuje signál u země, PMOS pár u VDD.

*Zdroj: [05 s. 27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27), [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Odvoď CMRR.

**📖 Slidy:** [04, s. 6 – diferenční zisk](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6) · [04, s. 7 – souhlasný signál](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7) · [04, s. 8 – CMRR](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)

> **⚡ Rychlá odpověď**
>
> Pro souhlasný signál má každá polovina ve zdroji $2R_{ss}$, zisk je $\frac{Rg_m}{1+2g_mR_{ss}}$. Diferenční zisk je $Rg_m$ a poměr dá
> $$CMRR\approx2g_mR_{ss}$$

**Zkratky:** **CMRR** = potlačení souhlasného signálu (Common-Mode Rejection Ratio) · $R_{ss}$ = výstupní odpor zdroje proudu páru · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S)

**📝 Vysvětlení**

- Zdroj $R_{ss}$ nese proud obou polovin, proto ho každá vidí jako dvojnásobný.
- Diferenční signál společným zdrojem nehýbe, $R_{ss}$ se tam neuplatní.
- Zlepší ho větší odpor zdroje (delší L, kaskoda) a symetrie. Na vyšších kmitočtech klesá, protože zdroj přemostí parazitní kapacita.

*Zdroj: [04 s. 4–10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=4), [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Proč je pětitranzistorový OTA stabilní bez kompenzace?

**📖 Slidy:** [04, s. 14 – OTA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14) · [04, s. 16 – dominantní pól](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16) · [04, s. 17 – zpětná vazba](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=17)

> **⚡ Rychlá odpověď**
>
> Má jediný uzel s velkou impedancí; dominantní pól dělá $C_L$.

**Zkratky:** **OTA** = transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud · $C_L$ = zatěžovací kapacita na výstupu · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S)

**📝 Vysvětlení**

Dominantní pól je $\frac{1}{r_{out}C_L}$ a jednotkový zisk leží na $\omega_T=\frac{g_m}{C_L}$. Zrcadlový pól $\frac{g_{m3}}{2C_{gs3}}$ je mnohem výš, protože dioda M3 má malý odpor $1/g_{m3}$. Větší $C_L$ tedy stabilitu zlepší.

*Zdroj: [04 s. 13–17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), [kap. 4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).*

### Kdy potřebuji CMFB?

**📖 Slidy:** [04, s. 12 – typy zátěže](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12) · [06, s. 39 – plně diferenční OTA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39)

> **⚡ Rychlá odpověď**
>
> U plně diferenčního výstupu se zátěží z proudových zdrojů, jehož souhlasná úroveň není ničím určená.

**Zkratky:** **CMFB** = zpětná vazba držící souhlasnou úroveň výstupů (Common-Mode Feedback)

**📝 Vysvětlení**

Horní a dolní proudové zdroje se nikdy přesně neshodnou. Rozdíl teče do velkého $r_{out}$ a oba výstupy odplavou k napájení. CMFB změří průměr výstupů, porovná ho s referencí a doladí proud zátěže. Diodová nebo zrcadlová zátěž si úroveň nastaví sama.

*Zdroj: [04 s. 12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12), [06 s. 30–41](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30), [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Proč se 2. stupeň s malým $R_L$ nedá zachránit délkou L?

**📖 Slidy:** [05, s. 26 – zisk 2. stupně](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26) · [04, s. 17 – OTA a odporová zátěž](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=17)

> **⚡ Rychlá odpověď**
>
> $r_{out}\approx R_L$. Pomůže větší $g_m$ (proud) nebo výstupní sledovač.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

$A_{v2}=g_{m6}(r_{ds6}\parallel r_{ds7}\parallel R_L)$ a nejmenší odpor rozhoduje. Ve cvičení s $R_L$ = 100 kΩ měl 2. stupeň zisk jen 2,3 (7,3 dB), ačkoli samotné tranzistory by daly mnohem víc.

*Zdroj: domácí úkol hw05, [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Jak vznikne systematický offset?

**📖 Slidy:** [05, s. 25 – rovnovážná podmínka](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)

> **⚡ Rychlá odpověď**
>
> $V_{GS}$ 2. stupně neodpovídá napětí na diodě zátěže. Řeší se stejnou proudovou hustotou M6 a M3/M4:
> $$\frac{S_6}{S_4}=2\,\frac{S_7}{S_5}$$

**Zkratky:** $S$ = poměr rozměrů W/L daného tranzistoru · $I_6$ = proud 2. stupně (M6) · $I_5$ = proud zdroje diferenčního páru (M5)

**📝 Vysvětlení**

V klidu má být $V_{SG6}=V_{SG4}$. Pak je $I_6=\frac{S_6}{S_4}\cdot\frac{I_5}{2}$ a zároveň $I_7=\frac{S_7}{S_5}I_5$. Z rovnosti $I_6=I_7$ plyne podmínka. Když neplatí, výstup bez zpětné vazby se přilepí k napájení. Vzniká i bez mismatche, na rozdíl od náhodného offsetu.

*Zdroj: [05 s. 25](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Kde je na OZ neinvertující vstup?

**📖 Slidy:** [05, s. 24 – schéma OZ](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24) · [05, s. 25 – stejnosměrné podmínky](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)

> **⚡ Rychlá odpověď**
>
> Na straně páru, která vede přímo do STAGE1 (dvě inverze za sebou). V číslování přednášky je to **M2**.

**Zkratky:** **OZ** = operační zesilovač · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · **OTA** = transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud

**📝 Vysvětlení**

Hradlo M2 nahoru → výstup 1. stupně klesne → PMOS M6 se otevře víc → výstup stoupne. **Pozor:** u samotného OTA bez druhého stupně je to naopak, neinvertující je strana diody (M1).

*Zdroj: [05 s. 25–27](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), [kap. 5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).*

### Který požadavek určuje který tranzistor?

**📖 Slidy:** [02, s. 7 – specifikace](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=7) · [06, s. 4 – začátek postupu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4) · [06, s. 6 – M3 z ICMR](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6) · [06, s. 7 – M1, M2, M5, M6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7) · [06, s. 8 – M7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8)

> **⚡ Rychlá odpověď**
>
> - SR → $I_5$
> - GB → M1, M2
> - max. ICMR → M3, M4
> - min. ICMR → M5
> - PM a max. výstup → M6
> - min. výstup → M7

**Zkratky:** **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate) · $I_5$ = proud zdroje diferenčního páru (M5) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · **ICMR** = rozsah souhlasného vstupního napětí (Input Common-Mode Range) · **PM** = fázová bezpečnost (Phase Margin) · $C_C$ = kompenzační (Millerova) kapacita · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $S$ = poměr rozměrů W/L daného tranzistoru · $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²) · $C_L$ = zatěžovací kapacita na výstupu · $I_6$ = proud 2. stupně (M6)

**📝 Vysvětlení**

- $I_5=SR\cdot C_C$ a $g_{m1}=GB\cdot C_C$, odtud $S_1=\frac{g_{m1}^2}{K_1'I_5}$. GB dosazuj v rad/s.
- $C_C>0{,}22C_L$ a $g_{m6}=10g_{m1}$ zajistí PM 60°.
- $S_6=S_4\frac{g_{m6}}{g_{m4}}$ a $S_7=\frac{I_6}{I_5}S_5$ drží nulový systematický offset.

*Zdroj: [02 s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=7), [06 s. 4–8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Jak zvětšíš zisk, aniž bys přidal stupeň?

**📖 Slidy:** [06, s. 17 – vliv proudů a rozměrů](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17) · [06, s. 31 – kaskoda 1. stupně](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=31) · [06, s. 35 – kaskoda 2. stupně](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=35)

> **⚡ Rychlá odpověď**
>
> Menší $I_5$ a $I_6$, větší $S_{1}$ a $S_6$, delší L, kaskody.

**Zkratky:** $I_5$ = proud zdroje diferenčního páru (M5) · $I_6$ = proud 2. stupně (M6) · $S$ = poměr rozměrů W/L daného tranzistoru · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $\lambda$ = modulace délky kanálu (1/V) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate)

**📝 Vysvětlení**

$$
A_v=\frac{2g_{m2}g_{m6}}{I_5(\lambda_2+\lambda_4)\,I_6(\lambda_6+\lambda_7)}
$$

Při pevných rozměrech je $g_m\propto\sqrt I$, takže $A_v\propto I^{-1}$. Menší proud ale sníží GB ($\propto\sqrt I$) i SR ($\propto I$). Delší L zmenší $\lambda$, přidá však kapacity. Kaskoda ubere rozkmit.

*Zdroj: [06 s. 16–17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=16); [06, s. 30–35](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30), [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

## Kompenzace

### Vysvětli rozštěpení pólů.

**📖 Slidy:** [05, s. 15 – bez kompenzace](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15) · [05, s. 18 – Millerova kapacita](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=18) · [05, s. 19 – přenos](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19) · [05, s. 20 – póly](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20)

> **⚡ Rychlá odpověď**
>
> $C_C$ se Millerovým jevem zvětší v uzlu 1. stupně (pól dolů) a na vysokých kmitočtech propojí drain a hradlo M6, takže výstup vidí odpor $1/g_{m6}$ (pól nahoru):
> $$p_1\approx-\frac{1}{g_{m6}R_IR_{II}C_C},\qquad p_2\approx-\frac{g_{m6}}{C_L}$$

**Zkratky:** $C_C$ = kompenzační (Millerova) kapacita · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $R_I$, $R_{II}$ = odpor na výstupu 1. a 2. stupně · $C_L$ = zatěžovací kapacita na výstupu · **PM** = fázová bezpečnost (Phase Margin) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth)

**📝 Vysvětlení**

- Bez kompenzace mají oba uzly velký odpor, póly leží blízko sebe a PM ≈ 0.
- V uzlu I se $C_C$ jeví jako $C_C(1+g_{m6}R_{II})$.
- Po rozštěpení je do průchodu nulou jen jeden pól a $GB=A_v\lvert p_1\rvert=\frac{g_{m1}}{C_C}$.

*Zdroj: [05 s. 15–22](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15), [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Proč vadí nula v pravé polorovině?

**📖 Slidy:** [05, s. 19 – přenos s nulou](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19) · [05, s. 21 – kompenzace](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21) · [06, s. 10 – volba polohy nuly](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10)

> **⚡ Rychlá odpověď**
>
> Zvedá modul a ubírá fázi, tedy posune průchod nulou dál a zmenší PM. Leží na $z_1=+\frac{g_{m6}}{C_C}$.

**Zkratky:** **PM** = fázová bezpečnost (Phase Margin) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $C_C$ = kompenzační (Millerova) kapacita · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth)

**📝 Vysvětlení**

Vzniká přímou cestou signálu přes $C_C$ dopředu, která jde proti invertujícímu M6. Na kmitočtu nuly se oba proudy vyrovnají. Obrana podle přednášky: $g_{m6}=10g_{m1}$, nula je pak desetkrát nad GB a ubere jen 5,7°. Běžně se přidá i odpor $R_Z=1/g_{m6}$ v sérii s $C_C$ (*mimo podklady*).

*Zdroj: [05 s. 20–24](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Co udělá větší $C_L$ s jednostupňovým a dvoustupňovým OZ?

**📖 Slidy:** [04, s. 16 – jednostupňový OTA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16) · [05, s. 20 – druhý pól](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20)

> **⚡ Rychlá odpověď**
>
> - **Jednostupňový:** na $C_L$ je dominantní pól; PM roste, GBW klesá.
> - **Dvoustupňový:** klesne $p_2$; PM klesá.

**Zkratky:** $C_L$ = zatěžovací kapacita na výstupu · **OZ** = operační zesilovač · **PM** = fázová bezpečnost (Phase Margin) · **GBW** = totéž co GB, součin zisku a šířky pásma · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $C_C$ = kompenzační (Millerova) kapacita

**📝 Vysvětlení**

U jednostupňového je $GB=\frac{g_{m1}}{C_L}$, takže se průchod nulou vzdálí od vedlejších pólů. U dvoustupňového je $GB=\frac{g_{m1}}{C_C}$ a na $C_L$ skoro nezávisí, ale $p_2=-\frac{g_{m6}}{C_L}$ se k němu přiblíží. Oprava: větší $C_C$ nebo $g_{m6}$.

*Zdroj: [04 s. 13–17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), [05 s. 20–22](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

### Proč ne prostě větší $C_C$?

**📖 Slidy:** [05, s. 21 – šířka pásma](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21) · [05, s. 26 – doba přeběhu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26) · [06, s. 17 – vliv kapacity](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17)

> **⚡ Rychlá odpověď**
>
> Klesne GBW i SR a roste plocha.

**Zkratky:** $C_C$ = kompenzační (Millerova) kapacita · **GBW** = totéž co GB, součin zisku a šířky pásma · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $I_5$ = proud zdroje diferenčního páru (M5) · $C_L$ = zatěžovací kapacita na výstupu

**📝 Vysvětlení**

$GB=\frac{g_{m1}}{C_C}$ a $SR=\frac{I_5}{C_C}$. Abych je udržel, musím zvětšit $g_{m1}$ i $I_5$, tedy spotřebu. Proto volím $C_C$ těsně nad mezí $0{,}22C_L$ s rezervou na parazity.

*Zdroj: [06 s. 4–8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [kap. 6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).*

## Bandgap (cvičení)

### Proč vyjde vždy asi 1,2 V?

> **⚡ Rychlá odpověď**
>
> Nulový teplotní koeficient nastane, když se součet rovná extrapolovanému napětí zakázaného pásu křemíku plus malý člen s $U_T$.

**Zkratky:** $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $V_{BE}$ = napětí báze–emitor · **PTAT** = roste úměrně absolutní teplotě (Proportional To Absolute Temperature)

**📝 Vysvětlení**

$V_{REF}=V_{BE}+M\,U_T$. $V_{BE}$ klesá asi o 2 mV/°C a při extrapolaci k 0 K míří k $E_g/q$. PTAT člen přidá přesně tolik, kolik ubylo, takže součet zůstane u hodnoty pro 0 K. Vychází $V_{REF}\approx\frac{E_g}{q}+(4+m)U_T\approx1{,}2$ V (*vztah je mimo podklady*).

*Zdroj: [cvičení 002, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10), [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).*

### Co dělá OZ v bandgapu?

> **⚡ Rychlá odpověď**
>
> Vyrovná kolektorová napětí, a tím proudy.

**Zkratky:** **OZ** = operační zesilovač · $\Delta V_{BE}$ = rozdíl napětí báze–emitor dvou tranzistorů · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $N$ = poměr ploch bipolárních tranzistorů

**📝 Vysvětlení**

Se stejnými odpory $R_3=R_4$ znamená stejné kolektorové napětí stejné proudy. Potom platí $\Delta V_{BE}=U_T\ln N$ a tohle napětí leží na $R_2$. Vstup „+“ patří na kolektor Q1 (menší plocha), jinak by vazba byla kladná. Offset OZ proudy rozváží a přejde do výstupu.

*Zdroj: [cvičení 002, s. 12–14](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=12), [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).*

### K čemu je startup?

> **⚡ Rychlá odpověď**
>
> Obvod má i stabilní stav s nulovým proudem. Startup ho z něj vyvede a potom se odpojí.

**Zkratky:** **OZ** = operační zesilovač · **VDD** = kladné napájení

**📝 Vysvětlení**

Bez proudu jsou obě větve stejné, OZ vidí nulový rozdíl a nic ho nenutí se pohnout. Ve cvičení se náběh řešil jen počáteční podmínkou v simulaci, což rozběh skutečného čipu **neprokazuje**. Ověřuje se rampou VDD bez počáteční podmínky, pomalou i rychlou, ve všech corners.

*Zdroj: [cvičení 008, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=18) (náběh jen v simulaci); [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md), startovací obvod je mimo podklady.*

### Závisí výstup na absolutní hodnotě odporů?

> **⚡ Rychlá odpověď**
>
> V prvním řádu ne, jen na poměru. Mění se proud a s ním slabě $V_{BE}$.

**Zkratky:** $V_{BE}$ = napětí báze–emitor · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $N$ = poměr ploch bipolárních tranzistorů

**📝 Vysvětlení**

$$
V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}U_T\ln N
$$

Změna všech odporů o +20 % sníží proud o 17 %, a $V_{BE}$ tedy klesne o $U_T\ln1{,}2\approx4{,}7$ mV. Odpory se skládají ze stejných jednotek, aby seděl poměr.

*Zdroj: [cvičení 002, s. 14–16](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md); číselný odhad je vlastní.*

### Proč je teplotní křivka bandgapu parabola?

> **⚡ Rychlá odpověď**
>
> Vyruší se jen lineární člen, v $V_{BE}$ zůstane $T\ln T$.

**Zkratky:** $V_{BE}$ = napětí báze–emitor · **CTAT** = s teplotou klesá (Complementary To Absolute Temperature) · **PTAT** = roste úměrně absolutní teplotě (Proportional To Absolute Temperature)

**📝 Vysvětlení**

Vrchol leží tam, kde se sklony CTAT a PTAT právě rovnají. Ve cvičení vyšel u 38 °C se změnou 2,5 mV přes −40 až 125 °C, tedy 12,6 ppm/°C. Když vrchol není uprostřed: výstup s teplotou klesá → zvětšit $R_1$, roste → zmenšit $R_1$.

*Zdroj: [cvičení 008, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=17) a hw08, [kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md); člen $T\ln T$ je mimo podklady.*

## Šum, layout, verifikace

### Jak snížit 1/f šum?

**📖 Slidy:** [06, s. 2 – šum MOS OZ](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2)

> **⚡ Rychlá odpověď**
>
> Větší WL, PMOS vstup, chopper.

**Zkratky:** **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · $K_f$ = konstanta blikavého šumu · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S)

**📝 Vysvětlení**

Hustota je $\frac{K_f}{C_{ox}WL}\cdot\frac1f$, takže rozhoduje **plocha**, ne proud. PMOS mívá menší $K_f$. Chopper přesune signál na vyšší kmitočet, kde už 1/f šum není, a tím potlačí i offset. Tepelný šum se naopak snižuje větším $g_m$ vstupu.

*Zdroj: mimo podklady, [kap. 8](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F08-sum.md).*

### Co ABBA neodstraní?

**📖 Slidy:** [02, s. 14 – systematická odchylka](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14) · [06, s. 21 – ABBA](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21) · [06, s. 27 – minimalizace rozptylu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=27)

> **⚡ Rychlá odpověď**
>
> Náhodný mismatch a gradienty vyššího řádu.

**Zkratky:** **ABBA** = prokládání se společným těžištěm obou tranzistorů · $V_{TH}$, $V_T$ = prahové napětí · $A_{VT}$ = Pelgromova konstanta technologie (mV·µm)

**📝 Vysvětlení**

ABBA má shodná těžiště, takže se vyruší lineární gradient: pozice A = 0 + 3, B = 1 + 2. Kvadratický gradient už ne ($0+9\ne1+4$). Náhodný mismatch klesá jen s plochou, $\sigma(\Delta V_{TH})=\frac{A_{VT}}{\sqrt{WL}}$: poloviční σ stojí čtyřnásobnou plochu.

*Zdroj: [cvičení 009, s. 27–29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [02 s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### Proč dummy a kam připojit?

**📖 Slidy:** [06, s. 21 – pár s dummy](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=21) · [03, s. 12 – zrcadlo 1 : 2](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12)

> **⚡ Rychlá odpověď**
>
> Stejné okolí krajních prstů; na VSS/VDD, aby byly zavřené a neplavaly.

**Zkratky:** **VSS** = záporné napájení nebo zem · **VDD** = kladné napájení · **STI** = izolační příkop z oxidu (Shallow Trench Isolation) · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **VSSA** = zem analogové části · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · **VDDA** = kladné napájení analogové části · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic)

**📝 Vysvětlení**

Krajní prst se jinak leptá a má jiné mechanické napětí od STI. Dummy tuhle roli převezme. NMOS dummy má všechny vývody na VSSA, PMOS na VDDA. Musí být i ve schématu, jinak neprojde LVS. Cena je plocha a trocha parazitní kapacity.

*Zdroj: [cvičení 009, s. 28](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### Kde je u anténního efektu chyba a jak ji opravíš?

> **⚡ Rychlá odpověď**
>
> Dlouhý kov připojený jen k hradlu; dioda nebo přeskok do vyššího kovu u hradla.

**📝 Vysvětlení**

Při plazmovém leptání sbírá kov náboj a ten projde tenkým oxidem. Kontroluje se poměr plochy kovu k ploše hradla. Přeskok pomůže proto, že v době leptání nižšího kovu ještě dlouhá část k hradlu připojená není. Dioda je v provozu v závěru a náboj odvede do substrátu.

*Zdroj: [cvičení 009, s. 13](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13) (pravidlo), [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### Co je WPE a proč víc vadí páru?

> **⚡ Rychlá odpověď**
>
> Posun $V_{TH}$ u hrany jámy; u páru jde rozdíl $V_{TH}$ přímo do offsetu.

**Zkratky:** **WPE** = vliv blízké hrany jámy na práh (Well Proximity Effect) · $V_{TH}$, $V_T$ = prahové napětí

**📝 Vysvětlení**

Ionty se při implantaci jámy odrazí od hrany rezistu a přidají dotaci u kraje. Ve vzdálenosti 0,2 µm je posun až asi 50 mV, nad 3 µm skoro nula. Ve cvičení proto zrcadla drží odstup aspoň 3 µm a diferenční pár 5 µm.

*Zdroj: [cvičení 009, s. 32–33](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [kap. 9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).*

### DRC je čisté, LVS ne. Co to znamená?

**📖 Slidy:** [02, s. 23 – DRC](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23) · [02, s. 24 – LVS](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24)

> **⚡ Rychlá odpověď**
>
> Layout je vyrobitelný, ale není to obvod ze schématu: hledej zkrat, rozpojení, parametry, piny.

**Zkratky:** **DRC** = kontrola návrhových pravidel (Design Rule Check) · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic)

**📝 Vysvětlení**

DRC zná jen geometrii, schéma nevidí. LVS rozpozná součástky z vrstev, sestaví netlist a porovná ho se schématem včetně W/L a počtu prstů. Častá příčina je dummy nebo anténní dioda, která ve schématu chybí, a chybějící popisek pinu.

*Zdroj: [02 s. 23–24](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

### Co ti ukáže post-layout simulace?

**📖 Slidy:** [02, s. 25 – extrakce](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=25) · [02, s. 26 – post-layout simulace](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26) · [06, s. 29 – ověření po layoutu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29)

> **⚡ Rychlá odpověď**
>
> Vliv parazitních R a C: menší PM a GBW, offset, přeslechy.

**Zkratky:** **PM** = fázová bezpečnost (Phase Margin) · **GBW** = totéž co GB, součin zisku a šířky pásma · **OZ** = operační zesilovač · **AC** = střídavý, malosignálový (Alternating Current) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate)

**📝 Vysvětlení**

Kapacita na výstupu 1. stupně a na výstupu OZ posune póly, nesymetrické odpory v přívodech source přidají offset. Opakuje se AC i tran: póly, PM, SR nahoru i dolů, ustálení. Výsledek se zapíše do stejné tabulky jako před layoutem.

*Zdroj: [06 s. 29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29), [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

### Corners, nebo Monte Carlo?

**📖 Slidy:** [02, s. 9 – corners](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9) · [02, s. 10 – Monte Carlo](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10) · [06, s. 19 – nejhorší případy](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19)

> **⚡ Rychlá odpověď**
>
> Corners pro globální extrémy, Monte Carlo pro mismatch a výtěžnost. Potřebuji obojí.

**Zkratky:** **FS** = NMOS rychlý, PMOS pomalý · **PM** = fázová bezpečnost (Phase Margin) · **SS** = NMOS i PMOS pomalé (slow)

**📝 Vysvětlení**

- Corner změní všechny tranzistory stejně, takže **offset neukáže**.
- Monte Carlo mění každý prvek zvlášť a dá rozdělení: ±3σ obsahuje 99,7 % kusů.
- Každý parametr má jiný nejhorší corner. V přednášce klesl zisk ze 101,5 na 52,7 dB při −30 °C, 2,4 V a FS, zatímco nejmenší PM 26,4° vyšla při 125 °C a SS.

*Zdroj: [06 s. 18–19](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), [kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).*

### Pět pravidel DRC?

**📖 Slidy:** [02, s. 23 – DRC](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)

> **⚡ Rychlá odpověď**
>
> Width, space, enclosure, overlap, extension.

**Zkratky:** **DRC** = kontrola návrhových pravidel (Design Rule Check)

**📝 Vysvětlení**

- **width:** nejmenší šířka, jinak se vodič přeruší
- **space:** nejmenší mezera, jinak zkrat
- **enclosure:** kov obklopuje kontakt ze všech stran
- **overlap:** překryv dvou vrstev
- **extension:** poly přesahuje přes difúzi, jinak zkrat drain–source

*Zdroj: [02 s. 23](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

### Proč se testuje už na waferu?

**📖 Slidy:** [02, s. 28 – testování](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28) · [02, s. 29 – test na waferu](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29) · [01, s. 48 – testování čipů](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=48)

> **⚡ Rychlá odpověď**
>
> Vadné čipy se nepouzdří, pouzdro a test něco stojí.

**📝 Vysvětlení**

Měří se hroty na testovacích ploškách, dobré čipy se po zapouzdření testují znovu. Test se navrhuje současně s čipem a musí být rychlý, protože čas testeru je součást ceny. Charakterizace je něco jiného: podrobné měření několika kusů přes teplotu a napájení.

*Zdroj: [02 s. 27–29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27), [01 s. 48](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=48), [kap. 10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).*

## Assertions (přednáška Šťastný)

### Co je assertion a co s ní udělá syntéza?

**📖 Slidy:** [Šťastný, s. 12 – assertion](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12) · [Šťastný, s. 23 – zápis v PSL](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23) · [Šťastný, s. 32 – nevýhody](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=32)

> **⚡ Rychlá odpověď**
>
> Vždy platné tvrzení v návrhu; syntéza ho ignoruje.

**Zkratky:** **PSL** = jazyk pro zápis vlastností návrhu (Property Specification Language)

**📝 Vysvětlení**

Zachycuje vlastnost ze specifikace ve spustitelné podobě a hlásí porušení hned u zdroje (*fail fast*). Příklad v PSL: `-- psl assert never (write='1' and full='1') @rising_edge(clk);`. Nepřidá žádnou logiku ani plochu, jen zpomalí simulaci nejvýš o 15–30 %.

*Zdroj: [Šťastný s. 5–26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5), [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Black box proti white box?

**📖 Slidy:** [Šťastný, s. 9 – problém propagace](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9) · [Šťastný, s. 10 – white box](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10)

> **⚡ Rychlá odpověď**
>
> Black box vidí jen výstupy, chyba se tam musí dostat. White box kontroluje vnitřní stavy.

**📝 Vysvětlení**

Chyba uvnitř se na výstup může dostat pozdě nebo vůbec, a potom se musí zpětně trasovat. Některé se na funkci neprojeví nikdy, třeba nefunkční vypínání hodin. White box zlepší pozorovatelnost a řiditelnost.

*Zdroj: [Šťastný s. 5–19](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5), [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Jaký je rozdíl mezi `assert`, `assume` a `cover`?

**📖 Slidy:** [Šťastný, s. 23 – anatomie PSL](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23) · [Šťastný, s. 19 – příklady assert a cover](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=19)

> **⚡ Rychlá odpověď**
>
> - `assert`: kontroluj
> - `assume`: předpokládej (formální nástroj)
> - `cover`: změř, že se to stalo

**Zkratky:** **FIFO** = fronta, první dovnitř, první ven (First In, First Out)

**📝 Vysvětlení**

U FIFO: `assert` hlídá, že se nezapisuje do plné; `assume` řekne formálnímu nástroji, že okolí takový zápis nepošle; `cover` ověří, že stav „plno“ vůbec nastal. Bez `cover` může assertion projít jen proto, že se nikdy nespustila.

*Zdroj: [Šťastný s. 17–26](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=17), [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Je 100 % code coverage důkaz správnosti?

**📖 Slidy:** [Šťastný, s. 42 – metriky](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42) · [Šťastný, s. 43 – toggle coverage](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43) · [Šťastný, s. 45 – pokrytí v simulátoru](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45)

> **⚡ Rychlá odpověď**
>
> Ne, říká jen, že se kód vykonal. Chybějící funkci neodhalí; k tomu je funkční pokrytí.

**Zkratky:** **FSM** = stavový automat (Finite State Machine)

**📝 Vysvětlení**

Code, FSM, expression a toggle coverage měří **implementaci** a nástroj je spočítá sám. Funkční pokrytí se píše ručně podle specifikace a ptá se, zda nastaly všechny důležité situace. Vykonaný řádek navíc nemusel nikdo zkontrolovat.

*Zdroj: [Šťastný s. 42–45](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42), [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

### Co je constrained random verification?

**📖 Slidy:** [Šťastný, s. 37 – náhodný scénář](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=37) · [Šťastný, s. 38 – model a porovnání](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38) · [Šťastný, s. 40 – nevýhody](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40) · [Šťastný, s. 41 – semínko](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41)

> **⚡ Rychlá odpověď**
>
> Náhodné stimuly v povolených mezích, model a komparátor, funkční pokrytí; opakovatelnost přes semínko.

**📝 Vysvětlení**

Deterministický test ověří jen to, co verifikátora napadlo. Náhodné stimuly najdou i nečekané okrajové případy. Pokrytí řekne, co se ještě nevyzkoušelo; pak přidám běhy, upravím omezení nebo dopíšu ruční test. Nevýhoda je složitější prostředí a větší počáteční investice.

*Zdroj: [Šťastný s. 36–41](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=36), [kap. 15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).*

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
