# Skripta 12: Strojové učení na embedded (TinyML)

Otázky jsou kontrolní otázky ze skript [[1, s. 225]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=230), [[1, s. 226]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=231), odpovědi jsou vypracované a ověřené proti textu skript, slidů a dokumentace. Zdroj je u každého tvrzení, úplný seznam je na konci oddílu.

> [!important] Jádro kapitoly
>
> - **TinyML** = nasazení hotových sítí na MCU. Výhody: latence, spotřeba, soukromí, provoz bez sítě. Cena: malý model [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8), [[13, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=9).
> - **Neuron:** $y = f(\sum w_i x_i + b)$ [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=13). ReLU je levná (1–2 takty), sigmoid a softmax jen na výstupu [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=16).
> - **Konvoluce** sdílí váhy, má řádově méně parametrů než plně propojená vrstva [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15).
> - **Postup:** trénink na PC (float32) → pruning, kvantizace, převod do TFLite → TFLite Micro + CMSIS-NN na MCU [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).
> - **Kvantizace:** $r = S(q - Z)$ [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27). int8 je 4× menší, 2–5× rychlejší, ztráta 1–3 % přesnosti [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26). Váhy symetricky po kanálech, aktivace asymetricky podle kalibrace [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27), [[13, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=32).
> - **PTQ** po tréninku (rychlé), **QAT** při tréninku (přesnější) [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31).
> - **Paměť:** váhy do Flash (50–500 kB), aktivace do RAM (tensor arena, 20–200 kB, podle špičky, ne součtu) [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38).
> - **Studie:** klíčová slova (mikrofon → log-mel → CNN) [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), údržba (FFT → autoencoder, chyba nad průměr + 3σ) [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), osoba (96×96, MobileNetV2, ~250 kB, 15 M MAC) [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228).
> - Nejdřív zkus příznaky a práh, neuronovou síť až když nestačí [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).

---

## 12.1 Proč ML na embedded

### 1. Co je a co není TinyML

> **⚡ Rychlá odpověď**
>
> **TinyML** je nasazení hotových, předem natrénovaných sítí přímo na MCU (desítky kB RAM, jednotky mW, odezva v ms) [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=11). **Není to** nový druh umělé inteligence, jednodušší matematika ani nutně horší přesnost [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=9).

**📝 Vysvětlení**

**TinyML** je disciplína **nasazení hotových modelů** strojového učení **přímo na mikrokontrolérech** s omezenými zdroji: desítky kB RAM, spotřeba v jednotkách mW, odezva v ms [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=11). Typickými úlohami jsou klíčová slova, anomálie strojů a detekce osob [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=10).

**Není to:**
- nový druh umělé inteligence ani jednodušší matematika: jsou to tytéž sítě v menším a úspornějším provedení [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=9),
- nutně výrazně horší model: dobře provedená kvantizace stojí 1–3 % přesnosti [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=9),
- trénink na MCU: ten probíhá na PC, na MCU běží jen inference [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17).

### 2. Edge inference vs. cloud

> **⚡ Rychlá odpověď**
>
> - **Výhody:** nízká latence, úspora energie na přenos, soukromí, provoz bez sítě, nižší provozní náklady [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8).
> - **Cena:** menší model a o něco nižší přesnost [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8), aktualizace modelu jen s firmwarem *[vlastní úvaha]*.

**📝 Vysvětlení**

**Výhody:**
- **nízká latence** (řádově 1–50 ms místo 100–500 ms přes síť) [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8),
- **úspora energie** (řádově 10–500 µJ na inferenci místo 10–100 mJ na přenos do cloudu) [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8),
- **soukromí** (data neopouštějí zařízení), [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8)
- **funkčnost bez připojení** (spolehlivost), [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8)
- **nižší provozní náklady** (bez cloudu a datového tarifu) *[vlastní úvaha]*.

**Cena:**
- **omezená velikost a přesnost modelu** (paměť, výkon, kvantizace), [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8)
- složitější vývoj a optimalizace (kvantizace, nasazení), *[vlastní úvaha]*
- aktualizace modelu znamená aktualizaci firmwaru, *[vlastní úvaha]*
- inference zatěžuje MCU a spotřebovává energii lokálně *[vlastní úvaha]*.

### 3. Tři pilíře TinyML

> **⚡ Rychlá odpověď**
>
> **Malé modely**, **kvantizace** (int8) a **efektivní runtime** (TFLite Micro, CMSIS-NN) [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=11). Bez kteréhokoli z nich se model na MCU nevejde nebo nepoběží dost rychle *[vlastní úvaha]*.
>
> - **Malý model:** jinak se váhy nevejdou do Flash a aktivace do RAM *[vlastní úvaha]*.
> - **Kvantizace:** jinak je model 4× větší a nevyužije rychlé celočíselné SIMD [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26).
> - **Runtime:** spustí síť bez operačního systému s optimalizovanými operacemi [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).

**📝 Vysvětlení**

1. **Malé modely:** architektury navržené pro málo parametrů a operací, například MobileNet [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=11). Bez nich by se váhy nevešly do Flash a aktivace do RAM *[vlastní úvaha]*.
2. **Kvantizace:** převod vah a aktivací z float32 na int8 [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=11). Bez ní by byl model čtyřikrát větší a neběžel by na rychlých celočíselných SIMD instrukcích [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26).
3. **Efektivní runtime:** TFLite Micro a CMSIS-NN, které síť spustí bez operačního systému a s optimalizovanými jádry operací [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).

Všechny tři musí fungovat současně: malý model bez rychlých jader nestačí a rychlý runtime nepomůže modelu, který se nevejde do paměti *[vlastní úvaha]*. Volba hardwaru (Cortex-M se SIMD, nebo NPU) je samostatná otázka z kapitoly 8 [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168).

### 4. Společný vstup a jeho přenos

> **⚡ Rychlá odpověď**
>
> Společný je **proud dat ze senzoru** (zvuk, zrychlení, obraz). Do paměti ho přenáší **DMA** do dvojitého kruhového bufferu s HT/TC bez zátěže jádra [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=10), [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69).

**📝 Vysvětlení**

Společným vstupem je **proud dat ze senzoru**: časová řada vzorků (zvuk z mikrofonu, zrychlení z akcelerometru, vibrace) nebo snímek z kamery [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=10).

Do paměti se přenáší **přes DMA** [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=10) do **(dvojitého) kruhového bufferu** s přerušeními v polovině a na konci, bez zátěže jádra [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69). Jádro jen zpracuje hotový blok (příznaky, inference), nebo mezitím spí *[vlastní úvaha]*.

### 5. Ruční klasifikátor vs. naučený model

> **⚡ Rychlá odpověď**
>
> - **Ruční klasifikátor** (příznaky + práh): průhledný, levný, bez dat; selže u složitých mnohorozměrných vzorů a měnících se podmínek [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7).
> - **Naučený model:** zvládne složité vzory; selže bez reprezentativních dat a mimo trénovací rozložení [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).

**📝 Vysvětlení**

- **Ruční klasifikátor:** inženýr navrhne **příznaky** (RMS, špičky spektra z FFT) a **prahy** podle znalosti fyziky. Je **jednoduchý, průhledný, levný a vysvětlitelný**, nepotřebuje data. **Selhává**, když je vzor **složitý a mnohorozměrný** (řeč, gesta, obraz), když se příznaky překrývají, prostředí se mění (šum, různé podmínky, různí lidé) nebo jevy nelze snadno popsat prahem [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).
- **Naučený model:** **naučí se příznaky a hranice z dat**. Zvládne složité nelineární vzory. **Selhává**, když **chybí dostatek reprezentativních dat** (vzácné poruchy), na vstupech mimo trénovací rozložení, kde je potřeba garantovaná a vysvětlitelná odezva, a když je model na MCU příliš velký nebo pomalý [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 162]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=167), [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[1, s. 214]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=219), [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 7]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=7), [[13, s. 8]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=8), [[13, s. 9]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=9), [[13, s. 10]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=10), [[13, s. 11]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=11), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 12.2 Inference versus trénink

