# Skripta 13: Bezpečnost embedded zařízení

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 227](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232) až 237; [Prezentace 13, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Cíle:** důvěrnost, integrita, dostupnost. **Model hrozeb:** vzdálený → lokální → fyzický → invazivní útočník. Obrana je ekonomická.
> - **Specifika embedded:** fyzický přístup, bez ASLR a izolace procesů, záplaty chodí pozdě nebo vůbec.
> - **Přetečení bufferu** na zásobníku přepíše uložené LR, protože pole roste k vyšším adresám. Shellcode běží ze spustitelné SRAM.
> - **MPU:** regiony (RBAR, RASR), práva AP, zákaz spouštění XN. Porušení = MemManage fault. **W^X:** paměť je zapisovatelná, nebo spustitelná, nikdy obojí.
> - **ROP** řetězí existující úseky kódu (gadgety) a W^X obejde. Obrana: stack canary z TRNG, kontrola mezí, statická analýza, fuzzing.
> - **Secure boot:** kořen v ROM ověří podpis bootloaderu, ten aplikaci. Privátní klíč má jen výrobce, v čipu je veřejný (OTP).
> - **RDP** (F4): 0 otevřeno, 1 čtení Flash přes debug zakázáno (návrat na 0 Flash smaže), 2 trvale zamčeno.
> - **OTA:** podpis, číslo verze proti downgrade, A/B sloty s návratem.
> - **Fyzické útoky:** debug port, odposlech sběrnic, glitching (přeskočení instrukce), postranní kanály. Obrana: RDP, šifrování, redundance, konstantní čas.

---

## 13.1 Bezpečnostní model a attack surface

*Zdroj:* [Skripta, str. 227](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=232)


### 1. Proč je embedded bezpečnost těžší než serverová

> **⚡ Rychlá odpověď**
>
> Útočník má **fyzický přístup**, zařízení má **málo zdrojů** (často bez MMU a izolace), žije 10–20 let a **těžko se aktualizuje**. Jeden útok platí pro všechny kusy a může způsobit fyzickou škodu.

**📝 Vysvětlení**

- **Fyzický přístup útočníka** k zařízení (debug port, sběrnice, paměť, glitching, side-channel). Server je zamčený v datacentru.
- **Omezené zdroje:** málo paměti a výkonu pro kryptografii a ochranné mechanismy, často bez MMU a OS izolace.
- **Dlouhá životnost** (10–20 let) a **obtížné aktualizace:** zařízení v terénu nelze snadno záplatovat a některá vůbec ne.
- **Velký počet kusů se stejným firmwarem:** jeden nalezený útok platí pro miliony zařízení (škálovatelnost útoku).
- **Spojení s fyzickým světem (safety):** útok může způsobit fyzickou škodu.
- Tlak na **cenu**, chybějící bezpečnostní odborníci a heterogenní ekosystém.

### 2. Model CIA a váhy cílů

> **⚡ Rychlá odpověď**
>
> - **Důvěrnost** (nikdo nepovolaný nečte), **integrita** (nikdo nezmění), **dostupnost** (funguje, když je potřeba).
> - **Řízení, brzdy, kardiostimulátor:** integrita a dostupnost. **Platební terminál:** důvěrnost klíčů a integrita. **Kamera, měřič:** důvěrnost a integrita.

**📝 Vysvětlení**

**CIA:**
- **Confidentiality (důvěrnost):** data a klíče nesmí získat nepovolaný,
- **Integrity (integrita):** data a firmware nesmí být nepozorovaně změněny,
- **Availability (dostupnost):** systém musí fungovat, když je potřeba.

**Váhy podle zařízení:**
- **průmyslové řízení, kardiostimulátor, brzdy:** nejvyšší **integrita a dostupnost** (nesmí dělat nesprávnou věc ani vypadnout), důvěrnost méně,
- **platební terminál, secure element, peněženka:** nejvyšší **důvěrnost** (klíče, PIN) a integrita,
- **chytrý měřič, kamera:** důvěrnost (soukromí) i integrita (podvod),
- **senzor teploty v budově:** nízké nároky, hlavně dostupnost a integrita (aby nebyl vstupní branou do sítě).

### 3. Model hrozeb; třídy útočníků

> **⚡ Rychlá odpověď**
>
> Model hrozeb určuje **co** chráníme, **před kým**, jakými cestami může útočit a s jakým dopadem; slouží k přiměřené obraně. Třídy: **vzdálený**, **lokální s fyzickým přístupem**, **laboratorní (invazivní)**.

**📝 Vysvětlení**

**Model hrozeb (threat model)** systematicky určuje, **co chráníme** (aktiva: klíče, firmware, data, funkce), **před kým** (útočník a jeho schopnosti, motivace, zdroje), **jakými cestami** může útočit (attack surface) a **jaké jsou dopady**. Slouží k **cílenému a přiměřenému** návrhu obran: nechránit vše stejně a neplýtvat, ani nezapomenout na podstatné.

**Třídy útočníků** (podle přístupu a schopností):
- **vzdálený (síťový):** přístup jen přes komunikační rozhraní (síť, rádio). Zneužívá softwarové chyby (přetečení, protokol) a škáluje na mnoho zařízení,
- **lokální nebo s fyzickým přístupem (neinvazivní):** připojí se k debug portu, UARTu, sběrnicím, vymění paměť, provede side-channel a glitching. Má levné vybavení,
- **laboratorní (invazivní):** dekapsulace čipu, mikroprobing, FIB, laserový glitching. Velké zdroje (státní, profesionální).

Dále se rozlišuje motivace a zdroje: amatér, zločinec, konkurence, stát.

### 4. Attack surface

> **⚡ Rychlá odpověď**
>
> **Attack surface** je souhrn všech míst, kudy lze se systémem interagovat (sítě, parsery, debug port, aktualizace, sběrnice). Co neexistuje, nelze napadnout: vypnutí rozhraní stojí málo a odstraní celé třídy útoků.

**📝 Vysvětlení**

**Attack surface (útočná plocha)** je **souhrn všech míst, kudy může útočník se systémem interagovat**: komunikační rozhraní a protokoly (síť, BLE, USB, UART), parsery vstupů, debug porty (SWD/JTAG), bootloader a aktualizační mechanismus, externí paměti a sběrnice, fyzické vstupy, napájení (glitch) a vyzařování (side-channel).

**Minimalizace je nejlevnější obranou:** co **neexistuje, nelze napadnout**. Vypnutí nepoužívaných rozhraní a služeb, uzamčení debug portu (RDP), odstranění ladicích výpisů a testovacích příkazů, omezení parsovaného vstupu a funkcí stojí málo (často jen konfiguraci). Každé další rozhraní by vyžadovalo **trvalou** obranu, testy a údržbu. Eliminace odstraní celé třídy útoků najednou.

### 5. Proč je obrana „ekonomická“

> **⚡ Rychlá odpověď**
>
> Absolutní bezpečnost neexistuje. Cílem je, aby **náklady útoku převýšily jeho přínos** a náklady obrany odpovídaly hodnotě chráněného aktiva.

**📝 Vysvětlení**

**Absolutní bezpečnost neexistuje.** S dostatkem času, peněz a vybavení lze prolomit vše. Cílem je proto, aby **náklady útoku převýšily jeho přínos** pro útočníka (hodnotu získaných dat, klíčů nebo podvodu) a aby **náklady obrany odpovídaly hodnotě chráněného aktiva** a riziku.

Obrana se navrhuje podle modelu hrozeb a analýzy rizik. Vyšší cena obrany (secure element, certifikace) se vyplatí jen tam, kde to hodnota aktiva ospravedlní. Zařízení nemusí být nedobytné, stačí, aby bylo **dražší ho napadnout než jiné cíle** nebo než je zisk.

## 13.2 Anatomie útoku

*Zdroj:* [Skripta, str. 228](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=233)


### 1. Zápis do lokálního pole ohrozí návratovou adresu

> **⚡ Rychlá odpověď**
>
> Lokální pole i **uložené LR** leží ve stejném rámci na zásobníku. Pole se plní k vyšším adresám, kde LR leží, takže zápis za konec pole ho přepíše a `POP {…, PC}` skočí na adresu zvolenou útočníkem.

**📝 Vysvětlení**

Lokální pole funkce leží **na zásobníku** v rámci funkce a **ve stejném rámci leží i uložená návratová adresa** (LR uložený prologem `PUSH {…, LR}`) a uložené registry. Zásobník roste dolů, ale pole se plní **nahoru**, takže **za koncem pole (vyšší adresy) leží uložená návratová adresa**.

Zápis za konec pole (bez kontroly mezí, např. `strcpy`, `gets`, `memcpy` s délkou od útočníka) **přepíše uložené registry a návratovou adresu**. Při `POP {…, PC}` se pak skočí na **adresu zvolenou útočníkem**.

### 2. Naivní přetečení vs. řízený útok

> **⚡ Rychlá odpověď**
>
> - **Naivní:** náhodná data v návratové adrese → HardFault, tedy **pád (DoS)**.
> - **Řízený:** útočník zná offset a vloží **platnou adresu** → program běží dál podle jeho vůle.

**📝 Vysvětlení**

- **Naivní přetečení:** přepíše návratovou adresu **náhodnými nebo nesmyslnými daty**. Skok na neplatnou adresu (nebo bez Thumb bitu, do neexistující paměti) způsobí **HardFault**, tedy **pád (DoS)**. Jde jen o selhání dostupnosti.
- **Řízený útok:** útočník **přesně zkonstruuje vstup**: zná **offset** návratové adresy v rámci a přepíše ji **platnou adresou** (na vlastní vložený kód nebo existující kód, ROP). Případně připraví i další data (argumenty, registry). Program **nespadne**, ale **pokračuje podle vůle útočníka**. Výsledkem je převzetí řízení (spuštění kódu, vypnutí ochran, únik klíčů).

### 3. Shellcode

> **⚡ Rychlá odpověď**
>
> **Shellcode** je strojový kód vložený jako data (např. do bufferu), na který útočník přesměruje návrat. Funguje, protože procesor **nerozlišuje kód a data**: vykoná vše, kam ukáže PC, pokud to nezakáže XN.

**📝 Vysvětlení**

**Shellcode** je **strojový kód** vytvořený útočníkem, který se **vloží jako data** (součást přetékajícího vstupu) do paměti (bufferu na zásobníku) a na který útočník přesměruje návratovou adresu. Provádí akci útočníka: vypnutí ochrany, výpis paměti nebo klíčů, otevření přístupu.

**Funguje**, protože v **von Neumannově pojetí** (a u Cortex-M jednotného adresního prostoru) jsou kód i data **jen bajty v paměti**. Procesor **nerozlišuje**, zda bajty na adrese v PC jsou kód, nebo data. Když PC ukáže do bufferu s daty, procesor je **vykoná jako instrukce**. Bez ochrany (XN / W^X) neexistuje mechanismus, který by to zakázal.

### 4. Dvě podmínky pro spuštění shellcode

> **⚡ Rychlá odpověď**
>
> 1. **Zásobník musí být spustitelný:** Cortex-M bez MPU dovolí vykonávat kód z SRAM.
> 2. **Adresa musí být předvídatelná:** pevná paměťová mapa, stejný firmware na všech kusech, žádné ASLR.

**📝 Vysvětlení**

1. **Paměť se zásobníkem (bufferem) musí být spustitelná:** procesor smí vykonávat instrukce z RAM nebo zásobníku (chybí XN / W^X).
2. **Útočník musí znát (předvídat) adresu**, kam se shellcode uloží, aby na ni nasměroval návratovou adresu. Adresy musí být **předvídatelné** (bez randomizace).

**Na embedded jsou obvykle obě splněné:**
1. Cortex-M bez nakonfigurované MPU **povoluje vykonávání kódu z SRAM** (výchozí paměťová mapa, kód z RAM je legitimní: ramfunc, bootloader). XN se standardně nenastavuje.
2. **Pevná a deterministická paměťová mapa:** stejný firmware a linker script na všech kusech, zásobník vždy na stejné adrese, žádné **ASLR** (není MMU ani OS), takže adresa bufferu je stejná při každém běhu i na každém zařízení.

### 5. Jak zjistit offset návratové adresy bez firmwaru

> **⚡ Rychlá odpověď**
>
> Postupně **prodlužovat vstup** a sledovat, kdy zařízení spadne, nebo poslat **vzorek s unikátními čtveřicemi** (de Bruijn) a z hodnoty PC při pádu určit pozici. Případně analyzovat vlastní koupený kus.

**📝 Vysvětlení**

- **Postupné prodlužování vstupu (fuzzing a pozorování pádu):** posílat stále delší vstup a sledovat, **při jaké délce zařízení spadne** nebo se změní chování (reset, HardFault). Tak se určí, kde začínají uložené registry a návratová adresa.
- **Vzorek s unikátními podřetězci (cyclic / de Bruijn pattern):** vstup obsahuje sekvenci, ve které je **každá čtveřice bajtů unikátní**. Pokud lze zjistit hodnotu PC při pádu (výpis HardFault přes UART, debug, chování), určí se z ní přesně, **která část vzorku** skončila v PC, a tím offset.
- Analýza **stejného zařízení** koupeného pro testování (dump firmwaru přes debug port, pokud není zamčený) a **reverzní inženýrství**, nebo zkoumání podobných zařízení se stejným SDK a knihovnou.

## 13.3 Paměťová izolace: MPU

*Zdroj:* [Skripta, str. 229](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=234)


### 1. Region MPU: velikost a překryv

> **⚡ Rychlá odpověď**
>
> **Region** je souvislý úsek adres s právy, spustitelností a typem paměti. Na ARMv7-M má velikost **mocninu 2 od 32 B** a základ zarovnaný na velikost. Při překryvu platí region s **nejvyšším číslem**.

**📝 Vysvětlení**

**Region MPU** je **souvislý úsek adresního prostoru** s definovanými **atributy**: přístupová práva (čtení, zápis, privilegovaný nebo neprivilegovaný přístup), spustitelnost (XN) a paměťový typ (cacheovatelnost, Device nebo Normal). Cortex-M3/M4 má **8 regionů** (M7 8 nebo 16).

**Pravidla velikosti (ARMv7-M):**
- velikost je **mocnina 2**, od **32 B** do 4 GB,
- **základní adresa musí být zarovnaná na velikost** regionu,
- regiony ≥ 256 B lze dělit na **8 subregionů**, které lze jednotlivě vypnout (jemnější granularita).

(ARMv8-M místo toho používá libovolné hranice base a limit s granularitou 32 B.)

**Překryv:** regiony se **smí překrývat**. Platí atributy regionu s **nejvyšším číslem**, takže lze definovat obecný region a v něm výjimku. Přístup mimo všechny regiony buď vyvolá fault, nebo (s `PRIVDEFENA`) privilegovaný kód použije výchozí mapu.

### 2. XN a AP v RASR; politika W^X

> **⚡ Rychlá odpověď**
>
> **AP** určuje čtení a zápis pro privilegovaný a neprivilegovaný režim, **XN** zakazuje spouštění. **W^X:** Flash jen pro čtení a spustitelná, RAM zapisovatelná s XN = 1, takže vložený shellcode nejde spustit.

**📝 Vysvětlení**

- **AP (Access Permissions)**, 3 bity: určují **čtení a zápis pro privilegovaný a neprivilegovaný** režim. Například `011` = full access, `110` nebo `111` = read-only, `001` = jen privilegovaný RW, `000` = no access.
- **XN (eXecute Never)**, 1 bit: **zakazuje vykonávat instrukce** z regionu (fetch vyvolá MemManage fault).

**W^X (Write XOR Execute):** žádná paměť nesmí být **současně zapisovatelná i spustitelná**:
- **kód (Flash)**: AP **read-only**, XN = 0 (spustitelný, nelze přepsat),
- **data, zásobník, halda (RAM)** a periferie: AP read-write, **XN = 1** (nespustitelné).

Vložený shellcode (zapsaný do RAM) pak **nelze spustit** a kód nelze za běhu přepsat.

### 3. MPU: přetečení zásobníku a ochrana klíčů

> **⚡ Rychlá odpověď**
>
> - **Zásobník:** guard region bez přístupu pod jeho dnem vyvolá MemManage fault hned při přetečení.
> - **Klíče:** oblast jen pro privilegovaný přístup; napadený aplikační kód ji nepřečte a používá jen kryptoslužbu.

**📝 Vysvětlení**

- **Přetečení zásobníku:** pod dno zásobníku se umístí malý **guard region** (např. 32 B) s **AP = no access**. Jakmile zásobník přeteče do této oblasti, **první přístup okamžitě vyvolá MemManage fault**. Přetečení se tak detekuje **hardwarově a hned**, dřív než přepíše jiná data (na rozdíl od vzorku, který se kontroluje až později). V RTOS se guard přesouvá při přepnutí kontextu pro každou úlohu.
- **Ochrana klíčů:** oblast s klíči (nebo kryptografickými daty) dostane **AP = jen privilegovaný přístup** (nebo nepřístupná mimo kryptografický modul). Neprivilegovaný aplikační kód (např. napadený síťový stack) ji **nemůže přečíst** a pokus vyvolá fault. Klíče jsou přístupné jen přes privilegované API (kryptoslužbu), které je samo nevydá.

### 4. CFSR a MMFAR při MemManage faultu

> **⚡ Rychlá odpověď**
>
> **CFSR** říká příčinu: `IACCVIOL` (spuštění z XN oblasti), `DACCVIOL` (zakázaný datový přístup), `MSTKERR` (ukládání rámce). **MMFAR** dá adresu dat, platí-li `MMARVALID`; PC z rámce ukáže instrukci.

**📝 Vysvětlení**

**CFSR (Configurable Fault Status Register)**, část **MMFSR** (MemManage Fault Status), říká **příčinu**:
- `IACCVIOL`: porušení při **fetch instrukce** (pokus o vykonání z XN oblasti nebo bez práv), typicky skok do dat, shellcode,
- `DACCVIOL`: porušení při **datovém přístupu** (zápis do read-only, čtení z no-access, guard region),
- `MSTKERR` / `MUNSTKERR`: chyba při ukládání nebo obnově rámce výjimky na zásobník (přetečení zásobníku při vstupu do výjimky),
- `MLSPERR`: chyba při lazy ukládání FPU,
- **`MMARVALID`**: adresa v MMFAR je platná.

**MMFAR (MemManage Fault Address Register)** obsahuje **adresu dat**, ke které se přistupovalo (při `DACCVIOL` a `MMARVALID = 1`). Spolu s **PC z uloženého rámce** (která instrukce to způsobila) se pozná, **kdo, kde a na co** sáhl.

### 5. MPU a izolace úloh v RTOS

> **⚡ Rychlá odpověď**
>
> RTOS při každém přepnutí **přeprogramuje regiony** podle úlohy; ta běží neprivilegovaně, vidí jen svá data a jádro volá přes **SVC**. Chyba jedné úlohy tak vyvolá fault a nepoškodí ostatní.

**📝 Vysvětlení**

RTOS (např. FreeRTOS-MPU) při **každém přepnutí kontextu** **přeprogramuje regiony MPU** podle běžící úlohy. Úloha vidí jen **svůj zásobník**, **svá data** a **sdílené povolené oblasti** (a kód). Úlohy běží v **neprivilegovaném režimu**, takže nemohou měnit MPU ani systémové registry. K jádru RTOS a periferiím přistupují jen přes **systémová volání (SVC)**, která běží privilegovaně a ověřují oprávnění.

Výsledek: chyba nebo kompromitace jedné úlohy (přetečení, divoký ukazatel) **nepoškodí data jiných úloh ani jádra**. Vyvolá MemManage fault, RTOS může vadnou úlohu ukončit nebo restartovat a zbytek systému běží dál (izolace chyb i bezpečnostní izolace).

## 13.4 ROP a obrana v kódu

*Zdroj:* [Skripta, str. 231](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=236)


### 1. ROP a gadget

> **⚡ Rychlá odpověď**
>
> **ROP** nevkládá kód, ale řetězí **gadgety**: krátké existující sekvence ve Flash zakončené návratem (`POP {R0, PC}`). Zásobník obsahuje jen jejich adresy, takže se z RAM nic nespouští a **W^X nepomůže**.

**📝 Vysvětlení**

**ROP (Return-Oriented Programming)** obchází W^X tím, že **nevkládá vlastní kód**. Místo toho **znovupoužije existující kód ve Flash** (který spustitelný být musí). Útočník přepíše zásobník **řetězcem adres** a každá ukazuje na **gadget**.

**Gadget** je krátká existující sekvence instrukcí končící **instrukcí návratu** (`POP {…, PC}` nebo `BX LR`), např. `POP {R0, PC}` (načte hodnotu ze zásobníku do R0 a skočí na další adresu). Každý gadget provede malou operaci a pak „vrátí“ řízení na další adresu ze zásobníku. Řetězením gadgetů útočník poskládá **libovolný program** (Turing-complete) z kousků legitimního kódu. Paměť se nikdy nevykonává jako data, takže W^X/XN nepomůže.

### 2. Stack canary

> **⚡ Rychlá odpověď**
>
> Překladač vloží mezi buffery a návratovou adresu **kontrolní hodnotu** a před návratem ji ověří; při změně volá `__stack_chk_fail`. Musí být **náhodná** (TRNG), jinak ji útočník do vstupu prostě zapíše správně.

**📝 Vysvětlení**

Překladač (`-fstack-protector`) vloží do rámce funkce **mezi lokální buffery a uloženou návratovou adresu** kontrolní hodnotu (**canary**, „kanárek“) zkopírovanou z globální proměnné `__stack_chk_guard`. **Před návratem** z funkce zkontroluje, že canary je nezměněný. Pokud se liší (lineární přetečení bufferu ho musel přepsat, aby se dostalo k návratové adrese), zavolá `__stack_chk_fail` (zastavení, reset, zalogování) **místo návratu** na podvrženou adresu.

**Musí být náhodný** (generovaný při startu z TRNG): pokud by byl **pevný a známý** (stejný v každém firmwaru a běhu), útočník by ho prostě **zapsal správně** do svého přetékajícího vstupu a kontrola by prošla. Náhodný a tajný canary útočník nezná, takže přepsání návratové adresy bez porušení canary nemůže uspět.

### 3. Proti čemu canary nechrání

> **⚡ Rychlá odpověď**
>
> Nechrání proti **zápisu, který canary přeskočí** (řízený index, ukazatele na funkce), přetečení na **haldě a v globálních datech**, **úniku** její hodnoty a útokům bez přepisu zásobníku. Chybu navíc zjistí až při návratu z funkce.

**📝 Vysvětlení**

- **Přepsání bez průchodu přes canary:** nelineární zápis (index pole, `buf[i] = x` s kontrolovaným i) přímo na návratovou adresu, nebo přepsání **ukazatelů na funkce**, lokálních proměnných a ukazatelů **před canary** (v tomtéž rámci nebo jiných rámcích),
- **přetečení na haldě a v globálních datech** (canary chrání jen zásobník),
- **únik canary** (info leak, čtení mimo meze): když útočník canary přečte, přepíše ho správnou hodnotou,
- **ROP** spuštěný jinou chybou a **útoky bez přepisu zásobníku** (logické chyby, format string čtení, use-after-free),
- hardwarové útoky (glitching kontroly).

Navíc platí, že k detekci dojde **až při návratu z funkce**. Do té doby mohou poškozená lokální data způsobit škodu.

### 4. Prevence přetečení při psaní kódu

> **⚡ Rychlá odpověď**
>
> **Kontrolovat meze** u každého zápisu, délku ze vstupu ověřit proti `sizeof(buffer)`, používat funkce s omezením délky (`snprintf`, `strlcpy`), předávat velikost bufferu, vyhnout se VLA a dodržovat MISRA/CERT C.

**📝 Vysvětlení**

- **kontrola mezí** při každém zápisu do bufferu, **délka od vstupu nikdy nedůvěryhodná**: validovat proti `sizeof(buffer)`,
- **bezpečné funkce s omezením délky:** `strlcpy`, `snprintf` (a `strncpy` jen s ručně doplněnou koncovou nulou) místo `strcpy`, `sprintf`, `gets` (zakázat). `memcpy` jen s ověřenou délkou,
- **velikost cílového bufferu předávat spolu s ukazatelem** (API se `size`),
- **vyhnout se proměnlivým polím na zásobníku** (VLA, `alloca`) a velkým lokálním bufferům, používat **statické limity**,
- **typy bez znaménka pro délky**, ohlídat přetečení aritmetiky při výpočtu velikosti,
- dodržovat **MISRA-C** a bezpečné kódovací standardy (CERT C), code review.

### 5. Statická analýza a fuzzing ve vývojovém procesu

> **⚡ Rychlá odpověď**
>
> - **Statická analýza:** zdrojový kód bez spuštění, automaticky v CI při každém commitu.
> - **Fuzzing:** náhodné a zmutované vstupy do parserů, většinou na PC se sanitizery, v testovací fázi.
> - Cíl: najít chybu před nasazením, kdy je oprava nejlevnější.

**📝 Vysvětlení**

- **Statická analýza** (cppcheck, clang-tidy, Polyspace, MISRA checker, CodeQL): analyzuje **zdrojový kód bez spuštění** a hledá potenciální přetečení, nekontrolované vstupy, nebezpečné funkce a porušení pravidel. Běží **automaticky v CI** při každém commitu (brzy a levně), před code review a nachází i chyby v málo použitých cestách.
- **Fuzzing** (libFuzzer, AFL): **dynamické testování** parserů a rozhraní **náhodnými a zmutovanými vstupy** (s měřením pokrytí kódu) se sanitizery (AddressSanitizer). Hledá vstupy, které způsobí pád nebo porušení paměti. Typicky se fuzzuje **logika na PC** (host build parseru protokolu oddělená od HW vrstvy), případně na HW nebo v emulátoru. Patří do testovací fáze a CI a nachází chyby, které statická analýza přehlédne.

Dohromady jde o „shift-left“: chyby najít **před nasazením**, kdy je oprava nejlevnější. Doplňují je bezpečné kódovací standardy, code review a penetrační testy.

## 13.5 Chain of trust a izolace

*Zdroj:* [Skripta, str. 233](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238)


### 1. Řetěz důvěry

> **⚡ Rychlá odpověď**
>
> Každá fáze **ověří podpis další, než jí předá řízení**: ROM → bootloader → aplikace. Kořen musí být **neměnný** (ROM, OTP), protože ho už nikdo neověřuje; jeho přepsáním by padl celý řetěz.

**📝 Vysvětlení**

**Chain of trust:** každá fáze spouštění **ověří integritu a autenticitu** (podpis) další fáze **dřív, než jí předá řízení**:

**ROM bootloader (root of trust) → ověří bootloader/secure boot → ověří aplikaci (firmware) → (ověří moduly a aktualizace)**

Důvěra se tak **přenáší** od kořene na celý spuštěný software. Pokud kterékoli ověření selže, nespustí se (bezpečný stav, recovery).

**Kořen musí být neměnný** (ROM, Flash uzamčená zápisovou ochranou, OTP, veřejný klíč nebo hash v OTP), protože **ověřuje všechno ostatní a sám už ověřen být nemůže**. Kdyby šel kořen přepsat, útočník by ho nahradil verzí, která **přijme cokoli** (nebo jeho klíč), a celý řetěz by byl bezcenný.

### 2. Podpis firmwaru; tajný jen privátní klíč

> **⚡ Rychlá odpověď**
>
> Výrobce podepíše hash firmwaru **privátním klíčem**, zařízení ho ověří **veřejným**: autenticita i integrita. Podpis jde vytvořit jen privátním klíčem, proto stačí utajit ten; veřejný musí být jen nezměnitelný.

**📝 Vysvětlení**

**Podpis:** výrobce spočítá **hash** firmwaru (SHA-256) a z něj svým **privátním klíčem** vytvoří podpis (ECDSA, RSA). Podpis se připojí k image. Zařízení má **veřejný klíč** (v neměnném kořeni). Spočítá hash přijatého firmwaru a **ověří podpis** veřejným klíčem. Shoda znamená, že firmware je **autentický** (od výrobce) a **neporušený** (integrita).

**Utajit stačí jen privátní klíč**, protože **asymetrická kryptografie**: platný podpis lze **vytvořit jen privátním klíčem**, ale **ověřit ho může kdokoli** s veřejným klíčem. Veřejný klíč nemusí být tajný (jen nezměnitelný, aby ho útočník nenahradil svým). Jeho znalost útočníkovi nepomůže podepsat vlastní firmware. Privátní klíč nikdy neopouští výrobce (HSM, podpisový server).

### 3. Úrovně RDP (Readout Protection)

> **⚡ Rychlá odpověď**
>
> - **0:** bez ochrany. **1:** čtení Flash přes debug zakázáno, návrat na 0 ji **celou smaže**. **2:** debug **natrvalo** vypnut, nevratné.
> - Chrání proti vyčtení firmwaru a klíčů, klonování a neautorizovanému přeprogramování.

**📝 Vysvětlení**

- **RDP Level 0:** **bez ochrany**, plný přístup přes debug port (čtení a zápis Flash, RAM, ladění). Vývoj.
- **RDP Level 1:** **čtení paměti přes debug port, bootloader nebo SRAM boot je zablokované** (při připojeném debuggeru nelze číst Flash). Jde to **vrátit na Level 0**, ale **návrat vymaže celou Flash** (mass erase), takže firmware a klíče nelze získat, jen čip znovu použít.
- **RDP Level 2:** **debug port natrvalo vypnut** (JTAG/SWD fuse), bootloader v systémové paměti nedostupný a option bytes nelze měnit. **Nevratné**, čip nelze odemknout ani přeprogramovat zvenku (aktualizace jen vlastním bootloaderem).

**Chrání proti:** **vyčtení firmwaru** (reverzní inženýrství, krádež IP, klonování), **extrakci klíčů a dat** z Flash a RAM a **neautorizovanému přeprogramování a ladění** (vložení upraveného firmwaru, krokování a obejití kontrol). Level 1 a 2 se ale (zvlášť dříve) daly obcházet glitchingem.

### 4. Bezpečná aktualizace; downgrade útok

> **⚡ Rychlá odpověď**
>
> Ověřuje **podpis a hash**, cílový HW, **verzi** a úplnost zápisu (A/B sloty s návratem). **Downgrade:** nahrání starší podepsané verze se známou chybou; brání mu monotónní čítač verze.

**📝 Vysvětlení**

**Bezpečná aktualizace ověřuje:**
- **autenticitu a integritu** nového image (**podpis** výrobce a hash), tedy že pochází od výrobce a nebyl změněn,
- **kompatibilitu a cílové zařízení** (typ HW, ID produktu),
- **verzi** (anti-rollback): nová verze ≥ minimální povolená,
- **úplnost a správnost zápisu** (atomická aktualizace A/B sloty, ověření po zápisu, rollback při selhání, aby se zařízení nezničilo),
- případně **důvěrnost** (šifrovaný image proti reverznímu inženýrství).

**Downgrade (rollback) útok:** útočník nahraje **starší, legitimně podepsanou verzi** firmwaru, která obsahuje **známou zranitelnost** (opravenou v nové verzi). Podpis je platný, takže prostá kontrola podpisu ho přijme, a útočník pak zranitelnost zneužije. **Obrana:** **monotónní čítač verze** (anti-rollback counter) v OTP nebo chráněné paměti. Zařízení odmítne image s verzí nižší, než je uložená minimální.

### 5. TrustZone vs. MPU; secure element

> **⚡ Rychlá odpověď**
>
> - **MPU:** regiony v rámci jednoho světa; privilegovaný kód ji může přeprogramovat.
> - **TrustZone:** hardwarově dělí systém na Secure a Non-secure, ani privilegovaný Non-secure kód se do Secure nedostane.
> - **Secure element:** samostatný čip, **klíče ho nikdy neopustí** a odolává i fyzickým útokům.

**📝 Vysvětlení**

- **MPU:** omezuje přístup k paměti podle **regionů a režimu** (privilegovaný či neprivilegovaný) **v rámci jednoho světa**. Privilegovaný kód (jádro RTOS) **může MPU přeprogramovat** a má přístup ke všemu. Chrání úlohy navzájem, ale **kompromitovaný privilegovaný kód** obejde vše.
- **TrustZone (ARMv8-M):** **hardwarové rozdělení celého systému na dva světy, Secure a Non-secure** (paměť, periferie, přerušení, i pro DMA a masters přes SAU, IDAU a firewall). **Non-secure kód ani privilegovaný** nemá přístup do Secure světa. Přechod jen přes **definované vstupní body** (Secure Gateway, `SG` instrukce, NSC region). Klíče a kryptografie v Secure světě zůstanou chráněné, i když je **celý Non-secure OS kompromitovaný**. Je to vyšší úroveň izolace (Trusted Execution Environment).
- **Secure element (SE):** **samostatný certifikovaný čip** (CC EAL5+, např. ATECC608, STSAFE, SE050) navržený pro **odolnost i vůči fyzickým útokům** (side-channel, glitching, sondy, dekapsulace). **Klíče nikdy neopustí SE**, ten jen provádí kryptografické operace (podpis, ECDH, ověření) na požádání. Přidává **hardwarovou odolnost proti fyzickému útočníkovi**, kterou obecný MCU (ani s TrustZone) nemá, plus bezpečné uložení identity (certifikáty, provisioning).

## 13.6 Hardwarové útoky

*Zdroj:* [Skripta, str. 234](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=239)


### 1. Otevřený debug port

> **⚡ Rychlá odpověď**
>
> Otevřený SWD/JTAG dá **plnou kontrolu**: čtení Flash a RAM (firmware, klíče), přeprogramování, krokování a obejití kontrol. **Obrana:** RDP 1 nebo 2 v produkci, autentizovaný debug, nevyvádět piny.

**📝 Vysvětlení**

Otevřený **SWD/JTAG** dává **plnou kontrolu nad čipem**: **čtení celé Flash a RAM** (firmware, klíče, hesla), **zápis a přeprogramování** (vložení upraveného firmwaru, vypnutí kontrol), **zastavení a krokování** běhu, změny registrů (přeskočení ověření hesla nebo podpisu), čtení periferií. To je nejjednodušší a nejlevnější útok (pár dolarů za sondu).

**Obrana:**
- **uzamčení debug portu v produkci:** **RDP Level 1 nebo 2** (u STM32), deaktivace debug fuses, zabezpečený debug (autentizovaný, challenge-response s certifikátem),
- **nevyvádět debug piny** na konektor, piny nepoužívat pro ladění ve finálním HW,
- detekce připojení debuggeru a reakce, MPU a TrustZone (omezení přístupu i debuggeru do Secure světa).

### 2. Odposlech sběrnic a dump externí paměti

> **⚡ Rychlá odpověď**
>
> Sběrnice na desce nejsou šifrované: útočník je odposlechne nebo podvrhne data, externí Flash vypájí a přečte. **Obrana:** šifrovat a ověřovat externí data, **klíče jen v interní Flash nebo SE**, šifrovaný kanál k SE.

**📝 Vysvětlení**

Komunikace mezi čipy na desce (**SPI, I2C, UART, paralelní sběrnice externí paměti**) **není šifrovaná** a je fyzicky přístupná. Útočník ji **odposlechne logickým analyzátorem** (klíče, hesla, data přenášená mezi MCU a secure elementem nebo senzorem) nebo **podvrhne** data (MITM, např. podvržená odpověď SE „ověření OK“). **Externí Flash nebo EEPROM** lze **vypájet a vyčíst** programátorem, a tím získat celý firmware, konfiguraci a klíče, nebo je upravit a vrátit.

**Obrana:**
- **šifrovat data v externí paměti** (XIP s on-the-fly dešifrováním: STM32 OTFDEC, šifrovaná konfigurace) a **ověřovat integritu** (MAC, podpis),
- **klíče nikdy neukládat v externí paměti**, ale v interní chráněné Flash (RDP) nebo v **secure elementu**,
- **šifrovaná a autentizovaná komunikace** se SE (zabezpečený kanál, párování s hostitelem pomocí sdíleného klíče, ochrana proti replay),
- integrovat paměť do čipu, vrstvení desky (vnitřní vrstvy, BGA), tamper detekce a zalití.

### 3. Glitching

> **⚡ Rychlá odpověď**
>
> Krátká porucha napájení nebo hodin v přesný okamžik způsobí, že procesor **instrukci přeskočí nebo provede chybně**, např. test podpisu. Nezneužívá chybu v kódu, proto obejde i korektní software. **Obrana:** redundantní kontroly, náhodná zpoždění, detektory.

**📝 Vysvětlení**

**Glitching (fault injection):** útočník v **přesný okamžik** vyvolá **krátkou poruchu** napájení (**voltage glitch**, krátký pokles VDD), hodinového signálu (**clock glitch**, zkrácená perioda), elektromagnetický puls nebo laserem. Procesor tak **chybně vykoná instrukci**: přeskočí ji, načte špatnou hodnotu, porovnání dá špatný výsledek nebo se nezapíše registr.

**Obejde i korektní software**, protože útok **nezneužívá chybu v kódu**, ale **narušuje fyzické provedení**. Kód `if (signature_ok) boot(); else halt();` je logicky správný, ale glitch v okamžiku porovnání nebo skoku způsobí, že se **skok přeskočí** a firmware se spustí i s neplatným podpisem. Stejně se dá obejít kontrola RDP při startu nebo ověření hesla. Software předpokládá spolehlivé vykonání instrukcí, což glitch porušuje.

**Obrana:** **redundantní kontroly** (dvojité porovnání, kontrolní hodnoty místo boolean, např. `0x5A5A` vs. `0xA5A5`), náhodná časová zpoždění (jitter), kontrola toku programu (control-flow integrity), **hardwarové detektory** (glitch, napětí, hodiny), brown-out detekce, secure element s ochranou.

### 4. Side-channel útok

> **⚡ Rychlá odpověď**
>
> Získává tajemství z **fyzických projevů výpočtu**: spotřeby, vyzařování, doby běhu závislé na bitech klíče. **Obrana:** konstantní čas, maskování, náhodné pořadí a zpoždění, odolný HW akcelerátor nebo secure element.

**📝 Vysvětlení**

**Side-channel (útok postranním kanálem)** nezískává informaci z dat, ale z **fyzických projevů výpočtu**:
- **spotřeby proudu** (SPA/DPA, power analysis),
- **elektromagnetického vyzařování**,
- **doby běhu** (timing),
- případně zvuku nebo tepla.

Kryptografické operace s tajným klíčem mají spotřebu nebo dobu **závislou na zpracovávaných bitech klíče** (např. podmíněný skok podle bitu klíče, Hammingova váha dat při zápisu do registru). Statistickou analýzou mnoha měření (DPA) lze **klíč zrekonstruovat** bez jakéhokoli softwarového přístupu.

**Obrana:**
- **konstantní čas** (constant-time kód): žádné větvení ani indexování podle tajných dat, porovnání hesel přes celou délku,
- **maskování** (náhodné rozdělení tajných hodnot na sdílené části),
- **náhodnost** (shuffling pořadí operací, náhodná zpoždění a šum),
- **hardwarové kryptografické akcelerátory** s odolností proti side-channel útokům, **secure element**,
- filtrace napájení, stínění.

### 5. Absolutní ochrana proti fyzickému útočníkovi?

> **⚡ Rychlá odpověď**
>
> **Ne**, s dostatkem peněz a času lze prolomit cokoli. Realistický cíl: útok dražší než jeho přínos, **unikátní klíče** pro každý kus (prolomení jednoho neohrozí ostatní), detekce, více vrstev obrany a možnost aktualizace.

**📝 Vysvětlení**

**Ne.** Útočník s dostatečným vybavením, časem a penězi (laboratoř: dekapsulace, mikroprobing, FIB, laser, pokročilé side-channel útoky) dokáže prolomit **jakékoli** zařízení, včetně certifikovaných secure elementů. Je to jen otázka nákladů.

**Realistický cíl obrany:**
- **zvýšit náklady útoku nad jeho přínos** (ekonomický model): útok má být dražší než hodnota získaného,
- **zabránit škálovatelnosti:** prolomení jednoho kusu **nesmí ohrozit ostatní** (**unikátní klíče pro každé zařízení**, žádné sdílené globální tajemství), takže útok na jeden kus nedává hromadný útok,
- **detekce a reakce:** tamper detekce, smazání klíčů, odvolání (revokace) kompromitovaného zařízení nebo klíče na serveru,
- **ochrana do hloubky (defense in depth):** více nezávislých vrstev (RDP, MPU, TrustZone, SE, podpis, šifrování), aby selhání jedné neznamenalo kompromitaci všeho,
- **úroveň ochrany přiměřená modelu hrozeb** a hodnotě aktiv a **možnost bezpečné aktualizace** pro opravu nalezených zranitelností.
