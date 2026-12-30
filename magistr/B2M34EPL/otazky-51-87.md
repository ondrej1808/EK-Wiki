# B2M34EPL – otázky 51–87

Druhá polovina otázek (za semestrálním testem). Odpovědi sestavené z přednášek P07–P13; u každé je uveden zdroj. Přednášky P09 (transport) a P11 (dielektrika) jsou ve verzi 2026, čísla stran odpovídají jim. Otázky 1–50 jsou v samostatné stránce.

## Otázka 51: Kdy vznikají Landauovy hladiny

> **⚡ Rychlá odpověď**
>
> V **silném magnetickém poli** a při nízké teplotě ($\hbar\omega_c \gg k_BT$, $\omega_c\tau \gg 1$) *[mimo podklady předmětu]*. Cyklotronový pohyb elektronu v rovině kolmé na $\vec B$ se kvantuje [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48):
> $$E_n = \left(n + \tfrac12\right)\hbar\omega_c + \frac{\hbar^2k_z^2}{2m^*}$$
> Cyklotronová frekvence [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48):
> $$\omega_c = \frac{eB}{m^*}$$
>
> ![](magistr/B2M34EPL/img/landau-hladiny.svg)
>
> *Vlastní obrázek podle* [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48)

**📝 Vysvětlení**

V **silném magnetickém poli** $\vec B$ (a při nízké teplotě, kdy $\hbar\omega_c \gg k_BT$ a elektron stihne oběhnout dráhu mezi srážkami, $\omega_c\tau \gg 1$) *[mimo podklady předmětu]*. Lorentzova síla nutí elektrony obíhat po **cyklotronových drahách** v rovině kolmé na $\vec B$ → pohyb v této rovině se kvantuje a spojitá disperze se rozpadne na diskrétní **Landauovy hladiny** [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48):
$$E_n = \left(n + \tfrac12\right)\hbar\omega_c + \frac{\hbar^2 k_z^2}{2m^*}$$
Cyklotronová frekvence [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48):
$$\omega_c = \frac{eB}{m^*}$$
Ve směru $\vec B$ ($k_z$) zůstává pohyb volný [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48). Důsledky [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48): hustota stavů má ostrá maxima, efektivní šířka zakázaného pásu vzroste o $\tfrac12\hbar(\omega_{c,e}+\omega_{c,h})$ a hladiny se dál štěpí podle spinu (Zeemanovo štěpení, $\pm\tfrac12 g^*\mu_BB$). Projevem je i kvantový Hallův jev a oscilace de Haas–van Alphen *[mimo podklady předmětu]*.

![](magistr/B2M34EPL/img/slide-landau.png)

*Převzato z* [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48)

**Zdroje k otázce**

