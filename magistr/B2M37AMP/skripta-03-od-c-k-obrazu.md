# Skripta 3: Od C k běžícímu obrazu

Otázky jsou kontrolní otázky ze skript [[1, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=88), [[1, s. 84]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=89), [[1, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=90), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Cesta kódu:** preprocesor → překladač (`.c` → `.o`) → linker (`.elf`) → `.bin`/`.hex` [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=9).
> - **Makra:** závorkuj argumenty i celý výraz [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66). Lepší je `static inline`: typová kontrola, žádné pasti s vedlejšími efekty [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=28).
> - **`volatile`:** překladač nesmí přístup vynechat ani držet v registru. Nezaručuje atomicitu ani pořadí vůči jiným masterům [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=56), [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58).
> - **Optimalizace:** `-O0` ladění, `-O2` rychlost, `-Os` velikost, `-Og` ladění s optimalizací. Chyba, která se objeví až s `-O2`, bývá nedefinované chování nebo chybějící `volatile` [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=45).
> - **AAPCS:** R0–R3 argumenty a návratová hodnota, R4–R11 zachovává volaná funkce, R12 je dočasný. Zásobník zarovnaný na 8 B při volání [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61), [[4, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=63).
> - **Vrstvy:** aplikace → ovladač → HAL/registry. Dolů se volá, nahoru se signalizuje (příznak, callback). Ovladač přes handle, `static` skryje vnitřek modulu [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).
> - **MISRA-C:** kategorie mandatory (bez výjimky), required (odchylka jen s dokladem), advisory. Vynucuje statická analýza [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93).
> - **Ladění:** SWD = 2 vodiče (SWDIO, SWCLK) + volitelně SWO. FPB breakpointy, DWT watchpointy a čítač taktů `CYCCNT`, ITM výpis přes SWO [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96), [[4, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=97), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98).

---

## 3.2 Preprocesor: od konstant po složité konstrukce

### 1. Úrovně abstrakce přístupu k periferiím

> **⚡ Rychlá odpověď**
>
> Přímé adresy registrů → registrové struktury CMSIS → knihovna LL → HAL [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8). Každá vyšší úroveň vyměňuje **výkon a kontrolu** za **přenositelnost a pohodlí** [[1, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=63).
>
> - **Adresy registrů:** maximální výkon a kontrola, ale kód jen pro jeden čip [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).
> - **CMSIS:** čitelnější, stále blízko hardwaru [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).
> - **LL:** tenké inline funkce, kompromis mezi HAL a registry [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).
> - **HAL:** nejpohodlnější a nejpřenositelnější, ale větší kód a menší kontrola nad časováním *[mimo podklady předmětu]*.

**📝 Vysvětlení**

1. **Přímý přístup do registrů** podle referenčního manuálu (`*(volatile uint32_t*)0x40020014`): maximální výkon, minimální kód a přesná kontrola, ale kód je svázaný s konkrétním čipem a vyžaduje znalost datasheetu [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).
2. **CMSIS** (`GPIOA->ODR`): hlavičky od ARM se strukturami registrů a bitovými maskami. Kód je čitelnější, stále blízko hardwaru a přenositelný mezi výrobci [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).
3. **LL (Low Layer):** tenké inline funkce nad registry od ST, kompromis mezi HAL a bare-metal, velmi efektivní [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).
4. **HAL** (Hardware Abstraction Layer): hotové funkce, nejvyšší pohodlí. Skripta ho zmiňují jen jako protipól registrového přístupu [[1, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=63), [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64); má větší kód a méně kontroly nad časováním *[mimo podklady předmětu]*.

Úroveň se volí podle požadavku na výkon, čitelnost a přenositelnost [[1, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=63). V kurzu se pracuje na úrovni registrů a CMSIS [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8).

### 2. Síla a nebezpečí textové substituce

> **⚡ Rychlá odpověď**
>
> - **Síla:** generuje kód, který C neumí (`##` slepí tokeny, podmíněný překlad, X-makra) [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66), [[4, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=19), [[4, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=24).
> - **Příklad `##`:** po `#define ISR(n) void n##_IRQHandler(void)` se `ISR(TIM2)` přepíše na `void TIM2_IRQHandler(void)` *[vlastní příklad podle* [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66)*]*.
> - **Nebezpečí:** žádná typová kontrola, vícenásobné vyhodnocení argumentu (`MAX(i++, j)`), nesrozumitelné chyby, debugger makra nevidí [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=27).

**📝 Vysvětlení**

Preprocesor neví nic o typech a syntaxi C, jen nahrazuje text před překladem [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=17).

**Síla:** umí generovat kód, který by v C nešel. Operátor `##` slepuje tokeny, takže `#define DEFINE_ISR(name) void name##_IRQHandler(void) …` vytvoří celou obsluhu přerušení [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66), [[4, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=19), [[4, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=21). X-makra z jednoho seznamu generují enum, tabulku i řetězce [[4, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=24), [[4, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=26).

**Nebezpečí:** chybí typová kontrola, debugger ukazuje kód až po expanzi, vnořená makra jsou těžko čitelná a argument s vedlejším efektem se vyhodnotí vícekrát: `SQR(a++)` se rozvine na `((a++)*(a++))`, což je nedefinované chování [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=27). Slepením lze vytvořit i neexistující jméno, na které přijde až linker *[vlastní úvaha]*.

### 3. Závorky v makrech

> **⚡ Rychlá odpověď**
>
> Makro je textová náhrada a priorita operátorů se použije až po rozvinutí. Bez závorek by `BIT(a+1)` dalo `1U << a+1`; proto se závorkuje každý argument i celý výraz [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66): `#define SQ(x) ((x)*(x))` [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=27).

**📝 Vysvětlení**

Protože jde o textovou náhradu, priorita operátorů se aplikuje až na rozvinutý text [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66):

```c
#define SQ(x) x*x
SQ(a+1)      // -> a+1*a+1 = 2a+1, ne (a+1)^2
#define DBL(x) (x)+(x)
10*DBL(3)    // -> 10*(3)+(3) = 33, ne 60
```

Správně je `#define SQ(x) ((x)*(x))` [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=27). Závorky kolem argumentu chrání vnitřek, závorky kolem celého výrazu chrání okolí [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66). Rozvinutí v příkladech je *[vlastní výpočet]*.

### 4. Požadavky na ISR; rychlá ISR + odložené zpracování

> **⚡ Rychlá odpověď**
>
> - ISR má být krátká, deterministická a neblokující (žádné čekání, `printf`, `malloc`) [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), sdílet data přes `volatile` a atomicky [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86).
> - **Vzor:** ISR jen převezme data a nastaví příznak nebo pošle zprávu do fronty; zpracování proběhne v hlavní smyčce nebo úloze [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).
> - Důvod: těžká práce v ISR by zvětšila latenci a její rozptyl u ostatních přerušení [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81).

**📝 Vysvětlení**

ISR má být:
- **krátká a deterministická**, bez rekurze [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68): během ní čekají přerušení se stejnou a nižší prioritou [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37),
- **neblokující:** žádné čekání, `printf`, `malloc` ani `HAL_Delay`, [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[4, s. 84]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=84)
- **reentrantně bezpečná:** sdílená data jen jako `volatile` a atomicky, [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86)
- **musí smazat příznak** přerušení, jinak se obsluha volá znovu [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42).

**Vzor:** ISR jen přečte data (např. bajt z UART do kruhového bufferu), nastaví příznak a skončí. Skutečné zpracování proběhne v hlavní smyčce nebo v úloze (deferred processing) [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75), [[4, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=76).

### 5. `static inline` místo parametrického makra

> **⚡ Rychlá odpověď**
>
> `static inline` má **typovou kontrolu**, vyhodnotí argument **jednou**, má vlastní rozsah a jde krokovat. S optimalizací dá stejný kód jako makro, tedy bez režie volání [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=28).

**📝 Vysvětlení**

`static inline` funkce:
- má **typovou kontrolu** argumentů a návratové hodnoty, [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=28)
- vyhodnotí každý argument **jednou**, takže nemá pasti s vedlejšími efekty (`i++`) [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67),
- má vlastní rozsah proměnných a jde krokovat v debuggeru *[mimo podklady předmětu]*,
- s optimalizací vygeneruje stejný kód jako makro, tedy bez režie volání [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[4, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=28).

MISRA-C používání maker omezuje a dává přednost jazykovým prostředkům s typovou kontrolou [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=28).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=63), [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[1, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=66), [[1, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=67), [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=8), [[4, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=17), [[4, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=19), [[4, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=21), [[4, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=24), [[4, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=26), [[4, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=27), [[4, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=28), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75), [[4, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=76), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81), [[4, s. 84]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=84), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 3.3 Kompilátor: překlad a optimalizace

### 1. Fáze překladu

> **⚡ Rychlá odpověď**
>
> **Preprocesor** (`.i`) → **překladač** (`.s`) → **assembler** (`.o`) → **linker** (`.elf`, z něj `.bin`/`.hex`) [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=9).
>
> - **Preprocesor:** vloží hlavičky a rozvine makra [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=11).
> - **Překladač:** zkontroluje a optimalizuje C a vytvoří assembler [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[4, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=30).
> - **Assembler:** strojový kód, sekce a tabulka symbolů [[4, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=13).
> - **Linker:** spojí objekty a knihovny a umístí sekce na adresy [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=14).
>
> Oddělení umožní vyvolat každou fázi samostatně [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=9) a moduly překládat a testovat zvlášť [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77).

**📝 Vysvětlení**

![Fáze překladu od zdrojového kódu po ELF](magistr/B2M37AMP/img/s03-preklad.svg)

*Vlastní obrázek podle* [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=9)*.*

1. **Preprocesor:** vloží hlavičky (`#include`), rozvine makra a odstraní komentáře. Výstupem je čistý C kód (`.i`) [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=11).
2. **Překladač:** lexikální, syntaktická a sémantická analýza, mezikód, optimalizace a generování assembleru (`.s`) [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[4, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=30).
3. **Assembler:** převod na strojový kód. Vznikne objektový soubor (`.o`) se sekcemi, tabulkou symbolů a relokacemi [[4, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=13).
4. **Linker:** spojí objekty a knihovny, vyřeší odkazy na symboly a podle linker scriptu umístí sekce na adresy (Flash, RAM). Výsledek je ELF [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=14) a z něj `objcopy` udělá bin/hex [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=15).

Oddělení umožňuje spustit každou fázi zvlášť, což je užitečné při ladění (např. `gcc -S` ukáže assembler) [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[4, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=9), překládat a testovat soubory nezávisle [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70) a spojovat objekty z různých překladačů a hotové binární knihovny [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61).

### 2. Prolog a epilog na `-O0`

> **⚡ Rychlá odpověď**
>
> - **Prolog:** `push {r4, r5, r6, lr}` uloží návratovou adresu a callee-saved registry, posun SP vyhradí rámec [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=37), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38).
> - **Epilog:** uvolnění rámce, `pop {r4, r5, r6, pc}`; zápisem do PC proběhne návrat [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38).
> - Na zásobník jde LR, použité callee-saved registry a lokální proměnné, které se nevejdou do registrů [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76).

**📝 Vysvětlení**

**Prolog** vytvoří rámec zásobníku: `push {r4, r5, r6, lr}` uloží návratovou adresu a callee-saved registry, posun SP vyhradí místo pro lokální proměnné [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=37), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38). Registr r6 se ukládá navíc, aby SP zůstal zarovnaný na 8 B [[4, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=37).

**Epilog** rámec zruší: obnoví uložené registry a zápisem návratové adresy přímo do PC se vrátí (`pop {r4, r5, r6, pc}`) [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38).

Na zásobník se ukládá **LR**, jinak by vnořené volání ztratilo návratovou adresu [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), a callee-saved registry, které funkce použije, protože je po sobě musí obnovit [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38). Na `-O0` kód zachovává strukturu C a drží každou proměnnou zvlášť, aby ji debugger viděl podle zdroje, i za cenu horšího kódu [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70). Ve výpisu ze skript jsou proměnné v registrech; skutečné GCC je na `-O0` obvykle ukládá na zásobník a používá r7 jako ukazatel rámce *[mimo podklady předmětu]*.

### 3. Transformace `-O2` u `sum()`

> **⚡ Rychlá odpověď**
>
> Ukazatel se posouvá post-inkrementem místo počítání `arr + i*4`, index zmizí, počítadlo jde dolů a `subs` rovnou nastaví příznak [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=41). Výsledek: méně instrukcí na prvek a žádný rámec na zásobníku [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71).

**📝 Vysvětlení**

```c
int sum(const int *a, int n) {
    int s = 0;
    for (int i = 0; i < n; i++)
        s += a[i];
    return s;
}
```

- **Zmizí index a rámec zásobníku:** stačí registry r0–r3, žádný `push`/`pop`, návrat přes `bx lr` [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=41).
- **Strength reduction / ukazatelová aritmetika:** místo `a + i*4` se ukazatel inkrementuje (post-increment adresování `ldr r3, [r0], #4`) [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=41).
- **Rozbalení smyčky (unrolling)** se u této funkce objeví až na `-O3` a jen při počtu iterací známém při překladu, např. `sum(a, 4)`; odstraní porovnání a řídicí proměnnou na úkor velikosti [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=43).
- **Odpočet k nule:** `subs` nastaví příznak, takže odpadne samostatné `cmp` [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=41).

Výsledek má v těle smyčky 4 instrukce (`ldr`, `subs`, `adds`, `bne`) [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=41) místo 6 na `-O0` (`cmp`, `bge`, `ldr`, `add`, `adds`, `b`) [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=37).

### 4. `volatile` u čekací smyčky

> **⚡ Rychlá odpověď**
>
> Registr mění hardware, ale překladač to neví: bez `volatile` ho přečte jednou a smyčka se stane nekonečnou nebo zmizí. `volatile` (v CMSIS `__IO`) vynutí čtení při každém průchodu [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53), [[4, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=54).

**📝 Vysvětlení**

```c
while (!(USART2->SR & USART_SR_TXE)) { }
```

Bez `volatile` překladač považuje registr za obyčejnou proměnnou, přečte ho **jednou** a smyčku odstraní nebo z ní udělá nekonečnou [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53), [[4, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=54). Registr ale mění hardware. `volatile` vynutí nové čtení z adresy při každém průchodu [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=54). Proto jsou registry v CMSIS definované jako `volatile` (makro `__IO`) [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=55).

### 5. `volatile` vs. bariéra vs. kritická sekce

> **⚡ Rychlá odpověď**
>
> - **`volatile`:** překladač provede každý přístup (viditelnost změn z HW a ISR), neřeší atomicitu [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=56).
> - **Bariéra** (`__DMB`, `__DSB`, `__ISB`): pořadí a dokončení paměťových operací [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58).
> - **Kritická sekce:** atomicita a vzájemné vyloučení [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86).

**📝 Vysvětlení**

- **`volatile`:** zákaz optimalizace přístupu pro **překladač** (každý přístup se provede). Řeší viditelnost změn z HW nebo ISR. Neřeší atomicitu ani pořadí vůči jiným proměnným [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=56), [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58).
- **Paměťová bariéra:** vynutí **pořadí** přístupů. Kompilátorová (`asm volatile ("" ::: "memory")`) brání přeskládání překladačem, hardwarové `__DMB`, `__DSB`, `__ISB` platí i vůči sběrnici a pipeline. Použije se např. před spuštěním DMA nebo mezi konfigurací a startem periferie [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58).
- **Kritická sekce** (zákaz přerušení, mutex): zaručí **atomicitu** a vzájemné vyloučení posloupnosti operací (read-modify-write, konzistentní struktura) [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=64), [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=74), [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=9), [[4, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=11), [[4, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=13), [[4, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=14), [[4, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=15), [[4, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=30), [[4, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=37), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38), [[4, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=41), [[4, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=43), [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53), [[4, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=54), [[4, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=55), [[4, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=56), [[4, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=58), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70), [[4, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=86)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 3.4 Volací konvence (AAPCS)

### 1. ABI

> **⚡ Rychlá odpověď**
>
> **ABI** je binární kontrakt: předávání argumentů a návratové hodnoty, zachovávané registry, zarovnání [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61). Moduly se spojují až v binární podobě, takže při porušení volání selže a překladač si toho nevšimne *[vlastní úvaha]*.

**📝 Vysvětlení**

**ABI (Application Binary Interface)** je pro binární kód totéž, co API pro zdrojový: určuje předávání argumentů a návratových hodnot, které registry se zachovávají a zarovnání zásobníku. Pro ARM ho definuje standard AAPCS [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61).

Musí ho dodržet všechny moduly, aby k sobě pasovaly funkce přeložené samostatně, objektové soubory od různých překladačů a knihovny dodané jako binárky [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61). Jinak volaná funkce hledá argumenty jinde, než kam je volající uložil *[vlastní úvaha]*.

### 2. Caller-saved vs. callee-saved

> **⚡ Rychlá odpověď**
>
> - **Caller-saved:** volaná funkce je smí přepsat, ukládá si je volající: **R0–R3, R12** (a LR) [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61).
> - **Callee-saved:** volaná funkce je musí obnovit: **R4–R11** (a SP) [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61).

**📝 Vysvětlení**

- **Caller-saved:** volaná funkce je smí přepsat. Potřebuje-li volající jejich hodnotu po volání, uloží si je sám. V AAPCS jsou to **R0–R3 a R12** [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61), [[4, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=62), z registrů FPU S0–S15 [[37, s. 19]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=19).
- **Callee-saved:** volaná funkce je musí před návratem obnovit. V AAPCS jsou to **R4–R11** [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61), [[4, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=62), z registrů FPU S16–S31 [[37, s. 19]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=19).

Rozdělení je kompromis, který omezuje zbytečné ukládání na zásobník [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75): krátké funkce vystačí s dočasnými registry.

### 3. Pevná konvence pro argumenty

> **⚡ Rychlá odpověď**
>
> Obě strany se překládají samostatně a musí se shodnout předem. První **4 argumenty v R0–R3**, další na zásobník; návratová hodnota v **R0** (64 b v R0:R1) [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=63).

**📝 Vysvětlení**

Volající a volaný se překládají nezávisle, takže obě strany se musí shodnout bez vzájemné znalosti. V AAPCS:
- první **4 celočíselné argumenty** jdou v **R0–R3**, další na zásobník, [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=63)
- 64bitové hodnoty jdou v páru registrů (R0:R1, zarovnané na sudý registr), [[37, s. 18]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=18), [[37, s. 25]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=25)
- **návratová hodnota** je v **R0**, pro 64 bitů v R0:R1. Struktury větší než 4 B se vracejí přes adresu, kterou volající předá v R0 [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=63), [[37, s. 23]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=23).
- Při hard-float ABI jdou float argumenty v S0–S15 [[37, s. 28]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=28).

### 4. Osmibajtové zarovnání zásobníku

> **⚡ Rychlá odpověď**
>
> SP musí být v okamžiku volání dělitelný 8 kvůli výkonu i korektnosti (64bitové přístupy). `push {r4, lr}` uloží 8 B, samotné `push {r4}` jen 4 B, a zarovnání tím poruší [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=64).

**📝 Vysvětlení**

Na **rozhraní funkcí** musí být SP dělitelný 8 [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=64), [[37, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=21). Důvodem je výkon i korektnost: vyžadují to 64bitové přístupy a některé instrukce [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75).

`push {r4}` posune SP o 4 B, takže SP přestane být násobkem 8. Překladač proto ukládá sudý počet registrů (`push {r4, lr}`) nebo vyhradí o slovo víc [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=64). Hardware při vstupu do přerušení zarovnání zajistí sám (bit `STKALIGN`) [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=64), [[27, s. 40]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=40).

### 5. Rámec zásobníku a hlídání přetečení

> **⚡ Rychlá odpověď**
>
> - **Rámec (od vyšších adres):** argumenty 5+ (v rámci volajícího), LR a callee-saved registry, lokální proměnné, prostor pro hlubší volání [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38).
> - **Hlídání přetečení:** strážní vzorek na dně (canary) nebo MPU [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83), u ARMv8-M registr PSPLIM [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81).

**📝 Vysvětlení**

![Rámec funkce na zásobníku](magistr/B2M37AMP/img/s03-ramec-funkce.svg)

*Vlastní obrázek podle* [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38)*.*

Zásobník roste dolů. Typický rámec od vyšších adres:
1. argumenty nad 4 (uložené volajícím), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38)
2. návratová adresa (LR) a uložené callee-saved registry (R4–R11) [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38),
3. lokální proměnné, [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38)
4. odložené mezivýsledky a argumenty 5+ pro hlubší volání [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76).

**Hlídání přetečení:**
- **vzorek (canary/watermark):** dno zásobníku se vyplní známou hodnotou a kontroluje se, zda nebyla přepsána, [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83)
- **MPU region** pod zásobníkem (guard) vyvolá fault při zápisu, [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83)
- registr **PSPLIM** (ARMv8-M), stejně jako MPU zareaguje okamžitou výjimkou [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81),
- **statická analýza** hloubky (`-fstack-usage`, graf volání) *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[1, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=76), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61), [[4, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=62), [[4, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=63), [[4, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=64), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 40]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=40)
- [37] ARM. *Procedure Call Standard for the Arm Architecture*: [[37, s. 18]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=18), [[37, s. 19]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=19), [[37, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=21), [[37, s. 23]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=23), [[37, s. 25]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=25), [[37, s. 28]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/aapcs32-2025q4.pdf#page=28)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 3.5 Členění kódu: moduly, knihovny a ovladače

### 1. Kompilační jednotka

> **⚡ Rychlá odpověď**
>
> Je to **jeden `.c` soubor po preprocesoru**, překládaný samostatně do `.o`. S ostatními komunikuje jen externími symboly, které spojí linker, takže jde nezávisle překládat, testovat a nahradit [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70).

**📝 Vysvětlení**

Kompilační jednotka je **jeden `.c` soubor**, který se překládá samostatně do `.o` [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70); hlavičky do něj předtím vloží preprocesor [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[4, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=11).

Jednotky o sobě vědí jen přes **deklarace** v hlavičkách a spojí je linker [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70). To je základ modularity: jednotka zveřejní úzké rozhraní, skryje implementaci a dá se nezávisle překládat, testovat i nahradit [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77).

### 2. Hlavička vs. zdroj; include guard; `static`

> **⚡ Rychlá odpověď**
>
> - **`.h`:** veřejné rozhraní (prototypy, typy, konstanty, `extern`). **`.c`:** definice a privátní části [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).
> - **Include guard** brání vícenásobnému vložení hlavičky [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).
> - **`static`** omezí viditelnost na jednu jednotku: zapouzdření, bez kolizí jmen [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).

**📝 Vysvětlení**

- **Hlavička (`.h`):** jen to, co uživatel potřebuje k použití modulu: deklarace veřejných funkcí, veřejné typy, konstanty a makra rozhraní [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).
- **Zdroj (`.c`):** definice funkcí a proměnných a vnitřní (privátní) části [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).
- **Include guard** (`#ifndef X_H / #define X_H / #endif`) brání vícenásobnému vložení hlavičky [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).
- **`static` u funkce nebo globální proměnné** omezí viditelnost na jednu jednotku (interní linkage). Nezahltí globální jmenný prostor, brání nechtěným závislostem a umožní překladači lepší optimalizaci [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71).

### 3. Neprůhledný typ (opaque handle)

> **⚡ Rychlá odpověď**
>
> V hlavičce je jen dopředná deklarace `typedef struct sensor sensor_t;`, struktura je definovaná až v `.c`. Uživatel drží jen ukazatel; modul získá **zapouzdření** a **stabilní rozhraní** (změna struktury nevyžaduje překlad uživatelů) [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=72).

**📝 Vysvětlení**

V hlavičce je jen deklarace `typedef struct sensor sensor_t;` a struktura je definovaná až v `.c`. Uživatel pracuje jen s ukazatelem (`sensor_t *`) a ke členům se nedostane [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[4, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=72).

Modul tím získá:
- **zapouzdření:** uživatel se nemůže spolehnout na vnitřní pole a invarianty si hlídá výhradně modul [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=72),
- **stabilní rozhraní:** velikost a rozložení struktury lze měnit bez nového překladu uživatelů [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=72),
- možnost **více instancí** se stejným API, protože stav je v handlu [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79). Daní je přidělení paměti handlu, zpravidla staticky z poolu [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79).

### 4. Skrytý stav a návratové kódy

> **⚡ Rychlá odpověď**
>
> Stav je uvnitř modulu (`static` nebo handle), takže ho volající nemůže poškodit. **Návratové kódy** (`UART_OK`, `UART_ERR_BUSY`, `UART_ERR_PARAM`) hlásí chybu výslovně, aby ji volající mohl ošetřit [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=73).

**📝 Vysvětlení**

Když ovladač skrývá vnitřní stav, volající do něj nemůže zapsat a invarianty si hlídá výhradně modul [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=72), [[4, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=73). Volající závisí jen na rozhraní, takže implementaci lze měnit [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70).

**Návratové kódy** (`enum { UART_OK, UART_ERR_BUSY, UART_ERR_PARAM }`) nahrazují tiché selhání a výjimky, které vestavné C nemá [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=73), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87). Volající chybu ošetří. Jednotná konvence napříč ovladači usnadní psaní vyšších vrstev [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=73).

### 5. Asynchronní ovladač: fronta a callback

> **⚡ Rychlá odpověď**
>
> - **Fronta:** ISR uloží data, aplikace si je vyzvedne později [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).
> - **Callback:** ovladač po dokončení zavolá registrovanou funkci; běží v kontextu ISR, musí být krátká [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).
> - Společný vzor: **rychlá ISR + odložené zpracování** [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).

**📝 Vysvětlení**

- **Fronta:** ISR uloží přijatá data nebo událost do (kruhové) fronty a aplikace si je vyzvedne, až má čas (polling nebo blokující čtení v RTOS). Producent a konzument jsou oddělení [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75), [[4, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=76).
- **Callback:** aplikace zaregistruje funkci (`uart_on_rx(cb)`) a ovladač ji zavolá při události. Pozor, callback běží v ISR, takže musí být krátký a neblokující [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).

Obojí je realizace vzoru **„rychlá ISR + odložené zpracování“**: ISR jen předá data nebo signál a těžká práce proběhne mimo přerušení [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75).

### 6. Oddělení HW vrstvy (HAL / BSP)

> **⚡ Rychlá odpověď**
>
> Aplikace volá abstraktní rozhraní (`led_set()`) a registry zná jen tenká HW vrstva. Při změně MCU se přepíše jen ona (**přenositelnost**) a jde nahradit mockem pro testy na PC (**testovatelnost**) [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70), [[4, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=77).

**📝 Vysvětlení**

Logika aplikace volá jen API ovladače. Přístup k registrům je soustředěný v jediné vrstvě závislé na čipu [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70).

- **Přenositelnost:** při změně MCU nebo desky se přepíše jen HW vrstva [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70), [[4, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=77).
- **Testovatelnost:** HW vrstvu lze nahradit mockem nebo stubem a aplikační logiku testovat na PC (unit testy, CI) bez hardwaru [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[4, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=77).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[1, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=77), [[1, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=78), [[1, s. 74]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=79), [[1, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=80), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=11), [[4, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=70), [[4, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=71), [[4, s. 72]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=72), [[4, s. 73]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=73), [[4, s. 75]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=75), [[4, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=76), [[4, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=77), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 3.6 Limity vestavného prostředí

### 1. Velikost kódu a RAM jako rozpočet

> **⚡ Rychlá odpověď**
>
> MCU má pevnou Flash (stovky kB) a RAM (desítky až stovky kB), bez virtuální paměti. Přetečení RAM se neohlásí, projeví se přepsáním sousední paměti a pádem. Sleduje se nástrojem `size` a souborem `.map` [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[4, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=80).

**📝 Vysvětlení**

MCU má pevnou Flash (stovky kB) a RAM (desítky až stovky kB) bez virtuální paměti a odkládacího prostoru [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[4, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=80). Přetečení RAM nehlásí žádný dialog, projeví se přepsáním sousední paměti a pádem [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81).

**Sledování:**
- nástroj `size` (velikosti sekcí) [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[4, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=80); RAM je součet `.data`, `.bss`, zásobníku a haldy [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81),
- **soubor `.map`** od linkeru s přehledem sekcí a symbolů [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[4, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=14), [[4, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=80),
- `-fstack-usage` pro zásobník *[mimo podklady předmětu]*,
- automatická kontrola limitu při každém sestavení *[vlastní úvaha]*.

### 2. WCET

> **⚡ Rychlá odpověď**
>
> **WCET** je nejhorší možná doba vykonání úseku. Rozhoduje nejhorší případ, ne průměr [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81). Porušují ho neohraničené smyčky, `malloc`, blokující I/O a rekurze [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16).

**📝 Vysvětlení**

**WCET (Worst-Case Execution Time)** je nejhorší možná doba vykonání úseku; musí být ohraničená [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81). „Průměrně rychlé“ nestačí, protože rozhoduje nejhorší případ [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81): jednou pozdě spuštěný airbag je selhání [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9).

Konstrukce, které WCET zhoršují nebo znemožňují jeho odhad:
- neomezené smyčky (čekání bez timeoutu), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81)
- rekurze, [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16)
- `malloc`/`free` (nedeterministická doba), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81)
- cache a predikce (proměnná doba), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16)
- blokující I/O [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81) a čekání na zdroj, který drží úloha s nižší prioritou (inverze priorit) [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53),
- přerušení, která úsek zdrží [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16); proto se ISR drží krátké [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81).

### 3. Proč ne `malloc`

> **⚡ Rychlá odpověď**
>
> - **Proč ne:** nedeterministická doba, fragmentace, selhání za běhu bez záchrany, nelze staticky ohraničit spotřebu; MISRA ho zakazuje [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=82).
> - **Náhrady:** statická alokace, memory pool, alokace jen při inicializaci [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=82).

**📝 Vysvětlení**

- **Fragmentace haldy:** po dlouhém běhu alokace selže, i když je volné paměti dost [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=82).
- **Nedeterministická doba** alokace (WCET) [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=82).
- **Selhání za běhu:** `malloc` vrátí `NULL`, ale program často nemá rozumnou cestu, jak se zotavit [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82).
- Nesmí se volat z ISR [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68) a není reentrantní [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67).
- MISRA (pravidlo 21.3) ho zakazuje [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85).

**Náhrady:**
- **statická alokace** (globální pole, struktury), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=82)
- **memory pool** s bloky pevné velikosti: konstantní čas, bez fragmentace [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66),
- kruhový buffer nebo zásobníkový alokátor (arena) [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67),
- statické vytváření úloh a front RTOS (`xTaskCreateStatic`) [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184).

### 4. Rekurze a přetečení zásobníku

> **⚡ Rychlá odpověď**
>
> Hloubka rekurze závisí na datech, takže spotřebu zásobníku nelze staticky ohraničit a přetečení tiše přepíše jiná data. **Hlídání:** strážní vzorek (canary) nebo MPU [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83).

**📝 Vysvětlení**

Rekurze má hloubku závislou na datech, takže nelze staticky ohraničit spotřebu zásobníku. Zásobník má pevnou velikost, typicky jednotky kB, a přetečení se neprojeví výjimkou, ale tichým přepsáním `.bss`/`.data` nebo jiného rámce [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83). MISRA (pravidlo 17.2) rekurzi zakazuje [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85); nahrazuje se iterací *[vlastní úvaha]*.

**Hlídání:** strážní vzorek na dně zásobníku nebo MPU [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83), v RTOS `configCHECK_FOR_STACK_OVERFLOW` a u ARMv8-M registr PSPLIM [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81).

### 5. Přetečení znaménkového vs. bezznaménkového čísla

> **⚡ Rychlá odpověď**
>
> - **Bezznaménkové:** definované, aritmetika modulo $2^n$ (wrap-around) [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85).
> - **Znaménkové:** **nedefinované chování**; překladač s ním počítá jako s nemožným a podle toho optimalizuje [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85).

**📝 Vysvětlení**

- **Bezznaménkové** přetečení je v C **definované**: aritmetika modulo [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85), tedy zbytek po dělení $2^n$. Je předvídatelné a využívá se např. u časových rozdílů `now - start` *[vlastní úvaha]*.
- **Znaménkové** přetečení je **nedefinované chování (UB)**. Překladač s ním smí počítat jako s nemožným a podle toho optimalizovat [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85), např. odstranit kontrolu `if (x + 1 < x)` *[vlastní úvaha]*. Chování se pak liší podle úrovně optimalizace [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[4, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=45).

### 6. Vrstvy robustnosti

> **⚡ Rychlá odpověď**
>
> Kontrola vstupů a návratových kódů → statická analýza a MISRA → fault handlery a MPU → watchdog → kontrolní součty a redundance [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93).

**📝 Vysvětlení**

1. **Kontrola vstupů a návratových kódů** na každé hranici, žádné tiché ignorování chyby [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87).
2. **Statická analýza a MISRA:** odhalí chyby před během [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93).
3. **Hardwarová ochrana:** MPU hlídá paměť a zásobník [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83), fault handlery (HardFault, MemManage, BusFault, UsageFault) zachytí neplatný přístup či instrukci; mají zapsat log a řízeně restartovat [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87).
4. **Watchdog** (IWDG/WWDG): reset při zaseknutí [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87).
5. **Odolnost vůči poruše bitu:** kontrolní součty, redundance, ECC paměti [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87); pokles napájení hlídá brown-out reset [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=58).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=65), [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=71), [[1, s. 76]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=81), [[1, s. 77]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=82), [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[1, s. 167]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=172), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[1, s. 173]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=178), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[1, s. 179]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=184), [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=14), [[4, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=45), [[4, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=80), [[4, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=81), [[4, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=82), [[4, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=83), [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85), [[4, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=87), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=66), [[5, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=67)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=9), [[10, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=16), [[10, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=53), [[10, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=67), [[10, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=81)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=58)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 3.7 MISRA-C: pravidla, vynucování a důsledky

### 1. Co je MISRA-C

> **⚡ Rychlá odpověď**
>
> **MISRA-C** je soubor pravidel pro C v bezpečnostně kritických systémech (automobily, letectví, zdravotnictví, průmysl). Smluvně nebo normativně se vyžaduje pro vozidla (ISO 26262), letectví (DO-178C), zdravotnické prostředky (IEC 62304) a funkční bezpečnost obecně (IEC 61508). Vyhýbá se **nedefinovanému**, **nespecifikovanému** a **implementačně závislému** chování [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90).

**📝 Vysvětlení**

**MISRA-C** (Motor Industry Software Reliability Association) je soubor pravidel pro psaní C v bezpečnostně kritických systémech. Smluvně nebo normativně se vyžaduje pro silniční vozidla (ISO 26262), letectví (DO-178C), zdravotnické prostředky (IEC 62304) a funkční bezpečnost obecně (IEC 61508) [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90).

Vyhýbá se třem kategoriím chování:
1. **nedefinované** (undefined behavior), [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90)
2. **nespecifikované** (unspecified) [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90), např. pořadí vyhodnocení argumentů *[mimo podklady předmětu]*,
3. **implementačně závislé** (implementation-defined) [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90), např. šířka `int` [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83).

Jde o programy, jejichž běh závisí na překladači, úrovni optimalizace nebo platformě. Motivací je determinismus, přenositelnost a auditovatelnost [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90).

### 2. Kategorie pravidel a odchylka

> **⚡ Rychlá odpověď**
>
> - **Mandatory:** bez výjimky. **Required:** výjimka jen formální odchylkou. **Advisory:** doporučení [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92).
> - **Odchylka:** dokumentované a schválené porušení (pravidlo, místo, zdůvodnění, posouzení rizika, schválení) [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92).

**📝 Vysvětlení**

- **Mandatory:** musí se dodržet vždy, odchylka není povolena [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92).
- **Required:** musí se dodržet. Výjimka je možná jen formální odchylkou [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92).
- **Advisory:** doporučení, porušení se eviduje, ale nevyžaduje formální zdůvodnění [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92).

**Odchylka (deviation)** je zdokumentované, zdůvodněné a schválené porušení pravidla tam, kde je dodržení neproveditelné nebo by uškodilo [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85). Výsledkem auditu je matice shody (compliance matrix): každé pravidlo je buď dodrženo, nebo má schválenou odchylku [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92).

### 3. Vynucování; statická analýza

> **⚡ Rychlá odpověď**
>
> Vynucuje se **statickou analýzou** přímo při sestavení, spolu s varováními překladače. Je levnější než ladění na cíli, protože chybu najde bez spuštění už v okamžiku psaní [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93).

**📝 Vysvětlení**

Vynucuje se **nástroji statické analýzy** (cppcheck, PC-lint, Polyspace, Coverity, Helix QAC) zařazenými do sestavení; porušení povinného pravidla zastaví překlad jako chyba kompilátoru. Doplňují je varování překladače (`-Wall -Wextra -Werror`) [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93).

Statická analýza je levnější, protože:
- čte zdrojový kód **bez spuštění** [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93), nepotřebuje tedy hardware ani testovací vstupy,
- najde chybu v okamžiku psaní; při testování na cíli je její nalezení řádově dražší [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85),
- je strojová a zachytí i to, co překladač mlčky přejde: implicitní konverze, čtení neinicializované proměnné, nedosažitelný kód [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93).

Ladění na cíli najde jen chyby, které se projeví za běhu *[vlastní úvaha]*.

### 4. Ariane 5 a konverze

> **⚡ Rychlá odpověď**
>
> Převod 64bitového čísla na **16bitové** přetekl, naváděcí počítač selhal a raketa se po 37 s letu zničila. Pravidla MISRA o konverzích a přetečení míří přesně na tuto třídu chyb [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=89).

**📝 Vysvětlení**

Ariane 5 (1996): převod 64bitového čísla na **16bitové** přetekl (neošetřená konverze), naváděcí počítač havaroval a raketa se po 37 sekundách letu sama zničila [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=89). Šlo o hodnotu vodorovné rychlosti v softwaru převzatém z Ariane 4 a stejný kód vyřadil i záložní jednotku *[mimo podklady předmětu]*.

Pravidla MISRA o **konverzích** (model esenciálních typů, omezení implicitních konverzí a zúžení) řeší třídu chyb **ztráty informace a přetečení při převodu typů** [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85), [[4, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=91).

### 5. MISRA jako disciplína návrhu

> **⚡ Rychlá odpověď**
>
> Pravidla vyžadují jednoduchý a analyzovatelný kód (pevné typy, bez rekurze a dynamické paměti, kontrola přetečení) [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=91). Smyslem je odstranit **celé třídy chyb** ještě před spuštěním, ne „lepší styl“ [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84).

**📝 Vysvětlení**

Každé pravidlo brání konkrétní chybě: pevná šířka typů implicitním konverzím, zákaz rekurze přetečení zásobníku, zákaz dynamické alokace fragmentaci, jediný bod návratu a zákaz `goto` neanalyzovatelnému toku [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[4, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=91). Většina z nich plyne přímo z mezí vestavného prostředí [[4, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=91).

Smyslem není „lepší styl“, ale odstranění celých tříd chyb ještě před spuštěním [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84). Disciplína posune odhalení chyby co nejblíž k jejímu vzniku [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=89). Proces odchylek navíc nutí výjimky vědomě zdůvodnit [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=83), [[1, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=84), [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=85), [[4, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=89), [[4, s. 90]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=90), [[4, s. 91]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=91), [[4, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=92), [[4, s. 93]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=93)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 3.8 Ladění a vhled do běžícího čipu

### 1. JTAG vs. SWD

> **⚡ Rychlá odpověď**
>
> - **JTAG:** 5 vodičů, řetězení více zařízení, boundary scan (test propojů) [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96).
> - **SWD:** 2 vodiče (SWDIO, SWCLK), pro ladění rovnocenné JTAGu [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96); volitelně SWO pro trace [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98).
> - Na Cortex-M je dnes standardem SWD [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96), protože stačí dva piny místo pěti *[vlastní úvaha]*.

**📝 Vysvětlení**

- **JTAG:** pětivodičové ladicí a testovací rozhraní. Umožňuje řetězit více zařízení a testovat propoje (boundary scan) [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96).
- **SWD (Serial Wire Debug):** ARM rozhraní se **2 vodiči** (SWDIO, SWCLK), pro ladění funkčně rovnocenné JTAGu [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96). Trace vede zvlášť jeden pin SWO [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98).

SWD je dnešní standard na Cortex-M [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96). Potřebuje dva piny místo pěti, což je u malých MCU podstatné *[vlastní úvaha]*. Obsluhují ho sondy ST-Link i J-Link [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96).

### 2. Breakpoint (FPB) vs. watchpoint (DWT)

> **⚡ Rychlá odpověď**
>
> - **Breakpoint (FPB):** zastaví při vykonání instrukce na dané adrese; hodí se k zastavení na místě v kódu a ke krokování [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=97).
> - **Watchpoint (DWT):** zastaví při přístupu k datové adrese; hodí se, když nevíš, kdo přepisuje proměnnou [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=97).

**📝 Vysvětlení**

- **Breakpoint (FPB, Flash Patch and Breakpoint):** zastaví jádro, jakmile dojde k **instrukci** na dané adrese, i v paměti jen pro čtení (Flash, ROM) [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=97). Použije se k zastavení na místě v kódu a ke krokování. Počet hardwarových breakpointů je omezený, u Cortex-M4 typicky 6 *[mimo podklady předmětu]*.
- **Watchpoint (DWT, Data Watchpoint and Trace):** zastaví při **čtení nebo zápisu** dané adresy či hodnoty. Použije se, když nevíte, **kdo** přepisuje proměnnou. DWT má i čítač taktů pro přesné měření času [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=97).

### 3. Trace (ITM/SWO, ETM)

> **⚡ Rychlá odpověď**
>
> Trace sleduje program **bez zastavení jádra**, takže nenaruší jeho chování v čase. **ITM/SWO:** textový výstup s časovými značkami. **ETM:** záznam toku instrukcí a pokrytí kódu [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98). Breakpoint ukáže jen stav v jednom okamžiku.

**📝 Vysvětlení**

Trace sleduje program **za běhu bez zastavení** jádra [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98). To je zásadní u real-time systému, kde zastavení změní chování (motor, komunikace) *[vlastní úvaha]*.

- **ITM/SWO:** textová trasa jediným pinem, s časovými značkami a bez zdržení jádra. Nadstavba SWV živě sleduje proměnné, profiluje a trasuje výjimky [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98).
- **ETM:** instrukční trasa. Umožňuje rekonstruovat tok programu a doložit pokrytí kódu [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101).

Breakpoint program zastaví, ukáže tedy jen stav v jednom okamžiku a naruší časování [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98).

### 4. Semihosting vs. RTT

> **⚡ Rychlá odpověď**
>
> - **Semihosting:** každé volání zastaví jádro, proto jen při ladění [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 99]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=99).
> - **RTT:** zápis do kruhového bufferu v RAM, sonda ho průběžně vyčítá bez zastavení jádra; použitelné i za provozu [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 99]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=99).

**📝 Vysvětlení**

- **Semihosting:** `printf`, `scanf` i práci se soubory vyřídí debugger na hostiteli. Každé volání **zastaví jádro**, takže patří jen do ladění, nikdy do provozu [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 99]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=99). Jádro se zastavuje instrukcí `BKPT`; bez připojeného debuggeru program skončí v HardFault *[mimo podklady předmětu]*.
- **RTT (Real-Time Transfer, SEGGER):** data se zapisují do kruhového bufferu v RAM, který sonda průběžně čte **bez zastavení jádra**. Je použitelný i za provozu [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 99]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=99), [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89).

### 5. Analýza HardFault

> **⚡ Rychlá odpověď**
>
> 1. Podle `EXC_RETURN` urči zásobník (MSP/PSP) [[27, s. 41]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=41) a z odloženého rámce přečti **PC** [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[1, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=88), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101).
> 2. Přečti **CFSR** (příčina) [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101), HFSR a `MMFAR`/`BFAR` (adresa dat) [[27, s. 44]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=44).
> 3. PC dohledej v souboru `.map` [[1, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=88), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101).

**📝 Vysvětlení**

1. V handleru zjistit, který zásobník byl aktivní (hodnota `EXC_RETURN` v LR: bit 2 = 0 je MSP, 1 je PSP) [[27, s. 41]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=41), a přečíst **odložený rámec** (R0–R3, R12, LR, PC, xPSR): `sp[6]` je **PC**, adresa chybující instrukce [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101), `sp[5]` je LR, tedy odkud byla funkce volána *[vlastní úvaha]*.
2. Přečíst **registry chyb v SCB:**
- `CFSR` (UFSR/BFSR/MMFSR) říká **příčinu** [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101): dělení nulou, nezarovnaný přístup, neplatná instrukce, chyba sběrnice, porušení MPU [[27, s. 42]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=42), [[27, s. 43]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=43), [[27, s. 44]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=44),
- `HFSR` (bit FORCED = chyba eskalovaná na HardFault) [[27, s. 42]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=42), [[27, s. 43]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=43),
- `MMFAR` / `BFAR` = **adresa dat**, která chybu způsobila [[27, s. 44]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=44), pokud je nastavený bit platnosti [[27, s. 246]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=246), [[27, s. 247]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=247).
3. Adresu PC dohledat v souboru `.map` a najít řádek zdroje [[1, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=88), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101); rychleji to udělá nástroj `addr2line` *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=86), [[1, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=87), [[1, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=88)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=96), [[4, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=97), [[4, s. 98]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=98), [[4, s. 99]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=99), [[4, s. 101]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=101)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=89)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 41]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=41), [[27, s. 42]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=42), [[27, s. 43]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=43), [[27, s. 44]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=44), [[27, s. 246]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=246), [[27, s. 247]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=247)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
