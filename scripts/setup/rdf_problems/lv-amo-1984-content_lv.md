# <lo-sample/> LV.AMO.1984.4.1

Jānis no grāmatas bija izlasījis $50$ lappuses, kad šo pašu grāmatu sāka lasīt Andris. Turpmāk Jānis katru dienu izlasīja pa $15$ lappusēm, bet Andris - pa $25$ lappusēm. Abi zēni grāmatu lasīt beidza vienlaicīgi. Cik lappušu grāmatā?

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

Ar $x$ apzīmēsim cik dienas abi zēni lasīja grāmatu. Iegūstam vienādību

$$25x=50+15x,$$

no kuras seko, ka $x=5$. Tātad grāmatā ir $125$ lappuses.


# <lo-sample/> LV.AMO.1984.4.2

Kvadrātisku rūtiņu režģī dažas virsotnes atzīmētas (sk. $20.$ zīm.). Cik ir tādu kvadrātu, kam malas paralēlas režģa līnijām un visas virsotnes atzīmētas?

![](LV.AMO.1984.4.2.png){ width=100px }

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

Skaitīsim kvadrātus, kuru malu garumi ir $1$; tādu kvadrātu (ar atzīmētajām rūtiņām) ir $9$. Kvadrātu ar malu garumu $2$ ir $7$. Kvadrātu ar malu garumu $3$ ir $5$. Kvadrātu ar malu garumu $4$ ir $1$. Citu kvadrātu nav. Tātad kopā ir $22$ kvadrāti, kuru virsotnes ir atzīmētas.


# <lo-sample/> LV.AMO.1984.4.3

Vai eksistē $6$ pēc kārtas ņemti naturāli skaitļi, no kuriem nevienam ciparu summa nedalās ar $4$? Vai eksistē $7$ tādi skaitļi?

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

Tādi $6$ skaitļi eksistē. Piemēram, $997,\ 998,\ 999,\ 1000,\ 1001,\ 1002$.

Tādi $7$ skaitļi neeksistē. Tiešām, no $7$ pēc kārtas ņemtiem skaitļiem vismaz $4$ atradīsies vienā desmitniekā (t.i. mainīsies tikai skaitļu pēdējais cipars). Šo $4$ skaitļu ciparu summas būs $4$ sekojoši naturāli skaitļi; tātad viena no šīm ciparu summām dalīsies ar $4$.


# <lo-sample/> LV.AMO.1984.4.4

Kvadrāts sadalīts $8 \times 8$ kvadrātiskās rūtiņās. Labajā augšējā rūtiņā atrodas figūriņa. Divi spēlētāji pēc kārtas pārbīda figūriņu uz blakus esošu rūtiņu, pie tam aizliegts iebīdīt figūriņu tādā rūtiņā, kurā tā jau reiz bijusi. (Rūtiņas sauc par blakus rūtiņām, ja tām ir kopīga mala.) Tas, kam nav kur izdarīt gājienu, zaudē. Pierādīt, ka spēlētājs, kas izdara pirmo gājienu, var uzvarēt, lai kā arī spēlētu pretinieks.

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

Visu kvadrātu pirmais spēlētājs sadala lauciņos pa divām blakusstāvošām rūtiņām kā parādīts $11.1.$ zīmējumā.

![](LV.AMO.1984.4.4A.png){ width=150px }

Katrā savā gājienā pirmais spēlētājs iebīda figūru iezīmētā lauciņa otrā rūtiņā; otrajam spēlētājam vienmēr jāieiet jaunā lauciņā, un pienāks brīdis, kad viņš to vairs nevarēs izdarīt. Pirmais spēlētājs savu gājienu var izdarīt vienmēr, jo lauciņa otra rūtiņa nevar būt aizņemta.


# <lo-sample/> LV.AMO.1984.4.5

Katrs no $12$ strādniekiem (tie apzīmēti ar numuriem no $1$ līdz $12$) prot strādāt ar diviem instrumentiem (instrumenti apzīmēti ar burtiem no $A$ līdz $L$). Kurš no strādniekiem kurus instrumentus pārvalda, redzams tabulā.

| $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $A,\ G$ | $C,\ L$ | $J,\ C$ | $D,\ K$ | $L,\ H$ | $E,\ J$ | $B,\ A$ | $G,\ D$ | $H,\ I$ | $F,\ B$ | $I,\ E$ | $K,\ F$ |

