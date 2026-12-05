# <lo-sample/> LV.AMO.2001.5.1

Andrim ir daži ozola klucīši, daži liepas klucīši, daži dzelzs klucīši un viens bronzas klucītis. Tieši $6$ klucīši nav ozola; tieši $7$ klucīši nav dzelzs; tieši $3$ klucīši nav koka. Cik ir ozola klucīšu?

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

No apgalvojuma, ka tikai $3$ klucīši nav koka, seko, ka metāla klucīšu ir $3$; tā kā viens no tiem ir bronzas, tad ir divi dzelzs klucīši.

No apgalvojuma, ka $6$ klucīši nav ozola seko, ka tie ir no dzelzs, bronzas vai liepas; tātad ir $3$ liepas klucīši.

No apgalvojuma, ka $7$ klucīši nav dzelzs, seko, ka ozola, liepas un bronzas klucīšu kopskaits ir $7$. Tā kā liepas un bronzas klucīšu kopskaits ir $4$, tad ozola klucīšu ir $3$.


# <lo-sample/> LV.AMO.2001.5.2

Pareizā vienādībā $4 \cdot 4=16$ var katru ciparu izmainīt tieši par $1$ un atkal iegūt pareizu vienādību: $5 \cdot 5=25$.

**(A)** atrodiet kaut vienu piemēru ar tādu pašu īpašību, kurā reizina viencipara skaitli un trīsciparu skaitli,

**(B)** atrodiet kaut vienu piemēru ar tādu pašu īpašību, kurā reizina viencipara skaitli un divciparu skaitli, pie tam sākotnējā vienādībā ir vismaz $4$ dažādi cipari.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Prasīto vienādību piemēri:

**(A)** $1 \cdot 333=333$ un $2 \cdot 222=444$,

**(B)** $3 \cdot 25=75$ un $4 \cdot 16=64$.


# <lo-sample/> LV.AMO.2001.5.3

Trīsdesmit zēni nostājušies taisnstūrī piecās rindās un sešās kolonnās. Neviens zēns, kas ir vienā rindā ar Jāni, nav garāks par viņu, un neviens zēns, kas ir vienā kolonnā ar Jāni, nav īsāks par viņu. Neviens zēns, kas ir vienā rindā ar Andri, nav garāks par viņu, un neviens zēns, kas ir vienā kolonnā ar Andri, nav īsāks par viņu. Pierādiet, ka Jānis un Andris ir vienāda auguma.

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

Ja Jānis un Andris atrodas vienā kolonnā vai rindā, tad apgalvojums tieši seko no uzdevuma nosacījumiem.

Pretējā gadījumā atradīsim skolnieku $X$, kurš atrodas vienā rindā ar Andri un vienā kolonnā ar Jāni, kā arī skolnieku $Y$, kurš atrodas vienā rindā ar Jāni un vienā kolonnā ar Andri.

No dotā seko, ka

$$A \geq X \geq J$$

un

$$A \leq Y \leq J.$$

Tātad Andris un Jānis ir vienāda garuma.


# <lo-sample/> LV.AMO.2001.5.4

Ir $8$ kartiņas. Uz katras no tām uzrakstīts naturāls skaitlis no $1$ līdz $8$ (uz katras kartiņas cits skaitlis). Andris un Bruno pēc kārtas ņem pa vienai kartiņai; pirmais ņem Andris. Andris grib, lai tad, kad visas kartiņas būs paņemtas, uz viņa paņemtajām četrām kartiņām uzrakstīto skaitļu summa būtu pāra skaitlis. Vai viņš to noteikti var panākt, pat ja Bruno centīsies viņam traucēt?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmējot pāra un nepāra skaitļus ar $p$ un $n$, sākumā ir kartiņas $p,p,p,p,n,n,n,n$. Andris vispirms paņem kartiņu $p$ un tālāk rīkojas šādi:

$1)$ ja Bruno ņem kartiņu $n$, tad Andris ar nākošo gājienu arī ņem $n$,

$2)$ ja Bruno ņem kartiņu $p$, tad Andris ar nākošo gājienu arī ņem $p$, ja tāda kartiņa ir palikusi; pretējā gadījumā Andris ņem $n$.

Redzam, ka jebkurā gadījumā Andris iegūs pāra skaita kartiņu $n$, tātad uz viņa kartiņām uzrakstīto skaitļu summa būs pāra skaitlis.


# <lo-sample/> LV.AMO.2001.5.5

Kvadrāts sastāv no $6 \times 6$ vienādām kvadrātiskām rūtiņām. Dažās rūtiņās novilkts pa vienai diagonālei. Nekādām divām novilktajām diagonālēm nav kopīga galapunkta. Kāds ir lielākais iespējamais novilkto diagonāļu skaits?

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

Kā redzams 28.3. zīm., var novilkt $21$ diagonāli.

![](LV.AMO.2001.5.5A.png){ width=150px }

Tā kā jebkurai vispār novelkamajai diagonālei viens gals atrodas kādā no atzīmētajiem punktiem un šo punktu skaits ir $21$, tad vairāk par $21$ diagonāli novilkt nevar.


# <lo-sample/> LV.AMO.2001.6.1

Kuri piecciparu skaitļi apmierina īpašību: katrs cipars (izņemot pēdējo) ir lielāks par visu tam sekojošo ciparu summu?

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

Apzīmēsim meklējamo skaitli ar $\overline{abcde}$. Ja $e \geq 1$, tad $d \geq 2$, $c \geq 4$, $b \geq 8$, $a \geq 16$, bet tas nav iespējams, jo $a$ ir cipars. Tātad $e=0$.

