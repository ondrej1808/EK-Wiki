# Skripta 13: Bezpečnost embedded zařízení

Otázky jsou kontrolní otázky ze skript [[1, s. 236]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=241), [[1, s. 237]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=242), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Cíle:** důvěrnost, integrita, dostupnost. **Model hrozeb:** vzdálený → lokální → fyzický → invazivní útočník. Obrana je ekonomická [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9).
> - **Specifika embedded:** fyzický přístup, bez ASLR a izolace procesů, záplaty chodí pozdě nebo vůbec [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7).
> - **Přetečení bufferu** na zásobníku přepíše uložené LR, protože pole roste k vyšším adresám. Shellcode běží ze spustitelné SRAM [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=15), [[14, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=19), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21).
> - **MPU:** regiony (RBAR, RASR), práva AP, zákaz spouštění XN. Porušení = MemManage fault. **W^X:** paměť je zapisovatelná, nebo spustitelná, nikdy obojí [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 27–31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27).
> - **ROP** řetězí existující úseky kódu (gadgety) a W^X obejde. Obrana: stack canary z TRNG, kontrola mezí, statická analýza, fuzzing [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=43), [[14, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=45), [[14, s. 47–49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=47).
> - **Secure boot:** kořen v ROM ověří podpis bootloaderu, ten aplikaci. Privátní klíč má jen výrobce, v čipu je veřejný (OTP) [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53), [[14, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=54).
> - **RDP** (F4): 0 otevřeno, 1 čtení Flash přes debug zakázáno (návrat na 0 Flash smaže), 2 trvale zamčeno [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56).
> - **OTA:** podpis, číslo verze proti downgrade, šifrovaný přenos [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58).
> - **Fyzické útoky:** debug port, odposlech sběrnic, glitching (přeskočení instrukce), postranní kanály. Obrana: RDP, šifrování, redundance, konstantní čas [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 64–68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=64).

---

## 13.1 Bezpečnostní model a attack surface

### 1. Proč je embedded bezpečnost těžší než serverová

> **⚡ Rychlá odpověď**
>
> Útočník má **fyzický přístup**, chybí **ASLR a izolace procesů**, na obranu je **málo zdrojů** a zařízení běží **roky bez záplat** [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7).

**📝 Vysvětlení**

- **Fyzický přístup útočníka** k zařízení (debug port, sběrnice, paměť, glitching, side-channel). Server je zamčený v datacentru [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7).
- **Omezené zdroje:** kryptografie a dohled stojí paměť, výkon a energii [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7).
- **Roky bez záplat:** nalezená zranitelnost zůstává zneužitelná po celou dobu životnosti [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7).
- **Chybí ochrany operačního systému:** adresy jsou deterministické (žádné ASLR) a paměťový model je plochý, bez izolace procesů jednotkou MMU [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7).
- **Spojení s fyzickým světem a stejný firmware na všech kusech:** útok může způsobit fyzickou škodu a jeden nález platí pro celou sérii *[vlastní úvaha]*.

### 2. Model CIA a váhy cílů

> **⚡ Rychlá odpověď**
>
> - **Důvěrnost** (nikdo nepovolaný nečte), **integrita** (nikdo nezmění), **dostupnost** (funguje, když je potřeba) [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8).
> - **Průmyslový regulátor:** integrita a dostupnost. **Platební terminál:** důvěrnost a integrita [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8).

**📝 Vysvětlení**

**CIA:**
- **Confidentiality (důvěrnost):** data a klíče nesmí získat nepovolaný, [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8)
- **Integrity (integrita):** data a firmware nesmí být nepozorovaně změněny, [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8)
- **Availability (dostupnost):** systém musí fungovat, když je potřeba [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8).

**Váhy podle zařízení:**
- **průmyslový regulátor:** nejvyšší **integrita a dostupnost** [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8); stejně kardiostimulátor nebo brzdy *[vlastní úvaha]*,
- **platební terminál:** nejvyšší **důvěrnost** (klíče, PIN) a **integrita** [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8),
- **chytrý měřič, kamera:** důvěrnost (soukromí) i integrita (podvod), *[vlastní úvaha]*
- **senzor teploty v budově:** nízké nároky, hlavně dostupnost a integrita (aby nebyl vstupní branou do sítě) *[vlastní úvaha]*.

### 3. Model hrozeb; třídy útočníků

> **⚡ Rychlá odpověď**
>
> Model hrozeb určuje **co** chráníme, **před kým** a jakými cestami může útočit [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233). Třídy: **vzdálený**, **lokální** (neinvazivní), **fyzický** (manipulace hardwaru), **invazivní** (dekapsulace čipu) [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9).

**📝 Vysvětlení**

**Model hrozeb (threat model)** je explicitní popis toho, proti komu a čemu se bráníme: **co chráníme** (aktiva), **jaké schopnosti má útočník** a **jakými cestami** může útočit. Bez něj se buď přepálí náklady na obranu, nebo se přehlédne reálná cesta útoku [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233).

**Třídy útočníků** (podle přístupu a schopností):
- **vzdálený:** přístup jen přes komunikační rozhraní [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9),
- **lokální:** je fyzicky u zařízení, ale útočí neinvazivně, například přes debug port nebo odposlechem sběrnic [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9),
- **fyzický:** manipuluje s hardwarem, například glitching nebo dump paměti [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9),
- **invazivní:** dekapsulace čipu v laboratoři [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9).

Cena i účinnost útoku roste v tomto pořadí [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233).

### 4. Attack surface

> **⚡ Rychlá odpověď**
>
> **Attack surface** je souhrn všech míst, kudy lze do systému proniknout (rozhraní, sběrnice, debug port, aktualizace). Vypnutí nepoužívaných rozhraní je první a nejlevnější obrana [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233).

**📝 Vysvětlení**

**Attack surface (útočná plocha)** je **množina všech vstupních bodů, které lze napadnout**. Má tři vrstvy: **softwarovou** (přetečení bufferu, injection příkazů, parsery, bootloader, downgrade), **hardwarovou** (JTAG/SWD, dump externí Flash, glitching, side-channel) a **sběrnicovou a síťovou** (odposlech I²C a SPI, útoky na CAN, Modbus a MQTT, MITM při aktualizaci) [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=10).

**Minimalizace je nejlevnější obranou:** čím menší plocha, tím méně cest útoku, a vypnutí nepoužívaných rozhraní nic nestojí za běhu [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233). Každé další rozhraní by naopak vyžadovalo trvalou obranu, testy a údržbu *[vlastní úvaha]*.

### 5. Proč je obrana „ekonomická“

> **⚡ Rychlá odpověď**
>
> Absolutní bezpečnost neexistuje. Cílem je, aby **náklady útoku převýšily jeho přínos** a náklady obrany odpovídaly hodnotě chráněného aktiva [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73).

**📝 Vysvětlení**

**Absolutní bezpečnost neexistuje.** S dostatkem času, peněz a vybavení lze prolomit vše. Cílem je proto, aby **náklady útoku převýšily jeho přínos** pro útočníka (hodnotu získaných dat, klíčů nebo podvodu) a aby **náklady obrany odpovídaly hodnotě chráněného aktiva** a riziku [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73).

Obrana se navrhuje podle modelu hrozeb a chrání se úměrně hodnotě aktiva [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 236]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=241), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73). Zařízení nemusí být nedobytné, stačí, aby útok stál víc, než přinese [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 227]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232), [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 236]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=241)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=7), [[14, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=8), [[14, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=9), [[14, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=10), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 13.2 Anatomie útoku

### 1. Zápis do lokálního pole ohrozí návratovou adresu

> **⚡ Rychlá odpověď**
>
> Lokální pole i **uložené LR** leží ve stejném rámci na zásobníku. Pole se plní k vyšším adresám, kde LR leží, takže zápis za konec pole ho přepíše a `POP {…, PC}` skočí na adresu zvolenou útočníkem [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=15).

**📝 Vysvětlení**

![Přepsání návratové adresy na zásobníku](magistr/B2M37AMP/img/s13-preteceni.svg)

*Vlastní obrázek podle* [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14)*.*

Lokální pole funkce leží **na zásobníku** v rámci funkce a **ve stejném rámci leží i uložená návratová adresa** (LR uložený prologem `PUSH {…, LR}`) a uložené registry. Zásobník roste dolů, ale pole se plní **nahoru**, takže **za koncem pole (vyšší adresy) leží uložená návratová adresa** [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=15).

Zápis za konec pole (bez kontroly mezí, např. `strcpy`, `gets`, `memcpy` s délkou od útočníka) **přepíše uložené registry a návratovou adresu**. Při `POP {…, PC}` se pak skočí na **adresu zvolenou útočníkem** [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=15).

### 2. Naivní přetečení vs. řízený útok

> **⚡ Rychlá odpověď**
>
> - **Naivní:** náhodná data v návratové adrese → HardFault, tedy **pád (DoS)** [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=17).
> - **Řízený:** útočník zná offset a vloží **platnou adresu** → program běží dál podle jeho vůle [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=17), [[14, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=18).

**📝 Vysvětlení**

- **Naivní přetečení:** přepíše návratovou adresu **náhodnými nebo nesmyslnými daty**. Skok na neplatnou adresu (nebo bez Thumb bitu, do neexistující paměti) způsobí **HardFault**, tedy **pád (DoS)**. Jde jen o selhání dostupnosti [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=17).
- **Řízený útok:** útočník **přesně zkonstruuje vstup**: zná **offset** návratové adresy a přepíše ji **platnou adresou**, kde leží jeho kód [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=18), [[14, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=19), nebo adresami existujících úseků kódu (ROP) [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237). Program **nespadne** a **pokračuje podle vůle útočníka**.

### 3. Shellcode

> **⚡ Rychlá odpověď**
>
> **Shellcode** je strojový kód vložený jako data (např. do bufferu), na který útočník přesměruje návrat. Funguje, protože procesor **nerozlišuje kód a data**: vykoná vše, kam ukáže PC, pokud to nezakáže XN [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=20).

**📝 Vysvětlení**

**Shellcode** je **strojový kód** útočníka, který se **vloží jako data** do paměti (například do přijímacího bufferu na známé adrese v SRAM) a na který se přesměruje návratová adresa [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=19), [[14, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=20).

**Funguje**, protože procesor provádí fetch, decode a execute nad tím, kam ukazuje PC, a **nerozlišuje kód a data**. Tytéž bajty jsou jednou přijatá data a podruhé program. Bez MPU je navíc celý adresní prostor spustitelný [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=20), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21).

### 4. Dvě podmínky pro spuštění shellcode

> **⚡ Rychlá odpověď**
>
> 1. **Zásobník musí být spustitelný:** Cortex-M bez MPU dovolí vykonávat kód z SRAM [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21).
> 2. **Adresa musí být předvídatelná:** pevná paměťová mapa, stejný firmware na všech kusech, žádné ASLR [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21), [[14, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=22).

**📝 Vysvětlení**

1. **Paměť se zásobníkem (bufferem) musí být spustitelná:** procesor smí vykonávat instrukce z RAM nebo zásobníku (chybí XN / W^X) [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21).
2. **Útočník musí znát (předvídat) adresu**, kam se shellcode uloží, aby na ni nasměroval návratovou adresu. Adresy musí být **předvídatelné** (bez randomizace) [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=22).

**Na embedded jsou obvykle obě splněné:**
1. Bez MPU je **celý adresní prostor spustitelný**, protože datové oblasti nemají atribut execute-never [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21).
2. **Pevná a deterministická paměťová mapa:** umístění paměti určí linker script, adresy jsou při každém spuštění totožné a **ASLR** chybí [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=22). Nejistotu na několik bajtů překryje **NOP sled** (instrukce „nedělej nic“ před shellcode) [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234).

### 5. Jak zjistit offset návratové adresy bez firmwaru

> **⚡ Rychlá odpověď**
>
> Postupně **prodlužovat vstup** a sledovat, kdy zařízení spadne (fuzzing), nebo poslat **neopakující se sekvenci** (Metasploit pattern) a offset odečíst přímo z hodnoty při pádu [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=23).

**📝 Vysvětlení**

- **Postupné prodlužování vstupu (fuzzing a pozorování pádu):** posílat stále delší vstup a sledovat, **při jaké délce zařízení spadne** nebo se změní chování (reset, HardFault). Tak se určí, kde začínají uložené registry a návratová adresa [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=23).
- **Neopakující se sekvence (Metasploit pattern):** každá čtveřice bajtů je ve vstupu **unikátní**, takže z hodnoty PC při pádu se offset odečte přímo [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[14, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=23).
- **Reverzní inženýrství** staženého firmwaru [[14, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=23), například z vlastního koupeného kusu s otevřeným debug portem *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 229]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234), [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=15), [[14, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=17), [[14, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=18), [[14, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=19), [[14, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=20), [[14, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=21), [[14, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=22), [[14, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 13.3 Paměťová izolace: MPU

### 1. Region MPU: velikost a překryv

> **⚡ Rychlá odpověď**
>
> **Region** je souvislý úsek adres s právy, spustitelností a typem paměti. Na ARMv7-M má velikost **mocninu 2 od 32 B** a základ zarovnaný na velikost. Při překryvu platí region s **nejvyšším číslem** [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=26), [[14, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27).

**📝 Vysvětlení**

**Region MPU** je **úsek adresního prostoru** s vlastními **atributy**: přístupová práva (zvlášť privilegovaný a neprivilegovaný režim), spustitelnost (XN) a typ paměti (TEX, C, B, S) [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 26–28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=26). Podle jádra je jich 8 nebo 16 [[14, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=26).

**Pravidla velikosti (ARMv7-M):**
- velikost je **mocnina 2**, od **32 B** do 4 GB, [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27)
- **základní adresa musí být zarovnaná na velikost** regionu, [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27)
- region lze rozdělit na **8 podregionů** a jednotlivě je zakázat maskou SRD [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=34).

**Překryv:** regiony se **smějí překrývat** a platí atributy regionu s **vyšším číslem**, takže lze definovat obecný region a v něm výjimku [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27). S `PRIVDEFENA` použije privilegovaný kód mimo regiony výchozí mapu [[14, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27).

### 2. XN a AP v RASR; politika W^X

> **⚡ Rychlá odpověď**
>
> **AP** určuje čtení a zápis pro privilegovaný a neprivilegovaný režim, **XN** zakazuje spouštění. **W^X:** Flash jen pro čtení a spustitelná, RAM zapisovatelná s XN = 1, takže vložený shellcode nejde spustit [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 29–31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=29).

**📝 Vysvětlení**

- **AP (Access Permissions)**, 3 bity: **čtení a zápis zvlášť pro privilegovaný a neprivilegovaný** režim. `000` = zakázáno, `001` = jen privilegovaný RW, `010` = jádro zapisuje a aplikace čte, `011` = plný přístup, `110` = jen čtení pro všechny [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=30).
- **XN (eXecute Never)**, 1 bit: **zakazuje vykonávat instrukce** z regionu (fetch vyvolá MemManage fault) [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=29).

**W^X (Write XOR eXecute):** žádná paměť nesmí být **současně zapisovatelná i spustitelná** [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=31):
- **kód (Flash)**: AP **read-only**, XN = 0 (spustitelný, nelze přepsat), [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=31)
- **data, zásobník, halda (RAM)** a periferie: AP read-write, **XN = 1** (nespustitelné) [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=31).

Skok na shellcode v RAM pak vyvolá **MemManage fault** a kód se **nespustí** [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[14, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=31).

### 3. MPU: přetečení zásobníku a ochrana klíčů

> **⚡ Rychlá odpověď**
>
> - **Zásobník:** guard region bez přístupu pod jeho dnem vyvolá MemManage fault hned při přetečení [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=37).
> - **Klíče:** oblast jen pro privilegovaný přístup (AP `001`); neprivilegovaná aplikace ji nepřečte [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=30), [[14, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=38).

**📝 Vysvětlení**

![Guard region pod zásobníkem](magistr/B2M37AMP/img/s13-guard.svg)

*Vlastní obrázek podle* [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=37)*.*

- **Přetečení zásobníku:** těsně pod dno zásobníku se umístí **guard page**, úzký region bez přístupu (ve slidech 256 B) [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=37). Přetečení tak skončí **okamžitým a lokalizovaným faultem** místo tichého přepsání sousedních dat [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236).
- **Ochrana klíčů:** oblast s klíči dostane **AP = jen privilegovaný přístup** a XN. Aplikace v neprivilegovaném režimu ji **nemůže přečíst** a pokus vyvolá fault [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=30), [[14, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=38).

### 4. CFSR a MMFAR při MemManage faultu

> **⚡ Rychlá odpověď**
>
> **CFSR** říká příčinu: `IACCVIOL` (spuštění z nespustitelné oblasti), `DACCVIOL` (zakázaný datový přístup). **MMFAR** dá adresu, platí-li `MMARVALID` [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=39), [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241), [[27, s. 246]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=246).

**📝 Vysvětlení**

**CFSR (Configurable Fault Status Register)**, část **MMFSR** (MemManage Fault Status), říká **příčinu** [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=39), [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241):
- `IACCVIOL`: porušení při **fetch instrukce** (pokus o vykonání z XN oblasti nebo bez práv), typicky skok do dat, shellcode, [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=39), [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241)
- `DACCVIOL`: porušení při **datovém přístupu** (zápis do read-only, čtení z no-access, guard region), [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241)
- `MSTKERR` / `MUNSTKERR`: chyba při ukládání nebo obnově rámce výjimky na zásobník (přetečení zásobníku při vstupu do výjimky), [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241)
- `MLSPERR`: chyba při lazy ukládání FPU, [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241)
- **`MMARVALID`**: adresa v MMFAR je platná [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241).

**MMFAR (MemManage Fault Address Register)** obsahuje **adresu**, ke které se přistupovalo, pokud platí `MMARVALID = 1` [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=39), [[27, s. 246]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=246). Spolu s PC z uloženého rámce se pozná, **která instrukce kam** sáhla [[1, s. 262]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=267).

### 5. MPU a izolace úloh v RTOS

> **⚡ Rychlá odpověď**
>
> Plánovač při každém přepnutí **přepne regiony** podle úlohy, takže každá vidí jen svou paměť. Pád jedné úlohy neohrozí ostatní ani jádro [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=40).

**📝 Vysvětlení**

Plánovač při **každém přepnutí kontextu** **přepne regiony MPU** podle běžící úlohy, takže úloha vidí jen **svou paměť** [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=40). Úlohy běží **neprivilegovaně**, jinak by MPU mohly samy vypnout *[vlastní úvaha]*, a služby jádra volají přes **SVC** [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78).

Výsledek: chyba nebo kompromitace jedné úlohy vyvolá MemManage fault a **neohrozí ostatní úlohy ani jádro** [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[14, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=40).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 231]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236), [[1, s. 262]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=267)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=78)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=26), [[14, s. 26–28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=26), [[14, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=27), [[14, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=29), [[14, s. 29–31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=29), [[14, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=30), [[14, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=31), [[14, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=34), [[14, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=37), [[14, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=38), [[14, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=39), [[14, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=40)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 241]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=241), [[27, s. 246]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=246)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 13.4 ROP a obrana v kódu

### 1. ROP a gadget

> **⚡ Rychlá odpověď**
>
> **ROP** nevkládá kód, ale řetězí **gadgety**: krátké existující sekvence ve Flash zakončené návratem (`POP {R0, PC}`). Zásobník obsahuje jen jejich adresy, takže se z RAM nic nespouští a **W^X nepomůže** [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=43).

**📝 Vysvětlení**

**ROP (Return-Oriented Programming)** obchází W^X tím, že **nevkládá vlastní kód**. Místo toho **znovupoužije existující kód ve Flash** (který spustitelný být musí). Útočník přepíše zásobník **řetězcem adres** a každá ukazuje na **gadget** [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=43).

**Gadget** je krátká existující sekvence instrukcí končící **návratem**, například `pop {r0}; bx lr`. Každý provede malý krok a návratem předá řízení dalšímu, takže z nich útočník složí **libovolný výpočet**. Gadgety v firmwaru vyhledá nástroj ropper a typickým cílem je zapsat nulu do `MPU->CTRL`, čímž se ochrana vypne [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=43), [[14, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=44).

### 2. Stack canary

> **⚡ Rychlá odpověď**
>
> Překladač vloží mezi buffer a návratovou adresu **kontrolní hodnotu** a před návratem ji ověří; při změně volá `__stack_chk_fail`. Musí být **náhodná** (TRNG), jinak ji útočník do vstupu prostě dopíše [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 45–47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=45).

**📝 Vysvětlení**

![Canary mezi polem a návratovou adresou](magistr/B2M37AMP/img/s13-canary.svg)

*Vlastní obrázek podle* [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 45–47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=45)*.*

Překladač (`-fstack-protector`) vloží do rámce **mezi lokální buffer a uloženou návratovou adresu** kontrolní hodnotu (**canary**, „kanárek“). **Před návratem** z funkce ověří, že se nezměnila. Spojité přetečení ji přepíše dřív než návratovou adresu, takže se zavolá `__stack_chk_fail` a program se řízeně zastaví **místo návratu** na podvrženou adresu [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=45), [[14, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=46).

**Musí být náhodný** (při každém startu nový z TRNG): konstantní hodnotu by útočník prostě **dopsal do svého vstupu** a kontrola by prošla [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=47).

### 3. Proti čemu canary nechrání

> **⚡ Rychlá odpověď**
>
> Nechrání proti **zápisu na konkrétní adresu přes přepsaný ukazatel** [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237). Nepomůže ani proti přetečení na haldě a v globálních datech nebo po úniku její hodnoty, a chybu zjistí až při návratu z funkce *[vlastní úvaha]*.

**📝 Vysvětlení**

- **Přepsání bez průchodu přes canary:** zápis na konkrétní adresu přes přepsaný ukazatel, zatímco canary hlídá jen spojité přetečení [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237),
- **přetečení na haldě a v globálních datech** (canary chrání jen zásobník), *[vlastní úvaha]*
- **únik canary** (info leak, čtení mimo meze): když útočník canary přečte, přepíše ho správnou hodnotou, *[vlastní úvaha]*
- **ROP** spuštěný jinou chybou a **útoky bez přepisu zásobníku** (logické chyby, format string čtení, use-after-free), *[vlastní úvaha]*
- hardwarové útoky (glitching kontroly) *[vlastní úvaha]*.

Navíc platí, že k detekci dojde **až při návratu z funkce**. Do té doby mohou poškozená lokální data způsobit škodu *[vlastní úvaha]*.

### 4. Prevence přetečení při psaní kódu

> **⚡ Rychlá odpověď**
>
> **Kontrolovat meze** u každého zápisu, ověřit délku a formát vstupu a používat funkce s omezením délky (`snprintf`, `strncpy`) místo `strcpy`, `gets` a `sprintf` [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=48).

**📝 Vysvětlení**

- **kontrola mezí** při každém zápisu do bufferu, **délka od vstupu nikdy nedůvěryhodná**: validovat proti `sizeof(buffer)`, [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=48)
- **funkce s omezením délky:** `strncpy`, `snprintf`, `memcpy` se známou velikostí místo `strcpy`, `sprintf`, `gets` [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=48),
- **velikost cílového bufferu předávat spolu s ukazatelem** (API se `size`), *[vlastní úvaha]*
- **oddělení dat od řízení:** vstup ze sítě se nikdy neinterpretuje jako příkaz bez kontroly [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237),
- **typy bez znaménka pro délky**, ohlídat přetečení aritmetiky při výpočtu velikosti, *[vlastní úvaha]*
- dodržovat **MISRA C**, která `strcpy`, `gets` a `sprintf` bez omezení délky zakazuje [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14).

### 5. Statická analýza a fuzzing ve vývojovém procesu

> **⚡ Rychlá odpověď**
>
> - **Statická analýza:** zdrojový kód bez spuštění, automaticky v CI při každém commitu [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=49).
> - **Fuzzing:** náhodné a zmutované vstupy do parserů, většinou na PC se sanitizery, v testovací fázi [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=49).
> - Cíl: najít chybu před nasazením, kdy je oprava nejlevnější [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=49).

**📝 Vysvětlení**

- **Statická analýza** (kontrola MISRA, Coverity, Clang analyzer): prochází **zdrojový kód bez spuštění** a najde chybějící kontroly mezí už v době překladu [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=49). Běží automaticky **při každém commitu** [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238).
- **Fuzzing:** systematicky posílá **zdeformované vstupy** a sleduje pády, sanitizery (AddressSanitizer) při testech odhalí i latentní přetečení [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=49). Parsery protokolů se vyplatí přeložit a zkoušet na PC *[vlastní úvaha]*.

Cílem je najít zranitelnost **dřív než útočník**, tedy „při každém commitu“ místo „po incidentu v terénu“ [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 228]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233), [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=14), [[14, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=43), [[14, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=44), [[14, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=45), [[14, s. 45–47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=45), [[14, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=46), [[14, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=47), [[14, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=48), [[14, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=49)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 13.5 Chain of trust a izolace

### 1. Řetěz důvěry

> **⚡ Rychlá odpověď**
>
> Každá fáze **ověří podpis další, než jí předá řízení**: ROM → bootloader → aplikace. Kořen musí být **neměnný** (ROM, OTP), protože ho už nikdo neověřuje; jeho přepsáním by padl celý řetěz [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53).

**📝 Vysvětlení**

![Řetěz důvěry od ROM k aplikaci](magistr/B2M37AMP/img/s13-retez-duvery.svg)

*Vlastní obrázek podle* [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53)*.*

**Chain of trust:** každá fáze spouštění **ověří integritu a autenticitu** (podpis) další fáze **dřív, než jí předá řízení** [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53):

**ROM bootloader (root of trust) → ověří bootloader/secure boot → ověří aplikaci (firmware) → (ověří moduly a aktualizace)** [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53)

Důvěra se tak **přenáší** od kořene na celý spuštěný software. Pokud kterékoli ověření selže, nespustí se (bezpečný stav, recovery) [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53).

**Kořen musí být neměnný** (ROM, veřejný klíč v OTP), protože **ověřuje všechno ostatní a sám už ověřen není**. Kdyby šel změnit, celý řetěz padá [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53).

### 2. Podpis firmwaru; tajný jen privátní klíč

> **⚡ Rychlá odpověď**
>
> Výrobce podepíše hash firmwaru **privátním klíčem**, zařízení ho ověří **veřejným**: autenticita i integrita. Podpis jde vytvořit jen privátním klíčem, proto stačí utajit ten; veřejný musí být jen nezměnitelný [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=54).

**📝 Vysvětlení**

**Podpis:** výrobce spočítá **hash** firmwaru (SHA-256) a z něj svým **privátním klíčem** vytvoří podpis (ECDSA, RSA). Podpis se připojí k image. Zařízení má **veřejný klíč** (v neměnném kořeni). Spočítá hash přijatého firmwaru a **ověří podpis** veřejným klíčem. Shoda znamená, že firmware je **autentický** (od výrobce) a **neporušený** (integrita) [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=54).

**Utajit stačí jen privátní klíč**, protože **asymetrická kryptografie**: platný podpis lze **vytvořit jen privátním klíčem**, ale **ověřit ho může kdokoli** s veřejným klíčem. Veřejný klíč nemusí být tajný (jen nezměnitelný, aby ho útočník nenahradil svým). Jeho znalost útočníkovi nepomůže podepsat vlastní firmware. Privátní klíč nikdy neopouští výrobce (HSM, podpisový server) [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=54).

### 3. Úrovně RDP (Readout Protection)

> **⚡ Rychlá odpověď**
>
> - **0:** bez ochrany. **1:** čtení Flash přes debug zakázáno, návrat na 0 ji **celou smaže**. **2:** debug **natrvalo** vypnut, nevratné [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56).
> - Chrání proti vyčtení firmwaru a klíčů, klonování a neautorizovanému přeprogramování [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56).

**📝 Vysvětlení**

- **RDP Level 0:** **bez ochrany**, plný přístup přes debug port; pro vývoj [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56).
- **RDP Level 1:** **čtení Flash přes debug port je zakázané**. Lze se **vrátit na Level 0**, ale návrat **vymaže celou Flash**, takže se firmware a klíče nezískají [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56).
- **RDP Level 2:** debug je zakázán **trvale a nevratně** [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56).

**Chrání proti:** stažení firmwaru přes debug port a jeho analýze [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56), tedy i proti klonování a vyčtení klíčů. Není neprůstřelná, kontrolu RDP lze obejít **glitchingem** [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240).

### 4. Bezpečná aktualizace; downgrade útok

> **⚡ Rychlá odpověď**
>
> Ověřuje **podpis**, **verzi** a integritu přenosu šifrovaným kanálem. **Downgrade:** útočník vnutí starší podepsanou verzi se známou chybou; brání mu kontrola, že nová verze je vyšší [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58).

**📝 Vysvětlení**

**Bezpečná aktualizace ověřuje:**
- **autenticitu a integritu** nového image (**podpis** výrobce a hash), tedy že pochází od výrobce a nebyl změněn, [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58)
- **kompatibilitu a cílové zařízení** (typ HW, ID produktu), *[vlastní úvaha]*
- **verzi**: nová musí být vyšší než stávající [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58),
- **úplnost zápisu:** dva sloty (A/B) s návratem, aby přerušený zápis zařízení nezničil *[mimo podklady předmětu]*,
- **integritu přenosu** šifrovaným kanálem proti MITM [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58).

**Downgrade (rollback) útok:** útočník vnutí **starší, legitimně podepsanou verzi** firmwaru se **známou zranitelností**. Podpis je platný, takže samotná kontrola podpisu ho přijme. **Obrana:** kontrola verze, nová musí být vyšší než stávající [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58). Číslo minimální verze se drží v paměti, kterou nelze vrátit zpět *[vlastní úvaha]*.

### 5. TrustZone vs. MPU; secure element

> **⚡ Rychlá odpověď**
>
> - **MPU:** regiony v rámci jednoho světa; privilegovaný kód ji může přeprogramovat [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=59).
> - **TrustZone:** hardwarově dělí systém na Secure a Non-secure, ani privilegovaný Non-secure kód se do Secure nedostane [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=59).
> - **Secure element:** samostatný čip, **klíče ho nikdy neopustí** a odolává i fyzickým útokům [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=60).

**📝 Vysvětlení**

- **MPU:** omezuje přístup podle **regionů a režimu** v rámci jednoho světa, jde tedy o práva k paměti [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239). Privilegovaný kód ji **může přeprogramovat**, a proto na ni míří i ROP [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[14, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=44).
- **TrustZone-M (ARMv8-M):** **hardwarové rozdělení na dva světy, Secure a Non-secure**, s oddělenou pamětí a periferiemi. Přechod vede jen přes **brány NSC** a hranici hlídá jednotka SAU. Klíče a secure boot v Secure světě zůstanou chráněné, i když je **aplikace kompromitovaná** [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=59).
- **Secure element (SE):** **samostatný čip** (ATECC608, TPM), který kryptografickou operaci provede uvnitř a **klíč z něj fyzicky nevyjde**, na rozdíl od klíče v běžné Flash, který prozradí dump [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=60). Certifikované prvky mají i ověřenou odolnost proti fyzickým útokům [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 230]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=235), [[1, s. 232]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=237), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=44), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53), [[14, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=54), [[14, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=56), [[14, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=58), [[14, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=59), [[14, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=60)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 13.6 Hardwarové útoky

### 1. Otevřený debug port

> **⚡ Rychlá odpověď**
>
> Otevřený SWD/JTAG dá **plnou kontrolu**: čtení a zápis RAM, čtení Flash, nahrání vlastního kódu. **Obrana:** RDP Level 1 nebo 2 v produkci [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=64).

**📝 Vysvětlení**

Otevřený **SWD/JTAG** dává **plnou kontrolu nad čipem**: čtení a zápis SRAM, **čtení Flash** (pokud to RDP dovolí) a **nahrání vlastního kódu**. Stačí dva vodiče a nástroj OpenOCD. Je to nejrychlejší cesta dovnitř a nejčastější zranitelnost produkčních zařízení [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=64).

**Obrana:**
- **zamknout debug v produkci:** **RDP Level 1 nebo 2**, je to triviální a povinné [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=64),
- **nevyvádět debug piny** na konektor, piny nepoužívat pro ladění ve finálním HW, *[vlastní úvaha]*
- klíče držet mimo dosah aplikace v TrustZone nebo secure elementu [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[14, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=59), [[14, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=60).

### 2. Odposlech sběrnic a dump externí paměti

> **⚡ Rychlá odpověď**
>
> Sběrnice na desce nejsou šifrované: útočník je odposlechne nebo podvrhne data, externí Flash vypájí a přečte. **Obrana:** šifrovat a ověřovat externí data, **klíče jen v interní Flash nebo SE**, šifrovaný kanál k SE [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=65), [[14, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=66).

**📝 Vysvětlení**

Data mezi čipy na desce (**SPI, I²C, UART**) jdou většinou **nešifrovaně** a útočník je **odposlechne logickým analyzátorem**. **Externí Flash nebo EEPROM** vyčte i mimo desku připojením programátoru [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=65), [[14, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=66). Data může také **podvrhnout** *[vlastní úvaha]*.

**Obrana:**
- **šifrovat data v externí paměti** (XIP s on-the-fly dešifrováním: STM32 OTFDEC, šifrovaná konfigurace) a **ověřovat integritu** (MAC, podpis), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=65), [[14, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=66)
- **klíče nikdy neukládat v externí paměti**, ale v interní chráněné Flash (RDP) nebo v **secure elementu**, [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=66)
- **šifrovaná a autentizovaná komunikace** se SE (zabezpečený kanál, párování s hostitelem pomocí sdíleného klíče, ochrana proti replay), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=65)
- integrovat paměť do čipu, vrstvení desky (vnitřní vrstvy, BGA), tamper detekce a zalití *[vlastní úvaha]*.

### 3. Glitching

> **⚡ Rychlá odpověď**
>
> Krátká porucha napájení nebo hodin v přesný okamžik způsobí, že procesor **instrukci přeskočí nebo provede chybně**, např. test podpisu. Nezneužívá chybu v kódu, proto obejde i korektní software. **Obrana:** redundantní kontroly, náhodná zpoždění, detektory [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=67).

**📝 Vysvětlení**

**Glitching (fault injection):** útočník v **přesný okamžik** vyvolá **krátkou poruchu** napájení (**voltage glitch**, krátký pokles VDD), hodinového signálu (**clock glitch**, zkrácená perioda), elektromagnetický puls nebo laserem. Procesor tak **chybně vykoná instrukci**: přeskočí ji, načte špatnou hodnotu, porovnání dá špatný výsledek nebo se nezapíše registr [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=67).

**Obejde i korektní software**, protože **nemění kód, ale jeho vykonání**. Přeskočí například kontrolu podpisu (obejde secure boot) nebo kontrolu RDP (odemkne debug) [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=67). Kód `if (signature_ok) boot(); else halt();` je logicky správný, stačí ale přeskočit jediný skok *[vlastní úvaha]*.

**Obrana:** **redundantní kontroly**, náhodné časování a **hardwarové detektory** napětí a hodin; první úrovní jsou BOR a PVD [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=67).

### 4. Side-channel útok

> **⚡ Rychlá odpověď**
>
> Získává tajemství z **fyzických projevů výpočtu**: spotřeby, vyzařování, doby běhu závislé na bitech klíče. **Obrana:** konstantní čas, maskování, náhodné pořadí a zpoždění, odolný HW akcelerátor nebo secure element [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68).

**📝 Vysvětlení**

**Side-channel (útok postranním kanálem)** nezískává informaci z dat, ale z **fyzických projevů výpočtu** [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68):
- **spotřeby proudu** (SPA/DPA, power analysis), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68)
- **elektromagnetického vyzařování**,
- **doby běhu** (timing),
- případně zvuku nebo tepla.

Statistickou analýzou mnoha měření lze **klíč zrekonstruovat** [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68), protože spotřeba i doba výpočtu závisí na zpracovávaných bitech klíče, například u podmíněného skoku podle bitu.

**Obrana:**
- **konstantní čas** (constant-time kód): žádné větvení ani indexování podle tajných dat, porovnání hesel přes celou délku, [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68)
- **maskování** (náhodné rozdělení tajných hodnot na sdílené části), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68)
- **vyrovnávání spotřeby** [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), náhodné pořadí operací *[vlastní úvaha]*,
- nepsat kryptografii ručně, ale použít **ověřené knihovny** a certifikovaný **secure element** [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240).

### 5. Absolutní ochrana proti fyzickému útočníkovi?

> **⚡ Rychlá odpověď**
>
> **Ne**, absolutní ochrana neexistuje. Cílem je zvýšit cenu útoku nad hodnotu aktiva [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=69), vrstvit nezávislé obrany a počítat s aktualizacemi [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[1, s. 236]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=241), [[14, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=72), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73). Pomohou i **unikátní klíče** pro každý kus *[vlastní úvaha]*.

**📝 Vysvětlení**

**Ne.** Proti fyzickému útočníkovi s vybavením neexistuje absolutní ochrana [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=69). Je to jen otázka času a peněz.

**Realistický cíl obrany:**
- **zvýšit náklady útoku nad jeho přínos** (ekonomický model): útok má být dražší než hodnota získaného, [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=69)
- **zabránit škálovatelnosti:** prolomení jednoho kusu **nesmí ohrozit ostatní** (**unikátní klíče pro každé zařízení**, žádné sdílené globální tajemství), takže útok na jeden kus nedává hromadný útok, *[vlastní úvaha]*
- **detekce a reakce:** tamper detekce, smazání klíčů, odvolání (revokace) kompromitovaného zařízení nebo klíče na serveru, *[vlastní úvaha]*
- **obrana do hloubky (defense in depth):** nezávislé vrstvy (kód, canary, MPU, secure boot, RDP, TrustZone) násobí cenu útoku a útočník musí prorazit všechny [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[14, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=72),
- **ochrana úměrná modelu hrozeb** a hodnotě aktiva a **možnost aktualizace**, protože zranitelnosti se najdou až za provozu [[1, s. 236]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=241), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73). Běžnému produktu stačí zamčený debug, šifrovaná externí data a podepsaný firmware [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 234]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239), [[1, s. 235]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=240), [[1, s. 236]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=241)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=59), [[14, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=60), [[14, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=64), [[14, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=65), [[14, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=66), [[14, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=67), [[14, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=68), [[14, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=69), [[14, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=72), [[14, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=73)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
