# <lo-sample/> LV.AMO.1982.4.1

Vai var novietot plaknē $5$ taisnes tā, lai katras divas no tām krustotos un kopā būtu tieši $6$ krustpunkti?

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

Jā, var. Viens no veidiem, kā to izdarīt, parādīts $9.1.$ zīmējumā.

![](LV.AMO.1982.4.1A.png){ width=200px }


# <lo-sample/> LV.AMO.1982.4.2

Dzīvoklis izvietots vienā stāvā. Starp katrām divām blakus telpām ir ne vairāk kā vienas durvis, un no katras telpas ne vairāk kā vienas durvis ved ārā no dzīvokļa. Pavisam dzīvoklī ir $12$ durvis.

Pierādiet, ka šāds dzīvoklis ar $4$ telpām nav iespējams.

Uzzīmējiet tāda dzīvokļa plānu, kurā ir $5$ taisnstūrveida telpas un kas apmierina minētos nosacījumus.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Dzīvoklis ar $5$ telpām var būt tāds, kāds parādīts $9.2.$ zīmējumā.

![](LV.AMO.1982.4.2A.png){ width=150px }

Pierādīsim, ka tāds dzīvoklis ar $4$ telpām, par kādu runāts uzdevuma nosacījumos, nav iespējams. Pieņemsim pretējo, ka tāds dzīvoklis ir iespējams. Apzīmēsim tā telpas ar $A$, $B$, $C$, $D$. Tad no vienas istabas otrā var vest ne vairāk kā $6$ durvis: $A-B$, $A-C$, $A-D$, $B-C$, $B-D$, $C-D$. Ne vairāk kā $4$ durvis ved ārā no dzīvokļa. Tātad dzīvoklī ir ne vairāk kā $10$ durvis, bet uzdevuma nosacījumā teikts, ka tajā ir $12$ durvis. Iegūtā pretruna parāda, ka mūsu pieņēmums ir nepareizs.


# <lo-sample/> LV.AMO.1982.4.3

Aizvietojiet zvaigznītes ar cipariem (katru zvaigznīti - ar citu ciparu) tā, lai iegūtu piecas pareizas vienādības:

$$\begin{matrix}
\ast-\ast=1\\
\ast-\ast=2\\
\ast-\ast=3\\
\ast-\ast=4\\
\ast-\ast=5
\end{matrix}$$

Pietiek parādīt vienu veidu, kā to izdarīt.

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

Viens no iespējamiem veidiem, kā to izdarīt, ir šāds:

$$\begin{matrix}
9-8=1\\
3-1=2\\
7-4=3\\
6-2=4\\
5-0=5
\end{matrix}$$


# <lo-sample/> LV.AMO.1982.4.4

$17.$ zīm. attēlotajā tabulā atļauts patvaļīgi apmainīt rindiņas savā starpā un kolonnas savā starpā (vienu un otru var darīt pamīšus un vairākas reizes). Pierādiet, ka nevar iegūt $18.$ zīm. attēloto tabulu.

![](LV.AMO.1982.4.4.png){ width=250px }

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

Izpildot norādītās operācijas nemainās krustiņu skaita sadalījums pa rindiņām. Pirmajā tabulā ir viena rindiņa ar $3$ krustiņiem un trīs rindiņas ar $2$ krustiņiem. Arī pēc patvaļīga skaita norādīto operāciju izpildes šī situācija nemainīsies, un otru tabulu iegūt nevarēs, jo tajā ir divas rindiņas ar trim krustiņiem un pa vienai ar diviem un vienu krustiņu.


# <lo-sample/> LV.AMO.1982.4.5

Parādiet, ka katru veselu pozitīvu skaitli no $10$ līdz $20$ var izsacīt kā $3x+4y$, kur $x$ un $y$ - kaut kādi veseli pozitīvi skaitļi vai $0$.

Pierādiet, ka šādā veidā var izsacīt arī visus veselos pozitīvos skaitļus, kas lielāki par $20$.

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

Viegli redzēt, ka $10=3\cdot 2+4\cdot 1$, $11=3\cdot 1+4\cdot 2$, $12=3\cdot 4+4\cdot 0$.

Ja šādā veidā ir izteikts skaitlis $n=3x+4y$, tad arī skaitli $n+3$ var izteikt prasītajā formā: $n+3=3(x+1)+4y$. Tā kā prasītajā veidā jau ir izteikti skaitļi $10$, $11$, $12$, tad arī visus turpmākos skaitļus var izteikt prasītajā formā, jo $13=10+3$, $14=11+3$, $15=12+3$, $16=13+3$, u.t.t.


