# 12 – Typické ústní otázky s odpovědí (AI)

> [!warning] Cvičné otázky (AI)
>
> Otázky jsou odhad podle náplně předmětu, ne seznam od zkoušejících. Odpověz nejdřív nahlas a s tužkou, potom porovnej. Ústní navazuje na písemku: připrav si hlavně vysvětlení toho, co ti v testu nevyšlo.

**Jak číst odpovědi:** rychlá odpověď je to, co řekneš hned, vysvětlení je rozbor pro doplňující dotaz. Číslo v hranaté závorce, třeba [6, s. 4], je zdroj ze [seznamu literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md) a jeho strana. Klepnutím ji otevřeš.

## Postup návrhu a ASIC (přednášky 01, 02)

### Projdi kroky návrhu analogového IO.

> **⚡ Rychlá odpověď**
>
> Specifikace → zapojení a simulace → layout → DRC a LVS → extrakce parazit → post-layout simulace → GDSII → test [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6). U každého řekni, proč se dá vrátit zpět.

**Zkratky:** **IO** = integrovaný obvod · **DRC** = kontrola návrhových pravidel (Design Rule Check) · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic) · **GDSII** = formát dat layoutu pro výrobu masek · **PM** = fázová bezpečnost (Phase Margin)

**📝 Vysvětlení**

- Vracím se vždy tam, kde chyba vznikla: špatná PM po extrakci znamená úpravu layoutu nebo zapojení, chyba LVS opravu spojů *[vlastní úvaha]*.
- Layout má tři části: floorplanning, umístění, propojení [[2, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=11).
- Post-layout simulace se porovnává se **stejnou tabulkou** specifikace jako simulace schématu [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29).
- Čím později se chyba najde, tím je dražší [[7, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5). Z GDSII se vyrábějí masky, takže oprava po něm znamená masky nové [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=6), [[2, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=11), [[2, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=27)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29)
- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).

### Proč se analogový návrh nedá automatizovat jako číslicový?

> **⚡ Rychlá odpověď**
>
> Hodně protichůdných kritérií, spojité veličiny, citlivost na parazity a shodu, silná závislost na technologii [[2, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5).

**Zkratky:** **HDL** = jazyk pro popis hardwaru (Hardware Description Language)

**📝 Vysvětlení**

- Číslicový signál má dvě úrovně a šumovou imunitu, proto stačí popis v HDL a syntéza [[2, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[2, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=3).
- V analogu se vyměňuje zisk za šířku pásma, šum za plochu a rozkmit za přesnost [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5). Neexistuje jedno číslo, které by šlo optimalizovat *[vlastní úvaha]*.
- Do nové technologie se číslicový blok přeloží znovu, analogový se musí navrhnout znovu *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=2), [[2, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=3), [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).

### Které typy ASIC znáš a kdy který zvolíš?

> **⚡ Rychlá odpověď**
>
> - **Plně zákaznický:** analog, obří série [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36)
> - **Standardní buňky:** velké série [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47)
> - **Hradlové pole:** střední série, vyrábí se jen kovy [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38)
> - **FPGA:** malé série, prototyp [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68)
>
> Rozhoduje poměr fixních nákladů a ceny kusu: $n_{zvrat}=\frac{N_{fix,ASIC}-N_{fix,FPGA}}{c_{FPGA}-c_{ASIC}}$ [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35), *[vlastní úvaha]*.

**Zkratky:** **ASIC** = zákaznický integrovaný obvod (Application-Specific IC) · **FPGA** = programovatelné hradlové pole (Field-Programmable Gate Array)

**📝 Vysvětlení**

- Rozdíl je v tom, **kolik masek se vyrábí pro mě**: všechny (plně zákaznický i standardní buňky), jen kovy (hradlové pole), žádná (FPGA) [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68).
- Ve stejném pořadí klesá čas a cena návrhu, ale zhoršuje se využití plochy a rychlost [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68).
- FPGA má programovatelné spoje s větším R a C, proto je pomalejší [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68) a má větší spotřebu *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35), [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).

### Rozdíl PLA, PAL, PROM?

> **⚡ Rychlá odpověď**
>
> Která matice je programovatelná: **PLA** obě; **PAL** jen AND; **PROM** jen OR [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67).

**Zkratky:** **PLA** = programovatelné obě matice (Programmable Logic Array) · **PAL** = programovatelná jen matice AND (Programmable Array Logic) · **PROM** = programovatelná paměť, volí se matice OR (Programmable Read-Only Memory)

**📝 Vysvětlení**

Základ je vždy součet součinů, tedy matice AND a za ní matice OR [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53). PROM má v AND pevný úplný dekodér (všechny kombinace vstupů) a programuje se, které se sečtou [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65). PAL má pevné OR, takže každý výstup má daný počet součinů [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53), [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).

### Proč má EEPROM dva tranzistory na bit?

> **⚡ Rychlá odpověď**
>
> Prahové napětí po tunelování se špatně hlídá, buňku proto odděluje výběrový tranzistor [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58).

**Zkratky:** **EEPROM** = elektricky mazatelná paměť (Electrically Erasable PROM) · $V_{TH}$, $V_T$ = prahové napětí · **EPROM** = paměť mazaná UV zářením (Erasable PROM) · **UV** = ultrafialové záření

**📝 Vysvětlení**

- Bit je náboj na plovoucím hradle, který posune $V_T$. Elektrony přidané na hradlo práh zvednou, odebrané ho sníží [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).
- Při mazání tunelováním se může odebrat moc náboje. Tranzistor pak vede i nevybraný a zkazil by čtení celého sloupce *[mimo podklady předmětu]*.
- EPROM stačí jeden tranzistor, maže se ale celá UV zářením [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56), [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).

### Co přináší SOI?

> **⚡ Rychlá odpověď**
>
> Menší parazitní kapacity a body effect, nižší napájení, žádný latch-up [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58).

**Zkratky:** **SOI** = křemík na izolantu (Silicon on Insulator) · **PNPN** = čtyřvrstvá struktura, parazitní tyristor

**📝 Vysvětlení**

Tranzistor leží na izolantu. Zmizí velká kapacita přechodu do substrátu, zmenší se svod a nevznikne parazitní tyristor PNPN [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58), [[21]](https://en.wikipedia.org/wiki/Latch-up). Přednáška uvádí výkon o 25–35 % vyšší, provoz až do 250 °C a odolnost proti záření [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58).

**Zdroje k otázce**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=58)
- [21] *Latch-up*: [[21]](https://en.wikipedia.org/wiki/Latch-up)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).

### K čemu je OPC a PSM?

> **⚡ Rychlá odpověď**
>
> Zlepšují rozlišení litografie: **OPC** předkreslí masku, **PSM** využije interferenci s opačnou fází [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55).

**Zkratky:** **OPC** = předkreslení masky proti difrakci (Optical Proximity Correction) · **PSM** = maska s posuvem fáze (Phase Shift Mask) · **EUV** = extrémní ultrafialové záření, litografie 13,5 nm

**📝 Vysvětlení**

- Tvary jsou menší než vlnová délka světla, takže difrakce zakulatí rohy a zkrátí konce čar. OPC to na masce dopředu vykompenzuje (od 130 nm) [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55).
- U PSM mají sousední otvory fázi 0° a 180° a světlo se mezi nimi vyruší (od 90 nm) [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55).
- Další krok je EUV s vlnovou délkou 13,5 nm [[1, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56).

**Zdroje k otázce**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=55), [[1, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=56)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [14](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F14-asic-a-technologie.md).

## Zesilovací stupně (přednáška 03)

### Proč aktivní zátěž?

> **⚡ Rychlá odpověď**
>
> Velký odpor při malém úbytku; 1 MΩ při 100 µA by jinak potřeboval 100 V [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33).

**Zkratky:** $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $\lambda$ = modulace délky kanálu (1/V) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · **CS** = stupeň se společným sourcem · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $g_{ds}$ = výstupní vodivost tranzistoru, $1/r_{ds}$

**📝 Vysvětlení**

Tranzistor v saturaci má dynamický odpor $r_{ds}=\frac{1}{\lambda I_D}$ [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), ale stejnosměrně mu stačí $V_{DSAT}$ [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8). Zisk stupně CS je pak $-\frac{g_{m1}}{g_{ds1}+g_{ds2}}$ [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36). Cena: rozkmit je omezený z obou stran a zisk s proudem klesá jako $1/\sqrt I$ *[vlastní odvození podle* [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)*]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).

### Proč má sledovač zisk pod 1?

> **⚡ Rychlá odpověď**
>
> Hlavně kvůli body efektu [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40):
> $$A_V=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds}}<1$$

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $g_s$ = transkonduktance substrátu (body effect) · $g_{ds}$ = výstupní vodivost tranzistoru, $1/r_{ds}$

**📝 Vysvětlení**

- Výstup je na source, bulk na zemi. Když výstup stoupne, stoupne $V_{SB}$, tím i práh, a tranzistor se přivírá [[3, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=39), *[vlastní úvaha]*.
- $g_{s1}$ je 5–10 % $g_{m1}$, $g_{ds}$ ještě asi desetkrát menší [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40).
- S $g_{s1}=0{,}1g_{m1}$ vyjde zisk asi 0,9 *[vlastní odvození podle* [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)*]*. Pomůže spojit bulk se source v oddělené jámě *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=39), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).

### K čemu je stupeň se společným gatem?

> **⚡ Rychlá odpověď**
>
> Malý vstupní odpor $\approx1/g_m$: zakončení vedení, proudový vstup, kaskoda [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41).

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $g_s$ = transkonduktance substrátu (body effect) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

Signál vstupuje do source, výstup je na drainu, zisk je kladný [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43). **Chyták:** vstupní odpor závisí na zátěži, $r_{in}\approx\frac{1}{g_m+g_s}\left(1+\frac{R_L}{r_{ds}}\right)$. S aktivní zátěží $R_L\approx r_{ds}$ je dvojnásobný, asi $2/g_m$ *[vlastní odvození podle* [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)*]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).

## MOSFET a gm/ID

### Proč se navrhuje přes gm/ID a ne přes $V_{GS}-V_T$?

> **⚡ Rychlá odpověď**
>
> Kvadratický zákon platí jen v silné inverzi. $g_m/I_D$ je spojité přes všechny oblasti, bere se ze simulace a přímo vstupuje do zisku [[10, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=14), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15).

**Zkratky:** $V_{GS}-V_T$ = napětí hradla nad prahem (na slidech cvičení $V_{OV}$, v přednášce $V_{eff}$) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $I_\square$ = technologický proud pro W/L = 1 · $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²)

