# Skripta 11: Číslicové zpracování signálů na MCU

*Zdroje:* skripta *Aplikace mikroprocesorů* (S. Vítek, 2026), [Skripta, str. 198](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203) až 213; [Prezentace 11](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf). Otázky jsou kontrolní otázky ze skript, odpovědi jsou vypracované a ověřené proti textu skript.

> [!important] Jádro kapitoly
>
> - **Rozpočet:** $f_{CPU}/f_s$ taktů na vzorek; 168 MHz a 48 kHz dá 3500.
> - **float32:** 1 + 8 + 23 bitů, relativní krok $2^{-23} \approx 1{,}19 \cdot 10^{-7}$, neporovnávat `==`.
> - **Qm.n:** $x = X/2^n$, krok $2^{-n}$, rozsah $\langle -2^{m-1};\ 2^{m-1} - 2^{-n} \rangle$ ($m$ včetně znaménka). $Q_n \times Q_n = Q_{2n}$, posun zpět se zaokrouhlením $+2^{n-1}$, saturace.
> - **FPU** se zapíná překladačem i v `CPACR`. Bez zapnutí HardFault. Lazy stacking rezervuje místo a registry uloží až při první FPU instrukci v ISR.
> - **FIR:** $y[n] = \sum h[k] x[n-k]$, vždy stabilní, lineární fáze, hodně MAC. **IIR biquad:** málo MAC, může být nestabilní, citlivý na kvantování.
> - **`__SMLAD`:** dvě násobení Q15 s akumulací za takt. Ruční float bez FPU 37 % CPU, CMSIS Q15 0,05 %.
> - **FFT:** $N\log_2 N$ místo $N^2$, $\Delta f = f_s/N$, reálná dá $N/2+1$ binů. Okno (Hann) tlumí prosakování, doplnění nulami rozlišení nezvýší.
> - **CORDIC:** sin, cos, atan2 posuny a součty. **FMAC:** hardwarový FIR/IIR (STM32G4).
> - **PID:** $u = K_p e + K_i T_s \sum e + K_d \frac{e_k - e_{k-1}}{T_s}$, pevná perioda, anti-windup, derivace z měřené veličiny s filtrem.

---

## 11.1 Proč DSP na MCU

*Zdroj:* [Skripta, str. 198](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=203)


### 1. Proč neposílat syrová data do cloudu

1. **Šířka pásma a cena přenosu:** syrová data (audio, vibrace, kHz × N kanálů) jsou objemná, přenos je drahý a sítě (LoRa, NB-IoT, BLE) na to nestačí.
2. **Spotřeba energie:** rádio je nejdražší komponenta (mA). Přenos 1 bajtu stojí víc energie než tisíce MAC operací lokálně, takže zpracováním na místě a odesláním jen výsledku (příznaku) se ušetří řádově.
3. **Latence a real-time:** odezva přes síť má desítky až stovky ms a je nepředvídatelná. Pro řízení a reakci (motor, ochrana) je to nepřijatelné.
4. **Spolehlivost a soukromí:** výpadek sítě znamená, že zařízení nefunguje. Syrová data (zvuk, obraz) jsou citlivá, takže lokální zpracování zlepšuje ochranu soukromí a bezpečnost.

### 2. Rozpočet cyklů na vzorek

Počet taktů procesoru, které jsou k dispozici na zpracování jednoho vzorku: $N_{cyc} = \dfrac{f_{CPU}}{f_s}$, případně krát počet kanálů ve jmenovateli.

Například $f_{CPU} = 168~\text{MHz}$, $f_s = 48~\text{kHz}$: $168\cdot10^6 / 48\cdot10^3 = 3500$ cyklů na vzorek. Z toho je nutné odečíst režii (přerušení, DMA, ostatní úlohy). Algoritmus (FIR s N tapy ≈ N MAC + režie) musí vyjít pod tento rozpočet, jinak systém nestíhá (overrun).

### 3. Cortex-M pro real-time DSP

- **jednocyklové MAC** a **DSP/SIMD instrukce** (M4, M7, M33): 2× 16b MAC za takt (`SMLAD`), saturace,
- **FPU** single precision (M4F) se `VFMA` (fused MAC),
- **deterministická a nízká latence přerušení** (NVIC, 12 taktů), bez MMU a s malou nebo žádnou cache, takže je předvídatelné časování (WCET),
- **DMA** a časovači spouštěné periferie (ADC, DAC, I2S) pro kontinuální proudy,
- knihovna **CMSIS-DSP** (optimalizované FIR, IIR, FFT, matice),
- nízká spotřeba a cena a integrace s řízením a periferiemi na jednom čipu.