Pierādīt, ka šie strādnieki var vienlaicīgi strādāt katrs ar savu instrumentu. Cik dažādos veidos tas iespējams?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue,QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt $4$ veidos. Viens no veidiem ir šāds: $1$ - $A$, $2$ - $C$, $3$ - $J$, $4$ - $D$, $5$ - $L$, $6$ - $E$, $7$ - $B$, $8$ - $G$, $9$ - $H$, $10$ - $F$, $11$ - $I$, $12$ - $K$.


# <lo-sample/> LV.AMO.1984.5.1

Grāmatnīcā $A$ ir par $10\%$ vairāk grāmatu nekā grāmatnīcā $B$. Grāmatnīca $A$ pārdeva $11\%$ savu grāmatu, bet grāmatnīca $B$ pārdeva $10\%$ savu grāmatu. Kurā grāmatnīcā palika vairāk grāmatu?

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

Grāmatnīcā $B$ bija $x$ grāmatu; palika $0,9x$ grāmatu.

Grāmatnīcā $A$ bija $1,1x$ grāmatu; palika $0,89 \cdot 1,1x = 0,979x$ grāmatu.

Tātad grāmatnīcā $A$ palika vairāk grāmatu.


# <lo-sample/> LV.AMO.1984.5.2

Plaknē atzīmēja punktus $A(-1;\ 4)$, $B(1;\ 2)$ un $C(-3;\ -6)$. Pēc tam koordinātu asis nodzēsa; palika tikai punkti $A$, $B$ un $C$. Kā izmantojot cirkuli un lineālu, atjaunot vismaz vienu no koordinātu asīm?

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

Konstruēsim nogriežņa $AB$ viduspunktu $M$; tā koordinātes ir $(-1,\ -2)$. Konstruēsim nogriežņa $MB$ viduspunktu $O$; tā koordinātes ir $(0,\ 0)$. Caur punktu $O$ vilksim taisni paralēli nogrieznim $AM$; tā ir koordinātu ass $Oy$.


# <lo-sample/> LV.AMO.1984.5.3

Uz tāfeles uzrakstīti $1983$ skaitļi "$-1$" un $1984$ skaitļi "$+1$". Atļauts nodzēst jebkurus divus uz tāfeles uzrakstītos skaitļus, to vietā uzrakstot viņu abu reizinājumu. Tā turpina, kamēr uz tāfeles paliek tikai divi skaitļi. Kādi tie būs? Kāpēc?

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

Šajā procesā nemainās visu uzrakstīto skaitļu reizinājums. Sākumā tas ir vienāds ar $-1$, tātad arī beigās tas būs $-1$. Tātad pēdējie divi skaitļi būs $1$ un $-1$.


# <lo-sample/> LV.AMO.1984.5.4

Kvadrāts sadalīts $5 \times 5$ rūtiņās. Kādu lielāko rūtiņu daudzumu var iekrāsot tā, lai nevienā kvadrātā $2 \times 2$ nebūtu triju iekrāsotu rūtiņu?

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

Var iekrāsot $15$ rūtiņas tā kā parādīts 11.2. zīmējumā.

![](LV.AMO.1984.5.4A.png){ width=90px }


# <lo-sample/> LV.AMO.1984.5.5

21. zīmējumā aplīšos ierakstīt pa naturālam skaitlim tā, lai katriem diviem skaitļiem, kas savienoti ar līniju, būtu kopīgs dalītājs, lielāks par $1$, bet katriem diviem skaitļiem, kas nav savienoti ar līniju, lielākais kopīgais dalītājs būtu $1$. Pietiek uzrādīt vienu veidu, kā to izdarīt.

![](LV.AMO.1984.5.5.png){ width=250px }

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uz katra no lokiem ierakstiet atšķirīgu pirmskaitli, bet katrā aplītī to pirmskaitļu reizinājumu, kādi loki ienāk šajā aplītī. Tad visi uzdevuma nosacījumi izpildīsies.


# <lo-sample/> LV.AMO.1984.6.1

Atrast visas tās veselās $k$ vērtības, pie kurām $(k-2)(k+4)$ ir pirmskaitlis, un pierādīt, ka citu bez atrastajām nav.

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

Ja $k>3$ vai $k<-5$, tad dotais skaitlis nav pirmskaitlis, jo tas sadalās divos reizinātājos $|k-2|$ un $|k+4|$, kas abi ir lielāki par $1$. Pārbaudot pārējās $k$ vērtības, atrodam, ka der tikai $k$ vērtības $-5$ un $3$.


# <lo-sample/> LV.AMO.1984.6.2

Punkts $B$ atrodas trijstūra $ADC$ iekšpusē. Pierādīt, ka leņķis $ABC$ lielāks par leņķi $ADC$.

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

Turpināsim taisni $AB$ līdz tās krustpunktam $K$ ar malu $CD$ (skat. $11.3.$ zīm.).

