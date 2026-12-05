# <lo-sample/> LV.AMO.1988.4.1

Vai visu veselo pozitīvo skaitļu summa no $1$ līdz $1988$ ieskaitot ir pāra vai nepāra skaitlis? Atbildi pamatot!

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

Tā kā intervālā no $1$ līdz $1988$ ir pāra skaits ($994$) nepāra skaitļu, tad visa summa ir pāra skaitlis.


# <lo-sample/> LV.AMO.1988.4.2

Uzrakstīt decimāldaļskaitli, kura ciparu summa ir tieši $20$ un kas atšķiras no $0,5$ mazāk nekā par $0,00000000008$.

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

Tāds, piemēram, ir skaitlis $0,5000000000555$.


# <lo-sample/> LV.AMO.1988.4.3

Vai ar diviem cipariem "$1$" un četriem cipariem "$0$" var uzrakstīt skaitli, kuram ir tieši divi dažādi dalītāji? Atbildi pamatot!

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

Nē, nevar. Ja skaitlim ir tieši divi dalītāji, tad tas ir pirmskaitlis. Tā kā pirmskaitļa pēdējais cipars nav $0$ (citādi tas dalītos ar $2$), tad atliek vienīgi skaitlis $100001$. Taču arī šis skaitlis nav pirmskaitlis, jo tas dalās ar $11$.


# <lo-sample/> LV.AMO.1988.4.4

Dots, ka $a+b=10$, $c+d=10$, $e+f=10$. Aprēķināt izteiksmes $ac+de+bd+ce+bc+df+ae+cf+be+ad+bf+af$ vērtību.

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

Dotā izteiksme ir vienāda ar

$$(a+b)(c+d)+(a+b)(e+f)+(c+d)(e+f)=10\cdot 10+10\cdot 10+10\cdot 10=300.$$


# <lo-sample/> LV.AMO.1988.4.5

Katra kuba skaldne sadalīta četros vienādos kvadrātos. Vai šos kvadrātus var nokāsot ar

**(A)** divām;

**(B)** trim krāsām tā, lai vienādā krāsā nokrāsotiem kvadrātiem nebūtu kopējas malas? Atbildi pamatot!

Piezīme: katru kvadrātu krāso vienā krāsā.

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

**(A)** Nevar, jo trim kvadrātiņiem, kas atrodas pie vienas virsotnes ir jābūt nokrāsotiem dažādās krāsās.

**(B)** Var; uzzīmējiet kā !


# <lo-sample/> LV.AMO.1988.5.1

Sakārtot pēc lieluma skaitļus $\frac{16}{17};\ \frac{442}{439};\ \frac{11}{12};\ \frac{391}{389};\ \frac{21}{23}$.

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

$\frac{21}{23} \leq \frac{11}{12} \leq \frac{16}{17} \leq \frac{391}{389} \leq \frac{442}{439}$.


# <lo-sample/> LV.AMO.1988.5.2

Atrast naturālu skaitli, kuram ir tieši

**(A)** divi;

**(B)** seši;

**(C)** simts dažādi dalītāji.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $2$;

**(B)** $2^5$;

**(C)** $2^{99}$.


# <lo-sample/> LV.AMO.1988.5.3

Plaknē novilkts stars ar sākumpunktu $O$. Andris sāk pakāpeniski zīmēt citus starus ar sākumpunktu $O$; katrs nākamais stars tiek iegūts no iepriekšējā, pagriežot to par $210^{\circ}$ pulksteņa rādītāju kustības virzienā. Cik dažādus starus Andrim izdosies uzzīmēt?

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

Skaitot leņķus pretēji pulksteņa rādītāja virzienam, tiks uzzīmēti stari šādos virzienos: $0^{\circ}$, $150^{\circ}$, $300^{\circ}$, $90^{\circ}$, $240^{\circ}$, $30^{\circ}$, $180^{\circ}$, $330^{\circ}$, $120^{\circ}$, $270^{\circ}$, $60^{\circ}$, $210^{\circ}$. Tālāk tie sāks atkārtoties. Kopā iznāk $12$ stari.


# <lo-sample/> LV.AMO.1988.5.4

