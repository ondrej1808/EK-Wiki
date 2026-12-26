# 13 Proudová zrcadla

*Zdroj:* [`Current_Mirrors_EN.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=1) (26 snímků), [`IAS-P2_CM_FB-PZ1.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1) (s. [1–4](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-P2_CM_FB-PZ1.pdf&page=1)). Widlarův zdroj a MOS kaskoda jsou doplněné mimo podklady.

## Základní bipolární zrcadlo

![Základní proudové zrcadlo](magistr/B2M31IASA/img/cm_zakladni.svg)

*Překresleno podle: [Current_Mirrors_EN.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*

Oba tranzistory mají stejné $U_{BE}$, takže poměr kolektorových proudů určují jen plochy emitorů: $I_{C2}/I_{C1} = A_2/A_1$.

**Odvození s konečným β (stejné plochy):**

1. $I_{C1} = I_{C2} = I_C$, bázové proudy $I_{B1}=I_{B2}=I_C/\beta$
2. KCL v uzlu kolektoru T1: $I_1 = I_C + 2I_C/\beta$
3. $I_2 = I_C$, tedy

$$
\boxed{M = \frac{I_2}{I_1} = \frac{1}{1+\frac{2}{\beta}}}
$$

*Vlastní odvození z: [Current_Mirrors_EN.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*

Obecně s poměrem ploch $M_{id} = A_2/A_1$ a Earlyho jevem:

$$
M = M_{id}\,\frac{1+U_{CB2}/U_{AF}}{1+(1+M_{id})/\beta},\qquad R_{out} = r_{CE2}\approx\frac{U_{AF}}{I_2}
$$

*Zdroj: [Current_Mirrors_EN.pdf, s. 3](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3)*

- Chyba od β je asi $-2/\beta$ (β = 100 → −2 %).
- Chyba od Earlyho jevu: pro $U_{AF} = 80$ V a $U_{CB2} = 5$ V je +6 %. Bývá větší než chyba od β.
- $R_{out}$: $U_{AF} = 80$ V, $I = 1$ mA → 80 kΩ.
- Na každý další výstup přibude jeden bázový proud: $n$ výstupů → $M = 1/(1+(n+1)/\beta)$.

> [!important] Rozpor teploty a proudu
>
> Rozdíl $\Delta U_{BE} = 1$ mV změní poměr proudů o $e^{1/25{,}85}-1 = 3{,}9$ %. Zrcadla potřebují souběh a **stejnou teplotu**.

**🟡 Simulace s kuličkami.** Jak T1 nastaví společné napětí bází a výstupy kopírují proud v poměru ploch. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=zrcadlo" class="applet-frame" title="Kuličky: proudové zrcadlo" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

## Wilsonovo zrcadlo

![Wilsonovo zrcadlo](magistr/B2M31IASA/img/cm_wilson.svg)

*Překresleno podle: [Current_Mirrors_EN.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*

Odvození pro stejná β (bázové proudy $I_C/\beta$):

1. T1, T2 mají stejné $U_{BE}$: $I_{C1} = I_{C2} = I_C$.
2. Emitor T3 dodává kolektor T2 a obě báze: $I_{E3} = I_C + \frac{2I_C}{\beta} = I_C\frac{\beta+2}{\beta}$.
3. $I_2 = I_{C3} = \frac{\beta}{\beta+1}I_{E3} = I_C\frac{\beta+2}{\beta+1}$
4. $I_1 = I_C + I_{B3} = I_C + \frac{I_{E3}}{\beta+1} = I_C\left(1+\frac{\beta+2}{\beta(\beta+1)}\right)$
5. Podíl:

$$
\frac{I_2}{I_1} = \frac{\beta(\beta+2)}{\beta(\beta+1)+\beta+2} = \frac{\beta^2+2\beta}{\beta^2+2\beta+2}
\quad\Rightarrow\quad
\boxed{M = 1-\frac{2}{\beta^2+2\beta+2}}
$$

*Vlastní odvození z: [Current_Mirrors_EN.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*

Pro různá zesílení uvádí zdroj $M \approx 1 - \dfrac{2(\beta_1-\beta_2)+2}{\beta_1\beta_3+2\beta_1+2}$. **Rozdíl β je tedy horší než jejich konečná velikost.**

$$
R_{out}\approx \frac{\beta}{2}\,r_{CE}
$$

*Zdroj: [Current_Mirrors_EN.pdf, s. 11](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*

| | <span style="display:inline-block;width:120px"></span> |
|---|---|
| **Proč je $R_{out}$ velký:** vzroste-li $I_2$, vzroste proud T2 a přes zrcadlo i proud T1. Ten odebere proud z báze T3 a $I_2$ zase klesne (záporná zpětná vazba). Cena: výstup potřebuje aspoň $U_{BE}+U_{CE,sat}$. | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

**🟡 Simulace s kuličkami.** Co udělá výstupní proud, když se mění výstupní napětí. Průběhy jsou spočítané v LTspice (mimo podklady přednášky).

<iframe src="magistr/B2M31IASA/applety/kulicky.html?o=wilson" class="applet-frame" title="Kuličky: Wilsonovo zrcadlo" loading="lazy" style="width:100%;height:620px;border:0;border-radius:8px"></iframe>

## Kaskodové zrcadlo

![Kaskodové zrcadlo](magistr/B2M31IASA/img/cm_kaskoda.svg)

*Překresleno podle: [Current_Mirrors_EN.pdf, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*

$$
M = \frac{1}{1+\frac4\beta+\frac{2}{\beta^2}},\qquad R_{out}\approx\frac{\beta}{2}\,r_{CE}
$$

*Zdroj: [Current_Mirrors_EN.pdf, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=13)*

T4 drží na kolektoru T2 stálé napětí, takže se výstupní napětí na T2 nepřenese (malý Earlyho jev). Chyba od β je ale dvojnásobná proti základnímu zrcadlu.

> [!warning] Pozor na výstupní odpor kaskody
>
> Učebnicový výsledek pro samotnou bipolární kaskodu s pevným napětím báze je $R_{out}\to\beta r_{CE}$. Zdroj uvádí $\beta/(2g_{CE})$, protože část změny proudu báze T4 se vrací přes vstupní větev. Do testu použij vztah ze snímků.

## Porovnání (stejná β)

| Zrcadlo | $M$, β = 50 | $M$, β = 100 | $R_{out}$ | min. výstupní napětí |
|---|---|---|---|---|
| základní | 0,9615 | 0,9804 | $r_{CE}$ | $U_{CE,sat}$ |
| Wilson | 0,99923 | 0,99980 | $\frac\beta2 r_{CE}$ | $U_{BE}+U_{CE,sat}$ |
| kaskoda | 0,925 | 0,961 | $\frac\beta2 r_{CE}$ | $U_{BE}+U_{CE,sat}$ |

## MOS zrcadlo

![MOS zrcadlo](magistr/B2M31IASA/img/cm_mos.svg)

*Překresleno podle: [Current_Mirrors_EN.pdf, s. 23](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*

Stejné $U_{GS}$, saturace: $I_D = \frac{\mu C_{ox}}{2}\frac WL(U_{GS}-U_T)^2(1+\lambda U_{DS})$

$$
\frac{I_2}{I_1} = \frac{(W/L)_2}{(W/L)_1}\cdot\frac{1+\lambda U_{DS2}}{1+\lambda U_{DS1}}
$$

*Zdroj: [Current_Mirrors_EN.pdf, s. 23](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=23)*

- Hradlem neteče proud, **chyba od β odpadá**. Zůstává $\lambda$ a nesouběh.
- Vstupní odpor $R_{in} = 1/g_m$ je asi 10× větší než u bipolárního ($U_T/I$). Příklad: 100 µA, $\mu C_{ox} = 200$ µA/V², W/L = 10 → $g_m = 632$ µS, $R_{in} = 1{,}58$ kΩ; bipolární má 259 Ω.
- Vliv nesouběhu prahů: $\frac{\Delta I}{I} = \frac{g_m}{I}\Delta U_T = \frac{2\Delta U_T}{U_{GS}-U_T}$. Pro $\Delta U_T = 5$ mV a $U_{ov} = 0{,}316$ V je to 3,2 %. **Větší $U_{ov}$ zlepší přesnost, ale zhorší rozkmit.**

## Widlarův zdroj

> [!warning] Mimo podklady
>
> Slouží k vytvoření malých proudů bez velkých odporů.

![Widlarův zdroj proudu](magistr/B2M31IASA/img/cm_widlar.svg)

*Mimo přednášky (obecné znalosti)*

$U_{BE1} = U_{BE2} + I_2R_E$, tedy

$$
I_2R_E = U_T\ln\frac{I_1}{I_2}
$$

*Mimo přednášky*

**Příklad:** z 1 mA udělat 50 µA: $R_E = \frac{25{,}85\,\text{mV}}{50\,\mu\text{A}}\ln 20 = 1{,}55$ kΩ.

## Zrcadlo s řízeným poměrem

![Princip zrcadla s řízeným zesílením](magistr/B2M31IASA/img/cm_rizene.svg)

*Zjednodušeno podle: [Current_Mirrors_EN.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16)*

Rozdílový pár rozdělí proud $I$ podle řídicího napětí $U_r$:

1. $U_r = U_{BE1}-U_{BE2} = U_T\ln\frac{I_{T1}}{I_{T2}}\ \Rightarrow\ \frac{I_{T1}}{I_{T2}} = e^{U_r/U_T}$
2. $I_{T1}+I_{T2} = I$

$$
I_{T1} = I\frac{e^{U_r/U_T}}{1+e^{U_r/U_T}},\qquad I_{T2} = \frac{I}{1+e^{U_r/U_T}},\qquad \boxed{\frac{I_2}{I_1} = e^{U_r/U_T}}
$$

*Zdroj: [Current_Mirrors_EN.pdf, s. 16](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=16)*

Zisk v decibelech je lineární s $U_r$ (8,686 dB na $U_T$, asi 0,34 dB/mV). Aby zisk nezávisel na teplotě, musí být $U_r$ úměrné absolutní teplotě (PTAT).

## Komplementární zrcadlo a zisk

Pro **obě polarity** signálu se spojí NPN a PNP zrcadlo do společného vstupu a výstupu (třída AB). Zesílení proudu se nastaví plochou výstupních tranzistorů. Prakticky do asi $\beta/10$, jinak bázové proudy výstupu odeberou příliš velkou část vstupního proudu.

## Přesnost a layout

| Technologie | Typická chyba |
|---|---|
| bipolární | 1–10 % |
| MOS | 0,2–20 % ($\Delta U_T$ 1–20 mV) |

- Poměry se tvoří z **jednotkových prvků** (3:2 = tři a dva stejné tranzistory), nikdy různou délkou kanálu $L$ (skutečná $L$ i $\lambda$ se mění).
- Prokládání a společné těžiště, viz kapitola 25.

> [!important] Rychlá odpověď u zkoušky
>
> Základní: chyba $2/\beta$ + Early. Wilson: chyba $\approx 2/\beta^2$ a $R_{out} = \beta r_{CE}/2$. MOS: žádná chyba od β, ale λ a $\Delta U_T$.
