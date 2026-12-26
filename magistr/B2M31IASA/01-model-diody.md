# 1 Model diody

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení).

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/Diode6.pdf#page=1" target="_blank" rel="noopener">Diode6.pdf</a></small></p>

## Shockleyův vztah pro proud přechodem PN, modifikace s emisním činitelem

$$
i_{1, Shockley}=I_S(e^{\frac{q_{e}v_{AC}}{kT}}-1)
$$

*Zdroj: [Diode6.pdf, s. 8](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=8)*

$$
v_t = \frac{kT}{q_e} \approx 25{,}9\ \mathrm{mV}\quad (T = 300\ \mathrm{K})
$$

$$
\boxed{i_{1, Shockley}=I_S(e^{\frac{v_{AC}}{nv_t}}-1)}
$$

*Zdroj: [Diode6.pdf, s. 8–10](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=8)*

n je emisní koeficient.  $v_{ac}$ je napětí anoda-katoda.

## ⭐ <u>Linearizace ampérvoltové charakteristiky diody</u> (včetně Zenerova nedestruktivního průrazu, stačí znát obrázek)

![Linearizace diody se vším všudy](magistr/B2M31IASA/img/linearizace_diody.png)

*Zdroj: [Diode6.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=11)*

*Linearizace diody se vším všudy*

Skutečná charakteristika je na obou koncích exponenciální, takže by iterační (Newtonův) algoritmus simulátoru mohl přetéct. Proto se křivka dělí na úseky (zleva doprava):

1. **hluboko za průrazem** – exponenciála průrazu se nahradí tečnou (lineární),
2. **nedestruktivní (Zenerův) průraz** kolem $v_{AC} = -V_B$ – exponenciální nárůst závěrného proudu, v bodě $-V_B$ je $-i_1 \approx I_B + I_{Bl}$,
3. **závěrný směr** – přímka s malým sklonem $i_1 = I_S\, v_{AC}/(n v_T)$,
4. **propustný směr** – Shockleyova exponenciála,
5. **velké propustné napětí** – exponenciála se od bodu $v_{AC} = E_g$ nahradí tečnou.

Důležité je, že v bodech napojení je spojitá **hodnota i derivace** (vodivost), jinak by výpočet nekonvergoval.

## Metodika stanovení proudu přechodem PN v nových verzích programu PSpice (rozdíl přímého a zpětného proudu, znát jen princip, ne konkrétní složité vztahy)

$$
i_1=i_{1F}-i_{1R}
$$

Modelujeme diodu pomocí přímého a zpětného proudu. Přímý proud $i_{1F}$ se skládá ze Shockleyova proudu a z **generačně-rekombinačního** proudu. Zpětný proud $i_{1R}$ je daný vztahy **lavinové ionizace** (průraz).

Pro představu (složité vztahy se podle osnovy znát nemusí, [Diode6.pdf, s. 13–14](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=13)):

$$
i_{1F} = k_i\, i_1' + k_g\, i_r, \qquad
i_{1R} = I_B\, e^{-\frac{v_{AC}+V_B}{n_B v_T}} + I_{Bl}\, e^{-\frac{v_{AC}+V_B}{n_{Bl} v_T}}
$$

kde $i_1'$ je Shockleyův proud, $i_r$ rekombinační proud, $k_i$ opravuje vysokou injekci (parametr $I_K$) a $k_g$ generaci ve vyprázdněné oblasti.

## Fyzikální princip difúzní kapacity, matematický vztah (v integrálním tvaru)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/Diode6.pdf#page=16" target="_blank" rel="noopener">Diode6.pdf, s. 16–17</a></small></p>

Fyzikálně je způsobena setrvačností nahromaděných nosičů náboje (elektrony a díry). Při propustném směru se v okolí přechodu hromadí minoritní nosiče. Když se změní napětí, tento náboj se nestihne okamžitě přizpůsobit, a proto se přechod chová jako kapacita. Uplatní se hlavně v propustném směru, protože je úměrná proudu.

$$q_d=\tau_d i_1$$ $\tau_d$ je průletová doba – **průměrná doba, za kterou injektovaný minoritní nosič zrekombinuje**; $i_1$ je proud diodou ze Shockleyho vzorečku.

*Zdroj: [Diode6.pdf, s. 16–17](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=16)*

**Průletová doba $\tau_d$** (u BJT $\tau_F$) je průměrná doba, kterou injektovaný minoritní nosič „přežije“ v oblasti za přechodem, než zrekombinuje (u BJT: než projde bází do kolektoru). Čím déle tam nosiče vydrží, tím víc se jich při daném proudu nahromadí $\Rightarrow$ $Q_d = \tau_d\, i_1$ je větší $\Rightarrow$ větší difúzní kapacita a pomalejší dioda.

![Vznik difúzní kapacity: při propustném napětí se za přechodem hromadí minoritní nosiče (náboj Q_d). Kmitá-li napětí, musí se tento náboj dobíjet a vybíjet  kapacita C_d = dQ_d/dv_AC (ve wiki jako animace)](magistr/B2M31IASA/img/difuzni_kapacita.gif)

*Vlastní animace podle: [Diode6.pdf, s. 16–17](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=16)*

*Vznik difúzní kapacity: při propustném napětí se za přechodem hromadí minoritní nosiče (náboj $Q_d$). Kmitá-li napětí, musí se tento náboj dobíjet a vybíjet $\Rightarrow$ kapacita $C_d = dQ_d/dv_{AC}$ (ve wiki jako animace)*

## Fyzikální princip bariérové kapacity, matematický vztah, tři parametry modelu (v diferenciálním tvaru, komplikovaný integrální tvar uveden jen pro informaci)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/Diode6.pdf#page=18" target="_blank" rel="noopener">Diode6.pdf, s. 18–20</a></small></p>

