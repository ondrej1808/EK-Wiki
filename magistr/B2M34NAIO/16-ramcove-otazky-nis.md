# 16 – Rámcové otázky NIS (2020) s odpověďmi

> [!note] Odkud otázky jsou
>
> 39 rámcových otázek k předchozímu předmětu **B2M34NIS** (Návrh integrovaných systémů), soubor z 13. 5. 2020. Nejsou to oficiální otázky k NAIO, ale látka se z velké části kryje a přednášky vede stejný vyučující. Odpovědi jsou z letošních podkladů NAIO.

**Jak se učit:** odpověz nahlas a s tužkou, potom porovnej. U otázek „Nakreslete“ kresli zpaměti. Číslo v hranaté závorce je zdroj ze [seznamu literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md) a strana, klepnutím ji otevřeš.

**Animace:** u 13 otázek je schéma vedle průběhů z LTspice. Kuličky ve schématu jsou tekoucí proud, kuličky na stupnicích a křivkách ukazují napětí ve stejném okamžiku. Tranzistory mají $K_N'$ = 110 µA/V² a $K_P'$ = 50 µA/V² z příkladu [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), prahové napětí ±0,7 V, $\lambda$ (0,04 a 0,05 V⁻¹) a parazitní kapacity jsem zvolil *[vlastní odhad]*. V PDF animace nejsou.

**Co v letošních přednáškách chybí:** otázka 33 (MOS spínač) celá a u otázky 39 auto-zero, chopper a dostavení. Odpovědi jsou označené *[mimo podklady předmětu]*.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **NIS** | předchozí předmět Návrh integrovaných systémů (B2M34NIS) |
| **NAIO** | předmět Návrh analogových integrovaných obvodů (B2M34NAIO) |
| **MOS** | struktura kov, oxid, polovodič; zkráceně i tranzistor MOSFET (Metal-Oxide-Semiconductor) |
| **NAND** | hradlo s negovaným součinem (NOT AND) |
| **XOR** | výlučný součet, 1 při různých vstupech |
| **NMOS** | MOSFET s kanálem typu N, vede při kladném $V_{GS}$ |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **TT** | oba typy tranzistorů typické |
| **SS** | NMOS i PMOS pomalé (slow) |
| **FF** | NMOS i PMOS rychlé (fast) |
| **SF** | NMOS pomalý, PMOS rychlý |
| **FS** | NMOS rychlý, PMOS pomalý |
| **FDFC** | plně diferenční skládaná kaskoda (Fully Differential Folded Cascode) |
| **IO** | integrovaný obvod |

## 1–6 Integrované obvody a ASIC

### 1. Proč se mám učit navrhovat integrované obvody?