Līdzīgi iegūstam pretrunu, ja $d \geq 2$; tātad $d=1$.

Ja $c \geq 3$, tad $b \geq 5$ un $a \geq 10$; pretruna. Tātad $c=2$.

No šejienes seko, ka $b \geq 4$. Acīmredzami $b<6$. Tātad meklējamie skaitļi ir $94210,\ 84210,\ 95210$.


# <lo-sample/> LV.AMO.2001.6.2

Sauksim naturālu skaitli par īpašu, ja tas dalās ar visu to savu ciparu reizinājumu, kuri nav $0$. (Par viencipara skaitļa ciparu reizinājumu sauc tā vienīgo ciparu.) Piemēram, skaitļi $7$ un $102$ ir īpaši, bet skaitlis $77$ - nav.

**(A)** vai eksistē $12$ pēc kārtas ņemti naturāli skaitļi, kas visi ir īpaši?

**(B)** vai eksistē $14$ pēc kārtas ņemti naturāli skaitļi, kas visi ir īpaši?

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

**(A)** Jā, eksistē. Tādi, piemēram, ir skaitļi no $1$ līdz $12$ ieskaitot.

**(B)** Nē, neeksistē. Pieņemsim, ka tāda virkne atrasta. Tad tajā ir skaitlis $n$, kura vienu cipars ir $3$. Tāpēc $n$ dalās ar $3$. Tad $n+10$ un $n-4$ nedalās ar $3$. Bet $n+10$ vienu cipars ir $3$ un $n-4$ vienu cipars ir $9$; tātad šie skaitļi nevar atrasties virknē, jo tiem būtu jādalās ar $3$.

Tāpēc virknē var būt vislielākais skaitļi no $n-3$ līdz $n+9$ ieskaitot, t.i., $13$ skaitļi.


# <lo-sample/> LV.AMO.2001.6.3

![](LV.AMO.2001.6.3.png){ width=70px }

Kvadrāts sastāv no $5 \times 5$ vienādām kvadrātiskām rūtiņām. Tas sagriezts daļās tā, ka griezumi iet pa rūtiņu robežām. Kāds lielākais skaits daļu var būt tādas kā 1. zīm. attēlotā figūra (tās var būt pagrieztas arī citādi)?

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

Zīmējumā parādīts, ka var iegūt $4$ dotā veida daļas.

![](LV.AMO.2001.6.3A.png){ width=100px }

Vairāk daļu iegūt nevar. Izkrāsosim figūru divās krāsās kā parādīts 28.5. zīmējumā.

![](LV.AMO.2001.6.3B.png){ width=100px }

Katra daļa nosedz balto un melno rūtiņu skaitu, kas atšķiras par $3$. Tātad $5$ šādas figūras nosegtu balto un melno rūtiņu skaitu par skaitļa $3$ daudzkārtni. Taču melno rūtiņu skaits ir par $5$ lielāks nekā balto rūtiņu skaits, tātad nedalās ar $3$ - pretruna.


# <lo-sample/> LV.AMO.2001.6.4

Uz tāfeles uzrakstīts skaitlis $123$. Andris un Pēteris pēc kārtas izdara pa vienam gājienam; pirmais iet Andris. Andris ar katru savu gājienu vai nu nedara neko, vai arī samaina uz tāfeles esošā skaitļa ciparus vietām, uzraksta jauniegūto skaitli un nodzēš iepriekšējo. (Ja viens vai vairāki cipari ir nulles, viņš arī drīkst tās novietot skaitļa sākumā un nodzēst, tādējādi samazinot skaitļa ciparu skaitu; piemēram, no $100$ viņš drīkst iegūt $001$ jeb $1$.) Pēteris ar savu gājienu pieskaita uz tāfeles esošajam skaitlim $102$, uzraksta iegūto summu un nodzēš iepriekšējo skaitli. Vai Andris var panākt, lai uz tāfeles nekad neparādītos četrciparu skaitlis?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Andris nomaina $123$ uz $312$ un ļauj Pēterim iegūt skaitļus $414,\ 516,\ 618,\ 720$. Tad Andris iegūst skaitli $27$ un ļauj Pēterim iegūt skaitļus $129$ un $231$. Tad Andris iegūst skaitli $312$ un sāk iepriekš aprakstīto procesu no sākuma.


# <lo-sample/> LV.AMO.2001.6.5

Autobusā brauca $60$ skolēni. Lai kurus $10$ skolēnus no tiem izvēlētos, vismaz $3$ no izvēlētajiem mācās vienā skolā. Pierādīt, ka vismaz $15$ no autobusā braucošajiem skolēniem mācās vienā skolā.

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

Pieņemsim pretējo, ka nevienā skolā nemācās vairāk par $14$ skolēniem. Ar $n$ apzīmēsim to skolu skaitu, no kurām autobusā ir vismaz $2$ skolēni. Saskaņā ar doto jābūt $n \leq 4$ (ja $n \geq 5$ varam paņemt pa $2$ skolēniem no katras šādas skolas).

Ja $n<4$, tad šajās skolās mācās ne vairāk kā $14 \cdot 3=42$ skolēni un ir vismaz $18$ skolas ar $1$ skolēnu autobusā, bet tas ir pretrunā ar doto (varam izvēlēties $10$ skolēnus no šiem $18$ un nekādi $3$ no tiem vienā skolā nemācās).

Ja $n=4$, tad ir vismaz $4$ skolas ar $1$ skolēnu. Arī tā ir pretruna, jo, ņemot šos $4$ skolēnus un pa diviem bērniem no trim citām skolām iegūstam $10$ skolēnus, no kuriem nekādi $3$ nemācās vienā skolā. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.2001.7.1

