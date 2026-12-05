# <lo-sample/> LV.AMO.2002.5.1

Sauksim naturālu skaitli par interesantu, ja tas nesatur ciparu $0$ un tā pirmais cipars vienāds ar visu citu ciparu summu.

**(A)** kāds ir mazākais interesantais četrciparu skaitlis?

**(B)** kāds ir lielākais interesantais skaitlis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Tā kā interesants skaitlis nesatur ciparu $0$ un par pēdējiem trim cipariem četrciparu skaitlī citu noteikumu nav, tad mazākie pēdējie trīs cipari ir $111$. Pirmais cipars ir pārējo ciparu summa, tāpēc tas ir vismaz $3$. Tāpēc atbilde ir $3111$.

**(B)** Skaitlis ir lielāks, ja tajā ir vairāk ciparu. Vislielākais cipars ir $9$, to var iegūt, saskaitot ne vairāk kā $9$ ciparus, no kuriem neviens nav $0$. Tāpēc interesantā skaitlī ir ne vairāk kā $10$ ciparu. (Pirmais cipars un vēl ne vairāk kā $9$ citi). Desmit ciparu ir tikai $9111111111$. Tā arī ir atbilde.


# <lo-sample/> LV.AMO.2002.5.2

Uz galda atrodas $6$ pēc ārējā izskata vienādas monētas. Ir zināms, ka piecas no tām sver vienādi, bet sestā - vai nu tāpat, vai vairāk nekā katra no pārējām piecām. Mūsu rīcībā ir svari, uz kuriem var uzlikt jebkuru daudzumu monētu un noskaidrot to kopējo svaru. Kā ar divām svēršanām noskaidrot, cik sver katra no tām monētām, kuru svari vienādi savā starpā?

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

Ar vienu svēršanu nosver $2$ monētas, ar otru - atlikušās $4$. Apzīmē rezultātus ar attiecīgi $d$ un $t$. Ja $t=2d$, tad **katra** monēta sver $\frac{d}{2}$. Ja $t<2d$, tad atbilde ir $\frac{t}{4}$. Ja $t>2d$, tad atbilde ir $\frac{d}{2}$.

Uzdevumam iespējami daudzi atrisinājumi.


# <lo-sample/> LV.AMO.2002.5.3

Kvadrāts sastāv no $8 \times 8$ vienādām kvadrātiskām rūtiņām. Dažās rūtiņās novilkts pa vienai diagonālei. Nekādām divām novilktajām diagonālēm nav kopīga galapunkta. Kāds ir lielākais iespējamais novilkto diagonāļu skaits?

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

Zīmējumā redzams, ka var novilkt $36$ diagonāles tā, ka nekādām divām no tām nav kopīgu galapunktu.

![](LV.AMO.2002.5.3A.png){ width=150px }

Tagad pierādīsim, ka vairāk par $36$ diagonālēm novilkt nevar.

Atzīmējam punktus, kā parādīts zīmējumā. Lai arī kā mēs mēģinātu vilkt rūtiņas diagonāli, viens tās galapunkts noteikti atradīsies kādā no iezīmētajiem punktiem. Tā kā mēs nevaram novilkt nevienu tādu diagonāli, kuras abi gali ir neiezīmētos punktos, un iezīmēto punktu skaits ir $36$, tad vairāk nekā $36$ diagonāles novilkt nevar. (Ja novilktu vairāk, tad divām no tām kāds no iezīmētajiem punktiem būtu kopīgs galapunkts).


# <lo-sample/> LV.AMO.2002.5.4

Taisnstūris sastāv no $8 \times 10$ rūtiņām. Tajā jāizmitina $2$ suņi, daži kaķi un daži jēri. Katram kaķim dzīvei vajag vienu rūtiņu. Katram sunim dzīvei vajag $2 \times 2$ rūtiņu kvadrātu. Katram jēram dzīvei vajag $10$ rūtiņu lielu patvaļīgas formas apgabalu. Neviena suņa mītne ne ar malām, ne stūriem nedrīkst saskarties ne ar vienu jēra mītni. Kāds ir lielākais izvietojamais jēru daudzums?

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

Suņi aizņem $8$ rūtiņas, tātad kaķiem un jēriem paliek $72$ rūtiņas. Ja gribētu izmitināt $7$ jērus, tad kaķiem paliek $2$ rūtiņas. Ar tām acīmredzami nepietiek, lai atdalītu suņus no jēriem. Tāpēc nevar izmitināt vairāk par $6$ jēriem. Piemēru ar $6$ jēriem skat. $2$. zīm.

![](LV.AMO.2002.5.4A.png){ width=200px }


# <lo-sample/> LV.AMO.2002.5.5

Kāds ir mazākais naturālais skaitlis $n$ ar īpašību: skaitļi $n$ un $2n$ pa abiem satur katru ciparu tieši vienu reizi?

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

Ja $n$ būtu $\leq 4$ vai $\geq 6$ cipari, tad $n$ un $2n$ kopā būtu attiecīgi $\leq 9$ vai $\geq 12$ cipari - pretruna. Tāpēc $n$ un $2n$ ir $5$ cipari. Meklēsim $n$, kas sākas ar $1$. Ja $n$ saturētu $0$, tad arī $2n$ šajā pašā šķirā saturētu $0$ (ja uz šo šķiru nenotiek pārnesums) vai $1$ (ja uz šo šķiru notiek pārnesums), un cipari atkārtotos. Tātad $n$ nulli nesatur. Ja $n$ otrais cipars būtu $2$, tad $2n$ pirmais cipars arī būtu $2$ - pretruna. Tāpēc $n$ otrais cipars ir **vismaz $3$** un $n$ trešais cipars ir **vismaz $4$**.

Pieņemsim, ka $n=134\ldots$ Tad $n$ ceturtais un piektais cipars ir $\geq 5$, un tātad $2n$ trešais cipars ir vismaz $9$, jo uz attiecīgo šķiru notiek pārnesums; tātad šis cipars ir $9$. Tātad $n \geq 134\ldots$, un minimālajam $n$ $2n=269\ldots$. No atlikušajiem cipariem $0;\ 5;\ 7;\ 8$ tikai $5$ var būt $n$ pēdējais cipars; tad $2n$ beidzas ar $0$. Pārbaudot abas iespējas ievietot $7$ un $8$, redzam, ka jābūt $n=13485$; tad $2n=26970$. Tātad mazākais $n$ ir $\mathbf{13485}$.


# <lo-sample/> LV.AMO.2002.6.1

Šodien pulkst. $12^{00}$ divi pulksteņi ar parastu ciparnīcu rādīja pareizu laiku. Pirmais pulkstenis katru dienu steidzas par $4$ minūtēm; otrais pulkstenis katru dienu atpaliek par $8$ minūtēm. Pēc cik dienām pirmo reizi pulkst. $12^{00}$ abi pulksteņi atkal rādīs pareizu laiku?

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

