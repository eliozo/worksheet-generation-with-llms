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


# <lo-sample/> LV.TST.1990.9_10.1

Apskatām pirmo $1990$ naturālu skaitļu kopu $S=\{1; 2; 3; \ldots; 1990\}$. Katrai $S$ apakškopai, kas satur vismaz vienu elementu, atrodam šīs apakškopas lielākā un mazākā elementa summu (ja kāda apakškopa $A$ sastāv no viena skaitļa, tad šo skaitli uzskatām gan par $A$ lielāko, gan mazāko elementu). Atrast visu šādi iegūstamo summu vidējo aritmētisko.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katrai kopai $A=\{x_1,x_2,\ldots,x_n\}$ piekārtosim tai simetrisku kopu $\widehat{A}=\{1991-x_1,1991-x_2,\ldots,1991-x_n\}$. Šī simetrija ir viennozīmīgs visu apakškopu kopas attēlojums uz visu apakškopu kopu. Atzīmēsim, ka pirmās kopas minimālais elements pārvēršas par otrās kopas maksimālo elementu un pirmās kopas maksimālais elements pārvēršas par otrās kopas minimālo elementu. No šejienes seko vienādība $S(\widehat{A})=2\cdot 1991-S(A)$ ($S(A)$ ir kopas $A$ lielākā un mazākā elementu summa). Apzīmējot ar $V(X)$ kopas $X$ vidējo aritmētisko, iegūstam $V(\{S(A)\})=V(\{S(\widehat{A})\})=2\cdot 1991-V(\{S(A)\})$, no kurienes seko, ka prasītais vidējais aritmētiskais ir vienāds ar $1991$. (Šeit $\{S(A)\}$ ir kopa, kas sastāv no visu apakškopu mazāko un lielāko elementu summām.)


# <lo-sample/> LV.TST.1990.9_10.2

Uz tāfeles uzrakstīti četri pozitīvi skaitļi $a$, $b$, $c$, $d$, turklāt zināms, ka $a\cdot b+a\cdot c+a\cdot d+b\cdot c+b\cdot d+c\cdot d=1$. Pierādīt, ka var nodzēst vienu no skaitļiem tā, lai atlikušo skaitļu summa būtu mazāka par $\sqrt{2}$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā uzdevumā skaitļi $a$, $b$, $c$, $d$ ieiet simetriski, tad varam uzskatīt, ka $a\ge b\ge c\ge d$. Izmantojot šīs nevienādības, iegūstam
$$
\begin{aligned}
2&=2\cdot a\cdot b+2\cdot a\cdot c+2\cdot a\cdot d+2\cdot b\cdot c+2\cdot b\cdot d+2\cdot c\cdot d\ge\\
&2\cdot b^2+2\cdot c^2+2\cdot d^2+2\cdot b\cdot c+2\cdot b\cdot d+2\cdot c\cdot d>\\
&b^2+c^2+d^2+2\cdot b\cdot c+2\cdot b\cdot d+2\cdot c\cdot d=(b+c+d)^2.
\end{aligned}
$$
No šejienes $b+c+d<\sqrt{2}$. Tātad, atmetot skaitli $a$, pārējo skaitļu summa ir mazāka par $\sqrt{2}$.


# <lo-sample/> LV.TST.1990.9_10.3

Pierādīt, ka kvadrātu var sagriezt trīs līdzīgos četrstūros, starp kuriem nekādi divi nav vienādi savā starpā.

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

Sadalām kvadrātu kā parādīts 40.8. zīmējumā.

![](LV.TST.1990.9_10.3A.png){ width=250px }

40.8. zīm.

Aprēķinām, ka nogriežņa $NM$ garums ir $6$. Visu trapeču atbilstošie leņķi ir vienādi. Ar aprēķiniem pārliecināmies, ka atbilstošās malas ir proporcionālas. Tāpēc visas trīs trapeces ir līdzīgas.


# <lo-sample/> LV.TST.1990.9_10.4

