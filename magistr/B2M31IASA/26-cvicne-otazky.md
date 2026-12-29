# 26 Cvičné otázky s řešením

> [!warning] Cvičné otázky (AI)
>
> Otázky jsou vytvořené podle témat v podkladech, **nejsou to skutečné zkouškové otázky**. Skutečných 41 otázek ke 2. části s odpověďmi je v [27a](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27a-otazky-2-cast-zkousky.md) a [27b](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md), začněte jimi. Čísla jsou přepočtená skriptem. Zkuste nejdřív řešit na papír *[vlastní úvaha]*.

## A. Transimpedanční zesilovač (priorita)

### A1. Nakreslete základní model CFA a odvoďte mezní kmitočet neinvertujícího zapojení.

**Řešení:** model podle [kapitoly 15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md): sledovač, $R_x$, kopie $I_x$, $R_T\parallel C_T$, sledovač [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4).

1. $I_x+\frac{U_o-U_x}{R_2} = \frac{U_x}{R_1}$ *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*]*
2. $U_x = U_{in}-R_xI_x$ *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*]*
3. $U_o = Z_TI_x$ [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4)

$$
\frac{U_o}{U_{in}} = \frac{G}{1+\frac{R_2+GR_x}{Z_T}}\ \Rightarrow\ f_c = \frac{1}{2\pi(R_2+GR_x)C_T}
$$

*Vlastní odvození z: [[14, s. 14–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

### A2. CFA má $R_x$ = 50 Ω, $C_T$ = 5 pF, $R_T$ = 4 MΩ. Zapojení $R_2$ = 1 kΩ, G = 10. Určete $f_c$, statickou chybu zisku a zisk, při kterém pásmo klesne na polovinu ideálního.

**Řešení** *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)*]*:

$$
R_e = R_2+GR_x = 1000+10\cdot50 = 1500\ \Omega
$$

$$
f_c = \frac{1}{2\pi\cdot1500\ \Omega\cdot5\ \text{pF}} = 21{,}2\ \text{MHz}
$$

$$
\varepsilon_0 = -\frac{R_e}{R_T} = -\frac{1500}{4\cdot10^6} = -0{,}0375\ \%
$$

Polovina pásma nastane pro $GR_x = R_2$, tedy G = 20 *[vlastní výpočet]*.

### A3. Proč se u CFA nesmí spojit výstup přímo s −IN ani použít zpětnovazební kondenzátor?