### 1. MAC jako dominantní operace

> **⚡ Rychlá odpověď**
>
> Neuron počítá $\sum w_i x_i + b$ [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=13), proto **přes 90 % výpočtu** tvoří MAC [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53). Urychlit MAC znamená urychlit celou síť: stačí int8 a SIMD, a proto existují NPU s polem MAC jednotek [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220).

**📝 Vysvětlení**

Každý neuron počítá **vážený součet vstupů** $\sum w_i x_i + b$, tedy řadu operací **MAC** [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=13). Plně propojené vrstvy i konvoluce jsou opakované MAC a tvoří **přes 90 % výpočtu** sítě [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53).

**Důsledky:**
- urychlit MAC znamená urychlit celou síť, [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220)
- **celočíselný výpočet a SIMD:** `SMLAD` udělá na Cortex-M4 dva MAC jednou instrukcí [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=28), na M55 zpracuje Helium více prvků najednou [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=39), takže kvantizované sítě jsou rychlé i bez FPU,
- existence **NPU**: specializované pole stovek MAC jednotek optimalizované jen na tuto operaci a tok dat je řádově efektivnější [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53).

### 2. ReLU; drahé aktivace

> **⚡ Rychlá odpověď**
>
> **ReLU** $= \max(0, x)$ je jen jedno porovnání a jde sloučit s předchozí vrstvou. Drahé aktivace (softmax, sigmoid) se dávají jen tam, kde jsou nutné, typicky **softmax na výstup** [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=16).

**📝 Vysvětlení**

**ReLU** $= \max(0, x)$ je **extrémně levná** (jedno porovnání, 1–2 takty) a nemá exponenciály ani dělení [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=16). Lze ji **sloučit** s předchozí vrstvou [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34). Varianta ReLU6 omezuje výstup shora na 6 a používá ji MobileNet [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=16).

**Drahé aktivace** (sigmoid, tanh) se na MCU počítají z tabulky, stojí 20–50 taktů a dávají se jen **tam, kde jsou nutné** [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=16). Softmax patří na výstup klasifikátoru, kde z výsledků udělá pravděpodobnosti tříd [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14).

### 3. Čtyři typy vrstev

> **⚡ Rychlá odpověď**
>
> - **Dense:** hodně parametrů ($N_{in} \times N_{out}$), výpočet stejný [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14).
> - **Conv2D:** málo parametrů, drahý výpočet [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15).
> - **Pooling:** bez parametrů, levný [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14).
> - **Softmax:** na výstupu, bez vah, dá pravděpodobnosti tříd [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14).

**📝 Vysvětlení**

- **Plně propojená (dense):** každý výstup závisí na všech vstupech [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14). **Drahá na parametry** ($N_{in} \times N_{out}$ vah), takže potřebuje velkou Flash. Počet MAC je stejný jako počet vah *[vlastní úvaha]*.
- **Konvoluční (Conv2D):** filtr klouže po vstupu se sdílenými vahami [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15). **Málo parametrů, ale drahý výpočet**, protože se filtr počítá v každé pozici ($H \cdot W \cdot K^2 \cdot C_{in} \cdot C_{out}$ MAC) *[vlastní úvaha]*.
- **Pooling (max/avg):** zmenšení rozměru, **bez parametrů** a s malým výpočtem [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14).
- **Softmax:** poslední vrstva klasifikátoru, převede výsledky na pravděpodobnosti tříd [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14).
- Navíc se v úsporných sítích používá **depthwise konvoluce** (každý kanál má vlastní filtr) [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57).

