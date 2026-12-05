# <lo-sample/> LV.NOL.2001.5.1

Uzrakstīt kaut vienu trīsciparu skaitli, kas ar katru no skaitļiem $654$, $253$ un $673$ vienā šķirā sakrīt, bet divās šķirās atšķiras.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piemēram, $274$.


# <lo-sample/> LV.NOL.2001.5.2

Neatraujot zīmuli no papīra, novilkt līniju, kas sastāv no pieciem taisnes nogriežņiem un satur visus 1. zīm. izceltos $13$ punktus.

![](LV.NOL.2001.5.2.png){ width=200px }

1. zīm.

Pa vienu un to pašu līnijas posmu nedrīkst vilkt ar zīmuli vairāk par vienu reizi.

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

Skat., piem., 3. zīm.

![](LV.NOL.2001.5.2A.png){ width=250px }

3. zīm.


# <lo-sample/> LV.NOL.2001.5.3

Trīs dažādi naturāli skaitļi ir tādi, ka pirmais atšķiras no otrā par tikpat, par cik otrais atšķiras no trešā. Šie skaitļi uzrakstīti rindā viens aiz otra (vispirms pirmais, tad otrais, tad trešais) bez atstarpēm, iegūstot septiņciparu naturālu skaitli $n$. Kāda ir skaitļa $n$ lielākā iespējamā vērtība?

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

Ja apskatāmie skaitļi ir $999$; $504$; $9$, tad iegūstam $n=9995049$. Pamatosim, kāpēc lielāku $n$ iegūt nevar. Pieņemsim, ka izdevies iegūt $m>9995049$. Tad pirmie trīs $m$ cipari ir $9$. Viegli pārbaudīt, ka pirmais skaitlis nav ne viencipara, ne divciparu, ne četr- vai vairāk ciparu; tātad tas ir $999$. Tālāk secinām, ka otrais skaitlis noteikti ir trīsciparu (citādi trešais nebūtu naturāls). Otrajam skaitlim jābūt iespējami lielam; lielākā vērtība, pie kuras trešais skaitlis vēl iznāk viencipara, ir $504$.


# <lo-sample/> LV.NOL.2001.5.4

Traukā atrodas vairākas konfektes. Katra no tām ir vai nu salda, vai skāba, vai rūgtena. Bez tam katra no konfektēm ir vai nu sarkana, vai zaļa, vai dzeltena. Vai var gadīties, ka vienlaicīgi saldo konfekšu ir vairāk nekā sarkano, sarkano - vairāk nekā skābo, skābo - vairāk nekā zaļo, zaļo - vairāk nekā rūgteno un rūgteno - vairāk nekā dzelteno?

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

Nē, jo tad visu konfekšu skaits (summa pa garšām) būtu lielāks par šo pašu visu konfekšu skaitu (summa pa krāsām).


# <lo-sample/> LV.NOL.2001.5.5

Rindā novietoti $1000$ āboli. Katriem diviem blakus stāvošiem āboliem masas atšķiras tieši par $1$ gramu. Pierādiet, ka ābolus var sadalīt divās kaudzēs ar vienādām masām tā, lai katrā kaudzē būtu tieši $500$ āboli. (Ābolus dalīt gabalos nedrīkst.)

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

Izveidojam $500$ pārus ar masām $(x;x+1)$. No diviem šādiem pāriem $(x;x+1)$ un $(y;y+1)$ varam izveidot divas kaudzītes ar vienādām masām: $x+(y+1)=(x+1)+y$. Tā kā ir $250$ šādu kaudzīšu pāri, no tām var izveidot divas prasītās kaudzes.


# <lo-sample/> LV.NOL.2001.6.1

Kvadrāta malas garums ir $10$ m. Vai to var sadalīt divās daļās, kuru perimetri ir

**(A)** $30$ m un $60$ m,

**(B)** $50$ m un $100$ m?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** jā; skat. 4. zīm.

![](LV.NOL.2001.6.1A.png){ width=200px }

4. zīm.

**(B)** nē. Ja kopīgās robežas garums ir $L$, tad abu perimetru summa ir $40+2L$ jeb $50+100$. No vienādības $40+2L=150$ iegūstam $L=55$, tāpēc vienas daļas perimetrs nevar būt $50$.


# <lo-sample/> LV.NOL.2001.6.2

Kādu lielāko iespējamo daudzumu naturālu skaitļu kvadrātu var uzrakstīt, lai visi uzrakstītie cipari būtu dažādi un neviens no tiem nebūtu $0$?

(Piezīme: par skaitļa kvadrātu sauc rezultātu, ko iegūst, pareizinot šo skaitli pašu ar sevi.)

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

Uzrakstāmie kvadrāti var beigties tikai ar cipariem $1$; $4$; $5$; $6$; $9$. Tātad to nav vairāk par $5$. Piemērs $1$; $4$; $25$; $36$; $9$ parāda, ka $5$ kvadrātus uzrakstīt var.


# <lo-sample/> LV.NOL.2001.6.3

Velēnu vecītis uzdāvināja Maijai lādīti ar $49$ rubīniem, $49$ smaragdiem un $1$ dimantu. Dārgakmeņu masas ir $1$ g, $2$ g, $3$ g, $\ldots$, $99$ g (nav dots, cik kurš dārgakmens sver.) Zināms, ka visi rubīni kopā sver par $2450$ g vairāk nekā visi smaragdi kopā. Cik sver dimants?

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

