# <lo-sample/> LV.AMO.1998.5.1

Divu naturālu skaitļu summa ir $1001$. Vai to reizinājums var būt $8991$?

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

Ja divu naturālu skaitļu summa ir $1001$, tad viens no tiem ir pāra un otrs nepāra skaitlis. 
Tādēļ to reizinājums būs pāra skaitlis un tas nevar būt $8991$.


# <lo-sample/> LV.AMO.1998.5.2

Zvaigznīšu vietā (skat. 1. zīm.) ierakstīt pa vienam burtam $a$, $b$, $c$ tā, lai katrā kolonnā un katrā rindiņā būtu sastopami visi trīs burti. Pietiek uzrādīt vienu veidu, kā to izdarīt.

![](LV.AMO.1998.5.2.png){ width=100px }

1. zīm.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.5.3

Cik no $1$ līdz $1998$ ieskaitot ir tādu naturālu skaitļu, kuru ciparu summa dalās ar $5$?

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

Izrakstīsim dažus pirmos skaitļus, kam ciparu summa dalās ar $5$: 

$$5;\, 14;\, 19;\, 23;\, 28;\, 32;\, 37;\, 41;\, 46;\, 50;\, 55;\, 64;\, 69; \ldots$$

Šos skaitļus var sadalīt pa pāriem tā, ka katrā desmitā 
(intervālā $[10;19]$, $[20; 29]$, $[30; 39]$ utt.) ir tieši divi skaitļi ar vajadzīgo 
ciparu summu: $(14;19)$, $(23; 28)$ utt. Ja viens no tiem beidzas ar ciparu $0,1,2,3,4$, 
tad otrs beidzas attiecīgi ar ciparu $5,6,7,8,9$. 
Pēdējais šāds pāris būs $(1991; 1996)$. 

Pavisam ir $199$ pāri un vēl arī pats pirmais skaitlis ar ciparu summu $=5$, kuram pāra nav ($5$). 
Tadēļ ir pavisam $2 \cdot 199 + 1 = 399$ skaitļi, kam ciparu summa dalās ar $5$. 


# <lo-sample/> LV.AMO.1998.5.4

Kvadrāts sastāv no $4\cdot 4$ rūtiņām. Skudra rāpo pa kvadrātu, katrā rūtiņā nonākot tieši vienu reizi un beidzot kustību tajā pašā rūtiņā, kurā to sākusi, turklāt kustība notiek tikai paralēli kvadrāta malām. Katras rūtiņas iekšpusē skudra izdara ne vairāk kā vienu pagriezienu. Kāds lielākais pagriezienu skaits var būt skudras maršrutā? (Skudra nevienu brīdi nerāpo pa rūtiņu malām).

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.5.5

**Kāsītis** sastāv no diviem stienīšiem ar garumiem $1$ un $2$, kas savienoti ar galiem taisnā leņķī (skat. 2. zīm.) Vai no kāsīšiem var salikt

**(A)** kvadrātisku režģi ar izmēriem $4\cdot 4$ rūtiņas,

**(B)** kvadrātisku režģi ar izmēriem $5\cdot 5$ rūtiņas,

ja rūtiņas malas garums ir $1$? Kāsīši drīkst krustoties, bet nedrīkst daļēji vai pilnīgi sakrist. (Skat. 3. zīm., kur salikts režģis ar izmēriem $3\cdot 3$ rūtiņas.)

![](LV.AMO.1998.5.5.png){ width=150px }

2. zīm.

3. zīm.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.6.1

Ar cik nullēm beidzas visu nepāra skaitļu reizinājums no $1$ līdz $25$ ieskaitot?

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

Pamatosim, ka šī reizinājuma beigās nav nevienas nulles. 
Lai skaitlis beigtos ar vienu (divām, trim utt.) nullēm, tam jādalās ar $10$ jeb jābūt pāra skaitlim. 
Toties, reizinot tikai nepāra skaitļus, rezultāts vienmēr ir nepāra skaitlis, kas vienmēr beidzas 
ar kādu nepāra ciparu $1,3,5,7,9$. 


# <lo-sample/> LV.AMO.1998.6.2