Dots, ka $a$, $b$, $c$, $d$ - naturāli skaitļi, $ab=cd$. Pierādīt, ka skaitli $a^2+b^2+c^2+d^2$ var izsacīt kā divu veselu skaitļu kvadrātu summu. Vai to noteikti var izsacīt kā divu naturālu skaitļu kvadrātu summu?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apgalvojums seko no vienādības

$$a^2+b^2+c^2+d^2=\left(a^2-2ab+b^2\right)+\left(c^2+2cd+d^2\right)=(a-b)^2+(c+d)^2.$$

Taču šī summa var nebūt naturālu skaitļu kvadrātu summa, jo ņemot, piemēram, $a=b=c=d=1$ iegūstam skaitli $4$, kuru nevar izsacīt kā divu naturālu skaitļu kvadrātu summu.


# <lo-sample/> LV.AMO.2001.7.2

Naturālu skaitli sauc par simetrisku, ja tā pēdējais cipars nav $0$ un, uzrakstot tā ciparus apgrieztā secībā, skaitlis nemainās. Piemēram, $1221$ ir simetrisks skaitlis, bet $1231$ - nav.

**(A)** pierādiet: ja simetrisks sešciparu skaitlis dalās ar $13$, tad tas dalās arī ar $7$,

**(B)** vai taisnība, ka katrs simetrisks sešciparu skaitlis, kas dalās ar $7$, dalās arī ar $13$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja simetrisks sešciparu skaitlis ir $n=\overline{abccba}$, tad

$$n=100001\cdot a+10010\cdot b+1100\cdot c=13(7692\cdot a+770\cdot b+1100\cdot c)+5(a-c).$$

Ja $n$ dalās ar $13$, tad arī $a-c$ dalās ar $13$. Tā kā $a$ un $c$ ir cipari, tad izpildās vienādība $a=c$. Bet tādā gadījumā

$$n=101101\cdot a+10010\cdot b=7(14443\cdot a+1430\cdot b),$$

dalās ar $7$.

**(B)** Nē, nav taisnība. Pretpiemērs ir, piemēram, skaitlis $108801$.


# <lo-sample/> LV.AMO.2001.7.3

Trijstūrī $ABC$ zināms, ka $AB=2\text{ cm}$, $AC=3\text{ cm}$, $\angle BAC=60^{\circ}$ un $M$ ir malas $AB$ viduspunkts. Pierādīt, ka $CM=CB$.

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

Pagarināsim $AB$ līdz $AD$ tā, ka $AD=3$ (skat. 28.7. zīm.)

![](LV.AMO.2001.7.3A.png){ width=150px }

Tad $ADC$ ir vienādsānu trijstūris ar leņķi $60^{\circ}$, tātad vienādmalu. Tāpēc trijstūri $MAC$ un $BDC$ ir vienādi. No šejienes seko prasītā vienādība.


# <lo-sample/> LV.AMO.2001.7.4

Uz riņķa līnijas atzīmēti $6$ dažādi punkti $A$; $B$; $C$; $D$; $E$; $F$ un novilkti taisnes nogriežņi $AB$; $BC$; $CD$; $DE$; $EF$; $FA$. Kāds lielākais krustpunktu skaits var rasties?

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

Kā redzams 28.8. zīmējumā, var būt $7$ krustpunkti.

![](LV.AMO.2001.7.4A.png){ width=150px }

To, ka nevar būt vairāk krustpunktu, pierāda, aplūkojot vienu no nogriežņiem un šķirojot gadījumus, cik punkti atrodas vienā pusē no šī nogriežņa.


# <lo-sample/> LV.AMO.2001.7.5

Uz pieņemšanu pie Šerloka Holmsa atnācis Puaro un vēl $99$ citi viesi; Holmss nepazīst nevienu atnācēju. Puaro zina, kā sauc jebkuru no pārējiem viesiem, bet neviens no pārējiem viesiem nezina, kā sauc Puaro. Holmsam ir atļauts pieiet pie jebkura viesa, norādīt tam uz jebkuru citu viesi un jautāt: "Vai jūs zināt, kā viņu sauc?" Visas atbildes ir patiesas. Ar kādu mazāko jautājumu skaitu Holmss garantēti var noskaidrot, kurš no viesiem ir Puaro?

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

Atbilde: ar $99$ jautājumiem.

Holmss to var izdarīt, izvēloties vienu cilvēku $A$ un paprasot viņam jautājumu par citu viesi $B$. Saņemot atbildi "nē", Holmss var secināt, ka $A$ nav Puaro. Saņemot atbildi "jā", Holmss var secināt, ka $B$ nav Puaro. Katrā jautājumā izslēdzot vienu kandidātu Holmss ar $99$ jautājumiem uzzinās, kas ir Puaro.

Ar mazāku skaitu jautājumu var nepietikt, jo, saņemot $98$ atbildes "nē", Holmss nevar noteikti pateikt, kurš no viesiem ir Puaro.


# <lo-sample/> LV.AMO.2001.8.1

Dots, ka $a+b+c=0$ un $x+y+z=0$. Pierādīt, ka $x^2bc+y^2ac+z^2ab\leq 0$.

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

Pārveidojot izteiksmi, iegūstām prasīto

$$\begin{aligned}x^2bc+y^2ac+z^2ab&=x^2b(-a-b)+y^2a(-a-b)+(-x-y)^2ab=\\&=-x^2ab-x^2b^2-y^2a^2-y^2ab+x^2ab+y^2ab+2xyab=\\&=-(xb-ya)^2\leq 0.\end{aligned}$$


# <lo-sample/> LV.AMO.2001.8.2

