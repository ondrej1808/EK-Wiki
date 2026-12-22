# 15 Cvičný test: 20 otázek (AI)

> [!important] Jak na to
>
> **Cvičné otázky (AI)**, skutečná podoba testu není v podkladech. Dej si 40 minut bez poznámek, 1 bod za otázku. Pod 14 bodů projdi kapitoly s chybami. Řešení je dole.

## Zadání

1. Seřaď: sériová výroba, vzorky, specifikace, pokusná série, prototyp, návrh finálního produktu, technická podpora.
2. Jaké povinnosti má výrobce, než výrobek označí CE a uvede na trh? (4 body stačí)
3. Přiřaď normy EN 61000-4-2, -4-3, -4-4, -4-5 k jevům.
4. Co chybí v položce BOM „C5, 10 µF, 0805“?
5. V Gerberu formátu 3.4 je `X0025400Y0010000D03*`. Co se stane a kde?
6. Které signály vestavěného systému patří mezi „rychlé“? Uveď čtyři.
7. RS485 má na lince 5 uzlů. Kolik terminací, jakých a kde?
8. I²C: 3,3 V, 400 kb/s ($t_r$ 300 ns), 100 pF, $V_{OL}$ 0,4 V, 3 mA. Urči rozsah $R_p$.
9. Nakresli skladbu 4 vrstev a řekni proč.
10. Hrana 1 ns, microstrip 56 ps/cm. Od jaké délky přizpůsobovat?
11. Budič 20 Ω, vedení 50 Ω, bod–bod. Jaká terminace, hodnota a umístění?
12. $Z_{diff}$ USB 2.0, Ethernetu a LVDS?
13. Proč modrá LED v matici slabě svítí, i když je zhasnutá?
14. Proč se vstupní omezovací diody nepřipojují přímo na VCC?
15. Nakresli vhodné zapojení výstupu optronu.
16. Buck 24 V → 5 V, 1 A, 400 kHz, ΔI = 0,3 A. Urči D, L a špičku proudu.
17. Kondenzátor X a Y: zapojení a následek průrazu.
18. D2PAK s 60 K/W, 1,2 W, okolí 45 °C. Teplota čipu? Vyhoví pro 125 °C?
19. 8 W, okolí 40 °C, čip 120 °C, $R_{jc}$ 1,5 a $R_{cs}$ 0,5 K/W. Jaký chladič?
20. Co je APC a proč se používá u laseru?

## Řešení

1. Specifikace → prototyp → vzorky → návrh finálního produktu → pokusná série → sériová výroba → podpora.
2. Posoudit shodu, mít technickou dokumentaci, vydat prohlášení o shodě, označit výrobek a výrobce, uchovat doklady 10 let.
3. ESD, vyzařované VF pole, burst, surge.
4. Napětí, dielektrikum, tolerance (a typ nebo výrobce).
5. Blikne aktuální clona (ploška) na souřadnici **2,54; 1,0** v nastavených jednotkách.
6. Například DDR3, HDMI, LVDS, USB, DSI/CSI.
7. **Dvě**, 120 Ω, na obou fyzických koncích.
8. $R_{p,min}$ = 2,9/0,003 = **967 Ω**, $R_{p,max}$ = 300n/(0,8473·100p) = **3,54 kΩ**; volba např. 2,2 kΩ.
9. S–GND–PWR–S. Každý signál má vedle sebe plochu: malá smyčka, definovaná $Z_0$, malý přeslech.
10. $L_{max}$ = 1000/(2·56) = **8,9 cm**.
11. Sériová, 50 − 20 = **30 Ω**, hned u vysílače.
12. 90 Ω, 100 Ω, 100 Ω.
13. Svodové a závěrné proudy stačí, protože nové LED svítí už od ≈ 0,1 mA.
14. Proud poruchy by zvedl VCC celé desky; patří do pomocného uzlu $V_{CL}$ s kondenzátorem a Zenerovou diodou.
15. Emitor na GND, z kolektoru $R_C$ na VCC, z kolektoru signál. Viz [09](#doc=B2M34ZETA%7Cmagistr%2FB2M34ZETA%2F09-vstupy-vystupy.md).
16. $D$ = 5/24 = **0,208**; $L$ = 19·0,208/(400k·0,3) = **33 µH**; $I_{max}$ = **1,15 A**.
17. X mezi L–N, průraz = zkrat a pojistka. Y k PE, průraz = napětí na kostře, úraz.
18. 45 + 72 = **117 °C**, vyhoví těsně (rezerva 8 °C).
19. 80/8 − 1,5 − 0,5 = **8 K/W** nebo méně.
20. Regulace na stálý světelný výkon podle monitorovací fotodiody; prahový proud laseru závisí na teplotě.