Kuba katra skaldne sadalīta $4$ vienādās kvadrātiskās rūtiņās. Vai kuba virsmu var pilnībā aplīmēt ar sešām tādām figūrām, kāda parādīta 4. zīm. (katra figūra sastāv no $4$ tādām pašām rūtiņām, kādās sadalītas kuba skaldnes)?

![](LV.AMO.1998.6.2.png){ width=70px }

4. zīm.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.6.3

Rīmu ciemā dzīvo $7$ rīmas. Pirmais no tiem var apēst milzu torti $3$ dienās, otrais - $4$ dienās, $\ldots$, septītais - $9$ dienās. Kādam mazākajam daudzumam rīmu jāķeras pie ēšanas, lai, ēdot vienlaicīgi, apēstu torti ne ilgākā laikā kā $1$ dienā?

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

Aplūkojam tortes daudzumu, ko var apēst viens, divi, utt. rīmas tieši $1$ dienā - un pirmkārt 
izvēlēsimies tos, kuri ēd visātrāk. 
Iegūstam $1/3$, $1/3+1/4$, $1/3 + 1/4 + 1/5$, utt. 
Ievērojam, ka 

$$\frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6} = \frac{1}{2} + \frac{1}{4} + \frac{1}{5} = \frac{3}{4} + \frac{1}{5} = \frac{19}{20}.$$

Jau nākamais rīma, kurš 1 dienā apēstu $1/7$ no tortes pārsniegs trūkstošo $1/20$ - un 
pirmie pieci rīmas $1$ pilnā dienā apēstu vairāk nekā $1$ torti. Tāpēc vienai tortei viņiem vajadzēs 
mazāk nekā $1$ pilnu dienu. 

Secinām, ka mazākais skaits ir pieci, bet ar četriem nepietiek, jo pat, izvēloties ātrākos, 
viņi 1 dienā apēstu tikai $19/20 = 0.95$ no tortes.

# <lo-sample/> LV.AMO.1998.6.4

**(A)** Vai var atrast trīs tādus dažādus naturālus skaitļus, ka neviens no tiem nedalās ar otru, bet katru divu reizinājums dalās ar trešo?

**(B)** Vai var atrast četrus tādus dažādus naturālus skaitļus, ka neviens no tiem nedalās ar otru, bet katru triju reizinājums dalās ar ceturto?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.6.5

Vai vairāk ir sešciparu pāra skaitļu ar ciparu summu $45$, vai sešciparu nepāra skaitļu ar ciparu summu $47$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.7.1

Dots, ka $a$, $b$, $c$, $d$ - naturāli skaitļi. Vai skaitlis $(6 \cdot a+1)(6 \cdot b+1)(6 \cdot c+1)(6 \cdot d+1)-1$ noteikti dalās ar $6$?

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

Pamatosim šādu apgalvojumu: Ja divi skaitļi $m$ un $n$ abi dod atlikumu $1$, dalot ar $6$, tad arī to reizinājums $mn$ dod atlikumu $1$, dalot ar $6$. 

Pierādījums: Izteiksim skaitļus $m = 6p+1$ un $n = 6q + 1$, kur $p,q$ ir veseli skaitļi. Tā var izteikt, jo abi tie ir par $1$ lielāki nekā skaitļi, kas dalās ar $6$. 
Reizinājums $mn = (6p+1)(6q+1) = 36pq + 6p + 6q + 1$. Šajā izteiksmē $36pq + 6p + 6q = 6(6pq + p + q)$ dalās ar $6$. Tāpēc reizinājums $mn$ ir skaitlis, 
kas dalās ar $6$ plus $1$ (tātad dod atlikumu $1$). 

No šī apgalvojuma seko, ka $(6 \cdot a+1)(6 \cdot b+1)$ un $(6 \cdot c+1)(6 \cdot d+1)$ arī dod atlikumu $1$, dalot ar $6$. 
Arī to reizinājums $(6 \cdot a+1)(6 \cdot b+1)(6 \cdot c+1)(6 \cdot d+1)$ dod atlikumu $1$. Atņemot $1$ no šāda skaitļa dod 
rezultātu, kas dalās ar $6$ bez atlikuma. 