No $49$ vislielāko iespējamo masu summas atņemot $49$ vismazāko iespējamo masu summu, iegūstam $(99-49)+(98-48)+\ldots+(51-1)=49\cdot 50=2450$ (g). Tātad šāda starpība iespējama tikai gadījumā, ja rubīnu masas ir no $51$ g līdz $99$ g, bet smaragdu masas - no $1$ g līdz $49$ g. Tāpēc dimants sver $50$ g.


# <lo-sample/> LV.NOL.2001.6.4

Kvadrāts sastāv no $12\cdot 12$ vienādām kvadrātiskām rūtiņām ar malas garumu $1$. Šajā kvadrātā iekrāsots pa vienam taisnstūrim ar izmēriem $1\cdot 5$; $1\cdot 4$; $2\cdot 2$; $1\cdot 3$; $1\cdot 2$; $1\cdot 1$ (taisnstūru malas iet pa rūtiņu malām). Vai iespējams, ka katrā rūtiņu rindā un katrā rūtiņu kolonnā vismaz viena rūtiņa iekrāsota?

Vai tas iespējams, ja kvadrāta izmēri ir $13\cdot 13$?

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

**(A)** jā; skat. 5. zīm.

![](LV.NOL.2001.6.4A.png){ width=250px }

5. zīm.

**(B)** nē. Figūras aizpilda rūtiņas attiecīgi augstākais $1+5=6$; $1+4=5$; $2+2=4$; $1+3=4$; $1+2=3$; $1+1=2$ līnijās, tātad kopā $6+5+4+4+3+2=24$ līnijās, bet pavisam jāaizpilda rūtiņas $13+13=26$ līnijās.


# <lo-sample/> LV.NOL.2001.6.5

Sniegbaltīte uzrakstīja rindā kaut kādā kārtībā visus naturālos skaitļus no $1$ līdz $7$, katru skaitli tieši vienu reizi. To pašu izdarīja katrs no $7$ rūķīšiem. Katrs rūķītis atrada, kurus skaitļus viņš uzrakstījis tajās pašās vietās (pirmajā, otrajā, $\ldots$) kā Sniegbaltīte. Visiem rūķīšiem šādu skaitļu daudzumi izrādījās atšķirīgi. Vai var gadīties, ka neviens rūķītis neuzrakstīja skaitļus tieši tādā pašā kārtībā kā Sniegbaltīte?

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

<u>Atbilde</u>: nē.

<u>Pamatojums.</u> Nevienam rūķītim nevar būt tieši $6$ sakrišanas; ja sakrīt $6$ skaitļu vietas, tad sakrīt arī pēdējā, septītā skaitļa vietas. Tāpēc dažādie sakrišanu skaiti var būt $0$; $1$; $2$; $3$; $4$; $5$; $7$ - kopā $7$ iespējas. Tā kā $7$ rūķīšiem šie sakrišanu skaiti ir dažādi, tad kādam ir tieši $7$ sakrišanas.


# <lo-sample/> LV.NOL.2001.7.1

Divos pēc kārtas sekojošos gados katrā ir $365$ dienas. Pirmajā no tiem sestdienu ir vairāk nekā trešdienu. Kuru nedēļas dienu otrajā gadā ir visvairāk?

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

Tā kā $365=52\cdot 7+1$, tad parastajā gadā sešas nedēļas dienas ir $52$ reizes, viena - $53$ reizes. Pirmajā no apskatāmajiem gadiem tā bija sestdiena. Tātad otrajā gadā tā būs svētdiena.


# <lo-sample/> LV.NOL.2001.7.2

Plaknē uzzīmēti trīs leņķi, kuru kopīgā daļa ir daudzstūris.

**(A)** pierādīt, ka šim daudzstūrim var būt $3$; $4$; $5$; $6$; $7$; $8$ malas, ja minēto leņķu lielumi var arī pārsniegt $180^{\circ}$;

**(B)** cik malu var būt šim daudzstūrim, ja zināms, ka minētie leņķi visi mazāki par $180^{\circ}$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** skat. 6. zīm.

![](LV.NOL.2001.7.2A.png){ width=500px }

6. zīm.

**(B)** šai gadījumā daudzstūris ir izliekts, tāpēc uz katra leņķa malas atrodas augstākais viena daudzstūra mala, un tā malu skaits nepārsniedz $6$; iepriekš redzējām, ka tas var būt no $3$ līdz $6$.


# <lo-sample/> LV.NOL.2001.7.3

Kādu mazāko daudzumu naturālu skaitļu var uzrakstīt uz papīra lapas, lai būtu spēkā īpašība: katrs naturāls skaitlis, kas nav mazāks par $800$ un nav lielāks par $2400$, atšķiras no kāda no uzrakstītajiem skaitļiem ne vairāk kā par $25\%$ no savas vērtības?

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

**(A)** pietiek ar trim skaitļiem $1000$; $1500$; $1800$. Visiem skaitļiem no $800$ līdz $1320$ noteikti der $1000$; visiem skaitļiem no $1320$ līdz $1600$ noteikti der $1500$; visiem skaitļiem no $1600$ līdz $2400$ noteikti der $1800$.

**(B)** ar diviem skaitļiem nepietiek. Viens no tiem nedrīkst pārsniegt $1000$ (lai "apkalpotu" skaitli $800$), otrs nedrīkst būt mazāks par $1800$ (lai "apkalpotu" skaitli $2400$). Bet tad skaitli $1380$ neapkalpo neviens no tiem abiem.


# <lo-sample/> LV.NOL.2001.7.4

Virknē uzrakstīti cipari no $1$ līdz $9$ (skat. 2. zīm.):

$$1\ 2\ 3\ 4\ 5\ 6\ 7\ 8\ 9$$

2. zīm.