Šaurleņķu trijstūrī $ABC$ pastāv sakarība $\angle BAC=3\cdot \angle ABC$. Pierādīt, ka $\Delta ABC$ var sagriezt $3$ vienādsānu trijstūros tā, ka visas $6$ to sānu malas vienādas savā starpā.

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

Atrisinājums parādīts $28.9.$ zīmējumā.

![](LV.AMO.2001.8.2A.png){ width=250px }


# <lo-sample/> LV.AMO.2001.8.3

Andrim vajadzēja sareizināt divus trīsciparu skaitļus. Izklaidības pēc viņš tos vienkārši uzrakstīja vienu otram galā. Iegūtais sešciparu skaitlis izrādījās $3$ reizes lielāks par reizinājumu, kuru Andrim vajadzēja iegūt. Kādu sešciparu skaitli Andris uzrakstīja?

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

Apzīmēsim trīsciparu skaitļus ar $x$ un $y$. Tad Andra uzrakstītais skaitlis ir $1000\cdot x+y$. Tas nozīmē, ka pastāv vienādība

$$3xy=1000\cdot x+y.$$

No šejienes seko, ka $y$ dalās ar $x$. Ja $y=kx$, tad $1\leq x\leq 9$, jo $x$ un $y$ ir trīsciparu skaitļi. Ievietojot $y=kx$ dotajā vienādībā, iegūstām

$$3xk=1000+k.$$

Tātad $1000$ dalās ar $k$. Redzam, ka $k$ var pieņemt tikai vērtības $2$, $5$, $8$. Ja $k=5$ vai $k=8$, tad $x$ nav trīsciparu skaitlis.

Ja $k=2$, tad $x=167$ un $y=334$. Pārbaude parāda, ka šīs vērtības der.


# <lo-sample/> LV.AMO.2001.8.4

Riņķa līnija ar $2000$ punktiem sadalīta $2000$ vienādos lokos. Puse no dalījuma punktiem ir balti, puse - sarkani. Novilktas visas hordas, kas savieno divus dalījuma punktus. Pierādīt: to hordu garumu summa, kam abi gali ir balti, ir vienāda ar to hordu garumu summu, kam abi gali ir sarkani.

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

Aplūkosim hordas, kas savelk $n$ mazos lociņus, $n=1;\ 2;\ \ldots;\ 1000$. Pagriezīsim riņķa līniju ap centru par $n$ mazajiem lociņiem. Ja $x$ baltie punkti pāriet par baltiem, tad $1000-x$ baltie punkti pāriet par sarkaniem, tāpēc $1000-(1000-x)=x$ sarkanie punkti pāriet par sarkaniem. Tātad ir $x$ šādu hordu, kam abi gali balti, un $x$ šādu hordu, kam abi gali sarkani; tāpēc to kopgarumi ir vienādi. Tā kā tas ir spēkā **katram** $n$, tad arī uzdevumā prasītais pierādīts.


# <lo-sample/> LV.AMO.2001.8.5

Ap apaļu galdu sēž $n$ cilvēki. Katram no viņiem starp klātesošajiem ir tieši $2$ draugi, un tie sēž viens otram blakus. Nav tādu divu cilvēku, kam abiem būtu vieni un tie paši divi draugi. Vai tas ir iespējams, ja

**(A)** $n=12$,

**(B)** $n=9$?

*Piezīme:* ja $A$ draudzējas ar $B$, tad arī $B$ draudzējas ar $A$.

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

**(B)** Piemērs, ja $n=9$ ir šāds. Pieņemsim, ka $i$ draudzējas ar $i-1$ un $i+1$. Tad pie galda mēs viņus varam sasēdināt šādā kārtībā:

$$2,\ 4,\ 6,\ 8,\ 1,\ 3,\ 5,\ 7,\ 9.$$

**(A)** Pie $n=12$ tas nav iespējams. Tā kā katram ir divi draugi, tad draudzību grafs sastāv no atsevišķiem cikliem, pie tam neviens cikls nav ar garumu $4$ (pārbaudiet to!). Ja draudzības cikls ir $1,\ 2,\ \ldots,\ 2k$, $k\geq 3$, tad $2k$ jāsēž blakus $2$; tātad četrus cilvēkus nav kur sēdināt.

Ja ir draudzības cikls $1,\ 2,\ 3,\ \ldots,\ 2k-1$, tad pie galda obligāti jābūt secībai

$$2,\ 4,\ 6,\ \ldots,\ 2k,\ 1,\ 3,\ 5,\ \ldots,\ 2k+1$$

un citus nevar sēdināt. Tātad kopējais cilvēku skaits ir nepāra. Iegūta pretruna.


# <lo-sample/> LV.AMO.2001.9.1

Atrisināt vienādojumu sistēmu

$$\begin{cases} x^2+y=1, \\ x+y^2=1. \end{cases}$$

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

Atņemot no pirmā vienādojuma otro iegūstam:

$$x^2+y-x-y^2=0 \Rightarrow (x-y)\cdot (x+y)=x-y.$$

**(A)** ja $x-y=0$, tad $x=y=-\frac{1}{2}\pm\frac{\sqrt{5}}{2}$;

**(B)** ja $x-y\neq 0$, tad $x+y=1$, $x^2=1-y=x \Rightarrow x\in\{0,\ 1\}$, un iegūstam divus atrisinājumus $\{(1,\ 0),\ (0,\ 1)\}$.

Tā kā pārveidojumi nav ekvivalenti, tad pārbaude ir obligāta.

Uzdevumu var atrisināt arī ar ievietošanas metodi.


# <lo-sample/> LV.AMO.2001.9.2

