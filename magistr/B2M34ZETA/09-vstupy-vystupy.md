# 09 Vstupy a výstupy, ochrany, galvanické oddělení

> [!important] Co musíš umět
>
> Nakreslit **chráněný digitální vstup** a vysvětlit každou součástku, **vhodné zapojení optronu**, rozdíl **low-side / high-side / push-pull** a čím chránit výstup.

> **⚡ Rychlá odpověď**
>
> - **Digitální vstup od svorky:** ferit → TVS/ESD dioda na GND → sériový $R_2$ → $C_1$ (dolní propust) → diody na GND a do uzlu $V_{CL}$; $R_1$ definuje klid [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).
> - **Proč $V_{CL}$ a ne VCC:** proud poruchy by zvedl napájení celé desky; $V_{CL}$ ho pohltí kondenzátorem a Zenerovou diodou [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).
> - **Optron:** emitor na **GND**, signál z **kolektoru** s $R_C$ na napájení. Rušení přes vazební kapacitu odteče do GND [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).
> - **Low-side** = otevřený kolektor/drain = **sink**, zátěž mezi +PWR a výstupem [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12).
> - **High-side** = otevřený emitor/source = **source**, zátěž mezi výstupem a GND [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12).
> - **Push-pull** = oba směry proudu [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12).
> - **Ochrany výstupu:** proudová, přepěťová (u indukční zátěže nulová dioda nebo TVS), ESD [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12), teplotní *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5), [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8), [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12)

## Digitální vstup

Pin procesoru **nikdy** nepřipojuj přímo na svorku [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4).

![Chráněný vstup s clamp uzlem](magistr/B2M34ZETA/img/vstup_ochrana.png)

*Obrázek překreslen podle* [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)

| Součástka | K čemu je |
|---|---|
| **Ferit (FB)** | tlumí VF, stejnosměrně nevadí (např. 110 Ω při 100 MHz, 20 mΩ) |
| **TVS / ESD dioda** hned za feritem, u svorky | svede výboj do GND dřív, než vstoupí na desku |
| $R_2$ | omezí proud do diod |
| $R_1$ | definuje klid (pull-down nebo pull-up) |
| $C_1$ | s $R_2$ tvoří dolní propust |
| $D_1$ | upne napětí na GND a $V_{CL}$ |
| $V_{CL}$: $C_L$ + Zenerova dioda + $R_{CL}$ 1k | pohltí rušivý proud |

*Tabulka podle* [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4), [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)

> [!important] Proč ne diody přímo na VCC
>
> Velký vstupní proud by **zvedl VCC** celé desky [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5) (stabilizátor proud odebírat neumí) a zničil ostatní obvody. Pomocný uzel $V_{CL}$ proud pohltí sám [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).

- Pozor na **svod transilu** ve spojení s velkým pull-up odporem: posune úroveň [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4).
- Nespoléhej na interní pull-up/down procesoru [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4) (velký rozptyl, po resetu vypnutý) *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 4]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=4), [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)

## Univerzální vstup TTL až 24 V, DC–1 MHz