Kādu lielāko daudzumu semikolu var ievietot starp blakus esošiem cipariem, lai tie sadalītu ciparu virkni tādu naturālu skaitļu pierakstos, no kuriem katriem diviem lielākais kopīgais dalītājs ir $1$? (Piemēram, $123;45678;9$ neder, jo $123$ un $9$ abi dalās ar $3$.)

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

**(A)** var ielikt $5$ semikolus, piemēram:

$$1; 23; 4; 5; 67; 89$$

**(B)** ja ieliks $6$ semikolus, tad vismaz divi no tiem būs aiz pāra cipariem, un atbilstošie skaitļi abi dalīsies ar $2$.


# <lo-sample/> LV.NOL.2001.7.5

Sākumā uz galda vienā kaudzē atrodas $2001$ konfekte. Ar vienu gājienu no tām kaudzēm, kas atrodas uz galda, atļauts izvēlēties vienu kaudzi, kurā ir vismaz $3$ konfektes, vienu no šīs kaudzes konfektēm apēst un atlikušās sadalīt divās kaudzēs (varbūt dažāda lieluma). Vai ar šādiem gājieniem var panākt, lai uz galda atrastos tikai kaudzītes, kas katra sastāv no tieši $3$ konfektēm?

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

<u>Atbilde:</u> nē.

<u>Pamatojums.</u> Ja izdara $n$ gājienus, tad apēd $n$ konfektes, un uz galda ir $n+1$ kaudzīte. Tātad $3(n+1)+n=2001$ un $4n=1998$, tātad $n$ nav vesels skaitlis - pretruna.


# <lo-sample/> LV.NOL.2001.8.1

Dots, ka $x+y=z+t$ un $x+z=y+t$. Pierādīt, ka $x\cdot y+z\cdot t=x\cdot z+y\cdot t$.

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

Atņemot dotās vienādības vienu no otras, iegūst $y=z$; tātad arī $x=t$. Līdz ar to
$$x\cdot y+z\cdot t=x\cdot y+y\cdot x=x\cdot z+y\cdot t.$$


# <lo-sample/> LV.NOL.2001.8.2

Uz riņķa līnijas atzīmēti $5$ punkti. Kādu lielāko daudzumu hordu ar abiem galapunktiem šajos punktos var novilkt, lai neveidotos neviens četrstūris ar visām virsotnēm atzīmētajos punktos?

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

To, ka var novilkt $8$ nogriežņus, skat. 7. zīm.

Ja novelk $9$ nogriežņus, tad ir nenovilkta viena "mala" (8. zīm.) vai viena "diagonāle" (9. zīm.). Abos gadījumos redzams, ka veidojas četrstūri.

![](LV.NOL.2001.8.2A.png){ width=100px }

7. zīm.

![](LV.NOL.2001.8.2B.png){ width=100px }

8. zīm.

![](LV.NOL.2001.8.2C.png){ width=100px }

9. zīm.


# <lo-sample/> LV.NOL.2001.8.3

Uzrakstiet kaut vienu desmitciparu skaitli, kam visi cipari ir dažādi un kam piemīt īpašība: izsvītrojot jebkurus $n$ ciparus ($n$ - jebkurš naturāls skaitlis, kas nepārsniedz $6$), atlikušie cipari (tai pašā secībā) veido saliktu skaitli. Pamatojiet savu risinājumu.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<u>Piemērs.</u> $7931864250$

<u>Pamatojums.</u> Ja paliek neizsvītrots kaut viens no $6$ pēdējiem cipariem, skaitlis dalās ar $2$ vai ar $5$. Ja tos visus izsvītro, palikušais skaitlis $7931$ dalās ar $11$.


# <lo-sample/> LV.NOL.2001.8.4

Četras horizontālas un četras vertikālas taisnes sadala kvadrātu $25$ taisnstūros. Tieši $4$ (ne vairāk un ne mazāk) no šiem taisnstūriem ir kvadrāti. Pierādiet, ka no šiem kvadrātiem var izvēlēties divus vienādus.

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

Pieņemsim, ka divi no $4$ kvadrātiem atrodas vienā un tai pašā horizontālajā (vertikālajā) joslā; tad tie ir vienādi. Ja tie visi atrastos $4$ dažādās horizontālās un $4$ dažādās vertikālās joslās, tad atlikušās horizontālās joslas platums vienāds ar atlikušās vertikālās joslas platumu; tātad to krustojumā veidojas piektais kvadrāts - pretruna.


# <lo-sample/> LV.NOL.2001.8.5

Andris un Jānis spēlē spēli. Viņi pamīšus izdara pa vienam gājienam; sāk Andris. Andris ar katru savu gājienu uzraksta vienu no cipariem deviņciparu skaitlī (vispirms pirmo, tad otro, trešo, ...), izmantojot tikai ciparus $1$ un $2$. Savukārt Jānis pēc katra Andra gājiena ar savu gājienu vai nu nedara neko, vai arī apmaina vietām divus jau uzrakstītus ciparus. Vai Jānis var panākt, ka beigās iegūtais deviņciparu skaitlis ir simetrisks (t.i., šis skaitlis ir viens un tas pats, lasot to "no sākuma" un "no gala")?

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

<u>Atbilde:</u> jā, var.

<u>Pamatojums.</u> Savos pirmajos $5$ gājienos Jānis nedara neko. Ja $6$., $7$., $8$., $9$. gājienā Andris ieraksta tādu pašu ciparu kā attiecīgi $4$., $3$., $2$., $1$. gājienā, Jānis arī nedara neko. Pretējā gadījumā Jānis apskata abus simetriski novietotos dažādos ciparus un samaina vidējo, $5.$ ciparu ar to no šiem abiem, kurš atšķiras no $5.$ cipara.