### 4. Plovoucí vs. pevná řádová čárka

- **Plovoucí (float32):** velký **dynamický rozsah**, jednoduchý vývoj (není nutné škálovat, přetečení prakticky nehrozí), přímý přenos algoritmu z MATLABu nebo Pythonu. **Vyžaduje FPU** (jinak velmi pomalá emulace) a 4 B na hodnotu.
- **Pevná (Q15, Q31):** **rychlá na jádrech bez FPU**, SIMD (2× Q15 v jednom registru), menší paměť (Q15 = 2 B), deterministická a bit-přesná. **Nevýhody:** omezený rozsah, nutnost **ručního škálování**, hlídání přetečení (saturace), kvantizační šum a složitější vývoj.

**Volba:** float tam, kde je FPU (M4F, M7) a algoritmus je citlivý na rozsah (IIR vyšších řádů, PID s velkým rozsahem). Pevná čárka na **MCU bez FPU** (M0, M3), pro **maximální propustnost** (SIMD Q15, audio), úsporu paměti a energie a když vstupní data jsou celočíselná z ADC.

### 5. Proč je ISR s FPU drahá

Když přerušená úloha nebo ISR používá FPU, musí se při přerušení uložit i **kontext FPU**: **rozšířený rámec** S0–S15 + FPSCR = 17 slov (**68 B**), se zarovnáním 18 slov navíc (26 místo 8 slov). Ukládání a obnova stojí desítky taktů a **zvyšuje latenci přerušení**, spotřebu zásobníku (každá úloha a ISR potřebuje víc místa) a čas přepnutí kontextu v RTOS (S16–S31 navíc).

Lazy stacking to zmírňuje: místo se rezervuje, ale registry se uloží jen pokud ISR skutečně použije FPU. Proto je vhodné FPU v ISR nepoužívat.

## 11.2 Číselné formáty

*Zdroj:* [Skripta, str. 199](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=204)


### 1. float32; double v embedded

**float32 (IEEE 754):** 1 bit **znaménko**, 8 bitů **exponent** (s posunem bias 127), 23 bitů **mantisa** (zlomková část, implicitní úvodní 1). Hodnota je $(-1)^s \cdot 1.m \cdot 2^{e-127}$. Přesnost je asi 7 platných číslic a rozsah ~$10^{\pm 38}$.

**double** (64 b) je v embedded nevhodný: FPU Cortex-M4 je **jen single precision**, takže double se **emuluje softwarem** a je řádově pomalejší (desítky až stovky taktů). Má dvojnásobnou paměť a vlivem implicitních konverzí se dostane i tam, kde nebyl zamýšlen (konstanta `0.1` bez `f` je double). Proto se používá `-Wdouble-promotion` a přípona `f`.

### 2. Strojové epsilon a proměnné rozlišení

**Strojové epsilon** je vzdálenost od 1 k nejbližšímu dalšímu číslu. Pro float32 je $\varepsilon = 2^{-23} \approx 1{,}19\cdot10^{-7}$. Rozlišení je **relativní**: krok mezi čísly je úměrný jejich velikosti.

**Důsledky:**
1. **Přičítání malého čísla k velkému se ztratí** (absorpce): např. `16 777 216.0f + 1.0f == 16 777 216.0f`. Akumulátor (integrátor, čítač času, suma) při velké hodnotě přestane růst.
2. **Nelze porovnávat na rovnost** (`==`): výsledky výpočtů se liší v posledních bitech, takže porovnává se s tolerancí ($|a-b| < \varepsilon|a|$). Odečítání blízkých čísel ztrácí platné číslice (katastrofické krácení).

### 3. Float bez FPU; důsledky pro filtry

Bez FPU se každá float operace **emuluje knihovní funkcí** (`__aeabi_fadd`, `__aeabi_fmul`): **desítky až ~100 taktů** na sčítání nebo násobení místo 1 (dělení ještě víc). Je to 20–100× pomalejší než celočíselná operace.

Pro **filtry** (N MAC na vzorek) to znamená, že float filtr bez FPU snadno **přesáhne rozpočet cyklů** na vzorek. Na jádrech bez FPU se filtry implementují v **pevné řádové čárce (Q15, Q31)** s CMSIS-DSP, případně se sníží řád filtru nebo $f_s$.