# <lo-sample/> LV.AMO.1998.7.2

Rindā stāv $n$ dažāda auguma skolnieki. Pats kreisais no tiem ir īsāks par pašu labējo. Vai noteikti atradīsies tāds skolnieks, 
kura kaimiņš pa kreisi īsāks nekā viņa kaimiņš pa labi? Atrisināt uzdevumu, ja

**(A)** $n=10$,  
**(B)** $n=11$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Izveidosim tādu skolēnu garumu virkni tā, lai katriem trim skolēniem $a, b, c$, kuri stāv 
šajā virknē pēc kārtas, izpildītos nevienādība $a > c$.

$$5;\; 10;\; 4;\; 9;\; 3;\; 8;\; 2;\; 7;\; 1;\; 6.$$

Šeit svarīga ir tikai skaitļu secība; ja vēlamies reālus skolēnu garumus centimetros, var visiem skaitļiem 
pieskaitīt, piemēram, $160$. 
Esam pamatojuši, ka ir iespējami $10$ skolēni ar dažādiem garumiem, starp kuriem neatrodas skolēns, kura
kaimiņš pa kreisi īsāks nekā viņa kaimiņš pa labi, bet pats kreisais skolēns ($5$ vienības garš) ir īsāks nekā pats 
labējais skolēns ($6$ vienības garš).


**(B)** Jā, noteikti atradīsies skolnieks, kura kreisais kaimiņš ir īsāks par labo kaimiņu. 
Pamatosim no pretējā un pieņemsim, ka vienmēr kreisais kaimiņš ir garāks par labo kaimiņu, jo viņu garumi visi ir dažādi. 
Apzīmēsim skolnieku garumus ar $a_1,a_2,a_3,\ldots,a_{10},a_{11}$. 

* Skolnieka $a_2$ kreisais kaimiņš $a_1$ ir garāks par labo kaimiņu $a_3$ ($a_1 > a_3$),
* Skolnieka $a_4$ kreisais kaimiņš $a_3$ ir garāks par labo kaimiņu $a_5$ ($a_3 > a_5$),
* Skolnieka $a_6$ kreisais kaimiņš $a_5$ ir garāks par labo kaimiņu $a_7$ ($a_5 > a_7$),
* Skolnieka $a_8$ kreisais kaimiņš $a_7$ ir garāks par labo kaimiņu $a_9$ ($a_7 > a_9$),
* Skolnieka $a_{10}$ kreisais kaimiņš $a_9$ ir garāks par labo kaimiņu $a_{11}$ ($a_9 > a_{11}$). 

Izrakstām visas nevienādības starp skolēniem nepāra vietās: 

$$a_1 > a_3 > a_5 > a_7 > a_9 > a_{11}.$$ 

Šajā gadījumā iegūstam $a_1 > a_{11}$, kas ir pretruna ar to, ka pats kreisais ir īsāks par pašu labējo. 
Tādēļ nevarēja pieņemt, ka katram skolēnam kreisais kaimiņš ir garāks par labo kaimiņu.


# <lo-sample/> LV.AMO.1998.7.3

Ievietot izteiksmē $1:2:3:4:5:6:7:8:9:10$ iekavas tā, lai izteiksmes vērtība būtu $7$. Centieties atrast $3$ veidus, kā to izdarīt.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.7.4

Uzzīmētas divas lauztas līnijas; katra no tām sastāv no četriem posmiem. Cik kopīgu punktu tām var būt?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.7.5

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Dažās rūtiņās jānovieto pa prožektoram tā, lai neviens prožektors neapgaismotu nevienu citu. (Atkarībā no tā, kādā virzienā pagriezts, prožektors apgaismo visas rūtiņas vai nu pa labi, vai pa kreisi, vai uz augšu, vai uz leju no savas atrašanās vietas, skat., piem., 5. zīm.) Kādu lielāko daudzumu prožektoru var izvietot, ja neviens no tiem neatrodas pie kvadrāta malas?

![](LV.AMO.1998.7.5.png){ width=150px }

5. zīm.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.8.1

