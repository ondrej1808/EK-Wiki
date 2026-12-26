# 26 Cvičné otázky s řešením

> [!warning] Cvičné otázky (AI)
>
> Otázky jsou vytvořené podle témat v podkladech, **nejsou to skutečné zkouškové otázky**. Skutečných 41 otázek ke 2. části s odpověďmi je v [27a](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27a-otazky-2-cast-zkousky.md) a [27b](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F27b-otazky-2-cast-zkousky.md), začněte jimi. Čísla jsou přepočtená skriptem. Zkuste nejdřív řešit na papír.

## A. Transimpedanční zesilovač (priorita)

### A1. Nakreslete základní model CFA a odvoďte mezní kmitočet neinvertujícího zapojení.

**Řešení:** model podle [kapitoly 15](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F15-cfa-tia-odvozeni-a-srovnani.md): sledovač, $R_x$, kopie $I_x$, $R_T\parallel C_T$, sledovač.

1. $I_x+\frac{U_o-U_x}{R_2} = \frac{U_x}{R_1}$
2. $U_x = U_{in}-R_xI_x$
3. $U_o = Z_TI_x$

$$
\frac{U_o}{U_{in}} = \frac{G}{1+\frac{R_2+GR_x}{Z_T}}\ \Rightarrow\ f_c = \frac{1}{2\pi(R_2+GR_x)C_T}
$$

*Vlastní odvození z: [TIA_ADS_1.0_present_cz.pdf, s. 14–15](pdfviewer.html?file=magistr/B2M31IASA/pdf/TIA_ADS_1.0_present_cz.pdf&page=14)*

### A2. CFA má $R_x$ = 50 Ω, $C_T$ = 5 pF, $R_T$ = 4 MΩ. Zapojení $R_2$ = 1 kΩ, G = 10. Určete $f_c$, statickou chybu zisku a zisk, při kterém pásmo klesne na polovinu ideálního.

**Řešení:** $R_e = 1000+10\cdot50 = 1500$ Ω. $f_c = \frac{1}{2\pi\cdot1500\cdot5\cdot10^{-12}} = 21{,}2$ MHz. $\varepsilon_0 = -1500/4\cdot10^6 = -0{,}0375$ %. Polovina pro $GR_x = R_2$ → G = 20.

### A3. Proč se u CFA nesmí spojit výstup přímo s −IN ani použít zpětnovazební kondenzátor?

**Řešení:** smyčkový přenos je $Z_T/(R_2+GR_x)$. Pro $R_2\to0$ (drát nebo kondenzátor na vysokém kmitočtu) roste, kmitočet jednotkového smyčkového zisku se posune k dalším pólům (zrcadla, sledovače) a fázová bezpečnost zmizí.

### A4. Porovnejte pásmo VFA ($f_T$ = 100 MHz) a CFA z A2 pro G = 1 a G = 50.

**Řešení:** VFA: 100 MHz a 2 MHz. CFA: $R_e$ = 1050 Ω → 30,3 MHz; $R_e$ = 3500 Ω → 9,1 MHz. VFA ztratí 50×, CFA jen 3,3×.

### A5. Čím se liší ideální CFA od ideálního OZ?

**Řešení:** CFA má jeden vstup nízkoohmový ($R_x = 0$) a zpětná vazba nuluje **proud** do −IN; přenos naprázdno je impedance $Z_T$. OZ má oba vstupy vysokoohmové a nuluje se rozdílové **napětí**. Společné: $U_+ = U_-$, $I_- = 0$ v ustáleném stavu, stejné vzorce ideálního zisku.

## B. Zpětná vazba a operační sítě

### B1. K = 100, β = 1/11, $R_{in}$ = 100 kΩ, $R_{out}$ = 100 Ω, sériová napěťová ZV. Určete $K'$, $R_{in}'$, $R_{out}'$ a změnu $K'$, když K klesne o 10 %.

**Řešení:** $1+\beta K = 10{,}09$; $K' = 9{,}91$; $R_{in}' = 1{,}009$ MΩ; $R_{out}' = 9{,}91$ Ω. Změna: přibližně $-10/10{,}09 = -0{,}99$ %, přesně −1,09 % ($K'(90) = 9{,}802$).

### B2. Která ZV se hodí pro převodník U→I a jak změní impedance?

**Řešení:** proudová sériová: snímá výstupní proud, odečítá napětí. $Z_{in}$ i $Z_{out}$ vzrostou $(1+\beta K)$krát.

### B3. OZ s $f_T$ = 1 MHz pracuje se ziskem −10. Jaký má mezní kmitočet a jakou má amplitudovou chybu na 5 kHz?

