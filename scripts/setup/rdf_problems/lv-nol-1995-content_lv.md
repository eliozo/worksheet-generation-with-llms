# <lo-sample/> LV.NOL.1995.5.1

Sauksim skaitli par patīkamu, ja tā pierakstā izmantoti cipari $1$; $2$; $3$; $4$; $5$; $6$, katrs tieši vienu reizi.

Uzrakstiet sešus lielākos patīkamos skaitļus dilstošā kārtībā.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tie ir sekojoši skaitļi:

$654321$, $654312$, $654231$, $654213$, $654132$, $654123$.


# <lo-sample/> LV.NOL.1995.5.2

Istabā atrodas $5$ zēni. Katrs no tiem vai nu vienmēr runā patiesību, vai vienmēr melo. Uz jautājumu "Cik starp jums ir meļu?" visas atbildes bija dažādas, tās bija naturāli skaitļi vai nulle, un neviena nepārsniedz $5$. Pierādiet, ka viena no atbildēm noteikti bija $4$.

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

Principā iespējamas atbildes $0$; $1$; $2$; $3$; $4$; $5$. Tā kā visas atbildes ir dažādas, tad patiesību runājis viens vai neviens zēns. Pirmajā gadījumā šis zēns pasaka $4$. Otrajā gadījumā neviens nevar būt teicis "$5$", jo tad tas būtu teicis patiesību; tāpēc pateiktas ir visas pārējās atbildes, starp tām arī "$4$".


# <lo-sample/> LV.NOL.1995.5.3

Kvadrāts sastāv no $4 \cdot 4$ rūtiņām. Iezīmējiet dažās rūtiņās pa krustiņam tā, lai vienlaicīgi izpildītos šādas $2$ īpašības:

**(A)** visās rindiņās ir atšķirīgs krustiņu skaits (varbūt kādā $0$);

**(B)** visās kolonās ir viens un tas pats krustiņu skaits.

Pietiek uzrādīt vienu piemēru.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt, piemēram, tā, ka parādīts 45.3. zīmējumā.

![](LV.NOL.1995.5.3A.png){ width=100px }

45.3. zīm.


# <lo-sample/> LV.NOL.1995.5.4

Četrciparu skaitļa pēdējo ciparu pārcēla uz skaitļa sākumu. Iegūtais četrciparu skaitlis bija $6$ reizes mazāks par sākotnējo. Vai tā var būt?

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

Nē. Sākotnējā skaitļa pēdējais cipars bija pāra cipars, tātad vismaz $2$. Bet, reizinot iegūto četrciparu skaitli ar $6$ (tā pirmais cipars ir lielāks vai vienāds ar $2$), iznāk piecciparu skaitlis.


# <lo-sample/> LV.NOL.1995.5.5

Kuba virsotnēs ierakstīti dažādi veseli pozitīvi skaitļi, kas nepārsniedz $12$. Katrai šķautnei aprēķināja tās galos ierakstīto skaitļu starpību, no lielākā atņemot mazāko. Pierādīt, ka starp iegūtajām starpībām vismaz divas būs vienādas.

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

Uz katras šķautnes uzrakstīto skaitļu starpības var pieņemt vērtības no $1$ līdz $11$. Kubam ir $12$ šķautnes; tāpēc starp iegūtajām starpībām būs vismaz divas vienādas.


# <lo-sample/> LV.NOL.1995.6.1

Ar cik nullēm beidzas reizinājums

$$10 \cdot 11 \cdot 12 \cdot \ldots \cdot 28 \cdot 29 \cdot 30\ ?$$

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

Dotais reizinājums satur $6$ pirmreizinātājus $5$ un vairāk nekā $6$ pirmreizinātājus $2$; tātad beidzas ar $6$ nullēm.


# <lo-sample/> LV.NOL.1995.6.2

Atrodiet kaut vienu tādu skaitli $a$, ka vienlaicīgi izpildās sekojošas īpašības:

$1)$ noapaļojot $a$, $3a$, $5a$, $7a$ līdz veselam skaitlim, jānoapaļo uz leju;

$2)$ noapaļojot $2a$, $4a$, $6a$ līdz veselam skaitlim, jānoapaļo uz augšu.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var pārbaudīt, ka der, piemēram, skaitlis $a=0{,}49$.


# <lo-sample/> LV.NOL.1995.6.3

**(A)** Vai var salikt kvadrāta kontūru no $8$ stienīšiem, kuru garumi ir

$$1, 2, 3, 4, 5, 6, 7, 8?$$

**(B)** Vai var salikt kvadrāta kontūru no $100$ stienīšiem, kuru garumi ir

$$1, 2, 3, \ldots, 99, 100?$$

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

**(A)** Jā; kvadrāta malas garums ir $9$, un tās veido no stienīšiem

$1+8=2+7=3+6=4+5$.

**(B)** Nē, nevar. Šādu stienīšu garumu summa $1+2+3+\cdots+100=\frac{100\cdot 101}{2}$ nedalās ar $4$, bet kvadrāta malas garumam ir jābūt veselam skaitlim.


# <lo-sample/> LV.NOL.1995.6.4

Kvadrāts sastāv no $6 \cdot 6$ rūtiņām. Iezīmējiet dažās rūtiņās pa krustiņam tā, lai vienlaicīgi izpildītos šādas $2$ īpašības:

**(A)** visās rindiņās ir atšķirīgs krustiņu skaits;

**(B)** visās kolonnās ir viens un tas pats krustiņu skaits.

Pietiek uzrādīt vienu piemēru.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 45.4. zīmējumu.