# <lo-sample/> LV.AMO.1982.5.1

Plaknē doti divi kvadrāti. Pierādīt, ka noteikti var novilkt taisni, kas dala katra kvadrāta laukumu uz pusēm.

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

Ievērosim, ka katra taisne, kas iet caur kvadrāta centru, dala tā laukumu uz pusēm. Tāpēc taisne, kas iet caur abu kvadrātu centriem, dala uz pusēm gan viena, gan otra kvadrāta laukumu.


# <lo-sample/> LV.AMO.1982.5.2

Doti $8$ litri $75\%$ spirta šķīduma, $6$ litri $50\%$ spirta šķīduma un $20$ litri $25\%$ spirta šķīduma. Vai var pagatavot maisījumu, kurā būtu $22$ litri $55\%$ šķīduma?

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

Skaidrs, ka maisījumam būs vislielākā spirta koncentrācija, ja mēs izmantosim šķīdumus ar augstāko spirta koncentrāciju. Tā kā jāiegūst $22$ litri maisījuma, tad ņemsim visus $8$ litrus $75\%$ šķīduma, visus $6$ litrus $50\%$ šķīduma un $8$ litrus $25\%$ šķīduma. Kopā šķīdumā būs $\frac{3}{4} \cdot 8+\frac{1}{2} \cdot 6+\frac{1}{4} \cdot 8=11$ litri tīrā spirta, tātad būs iegūts $50\%$ spirta šķīdums. Augstāku spirta koncentrāciju $22$ litros šķīduma iegūt nevar, un tātad uzdevuma prasības nav izpildāmas.


# <lo-sample/> LV.AMO.1982.5.3

Četri draugi $A$, $B$, $C$ un $D$ spēlēja galda tenisu - dubultspēles. Vispirms $A$ un $B$ spēlēja pret $C$ un $D$, pēc tam $A$ un $C$ pret $B$ un $D$, pēc tam $A$ un $D$ pret $B$ un $C$.

Pierādīt, ka pēc visu spēļu nospēlēšanas var atrast vai nu tādu draugu, kas visas $3$ spēles uzvarējis, vai arī tādu draugu, kas visas $3$ spēles zaudējis.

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

Pieņemsim, ka spēlētājs $A$ nav ne uzvarējis, ne zaudējis visās spēlēs. Pieņemsim, ka viņam ir divas uzvaras (gadījumu ar vienu uzvaru aplūko analoģiski), un viņa pārinieki šajās spēlēs bija $B$ un $C$ (skaidrs, ka burtu izvēlei nav nozīmes). Tādā gadījumā $A$ un $B$ uzvarēja $C$ un $D$; $A$ un $C$ uzvarēja $B$ un $D$; $A$ un $D$ zaudēja $B$ un $C$. Kā redzam, $D$ ir zaudējis visās spēlēs. Prasītais pierādīts.


# <lo-sample/> LV.AMO.1982.5.4

Pierādiet, ka zvaigznītes nevar aizstāt ar cipariem (katru zvaigznīti ar citu ciparu) tā, lai iegūtu piecas pareizas vienādības:

$$\begin{matrix} \ast-\ast=1 \\ \ast-\ast=2 \\ \ast-\ast=3 \\ \ast-\ast=4 \\ \ast-\ast=6 \end{matrix}$$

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

Pieņemsim pretējo, ka zvaigznītes aizstātas ar cipariem tā, ka izpildās uzdevuma prasības:

$$\begin{matrix} a-b=1 \\ c-d=2 \\ e-f=3 \\ g-h=4 \\ i-j=6 \end{matrix}$$

Saskaitot šīs vienādības, iegūstam

$$(a+c+e+g+i)-(b+d+f+h+j)=16 \Leftrightarrow$$

$$(a+b+c+d+e+f+g+h+i+j)-2(b+d+f+h+j)=16 \Leftrightarrow$$

$$45-2(b+d+f+h+j)=16,$$

jo iekavās ierakstītie $10$ skaitļi faktiski ir visi cipari no $0$ līdz $9$. Taču pēdējā vienādība nav iespējama, jo kreisajā pusē uzrakstīts nepāra skaitlis, bet labajā - pāra skaitlis.


# <lo-sample/> LV.AMO.1982.5.5

