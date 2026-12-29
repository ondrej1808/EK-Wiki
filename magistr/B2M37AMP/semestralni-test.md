# B2M37AMP – Vypracované otázky ze semestrálního testu (2026)

Otázky jsou ze semestrálního testu 2026. Odpovědi jsou zpracované podle skript, slidů a dokumentace STM32F401RE, zdroj je u každého tvrzení. *[výběr a formulace odpovědí jsou vlastní]*

---

## Varianta B, 1. (1 b) Jakými způsoby lze zrychlit vykonávání instrukcí?

Vykonávání instrukcí v procesoru lze zrychlit na úrovni mikroarchitektury, paměťového subsystému i instrukční sady:

- **Zřetězení (pipelining):** Rozdělení zpracování instrukce do několika fází (*Fetch, Decode, Execute, Memory, Write Back*), které běží překrytě. Latence jedné instrukce zůstává stejná, ale v ustáleném stavu roste propustnost až k 1 instrukci za takt (Cortex-M4 má 3 stupně, Cortex-M7 6 stupňů) [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12).
- **Forwarding (přeposílání):** Řešení datových hazardů – výsledek z fáze EX se přepošle rovnou na vstup další instrukce bez čekání na zápis do registru (WB), čímž odpadají zbytečné čekací cykly (*stally*) [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141).
- **Predikce větvení a spekulativní vykonávání:** Procesor staticky nebo dynamicky predikuje výsledek skoku a spekulativně přednačítá instrukce. U ARM se pro krátké podmínky používá i **podmíněné vykonávání instrukcí** (bez skoku) [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142).
- **Cache a přednačítání (prefetch):** Vyrovnávací paměti L1/L2/L3 (případně oddělená I-cache a D-cache – harvardská architektura) překonávají *memory wall* a snižují počet *wait states* [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141).
- **Superskalární architektura:** Více paralelních výpočetních jednotek (ALU, FPU, LSU) umožňuje vydat více nezávislých instrukcí za takt (využití ILP) [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141).
- **Out-of-order execution a přejmenování registrů:** Spouštění instrukcí podle dostupnosti operandů (sestavení zpět přes *reorder buffer*); přejmenování registrů odstraňuje falešné závislosti [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18).
- **Specializované instrukce a akcelerátory:** **SIMD** (jedna instrukce nad více daty), **DSP/MAC** (násobení s akumulací v jednom taktu), hardwarová **FPU** [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206).
- **Obvodový (hardwired) řadič a vyšší takt:** Pevná kombinační logika místo pomalejšího mikroprogramu v ROM (typické pro RISC) a zkrácení kritické cesty [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12), [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 2. (1 b) Popište formát čísel $Q_{m.n}$. Jaká čísla můžeme vyjádřit formátem Q8.2?

**Formát $Q_{m.n}$** reprezentuje reálné číslo s **pevnou řádovou čárkou** (*fixed-point*) jako celé číslo $X$ (typicky ve dvojkovém doplňku) s pevně danou pozicí pomyslné binární řádové čárky [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16):
- $m$ bitů celé části (včetně znaménkového bitu dle konvence skript a ARM), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16)
- $n$ bitů zlomkové části [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16).

Skutečná hodnota čísla je $x = X / 2^n = X \cdot 2^{-n}$ a aritmetika probíhá v celočíselné ALU [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16); krok je $\Delta = 2^{-n}$. Při násobení $Q_n \times Q_n$ vzniká $Q_{2n}$, posun zpět je o $n$ bitů [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17) se zaokrouhlením $+2^{n-1}$ a proti přetečení (*wrap-around*) se používá **saturace** [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206).

**Čísla vyjádřitelná formátem Q8.2** (celkem $m + n = 10$ bitů ve dvojkovém doplňku):
- $m$ = 8: bitů celé části včetně znaménka
- $n$ = 2: bitů za desetinnou čárkou

**Krok (rozlišení):**

$$\Delta = 2^{-n} = 2^{-2} = 0{,}25$$

**Nejmenší číslo:**

$$x_{min} = -2^{m-1} = -2^7 = -128$$

**Největší číslo** je o jeden krok menší než $2^{m-1}$:

$$x_{max} = 2^{m-1} - 2^{-n} = 128 - 0{,}25 = 127{,}75$$

**Výsledek: −128 až 127,75 po 0,25**, celkem $2^{10} = 1024$ hodnot *[vlastní výpočet podle* [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16)*]*.