# <lo-sample/> LV.NOL.2001.9.1

Dots, $n$ – naturāls skaitlis. Pierādiet, ka vismaz viens no skaitļiem $n^3-n$ un $n^3+n$ dalās ar $10$.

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

Apgalvojuma pareizība seko, piemēram, no pēdējo ciparu tabulas:

| $n$ pēdējais cipars | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $n^3$ pēdējais cipars | $0$ | $1$ | $8$ | $7$ | $4$ | $5$ | $6$ | $3$ | $2$ | $9$ |

Iespējami daudzi ļoti dažādi atrisinājumi.


# <lo-sample/> LV.NOL.2001.9.2

Dots, ka $AB$ ir riņķa līnijas diametrs, bet $MN$ – tās horda, kas nav diametrs (visi punkti $A$, $B$, $M$, $N$ ir atšķirīgi). No punktiem $A$ un $B$ pret taisni $MN$ novilkti perpendikuli; to pamati ir attiecīgi $A_1$ un $B_1$. Pierādīt, ka $MA_1=NB_1$.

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

Novelkam no centra $O$ perpendikulu $OT$ pret $MN$. Tā kā $AO=BO$, tad saskaņā ar Talēsa teorēmu $A_1T=B_1T=x$. Saskaņā ar teorēmu par diametru, kas perpendikulārs hordai, $MT=NT=y$. Tālāk šķirojam divus gadījumus.

**(A)** horda $MN$ nekrusto diametru $AB$ (3. zīm.).

Redzam, ka vai nu $A_1M=B_1N=x-y$ (3.ᵃ zīm.), vai arī $A_1M=B_1N=x+y$ (3.ᵇ zīm.)

![](LV.NOL.2001.9.2A.png){ width=500px }

3. zīm.

**(B)** horda $MN$ krusto diametru $AB$ (4. zīm.)

![](LV.NOL.2001.9.2B.png){ width=450px }

4. zīm.

Tad vai nu $A_1M=B_1N=y-x$ (4.ᵃ zīm.), vai arī $A_1M=B_1N=y+x$ (4.ᵇ zīm.)


# <lo-sample/> LV.NOL.2001.9.3

Funkcijas $y=x^2+px+q$ grafiks krusto funkciju $y=x$ un $y=\frac{1}{2}x$ grafikus punktos $A$, $B$, $C$, $D$ tā kā parādīts 51.1. zīmējumā.

![](LV.NOL.2001.9.3.png){ width=250px }

51.1. zīm.

Pierādīt, ka $C_1D_1-A_1B_1=\frac{1}{2}$, ja $A_1$, $B_1$, $C_1$, $D_1$ ir to perpendikulu pamati, kas vilkti pret $Ox$ asi attiecīgi no punktiem $A$, $B$, $C$, $D$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja vienādojuma $x^2+px+q=x$ saknes ir $a$ un $d$, bet vienādojuma $x^2+px+q=0{,}5x$ saknes ir $b$ un $c$, tad $C_1D_1=d-c$ un $A_1B_1=b-a$. Tāpēc

$$
C_1D_1-A_1B_1=(d-c)-(b-a)=(a+d)-(b+c)
$$

Bet pēc Vjeta teorēmas $a+d=1-p$ un $b+c=0{,}5-p$. Tāpēc

$$
C_1D_1-A_1B_1=(1-p)-(0{,}5-p)=\frac{1}{2}.
$$


# <lo-sample/> LV.NOL.2001.9.4

Izliektā $100$-stūri novilktas vairākas diagonāles, kas to sadala trijstūros; nekādas divas no novilktajām diagonālēm nekrustojas. Kāds ir mazākais iespējamais un kāds – lielākais iespējamais to $100$-stūra virsotņu skaits, no kurām nav novilkta neviena diagonāle?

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

Apzīmēsim simtstūri ar $A_1A_2\ldots A_{100}$. Virsotni, no kuras nav novilkta diagonāle, sauksim par izolētu.

**(A)** novelkot visas diagonāles no $A_1$, iegūstam divas izolētas virsotnes;

**(B)** novelkot vispirms diagonāles $A_1A_3$, $A_3A_5$, $A_5A_7$, ..., $A_{97}A_{99}$, $A_{99}A_1$ un pēc tam sadalot $50$-stūri $A_1A_3A_5...A_{97}A_{99}$, iegūstam $50$ izolētas virsotnes $A_2$, $A_4$, ..., $A_{100}$;

**(C)** apskatām $50$ blakus esošu virsotņu pārus $(A_1; A_2)$, $(A_3; A_4)$, ..., $(A_{99}; A_{100})$. Ja būtu vairāk nekā $50$ izolētas virsotnes, tad divas no tām būtu no viena pāra. Bet tad tā $100$-stūra daļa, kas satur abas šīs virsotnes, būtu daudzstūris ar $\ge 4$ virsotnēm - pretruna;

**(D)** $100$-stūra leņķu summa ir $180^{\circ}\cdot 98$. Tā leņķi sadalās trijstūru leņķos, tāpēc trijstūru skaits ir $\frac{180^{\circ}\cdot 98}{180^{\circ}}=98$. Nav neviena trijstūra, kam visas malas būtu $100$-stūra malas. Tāpēc ir vismaz divi trijstūri, katram no kuriem divas malas ir simtstūra malas. Katrā šādā trijstūrī ir izolēta virsotne, tātad izolētu virsotņu ir vismaz $2$.


