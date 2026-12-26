# Otázky k zamyšlení ze cvičení (cw)

Všech 22 otázek, které jsou na stránkách cvičení předmětu `amp_mam` na cw.fel. Test u zkoušky čerpá z přednášek **i cvičení**.

> [!warning] Odpovědi jsou vlastní
>
> Otázky jsou od vyučujících (místy zkrácené), odpovědi na cw zveřejněné nejsou. Cvičení 6, 7 a 9 mají tento oddíl prázdný.

## Cvičení 1 – Úvod do ARM

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/01>

### 1. Jaké výhody má bit-banding?

> **⚡ Rychlá odpověď**
>
> Každý bit má vlastní 32bitovou adresu (alias). Změna jednoho bitu je tedy **jeden zápis**: bez masek, kratší kód a hlavně **atomicky** (přerušení se nevklíní mezi čtení a zápis). $alias = base_{alias} + 32\cdot byte + 4\cdot bit$.

*Zdroj vzorců:* [Prezentace 1, s. 62](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62) · [Prezentace 4, s. 38](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=38)

### 2. Jaké výhody to jsou konkrétně pro SRAM a periferie?

> **⚡ Rychlá odpověď**
>
> - **SRAM:** příznaky sdílené mezi `main` a ISR bez zakazování přerušení; 1 bit místo celého bajtu na proměnnou typu ano/ne.
> - **Periferie:** nastavení jednoho bitu registru (např. `ODR`, `CR1`) bez rizika, že přepíšu ostatní.

**📝 Vysvětlení**

**Pozor:** sběrnice uvnitř stále udělá čtení–úprava–zápis celého slova. U registrů s příznaky mazanými zápisem 1 (`EXTI->PR`) se tak mohou smazat i cizí příznaky, tam bit-banding nepoužívej.

### 3. Proč musí být v programu nekonečná smyčka? Co by se stalo, kdyby program opustil `main`?

> **⚡ Rychlá odpověď**
>
> Bez operačního systému se není kam vrátit. Po návratu pokračuje startovací kód: podle jeho podoby zůstane ve smyčce, nebo procesor vykonává náhodný obsah paměti a skončí v **HardFault**. Přerušení mohou běžet dál, hlavní program už ne.

## Cvičení 2 – GPIO

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/02>

### 4. Jak rychle se musí přepínat mezi číslicemi displeje, aby zdánlivě neblikal?

> **⚡ Rychlá odpověď**
>
> Celý displej aspoň **50–60krát za sekundu** (lépe 100krát), tedy na číslici $t = \dfrac{1}{n f}$: pro 4 číslice a 50 Hz **5 ms**.

**📝 Vysvětlení**

Celý displej se musí obnovit aspoň **50–60krát za sekundu**, lépe 100krát. Při $n$ číslicích přepínám $n$krát rychleji: $t = \dfrac{1}{n f}$. Pro 4 číslice a 50 Hz je to **5 ms** na číslici, pro 100 Hz **2,5 ms**. Moc rychle také ne: roste zátěž CPU a číslice prosvítají do sousedních. Jas klesne na $1/n$.

*Zdroj vzorců:* vlastní odvození, v přednáškách není; zadání [cw, cvičení 2](https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/02)

## Cvičení 3 – Časovač

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/03>

### 5. Jaký vliv mají PSC a ARR na rozlišení časovače?

> **⚡ Rychlá odpověď**
>
> - **PSC** určuje délku tiku, tedy časové rozlišení: $t_{tik} = (PSC+1)/f_{TIM}$.
> - **ARR** určuje periodu a počet kroků střídy: $ARR+1$.
> - Pro nejjemnější PWM volím PSC co nejmenší a ARR co největší.

**📝 Vysvětlení**

- **PSC** určuje délku jednoho tiku, tedy **časové rozlišení**: $t_{tik} = (PSC+1)/f_{TIM}$.
- **ARR** určuje periodu a **počet kroků střídy PWM**: $ARR+1$.