### 4. Formát Qm.n; $Q_n \times Q_n = Q_{2n}$

**Qm.n:** číslo v doplňkovém kódu s **m celočíselnými** (bez znaménkového bitu, podle konvence) a **n zlomkovými** bity. Hodnota = celé číslo / $2^n$. Rozlišení je $2^{-n}$ a rozsah $[-2^m, 2^m - 2^{-n}]$. Například **Q15** (Q0.15 v 16 bitech): rozsah $[-1, 1)$, rozlišení $2^{-15}$.

**Pravidlo:** při násobení dvou čísel s $n$ zlomkovými bity: $\dfrac{a}{2^n}\cdot\dfrac{b}{2^n} = \dfrac{ab}{2^{2n}}$. Výsledek celočíselného součinu má **2n zlomkových bitů** a dvojnásobnou šířku. Q15 × Q15 = Q30 v 32 bitech. Zpět na Q15 se dostaneme **posunem vpravo o n** (`>> 15`), ideálně se zaokrouhlením a saturací.

### 5. Saturace vs. wrap-around; zaokrouhlení vs. ořezání

**Wrap-around:** při přetečení doplňkový kód přeteče na opačný konec rozsahu (velké kladné číslo se stane velkým záporným). V signálu to je **obrovská chyba** (skok o celý rozsah, prasknutí ve zvuku, nestabilita regulátoru nebo filtru). **Saturace** výsledek omezí na maximum nebo minimum. Chyba je pak jen ořez špičky (malé zkreslení) a průběh zůstává spojitý. DSP instrukce (`QADD`, `SSAT`) saturují hardwarově.

**Ořezání (truncation)** po posunu (`>> n`) zahodí spodní bity, tedy zaokrouhlí **vždy dolů** (k −∞). Vznikne **systematická chyba (bias)** průměrně −½ LSB, která se v rekurzivních filtrech a akumulaci sčítá. **Zaokrouhlení** (přičíst $2^{n-1}$ před posunem) má chybu ±½ LSB **se střední hodnotou ~0**, takže bez posunu stejnosměrné složky.

## 11.3 FPU a DSP instrukce

*Zdroj:* [Skripta, str. 201](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206)


### 1. Registrový soubor FPU a FPSCR

FPU (Cortex-M4F, FPv4-SP) má **32 single-precision registrů S0–S31** (lze je chápat i jako 16 double registrů D0–D15 pro přesuny). Podle AAPCS jsou S0–S15 caller-saved (argumenty a návratová hodnota) a S16–S31 callee-saved.

**FPSCR** (Floating-Point Status and Control Register) obsahuje:
- **příznaky porovnání** N, Z, C, V (přenášené do APSR přes `VMRS`),
- **režim zaokrouhlení** (RMode: k nejbližšímu, k +∞, −∞, k nule),
- **příznaky výjimek** (kumulativní): IOC (neplatná operace), DZC (dělení nulou), OFC (přetečení), UFC (podtečení), IXC (nepřesný výsledek), IDC (denormál),
- režimy **flush-to-zero** (FZ), **default NaN** (DN) a AHP (half-precision).

### 2. Podmínky pro použití FPU; CPACR

1. **Překlad pro FPU:** kompilátor musí generovat FPU instrukce (`-mfpu=fpv4-sp-d16 -mfloat-abi=hard` nebo `softfp`), jinak se použije softwarová emulace.
2. **Povolení FPU za běhu:** zapnout přístup ke koprocesorům CP10 a CP11 v registru **`SCB->CPACR`** (`CPACR |= (0xF << 20)`) a pak `DSB` a `ISB`. Obvykle v `SystemInit`.

Pokud **povolení v CPACR chybí** a vykoná se FPU instrukce, procesor vyvolá **UsageFault (NOCP, no coprocessor)**, který bez povolení eskaluje na **HardFault**. Program spadne hned při první float operaci (často už v startup kódu nebo `printf`).

### 3. Co FPU umí a neumí

**Umí (hardwarově):** sčítání, odčítání, násobení (1 takt), **fused MAC** `VFMA` (MAC s jedním zaokrouhlením), porovnání, absolutní hodnotu, negaci, převody int ↔ float a fixed ↔ float, přesuny. **Dělení `VDIV`** a **odmocninu `VSQRT`** také, ale **pomalu** (~14 taktů, iterativně).