> [!note] Poznámka k alternativní konvenci
> Pokud by se znaménkový bit nepočítal do $m$ ($1 + 8 + 2 = 11$ bitů), rozsah by byl $[-256,\; 255{,}75]$ s krokem $0{,}25$; pro bezznaménkové `UQ8.2` ($10$ bitů) pak $[0,\; 255{,}75]$ *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16), [[12, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=17)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 3. (1 b) Z jakých hardware bloků či součástí se skládá jeden GPIO pin?

- **Ochranné diody (ESD)** proti $V_{\text{DD}}$ a $V_{\text{SS}}$ (svádějí přepětí) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20).
- **Interní pull-up / pull-down rezistory** (`PUPDR`, desítky $\text{k}\Omega$) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[23, s. 92]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=92).
- **Výstupní budič (PMOS + NMOS)** a řízení výstupu – `OTYPER` volí *push-pull* nebo *open-drain*, `OSPEEDR` rychlost přeběhu [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22).
- **Výstupní registry a multiplexor** – `ODR`, atomický `BSRR` a multiplexor přepínající mezi `ODR` a alternativní funkcí (`AF`) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26).
- **Vstupní cesta** – **Schmittův klopný obvod**, **dvoustupňový synchronizér** (proti metastabilitě), registr `IDR` a odbočka pro vstup `AF` [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=25).
- **Analogová cesta** – přímé propojení pinu na `ADC`/`DAC` mimo digitální budiče (`MODER = 11`) [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=21), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=25), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 92]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=92)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 4. (1 b) Jaká omezení jsou spojena s periferií EXTI na MCU STM32F4?

- **Sdílení linek EXTI0–EXTI15 mezi porty:** Multiplexor `SYSCFG_EXTICR` vybere pro linku $n$ **vždy jen jeden port** – nelze současně mít EXTI např. z `PA0` i `PB0` [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41).
- **Sdílené vektory v NVIC:** Jen `EXTI0`–`EXTI4` mají vlastní vektor. Linky **5–9** sdílejí `EXTI9_5_IRQn` a **10–15** sdílejí `EXTI15_10_IRQn` [[22, s. 204]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=204). V ISR se proto kontroluje `EXTI->PR` a příznak se maže zápisem `1` [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211).
- **Pouze hranová detekce** (`RTSR`/`FTSR`), nepodporuje úrovňové spouštění [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41).
- **Nutnost hodin pro `SYSCFG`** v `RCC->APB2ENR` [[22, s. 122]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=122).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 122]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=122), [[22, s. 204]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=204), [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 5. (1 b) Popište signály rozhraní $\text{I}^2\text{C}$.

Synchronní, poloduplexní, 2vodičová on-board sběrnice (+ `GND`) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20):
- **`SDA` (Serial Data):** Obousměrný datový vodič (7/10bitové adresy, R/W, data, `ACK`/`NACK`, `START`/`STOP`) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).
- **`SCL` (Serial Clock):** Hodinový vodič generovaný masterem (slave jej může podržet v nule – *clock stretching*) [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).

