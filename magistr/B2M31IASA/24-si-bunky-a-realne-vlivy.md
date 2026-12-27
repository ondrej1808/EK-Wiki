# 24 Obvody se spínanými proudy (SI) a reálné vlivy SC a SI

## Princip SI

Signál je **proud**. Pamatuje si ho napětí na parazitní kapacitě hradla $C_{gs}$ paměťového tranzistoru. Nepotřebuje lineární kondenzátory ani operační zesilovač, stačí běžná **digitální CMOS** technologie [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26), *[mimo podklady předmětu]*.

![Paměťové buňky SI](magistr/B2M31IASA/img/si_bunka.svg)

*Podle: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33) (2. generace); [[25, s. 38]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=38) (se zrcadlem)*

**1. generace** (vzorkované zrcadlo): při φ₁ $M_2$ kopíruje, po rozpojení spínače drží $C_{gs}$ napětí. Chyba: nesouběh $M_1$, $M_2$ *[mimo podklady předmětu]*.

**2. generace** (paměťová buňka): **tentýž tranzistor** proud zapíše i přehraje [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33).

1. φ₁: M1 v diodovém zapojení, teče jím $J+i_{in}$, na $C_{gs}$ se ustálí odpovídající $U_{GS}$ [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33).
2. φ₂: hradlo odpojeno, M1 dál vede $J+i_{in}$. Zdroj dodává jen $J$, rozdíl teče z výstupu: $i_o = -i_{in}$ [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34).

$$
i_o[n] = -i_{in}\left[n-\tfrac12\right]\quad\Rightarrow\quad H(z) = -z^{-1/2}
$$

*Zdroj: [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34)*

![Časový diagram paměťové buňky](magistr/B2M31IASA/img/si_bunka_cas.svg)

*Překresleno podle: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33); průběhy [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39)*

Nesouběh se neuplatní (jeden tranzistor). Dvě buňky za sebou dají zpoždění $z^{-1}$, se zpětnou vazbou vznikne integrátor $i_o(n) = i_o(n-1)+\alpha\,i_1(n-1)$, kde α je poměr W/L výstupního zrcadla; derivátor má $-\alpha(1-z^{-1})$ *[vlastní úvaha]*, [[25, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=40), [[25, s. 41]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=41), [[25, s. 48]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=48).

**🟡 Simulace s kuličkami.** Vzorkování proudu ve φ1 a jeho podržení ve φ2. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=si" class="applet-frame" title="Kuličky: SI buňka" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

**Zdroje ke kapitole**

- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33), [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34), [[25, s. 38]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=38), [[25, s. 39]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=39), [[25, s. 40]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=40), [[25, s. 41]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=41), [[25, s. 48]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=48)
- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Chyby SI buňky (s. 3–4)

| Chyba | Příčina | Náprava |
|---|---|---|
| konečný poměr vodivostí | $g_{ds}$ a vstupní $g_m$: $\varepsilon\approx-\frac{g_{out}}{g_{in}}$ | kaskoda, regulovaná kaskoda, vstup s GGA (virtuální zem na drainu) [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=5) |
| neúplné ustálení | $\tau = C_{gs}/g_m$ | větší $g_m$, delší fáze [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), *[vlastní úvaha]* |
| injekce náboje | spínač hradla | dummy spínač, nulové napětí, S²I, S³I [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7) |
| časování | překryv fází, přerušení proudu | nepřekrývající se hodiny [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4) |
| šum | navzorkovaný tepelný šum | větší $C_{gs}$ *[mimo podklady předmětu]* |