Pierādīt: katru izliektu četrstūri var sagriezt $5$ daļās, no kurām iespējams izveidot divus paralelogramus tā, ka nekādas divas daļas nepārklājas.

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

Atrisinājums parādīts 28.10. zīmējumā.

![](LV.AMO.2001.9.2A.png){ width=200px }


# <lo-sample/> LV.AMO.2001.9.3

Vai eksistē četrstūris ar īpašību: **jebkuru** tā virsotni var pārvietot uz citu vietu (pārējo $3$ virsotņu stāvokli nemainot) tā, ka jauniegūtais četrstūris vienāds ar sākotnējo?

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

Jā, mēs varam izvēlēties četrstūri, kura virsotnes ir regulāra piecstūra četras virsotnes. Tādā gadījumā varam jebkuru četrstūra virsotni pārnest uz piekto, iegūstot vienādu četrstūri.


# <lo-sample/> LV.AMO.2001.9.4

Dots, ka $x$, $y$, $z$ - naturāli skaitļi un katrs no skaitļiem $xy-z$, $xz-y$ un $yz-x$ dalās ar $3$. Pierādiet, ka $x^2+y^2+z^2$ dalās ar $3$.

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

No dotā seko, ka

$$z(xy-z)+y(xz-y)+x(yz-x)=3xyz-(x^2+y^2+z^2)$$

dalās ar $3$. Tātad arī $x^2+y^2+z^2$ dalās ar $3$.


# <lo-sample/> LV.AMO.2001.9.5

Matemātikas pulciņā piedalās $8$ skolēni. Uz mājām tika uzdoti $8$ uzdevumi (visiem skolēniem vieni un tie paši.) Ir zināms: katru uzdevumu atrisināja tieši $5$ skolēni. Pierādīt, ka var izvēlēties $2$ skolēnus tā, ka katru uzdevumu atrisinājis vismaz viens no viņiem abiem.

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

Pieņemsim pretējo, ka tādus divus skolēnus izvēlēties nevar. Tad katram no $28$ skolēnu pāriem eksistē vismaz viens neatrisināts uzdevums. Tā kā $28>3\cdot 8$, tad vismaz vienu no $8$ uzdevumiem nav atrisinājuši vismaz $4$ skolnieku pāri. Bet tad to nav atrisinājuši vismaz $4$ skolēni (jo no $3$ skolniekiem var izveidot ne vairāk kā $3$ pārus); tas ir pretrunā ar uzdevuma nosacījumu, ka katru uzdevumu atrisināja $5$ skolēni.


# <lo-sample/> LV.AMO.2001.10.1

Dots, ka $x^2+y^2=1$, $x>0$ un $y>0$. Kādas vērtības var pieņemt reizinājums $xy$?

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

Ievērojam, ka
$$x^2y^2=x^2(1-x^2)=x^2-x^4=\frac{1}{4}-\left(\frac{1}{2}-x^2\right)^2 \leq \frac{1}{4}.$$

Tā kā $x$ un $y$ - pozitīvi skaitļi, tad $0<xy$. Iegūstam:
$$0<xy \leq \frac{1}{2}.$$

Vēl ir jāpierāda, ka, ja $c$ ir patvaļīgs reāls skaitlis, kuram izpildās nevienādības
$$0<c \leq \frac{1}{2},$$
tad sekojošai vienādojumu sistēmai ir reāli atrisinājumi.
$$\begin{cases}x^2+y^2=1,\\ xy=c.\end{cases}$$

Pieskaitot un atņemot otro vienādojumu no pirmā reizinātu ar $2$, iegūstam:
$$x^2+2xy+y^2=1+2c,\quad x^2-2xy+y^2=1-2c.$$

Tātad, pieņemot, ka $x \geq y$, iegūstam:
$$x+y=\sqrt{1+2c},\quad x-y=\sqrt{1-2c}.$$

No šejienes viegli atrast $x$ un $y$ vērtības, kas apmierina uzdevuma nosacījumus:
$$\begin{cases}x=\frac{\sqrt{1+2c}+\sqrt{1-2c}}{2},\\ y=\frac{\sqrt{1+2c}-\sqrt{1-2c}}{2}.\end{cases}$$


# <lo-sample/> LV.AMO.2001.10.2

Piecstaru zvaigzne izveidota no $5$ taisnes nogriežņiem, kas krustojas (skat. 1. zīm.) Pierādīt, ka $AB \cdot CD \cdot EF \cdot GH \cdot IK=BC \cdot DE \cdot FG \cdot HI \cdot KA$.

![](LV.AMO.2001.10.2.png){ width=150px }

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

Skat. 28.11. zīm.

![](LV.AMO.2001.10.2A.png){ width=200px }

Pierādāmo vienādību pārveidojam formā
$$\frac{AB}{KA} \cdot \frac{CD}{CB} \cdot \frac{EF}{DE} \cdot \frac{GH}{GF} \cdot \frac{IK}{HI}=1.$$

Tās pareizība seko no sinusu teorēmas, ievērojot, ka mazo trijstūru leņķi ir vienādi.


# <lo-sample/> LV.AMO.2001.10.3

Kāds ir mazākais pirmskaitlis $p$, kuram nevar atrast tādus nenegatīvus veselus skaitļus $x$ un $y$, ka $p=\left|2^x-3^y\right|$?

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

Ievērojam, ka $2=3^1-2^0$, $3=2^2-3^0$, $5=3^2-2^2$, $7=3^2-2^1$, $11=3^3-2^4$, $13=2^4-3^1$, $17=3^4-2^6$, $19=3^3-2^3$, $23=3^3-2^2$, $29=2^5-3^1$, $31=2^5-3^0$, $37=2^6-3^3$.

