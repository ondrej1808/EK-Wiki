# 5 Model MOSFET (semiempirický, EKV a BSIM srovnání)

> ⭐ = podtržené téma — **nejpravděpodobněji v testu** (vyučující: „některé z nich se v testu objeví“). <del>Přeškrtnuté</del> v testu nebude (šum, přenosová vedení) [[66, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=2), [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).

## ⭐ Technologická struktura MOSFET (<u>příčný řez MOSFET</u> s vyznačenými geometrickými parametry) a technologické parametry modelu MOSFET

![Příčný řez MOSFET s geometrickými parametry](magistr/B2M31IASA/img/mosfet_rez.png)

*Příčný řez MOSFET s geometrickými parametry* ([[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4))

| Druh | Parametr | Význam |
|---|---|---|
| geometrický | $L$ | délka gatu [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4) |
|  | $W$ | šířka kanálu [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4) |
|  | $t_{\mathrm{ox}}$ | tloušťka oxidu [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4) |
|  | $L_e$ | efektivní délka kanálu ($L_e = L - 2X_{JL}$) *[vlastní výpočet podle* [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4)*]* |
|  | $X_J$ | hloubka přechodu source/drain [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4) |
|  | $X_{JL}$ | laterální difúze (o kolik S/D zasahuje pod gate) [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4) |
| technologický | $N_{SUB}$ | dotace substrátu [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6) |
|  | $N_{SS}$ | povrchová hustota stavů [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6) |
|  | $T_{PG}$ | typ materiálu gatu [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6) |
|  | $\mu_0$ | pohyblivost nosičů [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6) |
|  | $R_{SH}$ | vrstvový odpor [[19, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=5) |

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=4), [[19, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=5), [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Model MOSFET, základní parametry modelu, náhradní obvod modelu

![Model tranzistoru MOSFET a jeho základní parametry](magistr/B2M31IASA/img/mosfet_model.png)

*Model tranzistoru MOSFET a jeho základní parametry* ([[19, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=2))

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Dvojznačnost zadávání parametrů modelu MOSFET (dvojí) – jen princip, není třeba znát matematické vztahy (vědět jen, v čem může být problém při zadávání)

> **Odpověď:** Některé parametry lze zadat **dvojím způsobem**: (1) přímo, nebo **na plochu** (např. $R_D = R_{SH} N_{RD}$), (2) jako **elektrický** parametr ($K_P$, $V_{TO}$, …), nebo ho simulátor **spočítá z technologických** ($\mu_0$, $t_{\mathrm{ox}}$, $N_{SUB}$, …). **Problém:** když se zadá obojí, není jasné, která hodnota platí – model pak nemusí dělat to, co uživatel čekal [[19, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=5), [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=5), [[19, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Závislost prahového napětí MOSFET na napětí drain-source a její velký význam pro krátkokanálové tranzistory (stačí jen vědět o sekundárním parametru $\sigma$)

![Závislost prahového napětí na v_DS](magistr/B2M31IASA/img/mosfet_vt_vds.png)

*Závislost prahového napětí na $v_{\mathrm{DS}}$* ([[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=8))

- Prahové napětí **klesá s rostoucím $v_{\mathrm{DS}}$** (člen $-\sigma v_{\mathrm{DS}}$) – u krátkého kanálu drain snižuje potenciálovou bariéru (DIBL) [[19, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=7), *[mimo podklady předmětu]*.
- Sekundární parametr $\sigma = \eta\,\frac{8{,}15\cdot10^{-22}}{\frac{\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}} L_e^3}$ – pozor, **$\sim 1/L_e^3$**! Pro dlouhý kanál zanedbatelné, pro **krátkokanálové tranzistory velmi významné** [[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=8).

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=7), [[19, s. 8]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=8)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ <u>Závislost proudu kanálem na napětí gate-source, podprahový režim tranzistoru</u> (obrázek, exponenciální, kvadratická část charakteristiky)

![Převodní charakteristika MOSFET s podprahovým režimem](magistr/B2M31IASA/img/mosfet_podprah.png)

*Převodní charakteristika MOSFET s podprahovým režimem* ([[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9))

*Poznámka ke slidu:* slovo „lineární“ je na slidu přeškrtnuté – transkonduktance nad $V_{\mathrm{on}}$ se považuje za **neexponenciální** (v nejjednodušším případě **kvadratickou**), ne lineární [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9), [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).

- Pod prahem $V_T$ proud není nulový – **podprahový režim** (slabá inverze), proud roste **exponenciálně** s $v_{\mathrm{GS}}$ (difúzní proud jako u BJT) [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9), [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4), [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).
- Nad napětím $V_{\mathrm{on}}$ (o něco výše než $V_T$) je závislost **kvadratická** (silná inverze, driftový proud); v grafu zjednodušeně téměř lineární [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9), [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3).
- $V_{\mathrm{on}}$ je napětí, od něhož je transkonduktance považována za kvadratickou – obě části se v něm napojí [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9).

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=9)
- [20] ŠUBRT, O. *Operační režimy MOS tranzistoru*: [[20, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSoperation.pdf&page=4)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Výstupní charakteristiky tranzistoru MOSFET, <u>odporová a saturační oblast</u> (obrázek výstupních charakteristik)

![Výstupní charakteristiky MOSFET](magistr/B2M31IASA/img/mosfet_vystupni.png)

*Výstupní charakteristiky MOSFET* ([[19, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=11))

- **Lineární odporová oblast** (malé $v_{\mathrm{DS}}$): tranzistor se chová jako odpor řízený $v_{\mathrm{GS}}$ [[19, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=10).
- **Saturační oblast** ($v_{\mathrm{DS}} > v_{\mathrm{GS}} - V_T$): kanál zaškrcen, proud jen mírně roste (modulace délky kanálu $\lambda$, resp. parametr $\kappa$) [[19, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=3), [[19, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=11).

**Animace – pinch-off a podprahový režim NMOS (zjednodušený EKV)** (jezdce $v_{GS}$ a $v_{DS}$):

<iframe src="magistr/B2M31IASA/applety/mosfet-pinch-off.html" class="applet-frame" title="NMOS – pinch-off a podprah" loading="lazy" style="width:100%;height:640px;border:0;border-radius:8px"></iframe>

- **Podprah** ($IC < 0{,}1$): pod oxidem jen málo elektronů, proud teče **difúzí**, $\log i_D$ roste lineárně (podprahový sklon $S \approx n\cdot 60$ mV/dek) a proud se nasytí už po $\approx 4U_T \approx 100$ mV $v_{DS}$ – bez klasického pinch-off *[vlastní úvaha]*, *[mimo podklady předmětu]*.
- **Silná inverze** ($IC > 10$): souvislý kanál, proud driftem; saturace při $v_{DS} \gtrsim (v_{GS}-V_T)/n + 4U_T$, kdy náboj u drainu klesne hluboko pod náboj u source (**pinch-off**); ve střední inverzi saturace bez ostrého pinch-off *[vlastní výpočet podle* [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5)*]*, *[mimo podklady předmětu]*.
- Výpočet (EKV 2.6, [[65, s. 9–10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=9)): $V_P \approx (V_{GS}-V_T)/n$, normovaný náboj z $v = 2q + \ln q$ s $v = (V_P - V_{S,D})/U_T$, proud $i = q^2 + q$, $I_D \propto (i_f - i_r)(1+\lambda V_{DS})$. $\lambda$ je jen zjednodušení modulace délky kanálu ze SPICE level 1 – EKV 2.6 ji počítá přes $\Delta L$ (rov. 48–52) a jeho parametr LAMBDA je koeficient u $\Delta L$, ne $\lambda$ ze SPICE. Mez saturace $(v_{GS}-V_T)/n + 4U_T$ je heuristika (EKV 2.6 počítá $V_{DSS}$ podle rov. 46–47). Zanedbána mobilita závislá na poli, saturace rychlosti, DIBL a krátký kanál (v BSIM4 by v podprahu proud kvůli DIBL mírně rostl dál) [[65, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=9), [[65, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=10), [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), *[mimo podklady předmětu]*.

**Zdroje ke kapitole**

- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5)
- [19] *Model tranzistoru MOSFET*: [[19, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=3), [[19, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=10), [[19, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=11)
- [65] BUCHER, M., LALLEMENT, C., ENZ, C., THÉODOLOZ, F. a KRUMMENACHER, F. *The EPFL-EKV MOSFET Model Equations for Simulation: Model Version 2.6, Revision II*: [[65, s. 9]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=9), [[65, s. 9–10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=9), [[65, s. 10]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ekv_v262.pdf&page=10)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Dělení bariérových kapacit MOSFET na postranní kapacity a kapacitu dna, odlišné exponenty napěťové závislosti obou kapacit (znát jen princip dělení kapacit)

![Bariérové kapacity MOSFET – dno a boční stěny](magistr/B2M31IASA/img/mosfet_bar_kap.png)

*Bariérové kapacity MOSFET – dno a boční stěny* ([[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=12))

- Přechod bulk-drain (bulk-source) má **dno** (plocha $A_D$, parametr $C_J$) a **boční stěny** (obvod $P_D$, parametr $C_{JSW}$) [[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=12), *[mimo podklady předmětu]*.
- Obě části mají jiný profil dotace $\Rightarrow$ **jiný exponent** napěťové závislosti: $m$ pro dno (blízko $\frac12$, strmý přechod) a $m_p$ pro boční stěny (blízko $\frac13$, pozvolný přechod) [[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=12), *[mimo podklady předmětu]*.
- Celková kapacita $= C_{Db} + C_{Dp}$; pro $v_{\mathrm{BD}} \ge X_{CJ}\phi_J$ se průběh linearizuje (jako u diody) [[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=12).

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 12]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=12)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Meyerův model hradlové kapacity MOSFET (obrázek napěťových závislostí kapacit gate-bulk, gate-source a gate-drain)

![Meyerův model – kapacity C_GB, C_GS, C_GD (normováno na C_ox)](magistr/B2M31IASA/img/mosfet_meyer.png)

*Meyerův model – kapacity $C_{GB}$, $C_{GS}$, $C_{GD}$ (normováno na $C_{\mathrm{ox}}$)* ([[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=14))

- Gate se chová jako deskový kondenzátor $C_{\mathrm{ox}} = \frac{\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}} L_e W$, kapacity jsou ale vysoce nelineární v závislosti na $v_{\mathrm{GS}}$ [[19, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=13).
- **Akumulace / pod prahem** ($V_{GS} < V_{\mathrm{on}}$): kanál není, $C_{GB} \approx C_{\mathrm{ox}}$, $C_{GS} = C_{GD} = 0$ [[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=14).
- **Saturace** ($0 < V_{GS} - V_{\mathrm{on}} < V_{DS}$): $C_{GB} \to 0$, $C_{GS} \approx \frac23 C_{\mathrm{ox}}$, $C_{GD} \approx 0$ [[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=14).
- **Lineární oblast** ($V_{GS} - V_{\mathrm{on}} > V_{DS}$): $C_{GS}$ a $C_{GD}$ se blíží $\frac12 C_{\mathrm{ox}}$ [[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=14), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [19] *Model tranzistoru MOSFET*: [[19, s. 13]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=13), [[19, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/MOSFET6.pdf&page=14)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Vědět, že v „krátkokanálových“ modelech EKV a BSIM se používá nábojově řízený (Wardův) model hradlové kapacity (jeho rovnice jsme pro složitost nedefinovali, Wardovy rovnice jste dostali prostřednictvím poslané kapitoly z naší knihy)

> **Odpověď:** V krátkokanálových modelech EKV a BSIM se hradlová kapacita nepočítá Meyerovým modelem (kapacity $C(v)$), ale **nábojově řízeným (Wardovým) modelem**: modelují se přímo **náboje** gatu, kanálu a substrátu ($q_G$, $q_D$, $q_S$, $q_B$) a proudy jsou jejich časové derivace. Tím se **zachovává náboj**, což Meyerův model nezaručuje [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3), [[64, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=18), [[64, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=19).

**Zdroje ke kapitole**

- [64] *Model MOSFET*: [[64, s. 18]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=18), [[64, s. 19]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Kapitola4.MOSFET.pdf&page=19)
- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## Základní odlišnosti modelů EKV a BSIM (dokázat jednoduše slovně vysvětlit)

> **Odpověď:** EKV je **nábojový**, kompaktní model se **spojitými rovnicemi**, vhodný pro **analogové a low-power** obvody. BSIM je **semiempirický model založený na prahovém napětí** s mnoha korekcemi, průmyslový standard pro **číslicové** obvody. Podrobně v tabulce [[3, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=2), [[3, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=3):

|  | EKV | BSIM |
|---|---|---|
| ⭐ a) koncepce | **charge-based** – rovnice odvozené z náboje v kanálu; napětí vztažená k substrátu $\Rightarrow$ přirozená **symetrie** S/D | **threshold-voltage based** – napětí vztažená k source, spousta korekčních (fitting) funkcí; problémy se symetrií např. při $V_{DS} = 0$ [[3, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=2) |
| ⭐ b) obvody | **moderní analogové**, low-power; přesný ve slabé a střední inverzi | **rychlé spínací** (číslicové), hluboký submikron; přesný v silné inverzi [[3, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=2), [[3, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=3) |
| ⭐ c) spojitost | **jediná spojitá rovnice** od slabé po silnou inverzi i od lineární oblasti po saturaci; hladké derivace ($g_m$) | starší verze (BSIM3, BSIM4) – **rovnice pro různé oblasti propojené** vyhlazovacími funkcemi; nespojitosti vyšších derivací [[3, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=3) |
| ⭐ d) složitost | **desítky parametrů**, snadná extrakce | **stovky až tisíce parametrů**, náročná extrakce [[3, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=3) |

Novější BSIM (BSIM6, BSIM-CMG) už také přecházejí na nábojový přístup [[3, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=3).

**Zdroje ke kapitole**

- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=2), [[3, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Koncepce pinch-off napětí v modelu EKV (přesněji definované jako potenciál kanálu, při kterém se <u>hustota inverzního náboje vyrovná hustotě náboje ochuzené oblasti</u>)

> **Odpověď:** Pinch-off napětí $V_P$ v EKV **není napětí mezi drainem a sourcem**, ale **potenciál kanálu** (vůči substrátu), při kterém se **hustota inverzního náboje vyrovná hustotě náboje ochuzené oblasti** (obrázek níže). Vyjadřuje, jak moc gate „otevřel“ kanál: $V_P \approx (V_G - V_{T0})/n$. Porovnáním $V_S$ a $V_D$ s $V_P$ model určí režim tranzistoru a díky tomu zůstává **symetrický** vůči source a drainu [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5).

![Pinch-off napětí v EKV (schematicky, vlastní kresba): a) náboje podél kanálu – v bodě V_P se vyrovnají, b) V_P roste s napětím gatu se sklonem 1/n](magistr/B2M31IASA/img/pinchoff.png)

*Pinch-off napětí v EKV (schematicky, vlastní kresba): a) náboje podél kanálu – v bodě $V_P$ se vyrovnají, b) $V_P$ roste s napětím gatu se sklonem $1/n$* (vlastní graf podle: [[3, s. 4–5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4))

- **Režimy:** $V_S < V_P$ $\Rightarrow$ kanál je u source otevřený, teče dopředný proud $I_F$; $V_D < V_P$ $\Rightarrow$ otevřený i u drainu (teče i $I_R$). Když $V_D$ stoupne nad $V_P$, kanál se u drainu zaškrtí, $I_R$ je zanedbatelný $\Rightarrow$ **saturace**, $V_{D,\mathrm{sat}} = V_P - V_S$ [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5).
- $n$ je podprahový faktor sklonu (kapacitní dělič mezi gatem a kanálem), proto $V_P$ roste pomaleji než $V_G$ [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4).

**Po lopatě (N-MOSFET):**

- Substrát je typu P. Kladné napětí na gatu „odtlačí“ díry od povrchu – zůstanou tam **pevné záporné ionty akceptorů** (to je ochuzená oblast, náboj $Q_B$, nic se tam nehýbe). Při ještě větším napětí se k povrchu přitáhnou **volné elektrony** – vznikne N kanál v P substrátu (inverzní vrstva, náboj $Q_{inv}$, ten vede proud) [[39, s. 200]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=6), *[vlastní úvaha]*.
- Porovnávají se tedy **volné elektrony v kanálu** a **pevné ionty v ochuzené oblasti** – *ne* elektrony a díry (děr je u povrchu naopak skoro nula) [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), *[vlastní úvaha]*.
- $V_P$ **není napětí, které připojím na gate.** Napětí na gate je $V_G$ (to nastavím). $V_P$ je **napětí kanálu** (proti substrátu), při kterém se elektronů v kanálu udělá právě tolik, kolik je iontů v ochuzené oblasti. Pro dané $V_G$ je $V_P$ jedno konkrétní číslo, s větším $V_G$ roste [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), *[vlastní úvaha]*.
- Představa: kanál je řeka elektronů. Kde je potenciál kanálu menší než $V_P$ (typicky u source), je řeka „hluboká“ – silná inverze. Kde je potenciál větší než $V_P$ (u drainu při velkém $V_{DS}$), řeka „vyschne“ na tenký pramínek – slabá inverze, kanál je zaškrcený. $V_P$ je hladina, kde se to láme *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), [[3, s. 4–5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=4), [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5)
- [39] HU, C. *MOS Transistor*: [[39, s. 200]](https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch6-1.pdf#page=6)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## ⭐ Základní vztah pro dopředný proud v modelu EKV (jen vědět, že se podobně jako např. v modelu bipolárního tranzistoru určuje jako rozdíl dopředného a zpětného proudu, přičemž v rovnici pro dopředný proud se používá interpolační funkce s <u>ln a exp, která umožňuje automatický přechod do exponenciální závislosti v slabé inverzi a do kvadratické závislosti v silné inverzi</u>, aniž by docházelo k nespojitostem v transkonduktancím, což je velmi důležité pro návrh analogových obvodů)

> **Odpověď:** Proud drainu je (podobně jako u BJT) **rozdíl dopředného a zpětného proudu** $I_D = I_F - I_R$. Dopředný proud je $I_F = I_S\, i_f$ s interpolační funkcí [[3, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=6)

$$
i_f = \left[\ln\left(1 + e^{\frac{V_P - V_S}{2 U_T}}\right)\right]^2 ,
$$

*Zdroj: [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)*

která přechází **automaticky** do **exponenciální** závislosti ve slabé inverzi a do **kvadratické** v silné inverzi – **bez nespojitostí v transkonduktanci**, což je důležité pro analogový návrh [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7).

| Veličina | Význam |
|---|---|
| $I_S = 2 n \mu C_{ox} U_T^2 \frac{W}{L}$ | specifický (normalizační) proud [[3, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=6) |
| $n$ | faktor strmosti podprahové oblasti [[3, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=6) |
| $\mu$, $C_{ox}$ | pohyblivost nosičů, kapacita oxidu na plochu [[3, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=6) |
| $U_T = kT/q$ | teplotní napětí ($\approx 26$ mV), v EKV se značí $U_T$ [[3, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=6) |
| $V_S$, $V_P$ | napětí source vůči substrátu, pinch-off napětí (5.11) [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7) |
| $I_R$ | stejný tvar, jen místo $V_S$ je $V_D$ [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5), *[vlastní úvaha]* |

Limity funkce: pro $x \ll 0$ (slabá inverze) $\ln^2(1+e^x) \to e^{2x}$ (exponenciála), pro $x \gg 0$ (silná inverze) $\to x^2$ (kvadratická) *[vlastní výpočet podle* [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)*]*.

**Zdroje ke kapitole**

- [3] DOBEŠ, J. *Srovnání vlastností modelů EKV a BSIM, základní rysy modelu EKV*: [[3, s. 5]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=5), [[3, s. 6]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=6), [[3, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/EKVvsBSIMoverview26.pdf&page=7)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