Pa apli stāv $1001$ cilvēks. Katrs nosauc naturālu skaitli. Pēc tam katrs saskaita tos abus skaitļus, ko nosaukuši viņa kaimiņi. Pierādīt, ka vismaz viens rezultāts atšķirsies no $999$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja visas summas būtu vienādas ar $999$, tad jebkuru divu cilvēku, starp kuriem atrodas viens cilvēks, nosauktie skaitļi būtu ar dažādu paritāti. Uzskatīsim, ka pirmais cilvēks nosauca pāra skaitli (apzīmēsim $1$ - p). Tad iegūstam $3$ - n, $5$ - p, $\ldots$, $999$ - n, $1001$ - p, $2$ - n, $4$ - p, $\ldots$, $1000$ - p, $1$ - n. Iegūtā pretruna pierāda apgalvojumu.


# <lo-sample/> LV.AMO.1988.5.5

Andris iedomājies vienu no skaitļiem $1;\ 2;\ 3$. Juris drīkst viņam uzdot jautājumus, uz kuriem iespējamas atbildes “jā”, “nē”, “nezinu”. Kāds ir mazākais jautājumu skaits, ar kuru Juris var uzminēt Andra iedomāto skaitli?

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

Juris noskaidro iedomāto skaitli ar vienu šādu jautājumu:

“ Andri, es iedomājos vienu no skaitļiem $1$ vai $2$. Vai tavs iedomātais skaitlis ir lielāks par manu iedomāto ?”

Atbilde “nē” nozīmē, ka Andris iedomājies skaitli $1$; atbilde “jā”, ka Andris iedomājies skaitli $3$; atbilde “nezinu”, ka Andris iedomājies skaitli $2$.


# <lo-sample/> LV.AMO.1988.6.1

Koordinātu plaknē atzīmēti visi tie punkti $(x, y)$, kuru koordinātas apmierina sakarību $x^2+y^2=25$. Vai radusies līnija ir kādas funkcijas grafiks?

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

Nē, nav, jo vienai $x$ vērtībai atbilst vairākas $y$ vērtības.


# <lo-sample/> LV.AMO.1988.6.2

Sadalīt izteiksmi $a^9+b^9$ trijos reizinātājos ar veseliem koeficientiem.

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

$a^9+b^9=(a+b)(a^2-ab+b^2)(a^6-a^3b^3+b^6)$.


# <lo-sample/> LV.AMO.1988.6.3

Viena trijstūra divas malas un augstums no to kopējās virsotnes attiecīgi vienādi ar otra trijstūra divām malām un augstumu no to kopējās virsotnes. Vai šie trijstūri noteikti ir vienādi?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ne noteikti; vienam no trijstūriem augstuma pamats var atrasties uz malas, bet otram uz malas pagarinājuma (skat. 15.1. zīm.).

![](LV.AMO.1988.6.3A.png){ width=150px }


# <lo-sample/> LV.AMO.1988.6.4

Klasē katra meitene draudzējas ar $10$ zēniem un katrs zēns - ar $10$ meitenēm. Pierādiet, ka klasē ir vienāds skaits zēnu un meiteņu!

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

Ja klasē ir $z$ zēnu un $m$ meiteņu, tad saskaitot draudzīgo pāru skaitu, iegūsim, ka tas ir vienāds ar $10z$ un arī ar $10m$. (Pirmajā gadījumā mēs skaitām draudzīgos pārus, uzskaitot zēnus, otrajā - uzskaitot meitenes). No vienādības $10z=10m$ seko, ka $z=m$.


# <lo-sample/> LV.AMO.1988.6.5

Izliekta sešstūra virsotnes nokrāsotas sarkanas. Kāds ir mazākais zilo punktu skaits, ko var atzīmēt sešstūra iekšpusē tā, lai katrā trijstūrī ar trim sarkanām virsotnēm iekšpusē atrastos vismaz viens zils punkts?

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

Pietiek atzīmēt $6$ punktus katras malas viduspunkta tuvumā.


# <lo-sample/> LV.AMO.1988.7.1

Dots, ka $a>b$ un $x>y$. Pierādīt, ka $ax+by>ay+bx$.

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

Tas seko no nevienādības
$$(ax+by)-(ay+bx)=(a-b)(x-y)>0.$$


