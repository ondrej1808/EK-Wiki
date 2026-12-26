# Skripta 1: Od klopného obvodu k procesoru

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6) až 33; [Prezentace 1, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Setup/hold:** data musí být stabilní $t_{su}$ před a $t_h$ po hraně. $T_{min} = t_{cq} + t_{logika} + t_{su}$, $f_{max} = 1/T_{min}$. Porušení holdu nejde opravit nižší frekvencí. ([Skripta, str. 4](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [Skripta, str. 5](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10))
> - **Metastabilita** vzniká při asynchronním vstupu. Obrana: dva klopné obvody D za sebou. Snižuje pravděpodobnost, neodstraní ji.
> - **Automat** = stavový registr + logika následujícího stavu + výstupní logika. Moore: výstup závisí jen na stavu. Mealy: i na vstupu, reaguje o takt dřív, ale přenáší zákmity.
> - **Řadič:** obvodový (hradla, rychlý, RISC), nebo mikroprogramový (paměť mikroinstrukcí, snadno měnitelný, CISC).
> - **Datová cesta:** registry sdílejí sběrnici přes třístavové výstupy. Řadič vybírá jeden zdroj (OE) a cíle (LD), výpočet dělá ALU.
> - **Cyklus procesoru:** fetch → decode → execute. Synchronní návrh má globální hodiny, asynchronní handshake (req/ack).
> - **Zásobník** je LIFO; na ARM roste k nižším adresám a SP ukazuje na poslední uloženou položku.
> - **Cortex-M:** R0–R12, SP (MSP/PSP), LR, PC, xPSR. Thread a Handler mode. Jednotný adresní prostor 4 GB, periferie jsou adresy (memory-mapped).

---

## 1.1 Číslicové obvody, hodiny a časování

*Zdroj:* [Skripta, str. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6)


### 1. Kombinační vs. sekvenční obvod; proč je čítač sekvenční?

> **⚡ Rychlá odpověď**
>
> - **Kombinační:** výstup závisí jen na okamžitých vstupech, nemá paměť (hradla, multiplexor, sčítačka).
> - **Sekvenční:** má vnitřní stav, výstup závisí na vstupech i historii.
> - **Čítač** je sekvenční, protože si musí pamatovat, kolik napočítal.

**📝 Vysvětlení**

**Kombinační obvod** má výstup daný jen okamžitými vstupy: $y = f(x)$. Nemá paměť. Příklady jsou hradla, multiplexor, sčítačka a dekodér.

**Sekvenční obvod** má vnitřní stav (paměť, klopné obvody), takže výstup závisí na vstupech i na historii: $y = g(x, s)$, $s_{n+1} = h(x, s_n)$.

Čítač je nutně sekvenční. Na stejný vstup (hodinovou hranu) odpovídá pokaždé jinou hodnotou, protože si musí pamatovat, kolik napočítal. Bez paměti by vracel stále stejný výstup.

*Zdroj vzorců:* [Skripta, str. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6) · [Skripta, str. 8](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=13) · [Prezentace 1, s. 7](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=7)

### 2. Proč se stav mění jen na hraně hodin; hazardy, determinismus

> **⚡ Rychlá odpověď**
>
> Kombinační cesty mají různá zpoždění, takže před ustálením vznikají **hazardy (glitche)**. Mezi hranami hodin se vše ustálí a klopné obvody vzorkují až hotovou hodnotu. Chování je proto **deterministické** a bloky lze skládat a časově ověřovat po cestách.

**📝 Vysvětlení**

V obvodu bez hodin mají různé cesty různé zpoždění (počet hradel, délka spojů). Výstup se proto ustálí postupně a mezitím projde nežádoucími přechodnými hodnotami (**hazardy, glitche**). Pokud by takový glitch zachytila paměť, stav by se náhodně pokazil.

**Synchronní návrh** povoluje změnu stavu jen na hraně společných hodin. Mezi hranami mají všechny kombinační cesty čas se ustálit a klopné obvody vzorkují až ustálenou hodnotu.

- **Determinismus:** chování závisí jen na hodnotách v okamžicích hran, ne na zpožděních.
- **Skládatelnost:** bloky lze spojovat, protože každý dodrží stejné pravidlo („vstup ustálen před hranou“). Časování se ověřuje lokálně, cestu po cestě (statická časová analýza).

### 3. Časové parametry klopného obvodu D a maximální frekvence

> **⚡ Rychlá odpověď**
>
> - **Setup** $t_{su}$: data stabilní před hranou. **Hold** $t_h$: stabilní po hraně. $t_{cq}$: zpoždění hrana → Q.
> - $f_{max} = 1/(t_{cq} + t_{comb,max} + t_{su})$
> - O setupu rozhoduje nejdelší cesta, o holdu nejkratší: $t_{cq} + t_{comb,min} \ge t_h$.

**📝 Vysvětlení**

- $t_{su}$ (**setup**): jak dlouho **před** hranou musí být vstup D stabilní.
- $t_h$ (**hold**): jak dlouho **po** hraně musí D zůstat stabilní.
- $t_{cq}$ (**clock-to-Q**): zpoždění od hrany do změny výstupu Q.

Mezi dvěma registry vede kombinační logika se zpožděním $t_{comb}$. Pro setup platí:
$T_{clk} \ge t_{cq} + t_{comb,max} + t_{su}$, tedy $f_{max} = 1/(t_{cq} + t_{comb,max} + t_{su})$.

O **setup** rozhoduje **nejdelší** (kritická) cesta. O **hold** rozhoduje **nejkratší** cesta: $t_{cq} + t_{comb,min} \ge t_h$.

*Zdroj vzorců:* [Skripta, str. 4](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9) · [Skripta, str. 5](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10)

### 4. Proč setup opraví zpomalení hodin, ale hold ne?

> **⚡ Rychlá odpověď**
>
> Podmínka setup obsahuje periodu $T_{clk}$, takže pomalejší hodiny pomohou. Podmínka hold ji neobsahuje, jde o závod zpoždění po téže hraně. Registr pak zachytí už novou hodnotu při jakékoli frekvenci; náprava je prodloužit nejkratší cestu (buffery) nebo snížit skew.

**📝 Vysvětlení**

Podmínka setup obsahuje periodu $T_{clk}$. Zpomalením hodin dostane signál víc času doběhnout, takže porušení zmizí.

Podmínka hold periodu **neobsahuje**. Jde o souboj dvou zpoždění po **téže** hraně: nová data přiběhnou nejkratší cestou dřív, než cílový registr dokončí vzorkování starých. Na frekvenci to nezávisí.

**Projev:** registr zachytí už novou hodnotu místo staré, takže data „proběhnou“ o stupeň dál. Chyba je zcela deterministická a nastává při libovolné frekvenci.

**Náprava:** prodloužit nejkratší cestu (vložit zpožďovací buffery) nebo snížit rozptyl hodin (clock skew). Při návrhu to dělá syntéza automaticky (hold fixing).

### 5. Metastabilita, dvoustupňový synchronizér, MTBF

> **⚡ Rychlá odpověď**
>
> - **Metastabilita:** vstup se změní v okně setup/hold a klopný obvod zůstane neurčitě dlouho mezi 0 a 1. Vyloučit ji nelze.
> - **Dva klopné obvody za sebou** dají prvnímu celou periodu na ustálení; $\mathrm{MTBF} \sim e^{t_r/\tau}/(T_0 f_{clk} f_{data})$.
> - **Vícebitová sběrnice:** bity se ustálí v různých taktech, proto Grayův kód, handshake nebo asynchronní FIFO.

**📝 Vysvětlení**

Metastabilita vzniká, když se vstup změní v okně setup/hold. Typicky jde o asynchronní signál (tlačítko, jiná hodinová doména). Klopný obvod se pak ocitne v neustáleném stavu mezi 0 a 1 a rozhodnutí může trvat neomezeně dlouho.

Fyzikálně ji vyloučit nelze. Bistabilní obvod má labilní rovnovážný bod a vstup asynchronní vůči hodinám ho vždy může s nenulovou pravděpodobností trefit.

**Dvoustupňový synchronizér** jsou dva klopné obvody za sebou. První se může dostat do metastability, ale má celou periodu na ustálení, než jeho výstup vzorkuje druhý.

Pravděpodobnost, že stav nerozhodnutý ještě po čase $t$, klesá exponenciálně ($\sim e^{-t/\tau}$). Proto platí $\mathrm{MTBF} \sim e^{t_r/\tau}/(T_0 f_{clk} f_{data})$ a každý další stupeň MTBF násobí.

U **vícebitové sběrnice** se jednotlivé bity mohou ustálit v různých taktech, takže vznikne nekonzistentní slovo (mix staré a nové hodnoty). Řešením je Grayův kód (mění se jen jeden bit), handshake req/ack nebo asynchronní FIFO.

*Zdroj vzorců:* [Skripta, str. 6](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11) · [Prezentace 1, s. 13](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13)

## 1.2 Od automatu k datové cestě

*Zdroj:* [Skripta, str. 7](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12)


### 1. Moore vs. Mealy

> **⚡ Rychlá odpověď**
>
> - **Moore:** výstup závisí **jen na stavu**, $y = g(s)$. Výstup se mění jen s hranou hodin, je bez glitchů, ale reaguje o takt později.
> - **Mealy:** výstup závisí na **stavu i vstupu**, $y = g(s, x)$. Reaguje okamžitě (o takt dřív) a často potřebuje méně stavů. Glitche na vstupu se ale propisují přímo na výstup, a ten se tak může měnit i mezi hranami.

*Zdroj vzorců:* [Prezentace 1, s. 17](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=17) · [Skripta, str. 8](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=13)

### 2. Čtyři kroky syntézy obvodového řadiče

> **⚡ Rychlá odpověď**
>
> 1. **Stavový diagram:** popis chování (stavy, přechody, výstupy).
> 2. **Kódování stavů:** přiřazení binárních kódů (binárně, one-hot, Gray).
> 3. **Tabulka přechodů a výstupů:** odvození budicích funkcí klopných obvodů a výstupních funkcí, minimalizace (Karnaughovy mapy).
> 4. **Realizace:** registr stavu (klopné obvody D) a kombinační logika přechodů a výstupů, tedy hardware.

### 3. Datová cesta vs. řadič; vznik procesoru

> **⚡ Rychlá odpověď**
>
> **Datová cesta** zpracovává data (registry, ALU, multiplexory, sběrnice), **řadič** jí generuje řídicí signály. Procesor vznikne, když řadič cyklicky provádí **fetch → decode → execute** podle programu v paměti.

**📝 Vysvětlení**

**Datová cesta** zpracovává data: registry, ALU, multiplexory, sběrnice, paměť. **Řadič** (stavový automat) generuje řídicí signály, které určují, co datová cesta v daném taktu udělá (výběr registrů, operace ALU, zápis).

Procesor vznikne, když řadič cyklicky provádí **fetch** (načtení instrukce z paměti podle PC), **decode** (dekódování operačního kódu na řídicí signály) a **execute** (provedení v datové cestě a zápis výsledku). Program v paměti tak určuje posloupnost činností jedné univerzální datové cesty.

### 4. Globální hodiny: výhody a cena; čtyřfázový handshake

> **⚡ Rychlá odpověď**
>
> - **Výhody:** jednoduchá synchronizace, determinismus, snadná časová analýza. **Cena:** spotřeba hodinového stromu, skew a jitter, tempo podle nejpomalejší cesty, EMI.
> - **Čtyřfázový handshake:** req = 1 → ack = 1 → req = 0 → ack = 0.
> - V procesoru: AHB `HREADY`, AXI `VALID`/`READY`, přechod mezi hodinovými doménami, DMA požadavky.

**📝 Vysvětlení**

**Výhody:** jednoduchá synchronizace, determinismus a snadná časová analýza.

**Cena:** spotřeba hodinového stromu (až desítky % příkonu), clock skew a jitter. Celý obvod navíc běží rychlostí nejpomalejší cesty a hodinový signál vyzařuje (EMI).

**Čtyřfázový handshake:**
1. Vysílač připraví data a nastaví **req = 1**.
2. Přijímač data převezme a nastaví **ack = 1**.
3. Vysílač shodí **req = 0**.
4. Přijímač shodí **ack = 0**, čímž je připraveno další kolo.

V procesoru se s ním potkáte na sběrnicích (AHB `HREADY`, AXI `VALID`/`READY`), při přenosu mezi hodinovými doménami a u DMA požadavků (request/acknowledge).

## 1.3 Mikroprogramový řadič a vykonávání instrukcí

*Zdroj:* [Skripta, str. 18](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23)


### 1. Obvodový vs. mikroprogramový řadič

> **⚡ Rychlá odpověď**
>
> - **Obvodový:** kombinační logika + automat, rychlý, těžko měnitelný → **RISC** (jednoduché, uniformní instrukce).
> - **Mikroprogramový:** řídicí paměť s mikroinstrukcemi, pomalejší, snadno měnitelný → **CISC** (složité instrukce).

**📝 Vysvětlení**

| | Obvodový (hardwired) | Mikroprogramový |
|---|---|---|
| Realizace | kombinační logika + stavový automat | řídicí paměť s mikroinstrukcemi |
| Rychlost | vyšší | nižší (čtení mikrokódu) |
| Flexibilita | nízká (změna = nový HW) | vysoká (změna mikrokódu) |
| Filozofie | **RISC** | **CISC** |

RISC má jednoduché a uniformní instrukce, které se dobře realizují přímou logikou. CISC má složité instrukce s proměnnou délkou, které je praktičtější rozepsat na mikroprogramy.

### 2. Řídicí (mikro)slovo; horizontální vs. vertikální mikrokód

> **⚡ Rychlá odpověď**
>
> **Řídicí slovo** je vektor všech řídicích signálů datové cesty pro jeden takt (výběr registrů, operace ALU, povolení zápisu, adresa další mikroinstrukce).
>
> - **Horizontální mikrokód:** každý bit přímo ovládá jeden signál. Slova jsou široká, umožňují velký paralelismus a dekódování je rychlé.
> - **Vertikální mikrokód:** pole jsou zakódovaná a před použitím se dekódují. Slova jsou úzká a paměť menší, ale zpracování je pomalejší a paralelismus menší.

### 3. Proč nestačí jeden LR; zásobník

> **⚡ Rychlá odpověď**
>
> LR uchová jen jednu návratovou adresu a vnořené `BL` ji přepíše. **Zásobník** (LIFO, vrchol v SP) ji uloží přes `PUSH {LR}` a vrátí přes `POP {PC}`; pořadí LIFO odpovídá vnořování volání.

**📝 Vysvětlení**

Registr LR uchová jednu návratovou adresu. Když podprogram zavolá další podprogram, `BL` přepíše LR a původní návratová adresa se ztratí.

**Zásobník** (LIFO v paměti, vrchol ukazuje **SP**) to řeší. Před vnořeným voláním se LR uloží (`PUSH {LR}`) a před návratem obnoví (`POP {PC}`). Pořadí LIFO odpovídá vnořování volání: poslední zavolaná funkce se vrací první. Zásobník nese i lokální proměnné a uložené registry.

### 4. Dvě úrovně zásobníku

> **⚡ Rychlá odpověď**
>
> - **µ-zásobník** v řadiči uchovává návratové adresy **mikroprogramu**, když mikrorutina volá sdílenou mikropodrutinu (např. výpočet adresy operandu).
> - **Programový zásobník** v paměti (SP) uchovává návratové adresy a kontext **programu** při volání funkcí a přerušení.
>
> Společný je princip LIFO, který umožňuje vnořené volání a návrat. Liší se úroveň, na které se volá: mikroinstrukce, nebo instrukce ISA.

### 5. Instrukce jako rutina v mikroprogramu

> **⚡ Rychlá odpověď**
>
> Operační kód ukazuje přes dispatch tabulku na mikrorutinu, která instrukci provede posloupností mikroinstrukcí. Procesor je tak interpret ve smyčce **fetch → dispatch → vykonej** a ISA je „program“ v mikrokódu.

**📝 Vysvětlení**

V mikroprogramovém řadiči každý operační kód ukazuje (přes dispatch tabulku) na začátek mikrorutiny. Ta posloupností mikroinstrukcí provede instrukci.

Procesor je tedy interpret běžící ve smyčce:
1. **fetch:** mikrorutina načte instrukci podle PC a zvýší PC,
2. **dispatch:** skok na mikrorutinu podle opkódu,
3. **vykonej:** proběhnou mikrokroky instrukce a pak se skočí zpět na fetch.

Instrukční sada (ISA) je tak „program“ napsaný v mikrokódu.

## 1.4 ARM Cortex-M: konkrétní procesor

*Zdroj:* [Skripta, str. 26](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31)


### 1. Cortex-M jako datová cesta + řadič

> **⚡ Rychlá odpověď**
>
> - **Datová cesta:** registry R0–R15, ALU a násobička, sběrnice.
> - **Řadič:** dekodér instrukcí a tříúrovňová pipeline fetch–decode–execute.
> - PC = R15, SP = R13, příznaky N, Z, C, V v xPSR; kolem jádra NVIC, SysTick a MPU.

**📝 Vysvětlení**

Jádro Cortex-M má stejné části jako procesor složený z hradel:
- **registrové pole** R0–R15 (klopné obvody),
- **ALU** a násobičku (kombinační logika),
- **sběrnice** spojující registry, ALU a paměť,
- **řadič** (dekodér instrukcí, tříúrovňová pipeline fetch–decode–execute), který generuje řídicí signály.

R15 = PC je čítač instrukcí, R13 = SP je ukazatel zásobníku a xPSR jsou příznaky ALU (N, Z, C, V). Navíc jsou kolem jádra systémové periferie NVIC, SysTick a MPU.

### 2. Memory-mapped I/O a `volatile`

> **⚡ Rychlá odpověď**
>
> Registry periferií mají adresy ve stejném prostoru jako paměť (od `0x4000 0000`) a ovládají se běžnými `LDR`/`STR`. Zápis projde sběrnicí AHB → APB, dekodér vybere periferii a hodnota se uloží do jejích klopných obvodů. **`volatile`** zakáže překladači přístupy vynechat, sloučit nebo přeházet.

**📝 Vysvětlení**

Registry periferií mají adresy ve stejném adresním prostoru jako paměť (u STM32 od `0x4000 0000`). Ovládají se proto běžnými instrukcemi `LDR` a `STR` a žádné speciální I/O instrukce nejsou potřeba.

**Fyzicky** při zápisu: jádro pošle adresu a data po sběrnici (AHB → most → APB), adresový dekodér vybere periferii a na hraně hodin se hodnota zapíše do klopných obvodů registru. Ty přímo řídí hardware, např. výstupní budič pinu.

**`volatile`** říká překladači, že se hodnota může měnit mimo program (hardware, přerušení) a že zápis má vedlejší efekt. Překladač proto nesmí přístupy vynechat, sloučit ani přeházet (např. čtení stavového registru ve smyčce).

### 3. AHB/APB a bus matrix

> **⚡ Rychlá odpověď**
>
> - **AHB:** rychlá, pro Flash, SRAM, DMA a GPIO.
> - **APB:** pomalejší, jednodušší a úsporná, pro UART, TIM, SPI, I2C; připojená mostem.
> - **Bus matrix** propojuje více masterů s více slave, umožní souběžné přenosy a při kolizi arbitruje.

**📝 Vysvětlení**

Jedna sdílená sběrnice by byla úzkým hrdlem, proto je rozdělená podle rychlosti:
- **AHB:** rychlá, vysokopropustná. Připojuje Flash, SRAM, DMA a GPIO.
- **APB:** pomalejší, jednodušší a úspornější, pro periferie (UART, TIM, SPI, I2C). Na AHB je připojená přes **most** (bridge) a má vlastní předděličku hodin.

**Bus matrix** je přepínač, který propojuje více masterů (jádro I-bus/D-bus/S-bus, DMA) s více slave zařízeními (Flash, SRAM, periferie). Umožňuje **souběžné přenosy** různých masterů do různých slave zařízení a arbitráž při kolizi.

### 4. SP, LR, PC a zásobník

> **⚡ Rychlá odpověď**
>
> - **PC (R15):** adresa vykonávané instrukce. **LR (R14):** návratová adresa z `BL`. **SP (R13):** vrchol zásobníku (MSP/PSP).
> - Vnořené volání: `PUSH {R4-R7, LR}` … `POP {R4-R7, PC}`.
> - Přerušení: hardware uloží R0–R3, R12, LR, PC, xPSR a do LR vloží `EXC_RETURN`.

**📝 Vysvětlení**

- **PC (R15):** adresa vykonávané instrukce. Skok znamená zápis do PC.
- **LR (R14):** `BL` do něj uloží návratovou adresu a návrat je `BX LR`.
- **SP (R13):** vrchol zásobníku. Existují dva, MSP a PSP.

U vnořeného volání se LR uloží na zásobník (`PUSH {R4-R7, LR}`) a návrat proběhne přímo jako `POP {R4-R7, PC}`. Při přerušení hardware sám uloží na zásobník rámec (R0–R3, R12, LR, PC, xPSR) a do LR vloží speciální hodnotu `EXC_RETURN`.

### 5. Blikání LED jako souhrn kapitoly

> **⚡ Rychlá odpověď**
>
> 1. Povol hodiny GPIOA v RCC (bez nich klopné obvody periferie nepracují).
> 2. Nastav `MODER` pinu PA5 na výstup.
> 3. Ve smyčce přepínej bit v `ODR`: obyčejné `STR` přes AHB do klopného obvodu, který přes budič drží úroveň pinu.

**📝 Vysvětlení**

```c
RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;   // povolení hodin GPIOA
GPIOA->MODER |= (1U << (5*2));          // PA5 = výstup
while (1) {
    GPIOA->ODR ^= (1U << 5);            // přepnutí LED
    for (volatile int i = 0; i < 500000; i++);
}
```

- **Povolení hodin:** bez hodin klopné obvody periferie nepracují (synchronní logika). Hodiny jsou kvůli úspoře standardně vypnuté.
- **Memory-mapped registr:** `GPIOA->ODR` je ukazatel na adresu. Zápis je obyčejná instrukce `STR` přes sběrnici AHB.
- **Klopný obvod ve výstupu:** bit ODR je klopný obvod, který na hraně hodin uloží hodnotu a přes výstupní budič (PMOS/NMOS) drží úroveň pinu.
- `volatile` v čekací smyčce zabrání, aby ji překladač odstranil.