Nākošo pirmskaitli $41$ iegūt nevar. Pretrunu var iegūt pēc moduļa $8$.


# <lo-sample/> LV.AMO.2001.10.4

Doti $n$ kvadrāti ar izmēriem $2 \times 2$ un $n$ taisnstūri ar izmēriem $1 \times 4$. Izmantojot tos visus, jāsaliek divas vienādas plaknes figūras tā, ka gabali nepārklājas. Vai to var izdarīt, ja

**(A)** $n=2000$,

**(B)** $n=2001$?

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

**(A)** Pie $n=2000$ vienkārši izveidot divus kvadrātus $1000 \times 1000$.

**(B)** Nē, nevar. Iekrāsosim abās dotajās figūrās rūtiņas ar abām nepāra koordinātēm. Tad katra figūra $2 \times 2$ nosedz vienu šādu rūtiņu, bet katra figūra $1 \times 4$ nosedz $0$ vai divas šādas rūtiņas. Tāpēc nosegts būs nepāra skaits iekrāsoto rūtiņu, bet divām vienādām figūrām to kopskaits ir pāra skaitlis.


# <lo-sample/> LV.AMO.2001.10.5

Volejbola svētkos piedalās $24$ komandas. Pirmo triju dienu laikā tika izspēlētas $18$ spēles, pie tam katra komanda piedalījās vismaz vienā no tām.

Pierādīt, ka starp izspēlētajām spēlēm var izvēlēties tādas sešas, kurās kopā piedalījušās $12$ dažādas komandas.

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

Apzīmēsim ar $n$ lielāko spēļu skaitu, kuras var izvēlēties no jau izspēlētajām tā, ka tajās piedalījušās $2n$ dažādas komandas. Tad nekādas divas no atlikušajām $24-2n$ komandām savā starpā nav spēlējušas (skaitļa $n$ maksimalitātes dēļ). Tā kā katra no šīm komandām vismaz ir spēlējusi, tad ir notikušas vēl vismaz $24-2n$ citas spēles. Tāpēc
$$n+(24-2n) \leq 18,$$
no kurienes seko prasītais $n \geq 6$.


# <lo-sample/> LV.AMO.2001.11.1

Apzīmēsim $f(x)=ax^2+bx+c$. Ir zināms, ka $f(1)<0$; $f(2)>2$; $f(3)<4$. Vai skaitlis $a$ ir pozitīvs, negatīvs vai $0$?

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

Dotās nevienādības pierakstām šādi:
$$\begin{cases} a+b+c<0,\\ 4a+2b+c>2,\\ 9a+3b+c<4. \end{cases}$$

No šejienes iegūstam:
$$2a=(9a+3b+c)-2(4a+2b+c)+(a+b+c)<4-2\cdot 2+0=0.$$

Redzam, ka $a$ ir negatīvs skaitlis.


# <lo-sample/> LV.AMO.2001.11.2

Paralelograma $ABCD$ iekšpusē atrodas punkts $M$. Ir zināms, ka $\angle AMB+\angle CMD=180^{\circ}$. Pierādīt, ka $\angle CBM=\angle CDM$.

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

Pārbīdām paralelogramu $ABCD$ par vektoru $\overrightarrow{BC}$ (skat. 28.11. zīm.).

![](LV.AMO.2001.11.2A.png){ width=250px }

Tad $\angle CMD+\angle CM_1D=\angle CMD+\angle AMB=180^{\circ}$, tāpēc ap četrstūri $MCM_1D$ var apvilkt riņķa līniju. No šejienes seko vienādība $\angle CDM=\angle CM_1M$. Tā kā $BCM_1M$ ir paralelograms, tad $\angle CM_1M=\angle CBM$. No šejienes seko prasītā vienādība.


# <lo-sample/> LV.AMO.2001.11.3

Skaitļu virknes elementi ir naturāli skaitļi. Pirmo elementu izvēlas patvaļīgi, bet katrs nākošais elements ir vienāds ar iepriekšējā elementa naturālo dalītāju skaitu.

(Piemēram, ja virknes pirmais elements ir $14$, tad virkne ir $14;\ 4;\ 3;\ 2;\ 2;\ 2;\ \ldots$).

Kāds var būt virknes pirmais elements, ja neviens tās elements nav naturāla skaitļa kvadrāts?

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

Ja virkne sākas ar pirmskaitli $p$, tad tā ir šāda: $p,\ 2,\ 2,\ 2,\ \ldots$. Tas nozīmē, ka visi pirmskaitļi der.

Skaitlis $1$ nevar būt pirmais virknes loceklis, jo tas ir kvadrāts.

Pieņemsim, ka pirmais virknes loceklis ir skaitlis $n>2$, kurš nav pirmskaitlis. Tā kā jebkurš skaitlis $k$, kurš ir lielāks par $2$, nedalās ar $k-1$, tad virkne ir dilstoša līdz brīdim, kamēr tajā parādās skaitlis $2$. Pirms skaitļa $2$ virknē jābūt nepāra pirmskaitlim. Taču pirms nepāra skaitļa virknē var atrasties tikai naturāla skaitļa kvadrāts (jo tikai naturālu skaitļu kvadrātiem ir nepāra skaits dalītāju).

Tas nozīmē, ka pirmie elementi virknē var būt pirmskaitļi un tikai pirmskaitļi.


# <lo-sample/> LV.AMO.2001.11.4

Dots, ka nenegatīvu skaitļu $x_1$, $x_2$, $\ldots$, $x_n$ summa ir $1$. Atrast izteiksmes $x_1^2x_2+x_2^2x_3+\cdots+x_{n-1}^2x_n+x_n^2x_1$ lielāko iespējamo vērtību, ja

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