**📝 Vysvětlení**

- Zisk se rozpadne na dva činitele: $\lvert A_V\rvert=\frac{g_m}{I_D}\cdot I_Dr_{out}$ [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12). První volí IC, druhý délka L [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).
- Postup: $I_D$ z rozpočtu, IC podle funkce, L podle zisku, potom $W=\frac{I_DL}{I_\square IC}$ [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19).
- Přednášky počítají kvadratickým zákonem ($g_m=\sqrt{2K'SI_D}$) [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), metoda gm/ID je ze cvičení [[10, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=2). Umět oboje.

**Zdroje k otázce**

- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)
- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=2), [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=14), [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).

### Jaké je maximum $g_m/I_D$ a proč?

> **⚡ Rychlá odpověď**
>
> $\frac{1}{nU_T}$, u HV NMOS asi 28 V⁻¹, dosažené ve slabé inverzi [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4). BJT má $\frac{1}{U_T}\approx38{,}7$ V⁻¹ *[mimo podklady předmětu]*.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $n$ = sklonový součinitel ve slabé inverzi, asi 1,3–1,5 · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · **HV** = vysokonapěťový tranzistor (tlustší oxid) · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **BJT** = bipolární tranzistor · $V_{GS}-V_T$ = napětí hradla nad prahem (na slidech cvičení $V_{OV}$, v přednášce $V_{eff}$)

**📝 Vysvětlení**

Ve slabé inverzi je proud exponenciální jako u BJT [[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14), ale hradlo ovládá povrchový potenciál jen z části ($1/n$), protože tvoří kapacitní dělič s ochuzenou vrstvou [[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8). Proto $g_m=\frac{I_D}{nU_T}$ [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15). V silné inverzi už jen $\frac{g_m}{I_D}=\frac{2}{V_{GS}-V_T}$, tedy 6–10 V⁻¹ [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17), [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14).

**Zdroje k otázce**

- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=15), [[10, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=17)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=4)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=14)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=8), [[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=14)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).

### Závisí vlastní zisk na proudu?

> **⚡ Rychlá odpověď**
>
> Při stálém IC a L ne: $A_i=\frac{g_m}{I_D}V_A$. Při stálém W/L s proudem klesá, protože roste IC *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*.

**Zkratky:** **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_A$ = Earlyho napětí, $1/\lambda$ · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