### 4. Sdílené váhy v konvoluci

> **⚡ Rychlá odpověď**
>
> Stejný malý filtr se použije na všech pozicích, takže počet parametrů **nezávisí na velikosti vstupu** (72 vah místo 920 000). Vzor se navíc pozná kdekoli v obraze [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15).

**📝 Vysvětlení**

V konvoluční vrstvě se **stejný malý filtr** (např. 3×3×C vah) aplikuje **na všechny pozice** vstupu. Váhy jsou **sdílené přes prostor**. Plně propojená vrstva by pro každou výstupní pozici potřebovala vlastní sadu vah pro všechny vstupy [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15).

**Úspora:** počet parametrů závisí jen na velikosti a počtu filtrů. Obraz 96×96 propojený se 100 neurony potřebuje přes 920 000 vah, osm filtrů 3×3 jen 72 [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15). Stejný vzor se navíc pozná kdekoli v obraze [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221).

### 5. Trénink vs. inference

> **⚡ Rychlá odpověď**
>
> - **Trénink:** mění váhy, dopředný i zpětný průchod, velké dávky, float32, GB paměti, PC nebo GPU [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17).
> - **Inference:** pevné váhy, jen dopředný průchod, jeden vzorek, int8, kB paměti, běží na MCU [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17).
> - MCU nemá pro trénink paměť, výkon ani data [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17).

**📝 Vysvětlení**

| | Trénink | Inference |
|---|---|---|
| Místo | PC, GPU, cloud | MCU (edge) |
| Váhy | **mění se** (optimalizace) | **pevné** (jen čtení, ve Flash) |
| Směr | dopředný **i zpětný** průchod (backpropagation, gradienty) | jen **dopředný** průchod |
| Dávka | velké dávky (batch) | jeden vzorek |
| Přesnost | float32 (gradienty potřebují rozsah) | int8 (kvantizace) |
| Paměť | uchovávat všechny aktivace pro zpětný průchod + gradienty + stav optimalizátoru (GB) | jen aktuální aktivace (tensor arena, kB) |