![](LV.NOL.1995.6.4A.png){ width=150px }

45.4. zīm.


# <lo-sample/> LV.NOL.1995.6.5

Parka celiņi veido režģi, kas sastāv no $4$ kvadrātiem (skat. 45.1. zīm.). Pa celiņiem skraida Andris, Aivars un Jānis. Andra un Aivara maksimālie ātrumi ir vienādi. Jāņa maksimālais ātrums ir $3$ reizes lielāks.

Vai Andris un Aivars, saskaņoti darbojoties, var noķert Jāni? (Nokāpt no celiņiem nedrīkst).

![](LV.NOL.1995.6.5.png){ width=150px }

45.1. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Andris nostājas uz $MN$ (skat. 45.5. zīm.) un neļauj Jānim izskriet ne caur $M$, ne caur $N$.

![](LV.NOL.1995.6.5A.png){ width=150px }

45.5. zīm.

Protams, ka pa atlikušajiem ceļiem Aivars var Jāni noķert.


# <lo-sample/> LV.NOL.1995.7.1

Noskaidrojiet

**(A)** vai visu naturālo skaitļu reizinājums no $1$ līdz $76$ ieskaitot dalās ar $77$;

**(B)** vai visu naturālo skaitļu reizinājums no $1$ līdz $100$ ieskaitot dalās ar $101$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, dalās.

Skaitļu no $1$ līdz $76$ ieskaitot reizinājums dalās ar $77$ tādā gadījumā, ja tas dalās ar visiem skaitļa $77$ pirmreizinātājiem. Kādi tie ir?

$$77=7\cdot 11$$

Reizinājums $1\cdot 2\cdot \ldots \cdot 76$ satur reizinātājus $7$ un $11$, tātad tas dalās ar $77$.

**(B)** Nē, nedalās.

Skaitļu no $1$ līdz $100$ ieskaitot reizinājums dalās ar $101$ tādā gadījumā, ja tas dalās ar visiem skaitļa $101$ pirmreizinātājiem.

Skaitlis $101$ ir pirmskaitlis, bet reizinājums $1\cdot 2\cdot \ldots \cdot 100$ nesatur reizinātāju $101$, tātad nedalās ar $101$.


# <lo-sample/> LV.NOL.1995.7.2

Pa apli izrakstīti $7$ skaitļi; neviens no tiem nav $0$. Pierādiet: var atrast divus blakus uzrakstītus skaitļus, kuru reizinājums ir pozitīvs.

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

Pieņemsim pretējo: blakus skaitļu, kuru reizinājums būtu pozitīvs, nav. Tad pamīšus jāizvietojas pozitīviem un negatīviem skaitļiem. Pieņemot, ka $1$. pozīcijā ievietojas pozitīvs skaitlis, iegūstam $215$. zīmējumā parādīto ainu (ar $p$ apzīmēti pozitīvi, ar $n$ – negatīvi skaitļi).

![](LV.NOL.1995.7.2A.png){ width=250px }

215. zīm.

Redzam, ka $1.$ un $7.$ pozīcijā blakus atrodas pozitīvi skaitļi, tātad to reizinājums ir pozitīvs. Tātad mūsu pieņēmums ir nepareizs.

Gadījumu, kad $1.$ pozīcijā atrodas negatīvs skaitlis, analizē līdzīgi.

Uzdevums atrisināts.

## Atrisinājums-2

Kopējais skaitļu skaits ir nepāra skaitlis. Tāpēc vai nu pozitīvu, vai negatīvu skaitļu ir vairāk.

Pieņemsim, ka pozitīvu skaitļu ir vairāk; tad to ir vismaz $4$. Izvēlēsimies no dotajiem $7$ skaitļiem četrus pozitīvus skaitļus; trīs pārējos skaitļus apzīmēsim ar $a$; $b$; $c$. Izvietosim vispirms uz riņķa līnijas skaitļus $a$; $b$; $c$ (skat. 216. zīm.).

![](LV.NOL.1995.7.2B.png){ width=250px }

216. zīm.

Mūsu izvēlētajiem $4$ pozitīvajiem skaitļiem jāievietojas trijās ar bultiņām parādītajās atstarpēs. Tā kā šo skaitļu ir vairāk nekā atstarpju, tad kādā atstarpē nonāks vismaz divi pozitīvi skaitļi; šajā atstarpē divi pozitīvi skaitļi atradīsies blakus, un to reizinājums būs pozitīvs.

Gadījumu, kad starp $7$ skaitļiem vairāk ir negatīvu skaitļu, apskata līdzīgi.


# <lo-sample/> LV.NOL.1995.7.3

Plaknē uzzīmētas $10$ riņķa līnijas. Andris atrada $91$ dažādu punktu, katrs no kuriem pieder divām riņķa līnijām.

Pierādiet, ka vismaz divas no šīm $10$ riņķa līnijām sakrīt.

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

Divām riņķa līnijām ir vai nu viens kopīgs punkts, ja tās saskaras (skat. 217. a) zīm.), divi kopīgi punkti, ja tās krustojas (skat. 217. b) zīm.), vai arī neviena kopīga punkta, ja tās nesaskaras un nekrustojas (skat. 217. c) zīm.).

![](LV.NOL.1995.7.3A.png){ width=450px }

217. zīm.

