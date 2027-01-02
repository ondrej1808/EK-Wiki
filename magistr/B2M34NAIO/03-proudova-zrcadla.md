# 3 – Proudová zrcadla

Zesilovací stupně z téže přednášky jsou v [kap. 13](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F13-zesilovaci-stupne.md).

> **⚡ Rychlé shrnutí**
>
> - Dioda převede proud na $V_{GS}$, druhý tranzistor ho převede zpět: $\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}$ [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4).
> - Jednoduché: $r_{out}=r_{ds}$, minimum $V_{ON}$. Kaskoda: $g_mr_{ds}^2$, minimum $V_T+2V_{ON}$. Wilson: řádově totéž díky zpětné vazbě [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31).
> - Chyby: různé $V_{DS}$ (λ), rozdíl $V_T$ a $K'$, výstup v triodě [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7).
> - Poměr se dělá počtem **stejných jednotek**, nikdy délkou L [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10), [[18, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[18, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22).
> - Návrh: silná inverze a dlouhé L [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).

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
| **IASA** | předmět B2M31IASA |

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10), [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)
- [18] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[18, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[18, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Princip

Referenční tranzistor je zapojen jako **dioda** (hradlo spojené s drainem), takže je vždy v saturaci. Referenční proud si vynutí $V_{GS}$ a stejné $V_{GS}$ dostane výstupní tranzistor. V saturaci pak teče proud v poměru rozměrů [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5):

$$
\frac{I_{OUT}}{I_{REF}}=\frac{(W/L)_2}{(W/L)_1}
$$

Poměr nezávisí na $V_{TH}$, $\mu$ ani teplotě, protože ty jsou u obou tranzistorů stejné *[vlastní úvaha]*. **Použití [[3, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2):** rozvod předpětí po čipu, aktivní zátěž, násobení proudu, převod diferenčního signálu na jednoduchý.

![Tři proudová zrcadla](magistr/B2M34NAIO/img/proudova-zrcadla.svg)

V obrázku a v tabulce je minimální napětí psané přes $V_{GS}-V_T$. To se rovná $V_{DSAT}$ jen v silné inverzi, ve slabé je $V_{DSAT}$ asi 100 mV *[vlastní úvaha]*.

*Překresleno podle: a) [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5); b) [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22); c) [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30)*

![Jednoduché zrcadlo s napětími a proudy](magistr/B2M34NAIO/img/karta-zrcadlo.svg)

*Vlastní obrázek podle [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4); zeleně napětí, červeně proudy*

Malosignálově [[3, s. 13–14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13): dioda M1 je odpor $1/g_{m1}$, na hradle M2 není signál ($v_{gs2}=0$), a proto [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=14)

$$
\begin{gathered}r_{out}=r_{ds2}=\frac{1}{\lambda I_{D2}}=\frac{V_A}{I_{D2}}\\[6pt] V_{OUT(min)}=V_{GS2}-V_T=\sqrt{\frac{2I_{D2}}{K'S_2}}\end{gathered}
$$

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 2]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=2), [[3, s. 4]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=5), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 13–14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=13), [[3, s. 14]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=14), [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

**Kaskodové zrcadlo s napětími a proudy:**

![Kaskodové zrcadlo s vyznačenými napětími a proudy](magistr/B2M34NAIO/img/karta-kaskoda4.svg)

*Vlastní obrázek podle [[3, s. 22]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22); zeleně napětí, červeně proudy*

**Wilsonovo zrcadlo, stejné značení:**

![Wilsonovo zrcadlo s vyznačenými napětími a proudy](magistr/B2M34NAIO/img/karta-wilson.svg)

*Vlastní obrázek podle [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30); zeleně napětí, červeně proudy*

## Porovnání zapojení

| | Jednoduché | Kaskódové | Wilsonovo |
|---|---|---|---|
| $R_{out}$ | $r_o$ | $\approx g_{m4}r_{o4}r_{o2}$ | asi polovina kaskody |
| $V_{OUT,min}$ | $V_{GS}-V_T$ | $V_T+2(V_{GS}-V_T)$ | $V_T+2(V_{GS}-V_T)$ (viz rámeček níže) |
| $V_{IN}$ | $V_{GS}$ | $2V_{GS}$ | $2V_{GS}$ |
| Chyba z $V_{DS}$ | velká | velmi malá | velmi malá |
| Navíc | – | 2 tranzistory | 2 tranzistory |

Jednoduché a kaskódové zrcadlo jsou v přednášce 03 [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 22–23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22), Wilsonovo [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30). Řádky $V_{IN}$ a chyba z $V_{DS}$ jsou *[vlastní úvaha]*. **Tabulka přednášky [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31):**

| Zrcadlo | $r_{out}$ | $V_{OUT,min}$ | Přesnost |
|---|---|---|---|
| jednoduché | $r_{ds}$ | $V_{ON}$ | malá |
| kaskódové | $g_mr_{ds}^2$ | $V_T+2V_{ON}$ | výborná |
| Wilsonovo | $g_mr_{ds}^2$ | $2V_{ON}$ | výborná |

$V_{ON}=V_{DSAT}$. Přesný výstupní odpor kaskody [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24): $r_{out}=r_{ds4}[1+r_{ds2}(g_{m4}+g_{s4}+g_{ds4})]$, 10–100× víc než u jednoduchého [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21).

> [!warning] Pozor na Wilsona
>
> | | <span style="display:inline-block;width:120px"></span> |
> |---|---|
> | Hodnota $2V_{ON}$ neodpovídá zapojení na slidu 30: na zdroji výstupního tranzistoru je celé $V_{GS2}=V_T+V_{ON}$, takže minimum je **$V_T+2V_{ON}$**, stejně jako u kaskody [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30) a [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31). V testu uveď odvození; kdyby se chtělo číslo z tabulky, je to $2V_{ON}$. | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

**Proč má klasická kaskóda tak velké minimum:** hradlo M4 je na $2V_{GS}=2V_{TH}+2V_{DSAT}$. Drain M2 je o $V_{GS4}$ níž, tedy na $V_{TH}+V_{DSAT}$, ačkoli by stačilo $V_{DSAT}$. Zbytečně se ztrácí jedno $V_{TH}$ *[vlastní odvození podle* [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)*]*.

**Wilson proti kaskodě:** zapojení je skoro stejné, jen dioda dole není ve vstupní větvi (M1), ale ve výstupní (M2) [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30). Kaskoda výstupní proud jen odstíní, Wilson ho **měří a opravuje**: $I_{OUT}$ stoupne → stoupne $V_{GS2}$ → M1 se víc otevře → hradlo M4 klesne → $I_{OUT}$ se vrátí. Dioda M3 srovná $V_{DS1}$ s $V_{DS2}$, takže zmizí systematická chyba *[vlastní úvaha]*.

### Odvození $R_{out}$ kaskódy

![Měření výstupního odporu kaskody](magistr/B2M34NAIO/img/karta-kaskoda.svg)

*Vlastní obrázek podle [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24); zeleně napětí, červeně proudy*

Přiložím $v_x$ na drain M4 (hradla M2 a M4 jsou signálově na zemi), teče proud $i_x$. Na zdroji M4 je $v_s=i_xr_{o2}$, tedy $v_{gs4}=-i_xr_{o2}$ [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24):

$$
\begin{gathered}v_x=(i_x+g_{m4}i_xr_{o2})r_{o4}+i_xr_{o2}\ \\[6pt] \Rightarrow\ R_{out}=r_{o4}+r_{o2}+g_{m4}r_{o4}r_{o2}\\[6pt] \approx g_{m4}r_{o4}r_{o2}\end{gathered}
$$

![Náhradní obvod kaskody (pí model)](magistr/B2M34NAIO/img/karta-kaskoda-nahradni.svg)

*Vlastní obrázek podle [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24); zeleně napětí, červeně proudy*

Výsledek odpovídá přednášce [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24); na slidu jsou navíc $g_{s4}$ a $g_{ds4}$.

**Příklad:** $g_m$ = 7 µS, obě $r_o$ = 140 MΩ *[vlastní odvození podle* [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24)*]*:

$$
\begin{aligned}
R_{out}&=g_{m4}\,r_{o4}\,r_{o2}\\[4pt]
&=7\cdot10^{-6}\cdot(140\cdot10^6)^2\\[4pt]
&=\mathbf{137}\ \mathrm{G}\Omega 
\end{aligned}
$$

To je asi 980× víc než jednoduché zrcadlo. V praxi to dřív omezí svody *[vlastní úvaha]*.

### Zrcadlo s odpory ve zdrojích a Wilsonovo

![Zrcadlo s odpory a Wilsonovo zrcadlo](magistr/B2M34NAIO/img/zrcadla-dalsi.svg)

*Překresleno podle: a) [[3, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20); b) [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30)*

**Odpor ve zdroji [[3, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20):** $r_{out}=r_{ds2}[1+R_S(g_{m2}+g_{s2}+g_{ds2})]$. Je to tentýž vztah jako u kaskody, jen místo $r_{ds2}$ dolního tranzistoru je $R_S$. Slabina: úbytek na $R_S$ ubírá napětí a tranzistor hůř zůstane v saturaci [[3, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20), *[vlastní úvaha]*.

**Wilson [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30):** dioda M2 v sérii s výstupem snímá výstupní proud a řídí M1. Když $I_{OUT}$ vzroste, M1 stáhne hradlo M4 dolů *[vlastní úvaha]*. Odpor je řádu $g_mr_{ds}^2$, asi **polovina kaskody** [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30). U bipolární verze navíc kompenzuje bázové proudy (konečné β) *[mimo podklady předmětu]*. Dioda M3 ve vstupní větvi srovná $V_{DS1}=V_{DS2}=V_{GS}$. Bez ní (třítranzistorový Wilson [[18, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)) je $V_{DS1}=2V_{GS}$, a tedy malá chyba z $\lambda$ *[vlastní úvaha]*. **U zkoušky kresli čtyři tranzistory** jako v přednášce.

**Bipolární jednoduché zrcadlo** [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), $M_{id}=A_2/A_1$:

$$
M=\frac{I_2}{I_1}=M_{id}\,\frac{1+U_{CB2}/U_{AF}}{1+(1+M_{id})/\beta}
$$

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 20]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=20), [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21), [[3, s. 22–23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=22), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 24]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=24), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)
- [18] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[18, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[18, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Charakteristiky zrcadel

![Výstupní proud a odpor tří zrcadel](magistr/B2M34NAIO/img/zrcadla-charakteristiky.svg)

*Vlastní výpočet kvadratickým modelem bez body efektu: všechny tranzistory stejné, $I_{REF}$ = 100 µA, $V_{ON}$ = 0,1 V [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16), $V_T$ = 0,6 V, $\lambda$ = 0,046 V⁻¹, VDD = 2,5 V [[3, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=15); zdroj $I_{REF}$ má odpor $r_{ds}$ = 217 kΩ*

| | Jednoduché | Kaskodové | Wilsonovo |
|---|---|---|---|
| Změna $I_{OUT}$ mezi 1 a 2 V | 4,5 µA (4,5 %) | 0,01 µA (0,01 %) | 0,02 µA (0,02 %) |
| $r_{out}$ nad 0,8 V | 0,22 MΩ | 100 MΩ | 50 MΩ |
| $I_{OUT}$ při 0,5 V | 99 µA | 99 µA | **0** |
| Velký odpor od | 0,1 V | 0,8 V | 0,8 V |

*Hodnoty odečtené z grafu, vlastní výpočet*

**Co z grafu vyčíst** *[vlastní úvaha]*:

- **Sklon křivky je $1/r_{out}$.** Jednoduché zrcadlo stoupá, kaskoda a Wilson jsou vodorovné.
- **Kaskoda pod $V_T+2V_{ON}$ proud neztratí,** jen přijde o velký odpor: M4 přejde do triody a zbude odpor samotného M2. Proud spadne až kolem $V_{ON}$.
- **Wilson pod asi 0,7 V proud ztratí,** protože ve výstupní větvi je dioda M2 a ta potřebuje celé $V_{GS}$. Pod $V_T$ neteče nic. Graf zároveň potvrzuje minimum $V_T+2V_{ON}$ = 0,8 V, ne $2V_{ON}$ = 0,2 V z tabulky [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31).
- **Poloviční odpor Wilsona** [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30) dělá konečný odpor zdroje $I_{REF}$: ve smyčce je paralelně k $r_{ds1}$. S ideálním zdrojem by vyšel zhruba stejný jako u kaskody.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=15), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16), [[3, s. 30]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=30), [[3, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=31)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Zdroje chyb

Přednáška [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7) sčítá tři relativní příspěvky:

$$
\begin{gathered}\frac{\Delta I}{I}\approx(\lambda_2V_{DS2}-\lambda_1V_{DS1})\\[6pt] +\frac{KP_2-KP_1}{KP}\\[6pt] -\frac{2(V_{T2}-V_{T1})}{V_{GS}-V_T}\end{gathered}
$$

(Slide uvádí jen rozdíly; koeficient u $V_T$ je z derivace kvadratického zákona, $g_m/I_D=2/(V_{GS}-V_T)$.) *[vlastní úvaha]* Graf na [[3, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=9): pro $\lambda$ = 0,01 / 0,015 / 0,02 V⁻¹ je chyba při 5 V asi 5 / 7 / 9,5 %.

**Reference s odporem na VDD [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8):** $I_{REF}=\frac{V_{DD}-V_{GS}}{R}$. Citlivost $S^{I}_{VDD}\approx1$: o kolik procent se změní VDD, o tolik se změní i proud. Proto se používá referenční zdroj ([kap. 7](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F07-bandgap.md)) [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3).

![Reference proudu s odporem na VDD](magistr/B2M34NAIO/img/karta-reference.svg)

*Vlastní obrázek podle [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8)*

1. **Různé $V_{DS}$** (konečné $r_o$): $\dfrac{\Delta I}{I}\approx\dfrac{V_{DS2}-V_{DS1}}{V_A}$ [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=9). Pomůže delší L nebo kaskóda [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21).
2. **Výstup v triodové oblasti**, když $V_{DS2}<V_{DSAT}$: proud prudce klesne [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8).
3. **Náhodný mismatch** $V_{TH}$ a β: pomůže plocha a silná inverze ([kap. 2](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2F02-postup-navrhu-pvt-mismatch.md)) [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15).
4. **Systematický mismatch**: rozdílné L nebo orientace, WPE, STI, úbytek na sběrnici zdroje [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36). Chyba z úbytku $\Delta V_S$ na zdroji je $\frac{\Delta I}{I}\approx\frac{g_m}{I_D}\Delta V_S$: pro 10 V⁻¹ a 1 mV je to 1 % *[vlastní výpočet]*.

Orientační rozptyly podle [[18, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18): parametry 0,2–20 %, $V_{TH}$ 1–20 mV.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 7]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=7), [[3, s. 8]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=8), [[3, s. 9]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=9), [[3, s. 21]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=21)
- [9] BARRI, D. *Bandgap Reference (Introduction)*: [[9, s. 3]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C02-bandgap-uvod.pdf&page=3)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 27]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=27), [[15, s. 36]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=36)
- [18] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[18, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Poměry a násobitel m

![Tři způsoby násobení proudu](magistr/B2M34NAIO/img/zrcadla-pomery.svg)

*Překresleno podle: [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10)*

| Zápis | Význam | Poměr |
|---|---|---|
| `m = 5` | 5 paralelních kusů v jednom symbolu | 1 : 5 |
| `M2<0:4>` | 5 samostatných instancí (0 až 4) | 1 : 5 |
| M2 a M3 v sérii, společné hradlo | dvojnásobná délka | 1 : 0,5 |

> [!important] Pravidlo
>
> Poměr se dělá **počtem stejných jednotek** (stejné W i L), nikdy změnou L [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28). Skutečné rozměry se liší od nakreslených o konstantu ($W-\Delta W$, $L-\Delta L$), takže poměr různě velkých tranzistorů nesedí [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3), *[vlastní úvaha]*. Slidy z IASA [[18, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22) přímo varují před různým L.

![Poměr délkou a poměr počtem jednotek](magistr/B2M34NAIO/img/ustni-pomer-delek.svg)

*Vlastní obrázek podle: [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3), [[3, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11)*

**Layout poměru 1 : 2 podle přednášky [[3, s. 10–12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=10):** jednotky B A B ve dvou řadách nad sebou, dummy kolem dokola, stejné kontakty, vyvážený přívod k source, bulk kontakty, krátké citlivé uzly. Na slidu je jednotka 6,25/1 µm.

Zlomek 2 : 3 udělám jako 2 jednotky v referenci a 3 ve výstupu [[18, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21).

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 10–12]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=10), [[3, s. 11]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=11)
- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10)
- [15] BARRI, D. *OpAmp Layout (Floorplan + Matching + WPE + CM Routing)*: [[15, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C09-layout-oz.pdf&page=28)
- [16] *Model tranzistoru MOSFET*: [[16, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=3)
- [18] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[18, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[18, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Volby při návrhu

- **IC = 10–25** → $V_{DSAT}$ ≈ 200–300 mV. Silná inverze = malé $g_m/I_D$ = malá citlivost na $\Delta V_{TH}$; víc už ubírá napěťovou rezervu [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17).
- **Dlouhé L** (10 µm i víc) → velké $r_o=V_A/I_D$ a lepší shoda [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18).
- **Pravidlo VDD/3** [[11, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=28)**:** v okruhu PMOS zrcadlo – dif. pár – proudový zdroj připadne na každý prvek asi třetina napájení. Při VDD = 1,8 V je to 0,6 V, tedy s rezervou víc než $V_{DSAT}$ *[vlastní úvaha]*.
- **Ibias** malý: šetří spotřebu a dává velké $r_o$. Příliš malý zhorší rychlost a při 125 °C je srovnatelný se svody *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=17), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[11, s. 28]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=28)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Příklady z přednášky

**Technologie** GPDK 90 nm: $KP_n$ = 490 µA/V², $KP_p$ = 200 µA/V², $V_T$ = 0,6 V, $\lambda$ = 0,046 V⁻¹, VDD = 2,5 V [[3, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=15).

**A) Jednoduché zrcadlo 10 µA → 100 µA** [[3, s. 16–19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16)

**1. Délka kanálu** [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16): delší kanál má menší $\lambda$ a lepší shodu.

$$
\begin{aligned}
L&=5L_{min}\\[4pt]
&=5\cdot0{,}09\\[4pt]
&=\mathbf{0{,}45}\ \mu \mathrm{m}
\end{aligned}
$$

**2. Napětí** [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16): volím $V_{ON}$ = 0,1 V, proto je $V_{OUT(min)}$ = 0,1 V.

$$
\begin{aligned}
V_{GS}&=V_T+V_{ON}\\[4pt]
&=0{,}6+0{,}1\\[4pt]
&=\mathbf{0{,}7}\ \mathrm{V}
\end{aligned}
$$

**3. Šířka výstupního tranzistoru** [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17): slide má 18,3, volím 20 µm.

$$
\begin{aligned}
W_2&=\frac{2\,L\,I_{OUT}}{KP\,V_{ON}^2}\\[4pt]
&=\frac{2\cdot0{,}45\cdot100}{490\cdot0{,}1^2}\\[4pt]
&=\mathbf{18{,}4}\ \mu \mathrm{m}\to\mathbf{20}\ \mu \mathrm{m}
\end{aligned}
$$

**4. Šířka referenčního tranzistoru** [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17): poměr proudů je 1 : 10.

$$
\begin{aligned}
W_1&=\frac{W_2}{10}\\[4pt]
&=\frac{20}{10}\\[4pt]
&=\mathbf{2}\ \mu \mathrm{m}
\end{aligned}
$$

**5. Výstupní odpor** [[3, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=19)

$$
\begin{aligned}
r_{out}&=\frac{1}{\lambda\,I_{OUT}}\\[4pt]
&=\frac{1}{0{,}046\cdot100\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{217}\ \mathrm{k}\Omega 
\end{aligned}
$$

**6. Transkonduktance vstupu** [[3, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=19), *[vlastní výpočet]*

$$
\begin{aligned}
g_{m1}&=\frac{2I_{REF}}{V_{ON}}\\[4pt]
&=\frac{2\cdot10\ \mu \mathrm{A}}{0{,}1\ \mathrm{V}}\\[4pt]
&=\mathbf{200}\ \mu \mathrm{S}
\end{aligned}
$$

**7. PMOS zdroj referenčního proudu**, L = 90 nm [[3, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=18)

$$
\begin{aligned}
W_3&=\frac{2\,L\,I_{REF}}{KP_p\,V_{ON}^2}\\[4pt]
&=\frac{2\cdot0{,}09\cdot10}{200\cdot0{,}1^2}\\[4pt]
&=\mathbf{0{,}9}\ \mu \mathrm{m}
\end{aligned}
$$

**B) Totéž jako kaskoda**, L = 90 nm [[3, s. 25–29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=25)

**1. Šířky:** výstup 3,7 µm, reference desetkrát méně, tedy 0,37 µm.

$$
\begin{aligned}
W_2&=\frac{2\,L\,I_{OUT}}{KP\,V_{ON}^2}\\[4pt]
&=\frac{2\cdot0{,}09\cdot100}{490\cdot0{,}1^2}\\[4pt]
&=\mathbf{3{,}67}\ \mu \mathrm{m}
\end{aligned}
$$

**2. Transkonduktance**

$$
\begin{aligned}
g_m&=\frac{2I_{OUT}}{V_{ON}}\\[4pt]
&=\frac{2\cdot100\ \mu \mathrm{A}}{0{,}1\ \mathrm{V}}\\[4pt]
&=\mathbf{2}\ \mathrm{mS}
\end{aligned}
$$

**3. Výstupní odpor**

$$
\begin{aligned}
r_{out}&=g_m\,r_{ds}^2\\[4pt]
&=2\ \mathrm{mS}\cdot(217\ \mathrm{k}\Omega )^2\\[4pt]
&=\mathbf{94}\ \mathrm{M}\Omega 
\end{aligned}
$$

**4. Nejmenší výstupní napětí** *[vlastní odvození podle* [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23)*]*

$$
\begin{aligned}
V_{OUT(min)}&=V_T+2V_{ON}\\[4pt]
&=0{,}6+2\cdot0{,}1\\[4pt]
&=\mathbf{0{,}8}\ \mathrm{V}
\end{aligned}
$$

> [!note] Dvě nepřesnosti na slidech
>
> $C_{ox}$ „0,0008 pF“ [[3, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=15) nesedí na $KP$ = 490 µA/V²; s $\mu$ = 0,062 m²/Vs vychází 0,008 pF/µm². Kaskoda s L = 90 nm používá stejné $\lambda$ jako zrcadlo s 450 nm; ve skutečnosti by $\lambda$ byla větší a odpor menší *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [3] JAKOVENKO, J. *Proudová zrcadla a základní zesilovací stupně*: [[3, s. 15]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=15), [[3, s. 16]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16), [[3, s. 16–19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=16), [[3, s. 17]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=17), [[3, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=18), [[3, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=19), [[3, s. 23]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=23), [[3, s. 25–29]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/P03-proudova-zrcadla.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).

## Vlastní příklad metodou gm/ID: návrh pCM

**Zadání:** PMOS HV zrcadlo $I_{REF}$ = 1 µA, $I_{OUT}$ = 3 µA, $V_{DSAT}$ asi 250 mV, chyba od $V_{DS}$ do 0,5 % při rozdílu 0,5 V. $I_\square$ = 105,8 nA, $V_A$ ≈ 14 V/µm · L (*odhad z [[12, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=18): $r_o$ = 103 MΩ při 1,4 µA a L = 10 µm dává 14,4 V/µm*) *[vlastní zadání]*.

**1. Inverzní koeficient:** volím IC = 10, model EKV dá $V_{DSAT}$ ≈ 243 mV *[mimo podklady předmětu]*.

**2. Délka kanálu** z dovolené chyby 0,5 % při rozdílu 0,5 V *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*

$$
\begin{aligned}
V_A&=\frac{\Delta V_{DS}}{\text{chyba}}\\[4pt]
&=\frac{0{,}5\ \mathrm{V}}{0{,}005}\\[4pt]
&=\mathbf{100}\ \mathrm{V}
\end{aligned}
$$

$$
\begin{aligned}
L&=\frac{V_A}{14\ \mathrm{V}/\mu \mathrm{m}}\\[4pt]
&=\frac{100}{14}\\[4pt]
&=\mathbf{7{,}1}\ \mu \mathrm{m}\to\mathbf{10}\ \mu \mathrm{m}
\end{aligned}
$$

S L = 10 µm je $V_A$ = 140 V a chyba 0,5/140 = 0,36 %.

**3. Šířka jedné jednotky** *[vlastní odvození podle* [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)*]*

$$
\begin{aligned}
W&=\frac{I_D\,L}{I_\square\,IC}\\[4pt]
&=\frac{1\cdot10}{0{,}1058\cdot10}\\[4pt]
&=\mathbf{9{,}45}\ \mu \mathrm{m}
\end{aligned}
$$

**4. Poměr:** reference m = 1, výstup m = 3 *[vlastní odvození podle* [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10)*]*.

**5. Výstupní odpor** *[vlastní odvození podle* [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18)*]*

$$
\begin{aligned}
R_{out}&=\frac{V_A}{I_{OUT}}\\[4pt]
&=\frac{140\ \mathrm{V}}{3\ \mu \mathrm{A}}\\[4pt]
&=\mathbf{47}\ \mathrm{M}\Omega 
\end{aligned}
$$

**6. Mismatch** jedné jednotky proti druhé, $A_{VT}$ = 5 mV·µm, $g_m/I_D$ ≈ 7 V⁻¹ *[vlastní odvození podle* [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)*]*

$$
\begin{aligned}
\sigma(\Delta V_{TH})&=\frac{A_{VT}}{\sqrt{WL}}\\[4pt]
&=\frac{5}{\sqrt{94{,}5}}\\[4pt]
&=\mathbf{0{,}51}\ \mathrm{mV}
\end{aligned}
$$

$$
\begin{aligned}
\sigma\!\left(\frac{\Delta I}{I}\right)&=\frac{g_m}{I_D}\,\sigma(\Delta V_{TH})\\[4pt]
&=7\ \mathrm{V}^{-1}\cdot0{,}51\ \mathrm{mV}\\[4pt]
&=\mathbf{0{,}36}\ \%
\end{aligned}
$$

S příspěvkem β vyjde 0,37 %.

**Výsledek ze cvičení [[12, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=5), [[11, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=31):** nCM $I_{bias}$ = 0,35 µA (W/L = 0,9/10), m = 8 dá $I_{TAIL}$ = 2,8 µA, m = 5 dá $I_{out}$ = 1,75 µA. Podmínka W ≥ 2,5 µm se splní současným prodloužením L (W/L a tedy IC zůstane) *[vlastní odvození podle* [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19)*]*.

**Zdroje ke kapitole**

- [11] BARRI, D. *Current Mirrors (CM) in ICs*: [[11, s. 10]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=10), [[11, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=18), [[11, s. 19]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=19), [[11, s. 31]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C04-proudova-zrcadla.pdf&page=31)
- [12] BARRI, D. *Differential Pair (DP) in ICs*: [[12, s. 5]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=5), [[12, s. 18]](pdfviewer.html?file=magistr/B2M34NAIO/pdf/C05-diferencni-par.pdf&page=18)
- [19] ŠUBRT, O. *Mikropříkonové obvody – obvodové řešení, vlastnosti*: [[19, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Micropower_circuits_lecture_1.2.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M34NAIO%7Cmagistr%2FB2M34NAIO%2Fliteratura.md).