**Neumí:** goniometrické funkce (sin, cos, atan), exp, log a mocniny. Ty jsou **knihovní funkce** (řady, aproximace) za desítky až stovky taktů. Double FPU nemá vůbec.

**Důsledky:**
- **dělení** nahradit **násobením převrácenou hodnotou** (předpočítanou konstantou),
- **odmocninu** používat jen kde je nutná (porovnávat kvadráty),
- **trigonometrii** řešit **tabulkou** (LUT s interpolací), rychlými aproximacemi (`arm_sin_f32`) nebo **CORDICem** (G4).

### 4. Lazy stacking

Při vstupu do přerušení, když přerušený kód používal FPU, hardware **jen rezervuje místo** na zásobníku pro rozšířený rámec (S0–S15, FPSCR), ale **registry FPU neuloží** (bit `LSPACT`, adresa uložena ve `FPCAR`). Uloží je až tehdy, pokud ISR **skutečně provede FPU instrukci** (lazy, na vyžádání).

Pokud ISR FPU nepoužije (typický případ), latence přerušení zůstane **jako bez FPU** (12 taktů) a ušetří se 18 zápisů a čtení. Řídí to bity `ASPEN` a `LSPEN` ve `FPCCR`.

### 5. `__SMLAD` a CMSIS-DSP

`__SMLAD(x, y, acc)` (Signed Multiply Accumulate Dual) vezme dvojice **16bitových** hodnot zabalené v 32bitových registrech `x` a `y`, vynásobí **obě dvojice současně** a oba součiny přičte k akumulátoru: `acc + x.lo*y.lo + x.hi*y.hi`. To jsou **2 MAC za 1 takt** (SIMD).

**Ruční SIMD implementace** (intrinsics, zabalení dvou Q15 vzorků do jednoho 32b čtení, rozvinutí smyčky) je přesně to, co dělá **CMSIS-DSP** uvnitř (např. `arm_fir_q15`, `arm_dot_prod_q15`). Knihovna je ručně optimalizovaná, otestovaná a přenositelná mezi jádry (s variantami pro M0, M4, M7 a Helium). Obvykle je lepší **použít CMSIS-DSP** než psát vlastní SIMD. Ruční kód má smysl jen pro speciální případy.

### 6. Generátor v Q15 vs. float bez FPU

Na jádře **bez FPU** je každá float operace emulovaná (**desítky taktů**). Generátor (DDS, výpočet vzorku sinusovky, fázový akumulátor, interpolace z tabulky) v **Q15** používá jen celočíselné operace: **1 takt** na násobení a sčítání, posuny, případně **SIMD** (2 vzorky najednou). Data jsou 16bitová (méně paměti a přenosů, tabulka ve Flash poloviční) a odpadají konverze. Rozdíl je proto **řádový** (10–100×).

## 11.4 Číslicová filtrace

*Zdroj:* [Skripta, str. 203](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=208)


### 1. FIR filtr

$y[n] = \sum_{k=0}^{N-1} b_k\, x[n-k]$

**Struktura:** **zpožďovací linka** (posuvný registr nebo kruhový buffer) s posledními $N$ vstupními vzorky, každý vzorek se násobí **koeficientem (tapem)** $b_k$ a součiny se **sečtou**. Nemá zpětnou vazbu: výstup závisí jen na vstupech. Impulsní odezva je konečná a rovná se koeficientům. Při symetrických koeficientech má **lineární fázi** a je **vždy stabilní**.

### 2. Cena filtru s N tapy

Na každý výstupní vzorek je potřeba **N operací MAC** (násobení koeficientu se vzorkem a přičtení) plus N čtení vzorků a koeficientů a posun linky.

**Vztah k rozpočtu:** $N \cdot c_{MAC} + \text{režie} \le f_{CPU}/f_s$. Například pro 3500 cyklů na vzorek (168 MHz, 48 kHz) a ~1 takt na MAC (Q15 SIMD dokonce 0,5) se vejde FIR s ~stovkami až tisíci tapů. Bez FPU ve floatu (~50 taktů na MAC) jen ~70 tapů (3500/50). Délka filtru (selektivita) je tak přímo omezena rozpočtem.

### 3. Ruční float bez FPU vs. CMSIS Q15

Ruční float FIR **na jádře bez FPU** stojí na jednu MAC desítky taktů (emulace `__aeabi_fmul` a `fadd`) plus režii smyčky. **CMSIS `arm_fir_q15`** používá celočíselné **SIMD `__SMLAD`** (2 MAC za takt), 64bitový akumulátor, rozvinutí smyčky, kruhový stavový buffer a zpracování bloků.