![](LV.AMO.1984.6.2A.png){ width=200px }

Tad $\angle ABC=\angle BKC+\angle KCB>\angle BKC=\angle ADK+\angle DAK>\angle ADK$, kas arī bija jāpierāda. Mēs izmantojām to, ka trijstūra ārējais leņķis ir vienāds ar pārējo divu iekšējo leņķu summu.


# <lo-sample/> LV.AMO.1984.6.3

Dota kartīte, uz kuras uzrakstīts skaitlis $2$, un divi automāti $A$ un $B$. Ja automātam $A$ padod kartīti, uz kuras uzrakstīts skaitlis $x$, viņš atpakaļ atdod šo kartīti un otru kartīti, uz kuras uzrakstīts $x^3$. Ja automātam $B$ padod kartīti, uz kuras uzrakstīts skaitlis $x$, viņš atpakaļ atdod šo kartīti un otru kartīti, uz kuras uzrakstīts $\frac{x}{8}$. Vai, izmantojot šos automātus, var iegūt kartīti, uz kuras uzrakstīts

**(A)** $2^{1983}$,

**(B)** $2^{1984}$?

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

Skaitļus pierakstīsim formā $2^a$. Tad automāts $A$ skaitli $a$ pārveido par $3a$, bet automāts $B$ pārveido $a$ par $a-3$. Sākumā dots skaitlis $1$; to jāpārveido par skaitli $1983$ pirmajā gadījumā, un par $1984$ otrajā gadījumā.

Skaitli $1983$ var iegūt. No sākuma, izmantojot automātu $A$, iegūsim skaitli $3^n$, kas ir lielāks par $1983$. Pēc tam, izmantojot automātu $B$, iegūsim visus skaitļus, kas dalās ar $3$ un ir mazāki par $3^n$; tajā skaitā arī skaitli $1983$.

Skaitli $1984$ nevar iegūt. Atzīmēsim, ka, ja kaut vienu reizi tiek izmantots automāts $A$, tad mēs iegūstam skaitli, kas dalās ar $3$, un visi turpmākie skaitļi arī dalās ar $3$. Tā kā $1984$ ar $3$ nedalās, tad, lai iegūtu skaitli $1984$, automātu $A$ nedrīkst izmantot. Taču, izmantojot automātu $B$, skaitlis tikai samazinās, un rezultātā no skaitļa $1$ nevar iegūt skaitli $1984$.


# <lo-sample/> LV.AMO.1984.6.4

Bērnudārza grupā ir $12$ bērni. Kāds ir lielākais iespējamais dienu skaits, kurā šie bērni var staigāt pa pāriem tā, ka neviens pāris neatkārtojas? Vienas dienas laikā pāri nemainās.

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

Aplūkosim vienu no bērniem $A$. Tā kā atlikuši ir $11$ bērni, tad vairāk kā $11$ dienas bērns $A$ nevarēs atrast sev pārī atšķirīgus bērnus. Tātad iespējamais dienu skaits nepārsniedz $11$. Tabulā ($11.4.$ zīm.) parādīts, kā sadalīt pa pāriem bērnus $11$ dienu laikā. Tabulas rūtiņā ierakstītais numurs $i$ norāda, ka $i$-tajā dienā bērni no atbilstošās kolonas un rindiņas būs vienā pārī; piemēram, $2.$ un $3.$ bērns vienā pārī būs $8.$ dienā.

![](LV.AMO.1984.6.4A.png){ width=300px }


# <lo-sample/> LV.AMO.1984.6.5

Plaknē doti $4000$ punkti. Nekādi trīs no tiem neatrodas uz vienas taisnes. Pierādiet, ka var izveidot $1000$ četrstūrus tā, ka katram no tiem visas virsotnes atrodas dotajos punktos, bet nekādiem diviem četrstūriem nav kopīgu punktu.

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

Izvēlēsimies taisni tā, ka nekādi no dotajiem punktiem neatrodas uz šai taisnei paralēlas taisnes. Šo taisni novietosim tā, ka visi dotie punkti atrodas vienā pusē no šīs taisnes; un sāksim to bīdīt punktu virzienā tā, ka tās virziens nemainās. Tiklīdz taisne virzoties atdalīs no visiem dotajiem punktiem $4$ punktus, mēs no šiem punktiem izveidosim četrstūri un turpināsim bīdīt taisni. Tiklīdz taisne atdalīs nākošos $4$ punktus, mēs no šiem punktiem izveidosim jaunu četrstūri, u.t.t. Rezultātā visi punkti būs sadalīti pa četriniekiem, kas veido nešķeļošus četrstūrus.