# <lo-sample/> LV.NOL.2001.9.5

Plakne sadalīta kvadrātiņos kā rūtiņu lapa; rūtiņas malas garums ir $1$. Uzzīmēta slēgta lauzta līnija, kuras visi posmi iet pa rūtiņu malām, un katra posma garums ir nepāra skaitlis. Vai šai līnijai var būt tieši

**(A)** $2000$,

**(B)** $2001$,

**(C)** $2002$ posmi?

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

**(A)** jā; skat. 5. zīm.

![](LV.NOL.2001.9.5A.png){ width=200px }

5.zīm.

**(B)** nē; horizontāli un vertikāli posmi atrodas pamīšus, tāpēc posmu skaitam jābūt pāra skaitlim;

**(C)** nē; $1001$ vertikālo posmu kopgarums būtu nepāra skaitlis, bet apejot pa lauzto līniju vienu pilnu "apli", vertikālo pārbīžu summai jābūt pāra skaitlim, jo uz augšu kopsummā esam pārbīdījušies par tikpat, par cik uz leju.


# <lo-sample/> LV.NOL.2001.10.1

Dots, ka $A$ un $B$ ir trīsciparu naturāli skaitļi, pie tam $A$ simtu cipars sakrīt ar $B$ vienu ciparu, bet $B$ simtu cipars sakrīt ar $A$ vienu ciparu. Zināms arī, ka $A - B = 297$ un $B$ ciparu summa ir $23$. Atrast $A$ un $B$.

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

Apzīmējam $A=\overline{xyz}=100x+10y+z$, tad $B=\overline{ztx}=100z+10t+x$. Iegūstam vienādojumus

$$
99(x-z)+10(y-t)=297 \qquad (1)
$$

$$
x+z+t=23 \qquad (2)
$$

Ievērojam, ka $|y-t|\le 9$, tāpēc $|10(y-t)|\le 90$.

Tā kā $99\cdot 2=198$ un $99\cdot 4=396$, no $(1)$ seko $x-z=3$; tad $y-t=0$ un $y=t$. No $(2)$ iegūstam $2z+3+t=23$ un $t=20-2z$.

Tā kā $t$ ir cipars, tad $z\ge 6$; tā kā $x=z+3$ ir cipars, tad $z\le 6$. Tāpēc $z=6$, $x=9$, $y=t=8$ un $A=986$, $B=689$.


# <lo-sample/> LV.NOL.2001.10.2

Kvadrāts sastāvēja no $4 \cdot 4$ vienādām kvadrātiskām rūtiņām. Vienu stūra rūtiņu izgrieza un atlikušo figūru sagrieza trijstūros ar vienādiem laukumiem. Kāds ir mazākais iespējamais šo trijstūru skaits?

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

**(A)** iespējami $10$ trijstūri (skat. 6.zīm.);

![](LV.NOL.2001.10.2A.png){ width=100px }

6.zīm.

**(B)** gan uz $AB$, gan uz $BC$ atrodas kāda trijstūra mala. Vismaz viena no tām nav garāka par $1$, un tai perpendikulārais augstums nav garāks par $3$. Tāpēc viena trijstūra laukums nav lielāks par $\frac{3}{2}$. Tāpēc trijstūru ir vismaz $15:1{,}5=10$.


# <lo-sample/> LV.NOL.2001.10.3

Divas riņķa līnijas krustojas punktos $A$ un $B$. Novilkta taisne, kas krusto šīs riņķa līnijas punktos $M, N, K, L$ tā, kā parādīts 51.2. zīmējumā. Pierādiet, ka $\angle MAN = \angle KBL$.

![](LV.NOL.2001.10.3.png){ width=250px }

51.2. zīm.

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

$\angle MAN=\angle MAB-\angle NAB=\angle MKB-\angle NLB=\angle KBL$ (pēc $\triangle KBL$ ārējā leņķa īpašības).

![](LV.NOL.2001.10.3A.png){ width=200px }

7. zīm.


# <lo-sample/> LV.NOL.2001.10.4

Izsacīt izteiksmes

$$
\sqrt{1+\frac{1}{1^2}+\frac{1}{2^2}}+\sqrt{1+\frac{1}{2^2}+\frac{1}{3^2}}+\sqrt{1+\frac{1}{3^2}+\frac{1}{4^2}}+\cdots+\sqrt{1+\frac{1}{9^2}+\frac{1}{10^2}}
$$

vērtību kā galīgu decimāldaļskaitli.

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

Ievērojam, ka
$$
\sqrt{1+\frac{1}{n^2}+\frac{1}{(n+1)^2}}=\frac{\sqrt{(n+1)^2n^2+(n+1)^2+n^2}}{n(n+1)}=\frac{\sqrt{n^4+2n^3+3n^2+2n+1}}{n(n+1)}=
$$
$$
=\frac{n^2+n+1}{n^2+n}=1+\frac{1}{n(n+1)}
$$
Tāpēc apskatāmā summa ir
$$
9+\frac{1}{1\cdot 2}+\frac{1}{2\cdot 3}+\ldots+\frac{1}{9\cdot 10}=9+\left(1-\frac{1}{2}+\frac{1}{2}-\frac{1}{3}+\ldots+\frac{1}{9}-\frac{1}{10}\right)=9,9.
$$


# <lo-sample/> LV.NOL.2001.10.5

Volejbola turnīrā katra komanda spēlēja ar katru tieši vienu reizi; neizšķirtu nav. Ir zināms: lai kuru komandu mēs izvēlētos (apzīmēsim to ar $A$), tā ir izcīnījusi tieši tikpat uzvaru, cik kopā izcīnījušas visas tās komandas, pret kurām $A$ uzvarēja. Kāds ir iespējamais komandu skaits šajā turnīrā? (Nevienā turnīrā nav mazāk par $2$ komandām.)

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