Parādiet, ka kvadrātveida tabulā ar izmēriem $5 \times 5$ rūtiņas katrā rūtiņā var ierakstīt pa skaitlim tā, ka visu tabulā ierakstīto skaitļu summa būs pozitīva, bet katrā kvadrātā ar izmēriem $2 \times 2$ rūtiņas ierakstīto skaitļu summas būs negatīvas.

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

Iekrāsosim kvadrāta rūtiņas tā, kā parādīts $9.3.$ zīmējumā.

![](LV.AMO.1982.5.5A.png){ width=80px }

Katrā melnajā rūtiņā ierakstīsim skaitli $100$, bet katrā baltajā rūtiņā skaitli $-101$. Tad katrā kvadrātā ar izmēriem $2 \times 2$ skaitļu summa būs $2 \cdot 100-2 \cdot 101=-2<0$, bet visā kvadrātā ierakstīto skaitļu summa būs $13 \cdot 100-12 \cdot 101=88>0$. Uzdevuma prasības izpildītas.


# <lo-sample/> LV.AMO.1982.6.1

Trijstūra divu malu garumi ir $7$ cm un $13$ cm, bet trešās malas garums izsakās ar veselu skaitu centimetru.

Cik gara var būt trešā mala, ja skaitļi, kas izsaka centimetros tās garumu un visu malu garumu summu, abi ir pirmskaitļi?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Lai izpildītos trijstūra malu nevienādības, trešās malas garumam ir jābūt lielākam par $6$ un mazākam par $20$. Šajā intervālā pirmskaitļi ir $7$, $11$, $13$, $17$, $19$. Aprēķinot katram no šiem skaitļiem visu malu summu, redzam, ka tā ir pirmskaitlis tikai, ja trešās malas garums ir $11$ cm vai $17$ cm.


# <lo-sample/> LV.AMO.1982.6.2

Plaknē doti $6$ punkti, no kuriem nekādi trīs neatrodas uz vienas taisnes. Novilkt $9$ nogriežņus tā, ka katrs nogrieznis savieno divus no dotajiem punktiem un nevar atrast trijstūri, kam visas malas novilktas un visas virsotnes atrodas dotajos punktos.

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

To var izdarīt tā, kā parādīts 9.4. zīmējumā.

![](LV.AMO.1982.6.2A.png){ width=150px }


# <lo-sample/> LV.AMO.1982.6.3

Samainot vesela pozitīva skaitļa ciparus vietām, iegūst $3$ reizes lielāku skaitli. Pierādiet, ka iegūtais skaitlis dalās ar $27$.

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

Apzīmēsim doto skaitli ar $x$, bet pēc ciparu samainīšanas iegūto skaitli ar $y$. Pēc dotā $y=3x$. Tātad $y$ dalās ar $3$; tas nozīmē, ka $y$ ciparu summa dalās ar $3$. Bet skaitļu $x$ un $y$ ciparu summas ir vienādas; tātad arī $x$ ciparu summa un pats skaitlis dalās ar $3$. Tagad no vienādības $y=3x$ seko, ka $y$ dalās ar $9$; tātad arī $y$ ciparu summa dalās ar $9$, un skaitļa $x$ ciparu summa un pats skaitlis dalās ar $9$. Vēlreiz izmantojot vienādību $y=3x$ secinām, ka $y$ dalās ar $27$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.AMO.1982.6.4

Vienā pārgājienā zēnu bija $60\%$ no dalībnieku skaita, otrā - $75\%$. (Daži skolēni varbūt piedalījās abos pārgājienos.) Gada noslēgumā visi, kas piedalījušies kaut vienā pārgājienā, sapulcējās pie eglītes. Citu cilvēku pie eglītes nebija. Pierādiet, ka zēnu bija ne mazāk kā meiteņu. Vai var gadīties, ka zēnu pie eglītes bija tikpat, cik meiteņu.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim zēnu un meiteņu skaitu pirmajā pārgājienā ar $Z_1$ un $M_1$, otrajā pārgājienā ar $Z_2$ un $M_2$, bet pie eglītes ar $Z$ un $M$. Pēc dotā $M_1=\frac{2}{3}Z_1$ un $M_2=\frac{1}{3}Z_2$.

Tā kā pie eglītes bija tikai tās meitenes, kas piedalījās kaut vienā pārgājienā, tad $M \leq M_1+M_2$. Tā kā katrs zēns, kas piedalījās kaut vienā pārgājienā, bija pie eglītes, tad $Z_1 \leq Z$ un $Z_2 \leq Z$. Tāpēc

$$M \leq M_1+M_2=\frac{2}{3}Z_1+\frac{1}{3}Z_2 \leq \frac{2}{3}Z+\frac{1}{3}Z=Z,$$

