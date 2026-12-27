# 4 Model MESFET

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení) [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).

## Univerzální model použitelný i pro reprezentaci pHEMT

> **Odpověď:** Hlavní zdroj proudu modelu je $I_D = \beta (V_{gs} - V_{T1})^{n_2}(1 + \lambda V_{ds})\tanh(\alpha V_{ds})$ (obrázek níže). Obecný exponent $n_2$ (místo pevné kvadratické závislosti) a funkce $\tanh$ (plynulý přechod lineární $\to$ saturační oblast) dělají model dost pružný, takže **tytéž vztahy lze použít i pro pHEMT** [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4), *[vlastní úvaha]*.

<div style="display:flex;gap:12px;align-items:flex-end;justify-content:space-between"><figure style="flex:0 1 48%;min-width:0;margin:0"><img src="magistr/B2M31IASA/img/mesfet_model.png" alt="" style="width:100%"><figcaption style="text-align:center;font-size:.9em"><em>Náhradní obvod</em></figcaption></figure><figure style="flex:0 1 48%;min-width:0;margin:0"><img src="magistr/B2M31IASA/img/mesfet_staticke.png" alt="" style="width:100%"><figcaption style="text-align:center;font-size:.9em"><em>Rovnice statické části</em></figcaption></figure></div>