# <lo-sample/> LV.AMO.1984.7.1

Dots, ka $n$ un $n^2+9$ ir pirmskaitļi. Atrast visas iespējamās $n$ vērtības un pierādīt, ka citu bez atrastajām nav.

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

Ja $n$ ir nepāra skaitlis, tad $n^2+9$ ir pāra skaitlis; tātad nav pirmskaitlis, jo $n^2+9>2$. Atliek vienīgā iespēja $n=2$; šajā gadījumā arī $n^2+9=13$ ir pirmskaitlis.


# <lo-sample/> LV.AMO.1984.7.2

Atrisināt vienādojumu

$$1+\frac{1}{2+\frac{1}{3+\frac{1}{4+x}}}=\frac{53}{37}$$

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

Atbilde: $x=1$.


# <lo-sample/> LV.AMO.1984.7.3

Doti $8$ nogriežņi. Neviens no tiem nav īsāks par $1$ cm un neviens nav garāks par $20$ cm. Pierādīt, ka eksistē trijstūris, kura malas vienādas ar trim no dotajiem nogriežņiem.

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

Sakārtosim šos nogriežņus nedilstošā secībā:

$$a_1 \leq a_2 \leq a_3 \leq a_4 \leq a_5 \leq a_6 \leq a_7 \leq a_8.$$

Pieņemsim pretējo, ka nekādi trīs no šiem nogriežņiem neveido trijstūra malas. Tad $a_{k+2}>a_{k+1}+a_k$. Tātad $a_1 \geq 1$, $a_2 \geq 1$, $a_3 \geq 2$, $a_4 \geq 3$, $a_5 \geq 5$, $a_6 \geq 8$, $a_7 \geq 13$, $a_8 \geq 21$, bet tas ir pretrunā ar uzdevuma nosacījumiem. Tas nozīmē, ka vienmēr var izvēlēties prasītos trīs nogriežņus.


# <lo-sample/> LV.AMO.1984.7.4

Regulārs $12$-stūris sagriezts paralelogramos. Pierādiet, ka vismaz $3$ no šiem paralelogramiem ir taisnstūri.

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

No katras $12$-stūra malas uz tai pretējo ved ceļš no paralelogramiem. Arī perpendikulārā virzienā ir šāds ceļš. To krustpunktā atradīsies taisnstūris. Izvēloties vēl divus virzienus, atradīsim arī abus pārējos taisnstūrus.


# <lo-sample/> LV.AMO.1984.7.5

Dotas vairākas pēc ārējā izskata vienādas monētas, kuru masas visas ir dažādas. Doti arī sviras svari bez atsvariem. Vienā svēršanas reizē atļauts uzlikt uz katra kausa pa vienai monētai un noskaidrot, kura no uzliktajām ir smagāka.

**(A)** Monētu ir $4$. Kā ar $5$ svēršanām sakārtot tās svaru pieaugšanas kārtībā?

**(B)** Monētu ir $8$. No tām jāatdala $4$ smagākās, bet nav noteikti jāuzzina, kura ir pati smagākā, kura ir otra smagākā, u.t.t. Pacentieties izstrādāt metodi, kā to izdarīt ar iespējami mazāku svēršanu skaitu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructProcedure
* _questionType:B: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Sadalot dotās $4$ monētas $2$ pāros noskaidrojam, ka $a<b$ un $c<d$. Tālāk salīdzinām $a$ ar $c$. Tā kā abi gadījumi ir līdzvērtīgi, uzskatīsim, ka $a<c$. Tātad $a<c<d$ un $a<b$. Atliek atrast monētas $b$ vietu rindā $a$, $c$, $d$, ko var atrast ar atlikušajām divām svēršanām, salīdzinot $b$ ar $c$ un $b$ ar $d$.

**(B)** <!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1984.8.1

Dots, ka $x+y=a+b$ un $xy=ab$. Pierādīt, ka vai nu $x=a$ un $y=b$, vai arī $x=b$ un $y=a$.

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

Apzīmējam $x+y=a+b=p$ un $xy=ab=q$. Saskaņā ar Vjeta teorēmu $(x,\ y)$ un $(a,\ b)$ ir kvadrātvienādojuma $t^2-pt+q$ sakņu pāri; no šejienes seko uzdevuma apgalvojums.


# <lo-sample/> LV.AMO.1984.8.2

Kvadrāts sastāv no $16\times 16$ rūtiņām. Viena no tām nokrāsota melna. Pierādīt, ka pārējo daļu var sagriezt tādos apgabalos, katrs no kuriem vienāds ar šādu figūru.