# <lo-sample/> LV.AMO.1988.7.2

Rūtiņas malas garums ir $1$. Rūtiņu lapā novilktas divas paralēlas taisnes. Starp tām neatrodas nevienas rūtiņas virsotne. Kāds ir lielākais iespējamais attālums starp abām šīm taisnēm?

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

Ņemot divas rūtiņu lapas blakuslīnijas, mēs iegūstam paralēlas taisnes, attālums starp kurām ir $1$, un neviena rūtiņu virsotne starp tām neatrodas. Šo attālumu palielināt nevar. Tiešām, ja joslas platums būtu lielāks par $1$, tad aplūkosim kādu no rūtiņu lapas līnijām, kas krusto šo joslu. Nogriežņa garums, kas atradīsies joslā būs lielāks par $1$, un uz šī nogriežņa atradīsies kāda rūtiņu virsotne; šī virsotne piederēs joslai.


# <lo-sample/> LV.AMO.1988.7.3

Dots, ka $a$ un $b$ - naturāli skaitļi un $\frac{a}{b}$ - bezgalīga periodiska decimāldaļa.

Pierādīt, ka tās periods nesatur vairāk kā $b-1$ ciparus.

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

Dalot ar $b$, mēs katru reizi iegūstam atlikumu mazāku par $b$. Šis atlikums nav $0$, jo tad mēs neiegūtu periodisku decimāldaļu, jo dalīšanas process beigtos. Tātad iespējamo atlikumu skaits ir $b-1$, un, tiklīdz atlikumi ir vienādi, sākas atkārtošanās. Tas nozīmē, ka atkārtošanās sāksies ne vēlāk kā pēc $b-1$ soļa, t.i., periods satur ne vairāk kā $b-1$ ciparu.


# <lo-sample/> LV.AMO.1988.7.4

Vai eksistē tāds trijstūris, kuram visas malas ir dažādas un kuru var sagriezt divos vienādos trijstūros?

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

Nē, neeksistē. Pieņemsim, ka trijstūris $ABC$ sagriezts divos vienādos trijstūros ar nogriezni $BM$ (skat. $15.2.$ zīm.).

![](LV.AMO.1988.7.4A.png){ width=150px }

Tad leņķis $\angle AMB$ ir vienāds ar vienu no leņķiem $\angle MBC$, $\angle MCB$ vai $\angle BMC$. Tā kā $\angle AMB \neq \angle MBC$ (no vienādības sekotu, ka $AC \parallel BC$), un $\angle AMB \neq \angle MCB$ (no vienādības sekotu, ka $BM \parallel BC$), tad $\angle AMB=\angle BMC$. Tas nozīmē, ka $BM$ ir trijstūra $ABC$ augstums; tas sadala trijstūri divos vienādos taisnleņķa trijstūros; to hipotenūzas $AB$ un $BC$ ir vienādas, bet tas ir pretrunā ar pieņēmumu, ka sākotnējam trijstūrim visas malas ir dažādas.


# <lo-sample/> LV.AMO.1988.7.5

Kvadrāts sastāv no $7 \times 7$ rūtiņām. Katrā rūtiņā dzīvo pa vabolei. Pēc signāla visas vaboles vienlaikus pārrāpo uz citām rūtiņām - katra uz tādu jaunu rūtiņu, kurai ar iepriekšējo mājvietu ir kopējs stūris (bet ne kopēja mala). Var gadīties tā, ka vairākas vaboles aizrāpo uz vienu un to pašu rūtiņu.

Kāds ir mazākais iespējamais rūtiņu skaits, kas pēc pārvietošanās paliek tukšas?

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

Atzīmētajās $16$ melnajās rūtiņās vabole var ierāpot tikai no $9$ pelēkajām rūtiņām (skat. $15.3.$ zīm.).

![](LV.AMO.1988.7.5A.png){ width=100px }

Tātad vismaz $7$ no melnajām rūtiņām paliks tukšas. Atliek parādīt, ka vaboles var pārvietoties tā, ka tukšas paliks tieši $7$ rūtiņas. Sadalīsim visas baltās rūtiņas pa pāriem un $9$ melnās pa pāriem ar $9$ pelēkajām rūtiņām (vienā pārī rūtiņas ar kopīgu stūri). Vaboles no viena pāra samainīsies vietām; atlikušās $7$ var iet kur tām patīk. Redzam, ka brīvas paliks tikai $7$ rūtiņas.