kas arī bija jāpierāda.

Zēnu un meiteņu skaits pie eglītes var būt vienāds, ja pirmajā pārgājienā piedalījās $3n$ zēni un $2n$ meitenes, bet otrajā tie paši $3n$ zēni un citas $n$ meitenes.


# <lo-sample/> LV.AMO.1982.6.5

Dots, ka neviens no skaitļiem $a$, $b$, $c$, $d$, $e$, $f$, $g$, $h$, $i$ nav nulle;

**(A)** pierādiet, ka vismaz viens no skaitļiem $ab$, $bc$, $-ac$ ir negatīvs.

**(B)** pierādiet, ka vismaz viens no skaitļiem $aei$, $bfg$, $dhc$, $-gec$, $-bdi$, $-hfa$ ir negatīvs.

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

**(A)** Trīs aplūkojamo skaitļu reizinājums $(ab)(bc)(-ac)=-(abc)^2$ ir negatīvs skaitlis; tāpēc vismaz viens no reizinātājiem ir negatīvs.

**(B)** Sešu aplūkojamo skaitļu reizinājums $-(abcdefghi)^2$ ir negatīvs skaitlis; tāpēc vismaz viens no reizinātājiem ir negatīvs.


# <lo-sample/> LV.AMO.1982.7.1

Dots kubs. Novilktas visas taisnes, kas iet caur divām no kuba virsotnēm. Kāds ir lielākais taišņu skaits, ko no šīm taisnēm var izvēlēties tā, lai nekādas divas izvēlētās taisnes nebūtu paralēlas?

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

Aplūkosim kubu $ABCDEFGH$ ($ABCD$ - pamata plakne, $E$ atrodas virs $A$). Var izvēlēties lielākais $13$ taisnes, kas iet caur divām kuba virsotnēm un nav paralēlas savā starpā: $AB$, $AD$, $AE$, $AF$, $BE$, $AH$, $DE$, $AC$, $BD$, $AG$, $DF$, $CE$, $BH$. Pārbaudiet, ka starp šīm taisnēm nav paralēlu, un jebkura cita taisne, kas iet caur divām kuba virsotnēm, ir paralēla kādai no norādītajām.


# <lo-sample/> LV.AMO.1982.7.2

Neviens no skaitļiem $a$, $b$, $c$ nav $0$. Dots, ka
$$\frac{-a+b+c}{a}=\frac{a-b+c}{b}=\frac{a+b-c}{c}.$$
Pierādīt, ka vai nu $a+b+c=0$, vai arī $a=b=c$.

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

Pieskaitot visām trim izteiksmēm skaitli $2$, iegūsim
$$\frac{a+b+c}{a}=\frac{a+b+c}{b}=\frac{a+b+c}{c}.$$
Ja $a+b+c=0$, tad izpildās viena no uzdevuma formulējumā minētajām iespējām. Ja $a+b+c \neq 0$, tad, izdalot vienādības ar $a+b+c$, iegūsim $\frac{1}{a}=\frac{1}{b}=\frac{1}{c}$, no kurienes seko, ka $a=b=c$. Uzdevums atrisināts.


# <lo-sample/> LV.AMO.1982.7.3

Astoņi dažādi naturāli skaitļi visi mazāki par $2000$. Pierādīt, ka no tiem var izvēlēties divus tādus, kuru attiecība mazāka par $3$. (Apskatām lielākā skaitļa attiecību pret mazāko.)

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

Sakārtosim šos skaitļus augošā secībā $a<b<c<d<e<f<g<h$.

Pieņemsim pretējo, ka visas šo skaitļu attiecības ir ne mazākas par $3$. Tad $a \geq 1$; $b \geq 3$, jo $\frac{b}{a} \geq 3$; $c \geq 9$, jo $\frac{c}{b} \geq 3$; $d \geq 27$; $e \geq 81$; $f \geq 243$; $g \geq 729$; $h \geq 2187$. Pēdējā nevienādība ir pretrunā ar uzdevuma nosacījumiem, tātad mūsu pieņēmums ir nepareizs.


# <lo-sample/> LV.AMO.1982.7.4

Vai eksistē tāda funkcija $f(x)=ax+b$ ($a$ un $b$ - konstantes), ka vienlaicīgi izpildās nevienādības
$$|f(0)-1|<1,\ |f(1)-2|<1,\ |f(2)-7|<1?$$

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

