# 24 Obvody se spínanými proudy (SI) a reálné vlivy SC a SI

*Zdroj:* [`IAS-SIcells.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=1) (O. Šubrt, 30 s.; novější verze [`ADS-SInew1.pdf`](https://moodle.fel.cvut.cz/mod/resource/view.php?id=404974) se stejným pořadím stran), [`scsi.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33) s. [33–48](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33). Zkouškové odpovědi: [otázky 29–31 a 39](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md). Kvantitativní vztahy pro injekci náboje a kT/C jsou doplněné mimo podklady (označeno).

## Princip SI

Signál je **proud**. Pamatuje si ho napětí na parazitní kapacitě hradla $C_{gs}$ paměťového tranzistoru. Nepotřebuje lineární kondenzátory ani operační zesilovač, stačí běžná **digitální CMOS** technologie.

![Paměťové buňky SI](magistr/B2M31IASA/img/si_bunka.svg)

*Podle: [scsi.pdf, s. 33](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33) (2. generace); [scsi.pdf, s. 38](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=38) (se zrcadlem)*

**1. generace** (vzorkované zrcadlo): při φ₁ $M_2$ kopíruje, po rozpojení spínače drží $C_{gs}$ napětí. Chyba: nesouběh $M_1$, $M_2$.

**2. generace** (paměťová buňka): **tentýž tranzistor** proud zapíše i přehraje.

1. φ₁: M1 v diodovém zapojení, teče jím $J+i_{in}$, na $C_{gs}$ se ustálí odpovídající $U_{GS}$.
2. φ₂: hradlo odpojeno, M1 dál vede $J+i_{in}$. Zdroj dodává jen $J$, rozdíl teče z výstupu: $i_o = -i_{in}$.

$$
i_o[n] = -i_{in}\left[n-\tfrac12\right]\quad\Rightarrow\quad H(z) = -z^{-1/2}
$$

*Zdroj: [scsi.pdf, s. 34](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34)*

![Časový diagram paměťové buňky](magistr/B2M31IASA/img/si_bunka_cas.svg)

*Překresleno podle: [scsi.pdf, s. 33](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33); průběhy [scsi.pdf, s. 39](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39)*

Nesouběh se neuplatní (jeden tranzistor). Dvě buňky za sebou dají zpoždění $z^{-1}$, se zpětnou vazbou vznikne integrátor $i_o(n) = i_o(n-1)+\alpha\,i_1(n-1)$, kde α je poměr W/L výstupního zrcadla; derivátor má $-\alpha(1-z^{-1})$.

**🟡 Simulace s kuličkami.** Vzorkování proudu ve φ1 a jeho podržení ve φ2. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=si" class="applet-frame" title="Kuličky: SI buňka" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

## Chyby SI buňky (s. 3–4)

| Chyba | Příčina | Náprava |
|---|---|---|
| konečný poměr vodivostí | $g_{ds}$ a vstupní $g_m$: $\varepsilon\approx-\frac{g_{out}}{g_{in}}$ | kaskoda, regulovaná kaskoda, vstup s GGA (virtuální zem na drainu) |
| neúplné ustálení | $\tau = C_{gs}/g_m$ | větší $g_m$, delší fáze |
| injekce náboje | spínač hradla | dummy spínač, nulové napětí, S²I, S³I |
| časování | překryv fází, přerušení proudu | nepřekrývající se hodiny |
| šum | navzorkovaný tepelný šum | větší $C_{gs}$ |

**Ustálení** (s. 8–9): chyba klesá exponenciálně, $i_e\approx I_e\,e^{-\alpha g_mt/C_{store}}$. Chyba 0,1 % vyžaduje aspoň 6,9 τ.

**S²I a S³I** (s. 7, 12–14): zápis se rozdělí na hrubý a jemný krok. S³I má navíc ve vstupní smyčce zesilovač GGA.

![Buňka S³I](magistr/B2M31IASA/img/s3i.svg)

*Překresleno podle: [IAS-SIcells.pdf, s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12)*

1. $\varphi_{1a}$: hrubá paměť N převezme vstupní proud. GGA drží uzel A na $U_{ref}$, takže P pracuje jako zdroj stálého proudu a vstupní odpor je malý.
2. Při rozpojení hradla N vznikne injekcí náboje chyba $i_{err}$.
3. $\varphi_{1b}$: jemná paměť P je zapojená jako dioda a zapamatuje si $i_{err}$.
4. $\varphi_2$: $i_{out} = (i_{in}+i_{err})-i_{err} = i_{in}$.

Kompenzuje se injekce náboje a konečný vstupní odpor, ve verzi s kaskodami (S³I-GGA-casc) i výstupní.

Zůstane chyba druhého řádu: chyba 1 % se teoreticky zmenší na 0,01 %.

| Buňka (s. 15) | Cyklus | Proud | Chyba |
|---|---|---|---|
| s chybovou zpětnou vazbou | 50 µs | < 0,2 µA | 100 ppm |
| dvojitá s regulovanou kaskodou | 0,7 µs | 50–85 µA | 200 ppm |
| S³I-GGA-casc (simulace) | 0,5 µs | 1–600 µA | 120 ppm |
| S³I-GGA-casc (měření) | – | 1–350 µA | 50 ppm při 1,25 kHz, 200 ppm při 40 kHz |