**Řešení:** $1/\beta = 11$, $f_c = 90{,}9$ kHz. $\varepsilon_A = -\frac12(5/90{,}9)^2 = -0{,}15$ %.

### B4. Odvoďte kompenzační odpor $R_3$ pro klidové proudy.

**Řešení:** $I_BR_2 = I_BR_3(1+R_2/R_1)$ → $R_3 = R_1\parallel R_2$. Zbude $I_{OS}R_2$. Nemá smysl u OZ s různými proudy (CFA, vstupy s kompenzací).

### B5. Skok 1 V, G = 10, $f_c$ = 700 kHz, S = 6 V/µs. Za jak dlouho se výstup ustálí na 0,01 %?

**Řešení:** $\tau_c$ = 0,227 µs; strmost 44 V/µs > S. $t_s = \frac{10}{6}-0{,}227+0{,}227\ln\frac{1{,}364}{0{,}001} = 3{,}08$ µs.

## C. Zrcadla a translineární princip

### C1. Odvoďte chybu základního a Wilsonova zrcadla od konečného β. Vyčíslete pro β = 50.

| | <span style="display:inline-block;width:120px"></span> |
|---|---|
| **Řešení:** základní $\frac{1}{1+2/\beta} = 0{,}9615$ (−3,85 %); Wilson $1-\frac{2}{\beta^2+2\beta+2} = 0{,}99923$ (−0,077 %). Postup v [kapitole 13](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F13-proudova-zrcadla.md). | *Wilson* ![Wilson](magistr/B2M34NAIO/img/wilson.svg) |

### C2. Odvoďte translineární princip. Proč musí být počet přechodů v obou směrech stejný?

**Řešení:** KVL → součet logaritmů → rovnost součinů $\prod I/(J_SA)$. Při nestejném počtu zůstane mocnina $J_S(T)$ a výsledek závisí na teplotě.

### C3. Navrhněte obvod pro $I_o = I_x^2/I_u$ a určete $I_o$ pro 200 µA a 100 µA.

**Řešení:** dva přechody s $I_x$ v sérii proti dvěma přechodům s $I_u$ a $I_o$. $I_o$ = 400 µA.

### C4. Dokažte, že v buňce A platí w = x.

**Řešení:** $(1+x)(1-w) = (1+w)(1-x)\Rightarrow 2x = 2w$. Zisk $I_y/I_x$.

### C5. Jak funguje implicitní převodník RMS a proč potřebuje usměrňovač?

**Řešení:** jádro počítá $I_x^2/I_w$, filtr průměruje, výstup se vrací jako $I_w$: $U_w^2\propto\overline{u^2}$. Jádro pracuje jen s jednou polaritou proudu, proto $|u|$.

## D. Přidružená transformace, OTA, konvejory

### D1. Převeďte neinvertující zesilovač ($R_F$ = 9 kΩ, $R_G$ = 1 kΩ) do proudového módu. Jaký bude zisk?

**Řešení:** zdroj napětí → zkrat (výstup $I_o$), výstup → zdroj $I_{in}$, OZ → COA. $I_o/I_{in} = 1+9 = 10$.

### D2. Jaký prvek je přidružený k VCVS, CCCS, VCCS a k nulátoru?

**Řešení:** CCCS, VCVS, VCCS (prohozené brány), norátor.

### D3. Gyrátor: $g_m$ = 100 µS, C = 10 pF. Jaká je indukčnost?

**Řešení:** $L = C/g_m^2 = 10^{-11}/10^{-8} = 1$ mH.

### D4. MOS pár: $I_{SS}$ = 200 µA, K = 1 mA/V². Určete $g_m$ a amplitudu pro THD 1 %.

**Řešení:** $g_m = \sqrt{2I_{SS}K} = 632$ µS; $U_m = 0{,}4\sqrt{0{,}2} = 0{,}179$ V.

### D5. Nakreslete integrátor s CCII+ a uveďte přenos. Proč je výhodnější než integrátor s CFA?

**Řešení:** $U_{in}$ na Y, R z X na zem, C ze Z na zem: $\frac{1}{sCR}$. Nemá globální zpětnou vazbu s kondenzátorem, nehrozí nestabilita, a C je uzemněný.

### D6. Jaký musí být koeficient k' u adaptivního předpětí a co to přinese?

**Řešení:** $I_{SS} = I_{DC}+k'U^2$, $k' = K/2$. Pak $I_o = \sqrt{2KI_{DC}}\,U$ přesně lineárně do $\sqrt{2I_{DC}/K}$.