# <lo-sample/> LV.AMO.1988.8.1

Dots, ka skaitļi $a_1$, $a_2$, $a_3$, $\ldots$, $a_n$ veido aritmētisku progresiju. Pierādīt, ka skaitļi $2^{a_1};\ 2^{a_2};\ \cdots;\ 2^{a_n}$ veido ģeometrisku progresiju.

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

Ja aritmētiskās progresijas diference ir $d$, tad skaitļi $2^{a_1}, 2^{a_2}, \ldots, 2^{a_n}$ veido ģeometrisko progresiju ar kvocientu $2^d$, jo

$$\frac{2^{a_{k+1}}}{2^{a_k}}=2^{a_{k+1}-a_k}=2^d.$$


# <lo-sample/> LV.AMO.1988.8.2

Dots, ka $x>1$, $x$ - naturāls skaitlis. Pierādīt, ka skaitlim $x^{12}-1$ ir vismaz $10$ dažādi dalītāji.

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

Skaitlim $y=x^{12}-1$ ir dalītāji $x-1,\ x^2-1,\ x^3-1,\ x^4-1,\ x^6-1$. Pārējos piecus dalītājus iegūst izdalot $y$ ar katru no norādītajiem dalītājiem. Pamatojiet, ka visi norādītie dalītāji ir dažādi!


# <lo-sample/> LV.AMO.1988.8.3

Dots izliekts četrstūris $ABCD$. Uz tā malām $AB$, $BC$, $CD$ un $DA$ atzīmēti attiecīgi punkti $M$, $N$, $K$ un $L$ tā, ka $MN \parallel AC$, $NK \parallel BD$, $KL \parallel AC$. Pierādīt, ka $ML \parallel BD$.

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

No Talesa teorēmas seko, ka $\frac{MB}{MA}=\frac{NB}{NC}=\frac{KD}{KC}=\frac{LD}{LA}$. No vienādības $\frac{MB}{MA}=\frac{LD}{LA}$ un Talesa teorēmas seko, ka $ML \parallel BD$.


# <lo-sample/> LV.AMO.1988.8.4

Dots, ka $a^5-a^3+a=2$. Pierādīt, ka $a^6>3$.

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

Doto vienādību varam pārrakstīt formā $a(a^4-a^2+1)=2$. Tā kā $a^4-a^2+1>0$ visiem $a$, tad arī $a>0$. Vienādību var pārveidot formā $a\cdot \frac{a^6+1}{a^2+1}=2$. No šejienes $a^6=2\cdot \left(a+\frac{1}{a}\right)-1>2\cdot 2-1=3$.


# <lo-sample/> LV.AMO.1988.8.5

Kādā valstī dažas pilsētas savienotas ar aviolīnijām. Pa katru aviolīniju var lidot abos virzienos; nevienai aviolīnijai nav citu nosēšanās vietu kā vienīgi galapunktos. Zināms, ka no galvaspilsētas iziet tieši $31$ aviolīnija, no Tullas - tieši viena aviolīnija, no visām citām pilsētām - tieši pa $16$ aviolīnijām.

Pierādīt, ka no galvaspilsētas var aizlidot uz Tullu (varbūt ar pārsēšanos).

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

Aplūkosim visas pilsētas, uz kurām var aizlidot no galvaspilsētas (arī ar pārsēšanos). Pieņemsim pretējo, ka šajā grupā nav Tullas. No galvaspilsētas iziet $31$ aviolīnija, no pārējām $k$ šīs grupas pilsētām - $16$ aviolīnijas. Pavisam kopā šajā grupā ir $\frac{1}{2}(31+16k)=8k+15\frac{1}{2}$ aviolīnijas (dalām ar $2$, jo katru aviolīniju ieskaita divas reizes). Iegūta pretruna, jo aviolīniju skaitam jābūt veselam skaitlim. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1988.9.1

Dots, ka $\sin x=\sin 2x$. Vai no tā var secināt, ka $\sin x=\sin 3x$?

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

Nē. Ņemot $x=60^{\circ}$, pirmā vienādība izpildās, bet otrā nē.


