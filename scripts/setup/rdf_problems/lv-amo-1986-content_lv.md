# <lo-sample/> LV.AMO.1986.4.1

Cipari no $9$ līdz $1$ uzrakstīti rindā: $987654321$. Ievietojot starp dažiem no tiem aritmētisko darbību zīmes un iekavas, var iegūt rezultātā dažādus skaitļus. Piemēram, $(987-65)\cdot(4-3):2+1=462$.

Kā iegūt skaitļus

**(A)** $20$;

**(B)** $100$;

**(C)** $1986$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $98-76-5+4-3+2:1=20$;

**(B)** $(98-76)\cdot5-4-3-2-1=100$;

**(C)** $(987+6)\cdot(5-4+3-2\cdot1)=1986$.


# <lo-sample/> LV.AMO.1986.4.2

Naturāls skaitlis $n$ satur tikai ciparus $0$, $1$ un $2$, turklāt vieninieku tā pierakstā ir par $1$ vairāk nekā divnieku. Pierādīt, ka $n+1986$ nedalās ar $3$.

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

Tā kā $1986$ dalās ar $3$, tad jāpierāda, ka $n$ nedalās ar $3$. Skaitļa $n$ ciparu summa $2k+(k+1)=3k+1$ nedalās ar $3$, tātad arī skaitlis $n$ nedalās ar $3$.


# <lo-sample/> LV.AMO.1986.4.3

Plaknē novilktas $4$ dažādas taisnes. Cik dažādu krustpunktu tām var būt? Atrast visas iespējas un pierādīt, ka citu bez atrastajām nav.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Iespējami $0$, $1$, $3$, $4$, $5$, $6$ krustpunkti.


# <lo-sample/> LV.AMO.1986.4.4

Kvadrāts sastāv no $6\times 6$ rūtiņām. Vai var nokrāsot tajā dažas rūtiņas tā, lai katrā horizontālē, katrā vertikālē un katrā diagonālē būtu nokrāsots pāra skaits rūtiņu? (Par diagonālēm sauc ne tikai abas lielās diagonāles, kas katra sastāv no $6$ rūtiņām, bet arī tām "paralēlās" rūtiņu virknes, kas sastāv no $5$, $4$, $3$, $2$ vai $1$ rūtiņas (stūra rūtiņas); tātad šajā uzdevumā minētajai tabulai ir $22$ diagonāles.)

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

Jā, var. Piemēram, tā, kā parādīts $13.1.$ zīmējumā.

![](LV.AMO.1986.4.4A.png){ width=100px }


# <lo-sample/> LV.AMO.1986.4.5

Dots ar ūdeni piepildīts trauks, kura tilpums ir $21$ litrs. Doti arī tukši $6$ litru un $12$ litru trauki. Uz traukiem nav nekādu iedaļu. Vai izmantojot tikai šos traukus, var vienā no tiem atdalīt

**(A)** $3$ litrus;

**(B)** $5$ litrus?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Izmantojot $6$ l trauku, no $21$ litra trīs reizes atlejam $6$ litrus, iegūstot atlikumā $3$ l ūdens.

**(B)** Nevar iegūt $5$ l, jo ūdens daudzums litros visos traukos dalās ar $3$; tāpēc katrā traukā vienmēr ielietā ūdens daudzums litros dalīsies ar $3$, bet $5$ nedalās ar $3$.


# <lo-sample/> LV.AMO.1986.5.1

Septiņdesmitvietīgā autobusā brauc ekskursanti. Trešā daļa no tiem prot angļu valodu, ceturtā daļa - vācu valodu, piektā daļa - franču valodu. Cik vietas autobusā ir neaizņemtas?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pasažieru skaits dalās ar $3$, $4$ un $5$, tātad dalās ar $60$. Redzam, ka pasažieru ir $60$, un ir $10$ brīvas vietas.


# <lo-sample/> LV.AMO.1986.5.2

Pa apli izrakstīti $1986$ skaitļi. Katru skaitli pareizināja ar tam sekojošu skaitli pulksteņa rādītāju kustības virzienā. Vai var gadīties, ka no iegūtajiem reizinājumiem

**(A)** tieši $993$ ir pozitīvi un $993$ negatīvi;

