# <lo-sample/> LV.TST.1989.8_9.1

Pusplakne sadalīta kvadrātiņos kā rūtiņu lapa. Katrā rūtiņā ierakstīts naturāls skaitlis, kas nepārsniedz $5$; turklāt katrā kvadrātā ar izmēriem $5 \times 5$ rūtiņas ierakstīto skaitļu summa nepārsniedz $88$. Vienā no $15.$ horizontāles rūtiņām atrodas Kvidaks. Viņam ir $58$ rieksti. Ar vienu gājienu Kvidaks var pāriet no rūtiņas, kurā viņš atrodas, uz rūtiņu, kurai ar to ir kopīga mala; vienlaikus Kvidaks atdod Karlsonam tik daudz riekstu, cik liels ir tikko atstātajā rūtiņā ierakstītais skaitlis. Rieksti jādod arī, izejot no pusplaknes. Vai Kvidaks noteikti varēs iziet no pusplaknes? (Horizontāles numurē, sākot no pusplaknes malas.)

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkosim $5$ no iespējamajiem ceļiem ārā no pusplaknes (skat. 39.9. zīm.)

![](LV.TST.1989.8_9.1A.png){ width=350px }

39.9. zīm.

Šie ceļi kopā pusplaknē aizpilda taisnstūri ar izmēriem $5 \cdot 15$. Tajos ierakstīto skaitļu summa nepārsniedz $3 \cdot 88 = 264$. Summējot skaitļu summu visos no pieciem ceļiem vēl papildus varam pieskaitīt četrkāršotu izejas rūtiņas cenu ($20$ rieksti) un blakusrūtiņu cenu ($10$ rieksti, šeit iet divi ceļi). Kopā tas sastāda $294$ riekstus. Tā kā $59 \cdot 5 = 295 > 294$, tad vismaz viena ceļa izmaksas ir mazākas par $59$ riekstiem.


# <lo-sample/> LV.TST.1989.8_9.2

Vai 39.2. zīmējumā attēlotajos aplīšos var ierakstīt skaitļus no $1$ līdz $21$ (katrā aplītī – citu skaitli) tā, lai jebkuru divu vienā horizontālē esošu blakus aplīšos ierakstītu skaitļu starpības modulis būtu ierakstīts aplītī, kas atrodas tieši zem šiem abiem skaitļiem?

![](LV.TST.1989.8_9.2.png){ width=200px }

39.2. zīm.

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

Atzīmēsim, ka skaitļu $a+b$ un $|a-b|$ paritātes sakrīt. Tātad aplūkojot tabulu pēc moduļa $2$, iegūstam šādu tabulu:

| $a$ | $b$ | $c$ | $d$ | $e$ | $f$ |
|---|---|---|---|---|---|
| $a+b$ | $b+c$ | $c+d$ | $d+e$ | $e+f$ |  |
| $a+2b+c$ | $b+2c+d$ | $c+2d+e$ | $d+2e+f$ |  |  |
| $a+3b+3c+d$ | $b+3c+3d+e$ | $c+3d+3e+f$ |  |  |  |
| $a+4b+6c+4d+e$ | $b+4c+6d+4e+f$ |  |  |  |  |
| $a+5b+10c+10d+5e+f$ |  |  |  |  |  |

Visu tabulā ierakstīto skaitļu summa ir $6(a+f)+20(b+e)+34(c+d)$, tātad pāra skaitlis. Bet $1+2+3+\cdots+21=21 \cdot 11$ ir nepāra skaitlis. Iegūta pretruna, tātad skaitļus aplīšos prasītajā veidā ierakstīt nevar.


# <lo-sample/> LV.TST.1989.8_9.3

Vai eksistē trijstūris, kuru var sagriezt tieši $1989$ vienādos trijstūros?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkosim taisnleņķa trijstūri $ABC$ ar katetēm $AC=30$ un $BC=33$. Novilksim tā augstumu $CH$. Tas sadala trijstūri $ABC$ divos līdzīgos trijstūros. Trijstūra $ACH$ malas sadalīsim $30$ vienādās daļās un caur šiem punktiem novilksim taisnes paralēlas trijstūra malām. Tas sadalīsies $30^2$ trijstūros, kas līdzīgi sākotnējam un hipotenūzas garums ir $1$. Trijstūra $BCH$ malas sadalīsim $33$ vienādās daļās un caur šiem punktiem novilksim taisnes paralēlas trijstūra malām. Tas sadalīsies $33^2$ trijstūros, kas līdzīgi sākotnējam un hipotenūzas garums ir $1$. Tā kā $30^2+33^2=1989$, tad prasītais sadalījums ir atrasts. Zīmējumā parādīts analoģisks sadalījums trijstūrim ar malām $4$ un $5$.