![](LV.AMO.1984.8.2.png){ width=30px }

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

Apskatīsim kvadrātu, kas sastāv no $2\times 2$ rūtiņām. Ja tajā iekrāsota viena rūtiņa, tad atlikušās veido stūrīti.

Apskatīsim kvadrātu no $4\times 4$ rūtiņām, kurā iekrāsota viena rūtiņa. Sadalīsim kvadrātu četros $2\times 2$ rūtiņu kvadrātos; melnā rūtiņa atrodas vienā no tiem. Varam pieņemt, ka tā atrodas augšējā labajā kvadrātā (skat. 11.5. zīm.).

![](LV.AMO.1984.8.2A.png){ width=60px }

Izgriežot vienu stūrīti, kā redzams zīmējumā, katra kvadrāta $2\times 2$ atlikušās rūtiņas veido stūrīti. Esam pierādījuši, ka, ja no kvadrāta $4\times 4$ izmet vienu rūtiņu, tad atlikušās var noklāt ar stūrīšiem. Līdzīgi pierāda tādu pašu apgalvojumu par kvadrātu $8\times 8$, sadalot to četros kvadrātos $4\times 4$, un par kvadrātu $16\times 16$.


# <lo-sample/> LV.AMO.1984.8.3

Pierādīt, ka izliekta sešstūra $ABCDEF$ perimetrs ir lielāks par $\frac{2}{3}(AD+BE+CF)$.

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

No trijstūra nevienādības seko, ka $AB+BC+CD>AC+CD>AD$. Līdzīgi pierāda, ka $AF+FE+ED>AD$; tātad perimetrs $P>2AD$. Tāpat pierāda nevienādības $P>2BE$ un $P>2CF$. Saskaitot šīs nevienādības, iegūstam $3P>2(AD+BE+CF)$, no kurienes seko prasītais.


# <lo-sample/> LV.AMO.1984.8.4

Pulksteņa ciparnīca tās centrā piestiprināta pie tāfeles un var pagriezties par jebkuru leņķi $30^{\circ}\cdot k$, $k$ - vesels skaitlis. Blakus katram ciparnīcas skaitlim $1;\ 2;\ 3;\ \ldots;\ 12$ uz tāfeles uzrakstīja nulli. Pēc tam ciparnīcu pagrieza un katram uz tāfeles uzrakstītajam skaitlim pieskaitīja to ciparnīcas skaitli, kas nonāca tam blakus. To atkārtoja vairākas reizes. Vai var iznākt tā, ka visi skaitļi uz tāfeles ir vienādi ar $1984$?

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

Nē, tā nevar būt. Ja tā būtu, tad rezultātā visu skaitļu summa būtu palielinājusies par $1984\cdot 12$. Katru reizi summai tika pieskaitīts skaitlis $1+2+\ldots+12=78$, tātad pieskaitīšana būtu notikusi $\frac{1984\cdot 12}{78}$, bet šis skaitlis nav vesels skaitlis, un tā ir pretruna.


# <lo-sample/> LV.AMO.1984.8.5

Riņķī, kura rādiuss ir $r$, ievilkts daudzstūris ar laukumu $S$; riņķa centrs atrodas daudzstūra iekšpusē. Uz katras daudzstūra malas ņemts pa punktam, kas nav virsotne, un šie punkti pēc kārtas savienoti ar taisnes nogriežņiem. Šie nogriežņi veido jaunu, "iekšējo" daudzstūri. Pierādīt, ka "iekšējā" daudzstūra perimetrs ir vismaz $\frac{2S}{r}$.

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

Ārējais daudzstūris sadalās četrstūros, viens no kuriem $OMAN$ ir attēlots 11.6. zīmējumā. Tā kā četrstūra laukums nepārsniedz pusi no diagonāļu reizinājuma, tad $S_{OMAN}\leq \frac{1}{2}r\cdot MN$. Saskaitot šīs nevienādības visiem sadalījuma četrstūriem, iegūstam $S\leq \frac{1}{2}r\cdot P$, jeb $P\geq \frac{2S}{r}$, ko arī vajadzēja pierādīt ($P$ ir iekšējā daudzstūra perimetrs).


# <lo-sample/> LV.AMO.1984.9.1

Apskatām divas skaitļu virknes $(a_n)$ un $(b_n)$. Dots, ka $\lim_{n \to \infty}(a_n+b_n)=0$ un $\lim_{n \to \infty}(2a_n+b_n)=0$. Pierādīt, ka $\lim_{n \to \infty}a_n=\lim_{n \to \infty}b_n=0$.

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