Lai pirmais pulkstenis $12^{00}$ rādītu pareizu laiku, tam "jāiedzen" $12,\ 24,\ 36\ldots$ stundas. Tas notiek ik pēc $\frac{12 \cdot 60}{4}=180$ dienām. Pēc $180$ dienām otrais pulkstenis būs atpalicis par $\frac{180 \cdot 8}{60}=24$ stundām, tātad arī rādīs pareizu laiku. Tātad atbilde ir "$180$ dienas".


# <lo-sample/> LV.AMO.2002.6.2

Uzzīmējiet

**(A)** četrus trijstūrus,

**(B)** četrus četrstūrus,

**(C)** četrus **vienādus** sešstūrus kuru malas iet pa rūtiņu līnijām

tā, lai katrai figūrai būtu vismaz $1$ mm gara kopēja robeža ar trim pārējām.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. $3.$ zīm. Par derīgiem tiek uzskatīti tie atrisinājumi, kuros figūras savā starpā nepārklājas.

![](LV.AMO.2002.6.2A.png){ width=450px }


# <lo-sample/> LV.AMO.2002.6.3

Autobusā brauca $60$ skolēni. Lai kurus $5$ skolēnus no tiem izvēlētos, vismaz $3$ no izvēlētajiem mācās vienā skolā. Pierādīt, ka vismaz $30$ no autobusā braucošajiem skolēniem mācās vienā skolā.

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

Ja autobusā ir tikai vienas skolas pārstāvji, viss skaidrs. Ja autobusā ir divu skolu pārstāvji, tad vismaz vienu skolu pārstāv $\geq \frac{60}{2}=30$ skolēni. Ja autobusā ir triju skolu pārstāvji, tad nevar būt, ka vairāk nekā vienu skolu pārstāv $>1$ skolēns; pretējā gadījumā, izvēloties $5$ skolēnus $A$, $A$, $B$, $B$, $C$, iegūtu pretrunu. Tātad divas skolas pārstāv pa $1$ skolēnam, vienu - $58$ skolēni. Beidzot, ja autobusā ir $\geq 4$ skolu pārstāvji, tad, izvēloties pa vienam skolēnam no četrām un piekto - patvaļīgi, iegūstam pretrunu ar uzdevumā doto; tātad tā nevar būt. Visi gadījumi apskatīti.


# <lo-sample/> LV.AMO.2002.6.4

Kvadrātā, kas sastāv no $4 \times 4$ rūtiņām, ierakstīti visi naturālie skaitļi no $5$ līdz $20$ (skat. 1. zīm., kur vienādi cipari aizstāti ar vienādiem burtiem, bet dažādi - ar dažādiem). Bez tam visās rindās un kolonnās ierakstīto skaitļu summas ir savā starpā vienādas. Kurš cipars ar kuru burtu aizstāts?

![](LV.AMO.2002.6.4.png){ width=250px }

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

Tā kā $5+6+\ldots+20=200$ un $200:4=50$, tad katrā rindā un katrā kolonnā ierakstīto skaitļu summa ir $50$. Tā kā cipars $1$ sastopams visvairāk, tad $\mathbf{Z=1}$; tāpēc $ND=20$, tātad $\mathbf{N=2}$ un $\mathbf{D=0}$. Cipari $3$ un $4$ katrs parādās tikai vienreiz, tāpēc $A$ un $E$ ir $3$ un $4$, tātad $A+E=7$. No $2.$ rindas $G+C+A=20$; no $4.$ rindas $D+G+F+E=20$. Saskaitot $2G+(A+E)+(C+D+F)=40$. Bet no $3.$ kolonnas $2C+2F=30$, tātad $C+F=15$. Tāpēc ($D=0$) $2G+15+7=40$ un $\mathbf{G=9}$. Tagad no $1.$ kolonnas $K+B=11$, tāpēc no $1.$ rindas $\mathbf{F=8}$. No $4.$ rindas $\mathbf{E=3}$; tāpēc $\mathbf{A=4}$. No $3.$ kolonnas $\mathbf{C=7}$. Burtiem $B$ un $K$ atliek vērtības $5$ un $6$; abas iespējas der. **Nepieciešama pārbaude.**

![](LV.AMO.2002.6.4A.png){ width=250px }


# <lo-sample/> LV.AMO.2002.6.5

Karnevāla zālē karājas $10$ lampas. Andrim dažas no tām jāsavieno ar vītnēm tā, lai katra vītne savienotu tieši $2$ lampas un no katras lampas "izietu" tieši $3$ vītnes.

Jānim pēc tam būs jānokrāso katra vītne balta, zaļa vai sarkana. Vai, neko nezinot par Jāņa nodomiem, Andris var panākt, ka vismaz no vienas lampas noteikti "iziet" vismaz divas vienādi nokrāsotas vītnes?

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

Andris var savienot lampas, kā parādīts $4.$ zīm.

![](LV.AMO.2002.6.5A.png){ width=300px }

Pieņemsim, ka Jānis izjauc Andra ieceri. Varam uzskatīt, ka $AB\sim b$, $AC\sim z$, $AD\sim s$. Lai no $C$ izietu visas trīs krāsas, $CB$ un $CD$ ir viena $b$, otra $s$; lai no $B$ un $D$ izietu trīs krāsas, jābūt $CB\sim s$ un $CD\sim b$. Bet tad jābūt $BE\sim z$ un $DE\sim z$ - pretruna.


# <lo-sample/> LV.AMO.2002.7.1

Vai 2.zīm. ir attēloti funkciju grafiki?

![](LV.AMO.2002.7.1.png){ width=350px }

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.2002.7.2

Trijstūrī $ABC$ punkti $K$ un $M$ atrodas uz malas $AC$, pie tam $M$ ir $AC$ viduspunkts. Ir zināms, ka $BM=3$, $AK=1$, $MC=2$ un $\angle BMC=120^{\circ}$.

Pierādīt, ka $AB=BK$.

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

Atliekam uz taisnes $AC$ nogriezni $AS=1$; tad $MS=3=MB$. Tā kā $\angle AMB=180^{\circ}-120^{\circ}=60^{\circ}$, tad $\Delta SMB$ ir vienādsānu ar virsotnes leņķi $60^{\circ}$, tātad vienādmalu. Tāpēc $BS=BM$. Tā kā $SA=1=MK$ un $\angle BSA=\angle BMK$, tad $\Delta BSA=\Delta BMK$, no kā seko vajadzīgais.

![](LV.AMO.2002.7.2A.png){ width=250px }


# <lo-sample/> LV.AMO.2002.7.3

Plaknē doti $6$ punkti. Daži no tiem savienoti ar taisnes nogriežņiem. No katra punkta iziet vismaz $3$ nogriežņi. Pierādīt, ka no novilktajiem nogriežņiem var izvēlēties $3$ tādus, kam visi $6$ galapunkti ir dažādi.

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

Apskatām vienu nogriezni; apzīmējam to ar $AB$. Ņemam trešo punktu $C$. No $C$ iziet vismaz viens nogrieznis, kas neiet ne uz $A$, ne uz $B$; apzīmēsim šo nogriezni ar $CD$.

