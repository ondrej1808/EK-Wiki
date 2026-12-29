# Skripta 1: Od klopného obvodu k procesoru

Otázky jsou kontrolní otázky ze skript [[1, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=37), [[1, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=38), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Setup/hold:** data musí být stabilní $t_{su}$ před a $t_h$ po hraně [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=8). $T_{min} = t_{cq} + t_{logika} + t_{su}$, $f_{max} = 1/T_{min}$ [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10). Porušení holdu nejde opravit nižší frekvencí [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).
> - **Metastabilita** vzniká při asynchronním vstupu. Obrana: dva klopné obvody D za sebou. Snižuje pravděpodobnost, neodstraní ji [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11), [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[2, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13).
> - **Automat** = stavový registr + logika následujícího stavu + výstupní logika. Moore: výstup závisí jen na stavu. Mealy: i na vstupu, reaguje o takt dřív, ale přenáší zákmity [[1, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=13), [[1, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=14), [[2, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=17).
> - **Řadič:** obvodový (hradla, rychlý, RISC), nebo mikroprogramový (paměť mikroinstrukcí, snadno měnitelný, CISC) [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=41).
> - **Datová cesta:** registry sdílejí sběrnici přes třístavové výstupy. Řadič vybírá jeden zdroj (OE) a cíle (LD), výpočet dělá ALU [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20), [[2, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=42).
> - **Cyklus procesoru:** fetch → decode → execute → writeback [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[2, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=45). Synchronní návrh má globální hodiny, asynchronní handshake (req/ack) [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49).
> - **Zásobník** je LIFO; na ARM roste k nižším adresám a SP ukazuje na poslední uloženou položku [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[2, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=36).
> - **Cortex-M:** R0–R12, SP (MSP/PSP), LR, PC, xPSR. Thread a Handler mode. Jednotný adresní prostor 4 GB, periferie jsou adresy (memory-mapped) [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57), [[2, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=58), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60).

---

## 1.1 Číslicové obvody, hodiny a časování

### 1. Kombinační vs. sekvenční obvod; proč je čítač sekvenční?

> **⚡ Rychlá odpověď**
>
> - **Kombinační:** výstup závisí jen na okamžitých vstupech, nemá paměť (hradla, multiplexor, sčítačka) [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=6).
> - **Sekvenční:** má vnitřní stav, výstup závisí na vstupech i historii [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=6).
> - **Čítač** je sekvenční, protože si musí pamatovat, kolik napočítal [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7).
> - **Výstupní funkce:** kombinační $y = f(x)$; sekvenční $y = f(x, z)$ a příští stav $z' = g(x, z)$ [[1, s. 1]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6), [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=7).

**📝 Vysvětlení**

**Kombinační obvod** má výstup daný jen okamžitými vstupy: $y = f(x)$. Nemá paměť. Příklady jsou hradla, multiplexor, sčítačka a dekodér [[1, s. 1]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6), [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=6), [[2, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=7).

**Sekvenční obvod** má vnitřní stav $z$ (paměť, klopné obvody), takže výstup závisí na vstupech i na historii: $y = f(x, z)$, příští stav $z' = g(x, z)$ [[1, s. 1]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6), [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=7).

Čítač je nutně sekvenční. Týž hodinový pulz ho vede pokaždé do jiného stavu, protože si musí pamatovat, kolik pulzů napočítal [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7). Bez paměti by vracel stále stejný výstup [[2, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=7).

### 2. Proč se stav mění jen na hraně hodin; hazardy, determinismus

> **⚡ Rychlá odpověď**
>
> Kombinační cesty mají různá zpoždění, takže před ustálením vznikají **hazardy (glitche)**. Bez hodin by takový zákmit mohla zachytit paměť a stav by se pokazil. Mezi hranami hodin se vše ustálí a klopné obvody vzorkují až hotovou hodnotu. Chování je proto **deterministické** a bloky lze skládat a časově ověřovat po cestách [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=11).

**📝 Vysvětlení**

![Zákmity logiky skončí před další hranou hodin](magistr/B2M37AMP/img/s01-hazard.svg)

*Vlastní obrázek podle* [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=11)*.*

V obvodu bez hodin mají různé cesty různé zpoždění (počet hradel, délka spojů). Výstup se proto ustálí postupně a mezitím projde nežádoucími přechodnými hodnotami (**hazardy, glitche**). Pokud by takový glitch zachytila paměť, stav by se náhodně pokazil [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=11).

**Synchronní návrh** povoluje změnu stavu jen na hraně společných hodin. Mezi hranami mají všechny kombinační cesty čas se ustálit a klopné obvody vzorkují až ustálenou hodnotu [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[2, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=11).

- **Determinismus:** chování závisí jen na hodnotách v okamžicích hran, ne na zpožděních [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7).
- **Skládatelnost:** bloky lze spojovat, sdílejí-li hodiny a dodržují časování [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7). Časová správnost se tím zúží na jedinou podmínku, že se nejdelší cesta stihne do periody (statická časová analýza) [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47).

### 3. Časové parametry klopného obvodu D a maximální frekvence

> **⚡ Rychlá odpověď**
>
> - **Setup** $t_{su}$: data stabilní před hranou. **Hold** $t_h$: stabilní po hraně. $t_{cq}$: zpoždění hrana → Q [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=8).
> - $f_{max} = 1/(t_{cq} + t_{comb,max} + t_{su})$ [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10)
> - O setupu rozhoduje nejdelší cesta, o holdu nejkratší: $t_{cq} + t_{comb,min} \ge t_h$ [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

**📝 Vysvětlení**

![Cesta mezi dvěma registry a časová podmínka setup a hold](magistr/B2M37AMP/img/s01-setup-hold.svg)

*Vlastní obrázek podle* [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=8)*.*

- $t_{su}$ (**setup**): jak dlouho **před** hranou musí být vstup D stabilní [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=8).
- $t_h$ (**hold**): jak dlouho **po** hraně musí D zůstat stabilní [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[2, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=8).
- $t_{cq}$ (**clock-to-Q**): zpoždění od hrany do změny výstupu Q [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8).

Mezi dvěma registry vede kombinační logika se zpožděním $t_{comb}$. Pro setup platí:
$T_{clk} \ge t_{cq} + t_{comb,max} + t_{su}$, tedy $f_{max} = 1/(t_{cq} + t_{comb,max} + t_{su})$ [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

O **setup** rozhoduje **nejdelší** (kritická) cesta. O **hold** rozhoduje **nejkratší** cesta: $t_{cq} + t_{comb,min} \ge t_h$ [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

### 4. Proč setup opraví zpomalení hodin, ale hold ne?

> **⚡ Rychlá odpověď**
>
> Podmínka setup obsahuje periodu $T_{clk}$, takže pomalejší hodiny pomohou [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9). Podmínka hold ji neobsahuje: nová data po téže hraně doběhnou příliš brzy a registr je zachytí při jakékoli frekvenci. Náprava je zpomalit nejkratší cestu (vložit zpoždění) [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

**📝 Vysvětlení**

![Cesta mezi dvěma registry a časová podmínka setup a hold](magistr/B2M37AMP/img/s01-setup-hold.svg)

*Vlastní obrázek podle* [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9)*.*

Podmínka setup obsahuje periodu $T_{clk}$. Zpomalením hodin dostane signál víc času doběhnout, takže porušení zmizí [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

Podmínka hold periodu **neobsahuje**. Jde o souboj dvou zpoždění po **téže** hraně: nová data přiběhnou nejkratší cestou dřív, než cílový registr dokončí vzorkování starých. Na frekvenci to nezávisí [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

**Projev:** registr zachytí rovnou novou hodnotu místo staré [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10), data tedy „proběhnou“ o stupeň dál. Na frekvenci to nezávisí *[vlastní úvaha]*.

**Náprava:** zpomalit nejkratší cestu vložením zpoždění, nebo použít klopný obvod s $t_h \le t_{cq}$; pak lze dva klopné obvody zapojit přímo za sebe [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10).

### 5. Metastabilita, dvoustupňový synchronizér, MTBF

> **⚡ Rychlá odpověď**
>
> - **Metastabilita:** vstup se změní v okně setup/hold a klopný obvod zůstane neurčitě dlouho mezi 0 a 1. Vyloučit ji nelze: obvod má mezi 0 a 1 labilní rovnovážný bod a asynchronní vstup ho vždy může trefit [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11), [[2, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=12).
> - **Dva klopné obvody za sebou** dají prvnímu celou periodu na ustálení; $\mathrm{MTBF} \sim e^{t_r/\tau}/(T_0 f_{clk} f_{data})$ [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11), [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13).
> - **Vícebitová sběrnice:** bity se ustálí v různých taktech, proto Grayův kód, handshake nebo asynchronní FIFO [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13), [[2, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=50).
> - **Proč exponenciálně:** odchylka od labilního bodu sama roste jako $e^{t/\tau}$, takže pravděpodobnost, že se obvod za čas $t_r$ ještě nerozhodl, klesá jako $e^{-t_r/\tau}$ *[mimo podklady předmětu]*.

**📝 Vysvětlení**

![Dva klopné obvody za sebou jako synchronizér](magistr/B2M37AMP/img/s01-synchronizer.svg)

*Vlastní obrázek podle* [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11), [[2, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=12)*.*

Metastabilita vzniká, když se vstup změní v okně setup/hold. Typicky jde o asynchronní signál (tlačítko, jiná hodinová doména). Klopný obvod se pak ocitne v neustáleném stavu mezi 0 a 1 a rozhodnutí může trvat neomezeně dlouho [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11), [[2, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=12).

Fyzikálně ji vyloučit nelze. Bistabilní obvod má labilní rovnovážný bod a vstup asynchronní vůči hodinám ho vždy může s nenulovou pravděpodobností trefit [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11).

**Dvoustupňový synchronizér** jsou dva klopné obvody za sebou. První se může dostat do metastability, ale má celou periodu na ustálení, než jeho výstup vzorkuje druhý [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13).

Střední doba mezi poruchami roste s časem na ustálení $t_r$ exponenciálně: $\mathrm{MTBF} = e^{t_r/\tau}/(T_0 f_{clk} f_{data})$ [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11). Druhý klopný obvod dá prvnímu $t_r \approx T_{clk}$ navíc, takže MTBF vzroste o mnoho řádů. Pro velmi rychlé hodiny nebo vysokou spolehlivost se přidává třetí stupeň [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13).

U **vícebitové sběrnice** se jednotlivé bity mohou ustálit v různých taktech, takže vznikne nekonzistentní slovo. Řešením je handshake nebo FIFO s oddělenými hodinami [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13); ukazatele asynchronního FIFO se přenášejí v Grayově kódu, kde se mění jen jeden bit [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=50).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 1]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=6), [[1, s. 2]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=7), [[1, s. 3]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=8), [[1, s. 4]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=9), [[1, s. 5]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=10), [[1, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=11), [[1, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=12), [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 6]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=6), [[2, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=7), [[2, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=8), [[2, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=11), [[2, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=12), [[2, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=13), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47), [[2, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=50)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 1.2 Od automatu k datové cestě

### 1. Moore vs. Mealy

> **⚡ Rychlá odpověď**
>
> - **Moore:** výstup závisí **jen na stavu**, $y = f(z)$. Objeví se až po hraně hodin, tedy o takt později, zato je stabilní po celý takt [[1, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=14), [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[2, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=17).
> - **Mealy:** výstup závisí na **stavu i vstupu**, $y = f(z, x)$. Reaguje v témže taktu a obvykle potřebuje méně stavů, ale kopíruje zákmity vstupu [[1, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=14), [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[2, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=17).

**📝 Vysvětlení**

![Blokové schéma Mooreova a Mealyho automatu](magistr/B2M37AMP/img/s01-moore-mealy.svg)

*Vlastní obrázek podle* [[1, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=14), [[2, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=17)*.*

Pro řadič procesoru se zpravidla volí Mooreův automat, protože řídicí signály musí být stabilní po celý takt [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15).

### 2. Čtyři kroky syntézy obvodového řadiče

> **⚡ Rychlá odpověď**
>
> 1. **Stavový diagram:** stavy, přechody a výstupy [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[2, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=20).
> 2. **Přechodová tabulka:** úplný popis chování, příští stav a výstupy pro každou kombinaci stavu a vstupů [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[1, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=17), [[2, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=21).
> 3. **Zakódování stavů** (binárně, one-hot, Gray) [[1, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=16), [[2, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=25) **a odvození logických rovnic** pro příští stav a výstupy [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[1, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=17), [[2, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=22).
> 4. **Realizace v hardwaru:** hradla kolem stavového registru, nebo paměť (P)ROM [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=19), [[2, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=23), [[2, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=24).

### 3. Datová cesta vs. řadič; vznik procesoru

> **⚡ Rychlá odpověď**
>
> **Datová cesta** zpracovává data (registry, ALU, multiplexory, sběrnice), **řadič** jí generuje řídicí signály. Procesor vznikne, když řadič cyklicky provádí **fetch → decode → execute** podle programu v paměti [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[2, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=43), [[2, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=45).

**📝 Vysvětlení**

![Řadič řídí datovou cestu procesoru](magistr/B2M37AMP/img/s01-datova-cesta.svg)

*Vlastní obrázek podle* [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[2, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=43)*.*

**Datová cesta** zpracovává data: registry, ALU, multiplexory, sběrnice, paměť. **Řadič** (stavový automat) generuje řídicí signály, které určují, co datová cesta v daném taktu udělá (výběr registrů, operace ALU, zápis) [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20), [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[2, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=43).

Procesor vznikne, když řadič cyklicky provádí **fetch** (načtení instrukce z paměti podle PC), **decode** (dekódování), **execute** (provedení v ALU nebo na sběrnici) a **writeback** (uložení výsledku) [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[2, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=45). Program v paměti tak určuje posloupnost činností jedné univerzální datové cesty (koncept uloženého programu) [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21).

### 4. Globální hodiny: výhody a cena; čtyřfázový handshake

> **⚡ Rychlá odpověď**
>
> - **Výhody:** jednoduchá synchronizace, determinismus, snadná časová analýza. **Cena:** spotřeba hodinového stromu, skew a jitter, tempo podle nejpomalejší cesty, EMI [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47).
> - **Čtyřfázový handshake:** req = 1 → ack = 1 → req = 0 → ack = 0 [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49).
> - V procesoru: AHB `HREADY`, AXI `VALID`/`READY`, přechod mezi hodinovými doménami, DMA požadavky [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[2, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=50).

**📝 Vysvětlení**

![Čtyři kroky handshake s req a ack](magistr/B2M37AMP/img/s01-handshake.svg)

*Vlastní obrázek podle* [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47)*.*

**Výhody:** jednoduchá synchronizace, determinismus a snadná časová analýza [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47).

**Cena:** spotřeba hodinového stromu (až desítky % příkonu), clock skew a jitter. Celý obvod navíc běží rychlostí nejpomalejší cesty a hodinový signál vyzařuje (EMI) [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47).

**Čtyřfázový handshake:** [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49)
1. Vysílač připraví data a nastaví **req = 1** [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49).
2. Přijímač data převezme a nastaví **ack = 1** [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49).
3. Vysílač shodí **req = 0** [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49).
4. Přijímač shodí **ack = 0**, čímž je připraveno další kolo [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49).

V procesoru se s ním potkáte na sběrnicích (AHB `HREADY` [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99), [[5, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=45), AXI `VALID`/`READY`), při přenosu mezi hodinovými doménami a u DMA požadavků [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[2, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=50).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=14), [[1, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=15), [[1, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=16), [[1, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=17), [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=19), [[1, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=20), [[1, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=21), [[1, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=22), [[1, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=23), [[1, s. 94]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=99)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=17), [[2, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=20), [[2, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=21), [[2, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=22), [[2, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=23), [[2, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=24), [[2, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=25), [[2, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=43), [[2, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=45), [[2, s. 47]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=47), [[2, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=49), [[2, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=50)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 1.3 Mikroprogramový řadič a vykonávání instrukcí

### 1. Obvodový vs. mikroprogramový řadič

> **⚡ Rychlá odpověď**
>
> - **Obvodový:** kombinační logika + automat, rychlý, těžko měnitelný → **RISC** (jednoduché, uniformní instrukce) [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=41), [[2, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=52).
> - **Mikroprogramový:** řídicí paměť s mikroinstrukcemi, pomalejší, snadno měnitelný → **CISC** (složité instrukce) [[1, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=25), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=41), [[2, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=52).

**📝 Vysvětlení**

| | Obvodový (hardwired) | Mikroprogramový |
|---|---|---|
| Realizace | kombinační logika + stavový automat | řídicí paměť s mikroinstrukcemi |
| Rychlost | vyšší | nižší (čtení mikrokódu) |
| Flexibilita | nízká (změna = nový HW) | vysoká (změna mikrokódu) |
| Filozofie | **RISC** | **CISC** |

Porovnání řadičů je ve skriptech a na slidu [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=41). RISC má jednoduché instrukce pevné délky, kterým stačí rychlý obvodový řadič. CISC má složité instrukce proměnné délky, které se snáz rozepíší na mikroprogramy [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=52).

### 2. Řídicí (mikro)slovo; horizontální vs. vertikální mikrokód

> **⚡ Rychlá odpověď**
>
> **Řídicí slovo** je vektor všech řídicích signálů datové cesty pro jeden takt (výběr registrů, operace ALU, povolení zápisu, adresa další mikroinstrukce) [[1, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=24), [[2, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=28).
>
> - **Horizontální mikrokód:** každý bit přímo ovládá jeden signál. Slova jsou široká, umožňují velký paralelismus a dekódování je rychlé [[1, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=25), [[2, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=29).
> - **Vertikální mikrokód:** pole jsou zakódovaná a před použitím se dekódují. Slova jsou úzká a paměť menší, ale zpracování je pomalejší a paralelismus menší [[1, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=25), [[2, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=29).

### 3. Proč nestačí jeden LR; zásobník

> **⚡ Rychlá odpověď**
>
> - **`BL`** (Branch with Link) = instrukce volání funkce: uloží návratovou adresu do LR a skočí na funkci [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[2, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34).
> - **LR** (Link Register, R14) = registr s návratovou adresou; návrat je `BX LR` [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35).
>
> LR uchová jen jednu návratovou adresu a vnořené `BL` ji přepíše. **Zásobník** (LIFO, vrchol v SP) ji uloží přes `PUSH {LR}` a vrátí přes `POP {PC}`; pořadí LIFO odpovídá vnořování volání [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[2, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=35), [[2, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=36).

**📝 Vysvětlení**

![Co je v LR a na zásobníku při vnořeném volání](magistr/B2M37AMP/img/s01-vnorene-volani.svg)

*Vlastní obrázek podle* [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[2, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34)*.*

**`BL` (Branch with Link)** volá funkci: uloží adresu následující instrukce do **LR (Link Register, R14)** a skočí. Funkce se vrátí přes `BX LR`, tedy skokem na adresu v LR [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147), [[2, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34), [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49).

Příklad: `main` volá A a ta volá B *[vlastní příklad]*:

```
; LR = návrat do main, skok do A
main:  BL   A
       ...
; schovej návrat do main na zásobník
A:     PUSH {LR}
       ; LR se přepíše: teď je v něm návrat do
       ; A
       BL   B
       ; vyzvedni návrat do main a skoč tam
       POP  {PC}
B:     ...
       BX   LR      ; návrat do A
```

Registr LR uchová jednu návratovou adresu. Když podprogram zavolá další podprogram, `BL` přepíše LR a původní návratová adresa se ztratí [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[2, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=35).

**Zásobník** (LIFO v paměti, vrchol ukazuje **SP**) to řeší [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[2, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=35), [[2, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=36). Před vnořeným voláním se LR uloží (`PUSH {LR}`) a před návratem se obnoví přímo do PC (`POP {PC}`) [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38). Pořadí LIFO odpovídá vnořování volání: poslední zavolaná funkce se vrací první [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27). Zásobník nese i lokální proměnné a uložené registry [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[2, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=37).

### 4. Dvě úrovně zásobníku

> **⚡ Rychlá odpověď**
>
> - **µ-zásobník** v řadiči uchovává návratové adresy **mikroprogramu**, když mikrorutina volá sdílenou mikropodrutinu (např. výpočet adresy operandu) [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[2, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=33), [[2, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=37).
> - **Programový zásobník** v paměti (SP) uchovává návratové adresy a kontext **programu** při volání funkcí a přerušení [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[2, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=37).
>
> Společný je princip LIFO, který umožňuje vnořené volání a návrat. Liší se úroveň, na které se volá: mikroinstrukce, nebo instrukce ISA [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[2, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=37).

### 5. Instrukce jako rutina v mikroprogramu

> **⚡ Rychlá odpověď**
>
> Operační kód ukazuje přes dispatch tabulku na mikrorutinu, která instrukci provede posloupností mikroinstrukcí. Procesor je tak interpret ve smyčce **fetch → dispatch → vykonej** a ISA je „program“ v mikrokódu [[1, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=29), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=39).

**📝 Vysvětlení**

V mikroprogramovém řadiči každý operační kód ukazuje (přes dispatch tabulku) na začátek mikrorutiny. Ta posloupností mikroinstrukcí provede instrukci [[1, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=29), [[2, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=39).

Procesor je tedy interpret běžící ve smyčce:
1. **fetch:** mikrorutina načte instrukci podle PC a zvýší PC, [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=39), [[2, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=40)
2. **dispatch:** skok na mikrorutinu podle opkódu, [[1, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=29), [[2, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=39)
3. **vykonej:** proběhnou mikrokroky instrukce a pak se skočí zpět na fetch [[1, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=29), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[2, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=39), [[2, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=40).

Přidat novou instrukci pak znamená jen přidat rutinu do paměti mikroprogramu, bez změny hradel [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=18), [[1, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=24), [[1, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=25), [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[1, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=29), [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=28), [[2, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=29), [[2, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=33), [[2, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34), [[2, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=35), [[2, s. 36]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=36), [[2, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=37), [[2, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=39), [[2, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=40), [[2, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=41), [[2, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=52)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 35]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=35), [[8, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=49)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 1.4 ARM Cortex-M: konkrétní procesor

### 1. Cortex-M jako datová cesta + řadič

> **⚡ Rychlá odpověď**
>
> - **Datová cesta:** registry R0–R15, ALU a násobička, sběrnice [[1, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31), [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56).
> - **Řadič:** dekodér instrukcí a tříúrovňová pipeline fetch–decode–execute [[1, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31), [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=66).
> - PC = R15, SP = R13, příznaky N, Z, C, V v xPSR; kolem jádra NVIC, SysTick a MPU [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57).

**📝 Vysvětlení**

Jádro Cortex-M má stejné části jako procesor složený z hradel:
- **registrové pole** R0–R15 (klopné obvody), [[1, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56)
- **ALU** a násobičku (kombinační logika), [[1, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31), [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56)
- **sběrnice** spojující registry, ALU a paměť, [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56)
- **řadič** (dekodér instrukcí, tříúrovňová pipeline fetch–decode–execute), který generuje řídicí signály [[1, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=66).

R15 = PC je čítač instrukcí, R13 = SP je ukazatel zásobníku a xPSR jsou příznaky ALU (N, Z, C, V). Navíc jsou kolem jádra systémové periferie NVIC, SysTick a MPU [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57).

### 2. Memory-mapped I/O a `volatile`

> **⚡ Rychlá odpověď**
>
> Registry periferií mají adresy ve stejném prostoru jako paměť (od `0x4000 0000`) a ovládají se běžnými `LDR`/`STR`. Zápis projde sběrnicí AHB → APB, dekodér vybere periferii a hodnota se uloží do jejích klopných obvodů. **`volatile`** zakáže překladači přístupy vynechat, sloučit nebo přeházet [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60), [[2, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=64).

**📝 Vysvětlení**

Registry periferií mají adresy ve stejném adresním prostoru jako paměť (u STM32 od `0x4000 0000`). Ovládají se proto běžnými instrukcemi `LDR` a `STR` a žádné speciální I/O instrukce nejsou potřeba [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60).

**Fyzicky** při zápisu: jádro pošle adresu a data po sběrnici AHB, u pomalých periferií přes most na APB [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63), a hodnota se uloží do klopných obvodů registru, které ji drží [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36). U registru ODR z nich výstupní budič nastaví úroveň pinu [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20).

**`volatile`** říká překladači, že se hodnota může měnit mimo program (hardware, přerušení) a že zápis má vedlejší efekt. Překladač proto nesmí přístupy vynechat, sloučit ani přeházet (např. čtení stavového registru ve smyčce) [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[2, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=64).

### 3. AHB/APB a bus matrix

> **⚡ Rychlá odpověď**
>
> - **AHB:** rychlá, pro Flash, SRAM, DMA a GPIO [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63).
> - **APB:** pomalejší, jednodušší a úsporná, pro UART, TIM, SPI, I2C; připojená mostem [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63).
> - **Bus matrix** propojuje více masterů s více slave, umožní souběžné přenosy a při kolizi arbitruje [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63).

**📝 Vysvětlení**

![Bus matrix a souběžné přenosy](magistr/B2M37AMP/img/s01-bus-matrix.svg)

*Vlastní obrázek podle* [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63)*.*

Jedna sdílená sběrnice by byla úzkým hrdlem, proto je rozdělená podle rychlosti:
- **AHB:** rychlá a zřetězená. Připojuje jádro, DMA, Flash, SRAM a rychlé periferie [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63), u STM32F401 i GPIO [[22, s. 118]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=118).
- **APB:** pomalejší, jednodušší a úspornější, pro běžné periferie (UART, TIM, I2C). Na AHB je připojená přes **most** (bridge) [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63) a má vlastní děličku hodin [[3, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=9).

**Bus matrix** je křížový přepínač, který propojuje více masterů (jádro, DMA) s více slave zařízeními (Flash, SRAM, periferie). Umožňuje **souběžné přenosy** různých masterů do různých slave zařízení [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63); míří-li dva do stejného, rozhodne arbitráž [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42).

### 4. SP, LR, PC a zásobník

> **⚡ Rychlá odpověď**
>
> - **PC (R15):** adresa vykonávané instrukce. **LR (Link Register, R14):** návratová adresa, kterou uloží instrukce volání `BL` (Branch with Link) [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147). **SP (R13):** vrchol zásobníku (MSP/PSP) [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57), [[2, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=58).
> - Vnořené volání: `PUSH {R4-R7, LR}` … `POP {R4-R7, PC}` [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38).
> - Přerušení: hardware uloží R0–R3, R12, LR, PC, xPSR a do LR vloží `EXC_RETURN` [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[2, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=58).

**📝 Vysvětlení**

- **PC (R15):** adresa vykonávané instrukce. Skok znamená zápis do PC [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57).
- **LR (R14):** `BL` do něj uloží návratovou adresu a návrat je `BX LR` [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[2, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34).
- **SP (R13):** vrchol zásobníku. Existují dva, MSP a PSP [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[2, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=58).

U vnořeného volání se LR uloží na zásobník (`PUSH {R4-R7, LR}`) a návrat proběhne přímo jako `POP {R4-R7, PC}` [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38). Při přerušení hardware sám uloží na zásobník rámec (R0–R3, R12, LR, PC, xPSR) a do LR vloží speciální hodnotu `EXC_RETURN` [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[2, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=58).

### 5. Blikání LED jako souhrn kapitoly

> **⚡ Rychlá odpověď**
>
> 1. Povol hodiny GPIOA v RCC (bez nich klopné obvody periferie nepracují) [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65).
> 2. Nastav `MODER` pinu PA5 na výstup [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65).
> 3. Ve smyčce přepínej bit v `ODR`: obyčejné `STR` přes AHB do klopného obvodu, který přes budič drží úroveň pinu [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65).

**📝 Vysvětlení**

```c
// povolení hodin GPIOA
RCC->AHB1ENR |= RCC_AHB1ENR_GPIOAEN;
// PA5 = výstup
GPIOA->MODER |= (1U << (5*2));
while (1) {
    // přepnutí LED
    GPIOA->ODR ^= (1U << 5);
    for (volatile int i = 0; i < 500000; i++);
}
```

- **Povolení hodin:** bez hodin port nepracuje, protože je to synchronní logika [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65). Skripta mají v příkladu `AHB2ENR` (STM32L4) [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), u STM32F401 je bit `GPIOAEN` v `AHB1ENR` [[22, s. 118]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=118).
- **Memory-mapped registr:** `GPIOA->ODR` je ukazatel na adresu. Zápis je obyčejná instrukce `STR` přes sběrnici AHB [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[2, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=64).
- **Klopný obvod ve výstupu:** LED drží svůj stav, protože bit ODR je klopný obvod [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36) a přes výstupní budič (PMOS/NMOS) drží úroveň pinu [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20).
- `volatile` v čekací smyčce zabrání, aby ji překladač odstranil [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=26), [[1, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=31), [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[1, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=35), [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[1, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45), [[1, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=68), [[1, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=70), [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 104]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=109), [[1, s. 142]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=147)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57), [[2, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=58), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60), [[2, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=63), [[2, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=64), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65), [[2, s. 66]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=66)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=9), [[3, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=38), [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=42)
- [22] STMICROELECTRONICS. *RM0368 Reference manual*: [[22, s. 118]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/stm32f401_refmanual.pdf#page=118)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
