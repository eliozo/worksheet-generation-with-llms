# <lo-sample/> LV.TST.1985.8_9.1

Dots, ka $a$ un $b$ ir racionāli skaitļi, pie tam $a\ne0$. Pierādīt, ka var atrast tādus četrus racionālus skaitļus (starp tiem var būt arī vienādi), kuru summa ir $a$, bet reizinājums ir $b$.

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

Ja $b=0$, der skaitļi $x_1=a$, $x_2=x_3=x_4=0$.

Ja $b\ne0$ un $b\ne1$, der skaitļi $x$, $-bx$, $\frac{1}{x}$, $-\frac{1}{x}$, kur $x=\frac{a}{1-b}$.

Ja $b=1$, der skaitļi $-\frac{a}{3}$, $\frac{4a}{3}$, $\frac{3}{2a}$, $-\frac{3}{2a}$.


# <lo-sample/> LV.TST.1985.8_9.2

Cik kvadrātos var sagriezt kvadrātu?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kvadrātu var sagriezt četros, sešos, septiņos un astoņos kvadrātos. Gadījumi $n=6,7,8$ parādīti 35.6. zīmējumā.

![](LV.TST.1985.8_9.2A.png){ width=300px }

35.6. zīm.

Ja kvadrātu var sagriezt $k$ kvadrātos, tad to var sagriezt arī $k+3$ kvadrātos, vienu no $k$ kvadrātiem sagriežot četros. No tā seko, ka kvadrātu var sagriezt $n$ kvadrātos jebkuram naturālam $n\ge6$.

Atsevišķi jāpierāda, ka kvadrātu nevar sagriezt $2$, $3$ un $5$ kvadrātos.


# <lo-sample/> LV.TST.1985.8_9.3

Pierādīt, ka katru naturālu skaitli, kas lielāks par $17$, var izsacīt kā triju tādu naturālu skaitļu summu, no kuriem katriem diviem lielākais kopīgais dalītājs ir $1$.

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

Pāra skaitļus izsaka šādi:  
$6k=2+3+(6k-5)$,  
$6k+2=3+4+(6k-5)$,  
$6k+4=2+3+(6k-1)$.

Nepāra skaitļus izsaka šādi:  
$12k+1=(6k-7)+(6k-1)+9$,  
$12k+3=(6k-1)+(6k+1)+3$,  
$12k+5=(6k-5)+(6k+1)+9$,  
$12k+7=(6k+5)+(6k-1)+3$,  
$12k+9=(6k-1)+(6k+1)+9$,  
$12k+11=(6k+1)+(6k+7)+3$.

Viegli pārbaudīt, ka jebkuru divu skaitļu, kuri ierakstīti summās, lielākais kopīgais dalītājs ir $1$.


# <lo-sample/> LV.TST.1985.8_9.4

Izliektā piecstūrī $ABCDE$ apzīmējam ar $A_1$, $B_1$, $C_1$, $D_1$, $E_1$ attiecīgi diagonāļu $EB$, $AC$, $BD$, $CE$, $DA$ viduspunktus. Dots, ka taisnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ krustojas punktā $O$. Pierādīt, ka arī taisne $EE_1$ iet caur punktu $O$.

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

Vispirms jāpierāda lemma.

*Lemma.* Pieņemsim, ka $M$ ir trijstūra $ABC$ malas $BC$ viduspunkts, bet $O$ – patvaļīgs leņķa $BAC$ iekšējs punkts. Punkts $O$ atrodas uz stara $AM$ tad un tikai tad, kad

$$S_{ABO}=S_{ACO}.$$

Izmantojot lemmu, no dotā seko, ka

$$S_{OAE}=S_{OBA}=S_{OBC}=S_{ODC}=S_{ODE}.$$

No vienādības $S_{OAE}=S_{ODE}$ seko, ka $O$ pieder staram $EE_1$. Ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1985.8_9.5

Funkcijas $f(x)$ argumenta $x$ vērtības var būt naturāli skaitļi $1; 2; 3; \ldots$, bet $f(x)$ vērtības ir nenegatīvi veseli skaitļi. Dots, ka $f(2)=0$, $f(3)>0$, $f(9999)=3333$. Bez tam dots, ka katriem diviem naturāliem skaitļiem $m$ un $n$ (varbūt $m=n$) izteiksmes $f(m+n)-f(n)-f(m)$ vērtība ir $0$ vai $1$. Aprēķināt $f(1985)$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No dotā $f(2)-f(1)-f(1)\in\{0,1\}$. Tā kā $f(2)=0$ un $f(1)\ge 0$, tad $f(1)=0$. No īpašībām $f(3)-f(2)-f(1)\in\{0,1\}$ un $f(3)>0$ seko, ka $f(3)=1$.

