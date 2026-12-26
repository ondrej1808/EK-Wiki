# Skripta 10: Nízká spotřeba a spolehlivost

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 182](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187) až 197; [Prezentace 10, od s. 1](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=1). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Dynamická spotřeba** $P \propto C V^2 f$: poloviční napětí = čtvrtina. **Statická** $P = I_{leak} V$, roste exponenciálně s teplotou, softwarem ji sníží jen odpojení domény. ([Skripta, str. 183](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [Prezentace 10, s. 8](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8))
> - **Žebřík režimů:** Sleep (stovky µA, 1–5 µs) → Stop (jednotky µA, 50 µs–2 ms, RAM drží) → Standby (stovky nA, reset) → Shutdown (20–50 nA, reset).
> - **Vstup:** `WFI`/`WFE` + bit `SLEEPDEEP` + `PWR` (PDDS 0 = Stop, 1 = Standby). `SLEEPONEXIT` uspí po návratu z ISR.
> - **Po Stop běží MCU z HSI/MSI**, PLL se musí znovu nastartovat. Po Standby začíná program od začátku.
> - **Break-even:** $T_{BE} = \frac{E_{w,deep} - E_{w,shallow}}{P_{shallow} - P_{deep}}$. Delší spánek než $T_{BE}$ → vyplatí se hlubší režim. ([Skripta, str. 189](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [Prezentace 10, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40))
> - **Race-to-sleep:** rychle spočítat a spát. Životnost = kapacita / $I_{avg}$, kde $I_{avg} = \frac{1}{T}\int i\,dt$. ([Skripta, str. 191](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196))
> - **BOR** resetuje pod kritickým napětím, **PVD** přeruší dřív a dá čas uložit stav.
> - **IWDG:** vlastní LSI, běží i ve Stop/Standby, nejde vypnout. **WWDG:** z PCLK1, obnova jen v okně. Příčina resetu je v `RCC_CSR`.
> - **Tickless idle:** RTOS zastaví tik a spí až do nejbližší události.

> [!note] Příklad ze skript s break-even
>
> Skripta (str. 189) počítají Stop 1 µA / 1 µJ proti Standby 100 nA / 30 µJ a uvádějí ≈ 33 s. Přesně $(30-1)/(1-0{,}1) = 32{,}2$ s, a jen když proud v µA bereš rovnou jako výkon v µW (napětí 1 V). Při 3,3 V vyjde $29/2{,}97 = 9{,}8$ s. U zkoušky počítej s výkonem $P = U \cdot I$.

---

## 10.1 Odkud se bere spotřeba

*Zdroj:* [Skripta, str. 182](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187)


### 1. Dynamická vs. statická spotřeba

> **⚡ Rychlá odpověď**
>
> - **Dynamická:** přepínání tranzistorů, $P_{dyn} \approx \alpha C V^2 f$; sníží ji nižší napětí a takt, clock gating a spánek.
> - **Statická:** svodové proudy i v klidu; sníží ji jen **odpojení napájení** (power gating) nebo nižší napětí.

**📝 Vysvětlení**

- **Dynamická:** vzniká **přepínáním** tranzistorů, tedy nabíjením a vybíjením kapacit, $P_{dyn} \approx \alpha C V^2 f$. Potlačuje se snížením **frekvence a napětí** (DVFS), **clock gatingem** (vypnout hodiny nepoužitých bloků), méně přepnutími (méně aktivity, kratší běh) a spánkem jádra.
- **Statická:** **svodové proudy** tranzistorů, které tečou, i když nic nepřepíná (subthreshold leakage, gate leakage). Závisí na napětí, teplotě a výrobním procesu. Potlačuje se jen **odpojením napájení (power gating)** domén (Standby, Shutdown), snížením napětí (LP regulátor) a volbou procesu nebo rodiny MCU s nízkým svodem.

*Zdroj vzorců:* [Prezentace 10, s. 8](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8) · [Skripta, str. 183](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188)

### 2. Proč je škálování napětí účinnější

> **⚡ Rychlá odpověď**
>
> Frekvence snižuje výkon lineárně, ale úloha běží déle, takže energie na operaci ($\propto CV^2$) se nezmění. Napětí působí **kvadraticky**: poloviční napětí = čtvrtina energie na operaci.

**📝 Vysvětlení**

$P \propto C V^2 f$. Snížení **frekvence** sníží výkon lineárně, ale úloha poběží úměrně déle. **Energie na operaci** $E = P\cdot t \propto C V^2$ se **nezmění** (při zanedbání statické spotřeby se dokonce zhorší).

Snížení **napětí** působí **kvadraticky**: na polovičním napětí klesne výkon i energie na operaci na čtvrtinu. Nižší napětí ale vyžaduje i nižší frekvenci, takže kombinace (DVFS) dává $P \sim f^3$.

*Zdroj vzorců:* [Skripta, str. 183](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188) · [Prezentace 8, s. 9](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9)

### 3. µA/MHz; volba rodiny MCU

> **⚡ Rychlá odpověď**
>
> **µA/MHz** je proud jádra přepočtený na 1 MHz, tedy energetická účinnost výpočtu (STM32F4 stovky, STM32L4 desítky). Proces a úsporné režimy rozhodují o spotřebě **v řádech** a software to nedožene.

**📝 Vysvětlení**

**µA/MHz** je proud jádra v aktivním režimu přepočtený na 1 MHz taktu. Je to měřítko **energetické účinnosti** výpočtu: podle skript STM32F4 při 168 MHz stovky µA/MHz, STM32L4 desítky, nRF52 kolem 55 a MSP430 jednotky µA/MHz.

Volba rodiny je **řádové rozhodnutí**. Výrobní proces, architektura napájení a úsporné režimy určují spotřebu v aktivním režimu i ve spánku v řádech: Stop ~ 1 µA vs. 100 µA, Standby ~ 100 nA vs. 2 µA. Software to nedokáže dohnat. Na baterii rozhoduje volba L, U nebo ultra-low-power řady o letech versus týdnech výdrže.

### 4. Statická spotřeba a teplota

> **⚡ Rychlá odpověď**
>
> Svodový proud roste s teplotou **exponenciálně** (300 nA při −20 °C, 2–10 µA při +85 °C). Je to fyzikální vlastnost tranzistorů; software může jen odpojit napájení domény nebo snížit napětí.

**📝 Vysvětlení**

Svodový (podprahový) proud roste **exponenciálně s teplotou**, protože s teplotou klesá prahové napětí a roste tepelná energie nosičů. Podle skript může standby proud 300 nA při −20 °C vyskočit při +85 °C na 2–10 µA, tedy zhruba 7× až 30×.

Softwarem ji **snížit nelze**: jde o fyzikální vlastnost tranzistorů, která existuje, i když nic neběží. Software může jen **odpojit napájení** domén (Standby, Shutdown) nebo snížit napětí. Teplotu prostředí a technologii čipu neovlivní.

### 5. Profil spotřeby v čase; chyby měření ve spánku

> **⚡ Rychlá odpověď**
>
> Spotřeba se během µs mění o řády a výdrž určuje **průměr přes celý cyklus** (integrál proudu). **Chyby:** připojený debugger a plovoucí GPIO nebo okolní obvody desky (LED, regulátor, ST-LINK).

**📝 Vysvětlení**

Spotřeba se mění o **řády** během µs: aktivní běh (mA), přechody, spánek (µA nebo nA), krátké špičky (rádio, probuzení). Výdrž baterie určuje **průměr přes celý cyklus**, tedy integrál proudu v čase. Jedna hodnota nestačí a je nutné vidět, kolik energie stojí jednotlivé fáze (power profiler, PPK2, Otii, X-NUCLEO-LPM01A s velkým dynamickým rozsahem).

**Nejčastější chyby ve spánku:**
1. **Připojený debugger** (SWD/ST-LINK): drží debug doménu a hodiny aktivní (DBGMCU) a napájí přes piny, takže proud je mnohonásobně vyšší.
2. **Plovoucí nebo špatně nastavené GPIO a okolní obvody na desce** (LED, regulátor, pull-upy, USB-UART převodník ST-LINK, ampérmetr s velkým úbytkem): měří se spotřeba desky, ne MCU. Nepoužité piny je nutné dát do analogového režimu a odpojit propojky.

## 10.2 Napájecí architektura STM32

*Zdroj:* [Skripta, str. 184](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189)


### 1. Napájecí domény

> **⚡ Rychlá odpověď**
>
> Domény (jádro, periferie, VDDA, VBAT…) mají vlastní napájení. Dovolí **vypnout nepoužité části** i s jejich svodem, použít různá napětí, zachovat jen RTC a wakeup logiku a oddělit šum od analogu.

**📝 Vysvětlení**

MCU je rozdělen na **domény** s vlastním napájením a možností nezávislého vypnutí: jádro (VCORE), digitální periferie, analogová část (VDDA), I/O (VDDIO2), zálohovaná doména (VBAT), USB.

Umožňuje to:
- **vypnout (power-gate) nepoužité části** a odstranit i jejich svodový proud,
- napájet části **různými napětími** (jádro nízké napětí přes regulátor, I/O 3,3 V, analog čistý zdroj),
- zachovat **jen nezbytné** (RTC, backup registry, wakeup logika) v hlubokém spánku,
- oddělit šum digitální části od analogové.

### 2. VBAT

> **⚡ Rychlá odpověď**
>
> Při výpadku VDD napájí z baterie nebo superkapacitoru **zálohovanou doménu**: RTC s krystalem LSE, backup registry a tamper detekci.

**📝 Vysvětlení**

**VBAT** napájí **zálohovanou doménu** (backup domain) z knoflíkové baterie nebo superkapacitoru, když hlavní napájení VDD vypadne (automatický přepínač). Zůstane funkční:
- **RTC** (hodiny a kalendář, alarmy) a **LSE** krystal 32,768 kHz,
- **backup registry** (několik desítek bajtů dat, případně backup SRAM),
- tamper detekce.

Po obnovení VDD tak systém zná čas a uchovaná data.

### 3. Více regulátorů jádra; přechod na LP regulátor

> **⚡ Rychlá odpověď**
>
> **Main regulátor** dodá velký proud, ale má vyšší klidový odběr; **LP regulátor** má malý klidový odběr i malý výstupní proud. Před přechodem na LPR **sniž frekvenci** (typicky ≤ 2 MHz) a vypni PLL a náročné periferie, jinak napětí jádra klesne.

**📝 Vysvětlení**

- **Main regulator (MR):** dodá velký proud pro plný výkon a vysoký takt, ale má **vyšší klidový proud**.
- **Low-power regulator (LPR):** má **velmi malý klidový proud**, ale dodá jen malý proud. Postačí pro nízký takt (Low-power Run, typicky ≤ 2 MHz) nebo pro udržení stavu ve Stop.
- Často je i několik **napěťových rozsahů** (voltage scaling: Range 1 vysoký výkon, Range 2 úsporný).

**Před přechodem na LPR** musí být **snížena frekvence** systémových hodin (pod limit, typicky 2 MHz z MSI) a vypnuty náročné periferie a PLL, tedy snížen odběr proudu. Jinak by LPR nedodal proud, napětí jádra by kleslo a vznikly by chyby nebo reset. Pro voltage scaling je navíc nutné nastavit wait states Flash a čekat na příznak stabilizace (VOSF).

### 4. DVFS u řad L a F

> **⚡ Rychlá odpověď**
>
> - **Řada L:** plné škálování napětí i frekvence za běhu, cílem je účinnost na baterii.
> - **Řada F:** cílem je výkon, škálování napětí je omezené a mění se hlavně frekvence.

**📝 Vysvětlení**

- **Řada L** (low-power): plná podpora **dynamického škálování napětí** (několik rozsahů VCORE, Low-power Run s LPR) a širokého rozsahu frekvencí (MSI od 100 kHz). Za běhu lze přepínat napětí i frekvenci podle potřeby výkonu. Cílem je maximální energetická účinnost.
- **Řada F** (performance): primárně **maximální výkon**. Škálování napětí je omezené (u F4 jen volba výkonnostní třídy nebo over-drive) a frekvence se mění spíš předděličkami. Nízký takt neznamená zásadně nižší napětí.

Rozdíl vychází z účelu: L je optimalizovaná na baterii (proces, regulátory, režimy), F na výpočetní výkon.

### 5. PLL je energeticky nevýhodný

> **⚡ Rychlá odpověď**
>
> PLL sám odebírá proud, zamyká se desítky až stovky µs a po každém Stop se musí spustit znovu. **Strategie:** krátké úlohy z MSI/HSI, PLL jen pro náročné výpočty a pak rychle usnout.

**📝 Vysvětlení**

PLL sám **spotřebuje proud** (VCO běží na stovkách MHz, ~ stovky µA až mA), potřebuje **čas na zamčení** (desítky až stovky µs) a ve Stop se vypíná. Po každém probuzení je nutné ho znovu spustit a čekat na zamčení, což stojí energii a latenci.

**Strategie:** pro krátké aktivity a nízký výkon běžet přímo z **interního oscilátoru (MSI/HSI)** bez PLL. PLL zapínat jen pro výpočetně náročné úseky a pak rychle usnout (race-to-sleep). Po probuzení začít z HSI/MSI, aby byla latence krátká (wake-up clock = HSI).

## 10.3 Úsporné režimy

*Zdroj:* [Skripta, str. 186](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191)


### 1. Základní pravidlo a cena probuzení

> **⚡ Rychlá odpověď**
>
> **Spi co nejhlouběji a co nejdéle.** Cena probuzení: **energie** přechodu, **latence** a **ztráta stavu** s reinicializací.

**📝 Vysvětlení**

**Pravidlo:** **spi co nejhlouběji a co nejdéle**, kdykoli nemáš co dělat. Probouzej se jen na událost, práci udělej rychle a znovu usni. Hloubku zvol podle toho, jak dlouho bude spánek trvat a co musí zůstat zachováno.

**Cena probuzení** má tři složky:
1. **Energie probuzení:** spotřeba během přechodů (rozběh regulátoru, oscilátorů a PLL, obnova stavu).
2. **Latence:** čas od události po to, kdy kód může běžet (µs ve Sleep, desítky µs ve Stop, ms ve Standby plus reset a reinicializace).
3. **Ztráta stavu a reinicializace:** v hlubších režimech se ztratí obsah RAM a registry periferií, takže je nutné vše znovu nastavit, což stojí čas i energii.

### 2. WFI/WFE, SLEEPDEEP, SLEEPONEXIT

> **⚡ Rychlá odpověď**
>
> - **`WFI`** spí do přerušení, **`WFE`** do události.
> - **`SLEEPDEEP`:** 0 = Sleep, 1 = Stop nebo Standby podle PWR.
> - **`SLEEPONEXIT`:** po návratu z ISR jádro samo znovu usne.

**📝 Vysvětlení**

- **`WFI` (Wait For Interrupt):** uspí jádro, dokud nepřijde **přerušení**.
- **`WFE` (Wait For Event):** uspí do **události** (event, včetně `SEV` od jiného jádra nebo pending přerušení podle SEVONPEND). Pokud je event registr už nastavený, nespí.
- **`SCB->SCR SLEEPDEEP`:** **0 = Sleep** (zastaví se jen hodiny jádra), **1 = deep sleep** (Stop nebo Standby podle nastavení PWR registrů).
- **`SLEEPONEXIT`:** po návratu z **ISR** procesor **automaticky znovu usne**, bez návratu do hlavní smyčky. Pro čistě přerušením řízené aplikace to šetří instrukce i čas.

### 3. Sleep vs. Stop

> **⚡ Rychlá odpověď**
>
> - **Sleep:** stojí jen hodiny jádra, spotřeba mA, budí jakékoli přerušení, probuzení okamžité.
> - **Stop:** stojí HSI, HSE i PLL, RAM a registry zůstávají, spotřeba µA, budí EXTI; po probuzení běží HSI/MSI a **PLL se musí znovu nastavit**.

**📝 Vysvětlení**

- **Sleep:** zastaví se jen **hodiny jádra**. Periferie, hodiny, PLL i RAM běží. Spotřeba je mA (podle aktivních periferií). Probudí **jakékoli přerušení**, **okamžitě** (pár taktů) a kód pokračuje za `WFI`.
- **Stop:** zastaví se **všechny vysokofrekvenční hodiny** (HSI, HSE, PLL) a regulátor jde do LP. **RAM a registry se zachovají**, běží jen LSE/LSI a RTC, LPTIM, případně LPUART nebo I2C (wakeup). Spotřeba je µA. Probudí **EXTI linky** (pin, RTC, LPTIM, komparátor). Probuzení trvá µs, startuje se na HSI/MSI a **PLL je nutné znovu nastavit**. Kód pokračuje za `WFI`.

### 4. Standby

> **⚡ Rychlá odpověď**
>
> Standby vypne napájení jádra, RAM i registry se ztratí, takže kód začíná od `Reset_Handler` (pozná se příznakem `SBF`). Stav se ukládá do **backup registrů**, backup SRAM, nebo Flash/EEPROM.

**📝 Vysvětlení**

Ve **Standby** se **vypne napájení jádra a většiny domény** (VCORE), takže obsah **RAM a registrů se ztratí**. Zůstane jen zálohovaná doména (RTC, backup registry) a wakeup logika. Probuzení (WKUP pin, RTC alarm, IWDG, NRST) je proto **reset**: kód začíná od `Reset_Handler`, ne za `WFI`. Software po startu rozpozná probuzení ze Standby příznakem `SBF` v PWR.

**Stav mezi cykly** se ukládá do **backup registrů** (RTC BKPxR), **backup SRAM** (je-li zachována s VBAT nebo regulátorem), případně do **Flash nebo EEPROM** (pro větší data, s ohledem na opotřebení).

### 5. Retention

> **⚡ Rychlá odpověď**
>
> Uchová obsah (části) SRAM nebo registrů v hlubokém režimu s minimálním napájením. Je to kompromis mezi **Stop** (vše zachováno, vyšší spotřeba) a **Standby** (nízká spotřeba, ztráta stavu).

**📝 Vysvětlení**

**Retention** zachovává **obsah (části) SRAM nebo registrů** v hlubokém režimu s minimálním napájením (jen udržovací napětí pro paměťové buňky, bez hodin). Typicky: Standby s **SRAM2 retention**, Stop 2 s plnou retencí, retenční flip-flopy.

Řeší kompromis mezi **Stop** (zachová vše, ale vyšší spotřeba kvůli svodu celé domény) a **Standby** (velmi nízká spotřeba, ale ztráta celého stavu a reset, takže pomalá reinicializace). Retention zachová jen potřebná data (stav aplikace, kontext) při spotřebě blízké Standby, takže **probuzení je rychlé a bez ztráty stavu**.

## 10.4 Probouzení a energetický kompromis

*Zdroj:* [Skripta, str. 188](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193)


### 1. Zdroje probuzení podle hloubky

> **⚡ Rychlá odpověď**
>
> - **Shutdown/Standby:** WKUP piny, RTC, NRST, IWDG. **Stop:** navíc EXTI, LPTIM, LPUART, I2C. **Sleep:** jakékoli přerušení.
> - **LPTIM** místo RTC pro krátké a přesné periody (tik LSE = 30 µs); RTC pro kalendář a dlouhé intervaly.

**📝 Vysvětlení**

Od nejhlubšího režimu, ve kterém ještě fungují:
- **Shutdown/Standby:** WKUP piny, **RTC** (alarm, wakeup timer, tamper), NRST, IWDG.
- **Stop:** navíc všechny **EXTI** linky (GPIO hrany), **LPTIM**, **LPUART** (příjem znaku), I2C (adresa), komparátory, USB wakeup.
- **Sleep:** **jakékoli přerušení** (všechny periferie, SysTick, DMA).

**LPTIM je lepší než RTC**, když je potřeba **jemnější časování nebo kratší a přesné periody** (rozlišení až 1 tik LSE = 30 µs, PWM, čítání vnějších pulsů ve Stop, timeout s vysokým rozlišením, tickless RTOS). RTC je vhodné pro kalendářní čas a dlouhé intervaly (sekundy až dny) a funguje i ve Standby a z VBAT.

### 2. Latence roste s hloubkou a není zdarma

> **⚡ Rychlá odpověď**
>
> Hlubší režim vypne víc bloků a po probuzení se musí znovu rozběhnout regulátor, oscilátory, PLL a Flash, ve Standby i celý software. Mezitím se spotřebovává energie bez užitečné práce a systém nereaguje.

**📝 Vysvětlení**

Čím hlubší režim, tím víc bloků je vypnutých, a při probuzení je musí systém **znovu nastartovat**: regulátor (ustálení napětí), oscilátory (HSI µs, HSE ms), PLL (zamčení), Flash (power-up) a v Standby reset a celou inicializaci software (startup, kopie `.data`, init periferií).

**Není zdarma:** během probuzení se spotřebovává energie (rozběh a přechodové proudy), ale neprovádí se užitečná práce. Systém navíc během latence nereaguje na událost, takže se může zmeškat termín. Tato režie se musí vyplatit, tedy spánek musí být dost dlouhý (break-even).

### 3. Break-even perioda; Stop vs. Standby

> **⚡ Rychlá odpověď**
>
> - $t_{BE} = \dfrac{\Delta E_{wake}}{P_{mělčí} - P_{hlubší}}$; hlubší režim se vyplatí při delším spánku než $t_{BE}$.
> - **Stop:** krátké a časté spánky, zachování RAM. **Standby:** dlouhé a řídké spánky s malým stavem.

**📝 Vysvětlení**

Hlubší režim ušetří $\Delta P = P_{mělčí} - P_{hlubší}$ za každou sekundu spánku, ale přechod (usnutí + probuzení + reinicializace) stojí navíc energii $\Delta E_{wake} = E_{wake,hlubší} - E_{wake,mělčí}$.

**Break-even:** $t_{BE} = \dfrac{\Delta E_{wake}}{P_{mělčí} - P_{hlubší}}$

Hlubší režim se vyplatí, pokud spánek trvá déle než $t_{BE}$.

- **Stop:** pro **krátké a časté** spánky (ms až s) a tam, kde je nutné zachovat RAM a stav nebo reagovat rychle (µs).
- **Standby:** pro **dlouhé a řídké** spánky (minuty, hodiny), kde úspora spotřeby ve spánku převáží cenu resetu a reinicializace a stav je malý (vejde se do backup registrů).

*Zdroj vzorců:* [Skripta, str. 189](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194) · [Prezentace 10, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40)

### 4. Race-to-sleep

> **⚡ Rychlá odpověď**
>
> Rychlejší běh zkrátí dobu, po kterou odebírá **pevná část** spotřeby (regulátor, periferie, svod), a energie na operaci se při stejném napětí nezmění. Systém dřív usne. Neplatí, když vyšší takt vyžaduje výrazně vyšší napětí.

**📝 Vysvětlení**

Celková energie = energie běhu + energie spánku. Při **vyšším taktu** se úloha dokončí **rychleji**. Výkon v aktivním režimu je sice vyšší, ale **statická spotřeba a režie** (regulátor, periferie, oscilátory, svod) běží **kratší dobu** a energie na operaci ($\propto CV^2$) se při stejném napětí nezmění. Systém pak **dřív usne** do hlubokého režimu s minimální spotřebou.

Pokud je pevná (frekvenčně nezávislá) spotřeba v aktivním stavu významná, vyšší takt sníží celkovou energii: nejlepší je výpočet provést co nejrychleji a co nejdéle spát. (Neplatí, pokud vyšší takt vyžaduje výrazně vyšší napětí nebo PLL s velkou režií.)

*Zdroj vzorců:* [Skripta, str. 189](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194) · [Prezentace 10, s. 42](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42)

### 5. Úskalí probouzení; ladění bez debuggeru

> **⚡ Rychlá odpověď**
>
> - **Úskalí:** po Stop běží HSI/MSI (špatný baud), nesmazané příznaky, přerušení těsně před `WFI`, SysTick stále budí, Standby = reset.
> - **Bez debuggeru:** drží hodiny a debug doménu aktivní, takže zkreslí spotřebu i chování.

**📝 Vysvětlení**

**Úskalí:**
- po Stop **běží HSI/MSI**, takže je nutné obnovit PLL a hodiny, jinak běží periferie na špatné frekvenci (UART baud),
- **nesmazané pending příznaky** (EXTI, RTC) způsobí okamžité opakované probuzení nebo procesor vůbec neusne,
- přerušení, které přijde **těsně před `WFI`** (race), se může ztratit nebo systém usne navždy. Řeší se maskováním a `WFI` s PRIMASK nebo `WFE`,
- SysTick tik systém neustále budí,
- latence probuzení může zmeškat událost, periferie po probuzení potřebují reinicializaci (Standby), stav pinů ve spánku (pull-upy, plovoucí piny),
- Standby = reset, takže je nutné rozlišit od běžného resetu (příznaky).

**Bez debuggeru:** připojený debugger (bity DBGMCU `DBG_STOP`, `DBG_STANDBY`) **drží hodiny a debug doménu aktivní** a mění chování spánku. Měřená spotřeba je pak výrazně vyšší, systém se chová jinak než v reálu a po Standby se spojení stejně přeruší. Low-power se proto ladí **měřením proudu, GPIO značkami a logováním** (RTT, UART po probuzení) s odpojenou sondou.

## 10.5 Návrhové vzory nízké spotřeby

*Zdroj:* [Skripta, str. 190](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195)


### 1. Vzor event-driven

> **⚡ Rychlá odpověď**
>
> Systém spí a budí ho jen **události**, ne polling. **ISR:** smazat příznak, převzít data, signalizovat. **Úloha:** zpracování, blokující operace a volba úsporného režimu.

**📝 Vysvětlení**

Systém **většinu času spí** a probouzí ho jen **události** (přerušení: timer, pin, příjem dat), ne polling. Po obsluze události se vrací do spánku. Hlavní smyčka nebo RTOS idle obsahuje jen „zpracuj frontu událostí, pak `WFI`“.

- **Do ISR patří:** minimum, tedy smazání příznaku, převzetí dat (do bufferu), zaznamenání události a **signalizace** (příznak, notifikace úlohy). Krátké a rychlé, aby se brzy znovu usnulo.
- **Do úlohy nebo hlavní smyčky patří:** **zpracování** (výpočty, komunikace, rozhodování), blokující operace, logika aplikace a volba úsporného režimu.

### 2. DMA offload a úskalí

> **⚡ Rychlá odpověď**
>
> DMA plní buffer bez jádra, které spí a budí se jen **jednou za blok** (HT/TC). **Úskalí:** koherence cache (invalidate/clean), sdílení bufferu mezi ISR a smyčkou, a ve Stop běžné DMA nefunguje.

**📝 Vysvětlení**

DMA přenáší vzorky (ADC, I2S, UART) do bufferu **bez účasti jádra**. Jádro může **spát (Sleep)** a probudí se jen jednou za **celý blok** (HT/TC), ne na každý vzorek. Při vysoké vzorkovací frekvenci tak spí většinu času a počet probuzení klesne o řády.

**Úskalí:**
- **koherence cache** (M7): DMA zapisuje do paměti mimo cache, takže před čtením bufferu je nutné provést **invalidate** (nebo použít necacheovanou oblast) a před vysíláním clean,
- **sdílení bufferu mezi ISR a hlavní smyčkou:** dvojitý buffer (HT/TC), aby se nezpracovávala data, která DMA právě přepisuje. Indexy a příznaky jako `volatile` a atomické, zpracování musí stihnout dobu poloviny bufferu,
- **podpora DMA v hlubokém Stop:** ve Stop běžné DMA **nefunguje** (nejsou hodiny AHB), takže se buď použije **Sleep** (DMA běží), nebo periferie s autonomním režimem a LPDMA (u novějších STM32 U5/L5 autonomous mode). Případně je nutné vybrat režim, kde potřebné hodiny běží.

### 3. Power-gating

> **⚡ Rychlá odpověď**
>
> Fyzicky **odpojí napájení**, takže odstraní i svod a klidový proud externích obvodů; zastavení hodin ani sleep režim je neodstraní. Po zapnutí je nutné počkat na ustálení (ms), jinak je měření chybné, a tu energii započítat.

**📝 Vysvětlení**

**Power-gating** **fyzicky odpojí napájení** bloku (doménu na čipu, nebo externí senzor, rádio a periferii přes spínač nebo LDO s enable, napájení z GPIO). Odstraní tak **i statickou (svodovou) spotřebu** a klidový proud externích obvodů.

Software umí zastavit hodiny (clock gating) nebo dát zařízení do sleep módu, ale **svod a klidový proud zůstane** (desítky µA i v sleep režimu senzoru). Jen odpojení napájení je eliminuje.

**Čas stabilizace:** po zapnutí napájení potřebuje obvod čas na náběh napětí, start interního oscilátoru, kalibraci a první platné měření (startup time v datasheetu, ms). Měření před ustálením je chybné a čekání stojí energii, takže se musí započítat do energetického rozpočtu (start senzoru v cyklu). Při častém spínání může režie převážit úsporu.

### 4. Průměrný proud a životnost CR2032

> **⚡ Rychlá odpověď**
>
> 1. Náboj cyklu: $0{,}25 + 10{,}0 + 0{,}5 + 0{,}899 = 11{,}649$ mAs za 900 s.
> 2. $I_{avg} = 11{,}649/900 \approx$ **12,9 µA**.
> 3. Životnost $220~\text{mAh}/0{,}01294~\text{mA} \approx 17\,000$ h ≈ **1,9 roku**. Dominuje vzorkování (86 %).

**📝 Vysvětlení**

Náboj za jeden cyklus (900 s):
- start senzoru: $0{,}05 \cdot 5{,}0 = 0{,}25$ mAs
- vzorkování: $1{,}00 \cdot 10{,}0 = 10{,}0$ mAs
- zpracování: $0{,}10 \cdot 5{,}0 = 0{,}5$ mAs
- spánek: $898{,}85 \cdot 0{,}001 = 0{,}899$ mAs

Celkem $Q = 11{,}649$ mAs.

Průměrný proud: $I_{avg} = 11{,}649 / 900 \approx 0{,}01294~\text{mA} \approx$ **12,9 µA**.

Životnost: $t = 220~\text{mAh} / 0{,}01294~\text{mA} \approx 17\,000~\text{h} \approx 708$ dní $\approx$ **1,9 roku** (bez vlivu samovybíjení, teploty a poklesu kapacity při pulzní zátěži).

Dominuje **vzorkování** (86 % náboje), takže optimalizovat se musí aktivní fáze, ne spánek.

*Zdroj vzorců:* [Skripta, str. 191](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196); [Prezentace 10, s. 54](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=54) počítá jiný rozpočet se Standby a watchdogem (5,8 µA)

### 5. Energy harvesting a superkapacitor

> **⚡ Rychlá odpověď**
>
> Harvesting má smysl při **velmi nízkém průměrném odběru** (µW až mW) a tam, kde je výměna baterií drahá nebo nemožná. **Superkapacitor** sbírá malý nestálý výkon a dodá krátké proudové špičky.

**📝 Vysvětlení**

**Energy harvesting** (solární článek, piezo a vibrace, termoelektrický článek, RF) má smysl, když:
- zařízení má **velmi nízký průměrný odběr** (µW až mW) srovnatelný s dostupným výkonem zdroje,
- je nedostupné nebo je jich mnoho (výměna baterií je drahá nebo nemožná: senzory v budovách, na strojích, v terénu),
- požaduje se dlouhá životnost bez údržby.

**Superkapacitor** slouží jako **zásobník energie**. Harvester dodává malý a nestálý výkon, zatímco spotřeba je **pulzní** (mA při měření nebo vysílání rádia). Superkapacitor se pomalu nabíjí a pak dodá špičkový proud. Překlenuje výpadky zdroje (noc), má téměř neomezený počet cyklů (na rozdíl od akumulátoru) a malý vnitřní odpor. Aplikace pak pracuje podle stavu nabití (napětí na kondenzátoru).

## 10.6 Spolehlivost: supervize a watchdog

*Zdroj:* [Skripta, str. 192](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197)


### 1. Spolehlivost a nízká spotřeba

> **⚡ Rychlá odpověď**
>
> Úsporná zařízení běží roky **bez obsluhy** ze slabého napájení a přechody mezi režimy jsou zdrojem chyb. Musí se umět sama zotavit; zaseknutí v aktivním režimu navíc rychle vybije baterii.

**📝 Vysvětlení**

Úsporné systémy běží **z baterie, dlouho a bez obsluhy** (roky v terénu) a jejich napájení je slabé a proměnné: vybíjená baterie, harvesting, pulzní odběry způsobují poklesy napětí. Hluboké spánky, probouzení a změny hodin a napětí jsou navíc **složité přechody**, kde vzniká mnoho chyb (zaseknutí, neprobuzení, poškozená data při výpadku).

Zařízení musí **samo detekovat a zotavit se** (supervize napětí, watchdog, bezpečné ukládání). Chybný stav (zaseknutý v aktivním režimu) navíc baterii rychle vybije, takže spolehlivost a spotřeba jdou ruku v ruce.

### 2. BOR vs. PVD

> **⚡ Rychlá odpověď**
>
> - **BOR:** pod prahem drží MCU v **resetu**.
> - **PVD:** programovatelný práh, vyvolá **přerušení** (varování).
> - PVD je **nad** BOR, aby software stihl uložit data a přejít do bezpečného stavu.

**📝 Vysvětlení**

- **BOR (Brown-Out Reset):** hardwarově **drží MCU v resetu**, když napětí VDD klesne pod práh (pod minimální provozní napětí). Zabraňuje nedefinovanému chování (špatné čtení Flash, chybné instrukce, poškozený zápis).
- **PVD (Programmable Voltage Detector):** **programovatelný práh** a při překročení generuje **přerušení** (přes EXTI), ne reset. Je to včasné **varování**.

Práh PVD se volí **nad prahem BOR**, aby software dostal **varování dřív**, než napětí klesne na BOR. Je tak čas na bezpečné reakce: uložit data, přejít do bezpečného stavu, dokončit zápis.

### 3. Sekvence PVD → uložení → BOR reset

> **⚡ Rychlá odpověď**
>
> 1. **PVD** vyvolá přerušení.
> 2. Software uloží kritická data, uvede výstupy do bezpečného stavu a ukončí zápis.
> 3. **BOR** resetuje a drží MCU do obnovení napětí.
>
> Chrání integritu dat a bezpečnost řízených zařízení.

**📝 Vysvětlení**

1. Napětí klesá (vybitá baterie, odpojení) a **PVD** detekuje pokles pod svůj práh, takže vyvolá **přerušení**.
2. V obsluze software **rychle uloží kritická data** (stav, počítadla, konfiguraci do Flash, EEPROM nebo backup registrů), uvede akční členy do **bezpečného stavu**, dokončí nebo zastaví rozpracovaný zápis a vypne spotřebiče.
3. Napětí dál klesá pod práh **BOR**, který **resetuje** MCU a drží ho v resetu, dokud se napětí neobnoví.

Chrání **integritu dat** (žádný rozepsaný zápis do Flash, konzistentní stav), **bezpečnost řízených zařízení** a zabraňuje nedefinovanému běhu procesoru při nízkém napětí.

### 4. IWDG vs. WWDG

> **⚡ Rychlá odpověď**
>
> - **IWDG:** vlastní LSI, běží i ve Stop/Standby; odhalí zaseknutí a selhání hlavních hodin.
> - **WWDG:** takt z APB, ve Stop stojí; odhalí i **příliš brzké** obnovení (mimo okno), má přerušení před resetem.

**📝 Vysvětlení**

| | IWDG (nezávislý) | WWDG (okénkový) |
|---|---|---|
| Takt | vlastní **LSI** (~32 kHz), nezávislý na hlavních hodinách | z **APB** (systémové hodiny) |
| Ve spánku | **běží i ve Stop/Standby** (nelze zastavit, jen zmrazit v debug nebo podle option bytes), takže je nutné ho budit nebo zvolit periodu | **zastaví se** s hodinami APB (Stop) |
| Odhalí | **zaseknutí** programu, selhání hlavních hodin | zaseknutí **i příliš brzké** obnovení (refresh mimo okno), tedy chybný běh a předčasné nebo pozdní provedení, poruchy sekvence |
| Navíc | jednoduchý, maximální nezávislost | early wakeup přerušení před resetem (uložení diagnostiky) |

### 5. RCC_CSR a obsluha watchdogu z jednoho místa

> **⚡ Rychlá odpověď**
>
> **`RCC->CSR`** drží příznaky příčiny resetu (IWDG, WWDG, BOR, power-on, NRST, softwarový); po přečtení se mažou bitem `RMVF`. Obnova watchdogu z ISR časovače by fungovala, i když program visí; jedno místo má kontrolovat zdraví všech částí.

**📝 Vysvětlení**

Registr **`RCC->CSR`** obsahuje **příznaky příčiny resetu**: `IWDGRSTF` (IWDG), `WWDGRSTF` (WWDG), `BORRSTF` (brown-out), `PORRSTF` (power-on), `PINRSTF` (NRST pin), `SFTRSTF` (softwarový), `LPWRRSTF` (low-power). Po startu se přečtou (zalogují) a smažou bitem `RMVF`, aby byly platné pro příští reset.

Watchdog se obsluhuje **z jednoho místa** (např. supervizní úloha, která ověří, že všechny úlohy hlásí „žiju“, nebo konec hlavní smyčky). Obnovení v ISR timeru by watchdog obnovovalo, **i když hlavní program visí**, takže by nic neodhalil. Obnovení na víc místech také zakrývá zaseknutí částí kódu. Jedno místo s kontrolou zdraví všech částí je skutečná supervize.

## 10.7 RTOS v low-power

*Zdroj:* [Skripta, str. 193](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198)


### 1. Idle task jako místo pro uspání

> **⚡ Rychlá odpověď**
>
> Idle běží, jen když **žádná úloha není připravena**, takže se uspáním (`WFI`) nic nezdrží. Úlohy se proto musí **blokovat** (fronta, semafor, `vTaskDelay`), ne aktivně čekat.

**📝 Vysvětlení**

Plánovač spustí **idle task**, až když **žádná jiná úloha není připravena**, takže systém v tu chvíli nemá co dělat. Je to přirozené a bezpečné místo pro uspání: `WFI` v idle hooku nebo tickless idle. Žádná užitečná práce se nezdrží a probuzení přerušením vrátí řízení plánovači.

**Úlohy musí:** **blokovat se** (čekat na událost, frontu, semafor nebo notifikaci, `vTaskDelay`) místo **pollingu a aktivního čekání** (`while(!flag);`), jinak jsou stále Ready a idle nikdy nepoběží. Vhodně se volí periody a dlouhé úlohy se nesmějí točit naprázdno.

### 2. Tickless idle

> **⚡ Rychlá odpověď**
>
> **Problém:** SysTick budí procesor každou 1 ms, i když nic nečeká. **Řešení:** idle SysTick zastaví, nastaví LPTIM/RTC na nejbližší událost, uspí MCU a po probuzení dopočítá uplynulé tiky.

**📝 Vysvětlení**

**Problém:** periodický **SysTick** (např. 1 kHz) **budí procesor každou 1 ms**, i když nic nečeká. Systém nikdy nespí dlouho, nemůže jít do hlubokého režimu a spotřeba je vysoká.

**Řešení:** když idle zjistí, že nejbližší úloha se odblokuje až za $N$ tiků, **zastaví SysTick**, naprogramuje **low-power časovač** (LPTIM/RTC) na probuzení za $N$ tiků, uspí MCU (Stop) a po probuzení (časovačem nebo jiným přerušením) **dopočítá uplynulé tiky** a opraví tick count. Systém spí celou dobu nečinnosti v jednom kuse (`configUSE_TICKLESS_IDLE`).

### 3. `PreSleepProcessing` a `PostSleepProcessing`

> **⚡ Rychlá odpověď**
>
> - **Pre:** před uspáním vypne periferie, zvolí režim, nebo spánek zakáže.
> - **Post:** po probuzení obnoví hodiny (PLL), periferie a piny.
> - Nutné proto, že obecný port FreeRTOS nezná konkrétní hardware a aplikaci.

**📝 Vysvětlení**

Jsou to makra a hooky FreeRTOS volané těsně **před uspáním** a **po probuzení** v tickless idle (`configPRE_SLEEP_PROCESSING`, `configPOST_SLEEP_PROCESSING`).
- **Pre:** připraví hardware na hluboký spánek: vypne nepotřebné periferie a hodiny, nastaví piny do úsporného stavu, zvolí režim (Stop místo Sleep, nastaví SLEEPDEEP) nebo spánek zakáže (nastaví čas na 0), pokud nějaká periferie právě pracuje.
- **Post:** po probuzení **obnoví** hodiny (PLL, ve Stop se ztratí), periferie a stav pinů.

Jsou nutné, protože obecný port FreeRTOS **nezná konkrétní hardware a aplikaci**: jaký režim je bezpečný, co se musí vypnout a co obnovit. Bez nich by MCU spal mělce (Sleep), nebo by se po probuzení rozbilo časování periferií.

### 4. Direct-to-task notification pro low-power

> **⚡ Rychlá odpověď**
>
> Notifikace je **přímo v TCB** úlohy, nepotřebuje samostatný objekt a je asi o 45 % rychlejší než binární semafor. Každé probuzení je tak kratší a systém dřív usne.

**📝 Vysvětlení**

Notifikace je **přímo v TCB** cílové úlohy, takže nepotřebuje samostatný objekt (semafor nebo frontu s datovou strukturou a seznamy čekajících). Je **výrazně rychlejší** (asi o 45 % rychlejší než binární semafor) a zabírá méně RAM.

Pro low-power je důležité, že **každé probuzení je kratší**: ISR → notify → úloha proběhne s méně instrukcemi, systém dřív usne a ušetří se energie na každou událost. Při častých událostech se to sečte.

### 5. ISR → notify → task bez tick-based probouzení

> **⚡ Rychlá odpověď**
>
> Úloha se zablokuje na notifikaci bez timeoutu (`ulTaskNotifyTake(pdTRUE, portMAX_DELAY)`) a budí ji **jen ISR** při skutečné události. Periodická kontrola příznaku odpadá, takže tickless idle může spát libovolně dlouho.

**📝 Vysvětlení**

Místo toho, aby úloha **periodicky kontrolovala** (`vTaskDelay(10)` a kontrola příznaku, což každých 10 ms probudí systém, i když se nic nestalo), se úloha **zablokuje** na notifikaci bez timeoutu (`ulTaskNotifyTake(pdTRUE, portMAX_DELAY)`). Probudí ji **jen ISR**, když událost skutečně nastane (`vTaskNotifyGiveFromISR`).

Mezi událostmi nejsou žádné aktivní timeouty, takže tickless idle může spát **neomezeně dlouho** až do skutečné události, bez zbytečných probuzení tikem.
