# 07 HID: displeje, LED, tlačítka, dotyk

> [!important] Co musíš umět
>
> Porovnat displeje a jejich rozhraní, vysvětlit **zapínací a vypínací sekvenci**, princip **LED matice** a proč nové LED parazitně svítí, a pravidla pro **tlačítko** a **kapacitní dotyk**.

> **⚡ Rychlá odpověď**
>
> - **Displeje:** TFT = RGB, LVDS, DSI, HDMI + podsvícení; OLED = kladné ELVDD a záporné ELVSS, bez podsvícení; znakový LCD = paralelně, I²C, SPI; digitron ≥ 170 V.
> - **Zapnutí TFT:** VDD → data → (≥ 200 ms) podsvícení. **Vypnutí opačně.** Nejdřív logika a data, světlo nakonec.
> - **LED:** $R=\frac{U_{CC}-U_F-U_{sw}}{I}$; červená ≈ 1,6–1,8 V, modrá a bílá ≈ 3 V, proto z 5 V.
> - **Matice:** $m+n$ pinů ovládá $m\cdot n$ LED, sloupce se rychle střídají.
> - **Parazitní svit:** nové LED svítí už od ≈ **0,1 mA**, stačí svodový nebo závěrný proud. Řešení: vlastní výstup expandéru pro každou LED.
> - **Tlačítko:** ESD dioda, sériový R, RC 10 kΩ + 100 nF ($\tau$ = 1 ms), stínění na GND, síla ne do pájených plošek.
> - **Kapacitní dotyk:** prst zvýší kapacitu elektrody; pod ní jen **mřížkovaná** GND, kolem zemní lem, ESD ochrana.

Zdroj: [07_ZET_HID.pdf, slidy 2–34](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=2).

## Displeje

| Typ | Napájení a rozhraní | Silná stránka | Pozor na |
|---|---|---|---|
| Digitron (07/3–4) | ≥ **170 V**, 1,5–2,5 mA | vzhled | zápal 150 V, udržovací 140 V, zhášecí 120 V; vysoké napětí |
| LED, 7segment | úbytek červená ≈ 1,6–1,8 V, **modrá a bílá ≈ 3 V** | jas, cena | napájet z 5 V, jinak na modrou nezbude napětí |
| LCD znakový | paralelně, I²C, SPI | spotřeba | teplota, pozorovací úhel |
| **TFT** (07/17–22) | RGB, **LVDS**, DSI, HDMI + podsvícení | barva, rozlišení | sekvence, rušení z podsvícení |
| **OLED** (07/10–13) | VDD + **kladné ELVDD a záporné ELVSS** (např. +4,6 V a −3,4 V) | kontrast, bez podsvícení | sekvence, životnost (mimo podklady) |

### Sekvence napájení

| | Zapnutí | Vypnutí |
|---|---|---|
| TFT | VDD → LVDS data → (≥ 200 ms) **podsvícení** | opačně; před novým zapnutím pauza ≥ 500 ms |
| OLED | logika (IOVDD, VDD) → reset → (> 300 ms) zapnout displej a ELVDD/ELVSS | opačně, > 120 ms |

Pravidlo: **nejdřív logika a data, světlo nakonec.** Jinak je vidět šum, případně se panel poškodí.

- Podsvícení je spínaný zdroj, který „kope zpátky“ do napájení, proto dostane **LC filtr**.
- RGB → LVDS převádí SN75LVDS83B: **serializace 7:1**, 4 datové páry + 1 hodinový. Páry stejně dlouhé a ve stejné vrstvě.

## LED z mikrokontroléru (07/5–8)

$$R=\frac{U_{CC}-U_F-U_{sw}}{I}$$

*Vlastní odvození z zapojení LED [Přednáška 7, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*

| Zapojení | Kdy |
|---|---|
| NMOS + R (IRLML2402, 220 Ω) | jednotlivé LED z vyššího napětí |
| budič 74LVC8T245 + 330 Ω | víc LED, převod 3,3 → 5 V |
| **matice** (řádky z portu, sloupce přes tranzistory) | hodně LED, málo pinů |
| expandér I²C (PCA9698, 40 IO) | hodně LED, trvalé buzení |

**Matice:** svítí LED na křížení aktivního sloupce a řádku, sloupce se rychle střídají. $m+n$ pinů ovládá $m\cdot n$ LED.

> [!important] Proč matice zlobí s novými LED (07/7–8)
>
> Modré, bílé a nové zelené LED svítí už od ≈ **0,1 mA** (staré potřebovaly ≥ 1 mA). Stačí **závěrný nebo svodový proud** a zhasnuté LED slabě svítí. Řešení z přednášky: každá LED má vlastní výstup expandéru.

## Tlačítka (07/23)

- ESD přijde přes prst: ochranná dioda, sériový odpor, **RC 10 kΩ + 100 nF** ($\tau$ = 1 ms, zároveň potlačí zákmity).
- Kovové stínění tlačítka spoj s GND.
- Mechanická síla nesmí jít do pájených plošek.

## Kapacitní dotyk (07/25–32)

Prst zvýší kapacitu elektrody a obvod (AT42QT101 nebo ADC v PIC, metoda CVD) změnu změří.

| Touchpad z DPS | Doporučeno | Mez |
|---|---|---|
| kosočtverec | ≈ 5,5 mm | 6,5 mm |
| mezera | 0,2 mm | 0,5 mm |
| krček | 0,15 mm | 0,25 mm |

Pod elektrodami jen **mřížkovaná** GND (plná zvýší parazitní kapacitu), kolem zemní lem, ESD ochrana.

BGA řadiče dotyku (07/31): ploška 250 µm, spoj a mezera mezi kuličkami 80/80 µm, jinde 200/200 µm. Chladicí a napájecí plochy vlastní vrstvou.

## Zvuk (07/33–34)

- Digitální mikrofon MP34DT01: výstup **PDM** (hustota pulsů), stačí hodiny a data.
- Zesilovač SA58637 v můstku (**BTL**): dvojnásobný rozkmit na zátěži, zisk $2R_2/R_1$, bez vazebního kondenzátoru.

*Zdroj: [Přednáška 7, s. 34](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=34)*

## Typické chyby

- Modrá LED napájená z 3,3 V: na odporu zbude ≈ 0,2 V a proud silně kolísá.
- Podsvícení zapnuté před daty.
- Plná měď pod dotykovou elektrodou.

## Cvičné otázky (AI)

1. **Proč modrou LED z 5 V?** $U_F$ ≈ 3 V, z 3,3 V nezbude napětí na odpor a proud není definovaný.
2. **Kolik pinů pro 64 LED v matici?** 8 + 8 = 16.
3. **V jakém pořadí zapneš TFT?** VDD, LVDS, podsvícení.
4. **Proč zhasnutá LED v matici slabě svítí?** Svodové a závěrné proudy, nové LED svítí od 0,1 mA.
5. **Co chrání tlačítko?** ESD dioda, sériový R, RC filtr, uzemněné stínění.
6. **Co znamená 7:1 u LVDS?** 7 bitů na pár za jednu periodu hodin.
7. **Jaká napětí potřebuje OLED?** Logiku a navíc kladné ELVDD a záporné ELVSS.