Starp izliekta piecstūra $ABCDE$ malām un diagonālēm nav savstarpēji paralēlu nogriežņu. Apzīmēsim malas $AB$ un diagonāles $CE$ pagarinājumu krustpunktu ar $O$; uz malas $AB$ atzīmēsim bultiņu, kas vērsta uz $O$ pusi. Līdzīgi atzīmējam bultiņas uz citām piecstūra malām. Pierādīt, ka vismaz uz vienu no piecstūra virsotnēm vērstas divas bultiņas.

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

Pieņemsim pretējo. Tad bultiņām pa piecstūra kontūru jāizvietojas pa ciklu (skat. 40.9. zīm.).

![](LV.TST.1990.9_10.4A.png){ width=250px }

40.9. zīm.

Lai bultiņa uz malas $AE$ rādītu uz punktu $A$, nepieciešams, lai $B$ atrastos tuvāk taisnei $AE$ nekā $D$. Tātad $S_{ABE}<S_{ADE}$, jo abiem trijstūriem pamati sakrīt, bet pirmajam augstums mazāks nekā otrajam. Līdzīgi iegūstam nevienādības
$$S_{ADE}<S_{ECD}<S_{DBC}<S_{CAB}<S_{ABE}.$$
No šīm nevienādībām seko, ka $S_{ABE}<S_{ABE}$ -- pretruna. Tātad mūsu pieņēmums ir nepareizs.


# <lo-sample/> LV.TST.1990.9_10.5

Vai var atrast četrus tādus naturālus skaitļus, lai, katru divu reizinājumam pieskaitot $1990$, iegūtu kaut kāda naturāla skaitļa kvadrātu?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Naturāla skaitļa kvadrāts, dalot ar $4$, dod atlikumu $0$ vai $1$. Skaitlis $1990$, dalot ar $4$, dod atlikumu $2$. Lai izpildītos prasītais, katru divu izvēlēto skaitļu reizinājumam, dalot ar $4$, jādod atlikums $2$ vai $3$.

Ja divi no izvēlētajiem skaitļiem ir pāra skaitļi, tad to reizinājums dalās ar $4$. Tātad jābūt vismaz trim nepāra skaitļiem. No tiem divi, dalot ar $4$, dod vienādus atlikumus ($1$ vai $3$). Šo divu skaitļu reizinājums, dalot ar $4$, dod atlikumu $1$. Tātad prasītos $4$ skaitļus izvēlēties nevar.


# <lo-sample/> LV.TST.1990.11.1

Uz leņķa malām ņemti punkti $M$ un $N$, kas atšķiras no virsotnes (katrs uz savas leņķa malas). Konstruētas divas dažādas riņķa līnijas, katra no tām pieskaras nogrieznim $MN$ un abām leņķa malām. Caur to centriem novilktas taisnes paralēli $MN$. Pierādīt, ka četrstūrī, kura virsotnes ir šo taisņu krustpunkti ar leņķa malām, var ievilkt riņķa līniju.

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

Apzīmēsim riņķu rādiusus ar $r_1$, $r_2$ un atbilstošos centrus ar $O_1$, $O_2$. Ar $O$ apzīmējam nogriežņa $O_1O_2$ viduspunktu. Pierāda, ka attālums no punkta $O$ līdz visām četrstūra malām ir vienāds ar $\frac{1}{2}(r_1+r_2)$.


# <lo-sample/> LV.TST.1990.11.2

Atrisināt naturālos skaitļos vienādojumu $7^x-3\cdot 2^y=1$.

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

Ja $y=1$, tad iegūstam atrisinājumu $x=1$, $y=1$.

Ja $y>1$, tad pēc moduļa $4$ iegūstam
$$1=7^x-3\cdot 2^y\equiv(-1)^x \pmod{4}.$$
No šejienes seko, ka $x$ ir pāra skaitlis $x=2k$. Iegūstam
$$(7^k+1)(7^k-1)=3\cdot 2^y.$$

Tā kā $7^k+1$ ar $3$ nedalās, tad iegūstam sistēmu

$$
\begin{cases}
7^k+1=2^s\\
7^k-1=3\cdot 2^t
\end{cases}
\Rightarrow \quad 2^s-3\cdot 2^t=2.
$$