**(B)** tieši $1000$ pozitīvi un $986$ negatīvi?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ejot pa riņķi, skaitīsim cik reizes mainās skaitļa zīme. Tā mainās, ja reizinājums ir negatīvs. Apejot riņķi, pirmā skaitļa zīme nemainījās, tāpēc zīmju maiņu skaits ir pāra skaitlis. Tas nozīmē, ka negatīvo reizinājumu skaits nevar būt $993$. Tas var būt $986$; piemēram, uzrakstot pa riņķi skaitļus $+1$, $-1$, $+1$, $-1$, $\ldots$, $+1$ (kopā $987$ skaitļi) un pārējos $+1$.


# <lo-sample/> LV.AMO.1986.5.3

Kubs sastādīts no $10 \times 10 \times 10$ maziem kubiņiem. Cik taisnu leņķu uz kuba virsmas veido mazo kubiņu šķautnes?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Taisni leņķi veidojas katrā skaldnes iekšējā punktā $4 \times 81 \times 6$ (katrā punktā $4$ leņķi, skaldnes ir $6$, katrā skaldnē $81$ punkts); uz katras šķautnes $4 \times 9 \times 12$; virsotnēs $3 \times 8$. Kopā $4 \times 81 \times 6 + 4 \times 9 \times 12 + 3 \times 8 = 2390$.


# <lo-sample/> LV.AMO.1986.5.4

Kvadrāts sastāv no $9 \times 9$ rūtiņām. Vai var katrā rūtiņā ierakstīt pa skaitlim tā, lai visu ierakstīto skaitļu summa būtu pozitīva, bet katrā $2 \times 2$ rūtiņu lielajā kvadrātā ierakstīto skaitļu summa - negatīva?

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

Jā, var. Sadalīsim kvadrāta rūtiņas $41$ melnā rūtiņā un $40$ baltās rūtiņās, kā uz šaha galdiņa. Ierakstīsim skaitli $a$ melnajās rūtiņās un skaitli $b$ baltajās rūtiņās. Ir jāizpildās nevienādībām $41a+40b>0$ un $2a+2b<0$. Var izvēlēties, piemēram, skaitļus $a=41$, $b=-42$.


# <lo-sample/> LV.AMO.1986.5.5

$7 \times 7$ rūtiņas lielā kvadrātā nokrāsot $20$ rūtiņas tā, lai neviena figūra, kas parādīta $26.$ zīmējumā, nesastāvētu tikai no nenokrāsotām rūtiņām, neatkarīgi no tā, kādā stāvoklī tā ir novietota kvadrāta iekšpusē.

![](LV.AMO.1986.5.5.png){ width=150px }

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt šādi (skat. $13.2.$ zīm.).

![](LV.AMO.1986.5.5A.png){ width=100px }


# <lo-sample/> LV.AMO.1986.6.1

Atrisināt vienādojumu $\frac{x+1}{x+2}=\frac{2x+1}{2x+2}$.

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

$x=0$.


# <lo-sample/> LV.AMO.1986.6.2

Vai taisnstūri ar izmēriem

**(A)** $50 \times 51$;

**(B)** $20 \times 20$;

**(C)** $10 \times 10$ rūtiņas var sagriezt tādās figūrās, kāda attēlota 27.zīmējumā?

![](LV.AMO.1986.6.2.png){ width=50px }

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nevar, jo rūtiņu skaits nedalās ar $4$.

**(B)** Var, sadalot kvadrātu $20 \times 20$ kvadrātos ar izmēriem $4 \times 4$. Katru kvadrātu $4 \times 4$ var sadalīt šādās figūrās.

**(C)** Nevar. Iekrāsosim kvadrātu $10 \times 10$ divās krāsās kā šaha galdiņu. Tad dotās figūras var iedalīt divās grupās: $n$ figūras, kas nosedz $3$ baltos lauciņus un $m$ figūras, kas nosedz $3$ melnos lauciņus. Iegūstam vienādības

$$\begin{cases}3n+m=50\\ n+3m=50\end{cases}$$

No šejienes seko, ka $n=m=12,5$, bet tā nevar būt, jo $n$ un $m$ ir veseli skaitļi.


# <lo-sample/> LV.AMO.1986.6.3