$A_i=g_mr_o$ a $r_o=V_A/I_D$ [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18). Při stálém IC je $g_m\propto I_D$ a proud se vykrátí *[vlastní odvození podle* [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12)*]*. Při stálém W/L v silné inverzi je $g_m\propto\sqrt{I_D}$, takže zisk klesá jako $1/\sqrt{I_D}$ *[vlastní odvození podle* [[10, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=13)*]*. Větší zisk dá delší L, protože $V_A\propto L$ [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).

**Zdroje k otázce**

- [10] BARRI, D. *Introduction into OpAmp & gm/ID Methodology*: [[10, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=12), [[10, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C03-oz-gm-id.pdf&page=13)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).

### Rozdíl mezi saturací a silnou inverzí?

> **⚡ Rychlá odpověď**
>
> **Saturace** se týká napětí: $V_{DS}>V_{DSAT}$ [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23). **Silná inverze** se týká proudové hustoty: IC > 10 [[19, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13).

**Zkratky:** $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · **IC** = inverzní koeficient, míra inverze kanálu (Inversion Coefficient) · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $V_{GS}-V_T$ = napětí hradla nad prahem (na slidech cvičení $V_{OV}$, v přednášce $V_{eff}$)

**📝 Vysvětlení**

Jsou to dvě nezávislé věci. Tranzistor diferenčního páru pracuje ve **slabé inverzi a zároveň v saturaci** [[12, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=16), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25). Ve slabé inverzi je $V_{DSAT}\approx4U_T\approx100$ mV [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), v silné zhruba $V_{GS}-V_T$, tedy 200–300 mV [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=16)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=13), [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [1](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F01-mosfet-gm-id.md).

## Proudová zrcadla

### Proč zrcadlo v silné inverzi a pár ve slabé?

> **⚡ Rychlá odpověď**
>
> Chyba proudu zrcadla je $\frac{g_m}{I_D}\Delta V_{TH}$, chci $g_m/I_D$ **malé** [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16). Vstupní offset páru z proudové chyby je $\frac{\Delta I/I}{g_m/I_D}$, chci $g_m/I_D$ **velké** [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_{TH}$, $V_T$ = prahové napětí · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci

**📝 Vysvětlení**

- Zrcadlo má na vstupu stejné $V_{GS}$ a vadí mu rozdíl proudů. Příklad: 1 mV při 25 V⁻¹ dá 2,5 %, při 8 V⁻¹ jen 0,8 % *[vlastní odvození podle* [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)*]*.
- U páru se chyba přepočítává na vstupní napětí. Navíc velké $g_m/I_D$ dá největší zisk na proud [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).
- Cena silné inverze: větší $V_{DSAT}$, tedy menší napěťová rezerva [[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12).

**Zdroje k otázce**

- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=12), [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15), [[19, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=16), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).

### Proč poměr nedělat délkou L?

> **⚡ Rychlá odpověď**
>
> Efektivní délka se liší o konstantu [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3) a $V_{TH}$ závisí na L *[mimo podklady předmětu]*, takže poměr nesedí [[18, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22). Stejné jednotky se zkreslí stejně [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28).

**Zkratky:** $V_{TH}$, $V_T$ = prahové napětí

**📝 Vysvětlení**

Skutečný rozměr je $L-\Delta L$ [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3). Pro L = 1 a 2 µm a $\Delta L$ = 0,1 µm vyjde poměr $1{,}9/0{,}9=2{,}11$ místo 2 *[vlastní odvození podle* [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3)*]*. Pět stejných jednotek proti jedné má poměr přesně 5, protože se $\Delta W$ i $\Delta L$ vykrátí [[3, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28)
- [16] *Model tranzistoru MOSFET*: [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3)
- [18] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[18, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).

### Co se stane, když $V_{OUT}$ zrcadla klesne pod minimum?

> **⚡ Rychlá odpověď**
>
> Kaskoda nebo výstupní tranzistor přejde do triody, $R_{out}$ se zhroutí a proud klesá [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21).

**Zkratky:** $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²) · $V_{TH}$, $V_T$ = prahové napětí · $V_{ON}$ = saturační napětí tranzistoru, totéž co $V_{DSAT}$

**📝 Vysvětlení**

Minimum jednoduchého zrcadla je $V_{DSAT}=\sqrt{\frac{2I_D}{K'S}}$ [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), kaskody $V_T+2V_{ON}$ [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31). U kaskody nejdřív vypadne horní tranzistor. Zrcadlo se pak chová jako jednoduché, a teprve při dalším poklesu proud výrazně spadne *[vlastní úvaha]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).

### Porovnej jednoduché, kaskódové a Wilsonovo zrcadlo.

> **⚡ Rychlá odpověď**
>
> | Zrcadlo | $r_{out}$ | $V_{OUT,min}$ |
> |---|---|---|
> | jednoduché | $r_{ds}$ | $V_{ON}$ [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31) |
> | kaskódové | $g_mr_{ds}^2$ | $V_T+2V_{ON}$ [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31) |
> | Wilsonovo | řádově totéž, asi polovina [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30) | $V_T+2V_{ON}$ (tabulka přednášky píše $2V_{ON}$ [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)) |

**Zkratky:** $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $V_{ON}$ = saturační napětí tranzistoru, totéž co $V_{DSAT}$ · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $V_{TH}$, $V_T$ = prahové napětí · $\lambda$ = modulace délky kanálu (1/V)

**📝 Vysvětlení**

- Kaskoda drží na dolním tranzistoru stálé $V_{DS}$, proto má malou chybu z $\lambda$ [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31).
- Wilson dosahuje velkého odporu zápornou zpětnou vazbou: dioda M2 snímá výstupní proud a řídí M1 [[18, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23), *[vlastní úvaha]*.
- Na zdroji výstupního tranzistoru Wilsona leží celé $V_{GS2}=V_T+V_{ON}$, proto ze zapojení plyne $V_T+2V_{ON}$ *[vlastní odvození podle* [[18, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*]*. U zkoušky ukaž odvození a zmiň i hodnotu z tabulky [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)
- [18] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[18, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).

### Co se stane s proudem reference z odporu, když VDD vzroste o 10 %?

> **⚡ Rychlá odpověď**
>
> Vzroste taky asi o 10 % (citlivost ≈ 1) [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), proto se dělá bandgap [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3).

**Zkratky:** **VDD** = kladné napájení

**📝 Vysvětlení**

$I_{REF}=\frac{V_{DD}-V_{GS}}{R}$ [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8). Protože se $V_{GS}$ skoro nemění, je skutečná citlivost dokonce $\frac{V_{DD}}{V_{DD}-V_{GS}}$, tedy o něco **větší** než 1. Pro 2,5 V a $V_{GS}$ = 0,7 V vyjde asi 14 % *[vlastní odvození podle* [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)*]*. K tomu se přidá rozptyl odporu ±20 % [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).

### Jak vznikne poměr 1 : 0,5?

> **⚡ Rychlá odpověď**
>
> Dva stejné tranzistory v sérii se společným hradlem se chovají jako jeden s délkou 2L [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10).

**📝 Vysvětlení**

Dolní tranzistor je v triodě, horní v saturaci a dohromady mají $W/(2L)$, tedy poloviční proud [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10). Zůstávají přitom stejné jednotky, takže shoda je dobrá. Druhá možnost: dvě jednotky v referenci a jedna na výstupu, ta ale stojí dvojnásobný proud reference *[vlastní úvaha]*.

**Zdroje k otázce**

- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [3](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F03-proudova-zrcadla.md).

## Diferenční pár a OZ

### Odkud se bere plný zisk $g_mr_{out}$ u jednoduchého výstupu?

> **⚡ Rychlá odpověď**
>
> Zrcadlo převrátí proud druhé větve a přičte ho [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13); bez něj by byl zisk poloviční *[vlastní úvaha]*.

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci · $I_5$ = proud zdroje diferenčního páru (M5) · $\lambda$ = modulace délky kanálu (1/V)

**📝 Vysvětlení**

Při vstupu $\pm\frac{v_{id}}{2}$ je společný zdroj střídavá zem. M2 dá do výstupu $g_m\frac{v_{id}}2$ a M1 přes M3/M4 stejný proud ve stejném smyslu. Součet $g_mv_{id}$ teče do $r_{ds2}\parallel r_{ds4}$ [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), [[5, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26):

$$
A_v=g_{m1}(r_{ds2}\parallel r_{ds4})=\frac{2g_{m1}}{I_5(\lambda_2+\lambda_4)}
$$

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).

### Co omezuje ICMR?

> **⚡ Rychlá odpověď**
>
> Dole $V_{DSAT}$ zdroje a $V_{GS}$ páru, nahoře $V_{GS}$ zátěže a saturace páru [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27).

**Zkratky:** **ICMR** = rozsah souhlasného vstupního napětí (Input Common-Mode Range) · $V_{DSAT}$ = nejmenší $V_{DS}$, při kterém je tranzistor ještě v saturaci · $V_{TH}$, $V_T$ = prahové napětí · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · **VDD** = kladné napájení

**📝 Vysvětlení**

$$
V_{in(min)}=V_{SS}+V_{DS5(sat)}+V_{GS1},\qquad V_{in(max)}=V_{DD}-\lvert V_{GS3}\rvert+V_{T1}
$$

Do meze dosazuji nejhorší prahy: dole $V_{T1max}$, nahoře $\lvert V_{T3}\rvert_{max}$ a $V_{T1min}$ [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27). NMOS pár proto nezpracuje signál u země, PMOS pár u VDD [[19, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=21).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=27)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).

### Odvoď CMRR.

> **⚡ Rychlá odpověď**
>
> Pro souhlasný signál má každá polovina ve zdroji $2R_{ss}$, zisk je $\frac{Rg_m}{1+2g_mR_{ss}}$ [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8). Diferenční zisk je $Rg_m$ [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6) a poměr dá [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)
> $$CMRR\approx2g_mR_{ss}$$

**Zkratky:** **CMRR** = potlačení souhlasného signálu (Common-Mode Rejection Ratio) · $R_{ss}$ = výstupní odpor zdroje proudu páru · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S)

**📝 Vysvětlení**

- Zdroj $R_{ss}$ nese proud obou polovin, proto ho každá vidí jako dvojnásobný *[vlastní odvození podle* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)*]*.
- Diferenční signál společným zdrojem nehýbe, $R_{ss}$ se tam neuplatní *[vlastní úvaha]*.
- Zlepší ho větší odpor zdroje (delší L, kaskoda) a symetrie. Na vyšších kmitočtech klesá, protože zdroj přemostí parazitní kapacita *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=6), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).

### Proč je pětitranzistorový OTA stabilní bez kompenzace?

> **⚡ Rychlá odpověď**
>
> Má jediný uzel s velkou impedancí; dominantní pól dělá $C_L$ [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16).

**Zkratky:** **OTA** = transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud · $C_L$ = zatěžovací kapacita na výstupu · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S)

**📝 Vysvětlení**

Dominantní pól je $\frac{1}{r_{out}C_L}$ a jednotkový zisk leží na $\omega_T=\frac{g_m}{C_L}$ [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16). Zrcadlový pól $\frac{g_{m3}}{2C_{gs3}}$ je mnohem výš, protože dioda M3 má malý odpor $1/g_{m3}$ [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[5, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15). Větší $C_L$ tedy stabilitu zlepší *[vlastní úvaha]*.

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=14), [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=15)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [4](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F04-diferencni-par.md).

### Kdy potřebuji CMFB?

> **⚡ Rychlá odpověď**
>
> U plně diferenčního výstupu se zátěží z proudových zdrojů, jehož souhlasná úroveň není ničím určená [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12).

**Zkratky:** **CMFB** = zpětná vazba držící souhlasnou úroveň výstupů (Common-Mode Feedback)

**📝 Vysvětlení**

Horní a dolní proudové zdroje se nikdy přesně neshodnou. Rozdíl teče do velkého $r_{out}$ a oba výstupy odplavou k napájení *[vlastní úvaha]*. CMFB změří průměr výstupů, porovná ho s referencí a doladí proud zátěže [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39), *[mimo podklady předmětu]*. Diodová nebo zrcadlová zátěž si úroveň nastaví sama [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12).

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=12)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).

### Proč se 2. stupeň s malým $R_L$ nedá zachránit délkou L?

> **⚡ Rychlá odpověď**
>
> $r_{out}\approx R_L$ *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]*. Pomůže větší $g_m$ (proud) nebo výstupní sledovač [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37).

**Zkratky:** $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $r_{ds}$, $r_o$ = výstupní odpor tranzistoru v saturaci

**📝 Vysvětlení**

$A_{v2}=g_{m6}(r_{ds6}\parallel r_{ds7}\parallel R_L)$ *[vlastní odvození podle* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)*]* a nejmenší odpor rozhoduje. Ve cvičení s $R_L$ = 100 kΩ měl 2. stupeň zisk jen 2,3 (7,3 dB), ačkoli samotné tranzistory by daly mnohem víc *[vlastní výsledek, domácí úkol hw05]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).