Ja $s$ un $t$ abi lielāki par $1$, tad vienādības kreisā puse dalās ar $4$, tāpēc nav vienāda ar $2$.

Neviens no skaitļiem $s$ un $t$ nav $0$, jo tad vienādības kreisā puse ir nepāra skaitlis.

Atliek aplūkot divus gadījumus.

**(A)** $s=1$, tad $7^k+1=2$; atrisinājumu nav.

**(B)** $t=1$, tad $7^k-1=6$, $k=1$, $x=2$, $y=4$.

Tātad sistēmai ir divi atrisinājumi $(1,1)$ un $(2,4)$.


# <lo-sample/> LV.TST.1990.11.3

Doti $7$ vektori. Katru $3$ vektoru summas garums vienāds ar $4$ pārējo vektoru summas garumu. Pierādīt, ka visu vektoru summa ir nulles vektors.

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

Apzīmējam vektorus ar $\vec{a}_1,\vec{a}_2,\ldots,\vec{a}_7$ un $\vec{A}_i=\vec{a}_i+\vec{a}_{i+1}+\vec{a}_{i+2}$ (numurēšana turpinās pa ciklu). Visu vektoru summu apzīmējam ar $\vec{A}$.

Pēc dotā $\left|\vec{A}_i\right|=\left|\vec{A}-\vec{A}_i\right|$, $i=1,2,\ldots,7$. Ceļot šīs vienādības skalārajā kvadrātā un saskaitot, iegūstam

$$
\sum \left|\vec{A}_i\right|^2
=
7\cdot \vec{A}^{\,2}
-
2\cdot \left(\vec{A},\sum \vec{A}_i\right)
+
\sum \left|\vec{A}_i\right|^2,
$$

$$
2\cdot \left(\vec{A},\sum \vec{A}_i\right)=7\cdot \vec{A}^{\,2}.
$$

Tā kā $\sum \vec{A}_i=3\vec{A}$, tad iegūstam

$$
6\cdot \vec{A}^{\,2}=7\cdot \vec{A}^{\,2}
\Rightarrow
\vec{A}^{\,2}=0
\Rightarrow
\vec{A}=\vec{0},
$$

kas arī bija jāpierāda.


# <lo-sample/> LV.TST.1990.11.4

Dots, ka $x^2+y^2+z^2=2$. Pierādīt, ka $x+y+z\le xyz+2$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pārveidojot, iegūstam, ka

$$
4\left(4-(x+y+z-xyz)^2\right)=(2-2yz)(2-2xz)(2-2xy)+4x^2y^2z^2.
$$

No nevienādības

$$
2-2yz=x^2+y^2+z^2-2yz=x^2+(y-z)^2\ge 0
$$

un analoģiskām $2-2xz\ge 0$, $2-2xy\ge 0$ seko, ka

$$
4-((x+y+z)-xyz)^2\ge 0
\Rightarrow
x+y+z-xyz\le 2,
$$

kas arī bija jāpierāda.


# <lo-sample/> LV.TST.1990.11.5

Telpā atzīmēti $n$ punkti, $n\ge 4$. Nekādi $4$ no tiem neatrodas vienā plaknē. Daži no tiem savienoti ar taisnes nogriežņiem. Zināms, ka ir spēkā šāda īpašība: lai kādus $4$ atzīmētos punktus mēs izvēlētos, starp tiem var atrast $3$ punktus, kas visi savā starpā savienoti ar nogriežņiem. Kāds var būt mazākais kopējais nogriežņu skaits?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka minimālais šķautņu skaits apskatāmajā grafā ir

$$
C_{n-1}^2=\frac{(n-1)(n-2)}{2}.
$$

Kā šāda grafa piemēru var ņemt grafu, kurā $n-1$ virsotne savienotas katra ar katru, bet viena ir izolēta.

Pierādīsim, ka grafā jābūt vismaz $\frac{(n-1)(n-2)}{2}$ šķautnēm.