Rozdíly v tabulce shrnují skripta a slidy [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17). Na MCU běží **jen dopředný průchod**, protože trénink potřebuje dávky 32–256 vzorků, zhruba třikrát víc paměti (aktivace, gradienty, stav optimalizátoru) a přesnost float [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17). Trénovací data na zařízení také nebývají *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 160]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=165), [[1, s. 215]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=220), [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=53)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 13]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=13), [[13, s. 14]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=14), [[13, s. 15]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=15), [[13, s. 16]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=16), [[13, s. 17]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=17), [[13, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=28), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34), [[13, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=39), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 12.3 Workflow TinyML

### 1. Tři fáze workflow

> **⚡ Rychlá odpověď**
>
> 1. **Data a trénink** (PC) [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).
> 2. **Optimalizace a konverze** (PC): kvantizace, pruning, `.tflite` [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).
> 3. **Nasazení a inference** (MCU) [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).
>
> Na MCU běží jen **třetí fáze** [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).

**📝 Vysvětlení**

1. **Data a trénink (PC nebo cloud):** sběr a anotace dat, předzpracování a příznaky, návrh a **trénink** modelu (TensorFlow, Keras, PyTorch), validace [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).
2. **Optimalizace a konverze (PC):** **kvantizace** (int8), pruning, převod do formátu pro embedded (`.tflite`, C pole), případně generování kódu (STM32Cube.AI) a ověření přesnosti po kvantizaci [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).
3. **Nasazení a inference (MCU):** integrace modelu do **firmwaru** s runtime (TFLM, CMSIS-NN), předzpracování na MCU (stejné jako při tréninku), **inference** a rozhodnutí [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).

**Na MCU běží jen třetí fáze:** inference (a předzpracování) [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21).

### 2. Výstup tréninku pro embedded

> **⚡ Rychlá odpověď**
>
> **Sada naučených vah** a popis sítě [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21). Převede se na `.tflite` a do firmwaru se vloží jako konstantní pole ve Flash [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224).

**📝 Vysvětlení**

Výstupem tréninku je **sada naučených vah** spolu s popisem sítě [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21). Převodník z nich udělá soubor **`.tflite`** (graf operátorů, kvantizované váhy, scale a zero-point) [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22). Do firmwaru se vloží jako konstantní pole ve Flash [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37), nebo se z něj vygeneruje C kód [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).

### 3. TFLite, TFLite Micro, CMSIS-NN

> **⚡ Rychlá odpověď**
>
> - **TFLite (converter):** na PC převede a kvantizuje model [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).
> - **TFLite Micro:** interpret na MCU, spravuje arenu a volá operátory [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).
> - **CMSIS-NN:** rychlé implementace operátorů se SIMD, které TFLM používá jako kernely [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).

**📝 Vysvětlení**

- **TFLite (converter):** na **PC** převede natrénovaný model na kompaktní `.tflite`, **kvantizuje** ho (PTQ) a optimalizuje graf (fúze) [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22).
- **TFLite Micro (TFLM):** **runtime interpret na MCU**: načte `.tflite`, spravuje paměť (tensor arena, bez malloc a OS) a **volá operátory** v pořadí grafu. Je obecný a přenositelný [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38).
- **CMSIS-NN:** **optimalizované implementace operátorů** (konvoluce, FC, pooling, aktivace) pro Cortex-M s SIMD a DSP (příp. Helium). TFLM je používá jako **kernely**, takže kombinace je mnohonásobně rychlejší než referenční C implementace [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22), [[13, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=39).

### 4. Běh na jádře vs. na NPU

> **⚡ Rychlá odpověď**
>
> - **Jádro:** runtime volá kernely a jádro je po dobu inference vytížené [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=39).
> - **NPU:** model se předem přeloží (Vela), CPU jen předá úlohu [[1, s. 264]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=269), [[9, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=61) a NPU oznámí dokončení přerušením [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67). Nepodporovaný operátor je překážkou nasazení [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=40).

**📝 Vysvětlení**

- **Na jádře (CPU):** runtime volá kernel každého operátoru (CMSIS-NN) a jádro samo počítá všechny MAC. Je to pomalejší, jádro je po dobu inference vytížené [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22), [[13, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=39).
- **Na NPU:** model se **předem přeloží** (Vela pro Ethos-U) [[1, s. 264]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=269), [[9, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=61). CPU jen **předá úlohu**, NPU počítá samostatně a dokončení oznámí **přerušením**, mezitím CPU dělá jinou práci nebo spí [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67). Podporované operátory je nutné ověřit předem, nepodporovaný operátor nasazení zablokuje [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=40). Některé nástroje takový operátor nechají na CPU, což přidá režii předávání *[mimo podklady předmětu]*.

### 5. Co automatizují nástroje výrobce (STM32Cube.AI)

> **⚡ Rychlá odpověď**
>
> Hlavně převod modelu na **C kód** pro daný MCU [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22) a kvantizaci se slučováním vrstev [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34). Dál analýzu Flash a RAM, validaci a benchmark na desce *[mimo podklady předmětu]*.

**📝 Vysvětlení**

- **import** modelů z různých frameworků (TFLite, Keras, ONNX), *[mimo podklady předmětu]*
- **analýza** paměťových nároků (Flash pro váhy, RAM pro aktivace) a výpočetní složitosti (MACC) a **ověření, zda se model vejde** na vybraný MCU, *[mimo podklady předmětu]*
- **kvantizace** a optimalizace, například slučování vrstev [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34),
- **generování optimalizovaného C kódu** z modelu místo interpretu [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22),
- **validace** na PC i na cílovém HW (porovnání výstupů s původním modelem, přesnost po kvantizaci), *[mimo podklady předmětu]*
- **benchmark** a profilování na desce (čas inference po vrstvách), podpora NPU *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 163]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=168), [[1, s. 216]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=221), [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[1, s. 264]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=269)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 61]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=61), [[9, s. 67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=67)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 21]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=21), [[13, s. 22]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=22), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34), [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38), [[13, s. 39]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=39), [[13, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 12.4 Kvantizace

### 1. int8 vs. float32; proč síti nevadí a filtru ano

> **⚡ Rychlá odpověď**
>
> - **Výhody:** 4× menší model, 2–5× rychlejší výpočet na SIMD [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26). **Cena:** ztráta 1–3 % přesnosti [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26) a nutnost kalibrace [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=33).
> - Síti chyby nevadí, protože výstupem je **rozhodnutí** [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=18). Filtr má dát **přesný průběh** a kvantizace mu posune póly [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38).

**📝 Vysvětlení**

**Výhody int8:** **4× menší** model (Flash) a aktivace (RAM), **4× méně přenosů** dat (energie), **rychlé celočíselné SIMD** (4× int8 MAC) bez FPU, možnost **NPU** [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26).

**Cena:** **ztráta přesnosti** obvykle 1–3 % [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26), nutnost kalibrace [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=33) a složitější výpočet (scale, zero-point, requantizace) [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27), [[13, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=29).

**Proč síti nevadí:** výstupem je **rozhodnutí** (která třída má nejvyšší skóre), ne přesná hodnota, a malé chyby vah ho většinou nezmění [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=18).

**DSP filtru vadí:** má dát **přesný průběh signálu** a zaokrouhlení koeficientů posune **póly**, u IIR až k **nestabilitě** [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38).

### 2. Scale, zero-point; symetrická vs. asymetrická kvantizace

> **⚡ Rychlá odpověď**
>
> $r = S\,(q - Z)$: **scale** $S$ je velikost kroku, **zero-point** $Z$ je číslo pro reálnou nulu [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27).
> - **Symetrická** ($Z = 0$): váhy, jednodušší MAC [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27).
> - **Asymetrická:** aktivace (po ReLU jen nezáporné), lépe využije rozsah [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27).

**📝 Vysvětlení**

![Symetrická a asymetrická kvantizace na int8](magistr/B2M37AMP/img/s12-kvantizace.svg)

*Vlastní obrázek podle* [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27)*.*

Afinní kvantizace: $r = S\,(q - Z)$ [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27)
- **scale $S$:** krok, tedy reálná hodnota jednoho LSB [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27); $S = (r_{max} - r_{min})/(q_{max} - q_{min})$ *[vlastní úvaha]*,
- **zero-point $Z$:** celé číslo, které odpovídá reálné **nule** [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27).

- **Symetrická** ($Z = 0$, rozsah $[-a, a]$): jednodušší a rychlejší výpočet MAC (odpadnou členy se $Z$). Volí se pro **váhy**, které jsou typicky symetricky rozložené kolem 0 [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27).
- **Asymetrická** ($Z \ne 0$): lépe využije rozsah pro **nesymetrická data**. Volí se pro **aktivace** (po ReLU jsou jen nezáporné, symetrická kvantizace by promarnila polovinu rozsahu) [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27).

### 3. Akumulace do int32; requantizace bez dělení

> **⚡ Rychlá odpověď**
>
> Součet stovek až tisíců součinů int8 by v int16 **přetekl**, proto int32. Multiplikátor $M = S_w S_x/S_y$ se předem rozloží na $M_0 \cdot 2^{-n}$, takže requantizace je jen **celočíselné násobení a posun** se saturací [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=28), [[13, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=29).

**📝 Vysvětlení**

Součin dvou int8 je až 16bitový a **součet stovek až tisíců** součinů (MAC přes kanály a jádra) by v int8 nebo int16 **přetekl**. Akumuluje se proto do **int32** (dostatečná rezerva) a přičte se i bias (kvantovaný do int32 se scale $S_w S_x$) [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=28).

**Requantizace:** výsledek je ve scale $S_w S_x$ a převádí se na výstupní scale $S_y$: $q_y = Z_y + \dfrac{S_w S_x}{S_y}\,acc$ [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=29). Multiplikátor $M = S_w S_x/S_y$ se **předem rozloží** na celočíselný násobitel (Q31) a **bitový posun**, takže za běhu stačí **celočíselné násobení, posun a saturace** na int8, **bez dělení a floatu** [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=29).

### 4. Per-tensor vs. per-channel; kalibrace aktivací

> **⚡ Rychlá odpověď**
>
> - **Per-tensor:** jeden scale na vrstvu. **Per-channel:** scale pro každý filtr, výrazně přesnější, standard pro váhy [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=32).
> - **Kalibrace:** rozsah aktivací závisí na vstupu, proto se změří na reprezentativních datech [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=33).

**📝 Vysvětlení**

- **Per-tensor:** jeden scale (a zero-point) pro **celý tenzor** vah vrstvy. Je to jednoduché, ale kanály s velmi různým rozsahem vah ztratí přesnost (malé váhy se zaokrouhlí na 0) [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=32).
- **Per-channel:** **vlastní scale pro každý výstupní kanál** (filtr). Kvantizace je výrazně přesnější, zvlášť u depthwise konvolucí s velkým rozptylem rozsahů. Režie je malá (pole scale). Standard pro váhy konvolucí v TFLite int8 [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[13, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=32).

**Kalibrace aktivací:** váhy jsou známé předem, ale **rozsah aktivací závisí na vstupních datech**. Modelem se proto nechá projít **reprezentativní vzorek dat**, změří se rozsah aktivací každé vrstvy a z něj se určí scale a zero-point [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=33). Při špatném rozsahu hodnoty saturují, nebo se promarní rozlišení *[vlastní úvaha]*.

### 5. Pruning a layer fusion

> **⚡ Rychlá odpověď**
>
> - **Pruning:** odstraní málo významné váhy nebo celé filtry; menší a rychlejší model, pak doladění [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34).
> - **Layer fusion:** sloučí konvoluci, normalizaci a ReLU do jedné operace; odpadnou mezivýsledky, méně RAM a rychlejší běh [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34).

**📝 Vysvětlení**

- **Pruning (prořezávání):** **odstranění málo významných vah** (malých hodnot, nastavení na 0) nebo celých neuronů, filtrů a kanálů. Strukturovaný pruning skutečně zmenší výpočet. Model je **menší a rychlejší** a obvykle se poté **doladí (fine-tune)** pro obnovení přesnosti [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34).
- **Layer fusion (slučování vrstev):** **sloučení po sobě jdoucích operací do jedné**, např. konvoluce + batch normalizace (BN se vpočítá do vah a biasu) + ReLU (do requantizace). **Odpadnou mezivýsledky** (zápis a čtení tenzorů do paměti) a samostatné průchody, takže inference je rychlejší, potřebuje méně RAM a má menší kvantizační chybu [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34).

### 6. PTQ vs. QAT

> **⚡ Rychlá odpověď**
>
> - **PTQ:** kvantizace po tréninku s kalibrací, rychlá, obvykle stačí [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31).
> - **QAT:** kvantizace se simuluje už při tréninku, přesnější, ale dražší [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31).
> - **QAT** použij, když PTQ sníží přesnost příliš [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31).

**📝 Vysvětlení**

- **PTQ (Post-Training Quantization):** kvantizace **až po tréninku** s kalibrací na reprezentativních datech. Je **rychlá a jednoduchá**, síť se nemusí přetrénovat a obvykle stačí [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31).
- **QAT (Quantization-Aware Training):** během tréninku (nebo dotrénování) se **simuluje kvantizace** (fake quantization ve forward průchodu), takže **síť se naučí kompenzovat** kvantizační chybu. Přesnost je vyšší, blízká float, ale potřebuje trénovací pipeline, data a čas [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31).

**Kdy QAT:** když **PTQ způsobí nepřijatelný pokles přesnosti** [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31). Čekej to hlavně u malých sítí s malou redundancí a u kvantizace pod 8 bitů *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 217]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=222), [[1, s. 218]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=223), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224)
- [12] VÍTEK, S. *Přednáška 11: Číslicové zpracování signálů na MCU*: [[12, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec11-2026.pdf&page=38)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 18]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=18), [[13, s. 26]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=26), [[13, s. 27]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=27), [[13, s. 28]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=28), [[13, s. 29]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=29), [[13, s. 31]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=31), [[13, s. 32]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=32), [[13, s. 33]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=33), [[13, s. 34]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=34)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 12.5 Inference na MCU

### 1. Váhy do Flash, aktivace do RAM

> **⚡ Rychlá odpověď**
>
> **Váhy** jsou konstantní a velké, proto do levnější a větší **Flash**. **Aktivace** se při každé inferenci přepisují, proto musí být v rychlé zapisovatelné **RAM** [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37).

**📝 Vysvětlení**

**Váhy** jsou při inferenci **konstantní** (jen se čtou) a velké, proto patří do Flash [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37). Flash je větší než RAM a model v ní přežije reset *[vlastní úvaha]*.

**Aktivace** (mezivýsledky vrstev) se při každé inferenci **přepisují**, proto musí být v **RAM** [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37).

### 2. Tensor arena; špička vs. součet

> **⚡ Rychlá odpověď**
>
> **Tensor arena** je jeden předem alokovaný blok RAM pro všechny aktivace. Tenzory mají omezenou životnost a paměť se znovu použije, takže velikost určuje **maximum současně živých tenzorů**, ne součet [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38).

**📝 Vysvětlení**

![Životnost tenzorů a velikost areny](magistr/B2M37AMP/img/s12-arena.svg)

*Vlastní obrázek podle* [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38)*.*

**Tensor arena** je **jeden předem alokovaný souvislý blok RAM**, ze kterého runtime (TFLM) přiděluje paměť pro **všechny tenzory aktivací** a mezivýsledky během inference (plus pomocné buffery) [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38).

Velikost je **maximum souběžně živých tenzorů**, ne součet všech, protože aktivace mají **omezenou životnost**. Výstup vrstvy $k$ je potřeba jen do doby, než ho spotřebuje vrstva $k+1$. Runtime (memory planner) analyzuje graf a **znovupoužije stejnou paměť** pro tenzory, jejichž životnosti se nepřekrývají. Potřebná velikost je proto dána **nejnáročnějším bodem** grafu (typicky vstup + výstup největší vrstvy současně) [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38).

### 3. Statická jednorázová alokace

> **⚡ Rychlá odpověď**
>
> Velikost je **známá předem**, alokace za běhu nemůže selhat, nevzniká fragmentace a čas je předvídatelný. TFLM proto `malloc` nepoužívá, arena je statické pole a plánuje se jednou [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42).

**📝 Vysvětlení**

- **Determinismus:** velikost je známá při překladu nebo inicializaci, takže nedojde k selhání alokace během inference (kritické pro spolehlivost) [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42).
- **Žádná fragmentace** haldy při opakovaných inferencích (zařízení běží měsíce) [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 62–67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).
- **Předvídatelný čas:** `malloc` má proměnlivou dobu, což by narušilo WCET a real-time chování [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[5, s. 62–67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62).
- **Ověřitelnost:** spotřeba RAM je známá při sestavení [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38). MISRA dynamickou alokaci zakazuje [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85).
- Runtime proto `malloc` **nepoužívá** a pracuje s arenou pevné velikosti [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38). V kódu je to statické pole `uint8_t tensor_arena[N]`, paměť se rozplánuje jednou při `AllocateTensors()` *[mimo podklady předmětu]*.

### 4. Operátory a profilování

> **⚡ Rychlá odpověď**
>
> **Operátor** je operace jedné vrstvy (Conv2D, FullyConnected, Softmax) se svou implementací. Úzké hrdlo se najde měřením **taktů po vrstvách** čítačem `CYCCNT` [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=40), [[13, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=41).

**📝 Vysvětlení**

**Operátory** jsou **základní stavební bloky** modelu: operace jednotlivých vrstev (Conv2D, FullyConnected, MaxPool, Softmax). Runtime pro každý volá jeho implementaci a musí ho podporovat, jinak model nepoběží [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=40).

**Profilování:** změř **takty jednotlivých vrstev** čítačem DWT `CYCCNT`. **Úzké hrdlo** je vrstva s největším podílem času a tam se optimalizuje [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[13, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=41). Pomůže menší počet kanálů, jiný operátor nebo ověření, že se opravdu použila implementace z CMSIS-NN *[vlastní úvaha]*.

### 5. Determinismus inference; důsledky pro RTOS a real-time

> **⚡ Rychlá odpověď**
>
> Graf i tvary tenzorů jsou pevné, takže každý vstup projde **stejným počtem operací** bez větvení podle dat a bez alokace. WCET lze změřit a inferenci naplánovat jako **periodickou úlohu** s nižší prioritou než řídicí smyčky [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42).

**📝 Vysvětlení**

Inference je **pevný a předem známý graf** operací se **statickými tvary tenzorů**. Pro každý vstup proběhne **přesně stejný počet operací** ve stejném pořadí, bez větvení závislého na datech (u běžných dopředných sítí), bez dynamické alokace a se statickou pamětí. Doba běhu je proto **téměř konstantní** (vliv má jen cache nebo soupeření o sběrnici) [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42).

**Důsledky:**
- **WCET inference lze změřit** a zahrnout do analýzy plánovatelnosti (RMS, RTA), tedy inferenci lze naplánovat jako **periodickou úlohu RTOS** s pevným rozpočtem a prioritou (typicky nižší než řídicí smyčky), [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42)
- inference (desítky ms) nesmí **překážet** časově kritickým úlohám, proto má nižší prioritu a řídicí úloha ji přeruší [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42),
- rozpočet cyklů musí sedět s periodou vstupu: data pro další inferenci se mezitím sbírají přes DMA do druhého bufferu [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69),
- deterministická spotřeba energie na inferenci umožní přesný energetický rozpočet a duty-cycle na baterii *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 80]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=85), [[1, s. 97]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=102), [[1, s. 219]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=224), [[1, s. 220]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=225), [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226)
- [5] VÍTEK, S. *Přednáška 4: Paměť a systémové sběrnice*: [[5, s. 62–67]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec04-2026.pdf&page=62)
- [6] VÍTEK, S. *Přednáška 5: Datový tok bez procesoru*: [[6, s. 69]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec05-2026.pdf&page=69)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 37]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=37), [[13, s. 38]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=38), [[13, s. 40]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=40), [[13, s. 41]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=41), [[13, s. 42]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=42)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).