Jānis grib uzrakstīt četrus skaitļus uz zilām kartītēm un četrus - uz sarkanām tā, lai izpildītos šāda īpašība: aprēķinot visos iespējamos veidos divu skaitļu summu, no kuriem viens ir uz zilās, bet otrs - uz sarkanās kartītes, jāiegūst $16$ pēc kārtas ņemti veseli pozitīvi skaitļi. Vai Jānis to var izdarīt?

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

Jā, var. Uz zilajām kartiņām jāuzraksta skaitļi $0,\ 4,\ 8,\ 12$, bet uz sarkanajām skaitļi $1,\ 2,\ 3,\ 4$.


# <lo-sample/> LV.AMO.1986.6.4

Plaknē jāatzīmē $n$ zili punkti tā, lai attālumā $1$ cm no zilā punkta atrastos tieši $3$ citi zili punkti. Kāds ir mazākais $n$, kad to var izdarīt?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Mazākais $n$ ir $6$ (skat. 13.3. zīm.).

![](LV.AMO.1986.6.4A.png){ width=70px }


# <lo-sample/> LV.AMO.1986.6.5

Vai taisnstūrī, kas sastāv no $3 \times 6$ kvadrātiskām rūtiņām, var daļu rūtiņu nokrāsot melnas un atlikušās baltas tā, lai nekādu četru vienā krāsā nokrāsotu rūtiņu centri neatrastos tāda taisnstūra virsotnēs, kura malas paralēlas dotā taisnstūra malām?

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

Jā, var (skat. 13.4. zīm.).

![](LV.AMO.1986.6.5A.png){ width=100px }


# <lo-sample/> LV.AMO.1986.7.1

Atrisināt nevienādību $x(x+1)(x+2)>0$.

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

$x \in (-2,-1) \cup (0,\infty)$.


# <lo-sample/> LV.AMO.1986.7.2

Izliektā sešstūrī $ABCDEF$ diagonāles $AD$, $BE$ un $CF$ krustojas vienā punktā $O$, bet sešstūra pretējās malas ir pa pāriem paralēlas. Pierādīt, ka $O$ ir sešstūra simetrijas centrs.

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

No dotā seko, ka šādi trijstūru pāri ir līdzīgi: $AOB$ un $DOE$, $BOC$ un $EOF$, $COD$ un $FOA$. no šejienes seko vienādības

$$\frac{AO}{DO}=\frac{FO}{CO}=\frac{EO}{BO}=\frac{DO}{AO}.$$

Tātad $AO=DO$, un punkti $A$ un $D$ ir simetriski pret $O$. Līdzīgi pierāda, ka simetriski ir punkti $B$ un $E$, $C$ un $F$.


# <lo-sample/> LV.AMO.1986.7.3

Vai visu naturālo skaitļu $1$ līdz $50$ reizinājums dalās ar $2^{50}$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, nedalās, jo $\operatorname{ord}_2 50! = \left[\frac{50}{2}\right] + \left[\frac{50}{2^2}\right] + \left[\frac{50}{2^3}\right] + \left[\frac{50}{2^4}\right] + \left[\frac{50}{2^5}\right] + \ldots = 47 < 50$.


# <lo-sample/> LV.AMO.1986.7.4

Doti $5$ skaitļi, kuru summa ir $0$. Pierādīt, ka tos var apzīmēt ar burtiem $a$, $b$, $c$, $d$ un $e$ tā, lai vienlaikus būtu spēkā nevienādības $a \geq 0$, $a+b \geq 0$, $a+b+c \geq 0$, $a+b+c+d \geq 0$.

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

Sakārtosim dotos skaitļus augošā secībā $a \geq b \geq c \geq d \geq e$. Tad visas prasītās nevienādības izpildās. Pierādīsim vienu no tām, piemēram, $a+b+c \geq 0$. Ja šī nevienādība neizpildītos, tad $c<0$; līdz ar to $d<0$ un $e<0$. Bet tādā gadījumā $a+b+c+d+e<0$, kas ir pretrunā ar doto.


# <lo-sample/> LV.AMO.1986.7.5

Vai kvadrātisku režģi, kas attēlots 28. zīmējumā, var uzzīmēt, novelkot

**(A)** $5$ lauztas līnijas, katru ar garumu $8$;

**(B)** $8$ lauztas līnijas, katru ar garumu $5$?