Aplūkosim divas virsotnes $A$ un $B$, kas nav savienotas ar šķautni. Tad pārējām virsotnēm jābūt savienotām katrai ar katru. Ja $C$ un $D$ nebūtu savienotas, tad punkti $A$, $B$, $C$, $D$ veidotu konfigurāciju, kas ir pretrunā ar uzdevuma nosacījumiem.

Tagad aplūkosim patvaļīgu punktu $C$ (atšķirīgu no $A$ un $B$). Tam noteikti jābūt savienotam ar $A$ vai $B$, citādi konfigurācija $A$, $B$, $C$, $D$ ($D$ – patvaļīgs punkts) ir pretrunīga. Tātad vēl jābūt vismaz $n-2$ šķautnēm.

Kopā iegūstam $C_{n-2}^2+(n-2)=\frac{(n-1)(n-2)}{2}$ šķautnes. Prasītais pierādīts.


# <lo-sample/> LV.TST.1990.12.1

Funkcija $f(x)$ definēta pozitīviem $x$, un tās vērtības ir pozitīvi skaitļi. Zināms, ka, ja $a$, $b$ un $c$ ir trijstūra malu garumi, tad $f(a)$, $f(b)$, $f(c)$ arī ir kaut kāda trijstūra malu garumi. Pierādīt, ka eksistē tādi pozitīvi skaitļi $A$ un $B$, ka katram $x$ pastāv nevienādība

$$f(x)\le Ax+B$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka $0<x<2$. Eksistē trijstūris ar malu garumiem $1$, $1$, $x$. Tāpēc eksistē trijstūris ar malu garumiem $f(1)$, $f(1)$, $f(x)$. Tātad
$$
f(x)<2f(1).
$$
Ar līdzīgiem spriedumiem, izmantojot matemātisko indukciju, pierādām, ka naturāliem $n\ge 2$
$$
f(n)\le (n-1)f(2).
$$
Izmantojot trijstūri ar malām $x$, $[x]$, $1$ prasīto novērtējumu iegūst skaitļiem $x$, kas nav veseli.


# <lo-sample/> LV.TST.1990.12.2

Plaknē doti $n$ punkti, $n\ge 3$. Atrodam visus attālumus starp diviem no tiem. Pierādīt, ka mazākā iegūtā vērtība nav sastopama vairāk nekā $3n-6$ reizes.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim grafu, kura virsotnes ir dotie punkti, bet taisnas šķautnes novilktas starp tiem punktiem, starp kuriem attālums ir minimālais.

Šīm šķautnēm nav citu kopīgu punktu, izņemot galapunktus. Citādi atrastos nesavienoti punkti ar mazāku attālumu. Veidojas plakans grafs ar $n$ virsotnēm, $s$ šķautnēm, $a$ apgabaliem un $k$ komponentēm. Novilksim vēl $k-1$ papildšķautnes, kas savieno atšķirīgās komponentes; izveidojas viena komponente, bet jauni apgabali neveidojas. Pēc Eilera formulas plakanam grafam
$$
n-s-(k-1)+a=2,
$$
tātad $s\le n+a-2$.

Katram apgabalam ir vismaz $3$ šķautnes, un katra šķautne pieder diviem apgabaliem, tātad $3a\le 2s$; no šejienes
$$
s\le n+\frac{2}{3}s-2 \text{ un } s\le 3(n-2),
$$
ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1990.12.3

Vai eksistē tāda punktu kopa telpā, ka katra plakne satur tikai galīgu skaitu punktu (vismaz vienu) no šīs kopas?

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

Apskatām Dekarta koordinātu telpā līniju, kuras parametriskais vienādojums ir
$$
x=t,\quad y=t^3,\quad z=t^5.
$$
Plakne, kuras vienādojums ir

$$Ax+By+Cz+D=0,$$

krusto šo līniju punktos, kuru parametru $t$ var atrast no vienādojuma

$$At+Bt^3+Ct^5+D=0.$$

Tā kā vismaz viens no skaitļiem $A$, $B$, $C$ nav $0$, tad vienādojuma pakāpe ir nepāra skaitlis, kas nepārsniedz $5$. Tātad vienādojumam ir vismaz $1$ un ne vairāk kā $5$ atrisinājumi.


