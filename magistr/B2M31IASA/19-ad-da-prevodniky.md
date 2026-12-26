# 19 Převodníky D/A a A/D

*Zdroj:* [`ADC_DAC_souhrnna2026_v01.pdf`](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf) (37 snímků), [`IAS_DACz2017.pdf`](https://moodle.fel.cvut.cz/mod/resource/view.php?id=404945) (14 snímků), [`IAS-SIcells.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=17) (s. [17–25](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=17)), [`ADCvPNGv5_school.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=1) (43 s.), [`ADCextraction_present_cz_rev2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=1) (24 s.), [`31OTE_-_Sigma_Delta_ADC3u2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2) (s. [2](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), SNR a ENOB). Odvození SNR a jitter jsou doplněné (označeno). Zkouškové odpovědi: [otázky 35–41](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

## Kvantování a dynamické parametry

![Kvantování a kvantizační chyba](magistr/B2M31IASA/img/kvantizace.png)

*Vlastní graf; převodník jako kvantizér: [ADCvPNGv5_school.pdf, s. 30](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=30)*

$1\ \text{LSB} = q = U_{FSR}/2^n$. Kvantizační chyba leží v intervalu $\pm q/2$ a předpokládá se rovnoměrně rozložená:

$$
e_{ef}^2 = \frac1q\int_{-q/2}^{q/2}e^2\,de = \frac{q^2}{12}\quad\Rightarrow\quad\boxed{e_{ef} = \frac{q}{\sqrt{12}}}
$$

> [!warning] Zčásti mimo podklady
>
> Vztahy pro SNR a ENOB v podkladech jsou, odvození a jitter jsou doplněné.
>
> **SNR ideálního převodníku** pro sinus přes celý rozsah: $U_{ef} = \dfrac{2^nq/2}{\sqrt2}$,
>
> $$SNR = 20\log\frac{2^nq/(2\sqrt2)}{q/\sqrt{12}} = 20\log\left(2^n\sqrt{1{,}5}\right) = \boxed{6{,}02\,n+1{,}76\ \text{dB}}$$
>
> *Zdroj: [31OTE_-_Sigma_Delta_ADC3u2.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2); odvození vlastní*
>
> **Efektivní počet bitů:** $ENOB = \dfrac{SINAD-1{,}76}{6{,}02}$. Např. SINAD 68 dB → 11,0 bitu.
>
> **Převzorkování** (OSR = $f_s/2f_B$): zisk $10\log OSR$, tedy +0,5 bitu na zdvojnásobení $f_s$.
>
> **Jitter:** chyba $\Delta u = 2\pi fU_m\,\Delta t$ → $SNR_j = -20\log(2\pi f_{in}t_j)$. Pro 10 MHz a 1 ps je 84 dB (asi 13,7 bitu), bez ohledu na počet bitů.

| n | 8 | 10 | 12 | 16 |
|---|---|---|---|---|
| SNR [dB] | 49,9 | 62,0 | 74,0 | 98,1 |

## Vzorkovač (S&H)

![Vzorkovač s pamětí](magistr/B2M31IASA/img/sh_obvod.svg)

*Vlastní schéma; vzorkovač v řetězci: [ADCvPNGv5_school.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=2)*

Problémy (s. 27): aliasing (nutný filtr, $f_s>2f_{max}$), šum kT/C, jitter, konečná doba ustálení, injekce náboje a průnik hodin spínače (kapitola 24), pokles napětí při držení.

## Statické parametry DAC

| Parametr | Definice |
|---|---|
| FSR | $U_{max}-U_{min}$ |
| zisk (gain) | sklon proložené přímky [V/kód] |
| chyba zisku | $\Delta G = \left(\frac{G_{\text{skut}}}{G_{id}}-1\right)100\ \%$ |
| offset | odchylka přímky od ideálu v kódu odpovídajícím 0 V |
| **DNL** | $DNL(i) = \dfrac{S(i+1)-S(i)-U_{LSB}}{U_{LSB}}$ |
| **INL** | $INL(i) = \dfrac{S(i)-S_{ref}(i)}{U_{LSB}}$ |
| absolutní chyba | $\dfrac{S(i)-S_{id}(i)}{U_{LSB}}$ |
| monotónnost | $S(i+1)-S(i)>0$ pro všechna $i$ |

$U_{LSB}$ je u DNL a INL **skutečný** zisk proložené přímky. Vztah: $INL(i) = \sum_{k<i}DNL(k)+C$, kde $C = 0$ pro přímku koncovými body.

Referenční přímka:

- **koncové body** (end-line): spojnice první a poslední úrovně,
- **best-fit** (nejmenší čtverce): s $K_1 = \sum i$, $K_2 = \sum S$, $K_3 = \sum i^2$, $K_4 = \sum iS$

$$
gain = \frac{NK_4-K_1K_2}{NK_3-K_1^2},\qquad offset = \frac{K_2}{N}-gain\frac{K_1}{N}
$$

*Zdroj: IAS_DACz2017.pdf, s. 7 (jen Moodle)*

> [!important] Chytáky
>
> - $DNL<-1$ LSB = **nemonotónní** DAC, $DNL = -1$ = chybějící kód u ADC.
> - $|DNL|<1$ LSB zaručuje monotónnost, stejně tak $|INL|\le0{,}5$ LSB. Opačně to neplatí (viz příklad níže: INL 0,75 LSB, a přesto monotónní).
> - Offset a zisk se dají zkalibrovat, INL jednoduše ne.

### Řešený příklad (zadání ze snímku 14)

> Zadání je z podkladů, řešení je vlastní, přepočtené skriptem.

4bitový DAC, kódy −8 až 7 ($i = 0\ldots15$, $i = 8$ odpovídá 0 V), ideální zisk 100 mV/bit. Úrovně [mV]: −780, −705, −530, −455, −400, −325, −150, −75, 120, 195, 370, 445, 500, 575, 750, 825.

**Koncové body:** $gain = \frac{825-(-780)}{15} = 107$ mV/bit. Chyba zisku $\frac{107}{100}-1 = +7$ %. Pro $i = 8$: $-780+8\cdot107 = 76$ mV → offset 76 mV.

**Best-fit:** $K_1 = 120$, $K_2 = 360$, $K_3 = 1240$, $K_4 = 39\,880$, $N = 16$

$$
gain = \frac{16\cdot39880-120\cdot360}{16\cdot1240-120^2} = \frac{594\,880}{5440} = 109{,}35\ \text{mV/bit}
$$

$$
offset = 22{,}5-109{,}35\cdot7{,}5 = -797{,}65\ \text{mV},\quad \text{DAC offset} = 8\,gain+offset = 77{,}2\ \text{mV}
$$

*Vlastní výpočet; vztahy IAS_DACz2017.pdf, s. 7–8 (jen Moodle)*

Chyba zisku +9,35 %, chyba offsetu +77,2 mV.

**DNL a INL (koncové body, $U_{LSB}$ = 107 mV):** např. první krok je 75 mV, $DNL(0) = \frac{75-107}{107} = -0{,}299$; druhý 175 mV, $DNL(1) = +0{,}636$.

| kód | −8 | −7 | −6 | −5 | −4 | −3 | −2 | −1 |
|---|---|---|---|---|---|---|---|---|
| S [mV] | −780 | −705 | −530 | −455 | −400 | −325 | −150 | −75 |
| DNL [LSB] | −0,30 | 0,64 | −0,30 | −0,49 | −0,30 | 0,64 | −0,30 | **0,82** |
| INL [LSB] | 0 | −0,30 | 0,34 | 0,04 | −0,45 | **−0,75** | −0,11 | −0,41 |

| kód | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| S [mV] | 120 | 195 | 370 | 445 | 500 | 575 | 750 | 825 |
| DNL [LSB] | −0,30 | 0,64 | −0,30 | −0,49 | −0,30 | 0,64 | −0,30 | – |
| INL [LSB] | 0,41 | 0,11 | **0,75** | 0,45 | −0,04 | −0,34 | 0,30 | 0 |

Výsledek: $DNL_{max} = 0{,}82$ LSB, $INL_{max} = \pm0{,}75$ LSB, **monotónní** (všechny kroky kladné). S přímkou best-fit: $DNL_{max} = 0{,}78$, $INL_{max} = \pm0{,}68$ LSB.

![Charakteristika, DNL a INL příkladu](magistr/B2M31IASA/img/dac_inl_dnl.png)

*Vlastní výpočet, zadání IAS_DACz2017.pdf, s. 14 (jen Moodle); definice INL a DNL: [ADCvPNGv5_school.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4)*

Vzor DNL se opakuje: kroky 75 mV odpovídají změně bitu $b_0$, takže bity mají chybné váhy ($b_0$ = 75 mV, $b_1$ = 250 mV, $b_2$ = 380 mV, znaménkový = 900 mV). Je to typické pro binárně váhovaný DAC.

## Statické parametry ADC a testování

U A/D se neměří úrovně, ale **kódové hrany** $U(c)$: napětí, při kterém jsou kódy $c-1$ a $c$ stejně pravděpodobné.

![INL a DNL převodníku A/D](magistr/B2M31IASA/img/adc_inl.svg)

*Překresleno podle: [ADCvPNGv5_school.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4); [ADCextraction_present_cz_rev2.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=6)*

$$
DNL(c) = \frac{U(c+1)-U(c)}{U_{LSB}}-1,\qquad INL(c) = \frac{U(c)-U_{id}(c)}{U_{LSB}}
$$

*Zdroj: [ADCvPNGv5_school.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4)*

$DNL = -1$ znamená chybějící kód. (Snímky `ADCvPNGv5` s. 4 značí DNL o jeden kód posunutě.)

**Servosmyčka** (uzavřená smyčka, IEEE 1241): integrátor–ADC–číslicový komparátor–1b DAC. Smyčka se ustálí na hledané hraně a voltmetr změří její napětí. Přesná, statické chyby, vhodná i pro simulace.

![Servosmyčka](magistr/B2M31IASA/img/adc_servo.svg)

*Překresleno podle: [ADCextraction_present_cz_rev2.pdf, s. 10](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=10)*

**Histogram** (otevřená smyčka): známý signál, četnost kódů, $DNL(c) = \frac{h(c)}{h_{ref}(c)}-1$, INL je součet DNL. Rychlá ve výrobě, zachytí i dynamické chyby, potřebuje mnoho vzorků.

![Histogramová metoda](magistr/B2M31IASA/img/adc_histogram.svg)

*Překresleno podle: [ADCextraction_present_cz_rev2.pdf, s. 8](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCextraction_present_cz_rev2.pdf&page=8)*

## Architektury D/A

### Žebřík R–2R

![DAC R–2R](magistr/B2M31IASA/img/dac_r2r.svg)

*Překresleno podle: [ADCvPNGv5_school.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11) (OZ doplněn)*

- Stačí dvě hodnoty odporů. Vpravo od každého uzlu je vidět $2R$, takže se proud v každém uzlu dělí na polovinu: $I_{n-1} = \frac{U_{ref}}{2R}$, $I_{n-2} = \frac{U_{ref}}{4R}$, …
- Přepínače přepínají proud mezi zemí a virtuální zemí, takže referenční zdroj má stálou zátěž $R$.
- S $R_F = R$: $U_o = -U_{ref}\dfrac{D}{2^n}$. Příklad: 4 bity, kód 1010, 5 V → −3,125 V.
- **Napěťový mód:** prohodí se vstup a výstup, $U_o = U_{ref}\frac{D}{2^n}$, $R_{out} = R$.

![R–2R v napěťovém módu](magistr/B2M31IASA/img/dac_r2r_u.svg)

*Podle: ADC_DAC_souhrnna2026_v01.pdf, s. 14 (jen Moodle)*

- Kritický je přechod 0111→1000 (největší chyba vah, možná nemonotónnost, zákmit).

### Žebřík W–2W

![Žebřík W–2W](magistr/B2M31IASA/img/dac_w2w.svg)

*Překresleno podle: [ADCvPNGv5_school.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=11)*

Odpory nahradí tranzistory ($2W/L$ místo $R$, $W/L$ místo $2R$). Jen tranzistory a možnost trimování, ale větší spotřeba.

### Kapacitní DAC (přerozdělení náboje)

![Kapacitní DAC](magistr/B2M31IASA/img/dac_sc.svg)

*Překresleno podle: [ADCvPNGv5_school.pdf, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=13)*

Po vynulování se spodní elektrody s $b_i = 1$ připojí na $U_{ref}$, náboj horního uzlu se zachová: $U_o = U_{ref}\frac{D}{2^n}$. Téměř nulový statický příkon, slouží i jako vzorkovač v SAR.

### Rezistorový řetězec (string)

- $2^n$ stejných odporů, spínač vybere odbočku. **Principiálně monotónní**, malé DNL.
- Výstupní odpor závisí na kódu: $R_{out} = R_{tot}\,x(1-x)$, maximum $R_{tot}/4$ uprostřed → nutný oddělovací sledovač, zkresluje.

### Další

- **Proudové spínané zdroje (current steering):** nejrychlejší; pro monotónnost se horní bity segmentují (teploměrový kód).

## Architektury A/D

| Typ | Převod | Rozlišení | Rychlost | Hlavní omezení |
|---|---|---|---|---|
| paralelní (flash) | 1 takt | 6–8 b | GS/s | $2^n-1$ komparátorů, offset, vstupní kapacita |
| zřetězený (pipeline) | 1 vzorek/takt, zpoždění $n$ taktů | 8–16 b | 10–500 MS/s | přesnost zesilovače ×2 |
| postupná aproximace (SAR) | $n$ taktů | 8–18 b | do jednotek až desítek MS/s | přesnost DAC |
| cyklický (algoritmický) | $n$ taktů, malá plocha | 8–12 b | nižší | přesnost ×2 |
| integrační (dual slope) | až $2^{n+1}$ taktů | 12–20 b | desítky S/s | pomalý |
| sigma-delta | převzorkování | 16–24 b | do MS/s | zpoždění filtru (kap. 22) |

### Paralelní

![Paralelní převodník](magistr/B2M31IASA/img/adc_flash.svg)

*Podle: ADC_DAC_souhrnna2026_v01.pdf, s. 29 (jen Moodle)*

$2^n$ odporů, $2^n-1$ komparátorů (8 bitů → 255). Výstup je teploměrový kód. Offset komparátoru musí být pod 0,5 LSB.

### Postupná aproximace

![Převodník SAR](magistr/B2M31IASA/img/adc_sar.svg)

*Překresleno podle: [ADCvPNGv5_school.pdf, s. 10](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=10)*

Od nejvyššího bitu: nastav bit 1, porovnej $U_{in}$ s $U_{DAC}$; je-li $U_{in}<U_{DAC}$, bit vynuluj. **Příklad:** 4 bity, $U_{ref} = 5$ V, $U_{in} = 2{,}7$ V: 2,5 V ✓ → 1; 3,75 ✗ → 0; 3,125 ✗ → 0; 2,8125 ✗ → 0. Kód **1000** = 2,5 V.

**S kapacitním DAC** (`ADCvPNGv5` s. 14–19): $U_{in} = 0{,}29\,U_{ref}$, zbytky na horním uzlu 0,21; −0,04; 0,085; 0,0225; −0,009; 0,007; −0,001 → kód 0100101. (Na s. 15 je místo 0,21 omylem 0,31.)

### Integrační s dvojí integrací

![Převodník s dvojí integrací](magistr/B2M31IASA/img/adc_dual.svg)

*Podle: ADC_DAC_souhrnna2026_v01.pdf, s. 31 (jen Moodle)*

1. Pevná doba $T_1$: integruje se $U_{in}$, $U_C = \frac{U_{in}T_1}{RC}$.
2. Integruje se $-U_{ref}$ zpět do nuly za dobu $T_2$: $\frac{U_{ref}T_2}{RC} = \frac{U_{in}T_1}{RC}$

$$
\boxed{T_2 = T_1\frac{U_{in}}{U_{ref}}}
$$

*Vlastní odvození pro zapojení z ADC_DAC_souhrnna2026_v01.pdf, s. 31 (jen Moodle)*

$R$, $C$ ani kmitočet hodin (je-li během převodu stálý) se neuplatní. $T_1$ = celistvý násobek 20 ms potlačí rušení 50 Hz.

### Zřetězený a cyklický

![Stupeň zřetězeného převodníku](magistr/B2M31IASA/img/adc_pipeline.svg)

*Podle: ADC_DAC_souhrnna2026_v01.pdf, s. 36 (jen Moodle); algoritmus [ADCvPNGv5_school.pdf, s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=21); [ADCvPNGv5_school.pdf, s. 22](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=22)*

V každém stupni: je-li $U_x\ge U_{ref}/2$, bit $b = 1$, jinak 0; zbytek $\boxed{U_{x+1} = 2U_x-b\,U_{ref}}$.

**Příklad** (2,7 V, $U_{ref}$ = 5 V): b = 1, zbytek 0,4 V; b = 0, 0,8 V; b = 0, 1,6 V; b = 0 → **1000**.

- **Pipeline:** stupně pracují současně, každý na jiném vzorku → velká propustnost, ale zpoždění (latence) $n$ taktů.
- **Cyklický:** jeden stupeň se použije $n$krát → malá plocha.
- Zesílení ×2 musí být přesné na zbývající počet bitů.
- **Redundance (1,5 b, RSD):** dva prahy $\pm U_{ref}/4$, tedy tři číslice $D\in\{-1,0,1\}$, zbytek $U_{x+1} = 2U_x-D\,U_{ref}$. Chybu komparátoru do $\pm U_{ref}/4$ opraví číslicová logika. Příklad $U_{in} = 0{,}29\,U_{ref}$: zbytky −0,42; 0,16; 0,32; −0,36; 0,28; −0,44; 0,12.

**Příklad cyklického převodníku v SI technice** ([`IAS-SIcells.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=24), s. [24](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=24)): $i_{in}$ = 100 µA, $i_{ref}$ = 127,66 µA → kód 11001000 (200 z 256), zpětně $\frac{200}{256}127{,}66 = 99{,}7$ µA ✓.

> [!important] Rychlá volba
>
> Nejrychlejší: flash. Nejpřesnější pomalý: dual slope a ΣΔ. Nejúspornější střední třída: SAR. Rychlý s vyšším rozlišením: pipeline.