Katras rūtiņas malas garums ir $1$.

![](LV.AMO.1986.7.5.png){ width=70px }

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Režģī ir $12$ virsotnes, no kurām iziet tieši $3$ nogriežņi. Katrā šādā virsotnē ir jābūt līnijas galapunktam; tātad to skaits ir vismaz $6$, un ar $5$ līnijām nepietiek. Ar $8$ līnijām režģi uzzīmēt var. Parādiet kā !


# <lo-sample/> LV.AMO.1986.8.1

Aritmētiskā progresijā $a_1, a_2, a_3, a_4,\ldots$ dots, ka $a_{100}+a_{200}=1986$. Aprēķināt $a_{50}+a_{250}$. Vai var aprēķināt $a_{100}+a_{300}$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim aritmētiskās progresijas diferenci ar $d$. Tad

$$a_{50}+a_{250}=(a_{100}-50d)+(a_{200}+50d)=a_{100}+a_{200}=1986.$$

Izteiksme $a_{100}+a_{300}=(a_{100}+a_{200})+100d=1986+100d$ var pieņemt patvaļīgu vērtību.


# <lo-sample/> LV.AMO.1986.8.2

Regulāra astoņstūra $ABCDEFGH$ malas garums ir $1$. Apskatām tos trijstūrus, kuros diagonāles $BH$, $BG$, $BF$, $BE$, $BD$ sadala trijstūri $ABC$. Pierādīt, ka katrā no šiem trijstūrīšiem vienas malas garums ir vienāds ar abu pārējo malu garumu reizinājumu.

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

Aplūkosim vienu no šiem trijstūriem $BKL$ (skat. 13.5. zīm.).

![](LV.AMO.1986.8.2A.png){ width=150px }

Trijstūri $BKL$ un $ABL$ ir līdzīgi (pierādiet to !). Tātad $\frac{BL}{KL}=\frac{AB}{BK}=\frac{1}{BK}$, un $BL \cdot BK=KL$. Līdzīgi pierāda pārējās vienādības.


# <lo-sample/> LV.AMO.1986.8.3

Trijstūra laukums un to malu garumi ir veseli skaitļi. Pierādīt, ka tam līdzīgu trijstūri var uzzīmēt rūtiņu lapā tā, ka visas virsotnes atrodas rūtiņu virsotnēs. (Rūtiņu malas garums ir $1$.)

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ar $c_1$ un $c_2$ apzīmēsim malu $a$ un $b$ projekcijas uz malas $c$, bet ar $h$ trijstūra augstumu, kas vilkts pret malu $c$. Vispirms pierāda, ka šie skaitļi ir racionāli. Pareizinot šos skaitļus ar to kopsaucēju, iegūstam veselus skaitļus. Trijstūri ar šādiem parametriem var novietot plaknē tā, ka visu virsotņu koordinātes ir veseli skaitļi, t.i. rūtiņu virsotnēs.


# <lo-sample/> LV.AMO.1986.8.4

Par naturāla skaitļa $n$ fragmentu sauc katru skaitli, kuru iegūst, nosvītrojot vienu vai vairākus skaitļa $n$ pēdējos ciparus. Piemēram, $1986$ fragmenti ir $198$, $19$ un $1$. Pierādīt šādu apgalvojumu: ja no naturāla skaitļa atņem deviņkāršotu visu fragmentu summu, tad iegūst sākotnējā skaitļa ciparu summu.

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

Aplūkosim, piemēram, četrciparu skaitli $\overline{abcd}$. Tad

$$\overline{abcd}-9(\overline{abc}+\overline{ab}+\overline{a})=1000a+100b+10c+d-999a-99b-9c=a+b+c+d$$

Līdzīgi apgalvojumu pierāda patvaļīgam $n$-ciparu skaitlim.


# <lo-sample/> LV.AMO.1986.8.5

$n$ kastēs kaut kā izvietotas $2n$ konfektes. Divi spēlētāji pēc kārtas ņem pa vienai konfektei. Pierādīt, ka otrais spēlētājs var rīkoties tā, lai abas pēdējās vēl nepaņemtās konfektes paliktu vienā kastē.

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