![](LV.AMO.2002.7.3A.png){ width=550px }

Ja divi atlikušie punkti $E$ un $F$ arī savienoti ar nogriezni, viss kārtībā. Ja tā nav, tad katrs no punktiem $E$ un $F$ ir savienots ar vismaz trim no punktiem $A$, $B$, $C$, $D$; tātad katrs no $E$ un $F$ ir savienots vai nu ar $A$ un $B$, vai $C$ un $D$. Ja $E$ un $F$ abi ir savienoti ar $A$ un $B$ (vai abi ar $C$ un $D$), skat. 8. zīm.; ja tā nav, skat. 9. zīm.

8. zīm. gadījumā vajadzīgie nogriežņi ir $AE$, $BF$, $CD$. 9. zīm. gadījumā jābūt vēl nogrieznim $EC$ vai $ED$. Ja ir $EC$, tad vajadzīgie nogriežņi ir $AB$, $EC$, $FD$. Otru iespēju apskata līdzīgi.


# <lo-sample/> LV.AMO.2002.7.4

Divi spēlētāji pamīšus raksta uz tāfeles pa vienam naturālam skaitlim no $1$ līdz $8$ ieskaitot. Nedrīkst rakstīt skaitļus, ar kuriem dalās kaut viens jau uzrakstīts skaitlis. Kas nevar izdarīt gājienu, zaudē.

Parādiet, kā tas, kas izdara pirmo gājienu, var uzvarēt.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sācējs ar 1. gājienu uzraksta $2$. Tālāk pieejami skaitļi $3;\ 4;\ 5;\ 6;\ 7;\ 8$. Sācējs tos domās sadala pāros $(5;\ 7)$, $(6;\ 8)$ un $(4;\ 3)$ un uz katru otrā spēlētāja gājienu $x$ atbild, uzrakstot skaitli, kas ir vienā pārī ar $x$. (Pārbaudiet patstāvīgi, ka šī stratēģija der!)


# <lo-sample/> LV.AMO.2002.7.5

Kādu lielāko daudzumu dažādu naturālu skaitļu, kas nepārsniedz $100$, var izvēlēties tā, lai nekādu divu izvēlēto skaitļu starpība nebūtu ne $3$, ne $4$, ne $7$?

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

Var izvēlēties $30$ skaitļus $1;\ 2;\ 3;\ 11;\ 12;\ 13;\ 21;\ 22;\ 23;\ \ldots;\ 91;\ 92;\ 93$. Viena trijnieka ietvaros starpības ir mazākas par $3$, bet starp dažādiem trijniekiem tās ir vismaz $8$.

Pierādīsim, ka no $10$ pēc kārtas ņemtiem skaitļiem var izvēlēties augstākais $3$. Tad būs pierādīts, ka $30$ ir lielākais iespējamais daudzums.

Viegli saprast, ka no ar vienu burtu apzīmētiem skaitļiem virknē $ABCABCXABC$ drīkst izvēlēties augstākais vienu. Tātad, lai izvēlētos $4$ skaitļus, **noteikti** jāizvēlas ceturtais no beigām; simetrijas pēc jāizvēlas arī ceturtais no sākuma. Bet šo abu skaitļu starpība ir $3$.


# <lo-sample/> LV.AMO.2002.8.1

Vienādojumam $x^2 - |p|x + |q| = 0$ ir $2$ dažādas saknes. Cik dažādu sakņu var būt vienādojumam $x^4 - |p|x^2 + |q| = 0$?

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

Tā kā $|p| \geq 0$ un $|q| \geq 0$, tad pēc Vjeta teorēmas dotā vienādojuma saknes ir pozitīvas vai $0$. Ja tās ir $x_1>0$ un $x_2>0$, tad otrajam vienādojumam saknes ir $\pm \sqrt{x_1}$ un $\pm \sqrt{x_2}$, kopskaitā $4$. Ja $x_1=0$ vai $x_2=0$, tad ir $3$ dažādas saknes. Nepieciešami piemēri, kas parāda, ka šie varianti tiešām iespējami.


# <lo-sample/> LV.AMO.2002.8.2

Andrim vajadzēja sareizināt divus dažādus divciparu skaitļus. Izklaidības pēc viņš tos vienkārši uzrakstīja vienu otram galā. Iegūtais četrciparu skaitlis izrādījās $3$ reizes lielāks par reizinājumu, kuru Andrim vajadzēja iegūt. Kādu četrciparu skaitli Andris uzrakstīja?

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

Apzīmējam divciparu skaitļus ar $x$ un $y$. Tad $\overline{xy}=100x+y$, un iegūstam $100x+y=3xy$. Tātad $y$ dalās ar $x$, $y=kx$. Tā kā $x$ un $y$ abi ir divciparu skaitļi, tad $1 \leq k \leq 9$. Iegūstam $100x+kx=3kx^2$, $100+k=3kx$. Tātad $100+k$ dalās ar $3$ un der $k=2;\ 5;\ 8$. Ievietojot un parēķinot $x$, redzam, ka der tikai $k=2$, $x=17$, $y=34$. Tātad Andris uzrakstīja skaitli $1734$.


# <lo-sample/> LV.AMO.2002.8.3

Par Fibonači skaitļiem sauc skaitļus $1;\ 2;\ 3;\ 5;\ 8;\ \ldots$ (katru nākošo iegūst, saskaitot divus iepriekšējos).

Vai var pastāvēt vienādība $a+b=c+d$,

ja $a$, $b$, $c$, $d$ ir dažādi Fibonači skaitļi?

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

Pieņemsim, ka $d$ - lielākais no šiem skaitļiem. Apzīmēsim ar $x$ un $y$ tos Fibonači skaitļus, kuru summa ir $d$: $x+y=d$. Skaidrs, ka $a+b \leq x+y$, jo Fibonači skaitļu virkne ir augoša. Tātad $a+b \leq d$ un $a+b<c+d$, jo $c>0$.


# <lo-sample/> LV.AMO.2002.8.4

Izliektā piecstūrī $ABCDE$ zināms, ka

$\angle A = \angle C = \angle E = 90^{\circ}$, $AB = BC$ un $CD = DE$.

Aprēķināt $\angle ACE$.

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

Pagarinām $CB$ un $CD$ līdz krustpunktiem $F$ un $G$ ar $AE$. No pazīmes $hk$ seko $\Delta FCD = \Delta FED$ un $\Delta GCB = \Delta GAB$.

![](LV.AMO.2002.8.4A.png){ width=350px }