![](LV.TST.1989.8_9.3A.png){ width=250px }

39.10. zīm.


# <lo-sample/> LV.TST.1989.8_9.4

Dots, ka $x_1+x_2+\cdots+x_n=n$; $x_i\ge 0$.

Pierādīt nevienādību
$$
\frac{x_1}{1+x_1^2}+\frac{x_2}{1+x_2^2}+\cdots+\frac{x_n}{1+x_n^2}\le \frac{1}{1+x_1}+\frac{1}{1+x_2}+\cdots+\frac{1}{1+x_n}.
$$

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

Vispirms pierāda, ka pozitīviem skaitļiem $a$ izpildās nevienādība

$$
\frac{a-1}{(1+a^2)(1+a)}\leq \frac{a-1}{4}.
$$

Sākotnējā nevienādībā, pārnesot nevienādības labās puses izteiksmi uz kreiso pusi, iegūstam

$$
\left(\frac{x_1}{1+x_1^2}-\frac{1}{1+x_1}\right)+\left(\frac{x_2}{1+x_2^2}-\frac{1}{1+x_2}\right)+\cdots+\left(\frac{x_n}{1+x_n^2}-\frac{1}{1+x_n}\right)=
$$

$$
\frac{x_1-1}{(1+x_1^2)(1+x_1)}+\frac{x_2-1}{(1+x_2^2)(1+x_2)}+\cdots+\frac{x_n-1}{(1+x_n^2)(1+x_n)}\leq
$$

$$
\frac{x_1-1}{4}+\frac{x_2-1}{4}+\cdots+\frac{x_n-1}{4}=\frac{(x_1+x_2+\cdots+x_n)-n}{4}=0.
$$

Ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1989.8_9.5

Uz trijstūra $\triangle ABC$ malām $AB$, $BC$ un $CA$ ņemti atbilstoši iekšējie punkti $M$, $N$ un $K$. Trijstūros $\triangle AMK$, $\triangle MBN$, $\triangle KNC$ ievilkto riņķu rādiusi ir $r_1$, trijstūrī $\triangle MNK$ ievilktā riņķa rādiuss ir $r_2$, trijstūrī $\triangle ABC$ ievilktā riņķa rādiuss ir $r$. Pierādīt, ka $r_1+r_2=r$.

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

Apzīmēsim trijstūros $AMK$, $MBN$ un $KNC$ ievilkto riņķa līniju centrus atbilstoši ar $U$, $V$ un $T$ (skat. 39.11. zīm.).

![](LV.TST.1989.8_9.5A.png){ width=300px }

39.11. zīm.

Tā kā šajos trijstūros ievilkto riņķu rādiusi ir vienādi ar $r_1$, tad trijstūra $\triangle UVT$ malas ir paralēlas trijstūra $\triangle ABC$ malām un atrodas attālumā $r_1$ no tām. Tā kā $U$, $V$ un $T$ atrodas uz leņķu $\angle BAC$, $\angle ABC$ un $\angle BCA$ bisektrisēm, tad trijstūriem $\triangle ABC$ un $\triangle UVT$ ir viens un tas pats bisektrišu krustpunkts – ievilktās riņķa līnijas centrs. Apzīmēsim trijstūrī $\triangle UVT$ ievilktā riņķa rādiusu ar $r_3$. Tad no iepriekšminētā seko, ka $r = r_1 + r_3$. Lai pierādītu uzdevumā prasīto, pietiek pierādīt, ka $r_3 = r_2$. To pierāda, pierādot, ka trijstūriem $\triangle UVT$ un $\triangle MNK$ ir gan vienādi laukumi, gan vienādi perimetri; tad ievilkto riņķu rādiusu vienādība sekos no formulas $r=\frac{S}{p}$.


# <lo-sample/> LV.TST.1989.10.1

Plauktā atrodas kopotie raksti $20$ sējumos. Bibliotekārs vēlas tos sakārtot tā, lai sējumi būtu salikti numuru pieaugšanas kārtībā no kreisās uz labo pusi. Ar vienu gājienu bibliotekārs var mainīt vietām vienu sējumu, kas neatrodas savā vietā, ar to sējumu, kas aizņem viņa vietu. Pierādīt, ka gājienu skaits, kas nepieciešams grāmatu pilnīgai sakārtošanai, atkarīgs tikai no to sākotnējā novietojuma, nevis no bibliotekāra izvēlētās kārtošanas gaitas.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatām patvaļīgu sējumu ar numuru $a_1$, kas neatrodas savā vietā. Pieņemsim, ka tas atrodas $a_2$-ā sējuma vietā, $a_2$-ais sējums atrodas $a_3$-ā sējuma vietā, $\ldots$, $a_{n-1}$-ais sējums atrodas $a_n$-ā sējuma vietā, $a_n$-ais sējums atrodas $a_1$-ā sējuma vietā. Teiksim, ka $a_1,a_2,\ldots,a_n$ veido ciklu ar garumu $n$.