Pro stejnou frekvenci volím PSC **co nejmenší** a ARR co největší. Příklad 1 kHz při 16 MHz: PSC = 0, ARR = 15 999 dá 16 000 kroků (asi 14 bitů); PSC = 15, ARR = 999 jen 1 000 kroků (asi 10 bitů). Mezí je šířka čítače: 16 bitů, TIM2 a TIM5 mají 32.

*Zdroj vzorců:* [Skripta, str. 50](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55) · [Prezentace 2, s. 47](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47)

### 6. Proč jsou na alternativní funkci dva registry, `AFRL` a `AFRH`?

> **⚡ Rychlá odpověď**
>
> Funkcí je 16 (AF0–AF15), tedy **4 bity na pin**. Port má 16 pinů: $16\cdot 4 = 64$ bitů, což se do jednoho 32bitového registru nevejde. `AFRL` (`AFR[0]`) patří pinům 0–7, `AFRH` (`AFR[1]`) pinům 8–15.

*Zdroj vzorců:* [Skripta, str. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48)

### 7. Jaké výhody má `enum` místo číselných literálů?

> **⚡ Rychlá odpověď**
>
> Čitelnost (`STAV_CEKA` místo `2`), hodnoty na jednom místě a automaticky číslované, debugger ukazuje jména a překladač upozorní na **chybějící větev** ve `switch` (`-Wswitch`). Na rozdíl od `#define` respektuje rozsah platnosti.

### 8. Proč je důležité `volatile`?

> **⚡ Rychlá odpověď**
>
> Říká překladači, že se hodnota může změnit mimo viditelný kód (periferie, ISR, DMA), proto ji musí **při každém použití znovu číst a zapsat**. Bez něj může `while(!flag);` zůstat navždy na hodnotě v registru.
>
> **Nezaručuje** atomicitu (`x++` jsou tři kroky) ani pořadí vůči ostatním pamětem.

### 9. Jak vylepšit kódování písmen do Morseovy abecedy?

> **⚡ Rychlá odpověď**
>
> Uložit znak do **jednoho bajtu**: tečka 0, čárka 1 a před ně **úvodní jednička**, která označí začátek, a tím i délku. Např. A (`.-`) = `0b101`.

**📝 Vysvětlení**

Místo řetězců `".-"` uložit znak do **jednoho bajtu**: tečka 0, čárka 1 a před ně **úvodní jednička**, která označí začátek (a tím délku). Např. A (`.-`) = `0b101`, E = `0b10`, T = `0b11`. Tabulka se indexuje `znak - 'A'`. Dekódování: začni s 1, za každý symbol posuň vlevo a přidej bit; výsledek je zároveň pozice v **binárním stromu**.

### 10. Jak zbavit hlavičku ovladače GPIO závislosti na `stm32f4xx.h`?

> **⚡ Rychlá odpověď**
>
> V hlavičce zavést **vlastní typ** (`enum port_t`) a na periferii ho převést až v `.c` souboru tabulkou ukazatelů. Aplikace pak nezná konkrétní MCU.

**📝 Vysvětlení**

V hlavičce zavést **vlastní typ** (`typedef enum { PORT_A, PORT_B, … } port_t;`) a teprve v `.c` souboru ho převést na periferii: tabulkou `static GPIO_TypeDef * const P[] = {GPIOA, GPIOB, …}` nebo výpočtem $\text{GPIOA\_BASE} + \text{0x400}\cdot port$. Aplikace pak nezná konkrétní MCU, ovladač jde vyměnit a při testech na PC nahradit (mock).

## Cvičení 4 – Komunikace

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/04>

### 11. Jaký je rozdíl mezi bity `TXE` a `TC` v `USARTx->SR`?

> **⚡ Rychlá odpověď**
>
> - **TXE:** datový registr je prázdný, můžu zapsat další bajt.
> - **TC:** odešel i poslední rámec včetně stop bitu; čeká se na něj před přepnutím RS-485, vypnutím USART nebo uspáním.

**📝 Vysvětlení**

- **TXE:** datový registr je prázdný (bajt přešel do posuvného registru), **můžu zapsat další**. Předchozí se ale ještě vysílá.
- **TC:** odešel i poslední rámec **včetně stop bitu**, linka je v klidu.

