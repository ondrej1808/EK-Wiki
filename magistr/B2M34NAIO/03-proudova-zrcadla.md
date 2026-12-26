# 3 – Proudová zrcadla

*Zdroj: [cvičení 004, s. 8–36](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=8); [Current Mirrors (IASA), s. 2–26](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=2); [cvičení 005, s. 3–6](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=3). **Hlavní zdroj:** přednáška [`03 Proudové zrcadlo` s. 2–31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2). Zesilovací stupně z téže přednášky jsou v [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).*

> **⚡ Rychlé shrnutí**
>
> - Dioda převede proud na $V_{GS}$, druhý tranzistor ho převede zpět: $\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}$.
> - Jednoduché: $r_{out}=r_{ds}$, minimum $V_{ON}$. Kaskoda: $g_mr_{ds}^2$, minimum $V_T+2V_{ON}$. Wilson: řádově totéž díky zpětné vazbě.
> - Chyby: různé $V_{DS}$ (λ), rozdíl $V_T$ a $K'$, výstup v triodě.
> - Poměr se dělá počtem **stejných jednotek**, nikdy délkou L.
> - Návrh: silná inverze a dlouhé L.

**Zkratky v kapitole**

| Zkratka | Význam |
|---|---|
| **VDD** | kladné napájení |
| **WPE** | vliv blízké hrany jámy na práh (Well Proximity Effect) |
| **STI** | izolační příkop z oxidu (Shallow Trench Isolation) |
| **IC** | inverzní koeficient, míra inverze kanálu (Inversion Coefficient) |
| **PMOS** | MOSFET s kanálem typu P, vede při záporném $V_{GS}$ |
| **GPDK** | cvičný PDK firmy Cadence (Generic PDK) |
| **pCM** | PMOS proudové zrcadlo (Current Mirror) |
| **HV** | vysokonapěťový tranzistor (tlustší oxid) |
| **EKV** | model MOSFETu spojitý přes všechny inverze (Enz, Krummenacher, Vittoz) |
| **nCM** | NMOS proudové zrcadlo (Current Mirror) |

## Princip

Referenční tranzistor je zapojen jako **dioda** (hradlo spojené s drainem), takže je vždy v saturaci. Referenční proud si vynutí $V_{GS}$ a stejné $V_{GS}$ dostane výstupní tranzistor. V saturaci pak teče proud v poměru rozměrů:

$$
\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}
$$

*Zdroj: [03, s. 4–5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4)*

Poměr nezávisí na $V_{TH}$, $\mu$ ani teplotě, protože ty jsou u obou tranzistorů stejné. **Použití ([03 s. 2](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2)):** rozvod předpětí po čipu, aktivní zátěž, násobení proudu, převod diferenčního signálu na jednoduchý.

![Tři proudová zrcadla](magistr/B2M34NAIO/img/proudova-zrcadla.svg)

*Překresleno podle: a) [03, s. 5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5); b) [03, s. 22](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22); c) wide-swing je mimo přednášky*

Malosignálově ([03 s. 13–14](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13)): dioda M1 je odpor $1/g_{m1}$, na hradle M2 není signál ($v_{gs2}=0$), a proto