Varam apzīmēt $\angle CFD=\angle EFD=\alpha$ un $\angle CGB=\angle AGB=\beta$. Vienādsānu trijstūros $CGA$ un $CFE$ bisektrises ir arī augstumi, tāpēc $GB \perp AC$ un $FD \perp EC$. Tāpēc $\angle DCE=\alpha$ (un arī $\angle DEC=\alpha$) un $\angle BCA=\beta$ (un arī $\angle BAC=\beta$). Novelkam $CH \perp FG$. Iekšējo šķērsleņķu vienādības dēļ $\angle ACH=\beta$ un $\angle ECH=\alpha$. Iegūstam $2\alpha+2\beta=\angle BCD=90^{\circ}$, tātad $\angle ACE=\alpha+\beta=45^{\circ}$.


# <lo-sample/> LV.AMO.2002.8.5

Uz katras no divām papīra lapām uzrakstīti pa $n$ naturāliem skaitļiem; visi $2n$ skaitļi ir dažādi.

Katras lapas otrā pusē uzrakstīja visas summas, kuras iegūst, saskaitot uz šīs lapas sākotnēji uzrakstītos skaitļus pa pāriem (nevienu skaitli pašu ar sevi nesaskaitīja). Pirmās lapas otrajā pusē ieguva precīzi tādus pašus skaitļus kā otrās lapas otrajā pusē.

Vai tas ir iespējams, ja

**(A)** $n=3$,

**(B)** $n=4$,

**(C)** $n=8$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** nē. Pieņemsim, ka uz vienas lapas bija $x<y<z$, uz otras $a<b<c$. Mazākās summas pa $2$ ir $x+y$ un $a+b$, tāpēc $x+y=a+b$. Līdzīgi $y+z=b+c$ (lielākās summas), tātad arī $x+z=a+c$.

No šejienes viegli iegūt $x=a$, $y=b$, $z=c$ - pretruna.

**(B)** jā; piemēram, uz vienas lapas skaitļi $1;\ 4;\ 6;\ 7$, uz otras - skaitļi $2;\ 3;\ 5;\ 8$.

**(C)** pieņemsim, ka $x_1;\ x_2;\ \ldots;\ x_n$ un ka $y_1;\ y_2;\ \ldots;\ y_n$ ir divi skaitļu komplekti, kas apmierina uzdevuma prasības. Izvēlamies $M$ - tik lielu skaitli, ka visi $x_1+M;\ x_2+M;\ \ldots;\ x_n+M;\ y_1+M;\ y_2+M;\ \ldots;\ y_n+M$ pārsniedz visus $x_1;\ x_2;\ \ldots;\ x_n;\ y_1;\ y_2;\ \ldots;\ y_n$. Viegli pārbaudīt, ka $2n$ skaitļu komplekti $x_1;\ x_2;\ \ldots;\ x_n;\ y_1+M;\ y_2+M;\ \ldots;\ y_n+M$ un $y_1;\ y_2;\ \ldots;\ y_n;\ x_1+M;\ x_2+M;\ \ldots;\ x_n+M$ arī apmierina uzdevuma prasības. Tātad arī uz **(C)** jautājumu atbilde ir "jā".


# <lo-sample/> LV.AMO.2002.9.1

Dots, ka $q_1 q_2<0$. Pierādīt, ka vismaz vienam no vienādojumiem $x^2+p_1x+q_1=0$ un $x^2+p_2x+q_2=0$ ir divas dažādas saknes.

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

No dotā seko, ka vai nu $q_1<0$, vai $q_2<0$. Attiecīgā vienādojuma diskriminants ir pozitīvs.


# <lo-sample/> LV.AMO.2002.9.2

Pierādīt, ka katru trijstūri var sagriezt $5$ vienādsānu trijstūros.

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

Šķirojam $2$ gadījumus:

**(A)** trijstūris nav vienādmalu. Varam pieņemt, ka $AB>AC$ (skat. 11. zīm.) Atliekam $AM=AC$, tad $\Delta CAM$ ir vienādsānu (un tāpēc $\angle CMA$ ir šaurs, tātad $\angle CMB$ ir plats). Novelkam $MH\perp BC$ un katru no taisnleņķa trijstūriem $CHM$ un $BHM$ ar mediānu pret hipotenūzu sadalām divos vienādsānu trijstūros;

**(B)** trijstūris ir regulārs; skat. 12. zīm. Tam, ka augšējais trijstūris ir vienādsānu, vajadzīgs pierādījums.

![](LV.AMO.2002.9.2A.png){ width=200px } ![](LV.AMO.2002.9.2B.png){ width=90px }


# <lo-sample/> LV.AMO.2002.9.3

Dots, ka $x$, $y$, $z$ - naturāli skaitļi un katrs no skaitļiem $xy-z$, $xz-y$ un $yz-x$ dalās ar $3$. Pierādīt, ka $x^2+y^2+z^2$ dalās ar $3$.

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

No dotā seko, ka $z(yx-z)+y(xz-y)+x(yz-x)=3xyz-(x^2+y^2+z^2)$ dalās ar $3$. No šejienes seko vajadzīgais.


# <lo-sample/> LV.AMO.2002.9.4

Pieciem vienādiem kubiem katram uz vienas skaldnes uzrakstīts burts $A$. Kubi sākotnēji novietoti uz līdzena galda tā, kā parādīts 1. zīm. (skats no augšas). Kubus var pārvietot, vienīgi pārveļot pāri kādai no šķautnēm, ar kurām tie pieskaras galda virsmai. Pēc vairākām pārvelšanām kubi ieņem tādu stāvokli, kāds parādīts 2. zīm. (nogriežņi $XY$ un $UV$ ir paralēli savā starpā). Kurā vietā šajā rindā atrodas tas kubs, kas sākumā atradās centrā?

![](LV.AMO.2002.9.4.png){ width=350px }

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sadalīsim plakni rūtiņu režģī tā, ka rūtiņa vienāda ar kuba skaldni. Iekrāsosim rūtiņas šaha galdiņa secībā tā, ka centrālais kubs sākumā stāv uz melnas rūtiņas.

**1. lemma.** Pēc pāra skaita gājieniem kubs atrodas uz tās pašas krāsas rūtiņas, kur sākumā, bet pēc nepāra skaita gājieniem - uz pretējas krāsas rūtiņas.

Tas ir acīmredzams.

**2. lemma.** Ja kubs no stāvokļa ![](LV.AMO.2002.9.4A.png){ width=30px } pārgājis stāvoklī ![](LV.AMO.2002.9.4B.png){ width=30px }, tad tas izdarījis nepāra skaitu gājienu; ja pārgājis stāvoklī ![](LV.AMO.2002.9.4C.png){ width=30px }, tad tas izdarījis pāra skaitu gājienu.

Šo lemmu pierādīsim vēlāk.

Sauksim klucīšus par centrālo un malējo atkarībā no to sākuma pozīcijas un par 1., 2., 3., 4., 5. atkarībā no to beigu pozīcijas (no kreisās uz labo).