## 12.6 Případové studie

### 1. Společný zpracovatelský řetěz

> **⚡ Rychlá odpověď**
>
> **Senzor → DMA buffer → příznaky → model → rozhodnutí.** [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45)
> - **Klíčová slova:** mikrofon, log-mel, CNN. **Údržba:** akcelerometr, FFT a RMS, autoencoder. **Osoba:** kamera, zmenšený obraz, MobileNet [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45).
> - Liší se senzor, příznaky, typ modelu a nároky [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45).

**📝 Vysvětlení**

Všechny tři aplikace sdílejí **senzor → (DMA) buffer → předzpracování a příznaky → model (inference) → rozhodnutí a akce** [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45):
- **Detekce klíčových slov:** mikrofon (PDM/I2S) → **log-mel spektrogram** z FFT oken → malá CNN (DS-CNN) → třída slova a práh pravděpodobnosti, vyhlazení přes několik oken [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 45–49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45).
- **Prediktivní údržba:** akcelerometr (vibrace, SPI) → **spektrální a statistické příznaky** (FFT, RMS) → **autoencoder** (chyba rekonstrukce) → anomálie ano či ne podle prahu [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 51–53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=51).
- **Detekce osoby:** kamera (**DCMI**) → **zmenšený obraz** (resize, šedotón) → **MobileNet** CNN → osoba ano či ne [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55).

