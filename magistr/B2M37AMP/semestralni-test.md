# B2M37AMP – Vypracované otázky ze semestrálního testu (2026)

Zpracováno podle skript *Aplikace mikroprocesorů* (Stanislav Vítek, ČVUT FEL, 2026) a dokumentace STM32F401RE.

---

## Varianta B (2026)

### 1. (1 b) Jakými způsoby lze zrychlit vykonávání instrukcí?

Vykonávání instrukcí v procesoru lze zrychlit na úrovni mikroarchitektury, paměťového subsystému i instrukční sady (skripta kap. 1.4 a 7.1):

- **Zřetězení (pipelining):** Rozdělení zpracování instrukce do několika fází (*Fetch, Decode, Execute, Memory, Write Back*), které běží překrytě. Latence jedné instrukce zůstává stejná, ale v ustáleném stavu roste propustnost až k 1 instrukci za takt (Cortex-M4 má 3 stupně, Cortex-M7 6 stupňů).
- **Forwarding (přeposílání):** Řešení datových hazardů – výsledek z fáze EX se přepošle rovnou na vstup další instrukce bez čekání na zápis do registru (WB), čímž odpadají zbytečné čekací cykly (*stally*).
- **Predikce větvení a spekulativní vykonávání:** Procesor staticky nebo dynamicky predikuje výsledek skoku a spekulativně přednačítá instrukce. U ARM se pro krátké podmínky používá i **podmíněné vykonávání instrukcí** (bez skoku).
- **Cache a přednačítání (prefetch):** Vyrovnávací paměti L1/L2/L3 (případně oddělená I-cache a D-cache – harvardská architektura) překonávají *memory wall* a snižují počet *wait states*.
- **Superskalární architektura:** Více paralelních výpočetních jednotek (ALU, FPU, LSU) umožňuje vydat více nezávislých instrukcí za takt (využití ILP).
- **Out-of-order execution a přejmenování registrů:** Spouštění instrukcí podle dostupnosti operandů (sestavení zpět přes *reorder buffer*); přejmenování registrů odstraňuje falešné závislosti.
- **Specializované instrukce a akcelerátory:** **SIMD** (jedna instrukce nad více daty), **DSP/MAC** (násobení s akumulací v jednom taktu), hardwarová **FPU**.
- **Obvodový (hardwired) řadič a vyšší takt:** Pevná kombinační logika místo pomalejšího mikroprogramu v ROM (typické pro RISC) a zkrácení kritické cesty.

---

### 2. (1 b) Popište formát čísel $Q_{m.n}$. Jaká čísla můžeme vyjádřit formátem Q8.2?

**Formát $Q_{m.n}$** reprezentuje reálné číslo s **pevnou řádovou čárkou** (*fixed-point*) jako celé číslo $X$ (typicky ve dvojkovém doplňku) s pevně danou pozicí pomyslné binární řádové čárky:
- $m$ bitů celé části (včetně znaménkového bitu dle konvence skript a ARM),
- $n$ bitů zlomkové části.

Skutečná hodnota čísla je:

$$x = \frac{X}{2^n} = X \cdot 2^{-n}$$

Aritmetika probíhá v celočíselné ALU (vhodné bez FPU). Krok (rozlišení) je konstantní: $\Delta = 2^{-n}$. Při násobení $Q_n \times Q_n$ vzniká $Q_{2n}$ (nutný posun zpět o $n$ bitů se zaokrouhlením $+2^{n-1}$) a proti přetečení (*wrap-around*) se používá **saturace**.

**Čísla vyjádřitelná formátem Q8.2** (celkem $m + n = 10$ bitů ve dvojkovém doplňku):
- **Krok (rozlišení):** $\Delta = 2^{-2} = 0{,}25$
- **Rozsah:**
  $$\left[-2^{m-1},\; 2^{m-1} - 2^{-n}\right] = \left[-2^7,\; 2^7 - 2^{-2}\right] = \left[-128,\; 127{,}75\right]$$