2. kubs saskaņā ar 2. lemmu izdarījis nepāra skaitu gājienu. Ja 2. kubs būtu centrālais, tad 2. rūtiņa būtu balta. Tad 1. rūtiņa būtu melna, un uz to nonācis kāds no malējiem kubiem (no baltas rūtiņas!); 1. un 2. lemma kopā dod pretrunu. Tātad 2. kubs nav centrālais; tātad tas ir malējais, un no lemmām seko, ka 2. rūtiņa ir melna, jo uz 2. rūtiņu pārgājis malējais kubs no baltas rūtiņas. Ir vēl tikai viena cita melna rūtiņa - 4. rūtiņa. Centrālais kubs no ![](LV.AMO.2002.9.4D.png){ width=30px } pārgājis uz ![](LV.AMO.2002.9.4E.png){ width=30px }, tātad izdarījis pāra skaitu gājienu, tātad nonācis melnā rūtiņā; **tātad centrālais kubs ir 4. kubs.**

Atliek pierādīt 1. lemmu.

![](LV.AMO.2002.9.4F.png){ width=100px }

Iezīmēsim kubā $4$ virsotnes (skat. 13. zīm.) Ja skats no augšās ir ![](LV.AMO.2002.9.4G.png){ width=30px }, tad iezīmētajām virsotnēm augšējā skaldnē jābūt konfigurācijā ![](LV.AMO.2002.9.4H.png){ width=30px }. Bet ar katru gājienu ![](LV.AMO.2002.9.4I.png){ width=30px } mainās par ![](LV.AMO.2002.9.4J.png){ width=30px } un atpakaļ. No šejienes seko 1. lemma.


# <lo-sample/> LV.AMO.2002.9.5

Ap apaļu galdu sēž $n$ rūķīši, kam pēc kārtas piešķirti numuri $1;\ 2;\ \ldots;\ n$. Sākumā pirmajam rūķītim ir par vienu dālderi vairāk nekā otrajam, otrajam - par vienu dālderi vairāk nekā trešajam, ..., $(n-1)$-am - par vienu dālderi vairāk nekā $n$-tajam.

Pirmais rūķītis iedod $1$ dālderi otrajam. Pēc tam otrais iedod $2$ dālderus trešajam. Pēc tam trešais iedod $3$ dālderu ceturtajam utt. (**Katrā** nākošajā reizē tiek dots viens dālderis vairāk nekā iepriekšējā.) Tā turpina, kamēr iespējams (varbūt "apriņķojot" galdu vairāk nekā vienu reizi). Kad process beidzās, izrādījās, ka vienam no rūķīšiem bija tieši $6$ reizes vairāk naudas nekā vienam no viņa kaimiņiem. Cik bija rūķīšu un cik naudas sākumā viņiem bija? (Dālderi sīkāk nedalās.)

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka sākumā $n$-tajam rūķītim ir $x$ dālderi. Tad $(n-1)$-am ir $x+1$, $(n-2)$-am ir $x+2,\ldots$, $1$-am $n+x-1$ dālderis; naudas daudzumus izsaka virkne

$$n+x-1,\ n+x-2,\ n+x-3,\ \ldots,\ x+2,\ x+1,\ x$$

Pēc 1. apļa naudas daudzumi ir

$$2n+x-2,\ n+x-3,\ n+x-4,\ \ldots,\ x+1,\ x,\ x-1$$

Pēc 2. apļa naudas daudzumi ir

$$3n+x-3,\ n+x-4,\ n+x-5,\ \ldots,\ x,\ x-1,\ x-2$$

Process beigsies brīdī, kad naudas daudzumi būs

$$x+(x+1)(n-1),\ n-2,\ n-3,\ \ldots,\ 2,\ 1,\ 0$$

Skaidrs, ka vienīgi 1. rūķītim var būt $6$ reizes vairāk naudas nekā kaimiņam, jo $n-2;\ n-3;\ \ldots;\ 1;\ 0$ ir pēc kārtas ņemti naturāli skaitļi. Tāpēc $x+(x+1)(n-1)=6(n-2)$, no kurienes $x=5-\frac{11}{n}$. Tā kā $x$ - naturāls skaitlis, tad $n=1$ vai $n=11$. Pēc uzdevuma jēgas nevar būt $n=1$.

Tāpēc **$n=11$** un **$x=4$**.

**Piezīme.** Šis risinājums neder, ja $x=0$ (nevar tikt izpildīts pat pirmais aplis). Tad process sākas ar $n-1;\ n-2;\ n-3;\ \ldots;\ 1;\ 0;\ n-1$. Viegli redzēt, ka tā nevar būt, jo neviens skaitlis nevar būt $11$ reizes lielāks par savu kaimiņu.


# <lo-sample/> LV.AMO.2002.10.1

Vai noteikti $x+\frac{1}{x}>y+\frac{1}{y}$, ja

**(A)** $x>y>0$,

**(B)** $x>y>1$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** nē; piemēram, $x=1$ un $y=\frac{1}{10}$.

**(B)** jā, jo $x+\frac{1}{x}-\left(y+\frac{1}{y}\right)=(x-y)-\frac{x-y}{xy}=(x-y)\left(1-\frac{1}{xy}\right)>0$.


# <lo-sample/> LV.AMO.2002.10.2

Volejbola svētkos piedalās $36$ komandas. Dažu pirmo dienu laikā tika izspēlētas $24$ spēles, pie tam katra komanda piedalījās vismaz vienā no tām.

Pierādīt, ka starp izspēlētajām spēlēm var izvēlēties $12$ tādas, kurās kopā piedalījušās $24$ dažādas komandas.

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

Apzīmēsim ar $n$ lielāko skaitu spēļu, kuras var izvēlēties no jau izvēlētajām tā, ka tajās piedalīsies $2n$ dažādas komandas. Tad nekādas divas no pārējām $36-2n$ komandām savā starpā nav spēlējušas (skaitļa $n$ maksimalitātes dēļ). Tā kā katra no šīm $36-2n$ komandām vismaz vienreiz ir spēlējusi, tad ir notikušas vēl **vismaz** $36-2n$ citas spēles bez jau minētajām $n$. Tāpēc $n+(36-2n)\leq 24$, no kurienes $n\geq 12$, k.b.j.


# <lo-sample/> LV.AMO.2002.10.3

Katrs naturāls skaitlis nokrāsots vienā krāsā. Ir zināms: ja divu naturālu skaitļu starpība ir pirmskaitlis, tad tie ir nokrāsoti dažādās krāsās. Kāds ir mazākais iespējamais krāsu skaits?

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

Tā kā visas starpības starp $4$ skaitļiem $1;\ 3;\ 6;\ 8$ ir pirmskaitļi, tad vajag vismaz $4$ krāsas. Ja mēs nokrāsosim skaitļus periodiski ar periodu $4$:

$a\ b\ c\ d\ a\ b\ c\ d\ a\ b\ c\ d\ a\ \ldots$, tad starpība starp katriem diviem vienādi nokrāsotiem skaitļiem dalās ar $4$, tātad nav pirmskaitlis.


# <lo-sample/> LV.AMO.2002.10.4

