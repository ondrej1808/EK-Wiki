# Otázky k zamyšlení ze cvičení (cw)

Všech 22 otázek, které jsou na stránkách cvičení předmětu `amp_mam` na cw.fel. Test u zkoušky čerpá z přednášek **i cvičení**.

> [!warning] Odpovědi jsou vlastní
>
> Otázky jsou od vyučujících (místy zkrácené), odpovědi na cw zveřejněné nejsou. Cvičení 6, 7 a 9 mají tento oddíl prázdný *[ověřeno na stránkách cvičení 26. 12. 2026, výběr a formulace odpovědí jsou vlastní]*.

## Cvičení 1 – Úvod do ARM

*Otázky 1 až 3 jsou ze stránky* [[29]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/01)*.*

### 1. Jaké výhody má bit-banding?

> **⚡ Rychlá odpověď**
>
> Každý bit má vlastní 32bitovou adresu (alias). Změna jednoho bitu je tedy **jeden zápis**: bez masek, kratší kód a hlavně **atomicky** (přerušení se nevklíní mezi čtení a zápis) [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[5, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=38). $alias = base_{alias} + 32\cdot byte + 4\cdot bit$ [[2, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62).

### 2. Jaké výhody to jsou konkrétně pro SRAM a periferie?

> **⚡ Rychlá odpověď**
>
> - **SRAM:** příznaky sdílené mezi `main` a ISR bez zakazování přerušení; 1 bit místo celého bajtu na proměnnou typu ano/ne [[5, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=38).
> - **Periferie:** nastavení jednoho bitu registru (např. `ODR`, `CR1`) bez rizika, že přepíšu ostatní [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62).

**📝 Vysvětlení**

**Pozor:** sběrnice uvnitř stále udělá čtení–úprava–zápis celého slova [[27, s. 29]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=29). U registrů s příznaky mazanými zápisem 1 (`EXTI->PR`) [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211) se tak mohou smazat i cizí příznaky, tam bit-banding nepoužívej *[vlastní úvaha]*.

### 3. Proč musí být v programu nekonečná smyčka? Co by se stalo, kdyby program opustil `main`?

> **⚡ Rychlá odpověď**
>
> Bez operačního systému se není kam vrátit. Po návratu pokračuje startovací kód: podle jeho podoby zůstane ve smyčce, nebo procesor vykonává náhodný obsah paměti a skončí v **HardFault**. Přerušení mohou běžet dál, hlavní program už ne *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=38)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 211]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=211)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 29]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=29)
- [29] *Cvičení 1. Úvod do předmětu a ARM* (CourseWare): [[29]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/01)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 2 – GPIO

*Otázka 4 je ze stránky* [[30]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/02)*.*

### 4. Jak rychle se musí přepínat mezi číslicemi displeje, aby zdánlivě neblikal?

> **⚡ Rychlá odpověď**
>
> Celý displej aspoň **50–60krát za sekundu** (lépe 100krát), tedy na číslici $t = \dfrac{1}{n f}$: pro 4 číslice a 50 Hz **5 ms** *[mimo podklady předmětu]*.

**📝 Vysvětlení**

Celý displej se musí obnovit aspoň **50–60krát za sekundu**, lépe 100krát. Při $n$ číslicích přepínám $n$krát rychleji: $t = \dfrac{1}{n f}$. Pro 4 číslice a 50 Hz je to **5 ms** na číslici, pro 100 Hz **2,5 ms**. Moc rychle také ne: roste zátěž CPU a číslice prosvítají do sousedních. Jas klesne na $1/n$ *[vlastní úvaha]*.

**Proč nestačí 24 Hz jako u filmu?** Film má 24 různých **obrázků** za sekundu, to stačí na plynulý pohyb. Clona promítačky ale každý obrázek ukáže dvakrát až třikrát, takže plátno **bliká** 48–72krát za sekundu. U displeje rozhoduje právě blikání: číslice mezi záblesky úplně zhasne, protože LED nemá dosvit. Při 24 Hz by to bylo vidět *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [30] *Cvičení 2. GPIO a přerušení* (CourseWare): [[30]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/02)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 3 – Časovač

