# Skripta 2: Čas, hodiny a periferie

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 34](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=39) až 57; [Prezentace 2](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Zdroje hodin:** HSI 16 MHz RC (±1–2 %, náběh µs), HSE krystal (±30 ppm, ms), LSI ~32 kHz (nepřesný), LSE 32 768 Hz (±20 ppm, až 2 s).
> - **PLL:** $f = \frac{f_{in}}{M} \cdot N / P$. Příklad 16/8 · 168/4 = 84 MHz. Před zvýšením taktu nastav Flash wait states, vzor „zapni ON → čekej na RDY → přepni“.
> - **Každá periferie potřebuje hodiny v RCC**, jinak zápisy do registrů nemají účinek.
> - **GPIO:** `MODER` (00 vstup, 01 výstup, 10 AF, 11 analog), `OTYPER`, `OSPEEDR`, `PUPDR`, `IDR`, `ODR`, `BSRR`, `AFR`. `BSRR` je atomický, dolních 16 bitů nastavuje, horních 16 nuluje, při shodě vyhrává nastavení.
> - **Přerušení:** hardware uloží 8 registrů (~12 taktů), skok přes vektorovou tabulku, návrat přes `EXC_RETURN`. Nižší číslo = vyšší priorita. Tail-chaining ~6 taktů.
> - **EXTI:** linka = číslo pinu, port vybírá `SYSCFG_EXTICR`. Příznak se maže zápisem **1** do `PR`.
> - **Časovač:** $f = \frac{f_{TIM}}{(PSC+1)(ARR+1)}$, $D = \frac{CCR}{ARR+1}$. `UIF` se maže zápisem **0**. Takt časovače je 2× PCLK, když je předdělička APB > 1.
> - **Stínové registry** (ARPE, OCxPE) mění periodu a střídu až při update, bez zákmitu. **Dead-time** brání sepnutí obou tranzistorů můstku. **Input Capture** uloží CNT na hraně.

> [!note] Registry podle rodiny
>
> Ukázky ve skriptech míchají pojmenování rodin L4 a F4. Na STM32F401 ze cvičení platí `RCC->AHB1ENR` (ne `AHB2ENR`), `EXTI->IMR` a `EXTI->PR` (ne `IMR1`, `PR1`).

---

## 2.1 Zdroje času a hodinový systém

*Zdroj:* [Skripta, str. 34](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=39)


### 1. Proč nejdřív povolit hodiny periferie?

Periferie je synchronní logika: bez hodinového signálu se její klopné obvody (registry) nemění. Po resetu jsou hodiny většiny periferií v RCC **vypnuté** (clock gating), protože každý hodinový strom spotřebovává energii.

Když povolení vynecháte, zápisy do registrů periferie nemají účinek (registr se nezapíše, čte se 0) a periferie nic nedělá. Program přitom nespadne, „jen nefunguje“, takže se chyba těžko hledá. Povolení se dělá bitem v `RCC->AHB1ENR`, `APB1ENR` nebo `APB2ENR`.

### 2. RC oscilátor vs. krystal; volba pro USB

| | Interní RC (HSI) | Krystal (HSE) |
|---|---|---|
| Přesnost | ~1 % (závisí na teplotě a napětí) | ~10–50 ppm |
| Náběh | rychlý (µs) | pomalý (ms) |
| Cena | zdarma, na čipu | externí součástka + kondenzátory |

Pro **USB** zvolíme **krystal**. USB Full-Speed vyžaduje toleranci taktu ±0,25 %, kterou RC oscilátor nesplní, a pro 48 MHz z PLL potřebujeme přesný vstup. Některé MCU mají místo toho HSI48 s dolaďováním podle SOF paketů (CRS).

### 3. Vzor „ON → RDY“

Nastavení bitu `HSEON` oscilátor jen **spustí**. Krystal ale potřebuje čas, než se rozkmitá a ustálí amplitudu i frekvenci (řádově ms). Kdybychom hned spustili PLL nebo přepnuli systémové hodiny, jádro by dostalo nestabilní nebo žádný takt a mohlo by se zaseknout.

Hardware stabilitu hlídá vlastním čítačem: po určitém počtu stabilních period nastaví příznak `HSERDY`. Software čeká na `RDY` (polling s timeoutem) a teprve pak pokračuje. Stejný vzor platí pro PLL (`PLLON` → `PLLRDY`).

### 4. Řetězec PLL M / N / P

1. **Dělí M:** vstup PLL (fázový komparátor) potřebuje frekvenci v úzkém rozsahu, u STM32F4 1–2 MHz (ideálně 2 MHz kvůli jitteru).
2. **Násobí N:** VCO kmitá na $f_{VCO} = f_{in}\cdot N$ a musí být v rozsahu 100–432 MHz.
3. **Dělí P:** z VCO se získá systémový takt (a přes Q takt pro USB).

**Ověření:** $8~\text{MHz}/8 = 1~\text{MHz}$, $1\cdot 336 = 336~\text{MHz}$ (VCO v rozsahu), $336/2 = 168~\text{MHz}$ = SYSCLK (STM32F407). Pro USB s Q = 7 vyjde $336/7 = 48~\text{MHz}$.

### 5. Wait states Flash

Flash má přístupovou dobu kolem 30 ns, zatímco perioda jádra na 168 MHz je jen asi 6 ns. Data z Flash tedy nejsou do jednoho taktu k dispozici.

**Wait states** (`FLASH->ACR LATENCY`) přidají čekací takty, např. 5 WS při 168 MHz a 3,3 V. Bez nich by jádro četlo neustálená data, tedy špatné instrukce, a program by havaroval (HardFault, nesmyslné chování).

Zpomalení kompenzuje **ART akcelerátor** (prefetch + instrukční cache) a širší čtení (128 bitů najednou). WS je nutné nastavit **před** zvýšením frekvence.

### 6. Clock Security System (CSS)

CSS hlídá HSE. Pokud krystal přestane kmitat, hardware automaticky přepne systémové hodiny na interní HSI, vypne HSE i PLL a vyvolá **NMI**. V obsluze NMI může software přejít do bezpečného stavu nebo pokusit se o restart.

Ztělesňuje princip **fail-safe / graceful degradation**: detekce poruchy, automatický přechod na záložní zdroj (redundance) a hlášení chyby. Systém nezamrzne a zůstane v definovaném stavu.

## 2.2 Periferie a GPIO

*Zdroj:* [Skripta, str. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45)


### 1. Registry konfigurace GPIO pinu

Pin má několik nezávislých hardwarových bloků (budič, pull rezistory, vstupní cesta, multiplexor) a každý se nastavuje zvlášť:
- **MODER** (2 b/pin): režim. 00 = vstup, 01 = výstup, 10 = alternativní funkce, 11 = analog.
- **OTYPER** (1 b): typ výstupu, push-pull nebo open-drain.
- **OSPEEDR** (2 b): rychlost přeběhu hran (strmost, EMI, spotřeba).
- **PUPDR** (2 b): interní pull-up, pull-down nebo nic.

Dále jsou to IDR a ODR (data), BSRR (atomické nastavení), AFR (výběr alternativní funkce) a LCKR (zamčení konfigurace).

### 2. Push-pull vs. open-drain; I2C

- **Push-pull:** aktivně táhne do 1 (PMOS) i do 0 (NMOS). Hrany jsou rychlé a symetrické, ale dva výstupy na jednom vodiči mohou udělat zkrat.
- **Open-drain:** aktivně táhne jen do 0 (NMOS). Úroveň 1 zajišťuje externí pull-up rezistor.

**I2C** vyžaduje open-drain, protože na SDA a SCL je víc zařízení najednou. Open-drain vytváří **wired-AND**: kdokoli může linku stáhnout do 0 a nikdy nevznikne zkrat. Na tom stojí arbitráž více masterů, ACK od slave i clock stretching (slave drží SCL v 0).

### 3. Read-modify-write do ODR vs. BSRR

`GPIOA->ODR |= (1<<5)` se skládá ze tří instrukcí: přečti ODR, uprav bit, zapiš. Když mezi čtení a zápis přijde přerušení, které změní jiný bit téhož ODR, hlavní program pak zapíše starou kopii a změnu z přerušení **přepíše** (lost update).

**BSRR** je jen pro zápis. Horních 16 bitů pin nuluje (reset), dolních 16 bitů ho nastavuje (set) a zapsaná 0 nic nemění. Jeden zápis `GPIOA->BSRR = (1<<5)` je **atomický** a ovlivní jen vybrané piny, takže souběh nehrozí.

### 4. Režim po resetu; nejnižší spotřeba

Po resetu jsou piny ve stavu **vstup** (u STM32F4 většinou vstup bez pull, kromě pinů ladicího rozhraní). Je to bezpečné, protože MCU nic aktivně nebudí. Nehrozí zkrat proti externímu zdroji ani nechtěné sepnutí akčního členu (motor, relé) dřív, než software pin správně nastaví.

Nejnižší spotřebu má **analogový režim**. Vypne se Schmittův klopný obvod, takže plovoucí vstup (napětí kolem $V_{DD}/2$) nezpůsobí příčný proud v CMOS vstupu ani jeho kmitání. Nepoužité piny se proto dávají do analogového režimu.

### 5. Alternativní funkce

Výstup pinu může řídit buď registr ODR (software), nebo signál interní periferie (TIM, UART, SPI). Multiplexor pinu se přepne na periferii nastavením MODER = 10 a výběrem čísla AF v registru AFRL nebo AFRH.

Bez toho by signál periferie (např. PWM výstup časovače, TX linka UART) zůstal uvnitř čipu a na pin by se nedostal. Pin by poslouchal jen ODR a PWM bychom museli generovat softwarově, s jitterem a zátěží CPU.

## 2.3 Přerušovací systém

*Zdroj:* [Skripta, str. 44](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=49)


### 1. ISR vs. běžné volání funkce

| | Volání funkce | Obsluha přerušení (ISR) |
|---|---|---|
| Spuštění | instrukce `BL` v programu (synchronně) | hardwarová událost (asynchronně, kdykoli) |
| Kontext | volající ukládá podle ABI | hardware automaticky uloží rámec |
| Režim | Thread mode | Handler mode, privilegovaný, MSP |
| Návrat | `BX LR` (návratová adresa) | `BX LR` s hodnotou `EXC_RETURN` (obnoví rámec) |

Adresu ISR hardware vezme z **tabulky vektorů**.

### 2. Automaticky ukládané registry

Hardware uloží **R0–R3, R12, LR, PC, xPSR** (8 slov, případně i registry FPU). Jsou to přesně ty registry, které podle ABI (AAPCS) smí volaná funkce změnit (caller-saved), plus stav procesoru a návratová adresa.

Registry R4–R11 jsou callee-saved: pokud je ISR použije, uloží si je překladač sám v prologu funkce, stejně jako u každé C-funkce. ISR proto může být **obyčejná C-funkce** bez speciálních atributů a assemblerové obálky. Návrat přes `EXC_RETURN` v LR vyvolá hardwarové obnovení.

### 3. Preempce, tail-chaining, late-arrival

- **Preempce:** přerušení s vyšší prioritou (nižším číslem) přeruší běžící ISR s nižší prioritou. Urgentní událost tak nečeká, latence vysokých priorit je omezená.
- **Tail-chaining:** pokud po skončení ISR čeká další přerušení, přejde se do něj rovnou, bez obnovení a nového uložení kontextu (asi 6 taktů místo 12 + 12).
- **Late-arrival:** přijde-li během ukládání kontextu přerušení s vyšší prioritou, uložený rámec se použije pro něj a obslouží se jako první.

Všechny tři mechanismy jsou v hardwaru NVIC, takže latence je krátká (12 taktů) a **deterministická**.

### 4. `volatile` a kritická sekce

Bez `volatile` může překladač hodnotu načíst jednou do registru a ve smyčce `while(!flag);` ji už znovu nečíst. Změnu z ISR by pak hlavní smyčka nikdy neviděla. `volatile` vynutí skutečné čtení a zápis při každém přístupu.

`volatile` **nestačí**, když operace není atomická:
- read-modify-write (`count++`),
- vícebajtové proměnné, které nelze přečíst jednou instrukcí (64bitové, struktury),
- konzistence více proměnných najednou.

Pak je nutná **kritická sekce** (`__disable_irq()` / `__enable_irq()` nebo maskování přes BASEPRI), případně atomické instrukce LDREX/STREX.

### 5. EXTI mezi pinem a NVIC; příznak

GPIO pin je jen datový vstup a sám neumí detekovat hranu ani žádat o přerušení. **EXTI** (External Interrupt Controller) obsahuje detektory hran (`RTSR` náběžná, `FTSR` sestupná), masku (`IMR`) a příznak (`PR`). Přes `SYSCFG->EXTICR` se vybere, který port je připojený k lince EXTIx. Při detekci hrany EXTI nastaví pending bit a pošle požadavek do NVIC.

Na konci obsluhy se **musí smazat příznak** (`EXTI->PR = (1<<x)`, zápisem 1). Jinak požadavek trvá a po návratu se ISR okamžitě spustí znovu, takže program uvízne v nekonečné smyčce přerušení.

### 6. SysTick vs. TIMx

SysTick je **součást jádra Cortex-M**, ne periferie výrobce. Je to 24bitový čítač dolů s autoreload, s jednoduchým rozhraním (`LOAD`, `VAL`, `CTRL`) a vlastním výjimkovým vektorem. Je na každém Cortex-M stejný.

Díky tomu je **přenositelný**. RTOS (tick plánovače) a HAL (`HAL_Delay`, `HAL_GetTick`) mohou používat jednu časovou základnu na všech čipech všech výrobců.

Časovače TIMx jsou specifické pro výrobce a mají bohatší funkce (PWM, capture, kanály, DMA, 16/32 bitů), které SysTick nemá.

## 2.4 Časovače a PWM

*Zdroj:* [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55)


### 1. Perioda přetečení; PSC/ARR pro 1 ms

$T_{upd} = \dfrac{(PSC+1)(ARR+1)}{f_{TIM}}$

Pro 1 ms při 84 MHz potřebujeme $(PSC+1)(ARR+1) = 84\,000$. Např. **PSC = 83** (čítač na 1 MHz) a **ARR = 999** (1000 tiků = 1 ms). Jiná možnost je PSC = 8399 (10 kHz) a ARR = 9.

### 2. Střída PWM a plynulá změna

$D = \dfrac{CCR}{ARR+1}$ (PWM mód 1, hranové zarovnání). Např. ARR = 999 a CCR = 250 dává 25 %.

Změnu bez zákmitu zajistí **preload** (stínové registry, bit `OCxPE` pro CCR a `ARPE` pro ARR). Software zapisuje do preload registru a hardware hodnotu převezme až při update události, tedy na začátku další periody. Nevznikne tak zkrácený nebo dvojitý puls uprostřed periody.

### 3. Hranově vs. středově zarovnaná PWM

- **Hranově zarovnaná (edge-aligned):** čítač počítá jen nahoru, všechny kanály se zapínají současně na začátku periody.
- **Středově zarovnaná (center-aligned):** čítač počítá nahoru a pak dolů a pulsy jsou symetrické kolem středu periody. Frekvence je při stejném ARR poloviční.

Pro motory se hodí center-aligned:
- spínání fází není současné, takže proudové špičky a EMI jsou menší,
- spektrum harmonických je symetrické,
- ve středu (nebo vrcholu) periody jsou proudy ustálené, což je ideální chvíle pro synchronní vzorkování proudu pomocí ADC.

### 4. Mrtvý čas (dead-time)

V polomůstku (dva tranzistory nad sebou) řídí komplementární výstupy CH a CHN horní a dolní spínač. Tranzistor ale nevypne okamžitě. Kdyby se druhý zapnul současně, byly by chvíli oba sepnuté a vznikl by **zkrat napájení přes můstek** (shoot-through), který vede k přehřátí a zničení.

**Mrtvý čas** (registr `BDTR DTG`) vloží mezi vypnutí jednoho a zapnutí druhého krátkou pauzu, kdy jsou oba vypnuté.

### 5. Input capture a měření periody

Na hraně vstupního signálu hardware uloží aktuální hodnotu čítače do CCR (a může vyvolat přerušení nebo DMA). Perioda je $(CCR_n - CCR_{n-1})/f_{cnt}$.

Pozor na:
- **přetečení čítače** mezi dvěma hranami: použít rozdíl v bezznaménkové aritmetice (funguje při nejvýše jednom přetečení) nebo počítat přetečení. Lze také čítač při capture resetovat (slave reset mód).
- rozlišení a rozsah, tedy volbu PSC (32bitový TIM2/TIM5 pro dlouhé periody),
- zákmity a šum: použít vstupní filtr `ICxF`.

### 6. TRGO a master–slave

Časovač (master) může při určité události (update, compare) vyslat interní signál **TRGO**. Jiný časovač (slave, přes `SMCR TS`) ho může použít jako start, reset, hodiny nebo gate. Stejný signál může spustit převod ADC nebo DAC (externí trigger).

Vzniká tak hardwarově propojený řetězec, který běží **bez zásahu procesoru**, s přesným časováním a bez jitteru ISR.

**Princip:** přesunout časově kritickou koordinaci z softwaru do hardwaru a mít události, které spouštějí jiné periferie (event-driven hardware). V kombinaci s DMA jádro vůbec nezasahuje.

### 7. Režim enkodéru

Kvadraturní signály A a B jsou posunuté o 90°. Pořadí hran (která fáze vede) určuje směr otáčení. Časovač v režimu enkodéru (`SMS = 011`) přímo z hran A a B čítá nahoru nebo dolů (×4 rozlišení) a registr CNT tak přímo obsahuje polohu.

Přerušení nepotřebuje, protože vyhodnocení dělá hardware. Software si jen kdykoli přečte CNT a neztratí se žádný puls ani při vysokých otáčkách, kdy by přerušení na každou hranu procesor zahltila.
