# B2M37AMP – Vypracované otázky ze semestrálního testu (2026)

Zpracováno podle skript *Aplikace mikroprocesorů* (Stanislav Vítek, ČVUT FEL, 2026) a dokumentace STM32F401RE.

---

## Varianta B (2026)

### 1. (1 b) Jakými způsoby lze zrychlit vykonávání instrukcí?

Vykonávání instrukcí v procesoru lze zrychlit na úrovni mikroarchitektury, paměťového subsystému i instrukční sady:

- **Zřetězení (pipelining):** Rozdělení zpracování instrukce do několika fází (*Fetch, Decode, Execute, Memory, Write Back*), které běží překrytě. Latence jedné instrukce zůstává stejná, ale v ustáleném stavu roste propustnost až k 1 instrukci za takt (Cortex-M4 má 3 stupně, Cortex-M7 6 stupňů).
- **Forwarding (přeposílání):** Řešení datových hazardů – výsledek z fáze EX se přepošle rovnou na vstup další instrukce bez čekání na zápis do registru (WB), čímž odpadají zbytečné čekací cykly (*stally*).
- **Predikce větvení a spekulativní vykonávání:** Procesor staticky nebo dynamicky predikuje výsledek skoku a spekulativně přednačítá instrukce. U ARM se pro krátké podmínky používá i **podmíněné vykonávání instrukcí** (bez skoku).
- **Cache a přednačítání (prefetch):** Vyrovnávací paměti L1/L2/L3 (případně oddělená I-cache a D-cache – harvardská architektura) překonávají *memory wall* a snižují počet *wait states*.
- **Superskalární architektura:** Více paralelních výpočetních jednotek (ALU, FPU, LSU) umožňuje vydat více nezávislých instrukcí za takt (využití ILP).
- **Out-of-order execution a přejmenování registrů:** Spouštění instrukcí podle dostupnosti operandů (sestavení zpět přes *reorder buffer*); přejmenování registrů odstraňuje falešné závislosti.
- **Specializované instrukce a akcelerátory:** **SIMD** (jedna instrukce nad více daty), **DSP/MAC** (násobení s akumulací v jednom taktu), hardwarová **FPU**.
- **Obvodový (hardwired) řadič a vyšší takt:** Pevná kombinační logika místo pomalejšího mikroprogramu v ROM (typické pro RISC) a zkrácení kritické cesty.

*Zdroje:* [Prezentace 7, s. 12](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12) · [Skripta, kap. 7.1, str. 135](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140)

---

### 2. (1 b) Popište formát čísel $Q_{m.n}$. Jaká čísla můžeme vyjádřit formátem Q8.2?

**Formát $Q_{m.n}$** reprezentuje reálné číslo s **pevnou řádovou čárkou** (*fixed-point*) jako celé číslo $X$ (typicky ve dvojkovém doplňku) s pevně danou pozicí pomyslné binární řádové čárky:
- $m$ bitů celé části (včetně znaménkového bitu dle konvence skript a ARM),
- $n$ bitů zlomkové části.

Skutečná hodnota čísla je $x = X / 2^n = X \cdot 2^{-n}$. Aritmetika probíhá v celočíselné ALU; krok je $\Delta = 2^{-n}$. Při násobení $Q_n \times Q_n$ vzniká $Q_{2n}$ (posun zpět o $n$ bitů se zaokrouhlením $+2^{n-1}$) a proti přetečení (*wrap-around*) se používá **saturace**.

**Čísla vyjádřitelná formátem Q8.2** (celkem $m + n = 10$ bitů ve dvojkovém doplňku):
- **Krok (rozlišení):** $\Delta = 2^{-2} = 0{,}25$
- **Rozsah:** $\left[-2^{m-1},\; 2^{m-1} - 2^{-n}\right] = \left[-2^7,\; 2^7 - 2^{-2}\right] = \left[-128,\; 127{,}75\right]$ ($1024$ hodnot).

> [!note] Poznámka k alternativní konvenci
> Pokud by se znaménkový bit nepočítal do $m$ ($1 + 8 + 2 = 11$ bitů), rozsah by byl $[-256,\; 255{,}75]$ s krokem $0{,}25$; pro bezznaménkové `UQ8.2` ($10$ bitů) pak $[0,\; 255{,}75]$.

*Zdroje:* [Prezentace 11, s. 16](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=16) · [Skripta, kap. 11.2, str. 200](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=205)

---

### 3. (1 b) Z jakých hardware bloků či součástí se skládá jeden GPIO pin?

