# 13 Proudová zrcadla

## Základní bipolární zrcadlo

![Základní proudové zrcadlo](magistr/B2M31IASA/img/cm_zakladni.svg)

*Překresleno podle: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*

Oba tranzistory mají stejné $U_{BE}$, takže poměr kolektorových proudů určují jen plochy emitorů: $I_{C2}/I_{C1} = A_2/A_1$ [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[11, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1).

**Odvození s konečným β (stejné plochy):**

1. $I_{C1} = I_{C2} = I_C$, bázové proudy $I_{B1}=I_{B2}=I_C/\beta$ *[vlastní výpočet]*
2. KCL v uzlu kolektoru T1: $I_1 = I_C + 2I_C/\beta$ *[vlastní výpočet]*
3. $I_2 = I_C$, tedy *[vlastní výpočet]*

$$
\boxed{M = \frac{I_2}{I_1} = \frac{1}{1+\frac{2}{\beta}}}
$$

*Vlastní odvození z: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*

Obecně s poměrem ploch $M_{id} = A_2/A_1$ a Earlyho jevem:

$$
M = M_{id}\,\frac{1+U_{CB2}/U_{AF}}{1+(1+M_{id})/\beta}
$$

$$
R_{out} = r_{CE2}\approx\frac{U_{AF}}{I_2}
$$

*Zdroj: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*

- Chyba od β je asi $-2/\beta$ (β = 100 → −2 %) *[vlastní výpočet podle* [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*]*.
- Chyba od Earlyho jevu: pro $U_{AF} = 80$ V a $U_{CB2} = 5$ V je +6 %. Bývá větší než chyba od β *[vlastní výpočet podle* [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*]*.
- $R_{out}$: $U_{AF} = 80$ V, $I = 1$ mA → 80 kΩ *[vlastní výpočet]*.
- Na každý další výstup přibude jeden bázový proud: $n$ výstupů → $M = 1/(1+(n+1)/\beta)$ [[10, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=5), *[vlastní výpočet]*.

> [!important] Rozpor teploty a proudu
>
> Rozdíl $\Delta U_{BE} = 1$ mV změní poměr proudů o $e^{1/25{,}85}-1 = 3{,}9$ %. Zrcadla potřebují souběh a **stejnou teplotu** *[vlastní výpočet]*.

**🟡 Simulace s kuličkami.** Jak T1 nastaví společné napětí bází a výstupy kopírují proud v poměru ploch. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=zrcadlo" class="applet-frame" title="Kuličky: proudové zrcadlo" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=5)
- [11] *Proudová zrcadla*: [[11, s. 1]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Wilsonovo zrcadlo

![Wilsonovo zrcadlo](magistr/B2M31IASA/img/cm_wilson.svg)

*Překresleno podle: [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*

Odvození pro stejná β (bázové proudy $I_C/\beta$):

1. T1, T2 mají stejné $U_{BE}$: $I_{C1} = I_{C2} = I_C$ *[vlastní výpočet]*.
2. Emitor T3 dodává kolektor T2 a obě báze: $I_{E3} = I_C + \frac{2I_C}{\beta} = I_C\frac{\beta+2}{\beta}$ *[vlastní výpočet]*.
3. $I_2 = I_{C3} = \frac{\beta}{\beta+1}I_{E3} = I_C\frac{\beta+2}{\beta+1}$ *[vlastní výpočet]*
4. $I_1 = I_C + I_{B3} = I_C + \frac{I_{E3}}{\beta+1} = I_C\left(1+\frac{\beta+2}{\beta(\beta+1)}\right)$ *[vlastní výpočet]*
5. Podíl:

$$
\frac{I_2}{I_1} = \frac{\beta(\beta+2)}{\beta(\beta+1)+\beta+2} = \frac{\beta^2+2\beta}{\beta^2+2\beta+2}
$$

$$
\boxed{M = 1-\frac{2}{\beta^2+2\beta+2}}
$$

*Vlastní odvození z: [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*

Pro různá zesílení uvádí zdroj $M \approx 1 - \dfrac{2(\beta_1-\beta_2)+2}{\beta_1\beta_3+2\beta_1+2}$. **Rozdíl β je tedy horší než jejich konečná velikost.** [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), *[vlastní úvaha]*

$$
R_{out}\approx \frac{\beta}{2}\,r_{CE}
$$

*Zdroj: [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*

| | <span style="display:inline-block;width:120px"></span> |
|---|---|
| **Proč je $R_{out}$ velký:** vzroste-li $I_2$, vzroste proud T2 a přes zrcadlo i proud T1. Ten odebere proud z báze T3 a $I_2$ zase klesne (záporná zpětná vazba) *[vlastní úvaha]*. Cena: výstup potřebuje aspoň $U_{BE}+U_{CE,sat}$ *[vlastní výpočet]*. | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

**🟡 Simulace s kuličkami.** Co udělá výstupní proud, když se mění výstupní napětí. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=wilson" class="applet-frame" title="Kuličky: Wilsonovo zrcadlo" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Kaskodové zrcadlo

![Kaskodové zrcadlo](magistr/B2M31IASA/img/cm_kaskoda.svg)

*Překresleno podle: [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*

$$
M = \frac{1}{1+\frac4\beta+\frac{2}{\beta^2}},\qquad R_{out}\approx\frac{\beta}{2}\,r_{CE}
$$

*Zdroj: [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*

T4 drží na kolektoru T2 stálé napětí, takže se výstupní napětí na T2 nepřenese (malý Earlyho jev). Chyba od β je ale dvojnásobná proti základnímu zrcadlu [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15), *[vlastní výpočet]*.

> [!warning] Pozor na výstupní odpor kaskody
>
> Učebnicový výsledek pro samotnou bipolární kaskodu s pevným napětím báze je $R_{out}\to\beta r_{CE}$ *[mimo podklady předmětu]*. Zdroj uvádí $\beta/(2g_{CE})$ [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13), protože část změny proudu báze T4 se vrací přes vstupní větev. Do testu použij vztah ze snímků.

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13), [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Porovnání (stejná β)

| Zrcadlo | $M$, β = 50 | $M$, β = 100 | $R_{out}$ | min. výstupní napětí |
|---|---|---|---|---|
| základní | 0,9615 | 0,9804 | $r_{CE}$ | $U_{CE,sat}$ *[vlastní výpočet podle* [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*]* |
| Wilson | 0,99923 | 0,99980 | $\frac\beta2 r_{CE}$ | $U_{BE}+U_{CE,sat}$ *[vlastní výpočet podle* [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*]* |
| kaskoda | 0,925 | 0,961 | $\frac\beta2 r_{CE}$ | $U_{BE}+U_{CE,sat}$ *[vlastní výpočet podle* [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*]* |

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## MOS zrcadlo

![MOS zrcadlo](magistr/B2M31IASA/img/cm_mos.svg)

*Překresleno podle: [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*

Stejné $U_{GS}$, saturace: $I_D = \frac{\mu C_{ox}}{2}\frac WL(U_{GS}-U_T)^2(1+\lambda U_{DS})$ [[43, s. 13]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=13), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25)

$$
\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}\cdot\frac{1+\lambda U_{DS2}}{1+\lambda U_{DS1}}
$$

*Zdroj: [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*

- Hradlem neteče proud, **chyba od β odpadá**. Zůstává $\lambda$ a nesouběh [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25), *[vlastní úvaha]*.
- Vstupní odpor $R_{in} = 1/g_m$ je asi 10× větší než u bipolárního, který má $U_T/I$ [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25). Příklad pro 100 µA, $\mu C_{ox} = 200$ µA/V², W/L = 10 *[vlastní výpočet]*:
    - strmost: $g_m = \sqrt{2\cdot2\ \text{mA/V}^2\cdot0{,}1\ \text{mA}} = 632$ µS
    - MOSFET: $R_{in} = 1/g_m = 1{,}58$ kΩ
    - bipolární: $R_{in} = 25{,}85\ \text{mV}/100\ \text{µA} = 259$ Ω
- Vliv nesouběhu prahů: $\frac{\Delta I}{I} = \frac{g_m}{I}\Delta U_T$, v silné inverzi $\frac{g_m}{I} = \frac{2}{U_{ov}}$, kde $U_{ov} = U_{GS}-U_T$ *[vlastní výpočet]*.
    - Pro $\Delta U_T = 5$ mV a $U_{ov} = 0{,}316$ V vyjde $\frac{2\cdot5}{316} = 3{,}2$ % *[vlastní výpočet]*.
    - **Větší $U_{ov}$ zlepší přesnost, ale zhorší rozkmit** *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 23]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25)
- [43] DEL ALAMO, J. *MOSFET (II): MOSFET I-V Characteristics (cont.)*: [[43, s. 13]](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0498bbf0f0e585507d9cfe5dc3bd54b1_lec10.pdf#page=13)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Widlarův zdroj

> [!warning] Mimo podklady
>
> Slouží k vytvoření malých proudů bez velkých odporů *[mimo podklady předmětu]*.

![Widlarův zdroj proudu](magistr/B2M31IASA/img/cm_widlar.svg)

*Mimo přednášky (obecné znalosti)* *[mimo podklady předmětu]*

$U_{BE1} = U_{BE2} + I_2R_E$, tedy

$$
I_2R_E = U_T\ln\frac{I_1}{I_2}
$$

*Mimo přednášky* *[mimo podklady předmětu]*

**Příklad:** z 1 mA udělat 50 µA: $R_E = \frac{25{,}85\,\text{mV}}{50\,\mu\text{A}}\ln 20 = 1{,}55$ kΩ *[vlastní výpočet]*.

## Zrcadlo s řízeným poměrem

![Princip zrcadla s řízeným zesílením](magistr/B2M31IASA/img/cm_rizene.svg)

*Zjednodušeno podle: [[10, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16)*

Rozdílový pár rozdělí proud $I$ podle řídicího napětí $U_r$ [[10, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=17):

1. $U_r = U_{BE1}-U_{BE2} = U_T\ln\frac{I_{T1}}{I_{T2}}$, tedy $\frac{I_{T1}}{I_{T2}} = e^{U_r/U_T}$ [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3)
2. $I_{T1}+I_{T2} = I$ [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3)

$$
I_{T1} = I\frac{e^{U_r/U_T}}{1+e^{U_r/U_T}}
$$

$$
I_{T2} = \frac{I}{1+e^{U_r/U_T}}
$$

$$
\boxed{\frac{I_2}{I_1} = e^{U_r/U_T}}
$$

*Zdroj: [[10, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16)*

Zisk v decibelech je lineární s $U_r$ (8,686 dB na $U_T$, asi 0,34 dB/mV). Aby zisk nezávisel na teplotě, musí být $U_r$ úměrné absolutní teplotě (PTAT) *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 16]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16), [[10, s. 17]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=17)
- [11] *Proudová zrcadla*: [[11, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Komplementární zrcadlo a zisk

Pro **obě polarity** signálu se spojí NPN a PNP zrcadlo do společného vstupu a výstupu (třída AB). Zesílení proudu se nastaví plochou výstupních tranzistorů. Prakticky do asi $\beta/10$, jinak bázové proudy výstupu odeberou příliš velkou část vstupního proudu [[10, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=14), [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=14), [[10, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Přesnost a layout

| Technologie | Typická chyba |
|---|---|
| bipolární | 1–10 % [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4) |
| MOS | 0,2–20 % ($\Delta U_T$ 1–20 mV) [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18) |

- Poměry se tvoří z **jednotkových prvků** (3:2 = tři a dva stejné tranzistory), nikdy různou délkou kanálu $L$ (skutečná $L$ i $\lambda$ se mění) [[10, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=8), [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22).
- Prokládání a společné těžiště, viz kapitola 25.

> [!important] Rychlá odpověď u zkoušky
>
> Základní: chyba $2/\beta$ + Early. Wilson: chyba $\approx 2/\beta^2$ a $R_{out} = \beta r_{CE}/2$. MOS: žádná chyba od β, ale λ a $\Delta U_T$ [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=4), [[10, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=8), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11), [[10, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=18), [[10, s. 21]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=21), [[10, s. 22]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=22), [[10, s. 25]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=25)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