Trijstūrī $ABC$ dots, ka $\angle ABC=60^{\circ}$. Uz malas $AB$ ņemts punkts $M$ un uz malas $BC$ ņemts punkts $N$ tā, ka $AM=MN=NC$ (ne $M$, ne $N$ nav $\Delta ABC$ virsotne.) Pierādīt, ka $AN$ un $CM$ krustojas $\Delta ABC$ apvilktās riņķa līnijas centrā.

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

![](LV.AMO.2002.10.4A.png){ width=200px }

Skat. $14.$ zīm. Tā kā $\angle MON=\angle AOC$, tad $\alpha+\beta=\gamma+\delta$. Bet $(\alpha+\beta)+(\gamma+\delta)=\angle A+\angle C=180^{\circ}-60^{\circ}=120^{\circ}$. Tāpēc $\alpha+\beta=\gamma+\delta=60^{\circ}$. Tātad $\angle MON=120^{\circ}$ un ap $MBNO$ var apvilkt riņķa līniju.

Tāpēc (skat $15.$ zīm.)

![](LV.AMO.2002.10.4B.png){ width=150px }

$\angle MBO=\angle MNO$ un $\angle NBO=\angle NMO$. Tātad $\Delta AOB$ un $\Delta BOC$ ir vienādsānu, no kurienes $AO=BO=CO$, k.b.j.


# <lo-sample/> LV.AMO.2002.10.5

Ja uz tāfeles uzrakstīti polinomi $f$ un $g$, tad tur drīkst uzrakstīt arī polinomus $f+g$, $f-g$, un $f\cdot g$. Vai var iegūt uz tāfeles polinomu $x$, ja sākotnēji uzrakstīti

**(A)** $x^2+x$ un $x^2+2$,

**(B)** $2x^2+x$ un $2x$,

**(C)** $x^2+x$ un $x^2-2$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** nevar. Pie $x=2$ abu sākotnējo polinomu vērtības dalās ar $3$, tāpēc ar $3$ jādalās arī visu iegūstamo polinomu vērtībām. Bet $x$ nedalās ar $3$, ja $x=2$.

**(B)** nevar. Pretrunu iegūst pie $x=\frac{1}{2}$ (vērtības iegūstamajiem polinomiem ir veseli skaitļi).

**(C)** var. Ja $x^2+x=f$ un $x^2-2=g$, tad $x=(f-g)(f-g)+2g-3f$.


# <lo-sample/> LV.AMO.2002.11.1

Kāds mazākais daudzums no skaitļiem $a$, $b$, $c$, $d$ var būt $0$, ja zināms, ka $a(bc+cd+bd)=b(ac+ad-cd)=c(ad+ab-bd)=d(ab+ac-bc)=0$?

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

Ja $a=b=0$ un $c\neq 0$, $d\neq 0$, vienādības izpildās. Ja **neviens** no $a$, $b$, $c$, $d$ nav $0$, tad

$$bc+cd+bd=0 \quad (1)$$

$$ac+ad-cd=0 \quad (2)$$

$$ad+ab-bd=0 \quad (3)$$

$$ab+ac-bc=0 \quad (4)$$

Dalot $(1)$ ar $bcd$, $(2)$ ar $acd$, $(3)$ ar $abd$ un $(4)$ ar $abc$, saskaitot trīs pēdējās iegūtās vienādības un ievietojot pirmo iegūto, iegūstams $-\frac{3}{a}=0$; tā ir pretruna.

Ja $a=0$, iegūstam $-bcd=0$, tātad vēl kādam mainīgajam jābūt $0$. Ja $b=0$, $c=0$, vai $d=0$, spriedums līdzīgs.

Tātad mazākais nuļļu skaits starp $a$, $b$, $c$, $d$ ir $2$.


# <lo-sample/> LV.AMO.2002.11.2

Dots, ka nenegatīvu skaitļu $x_1$, $x_2$, $x_3$, $\ldots$, $x_n$ summa ir $1$. Atrast izteiksmes $x_1^2x_2+x_2^2x_3+\ldots+x_{n-1}^2x_n+x_n^2x_1$ lielāko iespējamo vērtību, ja

**(A)** $n=2$,

**(B)** $n=3$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**Atbilde:** $\frac{1}{4}$, ja $n=2$; $\frac{4}{27}$, ja $n=3$.

**(A)** ja $n=2$, tad apskatāmā summa ir

$$x_1^2\cdot x_2+x_1\cdot x_2^2=x_1\cdot x_2\cdot (x_1+x_2)=2\cdot x_1\cdot x_2\cdot \frac{x_1+x_2}{2}$$

Reizinātāju $x_1$; $x_2$; $\frac{x_1+x_2}{2}$ summa ir $\frac{3}{2}$, tātad konstanta; tāpēc reizinājums ir lielākais, ja tie ir vienādi. Tas notiek pie $x_1=x_2=\frac{1}{2}$, no kurienes arī iegūstam prasīto vērtību.

**(B)** varam uzskatīt, ka $x_2$ ir "vidējais" no skaitļiem $x_1$; $x_2$; $x_3$, t.i., vai nu $x_1\leq x_2\leq x_3$, vai arī $x_3\leq x_2\leq x_1$. Abos gadījumos $(x_2-x_1)(x_2-x_3)\leq 0\leq x_1x_2$, tāpēc $x_1^2x_2+(x_2-x_1)(x_2-x_3)x_3\leq x_1^2x_2+x_1x_2x_3$.

No šejienes

$$x_1^2x_2+x_2^2x_3+x_3^2x_1\leq x_1^2x_2+2x_1x_2x_3+x_2x_3^2=x_2(x_1+x_3)^2=x_2(1-x_2)^2=4\cdot x_2\cdot \frac{1-x_2}{2}\cdot \frac{1-x_2}{2}.$$

Trīs pēdējo reizinātāju summa ir konstanta, tāpēc reizinājums ir lielākais tad, kad tie ir vienādi; tas notiek pie $x_2=\frac{1}{3}$, un tad izteiksmes vērtība ir $\frac{4}{27}$. Tādu vērtību dotā izteiksme sasniedz, piemēram, ja $x_1=\frac{2}{3}$; $x_2=\frac{1}{3}$; $x_3=0$.


# <lo-sample/> LV.AMO.2002.11.3

Zināms, ka naturāls skaitlis $n$ dalās ar pirmskaitli $p$ un $p>\sqrt{n}$. Pierādīt, ka ne $n-1$, ne $n^3-1$ nav divu tādu naturālu skaitļu reizinājums, kuru starpība ir $2$.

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

Pieņemsim, ka $n-1=(x-1)(x+1)$. Tad $n=x^2$. Tāpēc **visi** pirmskaitļi $p$, ar kuriem dalās $n$, ir arī $x$ dalītāji; bet tad $p\leq x=\sqrt{n}$ - pretruna.

Līdzīgi, ja $n^3-1=(x-1)(x+1)$, tad $n^3=x^2$.

No sadalījuma pirmreizinātājos seko, ka $x=y^3$, $y\in \mathbb{N}$. Tad $n^3=y^6$, $n=y^2$ un iegūstam pretrunu kā iepriekš.