Otrais spēlētājs sev labvēlīgu rezultātu var panākt sekojoši: viņš vienmēr ņems konfekti no kastītes, kurā ir nepāra skaits konfekšu, turklāt vispirms no tādas, kurā ir viena konfekte (ja tāda kastīte ir).


# <lo-sample/> LV.AMO.1986.9.1

Funkcija $f(x)$ ir nepārtraukta un definēta visiem $x$. Bez tam katram $x$ pastāv vienādība $f(2x)=f(x)$. Atrast visas šādas funkcijas.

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

Tā kā dotā funkcija ir nepārtraukta, tad visiem $x$ izpildās vienādība

$$f(x)=f\left(\frac{x}{2}\right)=f\left(\frac{x}{2^2}\right)=\ldots=f\left(\frac{x}{2^n}\right)=\ldots=f(0),$$

jo, kad $n \to \infty$, tad $\frac{x}{2^n} \to 0$. Tātad $f(x)$ ir konstanta funkcija.


# <lo-sample/> LV.AMO.1986.9.2

Atrisināt naturālos skaitļos vienādojumus

**(A)** $2^x+1=y^{2n}$;

**(B)** $2^x+1=y^{n+1}$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Vienādojumu pārveidojam formā

$$2^x=\left(y^n-1\right)\left(y^n+1\right).$$

Abi labās puses reizinātāji ir divnieka pakāpes ar veseliem nenegatīviem kāpinātājiem. To starpība ir $2$; tātad $y^n-1=2,\ y^n+1=4;\ y^n=3,\ y=3,\ n=1,\ x=3$.

**(B)** Ja $n=2k-1$, tad iegūstam **(A)** punkta vienādojumu; tātad $n=1,\ x=3,\ y=3$.

Ja $n=2k$, tad vienādojumu pārveidojam formā

$$2^x=(y-1)\left(y^{2k}+y^{2k-1}+\ldots+1\right).$$

Otrā iekava ir nepāra skaitlis, kas lielāks par $1$, tātad nevar būt divnieka pakāpe; šajā gadījumā atrisinājumu nav.


# <lo-sample/> LV.AMO.1986.9.3

Skaitļu virkni $x_1$, $x_2$, $x_3$, ... definē šādi: $x_1=3$; $\sqrt{x_{n+1}}=2\sqrt{x_n}+\sqrt{3(1+x_n)}$, ja $n \geq 1$. Pierādīt, ka visi tās locekļi ir veseli skaitļi.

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

Pārbaudām, ka $x_1=3$, $x_2=48$ un $x_{n+2}=14x_{n+1}-x_n+6$. No šejienes seko, ka visi virknes locekļi ir veseli skaitļi.


# <lo-sample/> LV.AMO.1986.9.4

Četrstūra $ABCD$ divas pretējās malas sadalītas katra $5$ vienādos nogriežņos un dalījuma punkti savienoti taišņu nogriežņiem. Divu izveidojušos četrstūrīšu laukumi ir doti (29. zīm.). Atrast $ABCD$ laukumu.

![](LV.AMO.1986.9.4.png){ width=150px }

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

Sadalīsim katru no četrstūriem divos trijstūros, un sadalīsim šos trijstūrus divās grupās - melnajos un baltajos (skat. 13.6. zīm.).

![](LV.AMO.1986.9.4A.png){ width=150px }

Katrā grupā trijstūru pamati ir vienādi, bet augstumi veido aritmētisku progresiju; tātad trijstūru laukumi katrā grupā veido aritmētisku progresiju. Tā kā, saskaitot divas aritmētiskās progresijas, arī iegūstam aritmētisku progresiju, tad doto četrstūru laukumi veido aritmētisku progresiju; tā ir $5,\ 6,\ 7,\ 8,\ 9$. Tātad $ABCD$ laukums ir $35$.


# <lo-sample/> LV.AMO.1986.9.5