# <lo-sample/> LV.AMO.1988.9.2

Izliektā sešstūrī $ABCDEF$ no sešu trijstūru $ABC$, $BCD$, $CDE$, $DEF$, $EFA$, $FAB$ laukumiem četri ir vienādi. Pierādīt, ka viena no šī sešstūra malām ir paralēla kādai no tā diagonālēm.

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

No $4$ trijstūriem, kuru laukumi ir vienādi, atradīsies divi ar kopīgu malu. Uzskatīsim, ka tie ir trijstūri $ABC$ un $BCD$. Šiem trijstūriem ir vienādi laukumi un kopīga mala $BC$; tātad arī atbilstošie augstumi ir vienādi. Tas nozīmē, ka punkti $A$ un $D$ atrodas vienādā attālumā no taisnes $BC$; tātad sešstūra mala $BC$ ir paralēla diagonālei $AD$.


# <lo-sample/> LV.AMO.1988.9.3

Pierādīt, ka katrā bezgalīgā decimāldaļā var tā pārkārtot ciparus, lai iegūtu bezgalīgu periodisku decimāldaļu.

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

Ciparus, kuri sastopami bezgalīgajā decimāldaļā $A$ tikai galīgu skaitu reižu uzrakstīsim jaunās decimāldaļas $B$ sākumā. Pārējie cipari $a$, $b$, $\ldots$, $c$ sastopami decimāldaļā $A$ bezgalīgu skaitu reižu. Turpināsim decimāldaļu $B$, atkārtoti rakstot ciparus $ab\ldots cab\ldots cab\ldots c\ldots$. Redzam, ka decimāldaļa $B$ ir periodiska (periods $ab\ldots c$) un iegūta no $A$ pārkārtojot ciparus.


# <lo-sample/> LV.AMO.1988.9.4

Rūtiņu lapā uzzīmēta riņķa līnija ar rādiusu $R$ un ar centru kādas rūtiņas virsotnē. Uz šīs riņķa līnijas atrodas tieši $1988$ rūtiņu virsotnes; rūtiņas malas garums ir $1$. Pierādīt, ka vai nu $R$, vai $R\sqrt{2}$ ir naturāls skaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ievedīsim rūtiņu lapā koordinātu sistēmu ar sākumpunktu dotā riņķa centrā un asīm paralēlām rūtiņu līnijām. Pieņemsim, ka kāda rūtiņu virsotne $P(x,y)$ pieder dotajai riņķa līnijai. Tad, šai riņķa līnijai pieder $8$ rūtiņu virsotnes ar koordinātēm $(\pm x,\pm y)$, $(\pm y,\pm x)$ (virsotne $P$ ieskaitīta). Pieņemsim, ka visos gadījumos katrā šajā $8$ punktu grupā visi punkti ir dažādi. Tad visas rūtiņu virsotnes uz dotās riņķa līnijas apvienojas grupās pa $8$ punktiem, bet tas nozīmē, ka šo virsotņu skaits dalās ar $8$. Tā kā $1988$ nedalās ar $8$, tad kādā no grupām dažiem punktiem ir jāsakrīt. Tas iespējams tikai šādos gadījumos: $x=0$, $y=0$ vai $x=\pm y$. Pirmajos divos gadījumos punkts $P$ atrodas uz koordinātu ass; tas nozīmē, ka $R$ ir vesels skaitlis. Pēdējā gadījumā punkts $P$ atrodas uz koordinātu asu leņķu bisektrises; tas nozīmē, ka $R\sqrt{2}$ ir vesels skaitlis.


# <lo-sample/> LV.AMO.1988.9.5

Dots, ka $x$ un $y$ - racionāli skaitļi un $x^5+y^5=2x^2y^2$. Pierādīt, ka $(1-xy)$ ir racionāla skaitļa kvadrāts.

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

Kāpināsim doto vienādību kvadrātā. Iegūsim

$$x^{10}+2x^5y^5+y^{10}=4x^4y^4 \Leftrightarrow 4x^4y^4(1-xy)=(x^5-y^5)^2.$$

Ja $xy=0$, tad $1-xy=1^2$.