Skaidrs, ka bibliotekārs katrā gājienā maina vietām divus sējumus, kas pieder vienam ciklam un atrodas tajā blakus. Varam pieņemt, ka tiek mainīti sējumi $a_1$ un $a_n$. Tad $a_1$-ais sējums nonāk savā vietā, bet cikls $a_1 \to a_2 \to \cdots \to a_n \to a_1$ pārveidojas par ciklu $a_2 \to a_3 \to \cdots \to a_n \to a_2$. Tātad vienā gājienā viena cikla garums samazinās par $1$. Pieņemsim, ka sākumā ir $t$ cikli ar garumiem $k_1,k_2,\ldots,k_t$. Tad bibliotekāram ir jāizdara $(k_1-1)+(k_2-1)+\cdots+(k_t-1)$ gājieni, lai sakārtotu grāmatas. Šis lielums ir atkarīgs tikai no grāmatu sākotnējā sakārtojuma.


# <lo-sample/> LV.TST.1989.10.2

Dots, ka $a$, $b$ un $c$ ir naturāli skaitļi, kuru (visu triju) lielākais kopīgais dalītājs ir $1$. Dots arī, ka
$$
\frac{1}{a}+\frac{1}{b}=\frac{1}{c}.
$$
Pierādīt, ka $a+b$ ir naturāla skaitļa kvadrāts.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pārveidosim doto vienādību formā

$$c(a+b)=ab$$

Apzīmēsim $(a,b)=d$; tad $a=\alpha \cdot d$ un $b=\beta \cdot d$. Tā kā $a$, $b$ un $c$ lielākais kopīgais dalītājs ir $1$, tad $(d,c)=1$. Arī $(\alpha,\beta)=1$. Iegūstam vienādību

$$c\cdot d\cdot(\alpha+\beta)=\alpha\cdot\beta\cdot d^2 \Longleftrightarrow c\cdot(\alpha+\beta)=\alpha\cdot\beta\cdot d.$$

Tā kā $(d,c)=1$ un $(\alpha+\beta,\alpha\cdot\beta)=1$, tad $\alpha+\beta=d$ un $c=\alpha\cdot\beta$. No šejienes iegūstam $a+b=(\alpha+\beta)\cdot d=d^2$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1989.10.3

Reālu skaitļu virkni definē šādi: $x_1$ un $x_2$ izvēlas patvaļīgi, un
$$
x_{n+2}=\frac{x_nx_{n+1}}{3x_n-2x_{n+1}},\ n=1,2,3,\ldots .
$$
Atrast visas iespējas, kā var izvēlēties $x_1$ un $x_2$, lai bezgalīgi daudzi virknes $(x_n)$ locekļi būtu naturāli skaitļi.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ar matemātisko indukciju pierādām, ka

$$x_{n+1}=\frac{x_1\cdot x_2}{(2^n-2)\cdot(x_1-x_2)+x_1}.$$

Skaitītājs ir konstants lielums. Ja $x_1\ne x_2$, tad saucējs pēc moduļa tiecas uz bezgalību, ja $n\to\infty$. Tāpēc bezgalīgi daudzi virknes $(x_n)$ locekļi nevar būt naturāli skaitļi. Tātad jābūt $x_1=x_2$. Tādā gadījumā visi virknes locekļi ir vienādi. Tāpēc bezgalīgi daudzi virknes $(x_n)$ locekļi ir naturāli skaitļi tad un tikai tad, ja $x_1=x_2\in N$.


# <lo-sample/> LV.TST.1989.10.4

Uz trijstūra $ABC$ malām $AB$, $BC$ un $CA$ ņemti attiecīgi iekšējie punkti $M$, $N$ un $K$. Ar $U$, $V$ un $T$ apzīmēsim attiecīgi trijstūru $AMK$, $BMN$ un $KNC$ mediānu krustpunktus; figūras $F$ laukumu apzīmēsim ar simbolu $[F]$. Pierādīt, ka
$$
[UVT]=\frac{2[ABC]+[MNK]}{9}.
$$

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

