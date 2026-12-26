# Skripta 6: Přístrojové sběrnice

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 119](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124) až 131; [Prezentace 6, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Osy výběru:** synchronní/asynchronní, počet vodičů, single-ended/diferenciální, master-slave/multi-master, topologie, determinismus, napájení a izolace.
> - **SPI:** SCK, MOSI, MISO, CS; full-duplex, desítky MHz, bez adres a potvrzení. CPOL = klidová úroveň, CPHA = vzorkuje první (0), nebo druhá (1) hrana.
> - **I²C:** SDA a SCL open-drain s pull-upy (wired-AND, 0 dominantní), adresy 7/10 bitů, ACK po bajtu, 100/400 kHz, 1 a 3,4 MHz. Arbitráž a clock stretching.
> - **1-Wire:** jeden vodič, 64bitová ROM adresa, parazitní napájení. **I3C:** nástupce I²C, přerušení po sběrnici. **I²S:** zvuk (BCLK, LRCLK, data).
> - **UART:** rámec start + 8 bitů + stop, součet chyb rychlosti drž zhruba do 2–3 %. **RS-232** jeden na jednoho, ±12 V. **RS-485** diferenciální, multi-drop, stovky metrů, 120 Ω na obou koncích.
> - **CAN:** zprávy s ID, nižší ID = vyšší priorita, nedestruktivní arbitráž, CRC a ACK. **LIN:** levná jednovodičová podsběrnice. **DALI:** osvětlení, Manchester, 1200 b/s.
> - **Protokol nad sběrnicí:** rámcování (délka, nebo oddělovač s COBS), CRC, pořadová čísla, ACK a opakování, pevné pořadí bajtů, kontrola délky před použitím.

---

## 6.1 Kritéria výběru sériové sběrnice

*Zdroj:* [Skripta, str. 119](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124)


### 1. Proč neexistuje univerzální sběrnice

> **⚡ Rychlá odpověď**
>
> Požadavky jdou proti sobě: **rychlost × dosah**, počet vodičů × propustnost, cena × robustnost, determinismus × flexibilita, spotřeba. Senzor na desce, displej, auto a průmysl mají proto každý jiné optimum.

**📝 Vysvětlení**

Požadavky jdou proti sobě:
- **rychlost** vs. **dosah** (vysoká rychlost na dlouhém vedení vyžaduje drahou fyzickou vrstvu),
- **počet vodičů a pinů** vs. propustnost,
- **cena a složitost** vs. robustnost (diferenciál, izolace, detekce chyb),
- **determinismus a real-time** vs. flexibilita,
- **spotřeba** a počet zařízení.

Senzor na desce (I2C, 2 vodiče, krátce, pomalu), displej (SPI, rychle), auto (CAN, robustní, desítky metrů, prioritní) a průmysl (RS-485, km) mají každý jiné optimum. Jedna sběrnice by byla pro většinu použití předimenzovaná nebo nedostatečná.

### 2. Synchronní vs. asynchronní

> **⚡ Rychlá odpověď**
>
> - **Synchronní** (SPI, I2C): hodiny po vlastním vodiči, rychlost vysoká a proměnná; cena je vodič navíc a malý dosah (skew).
> - **Asynchronní** (UART, CAN): hodiny se nepřenášejí, obě strany znají baud; cena je přesnost taktu ~2–3 % a režie start/stop bitů.

**📝 Vysvětlení**

- **Synchronní** (SPI, I2C, I2S): má **samostatný hodinový vodič**. Přijímač vzorkuje podle hodin od mastera, takže frekvence nemusí být předem dohodnutá a přesná a rychlost může být vysoká a proměnná. **Cena:** vodič navíc a problém se skew mezi hodinami a daty na delší vzdálenost, takže dosah je malý.
- **Asynchronní** (UART, RS-485, CAN): hodiny **nejsou přenášeny**. Obě strany musí mít **dohodnutou rychlost** (baud) a přesné vlastní oscilátory a přijímač se synchronizuje na start bit nebo hrany. **Cena:** požadavek na přesnost taktu (~2–3 %), režie start/stop bitů a menší maximální rychlost. Výhodou je méně vodičů a větší dosah.

### 3. Diferenciální signalizace

> **⚡ Rychlá odpověď**
>
> Informace je v **rozdílu napětí** dvou vodičů. Rušení i posun zemí působí na oba stejně (common mode) a v rozdílu se odečtou. Výsledek: menší rozkmit, vyšší rychlost a delší dosah (RS-485, CAN, USB).

**📝 Vysvětlení**

Informace je v **rozdílu napětí** dvou vodičů (A − B), ne v napětí proti zemi. Rušení se do zkroucené dvojice indukuje **stejně do obou vodičů** (souhlasné rušení, common mode) a v rozdílu se **odečte** (CMRR přijímače). Posun zemí mezi zařízeními se rovněž projeví souhlasně a nevadí (v rozsahu common-mode).

Opačné proudy ve dvojici navíc snižují **vyzařování**. Lze tak používat menší rozkmit a vyšší rychlost na delší vzdálenost: RS-485 až 1200 m, CAN, LVDS, USB, Ethernet.

### 4. On-board vs. field sběrnice

> **⚡ Rychlá odpověď**
>
> - **On-board** (I2C, SPI, I2S, 1-Wire): cm až desítky cm, společná zem, levné, bez ochran.
> - **Field** (RS-485, CAN, LIN, DALI): m až km mezi zařízeními, diferenciální nebo robustní vrstva, zakončení, ochrany, detekce chyb.

**📝 Vysvětlení**

- **On-board** (I2C, SPI, I2S, 1-Wire): v rámci jedné desky nebo zařízení, **cm až desítky cm**. Úrovně TTL/CMOS vztažené k zemi, jednoduché, levné, bez ochran, společná zem a napájení.
- **Field** (RS-485, CAN, LIN, Ethernet, DALI): propojují **samostatná zařízení** na vzdálenost m až km v rušivém prostředí (průmysl, automobil). Diferenciální nebo robustní fyzická vrstva, zakončení, ochrany (ESD, přepětí), často galvanická izolace, detekce chyb a protokolová vrstva (adresování, priority, CRC).

## 6.2 On-board synchronní sběrnice: SPI a I2C

*Zdroj:* [Skripta, str. 120](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125)


### 1. Výběr zařízení u SPI

> **⚡ Rychlá odpověď**
>
> Každý slave má vlastní vodič **CS** (aktivní v 0), ostatní nechají MISO ve vysoké impedanci. Neškáluje, protože každé další zařízení potřebuje další pin (3 + N vodičů).

**📝 Vysvětlení**

SPI vybírá slave **samostatným vodičem CS/SS** (chip select, aktivní v 0). Master stáhne CS konkrétního zařízení a jen to komunikuje na MISO, ostatní mají MISO ve vysoké impedanci.

**Neškáluje:** každé další zařízení potřebuje **další pin CS** na masteru (N zařízení = 3 + N vodičů). Alternativou je daisy-chain, který ale vyžaduje podporu zařízení a přidává latenci.

### 2. Open-drain u I2C

> **⚡ Rychlá odpověď**
>
> Zařízení linku jen stahují do 0 a jedničku dělá pull-up (**wired-AND**). Více zařízení tak může vysílat bez zkratu a funguje **arbitráž, ACK i clock stretching**.

**📝 Vysvětlení**

Na SDA a SCL je víc zařízení a každé může linku jen **stáhnout do 0**. Úroveň 1 zajistí pull-up rezistor. Vzniká **wired-AND**: linka je v 1, jen když ji nikdo netáhne do 0.

Umožní to:
- **bez zkratu** může kdokoli vysílat (push-pull by při konfliktu 0/1 udělal zkrat),
- **arbitráž více masterů** (kdo vysílá 1 a vidí 0, prohrál a odstoupí),
- **ACK:** slave stáhne SDA během 9. bitu,
- **clock stretching:** slave drží SCL v 0,
- propojení zařízení s různým napájením (pull-up na nižší napětí).

### 3. Clock stretching a ACK v I2C

> **⚡ Rychlá odpověď**
>
> - **Clock stretching:** pomalý slave drží SCL v 0 a master čeká.
> - **ACK:** přijímač v 9. taktu stáhne SDA (přijato). **NACK:** SDA zůstane v 1 (adresa neexistuje, zaneprázdněno, konec čtení).

**📝 Vysvětlení**

- **Clock stretching:** pomalý slave (potřebuje čas na zpracování, např. EEPROM nebo senzor) **drží SCL v 0** po sestupné hraně. Master před další hranou kontroluje, zda SCL skutečně vystoupala do 1, a čeká. Rychlý master se tak automaticky přizpůsobí pomalému slave.
- **ACK/NACK:** po každém bajtu přijímač v 9. taktu stáhne SDA (ACK = přijato a připraven). NACK (SDA zůstane v 1) znamená, že adresa neexistuje, zařízení je zaneprázdněné, nebo je to konec čtení. Master tak ví, zda přenos uspěl, a může opakovat nebo skončit (STOP).

### 4. SPI vs. I2C

> **⚡ Rychlá odpověď**
>
> - **SPI:** desítky MHz, full-duplex, 4 vodiče + CS na zařízení, bez ACK → displeje, Flash, rychlé ADC.
> - **I2C:** 100 kHz–1 MHz, 2 vodiče pro všechny, adresy a ACK → senzory, EEPROM.
> - Rozhoduje **propustnost** vs. **počet pinů a zařízení**.

**📝 Vysvětlení**

| Kritérium | SPI | I2C |
|---|---|---|
| Rychlost | desítky MHz, full-duplex | 100 kHz – 1 MHz (3,4 MHz HS) |
| Vodiče | 4 + CS na zařízení | 2 pro všechna zařízení |
| Adresování | HW pinem CS | 7/10bitová adresa v protokolu |
| Potvrzení | ne | ACK |
| Vhodné pro | displeje, Flash, ADC, rychlé proudy | senzory, EEPROM, konfigurace, mnoho zařízení |

Rozhoduje potřebná **rychlost a propustnost** (SPI), nebo **počet pinů a zařízení** (I2C). Roli hraje také podpora konkrétní součástky.

## 6.3 On-board minimalistické a moderní: 1-Wire, I3C, I2S

*Zdroj:* [Skripta, str. 123](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128)


### 1. 1-Wire: data i napájení po jednom vodiči

> **⚡ Rychlá odpověď**
>
> - **Napájení:** linka je v klidu v 1 a nabíjí v zařízení kondenzátor (parazitní napájení), ze kterého běží během pulsů do 0.
> - **Data:** délka pulsu v časovém slotu, krátký (~6 µs) = 1, dlouhý (~60 µs) = 0. Začíná reset a presence pulsem.

**📝 Vysvětlení**

Linka je open-drain s pull-upem a v klidu je v 1. Zařízení si z ní nabíjí interní **kondenzátor (parazitní napájení)** přes diodu a během krátkých pulsů do 0 z něj běží.

Data se kódují **délkou pulsu v časových slotech**: master stáhne linku. Krátký puls (~6 µs) znamená zápis 1, dlouhý puls (~60 µs) zápis 0. Při čtení master krátce stáhne linku a slave ji buď podrží v 0 (bit 0), nebo pustí (bit 1). Komunikace začíná reset pulsem a presence pulsem. Každé zařízení má unikátní 64bitový ROM kód (adresa).

### 2. I3C oproti I2C

> **⚡ Rychlá odpověď**
>
> Vyšší rychlost (12,5 MHz, push-pull data), **přerušení po sběrnici** bez pinu INT, **dynamické adresy**, nižší spotřeba a zpětná kompatibilita s I2C. Pro mnoho senzorů to znamená méně pinů a snazší integraci.

**📝 Vysvětlení**

- **Vyšší rychlost:** 12,5 MHz SDR (až ~33 Mb/s HDR) díky **push-pull** pro data (open-drain jen pro arbitráž).
- **In-band interrupt (IBI):** senzor může žádat o přerušení **po sběrnici** bez samostatného pinu INT.
- **Dynamické přidělování adres** (bez konfliktů pevných adres), hot-join.
- Nižší spotřeba (méně proudu přes pull-upy, kratší přenosy).
- Společné příkazy (CCC) a zpětná kompatibilita s I2C zařízeními.

Pro **senzorové systémy** (telefony, wearables, mnoho senzorů) to znamená méně pinů (žádné INT linky), vyšší rychlost, nižší spotřebu a jednodušší integraci mnoha senzorů.

### 3. I2S, DMA a převodníky

> **⚡ Rychlá odpověď**
>
> I2S nese **nepřetržitý proud audio vzorků** mezi pamětí a kodekem (ADC, DAC) a každý vzorek musí přijít včas. Proto cirkulární DMA s HT/TC: CPU zpracovává bloky místo přerušení na každý vzorek.

**📝 Vysvětlení**

I2S přenáší **kontinuální proud audio vzorků** (SCK, WS = levý/pravý kanál, SD) s pevnou vzorkovací frekvencí do nebo z audio kodeku, tedy ADC a DAC. Data tečou nepřetržitě a pravidelně a každý vzorek musí přijít včas (jinak underrun nebo overrun).

To je přesně vzor z kapitoly 5: **cirkulární DMA s HT/TC (dvojitý buffer)** přesouvá vzorky mezi pamětí a I2S bez zásahu CPU a CPU zpracovává bloky. Bez DMA by přerušení na každý vzorek (48 kHz × 2 kanály) zatěžovalo jádro a hrozily by výpadky.

## 6.4 Field a síťové: diferenciál, vzdálenost, robustnost

*Zdroj:* [Skripta, str. 123](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128)


### 1. Asynchronní rámec UART; baud

> **⚡ Rychlá odpověď**
>
> Start bit (0), 5–9 datových bitů (LSB první), volitelná parita, 1–2 stop bity (1). Hodiny se nepřenášejí, přijímač se chytí na start bit a vzorkuje podle vlastních hodin. Proto stejný baud; odchylka nad ~2–3 % způsobí chyby.

**📝 Vysvětlení**

Rámec: v klidu je linka v 1. **Start bit** (0) následuje **5–9 datových bitů** (LSB první), volitelně **paritní bit** a **1–2 stop bity** (1).

Hodiny se nepřenášejí. Přijímač se synchronizuje na sestupnou hranu start bitu a pak vzorkuje bity **ve středu** podle vlastního odhadu doby bitu ($1/\text{baud}$), typicky s 16× převzorkováním. Proto se obě strany musí dohodnout na **stejném baudu**. Rozdíl taktů se během rámce sčítá, takže při odchylce nad ~2–3 % se vzorkování posune mimo bit a vzniknou chyby (framing error, špatná data).

### 2. RS-232 vs. RS-485

> **⚡ Rychlá odpověď**
>
> - **RS-232:** nesymetrická, ±3 až ±15 V, ~15 m, bod–bod, full-duplex.
> - **RS-485:** diferenciální, až 1200 m, do 10 Mb/s na krátkou vzdálenost, sběrnice 32+ uzlů, typicky half-duplex s řízením směru DE.

**📝 Vysvětlení**

| | RS-232 | RS-485 |
|---|---|---|
| Signalizace | nesymetrická (proti zemi), ±3 až ±15 V | **diferenciální** (A−B), ±200 mV prah |
| Dosah / rychlost | ~15 m, do ~115 kb/s | až **1200 m**, do 10 Mb/s (na kratší vzdálenost) |
| Topologie | **bod–bod** (1 vysílač, 1 přijímač) | **multidrop sběrnice**, až 32+ uzlů |
| Duplex | full-duplex (TX, RX) | typicky half-duplex (2 vodiče), řízení směru DE |

Díky diferenciální signalizaci RS-485 snese rušení a posun zemí, takže má velký dosah a umožní **sběrnici** s mnoha zařízeními (Modbus RTU, Profibus). Vyžaduje ale zakončení, linii bez dlouhých odboček a protokol pro řízení přístupu (master–slave).

### 3. Proč diferenciální přenos potlačí rušení

> **⚡ Rychlá odpověď**
>
> Rušení působí na oba těsně vedené vodiče **stejně** a rozdíl $V_A - V_B$ souhlasnou složku odečte. Kroucení střídá orientaci smyček, takže se indukovaná napětí ruší.

**📝 Vysvětlení**

Oba vodiče kroucené dvojice vedou těsně u sebe, takže vnější elektromagnetické rušení i posun zemí na ně působí **stejně** (souhlasná složka $V_{cm}$). Přijímač vyhodnocuje jen **rozdíl** $V_A - V_B$, ve kterém se souhlasná složka odečte. Kroucení navíc střídá orientaci smyček, takže indukovaná napětí se vzájemně ruší.

### 4. Zakončení impedancí $Z_0$; odbočky a topologie

> **⚡ Rychlá odpověď**
>
> Na dlouhém vedení se vlna od konce s jinou impedancí **odráží**. Rezistor $Z_0$ (~120 Ω) na **obou koncích** ji pohltí. Odbočky jsou nezakončené a odrážejí také, proto lineární sběrnice s co nejkratšími odbočkami, ne hvězda.

**📝 Vysvětlení**

Na dlouhém vedení (doba šíření srovnatelná s dobou hrany) se signál chová jako vlna. Na konci vedení s jinou impedancí se **odráží** a odrazy se skládají se signálem: zákmity, falešné hrany, chyby. **Zakončovací rezistor = $Z_0$** (~120 Ω u RS-485 a CAN) na **obou koncích** pohltí vlnu a odraz nevznikne (vysílat může kterýkoli uzel, takže vlny jdou oběma směry).

**Odbočky (stubs)** jsou nezakončené kousky vedení a samy způsobují odrazy, proto musí být **co nejkratší**. Topologie má být **lineární sběrnice (daisy-chain)** se zakončením na fyzických koncích, ne hvězda nebo strom.

### 5. Galvanická izolace; level shifting u I2C

> **⚡ Rychlá odpověď**
>
> - **Izolace:** přenos bez vodivého spojení; nutná při různých potenciálech zemí, dlouhých vedeních, výkonových obvodech a kvůli bezpečnosti.
> - **Level shifting:** jen různé úrovně (3,3 V / 5 V) při **společné zemi** (MOSFET + pull-upy).

**📝 Vysvětlení**

**Galvanická izolace** (optočlen, digitální izolátor kapacitní nebo magnetický) přenáší signál bez vodivého spojení. Řeší:
- **zemní smyčky a velké rozdíly potenciálů zemí** mezi vzdálenými zařízeními (proudy stíněním, rušení),
- **bezpečnost** (oddělení síťového napětí, zdravotnické přístroje),
- ochranu před přepětím a transienty.

Je nutná u dlouhých průmyslových vedení, při různých napájecích zdrojích, v prostředí s výkonovými obvody a z bezpečnostních důvodů.

**Level shifting u I2C** řeší jednodušší případ: **společná zem**, ale různé napěťové úrovně (3,3 V vs. 5 V). Obousměrný převodník (MOSFET + pull-upy na obou stranách) využívá open-drain povahu. Izolace oproti tomu řeší **i odlišné země**. Pro I2C existují izolátory s obousměrnými kanály (ISO1540), které obojí kombinují.

## 6.5 Zprávově orientované a aplikační: CAN, LIN, DALI

*Zdroj:* [Skripta, str. 125](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130)


### 1. Zprávově orientovaný CAN

> **⚡ Rychlá odpověď**
>
> Zpráva nese **identifikátor obsahu**, ne adresu cíle, a jde broadcastem; uzly si ji vyberou filtrem. Odesílatel nemusí znát příjemce, zprávu dostane víc uzlů najednou, nový uzel nic nemění a ID určuje i prioritu.

**📝 Vysvětlení**

Zpráva nenese adresu cíle, ale **identifikátor obsahu** (co zpráva znamená, např. „otáčky motoru“, ID 0x0C0). Vysílá se **broadcastem** všem uzlům a každý uzel si podle filtrů (acceptance filter) sám rozhodne, zda ji zpracuje.

Oproti adresování uzlů:
- odesílatel nemusí znát příjemce,
- jedna zpráva se doručí libovolně mnoha příjemcům současně,
- nový uzel se přidá bez změny ostatních,
- **identifikátor zároveň určuje prioritu**.

### 2. Nedestruktivní arbitráž CAN

> **⚡ Rychlá odpověď**
>
> Uzly vysílají ID bit po bitu a čtou sběrnici; kdo vyšle recesivní 1 a přečte dominantní 0, odstoupí. **Nejnižší ID** pokračuje bez poškození zprávy. Nejvyšší priorita čeká nejvýš na dokončení rozběhnutého rámce, latence jde spočítat.

**📝 Vysvětlení**

Sběrnice má **dominantní (0)** a **recesivní (1)** úroveň, jde o wired-AND. Vysílat smí víc uzlů současně. Každý vysílá ID bit po bitu a zároveň čte sběrnici. Uzel, který vyšle recesivní 1, ale přečte dominantní 0, **prohrál**: přestane vysílat a stane se přijímačem.

Vítěz (zpráva s **nejnižším ID**, nejvíc nul na začátku) pokračuje **bez poškození** své zprávy, takže arbitráž je nedestruktivní a čas se neztratí. Poražení to zkusí znovu po skončení rámce.

**Determinismus:** zpráva s nejvyšší prioritou vždy vyhraje a latence je omezená (nejvýše čekání na dokončení rozběhnutého rámce). Lze ji spočítat (analýza plánovatelnosti CAN).

### 3. LIN jako pod-sběrnice pod CAN

> **⚡ Rychlá odpověď**
>
> **LIN** je levná jednovodičová sběrnice (do 20 kb/s) s jedním masterem, bez přesného krystalu. Obslouží nekritické funkce (okna, zrcátka) a její master je bránou do páteřního CAN.

**📝 Vysvětlení**

LIN je **levná** jednovodičová sběrnice (do 20 kb/s) s jediným **masterem** a slave uzly. Nepotřebuje přesný krystal (synchronizace na sync byte), stačí UART a jednoduchý transceiver.

Pro nekritické a pomalé funkce v autě (okna, zrcátka, sedadla, stěrače, osvětlení) by CAN byl zbytečně drahý. Řídicí jednotka (master LIN) je připojená k páteřnímu CAN a zprostředkuje (gateway). Vzniká **hierarchie**: CAN pro kritické a rychlé řízení, LIN pro levné lokální sítě uvnitř modulu dveří nebo sedadla.

### 4. DALI

> **⚡ Rychlá odpověď**
>
> DALI protokol přímo definuje **jas, scény, skupiny (16), adresy (64)** a stav svítidel. Rychlost 1200 b/s stačí: příkazy jsou krátké a řídké a reakce do desítek ms je pro oko okamžitá.

**📝 Vysvětlení**

DALI (Digital Addressable Lighting Interface, IEC 62386) je **specializovaný na řízení osvětlení**. Protokol přímo definuje doménové pojmy: **jas** (logaritmická křivka stmívání), **scény**, **skupiny** (až 16) a adresy svítidel (64), stav lampy a poruchy, fade time.

Rychlost je jen 1200 b/s, ale **pomalost nevadí**: příkazy přicházejí zřídka (člověk mačká vypínač), reakce do desítek ms je pro oko okamžitá, data jsou krátká a nejde o regulaci v reálném čase. Výhodou je jednoduchá dvouvodičová sběrnice bez polarity, napájená z řídicí jednotky, odolná a s dlouhým dosahem (300 m).

## 6.6 Návrh sériového protokolu

*Zdroj:* [Skripta, str. 127](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132)


### 1. Syrové bajty nestačí

> **⚡ Rychlá odpověď**
>
> Sběrnice přenáší jen proud bajtů bez hranic a významu. Protokol přidává **rámcování**, typ a délku, **detekci chyb (CRC)**, spolehlivost (ACK, číslování, opakování), adresování a definované kódování dat.

**📝 Vysvětlení**

Sběrnice (UART) přenáší jen **proud bajtů** bez struktury. Přijímač neví, **kde zpráva začíná a končí**, co znamená, zda je kompletní a nepoškozená, a zda vůbec dorazila. Protokol nad ní přidává:
- **rámcování** (hranice zpráv, resynchronizace),
- **typ, ID a délku** zprávy (interpretace),
- **detekci chyb** (CRC),
- **spolehlivost** (ACK, sekvenční čísla, retransmise, timeout),
- **adresování** a verzování a definované kódování dat (marshalling, endianita).

### 2. Oddělovač vs. délkový prefix; COBS

> **⚡ Rychlá odpověď**
>
> - **Oddělovač:** snadná resynchronizace, ale v datech se musí escapovat.
> - **Délka:** efektivní, ale poškozená délka rozbije synchronizaci.
> - **COBS:** odstraní z dat nulové bajty, nula je pak jednoznačný oddělovač; režie nejvýš 1 B na 254 B.

**📝 Vysvětlení**

- **Oddělovač (delimiter):** konec rámce označuje speciální bajt (např. `\n` nebo 0x00). Resynchronizace je snadná (počká se na oddělovač), ale **bajt se nesmí objevit v datech**, takže je nutný escaping (SLIP, HDLC byte stuffing). Ten mění délku a v nejhorším případě ji zdvojnásobí.
- **Délkový prefix:** hlavička obsahuje délku. Je efektivní pro binární data, ale po poškození bajtu délky přijímač **ztratí synchronizaci** (čte špatný počet bajtů) a obnovení je obtížné, proto se kombinuje se start bajtem a CRC.
- **COBS (Consistent Overhead Byte Stuffing):** zakóduje data tak, aby **neobsahovala nulový bajt**. Každý blok začíná bajtem s počtem bajtů do další nuly. Nula pak slouží jako jednoznačný oddělovač rámce. Režie je **konstantní a malá** (nejvýše 1 bajt na 254 bajtů) a resynchronizace triviální.

### 3. CRC, ACK, sekvenční čísla, retransmise

> **⚡ Rychlá odpověď**
>
> - **CRC** odhalí poškozený rámec, ten se zahodí. **ACK** potvrdí správný.
> - **Timeout** → retransmise. **Sekvenční číslo** odhalí duplikát a pořadí.
> - Dohromady **ARQ**: každá zpráva právě jednou a ve správném pořadí.

**📝 Vysvětlení**

- **CRC** (cyklický redundantní součet) **detekuje poškození** rámce s vysokou pravděpodobností: všechny chyby 1–2 bitů, shluky chyb do délky stupně polynomu. Poškozený rámec se **zahodí**.
- **ACK:** příjemce potvrdí správně přijatý rámec.
- **Timeout a retransmise:** nepřijde-li ACK včas (rámec nebo ACK se ztratil či poškodil), odesílatel rámec **pošle znovu**.
- **Sekvenční číslo:** rozpozná **duplikáty** (retransmise po ztraceném ACK) a pořadí. Příjemce duplikát potvrdí, ale nezpracuje znovu.

Dohromady tvoří **ARQ** (Automatic Repeat reQuest, např. stop-and-wait, sliding window): spolehlivé doručení každé zprávy právě jednou a ve správném pořadí.

### 4. Marshalling; proč ne `memcpy` struktury

> **⚡ Rychlá odpověď**
>
> **Marshalling** převede strukturu na přesně definovanou posloupnost bajtů nezávislou na platformě. `memcpy` struktury ne: **padding**, **endianita**, různé velikosti typů, ukazatele a únik obsahu výplně.

**📝 Vysvětlení**

**Marshalling** (serializace) je převod datové struktury na **přesně definovanou posloupnost bajtů** (pořadí polí, šířky, endianita, kódování) nezávislou na platformě a zpětně (unmarshalling).

Struktura v C se nesmí posílat přes `memcpy`, protože:
- **padding (výplň):** překladač vkládá mezi členy zarovnávací bajty, jejichž umístění závisí na překladači a architektuře,
- **endianita:** pořadí bajtů vícebajtových čísel se liší (ARM LE vs. síťové BE),
- **velikosti typů** (`int`, `long`, `enum`, `bool`) se mezi platformami liší,
- ukazatele nemají na druhé straně smysl a float formát nemusí být stejný,
- odesílá se i obsah paddingu, což je únik dat.

Správně se jednotlivá pole zapisují explicitně po bajtech s danou endianitou.

### 5. Deserializace nedůvěryhodného vstupu

> **⚡ Rychlá odpověď**
>
> Podvržená délka použitá při kopírování **přeteče buffer** (převzetí řízení), hrozí i čtení mimo meze a pád. **Kontroly:** `LEN` proti velikosti bufferu před kopírováním, CRC před interpretací, meze všech polí, whitelist typů.

**📝 Vysvětlení**

Data ze sběrnice mohou být poškozená nebo **záměrně podvržená** útočníkem. Parser, který jim věří (např. pole `LEN` v hlavičce použije jako počet bajtů ke kopírování), může:
- **přetéct buffer** (zápis za konec pole, tedy přepsání zásobníku, převzetí řízení, klasický exploit),
- číst mimo meze (únik dat),
- zacyklit se nebo spadnout (DoS),
- přijmout nesmyslné hodnoty (nebezpečný povel aktuátoru).

**Kontroly:**
- **`LEN`** ověřit proti maximální velikosti bufferu a očekávané délce pro daný typ zprávy, ještě před kopírováním,
- **meze polí** (indexy, počty prvků, rozsahy hodnot, enumy) ověřit před použitím,
- **CRC ověřit před jakoukoli interpretací** obsahu, tedy nepoužívat data, dokud není rámec ověřen jako celý a neporušený,
- typ a verzi zprávy kontrolovat whitelistem, neplatné rámce zahazovat a parser psát jako konečný automat s timeoutem.

### 6. Konečný automat pro příjem rámce

> **⚡ Rychlá odpověď**
>
> Automat zpracovává bajty po jednom: `START → HLAVIČKA → DÉLKA → DATA → CRC`. Při chybě nebo timeoutu se vrátí na začátek a hledá další start, takže se po ztrátě bajtu znovu synchronizuje a nikdy neuvízne.

**📝 Vysvětlení**

Parser je **stavový automat**, který zpracovává bajty po jednom: `ČEKEJ_START → HLAVIČKA → DÉLKA → DATA → CRC → (platný rámec) → ČEKEJ_START`. Každý bajt posune stav. Při chybě (neplatná délka, špatný CRC, **timeout** mezi bajty) se automat **vrátí do výchozího stavu** a hledá další start nebo oddělovač.

**Robustnost:** po ztrátě nebo poškození bajtu nebo připojení uprostřed proudu se automat po nejvýše jednom chybném rámci **znovu synchronizuje** na další začátek rámce. Nikdy neuvízne a zpracuje každý bajt v O(1). Lze ho volat přímo z ISR nebo při čtení z kruhového bufferu.