$$
r_{out}=r_{ds2}=\frac{1}{\lambda I_{D2}}=\frac{V_A}{I_{D2}},\qquad V_{OUT(min)}=V_{GS2}-V_T=\sqrt{\frac{2I_{D2}}{K'S_2}}
$$

*Zdroj: [03, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8); [03, s. 14](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=14)*

## Porovnání zapojení

| | Jednoduché | Kaskódové | Wide-swing kaskóda (*mimo podklady*) |
|---|---|---|---|
| $R_{out}$ | $r_o$ | $\approx g_{m4}r_{o4}r_{o2}$ | $\approx g_{m4}r_{o4}r_{o2}$ |
| $V_{OUT,min}$ | $V_{DSAT}$ | $V_{TH}+2V_{DSAT}$ | $2V_{DSAT}$ |
| $V_{IN}$ | $V_{GS}$ | $2V_{GS}$ | $V_{GS}$ |
| Chyba z $V_{DS}$ | velká | velmi malá | velmi malá |
| Navíc | – | 2 tranzistory | 2 tranzistory + předpětí $V_B$ |

Jednoduché a kaskódové zrcadlo jsou v přednášce 03 ([03, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8); [03, s. 22–23](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22)), wide-swing ne. **Tabulka přednášky ([03, s. 31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)):**

| Zrcadlo | $r_{out}$ | $V_{OUT,min}$ | Přesnost |
|---|---|---|---|
| jednoduché | $r_{ds}$ | $V_{ON}$ | malá |
| kaskódové | $g_mr_{ds}^2$ | $V_T+2V_{ON}$ | výborná |
| Wilsonovo | $g_mr_{ds}^2$ | $2V_{ON}$ | výborná |

$V_{ON}=V_{DSAT}$. Přesný výstupní odpor kaskody ([03, s. 24](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24)): $r_{out}=r_{ds4}[1+r_{ds2}(g_{m4}+g_{s4}+g_{ds4})]$, 10–100× víc než u jednoduchého.

> [!warning] Pozor na Wilsona
>
> | | <span style="display:inline-block;width:120px"></span> |
> |---|---|
> | Hodnota $2V_{ON}$ neodpovídá zapojení na s. 30: na zdroji výstupního tranzistoru je celé $V_{GS2}=V_T+V_{ON}$, takže minimum je **$V_T+2V_{ON}$**, stejně jako u kaskody ([03, s. 30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30) a [03, s. 31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)). V testu uveď odvození; kdyby se chtělo číslo z tabulky, je to $2V_{ON}$. | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

**Proč má klasická kaskóda tak velké minimum:** hradlo M4 je na $2V_{GS}=2V_{TH}+2V_{DSAT}$. Drain M2 je o $V_{GS4}$ níž, tedy na $V_{TH}+V_{DSAT}$, ačkoli by stačilo $V_{DSAT}$. Zbytečně se ztrácí jedno $V_{TH}$.

**Wide-swing:** hradla kaskod se napájejí z $V_B=V_{TH}+2V_{DSAT}$, takže M1 i M2 mají $V_{DS}=V_{DSAT}$ (v praxi o 50–100 mV víc). Předpětí $V_B$ dělá např. diodový tranzistor s poměrem W/L čtyřikrát menším: jeho $V_{OV}$ je při stejném proudu dvojnásobné.

### Odvození $R_{out}$ kaskódy

Přiložím $v_x$ na drain M4 (hradla M2 a M4 jsou signálově na zemi), teče proud $i_x$. Na zdroji M4 je $v_s=i_xr_{o2}$, tedy $v_{gs4}=-i_xr_{o2}$:

$$
v_x=(i_x+g_{m4}i_xr_{o2})r_{o4}+i_xr_{o2}\ \Rightarrow\ R_{out}=r_{o4}+r_{o2}+g_{m4}r_{o4}r_{o2}\approx g_{m4}r_{o4}r_{o2}
$$

*Zdroj: [03, s. 24](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24) (výsledek; na slidu navíc $g_{s4}$ a $g_{ds4}$)*

**Příklad:** $g_m$ = 7 µS, obě $r_o$ = 140 MΩ → $R_{out}\approx7\cdot10^{-6}\cdot(140\cdot10^6)^2=137$ GΩ, tedy asi 980× víc než jednoduché zrcadlo (v praxi to dřív omezí svody).

### Zrcadlo s odpory ve zdrojích a Wilsonovo

![Zrcadlo s odpory a Wilsonovo zrcadlo](magistr/B2M34NAIO/img/zrcadla-dalsi.svg)

*Překresleno podle: a) [03, s. 20](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20); b) [Current Mirrors (IASA), s. 23](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23). Přednáška na [03, s. 30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30) kreslí Wilsona se čtyřmi tranzistory (navíc dioda ve vstupní větvi)*

**Odpor ve zdroji ([03 s. 20](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20)):** $r_{out}=r_{ds2}[1+R_S(g_{m2}+g_{s2}+g_{ds2})]$. Je to tentýž vztah jako u kaskody, jen místo $r_{ds2}$ dolního tranzistoru je $R_S$. Slabina: úbytek na $R_S$ ubírá napětí a tranzistor hůř zůstane v saturaci.

**Wilson ([03 s. 30](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30)):** diodový M2 v sérii s výstupem snímá výstupní proud a řídí M1. Když $I_{OUT}$ vzroste, M1 stáhne hradlo M3 dolů. Odpor je řádu $g_mr_{ds}^2$, asi **polovina kaskody**. U bipolární verze navíc kompenzuje bázové proudy (konečné β). Jednoduchá verze má $V_{DS1}\ne V_{DS2}$, a tedy systematickou chybu.

**Bipolární jednoduché zrcadlo** ([Current Mirrors (IASA), s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)), $M_{id}=A_2/A_1$:

$$
M=\frac{I_2}{I_1}=M_{id}\,\frac{1+U_{CB2}/U_{AF}}{1+(1+M_{id})/\beta}
$$

*Zdroj: [Current Mirrors (IASA), s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), rov. 2*

## Zdroje chyb

Přednáška ([03 s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7)) sčítá tři relativní příspěvky:

$$
\frac{\Delta I}{I}\approx(\lambda_2V_{DS2}-\lambda_1V_{DS1})+\frac{KP_2-KP_1}{KP}-\frac{2(V_{T2}-V_{T1})}{V_{GS}-V_T}
$$

*Zdroj: [03, s. 7](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7); koeficient u $V_T$ je vlastní odvození*

(Slide uvádí jen rozdíly; koeficient u $V_T$ je z derivace kvadratického zákona, $g_m/I_D=2/V_{OV}$.) Graf na [03, s. 9](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=9): pro $\lambda$ = 0,01 / 0,015 / 0,02 V⁻¹ je chyba při 5 V asi 5 / 7 / 9,5 %.

**Reference s odporem na VDD ([03, s. 8](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)):** $I_{REF}=\frac{V_{DD}-V_{GS}}{R}$. Citlivost $S^{I}_{VDD}\approx1$: o kolik procent se změní VDD, o tolik se změní i proud. Proto se používá referenční zdroj ([kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md)).


1. **Různé $V_{DS}$** (konečné $r_o$): $\dfrac{\Delta I}{I}\approx\dfrac{V_{DS2}-V_{DS1}}{V_A}$. Pomůže delší L nebo kaskóda.
2. **Výstup v triodové oblasti**, když $V_{DS2}<V_{DSAT}$: proud prudce klesne.
3. **Náhodný mismatch** $V_{TH}$ a β: pomůže plocha a silná inverze ([kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md)).
4. **Systematický mismatch**: rozdílné L nebo orientace, WPE, STI, úbytek na sběrnici zdroje. Chyba z úbytku $\Delta V_S$ na zdroji je $\frac{\Delta I}{I}\approx\frac{g_m}{I_D}\Delta V_S$: pro 10 V⁻¹ a 1 mV je to 1 %.

Orientační rozptyly podle [Current Mirrors (IASA), s. 18](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18): parametry 0,2–20 %, $V_{TH}$ 1–20 mV.

## Poměry a násobitel m

![Tři způsoby násobení proudu](magistr/B2M34NAIO/img/zrcadla-pomery.svg)

*Překresleno podle: [cvičení 004, s. 10](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10)*

| Zápis | Význam | Poměr |
|---|---|---|
| `m = 5` | 5 paralelních kusů v jednom symbolu | 1 : 5 |
| `M2<0:4>` | 5 samostatných instancí (0 až 4) | 1 : 5 |
| M2 a M3 v sérii, společné hradlo | dvojnásobná délka | 1 : 0,5 |

> [!important] Pravidlo
>
> Poměr se dělá **počtem stejných jednotek** (stejné W i L), nikdy změnou L. Skutečné rozměry se liší od nakreslených o konstantu ($W-\Delta W$, $L-\Delta L$), takže poměr různě velkých tranzistorů nesedí. Slidy z IASA ([Current Mirrors (IASA), s. 22](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22)) přímo varují před různým L.

**Layout poměru 1 : 2 podle přednášky ([03 s. 10–12](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=10)):** jednotky B A B ve dvou řadách nad sebou, dummy kolem dokola, stejné kontakty, vyvážený přívod k source, bulk kontakty, krátké citlivé uzly. Na slidu je jednotka 6,25/1 µm.

Zlomek 2 : 3 udělám jako 2 jednotky v referenci a 3 ve výstupu ([Current Mirrors (IASA), s. 21](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21)).

## Volby při návrhu

- **IC = 10–25** → $V_{DSAT}$ ≈ 200–300 mV. Silná inverze = malé $g_m/I_D$ = malá citlivost na $\Delta V_{TH}$; víc už ubírá napěťovou rezervu ([cvičení 004, s. 17](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17)).
- **Dlouhé L** (10 µm i víc) → velké $r_o=V_A/I_D$ a lepší shoda ([cvičení 004, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)).
- **Pravidlo VDD/3** ([cvičení 004, s. 28](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=28))**:** v okruhu PMOS zrcadlo – dif. pár – proudový zdroj připadne na každý prvek asi třetina napájení. Při VDD = 1,8 V je to 0,6 V, tedy s rezervou víc než $V_{DSAT}$.
- **Ibias** malý: šetří spotřebu a dává velké $r_o$. Příliš malý zhorší rychlost a při 125 °C je srovnatelný se svody.