TC se čeká před přepnutím směru RS-485, vypnutím USART nebo uspáním. Při záměně za TXE se uřízne poslední bajt.

### 12. O kolik se smí lišit rychlosti vysílače a přijímače UART a z čeho to plyne?

> **⚡ Rychlá odpověď**
>
> Teoreticky **5,3 %** celkem ($0{,}5/9{,}5$), v praxi asi **±2 % na každou stranu**. Přijímač se synchronizuje jen na start bit a chyba se sčítá až do stop bitu, kde musí být menší než půl bitu.

**📝 Vysvětlení**

Přijímač se synchronizuje jen na **hranu start bitu**, chyba se pak sčítá celý rámec. U 8N1 se střed stop bitu vzorkuje po 9,5 bitu a posun musí být menší než půl bitu: $0{,}5/9{,}5 = $ **5,3 %** celkem teoreticky. Část spotřebuje nejistota vzorkování (1/16 bitu), proto se v praxi počítá asi **±2 % na každou stranu**. Delší rámec = menší tolerance.

*Zdroj vzorců:* [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) · [Prezentace 6, s. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=43); výpočet 5,3 % je vlastní odvození

### 13. Co limituje rychlost I²C?

> **⚡ Rychlá odpověď**
>
> **Náběžná hrana:** do 1 táhne vodič jen pull-up, který nabíjí kapacitu sběrnice, $t_r = 0{,}8473\,R_P C_b$. Menší $R_P$ omezuje proud 3 mA; dále brzdí clock stretching a potvrzování.

**📝 Vysvětlení**

**Náběžná hrana.** Výstupy jsou s otevřeným kolektorem, do 1 táhne vodič jen pull-up, který nabíjí kapacitu sběrnice: $t_r = 0{,}8473\,R_P C_b$. Pro 4,7 kΩ a 100 pF je to 398 ns: na 100 kHz (max. 1000 ns) stačí, na 400 kHz (max. 300 ns) ne. Menší $R_P$ hranu zrychlí, ale omezuje ho proud 3 mA. Dále brzdí **clock stretching** a potvrzování.

*Zdroj vzorců:* [Skripta, str. 121](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126) (pull-up) · $t_r = 0{,}8473\,R_P C_b$ je mimo přednášky: NXP UM10204

### 14. Jakou hodnotu mají vymazané buňky EEPROM?

> **⚡ Rychlá odpověď**
>
> Samé jedničky, bajt **`0xFF`** (stejně jako Flash). Hodí se to k rozpoznání neinicializované paměti.

## Cvičení 5 – ADC

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/05>

### 15. K čemu je zarovnání dat ADC a co se stane při změně rozlišení, když jsou data vlevo?

> **⚡ Rychlá odpověď**
>
> - **Vpravo:** registr je přímo číslo převodu; se změnou rozlišení se mění plný rozsah i přepočet.
> - **Vlevo:** nejvyšší bit je vždy na bitu 15; při nižším rozlišení jen ubudou spodní bity a **měřítko zůstane stejné**.

**📝 Vysvětlení**

- **Vpravo:** registr obsahuje přímo číslo převodu. Plný rozsah se s rozlišením mění (4095 → 1023 → 255), musí se změnit i přepočet na napětí.
- **Vlevo:** nejvyšší bit výsledku je vždy na bitu 15. Při snížení rozlišení jen ubudou spodní bity a **měřítko zůstane stejné**, přepočet je pořád $U \approx U_{ref}\cdot DR/65536$. Horní bajt je rovnou 8bitový výsledek a číslo se hodí jako zlomkový formát pro DSP.

Výjimka na STM32F4: při 6 bitech se zarovnává jen v rámci **bajtu**.

*Zdroj vzorců:* vlastní odvození, zarovnání dat je mimo přednášky (RM0368, kap. 11)

## Cvičení 8 – RTOS

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/08>

### 16. Jaké jsou strategie výběru další úlohy?