Pa apli kaut kādā kārtībā novietotas $15$ melnas un $15$ baltas figūriņas. Ar vienu gājienu var izvēlēties divas figūriņas un mainīt tās vietām. Kāds ir mazākais gājienu skaits, ar kuru garantēti var panākt, ka nevienā vietā divas vienas krāsas figūriņas neatrodas blakus?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Visas $30$ vietas sadalīsim $2$ grupās: 1., 2., 1., 2., ... . Pieņemsim, ka 1. grupā melno figūru skaits ir lielāks (vismaz $8$ melnās figūras). Ar vienu gājienu melno figūru skaits 1. grupā nevar palielināties vairāk kā par $1$. Tātad vismaz $7$ gājieni ir jāizpilda, jo iespējama sākotnējā situācija, kad 1. grupā ir tieši $8$ melnās figūras. Var redzēt, ka gadījumā, ja visas melnās figūras neatrodas 1. grupas lauciņos, tad vienā gājienā var melno figūru pārvietot uz 1. grupas lauciņu, izmetot no tās balto figūru; tas nozīmē, ka vienā gājienā var palielināt melno figūru skaitu 1. grupas lauciņos par $1$. Rezultātā pierādīts, ka ar $7$ gājieniem vienmēr pietiek.


# <lo-sample/> LV.AMO.1986.10.1

Atrisināt vienādojumu $\sin x \cdot \sin 2x=\cos x \cdot \cos 2x$.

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

Vienādojumu pārveidojam formā $\cos x(4\cos^2 x-3)=0$. No šejienes

$\cos x=0,\ \cos x=\pm \frac{\sqrt{3}}{2}$. $x=\frac{\pi}{2}+\pi n,\ x=\pm \frac{\pi}{6}+\pi n,\ n \in Z$.


# <lo-sample/> LV.AMO.1986.10.2

Atrast visu dažādo starpību $(\sqrt[i]{i}-\sqrt[j]{j})$ reizinājumu, ja $1<i<j<1986$, $i$ un $j$ ir naturāli skaitļi.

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

Viena no šīm starpībām ir $\sqrt[2]{2}-\sqrt[4]{4}=0$. Tātad reizinājuma vērtība ir $0$.


# <lo-sample/> LV.AMO.1986.10.3

Funkcija $f(x)$ ir periodiska ar periodu $64$. Definējam funkciju virkni $f_1(x)$, $f_2(x)$, $f_3(x)$, ... :

$f_1(x)=f(x)$; $f_{n+1}(x)=f_n(x-1) \cdot f_n(x+1)$, ja $n \geq 1$. Pierādīt, ka $f_{1986}(x) \geq 0$ visiem $x$.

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

Ar indukciju pierāda, ka $f_{2^n+1}(x)=f(x-2^n)f(x+2^n) \cdot c^2(x)$. Tātad

$f_{33}(x)=f(x-32) \cdot f(x+32) \cdot c^2(x)=f^2(x-32) \cdot c^2(x) \geq 0$. Līdz ar to arī visas nākošās funkcijas $f_{34}(x)$, $f_{35}(x)$, ... , $f_{1986}(x)$ ir nenegatīvas.


# <lo-sample/> LV.AMO.1986.10.4

Vai var konstruēt daudzskaldni $M$ un punktu $O$ šī daudzskaldņa iekšpusē tā, lai $O$ ortogonālā projekcija pret katru $M$ skaldni atrastos nevis pašā skaldnē, bet tās turpinājumā?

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

Nevar konstruēt tādu izliektu daudzskaldni. Katram punktam $O$ jāaplūko skaldne, kas atrodas vistuvāk šim punktam. Tad projekcija pret šo skaldni atradīsies skaldnē.

Taču iespējams konstruēt šādu neizliektu daudzskaldni (skat. $13.7.$ zīm.).

![](LV.AMO.1986.10.4A.png){ width=450px }


# <lo-sample/> LV.AMO.1986.10.5

Trijstūrī ievilkta riņķa līnija $w$ ar rādiusu $r$. Bez tam novilktas trīs dažādas riņķa līnijas, katra no tām pieskaras $w$ un divām trijstūra malām. Pierādīt, ka šo triju riņķa līniju rādiusu summa nav mazāka par $r$.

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

Novilksim riņķa līnijai $w$ trīs pieskares paralēli trijstūra malām. Atšķeltajos trijstūrīšos ievilksim pa riņķa līnijai ar rādiusiem $r_1$, $r_2$, $r_3$. Protams, šo riņķa līniju rādiusi nav mazāki, par uzdevuma nosacījumos minēto $3$ riņķa līniju rādiusiem. Pierāda, ka $r_1+r_2+r_3=r$. No šejienes seko uzdevuma apgalvojums.