Apgalvojumu pierāda, izmantojot vektoru pseidoskalārā reizinājuma jēdzienu.


# <lo-sample/> LV.TST.1989.10.5

Parkā ir $m\cdot n$ taciņas un daži klajumi. Katra taciņa savieno divus klajumus un neiet caur citiem klajumiem; ārpus klajumiem taciņas nekrustojas un nesaskaras. Dots, ka taciņas var nokrāsot $m$ krāsās (katru taciņu vienā krāsā) tā, lai katram klajumam cauri ietu tikai dažādu krāsu taciņas. Pierādiet, ka to var panākt, katrā krāsā nokrāsojot tieši $n$ taciņas.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim patvaļīgu krāsojumu $m$ krāsās, pie kura katrā pļaviņā satiekas tikai dažādu krāsu taciņas. Pieņemsim, ka $i$-jā krāsā nokrāsotas $S_i$ taciņas. Apskatīsim summu $S=|S_1-n|+|S_2-n|+\cdots+|S_m-n|$. Sauksim to par globālo novirzi.

Aplūkosim krāsojumu, kuram globālā novirze ir vismazākā. Pieņemsim, ka tā nav $0$. Ja mēs parādīsim, ka var atrast jaunu krāsojumu ar mazāku globālo novirzi, būs iegūta pretruna; tātad minimālā globālā novirze ir $0$, bet tas nozīmē, ka atbilstošajā krāsojumā katra krāsa izmantota tieši $n$ reizes.

Tātad pieņemsim, ka dots krāsojums, kuram globālā novirze nav $0$. Tad eksistē tādi $i$ un $j$, ka $S_i<n$ un $S_j>n$, jo $S_1+S_2+\cdots+S_m=m\cdot n$. Katrā pļaviņā ieiet ne vairāk kā viena $i$-tās krāsas taciņa un ne vairāk kā viena $j$-tās krāsas taciņa. Tātad visas $i$-tās un $j$-tās krāsas taciņas sadalās noslēgtās vai nenoslēgtās virknēs, kurām krāsas mainās pamīšus. Tā kā $S_i<n<S_j$, tad jābūt tādai virknei, kurā $j$-tās krāsas taciņu ir par $1$ vairāk nekā $i$-tās krāsas taciņu. Ja šajā virknē $i$-to un $j$-to krāsu mainīsim vietām, iegūsim jaunu pieļaujamu krāsojumu, kurā $S_i$ ir palielinājies par $1$, bet $S_j$ samazinājies par $1$; tātad globālā novirze samazinājusies.


# <lo-sample/> LV.TST.1989.11.1

Doti divi vienādi regulāri $100$-stūri. Katram no tiem virsotnes kaut kādā veidā sanumurētas ar naturāliem skaitļiem no $1$ līdz $100$. Pierādīt, ka šos $100$-stūrus var uzlikt vienu uz otra tā, lai tie sakristu, bet lai nevienā vietā nesakristu virsotnes ar vienādiem numuriem.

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

Apskatīsim visus $100$ veidus, kā pirmo simtstūri var uzlikt uz otrā. Katra virsotne tikai vienā no šiem veidiem sakrīt ar virsotni, kurai ir tāds pats numurs. Tātad pa visiem $100$ veidiem kopā ir tieši $100$ numuru sakrišanas. Ja kādā no uzlikšanām realizējas vairāk nekā viena sakrišana, tad kādā citā uzlikšanā nerealizējas neviena.

Pieņemsim pretējo, ka katrā salikšanā realizējas tikai viena sakrišana. Sanumurēsim visas pirmā simtstūra virsotnes pa apli ar skaitļiem no $1$ līdz $100$. Otrā simtstūra virsotnes ir skaitļi $a_1,a_2,\ldots,a_{100}$. Tā kā, pagriežot otru simtstūri jebkurā pozīcijā, viena no otrā simtstūra virsotnēm atbilst pirmā simtstūra virsotnēm, tad starpības $(a_i-i)$ pieņem visas vērtības no $0$ līdz $99$. Tātad
$$
0+1+2+\cdots+99 \equiv (a_1-1)+(a_2-2)+\cdots+(a_{100}-100) \equiv
$$
$$
(a_1+a_2+\cdots+a_{100})-(1+2+\cdots+100)=0 \pmod{100}.
$$

Bet $0+1+2+\cdots+99=49500$ nav kongruents ar $0$ pēc moduļa $100$.


# <lo-sample/> LV.TST.1989.11.2