## Příklady z přednášky (03 s. 15–29)

**📖 Slidy:** [03, s. 15](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=15)

**Technologie** GPDK 90 nm: $KP_n$ = 490 µA/V², $KP_p$ = 200 µA/V², $V_T$ = 0,6 V, $\lambda$ = 0,046 V⁻¹, VDD = 2,5 V.

**A) Jednoduché zrcadlo 10 µA → 100 µA** ([03, s. 16–19](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16))
1. $L=5L_{min}=0{,}45$ µm (menší $\lambda$, lepší shoda).
2. Volím $V_{ON}=0{,}1$ V → $V_{GS}=0{,}7$ V, $V_{OUT(min)}$ = 0,1 V.
3. $W_2=\dfrac{2LI_{OUT}}{KP\,V_{ON}^2}=\dfrac{2\cdot0{,}45\cdot100}{490\cdot0{,}01}=18{,}4$ → **20 µm**; $W_1=W_2/10$ = **2 µm**.
4. $r_{out}=\dfrac{1}{0{,}046\cdot100\,\mu}$ = **217 kΩ**, $g_{m1}=\frac{2\cdot10\,\mu}{0{,}1}$ = 200 µS.
5. PMOS zdroj referenčního proudu, L = 90 nm: $W_3=\frac{2\cdot0{,}09\cdot10}{200\cdot0{,}01}$ = 0,9 µm.

**B) Totéž jako kaskoda** ([03, s. 25–29](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=25)), L = 90 nm: $W_2=\frac{2\cdot0{,}09\cdot100}{490\cdot0{,}01}$ = 3,67 → 3,7 µm, $W_1$ = 0,37 µm. $g_m=\frac{2\cdot100\,\mu}{0{,}1}$ = 2 mS, $r_{out}\approx g_mr_{ds}^2=2\,\text{m}\cdot(217\,\text{k})^2$ = **94 MΩ**. $V_{OUT(min)}=V_T+2V_{ON}$ = **0,8 V**.

> [!note] Dvě nepřesnosti na slidech
>
> $C_{ox}$ „0,0008 pF“ nesedí na $KP$ = 490 µA/V²; s $\mu$ = 0,062 m²/Vs vychází 0,008 pF/µm². Kaskoda s L = 90 nm používá stejné $\lambda$ jako zrcadlo s 450 nm; ve skutečnosti by $\lambda$ byla větší a odpor menší.

## Vlastní příklad metodou gm/ID: návrh pCM

**Zadání:** PMOS HV zrcadlo $I_{REF}$ = 1 µA, $I_{OUT}$ = 3 µA, $V_{DSAT}$ asi 250 mV, chyba od $V_{DS}$ do 0,5 % při rozdílu 0,5 V. $I_\square$ = 105,8 nA, $V_A$ ≈ 14 V/µm · L (*odhad z [cvičení 005, s. 18](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=18): $r_o$ = 103 MΩ při 1,4 µA a L = 10 µm dává 14,4 V/µm*).

1. **IC:** 10 (model EKV dá $V_{DSAT}$ ≈ 243 mV).
2. **L:** $V_A\ge0{,}5/0{,}005=100$ V → $L\ge7{,}1$ µm, volím **10 µm** ($V_A$ = 140 V, chyba $0{,}5/140=0{,}36$ %).
3. **W jednotky:** $W=\dfrac{1\cdot10}{0{,}1058\cdot10}=9{,}45$ µm.
4. **Poměr:** reference m = 1, výstup m = 3.
5. **Rout:** $140\text{ V}/3\text{ µA}=47$ MΩ.
6. **Mismatch** jedné jednotky proti druhé ($A_{VT}$ = 5 mV·µm, $g_m/I_D$ ≈ 7): $\sigma(\Delta V_{TH})=5/\sqrt{94{,}5}=0{,}51$ mV → $\sigma(\Delta I/I)\approx0{,}36$ % (s příspěvkem β 0,37 %).

**Výsledek ze cvičení ([cvičení 005, s. 5](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=5); [cvičení 004, s. 31](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=31)):** nCM $I_{bias}$ = 0,35 µA (W/L = 0,9/10), m = 8 dá $I_{TAIL}$ = 2,8 µA, m = 5 dá $I_{out}$ = 1,75 µA. Podmínka W ≥ 2,5 µm se splní současným prodloužením L (W/L a tedy IC zůstane).
