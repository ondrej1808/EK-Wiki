# 07 HID: displeje, LED, tlačítka, dotyk

> [!important] Co musíš umět
>
> Porovnat displeje a jejich rozhraní, vysvětlit **zapínací a vypínací sekvenci**, princip **LED matice** a proč nové LED parazitně svítí, a pravidla pro **tlačítko** a **kapacitní dotyk**.

> **⚡ Rychlá odpověď**
>
> - **Displeje:** TFT = RGB, LVDS, DSI, HDMI + podsvícení [[7, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=14); OLED = kladné ELVDD a záporné ELVSS, bez podsvícení [[7, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=10); znakový LCD = paralelně, I²C, SPI [[7, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=3); digitron ≥ 170 V [[7, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=4).
> - **Zapnutí TFT:** VDD → data → (≥ 200 ms) podsvícení. **Vypnutí opačně** [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19). Nejdřív logika a data, světlo nakonec [[7, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=12), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19).
> - **LED:** $R=\frac{U_{CC}-U_F-U_{sw}}{I}$ *[vlastní odvození podle* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)*]*; červená ≈ 1,6–1,8 V, modrá a bílá ≈ 3 V, proto z 5 V [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5).
> - **Matice:** $m+n$ pinů ovládá $m\cdot n$ LED, sloupce se rychle střídají [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6).
> - **Parazitní svit:** nové LED svítí už od ≈ **0,1 mA**, stačí svodový nebo závěrný proud. Řešení: vlastní výstup expandéru pro každou LED [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7), [[7, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=8).
> - **Tlačítko:** ESD dioda, sériový R, RC 10 kΩ + 100 nF ($\tau$ = 1 ms), stínění na GND, síla ne do pájených plošek [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23).
> - **Kapacitní dotyk:** prst zvýší kapacitu elektrody; pod ní jen **mřížkovaná** GND, kolem zemní lem, ESD ochrana [[7, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=24), [[7, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=29), [[7, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=30).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=3), [[7, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=4), [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7), [[7, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=8), [[7, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=10), [[7, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=12), [[7, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=14), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=24), [[7, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=29), [[7, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=30)

## Displeje

| Typ | Napájení a rozhraní | Silná stránka | Pozor na |
|---|---|---|---|
| Digitron [[7, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=4) | ≥ **170 V**, 1,5–2,5 mA | vzhled | zápal 150 V, udržovací 140 V, zhášecí 120 V; vysoké napětí |
| LED, 7segment | úbytek červená ≈ 1,6–1,8 V, **modrá a bílá ≈ 3 V** | jas, cena | napájet z 5 V, jinak na modrou nezbude napětí [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5) |
| LCD znakový [[7, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=3) | paralelně, I²C, SPI | spotřeba | teplota, pozorovací úhel |
| **TFT** [[7, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=14), [[7, s. 17–22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=17) | RGB, **LVDS**, DSI, HDMI + podsvícení | barva, rozlišení | sekvence, rušení z podsvícení |
| **OLED** [[7, s. 10–13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=10) | VDD + **kladné ELVDD a záporné ELVSS** (např. +4,6 V a −3,4 V) | kontrast, bez podsvícení | sekvence, životnost |

*Silné stránky, teplota a životnost:* *[mimo podklady předmětu]*

### Sekvence napájení

| | Zapnutí | Vypnutí |
|---|---|---|
| TFT | VDD → LVDS data → (≥ 200 ms) **podsvícení** | opačně; před novým zapnutím pauza ≥ 500 ms [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19) |
| OLED | logika (IOVDD, VDD) → reset → (> 300 ms) zapnout displej a ELVDD/ELVSS | opačně, > 120 ms [[7, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=12), [[7, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=13) |

![Zapnutí a vypnutí TFT](magistr/B2M34ZETA/img/tft_sekvence.png)

*Obrázek překreslen podle* [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19)

Pravidlo: **nejdřív logika a data, světlo nakonec** [[7, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=12), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19). Jinak je vidět šum, případně se panel poškodí *[vlastní úvaha]*.

- Podsvícení je spínaný zdroj, který „kope zpátky“ do napájení [[7, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=14), proto dostane **LC filtr** *[vlastní úvaha]*.
- RGB → LVDS převádí SN75LVDS83B: **serializace 7:1**, 4 datové páry + 1 hodinový [[7, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=20). Páry stejně dlouhé a ve stejné vrstvě [[7, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=15), [[7, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=16).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 3]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=3), [[7, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=4), [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[7, s. 10–13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=10), [[7, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=12), [[7, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=13), [[7, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=14), [[7, s. 15]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=15), [[7, s. 16]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=16), [[7, s. 17–22]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=17), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19), [[7, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=20)

## LED z mikrokontroléru

$$R=\frac{U_{CC}-U_F-U_{sw}}{I}$$

*Vlastní odvození z zapojení LED* [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5)

| Zapojení | Kdy |
|---|---|
| NMOS + R (IRLML2402, 220 Ω) [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5) | jednotlivé LED |
| budič 74LVC8T245 + 330 Ω [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5) | víc LED, převod úrovní 1,2 → 3,3 V |
| **matice** (řádky z portu, sloupce přes tranzistory) [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6) | hodně LED, málo pinů |
| expandér I²C (PCA9698, 40 IO) [[7, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=8) | hodně LED, trvalé buzení |

**Matice:** svítí LED na křížení aktivního sloupce a řádku, sloupce se rychle střídají. $m+n$ pinů ovládá $m\cdot n$ LED [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6).

![Svodový proud v matici LED](magistr/B2M34ZETA/img/led_matice.png)

*Vlastní schéma podle* [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7)

> [!important] Proč matice zlobí s novými LED
>
> Modré, bílé a nové zelené LED svítí už od ≈ **0,1 mA** (staré potřebovaly ≥ 1 mA) [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7). Stačí **závěrný nebo svodový proud** a zhasnuté LED slabě svítí [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7). Řešení z přednášky: každá LED má vlastní výstup expandéru [[7, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=8).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7), [[7, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=8)

## Tlačítka

- ESD přijde přes prst: ochranná dioda, sériový odpor, **RC 10 kΩ + 100 nF** ($\tau$ = 1 ms, zároveň potlačí zákmity) [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23).
- Kovové stínění tlačítka spoj s GND [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23).
- Mechanická síla nesmí jít do pájených plošek [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23).

![Ošetření tlačítka](magistr/B2M34ZETA/img/tlacitko.png)

*Obrázek překreslen podle* [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23)*, ochranná dioda a sériový odpor jsou nakreslené* *[vlastní úvaha]*

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23)

## Kapacitní dotyk

Prst zvýší kapacitu elektrody a obvod (AT42QT101 nebo ADC v PIC, metoda CVD) změnu změří [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=24).

| Touchpad z DPS | Doporučeno | Mez |
|---|---|---|
| kosočtverec | ≈ 5,5 mm | 6,5 mm |
| mezera | 0,2 mm | 0,5 mm |
| krček | 0,15 mm | 0,25 mm |

*Tabulka podle* [[7, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=29)

![Elektrody touchpadu na desce](magistr/B2M34ZETA/img/touchpad.png)

*Obrázek překreslen podle* [[7, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=29)

Pod elektrodami jen **mřížkovaná** GND (plná zvýší parazitní kapacitu), kolem zemní lem, ESD ochrana [[7, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=29), [[7, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=30).

BGA řadiče dotyku: ploška 250 µm, spoj a mezera mezi kuličkami 80/80 µm, jinde 200/200 µm [[7, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=32). Chladicí a napájecí plochy vlastní vrstvou [[7, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=32).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23), [[7, s. 24]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=24), [[7, s. 29]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=29), [[7, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=30), [[7, s. 32]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=32)

## Zvuk

- Digitální mikrofon MP34DT01: výstup **PDM** (hustota pulsů), stačí hodiny a data [[7, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=33).
- Zesilovač SA58637 v můstku (**BTL**): dvojnásobný rozkmit na zátěži, zisk $2R_2/R_1$, bez vazebního kondenzátoru [[7, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=34).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 33]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=33), [[7, s. 34]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=34)

## Typické chyby

- Modrá LED napájená z 3,3 V: na odporu zbude ≈ 0,2 V a proud silně kolísá [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5).
- Podsvícení zapnuté před daty [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19).
- Plná měď pod dotykovou elektrodou [[7, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=30).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19), [[7, s. 30]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=30)

## Cvičné otázky (AI)

1. **Proč modrou LED z 5 V?** $U_F$ ≈ 3 V, z 3,3 V nezbude napětí na odpor a proud není definovaný [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5).
2. **Kolik pinů pro 64 LED v matici?** 8 + 8 = 16 [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6).
3. **V jakém pořadí zapneš TFT?** VDD, LVDS, podsvícení [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19).
4. **Proč zhasnutá LED v matici slabě svítí?** Svodové a závěrné proudy, nové LED svítí od 0,1 mA [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7).
5. **Co chrání tlačítko?** ESD dioda, sériový R, RC filtr, uzemněné stínění [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23).
6. **Co znamená 7:1 u LVDS?** 7 bitů na pár za jednu periodu hodin [[7, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=18), [[7, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=20).
7. **Jaká napětí potřebuje OLED?** Logiku a navíc kladné ELVDD a záporné ELVSS [[7, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=10).

**Zdroje ke kapitole**

- [7] ZÁHLAVA, V. *HID*: [[7, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=5), [[7, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=6), [[7, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=7), [[7, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=10), [[7, s. 18]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=18), [[7, s. 19]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=19), [[7, s. 20]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=20), [[7, s. 23]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P07-hid.pdf&page=23)