Dělicí odpor 10 kΩ, omezení **sériovou kombinací 1N4148** a komparátor s hysterezí [[9, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=6).
- Proč ne Zenerka: má ≈ **500 pF** a zabila by 1 MHz. Čtyři 1N4148 v sérii mají jen ≈ 1 pF [[9, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=6).
- Práh dělič 15k/10k z 3,3 V = **1,32 V**, hystereze vazbou 100k/1M *[vlastní výpočet podle* [[9, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=6)*]*.

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=6)

## Analogový vstup a výstup

Vstup: 1 nF → ferit → R → BAT54S na napájení → RC → sledovač. Výstup: OZ přes ≈ 100 Ω (stabilita s kapacitou kabelu, omezení proudu) + ochrana [[9, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=7).

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 7]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=7)

## Optron

![Vhodné a nevhodné zapojení optronu](magistr/B2M34ZETA/img/optron.png)

*Obrázek překreslen podle* [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8)

- **Vhodně:** emitor na GND, výstup z **kolektoru** s $R_C$. Rušení přes vazební kapacitu odteče do GND [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).
- **Nevhodně:** výstup z emitoru, rušení jde rovnou do procesoru [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).
- Sériové diody na vstupu zvýší prahové napětí [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8) (odolnost proti zbytkovému napětí).
- **$C_Y$ (4,7 nF Y1)** přes bariéru do PE a zemní prstenec odvedou rušení mimo elektroniku [[9, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=9).

| Oddělení | Rychlost | Poznámka |
|---|---|---|
| Optron | desítky kHz až MHz | levný, stárne, potřebuje proud LED |
| Digitální izolátor (**ADuM**, magnetický) [[9, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=10) | desítky Mb/s | málo spotřeby, potřebuje napájení obou stran |
| ADuM5000 | – | přenese i **napájení** přes bariéru [[9, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=10) |

*Rychlosti a stárnutí jsou řádové hodnoty:* *[mimo podklady předmětu]*

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8), [[9, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=9), [[9, s. 10]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=10)

## Výstupy

![Low-side, high-side a push-pull](magistr/B2M34ZETA/img/vystupy.png)

*Obrázek překreslen podle* [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12)

| | Low-side (LSS) | High-side (HSS) | Push-pull |
|---|---|---|---|
| Tranzistor | otevřený kolektor / **drain** | otevřený emitor / source | oba |
| Proud | **sink** (stahuje) | **source** (dodává) | oba směry |
| Zátěž mezi | +PWR a výstup | výstup a GND | cokoli |
| Porucha: zkrat vodiče na kostru | zátěž trvale zapnutá | zátěž vypnutá, spínač ve zkratu | ochrana proudu |
| Typické užití | relé, LED | automobil, průmysl 24 V | rychlé signály, univerzální PLC výstup |

Ochrany výstupu: **proudová, přepěťová (indukční zátěž: nulová dioda nebo TVS), ESD, teplotní** [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12). Příklady: iC-DXC3 (volitelný režim) [[9, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=13), BTS550 (HSS do 34 V, 3,6 mΩ, měření proudu) [[9, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=14). Řádky o zkratu na kostru a o užití a teplotní ochrana jsou doplněk *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12), [[9, s. 13]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=13), [[9, s. 14]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=14)

## Typické chyby

- Ochrana umístěná až u procesoru: výboj mezitím projde přes desku [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).
- Chybí nulová dioda u relé *[vlastní úvaha]*.
- Izolovaná strana má společnou GND s druhou stranou přes stínění kabelu *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)

## Cvičné otázky (AI)

1. **Proč clamp uzel místo VCC?** Aby proud poruchy nezvedl napájení [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).
2. **Kam TVS?** Hned ke konektoru, krátce na GND [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5).
3. **Správné zapojení optronu?** Emitor na GND, signál z kolektoru [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8).
4. **Co je sink?** Výstup proud stahuje k zemi (OC/OD, low-side) [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12).
5. **Proč ne Zenerova dioda pro 1 MHz vstup?** Kapacita ≈ 500 pF s 10 kΩ dá $f_c$ ≈ 32 kHz *[vlastní výpočet podle* [[9, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=6)*]*.
6. **Co dělá $C_Y$ přes bariéru?** Vrátí souhlasné rušení nejkratší cestou do PE [[9, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=9).
7. **Čím chránit výstup do relé?** Nulová dioda, proudové omezení, ESD ochrana [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12).

**Zdroje ke kapitole**

- [9] ZÁHLAVA, V. *„Vstupy/výstupy“*: [[9, s. 5]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5), [[9, s. 6]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=6), [[9, s. 8]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8), [[9, s. 9]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=9), [[9, s. 12]](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12)