Uzdevuma nosacījumus var pierakstīt šādi:
$$(1)\quad |b-1|<1,$$
$$(2)\quad |a+b-2|<1,$$
$$(3)\quad |2a+b-7|<1.$$
No pirmās nevienādības seko, ka $-1<b-1$; no trešās $-1<2a+b-7$. Saskaitīsim šīs nevienādības. Iegūstam $-2<2a+2b-8$, jeb $1<a+b-2$, bet tas ir pretrunā ar otro nevienādību. Tātad prasītā funkcija neeksistē.


# <lo-sample/> LV.AMO.1982.7.5

Dots, ka $m$ un $n$ - naturāli skaitļi un $m^2-n^2$ dalās ar $2$. Pierādīt, ka $m^2-n^2$ dalās ar $4$.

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

Dots, ka $m^2-n^2=(m+n)(m-n)$ dalās ar $2$. Tātad viens no skaitļiem $m+n$ un $m-n$ ir pāra skaitlis, bet tādā gadījumā arī otrs ir pāra skaitlis, jo šo skaitļu paritātes ir vienādas, bet divu pāra skaitļu reizinājums dalās ar $4$.


# <lo-sample/> LV.AMO.1982.8.1

Divi vienādi kvadrāti šķeļas. Pierādīt, ka taisne, kas iet caur abu kvadrātu centriem, dala uz pusēm kvadrātu kopējās daļas laukumu, ja viena pirmā kvadrāta mala ir paralēla vienai otrā kvadrāta malai.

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

Daļas, kādās dotā taisne sadala kvadrātu kopējo daļu, ir centrāli simetriskas; tātad to laukumi ir vienādi.


# <lo-sample/> LV.AMO.1982.8.2

Klases vakarā piedalījās $30$ skolēni, starp tiem $n$ meitenes $M_1$, $M_2$, $\ldots$, $M_n$. Meitene $M_1$ dejoja ar $5$ zēniem, $M_2$ - ar $6$ zēniem, $M_3$ - ar $7$ zēniem, $\ldots$, $M_n$ - ar visiem zēniem. Cik meiteņu un zēnu piedalījās klases vakarā?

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

No uzdevuma nosacījumiem izriet, ka meitene $M_n$ dejoja ar $n+4$ zēniem. Tātad klasē ir $n+4$ zēni. Iegūstam vienādību $n+(n+4)=30$; $n=13$. Tātad klasē ir $13$ meitenes un $17$ zēni.


# <lo-sample/> LV.AMO.1982.8.3

Trijstūra $ABC$ iekšpusē atrodas punkts $O$. Dots, ka visi trijstūri $AOB$, $BOC$, $COA$ ir vienādsānu trijstūri (nav zināms, kuras malas katrā trijstūrī ir vienādas). Pierādīt, ka $O$ ir trijstūrim $ABC$ apvilktās riņķa līnijas centrs.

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

No trim leņķiem $\angle AOB$, $\angle BOC$, $\angle COA$ vismaz divi ir plati, pretējā gadījumā tie nevarētu dot summu $360^{\circ}$. Tātad vismaz diviem no vienādsānu trijstūriem $AOB$, $BOC$, $COA$ punkts $O$ ir virsotnes leņķis. Pieņemsim, ka šie trijstūri ir $AOB$ un $BOC$. Tad $AO=BO=CO$, t.i., $O$ ir trijstūrim $ABC$ apvilktās riņķa līnijas centrs.


# <lo-sample/> LV.AMO.1982.8.4

Kvadrātveida tabula sastāv no $n \times n$ rūtiņām. Dažas rūtiņas atzīmētas tā, ka katrā rindā un katrā kolonnā atzīmētas tieši $2$ rūtiņas. Pierādīt, ka atzīmētās rūtiņas var izkrāsot divās krāsās tā, ka katrā rindā un katrā kolonnā sastopamas abas krāsas (katru rūtiņu krāso vienā krāsā).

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

Izvēlēsimies jebkuru atzīmēto rūtiņu $(r_1,k_1)$ (rūtiņa atrodas rindiņā $r_1$ un kolonnā $k_1$) un iekrāsosim to sarkanā krāsā. Pēc tam šajā rindiņā atradīsim otru atzīmēto rūtiņu $(r_1,k_2)$ un nokrāsosim to zilu. Kolonnā $k_2$ atradīsim otru atzīmēto rūtiņu $(r_2,k_2)$ un nokrāsosim to sarkanu. Turpināsim šo procesu, kamēr nenonāksim kādā rindiņā vai kolonnā, kuras rūtiņas jau bija iekrāsotas. Viegli redzēt, ka tā ir rindiņa $r_1$, jo pārējās rindiņās un kolonnās procesa gaitā tiek iekrāsotas abas atzīmētās rūtiņas. Tātad pēdējā rūtiņa, ko mēs iekrāsosim būs $(r_1,k_m)$, un mēs to iekrāsosim zilu.