Atbilde: $\frac{1}{4}$, ja $n=2$; $\frac{4}{27}$, ja $n=3$.

**(B)** Varam uzskatīt, ka $x_2$ ir vidējais no dotajiem skaitļiem; t.i., vai nu $x_1\leq x_2\leq x_3$, vai arī $x_1\geq x_2\geq x_3$. Abos gadījumos $(x_2-x_1)\cdot (x_2-x_3)\leq 0\leq x_1x_2$, tāpēc
$$\begin{aligned} x_1^2x_2+x_2^2x_3+x_3^2x_1&=\\ x_1^2x_2+(x_2-x_1)(x_2-x_3)x_3+x_1x_2x_3+x_2x_3^2&\leq\\ x_1^2x_2+2x_1x_2x_3+x_2x_3^2&=x_2(x_1+x_3)^2=\\ x_2(1-x_2)^2&=4\cdot x_2\cdot \frac{1-x_2}{2}\cdot \frac{1-x_2}{2}. \end{aligned}$$

Trīs pēdējo reizinātāju summa ir konstanta, tāpēc reizinājums ir lielākais, kad tie ir vienādi; tas notiek pie $x_2=\frac{1}{3}$, un tad izteiksmes vērtība ir $\frac{4}{27}$. Dotā izteiksme šādu vērtību sasniedz, piemēram, ja $x_1=\frac{2}{3}$, $x_2=\frac{1}{3}$, $x_3=0$.


# <lo-sample/> LV.AMO.2001.11.5

Pa apli novietoti $n$ trauki, katrā no tiem ir $k$ monētas ($n$ un $k$ - naturāli skaitļi). Izņemam no viena trauka visas monētas un pa vienai liekam tās pēc kārtas traukos, kas ir nākošie pulksteņa rādītāja kustības virzienā. Kad visas monētas ieliktas, atkārtojam šo procesu, izņemot visas monētas no trauka, kurā ielikām pēdējo monētu. Līdzīgi turpinām uz priekšu.

Pierādīt, ka agri vai vēlu visas monētas vienlaicīgi atradīsies vienā traukā.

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

Sauksim par stāvokli situāciju, kura izveidojusies, kad visas no kāda trauka izņemtās monētas ieliktas traukos; tātad stāvokli raksturo monētu sadalījums traukos un tas, no kura trauka mēs gatavojamies izņemt monētu, sākot jaunu etapu.

Skaidrs, ka katrs stāvoklis viennozīmīgi nosaka nākošo stāvokli.

Pierādīsim, ka katrs stāvoklis viennozīmīgi nosaka arī iepriekšējo stāvokli. Tiešām, iepriekšējo stāvokli var atrast, sākot pa vienai salasīt monētas no traukiem pretēji pulksteņa rādītāja virzienam, kamēr iegūstam tukšu trauku; tad tajā ieliekam salasītās monētas.

Tā kā iespējamo stāvokļu ir tikai galīgs skaits, tad tie agri vai vēlu atkārtosies; tas nozīmē, ka stāvokļu virkne būs periodiska. Tā kā iepriekšējais stāvoklis arī noteikts viennozīmīgi, tad veidojas tīri periodiska stāvokļu virkne. Tas nozīmē, ka ar laiku mēs iegūsim sākotnējo situāciju; bet pirms šādas situācijas visām monētām ir jāatrodas vienā traukā.


# <lo-sample/> LV.AMO.2001.12.1

Dots, ka $0 \leq x \leq \pi$. Pierādīt, ka $\cos(\sin x) \geq \cos x$.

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

Pie $0 \leq x \leq \pi$ pastāv sakarība $\sin x \leq x$. Tā kā intervālā $[0,\pi]$ funkcija $y=\cos x$ ir dilstoša, tad $\cos(\sin x) \geq \cos x$.


# <lo-sample/> LV.AMO.2001.12.2

Atrisināt naturālos skaitļos vienādojumu $(2a+b)(2b+a)=2^c$.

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

Izteiksim skaitļus $a$ un $b$ šādā formā:

$$a=2^x \cdot n,\quad b=2^y \cdot m,$$

kur $n$ un $m$ - nepāra skaitļi.

Varam uzskatīt, ka $x \geq y$. Tad

$$2a+b=2 \cdot 2^x \cdot n+2^y \cdot m=2^y\left(2^{x+1-y}+m\right).$$

Iekavās uzrakstīts nepāra skaitlis, kurš ir lielāks par $1$. Bet $2^c$ nevar dalīties ar nepāra skaitli lielāku par $1$. Tātad dotajam vienādojumam nav atrisinājumu naturālos skaitļos.


# <lo-sample/> LV.AMO.2001.12.3

Aplūkojam skaitļus $\frac{1}{2};\ \frac{1}{3};\ \frac{1}{4};\ \ldots;\ \frac{1}{2000};\ \frac{1}{2001}$ un aprēķinām to reizinājumus pa $2$, pa $4$; pa $6$; $\ldots$; pa $1998$; pa $2000$. Atrodiet visu šo reizinājumu summu.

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

Apzīmēsim meklējamo summu ar $S$. Viegli pārbaudīt, ka

$$\left(1-\frac{1}{2}\right)\cdot\left(1-\frac{1}{3}\right)\cdot\ldots\cdot\left(1-\frac{1}{2000}\right)\cdot\left(1-\frac{1}{2001}\right)+\left(1+\frac{1}{2}\right)\cdot\left(1+\frac{1}{3}\right)\cdot\ldots\cdot\left(1+\frac{1}{2000}\right)\cdot\left(1+\frac{1}{2001}\right)=2+2S.$$

