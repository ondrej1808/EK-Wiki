# Cvičení 1: Úvod do MCU, ARM Cortex-M4, číselné soustavy a C

## [Test 2026 – Var. B] Jakými způsoby lze zrychlit vykonávání instrukcí? (1 b)

- **Zřetězení (pipelining):** Překryté vykonávání fází instrukcí (*Fetch, Decode, Execute, Memory, Write Back*); propustnost až 1 instrukce/takt (Cortex-M4 má 3 stupně, Cortex-M7 6 stupňů).
- **Forwarding (přeposílání):** Přeposlání výsledku z fáze EX rovnou na vstup další instrukce bez čekání na WB (řeší datové hazardy).
- **Predikce větvení a podmíněné vykonávání:** Spekulativní přednačítání u skoků; u ARM též podmíněné instrukce bez skoku.
- **Cache a prefetch:** Rychlá L1/L2 cache (příp. oddělená I-cache a D-cache – harvardská architektura) překonává *memory wall* a snižuje *wait states*.
- **Superskalární architektura a out-of-order execution:** Více paralelních jednotek (ILP), vykonávání podle dostupnosti operandů (*reorder buffer*) a přejmenování registrů.
- **Specializované jednotky a řadič:** **SIMD**, **DSP/MAC**, hardwarová **FPU**, obvodový (*hardwired*) řadič místo mikrokódu.

*Zdroje:* [Prezentace 7, s. 12](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12) · [Skripta, kap. 7.1, str. 135](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140)

---

## [Test 2026 – Var. A] CPU registry (ARM Cortex-M4) (1 b)

| Registr | Skupina | Funkce a role (včetně AAPCS) |
|---|---|---|
| `R0`–`R3` | Caller-saved | Argumenty funkcí, návratová hodnota (`R0`). |
| `R4`–`R11` | Callee-saved | Lokální proměnné; volaná funkce je musí zachovat. |
| `R12` | `IP` (scratch) | Pomocný pracovní registr (caller-saved). |
| `R13` | `SP` | Ukazatel zásobníku; banked: `MSP` (jádro/ISR) a `PSP` (vlákna). |
| `R14` | `LR` | Návratová adresa z `BL`; v ISR kód `EXC_RETURN`. |
| `R15` | `PC` | Čítač instrukcí (adresa prováděné instrukce). |
| `xPSR` | Stavový reg. | `APSR` (N, Z, C, V, Q), `IPSR` (číslo výjimky), `EPSR` (T). |
| `PRIMASK` / `BASEPRI` | Maskování | Zakázání všech / nízkoprioritních přerušení (`FAULTMASK` i HardFault). |
| `CONTROL` | Řídicí reg. | Volba zásobníku (`SPSEL`) a úrovně oprávnění (priv/unpriv). |

*Zdroje:* [Prezentace 1, s. 56](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56) · [Skripta, kap. 1.4, str. 27](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32)

---

## [Test 2026 – Var. A] Převod čísla 162 do hexadecimální soustavy (1 b)

Postupným dělením $16$: $162 \div 16 = 10$ (zbytek $2$), $10 \div 16 = 0$ (zbytek $10 = \texttt{A}$).

$$162_{10} = \mathbf{\texttt{0xA2}} = \texttt{0b1010\_0010} \qquad (10 \cdot 16 + 2 = 162)$$

*Zdroje:* [Prezentace 1, s. 43](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=43) · [Skripta, kap. 1.3, str. 24](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=29)

---

## Procvičovací otázky – Lab 01

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Co je *memory-mapped I/O* a proč se u periferních registrů v C používá `volatile`?
Registry periferií leží ve stejném 32bitovém adresním prostoru jako paměť (na STM32 oblast `0x4000_0000`), takže se k nim přistupuje běžnými instrukcemi `LDR`/`STR`. Klíčové slovo `volatile` zakazuje překladači optimalizovat či kešovat přístupy do registru v CPU, protože jeho hodnotu může kdykoli změnit hardware (nebo ISR).

*Zdroje:* [Prezentace 1, s. 60](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60) · [Skripta, kap. 1.4, str. 29–30](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34)

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi *load-store* (RISC) a CISC a jak funguje plně sestupný zásobník na ARM?
U load-store (ARM Cortex-M) pracují ALU instrukce výhradně s registry a do paměti sahají jen `LDR`/`STR`; CISC dovoluje operace přímo nad pamětí. Zásobník na ARM je LIFO a roste směrem k nižším adresám: `PUSH` nejprve zmenší `SP` o 4 a zapíše slovo, `POP` přečte slovo a zvětší `SP` o 4.

*Zdroje:* [Prezentace 1, s. 34](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=34) · [Skripta, kap. 1.3–1.4, str. 22–26](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27)

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Bitové operace nad 32bitovým registrem
Napište bezpečné C příkazy (bez ovlivnění ostatních bitů), které v registru `REG`: (a) nastaví bity 5 a 2 na 1, (b) vynulují bit 7, (c) negují bit 3, (d) zapíší 2bitovou hodnotu `0b10` do bitů `[11:10]`.

```c
REG |=  (1u << 5) | (1u << 2);            // (a) nastaveni bitu 5 a 2
REG &= ~(1u << 7);                        // (b) vynulovani bitu 7
REG ^=  (1u << 3);                        // (c) negace (toggle) bitu 3
REG  =  (REG & ~(3u << 10)) | (2u << 10); // (d) smazat [11:10], zapsat 0b10
```

*Zdroje:* [Prezentace 1, s. 65](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65) · [Skripta, kap. 1.4 & 2.2, str. 31, 41](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36)