Dots, ka $a+b+c=0$ un $a \ne 0$. Pierādīt, ka vienādojumam $a \cdot x^2+b \cdot x+c=0$ ir saknes (varbūt vienādas), un izsacīt tās, neizmantojot kvadrātsaknes zīmi.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.8.2

No cipariem $1,2,\ldots,9$ izveidot vairāku naturālu skaitļu decimālos pierakstus tā, lai to reizinājums dalītos ar $3^{10}$. Katru ciparu jāizmanto tieši vienu reizi. (Pietiek parādīt vienu veidu, kā to izdarīt.)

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.8.3

Trijstūra $ABC$ iekšpusē atrodas punkts $O$. Zināms, ka visi trijstūri $AOB$, $BOC$, $COA$ ir vienādsānu (nav zināms, kuras malas kurā trijstūrī ir savstarpēji vienādas). Pierādīt, ka $O$ ir trijstūra $ABC$ apvilktās riņķa līnijas centrs.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.8.4

Pasaku meža rūķīši gada laikā sarīkoja $38$ sapulces. Katrā sapulcē piedalījās $10$ rūķīši, pie tam katri divi rūķīši kopā piedalījās ne vairāk kā vienā sapulcē. Pierādīt ka pasaku mežā dzīvo vismaz $64$ rūķīši.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.8.5

Taisnstūris ar izmēriem $6 \times 8$ sadalīts vienādās kvadrātiskās rūtiņās ar izmēriem $1 \times 1$, novelkot $5$ horizontālas un $7$ vertikālas dalījuma līnijas. Vai šo taisnstūri var pārklāt ar $24$ domino kauliņiem (katra kauliņa izmēri ir $1 \times 2$) tā, lai katra dalījuma līnija krustotu tieši divus domino kauliņus? Vai līdzīga pārklāšana iespējama taisnstūrim ar izmēriem $8 \times 10$?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.9.1

Vai var izvietot naturālos skaitļus no $1$ līdz $11$ (katru vienu reizi) pa riņķa līniju tā, lai katri divi blakus esošie skaitļi atšķirtos viens no otra ne vairāk kā par $2$?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.9.2

Kvadrātvienādojuma $x^2+px+q=0$ saknes ir $D$ un $1-D$ ($D$ - šī vienādojuma diskriminants). Aprēķināt $p$ un $q$.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.9.3

Punkts $M$ ir paralelograma $ABCD$ malas $AD$ viduspunkts. Punkts $K$ ir tā perpendikula pamats, kas no $B$ novilkts pret taisni $CM$. Pierādīt, ka $AB=AK$.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.9.4

Kvadrāts sastāv no $7 \times 7$ rūtiņām. Kādu mazāko rūtiņu daudzumu jānokrāso, lai katrā taisnstūrī, kas sastāv no $3$ rūtiņām, būtu vismaz viena nokrāsota rūtiņa?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.9.5

Vai var izrakstīt rindā naturālos skaitļus

**(A)** no $1$ līdz $4$ ieskaitot,

**(B)** no $1$ līdz $8$ ieskaitot,

**(C)** no $1$ līdz $16$ ieskaitot

tā, lai izpildītos īpašība: ja $a$ atrodas pa kreisi no $b$, bet $b$ - pa kreisi no $c$, tad $b \ne \frac{a+c}{2}$

($a$, $b$, $c$ - patvaļīgi izrakstītie skaitļi)?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.10.1

Trīsciparu skaitlī ciparus pārlika citā kārtībā. Vai iegūtā un sākotnējā skaitļa starpība var būt

**(A)** $99$,

**(B)** $100$?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.10.2

Uz šaurleņķu trijstūra $ABC$ malām kā pamatiem ārpus $ABC$ konstruēti regulāri trijstūri. Pierādīt, ka šiem regulārajiem trijstūriem apvilktās riņķa līnijas krustojas vienā punktā.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.10.3

Atrisināt vienādojumu

$$(x^2+x+1)^3+(x^2-2x-2)^3=(2x^2-x-1)^3.$$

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.10.4