*Otázky 5 až 10 jsou ze stránky* [[31]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/03)*.*

### 5. Jaký vliv mají PSC a ARR na rozlišení časovače?

> **⚡ Rychlá odpověď**
>
> - **PSC** určuje délku tiku, tedy časové rozlišení: $t_{tik} = (PSC+1)/f_{TIM}$ [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47).
> - **ARR** určuje periodu a počet kroků střídy: $ARR+1$ [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57).
> - Pro nejjemnější PWM volím PSC co nejmenší a ARR co největší *[vlastní úvaha]*.

**📝 Vysvětlení**

- **PSC** určuje délku jednoho tiku, tedy **časové rozlišení**: $t_{tik} = (PSC+1)/f_{TIM}$ [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47).
- **ARR** určuje periodu a **počet kroků střídy PWM**: $ARR+1$ [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52).

Pro stejnou frekvenci volím PSC **co nejmenší** a ARR co největší. Příklad 1 kHz při 16 MHz: PSC = 0, ARR = 15 999 dá 16 000 kroků (asi 14 bitů); PSC = 15, ARR = 999 jen 1 000 kroků (asi 10 bitů) *[vlastní výpočet podle* [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55)*]*. Mezí je šířka čítače: 16 bitů, TIM2 a TIM5 mají 32 [[22, s. 316]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=316).

### 6. Proč jsou na alternativní funkci dva registry, `AFRL` a `AFRH`?

> **⚡ Rychlá odpověď**
>
> Funkcí je 16 (AF0–AF15), tedy **4 bity na pin**. Port má 16 pinů: $16\cdot 4 = 64$ bitů, což se do jednoho 32bitového registru nevejde. `AFRL` (`AFR[0]`) patří pinům 0–7, `AFRH` (`AFR[1]`) pinům 8–15 [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=27).

### 7. Jaké výhody má `enum` místo číselných literálů?

> **⚡ Rychlá odpověď**
>
> Čitelnost (`STAV_CEKA` místo `2`), hodnoty na jednom místě a automaticky číslované, debugger ukazuje jména a překladač upozorní na **chybějící větev** ve `switch` (`-Wswitch`) *[mimo podklady předmětu]*. Skripta doporučují `enum` nebo `const` místo konstant `#define`, protože má typovou kontrolu [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67).

### 8. Proč je důležité `volatile`?

> **⚡ Rychlá odpověď**
>
> Říká překladači, že se hodnota může změnit mimo viditelný kód (periferie, ISR, DMA), proto ji musí **při každém použití znovu číst a zapsat**. Bez něj může `while(!flag);` zůstat navždy na hodnotě v registru [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=54).
>
> **Nezaručuje** atomicitu (`x++` jsou tři kroky) ani pořadí vůči ostatním pamětem [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74).

### 9. Jak vylepšit kódování písmen do Morseovy abecedy?

> **⚡ Rychlá odpověď**
>
> Uložit znak do **jednoho bajtu**: tečka 0, čárka 1 a před ně **úvodní jednička**, která označí začátek, a tím i délku. Např. A (`.-`) = `0b101` *[vlastní úvaha]*.

**📝 Vysvětlení**

Místo řetězců `".-"` uložit znak do **jednoho bajtu**: tečka 0, čárka 1 a před ně **úvodní jednička**, která označí začátek (a tím délku). Např. A (`.-`) = `0b101`, E = `0b10`, T = `0b11`. Tabulka se indexuje `znak - 'A'`. Dekódování: začni s 1, za každý symbol posuň vlevo a přidej bit; výsledek je zároveň pozice v **binárním stromu** *[vlastní úvaha]*.

### 10. Jak zbavit hlavičku ovladače GPIO závislosti na `stm32f4xx.h`?

> **⚡ Rychlá odpověď**
>
> V hlavičce zavést **vlastní typ** (`enum port_t`) a na periferii ho převést až v `.c` souboru tabulkou ukazatelů. Aplikace pak nezná konkrétní MCU [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79).