Skripta (str. 203–204, 211) uvádějí **6020 taktů** (37 % CPU) pro ruční float bez FPU a **20 taktů** pro CMSIS Q15, tedy zhruba **300×** (uvedených 0,05 % CPU by odpovídalo i víc). Je dán **emulací plovoucí čárky** (oproti nativní celočíselné aritmetice), **SIMD** (2 MAC za instrukci), menší šířkou dat (16 b: dvojnásobek dat na čtení z paměti) a optimalizací smyčky.

### 4. Zpracování po blocích a DMA

Zpracování vzorek po vzorku má **režii** na každý vzorek: volání funkce, přerušení, načtení stavu a koeficientů, nastavení smyčky. **Blokové zpracování** (`blockSize` vzorků najednou) rozloží režii na celý blok, umožní rozvinutí smyček a SIMD a lépe využívá cache a registry.

Navazuje to přímo na **DMA s dvojitým bufferem**: DMA naplní polovinu bufferu (HT/TC přerušení), CPU zpracuje **celý blok** jedním voláním `arm_fir_q15(…, blockSize)` a výsledek jde opět blokově přes DMA na výstup (DAC, I2S). Velikost bloku určuje kompromis mezi **efektivitou a latencí**.

### 5. FIR vs. IIR

| | FIR | IIR |
|---|---|---|
| Zpětná vazba | ne | ano (rekurzivní) |
| Stabilita | vždy stabilní | může být nestabilní (póly, kvantizace koeficientů) |
| Fáze | lineární (symetrické koef.) | nelineární |
| Řád pro danou strmost | vysoký (desítky až stovky tapů) | nízký (2.–8. řád), řádově levnější |
| Citlivost na čárku | malá | velká (biquad kaskády, Q31 nebo float) |

**FIR** zvolíme, když je potřeba **lineární fáze** (audio, komunikace, tvar signálu), garantovaná stabilita a výpočetní výkon stačí. **IIR** zvolíme, když je potřeba **strmý filtr s malým výpočtem a pamětí** (anti-hum, DC filtr, jednoduché dolní propusti, ekvalizér) a nelineární fáze nevadí. Implementuje se jako kaskáda biquadů (`arm_biquad_cascade_df1`).

## 11.5 FFT a spektrální analýza

*Zdroj:* [Skripta, str. 204](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=209)


### 1. DFT vs. FFT

Přímá DFT $X[k] = \sum_{n=0}^{N-1} x[n] e^{-j2\pi kn/N}$ vyžaduje pro každý z $N$ binů $N$ komplexních násobení, tedy složitost **O(N²)**. Pro $N = 1024$ je to ~1 milion komplexních MAC, což je na MCU v reálném čase nepoužitelné.

**FFT** (Cooley–Tukey) využívá periodicitu a symetrii twiddle faktorů a rekurzivně dělí DFT na menší. Složitost je **O(N log₂ N)**, pro $N = 1024$ asi 10 000 operací, tedy **~100× méně**.

### 2. Radix-2, butterfly, twiddle faktor

**Radix-2 (decimace v čase):** DFT délky $N$ (mocnina 2) se rozdělí na DFT **sudých** a **lichých** vzorků délky $N/2$ a rekurzivně až na DFT délky 2. Je to $\log_2 N$ stupňů, každý s $N/2$ motýlky.

**Butterfly (motýlek):** základní operace, která ze dvou vstupů $a, b$ vytvoří dva výstupy: $a' = a + W b$, $b' = a - W b$. Jedno komplexní násobení a dvě sčítání.

**Twiddle faktor:** komplexní exponenciála $W_N^k = e^{-j2\pi k/N}$ (otáčecí koeficient), kterou se násobí liché větve. Předpočítává se do tabulky.

### 3. Dvě pasti ruční FFT a CMSIS-DSP

1. **Bitová reverze pořadí:** radix-2 FFT dává (nebo vyžaduje) vzorky v **bit-reversed** pořadí indexů. Bez přeuspořádání je výstup přeházený. CMSIS má parametr `bitReverseFlag` a předpočítanou tabulku (`arm_cfft_f32(&arm_cfft_sR_f32_len1024, buf, 0, 1)`).
2. **Škálování a přetečení (u pevné čárky)**, případně správné **twiddle faktory**: v každém stupni může hodnota vzrůst až 2×, takže v Q15 by přetekla. CMSIS **škáluje** (posun o 1 bit na stupeň, výstup je v jiném Q formátu, např. `arm_cfft_q15` dělí N) a dokumentuje výstupní formát. Dodává i předpočítané a ověřené tabulky twiddle faktorů pro každou délku.