# <lo-sample/> LV.AMO.2002.11.4

Dots, ka $ABCDEF$ ir riņķī ievilkts regulārs sešstūris, bet $P$ - patvaļīgs šī riņķa iekšējs punkts. Novilkti nogriežņi $PA$, $PB$, $\ldots$, $PF$. Pierādīt, ka riņķa daļu $PAB$, $PCD$ un $PEF$ laukumu summa vienāda ar riņķa daļu $PBC$, $PDE$ un $PFA$ laukumu summu (katru daļu norobežo viens loks un divi nogriežņi).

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

![](LV.AMO.2002.11.4A.png){ width=500px }

Punkts $P$ atrodas iekšpusē **vismaz vienam** no regulārajiem trijstūriem $MNK$ un $RST$. Varam pieņemt, ka tas ir $MNK$ iekšpusē (skat. 17. zīm.)

Apzīmējam $AB=\ldots=FA=a$. Iesvītroto figūru laukumu summa ir $\frac{a(x+y+z)}{2}$. Savukārt $x+y+z=3a\cdot \frac{\sqrt{3}}{2}$ (pierādījumu skat. vēlāk), tātad iesvītroto trijstūru laukumu summa ir $\frac{a\cdot 3a\sqrt{3}}{4}=\frac{1}{2}\left(6\cdot \frac{a^2\sqrt{3}}{4}\right)$ jeb puse no sešstūra $ABCDEF$ laukuma. Tā kā visu segmentu laukumi 16. zīm. ir vienādi, tad daļu $PAF$, $PBC$ un $PED$ laukumu summa ir puse no riņķa laukuma, k.b.j.

Fakts $x+y+z=3a\cdot \frac{\sqrt{3}}{2}$ seko no tā, ka regulārā trijstūrī iekšēja punkta attālumu summa līdz malām vienmēr vienāda ar trijstūra augstumu. Tiešām (skat. 18. zīm.)

![](LV.AMO.2002.11.4B.png){ width=200px }

$\frac{ah}{2}=L(ABC)=L(ABO)+L(BCO)+L(CAO)=\frac{ax}{2}+\frac{ay}{2}+\frac{az}{2}$, no kurienes $h=x+y+z$.

Uzdevums atrisināts.

**Piezīme:** mūsu risinājums aptver gan gadījumu kad $P$ ir sešstūra punkts, gan gadījumu, kad $P$ pieder kādam segmentam.


# <lo-sample/> LV.AMO.2002.11.5

Pasaku mežā dzīvojošie rūķīši nodibinājuši $2002$ zinātniskas biedrības. Katrā biedrībā ir tieši $40$ rūķīši. Katrām divām biedrībām var atrast tieši vienu (ne vairāk un ne mazāk) rūķīti, kas ir abu šo biedrību biedrs. Pierādīt, ka ir tāds rūķītis, kurš ir visu $2002$ biedrību biedrs.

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

Apskatīsim biedrību $B_1$ ar tās $40$ biedriem. Šai biedrībai ir kopīgi biedri ar $2001$ citu biedrību. Tā kā $40\cdot 50=2000<2001$, tad kāds $B_1$ biedrs ir arī vismaz $51$ citas biedrības biedrs; apzīmēsim šo rūķīti ar $R$.

Pieņemsim, ka $R$ nepieder kādai biedrībai $\overline{B}$, bet pieder biedrībām $B_1$, $B_2$, $\ldots$, $B_{52}$. Biedrībai $\overline{B}$ ir kopīgs biedrs $b_2$ ar $B_2$, kopīgs biedrs $b_3$ ar $B_3$ utt.

Tā kā $51>40$ ($40$ ir $\overline{B}$ biedru skaits), tad kāds $\overline{B}$ biedrs $b$ pieder divām no biedrībām $B_2$, $B_3$, $\ldots$, $B_{52}$. Bet tad šīm divām biedrībām ir kopīgi biedri $b$ un $R$ - pretruna.


# <lo-sample/> LV.AMO.2002.12.1

Pierādīt, ka $\left|\sin^3 x+\cos^4 x\right|\leq 1$ visiem reāliem $x$.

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

$\sin^3 x+\cos^4 x\leq \sin^2 x+\cos^2 x=1$ (jo $|\sin x|\leq 1$ un $|\cos x|\leq 1$) un $\sin^3 x+\cos^4 x\geq \sin^3 x\geq -1$.

Tātad $-1\leq \sin^3 x+\cos^4 x\leq 1$.


# <lo-sample/> LV.AMO.2002.12.2

Aplūkojam skaitļus $\frac{1}{2}$, $\frac{1}{3}$, $\frac{1}{4}$, $\ldots$, $\frac{1}{100}$, $\frac{1}{101}$ un aprēķinām to reizinājumus pa $2$, pa $4$, pa $6$, $\ldots$, pa $98$, pa $100$. Atrodiet visu šo reizinājumu summu.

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

Apzīmējam meklējamo summu ar $S$. Viegli redzēt, ka
$$\left(1-\frac{1}{2}\right)\left(1-\frac{1}{3}\right)\ldots\left(1-\frac{1}{100}\right)\left(1-\frac{1}{101}\right)+\left(1+\frac{1}{2}\right)\left(1+\frac{1}{3}\right)\ldots\left(1+\frac{1}{100}\right)\left(1+\frac{1}{101}\right)=2+2S.$$

Ievērojam, ka
$$\left(1-\frac{1}{2}\right)\left(1-\frac{1}{3}\right)\ldots\left(1-\frac{1}{100}\right)\left(1-\frac{1}{101}\right)=\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{3}{4}\cdot\ldots\cdot\frac{100}{101}=\frac{1}{101}$$
un
$$\left(1+\frac{1}{2}\right)\left(1+\frac{1}{3}\right)\ldots\left(1+\frac{1}{100}\right)\left(1+\frac{1}{101}\right)=\frac{3}{2}\cdot\frac{4}{3}\cdot\ldots\cdot\frac{102}{101}=51.$$
Tāpēc $2+2S=51\frac{1}{101}$ un $S=24\frac{51}{101}$.


# <lo-sample/> LV.AMO.2002.12.3

Uz trijstūra $ABC$ malām $AB$ un $BC$ kā uz pamatiem ārpus $\Delta ABC$ konstruēti vienādsānu trijstūri $AMB$ un $BNC$ ($AM=MB$ un $BN=NC$). Zināms, ka $\angle AMB+\angle BNC=180^{\circ}$ un $K$ ir malas $AC$ viduspunkts. Pierādīt, ka $\angle MNK=90^{\circ}$.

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

Papildināsim zīmējumu līdz simetriskam (skat. $19$. zīm.). Tad $MNM_1N_1$ ir paralelograms ar simetrijas centru (tātad diagonāļu krustpunktu) $K$. Ja pierādīsim, ka tas ir rombs, uzdevums būs atrisināts.