**📝 Vysvětlení**

V hlavičce zavést **vlastní typ** (`typedef enum { PORT_A, PORT_B, … } port_t;`) a teprve v `.c` souboru ho převést na periferii: tabulkou `static GPIO_TypeDef * const P[] = {GPIOA, GPIOB, …}` nebo výpočtem $\text{GPIOA\_BASE} + \text{0x400}\cdot port$. Aplikace pak nezná konkrétní MCU, ovladač jde vyměnit a při testech na PC nahradit (mock) *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=27), [[3, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47), [[3, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=54)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 316]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=316)
- [31] *Cvičení 3. Časovač* (CourseWare): [[31]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/03)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 4 – Komunikace

*Otázky 11 až 14 jsou ze stránky* [[32]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/04)*.*

### 11. Jaký je rozdíl mezi bity `TXE` a `TC` v `USARTx->SR`?

> **⚡ Rychlá odpověď**
>
> - **TXE:** datový registr je prázdný, můžu zapsat další bajt [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549).
> - **TC:** odešel i poslední rámec včetně stop bitu; čeká se na něj před přepnutím RS-485, vypnutím USART nebo uspáním [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).

**📝 Vysvětlení**

- **TXE:** datový registr je prázdný (bajt přešel do posuvného registru), **můžu zapsat další**. Předchozí se ale ještě vysílá [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549).
- **TC:** odešel i poslední rámec **včetně stop bitu**, linka je v klidu [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549).

TC se čeká před přepnutím směru RS-485, vypnutím USART nebo uspáním. Při záměně za TXE se uřízne poslední bajt [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46).

### 12. O kolik se smí lišit rychlosti vysílače a přijímače UART a z čeho to plyne?