Rezultātā tabulas rindiņās $r_1$, $r_2$, $\ldots$, $r_m$ un kolonnās $k_1$, $k_2$, $\ldots$, $k_m$ būs pareizi iekrāsotas visas atzīmētās rūtiņas. Izvēlēsimies tagad vēl neiekrāsotu atzīmēto rūtiņu un līdzīgā veidā aizkrāsosim nākošo ciklu. Tā turpināsim, kamēr būs nokrāsotas visas atzīmētās rūtiņas.


# <lo-sample/> LV.AMO.1982.8.5

Atrisināt vienādojumu sistēmu

$$\begin{cases} y(x+y)^2=9,\\ y(x^3-y^3)=7. \end{cases}$$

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

Atbilde: $x=2$, $y=1$.


# <lo-sample/> LV.AMO.1982.9.1

Kvadrātveida tabula sastāv no $5 \times 5$ kvadrātiskām rūtiņām. Parādiet, kā atzīmēt $16$ rūtiņu centrus tā, lai neviens atzīmētais centrs neatrastos tieši vidū starp citiem atzīmētajiem centriem. Pietiek uzrādīt vienu veidu, kā to izdarīt.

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

Viens no iespējamajiem atrisinājumiem parādīts $9.5.$ zīmējumā.

![](LV.AMO.1982.9.1A.png){ width=100px }


# <lo-sample/> LV.AMO.1982.9.2

Rūtiņu lapā tieši $25$ rūtiņas nokrāsotas melnā krāsā. Pierādīt, ka var atrast $7$ melnas rūtiņas tā, ka nekādām divām no šīm $7$ rūtiņām nav ne kopīgas malas, ne kopīgas virsotnes.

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

Sadalīsim visas rūtiņu lapas rūtiņas $4$ grupās tā, kā parādīts $9.6.$ zīmējumā (vienas grupas rūtiņas nokrāsotas vienādi).

![](LV.AMO.1982.9.2A.png){ width=100px }

No $25$ iekrāsotajām rūtiņām vismaz $7$ atradīsies vienā grupā (citādi to skaits nebūtu lielāks par $6 \cdot 4 = 24$). No zīmējuma redzams, ka vienas grupas rūtiņām nav kopīgu malu un virsotņu. Tātad varam izvēlēties šīs $7$ virsotnes no vienas grupas, un uzdevuma nosacījumi būs izpildīti.


# <lo-sample/> LV.AMO.1982.9.3

Apskatām tos $25$ vektorus, kas savieno regulāra $25$-stūra centrus ar tā virsotnēm. Kādu mazāko vektoru skaitu no tiem var izvēlēties tā, lai izraudzīto vektoru summa būtu nulles vektors?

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

No regulāra $25$-stūra virsotnēm var izvēlēties $5$, kas veido regulāru piecstūri. Velkot vektorus uz šīm virsotnēm, iegūsim $5$ vektorus, kuru summa ir nulles vektors. Mazāku vektoru skaitu izvēlēties nevar.


# <lo-sample/> LV.AMO.1982.9.4

Dots, ka $(x_n)$ ir augoša virkne. Zināms, ka $\lim_{n \to \infty}(x_{n+1}-x_n)=0$. Vai noteikti eksistē galīga robeža $\lim_{n \to \infty} x_n$?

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

Nē, ne noteikti.

Aplūkosim virkni $x_n=\underbrace{1+\frac{1}{2}+\frac{1}{2}+\frac{1}{4}+\frac{1}{4}+\frac{1}{4}+\frac{1}{4}+\frac{1}{8}+\cdots+\frac{1}{8}+\cdots}_{n}$. Redzams, ka tā ir augoša, $\lim_{n \to \infty}(x_{n+1}-x_n)=0$, bet tai neeksistē galīga robeža.


# <lo-sample/> LV.AMO.1982.9.5

Ar $P(x)$ apzīmēsim polinomu $P(x)=1 \cdot x^{1982}+2 \cdot x^{1981}+3 \cdot x^{1980}+\ldots+1981 \cdot x^2+1982 \cdot x+1983$. Pierādīt, ka eksistē bezgalīgi daudz tādu naturālu skaitļu $a_1$, $a_2$, $a_3,\ldots$, ka skaitļu $P(a_1)$, $P(a_2)$, $P(a_3),\ldots$ ciparu summas ir savā starpā vienādas.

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

