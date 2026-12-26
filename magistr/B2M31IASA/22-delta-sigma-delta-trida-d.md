# 22 Modulátory delta a sigma-delta, třída D

*Zdroj:* [`Sigma-Delta_1.pdf`](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948) (rukopis, 6 s.), [`Sigma-Delta_Dolivka.pdf`](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948) (7 s.), [`Sigma-Delta_SP_Kafka.pdf`](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948) (10 s.), [`31OTE_-_Sigma_Delta_ADC3u2.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1) (8 s.), [`ADC_DAC_souhrnna2026_v01.pdf`](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=19) (s. [19–20](https://moodle.fel.cvut.cz/pluginfile.php/619180/mod_resource/content/1/ADC_DAC_souhrnna2026_v01.pdf#page=19)). Třída D v podkladech není, je označená níže.

Mezi 41 otázkami ke 2. části toto téma **samostatně není** (jen zmínka u převzorkování).

## Delta modulace

![Delta modulátor](magistr/B2M31IASA/img/delta_mod.svg)

*Podle: Sigma-Delta_1.pdf, s. 1–2, a Sigma-Delta_Dolivka.pdf, s. 2, obr. 3 (jen Moodle)*

Porovnává se vstup s **integrovaným** výstupem, posílá se jen znaménko **změny**. Odhad roste nebo klesá o krok $\Delta$ za periodu $T_s$.

- **Přetížení strmostí** (slope overload): odhad nestíhá. Podmínka pro sinus: $\boxed{2\pi fA\le\Delta/T_s = \Delta f_s}$
- **Granulační šum:** při stálém vstupu výstup přeskakuje o $\pm\Delta$.
- Velký $\Delta$ → granulace, malý $\Delta$ → přetížení. Řešením je adaptivní krok.
- Maximální amplituda klesá s kmitočtem, přijímač potřebuje integrátor a chyby přenosu se sčítají.

**Pohled přes střídu** (rukopis): výstup je impulsní modulace **derivace** vstupu, $\dfrac{dx}{dt} = aA\dfrac{T_1-T_2}{T_1+T_2}$. Při stálém vstupu je střída 1:1, informace o absolutní hodnotě chybí. Proto se před delta modulátor přidá integrátor, oba integrátory se sloučí do jednoho a vznikne **sigma-delta**.

**Příklad:** $f_s$ = 1 MHz, $\Delta$ = 10 mV: pro 1 kHz je $A_{max} = \frac{0{,}01\cdot10^6}{2\pi\cdot10^3} = 1{,}59$ V.

## Sigma-delta modulace

![Sigma-delta modulátor 1. řádu](magistr/B2M31IASA/img/sd_mod.svg)

*Podle: [31OTE_-_Sigma_Delta_ADC3u2.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3); Sigma-Delta_Dolivka.pdf, s. 3, obr. 5 (jen Moodle)*

Integrátor se přesune **před** komparátor (do přímé větve). Průměr výstupního jednobitového toku odpovídá přímo vstupu, přijímač potřebuje jen dolní propust.

### Odvození tvarování šumu

Kvantizátor nahradíme součtem s chybou $E(z)$, integrátor $H(z) = \dfrac{z^{-1}}{1-z^{-1}}$:

1. $Y = H(X-Y)+E$
2. $Y(1+H) = HX+E$
3. $$Y = \underbrace{\frac{H}{1+H}}_{STF}X+\underbrace{\frac{1}{1+H}}_{NTF}E = \boxed{z^{-1}X+(1-z^{-1})E}$$

*Vlastní odvození z: [31OTE_-_Sigma_Delta_ADC3u2.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3)*

Signál projde jen se zpožděním, šum se **derivuje** (horní propust).

4. Pro $z = e^{j2\pi f/f_s}$: $|NTF| = |1-e^{-j2\pi f/f_s}| = 2\left|\sin\frac{\pi f}{f_s}\right|$

![Tvarování šumu](magistr/B2M31IASA/img/sd_tvarovani.png)

*Vlastní graf podle: [31OTE_-_Sigma_Delta_ADC3u2.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3)*

Celkový šum se zvětší, ale přesune se nad užitečné pásmo, kde ho odstraní číslicový decimační filtr.

### Dosažitelný SNR

Pro řád $L$, $N$bitový kvantizátor a $OSR = \frac{f_s}{2f_B}$:

$$
SNR = 6{,}02N+1{,}76-10\log\frac{\pi^{2L}}{2L+1}+(2L+1)\,10\log OSR
$$

*Zdroj: Sigma-Delta_Dolivka.pdf, s. 3, vztah (3) pro jednobitový kvantizátor (tam bez členu $6{,}02N$), a Sigma-Delta_1.pdf, s. 4–5 (jen Moodle); člen $6{,}02N+1{,}76$: [31OTE_-_Sigma_Delta_ADC3u2.pdf, s. 2](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2)*

| Řád | Zisk na zdvojnásobení OSR | SNR pro N = 1, OSR = 64 |
|---|---|---|
| 0 (jen převzorkování) | 3 dB = 0,5 b | 25,8 dB |
| 1 | 9 dB = 1,5 b | 56,8 dB |
| 2 | 15 dB = 2,5 b | 85,2 dB |
| 3 | 21 dB = 3,5 b | 112,8 dB (teoreticky) |

Rukopis uvádí pro $M = f_s/f_N$ = OSR: 1. řád $9\log_2M-5{,}2$ dB, 2. řád $15\log_2M-13$ dB. Je to **zisk** oproti vztahu $6{,}02N+1{,}76$ a s tabulkou souhlasí (OSR = 64: $54-5{,}2+7{,}8 = 56{,}6$ dB, $90-13+7{,}8 = 84{,}8$ dB).

**Skutečné převodníky** (31OTE): 16–24 bitů, výstup od 1 Sa/s do 0,5 MSa/s, INL 10–50 ppm. Realizace modulátoru většinou technikou SC.

**Příklad výstupu 1. řádu:** $x = 0{,}5$ s úrovněmi ±1 dá posloupnost s poměrem jedniček 75 % (průměr $0{,}75-0{,}25 = 0{,}5$).

| | Delta | Sigma-delta |
|---|---|---|
| co kóduje | změnu signálu | hodnotu signálu |
| integrátor | ve zpětné vazbě | v přímé větvi |
| omezení | strmost ($fA$) | amplituda (do asi 0,5–0,8 rozsahu) |
| přijímač | integrátor + DP | jen DP |
| šum | bílý | tvarovaný |

> [!important] Chytáky
>
> - Jednobitový DAC má jen dvě úrovně, leží na přímce, je tedy **principiálně lineární**. To je hlavní důvod, proč se používá.
> - Řád > 2 může být nestabilní (přetížení integrátorů), proto kaskády MASH nebo omezený NTF.
> - Stálý vstup 1. řádu způsobí periodické tóny (idle tones), potlačí se ditherem.
> - Nehodí se pro multiplex: po přepnutí kanálu se musí ustálit filtr.

## Zesilovač třídy D

> [!warning] Mimo podklady
>
> Přednáška k třídě D lokálně není, tato část vychází z obecných znalostí.

![Zesilovač třídy D](magistr/B2M31IASA/img/trida_d.svg)

*Mimo přednášky (obecné znalosti)*

1. Porovnáním vstupu s pilou vznikne **PWM** se střídou $D = \frac12\left(1+\frac{u_{in}}{U_{pila}}\right)$.
2. Půlmůstek spíná výstup mezi 0 a $U_{DD}$, střední hodnota je $D\,U_{DD}$, lineární se vstupem.
3. Filtr LC odstraní spínací kmitočet.

**Účinnost:** tranzistor je buď sepnutý (malé $U$), nebo rozepnutý (nulový $I$). Ideálně 100 %, prakticky 85–95 %. Ztráty: vedením $I^2R_{on}$, tedy $\eta\approx\frac{R_L}{R_L+R_{on}}$ (8 Ω a 0,4 Ω → 95 %), a spínací $\propto fC U^2$. Třída B má teoreticky nejvýš 78,5 %, třída A 50 % (s transformátorem).

**Příklad filtru:** L = 22 µH, C = 0,47 µF → $f_{LC} = 49{,}5$ kHz; spínací 400 kHz je 8× výš, útlum 2. řádu asi 36 dB. Zvlnění proudu při $D = 0{,}5$, 24 V: $\Delta I = \frac{U_{DD}D(1-D)}{Lf} = 0{,}68$ A.

- **Mrtvá doba** (dead time) brání současnému sepnutí obou tranzistorů, ale způsobuje zkreslení.
- Zpětná vazba potlačí zkreslení i vliv napájení. Bez ní se rušení z napájení přenáší na výstup přímo.
- Místo PWM lze použít ΣΔ modulaci (rozprostřené spektrum, menší EMI).