Taisnstūris sastāv no $5 \times 41$ rūtiņām. Katra rūtiņa nokrāsota melna vai balta. Pierādīt: var atrast trīs rindas un trīs kolonnas tā, ka visas $9$ rūtiņas, kas atrodas to krustpunktos, nokrāsotas vienā un tai pašā krāsā.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.10.5

Vai $n$-stūra virsotnēs var ierakstīt naturālus skaitļus, kas nepārsniedz $n+1$, tā, lai katrā virsotnē būtu cits skaitlis un katrai malai aprēķinot tās galapunktos ierakstīto skaitļu starpības moduli, visi šie $n$ moduļi būtu dažādi? (Viens skaitlis netiek ierakstīts nevienā no virsotnēm.) Atbildēt uz šo jautājumu, ja

**(A)** $n=8$,

**(B)** $n=9$.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.11.1

Dots, ka $n$ - naturāls skaitlis un skaitļa $5^n$ ciparu summa ir $8$. Atrast $n$.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.11.2

Apskatām vienādojumu

$$x^2-y=\sqrt{x-y}-\frac{1}{2};$$

**(A)** atrast vienu tā atrisinājumu,

**(B)** pierādīt, ka vienādojumam ir tikai viens atrisinājums.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.11.3

Uz trijstūra $ABC$ malas $BC$ pagarinājuma aiz punkta $B$ atrodas punkts $D$, pie tam $BA=BD$. Malas $AC$ viduspunkts ir $M$. Leņķa $ABC$ bisektrise krusto taisni $DM$ punktā $K$.

Pierādīt, ka $\angle BAK=\angle ACB$.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.11.4

Vai visus naturālos skaitļus var sadalīt trijās daļās tā, lai katrā daļā būtu vismaz viens skaitlis un lai izpildītos īpašība:

ja skaitļi $x$ un $y$ pieder dažādām daļām, tad skaitlis $x+y+xy$ neatrodas vienā daļā ne ar $x$, ne ar $y$?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.11.5

Smaragda pilsētas armijā ir $n$ karavīri.

Cik dažādos veidos var sarīkot paaugstināšanu dienesta pakāpē un ordeņa piešķiršanu, ja jāievēro divi nosacījumi:

**(A)** katru, kas saņem ordeni, paaugstina arī dienesta pakāpē,

**(B)** ir karavīri, kurus dienesta pakāpē gan paaugstina, bet ordeni viņi nesaņem?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.12.1

Atrisināt pirmskaitļos vienādojumu

$$x^2+y^2=z^2.$$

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.12.2

Dots, ka $a$, $b$, $c$, $d$ - pozitīvi skaitļi. Pierādīt, ka

$$1<\frac{a}{d+a+b}+\frac{b}{a+b+c}+\frac{c}{b+c+d}+\frac{d}{c+d+a}<2.$$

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.12.3

Izliekta četrstūra $ABCD$ diagonāles krustojas punktā $S$, pie tam $AS=DS$ un $BS=CS$. Ar $O$ apzīmējam $\triangle SAB$ apvilktās riņķa līnijas centru. Pierādīt, ka $OS\perp CD$.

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.12.4

Trīs riņķa līnijas krustojas, kā parādīts $6$. zīm.

![](LV.AMO.1998.12.4.png){ width=150px }

$6$. zīm.

Sākumā katrā no $7$ galīgajiem apgabaliem, kuros tās sadala plakni, ierakstīts “$+1$”. Ar vienu gājienu atļauts skaitļus viena riņķa iekšienē vai nu reizināt visus ar “$-1$”, vai celt tos visus kvadrātā.

Vai, izpildot šādus gājienus, var panākt, lai

**(A)** visi ierakstītie skaitļi vienlaicīgi būtu “$-1$”?

**(B)** ar zvaigznīti apzīmētajā apgabalā būtu “$-1$”, bet visos citos “$+1$”?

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

TBD (atrisinājums nav pieejams)


# <lo-sample/> LV.AMO.1998.12.5

Katram naturālam skaitlim no $1$ līdz $2^n$ atrodam lielāko nepāra skaitli, ar kuru tas dalās.

Atrodiet šo lielāko nepāra dalītāju summu!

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

TBD (atrisinājums nav pieejams)