**Ustálení:** chyba klesá exponenciálně, na 0,1 % je potřeba aspoň 6,9 τ *[vlastní výpočet]*. Stejný tvar má doznívání chybového proudu v buňce s chybovou zpětnou vazbou, $i_e\approx I_e\,e^{-\alpha g_mt/C_{store}}$ [[26, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=8), [[26, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=9).

**S²I a S³I:** zápis se rozdělí na hrubý a jemný krok. S³I má navíc ve vstupní smyčce zesilovač GGA [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7), [[26, s. 12–14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12).

![Buňka S³I](magistr/B2M31IASA/img/s3i.svg)

*Překresleno podle: [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12)*

1. $\varphi_{1a}$: hrubá paměť N převezme vstupní proud. GGA drží uzel A na $U_{ref}$, takže P pracuje jako zdroj stálého proudu a vstupní odpor je malý [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
2. Při rozpojení hradla N vznikne injekcí náboje chyba $i_{err}$ [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
3. $\varphi_{1b}$: jemná paměť P je zapojená jako dioda a zapamatuje si $i_{err}$ [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).
4. $\varphi_2$: $i_{out} = (i_{in}+i_{err})-i_{err} = i_{in}$ [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13).

Kompenzuje se injekce náboje a konečný vstupní odpor, ve verzi s kaskodami (S³I-GGA-casc) i výstupní [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=14).

Zůstane chyba druhého řádu: chyba 1 % se teoreticky zmenší na 0,01 % *[vlastní výpočet]*.

| Buňka | Cyklus | Proud | Chyba |
|---|---|---|---|
| s chybovou zpětnou vazbou | 50 µs | < 0,2 µA | 100 ppm [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15) |
| dvojitá s regulovanou kaskodou | 0,7 µs | 50–85 µA | 200 ppm [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15) |
| S³I-GGA-casc (simulace) | 0,5 µs | 1–600 µA | 120 ppm [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15) |
| S³I-GGA-casc (měření) | – | 1–350 µA | 50 ppm při 1,25 kHz, 200 ppm při 40 kHz [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15) |

**Zdroje ke kapitole**

- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=4), [[26, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=5), [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), [[26, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=7), [[26, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=8), [[26, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=9), [[26, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 12–14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=12), [[26, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=13), [[26, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=14), [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Injekce náboje a průnik hodin

![Injekce náboje při vypnutí spínače](magistr/B2M31IASA/img/injekce_naboje.svg)

*Vlastní schéma; jev popisuje: [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6)*

> [!warning] Mimo podklady
>
> Sepnutý MOS má v kanálu náboj $Q_{ch} = WLC_{ox}(U_{DD}-U_{in}-U_{T0})$. Při vypnutí odteče asi polovina na každou stranu *[mimo podklady předmětu]*:
>
> $$\Delta U_{inj}\approx-\frac{WLC_{ox}(U_{DD}-U_{in}-U_{T0})}{2C_H}$$
>
> Průnik hodin přes překryvovou kapacitu: $\Delta U_{cf} = -U_{DD}\dfrac{C_{ov}}{C_{ov}+C_H}$ *[mimo podklady předmětu]*.
>
> **Příklad:** W/L = 10/0,5 µm, $C_{ox}$ = 5 fF/µm², $U_{DD}-U_{in}-U_{T0}$ = 1 V, $C_H$ = 1 pF: $Q_{ch}$ = 25 fC, chyba −12,5 mV *[vlastní výpočet]*.

Chyba závisí na $U_{in}$: konstantní část je offset, lineární chyba zisku, a protože $U_{T0}$ závisí na $U_{in}$ (substrátový jev), také **zkreslení** *[mimo podklady předmětu]*.

| Náprava | Princip |
|---|---|
| větší $C_H$, menší spínač | menší chyba, ale pomalejší ustálení *[vlastní úvaha]* |
| poloviční **dummy** spínač | opačné hodiny pohltí náboj [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6), *[mimo podklady předmětu]* |
| CMOS spínač | náboje elektronů a děr se částečně vyruší *[mimo podklady předmětu]* |
| **vzorkování spodní elektrodou** (bottom-plate) | nejdřív se vypne spínač u země (stálé napětí), náboj nezávisí na $U_{in}$ *[mimo podklady předmětu]* |
| diferenční zapojení | chyba je souhlasná a odečte se *[mimo podklady předmětu]* |

**Kompromis rychlost–přesnost:** $\Delta U\cdot\tau = \frac{Q_{ch}}{2C_H}R_{on}C_H = \frac{L^2}{2\mu}$, protože $R_{on} = \frac{1}{\mu C_{ox}\frac WL(U_{GS}-U_{T0})}$. Součin nezávisí na $W$ ani $C_H$, zlepší ho jen kratší kanál *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Šum kT/C

> [!warning] Mimo podklady
>
> Spínač má tepelný šum $4kTR$ a s $C$ tvoří dolní propust s ekvivalentní šumovou šířkou $\frac{\pi}{2}f_c = \frac{1}{4RC}$ *[mimo podklady předmětu]*:
>
> $$\overline{u_n^2} = 4kTR\cdot\frac{1}{4RC} = \boxed{\frac{kT}{C}}$$
>
> Nezávisí na $R$. Při rozpojení se okamžitá hodnota zapamatuje *[mimo podklady předmětu]*.

| C | 0,1 pF | 1 pF | 10 pF |
|---|---|---|---|
| $u_n$ (300 K) | 204 µV | 64 µV | 20 µV *[vlastní výpočet]* |

**Minimální kapacita pro n bitů:** šum kT/C ≤ kvantizační šum $\frac{q^2}{12}$ *[vlastní výpočet]*:

$$
C\ge\frac{12\,kT\,2^{2n}}{U_{FSR}^2}
$$

*Vlastní odvození, mimo přednášky* *[vlastní výpočet]* *[mimo podklady předmětu]*

12 bitů, 1 V → 0,83 pF. **Každý další bit vyžaduje 4× větší kapacitu**, tedy asi 4× větší příkon *[vlastní výpočet]*.

## Další reálné vlivy v SC

- **Konečné zesílení OZ:** chyba zisku integrátoru $\approx-\frac{1}{A_0}\left(1+\frac{C_1}{C_2}\right)$ a únik (ztrátový integrátor, omezí Q) *[mimo podklady předmětu]*.
- **Konečné $f_T$ a S:** neúplné ustálení; praxe $f_T\ge5f_s$ *[mimo podklady předmětu]*.
- **Offset OZ:** integruje se; pomůže korelované dvojí vzorkování (CDS) *[mimo podklady předmětu]*.
- **Svod:** vybíjí paměť, omezuje **nejnižší** $f_s$ *[mimo podklady předmětu]*.
- **Aliasing šumu:** širokopásmový šum OZ se skládá do základního pásma *[mimo podklady předmětu]*.

## SC versus SI

| | SC | SI |
|---|---|---|
| signál | napětí, náboj | proud [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10), [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3) |
| kondenzátor | lineární, přesný poměr | libovolný ($C_{gs}$) [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26), *[vlastní úvaha]* |
| technologie | analogová (dvojitý poly, MIM) | **digitální CMOS** *[mimo podklady předmětu]* |
| napájení | větší | nízké *[mimo podklady předmětu]* |
| přesnost | vyšší (0,1 %) | nižší (0,1–1 %), nutné korekce [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6), [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15), *[vlastní úvaha]* |
| OZ | ano | ne *[mimo podklady předmětu]* |

**Zdroje ke kapitole**

- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=6), [[25, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=10)
- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=3), [[26, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=15), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Cyklický A/D převodník v SI (s. 17–25)

![Schéma a časový diagram](magistr/B2M31IASA/img/si_adc.svg)

*Zjednodušeno podle: [[26, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19)*

Čtyři fáze na bit: 1. proud → N1, 2. tentýž proud → N2, 3. součet $2i$ → PN1, 4. porovnání $2i-I_{ref}$ a uložení bitu. Násobení dvěma tak nezávisí na poměru kapacit. Výpočet příkladu viz [kapitola 19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md) [[26, s. 18–24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26).

**Zdroje ke kapitole**

- [26] ŠUBRT, O. *Technika spínaných proudů (Switched-Current, SI)*: [[26, s. 18–24]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=18), [[26, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=19), [[26, s. 26]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-SIcells.pdf&page=26)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