Ruční implementace navíc bývá pomalá. CMSIS používá optimalizovaný radix-4/8 a SIMD.

### 4. N/2+1 binů u reálného signálu; okénkování

Pro **reálný** vstup je spektrum **hermitovsky symetrické**: $X[N-k] = X^*[k]$. Druhá polovina je komplexně sdružené zrcadlo první a nenese novou informaci. Stačí biny $0 \ldots N/2$, tedy **N/2+1** binů (od DC po Nyquist). CMSIS `arm_rfft_fast_f32` toho využívá a počítá rychleji.

**Spektrální únik:** FFT předpokládá, že úsek je **periodický**. Pokud signál nemá v okně celistvý počet period, na okrajích vznikne skok (nespojitost) a energie jedné frekvence se „rozteče“ do sousedních binů (široké postranní laloky). **Okénkování** (Hann, Hamming, Blackman) vynásobí úsek funkcí, která **plynule klesá k nule na okrajích**, takže skok zmizí a postranní laloky se výrazně potlačí. Cenou je širší hlavní lalok (horší rozlišení) a útlum amplitudy (korekční faktor).

### 5. Frekvenční rozlišení; zero-padding

**Rozlišení** $\Delta f = \dfrac{f_s}{N} = \dfrac{1}{T_{okna}}$ je dané **délkou pozorování** (doba záznamu $N/f_s$). Lepší rozlišení vyžaduje delší záznam.

**Zero-padding** (doplnění nulami na větší N) **jen interpoluje** spektrum, tedy vypočítá víc bodů na **téže** spojité křivce (DTFT okna). Spektrum vypadá hladší a lze přesněji odečíst vrchol, ale **nepřidá informaci**: dvě blízké frekvence, které se v krátkém okně slily do jednoho laloku, zůstanou slité. Šířka hlavního laloku je stále dána původní délkou dat.

### 6. Spektrogram (STFT)

**STFT (Short-Time Fourier Transform):** signál se rozdělí na **krátké, překrývající se okénkované úseky** a z každého se spočítá FFT. Spektrogram je 2D zobrazení **frekvence × čas** (amplituda jako barva). Ukazuje, jak se spektrum **mění v čase** (řeč, hudba, vibrace stroje, náběh motoru).

**Kompromis (princip neurčitosti):** **krátké okno** dává dobré **časové** rozlišení, ale špatné **frekvenční** ($\Delta f = f_s/N$ velké). **Dlouhé okno** dává jemné frekvenční rozlišení, ale rozmaže časové změny. Obojí současně nejde ($\Delta t \cdot \Delta f \ge$ konst.). Volí se podle aplikace (wavelety tento kompromis přizpůsobují frekvenci).

## 11.6 Matematické akcelerátory (STM32G4)

*Zdroj:* [Skripta, str. 207](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=212)


### 1. Úzká hrdla a princip

1. **Transcendentní funkce** (sin, cos, atan2, modul, odmocnina, ln, hyperbolické): v softwaru desítky až stovky taktů. Řeší je **CORDIC**.
2. **Filtrace a MAC smyčky** (FIR, IIR) zatěžující jádro. Řeší je **FMAC** (Filter Math Accelerator).

**Princip:** **specializovaný hardware jako periferie na sběrnici (AHB)**. Jádro zapíše vstupy do registrů nebo předá data přes **DMA**, akcelerátor počítá **paralelně a nezávisle** a výsledky vyzvedne jádro nebo DMA. Jádro je uvolněné pro jiné úlohy (řízení) a výpočet má deterministickou dobu.

### 2. Princip CORDIC

**CORDIC (COordinate Rotation DIgital Computer)** počítá funkce **iterativním otáčením vektoru** o předem dané úhly $\arctan(2^{-i})$. Každá rotace se vyjádří **jen sčítáním, odčítáním a posuny** (násobení $2^{-i}$ je posun):

$x_{i+1} = x_i - d_i y_i 2^{-i}$, $y_{i+1} = y_i + d_i x_i 2^{-i}$, $z_{i+1} = z_i - d_i \arctan(2^{-i})$, kde $d_i = \pm 1$.

