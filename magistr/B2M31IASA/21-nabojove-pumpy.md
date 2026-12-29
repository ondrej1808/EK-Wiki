# 21 Nábojové pumpy

Zkouškové odpovědi: [otázky 32–34](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

Nábojová pumpa zvyšuje (nebo obrací) napětí **jen kondenzátory a spínači**, bez cívky. Použití: programování pamětí EPROM a flash (10–15 V), budiče horních spínačů, vnitřní zvýšené napětí rail-to-rail OZ (kapitola 10) [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1), [[28, s. 6]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=6), *[mimo podklady předmětu]*.

## Zdvojovač napětí

![Zdvojovač napětí](magistr/B2M31IASA/img/np_zdvojovac.svg)

*Podle: [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1)*

1. φ₁: $C_1$ se nabije na $U_{in}$ [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1).
2. φ₂: spodní elektroda $C_1$ se připojí na $U_{in}$, horní má $2U_{in}$ a předá náboj do $C_L$ [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1).

**Výstupní odpor:** za periodu $T$ předá $C_1$ náboj $\Delta Q = C_1(2U_{in}-U_o)$, proud je $I_o = \Delta Q\,f$ *[vlastní výpočet]*:

$$
\boxed{U_o = 2U_{in}-\frac{I_o}{fC_1}},\qquad R_o = \frac{1}{fC_1}
$$

*[vlastní výpočet podle [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1)]*

**Příklad:** 3,3 V, 1 µF, 100 kHz, 1 mA → úbytek 10 mV, $U_o$ = 6,59 V *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Dicksonova pumpa

![Dicksonova pumpa se čtyřmi stupni](magistr/B2M31IASA/img/np_dickson.svg)

*Podle: [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)*

φ₁ a φ₂ jsou protifázové hodiny s rozkmitem $U_{clk}$. Odvození pro $N$ stupňů (kondenzátorů) [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2):

1. Bez zátěže se na každém uzlu při skoku hodin přidá $U'_{clk} = U_{clk}\dfrac{C}{C+C_s}$ ($C_s$ parazitní kapacita uzlu) [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2).
2. Každá dioda ubere $U_D$. Diod je $N+1$ [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2).
3. Se zátěží předá každý kondenzátor náboj $I_o/f$ za periodu, napětí uzlu klesne o $\frac{I_o}{f(C+C_s)}$ [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), *[vlastní výpočet]*.

$$
\boxed{\begin{aligned}U_o =\;& U_{DD}-U_D\\&+N\left(U_{clk}\frac{C}{C+C_s}-U_D-\frac{I_o}{f(C+C_s)}\right)\end{aligned}}
$$

*Zdroj: [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)*

Pro $C_s = 0$ a $U_{clk} = U_{DD}$ vyjde výstupní napětí a odpor [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), *[vlastní výpočet]*:

$$
U_o = (N+1)(U_{DD}-U_D)-\frac{N I_o}{fC}
$$

$$
R_o = \frac{N}{fC}
$$

**Příklad:** $N = 4$, 3,3 V, $U_D$ = 0,7 V, $C$ = 10 nF, 1 MHz: naprázdno 13,0 V, $R_o$ = 400 Ω, při 1 mA 12,6 V *[vlastní výpočet]*.

**Účinnost** (bez parazitních ztrát): vstupní proud je $(N+1)I_o$, proto $\eta = \dfrac{U_o}{(N+1)U_{DD}}$. V příkladu 12,6/16,5 = 76 % *[vlastní výpočet]*.

**Zvlnění** na výstupu $\Delta U\approx\frac{I_o}{fC_L}$. **Podmínka funkce:** přírůstek jednoho stupně musí být kladný, $U_{clk}\frac{C}{C+C_s}-\frac{I_o}{f(C+C_s)}>U_D$ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3).

**Proti Cockcroftovu–Waltonovu násobiči** jsou kondenzátory připojené přímo na hodiny (paralelně). Parazitní kapacity proto tolik nevadí [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2) a výstupní odpor roste jen úměrně $N$ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3).

**🟡 Simulace s kuličkami.** Jak porce náboje postupují po stupních při startu z nuly. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=dickson" class="applet-frame" title="Kuličky: Dicksonova pumpa" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

**Zdroje ke kapitole**

- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2), [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Problém prahového napětí a čtyřfázová pumpa

V integrované verzi jsou místo diod MOS tranzistory v diodovém zapojení:

![Dicksonova pumpa s tranzistory NMOS](magistr/B2M31IASA/img/np_dickson_mos.svg)

*Podle: [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3)*

Ve vztahu je pak $U_{Tn}$ místo $U_D$, přírůstek na stupeň je $G_V = \Delta U-U_{Tn}$. Vlivem **substrátového jevu** prahové napětí roste s výstupním napětím, takže přírůstek na stupeň klesá a pumpa se od určitého počtu stupňů „zasekne“ [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), *[mimo podklady předmětu]*.

**Pumpa s přídavnými spínači (CTS):** ke každému tranzistoru v diodovém zapojení je paralelně spínač, jehož hradlo řídí vyšší napětí z **dalšího** stupně. Pak $G_V = \Delta U$ (bez ztráty prahu). Podmínka sepnutí $2\Delta U>U_{Tn}$; jednoduchá verze (NCP-1) má zpětný svod, protože spínač nejde úplně zavřít. Verze NCP-2 to řeší dynamickým řízením hradel [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4), [[28, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=5).

**Čtyřfázová pumpa:** každý přenosový tranzistor má pomocný tranzistor a malý kondenzátor (bootstrap):

![Stupeň čtyřfázové pumpy a časování](magistr/B2M31IASA/img/np_4faze.svg)

*Překresleno podle: [[27, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=3); fáze [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5); [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6)*

1. přednabití: pomocný tranzistor $M_{small}$ nabije hradlo přenosového tranzistoru na napětí zdrojového uzlu [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5),
2. předání náboje: hlavní hodiny zvednou uzel k $2U_{DD}$, pak další fáze zvedne hradlo přes $C_{small}$ **nad** toto napětí [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6),
3. přenosový tranzistor sepne plně (do lineární oblasti), náboj přejde **bez úbytku $U_{Tn}$** [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6),
4. hradlo se vypne dřív, než se hodiny hlavních kondenzátorů překlopí, takže náboj neteče zpět [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6), *[vlastní úvaha]*.

Čtyři fáze (dvě hlavní a dvě pomocné, nepřekrývající se) zaručují toto pořadí. Výsledek: $U_o\approx(N+1)U_{DD}-\frac{NI_o}{fC}$ [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6), *[vlastní výpočet]*.

> [!important] Chytáky
>
> - Zvýšení $f$ nebo $C$ zmenší $R_o$, ale **ne** napětí naprázdno *[vlastní výpočet]*.
> - Každý stupeň násobí vstupní proud: pumpa není vhodná pro velké proudy *[vlastní výpočet]*.
> - Fáze se nesmějí překrývat, jinak náboj teče zpět (ztráta účinnosti) *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [27] ŠUBRT, O. *Charge pump designer (a short presentation of the tool & how to use it)*: [[27, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=3), [[27, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5), [[27, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6)
- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 3]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=3), [[28, s. 4]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=4), [[28, s. 5]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=5)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