- [10] *Pásový model polovodičů*: [[10, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=48)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 52: Popište Hallův jev

> **⚡ Rychlá odpověď**
>
> Na nosiče proudu v kolmém magnetickém poli působí **Lorentzova síla** a hromadí je na jedné straně vzorku. Vznikne příčné Hallovo napětí [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)
> $$U_H = \frac{IB}{qnt}$$
> $$R_H = \frac{1}{qn}$$
> ($t$ = tloušťka). Jeho znaménko určí typ nosičů, velikost jejich koncentraci [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59).
>
> ![](magistr/B2M34EPL/img/hall-jev.svg)
>
> *Vlastní obrázek podle* [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

**📝 Vysvětlení**

**✔ Odvození krok za krokem**

Proud teče ve směru $x$, pole $B$ je kolmé na destičku. [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

**1. Magnetická síla** tlačí nosiče k jedné straně [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

$$F_m = qvB$$

**2. Nahromaděný náboj vytvoří příčné pole**, které působí opačně [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

$$F_e = qE_y$$

**3. Ustálení:** síly se vyrovnají [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

$$qE_y = qvB$$

$$E_y = vB$$

**4. Rychlost z proudu** (průřez je šířka krát tloušťka) [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

$$v = \frac{I}{qn\,wt}$$

**5. Napětí = pole krát šířka**, šířka se vykrátí [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

$$U_H = E_y\,w = \frac{IB}{qnt}$$

**6. Hallova konstanta** [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59)

$$R_H = \frac{E_y}{j_xB} = \frac{1}{qn}$$

**Značky**

- $q$: náboj nosiče, C (elektron záporný, díra kladný) [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59)
- $v$: driftová rychlost, m/s [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)
- $B$: magnetická indukce, T [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)
- $n$: koncentrace nosičů, m⁻³ [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59)
- $w$, $t$: šířka a tloušťka destičky, m [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)
- $j_x$: proudová hustota, A/m² [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

**✔ Příklad**

$I = 1$ mA, $B = 0{,}5$ T, $n = 10^{22}$ m⁻³, $t = 0{,}5$ mm. *[zvolené hodnoty]* *[vlastní výpočet]*

$$U_H = \frac{10^{-3}\cdot0{,}5}{1{,}602\cdot10^{-19}\cdot10^{22}\cdot0{,}5\cdot10^{-3}}$$

**Výsledek** *[vlastní výpočet]*

$$U_H \approx 0{,}62\ \mathrm{mV}$$

**Využití:** znaménko $U_H$ určí **typ nosičů** (n/p), velikost jejich **koncentraci** $n$ [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59), spolu s vodivostí **pohyblivost** $\mu = |R_H|\sigma$ [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59), [[12, s. 60]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=60); Hallovy sondy pro měření $B$ *[mimo podklady předmětu]*.

**Měření vodivosti a koncentrace v praxi:** měrný odpor $\rho$ se měří **čtyřhrotovou metodou** (plošný odpor $R_s = \rho/t$, jednotka Ω/□) [[12, s. 58]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=58), u vzorků libovolného tvaru **metodou van der Pauw**; v kombinaci s Hallovým jevem se určí $n$ i $\mu$ [[12, s. 60]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=60).

![](magistr/B2M34EPL/img/slide-hall.png)

*Převzato z* [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

**Zdroje k otázce**

- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 58]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=58), [[12, s. 59]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=59), [[12, s. 60]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=60)
- [15] *Kovy*: [[15, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=10)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 53: Nakreslete závislost E(k) pro elektrony a díry v Si

> **⚡ Rychlá odpověď**
>
> Si je **nepřímý** polovodič, $E_g \approx 1{,}12$ eV [[10, s. 46]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=46). Maximum valenčního pásu (lehké a těžké díry) je v bodě $\Gamma$ ($k = 0$), minimum vodivostního pásu mimo $\Gamma$ ve směru [100] blízko bodu $X$ [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8).
>
> ![](magistr/B2M34EPL/img/ek-si-popis.svg)
>
> *Vlastní výpočet pro křemík, stejné čáry jako* [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)

**📝 Vysvětlení**

**✔ Co znamená která čára (Si)**

- **Modrá:** nejnižší vodivostní pás. Volné elektrony sedí na jeho dně, kousek před bodem X [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).
- **Šedé:** vyšší vodivostní pásy. Za běžných podmínek jsou prázdné, ke zkoušce je kreslit nemusíš. *[vlastní úvaha]*
- **Oranžová:** těžké díry. Je plochá, proto velká efektivní hmotnost [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28).
- **Zelená:** lehké díry. Je strmá, proto malá efektivní hmotnost [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28).
- **Chybí odštěpený pás:** leží jen 0,044 eV pod vrcholem, v tomto měřítku by splynul se zelenou. *[mimo podklady předmětu]*
- **Šedá plocha:** zakázaný pás, žádné dovolené stavy. *[mimo podklady předmětu]*

Levá a pravá půlka jsou **tytéž pásy ve dvou směrech** krystalu: vlevo [111], vpravo [100] [[10, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=19).

**✔ Jak číst graf E(k)**

![](magistr/B2M34EPL/img/ek-prime-neprime.svg)

*Vlastní obrázek podle* [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8)*, tvar křivek je zjednodušený*

- **Svisle** je energie elektronu, **vodorovně** vlnový vektor $k$ [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44). Není to poloha v krystalu. *[vlastní úvaha]*
- **Γ** je $k = 0$. Doprava roste $k$ ve směru [100] k bodu X, doleva ve směru [111] k bodu L [[10, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=19). Jsou to dva různé směry, proto graf není souměrný. *[vlastní úvaha]*
- **Křivky** jsou dovolené stavy, **šedě** je zakázaný pás. Elektrony se drží na dně modré křivky, díry na vrcholu červených. *[mimo podklady předmětu]*
- **Zakřivení určuje efektivní hmotnost:** úzká křivka = lehká částice, plochá = těžká [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28).

**✔ Přímý a nepřímý polovodič**

- **Přímý (GaAs):** dno vodivostního pásu je přímo nad vrcholem valenčního, obojí v Γ [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44). K přechodu stačí foton. *[mimo podklady předmětu]*
- **Nepřímý (Si):** dno je posunuté směrem k X [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44). K přechodu je potřeba foton i fonon. *[mimo podklady předmětu]*
- **Proč fonon:** musí se zachovat energie i $k$. Foton má skoro nulové $k$, elektron proto posune jen svisle. Posun do strany dodá kmit mřížky. Takový přechod je málo pravděpodobný, a proto se křemík nehodí na LED. *[mimo podklady předmětu]*

**✔ Postup kreslení**

1. Osy $E$ a $k$, na vodorovné body L, Γ, X [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).
2. Dva kopce valenčního pásu s vrcholem v Γ, užší jsou lehké díry [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).
3. Vodivostní pás: u Si dno kousek před X, u GaAs v Γ [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).
4. Vyznačit $E_g$ a přechod: u GaAs svisle, u Si svisle a do strany. *[vlastní úvaha]*

**✔ Hodnoty pro Si**

Si je **nepřímý** polovodič: maximum valenčního pásu je v bodě $\Gamma$ ($k = 0$), minimum vodivostního pásu leží mimo $\Gamma$ ve směru [100] blízko bodu $X$ [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8) (~85 % cesty, 6 ekvivalentních minim – „doliny“) *[mimo podklady předmětu]*. $E_g \approx 1{,}12$ eV (300 K) [[10, s. 46]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=46). Ve valenčním pásu v $\Gamma$ degenerují pásy **lehkých a těžkých děr** (+ odštěpený pás) [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44). Optický přechod vyžaduje účast fononu *[mimo podklady předmětu]*.

*Převzato z* [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44); [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)

**Zdroje k otázce**

- [4] *Reciproká mřížka*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8)
- [10] *Pásový model polovodičů*: [[10, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=19), [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28), [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44), [[10, s. 46]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=46)
- [11] *Nosiče náboje v polovodiči*: [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 54: Nakreslete závislost E(k) pro elektrony a díry v GaAs

> **⚡ Rychlá odpověď**
>
> GaAs je **přímý** polovodič, $E_g \approx 1{,}43$ eV [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3). Minimum vodivostního i maximum valenčního pásu (lehké a těžké díry) jsou v bodě $\Gamma$ ($k = 0$) [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44). Výš leží boční doliny $L$ a $X$ [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3).
>
> ![](magistr/B2M34EPL/img/ek-gaas-popis.svg)
>
> *Vlastní výpočet pro GaAs, stejné čáry jako* [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)

**📝 Vysvětlení**

**✔ Co znamená která čára (GaAs)**

- **Modrá:** nejnižší vodivostní pás. Má tři doliny: hlavní v Γ, vedlejší v L a poblíž X [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3).
- **Šedé:** vyšší vodivostní pásy. Za běžných podmínek jsou prázdné, ke zkoušce je kreslit nemusíš. *[vlastní úvaha]*
- **Oranžová:** těžké díry [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).
- **Zelená:** lehké díry. S oranžovou se dotýká v Γ a hned vedle klesá rychleji. Dál od Γ běží těsně pod ní [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).
- **Fialová:** odštěpený pás. Jeho vrchol leží asi 0,34 eV pod ostatními, díry v něm skoro nejsou. *[mimo podklady předmětu]*
- **Šedá plocha:** zakázaný pás, žádné dovolené stavy. *[mimo podklady předmětu]*

**Proč se fialová odtrhla:** spin elektronu je magneticky svázaný s jeho pohybem kolem jádra (spin-orbitální vazba). U těžších atomů je vazba silnější, proto je odštěpení v GaAs asi 8krát větší než v Si. *[mimo podklady předmětu]*

**Lehké a těžké díry rozlišuj podle zakřivení přímo u Γ**, tam díry opravdu jsou. *[vlastní úvaha]*

**✔ Srovnání s křemíkem**

![](magistr/B2M34EPL/img/ek-prime-neprime.svg)

*Vlastní obrázek podle* [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44), [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8)*, tvar křivek je zjednodušený*

Jak graf číst a jak ho nakreslit, je popsáno v otázce 53. *[vlastní úvaha]*

**✔ Hodnoty pro GaAs**

GaAs je **přímý** polovodič: minimum vodivostního pásu i maximum valenčního pásu jsou v bodě $\Gamma$ ($k = 0$) [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44), $E_g \approx 1{,}43$ eV [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3). Dolina $\Gamma$ je úzká, má velké zakřivení, a proto malou efektivní hmotnost [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28) ($m^* \approx 0{,}067\,m_0$ *[mimo podklady předmětu]*). Boční dolina leží 0,31 eV nad $\Gamma$ [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8). Lehké a těžké díry mají v $\Gamma$ stejnou energii [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44). Přímý přechod dává účinnou emisi světla (LED, lasery) *[mimo podklady předmětu]*.

*Převzato z* [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44); [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)

**Zdroje k otázce**

- [4] *Reciproká mřížka*: [[4, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P03-reciproka-mrizka-difrakce.pdf&page=8)
- [10] *Pásový model polovodičů*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3), [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28), [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)
- [11] *Nosiče náboje v polovodiči*: [[11, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 55: Jaké vlastnosti elektronu je možno získat ze závislosti E(k) ve vodivostním pásu polovodiče

> **⚡ Rychlá odpověď**
>
> - **efektivní hmotnost** ze zakřivení: $\dfrac{1}{m^*} = \dfrac{1}{\hbar^2}\dfrac{d^2E}{dk^2}$ [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28)
> - **grupová rychlost** ze sklonu: $v = \dfrac1\hbar\dfrac{dE}{dk}$ [[10, s. 25]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=25)
> - odezva na sílu: $\hbar\,\dfrac{dk}{dt} = F$ [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28)
> - poloha a počet minim, $E_g$, přímý/nepřímý polovodič [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)
>
> ![](magistr/B2M34EPL/img/ek-vlastnosti.svg)
>
> *Vlastní obrázek podle* [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28)

**📝 Vysvětlení**

- **Efektivní hmotnost** ze zakřivení pásu: $\left(\dfrac{1}{m^*}\right)_{ij} = \dfrac{1}{\hbar^2}\dfrac{\partial^2E}{\partial k_i\partial k_j}$ [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28) (v okolí minima parabolická aproximace $E = E_c + \hbar^2k^2/2m^*$) [[10, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=27).  
- **Grupovou rychlost** elektronu: $\vec v = \dfrac1\hbar\nabla_k E(\vec k)$ [[10, s. 25]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=25).  
- **Hybnost krystalu** $\hbar\vec k$ a odezvu na sílu: $\hbar\,\dfrac{d\vec k}{dt} = \vec F$ [[10, s. 25]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=25), [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28).  
- Polohu minim (přímý/nepřímý polovodič, šířku $E_g$, počet ekvivalentních dolin) → **hustotu stavů** a anizotropii [[10, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=22), [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44).

**Zdroje k otázce**

- [10] *Pásový model polovodičů*: [[10, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=22), [[10, s. 25]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=25), [[10, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=27), [[10, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=28), [[10, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=44)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 56: Nakreslete průběh Maxwell-Boltzmannovy funkce pro 300 K

> **⚡ Rychlá odpověď**
>
> $$f_{MB}(E) = \exp\left(-\frac{E - E_F}{k_BT}\right)$$
> Klesající exponenciála, pro $E = E_F$ má hodnotu 1 [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6); při 300 K je $k_BT \approx 26$ meV. Použitelná je pro $E - E_F > 4k_BT \approx 0{,}1$ eV jako aproximace Fermiho-Diracovy funkce [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8), [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5).
>
> <iframe src="sim/epl_mb_fd.html" data-pdf="magistr/B2M34EPL/img/maxwell-boltzmann.svg" title="Maxwell-Boltzmann a Fermi-Dirac s posuvníkem teploty" style="width:100%;height:520px;border:0"></iframe>
>
> *Vlastní obrázek podle* [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5)

**📝 Vysvětlení**

**✔ Jak ji nakreslit**

1. Vodorovně $E - E_F$, svisle $f(E)$. V bodě $E = E_F$ je hodnota 1 [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6).
2. O každých $k_BT \approx 26$ meV doprava klesne na 37 %: 1 → 0,37 → 0,14 → 0,05 → 0,02. *[vlastní výpočet podle vzorce výše]*
3. Vlevo od $E_F$ roste nad 1 bez omezení [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6).

**✔ Co znamená**

Udává střední počet částic v jednom stavu s energií $E$. *[mimo podklady předmětu]* V jednom stavu může být nejvýš jeden elektron [[11, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5), hodnota nad 1 proto pro elektrony nemá smysl. Správná je Fermiho-Diracova funkce, ta má v $E_F$ hodnotu 0,5 a nad 1 se nedostane [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6).

**✔ Proč se přesto používá**

Od $4k_BT \approx 0{,}1$ eV nad $E_F$ se obě funkce liší o méně než 2 %. *[vlastní výpočet podle vzorce výše]* Exponenciála se snadno integruje a vychází z ní $n_0 = N_c e^{-(E_c - E_F)/k_BT}$ [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11).

**✔ Shrnutí**

$$f_{MB}(E) = \exp\left(-\frac{E - E_F}{k_BT}\right)$$
Klesající exponenciála [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), v semilogaritmickém měřítku přímka se sklonem $-1/k_BT$ *[vlastní úvaha]*. Pro $E = E_F$ dává 1, pro $E < E_F$ by vycházela > 1 [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6). Je to tedy jen aproximace Fermiho-Diracovy funkce pro $E - E_F > 4k_BT$ [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5) (nedegenerovaný polovodič [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10)). Platí pro rozlišitelné klasické částice [[11, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5).

**✔ Jak číst slide 8**

![](magistr/B2M34EPL/img/slide-FD-MB.png)

*Převzato z* [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)

- **Osy jsou prohozené:** energie jde nahoru a obsazení doprava, aby graf seděl vedle pásového diagramu. Křivka je Fermiho-Diracova, Maxwellova-Boltzmannova je tam jen jako vzorec [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8).
- **Opačné znaménko v podmínce:** na slidu je $E_F - E > 4k_BT$ [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8), správně je $E - E_F > 4k_BT$ [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5).
- **Slide 6:** Boseho-Einsteinova funkce je tam zapsaná s $1 - \exp(\ldots)$ ve jmenovateli [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), správně je $\exp(\ldots) - 1$. *[mimo podklady předmětu]*

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5), [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8), [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10), [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)
- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 57: Nakreslete průběh Fermiho-Diracovy funkce pro 0 K a 300 K

> **⚡ Rychlá odpověď**
>
> $$f_{FD}(E) = \frac{1}{1 + \exp\left(\frac{E - E_F}{k_BT}\right)}$$
> - **0 K:** schod z 1 na 0 v $E_F$ [[11, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7).
> - **300 K:** schod rozmazaný v okolí několika $k_BT$; vždy $f(E_F) = \tfrac12$ [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), [[11, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7).
>
> ![](magistr/B2M34EPL/img/slide-rozdelovaci-funkce.png)
>
> *Převzato z* [[11, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7)

**📝 Vysvětlení**

$$f_{FD}(E) = \frac{1}{1 + \exp\left(\frac{E - E_F}{k_BT}\right)}$$
- **0 K:** schod – $f = 1$ pro $E < E_F$, $f = 0$ pro $E > E_F$ [[11, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7), [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8).
- **300 K:** schod se „rozmaže“ v pásmu několika $k_BT$ (~0,1 eV) kolem $E_F$ [[11, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7); vždy $f(E_F) = \tfrac12$, průběh je středově souměrný kolem bodu $(E_F, \tfrac12)$ [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6).

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), [[11, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=7), [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 58: Co určuje Fermiho-Diracova funkce

> **⚡ Rychlá odpověď**
>
> **Pravděpodobnost, že stav s energií $E$ je obsazen elektronem** v termodynamické rovnováze při teplotě $T$ [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8). Díra ho obsazuje s pravděpodobností $1 - f(E)$ [[11, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=9); na Fermiho hladině je $f(E_F) = \tfrac12$ [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6).
>
> ![](magistr/B2M34EPL/img/fermi-dirac-pasy.svg)
>
> *Vlastní obrázek podle* [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8)

**📝 Vysvětlení**

**Pravděpodobnost, že stav s energií $E$ je obsazen elektronem** v termodynamické rovnováze při teplotě $T$ [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8) (pro fermiony – nerozlišitelné částice se spinem ½, splňující Pauliho princip) [[11, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5). $1 - f(E)$ je pravděpodobnost obsazení dírou [[11, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=9). Koncentrace nosičů: $n = \int g_c(E)\,f(E)\,dE$, $p = \int g_v(E)\,[1 - f(E)]\,dE$ [[11, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20). **Fermiho hladina** $E_F$ = energie, kde $f = \tfrac12$ [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6).

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=5), [[11, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=6), [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8), [[11, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=9), [[11, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 59: Napište rovnici proudové hustoty pro elektrony v polovodiči

> **⚡ Rychlá odpověď**
>
> $$\vec j_n = e\,n\,\mu_n\vec E + e\,D_n\,\nabla n$$
> První člen je **drift** v elektrickém poli, druhý **difúze** způsobená gradientem koncentrace [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40). Platí $D_n = \mu_nk_BT/e$ [[12, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=42).

>
> **Co znamenají značky**
>
> - $\vec j_n$: **proudová hustota elektronů**, proud na jednotku plochy, A/m² [[12, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=35)
> - $e$: **elementární náboj**, $1{,}602\cdot10^{-19}$ C, bere se kladně *[mimo podklady předmětu]*
> - $n$: **koncentrace elektronů** ve vodivostním pásu, počet v jednotce objemu, m⁻³ [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40)
> - $\mu_n$: **pohyblivost elektronů**, driftová rychlost na jednotku pole, m²/(V·s) [[12, s. 41]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=41)
> - $\vec E$: **intenzita elektrického pole**, V/m [[12, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=39)
> - $D_n$: **difúzní koeficient elektronů**, jak rychle se elektrony samy rozptylují, m²/s [[12, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=39)
> - $\nabla n$: **gradient koncentrace** (grad $n$), směr a strmost růstu koncentrace, $\mathrm{m^{-4}}$ [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40)
> - $k_B$: **Boltzmannova konstanta**, $1{,}381\cdot10^{-23}$ J/K *[mimo podklady předmětu]*
> - $T$: **teplota**, K [[12, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=42)
>
> ![](magistr/B2M34EPL/img/drift-difuze.svg)
>
> *Vlastní obrázek podle* [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40)

**📝 Vysvětlení**

**✔ Co říkají oba členy**

- **Driftový proud** $e\,n\,\mu_n\vec E$: pole táhne elektrony proti svému směru, ale jejich náboj je záporný, proto proud teče ve směru pole. Driftová rychlost má velikost $v_n = \mu_nE$ [[12, s. 41]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=41).
- **Difúzní proud** $e\,D_n\,\nabla n$: elektrony se samy přesouvají z místa s větší koncentrací tam, kde je jich méně, i bez pole. Protože jsou záporné, proud teče opačně, tedy ve směru růstu $n$. *[mimo podklady předmětu]*
- **Pohyblivost** $\mu_n = e\tau_n/m_n^*$: $\tau_n$ je relaxační doba (střední doba mezi srážkami) a $m_n^*$ efektivní hmotnost elektronu [[12, s. 41]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=41).

**✔ Příklad: difúzní koeficient křemíku při 300 K** *[vlastní výpočet]*

$\mu_n \approx 1400$ cm²/(V·s), $k_BT/e \approx 0{,}0259$ V. *[mimo podklady předmětu]* Einsteinův vztah [[12, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=42):

$$D_n = \mu_n\,\frac{k_BT}{e}$$

Dosazení *[vlastní výpočet]*

$$D_n = 1400\cdot0{,}0259$$

**Výsledek** *[vlastní výpočet]*

$$D_n \approx 36\ \mathrm{cm^2/s}$$

**✔ Další značky v textu níže**

- $E_{Fn}$: **kvazifermiho hladina elektronů**, obdoba Fermiho hladiny mimo rovnováhu. *[mimo podklady předmětu]*
- $p$, $\mu_p$, $D_p$, $\vec j_p$: totéž pro **díry** [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40). Difúzní člen má minus, protože díra má kladný náboj a proud teče ve směru jejího pohybu. *[mimo podklady předmětu]*
- $T_e$, $T_L$: **teplota elektronů** a **teplota mřížky** [[12, s. 37]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=37).

**✔ Shrnutí**

Drift-difúzní aproximace [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40):
$$\vec j_n = e\,n\,\mu_n\vec E + e\,D_n\,\nabla n$$
(driftová + difúzní složka) [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40), Einsteinův vztah $D_n = \mu_n k_BT/e$ [[12, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=42). Ekvivalentně pomocí kvazifermiho hladiny: $\vec j_n = n\,\mu_n\nabla E_{Fn}$ *[vlastní odvození]*. Pro díry: $\vec j_p = e\,p\,\mu_p\vec E - e\,D_p\nabla p$ [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40).

Obecně z Boltzmannovy rovnice vychází ještě třetí člen s gradientem teploty elektronů $\nabla T_e$ (Soretův koeficient) [[12, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=39); v drift-difúzní aproximaci je $T_e = T_L$ = konst., takže **odpadá** [[12, s. 37]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=37), [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40).

**Zdroje k otázce**

- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=35), [[12, s. 37]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=37), [[12, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=39), [[12, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=40), [[12, s. 41]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=41), [[12, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=42)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 60: Napište Poissonovu rovnici, co vyjadřuje

> **⚡ Rychlá odpověď**
>
> $$\nabla\cdot(\varepsilon\nabla\psi) = -\rho = -e\,(p - n + N_D^+ - N_A^-)$$
> Vyjadřuje vztah mezi rozložením **prostorového náboje** (volné nosiče a ionizované příměsi) a **elektrostatickým potenciálem** [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34).

>
> **Co znamenají značky**
>
> - $\nabla\cdot$: **divergence** (div), kolik pole z daného místa vychází [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $\nabla\psi$: **gradient potenciálu** (grad), směr a strmost jeho růstu, V/m [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $\psi$: **elektrostatický potenciál**, V, na slidech $\phi$ [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $\varepsilon$: **permitivita** materiálu, $\varepsilon = \varepsilon_0\varepsilon_r$, F/m [[12, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=35)
> - $\rho$: **hustota prostorového náboje**, náboj v jednotce objemu, C/m³ [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $e$: **elementární náboj**, $1{,}602\cdot10^{-19}$ C, bere se kladně *[mimo podklady předmětu]*
> - $p$: **koncentrace děr**, m⁻³, kladný náboj [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $n$: **koncentrace elektronů**, m⁻³, záporný náboj [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $N_D^+$: **koncentrace ionizovaných donorů**, m⁻³. Donor odevzdal elektron, zůstal kladný [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
> - $N_A^-$: **koncentrace ionizovaných akceptorů**, m⁻³. Akceptor přijal elektron, je záporný [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)
>
> ![](magistr/B2M34EPL/img/poisson-pn.svg)
>
> *Vlastní obrázek podle* [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34)

**📝 Vysvětlení**

**✔ Co rovnice říká**

- **Pravá strana** sčítá náboje v daném místě: kladné ($p$, $N_D^+$) s plusem, záporné ($n$, $N_A^-$) s minusem [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34).
- **Levá strana** říká, jak se kvůli nim ohýbá průběh potenciálu. *[mimo podklady předmětu]*
- **Kde je náboj nulový** a permitivita stálá, je pole konstantní. Takový je v rovnováze neutrální polovodič daleko od přechodu, tam je pole nulové. *[mimo podklady předmětu]*
- **Příklad, přechod PN:** v ochuzené oblasti chybí volné nosiče a zůstanou jen ionty $N_D^+$ a $N_A^-$. Jejich náboj vytvoří vestavěné pole. *[mimo podklady předmětu]*
- $\vec D$ ve výchozí Maxwellově rovnici je **elektrická indukce**, C/m² [[12, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=32).

**✔ Shrnutí**

Pro homogenní $\varepsilon$ platí $\nabla^2\psi = -\rho/\varepsilon$, pole je $\vec E = -\nabla\psi$ [[12, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=33), [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34). Vyplývá z Maxwellovy rovnice $\operatorname{div}\vec D = \rho$ [[12, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=32), [[12, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=33). Vyjadřuje vztah mezi **rozložením prostorového náboje** (volné nosiče + ionizované příměsi) a **elektrostatickým potenciálem/polem** v polovodiči [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34) – spolu s rovnicemi kontinuity tvoří základ simulace součástek [[12, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=35), [[12, s. 36]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=36).

**Zdroje k otázce**

- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=32), [[12, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=33), [[12, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=34), [[12, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=35), [[12, s. 36]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 61: Čím je určena poloha Fermiho hladiny ve vlastním polovodiči

> **⚡ Rychlá odpověď**
>
> Podmínkou neutrality $n = p$. Fermiho hladina leží **téměř uprostřed zakázaného pásu**, malý posun určuje poměr efektivních hmotností a teplota [[11, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13):
> $$E_F = \frac{E_c + E_v}{2} + \frac34k_BT\ln\frac{m_p^*}{m_n^*}$$
>
> ![](magistr/B2M34EPL/img/ef-vlastni.svg)
>
> *Vlastní obrázek podle* [[11, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13)

**📝 Vysvětlení**

**✔ Odvození krok za krokem**

**1. Neutralita:** elektronů je stejně jako děr [[11, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13)

$$n = p$$

**2. Dosadím koncentrace** [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)

$$N_c\,e^{-(E_c-E_F)/k_BT} = N_v\,e^{-(E_F-E_v)/k_BT}$$

**3. Zlogaritmuji a vyjádřím $E_F$** *[vlastní výpočet]*

$$E_F = \frac{E_c+E_v}{2} + \frac{k_BT}{2}\ln\frac{N_v}{N_c}$$

**4. Hustoty stavů závisí na hmotnostech** [[11, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=12)

$$\frac{N_v}{N_c} = \left(\frac{m_p^*}{m_n^*}\right)^{3/2}$$

**Výsledek** [[11, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13)

$$E_F = \frac{E_c+E_v}{2} + \frac34\,k_BT\ln\frac{m_p^*}{m_n^*}$$

**Značky**

- $E_c$, $E_v$: hrany vodivostního a valenčního pásu, eV [[11, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=12)
- $N_c$, $N_v$: efektivní hustoty stavů, m⁻³ [[11, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=12)
- $m_n^*$, $m_p^*$: efektivní hmotnosti elektronů a děr [[11, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=12)
- $k_BT$: tepelná energie, při 300 K 0,0259 eV *[mimo podklady předmětu]*

**✔ Příklad: křemík při 300 K**

Hmotnosti pro hustotu stavů $m_n^* = 1{,}08\,m_0$ a $m_p^* = 0{,}81\,m_0$. *[mimo podklady předmětu]* Posun od středu *[vlastní výpočet]*:

$$\Delta E = 0{,}75\cdot0{,}0259\cdot\ln\frac{0{,}81}{1{,}08}$$

**Výsledek** *[vlastní výpočet]*

$$\Delta E \approx -0{,}006\ \mathrm{eV}$$

Proti šířce pásu 1,12 eV je to zanedbatelné, $E_F$ je prakticky uprostřed. *[vlastní výpočet]*

**✔ Pozor na slide**

Na slidu [[11, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13) chybí v prvním tvaru u $k_BT\ln(N_v/N_c)$ činitel ½. Že tam patří, plyne z $N_{c,v}\sim (m^*)^{3/2}$ [[11, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=12) a z druhého tvaru s ¾ na témže slidu. *[vlastní úvaha]*

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11), [[11, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=12), [[11, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 62: Co jsou to kvazifermiho hladiny

> **⚡ Rychlá odpověď**
>
> Oddělené Fermiho hladiny pro elektrony ($E_{Fn}$) a díry ($E_{Fp}$), které popisují jejich koncentrace v **nerovnovážném stavu** (injekce, osvětlení, napětí) [[11, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=33), [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5):
> $$np = n_i^2\exp\frac{E_{Fn} - E_{Fp}}{k_BT}$$
> V rovnováze splynou: $E_{Fn} = E_{Fp} = E_F$ [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5).
>
> ![](magistr/B2M34EPL/img/kvazifermi.svg)
>
> *Vlastní obrázek podle* [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5)

**📝 Vysvětlení**

V **nerovnovážném stavu** (injekce, osvětlení, přiložené napětí) už nelze koncentrace popsat jednou Fermiho hladinou [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5). Elektrony ve vodivostním pásu a díry ve valenčním pásu jsou ale každé zvlášť v rovnováze (rychlá relaxace uvnitř pásu) *[mimo podklady předmětu]* → zavádí se zvlášť $E_{Fn}$ a $E_{Fp}$ [[11, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=33):
$$n = N_c\exp\frac{E_{Fn} - E_c}{k_BT}$$
$$p = N_v\exp\frac{E_v - E_{Fp}}{k_BT}$$

**Součin obou koncentrací** *[vlastní odvození]*

$$np = N_cN_v\,e^{-(E_c-E_v)/k_BT}\cdot e^{(E_{Fn}-E_{Fp})/k_BT}$$

První část je $n_i^2$ *[mimo podklady předmětu]*, proto

$$np = n_i^2\exp\frac{E_{Fn} - E_{Fp}}{k_BT}$$

**✔ Příklad**

Hladiny jsou rozdělené o 0,6 eV při 300 K. *[zvolené hodnoty]* *[vlastní výpočet]*

$$\frac{np}{n_i^2} = \exp\frac{0{,}6}{0{,}0259}$$

**Výsledek** *[vlastní výpočet]*

$$\frac{np}{n_i^2} \approx 1{,}2\cdot10^{10}$$

V rovnováze $E_{Fn} = E_{Fp} = E_F$ [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5). Gradient kvazifermiho hladiny je hnací síla proudu: $\vec j_n = n\mu_n\nabla E_{Fn}$ *[vlastní odvození]*.

Vzorce pro $n$ a $p$: [[11, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=33) (zde pro nedegenerovaný polovodič, $\gamma = 1$), součin $np$ je z nich *[vlastní odvození]*.

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=33)
- [13] *Generace a rekombinace*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 63: Napište difúzní rovnici pro nadbytečné elektrony v polovodiči typu P

> **⚡ Rychlá odpověď**
>
> $$\frac{\partial\Delta n_p}{\partial t} = D_n\frac{\partial^2\Delta n_p}{\partial x^2} - \frac{\Delta n_p}{\tau_n} + G$$
> Členy vpravo: difúze, rekombinace, generace [[13, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48). Ustálené řešení bez generace [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49):
> $$\Delta n_p(x) = \Delta n_p(0)\,e^{-x/L_n}$$
> $$L_n = \sqrt{D_n\tau_n}$$
> $L_n$ je difúzní délka [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49).
>
> ![](magistr/B2M34EPL/img/difuzni-delka.svg)
>
> *Vlastní obrázek podle* [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)

**📝 Vysvětlení**

**✔ Odkud se rovnice vezme**

Změna počtu elektronů v malém objemu = co přiteče difúzí, minus co zrekombinuje, plus co vznikne. Vychází z rovnice kontinuity a rovnice pro proud, bez elektrického pole [[13, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48).

**✔ Co znamenají značky**

- $\Delta n_p$: nadbytečné elektrony v typu P, rozdíl $n_p - n_{p0}$, m⁻³ [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5)
- $D_n$: difúzní koeficient elektronů, m²/s [[13, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48)
- $\tau_n$: doba života elektronů, s [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7)
- $G$: rychlost generace, m⁻³s⁻¹ [[13, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48)
- $L_n$: difúzní délka, m [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)

**✔ Ustálený stav krok za krokem**

**1. Nic se nemění v čase a nic nevzniká** [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)

$$0 = D_n\frac{d^2\Delta n_p}{dx^2} - \frac{\Delta n_p}{\tau_n}$$

**2. Upravím** *[vlastní výpočet]*

$$\frac{d^2\Delta n_p}{dx^2} = \frac{\Delta n_p}{D_n\tau_n}$$

**3. Řešení, které daleko klesne k nule** [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49) (na slidu pro díry v typu N)

$$\Delta n_p(x) = \Delta n_p(0)\,e^{-x/L_n}$$

**4. Difúzní délka** [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)

$$L_n = \sqrt{D_n\tau_n}$$

**✔ Příklad: křemík**

$D_n = 36$ cm²/s (ot. 59), $\tau_n = 1$ µs. *[zvolené hodnoty]* *[vlastní výpočet]*

$$L_n = \sqrt{36\cdot10^{-6}}$$

**Výsledek** *[vlastní výpočet]*

$$L_n = 6\cdot10^{-3}\ \mathrm{cm} = 60\ \text{µm}$$

**Zdroje k otázce**

- [13] *Generace a rekombinace*: [[13, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=5), [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7), [[13, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=48), [[13, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=49)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 64: Na čem závisí rychlost fononové rekombinace elektronů v polovodiči typu P

> **⚡ Rychlá odpověď**
>
> Rychlost a doba života [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12):
> $$R = \frac{\Delta n}{\tau_n} = \sigma_n\,v_{th}\,N_t\,\Delta n$$
> $$\tau_n = \frac{1}{\sigma_n\,v_{th}\,N_t}$$
> Rychlost je přímo úměrná každému ze čtyř činitelů [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12). Limituje ji záchyt **minoritních elektronů** na rekombinačních centrech [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8), [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12). Vzorec platí pro slabou injekci a hluboká centra [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13).
>
> **Co znamenají značky**
>
> - $R$: **rychlost rekombinace**, počet rekombinací v jednotce objemu za sekundu, m⁻³s⁻¹ [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7)
> - $\Delta n$: **nadbytečná koncentrace elektronů**, o kolik je jich víc než v rovnováze, m⁻³ [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7)
> - $\tau_n$: **doba života elektronů**, střední doba do rekombinace, s [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)
> - $\sigma_n$: **záchytný průřez pro elektrony**, jak velký terč centrum pro elektron tvoří, m², na slidu „srážkový průřez“ [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)
> - $v_{th}$: **tepelná rychlost elektronů**, roste s teplotou, m/s, na slidu $v_{term}$ [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)
> - $N_t$: **koncentrace rekombinačních center**, m⁻³ [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)
>
> ![](magistr/B2M34EPL/img/srh-typ-p.svg)
>
> *Vlastní obrázek podle* [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)

**📝 Vysvětlení**

**✔ Co vzorec říká**

- Elektron letí rychlostí $v_{th}$ a za sekundu projde objem $\sigma_nv_{th}$. V něm je $\sigma_nv_{th}N_t$ center, tolikrát za sekundu by se zachytil. Převrácená hodnota je doba života $\tau_n$. *[mimo podklady předmětu]*
- **Víc center** znamená kratší dobu života a rychlejší rekombinaci [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12).
- **Využití:** rychlé diody se záměrně dotují zlatem nebo platinou, aby měly krátkou dobu života. *[mimo podklady předmětu]*
- $E_t$ v textu níže je **energie hladiny centra** v zakázaném pásu, eV [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12).

**✔ Příklad: doba života**

$\sigma_n = 10^{-15}$ cm², $v_{th} = 10^7$ cm/s, $N_t = 10^{14}$ cm⁻³. *[zvolené hodnoty]* *[vlastní výpočet]*

$$\tau_n = \frac{1}{10^{-15}\cdot10^7\cdot10^{14}}$$

**Výsledek** *[vlastní výpočet]*

$$\tau_n = 10^{-6}\ \mathrm{s} = 1\ \mathrm{µs}$$

**✔ Shrnutí**

Fononová (SRH) rekombinace přes rekombinační centra. V P-typu při slabé injekci limituje **záchyt minoritních elektronů** [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13) (na slidu pro typ N):
$$R = \frac{\Delta n}{\tau_n}$$
$$\tau_n = \frac{1}{\sigma_n\,v_{th}\,N_t}$$
Závisí tedy na **koncentraci rekombinačních center $N_t$**, jejich **záchytném průřezu pro elektrony $\sigma_n$**, **tepelné rychlosti $v_{th}$** (teplotě) [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), na **nadbytečné koncentraci elektronů $\Delta n$** [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7) a na **energetické poloze centra $E_t$** (nejúčinnější jsou hluboká centra blízko středu zakázaného pásu, např. Au v Si) [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13).

**Zdroje k otázce**

- [13] *Generace a rekombinace*: [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7), [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8), [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 65: Jak se liší vliv pastí od vlivu rekombinačních center v polovodiči

> **⚡ Rychlá odpověď**
>
> - **Past:** nosič zachytí a po čase ho **uvolní zpět** do téhož pásu; nosič nezaniká, jen se zpozdí. Hladina leží blíž jednomu pásu a komunikuje jen s ním [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10).
> - **Rekombinační centrum:** zachytí elektron i díru, **pár zanikne**; zkracuje dobu života. Hluboké hladiny u středu zakázaného pásu [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10).
>
> ![](magistr/B2M34EPL/img/slide-pasti-centra.png)
>
> *Převzato z* [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10)

**📝 Vysvětlení**

Obojí jsou hladiny v zakázaném pásu [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8). Rozhoduje poměr rychlosti, s jakou zachycený elektron rekombinuje s dírou ($R_p$), a rychlosti, s jakou je znovu emitován do vodivostního pásu ($G_n$): $K = R_p/G_n$ [[13, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=9).  
- **Past** ($K < 1$ [[13, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=9)): nosič je zachycen a po čase **uvolněn zpět** do téhož pásu [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8). Nosiče nezanikají, jen se zpožďují, což zpomalí přechodové děje *[mimo podklady předmětu]*. Elektronová past leží v horní polovině zakázaného pásu, děrová v dolní [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10).  
- **Rekombinační centrum** ($K > 1$ [[13, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=9)): zachytí elektron i díru, **pár zanikne** a zkrátí se doba života [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8), [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12). Je to hluboká hladina, nejúčinnější blízko středu zakázaného pásu [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10), [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12).
- **Mělké hladiny** ($E_C - E_D \sim k_BT$) jsou běžné příměsi, donory a akceptory. Pasti i centra patří mezi hluboké hladiny ($E_C - E_T \gg k_BT$) [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10).

**Zdroje k otázce**

- [13] *Generace a rekombinace*: [[13, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=8), [[13, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=9), [[13, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=10), [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 66: Co je to Augerova rekombinace

> **⚡ Rychlá odpověď**
>
> **Třičásticový** proces: energie uvolněná rekombinací elektronu s dírou se předá **třetímu nosiči** [[13, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22). Rychlost $R = C_nn^2p + C_pnp^2$ [[13, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=24), uplatní se proto při silné dotaci nebo injekci. Opačný proces je nárazová ionizace [[13, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22).
>
> ![](magistr/B2M34EPL/img/auger.svg)
>
> *Vlastní obrázek podle* [[13, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22)

**📝 Vysvětlení**

**Třičásticový** proces: elektron rekombinuje s dírou a uvolněnou energii (~$E_g$) **předá třetímu nosiči** (elektronu nebo díře) [[13, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22), který se dostane vysoko do pásu a energii pak ztratí srážkami (teplo) [[13, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=23). Rychlost $R_{Auger} = C_n n^2p + C_p np^2$ [[13, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=24) – roste se **třetí mocninou koncentrace**, proto je významná při **silné dotaci** nebo **silné injekci/excitaci** (emitory, lasery). Opačný proces k **nárazové ionizaci** [[13, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22).

**Zdroje k otázce**

- [13] *Generace a rekombinace*: [[13, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=22), [[13, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=23), [[13, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=24)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 67: Proč dochází k povrchové rekombinaci

> **⚡ Rychlá odpověď**
>
> Povrch přerušuje periodicitu krystalu. **Nenasycené vazby** [[13, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=21) a nečistoty vytvoří povrchové stavy v zakázaném pásu, které působí jako rekombinační centra. Popisuje se rychlostí povrchové rekombinace $s$ [[13, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20), potlačuje se pasivací (SiO₂) *[mimo podklady předmětu]*.
>
> ![](magistr/B2M34EPL/img/povrchove-stavy.svg)
>
> *Vlastní obrázek podle* [[13, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20), [[13, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=21)

**📝 Vysvětlení**

Na povrchu je přerušena periodicita krystalu → **nenasycené (volné) vazby** [[13, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=21), adsorbované nečistoty a poruchy vytvoří velké množství **povrchových stavů** s energiemi v zakázaném pásu (spojité rozložení) *[mimo podklady předmětu]*. Ty působí jako SRH rekombinační centra [[13, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20). Popisuje se **rychlostí povrchové rekombinace** $s$ (cm/s) [[13, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20): tok nosičů do povrchu $= s\cdot\Delta n$. Snižuje se **pasivací** povrchu (SiO₂, H-terminace) *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [13] *Generace a rekombinace*: [[13, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=20), [[13, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=21)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 68: Jaký vztah platí pro koncentrace elektronů a děr v nedegenerovaném polovodiči a proč

> **⚡ Rychlá odpověď**
>
> $$n_0\,p_0 = n_i^2 = N_cN_v\exp\left(-\frac{E_g}{k_BT}\right)$$
> V nedegenerovaném polovodiči platí Maxwellova-Boltzmannova statistika a v součinu $n_0p_0$ se **$E_F$ vykrátí**. Součin proto nezávisí na dotaci, jen na materiálu a teplotě [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19).

>
> **Proč fyzikálně:** páry elektron-díra stále vznikají teplem a zanikají rekombinací. Vznik závisí jen na teplotě a materiálu, zánik je úměrný součinu $n\,p$ [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7). V rovnováze jsou obě rychlosti stejné, proto je součin $n_0p_0$ daný. Když dotací přibude elektronů, díry častěji rekombinují a ubude jich ve stejném poměru. *[mimo podklady předmětu]*

**📝 Vysvětlení**

**✔ Proč to platí fyzikálně**

1. **Vznik párů (generace):** teplo občas vytrhne elektron z vazby, vznikne volný elektron a díra. Kolik jich za sekundu vznikne, záleží na teplotě a šířce zakázaného pásu $E_g$. Na dotaci skoro nezáleží, protože příměsí je proti atomům křemíku velmi málo, např. 1 na 5 milionů při $10^{16}$ cm⁻³. *[mimo podklady předmětu]*
2. **Zánik párů (rekombinace):** elektron se musí potkat s dírou. Čím víc je elektronů a čím víc děr, tím častěji se to stane, rychlost je $R = r\,n\,p$ [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7), kde $r$ je koeficient rekombinace.
3. **Rovnováha:** kolik párů vznikne, tolik jich zanikne: $G = r\,n_0p_0$, tedy $n_0p_0 = G/r$. Pravá strana závisí jen na teplotě a materiálu, značí se $n_i^2$. *[mimo podklady předmětu]*

**✔ Co se stane po dotaci donory**

Donory přidají elektrony. Díry se s nimi potkávají častěji a rekombinují rychleji, než vznikají, takže jich ubývá. Ustálí se to, až je součin $n_0p_0$ zase stejný. *[mimo podklady předmětu]*

- **Čistý křemík při 300 K:** $n_0 = p_0 = n_i \approx 10^{10}$ cm⁻³. *[mimo podklady předmětu]*
- **S donory $N_D = 10^{16}$ cm⁻³:** $n_0 \approx 10^{16}$ cm⁻³. *[mimo podklady předmětu]*

Koncentrace děr *[vlastní výpočet]*

$$p_0 = \frac{n_i^2}{n_0}$$

$$p_0 = \frac{(10^{10})^2}{10^{16}}$$

**Výsledek** *[vlastní výpočet]*

$$p_0 = 10^4\ \mathrm{cm^{-3}}$$

Elektronů je milionkrát víc, děr milionkrát méně. *[vlastní výpočet]*

**✔ Totéž pohledem přes Fermiho hladinu**

Elektrony musí překonat vzdálenost $E_c - E_F$, díry $E_F - E_v$ [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11). Dotace posune $E_F$ blíž k jednomu pásu a o stejný kus dál od druhého. Součet obou vzdáleností je vždy $E_g$, proto se součin $n_0p_0$ nezmění. *[vlastní úvaha]*

**✔ Kdy to neplatí**

- **Mimo rovnováhu** (osvětlení, proud přes přechod PN): páry přibývají i jinak než teplem, $np \neq n_i^2$ [[13, s. 4]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=4).
- **V degenerovaném polovodiči:** elektronů je tolik, že si překážejí kvůli Pauliho principu. Neplatí Maxwellova-Boltzmannova statistika a $E_F$ se v součinu nevykrátí. *[mimo podklady předmětu]*

**✔ Odvození krok za krokem**

**1. Koncentrace elektronů**, Maxwellova-Boltzmannova statistika [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10), [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)

$$n_0 = N_c\,e^{-(E_c-E_F)/k_BT}$$

**2. Koncentrace děr** [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)

$$p_0 = N_v\,e^{-(E_F-E_v)/k_BT}$$

**3. Součin:** exponenty se sečtou a $E_F$ se vykrátí [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19)

$$n_0p_0 = N_cN_v\,e^{-(E_c-E_v)/k_BT}$$

**Výsledek** (zákon působících hmot), $E_g = E_c - E_v$ [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19)

$$n_0p_0 = n_i^2 = N_cN_v\,e^{-E_g/k_BT}$$

- $N_c$, $N_v$: efektivní hustoty stavů, cm⁻³ [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)
- $E_c$, $E_v$: hrany pásů, eV [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11)
- $n_i$: vlastní koncentrace nosičů, cm⁻³ [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19)

Maxwellova-Boltzmannova statistika smí nahradit Fermiho-Diracovu, jen když je polovodič nedegenerovaný [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8). Vztah platí jen v termodynamické rovnováze [[13, s. 4]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=4).

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=8), [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10), [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19)
- [13] *Generace a rekombinace*: [[13, s. 4]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=4), [[13, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 69: Nakreslete průběh závislosti pohyblivosti elektronů na koncentraci příměsí v křemíku pro 300 K

> **⚡ Rychlá odpověď**
>
> Při nízké dotaci konstantní **~1400 cm²/Vs** [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3), [[12, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=45), [[12, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48) (rozptyl na fononech). Nad ~$10^{16}$ cm⁻³ klesá kvůli **rozptylu na ionizovaných příměsích** až k ~100 cm²/Vs při $10^{19}$ cm⁻³ [[12, s. 47]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=47), [[12, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48). Vodorovná osa (koncentrace) je logaritmická.
>
> ![](magistr/B2M34EPL/img/slide-2026-pohyblivost-dotace.png)
>
> *Převzato z* [[12, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48)

**📝 Vysvětlení**

Při nízké dotaci (< asi $10^{15}$ cm⁻³) je pohyblivost elektronů v Si konstantní, **1417 cm²/Vs** při 300 K [[12, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=45), a omezuje ji rozptyl na fononech [[12, s. 46]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=46). Vyšší dotace znamená víc ionizovaných příměsí [[12, s. 47]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=47). Nad ~$10^{16}$ cm⁻³ proto pohyblivost klesá, při $10^{19}$ cm⁻³ na ~100 cm²/Vs [[12, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48). Díry začínají na 470 cm²/Vs [[12, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=45). Závislost popisuje Arorův model $\mu = \mu_{min} + \dfrac{\mu_d}{1 + (N/N_0)^{A}}$ [[12, s. 47]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=47).

Vlivy se skládají podle **Matthiessenova pravidla** $\dfrac1\mu = \sum_i\dfrac1{\mu_i}$ [[12, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=44). S teplotou: rozptyl na příměsích $\mu_I \sim T^{3/2}/N_i$ (nízké $T$), na fononech $\mu_L \sim T^{-3/2}$ (vysoké $T$) → pohyblivost má maximum [[12, s. 46]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=46).

**Zdroje k otázce**

- [10] *Pásový model polovodičů*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3)
- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=44), [[12, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=45), [[12, s. 46]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=46), [[12, s. 47]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=47), [[12, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=48)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 70: Na čem závisí rychlost fononové rekombinace elektronů v polovodiči typu N

> **⚡ Rychlá odpověď**
>
> Limituje ji záchyt **minoritních děr**, protože centra jsou elektrony téměř stále obsazená [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13):
> $$R = \frac{\Delta p}{\tau_p}$$
> $$\tau_p = \frac{1}{\sigma_pv_{th}N_t}$$
> Závisí na $\Delta p$, koncentraci center $N_t$, záchytném průřezu pro díry $\sigma_p$, tepelné rychlosti $v_{th}$ a energetické poloze centra [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13).
>
> ![](magistr/B2M34EPL/img/srh-typ-n.svg)
>
> *Vlastní obrázek podle* [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13)

**📝 Vysvětlení**

V N-typu jsou elektrony **majoritní** – rekombinační centra jsou jimi téměř stále obsazená, takže rychlost SRH rekombinace je limitována **záchytem minoritních děr** [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13):
$$R = \frac{\Delta p}{\tau_p}$$
$$\tau_p = \frac{1}{\sigma_p\,v_{th}\,N_t}$$
Závisí na **koncentraci center $N_t$**, **záchytném průřezu pro díry $\sigma_p$**, **tepelné rychlosti** (teplotě), **nadbytečné koncentraci minoritních děr $\Delta p$** (= nadbytečných elektronů) [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13) a **energetické poloze $E_t$** centra [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12). Na koncentraci majoritních elektronů při slabé injekci prakticky nezávisí [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13).

**Zdroje k otázce**

- [13] *Generace a rekombinace*: [[13, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=12), [[13, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P10-generace-rekombinace.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 71: Čím se liší nedegenerovaný a degenerovaný polovodič

> **⚡ Rychlá odpověď**
>
> - **Nedegenerovaný:** $E_F$ leží v zakázaném pásu dál než ~$4k_BT$ od okrajů pásů [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5); stačí Maxwellova-Boltzmannova statistika [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10), platí $np = n_i^2$ [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19).
> - **Degenerovaný:** silná dotace (~$10^{19}$ cm⁻³), $E_F$ je u okraje pásu nebo přímo v pásu; nutná Fermiho-Diracova statistika [[11, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20), chová se skoro jako kov *[mimo podklady předmětu]*.
>
> ![](magistr/B2M34EPL/img/degenerovany.svg)
>
> *Vlastní obrázek podle* [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5)

**📝 Vysvětlení**

- **Nedegenerovaný:** $E_F$ leží v zakázaném pásu dál než ~$4k_BT$ (asi 0,1 eV při 300 K) od okrajů pásů [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5). Lze použít **Maxwellovu-Boltzmannovu** statistiku [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10), $n = N_c e^{-(E_c - E_F)/kT}$ [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11), platí $np = n_i^2$ [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19).  
- **Degenerovaný:** velmi silná dotace (~$10^{19}$ cm⁻³ a víc), $E_F$ je blízko okraje pásu nebo **přímo v pásu** *[mimo podklady předmětu]*. Je nutná **Fermiho-Diracova** statistika s Fermiho integrálem $F_{1/2}$ [[11, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20). Příměsové hladiny se rozšíří a splynou s pásem, tím se zúží $E_g$ (bandgap narrowing) [[12, s. 53]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=53), [[12, s. 54]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=54). Polovodič se chová skoro jako kov *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [11] *Nosiče náboje v polovodiči*: [[11, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=10), [[11, s. 11]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=11), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=19), [[11, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P08-elektrony-a-diry.pdf&page=20)
- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=5), [[12, s. 53]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=53), [[12, s. 54]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=54)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 72: Nakreslete průběh závislosti rychlosti elektronů v GaAs na intenzitě el. pole

> **⚡ Rychlá odpověď**
>
> Lineární růst $v = \mu E$ [[12, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=51), **maximum ~$2\times10^7$ cm/s** při ~3–4 kV/cm, pak **pokles** a saturace na ~$1\times10^7$ cm/s [[12, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52). Pokles způsobí přechod elektronů z doliny $\Gamma$ do bočních dolin $L$ s velkou efektivní hmotností [[12, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52) (Gunnův jev *[mimo podklady předmětu]*).
>
> ![](magistr/B2M34EPL/img/slide-2026-rychlost-GaAs.png)
>
> *Převzato z* [[12, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52)

**📝 Vysvětlení**

Při malém poli lineární nárůst $v = \mu E$ [[12, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=51) (velká pohyblivost, 8400 cm²/Vs [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3)). Rychlost dosáhne **maxima ~$2\times10^7$ cm/s** při ~3–4 kV/cm, pak **klesá** (oblast **záporné diferenciální pohyblivosti**) *[mimo podklady předmětu]* a saturuje na ~$1\times10^7$ cm/s [[12, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52). Důvod: elektrony získají energii a přejdou z úzké doliny $\Gamma$ (malá $m^*$) do bočních dolin $L$ s velkou $m^*$ a malou pohyblivostí (**přenos mezi dolinami**, Gunnův jev) [[12, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52). Si pro srovnání roste monotónně do saturace ~$10^7$ cm/s [[12, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=51).

**Zdroje k otázce**

- [10] *Pásový model polovodičů*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P07-pasovy-model.pdf&page=3)
- [12] *Pohyb nosičů náboje v polovodiči*: [[12, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=51), [[12, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P09-transport.pdf&page=52)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 73: Jaké jsou mechanizmy polarizace dielektrika

> **⚡ Rychlá odpověď**
>
> - **Elektronová (atomová):** posun elektronového obalu vůči jádru [[14, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12).
> - **Iontová:** vzájemný posun kationtů a aniontů [[14, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12).
> - **Orientační (dipólová):** natáčení permanentních dipólů do směru pole [[14, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12); závisí na teplotě, $\alpha_o = \dfrac{p_0^2}{3k_BT}$ [[14, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=17), [[14, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=19).
>
> ![](magistr/B2M34EPL/img/slide-2026-mechanizmy-polarizace.png)
>
> *Převzato z* [[14, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12)

**📝 Vysvětlení**

**1) Posuvná polarizace**
- **Elektronová (atomová)** – deformace elektronového obalu vůči jádru, v polárních i nepolárních látkách [[14, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12), nejrychlejší (do ~$10^{15}$ Hz, UV) [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20). $\alpha_e = 4\pi\varepsilon_0R^3$ – roste s 3. mocninou poloměru atomu [[14, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=14).
- **Iontová** – vzájemný posun kationtů a aniontů (iontové krystaly, do ~$10^{13}$ Hz, IR), na teplotě nezávisí [[14, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16). $\alpha_i = \dfrac{e^2}{\omega_0^2}\left(\dfrac1m + \dfrac1M\right)$ [[14, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16).

**2) Orientační (dipólová) polarizace** – natáčení permanentních dipólů do směru pole (polární látky, H₂O, HCl) [[14, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=17), pomalejší než iontová, **silně závislá na teplotě** [[14, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=17): $\alpha_o = \dfrac{p_0^2}{3k_BT}$ [[14, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=19).

Celkem (Langevinova–Debyeova rovnice): $\alpha = \alpha_e + \alpha_i + \alpha_o$, $P = P_e + P_i + P_o$ [[14, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=19), [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20).

Další mechanismus je prostorová (mezivrstvová, Maxwellova-Wagnerova) polarizace: hromadění náboje na rozhraních a poruchách, jen při nízkých frekvencích *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [14] *Statické elektrické pole v dielektriku*: [[14, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=12), [[14, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=14), [[14, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16), [[14, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=17), [[14, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=19), [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 74: Jak závisí polarizace na frekvenci vnějšího elektrického pole

> **⚡ Rychlá odpověď**
>
> S rostoucí frekvencí **schodovitě klesá**, protože mechanismy postupně přestávají stíhat sledovat pole: nejdřív orientační (MHz–GHz), pak iontová (IR, ~$10^{13}$ Hz), nakonec elektronová (UV, ~$10^{15}$ Hz) [[14, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16), [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20).
>
> ![](magistr/B2M34EPL/img/polarizace-frekvence.svg)
>
> *Vlastní obrázek podle* [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20)

**📝 Vysvětlení**

S rostoucí frekvencí jednotlivé mechanismy **přestávají stíhat** sledovat pole a postupně mizí [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20). Relativní permitivita $\varepsilon_r(\omega)$ proto klesá **schodovitě**:

- **orientační** polarizace zmizí v oblasti UHF až mikrovln [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20), přechod je plynulý (relaxace) s maximem ztrát $\varepsilon''$ *[mimo podklady předmětu]*,
- **iontová** v infračervené oblasti [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20), kolem $10^{13}$ Hz [[14, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16), s rezonančním zákmitem [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20),
- **elektronová** v ultrafialové oblasti, také s rezonančním zákmitem [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20).

Nad UV zůstává $\varepsilon_r \to 1$. Prostorová polarizace, pokud se uplatní, mizí ještě dřív než orientační (Hz až kHz) *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [14] *Statické elektrické pole v dielektriku*: [[14, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=16), [[14, s. 20]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=20)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 75: Nakreslete hysterezní křivku feroelektrika, vyznačte významné hodnoty

> **⚡ Rychlá odpověď**
>
> Smyčka $P(E)$ pod Curieovou teplotou. Vyznačíme [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30):
> - **$P_s$** – saturační polarizace,
> - **$P_r$** – remanentní polarizace (při $E = 0$) [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30),
> - **$E_c$** – koercitivní pole (při $P = 0$) [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30),
> - panenskou křivku z počátku.
>
> <!-- pdf:obrHystereze -->
>
> ![](magistr/B2M34EPL/img/tikz-hystereze.svg)
> <!-- /pdf -->
>
> *Překresleno podle* [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30)

**📝 Vysvětlení**

Závislost polarizace $P$ na intenzitě pole $E$ je **hysterezní smyčka** (pod Curieovou teplotou). Významné hodnoty [[14, s. 25]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=25), [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30):
- **$P_s$ – saturační polarizace** (všechny dipóly orientovány stejným směrem [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30); přesně se odečítá extrapolací nasyceného úseku na $E = 0$ = spontánní polarizace) *[mimo podklady předmětu]*,
- **$P_r$ – remanentní polarizace** (při $E = 0$ po předchozí polarizaci) [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30),
- **$E_c$ – koercitivní pole** (pole potřebné ke zrušení polarizace, $P = 0$) [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30).
Při prvním zapnutí pole vychází z počátku **panenská křivka** *[mimo podklady předmětu]*. Plocha smyčky = ztráty na cyklus *[mimo podklady předmětu]*. Nad $T_C$ zaniká (paraelektrikum) [[14, s. 26]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=26), [[14, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=29). Příklady: BaTiO₃, PZT [[14, s. 26]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=26).

**Zdroje k otázce**

- [14] *Statické elektrické pole v dielektriku*: [[14, s. 25]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=25), [[14, s. 26]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=26), [[14, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=29), [[14, s. 30]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 76: Popište piezoelektrický jev

> **⚡ Rychlá odpověď**
>
> - **Přímý jev:** mechanické namáhání krystalu vytvoří polarizaci, a tím náboj na plochách: $P = d\cdot\sigma$ [[14, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32).
> - **Nepřímý jev:** přiložené elektrické pole krystal deformuje [[14, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32).
>
> Podmínkou je krystal **bez středu symetrie** [[14, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=24) (křemen *[mimo podklady předmětu]*, PZT, BaTiO₃ [[14, s. 36]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=36)).
>
> ![](magistr/B2M34EPL/img/piezo-jev.svg)
>
> *Vlastní obrázek podle* [[14, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32)

**📝 Vysvětlení**

**Přímý jev:** mechanické namáhání (tlak, tah) krystalu bez středu symetrie → posun iontů → změna polarizace [[14, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32), [[14, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=35) → na plochách vzniká **elektrický náboj/napětí**: $P = d\cdot\sigma$ ($d$ = piezoelektrický koeficient) [[14, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=33).
**Nepřímý (obrácený) jev:** přiložené elektrické pole → **mechanická deformace** krystalu [[14, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32).
Podmínka: asymetrický krystal [[14, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=24), tedy **bez středu souměrnosti** (20 z 32 bodových grup *[mimo podklady předmětu]*). Materiály: BaTiO₃, PZT [[14, s. 36]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=36), křemen, ZnO, AlN *[mimo podklady předmětu]*. Každé feroelektrikum je i piezoelektrické [[14, s. 31]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=31), naopak to neplatí *[mimo podklady předmětu]*. Využití: senzory, měniče, aktuátory [[14, s. 31]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=31), krystalové oscilátory a filtry SAW *[mimo podklady předmětu]*.

Obecně $P_i = \sum_{j=1}^{6} d_{ij}X_j$ ($j$ = 1–3 tah/tlak, 4–6 smyk) [[14, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=33); u tetragonálních krystalů (4mm) jsou nezávislé jen $d_{31}, d_{33}, d_{15}$ [[14, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=34). Nezaměňovat s **elektrostrikcí** – ta je ve všech dielektrikách a směr deformace **nezávisí na polaritě** napětí [[14, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=24).

**Zdroje k otázce**

- [14] *Statické elektrické pole v dielektriku*: [[14, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=24), [[14, s. 31]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=31), [[14, s. 32]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=32), [[14, s. 33]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=33), [[14, s. 34]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=34), [[14, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=35), [[14, s. 36]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=36)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 77: Jaké jsou mechanizmy průrazu dielektrika

> **⚡ Rychlá odpověď**
>
> - **Tepelný:** ztráty zahřívají materiál, roste vodivost i ztráty [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
> - **Lavinový (elektrický):** nárazová ionizace urychlenými elektrony [[14, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=42), [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
> - **Výbojový:** částečné výboje v dutinách erodují materiál [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
> - **Elektrolytický:** pohyb iontů a vlhkost vytvoří vodivé cesty [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
> - **Elektromechanický:** přitažlivá síla elektrod izolant stlačí [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
>
> ![](magistr/B2M34EPL/img/slide-2026-prurazy.png)
>
> *Převzato z* [[14, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=45)

**📝 Vysvětlení**

Při velmi vysoké intenzitě pole se dielektrikum stane vodivým [[14, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=42):
- **Tepelný** – ztráty zahřívají materiál → roste vodivost (iontová) → ještě víc tepla (kladná zpětná vazba) [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
- **Lavinový (elektrický)** – urychlené elektrony nárazovou ionizací uvolní další elektrony → lavina [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
- **Výbojový** – částečné výboje v dutinách/pórech postupně erodují materiál [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43) („stromečky“) [[14, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=44).
- **Elektrolytický (elektrochemický)** – pohybem iontů a vlivem vlhkosti se postupně tvoří vodivé cesty [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).
- **Elektromechanický** – elektrostatická přitažlivá síla mezi elektrodami mechanicky stlačí a ztenčí měkčí izolant [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43).

Podle doby namáhání: lavinový, elektromechanický a tepelný jsou rychlé (ns–ms, vysoká pole), výbojový a elektrolytický pomalé (až roky, nižší pole) [[14, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=45).

Elektrická pevnost závisí na homogenitě, geometrii, typu namáhání (DC/AC/puls) a okolí (vlhkost, teplota) [[14, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=42).

**Zdroje k otázce**

- [14] *Statické elektrické pole v dielektriku*: [[14, s. 42]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=42), [[14, s. 43]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=43), [[14, s. 44]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=44), [[14, s. 45]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P11-dielektrika.pdf&page=45)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 78: Jaký je vztah mezi elektrickou a tepelnou vodivostí kovů

> **⚡ Rychlá odpověď**
>
> **Wiedemannův-Franzův zákon:** náboj i teplo přenášejí volné elektrony, proto [[15, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5)
> $$\frac{\kappa}{\sigma} = L\,T$$
> Lorenzovo číslo [[15, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5):
> $$L = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2 \approx 2{,}45\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}$$

**📝 Vysvětlení**

**Wiedemannův-Franzův zákon:** v kovech přenášejí náboj i teplo hlavně **volné elektrony**, proto je poměr tepelné (elektronové) a elektrické vodivosti úměrný teplotě [[15, s. 2]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=2), [[15, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5):
$$\frac{\kappa}{\sigma} = L\,T$$
Lorenzovo číslo [[15, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5):
$$L = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2 \approx 2{,}45\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}$$
($L$ = Lorenzovo číslo) [[15, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5), [[15, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=6). Dobré elektrické vodiče jsou i dobré tepelné vodiče (Ag, Cu) [[15, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=7).

Změřené hodnoty $L$ jsou při 273 K od 2,12·10⁻⁸ (Na) do 2,64·10⁻⁸ W Ω K⁻² (Pb), tedy blízko teorii [[15, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=7). Klasický Drudeho výpočet dá $\frac32\left(\frac{k_B}{e}\right)^2$, hodnotu s $\pi^2/3$ dostaneme až se střední rychlostí [[15, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=6).

**Zdroje k otázce**

- [15] *Kovy*: [[15, s. 2]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=2), [[15, s. 5]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=5), [[15, s. 6]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=6), [[15, s. 7]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 79: Popište Harissonovu konstrukci Fermiho ploch kovů

> **⚡ Rychlá odpověď**
>
> 1. Kolem **každého bodu reciproké mřížky** opíšeme Fermiho kouli [[15, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14) o poloměru $k_F = (3\pi^2n)^{1/3}$ *[mimo podklady předmětu]*.
> 2. Body ležící uvnitř alespoň $n$ koulí patří do **$n$-té Brillouinovy zóny** (obsazené stavy v $n$-tém pásu) [[15, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14).
> 3. Části ploch přeneseme o vektory $\vec G$ do 1. zóny [[15, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=13).
>
> ![](magistr/B2M34EPL/img/slide-harrison.png)
>
> *Převzato z* [[15, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14)

**📝 Vysvětlení**

Konstrukce Fermiho ploch v **modelu téměř volných elektronů**: kolem **každého bodu reciproké mřížky** se opíše **Fermiho koule** o poloměru $k_F$ [[15, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14) (daném koncentrací valenčních elektronů, $k_F = (3\pi^2n)^{1/3}$ *[mimo podklady předmětu]*). Bod $\vec k$, který leží **uvnitř alespoň $n$ koulí, patří do $n$-té Brillouinovy zóny** (je obsazen v $n$-tém pásu) [[15, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14). Části ploch v jednotlivých zónách se pak posunutím o vektory $\vec G$ přenesou do 1. BZ (redukované schéma) [[15, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=13). Vznikají tak „kapsy“ elektronů a děr [[15, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=13), [[15, s. 15]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=15).

**Zdroje k otázce**

- [15] *Kovy*: [[15, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=13), [[15, s. 14]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=14), [[15, s. 15]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 80: Naznačte odvození Langevinova vztahu pro diamagnetickou susceptibilitu

> **⚡ Rychlá odpověď**
>
> 1. Pole $B$ vyvolá Larmorovu precesi elektronů, $\omega_L = \dfrac{eB}{2m}$ [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27).
> 2. $Z$ elektronů vytvoří proud $I = -Ze\dfrac{\omega_L}{2\pi}$ a moment $\mu = I\pi\langle\rho^2\rangle$, kde $\langle\rho^2\rangle = \tfrac23\langle r^2\rangle$ [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27).
> 3. Pro $N$ atomů v objemu [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27), [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28):
>
> $$\chi = \frac{\mu_0N\mu}{B} = -\frac{\mu_0NZe^2}{6m}\langle r^2\rangle$$
>
> ![](magistr/B2M34EPL/img/larmor-diamagnet.svg)
>
> *Vlastní obrázek podle* [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)

**📝 Vysvětlení**

**✔ Odvození krok za krokem**

**1. Larmorova precese** v poli $B$ [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)

$$\omega_L = \frac{eB}{2m}$$

**2. Proud, který $Z$ elektronů vytvoří** (náboj krát počet oběhů za sekundu) [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)

$$I = -Ze\,\frac{\omega_L}{2\pi}$$

$$I = -\frac{Ze^2B}{4\pi m}$$

**3. Magnetický moment = proud krát plocha** [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)

$$\mu = I\,\pi\langle\rho^2\rangle$$

$$\mu = -\frac{Ze^2B}{4m}\langle\rho^2\rangle$$

**4. Kulově symetrický atom:** kolmo na pole připadají dvě osy ze tří [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)

$$\langle\rho^2\rangle = \frac23\langle r^2\rangle$$

**5. Susceptibilita pro $N$ atomů v objemu** [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28)

$$\chi = \frac{\mu_0N\mu}{B}$$

**Výsledek** [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28)

$$\chi = -\frac{\mu_0NZe^2}{6m}\langle r^2\rangle$$

**Značky**

- $Z$: počet elektronů v atomu [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)
- $e$, $m$: náboj (C) a hmotnost (kg) elektronu [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)
- $\rho$: vzdálenost elektronu od osy pole, m [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)
- $r$: vzdálenost elektronu od jádra, m [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27)
- $N$: počet atomů v jednotce objemu, m⁻³ [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28)
- $\mu_0$: permeabilita vakua, H/m *[mimo podklady předmětu]*

**✔ Vlastnosti**

**Záporná** [[15, s. 26]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=26), [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28), malá (~$10^{-6}$) a **nezávislá na teplotě** – indukovaný moment působí proti poli (Lenzovo pravidlo) *[mimo podklady předmětu]*.

Na slidu [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27) chybí u výsledku minus a zlomek ⅔ je obráceně (správně $\langle\rho^2\rangle = \tfrac23\langle r^2\rangle$ *[vlastní úvaha]*). Správné znaménko má [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28).

**Zdroje k otázce**

- [15] *Kovy*: [[15, s. 26]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=26), [[15, s. 27]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=27), [[15, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=28)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 81: Uveďte Curieův zákon pro susceptibilitu paramagnetik

> **⚡ Rychlá odpověď**
>
> $$\chi = \frac{C}{T}$$
> Susceptibilita paramagnetik je kladná a **nepřímo úměrná teplotě**, protože tepelný pohyb ruší natočení magnetických momentů do směru pole [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29), [[15, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=40).
>
> ![](magistr/B2M34EPL/img/curie-zakon.svg)
>
> *Vlastní obrázek podle* [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29)

**📝 Vysvětlení**

Curieův zákon [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29):
$$\chi = \frac{C}{T}$$
Curieova konstanta [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29):
$$C = \frac{\mu_0 N\mu_{eff}^2}{3k_B}$$
Efektivní magnetický moment atomu [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29):
$$\mu_{eff} = g_J\sqrt{J(J+1)}\,\mu_B$$
Susceptibilita paramagnetika je **kladná** a **nepřímo úměrná teplotě** – tepelný pohyb ruší uspořádání permanentních magnetických momentů do směru pole [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29). (Pro feromagnetika nad $T_C$: **Curieův-Weissův** zákon $\chi = C/(T - T_C)$ [[15, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=55).)

Slide [[15, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=40) uvádí molární susceptibilitu bez $\mu_0$. Tvar výše je objemová susceptibilita v SI *[vlastní úvaha]*.

**Zdroje k otázce**

- [15] *Kovy*: [[15, s. 29]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=29), [[15, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=40), [[15, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=55)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 82: Uveďte mechanismy výměnné interakce u feromagnetických látek

> **⚡ Rychlá odpověď**
>
> - **Přímá výměna:** přímý překryv vlnových funkcí sousedních atomů [[15, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=49).
> - **Supervýměna:** přes nemagnetický aniont (O²⁻) [[15, s. 50]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=50).
> - **RKKY:** přes vodivostní elektrony [[15, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=51), dalekodosahová, osciluje se vzdáleností *[mimo podklady předmětu]*.
>
> ![](magistr/B2M34EPL/img/vymenna-interakce.svg)
>
> *Vlastní obrázek podle* [[15, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=49), [[15, s. 50]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=50), [[15, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=51)

**📝 Vysvětlení**

Výměnná interakce je kvantový jev, plyne z Pauliho principu a Coulombovy interakce *[mimo podklady předmětu]*. Popisuje ji Heisenbergův hamiltonián $\hat H = -2\sum J_{ij}\hat S_i\cdot\hat S_j$ [[15, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=48). Pro $J > 0$ je uspořádání feromagnetické, pro $J < 0$ antiferomagnetické [[15, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=52).
- **Přímá výměna** – přímý překryv vlnových funkcí sousedních atomů, krátkodosahová (3d kovy Fe, Co, Ni) [[15, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=49).  
- **Nepřímá, supervýměna (superexchange)** – zprostředkovaná nemagnetickým ligandem (např. O²⁻) mezi magnetickými ionty, v oxidech a chalkogenidech (MnO, MnS) [[15, s. 50]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=50). Často je antiferomagnetická *[mimo podklady předmětu]*.  
- **Nepřímá, RKKY** – zprostředkovaná **vodivostními elektrony**, v 4f kovech [[15, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=51). Je dalekodosahová a osciluje se vzdáleností *[mimo podklady předmětu]*.  
Kromě nich existuje dvojná výměna (double exchange) v manganitech *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [15] *Kovy*: [[15, s. 48]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=48), [[15, s. 49]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=49), [[15, s. 50]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=50), [[15, s. 51]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=51), [[15, s. 52]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=52)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 83: Jaké typy rozhraní mezi doménami se vyskytují ve feromagnetických materiálech

> **⚡ Rychlá odpověď**
>
> - **Blochova stěna:** magnetizace se stáčí v rovině stěny [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56); objemové materiály *[mimo podklady předmětu]*.
> - **Néelova stěna:** magnetizace se stáčí v rovině kolmé ke stěně [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56); tenké vrstvy *[mimo podklady předmětu]*.
>
> ![](magistr/B2M34EPL/img/slide-domenove-steny.png)
>
> *Převzato z* [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56)

**📝 Vysvětlení**

Doménová stěna je přechodová oblast, ve které se směr magnetizace postupně stáčí [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56). Je široká stovky atomových vzdáleností, šířka je kompromis mezi výměnnou a anizotropní energií *[mimo podklady předmětu]*.  
- **Blochova stěna** – magnetizace se stáčí **v rovině stěny** (rotuje kolem normály stěny) [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56) → nevznikají magnetické póly na stěně; typická pro objemové materiály *[mimo podklady předmětu]*.  
- **Néelova stěna** – magnetizace se stáčí **v rovině kolmé ke stěně** (v rovině vzorku) [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56); výhodná v **tenkých vrstvách** *[mimo podklady předmětu]*.  
Podle úhlu mezi doménami: 180° a 90° stěny [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56).

**Zdroje k otázce**

- [15] *Kovy*: [[15, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P12-kovy.pdf&page=56)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 84: Uveďte základní charakteristiky supravodivého stavu

> **⚡ Rychlá odpověď**
>
> Pod kritickou teplotou $T_c$ [[16, s. 1]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=1):
> - **nulový elektrický odpor** [[16, s. 1]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=1), [[16, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=3),
> - **ideální diamagnetismus** (Meissnerův jev, $\chi = -1$): pole je vytlačeno z objemu [[16, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=12), [[16, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=13),
> - Cooperovy páry a zakázaný pás $2\Delta$, kvantování magnetického toku $\Phi_0 = h/2e$ [[16, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=39), [[16, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=40).
>
> ![](magistr/B2M34EPL/img/supra-stav.svg)
>
> *Vlastní obrázek podle* [[16, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=3), [[16, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=13)

**📝 Vysvětlení**

Pod **kritickou teplotou $T_c$** [[16, s. 1]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=1):  
- **Ideální vodivost** – nulový stejnosměrný elektrický odpor [[16, s. 1]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=1), [[16, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=3) (perzistentní proudy *[mimo podklady předmětu]*).  
- **Ideální diamagnetismus – Meissnerův-Ochsenfeldův jev** – vnější magnetické pole je vytlačeno z objemu ($\chi = -1$), nezávisle na historii [[16, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=12), [[16, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=13) (odlišnost od pouhého ideálního vodiče); pole proniká jen do hloubky $\lambda_L$ (Londonova hloubka vniku) [[16, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=13), [[16, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=28).  
- **Cooperovy páry** a **zakázaný pás $2\Delta$** v energetickém spektru (teorie BCS) [[16, s. 37]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=37), [[16, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=39), **kvantování magnetického toku** $\Phi_0 = h/2e$ [[16, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=40), Josephsonovy jevy [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55), [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56), skok měrného tepla v $T_c$ *[mimo podklady předmětu]*.

**Zdroje k otázce**

- [16] *Supravodivost*: [[16, s. 1]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=1), [[16, s. 3]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=3), [[16, s. 12]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=12), [[16, s. 13]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=13), [[16, s. 28]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=28), [[16, s. 37]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=37), [[16, s. 39]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=39), [[16, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=40), [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55), [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 85: Na jakých veličinách závisí existence supravodivého stavu konkrétního materiálu

> **⚡ Rychlá odpověď**
>
> Na třech veličinách, žádná nesmí překročit kritickou hodnotu [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16):
> - **teplota** $T < T_c$ [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16)
> - **magnetické pole** $B < B_c(T) = B_c(0)\left[1 - (T/T_c)^2\right]$ [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16)
> - **proudová hustota** $J < J_c$ [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16)
>
> ![](magistr/B2M34EPL/img/kriticka-plocha.svg)
>
> *Vlastní obrázek podle* [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16), [[16, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=17)

**📝 Vysvětlení**

Supravodivý stav existuje jen uvnitř oblasti ohraničené třemi **kritickými parametry** (kritická plocha v prostoru $T$–$B$–$J$) [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16), [[16, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=17):  
- **teplota** $T < T_c$ [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16),  
- **magnetické pole** $B < B_c(T)$ [[16, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=22), přibližně $B_c(T) = B_c(0)\left[1 - (T/T_c)^2\right]$ *[mimo podklady předmětu]*,  
- **proudová hustota** $J < J_c$ [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16).  
Po překročení kterékoli z nich přejde materiál do normálního stavu [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16). Kritickou teplotu ovlivňuje také tlak [[16, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=9), [[16, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=10) a izotopové složení, $T_c \sim M^{-\alpha}$, kde $\alpha \approx 0{,}5$ (např. Hg) [[16, s. 38]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=38).

**Zdroje k otázce**

- [16] *Supravodivost*: [[16, s. 9]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=9), [[16, s. 10]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=10), [[16, s. 16]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=16), [[16, s. 17]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=17), [[16, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=22), [[16, s. 38]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=38)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 86: Porovnejte supravodiče 1. a 2. druhu

> **⚡ Rychlá odpověď**
>
> - **1. druhu:** většina čistých kovů (Hg, Pb, Al) [[16, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23); jedno, nízké kritické pole $H_c$ [[16, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8). Pod ním dokonalý diamagnetismus, nad ním skokem normální stav [[16, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21).
> - **2. druhu:** slitiny a sloučeniny (NbTi, Nb₃Sn, YBCO) [[16, s. 18]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=18); dvě kritická pole. Mezi $H_{c1}$ a $H_{c2}$ je **smíšený stav**, pole proniká v kvantovaných vírech [[16, s. 18]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=18), [[16, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=19). Vysoké $H_{c2}$, vhodné pro magnety [[16, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23), [[16, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=24).
>
> ![](magistr/B2M34EPL/img/supravodice-druhy.svg)
>
> *Vlastní obrázek podle* [[16, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23)

**📝 Vysvětlení**

- **1. druhu:** většina čistých kovů (Hg, Pb, Sn, Al) [[16, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23), nízká $T_c$ a nízké kritické pole $H_c$ [[16, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8). **Dokonalý diamagnetismus** až do $H_c$, pak skokem přechod do normálního stavu; proud teče jen v povrchové vrstvě [[16, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21). Prakticky se nevyužívají [[16, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8).
- **2. druhu:** slitiny a sloučeniny (NbTi, Nb₃Sn, YBCO) [[16, s. 18]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=18), z čistých kovů Nb a V *[mimo podklady předmětu]*. Dvě kritická pole: pod $H_{c1}$ je Meissnerův stav, mezi $H_{c1}$ a $H_{c2}$ **smíšený stav**, nad $H_{c2}$ normální stav [[16, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21), [[16, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=22). Ve smíšeném stavu pole proniká v **supravodivých vírech**, každý nese jedno kvantum toku $\Phi_0$ [[16, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=19). $B_{c2}$ dosahuje desítek tesla [[16, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23), proto se z nich vyrábějí dráty a cívky [[16, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=24), např. pro magnety MRI a LHC *[mimo podklady předmětu]*.

Druh určuje Ginzburgův-Landauův parametr $\kappa = \lambda/\xi$ *[mimo podklady předmětu]*: pro $\kappa < 1/\sqrt2$ jde o 1. druh [[16, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=35).

Slide [[16, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8) řadí Nb a V mezi supravodiče 1. druhu. Ve skutečnosti jsou to supravodiče 2. druhu *[mimo podklady předmětu]*. Slide [[16, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=19) píše $\Phi_0 = \hbar$, správně je $\Phi_0 = h/2e$ [[16, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=40).

![](magistr/B2M34EPL/img/slide-supravodice-I-II.png)

*Převzato z* [[16, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21)

**Zdroje k otázce**

- [16] *Supravodivost*: [[16, s. 8]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=8), [[16, s. 18]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=18), [[16, s. 19]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=19), [[16, s. 21]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=21), [[16, s. 22]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=22), [[16, s. 23]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=23), [[16, s. 24]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=24), [[16, s. 35]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=35), [[16, s. 40]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=40)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

## Otázka 87: Popište stejnosměrný a střídavý Josephsonův jev

> **⚡ Rychlá odpověď**
>
> Cooperovy páry tunelují tenkou bariérou mezi dvěma supravodiči [[16, s. 54]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=54), [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55).
> - **Stejnosměrný:** bez napětí teče supravodivý proud $I = I_c\sin\varphi$ [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55).
> - **Střídavý:** při konstantním napětí $V$ proud osciluje s frekvencí $f = \dfrac{2eV}{h}$ [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56), tj. 483,6 GHz při 1 mV *[vlastní úvaha]*.
>
> ![](magistr/B2M34EPL/img/josephson.svg)
>
> *Vlastní obrázek podle vztahů níže* *[vlastní úvaha]*

**📝 Vysvětlení**

Josephsonův přechod: dva supravodiče oddělené tenkou bariérou (izolant ~1 nm). **Cooperovy páry tunelují** a vlnové funkce na obou stranách jsou korelované (fázový rozdíl $\varphi$) [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55).  
- **Stejnosměrný jev:** **bez přiloženého napětí** teče supravodivý proud $I = I_c\sin\varphi$ až do kritického proudu $I_c$ [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55).  
- **Střídavý jev:** při **konstantním napětí $V$** proud **osciluje** [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56).

**✔ Frekvence krok za krokem**

**1. Napětí mění rozdíl fází** [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)

$$\frac{d\varphi}{dt} = \frac{2eV}{\hbar}$$

**2. Jeden kmit = změna fáze o $2\pi$** *[vlastní výpočet]*

$$f = \frac{1}{2\pi}\cdot\frac{2eV}{\hbar} = \frac{2eV}{h}$$

- $\varphi$: rozdíl fází vlnových funkcí obou supravodičů [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)
- $2e$: náboj Cooperova páru, C [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)
- $V$: napětí na přechodu, V [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)
- $h$: Planckova konstanta, $6{,}626\cdot10^{-34}$ J·s *[mimo podklady předmětu]*

**3. Dosazení pro 1 mV** *[vlastní výpočet]*

$$f = \frac{2\cdot1{,}602\cdot10^{-19}\cdot10^{-3}}{6{,}626\cdot10^{-34}}$$

**Výsledek** *[vlastní výpočet]*

$$f \approx 4{,}836\cdot10^{11}\ \mathrm{Hz} = 483{,}6\ \mathrm{GHz}$$

**✔ Využití**

SQUID (měření velmi slabých mag. polí), napěťový etalon [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56), supravodivé qubity *[mimo podklady předmětu]*.

Na slidu [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56) je 483,5 MHz při napětí 1 mV. Správně to platí pro 1 µV, při 1 mV vychází 483,6 GHz *[vlastní úvaha]*.

**Zdroje k otázce**

- [16] *Supravodivost*: [[16, s. 54]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=54), [[16, s. 55]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=55), [[16, s. 56]](pdfviewer.html?file=magistr/B2M34EPL/pdf/P13-supravodivost.pdf&page=56)

Úplné záznamy: [Seznam literatury](#doc=B2M34EPL%7Cmagistr%2FB2M34EPL%2Fliteratura.md).