Tātad divām dažādām riņķa līnijām kopīgo punktu nav vairāk par $2$. Bet tas nozīmē, ka desmit dažādām riņķa līnijām kopīgo punktu ir ne vairāk kā $2\cdot(9+8+\ldots+2+1+0)=90$. Paskaidrosim, kāpēc tā ir. Pirmajai riņķa līnijai būs kopīgi punkti ar ne vairāk kā $9$ citām riņķa līnijām. Otrajai riņķa līnijai kopīgos punktus ar pirmo riņķa līniju vairs neskaitīsim (tie jau ir ieskaitīti), tātad jauni kopīgi punkti tai būs ar ne vairāk kā $8$ riņķa līnijām, trešajai ar $7$ utt., līdz beidzot desmitajai riņķa līnijai jaunu kopīgu punktu vairs nebūs ne ar vienu citu. Katrām divām riņķa līnijām kopīgo punktu būs ne vairāk par $2$, tātad kopā to būs ne vairāk kā $2\cdot(9+8+\ldots+2+1+0)=90$.

Ja Andris ir atradis $91$ dažādu punktu, tas nozīmē, ka vismaz divas riņķa līnijas sakrīt.


# <lo-sample/> LV.NOL.1995.7.4

Mežā dzīvo $10$ rūķīši. Katru vakaru daži no viņiem sēž mājās, bet pārējie apciemo visus mājās sēdētājus.

Pierādīt: pietiek ar piecām dienām, lai katrs rūķītis būtu apciemojis katru citu.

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

Apzīmēsim dienas ar skaitļiem no $1$ līdz $5$. Izveidosim visus iespējamos skaitļu pārus no šiem pieciem skaitļiem, veidojot tos no dažādiem skaitļiem un uzskatot, ka skaitļu kārtība nav svarīga, t. i., $12$ būs tas pats, kas $21$: $12$, $13$, $14$, $15$, $23$, $24$, $25$, $34$, $35$, $45$. Ieguvām desmit dažādus skaitļu pārus. Tā kā mums ir desmit rūķīši, tad katram rūķītim varam piekārtot vienu skaitļu pāri. Šis skaitļu pāris apzīmē tās dienas, kad rūķītis sēdēs mājās.

Viegli pārbaudīt, ka katriem diviem rūķīšiem A un B ir gan tāda diena, kad A ir mājās, bet B nav (tātad B apciemo A), gan tāda diena, kad B ir mājās, bet A nav (tātad A apciemo B). Piemēram, rūķītis $(13)$ apciemo rūķīti $(23)$ $2$. dienā, bet rūķītis $(23)$ apciemo rūķīti $(13)$ $1$. dienā utt.

## Atrisinājums-2

Skat. tabulu 218. zīmējumā. Katrs no $10$ rūķīšiem divas dienas sēž mājās (skat. iekrāsotās rūtiņas), bet trijās pārējās dienās apciemo visus mājās sēdētājus.

![](LV.NOL.1995.7.4A.png){ width=500px }

218. zīm.

Redzam, ka ar $5$ dienām pietiek, lai katrs rūķītis varētu apciemot katru citu.


# <lo-sample/> LV.NOL.1995.7.5

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Vai var dažās rūtiņās iezīmēt pa krustiņam tā, lai visās rindiņās krustiņu skaits būtu dažāds, bet katrā kolonnā būtu atzīmēti

**(A)** trīs krustiņi;

**(B)** četri krustiņi?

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

**(A)** Nē, nevar.

Ja katrā kolonnā būs $3$ krustiņi, tad kopā būs $3\cdot 8=24$ krustiņi; ja visās rindiņās krustiņu skaits ir dažāds, tad kopā būs ne mazāk par $0+1+2+\ldots+7=28$ krustiņiem. Bet $24<28$, tātad ar šādiem noteikumiem krustiņus iezīmēt nevarēsim.

**(B)** Jā, var, skat., piemēram, 219. zīm.

![](LV.NOL.1995.7.5A.png){ width=200px }

219. zīm.


# <lo-sample/> LV.NOL.1995.8.1

Dots, ka $a$, $b$, $c$ -- dažādi naturāli skaitļi. Kāds lielākais daudzums no skaitļiem $a+b$, $a+c$, $b+c$ var būt pirmskaitļi?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $a=1$, $b=2$, $c=3$, tad veidojas divi pirmskaitļi $a+b=3$ un $b+c=5$. Vairāk par diviem pirmskaitļiem nevar būt, jo starp trim skaitļiem $a$, $b$, $c$ ir vismaz divi, kuru paritātes ir vienādas. Šo skaitļu summa dalās ar $2$, un tā nevar būt pirmskaitlis.


# <lo-sample/> LV.NOL.1995.8.2

Dots, ka $x^2+x-1=0$. Pierādīt, ka $x^4+x^3+x-1=0$.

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

No dotā seko, ka $x^2+x=1$. Tāpēc

$$
x^4+x^3+x-1=x^2(x^2+x)+x-1=x^2+x-1=0.
$$

## Atrisinājums-2

Sadalot reizinātājos, iegūstam

$$
x^4+x^3+x-1=
$$

$$
=(x^4-1)+(x^3+x)=
$$

$$
=(x^2-1)(x^2+1)+x(x^2+1)=
$$

$$
=(x^2+1)(x^2+x-1),
$$

no kurienes uzreiz seko uzdevuma apgalvojums.


# <lo-sample/> LV.NOL.1995.8.3

Aprēķināt 45.2. zīm. atzīmēto leņķu lielumu summu.

![](LV.NOL.1995.8.3.png){ width=250px }

45.2. zīm.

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

Skat. 45.7. zīmējumu.

![](LV.NOL.1995.8.3A.png){ width=300px }