Oba vodiče jsou **open-drain** s externími **pull-up rezistory** $\rightarrow$ **wired-AND** (log. `0` dominantní, log. `1` recesivní) $\rightarrow$ **arbitráž více masterů** a **clock stretching** [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 6. (1 b) Co je systém DMA a k čemu jej lze využít?

**DMA** (*Direct Memory Access*) je samostatný **sběrnicový master**, který podle **deskriptoru** **autonomně přesouvá bloky dat bez účasti CPU** [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[6, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=24).
- **P2M:** vzorkování ADC, příjem UART/SPI/$\text{I}^2\text{C}$/$\text{I}^2\text{S}$ [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[6, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=23).
- **M2P:** generování signálu z LUT do DAC/PWM, odesílání po UART/SPI [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[6, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=23).
- **M2M:** kopírování bloků paměti bez CPU (STM32F4 jen `DMA2`) [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[6, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=32).
- **Cirkulární režim + HT/TC:** dvojitý buffer (*ping-pong*), CPU vyrušeno jen 1× na blok [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118), [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 102]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107), [[1, s. 103]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=108), [[1, s. 105]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=110), [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 111]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=116), [[1, s. 113]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=118)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=23), [[6, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=24), [[6, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=27), [[6, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=32)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 7. (1 b) Co limituje maximální frekvenci vzorkování ADC?

1. **Celková doba konverze** $T_{\text{conv}} = (N_{\text{SMP}} + N_{\text{bit}}) / f_{\text{ADCCLK}}$ [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222), [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49): doba nabíjení S/H kondenzátoru, daná impedancí zdroje $R_{\text{AIN}}$ [[23, s. 107]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=107), [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57), a doba SAR aproximace, lineární s počtem bitů $n$ [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48).
2. **Maximální takt $f_{\text{ADCCLK}}$:** 36 MHz na STM32F401 [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106), tedy nejvýš 2,4 Msps [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49).
3. **Počet kanálů ve *scan* režimu**, protože se převádějí postupně [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115), a **rychlost odběru dat** (CPU nebo DMA) [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106), [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=106), [[1, s. 109]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114), [[1, s. 110]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=15), [[6, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48), [[6, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [[6, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 222]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=222)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 106]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=106), [[23, s. 107]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=107)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta B, 8. (3 b) Zapojení LED a tlačítka, PWM 1 kHz / 25 % při 16 MHz a pseudokód

**Krok 1: kolik taktů má perioda** [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47)

$$(PSC+1)(ARR+1) = \frac{f_{TIM}}{f_{PWM}}$$

- $f_{TIM}$ = 16 MHz: takt časovače
- $f_{PWM}$ = 1 kHz: frekvence PWM

$$\frac{16\,000\,000}{1000} = 16\,000$$

**Krok 2: rozdělení na PSC a ARR**

Zvolím krok čítače 1 µs, tedy dělení 16. Zbude 1000 kroků na periodu:

$$16\,000 = 16 \cdot 1000$$

**Výsledek: PSC = 15, ARR = 999** *[vlastní výpočet]*.

**Krok 3: střída 25 %** [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52)

$$CCR = D \cdot (ARR+1) = 0{,}25 \cdot 1000 = 250$$

**Výsledek: CCR = 250** *[vlastní výpočet]*.

- `SW_Push` mezi `PC0` (vstup + pull-up [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47)) a `GND`; anody LED přes samostatné předřadné rezistory ($330\,\Omega$) na `PC6` (`TIM3_CH1`, AF2 [[23, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=47)), katody na `GND` *[zapojení a hodnota odporu jsou vlastní návrh]*.

```c
// 0 = LED zhasnuta, 1 = PWM 25 %
static uint8_t pwm_enabled = 0;

void tim_init(void) {
    RCC_ENABLE_CLOCK(GPIOC);
    RCC_ENABLE_CLOCK(TIM3);
    GPIO_SET_MODE(GPIOC, PIN0, MODE_INPUT);
    GPIO_SET_PULL(GPIOC, PIN0, PULL_UP);
    GPIO_SET_MODE(GPIOC, PIN6, MODE_AF);
    GPIO_SET_OTYPE(GPIOC, PIN6,
                   OTYPE_PUSHPULL);
    GPIO_SET_AF(GPIOC, PIN6, AF2_TIM3_CH1);

    TIM3->CR1  = 0;
    TIM3->PSC  = 15;
    TIM3->ARR  = 999;
    TIM3->CCR1 = 250;
    TIM3->CNT  = 0;
    TIM3->CCMR1 = PWM_MODE_1 | OC1PE_ENABLE;
    TIM3->CR1  |= ARPE_ENABLE;
    TIM3->CCER &= ~CC1E_ENABLE;
    TIM3->EGR   = UG_UPDATE;
    pwm_enabled = 0;
}

void btn_handler(void) {
    if (pwm_enabled == 0) {
        TIM3->CNT   = 0;
        TIM3->CCR1  = 250;
        TIM3->CCER |= CC1E_ENABLE;
        TIM3->CR1  |= CEN_ENABLE;
        pwm_enabled = 1;
    } else {
        TIM3->CR1  &= ~CEN_ENABLE;
        TIM3->CCER &= ~CC1E_ENABLE;
        pwm_enabled = 0;
    }
}
```

Pořadí nastavení (alternativní funkce pinu, `PSC`, `ARR`, `CCR`, režim PWM 1, povolení kanálu, spuštění) odpovídá příkladu ve skriptech [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54); přepínání tlačítkem je *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=58)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52), [[3, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 47]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=47)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta A, 1. CPU registry (ARM Cortex-M4)

| Registr | Skupina | Funkce a role (včetně AAPCS) |
|---|---|---|
| `R0`–`R3` | Obecné (caller-saved) | Argumenty funkcí, návratová hodnota (`R0`). |
| `R4`–`R11` | Obecné (callee-saved) | Lokální proměnné; volaná funkce je musí zachovat. |
| `R12` | `IP` (scratch) | Pomocný pracovní registr (caller-saved). |
| `R13` | `SP` (Stack Pointer) | Ukazatel vrcholu zásobníku; banked: `MSP` (jádro/ISR) a `PSP` (vlákna). |
| `R14` | `LR` (Link Register) | Návratová adresa z `BL`; v ISR speciální kód `EXC_RETURN`. |
| `R15` | `PC` (Program Counter) | Adresa aktuálně prováděné instrukce. |
| `xPSR` | Stavový registr | `APSR` (N, Z, C, V, Q), `IPSR` (číslo výjimky), `EPSR` (bit T – Thumb). |
| `PRIMASK` | Maska přerušení | Zakáže všechna maskovatelná přerušení (kromě NMI/HardFault). |
| `BASEPRI` | Prioritní maska | Zakáže přerušení se stejnou nebo nižší prioritou než práh. |
| `FAULTMASK` | Maska chyb | Zakáže i HardFault (kromě NMI). |
| `CONTROL` | Řídicí registr | Volba zásobníku (`SPSEL`: MSP/PSP) a úrovně oprávnění. |

Obecné registry, `SP`, `LR`, `PC`, `xPSR` a maskovací registry podle [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57), přesné meze `PRIMASK`, `FAULTMASK` a `BASEPRI` podle [[27, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=21), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=21), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta A, 2. Převod čísla 162 do hexadecimální soustavy

Dělím šestnácti. Každý zbytek je jedna hexadecimální číslice, první zbytek je ta nejnižší:

- $162 : 16 = 10$, zbytek $2$ → číslice **2**
- $10 : 16 = 0$, zbytek $10$ → číslice **A**

Zbytky přečtu odspodu:

$$162_{10} = \texttt{0xA2}$$

Každá hexadecimální číslice jsou 4 bity: A = 1010, 2 = 0010, tedy `0b1010_0010`.

**Zkouška:** $10 \cdot 16 + 2 = 162$ *[vlastní výpočet, převody soustav jsou mimo podklady předmětu]*.

---

## Varianta A, 4. Přerušovací systém a NVIC na ARM Cortex-M

- **Hardwarový stacking (~12 cyklů):** Uložení 8 registrů (`R0`–`R3`, `R12`, `LR`, `PC`, `xPSR`), přepnutí *Thread* $\rightarrow$ *Handler mode* (`MSP`), `EXC_RETURN` v `LR`, skok dle vektorové tabulky (`SCB->VTOR`) [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[3, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35).
- **NVIC:** Nižší číslo = vyšší priorita (4 horní bity = 16 úrovní), dělení na preempční a sub-prioritu [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37); optimalizace **tail-chaining** (~6 cyklů) a **late-arrival** [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=39).
- **Psaní ISR:** Krátká, smazat příznak v periferii, sdílené proměnné `volatile`, kritická sekce (`PRIMASK`/`BASEPRI`) [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=50), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37), [[3, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=39), [[3, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=44)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta A, 5. Vodiče (dráty) rozhraní UART

- **Minimálně 3 vodiče:** `TX` (`TxD`), `RX` (`RxD`) – zapojené **kříženě** – a společná zem `GND` [[22, s. 544]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=544).
- **Volitelné (HW řízení toku):** `RTS` a `CTS` (kříženě) [[22, s. 508]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=508), [[22, s. 544]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=544).

**Zdroje k otázce**

- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 508]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=508), [[22, s. 544]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=544)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta A, 7. Generování analogového signálu bez DAC

1. **PWM + dolní propust (RC filtr):** $U_{\text{out}} = D \cdot V_{\text{DD}}$ ($f_c \ll f_{\text{PWM}}$) [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57).
2. **Externí odporová síť R-2R** (nebo binárně vážený žebřík) na $N$ GPIO pinech [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112).
3. **PDM / Sigma-Delta modulace + RC filtr** *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 106]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111), [[1, s. 107]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=112)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## Varianta A, 8. Bargraf se 3 LED a potenciometrem (bitový posun, `ADC_READ`)

- Potenciometr mezi $V_{\text{DD}}$ (3,3 V) a `GND`, běžec na `PA0` (analog); 3 LED přes $330\,\Omega$ na `PC0`–`PC2`, katody na `GND` *[vlastní úvaha]*.
- `level = adc >> 10;` $\in \{0,1,2,3\}$, `mask = (1u << level) - 1u;` $\in \{\texttt{0b000},\texttt{0b001},\texttt{0b011},\texttt{0b111}\}$ *[vlastní odvození pro 12bitový ADC* [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221)*]*.

```c
volatile uint8_t tick_flag = 0;

void tim_handler(void) {
    TIM_CLEAR_FLAG();
    tick_flag = 1;
}

int main(void) {
    RCC_ENABLE_CLOCK(GPIOA);
    RCC_ENABLE_CLOCK(GPIOC);
    GPIO_SET_MODE(GPIOA, PIN0, MODE_ANALOG);
    GPIO_SET_MODE(GPIOC, PIN0, MODE_OUTPUT);
    GPIO_SET_MODE(GPIOC, PIN1, MODE_OUTPUT);
    GPIO_SET_MODE(GPIOC, PIN2, MODE_OUTPUT);
    ADC_INIT(); TIM_INIT_PERIODIC(20);
    while (1) {
        if (tick_flag) {
            tick_flag = 0;
            uint8_t  level = ADC_READ() >> 10;
            uint32_t mask = (1u << level) - 1u;
            uint32_t zhas = ~mask & 0x07u;
            GPIOC->BSRR = (zhas << 16)
                        | (mask & 0x07u);
        }
    }
}
```

Zápis masky do `BSRR` nastaví a vynuluje LED jedinou atomickou operací [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26), převod ADC spouští program po příznaku od časovače *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=26)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