Ja $xy\neq 0$, tad $1-xy=\left(\frac{x^5-y^5}{2x^2y^2}\right)^2$.


# <lo-sample/> LV.AMO.1988.10.1

Dots, ka funkcijām $f_1(x)$, $f_2(x)$, $f_3(x)$, $f_4(x)$ eksistē atvasinājumi. Pierādīt, ka

$$(f_1 \cdot f_2 \cdot f_3 \cdot f_4)' = f_1' \cdot f_2 \cdot f_3 \cdot f_4 + f_1 \cdot f_2' \cdot f_3 \cdot f_4 + f_1 \cdot f_2 \cdot f_3' \cdot f_4 + f_1 \cdot f_2 \cdot f_3 \cdot f_4'.$$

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

Prasīto pierāda, atkārtoti pielietojot funkciju reizinājuma atvasinājuma formulu.


# <lo-sample/> LV.AMO.1988.10.2

Dots, ka $a+b=1$, $a \geq 0$, $b \geq 0$. Atrast izteiksmes $ab^2$ lielāko iespējamo vērtību.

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

Pielietosim nevienādību par vidējo aritmētisko un vidējo ģeometrisko skaitļiem $2a$, $b$ un $b$. Iegūsim

$$\sqrt[3]{2ab^2} \leq \frac{2a+b+b}{3} = \frac{2}{3}(a+b) = \frac{2}{3} \Rightarrow ab^2 \leq \frac{4}{27}.$$

Vienādība izpildās, ja $a=\frac{1}{3}$, $b=\frac{2}{3}$.


# <lo-sample/> LV.AMO.1988.10.3

Vai eksistē tāds izliekts daudzskaldnis ar $8$ skaldnēm, kura visas skaldnes ir četrstūri?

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

Tāds daudzskaldnis attēlots $15.4.$ zīmējumā.

![](LV.AMO.1988.10.3A.png){ width=100px }


# <lo-sample/> LV.AMO.1988.10.4

Izliektā piecstūrī $ABCDE$ punkti $M$, $K$, $N$, $L$ ir attiecīgi malu $AB$, $BC$, $CD$, $DE$ viduspunkti; $X$ ir $MN$ viduspunkts, $Y$ ir $KL$ viduspunkts. Pierādīt, ka $XY=\frac{1}{4}AE$.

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

Izvēlēsimies patvaļīgu punktu $O$, un vektoru $\overline{OX}$ apzīmēsim ar $x$ ($X$ ir patvaļīgs burts). Tad

$$m=\frac{1}{2}(a+b),\ n=\frac{1}{2}(c+d),\ k=\frac{1}{2}(b+c),\ l=\frac{1}{2}(d+e),$$

$$x=\frac{1}{2}(m+n)=\frac{1}{4}(a+b+c+d),\ y=\frac{1}{2}(k+l)=\frac{1}{4}(b+c+d+e),$$

$$\overline{XY}=y-x=\frac{1}{4}(e-a)=\frac{1}{4}\overline{AE}.$$

Protams, arī vektoru garumiem izpildās atbilstošā vienādība.


# <lo-sample/> LV.AMO.1988.10.5

Rūtiņu lapā uzzīmēts daudzstūris, kura visas virsotnes atrodas rūtiņu virsotnēs un visu malu garumi ir veseli skaitļi (rūtiņas malas garums ir $1$). Pierādīt, ka šī daudzstūra perimetrs ir pāra skaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $A_1A_2 \ldots A_n$ ir dotais daudzstūris, tad aplūkosim vektorus $\overline{A_1A_2}$, $\overline{A_2A_3}$, ..., $\overline{A_nA_1}$. To koordinātes apzīmēsim ar $(x_1,y_1)$, $(x_2,y_2)$, ... , $(x_n,y_n)$, bet garumus ar $a_1$, $a_2$, ... , $a_n$. Mums jāpierāda, ka $\sum a_k$ ir pāra skaitlis. Izmantojot acīmredzamu kongruenci $u^2 \equiv u \pmod 2$ un to, ka aplūkoto vektoru summa ir $0$, iegūstam prasīto.

$$\sum a_k \equiv \sum a_k^2 = \sum x_k^2 + \sum y_k^2 \equiv \sum x_k + \sum y_k = 0 \pmod 2.$$


