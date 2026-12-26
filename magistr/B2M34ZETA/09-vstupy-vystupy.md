# 09 Vstupy a výstupy, ochrany, galvanické oddělení

> [!important] Co musíš umět
>
> Nakreslit **chráněný digitální vstup** a vysvětlit každou součástku, **vhodné zapojení optronu**, rozdíl **low-side / high-side / push-pull** a čím chránit výstup.

> **⚡ Rychlá odpověď**
>
> - **Digitální vstup od svorky:** ferit → TVS/ESD dioda na GND → sériový $R_2$ → $C_1$ (dolní propust) → diody na GND a do uzlu $V_{CL}$; $R_1$ definuje klid.
> - **Proč $V_{CL}$ a ne VCC:** proud poruchy by zvedl napájení celé desky; $V_{CL}$ ho pohltí kondenzátorem a Zenerovou diodou.
> - **Optron:** emitor na **GND**, signál z **kolektoru** s $R_C$ na napájení. Rušení přes vazební kapacitu odteče do GND.
> - **Low-side** = otevřený kolektor/drain = **sink**, zátěž mezi +PWR a výstupem.
> - **High-side** = otevřený emitor/source = **source**, zátěž mezi výstupem a GND.
> - **Push-pull** = oba směry proudu.
> - **Ochrany výstupu:** proudová, přepěťová (u indukční zátěže nulová dioda nebo TVS), ESD, teplotní (doplněk AI).

Zdroj: [09_ZET_IO.pdf, slidy 3–14](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=3).

## Digitální vstup (09/4–5)

Pin procesoru **nikdy** nepřipojuj přímo na svorku.

![Chráněný vstup s clamp uzlem](magistr/B2M34ZETA/img/vstup_ochrana.png)

*Překresleno podle: [Přednáška 9, s. 5](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=5)*

| Součástka | K čemu je |
|---|---|
| **Ferit (FB)** | tlumí VF, stejnosměrně nevadí (např. 110 Ω při 100 MHz, 20 mΩ) |
| **TVS / ESD dioda** hned za feritem, u svorky | svede výboj do GND dřív, než vstoupí na desku |
| $R_2$ | omezí proud do diod |
| $R_1$ | definuje klid (pull-down nebo pull-up) |
| $C_1$ | s $R_2$ tvoří dolní propust |
| $D_1$ | upne napětí na GND a $V_{CL}$ |
| $V_{CL}$: $C_L$ + Zenerova dioda + $R_{CL}$ 1k | pohltí rušivý proud |

> [!important] Proč ne diody přímo na VCC
>
> Velký vstupní proud by **zvedl VCC** celé desky (stabilizátor proud odebírat neumí) a zničil ostatní obvody. Pomocný uzel $V_{CL}$ proud pohltí sám.

- Pozor na **svod transilu** ve spojení s velkým pull-up odporem: posune úroveň.
- Nespoléhej na interní pull-up/down procesoru (velký rozptyl, po resetu vypnutý).

## Univerzální vstup TTL až 24 V, DC–1 MHz (09/6)

Dělicí odpor 10 kΩ, omezení **sériovou kombinací 1N4148** a komparátor s hysterezí.
- Proč ne Zenerka: má ≈ **500 pF** a zabila by 1 MHz. Čtyři 1N4148 v sérii mají jen ≈ 1 pF.
- Práh dělič 15k/10k z 3,3 V = **1,32 V**, hystereze vazbou 100k/1M.

## Analogový vstup a výstup (09/7)

Vstup: 1 nF → ferit → R → BAT54S na napájení → RC → sledovač. Výstup: OZ přes ≈ 100 Ω (stabilita s kapacitou kabelu, omezení proudu) + ochrana.

## Optron (09/8–9)

![Vhodné a nevhodné zapojení optronu](magistr/B2M34ZETA/img/optron.png)

*Překresleno podle: [Přednáška 9, s. 8](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=8)*

- **Vhodně:** emitor na GND, výstup z **kolektoru** s $R_C$. Rušení přes vazební kapacitu odteče do GND.
- **Nevhodně:** výstup z emitoru, rušení jde rovnou do procesoru.
- Sériové diody na vstupu zvýší prahové napětí (odolnost proti zbytkovému napětí).
- **$C_Y$ (4,7 nF Y1)** přes bariéru do PE a zemní prstenec odvedou rušení mimo elektroniku.

| Oddělení | Rychlost | Poznámka |
|---|---|---|
| Optron | desítky kHz až MHz | levný, stárne, potřebuje proud LED |
| Digitální izolátor (**ADuM**, magnetický) | desítky Mb/s | málo spotřeby, potřebuje napájení obou stran |
| ADuM5000 | – | přenese i **napájení** přes bariéru |

(Rychlosti a stárnutí: mimo podklady, řádové hodnoty.)

## Výstupy (09/12–14)

![Low-side, high-side a push-pull](magistr/B2M34ZETA/img/vystupy.png)

*Překresleno podle: [Přednáška 9, s. 12](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P09-vstupy-vystupy.pdf&page=12)*

| | Low-side (LSS) | High-side (HSS) | Push-pull |
|---|---|---|---|
| Tranzistor | otevřený kolektor / **drain** | otevřený emitor / source | oba |
| Proud | **sink** (stahuje) | **source** (dodává) | oba směry |
| Zátěž mezi | +PWR a výstup | výstup a GND | cokoli |
| Porucha: zkrat vodiče na kostru | zátěž trvale zapnutá | zátěž vypnutá, spínač ve zkratu | ochrana proudu |
| Typické užití | relé, LED | automobil, průmysl 24 V | rychlé signály, univerzální PLC výstup |

Ochrany výstupu: **proudová, přepěťová (indukční zátěž: nulová dioda nebo TVS), ESD, teplotní**. Příklady: iC-DXC3 (volitelný režim), BTS550 (HSS do 34 V, 3,6 mΩ, měření proudu). Řádek o zkratu na kostru a teplotní ochrana jsou doplněk AI.

## Typické chyby

- Ochrana umístěná až u procesoru: výboj mezitím projde přes desku.
- Chybí nulová dioda u relé.
- Izolovaná strana má společnou GND s druhou stranou přes stínění kabelu.

## Cvičné otázky (AI)

1. **Proč clamp uzel místo VCC?** Aby proud poruchy nezvedl napájení.
2. **Kam TVS?** Hned ke konektoru, krátce na GND.
3. **Správné zapojení optronu?** Emitor na GND, signál z kolektoru.
4. **Co je sink?** Výstup proud stahuje k zemi (OC/OD, low-side).
5. **Proč ne Zenerova dioda pro 1 MHz vstup?** Kapacita ≈ 500 pF s 10 kΩ dá $f_c$ ≈ 32 kHz.
6. **Co dělá $C_Y$ přes bariéru?** Vrátí souhlasné rušení nejkratší cestou do PE.
7. **Čím chránit výstup do relé?** Nulová dioda, proudové omezení, ESD ochrana.