### Jak vznikne systematický offset?

> **⚡ Rychlá odpověď**
>
> $V_{GS}$ 2. stupně neodpovídá napětí na diodě zátěže. Řeší se stejnou proudovou hustotou M6 a M3/M4 [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25):
> $$\frac{S_6}{S_4}=2\,\frac{S_7}{S_5}$$

**Zkratky:** $S$ = poměr rozměrů W/L daného tranzistoru · $I_6$ = proud 2. stupně (M6) · $I_5$ = proud zdroje diferenčního páru (M5)

**📝 Vysvětlení**

V klidu má být $V_{SG6}=V_{SG4}$. Pak je $I_6=\frac{S_6}{S_4}\cdot\frac{I_5}{2}$ [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25) a zároveň $I_7=\frac{S_7}{S_5}I_5$. Z rovnosti $I_6=I_7$ plyne podmínka [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25). Když neplatí, výstup bez zpětné vazby se přilepí k napájení. Vzniká i bez mismatche, na rozdíl od náhodného offsetu *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).

### Kde je na OZ neinvertující vstup?

> **⚡ Rychlá odpověď**
>
> Na straně páru, která vede přímo do STAGE1 (dvě inverze za sebou). V číslování přednášky je to **M2** [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24).

**Zkratky:** **OZ** = operační zesilovač · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · **OTA** = transkonduktanční zesilovač (Operational Transconductance Amplifier), výstupem je proud