Var izvēlēties, piemēram, šādus skaitļus $a_1=10^4$, $a_2=10^5$, $\ldots$, $a_n=10^{n-3}$, $\ldots$.

Tad visu skaitļu $P(a_k)$ ciparu summas būs vienādas ar $1+2+3+\ldots+1983$.


# <lo-sample/> LV.AMO.1982.10.1

Dots, ka $ABCD$ ir rombs, kas nav kvadrāts. Taisnstūra $MNKL$ mala $MN$ atrodas uz romba malas $BC$, bet mala $KL$ atrodas uz romba malas $AD$. Pierādīt, ka $MNKL$ nav kvadrāts.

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

Pieņemsim, ka $A$ ir romba $ABCD$ šaurā leņķa virsotne. Romba malu apzīmēsim ar $a$. No punktiem $B$ un $D$ vilksim perpendikulus $BR$ un $DS$ pret malām $AD$ un $BC$ (skat. 9.7. zīm.).

![](LV.AMO.1982.10.1A.png){ width=200px }

Tad $ML>AB-AR=AD-AR>KL$, un taisnstūris $MNKL$ nevar būt kvadrāts.


# <lo-sample/> LV.AMO.1982.10.2

$\alpha$, $\beta$ un $\gamma$ ir pirmā kvadranta leņķi.

**(A)** Dots, ka $\operatorname{tg}\alpha \cdot \operatorname{tg}\beta=1$. Kāda ir lielākā iespējamā $\sin\alpha \cdot \sin\beta$ vērtība?

**(B)** Dots, ka $\operatorname{tg}\alpha \cdot \operatorname{tg}\beta \cdot \operatorname{tg}\gamma=1$. Kāda ir lielākā iespējamā $\sin\alpha \cdot \sin\beta \cdot \sin\gamma$ vērtība?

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

Abu punktu atrisinājums seko no šāda vispārīga apgalvojuma: ja $\alpha_1$, $\alpha_2$, $\ldots$, $\alpha_n$ ir pirmā kvadranta leņķi, kam izpildās sakarība $\operatorname{tg}\alpha_1 \cdot \operatorname{tg}\alpha_2 \cdot \ldots \cdot \operatorname{tg}\alpha_n=1$, tad

$$\sin\alpha_1 \cdot \sin\alpha_2 \cdot \ldots \cdot \sin\alpha_n \leq \frac{1}{\sqrt{2^n}},$$

un vienādība izpildās tikai tad, kad $\alpha_1=\alpha_2=\ldots=\alpha_n=\frac{\pi}{4}$. Tiešām, pēc dotā

$$\sin\alpha_1 \cdot \sin\alpha_2 \cdot \ldots \cdot \sin\alpha_n=\sqrt{(\sin\alpha_1 \cdot \sin\alpha_2 \cdot \ldots \cdot \sin\alpha_n)^2}=$$

$$=\sqrt{(\sin\alpha_1 \cdot \sin\alpha_2 \cdot \ldots \cdot \sin\alpha_n)(\cos\alpha_1 \cdot \cos\alpha_2 \cdot \ldots \cdot \cos\alpha_n)}=$$

$$=\sqrt{\frac{1}{2^n}\sin2\alpha_1\sin2\alpha_2\cdot\ldots\cdot\sin2\alpha_n}\leq \frac{1}{\sqrt{2^n}},$$

pie tam vienādība izpildās tikai tad, kad $\sin2\alpha_k=1$, tātad $\alpha_k=\frac{\pi}{4}$.


# <lo-sample/> LV.AMO.1982.10.3

Plaknes $\alpha$ un $\beta$ nav paralēlas. Telpā atrodas līnija $t$, kuras ortogonālās projekcijas plaknēs $\alpha$ un $\beta$ abas ir taisnes. Vai $t$ noteikti ir taisne?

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

Nē, ne noteikti. Varam izvēlēties jebkuru līniju, kas atrodas plaknē, perpendikulārā plakņu $\alpha$ un $\beta$ šķēluma taisnei.


# <lo-sample/> LV.AMO.1982.10.4

Plaknē dots regulārs $6$-stūris, kura malas garums ir $1$. Izmantojot tikai lineālu, konstruēt taisnes nogriežņus, kuru garums ir

**(A)** $\sqrt{7}$;

**(B)** $8$;