> **⚡ Rychlá odpověď**
>
> Čipy jsou základ dnešní elektroniky a hnací síla ostatních oborů, profese je dlouhodobě žádaná a dobře placená [[1, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=8). Integrace dává vyšší rychlost, menší spotřebu, menší náklady na funkci a nižší hmotnost [[1, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=13).

**📝 Vysvětlení**

- **Nahradit se nedají:** svět se bez čipů neobejde [[1, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=8). Najdeš je v počítačích, komunikaci, autech, průmyslu i spotřební elektronice [[1, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=12).
- **Analog zůstává potřeba:** skutečný svět je spojitý, takže senzory, převodníky a napájení se číslicově nahradit nedají *[vlastní úvaha]*.
- **Pro inženýra:** kdo rozumí návrhu, pozná i meze hotových obvodů a umí je správně vybrat *[vlastní úvaha]*.
- **Nevýhody integrace** (přednáška nechává otazníky [[1, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=13)): drahý vývoj, dlouhá výroba a oprava znamená nové masky *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] JAKOVENKO, J. *Návrh analogových integrovaných obvodů B2M34NAIO*: [[1, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=8), [[1, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=12), [[1, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P01-uvod-opakovani.pdf&page=13)

### 2. Co jsou obvody ASIC, jaké druhy známe?

> **⚡ Rychlá odpověď**
>
> **ASIC** je integrovaný obvod navržený pro konkrétní použití. Druhy: **plně zákaznické obvody, hradlová pole, standardní buňky a programovatelné obvody** [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35).

**Zkratky:** **ASIC** = zákaznický integrovaný obvod (Application-Specific IC) · **FPGA** = programovatelné hradlové pole (Field-Programmable Gate Array)

**📝 Vysvětlení**

| Druh | Co se dělá na míru | Vyplatí se |
|---|---|---|
| plně zákaznický | celá topologie, všechny vrstvy | velké série |
| standardní buňky | umístění a propojení knihovních buněk, vyrábí se všechny vrstvy | velké série |
| hradlové pole | jen propojení (metalizace) | střední série |
| programovatelný (FPGA) | nic, jen se naprogramuje | malé série |

Tabulka podle [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68).

- **Kritéria volby:** počet kusů, cena za kus, počet zákazníků [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35), dále rychlost návrhu i obvodu a složitost [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73).
- **Pomůcka:** ptej se, kolik masek se vyrábí jen pro mě. Všechny, jen kovy, nebo žádná *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=35), [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), [[2, s. 73]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=73)

### 3. Charakterizujte plně zákaznické obvody z hlediska pracnosti návrhu, doby návrhu, integrace systému a ceny.

> **⚡ Rychlá odpověď**
>
> Největší pracnost, nejdelší návrh i výroba, **nejlepší využití plochy a výkon**, levné jen ve velkých sériích [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36).

**📝 Vysvětlení**

| Hledisko | Plně zákaznický obvod |
|---|---|
| Pracnost | největší: ruční návrh všech vrstev |
| Doba | dlouhý návrh i technologická realizace |
| Integrace | nejlepší: účinné využití plochy, analog a číslicová část na jednom čipu |
| Cena | levné pouze ve velkých sériích |
| Příklady | analogové obvody, mikroprocesory, paměti, převodníky |

Všechny řádky jsou z [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36), stupňování „největší“ a „nejlepší“ je *[vlastní úvaha]*.

- **Volnost:** omezují mě jen návrhová pravidla [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36).
- **Proč ne hotové bloky:** byly by pomalejší a měly by větší spotřebu [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=36)

### 4. Charakterizujte hradlová pole z hlediska pracnosti návrhu, doby návrhu a ceny. Jak probíhá technologická realizace?

> **⚡ Rychlá odpověď**
>
> Hotové čipy s polem tranzistorů, na míru se dělá **jen metalizace**. Malá pracnost, rychlá výroba, levné ve středních sériích [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38). Realizace má dvě fáze: 1. základní struktura na sklad, 2. zákaznická metalizace a pouzdření [[2, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=39).

**Zkratky:** **PLA** = Programmable Logic Array · **RAM** = paměť pro čtení i zápis · **ALU** = aritmeticko-logická jednotka · **I/O** = vstupní a výstupní

**📝 Vysvětlení**

| Hledisko | Hradlové pole |
|---|---|
| Pracnost | menší: řeším jen rozmístění a propojení |
| Doba | krátká, čipy jsou předem vyrobené |
| Cena | levné ve středních sériích |
| Velikost | 100 až 1 M hradel, nehodí se pro RAM, PLA, ALU |

Vlastnosti podle [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), slovní hodnocení pracnosti je *[vlastní úvaha]*.

**Technologická realizace** [[2, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=39):

1. Výrobce navrhne základní strukturu, vyrobí masky a čipy až do stádia metalizace a uloží je na sklad [[2, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=39).
2. Zákazník udělá logický návrh, simulaci, rozmístění a propojení [[2, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=39).
3. Výrobce udělá masky propojení, metalizaci, pouzdření a testování [[2, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=39).

- **Stavba pole:** uprostřed vnitřní buňky a propojovací kanály, po obvodu I/O buňky [[2, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=40).
- **Sea-of-gates:** varianta bez kanálů, 1 M až 1 G hradel, zvládne i RAM a ALU [[2, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=41).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=38), [[2, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=39), [[2, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=40), [[2, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=41)

### 5. Charakterizujte standardní buňky z hlediska pracnosti návrhu, doby návrhu, integrace systému a ceny.

> **⚡ Rychlá odpověď**
>
> Skládám **hotové buňky z knihovny**: návrh je rychlejší než plně zákaznický, ale vyrábějí se všechny vrstvy. Dlouhá výroba, dobrá integrace, levné ve velkých sériích [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47).

**Zkratky:** **RAM** = paměť pro čtení i zápis · **ALU** = aritmeticko-logická jednotka · **OZ** = operační zesilovač

**📝 Vysvětlení**

| Hledisko | Standardní buňky |
|---|---|
| Pracnost | střední: umístění a propojení hotových buněk |
| Doba | návrh kratší, výroba dlouhá (celý proces) |
| Integrace | na menší ploše než hradlové pole (1 : 4), i RAM a ALU bloky |
| Cena | levné ve velkých sériích |

Podle [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47) a [[2, s. 48]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=48), stupeň „střední“ je *[vlastní úvaha]*.

- **Stejná výška buněk:** proto jdou snadno skládat do řad [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47).
- **Knihovna:** ke každé buňce je datasheet s funkcí, plochou, zpožděním a zátěží. Je to obdoba návrhu na plošném spoji [[2, s. 49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=49).
- Buňky mohou být číslicové i analogové, třeba NAND, OZ nebo převodník [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 47]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=47), [[2, s. 48]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=48), [[2, s. 49]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=49)

### 6. Charakterizujte programovatelné obvody z hlediska pracnosti návrhu, doby návrhu, integrace systému a ceny. Jaké druhy programovatelných obvodů znáte?

> **⚡ Rychlá odpověď**
>
> Nejmenší pracnost a nejkratší doba, protože **odpadá výroba**. Levné pro malé série, ale pomalejší než ASIC [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68). Druhy: **PROM, PAL, PLA, FPGA** [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53).

**Zkratky:** **ASIC** = zákaznický integrovaný obvod (Application-Specific IC) · **FPGA** = programovatelné hradlové pole (Field-Programmable Gate Array) · **PROM** = programovatelná paměť (Programmable Read-Only Memory) · **PAL** = Programmable Array Logic · **PLA** = Programmable Logic Array · **EPROM** = paměť mazaná UV zářením (Erasable PROM) · **EEPROM** = elektricky mazatelná paměť (Electrically Erasable PROM) · **CLB** = konfigurovatelný logický blok

**📝 Vysvětlení**

| Hledisko | Programovatelný obvod |
|---|---|
| Pracnost | nejmenší: jen logický návrh a naprogramování |
| Doba | krátký návrh i realizace |
| Integrace | velká (velké čipy), ale horší využití plochy a nižší hodinový kmitočet |
| Cena | levné pro malé série, drahý kus |

Podle [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), využití plochy a cena kusu jsou *[vlastní úvaha]*.

- **PROM, PAL, PLA:** matice AND a za ní matice OR, funkce se tvoří propojkami [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53).
- **FPGA:** logické bloky CLB, mezi nimi kanály a programovatelné propojovací matice [[2, s. 69]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=69).
- **Čím se programují:** bipolární technologie, nebo unipolární s EPROM, EEPROM či Flash buňkami [[2, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=54).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 53]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=53), [[2, s. 54]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=54), [[2, s. 68]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=68), [[2, s. 69]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=69)

## 7–11 Paměťové struktury a programovatelná logika

### 7. Nakreslete řez strukturou EPROM. Jak se programuje a jak maže?

> **⚡ Rychlá odpověď**
>
> Tranzistor se **dvěma hradly**, spodní je plovoucí a izolované oxidem [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55). **Programuje se lavinovou injekcí elektronů** při asi 20 V, **maže ultrafialovým zářením** [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).
> 
> ![Řez strukturou EPROM](magistr/B2M34NAIO/img/nis-eprom.svg)
> 
> *Překresleno podle: [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56)*

**Zkratky:** **EPROM** = paměť mazaná UV zářením (Erasable PROM) · **UV** = ultrafialové

**📝 Vysvětlení**

- **Programování:** na řídicím hradle a drainu je 20 V, elektrony získají energii a přeskočí přes oxid na plovoucí hradlo [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).
- **Uchování:** po odpojení napětí náboj zůstane, protože hradlo je celé v izolantu [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).
- **Čtení:** záporný náboj zvýší prahové napětí, takže se tranzistor při běžném napětí neotevře [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56).
- **Mazání:** UV záření dodá elektronům energii k úniku. Maže se celý čip najednou, přes okénko v pouzdře *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 55]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=55), [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56)

### 8. Nakreslete řez strukturou EEPROM. Jak se programuje a jak maže?

> **⚡ Rychlá odpověď**
>
> Také plovoucí hradlo, ale nad drainem má **velmi tenký oxid**. Elektrony jím **tunelují oběma směry**, takže se programuje i maže **elektricky** [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57). Na bit jsou dva tranzistory [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58).
> 
> ![Řez strukturou EEPROM](magistr/B2M34NAIO/img/nis-eeprom.svg)
> 
> *Překresleno podle: [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57)*

**Zkratky:** **EPROM** = paměť mazaná UV zářením (Erasable PROM) · **EEPROM** = elektricky mazatelná paměť (Electrically Erasable PROM) · **UV** = ultrafialové

**📝 Vysvětlení**

- **Zápis a mazání:** rozhoduje směr napětí mezi hradlem a drainem. Proud začne téct až od určitého napětí v obou polaritách, proto je charakteristika na slidu souměrná [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57).
- **Proč dva tranzistory:** prahové napětí se nedá přesně nastavit, a proto řádek vybírá druhý, adresovací tranzistor [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58).
- **Flash:** programuje se od drainu a maže přes tenký oxid do source [[2, s. 59]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=59).
- **Tloušťky:** slide uvádí 2 až 3 nm a 1 nm [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57). Běžně bývá tunelový oxid kolem 10 nm, takže jde nejspíš o chybu řádu *[mimo podklady předmětu]*.

| | EPROM | EEPROM |
|---|---|---|
| Zápis | lavinová injekce | tunelování |
| Mazání | UV zářením | elektricky |
| Tranzistorů na bit | 1 | 2 |

Porovnání podle [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57), [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 56]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=57), [[2, s. 58]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=58), [[2, s. 59]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=59)

### 9. Co je struktura PROM? Nakreslete, charakterizujte.

> **⚡ Rychlá odpověď**
>
> **Pevná matice AND, programovatelná matice OR.** Výhodná jen tehdy, když se využijí všechny kombinace vstupů, třeba převodníky kódů [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65).
> 
> ![Struktura PROM pro dva vstupy](magistr/B2M34NAIO/img/nis-prom.svg)
> 
> *Zjednodušeno podle: [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65)*

**Zkratky:** **PROM** = programovatelná paměť (Programmable Read-Only Memory)

**📝 Vysvětlení**

- **Matice AND je úplný dekodér:** pro $n$ vstupů má $2^n$ řádků, každý pro jednu kombinaci *[vlastní úvaha]*.
- **Matice OR:** propojkami vyberu, pro které kombinace má být výstup 1. Je to vlastně zapsaná pravdivostní tabulka *[vlastní úvaha]*.
- **Nevýhoda:** s každým dalším vstupem se matice zdvojnásobí *[vlastní úvaha]*.
- **Příklad XOR:** v obrázku nechám u $F_1$ propojky na druhém a třetím řádku, $F_1=\bar AB+A\bar B$ *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65)

### 10. Co je struktura PAL? Nakreslete, charakterizujte.

> **⚡ Rychlá odpověď**
>
> **Programovatelná matice AND, pevná matice OR.** Matice AND je mnohem menší než u PROM [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67).
> 
> ![Struktura PAL pro dva vstupy](magistr/B2M34NAIO/img/nis-pal.svg)
> 
> *Zjednodušeno podle: [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67)*

**Zkratky:** **PROM** = programovatelná paměť (Programmable Read-Only Memory) · **PAL** = Programmable Array Logic · **PLA** = Programmable Logic Array

**📝 Vysvětlení**

- **Proč menší:** nevytvářím všech $2^n$ kombinací, jen součiny, které funkce potřebuje *[vlastní úvaha]*.
- **Omezení:** každý výstup má pevně daný počet součinů, tady dva. Funkce s více součiny se nevejde *[vlastní úvaha]*.
- **Proti PLA:** pevná matice OR je jednodušší a rychlejší, ale součiny nejde sdílet mezi výstupy *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67)

### 11. Co je struktura PLA? Nakreslete, charakterizujte.

> **⚡ Rychlá odpověď**
>
> **Programovatelné obě matice, AND i OR.** Největší volnost, ale pro většinu použití nepraktická. Hodí se na složité stavové automaty [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62).
> 
> ![Struktura PLA pro dva vstupy](magistr/B2M34NAIO/img/nis-pla.svg)
> 
> *Zjednodušeno podle: [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62)*

**Zkratky:** **PROM** = programovatelná paměť (Programmable Read-Only Memory) · **PAL** = Programmable Array Logic · **PLA** = Programmable Logic Array

**📝 Vysvětlení**

- **Výhoda:** jeden součin může použít víc výstupů *[vlastní úvaha]*.
- **Nevýhoda:** dvě programovatelné matice jsou větší a pomalejší *[mimo podklady předmětu]*.
- **Provedení:** třeba v technologii pseudo-NMOS, kde matice tvoří tranzistory a zátěž je PMOS [[2, s. 63]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=63).

| | Matice AND | Matice OR |
|---|---|---|
| PROM | pevná | programovatelná |
| PAL | programovatelná | pevná |
| PLA | programovatelná | programovatelná |

Přehled podle [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 62]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=62), [[2, s. 63]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=63), [[2, s. 65]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=65), [[2, s. 67]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=67)

## 12–16 Proudová zrcadla

### 12. Nakreslete a vysvětlete princip jednoduchého proudového zrcadla. Čím jsou způsobeny chyby zrcadlení?

> **⚡ Rychlá odpověď**
>
> Tranzistor M1 zapojený jako dioda převede vstupní proud na $V_{GS}$. Stejné $V_{GS}$ má M2, a proto jím teče proud v poměru rozměrů [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4). **Chyby:** různé $V_{DS}$, rozdíl $K'$ a rozdíl $V_T$ [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7).
> 
> ![Jednoduché proudové zrcadlo](magistr/B2M34NAIO/img/nis-zrcadlo.svg)
> 
> *Překresleno podle: [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5)*

**📝 Vysvětlení**

$$
\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}\cdot\frac{1+\lambda V_{DS2}}{1+\lambda V_{DS1}}
$$

*Vztah plyne z rovnic pro oba tranzistory v saturaci* [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4)

| Chyba | Příčina | Co pomůže |
|---|---|---|
| různé $V_{DS}$ | modulace délky kanálu ($\lambda$) | delší L, kaskoda |
| rozdíl $V_T$ | rozptyl výroby | větší plocha, větší $V_{GS}-V_T$ |
| rozdíl $K'$, rozměrů | rozptyl výroby, layout | větší plocha, stejné jednotky |
| M2 mimo saturaci | příliš malé $V_{OUT}$ | $V_{OUT}>V_{GS}-V_T$ |

Příčiny [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), vliv layoutu [[3, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=10), sloupec „co pomůže“ je *[vlastní úvaha]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5), [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=10)

### 13. Nakreslete správný layout proudového zrcadla 1:3 tak, aby se minimalizovaly chyby vzniklé výrobní technologií.

> **⚡ Rychlá odpověď**
>
> Poměr udělám **počtem stejných jednotek**, prokládaně se **společným těžištěm**, se stejnou orientací a s **dummy** tranzistory kolem [[3, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12).
> 
> ![Layout zrcadla 1:3](magistr/B2M34NAIO/img/nis-layout-1-3.svg)
> 
> *Vlastní obrázek, rozšíření layoutu 1:2 z [[3, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12)*

**📝 Vysvětlení**

- **Proč 2 : 6 místo 1 : 3:** se dvěma jednotkami A padne těžiště A i B přesně do středu. Lineární gradient se tak vyruší v obou směrech *[vlastní úvaha]*.
- **Stejné jednotky:** poměr se nedělá jedním třikrát širším tranzistorem, protože by měl jiné okraje [[3, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11), *[vlastní úvaha]*.
- **Dummy:** krajní tranzistory by se jinak leptaly jinak než vnitřní [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28).
- **Propojení:** stejně dlouhé a široké přívody k source, stejné kontakty, dost kontaktů substrátu, krátké citlivé uzly [[3, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12).
- **Kdyby stačilo jednodušší řešení:** jedna řada dum B A B B dum. Je menší, ale těžiště se liší *[vlastní úvaha]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11), [[3, s. 12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=12)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28)

### 14. Čím je dán výstupní odpor jednoduchého proudového zrcadla, jak jej můžeme ovládat?

> **⚡ Rychlá odpověď**
>
> Je to odpor $r_{ds}$ výstupního tranzistoru. Zvětší ho **delší kanál** (menší $\lambda$) nebo **menší proud** [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8).

**🎬 Animace ze SPICE**

Obě zrcadla mají stejný poměr W/L. Zvedám $V_{OUT}$: u L = 1 µm proud stoupá, u L = 4 µm skoro ne. Při 4 V je to 55,8 µA proti 51,5 µA, chtěl jsem 50 µA.

![Zrcadlo s krátkým a dlouhým kanálem](magistr/B2M34NAIO/img/spice-zrcadlo-delka.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [zrcadlo-delka.cir](magistr/B2M34NAIO/spice/zrcadlo-delka.cir)*

**📝 Vysvětlení**

$$
r_{out}=r_{ds2}=\frac{1}{g_{ds2}}=\frac{V_A}{I_{D2}}=\frac{1}{\lambda I_{D2}}
$$

*Vztah z přednášky* [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)

- **Délka L:** $V_A$ roste přibližně úměrně s L [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18). Přednáška doporučuje aspoň $5L_{min}$ [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16).
- **Proud:** bývá zadaný, takže se dá měnit jen málokdy *[vlastní úvaha]*.
- **Zapojení:** odpory ve zdrojích [[3, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20), nebo kaskoda s odporem asi $g_mr_{ds}^2$ [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23).
- **Příklad:** 100 µA a $\lambda$ = 0,046 V⁻¹ dá 217 kΩ [[3, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=19).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16), [[3, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=19), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)

### 15. Nakreslete kaskodové zapojení proudového zrcadla. Jaký je výstupní odpor?

> **⚡ Rychlá odpověď**
>
> Dvě zrcadla nad sebou. $r_{out}\approx g_{m4}r_{ds4}r_{ds2}$, zaplatím za to větším minimálním výstupním napětím $V_T+2(V_{GS}-V_T)$ [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22). Platí v silné inverzi, kde $V_{DSAT}\approx V_{GS}-V_T$ *[vlastní úvaha]*.
> 
> ![Kaskodové proudové zrcadlo](magistr/B2M34NAIO/img/nis-kaskoda.svg)
> 
> *Překresleno podle: [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22)*

**🎬 Animace ze SPICE**

Jednoduchému zrcadlu proud s napětím roste (při 4 V 55,8 µA místo 50 µA), kaskoda drží 50,0 µA. Pod čárkovanou čarou už kaskoda nemá dost napětí.

![Jednoduché zrcadlo a kaskoda](magistr/B2M34NAIO/img/spice-kaskoda.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [kaskoda.cir](magistr/B2M34NAIO/spice/kaskoda.cir)*

**📝 Vysvětlení**

$$
\begin{gathered}
r_{out}=r_{ds4}\left[1+r_{ds2}(g_{m4}+g_{s4}+g_{ds4})\right]\\[6pt]
\approx g_{m4}\,r_{ds4}\,r_{ds2}
\end{gathered}
$$

*Přesný vztah* [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24), *$g_{s4}$ je vliv substrátu (body effect)*

- **Proč to funguje:** M4 drží na drainu M2 skoro stálé napětí, takže změna výstupu se na proud M2 nepřenese *[vlastní úvaha]*.
- **O kolik je lepší:** 10 až 100krát větší odpor než jednoduché zrcadlo [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21).
- **Nevýhoda:** větší minimální výstupní napětí, takže menší rozkmit *[vlastní úvaha]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21), [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22), [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24)

### 16. Nakreslete Wilsonovo zapojení proudového zrcadla.

> **⚡ Rychlá odpověď**
>
> Čtyři tranzistory. Dioda M2 je ve **výstupní** větvi, měří výstupní proud a přes M1 ho opravuje. Vzniká tak **záporná zpětná vazba** a velký výstupní odpor [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30).
> 
> ![Wilsonovo proudové zrcadlo](magistr/B2M34NAIO/img/nis-wilson.svg)
> 
> *Překresleno podle: [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30)*

**🎬 Animace ze SPICE**

Wilson drží 50,0 µA stejně jako kaskoda. Při malém $V_{OUT}$ ale nevede skoro nic, protože dole je dioda M2.

![Jednoduché zrcadlo a Wilson](magistr/B2M34NAIO/img/spice-wilson.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [wilson.cir](magistr/B2M34NAIO/spice/wilson.cir)*

**📝 Vysvětlení**

- **Zpětná vazba:** $I_{OUT}$ stoupne, stoupne $V_{GS2}$, M1 se víc otevře, hradlo M4 klesne a proud se vrátí *[vlastní úvaha]*.
- **Výstupní odpor:** řádu $g_mr_{ds}^2$, asi polovina kaskody [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30).
- **Proti kaskodě:** u kaskody je dolní dioda ve vstupní větvi (M1), u Wilsona ve výstupní (M2) [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30).

| | <span style="display:inline-block;width:120px"></span> |
|---|---|
| **Minimální výstupní napětí:** tabulka na slidu píše $2V_{ON}$ [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31). Ze zapojení ale vychází $V_T+2V_{ON}$, protože M2 je dioda *[vlastní úvaha]*. | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)

## 17–20 Zesilovací stupně a diferenční pár

### 17. Nakreslete zesilovač se společným sourcem s aktivní zátěží. Jaký je napěťový zisk?

> **⚡ Rychlá odpověď**
>
> Vstup na hradle, výstup na drainu. Aktivní zátěž je M2, který zrcadlí proud $I_{ref}$ z M3 [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35). $A_V=-g_{m1}(r_{ds1}\parallel r_{ds2})$, **invertuje** [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36).
> 
> ![Zesilovač se společným sourcem](magistr/B2M34NAIO/img/nis-cs.svg)
> 
> *Překresleno podle: [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35)*

**🎬 Animace ze SPICE**

Sleduj zelenou a modrou kuličku: jdou vždy proti sobě. Zisk vyšel −107.

![Společný source ve SPICE](magistr/B2M34NAIO/img/spice-cs.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [cs.cir](magistr/B2M34NAIO/spice/cs.cir)*

**📝 Vysvětlení**

- **Odkud zisk plyne:** M1 převede vstup na proud $g_{m1}v_{in}$ a ten teče do paralelních odporů obou tranzistorů [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36).
- **Proč aktivní zátěž:** obyčejný odpor 1 MΩ by při 100 µA potřeboval úbytek 100 V [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33).
- **Jak zisk zvětšit:** delší L, nebo menší proud. Zisk je úměrný $1/\sqrt{I_D}$ *[vlastní úvaha]*.
- **Příklad:** $g_{m1}$ = 1 mS a oba odpory 100 kΩ dají zisk −50 *[vlastní výpočet]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 33]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=33), [[3, s. 35]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=35), [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36)

### 18. Nakreslete zesilovač se společným drainem s aktivní zátěží. Jaký je proudový a napěťový zisk?

> **⚡ Rychlá odpověď**
>
> Vstup na hradle, výstup na source (**sledovač**). Aktivní zátěž je M2, který zrcadlí proud $I_{ref}$ z M3 [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38).
>
> **Napěťový zisk** je těsně pod 1 [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40):
>
> $$
> A_V=\frac{v_{out}}{v_{in}}=\frac{g_{m1}}{g_{m1}+g_{s1}+g_{ds1}+g_{ds2}}<1
> $$
>
> **Proudový zisk** je mnohem větší než 1 [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37). Do hradla teče jen proud přes jeho kapacitu, proto *[vlastní odvození]*:
>
> $$
> \lvert A_I\rvert=\left\lvert\frac{i_{out}}{i_{in}}\right\rvert\approx\frac{g_{m1}}{2\pi f\,C_{gs1}}\gg1
> $$
> 
> ![Zesilovač se společným drainem](magistr/B2M34NAIO/img/nis-cd.svg)
> 
> *Překresleno podle: [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38)*

**🎬 Animace ze SPICE**

Obě kuličky jdou spolu, výstup je níž o $V_{GS}$. Zisk vyšel 0,88, pod 1 ho drží hlavně body effect.

![Sledovač ve SPICE](magistr/B2M34NAIO/img/spice-cd.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [cd.cir](magistr/B2M34NAIO/spice/cd.cir)*

**📝 Vysvětlení**

- **Proč pod 1:** hlavně kvůli vlivu substrátu $g_{s1}$, který je 5 až 10 % $g_{m1}$ [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40).
- **Proudový zisk:** $i_{in}=2\pi f\,C_{gs1}v_{gs}$ a $i_{out}\approx g_{m1}v_{gs}$ (výstup nakrátko, $C_{gd1}$ zanedbána). Pro stejnosměrný signál je $i_{in}=0$, zisk tedy roste nade všechny meze. S kmitočtem klesá *[vlastní odvození]*.
- **Výstupní odpor:** malý, asi $1/(g_{m1}+g_{s1})$. Používá se jako buffer *[vlastní výpočet]*.

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=37), [[3, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=38), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40)

### 19. Nakreslete zesilovač se společným gatem s aktivní zátěží. Kde se toto zapojení používá?

> **⚡ Rychlá odpověď**
>
> Hradlo je na stálém napětí, vstup do source, výstup na drainu. Má **malý vstupní odpor**, hodí se pro **zakončení vedení 50 Ω a proudové vstupy** [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41).
>
> $$
> r_{in}\approx\frac{1+R_L/r_{ds1}}{g_{m1}+g_{s1}}
> $$
>
> $R_L$ je odpor aktivní zátěže na drainu M1, tedy $R_L=r_{ds2}$ [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43).
> 
> ![Zesilovač se společným gatem](magistr/B2M34NAIO/img/nis-cg.svg)
> 
> *Překresleno podle: [[3, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42)*

**🎬 Animace ze SPICE**

Vstup jde do source přes $R_S$ = 1 kΩ. Kuličky jdou stejným směrem, zisk vyšel +103.

![Společný gate ve SPICE](magistr/B2M34NAIO/img/spice-cg.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [cg.cir](magistr/B2M34NAIO/spice/cg.cir)*

**📝 Vysvětlení**

- **Zisk:** kladný (neinvertuje), velikostí podobný společnému source [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43), *[vlastní úvaha]*.
- **Vstupní odpor:** asi $1/(g_{m1}+g_{s1})$. S aktivní zátěží vyjde zhruba dvojnásobný [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43), *[vlastní úvaha]*.
- **Použití:** přizpůsobení k vedení, zesilovač proudového signálu [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41) a horní tranzistor kaskody *[vlastní úvaha]*.
- **Výhoda na vysokých kmitočtech:** hradlo je uzemněné, takže nevzniká Millerova kapacita mezi vstupem a výstupem *[mimo podklady předmětu]*.

| | Společný source | Společný drain | Společný gate |
|---|---|---|---|
| Napěťový zisk | velký, záporný | pod 1 | velký, kladný |
| Vstupní odpor | velký | velký | malý |
| Výstupní odpor | velký | malý | velký |

Shrnutí podle [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43).

**Zdroje k otázce**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=36), [[3, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=40), [[3, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=41), [[3, s. 42]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=43)

### 20. Nakreslete zapojení diferenčního páru s aktivní zátěží. Jaké jsou hlavní výhody diferenčního zapojení?

> **⚡ Rychlá odpověď**
>
> Pár M1, M2 napájený zdrojem M5, zátěž je zrcadlo M3, M4 [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13). Výhody: **potlačení souhlasného signálu, potlačení změn napájení, stejný zisk** jako u jednoduchého stupně a **stálý odběr** [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9).
> 
> ![Diferenční pár s aktivní zátěží](magistr/B2M34NAIO/img/diferencni-par.svg)
> 
> *Překresleno podle: [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)*

**Zkratky:** **CMRR** = potlačení souhlasného signálu

**🎬 Animace ze SPICE**

Když $I_1$ vzroste, $I_2$ o stejný kus klesne a součet zůstává 30 µA. Zisk vyšel asi 83.

![Diferenční pár ve SPICE](magistr/B2M34NAIO/img/spice-par.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [par.cir](magistr/B2M34NAIO/spice/par.cir)*

**📝 Vysvětlení**

$$
\begin{gathered}
A_V=g_{m1}(r_{ds2}\parallel r_{ds4})\\[6pt]
CMRR\approx2g_mR_{ss}
\end{gathered}
$$

*Zisk* [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13), *CMRR pro pár s odpory, $R_{ss}$ je odpor zdroje proudu* [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8)

- **Jak funguje:** M5 dává stálý proud, vstupní rozdíl ho přelévá mezi větvemi [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13).
- **Co dělá zrcadlo:** převede proud levé větve doprava, takže se na výstupu sečtou obě poloviny signálu [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13).
- **Souhlasný signál:** oba vstupy se pohnou stejně, proud se skoro nezmění [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7).
- **Nevýhody:** složitější zapojení i layout, nehodí se pro diskrétní součástky [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9).

**Zdroje k otázce**

- [4] JAKOVENKO, J. *Diferenční zesilovač*: [[4, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=7), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=8), [[4, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=9), [[4, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P04-diferencni-par.pdf&page=13)

## 21–31 Operační zesilovač

### 21. Nakreslete blokové schéma dvoustupňového operačního zesilovače.

> **⚡ Rychlá odpověď**
>
> **Diferenční stupeň → zesilovací stupeň → výstupní buffer**, k tomu kompenzační obvody a proudové reference [[5, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2).
> 
> ![Blokové schéma dvoustupňového OZ](magistr/B2M34NAIO/img/nis-bloky-oz.svg)
> 
> *Zjednodušeno podle: [[5, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2)*

**Zkratky:** **OZ** = operační zesilovač

**📝 Vysvětlení**

| Blok | Úkol | Tranzistory |
|---|---|---|
| diferenční stupeň | odečte vstupy, první zisk | M1 až M5 |
| zesilovací stupeň | druhý zisk, velký rozkmit | M6, M7 |
| výstupní buffer | malý výstupní odpor, jen pro těžkou zátěž | v základním zapojení není |
| kompenzace | stabilita ve zpětné vazbě | $C_C$ |
| proudové reference | pracovní proudy | M8 |

Bloky [[5, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2), přiřazení k tranzistorům podle schématu [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15) je *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=2)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)

### 22. Popište statické neideálnosti operačního zesilovače.

> **⚡ Rychlá odpověď**
>
> Konečný **zisk**, **vstupní odpor a kapacita**, **napěťová nesymetrie** (offset) $V_{OS}$, **vstupní proudy** a jejich rozdíl $I_{OS}$, konečné **CMRR** a **šum** [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4).

**Zkratky:** **OZ** = operační zesilovač · **CMRR** = potlačení souhlasného signálu

**📝 Vysvětlení**

| Neideálnost | Ideálně | Co způsobí |
|---|---|---|
| zisk $A_0$ | $\infty$ | chybu zesílení ve zpětné vazbě |
| $R_{id}$, $R_{icm}$, $C_{id}$ | $\infty$, $\infty$, 0 | zatížení zdroje signálu |
| $V_{OS}$ | 0 | stejnosměrnou chybu na výstupu |
| $I_{B1}$, $I_{B2}$, $I_{OS}=I_{B1}-I_{B2}$ | 0 | úbytky na vnějších odporech |
| CMRR | $\infty$ | souhlasný signál se objeví na výstupu |
| šum $e_n$, $i_n$ | 0 | nejmenší měřitelný signál |

Seznam veličin [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4), konečný zisk je z požadavků na OZ [[5, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=11), sloupec „co způsobí“ je *[vlastní úvaha]*.

- **MOS OZ:** má nepatrné vstupní proudy a velký vstupní odpor, zato větší rozptyl offsetu a větší šum 1/f [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=4), [[5, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=11)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=2)

### 23. Popište dynamické neideálnosti operačního zesilovače.

> **⚡ Rychlá odpověď**
>
> **Zisk klesá s kmitočtem** (konečná šířka pásma GB, další póly) [[5, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=5), **omezená rychlost přeběhu SR** a **doba ustálení** $T_s$ [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6).

**Zkratky:** **PSRR** = potlačení změn napájení · **GB** = součin zisku a šířky pásma · **SR** = rychlost přeběhu (Slew Rate)

**📝 Vysvětlení**

- **Kmitočtová odezva:** za prvním pólem klesá zisk o 20 dB na dekádu, za druhým o 40 dB [[5, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=5).
- **Šířka pásma:** $GB=g_{m1}/C_C$ [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).
- **SR:** největší strmost výstupu při velkém signálu, omezuje ji proud prvního stupně [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6).
- **Doba ustálení:** čas, než výstup zůstane v tolerančním pásmu. Souvisí s fázovou jistotou [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=28).
- **PSRR:** potlačení změn napájení, ideálně nekonečné. S kmitočtem se zhoršuje [[5, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=7), *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=5), [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), [[5, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=7), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=28)

### 24. Jaký je rozdíl mezi dobou přeběhu a dobou ustálení?

> **⚡ Rychlá odpověď**
>
> **Přeběh** je velkosignálový jev: výstup roste největší možnou strmostí, kterou dává proud nabíjející kapacitu. **Ustálení** je malosignálový jev: doba, než výstup dosáhne konečné hodnoty v dané toleranci [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6).

**Zkratky:** **GB** = součin zisku a šířky pásma · **SR** = rychlost přeběhu (Slew Rate) · **PM** = fázová jistota (Phase Margin)

**🎬 Animace ze SPICE**

Nejdřív výstup jede stálou rychlostí (**přeběh**), potom dojíždí k cíli (**ustálení**). S $C_C$ = 3 pF trvá 90 % skoku asi 145 ns a ustálení na 1 % asi 178 ns.

![Přeběh a ustálení ve SPICE](magistr/B2M34NAIO/img/spice-prebeh.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [prebeh-a.cir](magistr/B2M34NAIO/spice/prebeh-a.cir), [prebeh-b.cir](magistr/B2M34NAIO/spice/prebeh-b.cir)*

**📝 Vysvětlení**

![Přeběh a ustálení](magistr/B2M34NAIO/img/nis-prebeh-ustaleni.svg)

*Vlastní výpočet, obdoba průběhu na [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6)*

| | Přeběh (SR) | Ustálení ($T_s$) |
|---|---|---|
| Signál | velký skok | malý, konec přechodu |
| Jednotka | V/µs | µs |
| Určuje | $I_5/C_C$ | GB a fázová jistota |
| Zlepším | větším $I_5$ | větší GB, PM kolem 60° |

Podle [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=28), poslední řádek je *[vlastní úvaha]*.

- **Pozor na název:** přednáška překládá Slew Rate jako „doba přeběhu“, je to ale **rychlost** ve V/µs [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=28)

### 25. Co je fázová jistota? Definujte graficky.

> **⚡ Rychlá odpověď**
>
> Kolik stupňů fáze zbývá do −180° na kmitočtu, kde má **zisk smyčky 0 dB**. Má být aspoň 45°, nejlépe 60° [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14).
> 
> ![Fázová jistota v Bodeho grafu](magistr/B2M34NAIO/img/nis-fazova-jistota.svg)
> 
> *Vlastní výpočet, obdoba grafu na [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13)*

**🎬 Animace ze SPICE**

Kulička projíždí kmitočty. Na čárkované čáře je zisk 1, červený úsek ve fázi je **fázová jistota**: 2° bez kompenzace a 65° s $C_C$ = 3 pF.

![Fázová jistota ve SPICE](magistr/B2M34NAIO/img/spice-bode.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [bode-a.cir](magistr/B2M34NAIO/spice/bode-a.cir), [bode-b.cir](magistr/B2M34NAIO/spice/bode-b.cir)*

**📝 Vysvětlení**

$$
\begin{gathered}
\Phi_M=\arg[-A(j\omega_{0dB})F(j\omega_{0dB})]\\[6pt]
=180^\circ+\angle AF(j\omega_{0dB})
\end{gathered}
$$

*První tvar je z přednášky* [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13), *druhý říká totéž a hodí se k obrázku*

- **Postup kreslení:** najdu průchod zisku 0 dB, spustím svislici do fáze a změřím vzdálenost k −180° *[vlastní úvaha]*.
- **Slide kreslí jinak:** fáze $-AF$ začíná na 180° a jistota se měří od nuly [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13). Výsledek je stejný.
- **Malá jistota:** velký překmit a dlouhé kmitání, při 0° obvod osciluje [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14), *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 13]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=13), [[5, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=14)

### 26. Nakreslete schéma zapojení jednoduchého dvoustupňového operačního zesilovače s kmitočtovou kompenzací.

> **⚡ Rychlá odpověď**
>
> Pár M1, M2, zrcadlo M3, M4, zdroj M5. Druhý stupeň M6 se zátěží M7, předpětí M8. **$C_C$ je mezi hradlem a drainem M6** [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15).
> 
> ![Dvoustupňový OZ s Millerovou kompenzací](magistr/B2M34NAIO/img/oz-prednaska.svg)
> 
> *Překresleno podle: [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)*

**Zkratky:** **OZ** = operační zesilovač

**📝 Vysvětlení**

- **Pořadí kreslení:** M5 dole, na něm M1 a M2, nahoře M3 (dioda) a M4. Z výstupu M4 na hradlo M6, pod ním M7. Nakonec $C_C$ *[vlastní úvaha]*.
- **Vstupy:** hradlo M1 je invertující, hradlo M2 neinvertující [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24).
- **Zisk:** $A_v=\dfrac{g_{m1}}{g_{ds2}+g_{ds4}}\cdot\dfrac{g_{m6}}{g_{ds6}+g_{ds7}}$ [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)

### 27. Co je kmitočtová kompenzace operačního zesilovače? Jak ji realizujeme?

> **⚡ Rychlá odpověď**
>
> Úprava kmitočtové odezvy tak, aby byl OZ ve zpětné vazbě **stabilní** [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17). Dělá se **Millerovou kapacitou $C_C$** mezi výstupem a vstupem druhého stupně [[5, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=18). Póly se od sebe rozejdou [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20).

**Zkratky:** **OZ** = operační zesilovač · **GB** = součin zisku a šířky pásma · **SR** = rychlost přeběhu (Slew Rate)

**🎬 Animace ze SPICE**

Stejný zesilovač jako sledovač, skok 50 mV. Bez $C_C$ zvoní s překmitem 97 %, s $C_C$ = 3 pF má překmit asi 3 % a hned se ustálí.

![Skok bez kompenzace a s ní](magistr/B2M34NAIO/img/spice-kompenzace.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [kompenzace-a.cir](magistr/B2M34NAIO/spice/kompenzace-a.cir), [kompenzace-b.cir](magistr/B2M34NAIO/spice/kompenzace-b.cir)*

**📝 Vysvětlení**

![OZ bez kompenzace a s ní](magistr/B2M34NAIO/img/oz-prenos-kompenzace.svg)

*Vlastní výpočet pro příklad z [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14), kapacita 0,2 pF na výstupu 1. stupně je odhad*

| Veličina | Vztah |
|---|---|
| dominantní pól | $p_1\approx-\dfrac{1}{g_{m6}R_IR_{II}C_C}$ |
| druhý pól | $p_2\approx-\dfrac{g_{m6}}{C_L}$ |
| nula vpravo | $z_1=\dfrac{g_{m6}}{C_C}$ |
| šířka pásma | $GB=\dfrac{g_{m1}}{C_C}$ |

Póly a nula [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), šířka pásma [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21). $R_I$ a $R_{II}$ jsou výstupní odpory prvního a druhého stupně.

- **Proč je nutná:** bez ní jsou dva póly blízko sebe a fázová jistota je hluboko pod 45°. Nejhorší je sledovač [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17).
- **Volba:** pro 60° stačí $C_C>0{,}22\,C_L$, když je nula aspoň desetkrát nad GB [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4).
- **Cena:** menší šířka pásma a menší SR *[vlastní úvaha]*.
- **Nulu vpravo** potlačí odpor $R_Z=1/g_{m6}$ v sérii s $C_C$ *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=17), [[5, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=18), [[5, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=20), [[5, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=21)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=4), [[6, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=14)

### 28. Co je stejnosměrná rovnovážná podmínka u dvoustupňového operačního zesilovače?

> **⚡ Rychlá odpověď**
>
> Podmínka, aby byl v klidu **i M4 v saturaci**: $V_{SG4}=V_{SG6}$ a $I_6=I_7$ [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25). Pro rozměry $S=W/L$ z toho plyne
> $$\frac{S_6}{S_4}=2\,\frac{S_7}{S_5}$$
>
> ![Rovnovážná podmínka: M4 a M6 mají stejné napětí](magistr/B2M34NAIO/img/karta-rovnovaha.svg)
>
> *Vlastní obrázek podle [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)*

**📝 Vysvětlení**

- **Co je M4:** horní pravý PMOS, výstupní tranzistor zrcadla M3–M4. Je zátěží prvního stupně a jeho drain budí hradlo M6 [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).
- **Proč právě M4:** je to jediný tranzistor, kterému saturaci nezajistí samo zapojení [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).

**Odvození** [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25):

1. Když $V_{SG4}=V_{SG6}$, zrcadlí M6 proud M4: $I_6=\dfrac{S_6}{S_4}I_4$ [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).
2. M7 zrcadlí M5 a tím teče $I_5=2I_4$: $I_7=\dfrac{S_7}{S_5}\,2I_4$ [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).
3. Porovnáním $I_6=I_7$ vyjde podmínka nahoře [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25).

- **Když neplatí:** vznikne systematický offset, výstup se bez zpětné vazby přilepí k napájení *[vlastní úvaha]*.
- **Kontrola na příkladu:** $S_4$ = 15, $S_6$ = 94, $S_5$ = 4,5, $S_7$ = 14 [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15). Vyjde 6,27 a 6,22, takže platí *[vlastní výpočet]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)

### 29. Jaké jsou typické specifikace pro návrh OpAmp?

> **⚡ Rychlá odpověď**
>
> **Zisk, šířka pásma, fázová jistota, ICMR, zátěžová kapacita, SR, rozsah výstupního napětí a spotřeba** [[5, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=28).
>
> ![OZ z příkladu v přednášce](magistr/B2M34NAIO/img/oz-prednaska.svg)
>
> *Vlastní obrázek podle [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)*

**Zkratky:** **CMRR** = potlačení souhlasného signálu · **PSRR** = potlačení změn napájení · **ICMR** = rozsah souhlasného vstupního napětí · **GB** = součin zisku a šířky pásma · **SR** = rychlost přeběhu (Slew Rate)

**📝 Vysvětlení**

| Specifikace | Příklad z přednášky | Co hlavně určuje |
|---|---|---|
| zisk $A_v$ | > 3000 | délky L, proudy |
| šířka pásma GB | 5 MHz | $g_{m1}$, M1 a M2 |
| fázová jistota | 60° | $C_C$, $g_{m6}$ |
| SR | > 10 V/µs | $I_5$ |
| $C_L$ | 10 pF | $C_C$ |
| ICMR | −1 až 2 V | M3, M4 nahoře, M5 dole |
| rozsah výstupu | ±2 V | M6, M7 |
| spotřeba | ≤ 2 mW | $I_5+I_6$ |

Hodnoty [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), sloupec „co určuje“ podle vztahů [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26) a postupu [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7).

- **Okrajové podmínky:** technologie ($V_T$, $K'$, $C_{ox}$), napájení, zátěž a rozsah teplot [[5, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=10).
- **Další požadavky:** doba ustálení, CMRR, PSRR, výstupní odpor, offset, šum, plocha [[5, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=11).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=10), [[5, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=11), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=28)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=5), [[6, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=6), [[6, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=7), [[6, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=9), [[6, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=15)

### 30. Co určuje dobu přeběhu u dvoustupňového operačního zesilovače?

> **⚡ Rychlá odpověď**
>
> **Proud prvního stupně $I_5$ a kompenzační kapacita:** $SR=\dfrac{I_5}{C_C}$, pokud $I_7\gg I_5$ [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).
>
> ![Dvoustupňový OZ s proudy a kompenzací](magistr/B2M34NAIO/img/karta-oz2.svg)
>
> *Vlastní obrázek podle [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)*

**🎬 Animace ze SPICE**

Fialové kuličky jsou proud, který nabíjí $C_C$. Strmost vyšla 10,3 V/µs pro 3 pF a 5,1 V/µs pro 6 pF, tedy $I_5/C_C$ s $I_5$ = 30 µA.

![Přeběh pro dvě hodnoty C_C](magistr/B2M34NAIO/img/spice-prebeh.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [prebeh-a.cir](magistr/B2M34NAIO/spice/prebeh-a.cir), [prebeh-b.cir](magistr/B2M34NAIO/spice/prebeh-b.cir)*

**📝 Vysvětlení**

- **Proč $I_5$:** při velkém rozdílu vstupů teče celý proud M5 jednou větví a nabíjí $C_C$ *[vlastní úvaha]*.
- **Výstupní stupeň nerozhoduje,** pokud má dost proudu [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6). Jinak platí i mez $(I_7-I_5)/C_L$ *[vlastní výpočet]*.
- **Příklad:** 30 µA a 3 pF dají 10 V/µs [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10).
- **Zvětšení:** větší $I_5$ nebo menší $C_C$ [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17). Menší $C_C$ ale zhorší stabilitu *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 6]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=6), [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=10), [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17)

### 31. Co ovlivňuje zesílení u dvoustupňového operačního zesilovače?

> **⚡ Rychlá odpověď**
>
> **Transkonduktance $g_{m1}$, $g_{m6}$, proudy $I_5$, $I_6$ a délky kanálů** (přes $\lambda$) [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26).
>
> ![Dvoustupňový OZ s proudy a kompenzací](magistr/B2M34NAIO/img/karta-oz2.svg)
>
> *Vlastní obrázek podle [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)*

**🎬 Animace ze SPICE**

V první půlce budím hradlo M2, v druhé hradlo M1. Uzel $v_1$ jde proti M2 a výstup s ním, proto je M2 **+**. U M1 je to naopak.

![Který vstup OZ je plus](magistr/B2M34NAIO/img/spice-oz-znamenka.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [oz-znamenka.cir](magistr/B2M34NAIO/spice/oz-znamenka.cir)*

**📝 Vysvětlení**

$$
A_v=\frac{2g_{m1}}{I_5(\lambda_2+\lambda_4)}\cdot\frac{g_{m6}}{I_6(\lambda_6+\lambda_7)}
$$

*Součin zisků obou stupňů* [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26)

| Změna | Zisk |
|---|---|
| menší $I_5$, $I_6$ | roste |
| větší $W/L$ u M1, M2, M6 | roste |
| delší L (menší $\lambda$) | roste |
| malý zatěžovací odpor | klesá |

První tři řádky [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17), poslední je *[vlastní úvaha]*.

- **Pozor na proud:** $g_m$ roste jen s odmocninou proudu, ale $r_{ds}$ klesá přímo úměrně. Každý stupeň proto s proudem ztrácí *[vlastní úvaha]*.
- **Větší zásah:** kaskoda v prvním nebo druhém stupni [[6, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30).

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 26]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=26), [[5, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=24)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=17), [[6, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=30)

## 32–39 Variace, spínač, reference, plně diferenční OZ

### 32. Co je analýza v rozích? Jaké jsou typické parametry?

> **⚡ Rychlá odpověď**
>
> Simulace v **krajních kombinacích podmínek**. Ověří, že návrh bude stabilní a splní parametry vždy. Mění se **teplota, napájení, zátěž a výrobní tolerance** tranzistorů, rezistorů a kondenzátorů [[6, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18).

**📝 Vysvětlení**

| Parametr | Rozsah v přednášce |
|---|---|
| teplota | −30 až 125 °C |
| napájení | 2,4 až 4,8 V |
| zatěžovací proud | 1 až 25 µA |
| tranzistory | rohy TT, SS, FF, SF, FS |
| rezistory, kondenzátory | podle výrobní tolerance |

Rozsahy [[6, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), označení rohů [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19).

![Rohy a rozptyl Monte Carlo](magistr/B2M34NAIO/img/corners.svg)

*Vlastní obrázek k [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)*

- **Označení rohu:** první písmeno NMOS, druhé PMOS. S = pomalý, F = rychlý, T = typický *[mimo podklady předmětu]*.
- **Příklad:** typický zisk 101,5 dB, ale v nejhorším rohu jen 52,7 dB [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19).
- **Co neukáže:** offset, protože v rohu se oba tranzistory páru změní stejně. Na to je Monte Carlo *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=18), [[6, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=19)

### 33. Nakreslete a charakterizujte MOS spínač. Co je průnik hodinového signálu?

> **⚡ Rychlá odpověď**
>
> **V letošních přednáškách NAIO to není**, celá odpověď je *[mimo podklady předmětu]*. MOS spínač je tranzistor v **odporové (triodové) oblasti**. Hradlo řídí, jestli vede. **Průnik hodin** je napěťový skok na výstupu, který se přenese z hradla přes parazitní kapacitu $C_{ov}$ při přepnutí.
> 
> ![MOS spínač a průnik hodin](magistr/B2M34NAIO/img/nis-spinac.svg)
> 
> Vlastní obrázek, *[mimo podklady předmětu]*

**🎬 Animace ze SPICE**

Když hodiny spadnou, výstup poskočí dolů asi o 75 mV. To je **průnik hodinového signálu** přes $C_{gd}$ a náboj kanálu.

![MOS spínač ve SPICE](magistr/B2M34NAIO/img/spice-spinac.svg)

*Vlastní simulace v LTspice, zdrojový obvod: [spinac.cir](magistr/B2M34NAIO/spice/spinac.cir)*

**📝 Vysvětlení**

$$
\begin{gathered}
R_{on}\approx\frac{1}{K'\frac WL(V_{GS}-V_T)}\\[6pt]
\Delta V\approx-V_{DD}\,\frac{C_{ov}}{C_{ov}+C_H}
\end{gathered}
$$

*Zjednodušené vztahy,* *[mimo podklady předmětu]*

- **Sepnuto:** malý odpor $R_{on}$, který závisí na vstupním napětí. **Rozepnuto:** velmi velký odpor, jen svodový proud *[mimo podklady předmětu]*.
- **Omezení NMOS:** přenese napětí jen do $V_{DD}-V_T$. PMOS zase nepřenese nízká napětí *[mimo podklady předmětu]*.
- **Přenosové hradlo:** NMOS a PMOS paralelně, přenese celý rozsah a má vyrovnanější $R_{on}$ *[mimo podklady předmětu]*.
- **Injekce náboje:** druhý zdroj chyby. Náboj kanálu se při vypnutí rozdělí mezi vstup a výstup *[mimo podklady předmětu]*.
- **Jak skok zmenšit:** větší $C_H$, menší spínač, dummy spínač s opačnými hodinami, přenosové hradlo, plně diferenční zapojení *[mimo podklady předmětu]*.
- **Příklad:** $C_{ov}$ = 1 fF, $C_H$ = 1 pF, $V_{DD}$ = 2,5 V dá skok asi −2,5 mV *[vlastní výpočet]*.

### 34. Nakreslete jednoduchou proudovou referenci. Jaké má výhody a jaké nevýhody?

> **⚡ Rychlá odpověď**
>
> **Odpor z $V_{DD}$ do diodově zapojeného M1**, proud se zrcadlí do M2. Výhoda: jednoduchost. Nevýhoda: proud **závisí na napájení**, citlivost je asi 1 [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8).
> 
> ![Jednoduchá proudová reference](magistr/B2M34NAIO/img/nis-reference.svg)
> 
> *Překresleno podle: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)*

**📝 Vysvětlení**

$$
\begin{gathered}
I_{REF}=\frac{V_{DD}-V_{GS1}}{R}\\[6pt]
S^{I_{OUT}}_{V_{DD}}=\frac{V_{DD}}{I_{OUT}}\frac{\partial I_{OUT}}{\partial V_{DD}}\approx1
\end{gathered}
$$

*Citlivost* [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), *proud plyne ze zapojení*

| Výhody | Nevýhody |
|---|---|
| tři součástky | změna $V_{DD}$ o 10 % změní proud asi o 10 % |
| rozběhne se vždy | závisí na teplotě ($V_T$, R) |
| malá plocha pro velké proudy | rozptyl odporu na čipu ±10 až ±25 % |
| snadný výpočet | malý proud potřebuje velký odpor, tedy plochu |

Závislost na napájení [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), rozptyl odporů [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5), ostatní *[vlastní úvaha]*.

- **Lepší řešení:** proud odvozený z bandgap reference, která na napájení a teplotě skoro nezávisí [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3), *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=5)
- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3)

### 35. Jak se vypočítá rozptyl prahového napětí a zesílení PMOS tranzistorů?

> **⚡ Rychlá odpověď**
>
> **Pelgromovým vztahem:** rozptyl je nepřímo úměrný ploše hradla [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38).
>
> $$
> \sigma_{V_T}=\frac{A_{VT}}{\sqrt{WL}},\qquad \sigma_{\beta}=\frac{A_\beta}{\sqrt{WL}}
> $$

**📝 Vysvětlení**

$$
\sigma^2_{V_T}=\frac{A_{VT}^2}{WL},\qquad \sigma^2_{\beta}=\frac{A_\beta^2}{WL}
$$

*Vztahy z příkladu v přednášce* [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)

**Příklad:** W = 18,6 µm, L = 0,64 µm, $A_{VT}$ = 6,45 mV·µm, $A_\beta$ = 1,19 %·µm [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38).

1. Plocha: $18{,}6\cdot0{,}64=11{,}9$ µm² [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38).
2. Prahové napětí: $\sigma^2=\dfrac{6{,}45^2}{11{,}9}=3{,}49$ mV² [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38), tedy $\sigma$ = **1,87 mV** *[vlastní výpočet]*.
3. Zesílení: $\sigma^2=\dfrac{0{,}0119^2}{11{,}9}=1{,}19\cdot10^{-5}$ [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38), tedy $\sigma$ = **0,34 %** *[vlastní výpočet]*.

- **Poznámka:** slide má u zesílení po zaokrouhlení 1,18·10⁻⁵ [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38).
- **Rozdíl dvojice, nebo jeden tranzistor:** $A_{VT}/\sqrt{WL}$ platí pro rozdíl dvou sousedních tranzistorů. Pro jeden se dělí ještě $\sqrt2$ [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10).
- **Důsledek:** poloviční odchylka potřebuje čtyřikrát větší plochu *[vlastní úvaha]*.

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 38]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=38)

### 36. Co je Fully Differential (FDFC OTA), jaké má výhody a jaké nevýhody?

> **⚡ Rychlá odpověď**
>
> Zesilovač se **dvěma výstupy**, signál je jejich rozdíl. **Výhody:** větší dynamický rozsah, odolnost proti rušení. **Nevýhoda:** nutný obvod **CMFB**, který drží souhlasnou úroveň výstupů [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39).

**Zkratky:** **OTA** = transkonduktanční zesilovač, výstupem je proud · **CMFB** = zpětná vazba souhlasné úrovně (Common-Mode Feedback)

**📝 Vysvětlení**

![Plně diferenční OTA se smyčkou CMFB](magistr/B2M34NAIO/img/nis-fd-ota.svg)

*Překresleno podle: [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39)*

- **FDFC** = Fully Differential Folded Cascode, plně diferenční skládaná kaskoda [[6, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40).
- **Větší rozsah:** rozdíl dvou výstupů má dvojnásobný rozkmit než jeden výstup *[vlastní úvaha]*.
- **Odolnost:** rušení z napájení a substrátu působí na oba výstupy stejně, v rozdílu se odečte *[vlastní úvaha]*.
- **Proč CMFB:** průměr výstupů není ničím určený. Smyčka ho změří, porovná s referencí a dorovná proudy [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39), *[vlastní úvaha]*.
- **Další nevýhody:** větší plocha a spotřeba, smyčka CMFB musí být sama stabilní *[vlastní úvaha]*.

**Zdroje k otázce**

- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 39]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=39), [[6, s. 40]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=40)

### 37. Co je Monte Carlo simulace a k čemu je dobrá?

> **⚡ Rychlá odpověď**
>
> Mnoho opakovaných simulací, v každé mají součástky **náhodně změněné parametry** podle výrobního rozptylu. Výsledkem je **histogram**: střední hodnota a směrodatná odchylka, třeba offsetu [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10).

**📝 Vysvětlení**

- **K čemu:** ověří ruční odhad rozptylu podle Pelgroma [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10), ukáže offset a výtěžnost výroby *[vlastní úvaha]*.
- **Výtěžnost:** do ±3σ se vejde 99,7 % kusů *[mimo podklady předmětu]*.
- **Nevýhoda:** trvá dlouho a neřekne, který tranzistor chybu způsobil. Analytický výpočet dává do obvodu větší vhled [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36), *[vlastní úvaha]*.

| | Analýza v rozích | Monte Carlo |
|---|---|---|
| Co se mění | všechny součástky stejně, do krajů | každá součástka zvlášť, náhodně |
| Výsledek | nejhorší případ | rozdělení hodnot |
| Hodí se na | rychlost, spotřebu, stabilitu | offset, přesnost zrcadel |

Porovnání je *[vlastní úvaha]* podle [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9) a [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=9), [[2, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=10)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36)

### 38. Co jsou náhodné variace procesu, které vznikají při výrobě IO, a jak je lze odhadnout?

> **⚡ Rychlá odpověď**
>
> Náhodné rozdíly mezi jinak **stejnými** součástkami na čipu. Odhadnou se **Pelgromovými koeficienty** a ověří simulací Monte Carlo [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36).

**📝 Vysvětlení**

$$
\sigma^2(\Delta P)=\frac{A_P^2}{WL}+S_P^2D^2
$$

*Pelgromův model* [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)

| | Náhodné | Systematické |
|---|---|---|
| Příčina | počet dopantů, hrany, oxid | gradienty na waferu, okolí součástky |
| Člen ve vztahu | $A_P^2/(WL)$ | $S_P^2D^2$ |
| Pomůže | větší plocha | společné těžiště, blízko sebe, dummy |

Členy modelu [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14), příčiny [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), náprava [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36).

- **Co ovlivní:** hlavně offset a přesnost zrcadel [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36), *[vlastní úvaha]*.
- **Značení:** $D$ je vzdálenost součástek, $A_P$ a $S_P$ jsou konstanty technologie [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14).

**Zdroje k otázce**

- [2] JAKOVENKO, J. *Postup návrhu integrovaných systémů, ASIC obvody – rozdělení*: [[2, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P02-postup-navrhu.pdf&page=14)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=36)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)

### 39. Jakými způsoby můžeme eliminovat offset operačních zesilovačů?

> **⚡ Rychlá odpověď**
>
> **Systematický** offset odstraní správný poměr rozměrů [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25). **Náhodný** zmenší velká plocha [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37) a dobrý layout [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29). Zbytek se odečítá obvodově: dostavení, auto-zero, chopper *[mimo podklady předmětu]*.
>
> ![Tranzistory, které určují offset](magistr/B2M34NAIO/img/karta-rovnovaha.svg)
>
> *Vlastní obrázek podle [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)*

**Zkratky:** **ICMR** = rozsah souhlasného vstupního napětí

**📝 Vysvětlení**

| Způsob | Co odstraní | Cena |
|---|---|---|
| podmínka $S_6/S_4=2S_7/S_5$ | systematický offset | žádná |
| větší plocha M1 a M2 | náhodný, $\sigma\propto1/\sqrt{WL}$ | plocha, kapacity |
| malé $g_{m3}/g_{m1}$ | příspěvek zátěže M3, M4 | rozsah ICMR |
| společné těžiště, dummy, stejné přívody | gradienty a vliv okolí | složitější layout |
| dostavení (trimming) | změřený offset každého kusu | měření, neodstraní drift |
| auto-zero | offset a šum 1/f | hodiny, injekce náboje |
| chopper | offset a šum 1/f | zvlnění, filtr |

Podmínka [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25), plocha [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37), příspěvek zátěže [[6, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41), layout [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36). Dostavení, auto-zero a chopper jsou *[mimo podklady předmětu]*, sloupec „cena“ je *[vlastní úvaha]*.

- **Auto-zero:** v první fázi se vstupy zkratují a offset se uloží na kondenzátor, ve druhé se odečte *[mimo podklady předmětu]*.
- **Chopper:** signál se před zesilovačem přepíná na vyšší kmitočet a za ním zpět. Offset se přepne jen jednou a odfiltruje se *[mimo podklady předmětu]*.
- **Pořadí v praxi:** nejdřív podmínka a layout, potom plocha, a teprve pak obvodové metody *[vlastní úvaha]*.

**Zdroje k otázce**

- [5] JAKOVENKO, J. *Dvoustupňový operační zesilovač*: [[5, s. 25]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P05-dvoustupnovy-oz.pdf&page=25)
- [6] JAKOVENKO, J. *Návrh operačního zesilovače s unipolárními tranzistory*: [[6, s. 37]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=37), [[6, s. 41]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P06-navrh-oz.pdf&page=41)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=29), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)