Ievērosim, ka

$$\left(1-\frac{1}{2}\right)\cdot\left(1-\frac{1}{3}\right)\cdot\ldots\cdot\left(1-\frac{1}{2000}\right)\cdot\left(1-\frac{1}{2001}\right)=\frac{1}{2}\cdot\frac{2}{3}\cdot\ldots\cdot\frac{1999}{2000}\cdot\frac{2000}{2001}=\frac{1}{2001}$$

un

$$\left(1+\frac{1}{2}\right)\cdot\left(1+\frac{1}{3}\right)\cdot\ldots\cdot\left(1+\frac{1}{2000}\right)\cdot\left(1+\frac{1}{2001}\right)=\frac{3}{2}\cdot\frac{4}{3}\cdot\ldots\cdot\frac{2001}{2000}\cdot\frac{2002}{2001}=\frac{2002}{2}=1001.$$

Tāpēc $2+2S=1001\frac{1}{2001}$ un $S=499\frac{1001}{2001}$.


# <lo-sample/> LV.AMO.2001.12.4

Izliektam daudzskaldnim ir $100$ šķautnes. Kādu lielāko šķautņu skaitu var krustot viena plakne? (Plakne krusto nogriezni, ja nogriežņa galapunkti atrodas dažādās pusēs plaknei.)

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

Atbilde: viena plakne var krustot augstākais $66$ šķautnes.

Katra šķautne pieder divām skaldnēm. Ja pavisam daudzskaldnim ir $x$ skaldnes, tad tām kopā ir ne mazāk kā $3x$ malas. Tātad $100 \cdot 2 \geq 3x$ un $x \leq 66$. Tā kā daudzskaldnis ir izliekts, tad plakne šķeļ katru tā skaldni pa augstākais vienu nogriezni. Tāpēc šķēlums ir daudzstūris ar ne vairāk kā $66$ malām un ne vairāk kā $66$ virsotnēm. Virsotnēm atbilst plaknes krustpunkti ar daudzskaldņa šķautnēm. Tātad plakne var krustot ne vairāk kā $66$ šķautnes.

Daudzskaldņa piemēru, kuram plakne krusto $66$ šķautnes konstruē šādi. Ņemam piecstūra piramīdu un plakni kas krusto visas tā skaldnes. Tiek krustotas $6$ šķautnes. Tālāk pakāpeniski pa vienai pievienojam $30$ trijstūra piramīdas, kuras pamats ir kāda no iepriekšējām skaldnēm tā, lai šķēlējplakne šķeltu $4$ šīs piramīdas šķautnes (tādejādi palielinot šķelto šķautņu skaitu par $2$), turklāt ņemot šīs piramīdas tik "plakanas", lai veidotos izliekts daudzskaldnis. Rezultātā iegūsim izliektu daudzskaldni ar $100$ šķautnēm, kura $66$ šķautnes šķeļ konstruētā plakne.


# <lo-sample/> LV.AMO.2001.12.5

Rindā uzrakstīti $10$ veseli skaitļi. Zem katra no tiem uzraksta jaunu skaitli saskaņā ar šādu likumu: zem skaitļa $x$ raksta to sākotnējās rindas skaitļu skaitu, kas uzrakstīti pa labi no $x$ un ir lielāki par $x$. Tādējādi iegūst otru skaitļu rindu, kas arī sastāv no $10$ veseliem skaitļiem. Piemēram:

| $3$ | $4$ | $8$ | $4$ | $3$ | $6$ | $5$ | $2$ | $1$ | $1$ |
|---|---|---|---|---|---|---|---|---|---|
| $5$ | $3$ | $0$ | $2$ | $2$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Līdzīgā veidā no otrās rindas iegūst trešo, no trešās - ceturto, utt.

**(A)** pierādīt, ka agri vai vēlu iegūsim rindu, kas sastāv tikai no nullēm,

**(B)** sauksim rindu par labu, ja tajā vismaz $1$ skaitlis nav $0$. Kāds ir lielākais iespējamais labu rindu skaits?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Otrajā rindā visi skaitļi ir nenegatīvi un pēdējais skaitlis noteikti ir $0$; tāpēc trešajā rindā pēdējie divi skaitļi ir nulles; līdzīgi ceturtajā rindā pēdējie trīs skaitļi ir nulles, $\ldots$, vienpadsmitajā rindā pēdējie desmit (tātad visi) skaitļi ir nulles.

**(B)** Jau pierādīts, ka nevar būt vairāk par $10$ labām rindām. Sākot ar rindu

$8,\ 9,\ 6,\ 7,\ 4,\ 5,\ 2,\ 3,\ 0,\ 1$

pavisam iegūsim $10$ labas rindas:

$8,\ 9,\ 6,\ 7,\ 4,\ 5,\ 2,\ 3,\ 0,\ 1;$

$1,\ 0,\ 1,\ 0,\ 1,\ 0,\ 1,\ 0,\ 1,\ 0;$

$0,\ 4,\ 0,\ 3,\ 0,\ 2,\ 0,\ 1,\ 0,\ 0;$

$4,\ 0,\ 3,\ 0,\ 2,\ 0,\ 1,\ 0,\ 0,\ 0;$

$0,\ 3,\ 0,\ 2,\ 0,\ 1,\ 0,\ 0,\ 0,\ 0;$

$3,\ 0,\ 2,\ 0,\ 1,\ 0,\ 0,\ 0,\ 0,\ 0;$

$0,\ 2,\ 0,\ 1,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0;$

$2,\ 0,\ 1,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0;$

$0,\ 1,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0;$

$1,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0$.