**📝 Vysvětlení**

Hradlo M2 nahoru → výstup 1. stupně klesne → PMOS M6 se otevře víc → výstup stoupne *[vlastní odvození podle* [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)*]*. **Pozor:** u samotného OTA bez druhého stupně je to naopak, neinvertující je strana diody (M1) *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [5](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F05-dvoustupnovy-oz.md).

### Který požadavek určuje který tranzistor?

> **⚡ Rychlá odpověď**
>
> - SR → $I_5$ [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5)
> - GB → M1, M2 [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)
> - max. ICMR → M3, M4 [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6)
> - min. ICMR → M5 [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7)
> - PM a max. výstup → M6 [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9)
> - min. výstup → M7 [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9)

**Zkratky:** **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate) · $I_5$ = proud zdroje diferenčního páru (M5) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · **ICMR** = rozsah souhlasného vstupního napětí (Input Common-Mode Range) · **PM** = fázová bezpečnost (Phase Margin) · $C_C$ = kompenzační (Millerova) kapacita · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $S$ = poměr rozměrů W/L daného tranzistoru · $K'$ = technologická konstanta $\mu C_{ox}$ (A/V²) · $C_L$ = zatěžovací kapacita na výstupu · $I_6$ = proud 2. stupně (M6)

**📝 Vysvětlení**

- $I_5=SR\cdot C_C$ a $g_{m1}=GB\cdot C_C$, odtud $S_1=\frac{g_{m1}^2}{K_1'I_5}$ [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7). GB dosazuj v rad/s [[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11).
- $C_C>0{,}22C_L$ a $g_{m6}=10g_{m1}$ zajistí PM 60° [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12).
- $S_6=S_4\frac{g_{m6}}{g_{m4}}$ a $S_7=\frac{I_6}{I_5}S_5$ drží nulový systematický offset [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[6, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=11), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

### Jak zvětšíš zisk, aniž bys přidal stupeň?

> **⚡ Rychlá odpověď**
>
> Menší $I_5$ a $I_6$, větší $S_{1}$ a $S_6$, delší L, kaskody [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17), [[6, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30).

**Zkratky:** $I_5$ = proud zdroje diferenčního páru (M5) · $I_6$ = proud 2. stupně (M6) · $S$ = poměr rozměrů W/L daného tranzistoru · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $\lambda$ = modulace délky kanálu (1/V) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate)

**📝 Vysvětlení**

$$
A_v=\frac{2g_{m2}g_{m6}}{I_5(\lambda_2+\lambda_4)\,I_6(\lambda_6+\lambda_7)}
$$

Při pevných rozměrech je $g_m\propto\sqrt I$, takže $A_v\propto I^{-1}$ [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17). Menší proud ale sníží GB ($\propto\sqrt I$) i SR ($\propto I$) [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17). Delší L zmenší $\lambda$ [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14), přidá však kapacity [[3, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=9). Kaskoda ubere rozkmit [[6, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=32).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=9)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=8), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17), [[6, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30), [[6, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=32)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

## Kompenzace

### Vysvětli rozštěpení pólů.

> **⚡ Rychlá odpověď**
>
> $C_C$ se Millerovým jevem zvětší v uzlu 1. stupně (pól dolů) a na vysokých kmitočtech propojí drain a hradlo M6, takže výstup vidí odpor $1/g_{m6}$ (pól nahoru) [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20):
> $$p_1\approx-\frac{1}{g_{m6}R_IR_{II}C_C},\qquad p_2\approx-\frac{g_{m6}}{C_L}$$

**Zkratky:** $C_C$ = kompenzační (Millerova) kapacita · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $R_I$, $R_{II}$ = odpor na výstupu 1. a 2. stupně · $C_L$ = zatěžovací kapacita na výstupu · **PM** = fázová bezpečnost (Phase Margin) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth)

**📝 Vysvětlení**

- Bez kompenzace mají oba uzly velký odpor, póly leží blízko sebe a PM ≈ 0 [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21).
- V uzlu I se $C_C$ jeví jako $C_C(1+g_{m6}R_{II})$ *[vlastní odvození podle* [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20)*]*.
- Po rozštěpení je do průchodu nulou jen jeden pól a $GB=A_v\lvert p_1\rvert=\frac{g_{m1}}{C_C}$ [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

### Proč vadí nula v pravé polorovině?

> **⚡ Rychlá odpověď**
>
> Zvedá modul a ubírá fázi, tedy posune průchod nulou dál a zmenší PM *[vlastní úvaha]*. Leží na $z_1=+\frac{g_{m6}}{C_C}$ [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19).

**Zkratky:** **PM** = fázová bezpečnost (Phase Margin) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $C_C$ = kompenzační (Millerova) kapacita · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth)

**📝 Vysvětlení**

Vzniká přímou cestou signálu přes $C_C$ dopředu, která jde proti invertujícímu M6 [[5, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=18). Na kmitočtu nuly se oba proudy vyrovnají *[vlastní úvaha]*. Obrana podle přednášky: $g_{m6}=10g_{m1}$, nula je pak desetkrát nad GB [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12) a ubere jen 5,7° *[vlastní odvození podle* [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4)*]*. Běžně se přidá i odpor $R_Z=1/g_{m6}$ v sérii s $C_C$ *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=18), [[5, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=19)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

### Co udělá větší $C_L$ s jednostupňovým a dvoustupňovým OZ?

> **⚡ Rychlá odpověď**
>
> - **Jednostupňový:** na $C_L$ je dominantní pól; PM roste, GBW klesá [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16), *[vlastní úvaha]*.
> - **Dvoustupňový:** klesne $p_2$; PM klesá [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), *[vlastní úvaha]*.

**Zkratky:** $C_L$ = zatěžovací kapacita na výstupu · **OZ** = operační zesilovač · **PM** = fázová bezpečnost (Phase Margin) · **GBW** = totéž co GB, součin zisku a šířky pásma · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $C_C$ = kompenzační (Millerova) kapacita

**📝 Vysvětlení**

U jednostupňového je $GB=\frac{g_{m1}}{C_L}$ [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16), takže se průchod nulou vzdálí od vedlejších pólů. U dvoustupňového je $GB=\frac{g_{m1}}{C_C}$ [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21) a na $C_L$ skoro nezávisí, ale $p_2=-\frac{g_{m6}}{C_L}$ [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20) se k němu přiblíží. Oprava: větší $C_C$ nebo $g_{m6}$ [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17).

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=16)
- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

### Proč ne prostě větší $C_C$?

> **⚡ Rychlá odpověď**
>
> Klesne GBW i SR a roste plocha [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17).

**Zkratky:** $C_C$ = kompenzační (Millerova) kapacita · **GBW** = totéž co GB, součin zisku a šířky pásma · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate) · **GB** = součin zisku a šířky pásma = kmitočet jednotkového zisku (Gain-Bandwidth) · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S) · $I_5$ = proud zdroje diferenčního páru (M5) · $C_L$ = zatěžovací kapacita na výstupu