No vienādības $f(n+1)-f(n)-f(1)\in\{0,1\}$ seko, ka $f(n)$ ir nedilstoša funkcija.

Tā kā $f(n+3)-f(n)-f(3)\in\{0,1\}$ un $f(3)=1$, tad $f(n+3)\ge f(n)+1$.

No šīs nevienādības seko, ka $f(3k)\ge k$, tātad arī $f(9999)\ge 3333$.

Vienādība $f(9999)=3333$ var izpildīties tikai, ja $f(3k)=k$ visiem $k\le 3333$.

Tāpēc $661\le f(661\cdot 3)\le f(1985)\le f(662\cdot 3)=662$.

Ja $f(1985)=662$, tad $f(1985\cdot 3)\ge f(1985\cdot 2)+f(1985)\ge 3\cdot f(1985)=1986$ — pretruna, jo $f(1985\cdot 3)=1986$.

Tātad $f(1985)=661$.


# <lo-sample/> LV.TST.1985.10.1

Regulārs trijstūris $S$ pilnīgi pārklāts ar pieciem mazākiem vienādiem regulāriem trijstūriem (mazie trijstūri varbūt pārsedz arī kādu plaknes daļu ārpus $S$). Pierādīt, ka $S$ var pārklāt ar četriem tāda paša izmēra regulāriem trijstūriem.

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

Aplūkosim regulāru trijstūri $ABC$ ar malas garumu $2a$. Aplūkosim $6$ punktus – trijstūra virsotnes un tā malu viduspunktus. No $5$ dotajiem trijstūriem vismaz vienam ir jāpārklāj divi no atzīmētajiem punktiem. Tā kā attālums starp atzīmētajiem punktiem ir ne mazāks par $a$, tad pārklājošo trijstūru malas garums ir ne mazāks par $a$. Novel­kot trijstūra $ABC$ viduslīnijas, tas sadalās $4$ regulāros trijstūros ar malas garumu $a$. Tātad trijstūri $ABC$ var pārklāt ar $4$ trijstūriem, kuru malas garums ir ne mazāks kā $a$.


# <lo-sample/> LV.TST.1985.10.2

Skaitļu virkni $(x_n)$ veido šādi:

**(A)** $x_1 = 1$;

**(B)** ja $k \ge 1$, tad $x_{k+1}$ ir skaitļa $1985 \cdot x_k$ ciparu summa.

Pierādīt, ka, sākot no kādas vietas, virkne $(x_n)$ kļūst periodiska.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka visi virknes locekļi ir mazāki par $100$. Tiešām, ja $x_n<100$, tad skaitlim $1985\cdot x_n$ ir ne vairāk par $6$ cipariem, un tā ciparu summa $x_{n+1}$ nepārsniedz $9\cdot 6<100$. Tātad no kādas vietas virkne kļūs periodiska.


# <lo-sample/> LV.TST.1985.10.3

Trīs vienādas riņķa līnijas krustojas viena punktā $O$. Trijstūra $ABC$ malas katra pieskaras divām riņķa līnijām (35.4. zīm.). Pierādīt, ka trijstūrī $ABC$ ievilktās riņķa līnijas centrs, trijstūrim $ABC$ apvilktās riņķa līnijas centrs un punkts $O$ atrodas uz vienas taisnes.

![](LV.TST.1985.10.3.png){ width=150px }

35.4. zīm.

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

Apzīmēsim ievilktās riņķa līnijas centru ar $I$, apvilktās riņķa līnijas centru ar $Q$, bet trīs doto riņķu centrus ar $O_1,O_2,O_3$ (skat. 35.7. zīm.). Tad $O_1O_2\parallel AB$, $O_1O_3\parallel AC$, $O_2O_3\parallel BC$.

Tātad trijstūri $ABC$ un $O_1O_2O_3$ ir homotētiski; homotētijas centrs ir $I$, jo caur $I$ iet trijstūra $ABC$ bisektrises $AO_1$, $BO_2$ un $CO_3$. Homotētijā trijstūra atbilstošie punkti attēlojas par atbilstošajiem. Tātad $O$ attēlojas par $Q$ (jo $O$ ir trijstūra $O_1O_2O_3$ apvilktās riņķa līnijas centrs). Tā kā homotētijā ar centru punktā $I$ punkts $O$ attēlojas par $Q$, tad punkti $I$, $O$, $Q$ atrodas uz vienas taisnes.

![](LV.TST.1985.10.3A.png){ width=150px }

