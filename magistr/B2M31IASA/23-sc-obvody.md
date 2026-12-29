# 23 Obvody se spínanými kapacitory (SC) a LTC1060

Zkouškové odpovědi: [otázky 26–28](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md).

## Diskrétně pracující soustavy

Signál je diskrétní v čase, ale **spojitý v amplitudě**. Znaky: periodicky řízené spínače, vícefázové hodiny, $f_c\gg f_{sig}$, vzorkovací teorém, popis rovnicemi v diferencích a transformací $z$. Užitečný kmitočet bývá asi řád pod nejvyšší hodinovou frekvencí technologie [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2), [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10).

![Řetězec diskrétního zpracování](magistr/B2M31IASA/img/disk_retez.svg)

*Vlastní schéma podle popisu: [[22, s. 1–2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1)*

**Zdroje ke kapitole**

- [22] MARTINEK, P. *Úvod k diskrétně pracujícím soustavám*: [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 1–2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), [[22, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=2), [[22, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=4)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Ekvivalentní odpor

![Spínaný kapacitor místo odporu](magistr/B2M31IASA/img/sc_odpor.svg)

*Překresleno podle: [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2)*

1. φ₁: $C$ se nabije na $U_1$, $Q_1 = CU_1$ [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1).
2. φ₂: $C$ se připojí k $U_2$, zůstane $Q_2 = CU_2$ [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1).
3. Za periodu $T$ se přenese $\Delta Q = C(U_1-U_2)$, střední proud $\bar I = \Delta Q/T$ [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2).

$$
\boxed{R_{ekv} = \frac{U_1-U_2}{\bar I} = \frac{T}{C} = \frac{1}{f_sC}}
$$

*Zdroj: [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2)*

**Příklad:** 1 pF, 100 kHz → 10 MΩ. Takový odpor by na čipu zabral obrovskou plochu [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7), *[mimo podklady předmětu]*.

**Hlavní výhoda:** časová konstanta $\tau = R_{ekv}C_2 = \dfrac{C_2}{C_1}T$ závisí na **poměru kapacit** (přesnost asi 0,2 %) a na kmitočtu hodin, kterým se filtr i **ladí** [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6).

Podmínky: φ₁ a φ₂ se **nesmějí překrývat** (jinak zkrat a ztráta náboje), $f_s\gg f_{signálu}$, ustálení $R_{on}C\ll T/2$ (aspoň 5–10 časových konstant) [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[25, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=9), *[vlastní úvaha]*.

**🟡 Simulace s kuličkami.** Porce náboje přes C₁ proti skutečnému odporu 200 kΩ. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=sc" class="applet-frame" title="Kuličky: spínaný kapacitor" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

**Zdroje ke kapitole**

- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[25, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=5), [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6), [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7), [[25, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=9)
- [34] *SC-přehled: soustavy se spínanými kondenzátory*: [[34, s. 1]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Integrátor citlivý na parazitní kapacity

![Základní SC integrátor](magistr/B2M31IASA/img/sc_int_citlivy.svg)

*Překresleno podle: [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32); [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5)*

Bilance náboje: $C_2\left(U_o[n]-U_o[n-1]\right) = -C_1U_{in}[n-1]$ *[vlastní výpočet]*

$$
H(z) = -\frac{C_1}{C_2}\cdot\frac{z^{-1}}{1-z^{-1}}
$$

*Zdroj: [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5)*

**Čtyři přenosy téhož zapojení.** Vstup i výstup lze vzorkovat ve φ₁ (sudá fáze, e, ve skriptech S) nebo φ₂ (lichá, o, ve skriptech L) [[25, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=15), [[34, s. 7]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=7):

$$
K^{ee} = -\frac{C_1}{C_2}\frac{z^{-1}}{1-z^{-1}}
$$

$$
K^{eo} = -\frac{C_1}{C_2}\frac{z^{-1/2}}{1-z^{-1}}
$$

$$
K^{oe} = K^{oo} = 0
$$

*Zdroj: [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5); [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32)*

![Průběh výstupu integrátoru](magistr/B2M31IASA/img/sc_prubeh.svg)

*Vlastní průběh podle: [[24, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=9)*

Výstup se změní ve φ₂ (půl taktu po vzorku) a drží se do dalšího φ₁. Vstup ve φ₂ je odpojený, proto nulové přenosy [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5), [[24, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=9).

Parazitní kapacita $C_p$ horní elektrody (spínače, spoje) je **paralelně k $C_1$**, zisk je pak $(C_1+C_p)/C_2$. $C_p$ je nelineární a bývá 5–20 % $C_1$ *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [24] HOSPODKA, J. *Discrete-time analog circuits, frequency characteristics, functional blocks synthesis*: [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5), [[24, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=9)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=15), [[25, s. 32]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=32)
- [34] *SC-přehled: soustavy se spínanými kondenzátory*: [[34, s. 7]](https://moodle.fel.cvut.cz/pluginfile.php/584375/mod_folder/content/0/SC-prehled.pdf#page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Integrátory necitlivé na parazitní kapacity

![Parazitně necitlivé integrátory](magistr/B2M31IASA/img/sc_int_necitlivy.svg)

*Překresleno podle: [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7) (neinvertující); [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8) (invertující)*

**Neinvertující (zpožďující):**

1. φ₁: levá elektroda na $U_{in}$, pravá na zemi. $C_1$ se nabije na $U_{in}[n]$ *[vlastní výpočet podle* [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7)*]*.
2. φ₂: levá na zem, pravá na virtuální zem. Celý náboj přejde do $C_2$, s **opačnou polaritou** než u základního zapojení *[vlastní výpočet podle* [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7)*]*.
3. $C_2U_o[n+1] = C_2U_o[n]+C_1U_{in}[n]$ *[vlastní výpočet]*

$$
\boxed{H(z) = +\frac{C_1}{C_2}\cdot\frac{z^{-1}}{1-z^{-1}}}
$$

*Zdroj: [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7)*

**Invertující (bez zpoždění):** v φ₁ teče náboj $C_1U_{in}$ přímo do virtuální země, v φ₂ se $C_1$ vybije *[vlastní výpočet podle* [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8)*]*.

$$
\boxed{H(z) = -\frac{C_1}{C_2}\cdot\frac{1}{1-z^{-1}}}
$$

*Zdroj: [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8)*

**Proč jsou necitlivé:**

- levá parazitní kapacita se nabíjí ze zdroje $U_{in}$ a vybíjí do země, její náboj nejde do $C_2$ *[vlastní úvaha]*,
- pravá je střídavě na zemi a na virtuální zemi, má tedy stále 0 V *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [24] HOSPODKA, J. *Discrete-time analog circuits, frequency characteristics, functional blocks synthesis*: [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7), [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Transformace p ↔ z

Přesně $z = e^{pT}$. Integrátor nahradí $1/p$ přibližně [[24, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=11), [[23, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=3):

| Transformace | $p =$ | Odpovídá integrátoru | Vlastnosti |
|---|---|---|---|
| dopředná diference **FD** (Eulerova) | $\dfrac{z-1}{T}$ | se zpožděním $z^{-1}$ | může převést stabilní pól na **nestabilní** [[24, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=13), [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5), [[24, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=17) |
| zpětná diference **BD** (Eulerova) | $\dfrac{1-z^{-1}}{T}$ | bez zpoždění | vždy stabilní, přidá tlumení [[24, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=12), [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8), [[24, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=18) |
| LDI (bezeztrátová) | $\dfrac{z^{1/2}-z^{-1/2}}{T}$ | dvojice FD + BD ve smyčce | osa jω → jednotková kružnice, zkreslí kmitočtovou osu [[24, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=15), [[24, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=19) |
| **bilineární BL** | $\dfrac2T\cdot\dfrac{z-1}{z+1}$ | $-\frac{C_1}{C_2}\frac{1+z^{-1}}{1-z^{-1}}$ | stabilitu i tvar zachová, celá osa jω → celá kružnice [[24, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=14), [[24, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=25), [[24, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=20) |

BD snižuje výsledné Q filtru, FD ho zvyšuje. Další možnosti převodu: **impulsní invariance** (zachová vzorky impulsní odezvy, hrozí aliasing) a **matched-z** (každý pól a nula $p_i\to e^{p_iT}$). BL aliasing nemá [[23, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=6), [[24, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=21), [[24, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=22), *[mimo podklady předmětu]*.

Dosazením $z = e^{j\omega T}$ vyjde posun kmitočtové osy ($\omega_a$ analogový, $\omega$ skutečný) [[24, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=14), [[24, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=15):

$$
\text{bilineární: }\omega_a = \frac2T\tan\frac{\omega T}{2}
$$

$$
\text{LDI: }\omega_a = \frac2T\sin\frac{\omega T}{2}
$$

*Zdroj: [[24, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=14); [[24, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=15); [[23, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=6); tabulka [[24, s. 12–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=12)*

**Příklad:** $f_s$ = 100 kHz, požadovaná mez 10 kHz. Analogový prototyp pro bilineární transformaci se navrhne na $f_a = \frac{f_s}{\pi}\tan\frac{\pi f}{f_s} = 10{,}34$ kHz (předkreslení) *[vlastní výpočet]*.

**Postup syntézy:** specifikace → předkreslení kmitočtů → prototyp $H(p)$ → převod na $H(z)$ → realizace integrátory → poměry kapacit → škálování rozkmitu → simulace (WinSpice, PraCAn) [[22, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=3), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [22] MARTINEK, P. *Úvod k diskrétně pracujícím soustavám*: [[22, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=3)
- [23] *Transformace p–z*: [[23, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=3), [[23, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_Transf_p-z.pdf&page=6)
- [24] HOSPODKA, J. *Discrete-time analog circuits, frequency characteristics, functional blocks synthesis*: [[24, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=5), [[24, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=8), [[24, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=11), [[24, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=12), [[24, s. 12–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=12), [[24, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=13), [[24, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=14), [[24, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=15), [[24, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=17), [[24, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=18), [[24, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=19), [[24, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=20), [[24, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=21), [[24, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=22), [[24, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## SC bikvad

Univerzální strukturou je bikvad **Fleischer–Laker**. Dvě integrační smyčky: jeden integrátor **neinvertující se zpožděním**, druhý **invertující bez zpoždění** (celkové zpoždění smyčky jeden takt → LDI, žádná přídavná fáze). S poměry kapacit $K_1$, $K_2$ a tlumicí kapacitou s poměrem $K_3$ platí pro $\omega_0T\ll1$ [[24, s. 26–28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=26), *[vlastní úvaha]*:

$$
\omega_0\approx f_s\sqrt{K_1K_2},\qquad Q\approx\frac{\sqrt{K_1K_2}}{K_3}
$$

Příklad: $f_s$ = 100 kHz, $K_1 = K_2 = 0{,}0628$ → $f_0 = 1$ kHz *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [24] HOSPODKA, J. *Discrete-time analog circuits, frequency characteristics, functional blocks synthesis*: [[24, s. 26–28]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## LTC1060 (laboratorní úloha)

Obvod obsahuje **dva bikvady** (1 OZ + 2 neinvertující SC integrátory v každém). Kmitočet se odvozuje z hodin: $f_{clk}/f_0$ = 50 nebo 100 (volba pinem) *[mimo podklady předmětu]*.

![LTC1060 v módu 3](magistr/B2M31IASA/img/ltc1060_mod3.svg)

*Mimo přednášky: datasheet LTC1060, mód 3 (laboratorní úloha)* *[mimo podklady předmětu]*

**Odvození pro mód 3** ($\omega_i = 2\pi f_{clk}/M$, integrátory $\omega_i/p$, OZ jako sumátor) *[vlastní výpočet]*:

1. $U_{HP} = -\frac{R_2}{R_1}U_{in}-\frac{R_2}{R_3}U_{PP}-\frac{R_2}{R_4}U_{DP}$ *[vlastní výpočet]*
2. $U_{PP} = \frac{\omega_i}{p}U_{HP}$, $U_{DP} = \frac{\omega_i^2}{p^2}U_{HP}$ *[vlastní výpočet]*
3. Dosazení:

$$
U_{HP}\left(1+\frac{R_2}{R_3}\frac{\omega_i}{p}+\frac{R_2}{R_4}\frac{\omega_i^2}{p^2}\right) = -\frac{R_2}{R_1}U_{in}
$$

*[vlastní výpočet]*

4. Porovnání s $p^2+\frac{\omega_0}{Q}p+\omega_0^2$:

$$
\boxed{f_0 = \frac{f_{clk}}{M}\sqrt{\frac{R_2}{R_4}},\qquad Q = \frac{R_3}{R_2}\sqrt{\frac{R_2}{R_4}} = \frac{R_3}{\sqrt{R_2R_4}}}
$$

*Vlastní odvození, mimo přednášky: datasheet LTC1060* *[vlastní výpočet]* *[mimo podklady předmětu]*

Zisky: $H_{HP} = -\frac{R_2}{R_1}$ (pro $f\to\infty$), $H_{PP} = -\frac{R_3}{R_1}$ (na $f_0$), $H_{DP} = -\frac{R_4}{R_1}$ (pro $f\to0$) *[vlastní výpočet]*.

**Mód 3a** přidá vnější součtový OZ, který sečte HP a DP výstup přes $R_h$, $R_l$. Tím vznikne nula přenosu na $f_n = \frac{f_{clk}}{M}\sqrt{\frac{R_h}{R_l}}$ (zádrž, Cauerův filtr) *[mimo podklady předmětu]*.

### Kontrola laboratorní pásmové propusti

Zadání: Čebyšev, $a_p$ = 2 dB, $a_s$ = 20 dB, $f_0$ = 1 kHz, $\Delta f_p$ = 500 Hz, $\Delta f_s$ = 1,5 kHz, zisk 1. Dvě sekce v módu 3, $f_{clk}$ = 50 kHz, M = 50 *[mimo podklady předmětu]*:

| Sekce | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $f_0$ | Q |
|---|---|---|---|---|---|---|
| A | 62k | 10k | 62k | 15k | 816 Hz | 5,06 *[vlastní výpočet]* |
| B | 15k | 15k | 62k | 10k | 1225 Hz | 5,06 *[vlastní výpočet]* |

Geometrický střed $\sqrt{816\cdot1225} = 1000$ Hz ✓. Okraje propustného pásma podle zadání jsou 781 Hz a 1281 Hz (součin $f_0^2$, rozdíl 500 Hz) *[vlastní výpočet]*.

Druhá část úlohy: dolní propust Cauer, $a_p$ = 3 dB, $a_s$ = 30 dB, $f_p$ = 5 kHz, $f_s$ = 6 kHz, $f_{clk}$ = 250 kHz, mód 3a *[mimo podklady předmětu]*.

> [!important] Chytáky
>
> - Před SC filtrem je nutný **antialiasingový** filtr, za ním vyhlazovací (schodový výstup, průnik hodin) [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1), *[vlastní úvaha]*.
> - $f_0$ se ladí hodinami beze změny Q *[vlastní úvaha]*.
> - Odpory u LTC1060 volit ≥ 10 kΩ (zatížení výstupů) *[mimo podklady předmětu]*.
> - Výstup je schodovitý, uplatní se útlum $\frac{\sin(\pi fT)}{\pi fT}$ [[25, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=30).

**Zdroje ke kapitole**

- [22] MARTINEK, P. *Úvod k diskrétně pracujícím soustavám*: [[22, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_disAn_1.pdf&page=1)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 30]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