45.7. zīm.

Tā kā $\angle 3+\angle 4=\angle 7+\angle 8$, tad aplūkojamo leņķu summa ir vienāda ar četrstūra $ABCD$ iekšējo leņķu summu, t.i., $360^{\circ}$.


# <lo-sample/> LV.NOL.1995.8.4

Konferencē piedalās $10$ cilvēki; katrs ir pazīstams ar vismaz $5$ citiem. Pierādiet, ka var izvēlēties $4$ cilvēkus un nosēdināt viņus ap apaļu galdu tā, lai katram abās pusēs sēdētu paziņas.

(Uzskatām: ja $A$ pazīstams ar $B$, tad $B$ pazīstams ar $A$).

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

Ja katrs no konferences dalībniekiem pazīst katru, tad var izvēlēties jebkurus $4$ cilvēkus. Pieņemsim, ka $A$ un $B$ viens otru nepazīst. Viņiem kopā ir vismaz $10$ paziņas starp atlikušajiem $8$ cilvēkiem. Tātad viņiem ir vismaz divi kopēji paziņas $X$ un $Y$. Tad var pie apaļa galda nosēdināt $4$ cilvēkus kārtībā $A, X, B, Y$.


# <lo-sample/> LV.NOL.1995.8.5

Jānis uzzīmēja astoņstūri. Pierādiet: var atrast taisni, kura satur tieši vienu (ne vairāk un ne mazāk) astoņstūra malu.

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

Pieņemsim pretējo uzdevumā prasītajam, tātad pieņemsim, ka uz katras taisnes, uz kuras atrodas viena astoņstūra mala, ir vismaz vēl otra. Sauksim šādas taisnes par īpašām. Ņemsim vienu īpašu taisni $t$. Uz tās ir vismaz četri malu galapunkti, jo uz taisnes $t$ atrodas vismaz divas daudzstūra malas. Tātad taisni $t$ krusto vēl vismaz $4$ īpašas taisnes, jo katra no daudzstūra virsotnēm pieder divām tā malām. Tāpēc kopā būtu vismaz $5$ īpašas taisnes. Uz katras īpašas taisnes ir vismaz $2$ malas, tāpēc kopā būtu vismaz $(4+1)\cdot 2=10$ malas. Rodas pretruna, jo astoņstūrim ir tikai $8$ malas. Tātad var atrast tādu taisni, kura satur tikai vienu daudzstūra malu.


# <lo-sample/> LV.NOL.1995.9.1

Dots, ka katram no vienādojumiem $x^2+px+q=0$ un $x^2+ax+b=0$ ir saknes. Pierādiet, ka arī vienādojumam $x^2+apx+bq=0$ ir sakne. Visi vienādojumu koeficienti ir pozitīvi.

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

No dotā seko, ka $\frac{p^2}{4}\ge q>0$ un $\frac{a^2}{4}\ge b>0$, jo abu doto kvadrātvienādojumu diskriminanti nav negatīvi. No šīm nevienādībām seko

$$
\frac{p^2}{4}\cdot \frac{a^2}{4}\ge q\cdot b
$$

(viena tipa nevienādības ar pozitīviem locekļiem var reizināt).

Bet trešā kvadrātvienādojuma diskriminants ir

$$
D=\left(\frac{ap}{2}\right)^2-bq=\frac{a^2p^2}{4}-bq>\frac{a^2p^2}{16}-bq\ge 0,
$$

tātad $D>0$; tātad šim vienādojumam ir $2$ saknes.


# <lo-sample/> LV.NOL.1995.9.2

Trijstūra malu garumi ir $a$, $b$, $c$ ($a>b>c$); viens no trijstūra leņķiem ir $60^{\circ}$ liels. Pierādīt, ka eksistē trijstūris, kura malu garumi ir $a$, $b$, $a-c$ un viens no leņķiem arī ir $60^{\circ}$ liels.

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

Apskatām 221. zīmējumu.

![](LV.NOL.1995.9.2A.png){ width=250px }

221. zīm.

Tā kā trijstūra leņķu summa ir $180^{\circ}$, tad abu pārējo leņķu lielumu summa ir $120^{\circ}$; tā kā visas malas ir dažādas, tad arī visi leņķi ir dažādi, un viens no tiem mazāks par $60^{\circ}$, bet otrs – lielāks. Tā kā pret lielāko malu atrodas lielākais leņķis, tad $\angle A>60^{\circ}$, $\angle B=60^{\circ}$, $\angle C<60^{\circ}$.

Papildinām $\triangle ABC$ līdz regulāram trijstūrim $MBC$ (to var izdarīt, pagarinot malu $AB$ un atliekot $BM=a$; tad $\triangle MBC$ ir vienādsānu ar virsotnes leņķi $60^{\circ}$, tātad regulārs). Tad $\angle BMC=60^{\circ}$, $MC=BC=a$, $AC=b$, $MA=MB-AB=a-c$. Redzam, ka $\triangle MAC$ apmierina uzdevuma prasības.

## Atrisinājums-2

Saskaņā ar doto viegli pārliecināties, ka $a+b>a-c$, $a+a-c>b$, $b+a-c>a$; tātad no nogriežņiem ar garumiem $a$; $b$; $a-c$ var izveidot trijstūri. Kā 1. risinājumā pārliecināmies, ka $60^{\circ}$ lielais leņķis sākotnējā trijstūrī ir pret malu $b$; tāpēc pēc kosinusu teorēmas

$$
b^2=a^2+c^2-ac \quad (1).
$$