- **Množina hodnot:** $2^{10} = 1024$ hodnot: $\{-128{,}00;\; -127{,}75;\; \dots;\; 0;\; 0{,}25;\; 0{,}50;\; 0{,}75;\; \dots;\; 127{,}75\}$.

> [!note] Poznámka k alternativní konvenci
> Pokud by se znaménkový bit nepočítal do $m$ ($1 + 8 + 2 = 11$ bitů), rozsah by byl $[-256,\; 255{,}75]$ s krokem $0{,}25$; pro bezznaménkové `UQ8.2` ($10$ bitů) pak $[0,\; 255{,}75]$.

---

### 3. (1 b) Z jakých hardware bloků či součástí se skládá jeden GPIO pin?

Podle vnitřní struktury GPIO pinu na STM32 (skripta oddíl 2.2, obr. 2.4):
- **Ochranné diody (ESD)** proti $V_{\text{DD}}$ a $V_{\text{SS}}$ (svádějí přepětí).
- **Interní pull-up / pull-down rezistory** (ovládané registrem `PUPDR`, desítky $\text{k}\Omega$).
- **Výstupní budič (tranzistory PMOS + NMOS)** a řízení výstupu – `OTYPER` volí *push-pull* nebo *open-drain*, `OSPEEDR` rychlost přeběhu.
- **Výstupní registry a multiplexor** – `ODR` (čtení/zápis), atomický `BSRR` (Bit Set/Reset) a multiplexor přepínající mezi `ODR` a výstupem alternativní funkce (`AF` z TIM/UART/SPI…).
- **Vstupní cesta** – **Schmittův klopný obvod** (tvarování hrany; v analogovém režimu se odpojuje), **dvoustupňový synchronizér** (dva klopné obvody D proti metastabilitě), vstupní datový registr `IDR` a odbočka pro vstup alternativní funkce (`AF`).
- **Analogová cesta** – přímé propojení pinu na `ADC`/`DAC` mimo digitální budiče (`MODER = 11`).

---

### 4. (1 b) Jaká omezení jsou spojena s periferií EXTI na MCU STM32F4?

- **Sdílení linek EXTI0–EXTI15 mezi porty:** Linka $\text{EXTI}n$ odpovídá číslu pinu $n$ napříč všemi porty (`PAn`, `PBn`, `PCn`…). Multiplexor `SYSCFG_EXTICR` vybere pro každou linku **vždy jen jeden port** – nelze tedy současně mít EXTI přerušení např. z `PA0` i `PB0`.
- **Sdílené vektory v NVIC:** Jen linky `EXTI0`–`EXTI4` mají vlastní vektor. Linky **5–9** sdílejí vektor `EXTI9_5_IRQn` a linky **10–15** sdílejí vektor `EXTI15_10_IRQn` (v ISR je nutné kontrolovat `EXTI->PR` a smazat příznak zápisem `1`).
- **Pouze hranová detekce:** EXTI reaguje jen na hrany (náběžnou `RTSR`, sestupnou `FTSR`, případně obě), nepodporuje úrovňové spouštění (*level-triggered*).
- **Nutnost hodin pro `SYSCFG`:** Před mapováním portů v `SYSCFG->EXTICR` musí být povoleny hodiny `SYSCFG` v `RCC->APB2ENR`.

---

### 5. (1 b) Popište signály rozhraní $\text{I}^2\text{C}$.

Synchronní, poloduplexní (half-duplex), 2vodičová on-board sběrnice (+ společná `GND`):
- **`SDA` (Serial Data):** Obousměrný datový vodič – přenáší 7/10bitové adresy, bit R/W, datové bajty, potvrzení `ACK`/`NACK` a podmínky `START`/`STOP`.
- **`SCL` (Serial Clock):** Hodinový vodič generovaný masterem (pomalý slave jej může podržet v nule – *clock stretching*).

Oba vodiče jsou zapojeny v režimu **open-drain** se společnými **pull-up rezistory** $\rightarrow$ logika **wired-AND** (log. `0` dominantní, log. `1` recesivní), což umožňuje bezkolizní **arbitráž více masterů** na `SDA` a **clock stretching** na `SCL`. Rychlosti: 100 kHz, 400 kHz, 1 MHz (Fast-mode Plus).

