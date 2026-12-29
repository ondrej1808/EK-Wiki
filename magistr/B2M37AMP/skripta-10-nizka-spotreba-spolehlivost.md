# Skripta 10: Nízká spotřeba a spolehlivost

Otázky jsou kontrolní otázky ze skript [[1, s. 196]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=201), [[1, s. 197]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=202), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **Dynamická spotřeba** $P \propto C V^2 f$: poloviční napětí = čtvrtina [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8). **Statická** $P = I_{leak} V$ roste exponenciálně s teplotou, softwarem ji sníží jen odpojení domény [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13).
> - **Žebřík režimů:** Sleep (stovky µA, 1–5 µs) → Stop (jednotky µA, 50 µs–2 ms, RAM drží) → Standby (stovky nA, reset) → Shutdown (20–50 nA, reset) [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192). STM32F401: Stop 10–42 µA, Standby 2,4 µA [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30).
> - **Vstup:** `WFI`/`WFE` + bit `SLEEPDEEP` + `PWR` (PDDS 0 = Stop, 1 = Standby). `SLEEPONEXIT` uspí po návratu z ISR [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).
> - **Po Stop běží MCU z HSI** (řada F [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32)) nebo z MSI (řada L), PLL se musí znovu nastartovat [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193). Po Standby začíná program od začátku [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33).
> - **Break-even:** $T_{BE} = \frac{E_{w,deep} - E_{w,shallow}}{P_{shallow} - P_{deep}}$. Delší spánek než $T_{BE}$ → vyplatí se hlubší režim. ([Skripta, str. 189](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [Prezentace 10, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40)) [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40)
> - **Race-to-sleep:** rychle spočítat a spát. Životnost = kapacita / $I_{avg}$, kde $I_{avg} = \frac{1}{T}\int i\,dt$. ([Skripta, str. 191](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)) [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42)
> - **BOR** resetuje pod kritickým napětím, **PVD** přeruší dřív a dá čas uložit stav [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).
> - **IWDG:** vlastní LSI, běží i ve Stop a Standby, po spuštění nejde vypnout [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), [[11, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=63). **WWDG:** z PCLK1, obnova jen v okně [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62). Příčina resetu je v `RCC->CSR` [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=70).
> - **Tickless idle:** RTOS zastaví tik a spí až do nejbližší události [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79).

> [!note] Příklad ze skript s break-even
>
> Skripta počítají Stop 1 µA / 1 µJ proti Standby 100 nA / 30 µJ a uvádějí ≈ 33 s [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194). Přesně $(30-1)/(1-0{,}1) = 32{,}2$ s, a jen když proud v µA bereš rovnou jako výkon v µW (napětí 1 V). Při 3,3 V vyjde $29/2{,}97 = 9{,}8$ s *[vlastní výpočet podle* [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194)*]*. Slidy počítají s jinými hodnotami (10 µA / 5 µJ proti 3 µA / 150 µJ při 3,3 V) a vychází jim 6,3 s [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40), [[11, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=41). U zkoušky počítej s výkonem $P = U \cdot I$.

---

## 10.1 Odkud se bere spotřeba

### 1. Dynamická vs. statická spotřeba

> **⚡ Rychlá odpověď**
>
> - **Dynamická:** přepínání tranzistorů, $P_{dyn} \approx \alpha C V^2 f$; sníží ji nižší napětí a takt, clock gating a spánek [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8).
> - **Statická:** svodové proudy i v klidu; sníží ji **odpojení napájení** částí čipu [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7).

**📝 Vysvětlení**

- **Dynamická:** vzniká **přepínáním** tranzistorů, tedy nabíjením a vybíjením kapacit, $P_{dyn} \approx \alpha C V^2 f$, kde $\alpha$ je podíl taktů, v nichž uzel mění úroveň [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8). Potlačuje se snížením **frekvence a napětí** (DVFS) a **clock gatingem**, tedy vypnutím hodin nepoužitých bloků (ušetří 10–90 %) [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8), [[11, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=9).
- **Statická:** **svodové proudy** tranzistorů, které tečou, i když nic nepřepíná [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7). Závisí na výrobním procesu, napětí a teplotě [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13). Potlačuje se jen **odpojením napájení** částí čipu (Standby, Shutdown) [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7) a volbou úsporné rodiny MCU [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13).

### 2. Proč je škálování napětí účinnější

> **⚡ Rychlá odpověď**
>
> Frekvence snižuje výkon lineárně, ale úloha běží déle, takže energie na operaci ($\propto CV^2$) se nezmění *[vlastní výpočet podle* [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188)*]*. Napětí působí **kvadraticky**: poloviční napětí = čtvrtina dynamické spotřeby [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8).

**📝 Vysvětlení**

$P \propto C V^2 f$ [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8). Snížení **frekvence** sníží výkon lineárně, ale úloha poběží úměrně déle. **Energie na operaci** $E = P\cdot t \propto C V^2$ se proto **nezmění** *[vlastní výpočet podle* [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188)*]*; při započtení proudu nezávislého na taktu se dokonce zhorší [[11, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=12).

Snížení **napětí** působí **kvadraticky**: na polovičním napětí klesne dynamický výkon na čtvrtinu [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8). Nižší napětí ale vyžaduje i nižší frekvenci [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22), takže při $V \sim f$ dává kombinace (DVFS) $P \sim f^3$ *[vlastní výpočet podle* [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9)*]*.

### 3. µA/MHz; volba rodiny MCU

> **⚡ Rychlá odpověď**
>
> **µA/MHz** je proud jádra přepočtený na 1 MHz, tedy energetická účinnost výpočtu (STM32F4 stovky, STM32L4 desítky) [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188). Volba rodiny rozhoduje o spotřebě **v řádech** [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=11) a software to nedožene *[vlastní úvaha]*.

**📝 Vysvětlení**

**µA/MHz** je proud jádra v aktivním režimu přepočtený na 1 MHz taktu. Je to měřítko **energetické účinnosti** výpočtu: podle skript mají STM32F4 při 168 MHz stovky µA/MHz, STM32L4 desítky, nRF52 kolem 55 a MSP430 jednotky [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188). Slidy uvádějí konkrétně STM32F407 ≈ 240, STM32F401 ≈ 128, STM32L476 ≈ 100 (se spínaným regulátorem 39), nRF52832 ≈ 58 a MSP430FR5969 ≈ 100 [[11, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=11).

Volba rodiny je **řádové rozhodnutí** [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=11). Liší se i spotřeba v úsporných režimech: Standby u STM32F4 jednotky µA, u STM32L4 stovky nA [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13). Software to nedokáže dohnat *[vlastní úvaha]*. Cenou úsporných řad je nižší maximální takt [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188).

### 4. Statická spotřeba a teplota

> **⚡ Rychlá odpověď**
>
> Svodový proud roste s teplotou **exponenciálně** (300 nA při −20 °C, 2–10 µA při +85 °C) [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188). Je dán výrobním procesem; software může jen odpojit napájení domény [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13).

**📝 Vysvětlení**

Svodový proud teče tranzistory i ve vypnutém stavu a roste **exponenciálně s teplotou** [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13). Podle skript může standby proud 300 nA při −20 °C vyskočit při +85 °C na 2–10 µA [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), tedy zhruba 7× až 33× *[vlastní výpočet podle* [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188)*]*. U STM32F401 ve Standby je to 2,4 µA při 25 °C a 12 µA při 85 °C [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13).

Softwarem ji **snížit nelze**: je daná výrobním procesem a existuje, i když nic neběží [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13). Software může jen **odpojit napájení** domén (Standby, Shutdown) [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13).

### 5. Profil spotřeby v čase; chyby měření ve spánku

> **⚡ Rychlá odpověď**
>
> Spotřeba se mění od nA po stovky mA a výdrž určuje **průměr přes celý cyklus** (integrál proudu) [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14). **Chyby:** připojený debugger a plovoucí GPIO [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15).

**📝 Vysvětlení**

![Profil proudu pracovního cyklu](magistr/B2M37AMP/img/s10-profil.svg)

*Vlastní obrázek podle* [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14)*.*

Spotřeba se mění o **řády**, od nA ve spánku po stovky mA při vysílání, s krátkými špičkami při probuzení [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14). Výdrž baterie určuje **průměr přes celý cyklus**, tedy integrál proudu v čase; jedna hodnota nestačí [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14). Měří se přístrojem s velkým dynamickým rozsahem a rychlým vzorkováním (Nordic PPK2, Otii Arc, Joulescope) [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14).

**Nejčastější chyby ve spánku:**
1. **Připojený debugger** (SWD, ST-Link): přidá 100 µA až 10 mA a může zabránit vstupu do hlubokého režimu [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=45).
2. **Plovoucí vstupy GPIO:** napětí se ustálí kolem rozhodovací úrovně a vstupním obvodem teče proud. Nepoužité piny je nutné nastavit do analogového režimu nebo jim dát pull-up či pull-down [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15).

Zkreslí i odečet před ustálením [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15) a spotřeba zbytku desky; proud samotného MCU se na deskách Nucleo měří na propojce IDD [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 183]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=188), [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=9)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7), [[11, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=8), [[11, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=9), [[11, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=11), [[11, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=12), [[11, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=13), [[11, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=14), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22), [[11, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 10.2 Napájecí architektura STM32

### 1. Napájecí domény

> **⚡ Rychlá odpověď**
>
> Domény (jádro, periferie, paměť, analog, záložní…) lze ovládat nezávisle. Dovolí to **vypnout nepoužité části** i s jejich svodem a zachovat jen RTC a logiku probuzení [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18), [[11, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=20).

**📝 Vysvětlení**

MCU je rozdělen na **domény**, které lze nezávisle vypnout, zpomalit nebo udržet v retenci: jádro (VCORE), periferie, paměť, analogová část (VDDA), stále zapnutá část a záložní doména (VBAT) [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190). U STM32F4 jsou to doména VDD, jádra (≈ 1,2 V), analogová a záložní [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18).

Umožňuje to:
- **vypnout nepoužité části** a odstranit i jejich svodový proud [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7),
- napájet části **různými napětími** (jádro ≈ 1,2 V z regulátoru, I/O z VDD, analog z VDDA) [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=19),
- zachovat **jen nezbytné** (RTC, backup registry, wakeup logika) v hlubokém spánku, [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18), [[11, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=20)
- oddělit šum digitální části od analogové (VDDA přes feritovou perličku) [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=19).

### 2. VBAT

> **⚡ Rychlá odpověď**
>
> Při výpadku VDD napájí **záložní doménu**: RTC s oscilátorem LSE a záložní registry, případně záložní SRAM [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18).

**📝 Vysvětlení**

**VBAT** napájí **záložní doménu** (backup domain), když hlavní napájení VDD vypadne [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=19). Zůstane funkční:
- **RTC** (hodiny a kalendář, alarmy) a **LSE** krystal 32,768 kHz, [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18)
- **záložní registry** (u STM32F4 80 B), případně záložní SRAM 4 KB (jen F405/407, se zapnutým záložním regulátorem) [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34).

Po obnovení VDD tak systém zná čas a uchovaná data *[vlastní úvaha podle* [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189)*]*. Bez baterie se VBAT připojuje k VDD, nezapojený pin není přípustný [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[11, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=19).

### 3. Více regulátorů jádra; přechod na LP regulátor

> **⚡ Rychlá odpověď**
>
> **Hlavní regulátor (MR)** dodá výkon pro plný takt, ale má vyšší klidový odběr; **LPR** odebírá jednotky µA, ale je pomalejší. Před přechodem na LPR **sniž frekvenci** (nejvýše ~2 MHz z MSI) a počkej na potvrzení [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=21).

**📝 Vysvětlení**

- **Main regulator (MR):** dodá velký proud pro plný výkon a vysoký takt, ale má **vyšší klidový proud** [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190).
- **Low-power regulator (LPR):** odebírá jen jednotky µA, slouží pro Low-power Run (takt nejvýše 2 MHz) a pro udržení stavu ve Stop [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=21).
- **Záložní regulátor:** napájí záložní doménu z VBAT [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190). K tomu jdou volit i **napěťové rozsahy** jádra (Range 1 ≈ 1,2 V výkonný, Range 2 ≈ 1,0 V úsporný) [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22).

**Před přechodem na LPR** musí být nejdřív **snížena frekvence** systémových hodin (MSI, nejvýše ~2 MHz), pak se nastaví `PWR_CR1.LPR` a čeká se na příznak `REGLPF` [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=21). Při vyšším taktu by úsporný regulátor nedodal dost proudu *[vlastní úvaha]*. Se změnou frekvence se mění i čekací takty Flash: zvyšují se před zvýšením taktu, snižují až po jeho snížení [[11, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=24).

### 4. DVFS u řad L a F

> **⚡ Rychlá odpověď**
>
> - **Řada L:** přepíná rozsah napětí za běhu (~5 µs), cílem je účinnost na baterii [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22).
> - **Řada F:** změna napětí jen při vypnutém PLL, tedy řádově stovky µs [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22).
> - **Proč:** řada L je navržená na baterii, řada F na výpočetní výkon *[vlastní úvaha]*.

**📝 Vysvětlení**

- **Řada L** (L4, L5, U5): přepíná **za běhu** mezi Range 1 (~1,2 V, 80/120 MHz) a Range 2 (~1,0 V, 26 MHz). Hardware upraví napětí za ~5 µs a PLL může zůstat zapnutý [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22). Navíc má Low-power Run [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=21).
- **Řada F** (F4): používá úrovně VOS (Scale 1 až 3), ale napětí lze změnit **jen při vypnutém PLL**. Přechod znamená přepnout na HSI, vypnout PLL, změnit VOS a PLL znovu nastartovat, řádově stovky µs [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22). Prakticky se proto za běhu mění spíš dělička AHB [[11, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=25).

Rozdíl vychází z účelu: řada L je navržená na baterii, řada F na výpočetní výkon *[vlastní úvaha]*.

### 5. PLL je energeticky nevýhodný

> **⚡ Rychlá odpověď**
>
> PLL má ze zdrojů hodin největší spotřebu a zamyká se 100–500 µs [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191). **Strategie:** základ z MSI/HSI, PLL jen na výkonovou špičku a hned zpět [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=24).

**📝 Vysvětlení**

PLL má **největší spotřebu ze všech hodinových zdrojů** [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191) (0,2–1 mA [[11, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=24)) a potřebuje **čas na zamčení**: 100–500 µs podle skript [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), 100–300 µs podle slidů [[11, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=24). Ve Stop se vypíná, takže ho po probuzení musí software znovu zapnout [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), což stojí energii i čas [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=43).

**Strategie:** základ držet na **interním oscilátoru (MSI/HSI)**, PLL zapnout jen na výpočetně náročnou činnost a ihned přepnout zpět [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=24). PLL se vyplatí u dlouhých úloh; u krátkých (pod ~1 ms výpočtu na HSI) převáží cena jeho zavěšení [[11, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=43).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 182]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=187), [[1, s. 184]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=189), [[1, s. 185]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=190), [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=7), [[11, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=19), [[11, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=20), [[11, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=21), [[11, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=22), [[11, s. 24]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=24), [[11, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=25), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34), [[11, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=43)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 10.3 Úsporné režimy

### 1. Základní pravidlo a cena probuzení

> **⚡ Rychlá odpověď**
>
> **Čím hlubší spánek, tím nižší spotřeba, ale vyšší cena probuzení.** Cena má tři složky: **latence**, **ztráta stavu** a **energie** probuzení [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=28).

**📝 Vysvětlení**

**Pravidlo:** čím **hlubší spánek, tím nižší spotřeba, ale tím vyšší cena probuzení** [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=28). Hloubka se proto volí podle toho, jak dlouho bude spánek trvat [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40) a co musí zůstat zachováno [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34).

**Cena probuzení** má tři složky:
1. **Energie probuzení:** rozběh oscilátorů a reinicializace [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[11, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=28).
2. **Latence:** doba, než je systém zase funkční. Sleep 1–5 µs, Stop 50 µs–2 ms, Standby 1–5 ms, Shutdown přes 10 ms [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194); pro STM32F4 slidy uvádějí několik cyklů, ≈ 15–100 µs a stovky µs plus start programu [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39).
3. **Ztráta stavu:** v hlubších režimech se ztratí obsah RAM a registrů, takže je nutné vše znovu nastavit [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=28), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33).

### 2. WFI/WFE, SLEEPDEEP, SLEEPONEXIT

> **⚡ Rychlá odpověď**
>
> - **`WFI`** spí do přerušení, **`WFE`** do události [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).
> - **`SLEEPDEEP`:** 0 = Sleep, 1 = Stop nebo Standby podle PWR [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).
> - **`SLEEPONEXIT`:** po návratu z ISR jádro samo znovu usne [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).

**📝 Vysvětlení**

- **`WFI` (Wait For Interrupt):** uspí jádro, dokud nepřijde **přerušení** [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).
- **`WFE` (Wait For Event):** uspí do přerušení nebo **události** (linka EXTI v režimu událostí, instrukce `SEV`, s bitem `SEVONPEND` i čekající přerušení). Pokud je registr událostí už nastavený, skončí ihned [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).
- **`SCB->SCR SLEEPDEEP`:** **0 = Sleep** (zastaví se jen hodiny jádra), **1 = deep sleep** (Stop nebo Standby podle nastavení PWR registrů) [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).
- **`SLEEPONEXIT`:** po návratu z **ISR** procesor **automaticky znovu usne**, bez návratu do hlavní smyčky. Pro čistě přerušením řízené aplikace to šetří instrukce i čas [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29).

### 3. Sleep vs. Stop

> **⚡ Rychlá odpověď**
>
> - **Sleep:** stojí jen hodiny jádra, budí jakékoli přerušení, probuzení 1–5 µs [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=31).
> - **Stop:** stojí HSI, HSE i PLL, RAM a registry zůstávají, budí EXTI; po probuzení běží HSI/MSI a **PLL se musí znovu nastavit** [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32).

**📝 Vysvětlení**

- **Sleep:** zastaví se jen **hodiny jádra**. Periferie, jejich hodiny i DMA běží dál, RAM a registry zůstávají [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=31). Spotřeba je stovky µA podle skript [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), u F401 jednotky mA [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30). Probudí **jakékoli přerušení** během několika cyklů (skripta 1–5 µs) a kód pokračuje za `WFI` [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=31).
- **Stop:** zastaví se **systémové hodiny** (HSI, HSE, PLL) a regulátor může jít do úsporného režimu. **RAM a registry se zachovají** [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), běží jen periferie s vlastním taktem LSI/LSE (RTC, u řady L i LPTIM a LPUART) [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37). Spotřeba je v µA [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30). Probudí **linky EXTI** (pin, RTC). Po probuzení běží HSI (F4) nebo MSI (řada L) a **PLL je nutné znovu nastavit** [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32).

### 4. Standby

> **⚡ Rychlá odpověď**
>
> Standby vypne napájení jádra, RAM i registry se ztratí, takže kód začíná resetem [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33) (pozná se příznakem `SBF` [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33)). Stav se ukládá do **záložních registrů** nebo záložní SRAM [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34).

**📝 Vysvětlení**

Ve **Standby** se **vypne regulátor a napájení jádra**, takže obsah **RAM a registrů se ztratí**. Zůstane jen doména VDD a záložní doména (RTC, záložní registry) [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33). Probuzení (pin WKUP, RTC, NRST, IWDG [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30)) je proto **reset**: kód začíná od vektoru resetu, ne za `WFI` [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33). Software po startu pozná návrat ze Standby podle příznaku `SBF` v `PWR->CSR` [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33).

**Stav mezi cykly** se ukládá do **záložních registrů** (`RTC->BKPxR`, 80 B) nebo do **záložní SRAM** (4 KB, jen F405/407) [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34). Větší data lze uložit do Flash *[vlastní úvaha]*.

### 5. Retention

> **⚡ Rychlá odpověď**
>
> Udrží pod napětím jen vybranou paměť nebo registry, zbytek čipu je vypnutý. Leží mezi **Stop** (stav zachován) a **Standby** (stav ztracen) [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193).

**📝 Vysvětlení**

**Retention** udrží pod napětím **jen vybranou paměť nebo registry**, zatímco zbytek čipu je vypnutý [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193). Není to samostatný režim, ale vlastnost hlubokého režimu [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193). Příklad: STM32L4 udrží ve Standby obsah **SRAM2** (bit `RRS`) [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=20), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34).

Řeší kompromis mezi **Stop** (zachová stav, ale vyšší spotřeba) a **Standby** (velmi nízká spotřeba, ale ztráta stavu) [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193). Probuzení sice proběhne přes reset, ale firmware si vezme data ze zachované RAM a nemusí dělat plnou inicializaci [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193). Hodí se pro periodické měření [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 186]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=191), [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 20]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=20), [[11, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=28), [[11, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=29), [[11, s. 30]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=30), [[11, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=31), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 10.4 Probouzení a energetický kompromis

### 1. Zdroje probuzení podle hloubky

> **⚡ Rychlá odpověď**
>
> - **Standby/Shutdown:** pin WKUP, RTC, NRST (Standby i IWDG). **Stop:** linky EXTI, RTC, u řady L i LPTIM, LPUART, I²C a komparátor. **Sleep:** jakékoli přerušení [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37).
> - **LPTIM** místo RTC, když není potřeba datum a čas: ve Stop stačí desítky nA [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194).

**📝 Vysvětlení**

Od nejhlubšího režimu, ve kterém ještě fungují:
- **Shutdown a Standby:** pin WKUP, **RTC** (alarm, periodické probuzení) a NRST, ve Standby i reset od IWDG [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37).
- **Stop:** navíc linky **EXTI** (hrany na pinech, PVD) [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37) a u řad L4 a U5 periferie **LPTIM**, **LPUART** (přijatý znak), I²C (shoda adresy) a komparátor [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37).
- **Sleep:** **jakékoli přerušení** (všechny periferie, SysTick, DMA) [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37).

**LPTIM je lepší než RTC**, když stačí jednorázový nebo periodický budík a není potřeba **datum a čas**: běží ve Stop za desítky nA, kdežto RTC odebírá 300–600 nA [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194). RTC je nutný pro kalendářní čas a jako jediný z nich funguje i ve Standby a Shutdown [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194). STM32F4 periodicky budí časovačem RTC [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37), [[11, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=38).

### 2. Latence roste s hloubkou a není zdarma

> **⚡ Rychlá odpověď**
>
> Hlubší režim vypne víc bloků a po probuzení se musí znovu rozběhnout oscilátory, PLL a Flash, ve Standby i celý software [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39). Během latence teče zvýšený proud [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39) a systém nereaguje *[vlastní úvaha]*.

**📝 Vysvětlení**

Čím hlubší režim, tím víc bloků je vypnutých a při probuzení se musí **znovu nastartovat**: regulátor a HSI (≈ 15 µs), napájení Flash (≈ 100 µs), PLL (100–300 µs), krystal HSE (jednotky ms) a ve Standby reset s celou inicializací [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39). Hlavní příčinou latence je rozběh oscilátorů [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39).

**Není zdarma:** během probuzení teče zvýšený proud (rozběh oscilátoru, zamykání PLL) [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39), ale neprovádí se užitečná práce *[vlastní úvaha]*. Hluboký režim se proto vyplatí jen při dostatečně dlouhém spánku (break-even) [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39).

### 3. Break-even perioda; Stop vs. Standby

> **⚡ Rychlá odpověď**
>
> - **Odvození:** hlubší režim ušetří za spánek $(P_{mělčí} - P_{hlubší})\,t$, ale probuzení stojí navíc $\Delta E_{wake}$. Rovnost obou dá [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40):
> - $t_{BE} = \dfrac{\Delta E_{wake}}{P_{mělčí} - P_{hlubší}}$; hlubší režim se vyplatí při delším spánku než $t_{BE}$ [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40).
> - **Stop:** krátké periody buzení, zachování RAM. **Standby:** dlouhé periody a malý stav [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40), [[11, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=41).

**📝 Vysvětlení**

![Energie režimů Stop a Standby podle délky spánku](magistr/B2M37AMP/img/s10-break-even.svg)

*Vlastní obrázek podle* [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40)*.*

Celková energie cyklu je $E = E_{sleep} + E_{wakeup} + E_{active}$ [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194). Hlubší režim ušetří $\Delta P = P_{mělčí} - P_{hlubší}$ za každou sekundu spánku, ale probuzení stojí navíc energii $\Delta E_{wake} = E_{wake,hlubší} - E_{wake,mělčí}$ [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40).

**Break-even** je délka spánku, při které se úspora právě vyrovná ceně probuzení [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40):

$$(P_{mělčí} - P_{hlubší}) \cdot t_{BE} = \Delta E_{wake}$$

$$t_{BE} = \frac{\Delta E_{wake}}{P_{mělčí} - P_{hlubší}}$$

- $t_{BE}$: hraniční délka spánku (s)
- $\Delta E_{wake}$: energie navíc na probuzení (J)
- $P_{mělčí}$, $P_{hlubší}$: příkony ve spánku (W)

Hlubší režim se vyplatí, pokud spánek trvá déle než $t_{BE}$ [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40).

- **Stop:** pro **krátké periody**, protože má levné probuzení [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=41), a tam, kde je nutné zachovat RAM [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32).
- **Standby:** pro **dlouhé periody**, kde levnější spánek převáží cenu startu firmwaru [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=41) a stav se vejde do záložních registrů [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34).

### 4. Race-to-sleep

> **⚡ Rychlá odpověď**
>
> Vyšší takt zkrátí aktivní okno, a tím i dobu, po kterou teče proud nezávislý na taktu [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=12), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42). Systém dřív usne [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195). U krátkých úloh se kvůli ceně zavěšení PLL nevyplatí [[11, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=43).

**📝 Vysvětlení**

![Náboj při rychlém a pomalém běhu](magistr/B2M37AMP/img/s10-race.svg)

*Vlastní obrázek podle* [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=12)*.*

Aktivní stav je řádově dražší než spánek, proto je nejlepší být aktivní co nejkratší dobu [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194). Při **vyšším taktu** se úloha dokončí **rychleji**: špičkový proud je sice vyšší, ale plocha pod křivkou proudu, tedy náboj, je menší [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42). Důvodem je **proud nezávislý na taktu** (regulátor, Flash, oscilátory, svod), který se rozloží na víc cyklů, takže energie na cyklus klesá [[11, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=12).

Podle skript je úlohu lepší doběhnout na 80 MHz za 1 ms a spát 999 ms než ji zpracovávat na 8 MHz 10 ms [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195). Neplatí to, když převáží cena zavěšení PLL (krátké úlohy) [[11, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=43) nebo když činnost čeká na vnější čas (přenos po UART, převod ADC) [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42).

### 5. Úskalí probouzení; ladění bez debuggeru

> **⚡ Rychlá odpověď**
>
> - **Úskalí:** po Stop běží HSI/MSI [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), nesmazané příznaky, SysTick stále budí [[11, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=44), přerušení těsně před `WFI` [[11, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=49), plovoucí piny [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195).
> - **Bez debuggeru:** sonda odebírá 100 µA až 10 mA a může blokovat vstup do hlubokého spánku [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=45).

**📝 Vysvětlení**

**Úskalí:**
- po Stop **běží HSI/MSI**, takže je nutné obnovit PLL a hodiny [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), jinak mají periferie jinou frekvenci (rychlost UART, časovače) [[11, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=25),
- **nesmazané příznaky** (EXTI, RTC, WUF) způsobí okamžité probuzení [[11, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=44),
- přerušení, které přijde **mezi testem příznaku a `WFI`**, zůstane nezpracované do dalšího probuzení. Řeší se testem i `WFI` při PRIMASK = 1, protože `WFI` skončí i kvůli maskovanému čekajícímu přerušení [[11, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=49), [[11, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=50),
- SysTick tik systém neustále budí, [[11, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=31), [[11, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=44)
- obsluha po probuzení použije periferii dřív, než jsou obnovené její hodiny [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=44), a plovoucí piny zvyšují odběr [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15),
- Standby = reset, takže je nutné ho rozlišit od běžného resetu příznakem `SBF` [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33).

**Bez debuggeru:** připojená sonda odebírá 100 µA až 10 mA a může zabránit vstupu do hlubokého režimu; bity `DBG_STOP` a `DBG_STANDBY` v `DBGMCU->CR` navíc nechávají hodiny běžet [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=45). Měřená spotřeba tak neodpovídá provozu [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15). Low-power se proto ladí bez sondy: výpisy přes UART nebo RTT a časování osciloskopem na pinu GPIO, který se nastaví na začátku ISR a vynuluje před uspáním [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=45).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 187]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=192), [[1, s. 188]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=193), [[1, s. 189]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=194), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=12), [[11, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=15), [[11, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=25), [[11, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=31), [[11, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=32), [[11, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=33), [[11, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=34), [[11, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=37), [[11, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=38), [[11, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=39), [[11, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=40), [[11, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=41), [[11, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=42), [[11, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=43), [[11, s. 44]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=44), [[11, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=45), [[11, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=49), [[11, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=50)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 10.5 Návrhové vzory nízké spotřeby

### 1. Vzor event-driven

> **⚡ Rychlá odpověď**
>
> Systém spí a budí ho jen **události**, ne polling. **ISR** jen signalizuje, **úloha** zpracovává a pak se systém hned uspí [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=48).

**📝 Vysvětlení**

Systém **většinu času spí** a probouzí ho jen **události** (EXTI, RTC, LPTIM, dokončení DMA), ne polling. Program je stavový automat: událost → přechod → akce → zpět do spánku [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=48).

- **Do ISR patří** jen zaznamenání události a **signalizace** (příznak, notifikace) [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=48), aby byla krátká [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42).
- **Do úlohy nebo hlavní smyčky patří** vlastní **zpracování**, po něm hned návrat do úsporného režimu [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=48).

### 2. DMA offload a úskalí

> **⚡ Rychlá odpověď**
>
> DMA plní buffer bez jádra, které spí a budí se jen **jednou za blok** (HT/TC) [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=51). **Úskalí:** koherence cache, sdílení bufferu mezi ISR a smyčkou a to, že ne každá periferie umí DMA v hlubokém Stop [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195).

**📝 Vysvětlení**

DMA přenáší vzorky (ADC, UART, SPI) do bufferu **bez účasti jádra**. Jádro může **spát (Sleep)** a probudí se jen po naplnění poloviny nebo celého **bloku** (HT/TC), a to i při vysoké vzorkovací frekvenci [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=51).

**Úskalí:**
- **koherence cache** (jádra s datovou cache, např. Cortex-M7): před čtením bufferu **invalidovat**, před vysíláním vyčistit (clean) [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71). STM32F4 datovou cache pro SRAM nemá [[11, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=51),
- **sdílení bufferu mezi ISR a hlavní smyčkou** [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195): dvojitý buffer a zpracování do doby naplnění druhé poloviny [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69), příznaky jako `volatile` [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[3, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=43),
- **podpora DMA v hlubokém Stop:** ne každá periferie ji má, je nutné ověřit v datasheetu [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195). Na STM32F4 DMA ve Stop nepracuje, jádro proto čeká jen ve Sleep [[11, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=51).

### 3. Power-gating

> **⚡ Rychlá odpověď**
>
> Fyzicky **odpojí napájení** senzoru, takže odstraní i jeho klidový proud, který software neovlivní. Po zapnutí je nutné počkat na ustálení (1–10 ms) [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=52).

**📝 Vysvětlení**

**Power-gating** **fyzicky odpojí napájení** senzoru nebo externího modulu spínačem (P-MOSFET nebo load switch řízený z GPIO). Odstraní tak **i statickou spotřebu** externího obvodu, kterou software vypnout nedokáže [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[11, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=52).

Příklad: senzor s klidovým proudem 50 µA, zapnutý 1 s z 900 s, přispěje průměrem jen ~55 nA; bez odpojení by trvale odebíral 50 µA [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=52). Před vypnutím je nutné dát i piny k senzoru do analogového režimu nebo log. 0, jinak ho napájejí přes ochranné diody [[11, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=52).

**Čas stabilizace:** po zapnutí potřebuje senzor typicky 1–10 ms na ustálení. Často se podcení a měření se pak zbytečně opakuje [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196). Doba ustálení se musí započítat do pracovního cyklu [[11, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=52).

### 4. Průměrný proud a životnost CR2032

> **⚡ Rychlá odpověď**
>
> 1. **Náboj cyklu** (čas × proud): start 0,25 + vzorkování 10,0 + výpočet 0,5 + spánek 0,899 = **11,649 mAs** [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196).
> 2. **Průměrný proud:** $I_{avg} = 11{,}649/900 = 0{,}0129$ mA = **12,9 µA** [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196).
> 3. **Životnost:** $220~\text{mAh}/0{,}01294~\text{mA} \approx 17\,000$ h ≈ **1,9 roku** [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196).
> 4. Dominuje vzorkování: $10/11{,}649 = 86\ \%$ *[vlastní výpočet podle* [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)*]*.

**📝 Vysvětlení**

![Profil proudu pracovního cyklu](magistr/B2M37AMP/img/s10-profil.svg)

*Vlastní obrázek podle* [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)*.*

**Krok 1: náboj jedné fáze**

$$Q = I \cdot t$$

- $Q$: náboj (mAs)
- $I$: proud ve fázi (mA)
- $t$: její trvání (s)

Fáze jednoho cyklu [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196):

- start senzoru: $0{,}05 \cdot 5{,}0 = 0{,}25$ mAs
- vzorkování: $1{,}00 \cdot 10{,}0 = 10{,}0$ mAs
- zpracování: $0{,}10 \cdot 5{,}0 = 0{,}5$ mAs
- spánek: $898{,}85 \cdot 0{,}001 = 0{,}899$ mAs

**Výsledek: Q = 11,649 mAs za cyklus** [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196).

**Krok 2: průměrný proud** [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)

$$I_{avg} = \frac{Q}{T}$$

- $T$ = 900 s: délka cyklu

$$I_{avg} = \frac{11{,}649\ \text{mAs}}{900\ \text{s}} = 0{,}01294\ \text{mA}$$

**Výsledek: 12,9 µA**.

**Krok 3: životnost baterie** [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)

$$t = \frac{C_{bat}}{I_{avg}}$$

- $C_{bat}$ = 220 mAh: kapacita CR2032

$$t = \frac{220\ \text{mAh}}{0{,}01294\ \text{mA}} \approx 17\,000\ \text{h}$$

$$\frac{17\,000\ \text{h}}{24} \approx 708\ \text{dní}$$

**Výsledek: asi 1,9 roku** (skripta počítají s 13 µA, tedy 16 900 h [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)). Jde o horní odhad, při pulzním odběru využitelná kapacita článku klesá [[11, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=55).

Dominuje **vzorkování** (86 % náboje), takže optimalizovat se musí aktivní fáze, ne spánek *[vlastní výpočet podle* [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)*]*. Slidy počítají jiný rozpočet: STM32F401 ve Standby (3 µA), který se kvůli watchdogu budí každých 20 s. Tam dominuje klidový proud (52 %) a buzení kvůli IWDG (38 %) [[11, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=54).

### 5. Energy harvesting a superkapacitor

> **⚡ Rychlá odpověď**
>
> Harvesting má smysl při **velmi nízkém průměrném odběru** (jednotky µA, desítky µW), který zdroj pokryje [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=55). **Superkapacitor** kryje krátké proudové špičky vysílání [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=53).

**📝 Vysvětlení**

**Energy harvesting** (solární článek [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=55), případně vibrace, teplo nebo rádiové pole *[mimo podklady předmětu]*) má smysl, když:
- zařízení má **velmi nízký průměrný odběr** srovnatelný s výkonem zdroje. Studie ve skriptech má 43 µW a solární panel 4–10 cm² dodá v budově stovky µW až jednotky mW [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196); slidy jsou opatrnější, 10 cm² při 300–500 lx dá 50–100 µW [[11, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=55),
- je výměna baterií drahá nebo nemožná *[vlastní úvaha]*,
- požaduje se dlouhý provoz bez obsluhy [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196).

**Superkapacitor** slouží jako **zásobník energie** na vysílací špičky [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196), [[11, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=53): zdroj dodává malý výkon průběžně, zatímco spotřeba je pulzní *[vlastní úvaha]*. Superkapacitor 0,1 F při 3,3 V uchová $\tfrac{1}{2}CV^2 \approx 0{,}54$ J [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196); využitelná je ale jen část podle rozsahu napětí, ve kterém obvod pracuje [[11, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=55), [[11, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=56).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=54), [[1, s. 96]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=101), [[1, s. 190]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=195), [[1, s. 191]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=196)
- [3] VÍTEK, S. *Přednáška 2: Čas, hodiny a periferie*: [[3, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=42), [[3, s. 43]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=43)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69), [[6, s. 71]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=71)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 48]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=48), [[11, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=51), [[11, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=52), [[11, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=53), [[11, s. 54]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=54), [[11, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=55), [[11, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=56)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 10.6 Spolehlivost: supervize a watchdog

### 1. Spolehlivost a nízká spotřeba

> **⚡ Rychlá odpověď**
>
> Úsporná zařízení běží roky **bez obsluhy**, takže musí sama poznat pokles napájení a zotavit se ze zaseknutí [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=58).

**📝 Vysvětlení**

Úsporné zařízení běží **roky bez obsluhy**. Musí samo **detekovat pokles napájení** (vybitá baterie, výpadek harvestingu) a **zotavit se ze zaseknutí** [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=58). Bez toho se MCU dostane pod funkční napětí a začne zapisovat poškozená data, nebo se zasekne ve spánku a nikdy se neprobudí [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197).

Řeší to hardwarové pojistky, které běží, i když program selže: supervize napětí, watchdog a hlídání hodin, k tomu diagnostika po resetu [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=58). Zaseknutí v aktivním režimu navíc baterii rychle vybije *[vlastní úvaha]*.

### 2. BOR vs. PVD

> **⚡ Rychlá odpověď**
>
> - **BOR:** pod prahem drží MCU v **resetu** [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).
> - **PVD:** programovatelný práh, vyvolá **přerušení** (varování) [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).
> - PVD je **nad** BOR, aby software stihl uložit data a přejít do bezpečného stavu [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).

**📝 Vysvětlení**

- **BOR (Brown-Out Reset):** hardwarově **drží MCU v resetu**, když napětí klesne pod práh (u STM32F4 ≈ 2,2 / 2,5 / 2,8 V). Chrání před nepředvídatelným chováním a poškozením Flash při nízkém napětí [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59). Podle skript ho u většiny MCU nelze vypnout [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197); u STM32F4 se nastavuje v option bytes a ve výchozím stavu je vypnutý [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).
- **PVD (Programmable Voltage Detector):** **programovatelný práh** (u STM32F4 2,0–2,9 V), při poklesu napětí vyvolá **přerušení** (EXTI 16), ne reset [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59), [[11, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=60).

Práh PVD se volí **nad prahem BOR**, aby software dostal **varování dřív** a stihl uložit stav, než přijde tvrdý reset [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).

### 3. Sekvence PVD → uložení → BOR reset

> **⚡ Rychlá odpověď**
>
> 1. **PVD** vyvolá přerušení [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59), [[11, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=60).
> 2. Software uloží kritická data do záložních registrů nebo záložní SRAM [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=60), [[11, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=61).
> 3. **BOR** resetuje a drží MCU do obnovení napětí [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).
>
> Chrání integritu dat a bezpečnost řízených zařízení [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197).

**📝 Vysvětlení**

![Pokles napájení s prahy PVD a BOR](magistr/B2M37AMP/img/s10-pvd-bor.svg)

*Vlastní obrázek podle* [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59)*.*

1. Napětí klesá (vybitá baterie, odpojení), **PVD** zjistí pokles pod svůj práh a vyvolá **přerušení** [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=60).
2. Obsluha **rychle uloží kritická data** a uvede MCU do Standby [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=60). Času je málo, ve slidech ≈ 2,6 ms (10 mA z kondenzátoru 100 µF), a sektor Flash se maže stovky ms. Ukládá se proto do **záložních registrů**, záložní SRAM nebo předem smazané oblasti Flash [[11, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=61).
3. Napětí dál klesne pod práh **BOR**, který MCU **resetuje** a drží v resetu, dokud se napětí neobnoví [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).

Chrání **integritu dat**: zapíšou se, dokud je napětí v pořádku, a reset přijde na již konzistentním stavu [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197). BOR zároveň brání činnosti procesoru a Flash při nedostatečném napětí [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59).

### 4. IWDG vs. WWDG

> **⚡ Rychlá odpověď**
>
> - **IWDG:** vlastní LSI, běží i ve Stop a Standby; odhalí zaseknutí, i když vypadnou hlavní hodiny [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62).
> - **WWDG:** takt z APB, ve Stop stojí; odhalí i **příliš brzké** obnovení (mimo okno), má přerušení před resetem [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62).

**📝 Vysvětlení**

![Okno, ve kterém se smí obnovit WWDG](magistr/B2M37AMP/img/s10-wwdg.svg)

*Vlastní obrázek podle* [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62)*.*

| | IWDG (nezávislý) | WWDG (okénkový) |
|---|---|---|
| Takt | vlastní **LSI** (~32 kHz), nezávislý na hlavních hodinách | z **APB** (systémové hodiny) |
| Ve spánku | **běží i ve Stop/Standby** (nelze zastavit, jen zmrazit v debug nebo podle option bytes), takže je nutné ho budit nebo zvolit periodu | **zastaví se** s hodinami APB (Stop) |
| Odhalí | **zaseknutí** programu, selhání hlavních hodin | zaseknutí **i příliš brzké** obnovení (refresh mimo okno), tedy chybný běh a předčasné nebo pozdní provedení, poruchy sekvence |
| Navíc | jednoduchý, maximální nezávislost | early wakeup přerušení před resetem (uložení diagnostiky) |

Vlastnosti v tabulce jsou podle skript [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198) a slidů [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62). LSI má u STM32F4 17–47 kHz [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62). Na STM32F4 nejde IWDG ve Stop a Standby pozastavit (nejdelší doba do resetu je ≈ 22 s, takže se MCU musí budit), u STM32L4 a U5 to dovolí option bity; při ladění ho zastaví `DBG_IWDG_STOP` [[11, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=64).

### 5. RCC_CSR a obsluha watchdogu z jednoho místa

> **⚡ Rychlá odpověď**
>
> **`RCC->CSR`** drží příznaky příčiny resetu (IWDG, WWDG, BOR, zapnutí napájení, NRST, softwarový), mažou se bitem `RMVF` [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=70). Watchdog se obnovuje z jednoho místa, jinak by zakryl chybu, kterou má odhalit [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=70).

**📝 Vysvětlení**

Registr **`RCC->CSR`** obsahuje **příznaky příčiny resetu**: `IWDGRSTF` (IWDG), `WWDGRSTF` (WWDG), `BORRSTF` (brown-out), `PORRSTF` (power-on), `PINRSTF` (NRST pin), `SFTRSTF` (softwarový), `LPWRRSTF` (low-power). Po startu se přečtou (zalogují) a smažou bitem `RMVF`, aby byly platné pro příští reset [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=70).

Watchdog se obsluhuje **z jednoho místa**; roztroušená obsluha by zakryla právě tu chybu, kterou má odhalit [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198). V RTOS to dělá dohledová úloha, která ho obnoví, až když všechny sledované úlohy potvrdily činnost [[11, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=70), [[11, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=85). Do obsluhy přerušení obnova nepatří: přerušení běží, i když úloha stojí [[11, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=86).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 192]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=197), [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=58), [[11, s. 59]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=59), [[11, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=60), [[11, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=61), [[11, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=62), [[11, s. 64]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=64), [[11, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=70), [[11, s. 85]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=85), [[11, s. 86]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=86)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 10.7 RTOS v low-power

### 1. Idle task jako místo pro uspání

> **⚡ Rychlá odpověď**
>
> Idle běží, jen když **žádná úloha není připravena**, takže se uspáním (`WFI`) nic nezdrží. Úlohy se proto musí **blokovat** (fronta, semafor, `vTaskDelay`), ne aktivně čekat [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=78).

**📝 Vysvětlení**

Plánovač spustí **idle task**, až když jsou **všechny ostatní úlohy blokované**, takže procesor nikdo nepotřebuje. Je to správné místo pro uspání: `WFI` v idle hooku nebo tickless idle [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=78).

**Úlohy se musí blokovat** (`vTaskDelay`, čekání na notifikaci nebo frontu), ne cyklicky dotazovat, jinak se idle nikdy nespustí [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[11, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=78). Sám idle hook se blokovat nesmí [[11, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=78).

### 2. Tickless idle

> **⚡ Rychlá odpověď**
>
> **Problém:** SysTick budí procesor každou 1 ms, i když se nic neděje. **Řešení:** zastavit tik, uspat jádro na jeden dlouhý interval měřený LPTIM/RTC a po probuzení posunout čas RTOS [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79).

**📝 Vysvětlení**

![Buzení tikem a tickless idle](magistr/B2M37AMP/img/s10-tickless.svg)

*Vlastní obrázek podle* [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79)*.*

**Problém:** periodický **SysTick** (např. 1 kHz) **budí procesor každou 1 ms**, i když nic nečeká. Systém nikdy nespí dlouho, nemůže jít do hlubokého režimu a spotřeba je vysoká [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=78), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79).

**Řešení:** plánovač zná okamžik nejbližšího odblokování úlohy. **Zastaví SysTick**, naprogramuje **úsporný časovač** (LPTIM, RTC), uspí MCU a po probuzení **posune čas RTOS** o skutečně uplynulou dobu [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79). Zapíná se `configUSE_TICKLESS_IDLE`: hodnota 1 je vestavěná varianta se Sleep, hodnota 2 vlastní `vPortSuppressTicksAndSleep()`, která umí i Stop [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=80).

### 3. `PreSleepProcessing` a `PostSleepProcessing`

> **⚡ Rychlá odpověď**
>
> - **Pre:** před uspáním vypne periferie a ztlumí I/O [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199).
> - **Post:** po probuzení obnoví hodiny (PLL) a periferie [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199).
> - Nutné proto, že bez nich zůstane periferie zapnutá a spánek nebude hluboký [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199).

**📝 Vysvětlení**

Ve skriptech jsou to funkce volané **před uspáním** a **po probuzení** uvnitř `vPortSuppressTicksAndSleep` [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199). Vestavěná varianta FreeRTOS má pro stejný účel makra `configPRE_SLEEP_PROCESSING` a `configPOST_SLEEP_PROCESSING` [[11, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=80).
- **Pre:** uspí ovladače: vypne periferie a ztlumí I/O [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199). Pokud některá periferie právě přenáší data, musí se místo Stop použít jen Sleep [[11, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=82).
- **Post:** po probuzení **obnoví** hodiny, PLL a periferie [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=81).

Jsou nutné: bez nich zůstane viset zapnutá periferie a spánek nebude hluboký [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199) a po Stop by jádro běželo z HSI místo z PLL [[11, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=81). Plánovač sám konkrétní periferie aplikace nezná *[vlastní úvaha]*.

### 4. Direct-to-task notification pro low-power

> **⚡ Rychlá odpověď**
>
> Notifikace je **přímo v TCB** úlohy, nepotřebuje samostatný objekt a odblokování je až o 45 % rychlejší než binárním semaforem [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63), [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199). Každé probuzení je tak kratší *[vlastní úvaha]*.

**📝 Vysvětlení**

Notifikační slovo je **přímo v TCB** cílové úlohy, takže není potřeba samostatný objekt ani další RAM [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63). Podle dokumentace FreeRTOS je odblokování úlohy až o 45 % rychlejší než binárním semaforem [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63); skripta ji označují za nejrychlejší a nejlevnější mechanismus FreeRTOS [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199). Omezení: jediný příjemce [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63).

Pro low-power je důležité, že **každé probuzení je kratší**: ISR → notify → úloha proběhne s menší režií [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), systém dřív usne a ušetří energii na každé události *[vlastní úvaha]*.

### 5. ISR → notify → task bez tick-based probouzení

> **⚡ Rychlá odpověď**
>
> Úloha se zablokuje na notifikaci bez timeoutu (`ulTaskNotifyTake(pdTRUE, portMAX_DELAY)`) a budí ji **jen ISR** při skutečné události. Mezi událostmi je jádro v tickless Stopu [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=83).

**📝 Vysvětlení**

Úloha se místo periodické kontroly **zablokuje** na notifikaci bez timeoutu (`ulTaskNotifyTake(pdTRUE, portMAX_DELAY)`) a probudí ji **jen ISR** (`vTaskNotifyGiveFromISR`), když událost skutečně nastane [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199), [[11, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=83). Varianta s `vTaskDelay` by naopak udržovala systémový tik v chodu [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199).

Mezi událostmi neběží žádné probouzení tikem a po zpracování se plánovač vrátí do idle [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199). Pozor na periferie: UART na STM32F4 ve Stop nepracuje, během příjmu proto musí ovladač dovolit jen Sleep [[11, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=82), [[11, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=83).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 193]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=198), [[1, s. 194]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=199)
- [10] VÍTEK, S. *Přednáška 9: RTOS*: [[10, s. 63]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec09-2026.pdf&page=63)
- [11] VÍTEK, S. *Přednáška 10: Nízká spotřeba a spolehlivost*: [[11, s. 78]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=78), [[11, s. 79]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=79), [[11, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=80), [[11, s. 81]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=81), [[11, s. 82]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=82), [[11, s. 83]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec10-2026.pdf&page=83)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