Každá iterace přidá přibližně **1 bit přesnosti**. Konstantní zesílení $K \approx 1{,}647$ se kompenzuje předem.

V hardwaru je **levný**: **žádná násobička**, jen sčítačky, posuvné registry a malá tabulka úhlů. Má malou plochu a spotřebu a je snadno zřetězitelný (u G4 ~ 4 iterace za takt, výsledek Q31 za pár desítek taktů).

### 3. Rotační vs. vektorový mód

- **Rotační mód:** vstupem je **úhel** $z_0$ (a vektor), iteruje se, dokud $z \to 0$, tedy vektor se otočí o daný úhel. Výstup: **$\cos\theta$, $\sin\theta$** (pro vektor (K,0)), obecně rotace souřadnic (Park a inverzní Park transformace).
- **Vektorový mód:** vstupem je **vektor (x, y)** a otáčí se, dokud $y \to 0$, tedy vektor se srovná s osou x. Výstup: **modul** $\sqrt{x^2+y^2}$ (v x) a **úhel** $\operatorname{atan2}(y,x)$ (v z), tedy převod kartézských souřadnic na polární.

### 4. CORDIC místo tabulkového generátoru

Místo **tabulky (LUT)** vzorků sinusovky se pro každý vzorek pošle CORDICu **fázi** (z fázového akumulátoru DDS) a dostane se $\sin$ (a $\cos$ zdarma).

**Výhody:**
- **žádná paměť** pro tabulku (velká LUT pro vysokou přesnost zabírá Flash a RAM),
- **libovolné fázové rozlišení** bez interpolace a bez chyby z kvantizace indexu tabulky,
- **vysoká a konstantní přesnost** (Q31, volitelný počet iterací vs. rychlost),
- současně $\sin$ i $\cos$ (kvadraturní signály, IQ modulace),
- s **DMA** běží bez zatížení jádra.

### 5. CORDIC a FOC

**FOC (Field-Oriented Control)** řízení motoru v každé periodě PWM (desítky kHz, tedy ~50 µs) provádí:
- **Park a inverzní Park transformaci** (rotace souřadnic o elektrický úhel rotoru, potřebuje sin a cos úhlu),
- výpočet **úhlu a modulu** (atan2, magnitude) u odhadu polohy (sensorless pozorovatel, PLL) nebo omezení vektoru napětí.

To jsou přesně operace CORDICu (rotační a vektorový mód). Bez akcelerátoru by trigonometrie spotřebovala velkou část rozpočtu cyklů ve smyčce proudové regulace. CORDIC je spočítá za zlomek času (~ desítky taktů), takže je možná **vyšší frekvence PWM a regulace**, menší jitter a víc času na ostatní řízení.

### 6. FMAC

**FMAC (Filter Math ACcelerator)** je hardwarová jednotka pro **MAC operace**: **FIR a IIR filtry**, konvoluci, korelaci a maticové násobení v pevné čárce (Q1.15) s interním **paměťovým bufferem** (koeficienty, vstupní a výstupní kruhové buffery) a 26bitovým akumulátorem. Vstupy a výstupy přes **DMA** nebo registry. Filtruje proud vzorků autonomně.

**Spolu s CORDICem** přebírají téměř všechnu matematickou zátěž DSP a řídicích smyček: FMAC filtruje (např. vstupy z ADC, PID jako IIR), CORDIC počítá transformace a trigonometrii. Řetězec **ADC → DMA → FMAC → CORDIC → DMA → PWM** může běžet s minimem zásahů jádra. **Jádro je uvolněné** pro logiku, komunikaci a ochrany, nebo může spát, a výpočty mají deterministický čas.

## 11.7 Číslicový PID regulátor

*Zdroj:* [Skripta, str. 209](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=214)


### 1. Tři členy PID; trvalá odchylka P

$u(t) = K_p e(t) + K_i \int e\,dt + K_d \dfrac{de}{dt}$, kde $e = w - y$.
- **P (proporcionální):** akční zásah úměrný **aktuální** odchylce. Určuje rychlost reakce (tuhost).
- **I (integrační):** sčítá **historii** odchylky a roste, dokud odchylka nezmizí, takže **odstraní trvalou odchylku**.
- **D (derivační):** reaguje na **rychlost změny** (předpovídá budoucnost), tlumí kmitání a překmit.