> **Odpověď:** Bariérová kapacita je způsobena **vyprázdněnou oblastí** kolem přechodu PN (pevné ionty bez volných nosičů). V **diferenciálním tvaru** je $dq_b = c_b\, dv_{AC}$ s $c_b = C_{J0}/(1 - v_{AC}/\phi_0)^m$. **Tři parametry modelu:** $C_{J0}$ (kapacita při 0 V), $\phi_0$ (difúzní napětí), $m$ (exponent přechodu).

Fyzikálně je způsobena vyprázdněnou oblastí v okolí přechodu PN. Uplatní se při každém napětí $v_{AC} < \phi_0$ – vyprázdněná oblast tam existuje a s rostoucím napětím se zužuje (kapacita roste). Hlavně v **závěrném směru** (P na $-$, N na $+$), kde je jediná (difúzní kapacita je tam prakticky nulová). V propustném směru ji při větším proudu přebije difúzní kapacita.

$$
\boxed{dq_b=c_b dv_{AC}}
$$

$$
c_b = \frac{C_{J0}}{\left(1 - \frac{v_{AC}}{\phi_0}\right)^m}
$$

*Zdroj: [Diode6.pdf, s. 18–19](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=18)*

**Tři parametry modelu:**

- $C_{J0}$ – bariérová kapacita při nulovém napětí,
- $\phi_0$ – **difúzní (vestavěné) napětí přechodu** (v SPICE `VJ`, u Si typicky 0,6–0,8 V),
- $m$ – exponent (gradient) přechodu: $\frac12$ pro strmý (abruptní), $\frac13$ pro pozvolný (lineární) přechod.

**Co je $\phi_0$:** po spojení P a N se elektrony a díry difúzí přelijí přes přechod a zrekombinují. Po obou stranách zůstanou nevykompenzované pevné ionty (vyprázdněná oblast), které vytvoří vnitřní elektrické pole – potenciálovou bariéru o velikosti $\phi_0$. Ta další difúzi zastaví (rovnováha). Ve vzorci je $\phi_0$ napětí, při kterém by vyprázdněná oblast zmizela a $c_b \to \infty$ – proto se kapacita od $F_C\phi_0$ linearizuje (otázka 1.6). S rostoucí teplotou $\phi_0$ klesá (otázka 1.7).

## ⭐ <u>Linearizace rovnic modelu bariérové kapacity</u> (znát obrázek)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/Diode6.pdf#page=21" target="_blank" rel="noopener">Diode6.pdf, s. 21</a></small></p>

![Linearizace barierové kapacity](magistr/B2M31IASA/img/barierova_kapacita.png)

*Zdroj: [Diode6.pdf, s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=21)*

*Linearizace barierové kapacity*

Do napětí $F_C\phi_0$ (typicky $F_C = 0{,}5$) platí původní vzorec $c_b = C_{J0}/(1 - v_{AC}/\phi_0)^m$ (modře), od tohoto bodu se nahradí tečnou – přímkou (červeně), aby kapacita při $v_{AC} \to \phi_0$ nerostla do nekonečna.

## Teplotně závislé parametry modelu diody, problém Schottkyho diod (tj. jaká je implicitní hodnota parametru $X_{TI}$ a jaká je jeho hodnota pro Schottkyho diody)

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/Diode6.pdf#page=23" target="_blank" rel="noopener">Diode6.pdf, s. 23–26</a></small></p>

| Parametr | Co to je | S rostoucí teplotou |
|---|---|---|
| $I_S$ | saturační proud | roste (určuje $X_{TI}$ a $E_g$) |
| $\phi_0$ | difúzní napětí | klesá |
| $C_{J0}$ | kapacita při 0 V | roste ($C_{J0}' = C_{J0}(\phi_0/\phi_0')^m$, $\phi_0$ klesá) |

| Dioda | $X_{TI}$ | Poznámka |
|---|---|---|
| PN | 3 | výchozí hodnota v SPICE |
| Schottkyho | 2 | **musí se zadat ručně**, jinak simulátor počítá s 3 a teplotní závislost $I_S$ vyjde špatně |

## <del>Tři typy šumu v modelu diody, fyzikální příčiny, matematické vztahy pro spektrální výkonové hustoty</del>

<p class="zdroj"><small><em>Zdroj:</em> <a href="magistr/B2M31IASA/pdf/Diode6.pdf#page=28" target="_blank" rel="noopener">Diode6.pdf, s. 27–28</a></small></p>

> Podle zadavatele v testu nebude; doplněno pro úplnost.

| Šum | Fyzikální příčina | Kde v modelu | Spektrální hustota |
|---|---|---|---|
| **tepelný** | chaotický tepelný pohyb nosičů v odporu | sériový odpor $r_S$ | $\overline{i^2_{r_S}}/\Delta f = 4kT/r_S$ |
| **výstřelový** | nosiče procházejí přechodem jednotlivě a náhodně | přechod PN | $2 q I_D$ |
| **blikavý (1/f)** | zachytávání nosičů v pastech a na povrchu | přechod PN | $k_f\, I_D^{a_f}/f$ |

$$
\overline{i_D^2} = \left(2qI_D + k_f \frac{I_D^{a_f}}{f}\right)\Delta f
$$

*Zdroj: [Diode6.pdf, s. 28](pdfviewer.html?file=magistr/B2M31IASA/pdf/Diode6.pdf&page=28)*

Tepelný a výstřelový šum jsou **bílé** (nezávisí na kmitočtu), blikavý převládá na nízkých kmitočtech.