Pārliecināmies, ka jaunizveidotajā trijstūrī pret malu ar garumu $b$ arī atrodas $60^{\circ}$ liels leņķis.

Tiešām, saskaņā ar kosinusu teorēmu mums jāpārbauda vienādība

$$
b^2=a^2+(a-c)^2-a(a-c),
$$

kas pēc elementāriem pārveidojumiem izrādās ekvivalenta ar pareizo vienādību $(1)$.


# <lo-sample/> LV.NOL.1995.9.3

Kvadrāts sastāv no $6 \cdot 6$ rūtiņām. Kādu mazāko daudzumu tādu "stūrīšu", kāds redzams 45.1. zīmējumā, var no tā izgriezt, lai no atlikušās kvadrāta daļas vairs nevarētu izgriezt nevienu stūrīti?

![](LV.NOL.1995.9.3.png){ width=100px }

45.1. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Mazākais “stūrīšu” daudzums ir $6$.

Kā redzams 222. zīmējumā, pietiek ar $6$ stūrīšu izgriešanu. Neizgrieztās rūtiņas iekrāsotas.

![](LV.NOL.1995.9.3A.png){ width=150px }

222. zīm.

Ja izgrieztu mazāk par $6$ stūrīšiem (t. i., ne vairāk par $5$ stūrīšiem), tad tiktu izgrieztas ne vairāk par $5\cdot 3=15$ rūtiņām; tātad neizgrieztas paliktu vismaz $36-15=21$ rūtiņas. Tās kaut kā sadalās pa deviņiem 223. zīmējumā redzamajiem kvadrātiem ar izmēriem $2\cdot 2$. Tā kā $21>9\cdot 2=18$, tad kādā no šiem $2\cdot 2$ rūtiņu kvadrātiem būs vismaz $3$ neizgrieztas rūtiņas; tās veido vismaz vienu vēl izgriežamu stūrīti.

![](LV.NOL.1995.9.3B.png){ width=150px }

223. zīm.

Tātad meklējamais minimums ir $6$.


# <lo-sample/> LV.NOL.1995.9.4

Par trisektoru sauc ierīci, kas jebkuru nogriezni ļauj sadalīt $3$ vienādās daļās. Kā, izmantojot lineālu un trisektoru, bet neizmantojot cirkuli, var atrast nogriežņa viduspunktu?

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

Pieņemsim, ka jāatrod $AB$ viduspunkts (skat. 224. zīm.). Rīkojamies šādi.

![](LV.NOL.1995.9.4A.png){ width=300px }

224. zīm.

Novelkam nogriezni $AC$. Ar trisektoru sadalām to trīs vienādās daļās $AK$, $KL$, $LC$. Apskatām $\triangle ALB$; $BK$ ir šī trijstūra mediāna. Ar trisektoru sadalām $KB$ trīs vienādās daļās $KM$, $MN$, $NB$; punkts $M$, kas dala mediānu attiecībā $2:1$, skaitot no virsotnes, ir $\triangle ABL$ mediānu krustpunkts. Tāpēc taisne $LM$ satur šī trijstūra mediānu; tāpēc taisnes $LM$ krustpunkts ar $AB$ ir nogriežņa $AB$ viduspunkts, ko vajadzēja atrast.


# <lo-sample/> LV.NOL.1995.9.5

Pierādiet, ka katram naturālam $n$ reizinājums

$$n \cdot (13n+1) \cdot (19n+2)$$

**(A)** dalās ar $2$,

**(B)** dalās ar $6$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja $n$ – pāra skaitlis, tad reizinātājs $n$ un reizē ar to viss reizinājums dalās ar $2$; ja $n$ – nepāra skaitlis, tad reizinātājs $13n+1$ ir pāra skaitlis, tāpēc tas un arī viss reizinājums dalās ar $2$.

**(B)** Ņemot vērā **(A)**, vēl jāpierāda, ka $n \cdot (13n+1) \cdot (19n+2)$ dalās ar $3$; šķirosim gadījumus atkarībā no tā, kādu atlikumu dod $n$, dalot ar $3$:

**b1)** ja $n$, dalot ar $3$, dod atlikumu $0$, tad $n=3k$, kur $k$ – vesels skaitlis; tad reizinātājs $n$ un līdz ar to arī viss reizinājums dalās ar $3$;

**b2)** ja $n$, dalot ar $3$, dod atlikumu $1$, tad $n=3k+1$, kur $k$ – vesels skaitlis; tad $19n+2=19 \cdot (3k+1)+2=57k+21=3 \cdot (19k+7)$ dalās ar $3$, tāpēc arī viss reizinājums dalās ar $3$;

**b3)** ja $n$, dalot ar $3$, dod atlikumu $2$, tad $n=3k+2$, kur $k$ – vesels skaitlis; tad $13n+1=13 \cdot (3k+2)+1=39k+27=3 \cdot (13k+9)$ dalās ar $3$, tāpēc arī viss reizinājums dalās ar $3$.

Visi gadījumi aplūkoti, uzdevums atrisināts.

## Atrisinājums-2

**(A)** Seko no **(B)**.

**(B)** Ievērosim, ka

$$
\begin{aligned}
&n\cdot(13n+1)\cdot(19n+2)=\\
&=n\cdot(13n+1)\cdot(18n+(n+2))=\\
&=18n\cdot n\cdot(13n+1)+n\cdot(n+2)\cdot(13n+1)=\\
&=18n\cdot n\cdot(13n+1)+n\cdot(n+2)\cdot(12n+(n+1))=\\
&=18n\cdot n\cdot(13n+1)+12n\cdot n\cdot(n+2)+n\cdot(n+1)\cdot(n+2).
\end{aligned}
$$