## Injekce náboje a průnik hodin

![Injekce náboje při vypnutí spínače](magistr/B2M31IASA/img/injekce_naboje.svg)

*Vlastní schéma; jev popisuje: [IAS-SIcells.pdf, s. 6](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6)*

> [!warning] Mimo podklady
>
> Sepnutý MOS má v kanálu náboj $Q_{ch} = WLC_{ox}(U_{DD}-U_{in}-U_{T0})$. Při vypnutí odteče asi polovina na každou stranu:
>
> $$\Delta U_{inj}\approx-\frac{WLC_{ox}(U_{DD}-U_{in}-U_{T0})}{2C_H}$$
>
> Průnik hodin přes překryvovou kapacitu: $\Delta U_{cf} = -U_{DD}\dfrac{C_{ov}}{C_{ov}+C_H}$.
>
> **Příklad:** W/L = 10/0,5 µm, $C_{ox}$ = 5 fF/µm², $U_{DD}-U_{in}-U_{T0}$ = 1 V, $C_H$ = 1 pF: $Q_{ch}$ = 25 fC, chyba −12,5 mV.

Chyba závisí na $U_{in}$: konstantní část je offset, lineární chyba zisku, a protože $U_{T0}$ závisí na $U_{in}$ (substrátový jev), také **zkreslení**.

| Náprava | Princip |
|---|---|
| větší $C_H$, menší spínač | menší chyba, ale pomalejší ustálení |
| poloviční **dummy** spínač | opačné hodiny pohltí náboj |
| CMOS spínač | náboje elektronů a děr se částečně vyruší |
| **vzorkování spodní elektrodou** (bottom-plate) | nejdřív se vypne spínač u země (stálé napětí), náboj nezávisí na $U_{in}$ |
| diferenční zapojení | chyba je souhlasná a odečte se |

**Kompromis rychlost–přesnost:** $\Delta U\cdot\tau = \frac{Q_{ch}}{2C_H}R_{on}C_H = \frac{L^2}{2\mu}$, protože $R_{on} = \frac{1}{\mu C_{ox}\frac WL(U_{GS}-U_{T0})}$. Součin nezávisí na $W$ ani $C_H$, zlepší ho jen kratší kanál.

## Šum kT/C

> [!warning] Mimo podklady
>
> Spínač má tepelný šum $4kTR$ a s $C$ tvoří dolní propust s ekvivalentní šumovou šířkou $\frac{\pi}{2}f_c = \frac{1}{4RC}$:
>
> $$\overline{u_n^2} = 4kTR\cdot\frac{1}{4RC} = \boxed{\frac{kT}{C}}$$
>
> Nezávisí na $R$. Při rozpojení se okamžitá hodnota zapamatuje.

| C | 0,1 pF | 1 pF | 10 pF |
|---|---|---|---|
| $u_n$ (300 K) | 204 µV | 64 µV | 20 µV |

**Minimální kapacita pro n bitů:** šum kT/C ≤ kvantizační šum $\frac{q^2}{12}$:

$$
C\ge\frac{12\,kT\,2^{2n}}{U_{FSR}^2}
$$

*Vlastní odvození, mimo přednášky*

12 bitů, 1 V → 0,83 pF. **Každý další bit vyžaduje 4× větší kapacitu**, tedy asi 4× větší příkon.

## Další reálné vlivy v SC

- **Konečné zesílení OZ:** chyba zisku integrátoru $\approx-\frac{1}{A_0}\left(1+\frac{C_1}{C_2}\right)$ a únik (ztrátový integrátor, omezí Q).
- **Konečné $f_T$ a S:** neúplné ustálení; praxe $f_T\ge5f_s$.
- **Offset OZ:** integruje se; pomůže korelované dvojí vzorkování (CDS).
- **Svod:** vybíjí paměť, omezuje **nejnižší** $f_s$.
- **Aliasing šumu:** širokopásmový šum OZ se skládá do základního pásma.

## SC versus SI

| | SC | SI |
|---|---|---|
| signál | napětí, náboj | proud |
| kondenzátor | lineární, přesný poměr | libovolný ($C_{gs}$) |
| technologie | analogová (dvojitý poly, MIM) | **digitální CMOS** |
| napájení | větší | nízké |
| přesnost | vyšší (0,1 %) | nižší (0,1–1 %), nutné korekce |
| OZ | ano | ne |

## Cyklický A/D převodník v SI (s. 17–25)

![Schéma a časový diagram](magistr/B2M31IASA/img/si_adc.svg)

*Zjednodušeno podle: [IAS-SIcells.pdf, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19)*

Čtyři fáze na bit: 1. proud → N1, 2. tentýž proud → N2, 3. součet $2i$ → PN1, 4. porovnání $2i-I_{ref}$ a uložení bitu. Násobení dvěma tak nezávisí na poměru kapacit. Výpočet příkladu viz [kapitola 19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md).