**Samotný P** potřebuje k nenulovému akčnímu zásahu nenulovou odchylku ($u = K_p e$). Aby systém v ustáleném stavu držel požadovanou hodnotu proti zátěži nebo ztrátám (např. ohřev proti tepelným ztrátám), musí být $u \ne 0$, a tedy $e = u/K_p \ne 0$. Zbude **trvalá regulační odchylka**, kterou zvýšení $K_p$ jen zmenší (za cenu stability).

### 2. Diskrétní PID v přerušení časovače

Regulátor běží v **ISR časovače** s pevnou periodou **$T_s$** (vzorkovací perioda):
- **integrál** → suma (obdélníková nebo lichoběžníková metoda): $I_k = I_{k-1} + K_i T_s e_k$,
- **derivace** → diference: $D_k = K_d \dfrac{e_k - e_{k-1}}{T_s}$,
- $u_k = K_p e_k + I_k + D_k$.

Případně **přírůstkový (velocity) tvar**: $\Delta u_k = K_p(e_k - e_{k-1}) + K_i T_s e_k + \dfrac{K_d}{T_s}(e_k - 2e_{k-1} + e_{k-2})$.

**Role $T_s$:** musí být **konstantní a přesná**, protože diskrétní koeficienty ($K_i T_s$, $K_d/T_s$) jsou na ní závislé a jitter způsobí chybu integrálu i derivace. Musí být **dostatečně malá** vůči dynamice soustavy (typicky 10–20× rychlejší než časová konstanta nebo šířka pásma). Proto se běh spouští časovačem (nebo ADC trigger), ne v hlavní smyčce.

### 3. Integrální windup a anti-windup

**Windup:** když je akční člen **v saturaci** (motor na maximu, PWM 100 %, ventil plně otevřený), odchylka trvá a **integrátor dál roste** (navine se na obrovskou hodnotu), i když to na výstup už nepůsobí. Až se odchylka otočí, integrál musí nejdřív „odvinout“, takže vznikne **velký překmit a dlouhé zpoždění** (oscilace). Nastává při velkých skocích žádané hodnoty, rozběhu a omezení akčního členu.

**Anti-windup:**
- **zastavení integrace (conditional integration, clamping):** když je výstup saturovaný a odchylka by saturaci prohloubila, integrátor se **nezvyšuje**,
- **omezení integrátoru** na rozsah akčního členu,
- **back-calculation:** rozdíl mezi požadovaným a saturovaným výstupem se zpětnou vazbou odečítá od integrátoru.

### 4. Derivace měřené veličiny a filtrace derivace

**Derivace odchylky** $e = w - y$ při **skokové změně žádané hodnoty** $w$ vytvoří obrovský impuls ($de/dt \to \infty$), tzv. **derivative kick**, tedy rázový akční zásah. Derivuje se proto **−y** (měřená veličina): $D = -K_d\, dy/dt$. Na změny $w$ nereaguje skokem a vůči poruchám funguje stejně.

**Filtrace derivace:** derivace **zesiluje vysokofrekvenční šum** měření (zesílení roste s frekvencí). Diference šumového signálu dává velké náhodné výkyvy akčního zásahu. Derivace se proto filtruje **dolní propustí 1. řádu** ($D(s) = \dfrac{K_d s}{1 + s T_f}$, typicky $T_f = T_d/N$, $N = 5$–$20$). Omezí se tak zesílení šumu na vysokých frekvencích.

### 5. PID v pevné řádové čárce

- **Škálování (volba Q formátu)** odchylky, koeficientů a výstupu tak, aby se využil rozsah a nedošlo k přetečení. Koeficienty $K_i T_s$ bývají **velmi malé**, takže při zaokrouhlení na Q15 by se ztratily (nebo $K_d/T_s$ příliš velké). Je nutné vhodné měřítko a posun.
- **Přesnost integrátoru:** malé přírůstky se při nízkém rozlišení **zaokrouhlí na nulu**, takže integrál přestane růst a zůstane trvalá odchylka. Integrátor se drží ve **vyšší přesnosti** (Q31, 64bitový akumulátor).
- **Saturace** místo přetečení (saturační aritmetika, `__SSAT`) u mezivýsledků i výstupu.
- **Násobení** dává dvojnásobnou šířku (Q15 × Q15 = Q30), takže je nutné správně posunout zpět a zaokrouhlit, ne ořezat (bias).
- **Anti-windup** a omezení výstupu na rozsah akčního členu.