Abi pirmie saskaitāmie acīmredzami dalās ar $6$. Saskaitāmais $n\cdot(n+1)\cdot(n+2)$ ir triju pēc kārtas ņemtu veselu skaitļu reizinājums; tieši viens no tiem dalās ar $3$ un vismaz viens - ar $2$, tātad arī $n\cdot(n+1)\cdot(n+2)$ dalās ar $6$, kas bija jāpierāda.


# <lo-sample/> LV.NOL.1995.10.1

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
x^2+xy+y^2=7,\\
x+y=3.
\end{cases}
$$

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

Viegli iegūt $xy=(x+y)^2-\left(x^2+xy+y^2\right)=9-7=2$. Tālāk jārisina sistēma

$$
\begin{cases}
x+y=3\\
xy=2.
\end{cases}
$$

To atrisinot, iegūstam atbildes: $(2;\ 1)$, $(1;\ 2)$. Nepieciešama pārbaude.


# <lo-sample/> LV.NOL.1995.10.2

Daudzstūris ievilkts riņķī. Visi tā leņķi savā starpā vienādi, bet starp tā malām ir arī dažādas. Pierādīt, ka daudzstūrim ir pāra skaits virsotņu.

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

Riņķa centrs atrodas daudzstūra iekšpusē. Savienojot to ar daudzstūra virsotnēm, tas sadalās vienādsānu trijstūros. Tā kā starp daudzstūra malām ir arī dažādas, tad atradīsies divi blakusstāvoši trijstūri $OA_1A_2$ un $OA_2A_3$, kas nav vienādi. No tā, ka visi daudzstūra leņķi ir vienādi, seko, ka trijstūris $OA_3A_4$ vienāds ar trijstūri $OA_1A_2$; tātad vienādie trijstūri izvietoti pamīšus, un no tā seko, ka daudzstūra malu skaits ir pāra skaitlis.


# <lo-sample/> LV.NOL.1995.10.3

Dots, ka $x$, $y$, $z$, $t$ ir nepāra skaitļi. Pierādīt, ka reizinājums
$$
(x-y)\cdot(x-z)\cdot(x-t)\cdot(y-z)\cdot(y-t)\cdot(z-t)
$$

**(A)** dalās ar $64$,

**(B)** dalās ar $256$,

**(C)** dalās ar $768$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Visas starpības reizinājumā ir pāra skaitļi, bet $6$ pāra skaitļu reizinājums dalās ar $2^6=64$.

**(B)** Šķirojam gadījumus, cik no skaitļiem $x$, $y$, $z$, $t$ dod atlikumu $1$ un cik -- atlikumu $3$, dalot ar $4$. Iegūstam, ka visos gadījumos vismaz divas starpības dalās ar $4$. Tas nozīmē, ka viss reizinājums dalās ar $2\cdot2\cdot2\cdot2\cdot4\cdot4=256$.

**(C)** No skaitļiem $x$, $y$, $z$, $t$ vismaz divi dod vienādus atlikumus, dalot ar $3$; atbilstošā starpība dalās ar $3$; tātad viss reizinājums dalās ar $3\cdot256=768$.


# <lo-sample/> LV.NOL.1995.10.4

Rindā nostādīti $10$ zēni un $10$ meitenes. Divus bērnus var mainīt vietām tad, ja starp tiem stāv ne vairāk kā $9$ citi.

**(A)** Pierādīt, ka ar $10$ maiņām noteikti pietiek, lai panāktu, ka vispirms stāv $10$ zēni, bet pēc tam -- $10$ meitenes.

**(B)** Pierādīt, ka sākuma situācija var būt tāda, ka ar $9$ maiņām to izdarīt nevar.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Aplūkojam vietu ar numuru $1$. Ja tur stāv meitene, tad kādā no vietām ar numuriem no $2$. līdz $11$. stāv zēns (citādi meiteņu būtu vairāk par $10$). Mainot šos bērnus vietām, pirmajā vietā atradīsies zēns. Tālāk aplūkojam vietu ar numuru $2$. Ja tur stāv meitene, tad kādā no vietām ar numuriem no $3$. līdz $12$. stāv zēns. Mainot šos bērnus vietām, otrajā vietā atradīsies zēns. Tā turpinot, nevairāk kā ar $10$ maiņām iegūsim prasīto izvietojumu.

**(B)** Ja pirmajās $10$ vietās stāv meitenes, vajadzīgas vismaz $10$ maiņas, jo vienas maiņas rezultātā ne vairāk kā viens zēns var nostāties savā vietā (pirmajā desmitniekā).


# <lo-sample/> LV.NOL.1995.10.5

Dotā trijstūra malu garumi ir $a$, $b$, $c$. Pierādīt nevienādību
$$
(a+b+c)^2<4\cdot(ab+ac+bc).
$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzrakstīsim trijstūra nevienādību $|a-b|<c$ un kāpināsim to kvadrātā:

$$
a^2-2ab+b^2<c^2.
$$

Līdzīgi iegūstam nevienādības $b^2-2bc+c^2<a^2$ un $c^2-2ac+a^2<b^2$.

Summējot šīs trīs nevienādības, iegūstam prasīto.

$$
\begin{aligned}
2a^2+2b^2+2c^2-2ab-2bc-2ac&<a^2+b^2+c^2 \quad \Leftrightarrow\\
a^2+b^2+c^2+2ab+2bc+2ac&<4(ab+bc+ac) \quad \Leftrightarrow\\
(a+b+c)^2&<4(ab+bc+ac).
\end{aligned}
$$