$$\lim_{n \to \infty}a_n=\lim_{n \to \infty}((2a_n+b_n)-(a_n+b_n))=0-0=0;$$

$$\lim_{n \to \infty}b_n=\lim_{n \to \infty}((a_n+b_n)-a_n)=0-0=0.$$


# <lo-sample/> LV.AMO.1984.9.2

Figūra atrodas plaknē. Tās ortogonālā projekcija uz katru taisni šajā plaknē ir nogrieznis, kas īsāks par $1$ cm. Vai šo figūru noteikti var ievietot

**(A)** riņķī ar diametru $1$ cm;

**(B)** riņķī ar diametru $1,5$ cm?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē. Apskatīsim regulāru trijstūri ar malas garumu $0,9$ cm. Tā ortogonālā projekcija uz katras taisnes ir mazāka par $1$; tomēr mazākais riņķis, kurš ietver šo figūru, ir trijstūrim apvilktais riņķis ar diametru $0,9 \cdot \frac{2}{\sqrt{3}}>1$ cm.

**(B)** Jā. Projicējot šo figūru uz divām savstarpēji perpendikulārām taisnēm, redzam, ka figūru var ievietot kvadrātā ar malu $1$ cm. Šādu kvadrātu savukārt var ievietot riņķī ar diametru $\sqrt{2}<1,5$ cm.


# <lo-sample/> LV.AMO.1984.9.3

No trīsciparu naturāla skaitļa atņem tā ciparu kubu summu.

**(A)** Kāda ir iegūtās starpības lielākā iespējamā vērtība?

**(B)** Kāda ir iegūtās starpības mazākā iespējamā pozitīvā vērtība?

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

Apzīmēsim doto trīsciparu skaitli ar $\overline{abc}=x$. Mums ir jāpēta izteiksme.

$$x-(a^3+b^3+c^3)=(100a-a^3)+(10b-b^3)+(c-c^3).$$

Pārbaude parāda, ka $100a-a^3$ vislielāko vērtību pieņem, ja $a=6$; $10b-b^3$ vislielāko vērtību pieņem, ja $b=2$; $c-c^3$ vislielāko vērtību pieņem, ja $c=0$. Tātad starpības vislielākā vērtība tiek sasniegta skaitlim $620$, un tā ir $396$.

Pierādīsim, ka šī starpība vienmēr dalās ar $3$. Tiešām

$$\overline{abc}-(a^3+b^3+c^3)\equiv(a-a^3)+(b-b^3)+(c-c^3)\equiv 0 \pmod{3}.$$

Tātad mazākā pozitīvā vērtība nav mazāka par $3$. Vērtība $3$ ir iespējama, piemēram, skaitlim $437$.


# <lo-sample/> LV.AMO.1984.9.4

Aplūkojam nevienādību $|x^2+px+q|\leq 2$, kur $p$ un $q$ ir konstantes. Pierādīt, ka to $Ox$ ass intervālu garumu summa, kuros šī nevienādība ir spēkā, nepārsniedz $4$.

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

Pirmkārt, ievērojam, ka, bīdot parabolu $x$ ass virzienā, nemainās aplūkojamo intervālu garumu summa, tāpēc varam uzskatīt, ka tiek aplūkota nevienādība

$$|x^2-c|\leq 2 \Leftrightarrow c-2\leq x^2\leq c+2.$$

Atsevišķi jāaplūko gadījumi $c<-2$, $-2\leq c\leq 2$ un $2<c$.

- $c<-2$; atrisinājumu nav;

- $-2\leq c\leq 2$; $x\in[-\sqrt{c+2},\sqrt{c+2}]$; maksimālais nogriežņa garums ir $4$, ja $c=2$.

- $2<c$; $x\in[-\sqrt{c+2},-\sqrt{c-2}]\cup[\sqrt{c-2},\sqrt{c+2}]$. Nogriežņu garumu summa ir $2(\sqrt{c+2}-\sqrt{c-2})$; tā nepārsniedz $4$, jo

$$2(\sqrt{c+2}-\sqrt{c-2})=\frac{8}{\sqrt{c+2}+\sqrt{c-2}}\leq \frac{8}{\sqrt{2+2}+\sqrt{2-2}}=4.$$


# <lo-sample/> LV.AMO.1984.9.5

Plauktā novietoti $30$ sējumu kopotie raksti numuru pieaugšanas kārtībā. Andris pārlika $1$. sējumu aiz trīsdesmitā, pārējo sējumu kārtību nemainot. Jānis ar vienu gājienu drīkst mainīt vietām jebkurus divus sējumus. Kāds ir mazākais gājienu skaits, ar kuru Jānis var atjaunot pareizo kārtību? Kāds tas būtu gadījumā, ja Andris aiz trīsdesmitā sējuma būtu novietojis $1$., $2$., $3$. sējumus (tieši šādā kārtībā)?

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

