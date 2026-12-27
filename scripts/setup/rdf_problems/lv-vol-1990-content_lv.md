# <lo-sample/> LV.VOL.1990.9.1

Dots, ka $a$, $b$, $c$ ir pozitīvi skaitļi. Vai var gadīties, katram no trim vienādojumiem

$$ax^2+bx+c=0,\quad bx^2+cx+a=0,\quad cx^2+ax+b=0$$

ir saknes?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Lai izpildītos uzdevuma nosacījumi, vienlaicīgi jāpastāv nevienādībām

$$a^2 \ge 4bc,\quad b^2 \ge 4ac,\quad c^2 \ge 4ab.$$

Tā kā nevienādību abās pusēs atrodas pozitīvi skaitļi, tad varam tās sareizināt. Iegūstam

$$a^2b^2c^2 \ge 64a^2b^2c^2 \quad \Leftrightarrow \quad 63a^2b^2c^2 \le 0,$$

kas pozitīviem skaitļiem nav iespējams.


# <lo-sample/> LV.VOL.1990.9.2

Zināms, ka $10$ dažādi pozitīvi skaitļi veido aritmētisku progresiju. Vai var gadīties, ka

**(A)** $4$ no tiem veido ģeometrisku progresiju;

**(B)** $5$ no tiem veido ģeometrisku progresiju?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā. Piemēram, ja dotie skaitļi ir $1, 2, 3, \ldots, 10$, var izvēlēties četrus skaitļus $1$, $2$, $4$, $8$, kas veido ģeometrisku progresiju.

**(B)** Nē. Sakārtosim skaitļus augošā kārtībā $a_1, a_2, \ldots, a_{10}$ ar diferenci $d$. Pieņemsim, ka no šiem skaitļiem izvēlēti $5$ skaitļi $b_1 < b_2 < b_3 < b_4 < b_5$, kas veido ģeometrisku progresiju. Tad, ievērojot, ka $(b_i)$ ir augoša ģeometriska progresija, iegūstam

$$b_5 - b_1 = (b_2 - b_1) + (b_3 - b_2) + (b_4 - b_3) + (b_5 - b_4) \ge$$

$$d + 2d + 3d + 4d = 10d > 9d = a_{10} - a_1,$$

bet tas nav iespējams.


# <lo-sample/> LV.VOL.1990.9.3

Dotas $4$ pēc ārējā izskata vienādas monētas; to masas ir $1$ g, $2$ g, $3$ g un $4$ g. Kā ar $4$ svēršanām uz sviras svariem bez atsvariem noteikt katras monētas masu?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim monētas ar $A$, $B$, $C$, $D$. Izdarīsim $3$ svēršanas:

$$A + B \text{ ar } C + D,\quad A + C \text{ ar } B + D,\quad A + D \text{ ar } B + C.$$

Tā kā $4 + 3 > 2 + 1$, $4 + 2 > 3 + 1$, bet $4 + 1 = 3 + 2$, tad tieši vienā gadījumā svari būs līdzsvarā. Tā monēta, kas ietilpst abos smagākajos pāros, ir $4$ g monēta; tā monēta, kas ietilpst abos vieglākajos pāros, ir $1$ g monēta. Ar pēdējo svēršanu salīdzinām abas atlikušās $2$ un $3$ g monētas.


# <lo-sample/> LV.VOL.1990.9.4

Uz trijstūra $ABC$ malas $AB$ atzīmēts nogrieznis $PQ$ ar konstantu garumu $a$. Novilkti nogriežņi $PP_2\parallel AC$, $QQ_2\parallel AC$, $PP_1\parallel BC$, $QQ_1\parallel BC$ (40.1. zīm.). Pierādīt, ka trapeču $PP_1Q_1Q$ un $PP_2Q_2Q$ laukumu summa nav atkarīga no tā, kurā vietā uz malas $AB$ atzīmēts nogrieznis $PQ$.

![](LV.VOL.1990.9.4.png){ width=300px }

40.1. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Figūras $F$ laukumu apzīmēsim ar $[F]$.

![](LV.VOL.1990.9.4A.png){ width=300px }

40.4. zīm.

Ievērosim, ka $PP_1Q_1R$ un $QQ_2P_2R$ ir paralelogrami. Tāpēc
$$
[PP_1Q_1Q]+[PP_2Q_2Q]=2[PQR]+[PP_1Q_1R]+[RP_2Q_2Q]=
$$
$$
=2([PQR]+[PQ_1R]+[RP_2Q])=2([PQR]+[PCR]+[RCQ])=2[PQC],
$$
kas nav atkarīgs no $PQ$ stāvokļa uz malas $AB$.


