# <lo-sample/> LV.AMO.1990.5.1

Vai vienādība $a(b+c)+b(c+d)+c(d+a)+d(a+b)=18(a+b+c+d)$ ir spēkā visām iespējamām burtu $a$, $b$, $c$, $d$ vērtībām? Atbildi pamatot.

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

Nē, ne visām. Piemēram, ja $a=b=c=0$, bet $d=1$, tad iegūstam pretrunīgu vienādību $0=8$.


# <lo-sample/> LV.AMO.1990.5.2

Kvadrāts sastāv no $6 \times 6$ rūtiņām. Pierādīt, ka tajā var novietot $12$ domino kauliņus (katrs kauliņš pārklāj tieši divas rūtiņas) tā, lai nevienu citu domino kauliņu kvadrātā novietot vairs nevarētu.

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

To var izdarīt, piemēram, tā, kā tas parādīts $17.1$ zīmējumā.

![](LV.AMO.1990.5.2A.png){ width=100px }


# <lo-sample/> LV.AMO.1990.5.3

Divciparu skaitli pareizināja vispirms ar tā pirmo ciparu, bet iegūto rezultātu pareizināja ar sākotnējā skaitļa otro ciparu. Ieguva trīsciparu skaitli, kuram visi cipari vienādi. Atrast sākotnējo divciparu skaitli.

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

Tā kā rezultātā iegūtais skaitlis dalās ar $37$ (jo dalās ar $111$), tad arī sākotnējais skaitlis dalās ar $37$. Pārbaude parāda, ka der tikai skaitlis $37$. Tiešām, $37 \times 3 \times 7=777$; $74 \times 7 \times 4=2072$.


# <lo-sample/> LV.AMO.1990.5.4

Pa vienai reizei uzrakstīta katrs veselais pozitīvais skaitlis no $1$ līdz $1990$ ieskaitot. Cik reizes uzrakstīts cipars $1$?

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

Cipars $1$ uzrakstīts $1580$ reizes.


# <lo-sample/> LV.AMO.1990.5.5

Doti trīs desmitciparu skaitļi $A$, $B$ un $C$. Andris vispirms saskaitīja $A$ un $B$, bet pēc tam rezultātam pieskaitīja $C$. Abās saskaitīšanās kopā radās $5$ pārnesumi no vienas šķiras nākamajā. Juris vispirms saskaitīja $B$ un $C$, bet pēc tam rezultātam pieskaitīja $A$. Vai var gadīties, ka abās viņa veiktajās saskaitīšanās kopā radās $4$ pārnesumi no vienas šķiras nākamajā?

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

Nē, nevar būt.


# <lo-sample/> LV.AMO.1990.6.1

Koordinātu plaknē atzīmēti $5$ punkti; neviens no tiem neatrodas ne uz vienas no koordinātu asīm. Pierādīt, ka no tiem punktiem var izvēlēties divus tā, lai gan to abscisu, gan ordinātu reizinājums būtu pozitīvs.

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

No $5$ punktiem vismaz divi atradīsies vienā no četriem koordinātu plaknes kvadrantiem. Šiem punktiem gan abscisu, gan ordinātu reizinājums ir pozitīvs.


# <lo-sample/> LV.AMO.1990.6.2

Atrast divus naturālus skaitļus, kuru lielākais kopīgais dalītājs ir $2$, bet mazākais kopīgais dalāmais ir $960$. (Pietiek atrast vienu šādu skaitļu pāri.)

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

Tādi, piemēram, ir skaitļi $2$ un $960$.


# <lo-sample/> LV.AMO.1990.6.3

Kvadrāts sastāv no $4 \times 4$ rūtiņām. Parādīt, kā visas $16$ rūtiņas var pārsvītrot ar $3$ taisnēm. (Uzskata, ka taisne pārsvītro rūtiņu, ja tā iet caur kādu rūtiņas iekšējo punktu.)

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

Ar vienu taisni var pārsvītrot rūtiņas, kas iezīmētas vienā krāsā (skat. 17.2. zīm.).

![](LV.AMO.1990.6.3A.png){ width=70px }


# <lo-sample/> LV.AMO.1990.6.4