**(C)** $\sqrt{19}$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructProcedure
* _questionType:B: QTY_ConstructProcedure
* _questionType:C: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izmantojot lineālu un doto regulāro sešstūri $ABCDEF$ var uzzīmēt plaknē regulāru trijstūru režģi (skat. 9.8. zīm.). Tad, izmantojot kosinusu teorēmu var pierādīt, ka $AK=8$, $AL=\sqrt{7}$, $AM=\sqrt{19}$.

![](LV.AMO.1982.10.4A.png){ width=250px }


# <lo-sample/> LV.AMO.1982.10.5

No skaitļiem $1;\ 2;\ \ldots;\ n$ izveidotas visas iespējamās virknes garumā $3$ (virknē var būt arī vienādi skaitļi). Katrai virknei atrodam tās mazāko elementu. Pierādīt, ka visu mazāko elementu summa ir $1^3+2^3+\ldots+n^3$.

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

Apzīmēsim ar $N(\geq k)$ virkņu skaitu, kuru mazākais elements ir $\geq k$. Tātad mums ir jāaprēķina summa $N(\geq n)+N(\geq n-1)+\ldots+N(\geq 1)$. Pamatojiet, ka $N(\geq n-i)=(i+1)^3$. Tad pierādāmā vienādība kļūst acīmredzama.


# <lo-sample/> LV.AMO.1982.11.1

Dots, ka $a$ un $b$ ir šauri leņķi un $\sin^2 a+\sin^2 b=\cos^2 a+\cos^2 b$. Pierādīt, ka $a+b=90^{\circ}$.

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

Doto vienādību var pārveidot formā

$$\cos(a+b)\cos(a-b)=0.$$

Tā kā šauriem leņķiem $a$ un $b$ vienādība $\cos(a-b)=0$ nav iespējama, tad izpildās vienādība $\cos(a+b)=0$. Šauriem leņķiem $a$ un $b$ tas iespējams tikai, ja $a+b=90^{\circ}$.


# <lo-sample/> LV.AMO.1982.11.2

Dots, ka $n$ ir naturāls skaitlis, kas, dalot ar $6$, dod atlikumu $1$. Pierādīt, ka $n^2-1$ dalās ar $24$.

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

Pēc dotā $n=6m+1$, $m$ - vesels skaitlis. Tad $n^2-1=12m(3m+1)$. Pierādāmais apgalvojums seko no tā, ka $m$ un $(3m+1)$ ir dažādas paritātes skaitļi; tātad to reizinājums dalās ar $2$.


# <lo-sample/> LV.AMO.1982.11.3

Apskatām tādu bezgalīgu kvadrātu virkni, kuru malu garumi ir $1;\frac{1}{2};\frac{1}{3};\ldots$. Pierādīt, ka pirmajā kvadrātā var ielikt visus pārējos kvadrātus bez savstarpējās pārklāšanās.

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

Doto vienības kvadrātu sadalīsim joslās ar augstumiem $\frac{1}{2},\frac{1}{4},\ldots,\frac{1}{2^n},\ldots$.

Kvadrātus ar malu garumiem no $\frac{1}{2^k}$ līdz $\frac{1}{2^{k+1}-1}$ ievietosim joslā, kuras platums ir $\frac{1}{2^k}$. Jāpierāda, ka atbilstošajā joslā šie kvadrāti var novietoties.


# <lo-sample/> LV.AMO.1982.11.4

Vai eksistē tādi naturāli skaitļi $n$ un $m$, ka $\sqrt{n}+\sqrt{n+1}<m<\sqrt{4n+2}$?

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

Pieņemsim pretējo, ka šādi skaitļi eksistē. Tad, kāpinot doto nevienādību kvadrātā, iegūstam

$$n+2\sqrt{n(n+1)}+n+1<m^2<4n+2.$$

No šejienes, ņemot vērā, ka $\sqrt{n(n+1)}>n$, seko nevienādības

$$4n+1<m^2<4n+2,$$

taču starp diviem pēc kārtas sekojošiem skaitļiem $4n+1$ un $4n+2$ nevar atrasties vesels skaitlis $m^2$. Iegūtā pretruna pierāda uzdevuma apgalvojumu.


# <lo-sample/> LV.AMO.1982.11.5

Trijstūra piramīdā $SABC$ pamats $ABC$ ir regulārs trijstūris. Bez tam dots, ka $\angle SAB=\angle SBC=\angle SCA$. Pierādīt, ka piramīda ir regulāra.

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

Apgalvojumu pierāda aplūkojot piramīdas izklājumu plaknē.