# <lo-sample/> LV.NOL.1995.11.1

Dots, ka $a$ un $b$ -- naturāli skaitļi un gan $3a+4b$, gan $2a+3b$ dalās ar $7$. Pierādīt, ka gan $a$, gan $b$ dalās ar $7$.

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

No tā, ka $3a+4b$ un $2a+3b$ dalās ar $7$, seko, ka $a+b=(3a+4b)-(2a+3b)$ dalās ar $7$. Līdzīgi iegūstam, ka $b=(2a+3b)-2\cdot(a+b)$ dalās ar $7$.

No vienādības $2a=(2a+3b)-3b$ seko, ka $2a$ dalās ar $7$; tātad arī $a$ dalās ar $7$.


# <lo-sample/> LV.NOL.1995.11.2

Uz tāfeles uzrakstīja $2$ naturālus skaitļus (varbūt vienādus). Pēc tam rakstīja trešo, ceturto, ... skaitli pēc šāda likuma: katrs nākošais skaitlis vienāds ar abu iepriekšējo summu. Zināms, ka kādreiz uz tāfeles parādījās skaitlis $81$. Kāds lielākais daudzums skaitļu varēja tikt uzrakstīts pirms tam?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var uzrakstīt $8$ skaitļus. Tiešām, ja pirmie skaitļi ir $3$ un $2$, tad iegūstam virkni

$$
3,\ 2,\ 5,\ 7,\ 12,\ 19,\ 31,\ 50,\ 81.
$$

Pierādīsim, ka vairāk par $8$ skaitļiem nevarēja būt uzrakstīti. Pieņemsim, ka sākumā bija uzrakstīti skaitļi $a$ un $b$, un virknē desmitais loceklis ir vienāds ar $81$. Iegūstam virkni

$$
\begin{gathered}
a,\quad b,\quad a+b,\quad a+2b,\quad 2a+3b,\\
3a+5b,\quad 5a+8b,\quad 8a+13b,\quad 13a+21b,\quad 21a+34b.
\end{gathered}
$$

Tātad $21a+34b=81$; no šejienes $34b=81-21a\le 60$. Tā kā $b$ ir naturāls skaitlis, tad jābūt $b=1$. Taču tad $21a=81-34=47 \Rightarrow a=\frac{47}{21}$, un $a$ nav naturāls skaitlis.

Iegūta pretruna.


# <lo-sample/> LV.NOL.1995.11.3

Uzzīmēt kaut vienu $9$-stūri ar īpašību: katra no $9$ taisnēm, kas satur kādu no $9$-stūra malām, krusto $9$-stūra iekšpusi.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. piem. 45.6. zīm.

![](LV.NOL.1995.11.3A.png){ width=200px }

45.6. zīm.


# <lo-sample/> LV.NOL.1995.11.4

Divas riņķa līnijas krustojas punktos $M$ un $N$. Uz vienas no tām ārpus otras ņemts punkts $K$. Taisnes $KM$ un $KN$ krusto otru riņķa līniju atbilstoši punktos $A$ un $B$ tā, ka $M$ atrodas starp $A$ un $K$, bet $N$ -- starp $B$ un $K$. Pierādīt, ka taisne $AB$ paralēla pirmās riņķa līnijas pieskarei punktā $K$.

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

Skat. 45.7. zīm.

![](LV.NOL.1995.11.4A.png){ width=200px }

45.7. zīm.

No hordas - pieskares leņķa un ievilkta leņķa īpašībām seko, ka $\angle XKN = \angle KMN$.

No riņķī ievilkta četrstūra īpašībām seko, ka $\angle KMN = 180^{\circ} - \angle AMN = \angle ABN$.

Tātad $\angle XKN = \angle ABN$, no kurienes seko taisņu $KX$ un $AB$ paralelitāte.


# <lo-sample/> LV.NOL.1995.11.5

Kādā valstī ir $n$ pilsētas ($n \ge 2$). Katras divas no tām savieno tieši viens vienvirziena ceļš. Ceļu krustpunktu ārpus pilsētām nav (izmantoti viadukti). Pierādīt, ka atradīsies tāda pilsēta, no kuras var pakāpeniski apceļot visas pārējās pilsētas, braucot tikai pa ceļiem un katrā pilsētā nonākot tieši vienu reizi (beigās nav jāatgriežas sākuma pilsētā).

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

Apgalvojumu pierādīsim ar matemātisko indukciju pēc pilsētu skaita $n$.

Bāze: $n = 2$; apgalvojums ir acīmredzams.

Induktīvā pāreja: $(k \to k+1)$. Pieņemsim, ka $k$ pilsētas sakārtotas prasītajā maršrutā:
$$
A_1 \to A_2 \to \cdots \to A_i \to A_{i+1} \to \cdots \to A_k.
$$

Aplūkosim pilsētu $A_{k+1}$.

Pieņemsim, ka no pilsētas $A_{k+1}$ iet ceļš virzienā uz $A_1$ (apzīmēsim $A_{k+1} \to A_1$). Tad pilsētu $A_{k+1}$ var pievienot ceļu virknes sākumā.