<u>Atbilde:</u> $3$ vai $4$.

<u>Risinājums.</u> Piemērus ar $3$ vai $4$ komandām skat. 8.zīm. Skaidrs, ka komandu skaits nevar būt $2$.

![](LV.NOL.2001.10.5A.png){ width=250px }

8. zīm.

Ievērosim, ka $x$ komandas savā starpā kopā izspēlē $(x-1)+(x-2)+\ldots+2+1=\frac{x(x-1)}{2}$ spēles un izcīna tikpat uzvaras. Tā kā vidēji uz vienu komandu ir $\frac{x-1}{2}$ uzvaras, tad ir komanda ar vismaz $\frac{x-1}{2}$ uzvarām.

Apzīmēsim turnīra komandu skaitu ar $x$ un pieņemsim, ka lielākais uzvaru skaits vienai komandai ir $y$; apzīmēsim šo komandu ar $A$. Tās $y$ komandas, kas zaudējušas pret $A$, savā starpā spēlējušas $\frac{y(y-1)}{2}$ spēles, kurās izcīnītas $\frac{y(y-1)}{2}$ uzvaras; bez tam viņām varbūt ir vēl kādas citas uzvaras. Tāpēc $y\geq \frac{y(y-1)}{2}$, no kurienes seko $y\leq 3$.

Ja $y=3$, tad $A$ izcīnījusi $3$ uzvaras pret $B$, $C$, $D$; $B$, $C$ un $D$ savā starpā arī ir $3$ uzvaras. Ja būtu vēl kāda komanda $E$, tad tā uzvarējusi gan pret $A$, gan pret $B$, $C$, $D$ (citādi $B$, $C$, $D$ kopā būtu vairāk par $3$ uzvarām), un tā ir pretruna ar to, ka $A$ ir vislielākais uzvaru skaits. Tātad šajā gadījumā citu komandu nav, un turnīrā piedalās $4$ komandas.

Ja $y=2$, tad no iepriekš iegūtās nevienādības $y\geq \frac{x-1}{2}$ seko, ka $x\leq 5$. Mums tikai jānoskaidro, vai nevar būt $x=5$. Pie $x=5$ tiek izspēlētas $10$ spēles un izcīnītas $10$ uzvaras; ja lielākais uzvaru skaits ir $2$, tad **visām** komandām ir pa $2$ uzvarām, un tā ir pretruna ar uzdevuma nosacījumiem. Tāpēc $x\neq 5$.

Beidzot, ja $y=1$, tad no $y\geq \frac{x-1}{2}$ seko $x\leq 3$. Tātad citu iespēju bez sākumā uzrādītajām nav.


# <lo-sample/> LV.NOL.2001.11.1

Ar $[a]$ apzīmējam lielāko veselo skaitli, kas nepārsniedz $a$. Atrisināt pozitīvos skaitļos vienādojumu

$$
x\cdot [x\cdot [x]]=41.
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

Ja $x\geq 4$, tad vienādojuma kreisā puse nav mazāka par $64$; ja $x<3$, tad vienādojuma kreisā puse nepārsniedz $27$. Tāpēc $3\leq x<4$ un $[x]=3$. Iegūstam vienādojumu $x\cdot [3x]=41$. Tā kā $9\leq 3x<12$, šķirojam variantus:

**(A)** $[3x]=9$, $9x=41$, $x=4\frac{5}{9}$ - neder.

**(B)** $[3x]=10$, $10x=41$, $x=4\frac{1}{10}$ - neder.

**(C)** $[3x]=11$, $11x=41$, $x=3\frac{8}{11}$ - der (nepieciešama pārbaude).


# <lo-sample/> LV.NOL.2001.11.2

Dots, ka $\triangle ABC$ ir vienādsānu trijstūris ($AB=BC$) un $ABMN$ – paralelograms, pie tam $NC\perp AC$. Pierādīt, ka taisne $CN$ krusto nogriezni $BM$ tā viduspunktā.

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

Pagarinām $AB$ līdz krustpunktam $T$ ar $CN$. Taisnleņķa trijstūrī $ACT$ punkts $B$ atrodas uz malas $AC$ vidusperpendikula, tātad uz viduslīnijas; tāpēc $BT=AB$. Tā kā $ABMN$ - paralelograms, tad $MN=AB=BT$ un $MN\parallel BT$ (jo $MN\parallel AB$). Tāpēc $BTMN$ ir paralelograms, no kā seko vajadzīgais (skat. 9.zīm.).

![](LV.NOL.2001.11.2A.png){ width=100px }

9.zīm.


# <lo-sample/> LV.NOL.2001.11.3

Kādiem naturāliem $k$ skaitlis $k^k+1$ ir pirmskaitlis, kas mazāks par $10^{19}$?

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

Der $k=1$; neder citi nepāra skaitļi $k$, jo tad $k^k+1$ ir pāra skaitlis, kas lielāks par $2$. Der $k=2$ ($2^2+1=5$) un $k=4$ ($4^4+1=257$).

Ja $k=a\cdot 2^n$, kur $a$ - nepāra skaitlis, kas lielāks par $1$, tad $k^k+1=k^{a\cdot 2^n}+1^a=\left(k^{2^n}\right)^a+1^a$ dalās ar $k^{2^n}+1$, tātad nav pirmskaitlis. Pie $k=8$ iegūstam, ka $8^8+1=(2^8)^3+1^3$ dalās ar $2^8+1$, tātad nav pirmskaitlis; pie $k=16$ iegūstam $16^{16}=2^{64}=2^4\cdot (2^{10})^6>16\cdot (1000)^6=16\cdot 10^{18}>10^{19}$. Tātad vienīgās $k$ vērtības ir $1$; $2$; $4$.