Vai kubā, kura šķautnes garums ir $1$, var ievietot trīs trijstūra piramīdas, katrai no kurām visu šķautņu garumi ir $1$? Piramīdām nedrīkst būt kopīgu iekšējo punktu.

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

To var izdarīt. Pirmās piramīdas viena šķautne sakrīt ar $AA_1$, otrās piramīdas viena šķautne sakrīt ar $B_1C_1$, trešās piramīdas viena šķautne sakrīt ar $CD$. Visu piramīdu pretējās šķautnes iet caur kuba centru.


# <lo-sample/> LV.TST.1989.11.3

Dots, ka $a$, $b$ un $c$ ir veseli skaitļi, kas atšķiras no nulles. Zināms, ka vienādojumam $ax^2+by^2+cz^2=1$ nav atrisinājumu racionālos skaitļos $(x,y,z)$. Pierādīt, ka vienīgais vienādojuma $ax^2+by^2+cz^2=0$ atrisinājums veselos skaitļos ir $x=y=z=0$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim pretējo, ka vienādojumam
$$
(1)\quad ax^2+by^2+cz^2=0
$$
eksistē atrisinājums veselos skaitļos $(x_0,y_0,z_0)$ un $z_0\ne 0$. Meklēsim tādu $t$, lai skaitļi $x_0t$, $y_0t$, $z_0(1+t)$ būtu vienādojuma
$$
(2)\quad ax^2+by^2+cz^2=1
$$
atrisinājums. Iegūstam
$$
(3)\quad (ax_0^2+by_0^2+cz_0^2)t^2+cz_0^2(1+2t)=1.
$$
Tā kā $(ax_0^2+by_0^2+cz_0^2)=0$, tad $cz_0^2(1+2t)=1$; no kurienes
$$
t=\frac{1-cz_0^2}{2cz_0^2}.
$$

Esam ieguvuši vienādojuma $(2)$ atrisinājumu racionālos skaitļos. Tā ir pretruna, tātad mūsu pieņēmums ir nepareizs.


# <lo-sample/> LV.TST.1989.11.4

Dots, ka $P(x)$ ir $n$-tās pakāpes polinoms. Zināms, ka $P(x)=2^x$, ja $x=1,2,3,\ldots,n+1$. Aprēķināt $P(n+2)$.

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

Aplūkosim polinomu
$$
Q(x)=2(C_{x-1}^0+C_{x-1}^1+C_{x-1}^2+\cdots+C_{x-1}^n),
$$
kur
$$
C_x^k=\frac{x(x-1)(x-2)\cdots(x-k+1)}{1\cdot 2\cdot 3\cdots k};\quad C_x^0=1.
$$
Skaidrs, ka $Q(x)$ ir $n$-tās pakāpes polinoms. Aprēķināsim $Q(i)$, $i\in\{1,2,\ldots,n+1\}$. Tā kā $C_m^n=0$, ja $n>m$, tad
$$
Q(i)=2(C_{i-1}^0+C_{i-1}^1+\cdots+C_{i-1}^{i-1})=2\cdot 2^{i-1}=2^i=P(i).
$$
Redzam, ka divi $n$-tās pakāpes polinomi pieņem vienādas vērtības $n+1$ punktā. Tātad tie ir vienādi (lai to pierādītu, aplūkojiet polinomu starpību!). Tāpēc
$$
P(n+2)=Q(n+2)=2(C_{n+1}^0+C_{n+1}^1+\cdots+C_{n+1}^n)=
$$
$$
2(C_{n+1}^0+C_{n+1}^1+\cdots+C_{n+1}^n+C_{n+1}^{n+1})-2=2^{n+2}-2.
$$


# <lo-sample/> LV.TST.1989.11.5

Plaknē dota līnija ar garumu $l$. Pierādīt, ka to var pārklāt ar rombu, kura diagonāļu garumi ir $l$ un $\frac{l}{\sqrt{3}}$.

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

Izveidojam no trim stariem $BA$, $BD$ un $BC$ kustīgu “trijkāji” ar leņķiem $\angle ABD=\angle DBC=60^{\circ}$ un pārvietojam to tā, lai līnijas viduspunkts atrastos uz stara $BD$, visa līnija atrastos leņķa $ABC$ iekšpusē, bet leņķa malas pieskartos līnijai (skat. 39.12. zīm.).

![](LV.TST.1989.11.5A.png){ width=300px }

39.12. zīm.

Konstruējam dotā izmēra rombu, kura malas atrodas uz stariem $BA$ un $BC$. Var pierādīt, ka visa līnija atrodas romba iekšpusē.
