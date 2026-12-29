# Skripta 6: Přístrojové sběrnice

Otázky jsou kontrolní otázky ze skript [[1, s. 130]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=135), [[1, s. 131]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=136), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Osy výběru:** synchronní/asynchronní, počet vodičů, single-ended/diferenciální, master-slave/multi-master, topologie, determinismus, napájení a izolace [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124), [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=8).
> - **SPI:** SCK, MOSI, MISO, CS; full-duplex, desítky MHz, bez adres a potvrzení [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127). CPOL = klidová úroveň, CPHA = vzorkuje první (0), nebo druhá (1) hrana [[7, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=14).
> - **I²C:** SDA a SCL open-drain s pull-upy (wired-AND, 0 dominantní), adresy 7/10 bitů, ACK po bajtu, 100/400 kHz, 1 a 3,4 MHz [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126). Arbitráž a clock stretching [[7, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=24), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25).
> - **1-Wire:** jeden vodič, 64bitová ROM adresa, parazitní napájení [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128). **I3C:** nástupce I²C, přerušení po sběrnici [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36). **I²S:** zvuk (hodiny bitů, výběr kanálu, data) [[7, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=37).
> - **UART:** rámec start + 8 bitů + stop, odchylka rychlosti nejvýš ≈ 2 % na stranu [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40). **RS-232** jeden na jednoho, ±12 V [[7, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=44). **RS-485** diferenciální, multi-drop, stovky metrů, 120 Ω na obou koncích [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45).
> - **CAN:** zprávy s ID, nižší ID = vyšší priorita, nedestruktivní arbitráž, CRC a ACK [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55), [[7, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=56). **LIN:** levná jednovodičová podsběrnice [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131). **DALI:** osvětlení, Manchester, 1200 b/s [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64).
> - **Protokol nad sběrnicí:** rámcování (délka, nebo oddělovač s COBS), CRC, pořadová čísla, ACK a opakování, pevné pořadí bajtů, kontrola délky před použitím [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[7, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=76).

---

## 6.1 Kritéria výběru sériové sběrnice

### 1. Proč neexistuje univerzální sběrnice

> **⚡ Rychlá odpověď**
>
> Požadavky jdou proti sobě: **rychlost × dosah**, počet vodičů × propustnost, cena × robustnost, determinismus × flexibilita, spotřeba. Senzor na desce, displej, auto a průmysl mají proto každý jiné optimum [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124), [[7, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=7).

**📝 Vysvětlení**

Požadavky jdou proti sobě:
- **rychlost** vs. **dosah** (rychlejší hrana a delší vedení mají přísnější meze) [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48),
- **počet vodičů a pinů** vs. propustnost [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124),
- **jednoduchost a cena** vs. robustnost (diferenciál, izolace) [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=9),
- **rychlost** vs. **determinismus**: pro řízení nestačí „rychle“, musí to být včas a zaručeně [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125),
- napájení po sběrnici a izolace [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125).

Senzor na desce (I2C, 2 vodiče, pomalu), displej (SPI, rychle) [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), auto (CAN, robustní, prioritní) [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130) a průmysl (RS-485, stovky metrů) [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129) mají každý jiné optimum. Žádná sběrnice není absolutně lepší, jde o to trefit požadavky úlohy [[1, s. 129]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=134).

### 2. Synchronní vs. asynchronní

> **⚡ Rychlá odpověď**
>
> - **Synchronní** (SPI, I2C): hodiny po vlastním vodiči, rychlost libovolná a proměnná; cenou je vodič navíc [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124).
> - **Asynchronní** (UART): hodiny se nepřenášejí, obě strany znají baud [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124); cenou je přesnost taktu (≈ 2 % na stranu) a režie start/stop bitů [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40).

**📝 Vysvětlení**

- **Synchronní** (SPI, I2C, I2S): má **samostatný hodinový vodič**. Přijímač vzorkuje podle hodin od mastera, takže rychlost nemusí být předem dohodnutá, může být vysoká a měnit se za běhu [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124). **Cena:** vodič navíc [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124) a na delší vzdálenost časový posun (skew) mezi hodinami a daty *[vlastní úvaha]*.
- **Asynchronní** (UART, RS-485): hodiny **nejsou přenášeny**. Obě strany mají **dohodnutou rychlost** (baud) a přijímač si takt obnoví z hran dat [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124). **Cena:** odchylka rychlostí nejvýš ≈ 2 % na stranu a režie start/stop bitů [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40). Výhodou je ušetřený vodič [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124).

### 3. Diferenciální signalizace

> **⚡ Rychlá odpověď**
>
> Informace je v **rozdílu napětí** dvou vodičů. Rušení i posun zemí působí na oba stejně (common mode) a v rozdílu se odečtou. Výsledek: menší rozkmit, vyšší rychlost a delší dosah (RS-485, CAN, USB) [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47).

**📝 Vysvětlení**

![Rušení se v rozdílu dvou vodičů odečte](magistr/B2M37AMP/img/s06-diferencial.svg)

*Vlastní obrázek podle* [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47)*.*

Informace je v **rozdílu napětí** dvou vodičů (A − B), ne v napětí proti zemi [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129). Rušení i posun zemí působí na oba vodiče **stejně** (souhlasné rušení, common mode) a v rozdílu se **odečtou** [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47). Platí to jen v rozsahu společného napětí přijímače: RS-485 −7 až +12 V, CAN −2 až +7 V [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47).

Opačné proudy ve dvojici navíc snižují **vyzařování** [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47). RS-485 tak zvládne 100 kbit/s na 1200 m [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45); diferenciální páry mají i CAN, USB a Ethernet [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129).

### 4. On-board vs. field sběrnice

> **⚡ Rychlá odpověď**
>
> - **On-board** (I2C, SPI, I2S, 1-Wire): cm až desítky cm, společná zem, levné, bez ochran [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=9).
> - **Field** (RS-485, CAN, LIN, DALI): m až km mezi zařízeními, diferenciální nebo robustní vrstva, zakončení, ochrany, detekce chyb [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=9).

**📝 Vysvětlení**

- **On-board** (I2C, SPI, I2S, 1-Wire): spojují čip se součástkami na jedné desce, řádově **centimetry**. Signál je single-ended, vztažený ke společné zemi, topologie jednoduchá a MCU bývá master [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=9).
- **Field** (RS-485, CAN, LIN, DALI): propojují **samostatná zařízení** na metry až stovky metrů v rušivém prostředí. Mají diferenciální nebo jinak robustní fyzickou vrstvu, zakončení, často galvanickou izolaci a determinismus [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=9).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 119]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=124), [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[1, s. 129]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=134)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=7), [[7, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=9), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 6.2 On-board synchronní sběrnice: SPI a I2C

### 1. Výběr zařízení u SPI

> **⚡ Rychlá odpověď**
>
> Každý slave má vlastní vodič **CS** (aktivní v 0), ostatní nechají MISO ve vysoké impedanci. Neškáluje, protože každé další zařízení potřebuje další pin (3 + N vodičů) [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12).

**📝 Vysvětlení**

![Zapojení SPI se třemi zařízeními](magistr/B2M37AMP/img/s06-spi.svg)

*Vlastní obrázek podle* [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12)*.*

SPI vybírá slave **samostatným vodičem CS/SS** (chip select, aktivní v 0). Master stáhne CS konkrétního zařízení a jen to komunikuje na MISO, ostatní mají MISO ve vysoké impedanci [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12).

**Neškáluje:** každé další zařízení potřebuje **další pin CS** na masteru (N zařízení = 3 + N vodičů) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12). Alternativou je daisy-chain, který ale vyžaduje podporu zařízení a každý zápis znamená přenos celého řetězu [[7, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18).

### 2. Open-drain u I2C

> **⚡ Rychlá odpověď**
>
> Zařízení linku jen stahují do 0 a jedničku dělá pull-up (**wired-AND**). Více zařízení tak může vysílat bez zkratu a funguje **arbitráž, ACK i clock stretching** [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=24).

**📝 Vysvětlení**

![Výstup push-pull a open-drain](magistr/B2M37AMP/img/s02-push-pull.svg)

*Vlastní obrázek podle* [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=24)*.*

Na SDA a SCL je víc zařízení a každé může linku jen **stáhnout do 0**. Úroveň 1 zajistí pull-up rezistor. Vzniká **wired-AND**: linka je v 1, jen když ji nikdo netáhne do 0 [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=24).

Umožní to:
- **bez konfliktu** může vodič stáhnout kdokoli [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126) (dvojčinné výstupy by při 0 proti 1 udělaly zkrat *[vlastní úvaha]*),
- **arbitráž více masterů** (kdo vysílá 1 a vidí 0, prohrál a odstoupí), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=24)
- **ACK:** přijímač stáhne SDA po každém bajtu [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=21),
- **clock stretching:** slave drží SCL v 0, [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25)
- propojení zařízení s různým napájením (s převodníkem úrovní nebo při slučitelných úrovních) [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27).

### 3. Clock stretching a ACK v I2C

> **⚡ Rychlá odpověď**
>
> - **Clock stretching:** pomalý slave drží SCL v 0 a master čeká [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25).
> - **ACK:** přijímač po každém bajtu stáhne SDA (přijato). **NACK:** SDA zůstane v 1 (nepotvrzeno, konec čtení) [[7, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=21).

**📝 Vysvětlení**

![Devátý takt s ACK a clock stretching](magistr/B2M37AMP/img/s06-i2c-ack.svg)

*Vlastní obrázek podle* [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25)*.*

- **Clock stretching:** pomalé zařízení **podrží SCL v 0** i poté, co ho master uvolnil. Master kontroluje, zda SCL skutečně vystoupala do 1, a dokud čte 0, čeká. Pomalé zařízení tak získá potřebný čas bez ztráty dat [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25). Master potřebuje časový limit, protože zaseknuté zařízení může sběrnici zablokovat [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=28).
- **ACK/NACK:** po každém bajtu přijímač v 9. taktu stáhne SDA (ACK = přijato) [[7, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=21). NACK (SDA zůstane v 1) ukončuje čtení [[7, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=21), [[7, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=22) nebo znamená, že zařízení s danou adresou neodpovědělo *[vlastní úvaha podle* [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126)*]*. Master tak ví, zda přenos uspěl, a může opakovat nebo skončit (STOP).

### 4. SPI vs. I2C

> **⚡ Rychlá odpověď**
>
> - **SPI:** desítky MHz, full-duplex, 4 vodiče + CS na zařízení, bez ACK → displeje, Flash, rychlé ADC [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29).
> - **I2C:** 100 kHz–1 MHz, 2 vodiče pro všechny, adresy a ACK → senzory, EEPROM [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29).
> - Rozhoduje **propustnost** vs. **počet pinů a zařízení** [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29).

**📝 Vysvětlení**

| Kritérium | SPI | I2C |
|---|---|---|
| Rychlost | desítky MHz, full-duplex | 100 kHz – 1 MHz (3,4 MHz HS) |
| Vodiče | 4 + CS na zařízení | 2 pro všechna zařízení |
| Adresování | HW pinem CS | 7/10bitová adresa v protokolu |
| Potvrzení | ne | ACK |
| Vhodné pro | displeje, Flash, ADC, rychlé proudy | senzory, EEPROM, konfigurace, mnoho zařízení |

Tabulka vychází ze srovnání ve skriptech a na slidech [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29). Rozhoduje potřebná **rychlost a propustnost** (SPI), nebo **počet pinů a zařízení** (I2C) [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127). Roli hraje také podpora konkrétní součástky.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 120]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=125), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=12), [[7, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=18), [[7, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=21), [[7, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=22), [[7, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=24), [[7, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=25), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27), [[7, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=28), [[7, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=29)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 6.3 On-board minimalistické a moderní: 1-Wire, I3C, I2S

### 1. 1-Wire: data i napájení po jednom vodiči

> **⚡ Rychlá odpověď**
>
> - **Napájení:** linka je v klidu v 1 a přes diodu nabíjí v zařízení kondenzátor (parazitní napájení), ze kterého běží během pulsů do 0 [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128).
> - **Data:** délka pulsu v časovém slotu, krátký (~6 µs) = 1, dlouhý (~60 µs) = 0. Začíná reset a presence pulsem [[7, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=32).

**📝 Vysvětlení**

![Napájení po datovém vodiči a délka pulsů 1-Wire](magistr/B2M37AMP/img/s06-1wire.svg)

*Vlastní obrázek podle* [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=32)*.*

Linka je open-drain s pull-upem a v klidu je v 1. Zařízení si z ní nabíjí interní **kondenzátor (parazitní napájení)** přes diodu a během krátkých pulsů do 0 z něj běží [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=33).

Data se kódují **délkou pulsu v časových slotech**: master stáhne linku. Krátký puls (~6 µs) znamená zápis 1, dlouhý puls (~60 µs) zápis 0. Při čtení master krátce stáhne linku a zařízení ji buď podrží v 0 (bit 0), nebo pustí (bit 1). Komunikace začíná reset pulsem (≥ 480 µs) a presence pulsem [[7, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=32), [[7, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=33). Každé zařízení má 64bitovou ROM adresu, takže jich na vodiči může být víc [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128).

### 2. I3C oproti I2C

> **⚡ Rychlá odpověď**
>
> Vyšší rychlost (12,5 MHz, push-pull data), **přerušení po sběrnici** bez pinu INT, **dynamické adresy**, nižší spotřeba a zpětná kompatibilita s I2C. Pro mnoho senzorů to znamená méně pinů a snazší integraci [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36).

**📝 Vysvětlení**

- **Vyšší rychlost:** 12,5 MHz SDR (až ~33 Mb/s HDR) díky **push-pull** pro data (open-drain jen pro arbitráž) [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36).
- **In-band interrupt (IBI):** senzor může žádat o přerušení **po sběrnici** bez samostatného pinu INT [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36).
- **Dynamické přidělování adres** (bez konfliktů pevných adres), hot-join [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36).
- **Nižší spotřeba** [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36); přispívá k ní dvojčinný budič dat, protože méně proudu teče přes pull-upy *[vlastní úvaha]*.
- Společné příkazy (CCC) a zpětná kompatibilita: zařízení I2C mohou na sběrnici zůstat, nesmějí však používat clock stretching [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36).

Pro **senzorové systémy** (telefony, wearables, mnoho senzorů) to znamená méně pinů (žádné INT linky), vyšší rychlost, nižší spotřebu a jednodušší integraci mnoha senzorů [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36).

### 3. I2S, DMA a převodníky

> **⚡ Rychlá odpověď**
>
> I2S nese **nepřetržitý proud audio vzorků** mezi pamětí a kodekem (ADC, DAC) a každý vzorek musí přijít včas. Proto cirkulární DMA s HT/TC: CPU zpracovává bloky místo přerušení na každý vzorek [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=37).

**📝 Vysvětlení**

I2S přenáší **proud audio vzorků** (hodiny symbolů CK, výběr levého/pravého kanálu WS, data SD) mezi MCU a audio kodekem, tedy externím ADC a DAC [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[7, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=37). Data tečou nepřetržitě a každý vzorek musí přijít včas, jinak nastane underrun nebo overrun [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106).

To je přesně vzor z kapitoly 5: **cirkulární DMA s HT/TC (dvojitý buffer)** přesouvá vzorky mezi pamětí a I2S bez zásahu CPU a CPU zpracovává poloviny bufferu [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[1, s. 130]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=135), [[7, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=37). Bez DMA by přerušení na každý vzorek (48 kHz × 2 kanály) zbytečně zatěžovalo jádro *[vlastní úvaha podle* [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15)*]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106), [[1, s. 123]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=128), [[1, s. 130]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=135)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=32), [[7, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=33), [[7, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=36), [[7, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=37)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 6.4 Field a síťové: diferenciál, vzdálenost, robustnost

### 1. Asynchronní rámec UART; baud

> **⚡ Rychlá odpověď**
>
> Start bit (0), datové bity (LSB první, typicky 8), stop bit (1). Hodiny se nepřenášejí, přijímač se chytí na start bit a vzorkuje podle vlastních hodin. Proto stejný baud; odchylka nad ≈ 2 % na stranu způsobí chyby [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43).

**📝 Vysvětlení**

![Rámec UART a okamžiky vzorkování](magistr/B2M37AMP/img/s06-uart.svg)

*Vlastní obrázek podle* [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40)*.*

Rámec: v klidu je linka v 1. Po **start bitu** (0) následují **datové bity** (LSB první) a **stop bit** (1) [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40). U STM32F401 má datové slovo 8 nebo 9 bitů a stop bity mohou být 0,5; 1; 1,5 nebo 2 [[22, s. 508]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=508); volitelně se přidává parita [[7, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=41).

Hodiny se nepřenášejí. Přijímač se synchronizuje na sestupnou hranu start bitu a pak vzorkuje bity **ve středu** podle dohodnuté doby bitu ($1/\text{baud}$), s 16× převzorkováním [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40). Proto se obě strany musí dohodnout na **stejném baudu** [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129). Rozdíl taktů se během rámce sčítá a smí posunout vzorkování nejvýš o ½ bitu, takže při odchylce nad ≈ 2 % na stranu vzniknou chyby [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43) (chybný stop bit hlásí příznak FE [[7, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=41)).

### 2. RS-232 vs. RS-485

> **⚡ Rychlá odpověď**
>
> - **RS-232:** nesymetrická, ±5 až ±15 V, do ≈ 15 m, bod–bod [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=44).
> - **RS-485:** diferenciální, až 1200 m (100 kbit/s), 10 Mbit/s jen na ≈ 10 m, sběrnice 32 jednotkových zátěží, half-duplex [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45) s řízením směru DE [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).

**📝 Vysvětlení**

| | RS-232 | RS-485 |
|---|---|---|
| Signalizace | nesymetrická (proti zemi), ±5 až ±15 V | **diferenciální** (A−B), práh ±200 mV |
| Dosah / rychlost | do ≈ 15 m | až **1200 m** při 100 kbit/s, 10 Mbit/s jen na ≈ 10 m |
| Topologie | **bod–bod** (dva účastníci) | **multidrop sběrnice**, 32 jednotkových zátěží |
| Duplex | full-duplex (TX, RX) | typicky half-duplex (2 vodiče), řízení směru DE |

Hodnoty v tabulce jsou ze slidů [[7, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=44), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47). Díky diferenciální signalizaci RS-485 potlačí souhlasné rušení, takže má velký dosah a umožní **sběrnici** s desítkami zařízení (nejčastěji Modbus, master–slave) [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129). Vyžaduje ale zakončení, vedení bez dlouhých odboček [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130) a řízení směru [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46), [[7, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=51).

### 3. Proč diferenciální přenos potlačí rušení

> **⚡ Rychlá odpověď**
>
> Rušení působí na oba těsně vedené vodiče **stejně** a rozdíl $V_A - V_B$ souhlasnou složku odečte. Kroucení střídá orientaci smyček, takže se indukovaná napětí ruší [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47).

**📝 Vysvětlení**

![Rušení se v rozdílu dvou vodičů odečte](magistr/B2M37AMP/img/s06-diferencial.svg)

*Vlastní obrázek podle* [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47)*.*

Oba vodiče kroucené dvojice vedou těsně u sebe, takže vnější elektromagnetické rušení i posun zemí na ně působí **stejně** (souhlasná složka $V_{cm}$). Přijímač vyhodnocuje jen **rozdíl** $V_A - V_B$, ve kterém se souhlasná složka odečte. Kroucení navíc střídá orientaci smyček, takže indukovaná napětí se vzájemně ruší [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47).

### 4. Zakončení impedancí $Z_0$; odbočky a topologie

> **⚡ Rychlá odpověď**
>
> Na dlouhém vedení se vlna od konce s jinou impedancí **odráží**. Rezistor $Z_0$ (~120 Ω) na **obou koncích** ji pohltí. Odbočky jsou nezakončené a odrážejí také, proto lineární sběrnice s co nejkratšími odbočkami, ne hvězda [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48).

**📝 Vysvětlení**

![Zakončení sběrnice na obou koncích](magistr/B2M37AMP/img/s06-zakonceni.svg)

*Vlastní obrázek podle* [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48)*.*

Na dlouhém vedení (zpoždění srovnatelné s dobou hrany) se signál chová jako vlna. Na konci vedení s jinou impedancí se hrana **odrazí** a zkreslí následující bity. **Zakončovací rezistor = $Z_0$** (~120 Ω u RS-485 a CAN) na **obou koncích** energii hrany pohltí [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48). Na obou proto, že vysílat může kterýkoli uzel a vlny jdou oběma směry *[vlastní úvaha]*.

**Odbočky (stubs)** jsou nezakončené kousky vedení a samy odrážejí, proto musí být jejich zpoždění **mnohem kratší než doba hrany**. Topologie má být **lineární sběrnice (daisy-chain)** se zakončením na koncích, ne hvězda [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48).

### 5. Galvanická izolace; level shifting u I2C

> **⚡ Rychlá odpověď**
>
> - **Izolace:** přenos bez vodivého spojení; nutná při různých potenciálech zemí, v průmyslu a v medicíně [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49).
> - **Level shifting:** jen různé úrovně (3,3 V / 5 V) při **společné zemi** [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49), jeden N-MOSFET na vodič + pull-upy na obou stranách [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27).

**📝 Vysvětlení**

![Převod úrovní a galvanická izolace](magistr/B2M37AMP/img/s06-level-shift.svg)

*Vlastní obrázek podle* [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49)*.*

**Galvanická izolace** (optočlen, digitální izolátor kapacitní nebo magnetický) přenáší signál bez vodivého spojení [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49). Řeší:
- **zemní smyčky a rozdíly potenciálů zemí** mezi vzdálenými uzly, které by mohly vysílač zničit [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49),
- **bezpečnost**: chrání obvod i člověka, proto je povinná v medicíně a průmyslu [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49).

Je nutná všude, kde se potenciály zemí liší o stovky voltů [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130) nebo kde rozdíl vyjde z rozsahu společného napětí přijímače (RS-485 −7 až +12 V) [[7, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=51). Izolovaný transceiver má bariéru v pouzdře a druhou stranu napájí izolovaný měnič DC-DC [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49).

**Level shifting u I2C** řeší jednodušší případ: **společná zem**, ale různé napěťové úrovně (3,3 V vs. 5 V). Obousměrný převodník (jeden N-MOSFET na vodič a pull-upy na obou stranách) využívá open-drain povahu [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27). Izolace oproti tomu odděluje **i galvanickou referenci**, tedy různé země [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 124]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129), [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=41), [[7, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43), [[7, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=44), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46), [[7, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=47), [[7, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=48), [[7, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=49), [[7, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=51)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 508]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=508)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 6.5 Zprávově orientované a aplikační: CAN, LIN, DALI

### 1. Zprávově orientovaný CAN

> **⚡ Rychlá odpověď**
>
> Zpráva nese **identifikátor obsahu**, ne adresu cíle; uzly si vyberou ty, které jsou pro ně relevantní [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130). ID zároveň určuje prioritu [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55). Odesílatel nemusí znát příjemce a zprávu může přijmout víc uzlů najednou.

**📝 Vysvětlení**

Zpráva nenese adresu cíle, ale **identifikátor obsahu** (co zpráva znamená, např. „otáčky motoru“) [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55). Dostanou ji všechny uzly a každý si podle filtrů ID vybere, které rámce přijme; ostatní zahodí řadič bez účasti jádra [[7, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=60).

Oproti adresování uzlů (první tři body plynou z toho, že se adresují data, ne uzly [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130)):
- odesílatel nemusí znát příjemce,
- jedna zpráva se doručí libovolně mnoha příjemcům současně, [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=60)
- nový uzel se přidá bez změny ostatních,
- **identifikátor zároveň určuje prioritu** [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55).

### 2. Nedestruktivní arbitráž CAN

> **⚡ Rychlá odpověď**
>
> Uzly vysílají ID bit po bitu a čtou sběrnici; kdo vyšle recesivní 1 a přečte dominantní 0, odstoupí. **Nejnižší ID** pokračuje bez poškození zprávy. Nejvyšší priorita čeká nejvýš na dokončení rozběhnutého rámce [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55).

**📝 Vysvětlení**

![Arbitráž dvou uzlů na CAN](magistr/B2M37AMP/img/s06-can-arbitraz.svg)

*Vlastní obrázek podle* [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55)*.*

Sběrnice má **dominantní (0)** a **recesivní (1)** úroveň, jde o wired-AND. Vysílat smí víc uzlů současně. Každý vysílá ID bit po bitu a zároveň čte sběrnici. Uzel, který vyšle recesivní 1, ale přečte dominantní 0, **prohrál**: přestane vysílat a stane se přijímačem [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=54), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55).

Vítěz (zpráva s **nejnižším ID**, nejvíc nul na začátku) pokračuje **bez poškození** své zprávy, takže arbitráž je nedestruktivní a čas se neztratí. Poražení to zkusí znovu po skončení rámce [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55).

**Determinismus:** zpráva s nejvyšší prioritou vždy vyhraje a čeká nejvýš na dokončení právě vysílaného rámce (≤ 135 bitů, při 500 kbit/s 270 µs) [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55). Latence zpráv s nízkou prioritou omezená není [[7, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=62).

### 3. LIN jako pod-sběrnice pod CAN

> **⚡ Rychlá odpověď**
>
> **LIN** je levná jednovodičová sběrnice (do 20 kb/s) s jedním masterem, bez přesného krystalu. Obslouží nekritické funkce (okna, zrcátka) a její master je bránou do páteřního CAN [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), [[7, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=63).

**📝 Vysvětlení**

LIN je **levná** jednovodičová sběrnice postavená na UART s jediným **masterem** [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), do 20 kbit/s a nejvýš 16 uzlů. Podřízený uzel nepotřebuje přesný krystal, délku bitu si změří ze znaku sync 0x55 [[7, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=63).

Pomalé a nekritické funkce v autě (okénka, zrcátka, světla v kabině) robustnost a cenu CAN nepotřebují. Brána (gateway) překládá mezi rychlým páteřním CAN a levnými větvemi LIN [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), [[7, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=63). Vzniká **hierarchie**: CAN pro kritické řízení, LIN pro levné lokální funkce.

### 4. DALI

> **⚡ Rychlá odpověď**
>
> DALI protokol přímo definuje **jas, scény, skupiny (16), adresy (64)** a stav svítidel. Rychlost 1200 b/s stačí: příkazy jsou krátké a řídké a reakce do desítek ms je pro oko okamžitá [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64).

**📝 Vysvětlení**

DALI (Digital Addressable Lighting Interface, IEC 62386) je **šitá na jednu aplikaci, řízení osvětlení** [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64). Protokol přímo definuje pojmy oboru: **úroveň jasu**, **scény** (16), **skupiny** (16) a krátké adresy svítidel (64) [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64).

Rychlost je jen 1200 b/s, ale **pomalost nevadí**: povel trvá ≈ 16 ms a desítky povelů za sekundu na řízení jasu plně postačují [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64). Výhodou je odolnost, jednoduchá instalace a standardizované příkazy [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131), dva vodiče bez polarity, které nesou data i napájení rozhraní, a délka až 300 m [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 125]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=130), [[1, s. 126]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=131)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=54), [[7, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=55), [[7, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=60), [[7, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=62), [[7, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=63), [[7, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=64)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 6.6 Návrh sériového protokolu

### 1. Syrové bajty nestačí

> **⚡ Rychlá odpověď**
>
> Sběrnice přenáší jen proud bajtů bez hranic a významu. Protokol přidává **rámcování**, typ a délku, **detekci chyb (CRC)**, spolehlivost (ACK, číslování, opakování), adresování a definované kódování dat [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133).

**📝 Vysvětlení**

Sběrnice (UART) přenáší jen **proud bajtů** bez struktury. Přijímač neví, **kde zpráva začíná a končí**, zda je neporušená, komu patří a zda vůbec dorazila [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[1, s. 248]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=253). Protokol nad ní přidává:
- **rámcování** (hranice zpráv, resynchronizace), [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254)
- **typ, ID a délku** zprávy (interpretace), [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132)
- **detekci chyb** (CRC), [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132)
- **spolehlivost** (ACK, sekvenční čísla, retransmise, timeout), [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132)
- **adresování** a verzování [[1, s. 254]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=259) a definované kódování dat (marshalling, endianita) [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133).

### 2. Oddělovač vs. délkový prefix; COBS

> **⚡ Rychlá odpověď**
>
> - **Oddělovač:** snadná resynchronizace, ale v datech se musí escapovat [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254).
> - **Délka:** efektivní, ale poškozená délka rozbije synchronizaci [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254).
> - **COBS:** odstraní z dat nulové bajty, nula je pak jednoznačný oddělovač; režie nejvýš 1 B na 254 B [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254), [[7, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=71).

**📝 Vysvětlení**

![Tři způsoby rámcování](magistr/B2M37AMP/img/s06-ramcovani.svg)

*Vlastní obrázek podle* [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254), [[7, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=71)*.*

- **Oddělovač (delimiter):** hranici rámce označuje vyhrazený bajt (např. 0x7E nebo 0x00). Resynchronizace je snadná (počká se na oddělovač), ale **bajt se nesmí objevit v datech**, takže je nutná úniková sekvence (byte stuffing). Ta mění délku a v nejhorším případě ji zdvojnásobí [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254), [[7, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=71).
- **Délkový prefix:** hlavička obsahuje délku. Je kompaktní, ale po ztrátě bajtu přijímač **ztratí synchronizaci** a špatně přečte i další rámce, proto se kombinuje s úvodní značkou (SOF) a CRC [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254), [[7, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=71).
- **COBS (Consistent Overhead Byte Stuffing):** zakóduje data tak, aby **neobsahovala nulový bajt**. Před každý úsek vloží bajt s délkou do další nuly. Nula pak slouží jako jednoznačný oddělovač rámce. Režie je **pevná a malá** (nejvýše 1 bajt na 254 bajtů) a resynchronizace spolehlivá [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254), [[7, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=71).

### 3. CRC, ACK, sekvenční čísla, retransmise

> **⚡ Rychlá odpověď**
>
> - **CRC** odhalí poškozený rámec, ten se zahodí. **ACK** potvrdí správný [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133).
> - **Timeout** → retransmise. **Sekvenční číslo** odhalí duplikát a pořadí [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132).
> - Dohromady **ARQ** [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255): každá zpráva se zpracuje jednou a ve správném pořadí.

**📝 Vysvětlení**

- **CRC** (cyklický redundantní součet) **detekuje poškození** rámce: všechny jednobitové chyby [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255), shluky chyb do šířky CRC a s vhodným polynomem každý lichý počet chybných bitů [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72). Poškozený rámec se **zahodí** [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255); CRC chybu jen detekuje, neopraví [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72).
- **ACK:** příjemce potvrdí správně přijatý rámec [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132).
- **Timeout a retransmise:** nepřijde-li ACK včas (rámec nebo ACK se ztratil či poškodil), odesílatel rámec **pošle znovu** [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[7, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=73).
- **Sekvenční číslo:** rozpozná **duplikáty** (retransmise po ztraceném ACK) a pořadí. Příjemce duplikát potvrdí, ale nezpracuje znovu [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[7, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=73).

Dohromady tvoří **ARQ** (Automatic Repeat reQuest) [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255), buď jednoduché stop-and-wait, nebo výkonnější klouzavé okno (sliding window) [[1, s. 251]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=256). U CAN to zajišťuje řadič, nad UART a RS-485 software [[7, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=73).

### 4. Marshalling; proč ne `memcpy` struktury

> **⚡ Rychlá odpověď**
>
> **Marshalling** převede strukturu na přesně definovanou posloupnost bajtů nezávislou na platformě. `memcpy` struktury ne: **padding**, **endianita**, různé velikosti typů [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 251]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=256).

**📝 Vysvětlení**

**Marshalling** (serializace) je převod datové struktury na **přesně definovanou posloupnost bajtů** (pořadí polí, šířky, endianita, kódování) nezávislou na platformě a zpětně (unmarshalling) [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 251]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=256).

Struktura v C se nesmí posílat přes `memcpy`, protože:
- **padding (výplň):** překladač vkládá mezi členy zarovnávací bajty, jejichž umístění závisí na překladači a architektuře, [[1, s. 251]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=256), [[7, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=74)
- **endianita:** pořadí bajtů vícebajtových čísel se liší (ARM LE vs. síťové BE), [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 251]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=256)
- **velikosti typů**: `int` nemá šířku danou standardem, proto se používají typy jako `uint16_t` [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257),
- ukazatele nemají na druhé straně smysl *[vlastní úvaha]*,
- odesílá se i obsah výplně *[vlastní úvaha]*. Atribut `packed` výplň zruší, ale zavádí nezarovnané přístupy [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[7, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=74).

Správně se jednotlivá pole zapisují explicitně po bajtech s danou endianitou [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[7, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=74).

### 5. Deserializace nedůvěryhodného vstupu

> **⚡ Rychlá odpověď**
>
> Podvržená délka použitá při kopírování **přeteče buffer** a přepíše sousední paměť [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257). **Kontroly:** `LEN` proti velikosti bufferu před kopírováním, CRC před interpretací, meze všech polí [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 253]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=258).

**📝 Vysvětlení**

Data ze sběrnice mohou být poškozená nebo **záměrně podvržená** útočníkem [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257). Parser, který jim věří (např. pole `LEN` v hlavičce použije jako počet bajtů ke kopírování), může:
- **přetéct buffer**: zápis za konec pole přepíše sousední paměť [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257),
- číst mimo meze nebo spadnout *[vlastní úvaha]*,
- přijmout nesmyslné hodnoty, např. střídu PWM mimo 0–100 % [[7, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=75).

**Kontroly:**
- **`LEN`** ověřit proti maximální velikosti bufferu a očekávané délce pro daný typ zprávy, ještě před kopírováním, [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257), [[1, s. 253]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=258)
- **meze polí** (indexy, počty prvků, rozsahy hodnot, enumy) ověřit před použitím, [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 253]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=258)
- **CRC ověřit před jakoukoli interpretací** obsahu, tedy nepoužívat data, dokud není rámec ověřen jako celý a neporušený, [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 253]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=258)
- neznámý typ zprávy zpracovat definovaně (u TLV přeskočit podle délky) [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257), neplatné rámce zahazovat a parser psát jako konečný automat s časovým limitem [[7, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=75).

### 6. Konečný automat pro příjem rámce

> **⚡ Rychlá odpověď**
>
> Automat zpracovává bajty po jednom: `START → HLAVIČKA → DÉLKA → DATA → CRC`. Při chybě nebo timeoutu se vrátí na začátek a hledá další start, takže se po ztrátě bajtu znovu synchronizuje a nikdy neuvízne [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255), [[7, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=75).

**📝 Vysvětlení**

![Stavový automat příjmu rámce](magistr/B2M37AMP/img/s06-automat.svg)

*Vlastní obrázek podle* [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[7, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=75)*.*

Parser je **stavový automat**, který zpracovává bajty po jednom: `ČEKEJ_START → DÉLKA → DATA → CRC → (platný rámec) → ČEKEJ_START` [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255). Každý bajt posune stav. Při chybě (neplatná délka, špatný CRC, **timeout** mezi bajty) se automat **vrátí do výchozího stavu** a hledá další start [[7, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=75).

**Robustnost:** po ztrátě nebo poškození bajtu se automat vrátí na začátek a **znovu synchronizuje** na další SOF [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255). Neblokuje čekáním, na každý bajt udělá jeden krok, a lze ho proto volat přímo z ISR [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 127]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=132), [[1, s. 128]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=133), [[1, s. 248]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=253), [[1, s. 249]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=254), [[1, s. 250]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=255), [[1, s. 251]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=256), [[1, s. 252]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=257), [[1, s. 253]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=258), [[1, s. 254]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=259)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=71), [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72), [[7, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=73), [[7, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=74), [[7, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=75)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