# <lo-sample/> LV.NOL.2001.11.4

Dots, ka $n\ge 2$ -- naturāls skaitlis. Virkni, kurā pa reizei izrakstīti visi naturālie skaitļi no $1$ līdz $n$ ieskaitot, sauksim par labu, ja tieši viens skaitlis ir lielāks par tam šajā virknē sekojošo skaitli. Cik ir labu virkņu? Atbildiet uz šo jautājumu

**(A)** ja $n=5$,

**(B)** vispārīgajā gadījumā.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(B)** Apskatīsim uzreiz vispārīgo gadījumu. Labo virkņu skaitu apzīmēsim ar $f(n)$. Viegli pārbaudīt, ka $f(2)=1$. Apskatīsim labās virknes garumā $n+1$. Tās iedalās divās grupās:

1) virknes, kurās pēdējais loceklis ir $n+1$.

Skaidrs, ka šādu virkņu ir $f(n)$, jo saskaņā ar uzdevuma nosacījumiem pa kreisi no $n+1$ jāizvieto skaitļi no $1$ līdz $n$.

2) virknes, kurās $n+1$ atrodas $1$., $2$., ..., $n$-jā vietā. Tad $n+1$ noteikti ir lielāks par savu sekotāju. Tāpēc gan pa kreisi, gan pa labi no $n+1$ skaitļi ir monotoni augošā secībā. Tātad katram šādam $n+1$ novietojumam virkni viennozīmīgi nosaka to skaitļu **kopa**, kas atrodas pa kreisi no $n+1$. Par šādu kopu var kalpot jebkura kopas $\{1;\ 2;\ \ldots;\ n\}$ apakškopa (ieskaitot tukšo), kas nesakrīt ar pašu $\{1;\ 2;\ \ldots;\ n\}$; tādu apakškopu ir $2^n-1$, tātad apskatāmā tipa virkņu ir $2^n-1$.

Rezultātā iegūstam $f(n+1)=f(n)+2^n-1$.

Saskaitot vienādības
$$
\begin{aligned}
f(n)&=f(n-1)+2^{n-1}-1\\
f(n-1)&=f(n-2)+2^{n-2}-1\\
&\vdots\\
f(3)&=f(2)+2^2-1\\
f(2)&=1
\end{aligned}
$$
iegūstam $f(n)=1+(2^2+2^3+\ldots+2^{n-1})-(n-2)=2^n-n-1$.

**(A)** Pie $n=5$ labo virkņu skaits ir $26$.


# <lo-sample/> LV.NOL.2001.11.5

Uz riņķa līnijas atzīmēti $m$ punkti, kas to sadala $m$ vienādos lokos. Jāatzīmē $5$ no šiem punktiem tā, lai visi taisnes nogriežņi, kas savieno divus no atzīmētajiem punktiem, būtu dažāda garuma. Vai to var izdarīt, ja

**(A)** $m=19$,

**(B)** $m=21$,

**(C)** $m=20$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Hordas garumu izsacīsim ar mazo loku skaitu mazākajā no riņķa līnijas lokiem, kurus šī horda savelk.

**(A)** nē. Vajadzīgi $10$ dažādi attālumi, bet ir tikai $9$ dažādi iespējamie hordu garumi.

**(B)** jā. Ja dalījuma punktus pēc kārtas sanumurē ar skaitļiem $1;\ 2;\ \ldots;\ 21$, tad var ņemt punktus ar numuriem $1;\ 2;\ 5;\ 15;\ 17$.

**(C)** nē. Izkrāsosim dalījuma punktus pamīšus baltus un sarkanus. Iespējami hordu garumi no $1$ līdz $10$, tāpēc tiem visiem jārealizējas. Jābūt $5$ (nepāra skaitam!) nepāra garumiem. Ja starp izvēlētajiem punktiem $x$ balti un $y$ sarkani, tad nepāra garumu hordu ir $x\cdot y$. Bet $x+y=5$, tāpēc vai nu $x$, vai $y$ (un tātad arī $x\cdot y$) ir pāra skaitlis – pretruna.


# <lo-sample/> LV.NOL.2001.12.1

Skaitļu virknē pirmais un otrais loceklis abi ir $1$, bet katrs nākošais vienāds ar abu iepriekšējo summu. Vai ar $5$ dalās šīs virknes

**(A)** $21$-ais,

**(B)** $2000$-ais loceklis?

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

Katra nākošā virknes locekļa atlikums, dalot ar $5$, iegūstams, saskaitot abu iepriekšējo locekļu atlikumus, ja tos dala ar $5$, un iegūto summu dalot ar $5$ ar atlikumu. To ievērojot, virknes pirmo $22$ locekļu atlikumi, dalot ar $5$, ir sekojoši:

$1,\ 1,\ 2,\ 3,\ 0,\ 3,\ 3,\ 1,\ 4,\ 0,\ 4,\ 4,\ 3,\ 2,\ 0,\ 2,\ 2,\ 4,\ 1,\ 0,\ 1,\ 1,\ \ldots$

No šejienes jau redzam, ka virknes $21$-ais loceklis ar $5$ nedalās. Tālāk, tā kā $1.$ un $2.$ locekļu atlikumi $(1;1)$ ir tādi paši kā $21.$ un $22.$ locekļu atlikumi, tad atlikumu virkne ir periodiska ar periodu $20$. Tāpēc virknes $2000$-ais loceklis dalās ar $5$.


