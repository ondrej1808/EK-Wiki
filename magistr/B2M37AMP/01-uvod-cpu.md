# Cvičení 1: Úvod do MCU, ARM Cortex-M4, číselné soustavy a C

## [Test 2026 – Var. B] Jakými způsoby lze zrychlit vykonávání instrukcí? (1 b)

- **Zřetězení (pipelining):** Překryté vykonávání fází instrukcí (*Fetch, Decode, Execute, Memory, Write Back*); propustnost až 1 instrukce/takt (Cortex-M4 má 3 stupně, Cortex-M7 6 stupňů) [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12).
- **Forwarding (přeposílání):** Přeposlání výsledku z fáze EX rovnou na vstup další instrukce bez čekání na WB (řeší datové hazardy) [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141).
- **Predikce větvení a podmíněné vykonávání:** Spekulativní přednačítání u skoků; u ARM též podmíněné instrukce bez skoku [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142).
- **Cache a prefetch:** Rychlá L1/L2 cache (příp. oddělená I-cache a D-cache – harvardská architektura) překonává *memory wall* a snižuje *wait states* [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141).
- **Superskalární architektura a out-of-order execution:** Více paralelních jednotek (ILP), vykonávání podle dostupnosti operandů (*reorder buffer*) a přejmenování registrů [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142).
- **Specializované jednotky a řadič:** **SIMD**, **DSP/MAC**, hardwarová **FPU**, obvodový (*hardwired*) řadič místo mikrokódu [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206), [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 25]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=30), [[1, s. 95]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=100), [[1, s. 133]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=138), [[1, s. 135]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=140), [[1, s. 136]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=141), [[1, s. 137]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=142), [[1, s. 144]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=149), [[1, s. 201]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=206)
- [8] VÍTEK, S. *Přednáška 7: Architektury procesorů a programování v assembleru*: [[8, s. 12]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=12), [[8, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec07-2026.pdf&page=18)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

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

Registry a jejich role podle [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57), uložení registrů volající a volanou funkcí podle [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75), [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61), přesné meze maskovacích registrů podle [[27, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=20), [[27, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=21), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22).

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=32), [[1, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=33), [[1, s. 70]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=75)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=56), [[2, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=57)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=61)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 20]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=20), [[27, s. 21]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=21), [[27, s. 22]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

---

## [Test 2026 – Var. A] Převod čísla 162 do hexadecimální soustavy (1 b)

Dělím šestnácti. Každý zbytek je jedna hexadecimální číslice, první zbytek je ta nejnižší:

- $162 : 16 = 10$, zbytek $2$ → číslice **2**
- $10 : 16 = 0$, zbytek $10$ → číslice **A**

Zbytky přečtu odspodu:

$$162_{10} = \texttt{0xA2}$$

Každá hexadecimální číslice jsou 4 bity: A = 1010, 2 = 0010, tedy `0b1010_0010`.

**Zkouška:** $10 \cdot 16 + 2 = 162$ *[vlastní výpočet, převody soustav jsou mimo podklady předmětu]*.

---

## Procvičovací otázky – Lab 01

### 1. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Co je *memory-mapped I/O* a proč se u periferních registrů v C používá `volatile`?
Registry periferií leží ve stejném 32bitovém adresním prostoru jako paměť (na STM32 od `0x4000_0000`), takže se k nim přistupuje běžnými instrukcemi `LDR`/`STR` [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60). Klíčové slovo `volatile` zakazuje překladači přístupy do registru vynechat nebo si hodnotu držet v registru CPU, protože ji může kdykoli změnit hardware nebo ISR [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53).

### 2. <span style="color:#d93025;font-weight:700">AI</span> (1 b) Rozdíl mezi *load-store* (RISC) a CISC a jak funguje plně sestupný zásobník na ARM?
U load-store (ARM Cortex-M) pracují ALU instrukce výhradně s registry a do paměti sahají jen `LDR`/`STR`; CISC dovoluje operace přímo nad pamětí [[2, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=52). Zásobník na ARM je LIFO a roste směrem k nižším adresám [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28): `PUSH` nejprve zmenší `SP` a zapíše slovo, `POP` přečte slovo a zvětší `SP` [[27, s. 15]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=15), [[27, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=81).

### 3. <span style="color:#d93025;font-weight:700">AI</span> (3 b – Praktická úloha) Bitové operace nad 32bitovým registrem
Napište bezpečné C příkazy (bez ovlivnění ostatních bitů), které v registru `REG`: (a) nastaví bity 5 a 2 na 1, (b) vynulují bit 7, (c) negují bit 3, (d) zapíší 2bitovou hodnotu `0b10` do bitů `[11:10]` *[zadání je cvičná otázka (AI)]*.

```c
// (a) nastaveni bitu 5 a 2
REG |=  (1u << 5) | (1u << 2);
// (b) vynulovani bitu 7
REG &= ~(1u << 7);
// (c) negace (toggle) bitu 3
REG ^=  (1u << 3);
// (d) smazat [11:10], zapsat 0b10
REG  =  (REG & ~(3u << 10)) | (2u << 10);
```

Nastavení, vynulování a přepis pole maskou odpovídá zápisům do registrů ve skriptech [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65), konkrétní masky jsou *[vlastní výpočet]*.

**Zdroje k otázce**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=27), [[1, s. 23]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=28), [[1, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=34), [[1, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=36), [[1, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=46), [[1, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=72), [[1, s. 68]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=73), [[1, s. 92]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=97)
- [2] VÍTEK, S. *Přednáška 1: Úvod – od logických obvodů k mikroprocesorům*: [[2, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=52), [[2, s. 60]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=60), [[2, s. 65]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec01-2026.pdf&page=65)
- [4] VÍTEK, S. *Přednáška 3: Od C k běžícímu obrazu*: [[4, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec03-2026.pdf&page=53)
- [27] ARM. *Cortex-M4 Devices Generic User Guide*: [[27, s. 15]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=15), [[27, s. 81]](https://cw.fel.cvut.cz/wiki/_media/courses/amp_mam/pdf/cortex-m4_generic_user_guide.pdf#page=81)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
