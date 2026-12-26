# 10 Napájení

> [!important] Co musíš umět
>
> **Buck, boost, buck-boost, flyback, push-pull, LDO**: vzorec, výhody, kdy použít. Nakreslit **proudové smyčky** bucku a boostu a pravidla layoutu. **Sekvence napájení**, **PoE**, kondenzátory **X a Y**. Nejrozsáhlejší blok spolu s high speed.

> **⚡ Rychlá odpověď**
>
> | Topologie | $U_2$ | Kdy |
> |---|---|---|
> | Buck | $D\,U_1$ | $U_2<U_1$ |
> | Boost | $U_1/(1-D)$ | $U_2>U_1$; vypnutý neodpojí výstup |
> | Buck-boost | nahoru i dolů | Li-Ion → 3,3 V |
> | Flyback | $\frac{D}{n(1-D)}U_1$ | izolovaný, do ≈ 200 W |
> | Push-pull | podle převodu trafa | malé izolované napájení |
> | LDO | $U_2<U_1$, $\eta\approx U_2/U_1$ | malý rozdíl napětí a proud, nízký šum |
>
> - **Kritická smyčka:** buck C1–spínač–D1, boost spínač–D1–C2 (mimo podklady). 1 cm spoje ≈ 10 nH ≈ 1 V při 100 A/µs.
> - **Layout:** malé smyčky, krátká společná GND, malý uzel SW, FB z výstupního kondenzátoru, pod cívkou nic.
> - **Sekvence:** sekvencer nebo PMIC, vypínat opačně. RC v EN je špatně, neřeší vypnutí.
> - **PoE:** detekce **25,5 kΩ** → klasifikace → zapnutí, provoz 44–57 V, 15,4 W (PoE+ 30 W).
> - **X** = L–N, rozdílové rušení, při průrazu vypadne pojistka. **Y** = k PE, souhlasné rušení, průraz ohrozí člověka.

Zdroj: [10_ZET_PWR.pdf, slidy 3–69](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=3); `Power_Seminar_2015EN.pdf` (dále „PS“ + číslo strany PDF).

## 1. Topologie

![Buck a boost se smyčkami proudu](magistr/B2M34ZETA/img/menice.png)

*Překresleno podle: [Přednáška 10, s. 13](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13) (buck); [Přednáška 10, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7) (boost)*

| Topologie | $U_2$ (ideální) | Oddělení | Kdy | Účinnost v podkladech |
|---|---|---|---|---|
| **LDO / lineární** | $U_2<U_1$, $\eta\approx U_2/U_1$ | ne | malý rozdíl napětí, malý proud, nízký šum | – |
| **Step-down (buck)** | $D\,U_1$ | ne | $U_2<U_1$ | 85–95 % (10/22–26) |
| **Step-up (boost)** | $U_1/(1-D)$ | ne | $U_2>U_1$ | 85–92 % (10/10, 24) |
| **Buck-boost** | nahoru i dolů | ne | Li-Ion 3,0–4,2 V → 3,3 V | – |
| **Flyback** | $\frac{D}{n(1-D)}U_1$ | **ano** | síť, víc výstupů, do ≈ 200 W | – |
| **Push-pull** (SN6505) | podle převodu trafa | **ano** | malé izolované napájení | ≈ 80 % (10/35) |

*Zdroj vztahů: flyback [Přednáška 10, s. 31](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=31); buck a boost Power seminář Würth 2015, s. 74 a 76 (PDF, není na wiki); LDO vlastní odvození*

**Synchronní** měnič má místo diody tranzistor, ubude ztráta $U_F I$. V měření: s diodou 90–92 %, synchronní 94–95 % (10/24–26).

**Boost vypnutím neodpojí výstup** (proud teče L1 → D1), proto potřebuje sériový spínač, např. SIP32510 (10/9).

**Flyback** je izolovaný buck-boost: energie se v první fázi uloží do **magnetizační indukčnosti**, ve druhé se předá na výstup. Minus: větší trafo, zvlnění, EMI (10/27–31).

## 2. LDO × spínaný (10/47–50)

Příklad z přednášky: z ≈ 24 V na 9 V, 100 mA: lineární ztratí **1,5 W**, spínaný ≈ **0,3 W**. Lineární pak kvůli chlazení zabere větší plochu.