Tātad uzskatīsim, ka $A_1 \to A_{k+1}$. Ja visiem $i$ izpildās $A_i \to A_{k+1}$, tad pilsētu $A_{k+1}$ var pievienot ceļu virknes beigās. Pretējā gadījumā atradīsies tāds numurs $i$, ka $A_i \to A_{k+1}$, bet $A_{k+1} \to A_{i+1}$ (pirmā vieta, kur notiek ceļu virzienu maiņa). Tad pilsētu $A_{k+1}$ var ievietot starp pilsētām $A_i$ un $A_{i+1}$. Apgalvojums pierādīts.


# <lo-sample/> LV.NOL.1995.12.1

Vai var atrast tādu $x$, ka

$$\operatorname{ctg} x < \sin x < \cos x < \operatorname{tg} x \ ?$$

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

Ja $\operatorname{tg} x > 0$, tad arī $\operatorname{ctg} x > 0$, un tāpēc $\sin x > 0$, $\cos x > 0$. Bet tādā gadījumā $\operatorname{ctg} x = \frac{\cos x}{\sin x} > \cos x$; iegūta pretruna ar uzdevuma nosacījumiem.

Ja $\operatorname{tg} x < 0$, tad no uzdevuma nosacījumiem seko, ka $\sin x < 0$ un $\cos x < 0$; bet tādā gadījumā $\operatorname{tg} x > 0$. Pretruna.


# <lo-sample/> LV.NOL.1995.12.2

Dots, ka $n$ ir pirmskaitlis, $n > 5$. Pierādīt, ka

$$n^4 - 5n^2 + 4$$

dalās ar $45$.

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

Izteiksmi var pārveidot formā
$$
n^4-5n^2+4=(n^2-1)\cdot(n^2-4)=(n-2)\cdot(n-1)\cdot(n+1)\cdot(n+2).
$$
Viens no $5$ pēc kārtas ņemtiem skaitļiem $n-2; n-1; n; n+1; n+2$ dalās ar $5$ (bet tas nav $n$, jo $n$ ir pirmskaitlis); tāpēc reizinājums dalās ar $5$. Tā kā $n$ nedalās ar $3$, tad no diviem skaitļiem $n-2$ un $n-1$ viens dalās ar $3$; ja $n-2$ dalās ar $3$, tad arī $n+1$ dalās ar $3$; ja $n-1$ dalās ar $3$, tad arī $n+2$ dalās ar $3$. Tātad viss reizinājums dalās ar $9$. Ja skaitlis dalās ar $5$ un $9$, tad tas dalās ar $45$.


# <lo-sample/> LV.NOL.1995.12.3

Divas riņķa līnijas krustojas punktos $M$ un $N$. Tām novilktas kopējas ārējas pieskares; pieskaršanās punkti ir trapeces virsotnes. Pierādīt, ka $M$ un $N$ atrodas uz šīs trapeces viduslīnijas.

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

Skat. 45.8. zīm.

![](LV.NOL.1995.12.3A.png){ width=150px }

45.8. zīm.

Pieņemsim, ka taisne $MN$ krusto kopējo pieskari $AB$ punktā $S$. No teorēmas par hordu reizinājumu seko, ka $SA^2=SM\cdot SN$ un $SB^2=SM\cdot SN$; tātad $SA=SB$. Līdzīgi pierāda, ka $MN$ arī otru trapeces malu krusto tās viduspunktā; tātad $MN$ ir aplūkojamās trapeces viduslīnija.


# <lo-sample/> LV.NOL.1995.12.4

Kuba šķautnes garums ir $1$. Tā iekšpusē atrodas $9$ figūras, kuru tilpumu summa pārsniedz $8$. Pierādīt, ka ir tāds punkts, kas vienlaicīgi pieder visām figūrām.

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

Aplūkosim doto $9$ figūru papildinājumus (papildinājums ir tā kuba daļa, kas nepieder aplūkojamai figūrai). Doto figūru tilpumus apzīmēsim ar $F_i$, $i=1,2,\ldots,9$. Papildinājumu tilpumu summa ir
$$
(1-F_1)+(1-F_2)+\cdots+(1-F_9)=9-(F_1+F_2+\cdots+F_9)<9-8=1.
$$
Tātad atradīsies kāds punkts, kas nepieder nevienam papildinājumam, t.i. pieder visām figūrām.


# <lo-sample/> LV.NOL.1995.12.5

Kādā valstī ir $n$ pilsētas ($n \ge 2$). Katras divas no tām savieno abpusēja aviolīnija (bez nolaišanās citās pilsētās). Katra aviolīnija pieder vienai no divām kompānijām.

Pierādīt: vismaz ar vienas kompānijas aviolīnijām (neizmantojot otras pakalpojumus) var no katras pilsētas nokļūt katrā citā.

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

Apgalvojumu pierādīsim ar matemātisko indukciju pēc pilsētu skaita $n$.

Bāze: $n=2$; apgalvojums ir acīmredzams.

Induktīvā pāreja: $(k\to k+1)$. Pieņemsim, ka $k$ pilsētām $P_1, P_2,\ldots,P_k$ der kompānija $A$. Ņemsim vēl pilsētu $P_{k+1}$.

Ja to kaut ar vienu no $k$ iepriekšējām pilsētām savieno aviokompānijas $A$ reiss, tad aviokompānija $A$ der priekš visām $k+1$ pilsētām.

Ja pilsētu $P_{k+1}$ ne ar vienu no iepriekšējām $k$ pilsētām nesavieno kompānijas $A$ reiss, tad pilsētu $P_{k+1}$ ar katru no iepriekšējām $k$ pilsētām savieno otras kompānijas $B$ reiss; tādā gadījumā kompānija $B$ varēs apkalpot visas $k+1$ pilsētas.