# <lo-sample/> LV.AMO.1988.11.1

Vai eksistē tāds $x$, ka trīs no skaitļiem $\sin x$; $\cos x$; $\operatorname{tg} x$; $\operatorname{ctg} x$ ir savā starpā vienādi?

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

Ja trīs no dotajiem skaitļiem ir vienādi, tad vai nu $\sin x=\cos x$, vai arī $\operatorname{tg} x=\operatorname{ctg} x$. Šādas vienādības var izpildīties tikai, ja $x=\frac{\pi}{4}+\frac{\pi}{2}n$. Nevienai no šīm $x$ vērtībām trīs no dotajiem skaitļiem nav vienādi.


# <lo-sample/> LV.AMO.1988.11.2

Dots, ka summa $1+2+3+\ldots+(n-1)+n$ dalās ar $1988$. Atrast

**(A)** kaut vienu tādu $n$;

**(B)** mazāko tādu $n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Dotā summa $\frac{n(n+1)}{2}$ dalās ar $1988=4 \cdot 7 \cdot 71$, ja $n(n+1)$ dalās ar $8 \cdot 7 \cdot 71$. No tā, ka $71$ dala $n(n+1)$ seko, ka $71$ dala $n$ vai $71$ dala $n+1$. Tātad skaitli $n$ var izteikt vai nu formā $71k$ vai $71k-1$. Pārbaudot $k$ vērtības augošā secībā, atrodam, ka mazākais $n$, kuram izpildās uzdevuma nosacījumi ir $8 \cdot 71-1=567$.


# <lo-sample/> LV.AMO.1988.11.3

Atrisināt vienādojumu sistēmu

$$x_1^3+x_2=x_2^3+x_3=x_3^3+x_4=x_4^3+x_5=x_5^3+x_1=10.$$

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

Pieņemam, ka $x_1>x_2$. Tad no vienādības $x_1^3+x_2=x_2^3+x_3$ seko, ka $x_2<x_3$, jo $x_3-x_2=x_1^3-x_2^3>0$. Līdzīgi iegūstam, ka $x_3>x_4$, $x_4<x_5$, $x_5>x_1$, $x_1<x_2$. Iegūta pretruna. Analoģiski iegūstam pretrunu, ja $x_1<x_2$. Tātad $x_1=x_2$; no šejienes seko, ka visi nezināmie ir vienādi. Apzīmēsim to kopīgo vērtību ar $x$. Tad $x^3+x-10=(x-2)(x^2+2x+5)=0$; $x=2$.

Atbilde: $x_1=x_2=x_3=x_4=x_5=2$.


# <lo-sample/> LV.AMO.1988.11.4

Regulāra trijstūra $ABC$ iekšpusē izraudzīti divi punkti $M$ un $N$. Vai noteikti var konstruēt trijstūra piramīdu, kuras šķautņu garumi ir $AM$, $BM$, $CM$, $AN$, $BN$, $CN$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ir iespējams izvēlēties punktus tā, ka no norādītajiem nogriežņiem nevar izveidot trijstūra piramīdu. Punktu $M$ izvēlas netālu no trijstūra centra, bet tā, lai nogriežņi $MA$, $MB$, $MC$ būtu dažādi un atšķirtos ne mazāk kā par $e$. Punktu $N$ izvēlamies tā, ka $NA<e$. Tā kā $NA$ ir viena no trijstūra piramīdas šķautnēm, tad tā ieiet divos trijstūros, bet tas nav iespējams, jo izsauc pretrunu ar trijstūra nevienādību.


# <lo-sample/> LV.AMO.1988.11.5

Dotas regulāra $1988$-stūra virsotnes. Uzzīmēta slēgta lauzta līnija ar $1988$ posmiem, kuras visas virsotnes ir dotie punkti. Vai var gadīties, ka nekādi divi šīs līnijas posmi nav paralēli?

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

Vispirms atzīmēsim, ka nogriežņi, kas savieno regulāra $1988$-stūra virsotnes veido $1988$ virzienus plaknē. Tātad lauztās līnijas posmi, kas veido $1988$ nogriežņus, satur nogriežņus no visiem $1988$ virzieniem. Jāpierāda, ka tas nav iespējams.