# <lo-sample/> LV.VOL.1990.9.5

No $16$ maziem vienādiem regulāriem trijstūriem izveidots viens liels regulārs trijstūris (40.2. zīm.). Katra no mazo trijstūrīšu $15$ virsotnēm nokrāsota melna vai balta. Pierādīt, ka no šīm virsotnēm var izvēlēties trīs tādas, kas nokrāsotas vienā krāsā un atrodas vienādos attālumos viena no otras.

![](LV.VOL.1990.9.5.png){ width=150px }

40.2. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim pretējo, ka tādas virsotnes izvēlēties nevar. Apskatīsim trīs virsotnes $M$, $N$, $L$. Divas no tām ir nokrāsotas vienā krāsā (teiksim $M$ un $N$ ir melnas).

![](LV.VOL.1990.9.5A.png){ width=150px }

40.4. zīm.

Pieņemsim, ka tās ir $M$ un $N$. Tad no trijstūriem $MNP$ un $MNS$ seko, ka virsotnes $P$ un $S$ ir baltas. No trijstūra $PSL$ seko, ka virsotne $L$ ir melna. No trijstūra $LNR$ seko, ka virsotne $R$ ir balta. Tagad, ja virsotne $Q$ ir melna, veidojas trijstūris $MLQ$ ar melnām virsotnēm; ja virsotne $Q$ ir balta, veidojas trijstūris $SRQ$ ar baltām virsotnēm. Iegūta pretruna.


# <lo-sample/> LV.VOL.1990.10.1

Telpā atradās regulārs piecstūris. Tā virsotnes ar paralēlās projekcijas palīdzību projicēja vienā plaknē $\alpha$. Pēc tam vienas virsotnes projekciju nodzēsa; palika tikai četru pārējo virsotņu projekcijas. Tās neatrodas uz vienas taisnes. Kā ar cirkuļa un lineāla palīdzību atjaunot nodzēsto punktu? Visas konstrukcijas drīkst izdarīt tikai plaknē $\alpha$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Regulārā piecstūrī katra mala paralēla diagonālei, kurai ar to nav kopīgu punktu. Šī īpašība pie paralēlprojekcijas saglabājas. Tāpēc konstrukcijas gaita varētu būt šāda (skat. 40.5. zīm.). Caur $A$ velk taisni $t_1 \parallel BD$, caur $D$ velk taisni $t_2 \parallel AC$. $t_1$ un $t_2$ krustpunkts ir meklējamais punkts $E$.

![](LV.VOL.1990.10.1A.png){ width=200px }

40.5. zīm.


# <lo-sample/> LV.VOL.1990.10.2

Cik daudzas no $\sin x$, $\cos x$, $\operatorname{tg} x$, $\operatorname{ctg} x$ vērtībām vienlaikus var būt pozitīvas? Atrast visas iespējas un pierādīt, ka citu bez atrastajām nav.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var būt, ka pozitīvu skaitļu nav ($x=\pi$); ka to ir viens ($x=0$); divi ($x=\frac{5}{4}\pi$); četri ($x=\frac{\pi}{4}$). Pierādīsim, ka tieši trīs skaitļi nevar būt pozitīvi.

Ja $\sin x=0$ vai $\cos x=0$, $\operatorname{tg} x=0$ vai $\operatorname{ctg} x=0$, un trīs skaitļi nevar būt pozitīvi. Ja $\sin x\ne0$ un $\cos x\ne0$, tad $\operatorname{tg} x$ un $\operatorname{ctg} x$ zīmes ir vienādas; tātad tiem jābūt pozitīviem skaitļiem. Bet tad arī skaitļu $\sin x$ un $\cos x$ zīmes ir vienādas, tātad kopā nesanāk $3$ pozitīvi skaitļi.


# <lo-sample/> LV.VOL.1990.10.3

Dota riņķa līnija $\omega_1$ un tās horda $OC$. Riņķa līnija $\omega_2$ ar centru $O$ krusto hordu $OC$ punktā $D$, kas atšķiras no $C$, bet riņķa līniju $\omega_1$ -- punktos $A$ un $B$. Pierādīt, ka punkts $D$ ir trijstūra $ABC$ bisektrišu krustpunkts.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 40.6. zīmējumu.