35.7. zīm.


# <lo-sample/> LV.TST.1985.10.4

Trīs draugi nopirkuši torti. Katram no viņiem ir savs ieskats par dažādu tortes daļu vērtību; domas ir tik dažādas, ka izsacīt atsevišķu daļu vērtību ar vienotu kritēriju, piemēram, naudā, nav iespējams.  
Kā viņiem sadalīt torti, lai katrs uzskatītu, ka neviens cits nav saņēmis vērtīgāku daļu nekā viņš?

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

Vispirms parādīsim, kā $2$ draugi $A$ un $B$ var sadalīt torti divās daļās. $A$ sadala torti divās (pēc viņa uzskatiem) vienādās daļās; pēc tam $B$ izvēlas to daļu, kura pēc viņa uzskatiem ir vērtīgāka.

Tālāk gan $A$, gan $B$ sadala savu tortes daļu $3$ (pēc viņu uzskatiem) vienādās daļās un katrs atļauj $C$ izvēlēties vienu no tām. Tagad katrs no draugiem uzskatīs, ka saņēmis ne sliktāku daļu kā pārējie.


# <lo-sample/> LV.TST.1985.10.5

Dots, ka $p$, $q$ un $r$ ir pozitīvi skaitļi un $p + q + r = 1$. Pierādīt nevienādību $(1 - p^5)^5 + (1 - q^5)^5 + (1 - r^5)^5 > 2$.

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

Aplūkosim tabulu.

| $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|
| $5$ | $1$ | $2$ | $3$ | $4$ |
| $4$ | $5$ | $1$ | $2$ | $3$ |
| $3$ | $4$ | $5$ | $1$ | $2$ |
| $2$ | $3$ | $4$ | $5$ | $1$ |

Par tabulas diagonālēm sauksim rūtiņu kopas, kurās ierakstīts viens skaitlis.

Tabulas katru rūtiņu nokrāsosim vienā no trim krāsām: baltā – ar varbūtību $p$, melnā – ar varbūtību $q$, sarkanā – ar varbūtību $r$. Tad

$p^5$ ir varbūtība, ka viena fiksēta rindiņa ir pilnīgi balta;

$1-p^5$ ir varbūtība, ka viena fiksēta rindiņa nav pilnīgi balta;

**(A)** $\left(1-\left(1-p^5\right)^5\right)$ ir varbūtība, ka kāda no tabulas rindiņām ir pilnīgi balta;

**(B)** $\left(1-\left(1-q^5\right)^5\right)$ ir varbūtība, ka kāda no tabulas kolonām ir pilnīgi melna;

**(C)** $\left(1-\left(1-r^5\right)^5\right)$ ir varbūtība, ka kāda no tabulas diagonālēm ir pilnīgi sarkana.

Notikumi **(A)**, **(B)**, **(C)** ir nesavienojami, tāpēc to varbūtību summa ir mazāka par $1$ (jo var arī neiestāties neviens no tiem). Summējot iegūstam prasīto nevienādību.


# <lo-sample/> LV.TST.1985.11.1

Kā piešķirt skaitļiem $x_1; x_2; x_3; \ldots; x_{1985}$ vērtības $1; 2; 3; \ldots; 1985$ (katram skaitlim – citu vērtību) tā, lai izteiksmes $x_1 \cdot x_2 + x_2 \cdot x_3 + x_3 \cdot x_4 + \cdots + x_{1984} \cdot x_{1985} + x_{1985} \cdot x_1$ vērtība būtu lielākā iespējamā?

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

Skaitļi jāsakārto šādi: $1$, $2$, $4$, $6$, $\ldots$, $1984$, $1985$, $1983$, $\ldots$, $7$, $5$, $3$ (vai arī tos cikliski pārbīdot). To pierāda ar optimizācijas metodi, t.i., jebkuram citam skaitļu sakārtojumam norādām, kā, pārkārtojot skaitļus vietām, dotās summas vērtību palielināt.


# <lo-sample/> LV.TST.1985.11.2

Pierādīt, ka eksistē $1985$ pēc kārtas ņemti naturāli skaitļi, no kuriem neviens nav naturāla skaitļa pakāpe, augstāka par pirmo.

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

No ķīniešu teorēmas seko, ka eksistē tāds skaitlis $M$, kurš, dalot ar $p_i^2$, dod atlikumu $p_i-i$ ($p_i$ -- $i$-tais pirmskaitlis), $i=1,2,3,\ldots,1985$. Tad skaitlis $M+i$ dalās ar $p_i$, bet nedalās ar $p_i^2$, tātad nav naturāla skaitļa pakāpe ar kāpinātāju, kas lielāks par $1$. Tātad skaitļi $M+1,M+2,\ldots,M+1985$ apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.TST.1985.11.3

