# 21 Nábojové pumpy

*Zdroj:* [`Charge_pumps.PDF`](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF) (Pylarinos, 7 s.), [`CPpresent_short.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=1) (ASICentrum, 7 s.). Číselné příklady a účinnost jsou doplněné.

Zkouškové odpovědi: [otázky 32–34](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

Nábojová pumpa zvyšuje (nebo obrací) napětí **jen kondenzátory a spínači**, bez cívky. Použití: programování pamětí EPROM a flash (10–15 V), budiče horních spínačů, vnitřní zvýšené napětí rail-to-rail OZ (kapitola 10).

## Zdvojovač napětí

![Zdvojovač napětí](magistr/B2M31IASA/img/np_zdvojovac.svg)

*Podle: Charge_pumps.PDF, s. 1, obr. 1–2 (jen Moodle)*

1. φ₁: $C_1$ se nabije na $U_{in}$.
2. φ₂: spodní elektroda $C_1$ se připojí na $U_{in}$, horní má $2U_{in}$ a předá náboj do $C_L$.

**Výstupní odpor:** za periodu $T$ předá $C_1$ náboj $\Delta Q = C_1(2U_{in}-U_o)$, proud je $I_o = \Delta Q\,f$:

$$
\boxed{U_o = 2U_{in}-\frac{I_o}{fC_1}},\qquad R_o = \frac{1}{fC_1}
$$

*Zdroj: Charge_pumps.PDF, s. 1, vztahy 1–3 (jen Moodle)*

**Příklad:** 3,3 V, 1 µF, 100 kHz, 1 mA → úbytek 10 mV, $U_o$ = 6,59 V.

## Dicksonova pumpa

![Dicksonova pumpa se čtyřmi stupni](magistr/B2M31IASA/img/np_dickson.svg)

*Podle: Charge_pumps.PDF, s. 2, obr. 4 (jen Moodle)*

φ₁ a φ₂ jsou protifázové hodiny s rozkmitem $U_{clk}$. Odvození pro $N$ stupňů (kondenzátorů):

1. Bez zátěže se na každém uzlu při skoku hodin přidá $U'_{clk} = U_{clk}\dfrac{C}{C+C_s}$ ($C_s$ parazitní kapacita uzlu).
2. Každá dioda ubere $U_D$. Diod je $N+1$.
3. Se zátěží předá každý kondenzátor náboj $I_o/f$ za periodu, napětí uzlu klesne o $\frac{I_o}{f(C+C_s)}$.

$$
\boxed{U_o = U_{DD}-U_D+N\left(U_{clk}\frac{C}{C+C_s}-U_D-\frac{I_o}{f(C+C_s)}\right)}
$$

*Zdroj: Charge_pumps.PDF, s. 2, vztahy 4–6 (jen Moodle)*

Pro $C_s = 0$ a $U_{clk} = U_{DD}$: $U_o = (N+1)(U_{DD}-U_D)-\dfrac{N I_o}{fC}$, výstupní odpor $R_o = \dfrac{N}{fC}$.

**Příklad:** $N = 4$, 3,3 V, $U_D$ = 0,7 V, $C$ = 10 nF, 1 MHz: naprázdno 13,0 V, $R_o$ = 400 Ω, při 1 mA 12,6 V.

**Účinnost** (bez parazitních ztrát): vstupní proud je $(N+1)I_o$, proto $\eta = \dfrac{U_o}{(N+1)U_{DD}}$. V příkladu 12,6/16,5 = 76 %.

**Zvlnění** na výstupu $\Delta U\approx\frac{I_o}{fC_L}$. **Podmínka funkce:** přírůstek jednoho stupně musí být kladný, $U_{clk}\frac{C}{C+C_s}-\frac{I_o}{f(C+C_s)}>U_D$.

**Proti Cockcroftovu–Waltonovu násobiči** jsou kondenzátory připojené přímo na hodiny (paralelně). Parazitní kapacity proto tolik nevadí a výstupní odpor roste jen s $N$.

**🟡 Simulace s kuličkami.** Jak porce náboje postupují po stupních při startu z nuly. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=dickson" class="applet-frame" title="Kuličky: Dicksonova pumpa" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

## Problém prahového napětí a čtyřfázová pumpa

V integrované verzi jsou místo diod MOS tranzistory v diodovém zapojení:

![Dicksonova pumpa s tranzistory NMOS](magistr/B2M31IASA/img/np_dickson_mos.svg)

*Podle: Charge_pumps.PDF, s. 3, obr. 6 (jen Moodle)*

Ve vztahu je pak $U_{Tn}$ místo $U_D$, přírůstek na stupeň je $G_V = \Delta U-U_{Tn}$. Vlivem **substrátového jevu** prahové napětí roste s výstupním napětím, takže přírůstek na stupeň klesá a pumpa se od určitého počtu stupňů „zasekne“.

**Pumpa s přídavnými spínači (CTS):** ke každému tranzistoru v diodovém zapojení je paralelně spínač, jehož hradlo řídí vyšší napětí z **dalšího** stupně. Pak $G_V = \Delta U$ (bez ztráty prahu). Podmínka sepnutí $2\Delta U>U_{Tn}$; jednoduchá verze (NCP-1) má zpětný svod, protože spínač nejde úplně zavřít. Verze NCP-2 to řeší dynamickým řízením hradel.

**Čtyřfázová pumpa:** každý přenosový tranzistor má pomocný tranzistor a malý kondenzátor (bootstrap):

![Stupeň čtyřfázové pumpy a časování](magistr/B2M31IASA/img/np_4faze.svg)

*Překresleno podle: [CPpresent_short.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=3); fáze [CPpresent_short.pdf, s. 5](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=5); [CPpresent_short.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/CPpresent_short.pdf&page=6)*

1. přednabití: pomocný tranzistor $M_{small}$ nabije hradlo přenosového tranzistoru na napětí zdrojového uzlu,
2. předání náboje: hlavní hodiny zvednou uzel k $2U_{DD}$, pak další fáze zvedne hradlo přes $C_{small}$ **nad** toto napětí,
3. přenosový tranzistor sepne plně (do lineární oblasti), náboj přejde **bez úbytku $U_{Tn}$**,
4. hradlo se vypne dřív, než se hodiny hlavních kondenzátorů překlopí, takže náboj neteče zpět.

Čtyři fáze (dvě hlavní a dvě pomocné, nepřekrývající se) zaručují toto pořadí. Výsledek: $U_o\approx(N+1)U_{DD}-\frac{NI_o}{fC}$.

> [!important] Chytáky
>
> - Zvýšení $f$ nebo $C$ zmenší $R_o$, ale **ne** napětí naprázdno.
> - Každý stupeň násobí vstupní proud: pumpa není vhodná pro velké proudy.
> - Fáze se nesmějí překrývat, jinak náboj teče zpět (ztráta účinnosti).