> **⚡ Rychlá odpověď**
>
> Teoreticky **5,3 %** celkem ($0{,}5/9{,}5$) *[vlastní výpočet]*, v praxi asi **±2 % na každou stranu** [[7, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43). Přijímač se synchronizuje jen na start bit [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) a chyba se sčítá až do stop bitu, kde musí být menší než půl bitu.

**📝 Vysvětlení**

Přijímač se synchronizuje jen na **hranu start bitu** a vzorkuje uprostřed symbolu [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40). Chyba se pak sčítá celý rámec. Hledám největší rozdíl rychlostí, při kterém se ještě trefí do stop bitu:

$$\delta_{max} = \frac{0{,}5}{9{,}5}$$

- 0,5 bitu: dovolený posun, vzorek je uprostřed bitu
- 9,5 bitu: vzdálenost od hrany start bitu do středu stop bitu (start + 8 dat + půl stopu)

$$\delta_{max} = 0{,}053 = 5{,}3\ \%$$

**Výsledek: 5,3 % celkem teoreticky** *[vlastní výpočet]*. Část spotřebuje nejistota vzorkování (1/16 bitu), proto se v praxi počítá asi **±2 % na každou stranu** [[7, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43). Delší rámec = menší tolerance.

### 13. Co limituje rychlost I²C?

> **⚡ Rychlá odpověď**
>
> **Náběžná hrana:** do 1 táhne vodič jen pull-up, který nabíjí kapacitu sběrnice, $t_r = 0{,}8473\,R_P C_b$ [[28, s. 50]](https://www.nxp.com/docs/en/user-guide/UM10204.pdf#page=50), ve slidu zaokrouhleno na 0,85 [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27). Menší $R_P$ omezuje proud 3 mA [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27); dále brzdí clock stretching a potvrzování [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).

**📝 Vysvětlení**

**Náběžná hrana.** Výstupy jsou s otevřeným kolektorem, do 1 táhne vodič jen pull-up [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), který nabíjí kapacitu sběrnice [[28, s. 50]](https://www.nxp.com/docs/en/user-guide/UM10204.pdf#page=50), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27):

$$t_r = 0{,}8473 \cdot R_P \cdot C_b$$

- $t_r$: doba náběhu z 30 na 70 % (s)
- $R_P$ = 4,7 kΩ: pull-up
- $C_b$ = 100 pF: kapacita vodičů a vstupů

$$t_r = 0{,}8473 \cdot 4700\ \Omega \cdot 100\ \text{pF} = 398\ \text{ns}$$

**Výsledek: 398 ns** *[vlastní výpočet]*. Na 100 kHz (max. 1000 ns) stačí, na 400 kHz (max. 300 ns) ne [[28, s. 44]](https://www.nxp.com/docs/en/user-guide/UM10204.pdf#page=44).

Menší $R_P$ hranu zrychlí, ale omezuje ho proud 3 mA [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27). Dále brzdí **clock stretching** a potvrzování [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20).

### 14. Jakou hodnotu mají vymazané buňky EEPROM?

> **⚡ Rychlá odpověď**
>
> Samé jedničky, bajt **`0xFF`** [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6) (stejně jako Flash [[22, s. 51]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=51)). Hodí se to k rozpoznání neinicializované paměti *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20), [[7, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=27), [[7, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40), [[7, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43), [[7, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=46)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 51]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=51), [[22, s. 549]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=549)
- [24] ONSEMI. *CAT24C256*: [[24, s. 6]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=6)
- [28] NXP SEMICONDUCTORS. *UM10204*: [[28, s. 44]](https://www.nxp.com/docs/en/user-guide/UM10204.pdf#page=44), [[28, s. 50]](https://www.nxp.com/docs/en/user-guide/UM10204.pdf#page=50)
- [32] *Cvičení 4. Komunikace mezi čipy* (CourseWare): [[32]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/04)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 5 – ADC

*Otázka 15 je ze stránky* [[33]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/05)*.*

### 15. K čemu je zarovnání dat ADC a co se stane při změně rozlišení, když jsou data vlevo?

> **⚡ Rychlá odpověď**
>
> - **Vpravo:** registr je přímo číslo převodu; se změnou rozlišení se mění plný rozsah i přepočet [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221).
> - **Vlevo:** nejvyšší bit je vždy na bitu 15; při nižším rozlišení jen ubudou spodní bity a **měřítko zůstane stejné** [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221).

**📝 Vysvětlení**

- **Vpravo:** registr obsahuje přímo číslo převodu. Plný rozsah se s rozlišením mění (4095 → 1023 → 255), musí se změnit i přepočet na napětí [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221).
- **Vlevo:** nejvyšší bit výsledku regulární skupiny je vždy na bitu 15 [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221). Při snížení rozlišení jen ubudou spodní bity a **měřítko zůstane stejné**, přepočet je pořád $U \approx U_{ref}\cdot DR/65536$. Horní bajt je rovnou 8bitový výsledek a číslo se hodí jako zlomkový formát pro DSP *[vlastní odvození]*.

Výjimka na STM32F4: při 6 bitech se zarovnává jen v rámci **bajtu** [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221).

**Zdroje k otázce**

- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 221]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=221)
- [33] *Cvičení 5. ADC a DAC* (CourseWare): [[33]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/05)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 8 – RTOS

*Otázky 16 až 19 jsou ze stránky* [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08)*.*

### 16. Jaké jsou strategie výběru další úlohy?

> **⚡ Rychlá odpověď**
>
> - **Round robin:** postupně, každá stejné kvantum, bez priorit [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08).
> - **Pevné priority s preempcí:** běží vždy nejdůležitější připravená (FreeRTOS); stejné priority se střídají [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176).
> - **RMS:** kratší perioda = vyšší priorita, $\sum C_i/T_i \le n(2^{1/n}-1)$ [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28).
> - **EDF:** nejbližší termín první, využití až 100 % [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[10, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=31).
> - **Kooperativní:** úloha se řízení vzdá sama [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176).

**📝 Vysvětlení**

Podrobně [kapitola 9](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-09-rtos.md).

### 17. Co je mutex, semafor a závod vláken (race condition)?

> **⚡ Rychlá odpověď**
>
> - **Mutex:** zámek pro jeden zdroj, má **vlastníka** (odemyká ten, kdo zamkl) a obvykle dědění priority [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54).
> - **Semafor:** čítač bez vlastníka; signalizuje událost (i z ISR) nebo hlídá počet volných zdrojů [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57).
> - **Závod:** výsledek závisí na tom, kdy se úlohy přepnou [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48).

### 18. Co je synchronizace úloh a proč je třeba?

> **⚡ Rychlá odpověď**
>
> Řízení pořadí a výlučného přístupu mezi úlohami. Je třeba, protože přepnutí může přijít **mezi libovolnými dvěma instrukcemi**: chrání sdílená data a zajistí, že konzument počká na data producenta bez aktivního čekání [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179).

### 19. Co hrozí, když úlohy sdílí data bez mutexu?

> **⚡ Rychlá odpověď**
>
> - **Ztracená aktualizace:** dvě úlohy dělají `x++` (čti, přičti, zapiš), jedna změna zmizí [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49).
> - **Nekonzistentní data:** úloha přečte napůl přepsanou strukturu *[vlastní úvaha]*.
> - Poškozený buffer nebo ukazatele, chyba se objeví náhodně a špatně se ladí *[vlastní úvaha]*.

**📝 Vysvětlení**

Řešení: mutex, **fronta**, krátká kritická sekce, atomické operace [[10, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=68), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180). Mutex sám přináší riziko uváznutí (deadlock) a inverze priority [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[1, s. 169]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174), [[1, s. 171]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=176), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 174]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=179), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28), [[10, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=31), [[10, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=49), [[10, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=54), [[10, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=57), [[10, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=68)
- [34] *Cvičení 8. RTOS a vlákna* (CourseWare): [[34]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 10 – Úsporné režimy

*Otázky 20 a 21 jsou ze stránky* [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10)*.*

### 20. Jak se v RTOS vstupuje do úsporného režimu?

> **⚡ Rychlá odpověď**
>
> Z **idle úlohy** (idle hook) instrukcí `WFI`: běží, jen když žádná jiná úloha nemá práci. Pro delší spánek **tickless idle**: plánovač vypne SysTick, nastaví buzení na nejbližší událost a po probuzení čas dopočítá. Úlohy musí čekat **blokovaně**, ne ve smyčce [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[1, s. 195]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=200).

### 21. Zaručí snížení frekvence vždy menší spotřebu? A s úspornými režimy?

> **⚡ Rychlá odpověď**
>
> **Ne.** Výkon klesne, ale energie na úlohu ne nutně, protože statická část teče déle [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188). S úspornými režimy obvykle vyhraje **rychle dopočítat a spát** [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194); nižší frekvence pomůže, když jde snížit i napětí [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188).

**📝 Vysvětlení**

**Výkon** klesne ($P = CV^2f + I_{leak}V$) [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8), **energie** na úlohu ne nutně. Dynamická část je na úlohu stejná ($CV^2\cdot N$ taktů), ale statická teče déle *[vlastní odvození]*. S úspornými režimy proto obvykle vyhraje **rychle dopočítat a spát** [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42). Nižší frekvence pomůže, když s ní jde snížit i napětí [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[1, s. 195]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=200)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42)
- [35] *Cvičení 10. Úsporné režimy, PLL* (CourseWare): [[35]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## Cvičení 11 – Integrita

*Otázka 22 je ze stránky* [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11)*.*

### 22. Jaké je CRC bloku, na jehož konci je jeho vlastní CRC?

> **⚡ Rychlá odpověď**
>
> **Nula.** Připojením zbytku je zpráva dělitelná generujícím polynomem beze zbytku. Přijímač tak spočte CRC přes data i CRC a porovná s nulou *[mimo podklady předmětu]*. Platí při správném pořadí bajtů a bez závěrečné inverze (jednotka CRC v STM32F4 ji nedělá [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72)); s ní vyjde jiná, ale vždy **stejná konstanta**.

**Zdroje k otázce**

- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=72)
- [36] *Cvičení 11. Testování kódu, integrita* (CourseWare): [[36]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