**Liší se** modalita senzoru (1D audio, 1D vibrace, 2D obraz), typ příznaků (spektrální vs. přímo pixely), typ modelu (klasifikátor vs. autoencoder bez učitele), objem dat a paměťová a výpočetní náročnost [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[13, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45).

### 2. Log-mel spektrum u klíčových slov; proč ne MFCC

> **⚡ Rychlá odpověď**
>
> Rámce 30 ms po 10 ms → **FFT** → **mel filtry** → **logaritmus** = obraz čas × pásma [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 46–49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=46). MFCC přidává DCT, která ničí lokální vztahy mezi pásmy; ty CNN umí využít, takže log-mel je vhodnější a ušetří výpočet [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=49).

**📝 Vysvětlení**

Signál vzorkovaný 16 kHz se rozdělí na rámce 30 ms s krokem 10 ms a násobí Hammingovým oknem. Z každého se spočítá **FFT** a výkonové spektrum se sečte do **mel filtrů**, které jsou podle lidského sluchu hustší na nízkých frekvencích. Pak se **zlogaritmuje**. Vznikne 2D obraz **čas × mel pásma** 49 × 40 [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 46–49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=46).

**MFCC** = log-mel + **DCT** (nechá se prvních 13 koeficientů), což vyhovovalo starším klasifikátorům GMM/HMM. **CNN** ale **lokální vztahy mezi sousedními pásmy** umí využít sama a DCT je ničí. Log-mel je proto pro CNN **vhodnější** a **ušetří výpočet DCT** [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=49).

**Pozor na údaj v podkladech:** skripta i slidy uvádějí u této sítě 129 tisíc parametrů a velikost 32 kB v int8 [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=50). Při jednom bajtu na váhu je to ale 129 kB *[vlastní výpočet podle* [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227)*]*.

### 3. Autoencoder a práh $\mu + 3\sigma$

> **⚡ Rychlá odpověď**
>
> Poruchy jsou vzácné a drahé na sběr, proto se síť naučí rekonstruovat jen **normální** stav. **Chyba rekonstrukce** nad $\mu + 3\sigma$ (z normálních dat, pod prahem leží ~99,7 %) znamená anomálii [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 51–53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=51).

**📝 Vysvětlení**

**Autoencoder** se trénuje **jen na normálních datech** (bez učitele): síť stlačí vstup do úzkého hrdla (encoder) a pak ho zrekonstruuje (decoder). Naučí se dobře rekonstruovat **jen to, co zná**, tedy normální chování stroje. **Poruchy jsou vzácné** a sbírat jejich příklady je obtížné, drahé (rozbít stroj) a nikdy nepokryje všechny typy [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=51), [[13, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=52).

**Rozhodnutí:** pro každý vstup se spočítá **chyba rekonstrukce** (MSE vstupu a výstupu). Na **normálních** datech se určí průměr $\mu$ a směrodatná odchylka $\sigma$ chyby a práh je $\mu + 3\sigma$ [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[13, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=52), [[13, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=53); pro normální rozložení leží pod ním ~99,7 % normálních vzorků [[13, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=53). Vstup s chybou nad prahem je **anomálie**.

### 4. Řetěz detekce osoby; DCMI, DMA, dvojitý buffer

> **⚡ Rychlá odpověď**
>
> Kamera → **DCMI** → **DMA** do RAM → zmenšení na 96×96 → inference → rozhodnutí. **Dvojitý buffer:** jeden snímek se plní, druhý se zpracovává, data se nepřepíší [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55), [[13, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=56).
>
> - **DCMI:** rozhraní, které přijímá paralelní data z kamery [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55).
> - **DMA:** přenese snímek do RAM bez zátěže jádra [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55), [[13, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=56).

**📝 Vysvětlení**

**Kamera** (OV7670) → **DCMI** (rozhraní pro paralelní kameru) → **DMA** přenese snímek do RAM **bez zátěže jádra** → **předzpracování** (zmenšení na 96×96) → **inference** MobileNetV2 → **rozhodnutí** [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55), [[13, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=56). DCMI pozná začátek snímku a řádku podle signálů VSYNC a HSYNC *[mimo podklady předmětu]*.

**Dvojitý buffer:** zatímco DMA zapisuje **nový snímek do jednoho bufferu**, CPU zpracovává **předchozí snímek z druhého**, pak se role vymění. Data se během inference nepřepíší a na STM32H7 to dá přes 20 snímků za sekundu [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55), [[13, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=56). Cenou je dvojnásobná RAM *[vlastní úvaha]*.

### 5. Inverted residual blok (MobileNetV2)

> **⚡ Rychlá odpověď**
>
> - **Blok:** 1×1 expanze → 3×3 depthwise → 1×1 lineární projekce + zkratka (úzký → široký → úzký) [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57).
> - **Méně parametrů:** depthwise + 1×1 místo plné konvoluce, podle skript zhruba 10× méně [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57).
> - **NPU:** tentýž model poběží při zlomku energie [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=58), depthwise ale pole MAC vytíží hůř než plná konvoluce *[vlastní úvaha]*.

**📝 Vysvětlení**

![Inverted residual blok](magistr/B2M37AMP/img/s12-residual.svg)

*Vlastní obrázek podle* [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57)*.*

Skládá se z:
1. **1×1 pointwise konvoluce, expanze:** rozšíří počet kanálů ($t$-krát, typicky 6×), + ReLU6, [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57)
2. **3×3 depthwise konvoluce:** prostorová filtrace **každého kanálu zvlášť**, + ReLU6, [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57)
3. **1×1 pointwise konvoluce, projekce:** zúží zpět na malý počet kanálů (**lineární**, bez ReLU, tzv. linear bottleneck), [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57)
4. **zkratka** (skip) ze vstupu na výstup, pokud je krok 1 a rozměry se shodují [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57).

„Inverted“ znamená úzký → široký → úzký (opak klasického bottlenecku) [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57).

**Méně parametrů:** porovnám počet vah pro 64 vstupních a 64 výstupních kanálů [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57).

Plná konvoluce 3×3 má filtr přes všechny kanály:

$$9 \cdot 64 \cdot 64 = 36\,864$$

Depthwise 3×3 má jeden filtr na kanál, míchání kanálů udělá 1×1:

$$9 \cdot 64 + 64 \cdot 64 = 4672$$

- 9: vah v okně 3×3
- 64: počet kanálů

$$\frac{36\,864}{4672} = 7{,}9$$

**Výsledek: 7,9× méně vah** *[vlastní výpočet podle* [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228)*]*, skripta uvádějí zhruba 10× [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57). Mezi bloky se předávají jen **úzké tenzory**, takže je menší i paměť aktivací *[vlastní úvaha]*.

**Kompromis a NPU:** na CPU rozhoduje počet MAC, proto se depthwise vyplatí. NPU má velké pole MAC jednotek a tentýž model na něm běží při zlomku energie [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=58). Rozhoduje tam **aritmetická intenzita**, tedy počet operací na přenesený bajt [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[9, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=58). Depthwise ji má nízkou, pole nevytíží a brzdí ji přenosy, takže se může vyplatit **plná konvoluce** s víc parametry a menším počtem vrstev *[vlastní úvaha]*.

### 6. Klasický DSP vs. TinyML

> **⚡ Rychlá odpověď**
>
> Rozhoduje, zda jev **spolehlivě popíší jednoduché příznaky a pravidlo**. Ano → klasický DSP s prahem (vysvětlitelný, bez dat). Ne, a jsou reprezentativní data → naučený model. Začni nejjednodušším řešením [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).

**📝 Vysvětlení**

**Rozhodovací kritérium:** **lze jev spolehlivě popsat jednoduchými příznaky a pravidlem, které inženýr zná?** [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62)

- **Klasický DSP (příznaky + práh):** jev je **dobře fyzikálně popsaný** a jednoduchý (překročení úrovně RMS, frekvence špičky, tón dané frekvence, překročení vibrací normy). Je potřeba **vysvětlitelnost, certifikace a garantované chování**, data pro trénink chybí, zdroje jsou minimální [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).
- **Naučený model (TinyML):** vzor je **složitý, vícerozměrný a těžko popsatelný pravidly** (řeč, gesta, obraz, komplexní vibrační signatury), pravidla selhávají v různých podmínkách a **jsou k dispozici reprezentativní data**. Mírně vyšší nároky na paměť a výkon jsou přijatelné [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).

Pravidlo: **začni nejjednodušším řešením** (DSP + práh) a k ML sáhni, až když nestačí [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62).

**Zdroje ke kapitole**

- [1] VÍTEK, S. *Aplikace mikroprocesorů*: [[1, s. 161]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=166), [[1, s. 221]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=226), [[1, s. 222]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=227), [[1, s. 223]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=228), [[1, s. 224]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-skripta-2026.pdf&page=229)
- [9] VÍTEK, S. *Přednáška 8: Když jedno jádro nestačí*: [[9, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec08-2026.pdf&page=58)
- [13] VÍTEK, S. *Přednáška 12: Strojové učení na embedded (TinyML)*: [[13, s. 45]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45), [[13, s. 45–49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=45), [[13, s. 46–49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=46), [[13, s. 49]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=49), [[13, s. 50]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=50), [[13, s. 51]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=51), [[13, s. 51–53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=51), [[13, s. 52]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=52), [[13, s. 53]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=53), [[13, s. 55]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=55), [[13, s. 56]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=56), [[13, s. 57]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=57), [[13, s. 58]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=58), [[13, s. 62]](pdfviewer.html?file=magistr/B2M37AMP/pdf/amp-lec12-2026.pdf&page=62)

Úplné záznamy: [Seznam literatury](#doc=B2M37AMP%7Cmagistr%2FB2M37AMP%2Fliteratura.md).