---

### 6. (1 b) Co je systém DMA a k čemu jej lze využít?

**DMA** (*Direct Memory Access*) je samostatný **sběrnicový master**, který na základě předem nastaveného **deskriptoru** (zdrojová a cílová adresa, inkrementace, šířka 8/16/32 b, počet prvků, směr, režim) **autonomně přesouvá bloky dat bez účasti procesoru**.

**Využití:**
- **Periferie $\rightarrow$ paměť (P2M):** Nepřetržité vzorkování z ADC (spouštěné časovačem), příjem dat z UART/SPI/I2C/I2S do SRAM.
- **Paměť $\rightarrow$ periferie (M2P):** Generování signálu z tabulky (LUT) do DAC nebo změna střídy PWM, odesílání rámců po UART/SPI.
- **Paměť $\rightarrow$ paměť (M2M):** Rychlé kopírování bloků paměti bez CPU (na STM32F4 jen `DMA2`).
- **Cirkulární režim + dvojitý buffer (ping-pong):** Přerušení *Half-Transfer* (HT) a *Transfer-Complete* (TC) dovolují procesoru zpracovávat jednu polovinu bufferu, zatímco DMA paralelně plní druhou (CPU je vyrušeno jen 1× na blok).

---

### 7. (1 b) Co limituje maximální frekvenci vzorkování ADC?

1. **Celková doba konverze $T_{\text{conv}}$:**
   $$T_{\text{conv}} = T_{\text{sample}} + T_{\text{SAR}} = \left(N_{\text{SMP}} + N_{\text{bit}}\right) \cdot \frac{1}{f_{\text{ADCCLK}}}$$
   - **Doba vzorkování ($T_{\text{sample}}$, sample-and-hold):** Čas pro nabití interního vzorkovacího kondenzátoru $C_{\text{ADC}}$ přes vstupní impedanci zdroje $R_{\text{AIN}}$ a odpor multiplexoru $R_{\text{ADC}}$ (vyšší impedance zdroje vyžaduje delší `SMPR`).
   - **Doba vlastní aproximace ($T_{\text{SAR}}$):** Roste lineárně s rozlišením $n$ (u 12bitového SAR ADC na STM32F4 je to 12 taktů `ADCCLK`).
2. **Maximální hodinový takt $f_{\text{ADCCLK}}$:** Daný křemíkem a napájením $V_{\text{DDA}}$ (u STM32F401 max. 36 MHz při $V_{\text{DDA}} \ge 2{,}4\text{ V} \implies f_{s,\max} = 36\text{ MHz} / 15 = 2{,}4\text{ Msps}$).
3. **Počet kanálů v režimu *scan*:** Vzorkovací frekvence na kanál se dělí počtem skenovaných kanálů.
4. **Rychlost odběru dat (CPU/DMA):** Bez DMA limituje rychlost obsluha přerušení/polling (riziko *overrun*).

---

### 8. (3 b) Zapojení LED a tlačítka, PWM 1 kHz / 25 % při 16 MHz a pseudokód

**Výpočet PSC, ARR, CCR** (časovač čítá od $0$ do $\text{ARR}$ včetně):

$$f_{\text{PWM}} = \frac{f_{\text{TIM}}}{(\text{PSC} + 1)(\text{ARR} + 1)}, \qquad D = \frac{\text{CCR}}{\text{ARR} + 1}$$

$$(\text{PSC} + 1)(\text{ARR} + 1) = \frac{16 \cdot 10^6}{1000} = 16\,000$$

- **$\text{PSC} = 15$** ($f_{\text{CNT}} = 1\text{ MHz}$)
- **$\text{ARR} = 999$** ($f_{\text{PWM}} = 1\text{ kHz}$)
- **$\text{CCR} = 250$** ($D = 250 / 1000 = 25\,\%$)

*(Alternativně také $\text{PSC} = 0$, $\text{ARR} = 15\,999$, $\text{CCR} = 4\,000$.)*