To var izdarīt ar $29$ gājieniem: Jānis var pakāpeniski mainīt $1$. sējumu ar $30$., $29$., $28$., ..., $3$., $2$. sējumu.


# <lo-sample/> LV.AMO.1984.10.1

Vai var gadīties, ka trīsplakņu kaktā triju virsotnes leņķu summa vienāda ar visu divplakņu kaktu leņķu summu?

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

Jā, var. Apskatām, piemēram, trijplakņu kaktu kuba stūrī: abas apskatāmās summas ir $270^{\circ}$.


# <lo-sample/> LV.AMO.1984.10.2

Pierādīt, ka starp skaitļiem $6n+3$, kur $n$ - naturāls skaitlis, ir bezgalīgi daudz naturālu skaitļu kvadrātu.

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

Ievērosim, ka $6n+3=3(2n+1)$. Šī izteiksme būs kvadrāts, ja $2n+1$ būs trīskāršots nepāra skaitļa kvadrāts; t.i., $2n+1=3(2k+1)^2$, jeb $n=6k^2+6k+1$, $k\in N$.


# <lo-sample/> LV.AMO.1984.10.3

Dots, ka kopa $M$ satur skaitli $1$. Bez tam zināms, ka izpildās šādas divas īpašības:

$1)$ ja $M$ satur $x$, tad $M$ satur arī $4x$;

$2)$ ja $M$ satur $x$, tad $M$ satur arī $[\sqrt{x}]$.

Pierādīt, ka

**(A)** $M$ satur skaitli $17$;

**(B)** $M$ satur visus naturālos skaitļus.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Skaitli $17$ var iegūt šādi:

$$1\xrightarrow{\times 4}4\xrightarrow{[\sqrt{x}]}2\xrightarrow{\times 4}8\xrightarrow{\times 4}32\xrightarrow{[\sqrt{x}]}5\xrightarrow{\times 4}20\xrightarrow{\times 4}80$$

$$\xrightarrow{\times 4}320\xrightarrow{[\sqrt{x}]}17.$$

**(B)** Ja $a^{2^k}\leq x<(a+1)^{2^k}$, tad, pielietojot skaitlim $x$ otro operāciju $k$ reizes, iegūsim skaitli $a$. Tātad mums pietiek pierādīt, ka katram naturālam $a$ eksistē tādi naturāli skaitļi $n$ un $k$, kuriem izpildās nevienādības

$$a^{2^k}\leq 4^n<(a+1)^{2^k}\ \Leftrightarrow\ 2^k\cdot \log_4 a\leq n<2^k\cdot \log_4(a+1).$$

Izvēlēsimies tik lielu $k$, lai $2^k\cdot \log_4(a+1)-2^k\cdot \log_4 a$ būtu lielāks par $1$. Tad intervālā $[2^k\cdot \log_4(a+1), 2^k\cdot \log_4 a)$ atradīsies naturāls skaitlis $n$, un prasītais ir pierādīts.


# <lo-sample/> LV.AMO.1984.10.4

Valsts teritorijai ir kvadrāta forma, kvadrāta malas garums $1000$ km. Valstī ir $51$ pilsēta. Transporta ministrijai pietiek līdzekļu, lai uzbūvētu dzelzceļu $11\,000$ km garumā. Vai var uzbūvēt dzelzceļu tā, lai no katras pilsētas uz katru varētu aizbraukt ar vilcienu?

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

Vispirms uzbūvēsim valstī šādu dzelzceļu sistēmu (skat. $11.5.$ zīm.).

![](LV.AMO.1984.10.4A.png){ width=200px }

No katras pilsētas līdz uzbūvētajām līnijām var uzbūvēt līniju ne garāku kā $100$ km (vertikālā virzienā). Kopējais dzelzceļa garums nepārsniegs

$$51\cdot 100+5\cdot 1000+800<1100\text{ km}.$$


# <lo-sample/> LV.AMO.1984.10.5

Plaknē dotas $6$ taisnes. Apskatām visus regulāros trijstūrus, kuru malas atrodas uz taisnēm. Kāds ir lielākais iespējamais šādu trijstūru skaits, starp kuriem nav vienādu trijstūru?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Lielākais iespējamais regulāro trijstūru skaits ir $8$ (skat. $11.6.$ zīm.).