- **Ochranné diody (ESD)** proti $V_{\text{DD}}$ a $V_{\text{SS}}$ (svádějí přepětí).
- **Interní pull-up / pull-down rezistory** (`PUPDR`, desítky $\text{k}\Omega$).
- **Výstupní budič (PMOS + NMOS)** a řízení výstupu – `OTYPER` volí *push-pull* nebo *open-drain*, `OSPEEDR` rychlost přeběhu.
- **Výstupní registry a multiplexor** – `ODR`, atomický `BSRR` a multiplexor přepínající mezi `ODR` a alternativní funkcí (`AF`).
- **Vstupní cesta** – **Schmittův klopný obvod**, **dvoustupňový synchronizér** (proti metastabilitě), registr `IDR` a odbočka pro vstup `AF`.
- **Analogová cesta** – přímé propojení pinu na `ADC`/`DAC` mimo digitální budiče (`MODER = 11`).

*Zdroje:* [Prezentace 2, s. 20](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=20) · [Skripta, kap. 2.2, str. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=45)

---

### 4. (1 b) Jaká omezení jsou spojena s periferií EXTI na MCU STM32F4?

- **Sdílení linek EXTI0–EXTI15 mezi porty:** Multiplexor `SYSCFG_EXTICR` vybere pro linku $n$ **vždy jen jeden port** – nelze současně mít EXTI např. z `PA0` i `PB0`.
- **Sdílené vektory v NVIC:** Jen `EXTI0`–`EXTI4` mají vlastní vektor. Linky **5–9** sdílejí `EXTI9_5_IRQn` a **10–15** sdílejí `EXTI15_10_IRQn` (v ISR kontrolovat `EXTI->PR` a mazat zápisem `1`).
- **Pouze hranová detekce** (`RTSR`/`FTSR`), nepodporuje úrovňové spouštění.
- **Nutnost hodin pro `SYSCFG`** v `RCC->APB2ENR`.

*Zdroje:* [Prezentace 2, s. 41](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=41) · [Skripta, kap. 2.3, str. 48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=53)

---

### 5. (1 b) Popište signály rozhraní $\text{I}^2\text{C}$.

Synchronní, poloduplexní, 2vodičová on-board sběrnice (+ `GND`):
- **`SDA` (Serial Data):** Obousměrný datový vodič (7/10bitové adresy, R/W, data, `ACK`/`NACK`, `START`/`STOP`).
- **`SCL` (Serial Clock):** Hodinový vodič generovaný masterem (slave jej může podržet v nule – *clock stretching*).

Oba vodiče jsou **open-drain** s externími **pull-up rezistory** $\rightarrow$ **wired-AND** (log. `0` dominantní, log. `1` recesivní) $\rightarrow$ **arbitráž více masterů** a **clock stretching**.

*Zdroje:* [Prezentace 6, s. 20](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=20) · [Skripta, kap. 6.2, str. 121](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=126)

---

### 6. (1 b) Co je systém DMA a k čemu jej lze využít?

**DMA** (*Direct Memory Access*) je samostatný **sběrnicový master**, který podle **deskriptoru** **autonomně přesouvá bloky dat bez účasti CPU**.
- **P2M:** vzorkování ADC, příjem UART/SPI/$\text{I}^2\text{C}$/$\text{I}^2\text{S}$.
- **M2P:** generování signálu z LUT do DAC/PWM, odesílání po UART/SPI.
- **M2M:** kopírování bloků paměti bez CPU (STM32F4 jen `DMA2`).
- **Cirkulární režim + HT/TC:** dvojitý buffer (*ping-pong*), CPU vyrušeno jen 1× na blok.

*Zdroje:* [Prezentace 5, s. 9 & 24](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=9) · [Skripta, kap. 5.2, str. 102–103](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=107)

---

### 7. (1 b) Co limituje maximální frekvenci vzorkování ADC?

1. **Celková doba konverze** $T_{\text{conv}} = (N_{\text{SMP}} + N_{\text{bit}}) / f_{\text{ADCCLK}}$: doba nabíjení S/H kondenzátoru (daná impedancí zdroje $R_{\text{AIN}}$) + doba SAR aproximace (lineární s počtem bitů $n$).
2. **Maximální takt $f_{\text{ADCCLK}}$** (36 MHz na STM32F401 $\implies$ max. 2,4 Msps).
3. **Počet kanálů ve *scan* režimu** a **rychlost odběru dat (CPU/DMA)**.

*Zdroje:* [Prezentace 5, s. 49](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=49), [s. 57](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=57) · [Skripta, kap. 5.4, str. 109–110](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=114)

---

### 8. (3 b) Zapojení LED a tlačítka, PWM 1 kHz / 25 % při 16 MHz a pseudokód

$$(\text{PSC} + 1)(\text{ARR} + 1) = \frac{16 \cdot 10^6}{1000} = 16\,000 \implies \mathbf{PSC = 15,\; ARR = 999,\; CCR = 250}$$

- `SW_Push` mezi `PC0` (vstup + pull-up) a `GND`; anody LED přes samostatné předřadné rezistory ($330\,\Omega$) na `PC6` (`TIM3_CH1`, AF2), katody na `GND`.