Ziedu pilsētā ir $25$ dārziņi; tie ir kvadrāti ar izmēriem $1 \cdot 1$ un kopā veido lielu kvadrātu ar izmēriem $5 \cdot 5$. Dārziņi jāpiešķir $25$ rūķīšiem. Katrs no viņiem sastrīdējušies ar ne vairāk kā trim. Pierādīt, ka dārziņus var piešķirt tā, lai nekādiem diviem rūķīšiem, kas sastrīdējušies, nebūtu piešķirti dārziņi ar kopēju malu.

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

Norunāsim celt starp diviem zemes gabaliem sētu, ja tie piešķirti rūķīšiem, kuri sastrīdējušies. Vispirms piešķirsim rūķīšiem zemes gabalus kā pagadās. Pierādīsim šādu apgalvojumu: ja ir uzcelta kāda sēta $\alpha$, kas atdala $A$ un $B$ zemes gabalus, tad $B$ var apmainīt savu zemes gabalu ar citu rūķīti tā, ka sētu $\alpha$ var nojaukt, bet jaunas nav jāceļ.

Lai to varētu izdarīt, pietiekams, lai izpildītos šādi četri nosacījumi: rūķītis, ar kuru mainās $B$,

**(A)** nav $A$,

**(B)** nav sastrīdējies ne ar vienu no tiem, kam pašreiz ir kopēja robeža ar $B$,

**(C)** pašreiz neaizņem zemes gabalu, kam ir kopēja robeža ar $A$,

**(D)** pašreiz neaizņem zemes gabalu, kam ir kopēja robeža ar citu no rūķīšiem, kas sastrīdējušies ar $B$.

Ievērosim, ka

**(A)** nosacījumu varētu neapmierināt $1$ rūķītis;

**(B)** nosacījumu varētu neapmierināt $12$ rūķīši;

**(C)** nosacījumu varētu neapmierināt $4$ rūķīši;

**(D)** nosacījumu varētu neapmierināt $4\cdot2$ rūķīši.

Pie tam **(B)** un **(C)** nosacījumus neapmierina pats $B$. Tātad kaut vienu nosacījumu neapmierina ne vairāk kā $1+12+4+8-1=24$ rūķīši. Tā kā pavisam ir $25$ rūķīši, tad eksistē tāds rūķītis, kurš var apmierināt visus nosacījumus. Ar to arī $B$ mainās. Pakāpeniski izdarot šādas maiņas, tiek nojauktas visas sētas.


# <lo-sample/> LV.TST.1985.11.4

Sfērā, kuras rādiuss ir $1$, ievilkta trijstūra piramīda; sfēras centrs atrodas piramīdas iekšpusē. Pierādīt, ka piramīdas šķautņu garumu summa ir lielāka par $6$.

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

Apzīmēsim ar $\vec{e}_1, \vec{e}_2, \vec{e}_3, \vec{e}_4$ vienības vektorus, kas savieno sfēras centru ar piramīdas virsotnēm. Izmantojot vektoru algebru, pierādām nevienādību $|\vec{e}_1+\vec{e}_2+\vec{e}_3+\vec{e}_4|<2$, no kuras viegli iegūt prasīto nevienādību.


# <lo-sample/> LV.TST.1985.11.5

Skaitļu virkni $\left(x_n\right)$ veido pēc likuma $x_1=1$; $x_{n+1}=x_n+\frac{1}{x_n}$. Pierādīt, ka

**(A)** šī virkne ir neierobežota;

**(B)** $x_{1000}>44$;

**(C)** $\lim_{n \to \infty}\frac{x_n}{\sqrt{n}}=\sqrt{2}$.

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

**(A)** Skaidrs, ka virkne ir augoša. Ja tā būtu ierobežota, tad pēc Veijerštrāsa teorēmas tai eksistētu robeža $c$. Pārejot dotajā vienādībā uz robežu, mēs iegūtu vienādību $c=c+\frac{1}{c}\Leftrightarrow \frac{1}{c}=0$, bet tas nav iespējams.

**(B)** Tā kā $x_{n+1}^2=x_n^2+2+\frac{1}{x_n^2}>x_n^2+2$, tad $x_2^2>3, x_3^2>5, x_4^2>7, \ldots, x_{1000}^2>1999$ un $x_{1000}>\sqrt{1999}>44$.

**(C)** <!-- TODO: atrisinājums nav atrasts -->