$$P_{LDO}=(U_1-U_2)I\qquad P_{SMPS}=P_{out}\left(\frac1\eta-1\right)$$

*Vlastní odvození z příkladu [Přednáška 10, s. 49](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=49); účinnost měřená [Přednáška 10, s. 25](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=25)*

Správně navržený step-down ruší málo, problém dělá špatný layout.

## 3. Pravidla DPS pro měniče (10/7–8, 13–14)

- Uzel SW: **dU/dt ≈ 1000 V/µs**. Smyčky: **dI/dt ≈ 100 A/µs**. Spoj má ≈ 10 nH/cm, takže **1 cm ≈ 1 V** špičky.
- **Co nejmenší smyčky a krátká společná GND** mezi C1, D1 (nebo U1) a C2.
- Žádný citlivý spoj (hlavně FB) u SW a cívky.
- **FB** ber **z výstupního kondenzátoru** směrem k zátěži, ne od cívky.
- Pod cívkou nic nevést, GND vrstva hned pod výkonovou, prokovy zdvojit (PS 61–64).
- Měnič „kope zpátky“ do vstupu: **ferit + kondenzátor** na vstupu.

> [!warning] Mimo podklady: která smyčka je nejhorší
>
> Slidy vypisují smyčky s cívkou (C1-L1-C2 a D1-L1-C2). Proud cívkou je ale spojitý, skokově se mění proud ve smyčce **bez cívky**: u bucku **C1–spínač–D1**, u boostu **spínač–D1–C2**. Tu udělej nejmenší.

## 4. Dimenzování

$$\text{buck: } D=\frac{U_2}{U_1},\quad L=\frac{(U_1-U_2)D}{f\,\Delta I},\quad I_{L,max}=I_2+\frac{\Delta I}{2}$$

*Mimo přednášky: Power seminář Würth 2015, s. 74 a 80 (PDF, není na wiki); zapojení [Přednáška 10, s. 13](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=13)*

$$\text{boost: } D=1-\frac{U_1}{U_2},\quad I_L=\frac{I_2}{1-D},\quad L=\frac{U_1D}{f\,\Delta I}$$

*Mimo přednášky: Power seminář Würth 2015, s. 76 (PDF, není na wiki), vztah pro L upraven; zapojení [Přednáška 10, s. 7](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=7)*

Zvlnění $\Delta I=r\,I$, volí se $r$ = 0,2–0,5 (PS 74). Saturační proud cívky musí být větší než $I_{L,max}$ i při náběhu. Pokles L o 10 % je hranice saturace podle Würthu (PS 81).

**Napětí z děliče:** $U_2=U_{REF}\left(1+\frac{R_1}{R_2}\right)$. TPS54540 ($U_{REF}$ 0,8 V) s 16k/5k1 → **3,31 V** (10/20).

*Vlastní odvození z zapojení děliče [Přednáška 10, s. 20](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=20)*

## 5. Zapínání, spínače a sekvence (10/39–46)

![Sekvence napájení](magistr/B2M34ZETA/img/sekvence.png)

*Vlastní schéma; zapínací sekvence [Přednáška 10, s. 41](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=41), řízené vypínání [Přednáška 10, s. 46](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=46)*

| Řešení | Hodnocení |
|---|---|
| RC článek do EN | **špatně**: neřeší vypínání, u měkkého zdroje se pořadí změní |
| PG prvního → EN druhého | lepší, ale PG u měkkého zdroje kmitá |
| **Sekvencer** (ADM1086), dohled nad vstupem, µP, integrovaný **PMIC** | správně: řídí zapnutí i **vypnutí** |

K tomu UVLO (nezapnout, dokud není vstup dost vysoko) a dostatek kapacity na vstupu. Spínače s **řízenou strmostí** (SIP32510, SiP32429) omezí náběhový proud.

Náběhový proud (PS 43): 12 V / (0,05 + 0,5) Ω ≈ **22 A** dokáže zničit ferit na vstupu.

## 6. Filtrace a EMC