**📝 Vysvětlení**

$GB=\frac{g_{m1}}{C_C}$ a $SR=\frac{I_5}{C_C}$ [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26). Abych je udržel, musím zvětšit $g_{m1}$ i $I_5$, tedy spotřebu *[vlastní úvaha]*. Proto volím $C_C$ těsně nad mezí $0{,}22C_L$ s rezervou na parazity [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [6](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F06-kompenzace-stabilita.md).

## Bandgap (cvičení)

### Proč vyjde vždy asi 1,2 V?

> **⚡ Rychlá odpověď**
>
> Nulový teplotní koeficient nastane, když se součet rovná extrapolovanému napětí zakázaného pásu křemíku [[22]](https://en.wikipedia.org/wiki/Bandgap_voltage_reference) plus malý člen s $U_T$ *[mimo podklady předmětu]*.

**Zkratky:** $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $V_{BE}$ = napětí báze–emitor · **PTAT** = roste úměrně absolutní teplotě (Proportional To Absolute Temperature)

**📝 Vysvětlení**

$V_{REF}=V_{BE}+M\,U_T$ [[9, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10). $V_{BE}$ klesá asi o 2,2 mV/°C [[9, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10) a při extrapolaci k 0 K míří k $E_g/q$. PTAT člen přidá přesně tolik, kolik ubylo, takže součet zůstane u hodnoty pro 0 K [[22]](https://en.wikipedia.org/wiki/Bandgap_voltage_reference). Vychází $V_{REF}\approx\frac{E_g}{q}+(4+m)U_T\approx1{,}2$ V *[vztah je mimo podklady předmětu]*.

**Zdroje k otázce**

- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=10)
- [22] *Bandgap voltage reference*: [[22]](https://en.wikipedia.org/wiki/Bandgap_voltage_reference)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).

### Co dělá OZ v bandgapu?

> **⚡ Rychlá odpověď**
>
> Vyrovná kolektorová napětí, a tím proudy [[9, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=12), *[vlastní úvaha]*.

**Zkratky:** **OZ** = operační zesilovač · $\Delta V_{BE}$ = rozdíl napětí báze–emitor dvou tranzistorů · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $N$ = poměr ploch bipolárních tranzistorů

**📝 Vysvětlení**

Se stejnými odpory $R_3=R_4$ znamená stejné kolektorové napětí stejné proudy [[9, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=12). Potom platí $\Delta V_{BE}=U_T\ln N$ a tohle napětí leží na $R_2$ [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18). Vstup „+“ patří na kolektor Q1 (menší plocha), jinak by vazba byla kladná. Offset OZ proudy rozváží a přejde do výstupu *[vlastní úvaha]*.

**Zdroje k otázce**

- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=12), [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14), [[9, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).

### K čemu je startup?

> **⚡ Rychlá odpověď**
>
> Obvod má i stabilní stav s nulovým proudem. Startup ho z něj vyvede a potom se odpojí *[mimo podklady předmětu]*.

**Zkratky:** **OZ** = operační zesilovač · **VDD** = kladné napájení

**📝 Vysvětlení**

Bez proudu jsou obě větve stejné, OZ vidí nulový rozdíl a nic ho nenutí se pohnout *[mimo podklady předmětu]*. Ve cvičení se náběh řešil jen počáteční podmínkou v simulaci [[14, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=18), což rozběh skutečného čipu **neprokazuje**. Ověřuje se rampou VDD bez počáteční podmínky, pomalou i rychlou, ve všech corners *[vlastní úvaha]*.

**Zdroje k otázce**

- [14] BARRI, D. *Bandgap Reference (BGR) Theory + Simulation*: [[14, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).

### Závisí výstup na absolutní hodnotě odporů?

> **⚡ Rychlá odpověď**
>
> V prvním řádu ne, jen na poměru. Mění se proud a s ním slabě $V_{BE}$ *[vlastní odvození podle* [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14)*]*.

**Zkratky:** $V_{BE}$ = napětí báze–emitor · $U_T$ = teplotní napětí $kT/q$, asi 25,9 mV při 300 K · $N$ = poměr ploch bipolárních tranzistorů

**📝 Vysvětlení**

$$
V_{BGR}=V_{BE1}+2\frac{R_1}{R_2}U_T\ln N
$$

Změna všech odporů o +20 % sníží proud o 17 %, a $V_{BE}$ tedy klesne o $U_T\ln1{,}2\approx4{,}7$ mV *[vlastní odvození podle* [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14)*]*. Odpory se skládají ze stejných jednotek, aby seděl poměr [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), *[vlastní úvaha]*.

**Zdroje k otázce**

- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=14)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).

### Proč je teplotní křivka bandgapu parabola?

> **⚡ Rychlá odpověď**
>
> Vyruší se jen lineární člen [[22]](https://en.wikipedia.org/wiki/Bandgap_voltage_reference), v $V_{BE}$ zůstane $T\ln T$ *[mimo podklady předmětu]*.

**Zkratky:** $V_{BE}$ = napětí báze–emitor · **CTAT** = s teplotou klesá (Complementary To Absolute Temperature) · **PTAT** = roste úměrně absolutní teplotě (Proportional To Absolute Temperature)

**📝 Vysvětlení**

Vrchol leží tam, kde se sklony CTAT a PTAT právě rovnají [[9, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=15). Ve cvičení vyšel u 38 °C se změnou 2,5 mV přes −40 až 125 °C, tedy 12,6 ppm/°C [[14, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=17), *[vlastní výsledek, domácí úkol hw08]*. Když vrchol není uprostřed: výstup s teplotou klesá → zvětšit $R_1$, roste → zmenšit $R_1$ *[vlastní úvaha]*.

**Zdroje k otázce**

- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=15)
- [14] BARRI, D. *Bandgap Reference (BGR) Theory + Simulation*: [[14, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C08-bandgap.pdf&page=17)
- [22] *Bandgap voltage reference*: [[22]](https://en.wikipedia.org/wiki/Bandgap_voltage_reference)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md).

## Šum, layout, verifikace

### Jak snížit 1/f šum?

> **⚡ Rychlá odpověď**
>
> Větší WL, PMOS vstup, chopper [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23), *[mimo podklady předmětu]*.

**Zkratky:** **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · $K_f$ = konstanta blikavého šumu · $g_m$ = transkonduktance: změna proudu na změnu $V_{GS}$ (S)

**📝 Vysvětlení**

Hustota je $\frac{K_f}{C_{ox}WL}\cdot\frac1f$, takže rozhoduje **plocha**, ne proud *[vlastní odvození podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)*]*. PMOS mívá menší $K_f$. Chopper přesune signál na vyšší kmitočet, kde už 1/f šum není, a tím potlačí i offset *[mimo podklady předmětu]*. Tepelný šum se naopak snižuje větším $g_m$ vstupu [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Zdroje k otázce**

- [16] *Model tranzistoru MOSFET*: [[16, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=23)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [8](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F08-sum.md).

### Co ABBA neodstraní?

> **⚡ Rychlá odpověď**
>
> Náhodný mismatch a gradienty vyššího řádu [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14).

**Zkratky:** **ABBA** = prokládání se společným těžištěm obou tranzistorů · $V_{TH}$, $V_T$ = prahové napětí · $A_{VT}$ = Pelgromova konstanta technologie (mV·µm)

**📝 Vysvětlení**

ABBA má shodná těžiště, takže se vyruší lineární gradient: pozice A = 0 + 3, B = 1 + 2 [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29). Kvadratický gradient už ne ($0+9\ne1+4$) *[vlastní odvození podle* [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)*]*. Náhodný mismatch klesá jen s plochou, $\sigma(\Delta V_{TH})=\frac{A_{VT}}{\sqrt{WL}}$: poloviční σ stojí čtyřnásobnou plochu [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14), [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).

### Proč dummy a kam připojit?

> **⚡ Rychlá odpověď**
>
> Stejné okolí krajních prstů; na VSS/VDD, aby byly zavřené a neplavaly [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30).

**Zkratky:** **VSS** = záporné napájení nebo zem · **VDD** = kladné napájení · **STI** = izolační příkop z oxidu (Shallow Trench Isolation) · **NMOS** = MOSFET s kanálem typu N, vede při kladném $V_{GS}$ · **VSSA** = zem analogové části · **PMOS** = MOSFET s kanálem typu P, vede při záporném $V_{GS}$ · **VDDA** = kladné napájení analogové části · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic)

**📝 Vysvětlení**

Krajní prst se jinak leptá a má jiné mechanické napětí od STI [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34). Dummy tuhle roli převezme. NMOS dummy má všechny vývody na VSSA, PMOS na VDDA [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30), *[mimo podklady předmětu]*. Musí být i ve schématu, jinak neprojde LVS [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6), [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24). Cena je plocha a trocha parazitní kapacity *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=6), [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=30), [[15, s. 34]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=34)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).

### Kde je u anténního efektu chyba a jak ji opravíš?

> **⚡ Rychlá odpověď**
>
> Dlouhý kov připojený jen k hradlu; dioda nebo přeskok do vyššího kovu u hradla [[20]](https://en.wikipedia.org/wiki/Antenna_effect), [[15, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=43).

**📝 Vysvětlení**

Při plazmovém leptání sbírá kov náboj a ten projde tenkým oxidem [[20]](https://en.wikipedia.org/wiki/Antenna_effect). Kontroluje se poměr plochy kovu k ploše hradla [[20]](https://en.wikipedia.org/wiki/Antenna_effect). Přeskok pomůže proto, že v době leptání nižšího kovu ještě dlouhá část k hradlu připojená není [[20]](https://en.wikipedia.org/wiki/Antenna_effect). Dioda je v provozu v závěru a náboj odvede do substrátu [[20]](https://en.wikipedia.org/wiki/Antenna_effect), *[vlastní úvaha]*.

**Zdroje k otázce**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=43)
- [20] *Antenna effect*: [[20]](https://en.wikipedia.org/wiki/Antenna_effect)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).

### Co je WPE a proč víc vadí páru?

> **⚡ Rychlá odpověď**
>
> Posun $V_{TH}$ u hrany jámy; u páru jde rozdíl $V_{TH}$ přímo do offsetu [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17).

**Zkratky:** **WPE** = vliv blízké hrany jámy na práh (Well Proximity Effect) · $V_{TH}$, $V_T$ = prahové napětí

**📝 Vysvětlení**

Ionty se při implantaci jámy odrazí od hrany rezistu a přidají dotaci u kraje [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32). Ve vzdálenosti 0,2 µm je posun až asi 50 mV, nad 3 µm skoro nula [[15, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=33). Ve cvičení proto zrcadla drží odstup aspoň 3 µm a diferenční pár 5 µm [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13).

**Zdroje k otázce**

- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=13), [[15, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=32), [[15, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=33)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [9](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F09-layout.md).

### DRC je čisté, LVS ne. Co to znamená?

> **⚡ Rychlá odpověď**
>
> Layout je vyrobitelný, ale není to obvod ze schématu: hledej zkrat, rozpojení, parametry, piny [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24).

**Zkratky:** **DRC** = kontrola návrhových pravidel (Design Rule Check) · **LVS** = porovnání layoutu se schématem (Layout vs. Schematic)

**📝 Vysvětlení**

DRC zná jen geometrii, schéma nevidí [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22). LVS rozpozná součástky z vrstev, sestaví netlist a porovná ho se schématem včetně W/L a počtu prstů [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24). Častá příčina je dummy nebo anténní dioda, která ve schématu chybí, a chybějící popisek pinu [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24), *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=22), [[2, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=24)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).

### Co ti ukáže post-layout simulace?

> **⚡ Rychlá odpověď**
>
> Vliv parazitních R a C: menší PM a GBW, offset, přeslechy [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26).

**Zkratky:** **PM** = fázová bezpečnost (Phase Margin) · **GBW** = totéž co GB, součin zisku a šířky pásma · **OZ** = operační zesilovač · **AC** = střídavý, malosignálový (Alternating Current) · **SR** = rychlost přeběhu výstupu, V/µs (Slew Rate)

**📝 Vysvětlení**

Kapacita na výstupu 1. stupně a na výstupu OZ posune póly, nesymetrické odpory v přívodech source přidají offset *[vlastní úvaha]*. Opakuje se AC i tran: póly, PM, SR nahoru i dolů, ustálení [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29). Výsledek se zapíše do stejné tabulky jako před layoutem [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).

### Corners, nebo Monte Carlo?

> **⚡ Rychlá odpověď**
>
> Corners pro globální extrémy, Monte Carlo pro mismatch a výtěžnost. Potřebuji obojí [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10).

**Zkratky:** **FS** = NMOS rychlý, PMOS pomalý · **PM** = fázová bezpečnost (Phase Margin) · **SS** = NMOS i PMOS pomalé (slow)

**📝 Vysvětlení**

- Corner změní všechny tranzistory stejně, takže **offset neukáže** *[vlastní úvaha]*.
- Monte Carlo mění každý prvek zvlášť a dá rozdělení: ±3σ obsahuje 99,7 % kusů [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), *[mimo podklady předmětu]*.
- Každý parametr má jiný nejhorší corner. V přednášce klesl zisk ze 101,5 na 52,7 dB při −30 °C, 2,4 V a FS, zatímco nejmenší PM 26,4° vyšla při 125 °C a SS [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md).

### Pět pravidel DRC?

> **⚡ Rychlá odpověď**
>
> Width, space, enclosure, overlap, extension [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23).

**Zkratky:** **DRC** = kontrola návrhových pravidel (Design Rule Check)

**📝 Vysvětlení**

- **width:** nejmenší šířka, jinak se vodič přeruší [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), *[mimo podklady předmětu]*
- **space:** nejmenší mezera, jinak zkrat [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), *[mimo podklady předmětu]*
- **enclosure:** kov obklopuje kontakt ze všech stran [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)
- **overlap:** překryv dvou vrstev [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)
- **extension:** poly přesahuje přes difúzi, jinak zkrat drain–source [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23), *[mimo podklady předmětu]*

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).

### Proč se testuje už na waferu?

> **⚡ Rychlá odpověď**
>
> Vadné čipy se nepouzdří, pouzdro a test něco stojí [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28), *[vlastní úvaha]*.

**📝 Vysvětlení**

Měří se hroty na testovacích ploškách [[2, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29), dobré čipy se po zapouzdření testují znovu *[mimo podklady předmětu]*. Test se navrhuje současně s čipem a musí být rychlý, protože čas testeru je součást ceny [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28). Charakterizace je něco jiného: podrobné měření několika kusů přes teplotu a napájení [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=28), [[2, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [10](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F10-verifikace-skill-assertions.md).

## Assertions (přednáška Šťastný)

### Co je assertion a co s ní udělá syntéza?

> **⚡ Rychlá odpověď**
>
> Vždy platné tvrzení v návrhu; syntéza ho ignoruje [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12).

**Zkratky:** **PSL** = jazyk pro zápis vlastností návrhu (Property Specification Language)

**📝 Vysvětlení**

Zachycuje vlastnost ze specifikace ve spustitelné podobě a hlásí porušení hned u zdroje (*fail fast*) [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12). Příklad v PSL: `-- psl assert never (write='1' and full='1') @rising_edge(clk);` [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23). Nepřidá žádnou logiku ani plochu, jen zpomalí simulaci nejvýš o 15–30 % [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12), [[7, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=32).

**Zdroje k otázce**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=12), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 32]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=32)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

### Black box proti white box?

> **⚡ Rychlá odpověď**
>
> Black box vidí jen výstupy, chyba se tam musí dostat. White box kontroluje vnitřní stavy [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10).

**📝 Vysvětlení**

Chyba uvnitř se na výstup může dostat pozdě nebo vůbec, a potom se musí zpětně trasovat [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9). Některé se na funkci neprojeví nikdy, třeba nefunkční vypínání hodin [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9). White box zlepší pozorovatelnost a řiditelnost [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10).

**Zdroje k otázce**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=9), [[7, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=10)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

### Jaký je rozdíl mezi `assert`, `assume` a `cover`?

> **⚡ Rychlá odpověď**
>
> - `assert`: kontroluj [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24)
> - `assume`: předpokládej (formální nástroj) [[7, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=25)
> - `cover`: změř, že se to stalo [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24)

**Zkratky:** **FIFO** = fronta, první dovnitř, první ven (First In, First Out)

**📝 Vysvětlení**

U FIFO: `assert` hlídá, že se nezapisuje do plné [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23); `assume` řekne formálnímu nástroji, že okolí takový zápis nepošle [[7, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=25); `cover` ověří, že stav „plno“ vůbec nastal [[7, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=19). Bez `cover` může assertion projít jen proto, že se nikdy nespustila [[7, s. 45]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45).

**Zdroje k otázce**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=19), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=24), [[7, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=25), [[7, s. 45]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

### Je 100 % code coverage důkaz správnosti?

> **⚡ Rychlá odpověď**
>
> Ne, říká jen, že se kód vykonal. Chybějící funkci neodhalí; k tomu je funkční pokrytí [[7, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42), [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43).

**Zkratky:** **FSM** = stavový automat (Finite State Machine)

**📝 Vysvětlení**

Code, FSM, expression a toggle coverage měří **implementaci** a nástroj je spočítá sám [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43), [[7, s. 45]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45). Funkční pokrytí se píše ručně podle specifikace a ptá se, zda nastaly všechny důležité situace [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43). Vykonaný řádek navíc nemusel nikdo zkontrolovat *[vlastní úvaha]*.

**Zdroje k otázce**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=42), [[7, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=43), [[7, s. 45]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

### Co je constrained random verification?

> **⚡ Rychlá odpověď**
>
> Náhodné stimuly v povolených mezích, model a komparátor, funkční pokrytí; opakovatelnost přes semínko [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38), [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39), [[7, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41).

**📝 Vysvětlení**

Deterministický test ověří jen to, co verifikátora napadlo [[7, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=36). Náhodné stimuly najdou i nečekané okrajové případy [[7, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40). Pokrytí řekne, co se ještě nevyzkoušelo; pak přidám běhy, upravím omezení nebo dopíšu ruční test [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39). Nevýhoda je složitější prostředí a větší počáteční investice [[7, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40).

**Zdroje k otázce**

- [7] ŠŤASTNÝ, J. *Assertions: Pokročilé techniky verifikace číslicových obvodů*: [[7, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=36), [[7, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=38), [[7, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=39), [[7, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=40), [[7, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P07-assertions-stastny.pdf&page=41)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md). Kapitola na wiki: [15](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F15-assertions.md).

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
