# 28 Výpisky: OTA a proudové konvejory

*Vlastní výpisky podle prezentace OTA_CCII.pdf (jen na Moodlu) a zdrojů, které v ní autoři uvádějí. Čísla v hranatých závorkách odpovídají společnému [seznamu literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Obrázky a číselné příklady jsou vlastní. Odvození jsou v [kap. 17](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F17-ota-a-gm-c.md) a [kap. 18](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F18-proudove-konvejory-cdba-cdta-coa.md).*

> **⚡ Rychlé shrnutí**
>
> - **OTA:** napětí → proud, $I_o = g_m\,\Delta U$. Bez zpětné vazby, proto rychlý, ale linearitu musí mít sám [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2).
> - **MOS pár:** odchylka do 1 % jen pro $|U_{in}|\le0{,}2\sqrt{I_{SS}/K}$, THD do 1 % pro $0{,}4\sqrt{I_{SS}/K}$ [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3).
> - **Linearizace:** degenerace, křížově vázané páry, adaptivní napájení ($k' = K/2$), třída AB [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5).
> - **Konvejor:** $U_X = U_Y$, $I_Z = \pm I_X$, $I_Y = \alpha I_X$; CCI $\alpha=1$, CCII $\alpha=0$, CCIII $\alpha=-1$ [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1).
> - **Slabé místo CCII** je odpor $R_X$ (10–50 Ω). V CMOS ho zmenší zpětná vazba nebo FVF, ale jen na nižších kmitočtech [[15, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=2), [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3).
> - **CDTA:** rozdíl dvou proudů → napětí na svorce z → proud. Se svorkou z naprázdno je to proudový operační zesilovač (COA) [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## OTA: co se po něm chce

![Symbol a model OTA](magistr/B2M31IASA/img/ota_model.svg)

*Překresleno podle: [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1)*

Skutečný OTA má na vstupech kapacity $C_i$ (asi 100 fF) a na výstupu $R_o$ a $C_o$ (100 fF až 1 pF) [[7, s. 1–2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Zesílení naprázdno je $A_0 = g_m/g_o$, obvykle $10^2$–$10^4$ [[7, s. 13]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

| Požadavek | Proč |
|---|---|
| linearita pro velký vstup, malé THD | pracuje bez zpětné vazby, nic chybu neopraví [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2) |
| nízký šum | spolu s linearitou určuje dynamický rozsah [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), *[mimo podklady předmětu]* |
| žádné dominantní vnitřní póly | kvůli rychlosti [[54, s. 181]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| velké $g_m$ | vysokofrekvenční filtry, $\omega_0 = g_m/C$ [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| malé napájení a příkon | napájení už od 0,5 V [[7, s. 12]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| ladění $g_m$ | dorovnání výroby a teploty [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2), *[mimo podklady předmětu]* |

**Příklady součástek:** OPA860 má $g_m = 95$ mS a pásmo 80 MHz [[7, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), zatímco OTA uvnitř čipu mívá jen desítky µS [[7, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 1–2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 9]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 12]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 13]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=1), [[17, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=2)
- [54] DUPUIE, S. T. a ISMAIL, M. High frequency CMOS transconductors. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[54, s. 181]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Linearita rozdílového páru

| | bipolární pár | MOS pár |
|---|---|---|
| převod | $I_o = I_0\tanh\frac{U_{in}}{2U_T}$ | $I_o = \sqrt{2I_{SS}K}\,U_{in}\sqrt{1-\frac{KU_{in}^2}{2I_{SS}}}$ |
| lineární oblast | $\pm0{,}2U_T$, asi 5 mV | $\pm0{,}2\sqrt{I_{SS}/K}$ |
| plné přepnutí | asi $\pm5U_T$, 125 mV | $\pm\sqrt{I_{SS}/K}$ |
| co s tím | $U_T$ nezměníš, zbývá degenerace | větší $I_{SS}$ nebo menší $W/L$ |

*Zdroj tabulky: [[7, s. 14–18]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 183–185]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).*

**Proč zkreslují jen liché harmonické:** pár je symetrický, takže se sudé členy ve výstupním rozdílu odečtou. Zbude hlavně třetí [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3), [[54, s. 185]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

$$
HD_3\approx\frac{K}{16I_{SS}}U_{in}^2
$$

*Zdroj: [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)*

**Daň za větší rozsah** [[54, s. 184]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md): větší $I_{SS}$ znamená větší příkon. Větší proud nebo menší $W/L$ zároveň zvýší $U_{GS}$, čímž se zmenší rozsah souhlasného napětí a víc se projeví pokles pohyblivosti.

**Příklad:** $I_{SS} = 300$ µA, $K = 1$ mA/V² → $\sqrt{I_{SS}/K} = 0{,}55$ V. Odchylka 1 % je při 0,11 V, THD 1 % při 0,22 V *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 14–18]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)
- [54] DUPUIE, S. T. a ISMAIL, M. High frequency CMOS transconductors. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[54, s. 183–185]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 184]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 185]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Kmitočtové vlastnosti

Když pár pracuje do zkratu (malá impedance v drainech), neprojeví se Millerův jev a zbude [[7, s. 19]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 187]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

$$
|g_m(p)| = g_m\left|\frac{1-p\,C_{GD}/g_m}{1+p\,R_s(C_{GS}+C_{GD})}\right|
$$

*Zdroj: [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)*

- **Pól** dělá odpor zdroje signálu $R_s$ s kapacitami hradla [[54, s. 187]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
- **Nula** $g_m/C_{GD}$ leží v **pravé** polorovině: signál projde přes $C_{GD}$ přímo na výstup a fáze se dál zpožďuje [[54, s. 187]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Příklad:** $R_s = 1$ kΩ, $C_{GS} = 100$ fF, $C_{GD} = 20$ fF, $g_m = 632$ µS. Pól a nula *[vlastní výpočet]*:

$$
f_p = \frac{1}{2\pi R_s(C_{GS}+C_{GD})} = 1{,}3\ \text{GHz}
$$

$$
f_z = \frac{g_m}{2\pi C_{GD}} = 5\ \text{GHz}
$$

V praxi proto pásmo omezí spíš kapacita na výstupu *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 19]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)
- [54] DUPUIE, S. T. a ISMAIL, M. High frequency CMOS transconductors. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[54, s. 187]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Čtyři cesty k lepší linearitě

![Degenerace a křížově vázané páry](magistr/B2M31IASA/img/ota_linearizace.svg)

*Překresleno podle: [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4); [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

1. **Degenerace.** Odpor $R$ v každém source přidá místní zpětnou vazbu: $g_m' = \frac{g_m}{1+g_mR}$, rozsah vzroste o $I_{SS}R$ ($I_{SS}$ je celkový proud páru). Obvyklejší je jeden odpor $2R$ mezi sourcy a dva zdroje s polovičním proudem, protože klidový proud pak odporem neteče [[7, s. 21]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md). Prezentace kreslí v každé větvi $R/2$; pro takové značení vychází ve vztazích $R/2$ místo $R$ (vlastní přepočet).
2. **Křížově vázané páry.** Dva různé páry se odečtou tak, aby se zrušila třetí harmonická. Zbude $g_m = g_{m1}-g_{m2}$, zaplatíš tedy proudem i šumem [[7, s. 22]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 192–193]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
3. **Adaptivní napájení.** Klidový proud roste se vstupem, $I_{SS} = I_{DC}+k'U_{in}^2$. Pro $k' = K/2$ se nelinearita vyruší, $g_m = \sqrt{2I_{DC}K}$ a rozsah vzroste $\sqrt2$krát na $\sqrt{2I_{DC}/K}$ [[7, s. 23]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 194]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
4. **Třída AB.** Zvláštní případ adaptivního napájení [[7, s. 20]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

> [!warning] Pozor na překlep
>
> Na snímku [[7, s. 23]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) chybí pod odmocninou u $U_{in}$ druhá mocnina. Správně je $I_o = \sqrt{2I_{DC}K}\,U_{in}\sqrt{1-\frac{K-2k'}{2I_{DC}}U_{in}^2}$ [[54, s. 194]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

### Proč v praxi nestačí k' = K/2

Pohyblivost nosičů s rostoucím napětím hradla klesá (parametr $\Theta$ = 0,01–0,25 V⁻¹). Tím vznikne další kubický člen a optimum se posune níž [[7, s. 24]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 195]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

$$
k'_{opt} = K\,\frac{\Theta-\frac{1}{2\sqrt2}\sqrt{K/I_{DC}}}{\Theta-\frac{1}{\sqrt2}\sqrt{K/I_{DC}}}
$$

*Zdroj: [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5)*

**Příklad** ($K = 1$ mA/V², $I_{DC} = 300$ µA) *[vlastní výpočet]*:

| $\Theta$ [V⁻¹] | $k'_{opt}/K$ |
|---|---|
| 0 | 0,50 |
| 0,1 | 0,46 |
| 0,25 | 0,38 |

### Kde vzít proud úměrný druhé mocnině

Stačí dva stejné tranzistory v saturaci buzené opačně, $+U_{in}/2$ a $-U_{in}/2$. Součet jejich proudů má lineární členy vyrušené [[54, s. 197]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md):

$$
I_{D1}+I_{D2} = 2K(U_{CM}-U_T)^2+\frac K2U_{in}^2
$$

*Vlastní odvození z: [[17, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6) (obr. 7)*

Konstantní člen je $I_{DC}$ a u $U_{in}^2$ vychází přímo potřebné $k' = K/2$. Slabinou je potlačení souhlasného signálu: změna $U_{CM}$ mění klidový proud [[54, s. 201]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) [[54, s. 197]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Vylepšení s FVF:** Ajayan a Bhat nahradili v páru s adaptivním napájením obyčejný sledovač obráceným sledovačem (flipped voltage follower) v technologii 130 nm. Podle abstraktu [[55, s. 321]](https://eprints.iisc.ac.in/27146/) tím zlepšili linearitu, zkreslení i odolnost proti rozptylu prahového napětí.

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 20]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 21]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 22]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 23]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 24]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=4), [[17, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=5), [[17, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6)
- [54] DUPUIE, S. T. a ISMAIL, M. High frequency CMOS transconductors. In: TOUMAZOU, C.; LIDGEY, F. J. a HAIGH, D. G., ed. *Analogue IC Design: The Current-Mode Approach*: [[54, s. 192–193]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 194]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 195]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 197]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[54, s. 201]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [55] AJAYAN, K. R. a BHAT, N. Linear transconductor with flipped voltage follower in 130 nm CMOS. *Analog Integrated Circuits and Signal Processing*: [[55, s. 321]](https://eprints.iisc.ac.in/27146/)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Proudové konvejory

![CCII: symbol a model](magistr/B2M31IASA/img/ccii.svg)

*Překresleno podle: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1)*

| Typ | Kdo a kdy [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2) | Proud do Y |
|---|---|---|
| CCI | Smith, Sedra 1968 | $I_Y = I_X$ |
| **CCII** | Sedra, Smith 1970 | $I_Y = 0$ |
| CCIII | Fabre 1995 | $I_Y = -I_X$ |

- Konvejor se dlouho neujal, protože se nevyráběl jako hotový obvod a výhody proti OZ nebyly zřejmé [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2).
- **AD844** je uvnitř CCII+ a sledovač napětí. Má vyvedenou svorku Z, takže poslouží i jako samotný konvejor [[56, s. 20]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=6).

### Skutečný CCII

| Parametr | Hodnota [[7, s. 29]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) | Co pokazí |
|---|---|---|
| $R_X$ | 10–50 Ω | přičte se k odporu na svorce X |
| $R_T$ | 0,5–5 MΩ | integrátor je pod $\frac{1}{2\pi R_TC}$ ztrátový |
| $C_T$ | asi 1 pF | přičte se ke kapacitě na svorce Z |

**Příklad:** integrátor s $R = 1$ kΩ a $R_X = 30$ Ω má časovou konstantu o 3 % větší. Pomůže větší $R$ *[vlastní výpočet]*.

### Jak v CMOS zmenšit odpor svorky X

1. **Zpětná vazba:** mezi Y a X je rozdílový stupeň se zesílením $A$ a za ním sledovač. Odpor sledovače se vydělí zesílením, $R_X\approx\frac{1}{g_mA}$ [[7, s. 30]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
2. **Obrácený sledovač (FVF):** sám má výstupní odpor jen $\frac{1}{g_{m7}g_{m8}r_{o7}}$ a zesílení stupně ho dál zmenší [[7, s. 31]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

![Flipped voltage follower](magistr/B2M31IASA/img/fvf.svg)

*Podle: [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3) (tranzistory M7–M9); [[17, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6)*

Z grafu [[7, s. 32]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) odečteš asi 56 dBΩ pro základní zapojení a 33 dBΩ pro zapojení s FVF, tedy zhruba **600 Ω proti 45 Ω** (odečet, přibližně). Zisk smyčky ale s kmitočtem klesá, proto $|Z_X|$ od několika MHz roste a kolem 100 MHz se výhoda ztratí [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3), [[15, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=4), *[vlastní výpočet]*.

### Varianty

| Prvek | Co umí navíc | Zdroj |
|---|---|---|
| CCII se Z+ a Z− (DO-CCII) | oba směry výstupního proudu | [[7, s. 35]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2) |
| DVCC | dva vstupy Y, $U_X = U_{Y1}-U_{Y2}$ | [[7, s. 36]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2) |
| CCCII | $R_X$ se řídí proudem, z vady je ladicí prvek | [[56, s. 18]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=4) |

**Použití:** s odporem na X a kondenzátorem na Z je CCII integrátor $\frac{1}{pCR}$ bez zpětné vazby. Ze dvou konvejorů a uzemněných R a C jde složit filtr 2. řádu s dolní, pásmovou i horní propustí najednou [[7, s. 33–34]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 29]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 30]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 31]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 32]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 33]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 33–34]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 35]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 36]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [15] *Proudové konvejory*: [[15, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=1), [[15, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=3), [[15, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CM_FB-CCII.pdf&page=4)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=6)
- [56] BIOLEK, D.; SENANI, R.; BIOLKOVÁ, V. a KOLKA, Z. Active elements for analog signal processing: classification, review, and new proposals. *Radioengineering*: [[56, s. 16]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=2), [[56, s. 18]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=4), [[56, s. 20]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## CDTA a proudový mód

![CDBA a CDTA](magistr/B2M31IASA/img/cdba_cdta.svg)

*Podle: [[7, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)*

CDTA má dva proudové vstupy p a n na virtuální zemi. Jejich rozdíl teče ze svorky z do vnější impedance $Z$ a napětí na ní převede OTA zase na proud, $I_x = g_mZ(I_p-I_n)$ [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

| Na svorce z | Vznikne | Zisk |
|---|---|---|
| impedance $Z$ | rozdílový zesilovač proudu | $g_mZ$, laditelný [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| kondenzátor | integrátor proudu | $g_m/(pC)$ [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |
| nic | proudový OZ (COA) | $\to\infty$, nastaví ho zpětná vazba [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md) |

Se zpětnou vazbou přes dělič proudu z admitancí $Y_1$, $Y_2$ má COA zisk $1+Y_1/Y_2$, který na $g_m$ nezávisí [[7, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

- **Sčítání proudů** je zadarmo, stačí spojit vodiče. **Rozvod proudu** na víc míst naopak vyžaduje další výstupy. U napětí je to přesně obráceně [[53, s. 1–2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).
- **Kopie nejsou přesné:** chyba zrcadel kolem 1 %, v CMOS běžná, může u filtrů s vícevýstupovým OTA nepřijatelně změnit charakteristiku [[56, s. 20]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=6).
- **CTTA** je totéž co CDTA, jen proud vstupní branou protéká, místo aby se odečítaly dva [[53, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

**Je proudový mód opravdu lepší?** Uvádí se větší pásmo, lepší linearita a nižší napájení, protože napěťové rozkmity jsou malé. Biolek a kol. ale upozorňují, že část těchto tvrzení nemusí mít reálný základ [[56, s. 15]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=1). U zkoušky proto řekni „za určitých podmínek“.

**Zdroje ke kapitole**

- [7] *Transkonduktanční zesilovač OTA*: [[7, s. 38]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[7, s. 39]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [53] BIOLEK, D. a GUBEK, T. Nové obvodové prvky pro zpracování signálů v proudovém módu. *Elektrorevue*: [[53, s. 1–2]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 3]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 4]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md), [[53, s. 6]](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md)
- [56] BIOLEK, D.; SENANI, R.; BIOLKOVÁ, V. a KOLKA, Z. Active elements for analog signal processing: classification, review, and new proposals. *Radioengineering*: [[56, s. 15]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=1), [[56, s. 20]](https://www.radioeng.cz/fulltexts/2008/08_04a_015_032.pdf#page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

