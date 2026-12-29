# MAM 2025 – otázky a příklady s odpověďmi

Soubor „MAM 2025 Otázky, příklady“ (P. Skalický, katedra radioelektroniky, 21 stran) odkazuje přímo stránka zkoušky jako přípravu [[15]](https://cw.fel.cvut.cz/wiki/courses/amp_mam/exam/start). Řešení registrů, multiplexerů, sériové obsluhy a pamětí je v něm [[46, s. 18–21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=18), **odpovědi na teorii a na čísla v něm nejsou**, ty jsou vypracované zde.

> [!warning] Odkud jsou odpovědi
>
> U každé odpovědi je číslo zdroje. Odpovědi se značkou „mimo podklady předmětu“ jsou z obecných znalostí, ověř si je.

---

## A. Teoretické otázky

### Procesor a program (1–9)

1. **Proč mají některé procesory kromě priority i úrovně priority?** Úroveň (preempční priorita) rozhoduje, zda smí přerušení přerušit jinou běžící ISR. Podpriorita rozhoduje jen o pořadí, když čeká víc přerušení stejné úrovně [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
2. **V jaké paměti a s jakým přístupem může být interpretovaný program?** V libovolné paměti, kterou umí interpret číst jako data: Flash, RAM, EEPROM, externí sériová paměť, SD karta. Nemusí být v programovém prostoru. Skoky vyžadují přístup na libovolnou adresu, při sekvenčním médiu si interpret program načte do RAM *[mimo podklady předmětu]*. Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
3. **Princip SIMD** umožňuje jednou instrukcí zpracovat více dat naráz [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149). Uplatňuje se v DSP a multimédiích, na Cortex-M4 instrukcí `SMLAD` [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207); dále NEON, Helium, SSE/AVX, GPU *[mimo podklady předmětu]*. Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
4. **Čím se liší VLIW od běžného signálového procesoru?** Jedno velmi dlouhé instrukční slovo obsahuje operace pro několik jednotek a paralelismus plánuje **překladač**. Běžný DSP má jednu instrukci MAC s paralelními přesuny dat *[mimo podklady předmětu]*. Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
5. **Obvodový řadič ze dvou obvodů** se skládá z **kombinační logiky** (následující stav, výstupy) a **stavového registru** (klopné obvody) [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
6. **Čítač** je logický **sekvenční** obvod, který s aktivní hranou hodin mění stav a tím počítá impulzy [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=6). Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
7. **Zásobník ARM** se při plnění pohybuje **k nižším adresám** a SP ukazuje na **poslední uloženou** položku (full descending) [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[27, s. 15]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=15). Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
8. **Lze otestovat potřebnou hloubku zásobníku?** Ano: zásobník se předem vyplní vzorem (např. `0xA5A5A5A5`) a po běhu se najde nejvzdálenější přepsané slovo (high-water mark). K nejhlubšímu řetězu volání připočti rámec přerušení [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183). Staticky přes `-fstack-usage` a strom volání *[mimo podklady předmětu]*. Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
9. **Jak ARM získá 32bitovou konstantu nebo adresu, když má instrukce nejvýš 32 bitů?** Z tabulky konstant za kódem (literal pool): `LDR Rx, [PC, #offset]`, nebo dvojicí `MOVW` + `MOVT` po 16 bitech [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[8, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=39). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).

### Procesor a program (10–18)

10. **Co se ukládá při předání řízení jiné úloze?** Kontext: registry R0–R12, SP (PSP), LR, PC, xPSR, u úlohy s FPU i registry FPU. R0–R3, R12, LR, PC a xPSR uloží hardware, zbytek RTOS [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
11. **Na co převede kompilátor program?** Na strojový kód cílového procesoru (přes assembler do objektových souborů, které spojí linker) [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[4, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=13). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
12. **Co lze zjistit ze strojového kódu?** Zpětně instrukce (disassemblerem), ale jen když je znám typ procesoru. Komentáře, názvy proměnných a typy ne *[vlastní úvaha]*. Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
13. **Dva multiplatformní jazyky** (soubor beží beze změny): Java (bytecode) a Python; také JavaScript nebo C# *[mimo podklady předmětu]*. Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
14. **Program bez operačního systému** musí běžet v **nekonečné smyčce**, z `main` se nesmí vrátit [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173). Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
15. **Jaké adresové prostory procesoru znáš?** Programový, datový, vstupně-výstupní, případně prostor registrů *[mimo podklady předmětu]*. ARM Cortex-M má jeden 32bitový prostor 4 GB, sdílí ho paměť i periferie [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60), [[5, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=7). Harvardská architektura má instrukce a data oddělené [[8, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=14). Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
16. **Minimální počet adresových sběrnic DSP:** dvě (program a data, harvardská architektura); pro MAC v jednom taktu tři: program a dvě datové (X, Y) *[mimo podklady předmětu]*. Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
17. **Proč a jak urychlit vstup do přerušovací rutiny?** Dát ISR vysokou prioritu [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), zkracovat kritické sekce (maskování přerušení na jednotky instrukcí) [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), využít tail-chaining a late-arrival [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), nepoužívat FPU v ISR (lazy stacking) [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208). Dát ISR i vektorovou tabulku do RAM bez wait states *[vlastní úvaha]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
18. **Nejrychlejší komunikace mezi procesory:** sdílená paměť, signalizace krátkou zprávou nebo přerušením (mailbox) [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163). Mezi samostatnými čipy dvoubránová paměť nebo paralelní FIFO *[mimo podklady předmětu]*. Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).

### Paměti

19. **Zápis bajtu do EEPROM trvá jednotky** milisekund (CAT24C256 max. 5 ms) [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
20. **Kdy se používá stránkování?** Když je paměť větší než adresový prostor sběrnice. Horní bity adresy drží registr stránky *[mimo podklady předmětu]*. Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
21. **Kolik zápisů umožní OTP EPROM?** Jeden (jednorázově programovatelná paměť) [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238), [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
22. **Čím se liší zápis do SRAM a DRAM?** SRAM překlopí klopný obvod (dvojici invertorů) přes přístupové tranzistory [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=9), stačí adresa a pulz WE a obsah drží do vypnutí. DRAM nabíjí kondenzátor, adresa jde nadvakrát (RAS, CAS) *[mimo podklady předmětu]* a obsah se musí obnovovat (refresh) [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
23. **Buňka SRAM** má **6** tranzistorů [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=9) (DRAM jeden a kondenzátor *[mimo podklady předmětu]*). Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
24. **RRAM** uchovává 0 a 1 jako **odpor** dielektrika (vodivá cesta se vytvoří, nebo zruší) *[mimo podklady předmětu]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
25. **Ukládání každou 1 ms, data mají přežít vypnutí:** FRAM nebo MRAM, případně SRAM zálohovaná baterií *[mimo podklady předmětu]*. EEPROM a Flash ne: jsou pomalé a mají omezený počet zápisů. CAT24C256 vydrží 1 000 000 cyklů a zápis trvá až 5 ms [[24, s. 2]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=2), [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3), při 1 ms je milion zápisů hotový za 17 minut *[vlastní výpočet]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
26. **Flash v procesorovém systému slouží jako** paměť programu, konstant a tabulek, konfigurace (emulace EEPROM) a pro bootloader [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
27. **Mohou být RAM a Flash ve stejném adresovém prostoru?** Ano, když mají různé rozsahy adres a dekodér aktivuje vždy jen jedno `CE`; výstupy musí být třístavové [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20), [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
28. **Čtyřfázový zápis do datového prostoru:** 1. nastav adresu (a CE), 2. vystav data, WR ↓, 3. WR ↑ (paměť zapíše), 4. uvolni data a adresu. Data i adresa musí být platné kolem náběžné hrany WR [[46, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=21). Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).

![Časování zápisu do paměti RAM](magistr/B2M37AMP/img/mam-zapis-ram.svg)

*Překresleno podle řešení* [[46, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=21)*.*

### Brány, přerušení a periferie

29. **Co lze nastavit u pinu ARM?** Režim (vstup, výstup, alternativní funkce, analog), push-pull/open-drain [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), rychlost, pull-up/pull-down [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23), číslo alternativní funkce [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[3, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=27), zámek konfigurace [[22, s. 152]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=152). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
30. **Lze na pin připojit libovolnou alternativní funkci?** Ne, jen ty, které má pin v tabulce AF datového listu [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
31. **Lze vnější přerušení na libovolném vývodu?** Ano, na kterémkoli GPIO, ale linka je dána číslem pinu a obslouží jen jeden port [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
32. **Přerušení na PA0 a PC0 současně?** Ne, oba patří lince EXTI0 a multiplexer vybere jediný port. Každý samostatně ano [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
33. **Bit-banding (alias)** umožní měnit jeden bit v RAM nebo periferii **jediným atomickým zápisem** slova: $alias = base + byte\_offset \cdot 32 + bit \cdot 4$ [[2, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62). Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
34. **Připojení relé na výstup:** přes tranzistor (NPN nebo N-MOS) s odporem v bázi/hradle, k cívce antiparalelně dioda *[mimo podklady předmětu]*. Pin snese nejvýš 25 mA [[23, s. 59]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=59) a napěťová špička cívky by ho zničila. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
35. **Pulzně šířkový modulátor** slouží k řízení výkonu (motor, LED, měnič) nebo jako DAC s dolní propustí [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
36. **Periferie navázané na časovač:** PWM, Input Capture, Output Compare [[1, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=39), vstup enkodéru, spouštění ADC a DAC, žádosti DMA, další časovače (TRGO) [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), [[3, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=60). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
37. **Komparační systém** slouží k porovnání čítače s registrem CCR: přesně časované události a PWM [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[3, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=51). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
38. **Lze při 100 MHz generovat změny od 15 ns do ∞?** Přesně 15 ns ne: vše je násobek taktu 10 ns, tedy 10, 20, 30 ns, a dolní mez určuje i doba zápisu do GPIO. Horní mez není, delší časy se dopočítají softwarově *[vlastní výpočet]*. Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
39. **Kapacitní tlačítko** se skládá z vodivé plošky (elektrody) pod izolací a obvodu, který měří změnu kapacity po přiblížení prstu *[mimo podklady předmětu]*. Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
40. **Tlačítko s Hallovou sondou** potřebuje magnet v hmatníku, Hallovu sondu (nejlépe s komparátorem a hysterezí) a pull-up, když má sonda otevřený kolektor *[mimo podklady předmětu]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
41. **Znakový LCD (HD44780):** nejméně 6 výstupů (RS, E, D4–D7, R/W na zem). Se čtením příznaku zaneprázdnění 7 vodičů: 3 výstupní (RS, R/W, E) a 4 obousměrné *[mimo podklady předmětu]*. Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
42. **Nejméně pinů pro číslice 0–9 na 7segmentu jednou instrukcí:** 4 s dekodérem BCD (74HC4511), bez něj 7 *[mimo podklady předmětu]*. Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
43. **Kolik 4bitových výstupních bran z jedné 8bitové?** 4 bity jsou data, 4 zápisové signály: přímo **4** brány, s dekodérem 4→16 až **15** (jeden kód je klidový). Omezuje to počet volných řídicích vývodů a zatížení vodičů. Sériově (595) je počet bran prakticky neomezený, cenou je rychlost *[vlastní úvaha]*. Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
44. **Jak zapojit vstupní/výstupní bránu do systému?** Výstup jako registr (273, 374) s hodinami z dekodéru adres a WR [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11), vstup jako třístavový budič (244, 374) s `/OE` z dekodéru a RD [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8). Nebo sériově přes 165/595 [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13), [[21, s. 12]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=12) či I²C expandér *[mimo podklady předmětu]*. Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
45. **Správná synchronizace asynchronních dat:** dva klopné obvody D za sebou taktované hodinami přijímače; pro vícebitová data handshake nebo asynchronní FIFO [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).

### Watchdog a sběrnice

46. **Interní watchdog je nulován** programem: zápisem klíče `0xAAAA` do `IWDG->KR` [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63), u WWDG zápisem do `CR` v okně [[22, s. 428]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=428). Otázka: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2).
47. **Je vhodné nulovat watchdog v přerušení?** Ne. Přerušení časovače běží dál, i když se hlavní program zasekl, watchdog by chybu zakryl. Nuluje se z hlavní smyčky po kontrole všech úloh [[11, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=86), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198). Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
48. **ARM (STM32) obsahuje watchdog** nezávislý (IWDG) a okénkový (WWDG) [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62). Otázka: [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4).
49. **Kolik podřízených na RS-485?** Standardně 32 jednotkových zátěží [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), tedy vysílač a 31 dalších. S přijímači 1/8 zátěže až 256 uzlů *[mimo podklady předmětu]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
50. **Čím se liší 8bitová a 9bitová multiprocesorová komunikace?** Devátý bit rozlišuje **adresu (1) a data (0)**. Přijímače spí, probudí je jen adresa a dál poslouchá jen oslovený. U 8 bitů musí všechny uzly číst a rozebírat každý bajt *[mimo podklady předmětu]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
51. **Microwire a SPI:** Microwire je předchůdce od National, typicky pro EEPROM [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126): pevný mód hodin, half-duplex, CS aktivní v 1 [[7, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=17). SPI má čtyři módy (CPOL, CPHA) [[7, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=14), je full-duplex [[7, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=13) a CS má aktivní v 0. Otázka: [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5).
52. **LIN** komunikuje na vzdálenost asi **40 m** po **jednom vodiči** (a zemi), do 20 kbit/s [[7, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=63). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
53. **Umožňuje I²C současné vysílání dvou procesorů?** Ano, sběrnice je multi-master [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127). Arbitráž je nedestruktivní: kdo vyšle 1 a vidí 0, přestane [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[7, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=23). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).

### Čísla

54. **11101001b ve dvojkovém doplňku** = $233 - 256 = -23$ *[vlastní výpočet]*. Otázka: [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3).
55. **Dělení čísla se znaménkem 32** odpovídá **aritmetickému** posunu **vpravo** o **5** bitů. U záporných čísel se zaokrouhluje k $-\infty$, kdežto dělení v C k nule: `-1 >> 5` je −1, `-1 / 32` je 0 [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).
56. **Špatný součet dvou čísel ve dvojkovém doplňku** hlásí příznak **V** (overflow). C platí pro čísla bez znaménka [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150). Otázka: [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20), [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[1, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=39), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=47), [[1, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [[1, s. 46]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=51), [[1, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=52), [[1, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53), [[1, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=55), [[1, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57), [[1, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=60), [[1, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=91), [[1, s. 87]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=92), [[1, s. 89]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=94), [[1, s. 121]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126), [[1, s. 122]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=127), [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 148]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=153), [[1, s. 158]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=163), [[1, s. 168]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=173), [[1, s. 172]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=177), [[1, s. 175]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=180), [[1, s. 178]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=183), [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[1, s. 200]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205), [[1, s. 202]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=207), [[1, s. 203]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208), [[1, s. 233]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=238)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=6), [[2, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=9), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60), [[2, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=62)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=23), [[3, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=27), [[3, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=37), [[3, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41), [[3, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=51), [[3, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=57), [[3, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=60)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=13)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=7)
- [7] VÍTEK, S. *Přednáška 6: Přístrojové sběrnice*: [[7, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=13), [[7, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=14), [[7, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=17), [[7, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=23), [[7, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=45), [[7, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=63)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=14), [[8, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=39)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=45)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63), [[11, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=86)
- [14] VÍTEK, S. *Přednáška 13: Bezpečnost embedded zařízení*: [[14, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec13-2026.pdf&page=53)
- [16] TEXAS INSTRUMENTS. *SNx4HC273*: [[16, s. 11]](https://www.ti.com/lit/ds/symlink/sn74hc273.pdf#page=11)
- [17] TEXAS INSTRUMENTS. *SNx4HC374*: [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8)
- [21] TEXAS INSTRUMENTS. *SNx4HC595*: [[21, s. 12]](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf#page=12)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 152]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=152), [[22, s. 428]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=428)
- [23] STMICROELECTRONICS. *STM32F401xD STM32F401xE*: [[23, s. 45]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=45), [[23, s. 59]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401re_datasheet.pdf#page=59)
- [24] ONSEMI. *CAT24C256*: [[24, s. 2]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=2), [[24, s. 3]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=3)
- [26] TEXAS INSTRUMENTS. *SNx4HC165*: [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 15]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=15)
- [46] SKALICKÝ, P. *MAM 2025: Otázky, registry, paměti, čísla*: [[46, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=2), [[46, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=3), [[46, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=4), [[46, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=5), [[46, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=6), [[46, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## B. Registry, posuvné registry a multiplexery

### B1. Zápis 56h

`56h = 0101 0110b`, tedy D7…D0 = 0 1 0 1 0 1 1 0 *[vlastní výpočet]*. Zadání [[46, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=8), postup v tabulce podle řešení [[46, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=18).

| Obvod | Postup | Kdy se zapíše |
|---|---|---|
| 74373 (latch) | data na D, G = 1, G = 0, pak data smím změnit; `/OC` = 0 | sestupná hrana G |
| 74374 (registr) | data na D, CLK 0→1; `/OC` = 0 | náběžná hrana CLK |
| 74164 (sériově → paralelně) | 8× bit na A = B a hrana CLK, MSB první, `/CLR` = 1 | každá náběžná hrana |
| 74165 (paralelně → sériově) | data na A–H, SH/LD = 0 a zpět 1, pak 8× CLK | úroveň LD = 0 |

![Zápis 56h do 74164](magistr/B2M37AMP/img/mam-zapis-164.svg)

*Překresleno podle řešení* [[46, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=18), [[46, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=20)*. Funkce obvodů:* [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8), [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8), [[25, s. 14]](https://www.ti.com/lit/ds/symlink/sn74hc164.pdf#page=14), [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13)*.*

**Odstupy:** data stabilní aspoň $t_{su}$ před a $t_h$ po aktivní hraně, pulz dlouhý aspoň $t_W$ [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8). U 74HC164 je to při 4,5 V 20, 5 a 16 ns [[25, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc164.pdf#page=8), čísla pro ostatní obvody jsou v tabulce v [praktických příkladech](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fprakticke-priklady.md). U 165 je vstup A u nás bit 0 a H bit 7, takže H (MSB) vychází první [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13).

### B2. Multiplexery

- **74151** (8→1, dvoustavový): 3 bity adresy A, B, C, na výstupu Y jeden bit. Procesor přečte 8 vstupů osmi kroky po jednom pinu [[46, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=19).
- **74153** (2× 4→1, dvoustavový) a **74253** (totéž, třístavový): adresa A, B je společná, za krok se čtou 2 bity [[46, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=8), [[46, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=19).
- **74257** (4× 2→1, třístavový): signál A/B vybere čtveřici, za dva kroky se čte 8 bitů po 4 vodičích [[46, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=19).

**Dvoustavové výstupy** musí mít každý vlastní pin procesoru, spojit je nelze (zkrat 0 proti 1). **Třístavové** lze spojit na sběrnici, když je v každém okamžiku povolen jediný (`/G`) [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20).

**Proč nelze spojit výstupy 1Y–4Y obvodu 74257?** Ptá se na to řešení [[46, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=19), odpověď v něm není. Povolení `/G` je společné pro všechny čtyři výstupy, jsou tedy aktivní zároveň a zkratovaly by se. U 74253 to jde, protože každá polovina má vlastní `1G` a `2G`: spojením 1Y a 2Y a střídáním `G` vznikne multiplexer 8→1 *[vlastní úvaha]*.

> [!note] Pozor na obrázek řešení
>
> Na s. 19 je třístavové spojení nakreslené s popiskem 74AHCT**153**. Ten má dvoustavové výstupy; tabulka se stavem Z odpovídá 74**253** ze zadání [[46, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=8), [[46, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=19).

### B3. Sériová obsluha v C

**74164, vyslání 56h (MSB první)**, zadání [[46, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=9), postup podle řešení [[46, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=20):

```c
/** Vysune bajt do 74164.
 *  x = data, MSB prvni. Nic nevraci. */
void zapis164(uint8_t x)
{
    CLK(0);
    for (int i = 0; i < 8; i++) {
        // data pred hranou (t_su)
        AB((x & 0x80) ? 1 : 0);
        // posun na nabezne hrane
        CLK(1); CLK(0);
        x <<= 1;
    }
}
```

**74165, čtení SER, A až H (9 bitů)**, zadání [[46, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=9), postup podle řešení [[46, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=20):

```c
/** Precte 9 bitu ze 74165.
 *  Vraci H (bit 8) az A (bit 1)
 *  a SER (bit 0). */
uint16_t cti165(void)
{
    uint16_t v = 0;
    CLK(0);
    // paralelni nacteni, H je hned na QH
    LD(0); LD(1);
    for (int i = 0; i < 9; i++) {
        // NEJDRIV cist,
        v = (v << 1) | QH();
        // potom posunout
        CLK(1); CLK(0);
    }
    return v;
}
```

![Čtení devíti bitů ze 74165](magistr/B2M37AMP/img/mam-cteni-165.svg)

*Překresleno podle řešení* [[46, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=18), [[46, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=20)*. Funkce obvodů:* [[25, s. 14]](https://www.ti.com/lit/ds/symlink/sn74hc164.pdf#page=14), [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13)*.*

Pro 56h a SER = s vyjde $v = 2 \cdot 56h + s$ = `0xAC` nebo `0xAD`. Proměnná musí mít aspoň 9 bitů. Vstup INH (15) je na GND *[vlastní výpočet podle* [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13)*]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20)
- [17] TEXAS INSTRUMENTS. *SNx4HC374*: [[17, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc374.pdf#page=8)
- [18] TEXAS INSTRUMENTS. *CDx4HC373*: [[18, s. 8]](https://www.ti.com/lit/ds/symlink/cd74hc373.pdf#page=8)
- [25] TEXAS INSTRUMENTS. *SNx4HC164*: [[25, s. 8]](https://www.ti.com/lit/ds/symlink/sn74hc164.pdf#page=8), [[25, s. 14]](https://www.ti.com/lit/ds/symlink/sn74hc164.pdf#page=14)
- [26] TEXAS INSTRUMENTS. *SNx4HC165*: [[26, s. 13]](https://www.ti.com/lit/ds/symlink/sn74hc165.pdf#page=13)
- [46] SKALICKÝ, P. *MAM 2025: Otázky, registry, paměti, čísla*: [[46, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=8), [[46, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=9), [[46, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=18), [[46, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=19), [[46, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## C. Paměti

### C1. Čtení z Flash AT29C512, adresa 5A7h

`5A7h = 0000 0101 1010 0111b`: v 1 jsou A0, A1, A2, A5, A7, A8, A10, ostatní 0 *[vlastní výpočet]*. `/WE` = 1. Postup: adresa → `/CE` = 0 → `/OE` = 0 → po přístupové době číst O0–O7 → `/OE` = 1, `/CE` = 1. Zadání [[46, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=12), postup podle řešení [[46, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=21).

### C2. Zápis BEh do RAM 62256 na adresu 13DCh

`13DCh = 001 0011 1101 1100b` (15 bitů): v 1 jsou A2, A3, A4, A6, A7, A8, A9, A12. `BEh = 1011 1110b`: D6 = 0 a D0 = 0, ostatní 1 *[vlastní výpočet]*. `/OE` = 1 po celou dobu. Adresa → `/CE` = 0 → data → `/WE` = 0 → `/WE` = 1 (**zápis**) → `/CE` = 1. Zadání [[46, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=12), postup podle řešení [[46, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=21). Průběh je na obrázku u otázky 28.

### C3. Přístupový systém

Zadání: [[46, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=12), [[46, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=13). **40 000 uživatelů × 20 B = 800 000 B** (781 KiB), k tomu rezerva a příznak platnosti. Nároky: energeticky nezávislá paměť, přepis jednotlivých záznamů, vyhledání do 0,3 s *[vlastní úvaha]*.

- **Paměť:** sériová nebo paralelní Flash 1 MB a víc (aspoň 8 Mbit). Čte se rychle a stojí málo. Maže se ale po sektorech, takže nové záznamy se připisují a vyřazené jen označí (zápis nul bez mazání); občas se sektor přeskládá přes RAM *[mimo podklady předmětu]*.
- **Lineární hledání:** 800 000 B za 0,3 s znamená číst aspoň 2,7 MB/s. SPI na 25 MHz dá asi 3,1 MB/s, to je na hraně. I²C EEPROM na 400 kHz (asi 44 kB/s) by potřebovala 18 s *[vlastní výpočet; 400 kHz podle* [[24, s. 1]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=1)*]*.
- **Lépe:** záznamy seřazené podle identifikace a půlení intervalu. $\log_2 40\,000 \approx 15{,}3$, tedy nejvýš **16 porovnání po 20 B**, to je i na I²C hluboko pod 0,3 s. Vkládání řeší index v RAM (2 B na uživatele = 80 kB) nebo hešovací tabulka *[vlastní úvaha]*.

**Zdroje k otázce**

- [24] ONSEMI. *CAT24C256*: [[24, s. 1]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cat24c256-d.pdf#page=1)
- [46] SKALICKÝ, P. *MAM 2025: Otázky, registry, paměti, čísla*: [[46, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=12), [[46, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=13), [[46, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## D. Čísla

### D1. Co znamená 1000 0101b?

*Všechny hodnoty v tabulce: [vlastní výpočet]. Zadání:* [[46, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=15)

| Vyjádření | Výpočet | Hodnota |
|---|---|---|
| bez znaménka | 128 + 5 | 133 |
| znaménko a absolutní hodnota | −(5) | **−5** |
| s posunem o polovinu intervalu | 133 − 128 | **+5** |
| jednotkový doplněk | −(0111 1010b) | **−122** |
| dvojkový doplněk | 133 − 256 | **−123** |
| BCD | 8 a 5 | **85** |
| 0000 0101b s posunem | 5 − 128 | **−123** |

### D2. Pohyblivá čárka IEEE 754 (32 bitů)

$x = (-1)^s \cdot 1{,}f \cdot 2^{e-127}$ [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13), [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204). Pozor, zadání uvádí **nejdřív exponent**, znaménko je první bit druhé skupiny (norma se v zadání jmenuje chybně 768 [[46, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=15)). Hodnoty v tabulce jsou *[vlastní výpočet]*.

| Exponent | s, zlomek | Výpočet |
|---|---|---|
| 1000 0000 = 128 | 1, 1100… | $-1{,}75 \cdot 2^1$ |
| 1000 0011 = 131 | 0, 0000… | $1 \cdot 2^4$ |
| 0111 1111 = 127 | 1, 0000… | $-1 \cdot 2^0$ |
| 0111 1110 = 126 | 1, 1000… | $-1{,}5 \cdot 2^{-1}$ |

| Výpočet | Hodnota | Zápis v paměti |
|---|---|---|
| $-1{,}75 \cdot 2^1$ | **−3,5** | `0xC0600000` |
| $1 \cdot 2^4$ | **16** | `0x41800000` |
| $-1 \cdot 2^0$ | **−1** | `0xBF800000` |
| $-1{,}5 \cdot 2^{-1}$ | **−0,75** | `0xBF400000` |

### D3. Programy 1 a 2: součet a součet v BCD

Zadání programů 1 až 7: [[46, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=16).

**1. Součet dvou 16bitových čísel.** Výsledek má až 17 bitů *[vlastní výpočet]*.

```c
/** Secte dve 16bitova cisla bez znamenka.
 *  a, b = scitance. Vraci 17 bitu. */
uint32_t soucet16(uint16_t a, uint16_t b) {
    return (uint32_t)a + b;
}
```
```asm
; a v R0, b v R1 (AAPCS), vysledek v R0
soucet16:  ADD  R0, R0, R1
           BX   LR
```

**2. Součet v BCD** (4 číslice). Číslice nad 9 se opravuje přičtením 6. Trik: přičti šestky předem a tam, kde přenos nevznikl, je zase odečti *[vlastní úvaha]*.

```c
/** Secte dve 4mistna BCD cisla.
 *  Vraci BCD soucet (az 5 cislic). */
uint32_t soucet_bcd(uint32_t a, uint32_t b)
{
    uint32_t t = a + 0x6666u;
    uint32_t s = t + b;
    // cislice, kde prenos nevznikl
    uint32_t bez = ~(s ^ t ^ b) & 0x11110u;
    // odecti tam 6
    return s - ((bez >> 2) | (bez >> 3));
}
```
```asm
soucet_bcd: MOVW R2, #0x6666
            ADD  R0, R0, R2     ; t = a + 6666h
            EOR  R3, R0, R1     ; t ^ b
            ADD  R0, R0, R1     ; s = t + b
            EOR  R3, R3, R0
            MVN  R3, R3
            MOVW R2, #0x1110
            MOVT R2, #0x0001
            ; mista bez prenosu
            AND  R3, R3, R2
            LSR  R2, R3, #2
            ORR  R2, R2, R3, LSR #3
            SUB  R0, R0, R2
            BX   LR
```

Kontrola: `0x4567 + 0x5678` dá `0x10245` (4567 + 5678 = 10 245). Ověřeno na 20 000 náhodných dvojicích *[vlastní výpočet]*.

### D3. Programy 3 až 5: násobení

**3. Násobení bez znaménka** [[46, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=16): výsledek má 32 bitů [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150).

```c
/** Vynasobi dve 16bitova cisla.
 *  a, b = cinitele bez znamenka.
 *  Vraci 32bitovy soucin. */
// pretypovat PRED nasobenim
uint32_t nasob(uint16_t a, uint16_t b) {
    return (uint32_t)a * b;
}
```
```asm
nasob:     MUL  R0, R0, R1
           BX   LR
```

**4. a 5. Násobení 2,125** [[46, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=16)**.** $2{,}125 = 17/8 = 2 + \frac18$ *[vlastní výpočet]*.

```c
/** x * 2,125 nasobenim (17/8).
 *  Vraci celou cast (az 18 bitu). */
uint32_t k_nasob(uint16_t x) {
    return ((uint32_t)x * 17u) >> 3;
}
/** x * 2,125 posuny (2x + x/8).
 *  Vraci celou cast (az 18 bitu). */
uint32_t k_posun(uint16_t x) {
    return ((uint32_t)x << 1) + (x >> 3);
}
```
```asm
k_posun:   LSR  R1, R0, #3
           ADD  R0, R1, R0, LSL #1
           BX   LR
```

Pro $x = 1000$ vyjde 2125, pro 65 535 vyjde 139 261 (přesně 139 261,875). Výsledek se do 16 bitů nevejde *[vlastní výpočet]*.

### D3. Úlohy 6 a 7: mantisa a čítač s displejem

**6. Kolik bitů na mantisu a exponent?** Zadání [[46, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=16) čtu jako 4 platné desetinné číslice a rozsah $10^{-3}$ až $10^{3}$ *[vlastní úvaha]*:

**Mantisa:** musí rozlišit $10^4$ hodnot.

$$n = \log_2 10^4 = 13{,}3$$

Zaokrouhlím nahoru: **14 bitů** (+ 1 znaménko) *[vlastní výpočet]*.

**Exponent:** rozsah $10^{-3}$ až $10^3$ převedu na mocniny dvou.

$$\log_2 10^3 = 9{,}97 \approx 10$$

Potřebuji mocniny −10 až +10, to je 21 hodnot.

$$2^4 = 16 < 21 \le 2^5 = 32$$

Vychází **5 bitů** *[vlastní výpočet]*.

Celkem 20 bitů včetně znaménka, prakticky 24 *[vlastní úvaha]*.

**7. Čítač × šestimístná konstanta, displej 6 míst** [[46, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=16)

1. **Čítač** *[vlastní výpočet]*:
   - 6 míst displeje znamená čísla do $10^6$
   - $2^{19} = 524\,288$ nestačí, $2^{20} = 1\,048\,576$ stačí → **20 bitů**
   - s nejmenší konstantou 0,00001 musí dojít až k $10^{11}$; $\log_2 10^{11} = 36{,}5$ → **37 bitů**
2. **Aritmetika** *[vlastní výpočet]*:
   - konstanta se uloží jako celé číslo 0–999 999 (20 bitů) a zvlášť počet desetinných míst
   - délky činitelů se sčítají: $20 + 20 =$ **40 bitů**, prakticky `uint64_t`
   - vlastní pohyblivá čárka potřebuje mantisu aspoň 20 bitů a malý desítkový exponent
3. **Číslice:** součin vyděl mocninou 10 podle zadané polohy desetinné tečky (se zaokrouhlením), pak šestkrát `cislice = n % 10; n /= 10;`. Bez dělení postupným odečítáním mocnin deseti nebo algoritmem double-dabble. Číslice jdou přes tabulku segmentů na displej *[vlastní úvaha]*.

Oficiální řešení části D v souboru není, postupy výše jsou vlastní *[vlastní úvaha]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 145]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=150), [[1, s. 199]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=13)
- [46] SKALICKÝ, P. *MAM 2025: Otázky, registry, paměti, čísla*: [[46, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=15), [[46, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/mam_2025-otazky_registry_pameti_cisla.pdf&page=16)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
