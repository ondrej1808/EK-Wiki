# 9 Zpětná vazba a stabilita

*Zdroj:* [`Zpetna_vazba_intro_CZ_new.pdf`](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4) (s. [4–26](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4)). Fázová a modulová jistota jsou zakreslené na s. [13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=13), číselné meze jsou doplněné mimo podklady (označeno).

## Základní vztah

![Blokové schéma zpětné vazby](magistr/B2M31IASA/img/fb_blok.svg)

*Překresleno podle: [Zpetna_vazba_intro_CZ_new.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4)*

Odvození po krocích:

1. Výstup: $Y = K\,\varepsilon$
2. Odchylka: $\varepsilon = X - \beta Y$
3. Dosazení: $Y = K X - \beta K\, Y \;\Rightarrow\; Y(1+\beta K) = K X$

$$
\boxed{K' = \frac{Y}{X} = \frac{K}{1+\beta K}}
$$

*Zdroj: [Zpetna_vazba_intro_CZ_new.pdf, s. 4](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4)*

| Symbol | Význam |
|---|---|
| $K$ | přenos zesilovače bez zpětné vazby (přímá větev) |
| $\beta$ | přenos zpětnovazebního článku |
| $\beta K$ | **smyčkový přenos** (loop gain) |
| $1+\beta K$ | stupeň zpětné vazby (všude dál „činitel ZV“) |

- Pro $\beta K \gg 1$ je $K' \to 1/\beta$: přenos určuje jen (pasivní, přesný) zpětnovazební článek. To je princip operačních zesilovačů.
- $1+\beta K > 1$: **záporná** ZV, přenos klesá. $-1 < \beta K < 0$: **kladná** ZV, přenos roste. $\beta K = -1$: jmenovatel je nula, obvod kmitá i bez vstupu.

## Čtyři typy zapojení

![Čtyři typy zpětné vazby](magistr/B2M31IASA/img/fb_typy.svg)

*Překresleno podle: [Zpetna_vazba_intro_CZ_new.pdf, s. 7–10](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=7)*

Název má dvě slova. První říká, **co se snímá na výstupu** (napětí: paralelně k zátěži, proud: do série se zátěží). Druhé říká, **jak se signál na vstupu odečítá** (sériově se odečítají napětí, paralelně proudy).

| Typ | Stabilizuje | Rozměr $K$ / $\beta$ | $Z_{in}'$ | $Z_{out}'$ | Příklad |
|---|---|---|---|---|---|
| napěťová sériová | $U_o/U_{in}$ | V/V, V/V | $Z_{in}(1+\beta K)$ | $Z_{out}/(1+\beta K)$ | neinvertující OZ |
| proudová sériová | $I_o/U_{in}$ | A/V, V/A | $Z_{in}(1+\beta K)$ | $Z_{out}(1+\beta K)$ | převodník U→I, emitorový odpor |
| napěťová paralelní | $U_o/I_{in}$ | V/A, A/V | $Z_{in}/(1+\beta K)$ | $Z_{out}/(1+\beta K)$ | převodník I→U |
| proudová paralelní | $I_o/I_{in}$ | A/A, A/A | $Z_{in}/(1+\beta K)$ | $Z_{out}(1+\beta K)$ | proudový zesilovač |

> [!important] Pomůcka
>
> Sériová na vstupu **zvyšuje** $Z_{in}$, paralelní **snižuje**. Napěťová dělá z výstupu lepší zdroj napětí (malé $Z_{out}$), proudová lepší zdroj proudu (velké $Z_{out}$). Součin $\beta K$ je vždy bezrozměrný.

**Odvození $Z_{in}'$ (sériová):** na vstupu zesilovače je $U_\varepsilon = U_{in}/(1+\beta K)$, vstupní proud je $I = U_\varepsilon/Z_{in}$, takže

$$
Z_{in}' = \frac{U_{in}}{I} = \frac{U_\varepsilon(1+\beta K)}{U_\varepsilon/Z_{in}} = Z_{in}(1+\beta K)
$$

*Zdroj: [Zpetna_vazba_intro_CZ_new.pdf, s. 19](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=19)*

**Odvození $Z_{out}'$ (napěťová):** vstup vynulujeme a do výstupu vnutíme $U$. Pak $U_\varepsilon = -\beta U$ a vnitřní zdroj má $-\beta K U$. Proud je $I = \frac{U + \beta K U}{Z_{out}}$, tedy $Z_{out}' = \frac{Z_{out}}{1+\beta K}$.

## Citlivost, šířka pásma, šum

**Citlivost** (derivace základního vztahu podle $K$):

$$
\frac{dK'}{dK} = \frac{1}{(1+\beta K)^2}
\quad\Rightarrow\quad
\boxed{\frac{\Delta K'}{K'} = \frac{1}{1+\beta K}\cdot\frac{\Delta K}{K}}
$$

*Zdroj: [Zpetna_vazba_intro_CZ_new.pdf, s. 15](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=15)*

Vztah platí pro malé změny. Změna $K$ se potlačí $(1+\beta K)$krát, chyba samotného $\beta$ se ale **nepotlačí** (projeví se skoro celá).

**Šířka pásma.** Pro zesilovač s horní mezí $K(s) = \dfrac{K_0}{1+s/\omega_h}$:

$$
K' = \frac{\frac{K_0}{1+s/\omega_h}}{1+\frac{\beta K_0}{1+s/\omega_h}} = \frac{K_0}{1+\beta K_0 + s/\omega_h}
= \frac{K_0}{1+\beta K_0}\cdot\frac{1}{1+\frac{s}{\omega_h(1+\beta K_0)}}
$$

*Zdroj: [Zpetna_vazba_intro_CZ_new.pdf, s. 26](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=26)*

- horní mez vzroste: $\omega_h' = \omega_h(1+\beta K_0)$,
- dolní mez klesne: $\omega_d' = \omega_d/(1+\beta K_0)$,
- **součin zesílení a šířky pásma se nemění** (GBW): $K_0'\,\omega_h' = K_0\,\omega_h$.

**Šum:** zpětná vazba sama nezlepší poměr signál/šum, protože signál i šum přivedený na vstup zeslabí stejně. Zlepší se jen potlačení rušení, které vstupuje až **za** prvním ziskovým stupněm: rušení $N$ přivedené za stupeň $K_1$ se na výstupu uplatní $K_1$krát méně než signál.

### Příklad (neinvertující zesilovač, zadání ze s. 24)

$K = 100$, $\omega_0 = 10^4$ rad/s, $R_{in} = 100$ kΩ, $R_{out} = 100$ Ω, $R_1 = 1$ kΩ, $R_2 = 10$ kΩ.

1. $\beta = R_1/(R_1+R_2) = 1/11 = 0{,}0909$
2. $1+\beta K = 1 + 9{,}09 = 10{,}09$
3. $K' = 100/10{,}09 = 9{,}91$ (ideál $1/\beta = 11$)
4. $R_{in}' = 100\,\text{k}\cdot 10{,}09 = 1{,}009$ MΩ, $R_{out}' = 100/10{,}09 = 9{,}91$ Ω
5. $\omega_0' = 10^4\cdot 10{,}09 = 1{,}009\cdot10^5$ rad/s

> [!warning] Překlep v podkladech
>
> Na snímku je $R_{in}'$ = 1,09 MΩ a $\omega_0'$ = 1,09·10⁵. Přepočet dává 1,009 (chybí nula).

## Stabilita

Charakteristická rovnice je $1+\beta K(s) = 0$. Soustava je stabilní, když **všechny její kořeny (póly $K'$) leží v levé polorovině**. Mez stability: pro některé $\omega$ platí

$$
\beta K(j\omega) = -1 \quad\Leftrightarrow\quad |\beta K| = 1 \ \text{a zároveň}\ \arg \beta K = -180°
$$

*Zdroj: [Zpetna_vazba_intro_CZ_new.pdf, s. 12](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=12)*

**Nyquistovo kritérium:** má-li otevřená smyčka stabilní póly, je uzavřená smyčka stabilní, když charakteristika $\beta K(j\omega)$ **neobíhá bod −1** (při růstu $\omega$ zůstává bod −1 vlevo).

![Nyquistova charakteristika pro tři póly](magistr/B2M31IASA/img/fb_nyquist.png)

*Vlastní graf podle: [Zpetna_vazba_intro_CZ_new.pdf, s. 13](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=13)*

Obrázek platí pro tři stejné póly $\beta K = \beta K_0/(1+j\omega/\omega_1)^3$. Mez: každý pól přispěje −60°, tedy $\omega/\omega_1 = \tan 60° = \sqrt3$ a $|1+j\sqrt3|^3 = 8$. Proto je mezní $\beta K_0 = 8$.

> [!warning] Mimo podklady
>
> **Fázová bezpečnost** $PM = 180° + \arg\beta K(j\omega_x)$, kde $\omega_x$ je kmitočet, na kterém $|\beta K| = 1$. V Bodeho grafu je to průsečík $|A|$ s přímkou $1/\beta$. Praktické hodnoty: $PM \ge 45°$ přijatelné, 60° bez výrazného překmitu. **Amplitudová bezpečnost** je $-20\log|\beta K|$ na kmitočtu, kde je fáze −180°.

![Fázová bezpečnost v Bodeho grafu](magistr/B2M31IASA/img/fb_bode.png)

*Vlastní graf; charakteristika se zpětnou vazbou: [Zpetna_vazba_intro_CZ_new.pdf, s. 26](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=26)*

OZ s $A_0 = 10^5$, póly 10 Hz a 1 MHz: při $\beta = 1$ vyjde $PM = 52°$, při $\beta = 0{,}1$ je $PM = 84°$. **Nejhorší případ je sledovač** ($\beta = 1$), protože má největší smyčkový přenos. Proto se OZ kompenzují na $\beta = 1$ (dominantní pól).

> [!important] Chytáky
>
> - Silnější ZV = větší přesnost a pásmo, ale **menší** fázová bezpečnost.
> - Jednopólový systém nemůže kmitat (fáze jen −90°), dvoupólový teoreticky také ne, ale může silně překmitávat.
> - „Napěťová“ ZV = snímá napětí na **výstupu**, neříká nic o vstupu.