![](LV.VOL.1990.10.3A.png){ width=200px }

40.6. zīm.

Tā kā $AO=OB$, tad $\angle ACO=\angle BCO$ pēc ievilkto leņķu īpašības. Tāpēc $CO$ ir $\angle ACB$ bisektrise.

No ievilkto leņķu īpašības seko, ka $\angle BAC=\angle COB=\angle DOB$. Tā kā $\angle BAD=\frac{1}{2}\angle DOB$ (ievilkts leņķis un centra leņķis, kas balstās uz vienu loku), tad $\angle BAD=\frac{1}{2}\angle BAC$, un $AD$ ir $\angle BAC$ bisektrise. Tātad $D$ pieder divām trijstūra $ABC$ bisektrisēm, t.i., sakrīt ar bisektrišu krustpunktu.


# <lo-sample/> LV.VOL.1990.10.4

Kādu lielāko daudzumu naturālu skaitļu, kas nepārsniedz $360$, var izvēlēties tā, lai neviens no tiem nebūtu pirmskaitlis, bet katru divu izraudzīto skaitļu lielākais kopīgais dalītājs būtu $1$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaitlis $1$ ir savstarpējs pirmskaitlis ar visiem naturāliem skaitļiem. Aplūkosim naturālus skaitļus no $2$ līdz $360$. Ja tāds $n$ nav pirmskaitlis, tad tam jādalās ar kādu pirmskaitli, kas nepārsniedz $\sqrt{n}\leq \sqrt{360}<\sqrt{361}=19$.

Par $19$ mazāki ir tikai $7$ pirmskaitļi: $2$, $3$, $5$, $7$, $11$, $13$, $17$. Tātad, ja izvēlēsimies (neskaitot $1$) vairāk nekā $7$ šādus skaitļus, tad vismaz diviem no tiem būs kopīgs pirmreizinātājs. Tātad vairāk par $8$ skaitļiem izvēlēties nevar.

Piemērs ar $8$ skaitļiem ir šāds:
$$
1,\ 2^2,\ 3^2,\ 5^2,\ 7^2,\ 11^2,\ 13^2,\ 17^2.
$$


# <lo-sample/> LV.VOL.1990.10.5

Funkcija $F(x)$ definēta visam naturālam $x$ vērtībām. Patvaļīgiem naturāliem skaitļiem $a$ un $b$, kuru reizinājums pārsniedz $1990$, pastāv vienādība $F(a+b)=F(ab-1990)$. Atrast visas šādas funkcijas $F(x)$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ievietojot $a=n+1990,\ b=1$, iegūstam $F(n+1991)=F(n)$. No šejienes, atkārtoti pielietojot šo formulu, iegūstam $F(n)=F(n+i\cdot 1991)$.

Ņemot $a=n,\ b=1991$, iegūstam
$$
F(n+1991)=F(1991\cdot n-1990)=F(1+(n-1)\cdot 1991)=F(1).
$$
No iepriekš pierādītā $F(n)=F(n+1991)=F(1)$, t.i., $F(x)$ ir konstanta funkcija. Ievietojot sākotnējā vienādībā pārbaudām, ka visas konstantās funkcijas apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.VOL.1990.11.1

Doti $1990$ dažādi polinomi. Pierādīt, ka vismaz viens no tiem nav neviena cita dotā polinoma atvasinājums.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ņemsim polinomu ar augstāko pakāpi (vai jebkuru no tādiem). Skaidrs, ka tas nav neviena cita polinoma atvasinājums, jo atvasinājuma pakāpe ir zemāka par polinoma pakāpi.


# <lo-sample/> LV.VOL.1990.11.2

Atrast izteiksmes
$$
\frac{\sin 3x+\cos x}{\sin 2x+\cos 2x}
$$
lielāko iespējamo vērtību.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izmantojot formulas, doto izteiksmi pārveido formā $\sqrt{2}\sin(45^{\circ}+x)$. Protams, ka tās lielākā vērtība ir $\sqrt{2}$.


# <lo-sample/> LV.VOL.1990.11.3

Dots riņķis ar rādiusu $1$. Tā iekšpusē atrodas divi trijstūri, katrs ar laukumu $1$. Pierādīt, ka eksistē punkts, kas pieder pie abiem trijstūriem.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka katrs no šiem trijstūriem satur riņķa centru. Tad riņķa centrs būs kopīgs abiem trijstūriem.