![](LV.AMO.1984.10.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1984.11.1

Pierādīt nevienādību $\sin^6 x+\cos^6 x \geq \sin^8 x+\cos^8 x$. Kad pastāv vienādība?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pārveidojam doto nevienādību:

$$\sin^6 x(1-\sin^2 x)+\cos^6 x(1-\cos^2 x)\geq 0 \Leftrightarrow$$

$$\sin^2 x\cos^2 x(\sin^4 x+\cos^4 x)\geq 0.$$

Visi reizinātāji ir nenegatīvi, tātad nevienādība izpildās. Tā kā $\sin x$ un $\cos x$ vienlaicīgi nav $0$, tad vienādība izpildās, ja $\sin x=0$ vai $\cos x=0$, t.i., ja $x=\frac{\pi}{2}n,\ n\in Z$.


# <lo-sample/> LV.AMO.1984.11.2

Regulāra trijstūra $ABC$ iekšpusē ņemts punkts $O$. Taisne $AO$ krusto $BC$ punktā $A_1$, taisne $BO$ krusto $AC$ punktā $B_1$, taisne $CO$ krusto $AB$ punktā $C_1$. Pierādīt, ka $OA_1+OB_1+OC_1<a$, kur $a$ - trijstūra $ABC$ malas garums.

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

Ievērosim, ka $\frac{OA_1}{a}<\frac{OA_1}{AA_1}=\frac{S_{BOC}}{S_{BAC}}$ (pamatojiet vienādību !). Līdzīgi pierāda, ka $\frac{OB_1}{a}<\frac{S_{AOC}}{S_{ABC}}$ un $\frac{OC_1}{a}<\frac{S_{BOA}}{S_{BCA}}$. Summējot šīs nevienādības, iegūstam prasīto.

$$\frac{OA_1+OB_1+OC_1}{a}<\frac{S_{BOC}+S_{AOC}+S_{BOA}}{S_{ABC}}=1.$$


# <lo-sample/> LV.AMO.1984.11.3

Uz $50$ kartītēm uzrakstīti dažādi skaitļi, uz katras kartītes viens skaitlis. Kartītes izkārtoja taisnstūra formā $5$ rindās un $10$ kolonās. Katrā rindā kartītes sakārtoja tā, ka skaitļi pieaug no kreisās uz labo pusi. Pēc tam katrā kolonnā kartītes pārkārtoja tā, ka katrā kolonnā skaitļi pieaug no augšas uz leju. Pierādīt, ka pēc tam joprojām katrā rindā skaitļi pieaug no kreisās uz labo pusi.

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

Pierādiet apgalvojumu, aplūkojot tikai divas blakusstāvošās kolonas.


# <lo-sample/> LV.AMO.1984.11.4

Trijstūra piramīdas $ABCD$ skaldnē $BCD$ ņemts punkts $A_1$, skaldnē $ACD$ - punkts $B_1$, skaldnē $ABD$ - punkts $C_1$ un skaldnē $ABC$ - punkts $D_1$. Neviens no tiem nepieder piramīdas šķautnēm. Zināms, ka katri divi no punktiem $A_1$, $B_1$, $C_1$, $D_1$ atrodas vienā plaknē ar divām piramīdas virsotnēm. Pierādīt, ka taisnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ krustojas vienā punktā.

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

Vispirms pierāda, ka vienā plaknē atrodas punkti $A$, $B$, $A_1$, $B_1$; $A$, $C$, $A_1$, $C_1$; $A$, $D$, $A_1$, $D_1$; $B$, $C$, $B_1$, $C_1$; $B$, $D$, $B_1$, $D_1$; $C$, $D$, $C_1$, $D_1$.

Apzīmēsim taišņu $AA_1$ un $BB_1$ krustpunktu ar $K$. Taisne $CC_1$ krusto abas taisnes $AA_1$ un $BB_1$, un tā kā nepieder plaknei $ABA_1B_1$, tad iet caur punktu $K$. Līdzīgi pierāda, ka arī taisne $DD_1$ iet caur punktu $K$. Tātad visas norādītās taisnes krustojas punktā $K$.


# <lo-sample/> LV.AMO.1984.11.5

Vai eksistē tāds naturāls skaitlis $n$, ka $2^n$ beidzas ar cipariem

**(A)** $84$;

**(B)** $984$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Aplūkojot virknes $2^n$ pēdējos divus ciparus, tātad rēķinot pēc moduļa $100$, atrodam, ka skaitļa $2^{14}$ pēdējie divi cipari ir $84$.

**(B)** Aplūkojot virknes $2^n$ pēdējos trīs ciparus, tātad rēķinot pēc moduļa $1000$, atrodam, ka skaitļa $2^{54}$ pēdējie trīs cipari ir $984$.