# <lo-sample/> LV.AMO.1986.11.1

Vai funkcija

**(A)** $\sin x+\sin \frac{1986}{1985}x$,

**(B)** $\sin x+\cos \sqrt{2}x+\sin \sqrt{3}x$

ir periodiska?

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

**(A)** Šī funkcija ir periodiska ar periodu $1985\cdot 2\pi$.

**(B)** Dotā funkcija nav periodiska. Pierādījumā izmanto to, ka funkcijai, kuras periods ir $T$, arī atvasinājums ir periodiska funkcija ar periodu $T$.


# <lo-sample/> LV.AMO.1986.11.2

Dots, ka $a$ - pāra skaitlis, $a\geq 2$. Pierādīt, ka skaitlis $a^{2^n}-1$ dalās ar vismaz $n$ dažādiem pirmskaitļiem.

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

Doto skaitli uzrakstīsim šādi:

$$a^{2^n}-1=\left(a^{2^{n-1}}+1\right)\left(a^{2^{n-2}}+1\right)\ldots\left(a^{2^0}+1\right)\left(a^{2^0}-1\right).$$

Pirmajās $n$ iekavās uzrakstīti savstarpēji pirmskaitļi (pamatojiet to!). Katram no šiem skaitļiem ir vismaz viens pirmreizinātājs, un tie visi ir dažādi. Esam ieguvuši $n$ dotā skaitļa dalītājus, kas visi ir pirmskaitļi.


# <lo-sample/> LV.AMO.1986.11.3

Lodes iekšpusē fiksēts punkts $M$. Caur $M$ novilktas trīs savstarpēji perpendikulāras šīs lodes hordas. Pierādīt, ka šo hordu garumu kvadrātu summa nav atkarīga no tā, kādas hordas novilktas.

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

Ievedot telpā Dekarta koordinātu sistēmu ar asīm, kas paralēlas dotajām hordām, pierāda, ka hordu garumu kvadrātu summa ir vienāda ar $12R^2-8r^2$, kur $R$ ir lodes rādiuss, bet $r$ ir attālums no punkta $M$ līdz lodes centram.


# <lo-sample/> LV.AMO.1986.11.4

Daudzskaldņa $M$ katra šķautne nokrāsota vienā no $n$ krāsām. Katrā virsotnē ieejošās šķautnes nokrāsotas dažādās krāsās. Starp krāsām ir sarkanā un zilā, turklāt sarkano šķautņu ir vairāk nekā zilo. Pierādīt, ka šķautnes var nokrāsot citā veidā tā, ka sarkano šķautņu skaits par $1$ samazinās, zilo šķautņu skaits par $1$ palielinās un joprojām katrā virsotnē ieejošās šķautnes visas nokrāsotas dažādās krāsās.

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

Aplūko virknītes, kas sastāv no sarkanām un zilām šķautnēm, pārmaiņus sekojošām viena otrai. Virknē, kurā ir nepāra skaits posmu, un sarkano ir par $1$ vairāk nekā zilo, maina krāsas uz pretējām.


# <lo-sample/> LV.AMO.1986.11.5

Kongresā piedalās $1986$ zinātnieki. Katrs no tiem runā ne vairāk kā $5$ valodās. Zināms, ka starp katriem trim zinātniekiem var atrast divus, kas runā vienā un tajā pašā valodā. Pierādīt, ka var atrast $200$ zinātniekus, kas runā vienā un tajā pašā valodā.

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

Pieņemsim, ka starp šiem $1986$ zinātniekiem ir divi tādi $A$ un $B$, kuri nerunā vienā valodā. Apskatīsim visus iespējamos $1984$ trijniekus $A$, $B$, $C$. No uzdevuma nosacījumiem seko, ka vismaz $992$ zinātnieki (no $C$) runā vienā valodā ar $A$ (vai $B$). Tā kā $A$ prot ne vairāk kā $5$ valodas, tad vismaz $199$ zinātnieki no apskatāmajiem $992$ zina viņiem visiem un $A$ kopīgu valodu $x$. Šajā valodā runā vismaz $200$ zinātnieki.

Līdzīgi aplūko gadījumu, kad nav zinātnieku pāra $A$, $B$, kas nerunā vienā valodā.