Aplūkosim vienu no šiem trijstūriem $ABC$ un pieņemsim, ka tas nesatur riņķa centru. Novilksim visas taisnes, kas satur dotā trijstūra malas. Viena no tām (teiksim $AB$) atdala trijstūri $ABC$ no riņķa centra $O$. Viegli pierādīt, ka tā pamats $AB$ mazāks par riņķa diametru, bet augstums $CH$ mazāks par riņķa rādiusu. Tātad tā laukums ir mazāks par $1$ (atcerēsimies, ka riņķa rādiuss ir $1$). Iegūta pretruna, kas pierāda, ka abi trijstūri satur riņķa centru.


# <lo-sample/> LV.VOL.1990.11.4

Doti $8$ vienādi kubi ar šķautnes garumu $1$. No to $48$ skaldnēm $24$ skaldnes nokrāsotas baltas, bet $24$ skaldnes – melnas. Pierādīt, ka no šiem $8$ kubiem var salikt vienu tādu kubu, uz kura virsmas ir vienāds daudzums balto un melno kvadrātiņu ar malas garumu $1$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izveidosim vispirms patvaļīgu kubu no $8$ dotajiem kubiņiem. Pieņemsim, ka uz tā virsmas ir $b$ balti un $m$ melni kvadrātiņi ar malas garumu $1$.

Tad $m+b=24$. Apskatām starpību $m-b=d$. Ja $d=0$, tad viss pierādīts. Atzīmēsim, ka $d$ ir pāra skaitlis un pieņemsim, ka $d>0$. Pagriezīsim vienu no mazajiem kubiņiem par $90^{\circ}$ ap asi, kas savieno kubiņa pretējo skaldņu centrus. Tad viena redzamā kubiņa skaldne kļūs neredzama, bet viena neredzamā kubiņa skaldne kļūs redzama. Ja šīs skaldnes ir vienādā krāsā, tad $d$ vērtība nemainās, ja pretējās krāsās, tad $d$ vērtība mainās par $2$.

Pagriežot katru kubiņu ap $3$ savstarpēji perpendikulārām asīm, mēs varam panākt, ka tās skaldnes, kas sākumā bija neredzamas, kļuva redzamas un otrādi. Skaidrs, ka tādā gadījumā $d$ vērtība izmainījās uz pretējo. Tā kā $d$ pieņem tikai pāra vērtības un katrā solī var mainīties tikai par $2$, tad bija moments, kad $d=0$. Šādu momentu mums arī bija jāatrod.


# <lo-sample/> LV.VOL.1990.11.5

Ir zināms, ka $133^5+110^5+84^5+27^5=n^5$, $n$ – naturāls skaitlis. Atrast $n$. (Atbilde jādod decimālajā pierakstā.)

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pēc moduļa $10$ noskaidrojam, ka $n$ pēdējais cipars ir $4$. Pēc moduļa $3$ noskaidrojam, ka $n$ dalās ar $3$.

Tālāk pārbaudām, ka dotā summa dalās ar $64$. Izmantojot nevienādības pārbaudām, ka $133<n<204$. Šajā intervālā tikai skaitlis $n=144$ apmierina dotās dalāmības prasības.


# <lo-sample/> LV.VOL.1990.12.1

Cik pozitīvu atrisinājumu ir vienādojumam $x^x=2$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Logaritmējot pie bāzes $2$, iegūstam

$$x\cdot \log_2 x=1.$$

Ja $x<1$, tad kreisā puse ir negatīva.

Ja $x>1$, kreisajā pusē ir augoša funkcija; tātad atrisinājumu nav vairāk par vienu.

Tā kā pie $x=1$ $x\cdot \log_2 x=0<1$, bet pie $x=2$ $x\cdot \log_2 x=2>1$, tad no funkcijas nepārtrauktības seko, ka viena sakne eksistē.

Tātad vienādojumam ir tieši viens pozitīvs atrisinājums.


# <lo-sample/> LV.VOL.1990.12.2

Trijstūris $ABC$ ir ortogonāli projicēts katrā no trim savstarpēji perpendikulārām plaknēm. Visas projekcijas ir šaurleņķa trijstūri. Vai var būt, ka $ABC$ ir platleņķa trijstūris?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim patvaļīga nogriežņa $a$ projekcijas uz koordinātu asīm ar $a_x,a_y,a_z$, bet uz koordinātu plaknēm $O_{xy},O_{xz},O_{yz}$ attiecīgi ar $a_1,a_2,a_3$. Tad