*Model MESFET* ([[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3) (obvod); [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4) (rovnice))

Pro inverzní mód ($V_{ds} < 0$) platí obdobné vztahy (záměna $V_{gs} \leftrightarrow V_{gd}$) [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4).

**Zdroje ke kapitole**

- [62] DOBEŠ, J. *Model MESFET s frekvenční disperzí parametrů a přesnou charakterizací zpoždění hradla*: [[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3), [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ <u>Způsob modelování kmitočtové disperze charakteristik</u> dodatečným řízeným proudovým zdrojem (*není třeba* znát celý model, jen vyložit část modelování disperze)

![Část modelu MESFET pro disperzi charakteristik](magistr/B2M31IASA/img/mesfet_disperze.png)

*Část modelu MESFET pro disperzi charakteristik* ([[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3))

- Charakteristiky (výstupní vodivost, transkonduktance) jsou pro **DC jiné než na vysokých kmitočtech** – kmitočtová disperze [[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3), *[mimo podklady předmětu]*.
- K hlavnímu zdroji $I_d$ je paralelně přidán **dodatečný řízený zdroj $I_d'$** s odporem $R_d'$, připojený přes **kapacitu $C_d'$** [[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3).
- **DC:** $C_d'$ rozpojená $\Rightarrow$ větev se neuplatní, platí statické charakteristiky *[vlastní výpočet podle* [[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3)*]*.
- **VF:** $C_d'$ zkratuje $\Rightarrow$ $I_d'$ upraví proud na vf hodnoty. Přechod mezi oběma stavy určuje časová konstanta $R_d' C_d'$ *[vlastní výpočet podle* [[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3)*]*.

**Zdroje ke kapitole**

- [62] DOBEŠ, J. *Model MESFET s frekvenční disperzí parametrů a přesnou charakterizací zpoždění hradla*: [[62, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Závislost prahového napětí na napětí drain-source typická pro mikrovlnné tranzistory (podobná vlastnost jako u MOSFET)

$$
V_{T1} = V_{T0} - \sigma V_{ds}
$$

[[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4)

- Prahové napětí **klesá s rostoucím $V_{ds}$** (parametr $\sigma$) – u krátkého kanálu drain ovlivňuje potenciálovou bariéru v kanálu (obdoba DIBL u MOSFET) [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4), *[mimo podklady předmětu]*.
- Projevuje se jako zvýšená výstupní vodivost v saturaci. Stejný princip (parametr $\sigma$) je použit u MOSFET, viz kapitola 5 (závislost prahového napětí na $V_{DS}$) *[vlastní úvaha]*, [[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=8).

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=8)
- [62] DOBEŠ, J. *Model MESFET s frekvenční disperzí parametrů a přesnou charakterizací zpoždění hradla*: [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Příklady výstupních charakteristik MESFET nebo pHEMT, oblast negativní diferenciální vodivosti

> **Odpověď:** Výstupní charakteristiky MESFET/pHEMT mají strmý lineární náběh a pak saturační oblast. **Oblast záporné diferenciální vodivosti** je ta část saturace, kde proud $I_D$ **s rostoucím $V_{DS}$ klesá** ($\partial I_D/\partial V_{DS} < 0$) – u pHEMT na obrázku níže u horních křivek ($V_{GS} = 0{,}5$ a $0$ V) za maximem při $V_{DS} \approx 2$ V (červeně). V modelu ji umožní záporné $\lambda$ [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4), [[62, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=6), *[vlastní úvaha]*.

![Výstupní charakteristiky pHEMT (MESFET-Delay-Dispersion, s. 6) – vyznačena oblast záporné diferenciální vodivosti](magistr/B2M31IASA/img/mesfet_phemt_ndr.png)

*Výstupní charakteristiky pHEMT (MESFET-Delay-Dispersion, s. 6) – vyznačena oblast záporné diferenciální vodivosti* ([[62, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=6))

Příčinou poklesu je hlavně *samoohřev* (vyšší ztrátový výkon $\Rightarrow$ vyšší teplota $\Rightarrow$ nižší pohyblivost) a jevy pastí *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [62] DOBEŠ, J. *Model MESFET s frekvenční disperzí parametrů a přesnou charakterizací zpoždění hradla*: [[62, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=4), [[62, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ <u>Typický tvar napěťové závislosti kapacit MESFET</u> a mikrovlnných varaktorů … samozřejmě není nutné znát složité vztahy, stačí charakterizovat obrázkem

> **Odpověď:** Kapacity gate-source a gate-drain mají **lomený průběh** (obrázek níže): pod prahem malá, téměř konstantní kapacita, kolem prahu **skok**, nad prahem roste jako u Schottkyho přechodu. Stejný tvar mají mikrovlnné varaktory [[62, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=8).

![Typický tvar napěťových závislostí kapacit gate-source a gate-drain MESFET](magistr/B2M31IASA/img/mesfet_kapacity.png)

*Typický tvar napěťových závislostí kapacit gate-source a gate-drain MESFET* ([[62, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=8))

- Kapacity gate-source a gate-drain mají **charakteristický lomený průběh**: pod prahem (kanál zaškrcen, $V_g < V_A$) malá, téměř konstantní kapacita, v přechodové oblasti $V_A$–$V_B$ ($V_A = V_{T1} - 0{,}15$ V, $V_B = V_{T1} + 0{,}08$ V) **skok**, nad prahem rostoucí kapacita jako u Schottkyho přechodu $\sim (1 - V_g/\phi_0)^{-m}$ [[62, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=7), [[62, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=8).
- Podobný průběh mají i **mikrovlnné varaktory** $\Rightarrow$ lze je popsat stejnými funkcemi [[62, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=8).
- *Nepoužívat simulátory, které nemají tyto zalomené charakteristiky!* [[62, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=8)

**Animace – proč má kapacita MESFET skok** (posuň jezdcem $v_{GS}$ doleva):

<iframe src="magistr/B2M31IASA/applety/mesfet-kapacita.html" class="applet-frame" title="MESFET – skok kapacity" loading="lazy" style="width:100%;height:580px;border:0;border-radius:8px"></iframe>

Gate je horní deska kondenzátoru, spodní deska je nejbližší vodivé místo. Dokud pod gate zbývá n kanál, je spodní deska těsně pod vyprázdněnou oblastí ⇒ velká C. Když vyprázdnění dosáhne **poloizolačního substrátu**, kanál pod gate zmizí celý najednou a spodní deska „odskočí“ až k source/drain ⇒ C **skokem** klesne na malou okrajovou hodnotu. Hodnoty jsou ilustrační *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [62] DOBEŠ, J. *Model MESFET s frekvenční disperzí parametrů a přesnou charakterizací zpoždění hradla*: [[62, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=7), [[62, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## <del>Metodika modelování zpoždění mikrovlnných tranzistorů Besselovou funkcí (jde o stejnou funkci a stejný přístup jako byl u modelování zpoždění mikrovlnných BJT)</del>

> Podle zadavatele v testu nebude; doplněno pro úplnost [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2).

Konečná definice kapacitorů a induktorů na popis zpoždění mikrovlnného prvku nestačí. Do modelu se proto přidá řízený zdroj, jehož napětí $V_G$ je **zpožděnou kopií** napětí $V_G'$. Zpoždění se aproximuje Besselovou funkcí 2. řádu [[62, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=11):

$$
\frac{1}{3\omega_0^2}\frac{d^2V_G}{dt^2} + \frac{1}{\omega_0}\frac{dV_G}{dt} + V_G = V_G'
\qquad\Longleftrightarrow\qquad
\Phi(s) = \frac{3\omega_0^2}{s^2 + 3\omega_0 s + 3\omega_0^2}
$$

[[62, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=11), [[18, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=40)

Besselova aproximace se volí proto, že má **maximálně plochou skupinovou dobu zpoždění** (téměř konstantní zpoždění, malé zkreslení tvaru impulzu). Zpoždění na nízkých kmitočtech je $1/\omega_0$. Stejná funkce je i u BJT, tam ve vztahu pro proud ([[18, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=1)) [[18, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=39), [[18, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=40), *[vlastní výpočet]*, *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [18] *Model bipolárního tranzistoru (kvazisaturační varianta modifikovaného Gummel-Poonova modelu)*: [[18, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=1), [[18, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=39), [[18, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/BJT6.pdf&page=40)
- [62] DOBEŠ, J. *Model MESFET s frekvenční disperzí parametrů a přesnou charakterizací zpoždění hradla*: [[62, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MESFET-Delay-Dispersion-B2M31IASA26.pdf&page=11)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