Uz skaitļu ass atzīmēti ar sarkanu krāsu $10$ veseli punkti, bez tam atzīmēti vēl divi veseli punkti $A$ un $B$. Vai var būt, ka attālumu summa no sarkanajiem punktiem līdz $A$ ir $1990$, bet līdz $B$ - $991$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, šīm summām ir jāatšķiras par pāra skaitli.


# <lo-sample/> LV.AMO.1990.6.5

Parādīt, ka taisnstūri, kura izmēri ir $5 \times 9$ rūtiņas, var sagriezt $15$ šādos stūrīšos.

![](LV.AMO.1990.6.5.png){ width=40px }

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 17.3. zīm.

![](LV.AMO.1990.6.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1990.7.1

Dotas divas funkcijas $f(x)=ax+b$ un $g(x)=cx+d$. Zināms, ka katrai veselai $x$ vērtībai pastāv nevienādība $f(x)>g(x)$. Noskaidrot, vai $a-c$ ir pozitīvs, negatīvs skaitlis vai nulle.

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

No dotā seko, ka šo funkciju grafiki ir taisnes bez kopīgiem punktiem - tātad paralēlas taisnes. To virzienu koeficienti $a$ un $c$ ir vienādi; tātad $a-c=0$.


# <lo-sample/> LV.AMO.1990.7.2

Pierādīt, ka ne skaitlis $3599$, ne skaitlis $359999$ nav pirmskaitlis.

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

$3599=60^2-1=(60-1)(60+1)$; $359999=600^2-1=(600-1)(600+1)$. Tātad šie skaitļi nav pirmskaitļi.


# <lo-sample/> LV.AMO.1990.7.3

Vai eksistē $12$-stūris, kuru var pārklāt ar diviem trijstūriem? (Trijstūri nedrīkst iziet ārpus $12$-stūra robežām.) Vai eksistē tāds $13$-stūris?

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

Jā, eksistē (skat. $17.4.$ zīm.).

![](LV.AMO.1990.7.3A.png){ width=150px }

Tāds $13$-stūris neeksistē, jo ne vairāk kā divas daudzstūra malas var atrasties uz vienas no pārklājuma trijstūra malām; tātad daudzstūrim nevar būt vairāk par $12$ malām.


# <lo-sample/> LV.AMO.1990.7.4

Trijstūra iekšpusē atzīmēti $10$ punkti. Tie savienoti ar nogriežņiem savā starpā un ar trijstūru virsotnēm tā, ka novilktie nogriežņi nekrustojas un nevienu citu nogriezni bez krustošanās ar jau novilktajiem vairs nevar novilkt. (Zināms, ka nekādi $3$ no apskatāmajiem $13$ punktiem - $10$ atzīmētajiem un $3$ virsotnēm - neatrodas uz vienas taisnes.)

Cik trijstūros sadalījies sākotnējais trijstūris? Pierādīt, ka atbilde visiem zīmējumiem ir viena un tā pati.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue,QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Saskaitot visu izveidoto $k$ trijstūru leņķus, iegūstam vienādību

$$k\cdot 180^{\circ}=10\cdot 360^{\circ}+180^{\circ}.$$

No šejienes iegūstam, ka trijstūru skaits ir $21$.


# <lo-sample/> LV.AMO.1990.7.5

Ievai ir $100$ konfekšu kastes: vienā ir viena konfekte, vienā - divas, vienā - trīs,..., vienā - $100$ konfektes. Katru dienu Ieva izvēlas vairākas kastes un no visām izraudzītajām kastēm apēd vienādu daudzumu konfekšu. Kāds ir mazākais dienu skaits, kuru laikā Ieva var apēst visas konfektes?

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

Ar $a_i$ apzīmēsim cik dažādas vērtības pieņem konfekšu skaits kastītēs pēc $i$-tās dienas. Sākumā $a_0=100$. Izpildās nevienādība $a_{i+1}\geq\left[\frac{a_i}{2}\right]$ (pamatojiet to!). Tātad $a_1\geq 50$, $a_2\geq 25$, $a_3\geq 12$, $a_4\geq 6$, $a_5\geq 3$, $a_6\geq 1$. Redzam, ka nepieciešamas vismaz $7$ dienas, lai apēstu visas konfektes.

Septiņās dienās to izdarīt var: apēdot pirmajā dienā $50$ konfektes no visām kastītēm, kurās to ir vismaz $50$; otrajā $25$ no visām kastītēm, kurās to ir vismaz $25$; trešajā - $13$; ceturtajā - $6$; piektajā - $3$; sestajā - $2$; septītajā - vienu.


# <lo-sample/> LV.AMO.1990.8.1

Pierādīt, ka

**(A)** $\frac{1}{\sqrt{1}+\sqrt{2}}+\frac{1}{\sqrt{2}+\sqrt{3}}+\frac{1}{\sqrt{3}+\sqrt{4}}=1$;

**(B)** $\frac{1}{\sqrt{4}+\sqrt{5}}+\frac{1}{\sqrt{5}+\sqrt{6}}+\frac{1}{\sqrt{6}+\sqrt{7}}+\frac{1}{\sqrt{7}+\sqrt{8}}+\frac{1}{\sqrt{8}+\sqrt{9}}=1$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādāmās vienādības seko no vienādības $\frac{1}{\sqrt{n}+\sqrt{n+1}}=\sqrt{n+1}-\sqrt{n}$.


# <lo-sample/> LV.AMO.1990.8.2

Vienādsānu trapeces $ABCD$ pamati $BC$ un $AD$ katrs sadalīti $4$ vienādās daļās. Pierādīt, ka $MNKL$ arī ir vienādsānu trapece ($37.$ zīm.).

![](LV.AMO.1990.8.2.png){ width=200px }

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

Apgalvojums seko no tā, ka trapece $MNKL$ ir simetriska attiecībā pret trapeces $ABCD$ pamatu vidusperpendikulu.


# <lo-sample/> LV.AMO.1990.8.3

Atrisināt vienādojumu $x^4+2x^3+4x^2+3x-4=0$.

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

Vienādojumu pārveidojam formā $x(x+1)(x^2+x+3)=0$; $x_1=0$, $x_2=-1$.


# <lo-sample/> LV.AMO.1990.8.4

Desmit komandas katra ar katru spēlē vienu reizi (neizšķirtu nav). Pēc turnīra noslēguma izrādījās, ka visām komandām ir dažāds uzvaru skaits. Komandai $A$ bija sešas, bet komandai $B$ - piecas uzvaras. Kas uzvarēja spēlē starp $A$ un $B$?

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

Tā kā ir $10$ komandas un iespējamo uzvaru skaits var pieņemt $10$ vērtības no $0$ līdz $9$, tad visas šīs vērtības realizējas. Tas nozīmē, ka ir komanda $A_1$, kas uzvarējusi visās $9$ spēlēs. Komanda $A_2$, kurai ir $8$ uzvaras, ir zaudējusi komandai $A_1$, tātad uzvarējusi visas pārējās; Komanda $A_3$, kurai ir $7$ uzvaras, ir zaudējusi komandām $A_1$ un $A_2$, tātad uzvarējusi visas pārējās; utt. Rezultātā iegūstam, ka katra komanda ir uzvarējusi visas tās komandas, kurām ir mazāk uzvaru. Tātad spēlē starp $A$ un $B$ uzvarēja komanda $A$.


# <lo-sample/> LV.AMO.1990.8.5

Skaitļi $x_1$; $x_2$; $x_3$;... ; $x_{10}$ visi ir dažādi, un to vērtības ir naturāli skaitļi no $1$ līdz $10$. Kāda ir izteiksmes $|\ldots ||x_1-x_2|-x_3|-x_4|-\ldots-x_{10}|$ mazākā vērtība?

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

Tā kā skaitļu $|x-y|$ un $x+y$ paritātes ir vienādas, tad dotās izteiksmes paritāte sakrīt ar skaitļa $1+2+\ldots+10=55$ paritāti. Tātad izteiksmes vērtība ir nepāra skaitlis, un tā ir ne mazāka kā $1$. Parādiet, kā jāizvēlas mainīgo $x_k$ vērtības, lai izteiksmes vērtība būtu vienāda ar $1$.


# <lo-sample/> LV.AMO.1990.9.1

Atrisināt vienādojumu sistēmu

$$\begin{cases} x^2+y^2=3,\\ x^4+y^4=5. \end{cases}$$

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

Ievedam jaunus mainīgos $u=x^2$, $v=y^2$.

Atbilde: $\{(\pm 1,\pm \sqrt{2}),(\pm \sqrt{2},1)\}$.


# <lo-sample/> LV.AMO.1990.9.2

Andris sareizināja $10$ pēc kārtas ņemtus naturālus skaitļus. Vai var būt, ka rezultātā ieguva skaitli, kas sastāv no trim devītniekiem, pieciem astotniekiem, sešiem četriniekiem, astoņiem vieniniekiem un vienas nulles?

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

Nē, nevar. Divi no sareizinātajiem skaitļiem dalās ar $5$, bet pieci - ar $2$. Tātad reizinājums dalās ar $100$ un nevar saturēt savā pierakstā tikai vienu nulli.


# <lo-sample/> LV.AMO.1990.9.3

Kādām naturālām $a$ vērtībām vienādojuma $x^2-ax+9a=0$ saknes ir naturāli skaitļi?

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

Apzīmēsim saknes ar $x_1$ un $x_2$. No Vjeta teorēmas $x_1+x_2=a$ un $x_1 \cdot x_2=9a$; tātad $x_1x_2=9(x_1+x_2)$, no kurienes iegūstam

$$(x_1-9)(x_2-9)=81.$$

Atrisinot šo vienādojumu un veicot pārbaudi, atrodam, ka der $a$ vērtības $36$, $48$, $100$.


# <lo-sample/> LV.AMO.1990.9.4

Dots $8$ pēc ārējā izskata vienādas monētas. No tām $4$ ir īstas (visas ar vienādu svaru) un $4$ viltotas (arī visas ar vienādu svaru); īstās monētas ir smagākas par viltotajām. Kā ar $6$ svēršanām uz sviras svariem bez atsvariem atrast visas īstās monētas?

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

Izdarām sekojošas svēršanas: $A$ ar $B$, $A$ ar $C$, $A$ ar $D$, $A$ ar $E$, $A$ ar $F$, $A$ ar $G$. Rezultātā mēs noskaidrojam, kuras no šīm $7$ monētām ir īstas (paskaidrojiet kā!). Tā kā mums zināms īsto monētu skaits, tad par atlikušo monētu $H$ mēs arī varam pateikt kāda tā ir.


# <lo-sample/> LV.AMO.1990.9.5

Doti četri punkti. Konstruēti divi dažādi kvadrāti, katram no tiem uz katras malas (ne virsotnēs) atrodas viens no dotajiem punktiem. Konstruēts vēl viens taisnstūris, kuram uz katras malas (ne virsotnēs) atrodas viens no dotajiem punktiem. Pierādīt, ka šis taisnstūris ir kvadrāts.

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

Pierādījumā izmantojam pagriezienu par $90^{\circ}$.


# <lo-sample/> LV.AMO.1990.10.1

Atrisināt vienādojumu sistēmu $\cos x=\cos 2x=\cos 3x=\ldots=\cos nx=0$.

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

Ja $n=1$, tad $x=\frac{\pi}{2}+\pi k,\ k\in Z$. Ja $n>1$, tad vienlaicīgi izpildās vienādības $\cos x=0$ un $\cos 2x=2\cos^2 x-1=0$, kas nav iespējams.


# <lo-sample/> LV.AMO.1990.10.2

Doti $27$ kubiņi, kuru izmēri ir $1 \times 1 \times 1$, deviņi no tiem ir balti, deviņi - sarkani, deviņi zaļi. Vai no tiem var izveidot kubu ar izmēriem $3 \times 3 \times 3$ tā, lai katrā no $27$ triju kubiņu stabiņiem, kas paralēli kādai no kuba šķautnēm, būtu tieši divu dažādu krāsu kubiņi?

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

To var izdarīt.


# <lo-sample/> LV.AMO.1990.10.3

Pieci taisni stienīši savienoti ar galiem tā, kā parādīts 38. zīm. Vai tas iespējams? Atbildi pamatot.

![](LV.AMO.1990.10.3.png){ width=200px }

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

Novilksim plakni $p$ caur punktiem $A,C$ un $D$. Aplūkojot nogriezni $BE$, redzam, ka $B$ atrodas virs $p$, bet $E$ - zem $p$. Aplūkojot nogriezni $CE$ secinām, ka $E$ atrodas virs $p$, bet tā ir pretruna.


# <lo-sample/> LV.AMO.1990.10.4

Vai Andris var nosaukt $5$ veselus skaitļus, kas neviens nav $0$, tā, lai patvaļīgā kārtībā ierakstot tos zvaigznīšu vietā vienādībā

$$\ast x^4+\ast x^3+\ast x^2+\ast x+\ast=0,$$

iegūtajam vienādojumam būtu vismaz viena vesela sakne?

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

Andris to var izdarīt, nosaucot $5$ veselus skaitļus, kas summā dod $0$. Tad, neatkarīgi no tā, kā kādā veidā tie tiks ievietoti zvaigznīšu vietā, vienādojumam būs sakne $1$.


# <lo-sample/> LV.AMO.1990.10.5

Koordinātu plaknē $Oxy$ uzzīmēti $100$ kvadrāttrinomu grafiki $y=a_nx^2+b_nx+c_n$ ($n=1;\ 2;\ 3;\ldots;\ 100$). Kāds ir lielākais daļu skaits, kurā šie grafiki var sadalīt plakni?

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

Atrisinot vienādojumu sistēmu, secinām, ka diviem grafikiem ir ne vairāk kā $2$ krustpunkti. Ar indukciju pierāda, ka tādā gadījumā $n$ grafiki sadala plakni ne vairāk kā $2+(3+5+7+\ldots+(2n-1))=n^2+1$ apgabalos.

Šāds apgabalu skaits tiek sasniegts, ja katrs grafiks krusto katru citu $2$ punktos un nekādi trīs grafiki nekrustojas vienā punktā. Tātad $100$ šādi grafiki var sadalīt plakni $10001$ apgabalos.


# <lo-sample/> LV.AMO.1990.11.1

Vai eksistē tāds polinoms $P(x)$, kas nav konstante un kas katram $x$ apmierina nevienādību $P(x)>100 \cdot P'(x)$?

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

Jā, tāds, piemēram, ir polinoms $P(x)=x^2+10001$. Mums jāpārbauda nevienādība $x^2+10001>100 \cdot 2x$, kas seko no tā, ka atbilstošā kvadrāttrinoma $x^2-200x+10001$ diskriminants ir mazāks par $0$.


# <lo-sample/> LV.AMO.1990.11.2

Apskatīsim $12$ kuba šķautnes un tā skaldņu $12$ diagonāles. Cik no šiem $24$ nogriežņiem var izveidot savstarpēji perpendikulāru nogriežņu pārus?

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

Katra šķautne perpendikulāra $8$ citām šķautnēm; tātad pavisam ir $\frac{8 \cdot 12}{2}=48$ savstarpēji perpendikulāru šķautņu pāri. Katra skaldnes diagonāle perpendikulāra $2$ citām skaldņu diagonālēm; tātad pavisam ir $12$ šādi pāri. Katra šķautne ir perpendikulāra $4$ diagonālēm; tātad pavisam ir $12 \cdot 4=48$ šādi pāri.

Tātad meklējamo pāru kopskaits ir $48+48+12=108$.


# <lo-sample/> LV.AMO.1990.11.3

Doti $4$ atsvari; katrs no tiem sver vai nu $9$ g, vai $10$ g. Mūsu rīcībā ir svari ar graduētu skalu. Kā ar trim svēršanām noteikt katra atsvara svaru?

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

Apzīmēsim atsvarus (un to svarus) ar $a$, $b$, $c$, $d$. Pirmajā svēršanā nosveram kopā $a$ un $b$. Ja $a+b=18$ vai $a+b=20$, tad par atsvariem $a$ un $b$ viss noskaidrots, un ar atlikušajām divām svēršanām nosveram atsevišķi $c$ un $d$.

Atliek aplūkot gadījumu, kad $a+b=19$. Tad nosveram kopā $b$ un $c$. Ja svars ir $18$ vai $20$, tad par atsvariem $a$, $b$, $c$ viss noskaidrots. Ar pēdējo svēršanu noskaidrojam atsvara $d$ svaru.

Atliek aplūkot gadījumu, kad $a+b=19$ un $b+c=19$. Tad nosveram kopā $a$, $c$ un $d$. Tā kā $a=c$, tad mēs faktiski esam nosvēruši $2a+d$. Atsvara $d$ svaru mēs tagad nosakām, zinot skaitļa $2a+d$ paritāti. Tālāk nosakām $a$ no pēdējā rezultāta; $c$ - no vienādības $c=a$; $b$ - no vienādības $a+b=19$.


# <lo-sample/> LV.AMO.1990.11.4

Atrast lielāko iespējamo laukumu četrstūrim, kura triju malu garumi ir $1$ m, bet viens leņķis ir taisns.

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

Tāda četrstūra lielākais iespējamais laukums ir $\frac{\sqrt{2}+1}{2}$.


# <lo-sample/> LV.AMO.1990.11.5

Rindā stāv $15$ ziloņi; katrs no tiem sver veselu skaitu kilogramu. Ja katra ziloņa svaram (izņemot pašu labējo) pieskaitām divkāršotu tā ziloņa svaru, kas stāv no viņa pa labi, iegūstam $15$ tonnas. Atrast, cik sver katrs no $15$ ziloņiem.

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

Katra ziloņa svars ir $5$ tonnas.


# <lo-sample/> LV.AMO.1990.12.1

Ar kādu ciparu beidzas skaitļi

**(A)** $2^{1990}$;

**(B)** $2^{3^{1990}}$?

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

Virkne $2^n$ $(\operatorname{mod} 10)$ ir periodiska ar periodu $(2,\ 4,\ 8,\ 6)$.

**(A)** Tātad skaitļa $2^{1990}$ pēdējais cipars ir $4$.

**(B)** Tā kā $3^{1990}$, dalot ar $4$, dod atlikumā $1$, tad $2^{3^{1990}}$ pēdējais cipars ir $2$.


# <lo-sample/> LV.AMO.1990.12.2

Doti $4$ skaitļi, neviens no tiem nav $0$. Ir zināms, ka tie ir $\sin x$, $\cos x$, $\operatorname{tg} x$ un $\operatorname{ctg} x$ vērtības kādam $x$, kur $0<x<2\pi$. Nav dots, kurš skaitlis ir kura vērtība. Vai var gadīties, ka $x$ vērtība nav viennozīmīgi nosakāma?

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

Jā, var gadīties. Pieņemsim, ka doti skaitļi $\frac{1}{2},\frac{\sqrt{3}}{2},\sqrt{3},\frac{1}{\sqrt{3}}$. Tie var atbilst gan vērtībai $x=\pi/6$, gan vērtībai $x=\pi/3$.


# <lo-sample/> LV.AMO.1990.12.3

Četras riņķa līnijas pa pāriem pieskaras tā, kā parādīts $39.$ zīm. Konstruēts izliekts četrstūris; katra tā mala pieskaras divām riņķa līnijām. Zināms, ka šajā četrstūrī var ievilkt riņķa līniju. Pierādīt, ka diviem no sākotnēji dotajiem četriem riņķiem rādiusi ir vienādi.

![](LV.AMO.1990.12.3.png){ width=100px }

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

Pierādījumā tiek izmantota formula, ka divu savstarpēji pieskarošu riņķa līniju ar rādiusiem $R$ un $r$ kopīgās pieskares garums ir $2\sqrt{Rr}$. Vispirms pierādiet šo apgalvojumu.


# <lo-sample/> LV.AMO.1990.12.4

Vai eksistē izliekts daudzskaldnis, kuram eksistē trijstūrveida šķēlums, kas neiet ne caur vienu virsotni, un turklāt no katras daudzskaldņa virsotnes iziet tieši $5$ šķautnes?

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

Jā, eksistē. Ņemot par pamatu regulāru trijstūra prizmu, uz katra tās pamata izveidojam grafu tā, lai no katras virsotnes izietu tieši $5$ šķautnes.


# <lo-sample/> LV.AMO.1990.12.5

Saimniece izcepa torti. Tā jāsagriež gabalos jau pirms viesu atnākšanas. Zināms, ka viesos atnāks vai nu $p$, vai $q$ ciemiņi ($p$ un $q$ - savstarpēji pirmskaitļi). Kādā mazākajā skaitā gabalu jāsagriež torte, lai neatkarīgi no tā, cik ciemiņu atnāks, torti visiem varētu sadalīt vienādā daudzumā? (Gabaliem nav noteikti jābūt vienādiem.)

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

Torte jāsagriež $p+q-1$ gabalos. To var izdarīt, sagriežot torti $p$ vienādos gabalos, un, sākot no tās pašas vietas, $q$ vienādos gabalos.