## E. Převodníky

### E1. Vyřešte příklad DAC z podkladů (zisk, offset, DNL, INL).

**Řešení:** kompletní v [kapitole 19](#doc=B2M31IASA%7Cmagistr%2FB2M31IASA%2F19-ad-da-prevodniky.md). Koncové body: 107 mV/bit, offset 76 mV, DNL max 0,82 LSB, INL max ±0,75 LSB, monotónní.

### E2. Odvoďte efektivní hodnotu kvantizačního šumu a SNR 12bitového převodníku.

**Řešení:** $q/\sqrt{12}$, $6{,}02\cdot12+1{,}76 = 74$ dB.

### E3. Pipeline 4 b, $U_{ref}$ = 5 V, $U_{in}$ = 2,7 V. Uveďte bity a zbytky.

**Řešení:** 1 (0,4 V), 0 (0,8 V), 0 (1,6 V), 0 (3,2 V) → 1000.

### E4. Dual slope: $T_1$ = 20 ms, $U_{ref}$ = 2,5 V, $U_{in}$ = 1,234 V. Určete $T_2$. Proč 20 ms?

**Řešení:** $T_2 = 20\cdot1{,}234/2{,}5 = 9{,}87$ ms. Integrace přes celou periodu 50 Hz potlačí síťové rušení.

### E5. Kolik komparátorů má osmibitový flash a proč se nepoužívá pro 12 bitů?

**Řešení:** 255; pro 12 bitů 4095, vstupní kapacita, příkon a offset pod 0,5 LSB jsou neúnosné.

## F. SC, SI, reference, pumpy, ΣΔ

### F1. Odvoďte ekvivalentní odpor SC a určete ho pro 1 pF a 100 kHz.

**Řešení:** $\Delta Q = C\Delta U$ za $T$ → $R = 1/(f_sC) = 10$ MΩ.

### F2. Proč je integrátor s přepínáním obou elektrod necitlivý na parazitní kapacity? Napište H(z).

**Řešení:** levá parazitní kapacita se nabíjí ze zdroje a vybíjí do země, pravá má stále 0 V. $H = \frac{C_1}{C_2}\frac{z^{-1}}{1-z^{-1}}$.

### F3. LTC1060, mód 3, $R_2$ = 10k, $R_3$ = 62k, $R_4$ = 15k, $f_{clk}$ = 50 kHz, M = 50. Určete $f_0$ a Q.

**Řešení:** $f_0 = 1000\sqrt{10/15} = 816$ Hz, $Q = 62/\sqrt{150} = 5{,}06$.

### F4. Odvoďte šum kT/C a spočtěte ho pro 1 pF.

**Řešení:** $4kTR\cdot\frac{1}{4RC} = kT/C$; 64 µV.

### F5. Jak pracuje SI buňka 2. generace a proč nevadí nesouběh?

**Řešení:** φ₁ zapíše $J+i_{in}$ do $C_{gs}$, φ₂ tentýž tranzistor proud přehraje, $i_o = -i_{in}$. Používá se jediný tranzistor.

### F6. Navrhněte poměr M pro bandgap s N = 8.

**Řešení:** $M\cdot\frac kq\ln8 = 2$ mV/K → M = 11,2, $U_{ref}\approx1{,}25$ V.

### F7. Dickson: N = 4, 3,3 V, $U_D$ = 0,7 V, C = 10 nF, f = 1 MHz, 1 mA. Určete $U_o$.

**Řešení:** $5\cdot2{,}6-\frac{4\cdot10^{-3}}{10^6\cdot10^{-8}} = 13-0{,}4 = 12{,}6$ V.

### F8. Odvoďte NTF modulátoru ΣΔ 1. řádu a vysvětlete rozdíl proti delta modulaci.

**Řešení:** $Y = z^{-1}X+(1-z^{-1})E$. ΣΔ kóduje hodnotu a tvaruje šum, delta kóduje změnu a omezuje ji strmost $2\pi fA\le\Delta f_s$.

## G. Modely prvků (1. část)

Karty k modelům jsou v původní sadě karet IASA. Nejdřív nakreslete zpaměti tyto obrázky: linearizace diody, linearizace bariérové kapacity, $\ln I_B$ a $\ln I_C$, $\ln\beta$, výstupní charakteristiky, $r_b(i_B)$, $\tau_F(i_F)$, charakteristiky JFET, disperze MESFET, $C(V)$ MESFET, řez MOSFET, podprahový režim, odporová a saturační oblast.