| Typ rušení | Cesta | Lék |
|---|---|---|
| **Rozdílové** (DM) | tam jedním, zpět druhým vodičem | C mezi vodiče, ferit, LC, kondenzátor X |
| **Souhlasné** (CM) | oběma stejně, zpět zemí | proudově kompenzovaná tlumivka, kondenzátor Y |

Test (PS 31): nasaď na kabel feritovou klapku. Pomohla → rušení je souhlasné.

$$A=20\log\frac{Z_A+Z_F+Z_B}{Z_A+Z_B}\ [\text{dB}]\qquad f_0=\frac{1}{2\pi\sqrt{LC}}\approx\frac{f_{sw}}{10}$$

*Mimo přednášky: Power seminář Würth 2015, s. 35 a 57 (PDF, není na wiki); vstupní filtr [Přednáška 10, s. 38](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=38)*

Příklad PS 38: $Z_A+Z_B$ = 20 Ω, chci 22 dB → ferit ≈ 220 Ω. Topologie: **L patří k nízké impedanci, C k vysoké** (PS 42). V přednášce vstupní filtr snížil rušení o **30 dB** (10/38).

Rychlé IO: přívod přes ferit a **100 nF ke každému napájecímu pinu** (10/51).

## 7. PoE (10/52–64)

| Krok | Napětí |
|---|---|
| Detekce (odpor **25,5 kΩ**) | 2,8–10 V |
| Klasifikace (proud určí třídu) | 15,5–20,5 V |
| Zapnutí | do 42 V |
| Provoz | **44–57 V** |
| Vypnutí | pod 30 V |

| Třída | 0 | 1 | 2 | 3 | 4 (PoE+) |
|---|---|---|---|---|---|
| Výkon zdroje | 15,4 W | 4 W | 7 W | 15,4 W | 30 W |

**PSE** napájí, **PD** odebírá. Napájení jde po volných párech (4,5 + a 7,8 −), nebo po datových přes **středy transformátorů**. Bez detekce se 48 V nepustí, takže běžný přístroj neshoří. Správný název je Power **over** Ethernet (slidy mají „On“).

## 8. Síťový filtr, kondenzátory X a Y (10/65–69)

![Síťový odrušovací filtr](magistr/B2M34ZETA/img/sitovy_filtr.png)

*Překresleno podle: [Přednáška 10, s. 65](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=65); třídy X a Y [Přednáška 10, s. 67](pdfviewer.html?file=magistr/B2M34ZETA/pdf/P10-napajeni.pdf&page=67)*

| | **X** | **Y** |
|---|---|---|
| Zapojení | L–N | L nebo N – **PE** |
| Tlumí | rozdílové rušení | souhlasné rušení |
| Při průrazu | zkrat, vypadne pojistka | **napětí na kostře, úraz** |
| Třídy (impulz) | X1 4 kV, X2 2,5 kV, X3 1,2 kV | Y1 8 kV, Y2 5 kV, Y3 nižší |
| Typická hodnota | 100 nF | jednotky nF (omezuje unikající proud) |

Y smí nahradit X, **opačně ne** (mimo podklady).

## Typické chyby

- Vstupní kondenzátor bucku daleko od spínače.
- FB vedený pod cívkou.
- Cívka vybraná podle $I_{rms}$ bez kontroly saturace.
- Kondenzátor X na místě Y.

## Cvičné otázky (AI)

1. **Napiš $U_2$ bucku a boostu.** $DU_1$; $U_1/(1-D)$.
2. **Proč boost potřebuje odpojovač?** Přes L a D je výstup trvale spojen se vstupem.
3. **Kde vzít FB?** Na výstupním kondenzátoru u zátěže, daleko od SW.
4. **Kolik voltů udělá 1 cm spoje při 100 A/µs?** 10 nH × 100 A/µs = 1 V.
5. **Proč nestačí RC v EN?** Neřídí vypnutí a u měkkého vstupu se pořadí rozhodí.
6. **X × Y?** L–N, bezpečná porucha × k PE, porucha ohrozí člověka.
7. **Jak PoE pozná zařízení?** Naměří 25,5 kΩ při 2,8–10 V, pak klasifikuje.
8. **Kdy LDO?** Malý úbytek a proud, nebo požadavek na nízký šum.
