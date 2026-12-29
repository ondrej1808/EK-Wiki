# 22 Modulátory delta a sigma-delta, třída D

Mezi 41 otázkami ke 2. části toto téma **samostatně není** (jen zmínka u převzorkování) *[vlastní úvaha]*.

## Delta modulace

![Delta modulátor](magistr/B2M31IASA/img/delta_mod.svg)

*Podle: [[58, s. 1–2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948), [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka)*

Porovnává se vstup s **integrovaným** výstupem, posílá se jen znaménko **změny**. Odhad roste nebo klesá o krok $\Delta$ za periodu $T_s$ [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2).

- **Přetížení strmostí** (slope overload): odhad nestíhá. Podmínka pro sinus: $\boxed{2\pi fA\le\Delta/T_s = \Delta f_s}$ *[vlastní výpočet]*, *[mimo podklady předmětu]*
- **Granulační šum:** při stálém vstupu výstup přeskakuje o $\pm\Delta$ [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), *[mimo podklady předmětu]*.
- Velký $\Delta$ → granulace, malý $\Delta$ → přetížení. Řešením je adaptivní krok *[mimo podklady předmětu]*.
- Maximální amplituda klesá s kmitočtem, přijímač potřebuje integrátor a chyby přenosu se sčítají *[mimo podklady předmětu]*.

**Pohled přes střídu:** výstup je impulsní modulace **derivace** vstupu, $\dfrac{dx}{dt} = aA\dfrac{T_1-T_2}{T_1+T_2}$. Při stálém vstupu je střída 1:1, informace o absolutní hodnotě chybí. Proto se před delta modulátor přidá integrátor, oba integrátory se sloučí do jednoho a vznikne **sigma-delta** [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[58, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=3), [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2).

**Příklad:** $f_s$ = 1 MHz, $\Delta$ = 10 mV: pro 1 kHz je $A_{max} = \frac{0{,}01\cdot10^6}{2\pi\cdot10^3} = 1{,}59$ V *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [58] *Modulace Δ a ΣΔ*: [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[58, s. 1–2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948), [[58, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=3)
- [59] DOLÍVKA, L. *Sigma-delta modulátor druhého řádu realizovaný technikou spínaných kapacitorů*: [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Sigma-delta modulace

![Sigma-delta modulátor 1. řádu](magistr/B2M31IASA/img/sd_mod.svg)

*Podle: [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3); [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka)*

Integrátor se přesune **před** komparátor (do přímé větve). Průměr výstupního jednobitového toku odpovídá přímo vstupu, přijímač potřebuje jen dolní propust [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2), [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=3), [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3).

### Odvození tvarování šumu

Kvantizátor nahradíme součtem s chybou $E(z)$, integrátor $H(z) = \dfrac{z^{-1}}{1-z^{-1}}$ [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4), [[58, s. 6]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=6), [[59, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=4):

1. $Y = H(X-Y)+E$ *[vlastní výpočet]*
2. $Y(1+H) = HX+E$ *[vlastní výpočet]*
3. $$Y = \underbrace{\frac{H}{1+H}}_{STF}X+\underbrace{\frac{1}{1+H}}_{NTF}E$$
4. $$\boxed{Y = z^{-1}X+(1-z^{-1})E}$$

*Vlastní odvození z: [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3)*

Signál projde jen se zpožděním, šum se **derivuje** (horní propust) [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4), [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=3).

4. Pro $z = e^{j2\pi f/f_s}$: $|NTF| = |1-e^{-j2\pi f/f_s}| = 2\left|\sin\frac{\pi f}{f_s}\right|$ *[vlastní výpočet]*

![Tvarování šumu](magistr/B2M31IASA/img/sd_tvarovani.png)

*Vlastní graf podle: [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3)*

Celkový šum se zvětší, ale přesune se nad užitečné pásmo, kde ho odstraní číslicový decimační filtr [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3), [[59, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=1).

### Dosažitelný SNR

Pro řád $L$, $N$bitový kvantizátor a $OSR = \frac{f_s}{2f_B}$ [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=3):

$$
\begin{aligned}SNR =\;& 6{,}02N+1{,}76-10\log\frac{\pi^{2L}}{2L+1}\\&+(2L+1)\,10\log OSR\end{aligned}
$$

*Zdroj: [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka) pro jednobitový kvantizátor (tam bez členu $6{,}02N$), a [[58, s. 4–5]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948); člen $6{,}02N+1{,}76$: [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2)*

| Řád | Zisk na zdvojnásobení OSR | SNR pro N = 1, OSR = 64 |
|---|---|---|
| 0 (jen převzorkování) | 3 dB = 0,5 b | 25,8 dB *[vlastní výpočet]* |
| 1 | 9 dB = 1,5 b | 56,8 dB *[vlastní výpočet]* |
| 2 | 15 dB = 2,5 b | 85,2 dB *[vlastní výpočet]* |
| 3 | 21 dB = 3,5 b | 112,8 dB (teoreticky) *[vlastní výpočet]* |

Rukopis uvádí pro $M = f_s/f_N$ = OSR: 1. řád $9\log_2M-5{,}2$ dB, 2. řád $15\log_2M-13$ dB. Je to **zisk** oproti vztahu $6{,}02N+1{,}76$ a s tabulkou souhlasí (OSR = 64: $54-5{,}2+7{,}8 = 56{,}6$ dB, $90-13+7{,}8 = 84{,}8$ dB) [[58, s. 5]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=5), *[vlastní výpočet]*.

**Skutečné převodníky:** 16–24 bitů, výstup od 1 Sa/s do 0,5 MSa/s, INL 10–50 ppm. Realizace modulátoru většinou technikou SC [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), [[31, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=4).

**Příklad výstupu 1. řádu:** $x = 0{,}5$ s úrovněmi ±1 dá posloupnost s poměrem jedniček 75 % (průměr $0{,}75-0{,}25 = 0{,}5$) *[vlastní výpočet]*.

| | Delta | Sigma-delta |
|---|---|---|
| co kóduje | změnu signálu | hodnotu signálu [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4) |
| integrátor | ve zpětné vazbě | v přímé větvi [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2), [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=3) |
| omezení | strmost ($fA$) | amplituda (do asi 0,5–0,8 rozsahu) *[mimo podklady předmětu]* |
| přijímač | integrátor + DP | jen DP *[mimo podklady předmětu]* |
| šum | bílý | tvarovaný [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4), *[mimo podklady předmětu]* |

> [!important] Chytáky
>
> - Jednobitový DAC má jen dvě úrovně, leží na přímce, je tedy **principiálně lineární**. To je hlavní důvod, proč se používá *[mimo podklady předmětu]*.
> - Řád > 2 může být nestabilní [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=3) [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3), proto kaskády MASH nebo omezený NTF *[mimo podklady předmětu]*.
> - Stálý vstup 1. řádu způsobí periodické tóny (idle tones), potlačí se ditherem *[mimo podklady předmětu]*.
> - Nehodí se pro multiplex: po přepnutí kanálu se musí ustálit filtr [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2).

**Zdroje ke kapitole**

- [31] *Základní vlastnosti a použití Σ–Δ převodníků*: [[31, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=1), [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), [[31, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=3), [[31, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=4)
- [58] *Modulace Δ a ΣΔ*: [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4), [[58, s. 4–5]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948), [[58, s. 5]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=5), [[58, s. 6]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=6)
- [59] DOLÍVKA, L. *Sigma-delta modulátor druhého řádu realizovaný technikou spínaných kapacitorů*: [[59, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=1), [[59, s. 2]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=2), [[59, s. 3]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=3), [[59, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#dolivka#page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Zesilovač třídy D

> [!warning] Mimo podklady
>
> Přednáška k třídě D lokálně není, tato část vychází z obecných znalostí *[mimo podklady předmětu]*.

![Zesilovač třídy D](magistr/B2M31IASA/img/trida_d.svg)

*Mimo přednášky (obecné znalosti)* *[mimo podklady předmětu]*

1. Porovnáním vstupu s pilou vznikne **PWM** se střídou $D = \frac12\left(1+\frac{u_{in}}{U_{pila}}\right)$ *[mimo podklady předmětu]*.
2. Půlmůstek spíná výstup mezi 0 a $U_{DD}$, střední hodnota je $D\,U_{DD}$, lineární se vstupem *[mimo podklady předmětu]*.
3. Filtr LC odstraní spínací kmitočet *[mimo podklady předmětu]*.

**Účinnost:** tranzistor je buď sepnutý (malé $U$), nebo rozepnutý (nulový $I$). Ideálně 100 %, prakticky 85–95 %. Ztráty: vedením $I^2R_{on}$, tedy $\eta\approx\frac{R_L}{R_L+R_{on}}$ (8 Ω a 0,4 Ω → 95 %), a spínací $\propto fC U^2$. Třída B má teoreticky nejvýš 78,5 %, třída A 50 % (s transformátorem) *[vlastní výpočet]*, *[mimo podklady předmětu]*.

**Příklad filtru:** L = 22 µH, C = 0,47 µF *[vlastní výpočet]*:

$$
f_{LC} = \frac{1}{2\pi\sqrt{LC}} = 49{,}5\ \text{kHz}
$$

Spínací kmitočet 400 kHz je 8× výš, útlum 2. řádu asi 36 dB. Zvlnění proudu při $D = 0{,}5$ a 24 V *[vlastní výpočet]*:

$$
\Delta I = \frac{U_{DD}D(1-D)}{Lf} = 0{,}68\ \text A
$$

- **Mrtvá doba** (dead time) brání současnému sepnutí obou tranzistorů, ale způsobuje zkreslení *[mimo podklady předmětu]*.
- Zpětná vazba potlačí zkreslení i vliv napájení. Bez ní se rušení z napájení přenáší na výstup přímo *[mimo podklady předmětu]*.
- Místo PWM lze použít ΣΔ modulaci (rozprostřené spektrum, menší EMI) *[mimo podklady předmětu]*.