# <lo-sample/> LV.NOL.2001.12.2

Divas riņķa līnijas krustojas punktos $A$ un $B$. Pirmās riņķa līnijas centrs ir $O$; tas atrodas ārpus otrās riņķa līnijas. Punkts $M$ pieder pirmajai riņķa līnijai un atrodas otrās riņķa līnijas iekšpusē. Stari $AM$ un $BM$ krusto otro riņķa līniju punktos $C$ un $D$. Pierādiet, ka $OM \perp CD$.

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

![](LV.NOL.2001.12.2A.png){ width=200px }

10. zīm.

Apzīmējam $OM$ un $CD$ krustpunktu ar $E$. No ievilktu leņķu, centra leņķu, krustleņķu un vienādsānu trijstūra $MOB$ leņķu īpašībām
$$
\angle MDE+\angle DME=\angle BAM+\angle OMB=\frac{1}{2}\angle BOM+\frac{180^{\circ}-\angle BOM}{2}=90^{\circ},
$$
tātad $\angle DEM=180^{\circ}-90^{\circ}=90^{\circ}$, k.b.j. (skat. 10. zīm.)


# <lo-sample/> LV.NOL.2001.12.3

Nurga izdomājis jaunu darbību ar reāliem skaitļiem. Ja šo darbību pielieto skaitļiem $a$ un $b$, tad rezultātu apzīmē ar $a*b$. Ir zināms, ka patvaļīgiem reāliem skaitļiem $a$, $b$ un $c$ (vienalga, dažādiem vai vienādiem) pastāv vienādība

$$(a*b)*c=a+b+c.$$

Pierādīt, ka

**(A)** ja $x*y=x*z$, tad $y=z$;

**(B)** $x*y=y*x$ visiem reāliem skaitļiem $x,y$;

**(C)** $x*y=x+y$ visiem reāliem skaitļiem $x,y$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $x+y+t=(x\ast y)\ast t=(x\ast z)\ast t=x+z+t$, tāpēc $y=z$.

**(B)** Apzīmējam $x\ast y=e$, $y\ast x=f$. Tad $e\ast z=x+y+z=y+x+z=f\ast z$. Tāpēc $e+z+t=(e\ast z)\ast t=(f\ast z)\ast t=f+z+t$; tātad $e=f$.

**(C)** Apzīmējam $x\ast 0=a$. Tad $a\ast 0=(x\ast 0)\ast 0=x+0+0=x$. Tālāk $2\cdot a=a+0+a=(a\ast 0)\ast a=x\ast a=a\ast x=(x\ast 0)\ast x=x+0+x=2\cdot x$, tātad $a=x$. Tātad $a\ast 0=a$, tāpēc arī $x\ast 0=x$. Iegūstam $x+y=x+y+0=(x\ast y)\ast 0=x\ast y$, k.b.j.


# <lo-sample/> LV.NOL.2001.12.4

Ap apaļu galdu ar seju pret to sēž $4$ dažādu valstu pārstāvji. Ja $A$ un $B$ ir divi cilvēki no vienas valsts, tad $A$ labais kaimiņš un $B$ labais kaimiņš noteikti ir no dažādām valstīm. Kāds ir lielākais iespējamais cilvēku skaits pie galda?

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

**Atbilde:** $16$.

**Risinājums.** Ja cilvēku būtu vairāk par $16$, tad no kādas valsts būtu vismaz $5$ pārstāvji. Tiem nevar atrast kaimiņus pa labi no dažādām valstīm.

$16$ cilvēku izvietojums var būt, piemēram,

$$1,\ 4,\ 4,\ 1,\ 1,\ 2,\ 3,\ 2,\ 4,\ 2,\ 2,\ 1,\ 3,\ 4,\ 3,\ 3.$$


# <lo-sample/> LV.NOL.2001.12.5

Cik atrisinājumu reālos skaitļos ir vienādojumu sistēmai

$$
\begin{cases}
x+y^2+z^4=0\\
y+z^2+x^4=0\\
z+x^2+y^4=0
\end{cases}
\ ?
$$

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

**Atbilde:** divi.

**Risinājums.** Pieņemsim, ka $(x;\ y;\ z)$ ir sistēmas atrisinājums. Tad $x\le 0$, $y\le 0$, $z\le 0$. Varam pieņemt, ka $|x|\le |y|$ un $|x|\le |z|$. Tad

$$y^2+z^4=|x|\le |y|=z^2+x^4,\ \text{tāpēc } z^2-y^2\ge z^4-x^4\ge 0$$

un

$$y^2+z^4=|x|\le |z|=x^2+y^4,\ \text{tāpēc } y^4-z^4\ge y^2-x^2\ge 0.$$

No nevienādībām $z^2-y^2\ge 0$ un $y^4-z^4\ge 0$ seko $|y|=|z|$, tad no $y^2+z^4\le x^2+y^4$ seko $|x|\ge |y|$, kas kopā ar sākotnējo pieņēmumu $|x|\le |y|$ dod $|x|=|y|=|z|$. Tā kā $x\le 0$, $y\le 0$, $z\le 0$, tad $x=y=z$.

Tāpēc sistēma reducējas par vienādojumu $x^4+x^2+x=0$ jeb $x(x^3+x+1)=0$. Tā kā $x^3+x+1$ ir monotoni augoša funkcija, tad $x^3+x+1=0$ tieši vienai $x$ vērtībai (kas nav $0$).