![](LV.AMO.2002.12.3A.png){ width=250px }

Skaidrs, ka mums pietiek pierādīt, ka $\angle MBN=\angle NCM_1$; tad $\Delta MBN=\Delta M_1CN$ (mlm) un tāpēc $MN=M_1N$.

Ievērojam, ka $\angle MBN=360^{\circ}-\alpha-\beta-\gamma$ un $\angle NCM_1=\alpha+\beta+180^{\circ}-\gamma$. Mums jāpierāda, ka $360^{\circ}-\alpha-\beta-\gamma=\alpha+\beta+180^{\circ}-\gamma$ jeb $\alpha+\beta=90^{\circ}$, jeb $(180^{\circ}-2\alpha)+(180^{\circ}-2\beta)=180^{\circ}$. Bet tā ir tieši uzdevumā dotā sakarība.


# <lo-sample/> LV.AMO.2002.12.4

Skaitļu virkni $a_1$, $a_2$, $a_3$, $\ldots$, veido sekojoši $a_1=0$; $a_2=1$; pie $n>2$ skaitli $a_n$ iegūst, pierakstot skaitlim $a_{n-1}$ pa labi galā skaitli $a_{n-2}$. (Piemēram, $a_3=10$; $a_4=101$, $a_5=10110$ utt.) Kādiem $n$ skaitlis $a_n$ dalās ar $11$?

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

Skaitlim $a_n$ ir $F_n$ ciparu, kur $\{F_n\}$ - Fibonači skaitļu virkne ($F_1=1$, $F_2=1$, $F_n=F_{n-1}+F_{n-2}$ pie $n\geq 3$). Tāpēc
$$a_n=10^{F_{n-2}}\cdot a_{n-1}+a_{n-2}=\left[10^{F_{n-2}}-(-1)^{F_{n-2}}\right]a_{n-1}+\left[(-1)^{F_{n-2}}a_{n-1}+a_{n-2}\right].$$

Tā kā $10^k-(-1)^k$ dalās ar $10-(-1)=11$, tad pirmā kvadrātiekava dalās ar $11$. Tāpēc $a_n$, dalot ar $11$, dod tādu pašu atlikumu kā $a_{n-2}+(-1)^{F_{n-2}}\cdot a_{n-1}$. Viegli saprast, ka Fibonači skaitļi, dalot ar $2$, dod atlikumus $1$; $1$; $0$; $1$; $1$; $0$; $\ldots$ (ar periodu $3$). Tāpēc $a_3$, $a_4$, $\ldots$, dalot ar $11$, dod tādus pašus atlikumus kā $a_1-a_2$, $a_2-a_3$, $a_3+a_4$, $a_4-a_5$, $a_5-a_6$, $a_6+a_7$, $\ldots$ (izteiksmē "$+$" un "$-$" zīmes mainās ar periodu $3$). Tā kā $a_1$ un $a_2$, dalot ar $11$, dod attiecīgi atlikumus $0$ un $1$, tad iegūstam, ka $\{a_i\}$ atlikumu virkne, dalot ar $11$, pie $i=1$; $2$; $3$; $\ldots$ ir

$\underline{0;\ 1}$; $10$; $2$; $1$; $1$; $\underline{0;\ 1}$; $\ldots$ . Tā kā $a_i$ atlikums atkarīgs no $a_{i-1}$ un $a_{i-2}$ atlikumiem un šī atkarība ir ar periodu $3$, un divi pēc kārtas ņemti atlikumi ir atkārtojušies pēc $6$ locekļiem, tad tālāk notiks tāpat. Tāpēc ar $11$ dalās virknes $1$., $7$., $13$., $\ldots$ jeb, vispārīgi runājot, **$6k+1$ -ais loceklis pie $k=0$; $1$; $2$; $\ldots$**


# <lo-sample/> LV.AMO.2002.12.5

Plaknē atzīmēti $n$ punkti, $n\geq 2$. Lielākais attālums starp diviem no tiem ir $M$, mazākais attālums starp diviem no tiem ir $m$. Pierādīt, ka $\frac{M}{m}>\frac{\sqrt{3}}{2}(\sqrt{n}-1)$.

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

Iedomāsimies, ka mums izdevies visus $n$ punktus pārklāt ar riņķi, kura rādiuss ir $R$.

Apskatīsim tam koncentrisku riņķi ar rādiusu $R+\frac{m}{2}$.

Ja mēs apvilksim ap katru no $n$ punktiem riņķi ar rādiusu $\frac{m}{2}$, tad šiem riņķiem nebūs kopēju iekšēju punktu (jo attālumi starp to centriem ir vismaz $m$) un tie atradīsies "paplašinātā" riņķa iekšpusē. Salīdzinot laukumus, iegūstam
$$\pi\cdot\left(R+\frac{m}{2}\right)^2>n\cdot\pi\cdot\left(\frac{m}{2}\right)^2$$
$$R+\frac{m}{2}>\sqrt{n}\cdot\frac{m}{2}$$
$\frac{R}{m}>\frac{1}{2}(\sqrt{n}-1)$ un tātad $\frac{R\sqrt{3}}{m}>\frac{\sqrt{3}}{2}(\sqrt{n}-1)$ ($*$)

Ja mums izdosies panākt, ka $M\geq R\sqrt{3}$, tad no ($*$) sekos vajadzīgais.

Tātad jāpierāda: $n$ punktus, starp kuriem lielākais attālums ir $M$, var iekļaut riņķī, kura rādiuss ir $\frac{M}{\sqrt{3}}$.

Iztēlojamies katrā punktā iedurtu adatu un sākotnēji visām adatām apkārt apliktu ļoti lielu riņķi. Sāksim riņķi samazināt un darīsim to tik ilgi līdz adatas vairs nepieļaus tālāku samazināšanu. Tas var notikt vairākos veidos:

a) uz riņķa robežas ir **tikai divas** adatas. Tad tas noteikti ir diametra pretējos galos (citādi riņķi varētu vēl samazināt). Tad acīmredzot $M=2R$ un tāpēc $M>R\sqrt{3}$, ko arī vajadzēja.

b) uz riņķa robežas esošās adatas ir vismaz $3$. Tad tās veido daudzstūri, **kas satur centru uz malas vai iekšpusē** (ja centrs būtu ārpusē, riņķi varētu vēl samazināt). Sadalot šo daudzstūri ar diagonālēm trijstūros, iegūstam trijstūri, kas satur centru uz malas vai iekšpusē. Ja centrs ir uz malas, tad spriež kā a) gadījumā.

![](LV.AMO.2002.12.5A.png){ width=150px }

Ja centrs ir iekšpusē, tad viens no leņķiem $AOB$, $BOC$, $COA$ ir vismaz $120^{\circ}$ (varam pieņemt, ka tas ir $\angle BOC$). Tad $BC=2R\sin\alpha\geq 2R\sin 60^{\circ}\geq R\sqrt{3}$ un $M\geq BC\geq R\sqrt{3}$, k.b.j.