> **⚡ Rychlá odpověď**
>
> - **Round robin:** postupně, každá stejné kvantum, bez priorit.
> - **Pevné priority s preempcí:** běží vždy nejdůležitější připravená (FreeRTOS); stejné priority se střídají.
> - **RMS:** kratší perioda = vyšší priorita, $\sum C_i/T_i \le n(2^{1/n}-1)$.
> - **EDF:** nejbližší termín první, využití až 100 %.
> - **Kooperativní:** úloha se řízení vzdá sama.

**📝 Vysvětlení**

Podrobně [kapitola 9](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fskripta-09-rtos.md).

*Zdroj vzorců:* [Skripta, str. 169](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=174) · [Prezentace 9, s. 28](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=28)

### 17. Co je mutex, semafor a závod vláken (race condition)?

> **⚡ Rychlá odpověď**
>
> - **Mutex:** zámek pro jeden zdroj, má **vlastníka** (odemyká ten, kdo zamkl) a obvykle dědění priority.
> - **Semafor:** čítač bez vlastníka; signalizuje událost (i z ISR) nebo hlídá počet volných zdrojů.
> - **Závod:** výsledek závisí na tom, kdy se úlohy přepnou.

### 18. Co je synchronizace úloh a proč je třeba?

> **⚡ Rychlá odpověď**
>
> Řízení pořadí a výlučného přístupu mezi úlohami. Je třeba, protože přepnutí může přijít **mezi libovolnými dvěma instrukcemi**: chrání sdílená data a zajistí, že konzument počká na data producenta bez aktivního čekání.

### 19. Co hrozí, když úlohy sdílí data bez mutexu?

> **⚡ Rychlá odpověď**
>
> - **Ztracená aktualizace:** dvě úlohy dělají `x++` (čti, přičti, zapiš), jedna změna zmizí.
> - **Nekonzistentní data:** úloha přečte napůl přepsanou strukturu.
> - Poškozený buffer nebo ukazatele, chyba se objeví náhodně a špatně se ladí.

**📝 Vysvětlení**

Řešení: mutex, **fronta**, krátká kritická sekce, atomické operace. Mutex sám přináší riziko uváznutí (deadlock) a inverze priority.

## Cvičení 10 – Úsporné režimy

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/10>

### 20. Jak se v RTOS vstupuje do úsporného režimu?

> **⚡ Rychlá odpověď**
>
> Z **idle úlohy** (idle hook) instrukcí `WFI`: běží, jen když žádná jiná úloha nemá práci. Pro delší spánek **tickless idle**: plánovač vypne SysTick, nastaví buzení na nejbližší událost a po probuzení čas dopočítá. Úlohy musí čekat **blokovaně**, ne ve smyčce.

### 21. Zaručí snížení frekvence vždy menší spotřebu? A s úspornými režimy?

> **⚡ Rychlá odpověď**
>
> **Ne.** Výkon klesne, ale energie na úlohu ne nutně, protože statická část teče déle. S úspornými režimy obvykle vyhraje **rychle dopočítat a spát**; nižší frekvence pomůže, když jde snížit i napětí.

**📝 Vysvětlení**

**Výkon** klesne ($P = CV^2f + I_{leak}V$), **energie** na úlohu ne nutně. Dynamická část je na úlohu stejná ($CV^2\cdot N$ taktů), ale statická teče déle. S úspornými režimy proto obvykle vyhraje **rychle dopočítat a spát**. Nižší frekvence pomůže, když s ní jde snížit i napětí.

*Zdroj vzorců:* [Skripta, str. 183](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188) · [Skripta, str. 189](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194)

## Cvičení 11 – Integrita

*Zdroj:* <https://cw.fel.cvut.cz/wiki/courses/amp_mam/labs/11>

### 22. Jaké je CRC bloku, na jehož konci je jeho vlastní CRC?

> **⚡ Rychlá odpověď**
>
> **Nula.** Připojením zbytku je zpráva dělitelná generujícím polynomem beze zbytku. Přijímač tak spočte CRC přes data i CRC a porovná s nulou. Platí při správném pořadí bajtů a bez závěrečné inverze; s ní vyjde jiná, ale vždy **stejná konstanta**.