# <lo-sample/> LV.TST.1990.12.4

Kvadrāts sastāv no $n\times n$ rūtiņām un izkrāsots šaha galdiņa kārtībā. Ar vienu gājienu atļauts mainīt krāsu uz pretējo jebkurās $4$ rūtiņās, kuras var pārklāt ar 40.3. zīmējumā attēloto figūru. Vai, daudzkārt atkārtojot šādus gājienus, var iegūt sākotnējam krāsojumam pretēju krāsojumu $(n\ge 10)$?

![](LV.TST.1990.12.4.png){ width=100px }

40.3. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $n$ ir nepāra skaitlis, tad kvadrātam ir nepāra skaits rūtiņu. Katrā gājienā tiek izmainīts pāra skaits rūtiņu, tātad pēc jebkāda skaita gājienu būs izmainīta krāsa pāra skaitam rūtiņu, un visu kvadrātu pārkrāsot nevarēs.

Ja $n$ ir pāra skaitlis, tad to izdarīt var. Zīmējumā parādīts kā, izmantojot trīs pārkrāsošanas, var pārkrāsot tieši divas blakusrūtiņas. Sadalot kvadrātu šādos blakusrūtiņu pāros, varam pārkrāsot visu kvadrātu.

![](LV.TST.1990.12.4A.png){ width=250px }

40.10. zīm.


# <lo-sample/> LV.TST.1990.12.5

$A$ ir bezgalīga naturālu skaitļu kopa. Katrs $A$ elements ir ne vairāk kā $1990$ dažādu pirmskaitļu reizinājums. Pierādīt, ka eksistē tāds skaitlis $p$ un tāda kopas $A$ bezgalīga apakškopa $B$, ka katru divu dažādu $B$ elementu lielākais kopīgais dalītājs ir $p$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim ar matemātisko indukciju līdzīgu apgalvojumu, kur $1990$ aizstāts ar $k$. Ja $k=1$, visi $A$ skaitļi ir pirmskaitļi; tātad var ņemt $B=A$ un $p=1$.

Pieņemsim, ka apgalvojums pareizs visiem $k<n$, un pierādīsim, ka tas izpildās, ja $k=n$.

Aplūkosim divus gadījumus.

**(A)** Eksistē tāds naturāls skaitlis $a$, ka $a>1$ un $a$ ir bezgalīgi daudzu kopas $A$ elementu dalītājs; apzīmēsim šo elementu veidoto $A$ apakškopu ar $A_1$. Izveidojam kopu

$$\overline{A}=\left\{\frac{x}{a}\ \middle|\ x\in A_1\right\}.$$

Tad $\overline{A}$ ir bezgalīga, un katrs $\overline{A}$ elements ir ne vairāk kā $n-1$ pirmskaitļu reizinājums (jo $a$ satur vismaz vienu pirmskaitli kā reizinātāju). No $\overline{A}$ izvēlamies apakškopu $\overline{B}$ un skaitli $\overline{p}$, kam izpildās uzdevuma nosacījumi; tad kopa $B=\{x\cdot a\mid x\in \overline{B}\}$ un $p=\overline{p}\cdot a$ der par meklējamiem.

**(B)** Katram naturālam $a$ eksistē tikai galīgs daudzums tādu $A$ elementu, kas dalās ar $a$. Ņemam patvaļīgu $a_1\in A$. Ir tikai galīgs skaits $A$ elementu, kas dalās ar kādu no $a_1$ pirmreizinātājiem. Atrodam tādu $a_2$, kas ne ar vienu no tiem nedalās. Pēc tam atrodam tādu $a_3$, kas nedalās ne ar vienu no $a_1$ un $a_2$ pirmreizinātājiem, utt. Iegūstam bezgalīgu kopas $A$ elementu virkni $a_1,a_2,a_3,\ldots$. Šīs virknes elementi veido kopu $B$, kurā jebkuru divu elementu lielākais kopīgais dalītājs ir $1$. Apgalvojums pierādīts.