$$a^2=a_x^2+a_y^2+a_z^2,$$

$$a_1^2=a_x^2+a_y^2,$$

$$a_2^2=a_x^2+a_z^2,$$

$$a_3^2=a_y^2+a_z^2.$$

Tāpēc

$$a^2=\frac{1}{2}\left(a_1^2+a_2^2+a_3^2\right).$$

Apzīmējam trijstūra malas ar $a,b,c$. Pēc dotā $a_i^2<b_i^2+c_i^2\ (i=1,2,3)$. Saskaitot šīs nevienādības, iegūstam

$$a^2<b^2+c^2;$$

līdzīgi pierāda, ka $b^2<a^2+c^2$ un $c^2<a^2+b^2$. Tātad dotais trijstūris noteikti ir šaurleņķa.

Tāpēc nevar būt, ka $ABC$ ir platleņķa trijstūris.


# <lo-sample/> LV.VOL.1990.12.3

Taisnstūra $ABCD$ iekšpusē ņemts punkts $M$. Dots, ka $\angle BMC+\angle AMD=180^{\circ}$. Aprēķināt $\angle BCM+\angle DAM$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Saliksim kopā ar malām $BC$ un $AD$ trijstūrus $BMC$ un $AMD$. Iegūsim četrstūri, kam pretējo leņķu summa ir $180^{\circ}$ (tātad ap to var apvilkt riņķa līniju), bet diagonāles perpendikulāras (skat. 40.7. zīm.).

![](LV.VOL.1990.12.3A.png){ width=400px }

40.7. zīm.

Tā kā $\angle AM_2M_1=\angle ACM_1=\alpha$, tad

$$\angle BCM+\angle DAM=\alpha+\beta=180^{\circ}-\angle AOM_2=90^{\circ}.$$

Prasītais aprēķināts.


# <lo-sample/> LV.VOL.1990.12.4

Plaknē doti $1990$ punkti. Daži no tiem nokrāsoti sarkani, pārējie – zili. Nekādi $3$ vienādi nokrāsoti punkti neatrodas uz vienas taisnes. Pierādīt, ka var atrast tādus $3$ punktus $A$, $B$, $C$, kas visi nokrāsoti vienā un tai pašā krāsā, turklāt taisnes nogrieznis $BC$ nesatur nevienu otras krāsas punktu.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sauksim trijstūri par homogēnu, ja tā visas virsotnes ir vienā un tai pašā krāsā. Skaidrs, ka homogēni trijstūri eksistē.

Apskatīsim homogēnu trijstūri ar <u>vismazāko</u> laukumu. Pagaidām apzīmēsim tā virsotnes ar $M$, $N$ un $K$. Varam uzskatīt, ka tās visas nokrāsotas sarkanas. Pieņemsim, ka uz katras trijstūra $MNK$ malas atrodas zils punkts. Tad šie zilie punkti veido trijstūri ar mazāku laukumu, bet tas ir pretrunā ar trijstūra $MNK$ izvēli. Tātad uz kādas trijstūra $MNK$ malas nav zilu punktu. Šīs malas virsotnes apzīmēsim ar $B$ un $C$, bet trešo virsotni ar $A$. Prasītais trijstūris iegūts.


# <lo-sample/> LV.VOL.1990.12.5

Atrisināt naturālos skaitļos vienādojumu $x^5-x^3-x^2+1=y^2$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vienādojumu pārveidojam formā

$$(x-1)^2(x+1)(x^2+x+1)=y^2.$$

Ja $x=1$, tad iegūstam $y=0$, kas nav naturāls skaitlis. Tātad $x>1$.

Redzam, ka $(x+1)(x^2+x+1)$ ir naturāla skaitļa kvadrāts. Skaitļi $x+1$ un $x^2+x+1$ ir savstarpēji pirmskaitļi. Tiešām

$$(x+1,\ x^2+x+1)=(x+1,\ x^2+x+1-x\cdot(x+1))=(x+1,\ 1)=1.$$

Tā kā to reizinājums ir kvadrāts, tad katram no tiem jābūt kvadrātiem. Taču $x^2+x+1$ nevar būt naturāla skaitļa kvadrāts, jo tas atrodas starp diviem sekojošiem kvadrātiem:

$$x^2<x^2+x+1<(x+1)^2.$$

Tātad atrisinājumu naturālos skaitļos nav.