**Zapojení:**
- `SW_Push` mezi `PC0` a `GND`; `PC0` jako vstup s interním **pull-up** rezistorem.
- Anody LED přes **vlastní předřadné rezistory** ($R_1 = R_2 \approx 330\,\Omega$) na `PC6` (`TIM3_CH1`, AF2), katody na `GND`.

```c
static uint8_t pwm_enabled = 0; // 0 = LED zhasnuta, 1 = PWM 25 %

void tim_init(void) {
    // 1) Hodiny pro GPIOC a TIM3
    RCC_ENABLE_CLOCK(GPIOC);
    RCC_ENABLE_CLOCK(TIM3);

    // 2) Tlacitko na PC0: vstup + interni pull-up
    GPIO_SET_MODE(GPIOC, PIN0, MODE_INPUT);
    GPIO_SET_PULL(GPIOC, PIN0, PULL_UP);

    // 3) LED na PC6: alternativni funkce TIM3_CH1 (AF2)
    GPIO_SET_MODE(GPIOC, PIN6, MODE_AF);
    GPIO_SET_OTYPE(GPIOC, PIN6, OTYPE_PUSHPULL);
    GPIO_SET_AF(GPIOC, PIN6, AF2_TIM3_CH1);

    // 4) Casovac TIM3: f_TIM = 16 MHz -> 1 kHz, strida 25 %
    TIM3->CR1  = 0;        // citac zastaven (CEN = 0)
    TIM3->PSC  = 15;       // f_CNT = 1 MHz
    TIM3->ARR  = 999;      // f_PWM = 1 kHz
    TIM3->CCR1 = 250;      // strida = 250 / 1000 = 25 %
    TIM3->CNT  = 0;

    TIM3->CCMR1 = PWM_MODE_1 | OC1PE_ENABLE; // PWM mod 1 + preload
    TIM3->CR1  |= ARPE_ENABLE;

    // 5) Po inicializaci PWM vypnuto a LED nesviti
    TIM3->CCER &= ~CC1E_ENABLE;
    TIM3->EGR   = UG_UPDATE;
    pwm_enabled = 0;
}

void btn_handler(void) {
    if (pwm_enabled == 0) {
        TIM3->CNT   = 0;
        TIM3->CCR1  = 250;
        TIM3->CCER |= CC1E_ENABLE;  // povoleni vystupu kanalu
        TIM3->CR1  |= CEN_ENABLE;   // spusteni citace
        pwm_enabled = 1;
    } else {
        TIM3->CR1  &= ~CEN_ENABLE;  // zastaveni citace
        TIM3->CCER &= ~CC1E_ENABLE; // zakazani vystupu -> LED nesviti
        pwm_enabled = 0;
    }
}
```

---

## Druhá verze testu (Varianta A – vybrané otázky)

### 1. CPU registry (ARM Cortex-M4)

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

*(Cortex-M4F má navíc 32 registrů FPU `S0`–`S31` / `D0`–`D15` a `FPSCR`.)*

---

### 2. Převod čísla 162 do hexadecimální soustavy

$$162 \div 16 = 10 \text{ (zbytek } 2\text{)}, \qquad 10 \div 16 = 0 \text{ (zbytek } 10 = \texttt{A}\text{)}$$

$$162_{10} = \mathbf{\texttt{0xA2}} = \texttt{0b1010\_0010}$$

Kontrola: $10 \cdot 16 + 2 = 162$.

---

### 4. Přerušovací systém a NVIC na ARM Cortex-M

- **Přerušení vs. polling:** Asynchronní událost pozastaví hlavní program, vykoná ISR a vrátí se zpět (bez plýtvání výkonem a energií).
- **Hardwarový stacking (~12 cyklů):** Jádro samo uloží 8 registrů (`R0`–`R3`, `R12`, `LR`, `PC`, `xPSR`), přepne *Thread* $\rightarrow$ *Handler mode* (používá `MSP`), do `LR` vloží `EXC_RETURN` a skočí na adresu z **vektorové tabulky** (`SCB->VTOR`).
- **NVIC:** Řídí povolování a priority (**nižší číslo = vyšší priorita**; STM32F4 implementuje horní 4 bity = 16 úrovní). Dělení na **preempční prioritu** (vnořování ISR) a **sub-prioritu** (pořadí při shodě).
- **Optimalizace latence:** **Tail-chaining** (přechod mezi dvěma ISR za ~6 cyklů bez zbytečného unstack/stack) a **Late-arrival** (přesměrování probíhajícího stackingu na nově příchozí vyšší prioritu).
- **Psaní ISR:** Krátká a rychlá, vždy **smazat příznak** v periferii, sdílené proměnné `volatile`, pro víceslovní data krátká **kritická sekce** (`PRIMASK` / `BASEPRI`).