```c
static uint8_t pwm_enabled = 0; // 0 = LED zhasnuta, 1 = PWM 25 %

void tim_init(void) {
    RCC_ENABLE_CLOCK(GPIOC);
    RCC_ENABLE_CLOCK(TIM3);
    GPIO_SET_MODE(GPIOC, PIN0, MODE_INPUT);
    GPIO_SET_PULL(GPIOC, PIN0, PULL_UP);
    GPIO_SET_MODE(GPIOC, PIN6, MODE_AF);
    GPIO_SET_OTYPE(GPIOC, PIN6, OTYPE_PUSHPULL);
    GPIO_SET_AF(GPIOC, PIN6, AF2_TIM3_CH1);

    TIM3->CR1  = 0; TIM3->PSC = 15; TIM3->ARR = 999; TIM3->CCR1 = 250; TIM3->CNT = 0;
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

*Zdroje:* [Prezentace 2, s. 47](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=47), [s. 52](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=52), [s. 54](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=54) · [Skripta, kap. 2.4, str. 52–53](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=57)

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

*Zdroje:* [Prezentace 1, s. 56](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56) · [Skripta, kap. 1.4, str. 27](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32)

---

### 2. Převod čísla 162 do hexadecimální soustavy

$$162_{10} = \mathbf{\texttt{0xA2}} = \texttt{0b1010\_0010} \qquad (10 \cdot 16 + 2 = 162)$$

*Zdroje:* vlastní výpočet, převody soustav jsou mimo přednášky

---

### 4. Přerušovací systém a NVIC na ARM Cortex-M

- **Hardwarový stacking (~12 cyklů):** Uložení 8 registrů (`R0`–`R3`, `R12`, `LR`, `PC`, `xPSR`), přepnutí *Thread* $\rightarrow$ *Handler mode* (`MSP`), `EXC_RETURN` v `LR`, skok dle vektorové tabulky (`SCB->VTOR`).
- **NVIC:** Nižší číslo = vyšší priorita (4 horní bity = 16 úrovní), dělení na preempční a sub-prioritu; optimalizace **tail-chaining** (~6 cyklů) a **late-arrival**.
- **Psaní ISR:** Krátká, smazat příznak v periferii, sdílené proměnné `volatile`, kritická sekce (`PRIMASK`/`BASEPRI`).

*Zdroje:* [Prezentace 2, s. 35](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec02-2026.pdf&page=35) · [Skripta, kap. 2.3, str. 44–48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=49)

---

### 5. Vodiče (dráty) rozhraní UART

- **Minimálně 3 vodiče:** `TX` (`TxD`), `RX` (`RxD`) – zapojené **kříženě** – a společná zem `GND`.
- **Volitelné (HW řízení toku):** `RTS` a `CTS` (kříženě).

*Zdroje:* [Prezentace 6, s. 40](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec06-2026.pdf&page=40) · [Skripta, kap. 6.4, str. 124](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=129)

---

### 7. Generování analogového signálu bez DAC

1. **PWM + dolní propust (RC filtr):** $U_{\text{out}} = D \cdot V_{\text{DD}}$ ($f_c \ll f_{\text{PWM}}$).
2. **Externí odporová síť R-2R** (nebo binárně vážený žebřík) na $N$ GPIO pinech.
3. **PDM / Sigma-Delta modulace + RC filtr**.

*Zdroje:* [Prezentace 5, s. 37](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=37) · [Skripta, kap. 5.3, str. 106](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=111)

---

### 8. Bargraf se 3 LED a potenciometrem (bitový posun, `ADC_READ`)

- Potenciometr mezi $V_{\text{DD}}$ (3,3 V) a `GND`, běžec na `PA0` (analog); 3 LED přes $330\,\Omega$ na `PC0`–`PC2`, katody na `GND`.
- `level = adc >> 10;` $\in \{0,1,2,3\}$, `mask = (1u << level) - 1u;` $\in \{\texttt{0b000},\texttt{0b001},\texttt{0b011},\texttt{0b111}\}$.

```c
volatile uint8_t tick_flag = 0;

void tim_handler(void) { TIM_CLEAR_FLAG(); tick_flag = 1; }

int main(void) {
    RCC_ENABLE_CLOCK(GPIOA); RCC_ENABLE_CLOCK(GPIOC);
    GPIO_SET_MODE(GPIOA, PIN0, MODE_ANALOG);
    GPIO_SET_MODE(GPIOC, PIN0, MODE_OUTPUT);
    GPIO_SET_MODE(GPIOC, PIN1, MODE_OUTPUT);
    GPIO_SET_MODE(GPIOC, PIN2, MODE_OUTPUT);
    ADC_INIT(); TIM_INIT_PERIODIC(20);
    while (1) {
        if (tick_flag) {
            tick_flag = 0;
            uint8_t  level = ADC_READ() >> 10;
            uint32_t mask  = (1u << level) - 1u;
            GPIOC->BSRR    = (((~mask) & 0x07u) << 16) | (mask & 0x07u);
        }
    }
}
```

*Zdroje:* [Prezentace 5, s. 48](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=48) · [Skripta, kap. 2.2 & 5.4, str. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=48), [str. 110](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=115)