**Řešení:** smyčkový přenos je $Z_T/(R_2+GR_x)$. Pro $R_2\to0$ (drát nebo kondenzátor na vysokém kmitočtu) roste, kmitočet jednotkového smyčkového zisku se posune k dalším pólům (zrcadla, sledovače) a fázová bezpečnost zmizí *[vlastní výpočet podle* [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*]*, *[vlastní úvaha]*.

### A4. Porovnejte pásmo VFA ($f_T$ = 100 MHz) a CFA z A2 pro G = 1 a G = 50.

**Řešení:** VFA: 100 MHz a 2 MHz. CFA: $R_e$ = 1050 Ω → 30,3 MHz; $R_e$ = 3500 Ω → 9,1 MHz. VFA ztratí 50×, CFA jen 3,3× *[vlastní výpočet]*.

### A5. Čím se liší ideální CFA od ideálního OZ?

**Řešení:** CFA má jeden vstup nízkoohmový ($R_x = 0$) a zpětná vazba nuluje **proud** do −IN; přenos naprázdno je impedance $Z_T$. OZ má oba vstupy vysokoohmové a nuluje se rozdílové **napětí**. Společné: $U_+ = U_-$, $I_- = 0$ v ustáleném stavu, stejné vzorce ideálního zisku [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4), *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [14] ŠUBRT, O. *Operační zesilovače s proudovou zpětnou vazbou (TIA): modely a obvodové vlastnosti*: [[14, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=4), [[14, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 14–15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14), [[14, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## B. Zpětná vazba a operační sítě

### B1. K = 100, β = 1/11, $R_{in}$ = 100 kΩ, $R_{out}$ = 100 Ω, sériová napěťová ZV. Určete $K'$, $R_{in}'$, $R_{out}'$ a změnu $K'$, když K klesne o 10 %.

**Řešení** *[vlastní výpočet podle* [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4)*]*:

$$
1+\beta K = 1+\frac{100}{11} = 10{,}09
$$

$$
K' = \frac{100}{10{,}09} = 9{,}91
$$

$$
R_{in}' = 100\ \text{k}\Omega\cdot10{,}09 = 1{,}009\ \text{M}\Omega
$$

$$
R_{out}' = \frac{100\ \Omega}{10{,}09} = 9{,}91\ \Omega
$$

Pokles K o 10 % *[vlastní výpočet]*:

$$
\frac{-10\ \%}{10{,}09} = -0{,}99\ \%
$$

Přesně vyjde $K'(90) = 9{,}802$, tedy −1,09 % *[vlastní výpočet]*.

### B2. Která ZV se hodí pro převodník U→I a jak změní impedance?

**Řešení:** proudová sériová: snímá výstupní proud, odečítá napětí. $Z_{in}$ i $Z_{out}$ vzrostou $(1+\beta K)$krát [[13, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=15), *[vlastní úvaha]*.

### B3. OZ s $f_T$ = 1 MHz pracuje se ziskem −10. Jaký má mezní kmitočet a jakou má amplitudovou chybu na 5 kHz?

**Řešení** *[vlastní výpočet]*: $1/\beta = 11$.

$$
f_c = \frac{1\ \text{MHz}}{11} = 90{,}9\ \text{kHz}
$$

$$
\varepsilon_A = -\frac12\left(\frac{5}{90{,}9}\right)^2 = -0{,}15\ \%
$$

### B4. Odvoďte kompenzační odpor $R_3$ pro klidové proudy.

**Řešení:** $I_BR_2 = I_BR_3(1+R_2/R_1)$ → $R_3 = R_1\parallel R_2$. Zbude $I_{OS}R_2$. Nemá smysl u OZ s různými proudy (CFA, vstupy s kompenzací) *[vlastní výpočet podle* [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20)*]*, *[vlastní úvaha]*.

### B5. Skok 1 V, G = 10, $f_c$ = 700 kHz, S = 6 V/µs. Za jak dlouho se výstup ustálí na 0,01 %?

**Řešení:** $\tau_c$ = 0,227 µs; strmost 44 V/µs > S. $t_s = \frac{10}{6}-0{,}227+0{,}227\ln\frac{1{,}364}{0{,}001} = 3{,}08$ µs *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [12] ŠUBRT, O. *Lineární funkční bloky s operačními zesilovači: klasifikace, parametry a chyby operačních sítí*: [[12, s. 20]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS_operacni_site_prezentace_CZ.pdf&page=20)
- [13] ZEMÁNEK, I. *Přednáška 13: Zpětná vazba*: [[13, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=4), [[13, s. 15]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Zpetna_vazba_intro_CZ_new.pdf&page=15)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## C. Zrcadla a translineární princip

### C1. Odvoďte chybu základního a Wilsonova zrcadla od konečného β. Vyčíslete pro β = 50.

| | <span style="display:inline-block;width:120px"></span> |
|---|---|
| **Řešení:** *[vlastní výpočet podle* [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)*]* základní $\frac{1}{1+2/\beta} = 0{,}9615$ (−3,85 %); Wilson $1-\frac{2}{\beta^2+2\beta+2} = 0{,}99923$ (−0,077 %). Postup v [kapitole 13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md). | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

### C2. Odvoďte translineární princip. Proč musí být počet přechodů v obou směrech stejný?

**Řešení:** KVL → součet logaritmů → rovnost součinů $\prod I/(J_SA)$. Při nestejném počtu zůstane mocnina $J_S(T)$ a výsledek závisí na teplotě [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7), *[vlastní úvaha]*.

### C3. Navrhněte obvod pro $I_o = I_x^2/I_u$ a určete $I_o$ pro 200 µA a 100 µA.

**Řešení:** dva přechody s $I_x$ v sérii proti dvěma přechodům s $I_u$ a $I_o$. $I_o$ = 400 µA *[vlastní výpočet podle* [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7)*]*.

### C4. Dokažte, že v buňce A platí w = x.

**Řešení:** $(1+x)(1-w) = (1+w)(1-x)\Rightarrow 2x = 2w$. Zisk $I_y/I_x$ *[vlastní výpočet]*.

### C5. Jak funguje implicitní převodník RMS a proč potřebuje usměrňovač?

**Řešení:** jádro počítá $I_x^2/I_w$, filtr průměruje, výstup se vrací jako $I_w$: $U_w^2\propto\overline{u^2}$. Jádro pracuje jen s jednou polaritou proudu, proto $|u|$ *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [8] ŠUBRT, O. *Translinear Circuits*: [[8, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/TranslinearCircuits_EN.pdf&page=7)
- [10] ŠUBRT, O. *Current Mirrors: Basic principle & circuit properties*: [[10, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=3), [[10, s. 11]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Current_Mirrors_EN.pdf&page=11)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## D. Přidružená transformace, OTA, konvejory
### D1. Převeďte neinvertující zesilovač ($R_F$ = 9 kΩ, $R_G$ = 1 kΩ) do proudového módu. Jaký bude zisk?

**Řešení:** zdroj napětí → zkrat (výstup $I_o$), výstup → zdroj $I_{in}$, OZ → COA. $I_o/I_{in} = 1+9 = 10$ *[vlastní výpočet]*.

### D2. Jaký prvek je přidružený k VCVS, CCCS, VCCS a k nulátoru?

**Řešení:** CCCS, VCVS, VCCS (prohozené brány), norátor [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14), *[vlastní úvaha]*.

### D3. Gyrátor: $g_m$ = 100 µS, C = 10 pF. Jaká je indukčnost?

**Řešení:** $L = C/g_m^2 = 10^{-11}/10^{-8} = 1$ mH *[vlastní výpočet]*.

### D4. MOS pár: $I_{SS}$ = 200 µA, K = 1 mA/V². Určete $g_m$ a amplitudu pro THD 1 %.

**Řešení** *[vlastní výpočet podle* [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)*]*:

$$
g_m = \sqrt{2I_{SS}K} = 632\ \mu\text{S}
$$

$$
U_m = 0{,}4\sqrt{\frac{I_{SS}}{K}} = 0{,}4\sqrt{0{,}2} = 0{,}179\ \text V
$$

### D5. Nakreslete integrátor s CCII+ a uveďte přenos. Proč je výhodnější než integrátor s CFA?

**Řešení:** $U_{in}$ na Y, R z X na zem, C ze Z na zem: $\frac{1}{sCR}$. Nemá globální zpětnou vazbu s kondenzátorem, nehrozí nestabilita, a C je uzemněný *[vlastní výpočet]*.

### D6. Jaký musí být koeficient k' u adaptivního předpětí a co to přinese?

**Řešení:** $I_{SS} = I_{DC}+k'U^2$, $k' = K/2$. Pak $I_o = \sqrt{2KI_{DC}}\,U$ přesně lineárně do $\sqrt{2I_{DC}/K}$ *[vlastní výpočet]*.

**Zdroje ke kapitole**

- [6] ŠUBRT, O. *Přidružená transformace obvodů: úvod a základní koncept*: [[6, s. 14]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Pridruzena_Transformace.pdf&page=14)
- [17] *Transkonduktanční zesilovač – OTA*: [[17, s. 3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/IAS-OTA.pdf&page=3)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## E. Převodníky

### E1. Vyřešte příklad DAC z podkladů (zisk, offset, DNL, INL).

**Řešení:** kompletní v [kapitole 19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md). Koncové body: 107 mV/bit, offset 76 mV, DNL max 0,82 LSB, INL max ±0,75 LSB, monotónní *[vlastní výpočet podle* [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4)*]*.

### E2. Odvoďte efektivní hodnotu kvantizačního šumu a SNR 12bitového převodníku.

**Řešení:** $q/\sqrt{12}$, $6{,}02\cdot12+1{,}76 = 74$ dB [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2), *[vlastní výpočet]*.

### E3. Pipeline 4 b, $U_{ref}$ = 5 V, $U_{in}$ = 2,7 V. Uveďte bity a zbytky.

**Řešení:** 1 (0,4 V), 0 (0,8 V), 0 (1,6 V), 0 (3,2 V) → 1000 *[vlastní výpočet]*.

### E4. Dual slope: $T_1$ = 20 ms, $U_{ref}$ = 2,5 V, $U_{in}$ = 1,234 V. Určete $T_2$. Proč 20 ms?

**Řešení:** $T_2 = 20\cdot1{,}234/2{,}5 = 9{,}87$ ms. Integrace přes celou periodu 50 Hz potlačí síťové rušení *[vlastní výpočet]*.

### E5. Kolik komparátorů má osmibitový flash a proč se nepoužívá pro 12 bitů?

**Řešení:** 255; pro 12 bitů 4095, vstupní kapacita, příkon a offset pod 0,5 LSB jsou neúnosné *[vlastní výpočet]*, *[vlastní úvaha]*.

**Zdroje ke kapitole**

- [29] ŽÍDEK, J.; ŠUBRT, O. *ADC architectures overview*: [[29, s. 4]](pdfviewer.html?file=magistr/B2M31IASA/pdf/ADCvPNGv5_school.pdf&page=4)
- [31] *Základní vlastnosti a použití Σ–Δ převodníků*: [[31, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/31OTE_-_Sigma_Delta_ADC3u2.pdf&page=2)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## F. SC, SI, reference, pumpy, ΣΔ

### F1. Odvoďte ekvivalentní odpor SC a určete ho pro 1 pF a 100 kHz.

**Řešení:** $\Delta Q = C\Delta U$ za $T$ → $R = 1/(f_sC) = 10$ MΩ [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7).

### F2. Proč je integrátor s přepínáním obou elektrod necitlivý na parazitní kapacity? Napište H(z).

**Řešení:** levá parazitní kapacita se nabíjí ze zdroje a vybíjí do země, pravá má stále 0 V. $H = \frac{C_1}{C_2}\frac{z^{-1}}{1-z^{-1}}$ [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7), *[vlastní úvaha]*.

### F3. LTC1060, mód 3, $R_2$ = 10k, $R_3$ = 62k, $R_4$ = 15k, $f_{clk}$ = 50 kHz, M = 50. Určete $f_0$ a Q.

**Řešení** *[vlastní výpočet]*:

$$
f_0 = \frac{f_{clk}}{M}\sqrt{\frac{R_2}{R_4}} = 1000\sqrt{\frac{10}{15}} = 816\ \text{Hz}
$$

$$
Q = \frac{R_3}{\sqrt{R_2R_4}} = \frac{62}{\sqrt{150}} = 5{,}06
$$

### F4. Odvoďte šum kT/C a spočtěte ho pro 1 pF.

**Řešení:** $4kTR\cdot\frac{1}{4RC} = kT/C$; 64 µV *[vlastní výpočet]*, *[mimo podklady předmětu]*.

### F5. Jak pracuje SI buňka 2. generace a proč nevadí nesouběh?

**Řešení:** φ₁ zapíše $J+i_{in}$ do $C_{gs}$, φ₂ tentýž tranzistor proud přehraje, $i_o = -i_{in}$. Používá se jediný tranzistor [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33), [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34), *[vlastní úvaha]*.

### F6. Navrhněte poměr M pro bandgap s N = 8.

**Řešení:** $M\cdot\frac kq\ln8 = 2$ mV/K → M = 11,2, $U_{ref}\approx1{,}25$ V *[vlastní výpočet]*.

### F7. Dickson: N = 4, 3,3 V, $U_D$ = 0,7 V, C = 10 nF, f = 1 MHz, 1 mA. Určete $U_o$.

**Řešení:** $5\cdot2{,}6-\frac{4\cdot10^{-3}}{10^6\cdot10^{-8}} = 13-0{,}4 = 12{,}6$ V *[vlastní výpočet podle* [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)*]*.

### F8. Odvoďte NTF modulátoru ΣΔ 1. řádu a vysvětlete rozdíl proti delta modulaci.

**Řešení:** $Y = z^{-1}X+(1-z^{-1})E$. ΣΔ kóduje hodnotu a tvaruje šum, delta kóduje změnu a omezuje ji strmost $2\pi fA\le\Delta f_s$ *[vlastní výpočet]*, [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4).

**Zdroje ke kapitole**

- [24] HOSPODKA, J. *Discrete-time analog circuits, frequency characteristics, functional blocks synthesis*: [[24, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/s-z.pdf&page=7)
- [25] HOSPODKA, J. *Discrete-time analog circuits, principle, basic applications and methods of analysis*: [[25, s. 2]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=2), [[25, s. 7]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=7), [[25, s. 33]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=33), [[25, s. 34]](pdfviewer.html?file=magistr/B2M31IASA/pdf/scsi.pdf&page=34)
- [28] PYLARINOS, L. *Charge Pumps: An Overview*: [[28, s. 2]](https://moodle.fel.cvut.cz/pluginfile.php/584351/mod_resource/content/2/Prednasky/9_tyden/Charge_pumps.PDF#page=2)
- [58] *Modulace Δ a ΣΔ*: [[58, s. 1]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=1), [[58, s. 4]](https://moodle.fel.cvut.cz/mod/folder/view.php?id=404948#page=4)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

## G. Modely prvků (1. část)

Karty k modelům jsou v původní sadě karet IASA. Nejdřív nakreslete zpaměti tyto obrázky: linearizace diody, linearizace bariérové kapacity, $\ln I_B$ a $\ln I_C$, $\ln\beta$, výstupní charakteristiky, $r_b(i_B)$, $\tau_F(i_F)$, charakteristiky JFET, disperze MESFET, $C(V)$ MESFET, řez MOSFET, podprahový režim, odporová a saturační oblast [[66, s. 1–3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1).

**Zdroje ke kapitole**

- [66] DOBEŠ, J. *Přehled probraných témat předmětu „Implementace analogových soustav“ (část modely polovodičových prvků)*: [[66, s. 1–3]](pdfviewer.html?file=magistr/B2M31IASA/pdf/Temata2026modely.pdf&page=1)

Úplné záznamy: [Seznam literatury](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2Fliteratura.md).