---

### 5. Vodiče (dráty) rozhraní UART

Asynchronní sériové rozhraní bod-bod **bez hodinového vodiče** (dohodnutý *baud rate*, synchronizace start/stop bitem):
- **Minimálně 3 vodiče:**
  1. **`TX` / `TxD`** (vysílání),
  2. **`RX` / `RxD`** (příjem),
  3. **`GND`** (společná zem).
  Vodiče se pro full-duplex **kříží**: $\texttt{TX}_A \rightarrow \texttt{RX}_B$, $\texttt{RX}_A \leftarrow \texttt{TX}_B$.
- **Volitelné (HW řízení toku):** **`RTS`** a **`CTS`** (rovněž kříženě).

---

### 7. Generování analogového signálu bez DAC

1. **PWM + dolní propust (RC filtr):** Časovač generuje PWM o proměnné střídě $D$, pasivní RC filtr s $f_c = \frac{1}{2\pi RC} \ll f_{\text{PWM}}$ vyhladí nosnou na střední napětí $U_{\text{out}} = D \cdot V_{\text{DD}}$. (Kompromis mezi zvlněním a rychlostí odezvy.)
2. **Externí odporová síť R-2R** (nebo binárně vážený žebřík) na $N$ GPIO pinech (+ případný sledovač s OZ).
3. **PDM / Sigma-Delta modulace + dolní propust** (tvarování kvantizačního šumu do vyšších frekvencí).

---

### 8. Bargraf se 3 LED a potenciometrem (bitový posun, `ADC_READ`)

**Zapojení:**
- Potenciometr jako napěťový dělič mezi $V_{\text{DD}}$ (3,3 V) a `GND`, běžec na analogový pin `PA0` (`ADC1_IN0`, `MODER = 11`).
- 3 LED přes samostatné předřadné rezistory ($R_{1,2,3} = 330\,\Omega$) na sousední výstupy `PC0`, `PC1`, `PC2`, katody na `GND`.

**Výpočet bitovým posunem** (12bitový ADC, rozsah $0\dots 4095$):
- `level = adc >> 10;` $\rightarrow$ horní 2 bity dají hodnotu $0, 1, 2, 3$
- `mask = (1u << level) - 1u;` $\rightarrow$ `0b000`, `0b001`, `0b011`, `0b111`

| Rozsah `ADC_READ()` | `level = adc >> 10` | `mask = (1u << level) - 1u` | Stav LED |
|---|---|---|---|
| $0\text{–}1023$ | `0` | `0b000` | nesvítí žádná |
| $1024\text{–}2047$ | `1` | `0b001` | svítí LED1 |
| $2048\text{–}3071$ | `2` | `0b011` | svítí LED1, LED2 |
| $3072\text{–}4095$ | `3` | `0b111` | svítí LED1, LED2, LED3 |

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

    ADC_INIT();
    TIM_INIT_PERIODIC(20); // 20 ms

    while (1) {
        if (tick_flag) {
            tick_flag = 0;

            uint16_t adc   = ADC_READ();          // 0..4095 (12 bitu)
            uint8_t  level = adc >> 10;           // 0, 1, 2, 3
            uint32_t mask  = (1u << level) - 1u;  // 0b000, 0b001, 0b011, 0b111

            // Atomicky zapis na PC0..PC2 pres BSRR
            GPIOC->BSRR = (((~mask) & 0x07u) << 16) | (mask & 0x07u);
        }
    }
}
```
