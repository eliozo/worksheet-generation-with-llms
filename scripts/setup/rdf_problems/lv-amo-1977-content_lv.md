# <lo-sample/> LV.AMO.1977.7.1

Atrisināt nevienādību $\frac{(7-x)(x+5)}{x-3}>0$.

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

Atbilde: $x \in (-\infty,-5)\cup(3,7)$.


# <lo-sample/> LV.AMO.1977.7.2

Uz papīra lapas uzzīmēts šaurleņķa trijstūris. Vienai no malām atzīmēts viduspunkts. Kā, lietojot cirkuli un lineālu, konstruēt augstumu pret abām pārējām malām? Cirkuli drīkst lietot tikai vienu reizi.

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

Dots trijstūris $ABC$ un malas $AB$ viduspunkts $M$. Velkam riņķa līniju ar centru punktā $M$ un rādiusu $MA$. Šīs riņķa līnijas krustpunktus ar malām $AC$ un $BC$ apzīmēsim ar $K$ un $L$. Tad $BK$ un $AL$ ir trijstūra $ABC$ augstumi, jo $\angle AKB$ un $\angle ALB$ balstās uz novilktās riņķa līnijas diametru.


# <lo-sample/> LV.AMO.1977.7.3

Par kādu naturālu skaitli zināms tikai tas, ka tajā ir vairāk par vienu ciparu. Pierādīt, ka šī skaitļa ciparu reizinājums ir mazāks par pašu skaitli.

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

Aplūkosim skaitli $A=\overline{a_1a_2\ldots a_n}$. Tad

$$a_1\cdot a_2\cdot \ldots \cdot a_n \leq a_1\cdot 9\cdot \ldots \cdot 9 < a_1\cdot 10^{n-1}=\overline{a_10\ldots 0}\leq \overline{a_1a_2\ldots a_n}=A,$$

kas arī bija jāpierāda.


# <lo-sample/> LV.AMO.1977.7.4

Jānim pieder akmeņu kolekcija. Zināms, ka neviens akmens nesver vairāk par $500$ gramiem. Bez tam zināms, ka, jebkurā veidā sadalot kolekciju divās daļās, vismaz viena no šīm daļām nesver vairāk par $500$ gramiem. Kāds ir lielākais iespējamais Jāņa kolekcijas kopējais svars?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim akmeņu svarus ar $s_1$, $s_2$, $\ldots$, $s_k$. Ņemsim vienā kaudzē akmeņus $s_1$, $s_2$, $\ldots$, $s_m$ tā, lai $s_1+s_2+\ldots+s_{m-1}\leq 500$ g, bet $s_1+s_2+\ldots+s_m>500$ g. Tad no uzdevuma nosacījumiem seko, ka $s_{m+1}+\ldots+s_k\leq 500$ g. Visu akmeņu kopējais svars $s_1+s_2+\ldots+s_k=(s_1+s_2+\ldots+s_{m-1})+s_m+(s_{m+1}+\ldots+s_k)\leq 500+500+500=1500$ g.

Kolekcija ar svaru $1500$ g ir iespējama; tajā ir trīs akmeņi ar svaru $500$ g katrs.


# <lo-sample/> LV.AMO.1977.7.5

Vai var uzzīmēt tādu slēgtu lauztu līniju, kas katru savu posmu krusto tieši $1$ reizi un kurai ir

**(A)** $6$ posmi,

**(B)** $1976$ posmi,

**(C)** $1977$ posmi?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A), (B)** Slēgtas lauztas līnijas ar $6$ un $1976$ posmiem attēlotas 4.1. zīmējumā.

![](LV.AMO.1977.7.5A.png){ width=450px }

**(C)** Līnija ar $1977$ posmiem neeksistē. Līnijai jāsatur pāra skaits posmu, jo visus posmus var sadalīt pa pāriem (tie kuri krustojas savā starpā).


# <lo-sample/> LV.AMO.1977.8.1

Skaitļi $x$, $y$, $z$ veido ģeometrisko progresiju. Skaitļi $z-1$, $y$, $x$ veido aritmētisko progresiju. Skaitļi $x$, $y$, $3x$ arī veido aritmētisku progresiju. Aprēķināt $x$, $y$, $z$.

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

No uzdevuma nosacījumiem seko vienādības

$$\begin{cases} y^2=xz,\\ 2y=x+z-1,\\ y^2=x\cdot 3x. \end{cases}$$

No šejienes $z=3x$, $y=\sqrt{3}x$, $2\sqrt{3}x=4x-1$, $x=\frac{1}{4-2\sqrt{3}}$.

Atbilde: $x=\frac{1}{4-2\sqrt{3}}$, $y=\frac{\sqrt{3}}{4-2\sqrt{3}}$, $z=\frac{3}{4-2\sqrt{3}}$.


# <lo-sample/> LV.AMO.1977.8.2

Plaknē dots punkts $P$ un taisne $k$. Atrast visu to taišņu $t$ kopu, kurām piemīt īpašība: pagriežot taisni $t$ ap punktu $P$ par leņķi $\alpha$ un pagriešanas rezultātā iegūto taisni atspoguļojot simetriski attiecībā pret $k$, iegūst taisni, kas paralēla taisnei $t$.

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

Tās ir taisnes, kas veido ar taisni $k$ leņķi $\frac{\alpha}{2}$.


# <lo-sample/> LV.AMO.1977.8.3

Dots šaurs leņķis. Starp tā malām doti divi punkti. Izmantojot cirkuli un lineālu, konstruēt vienādsānu trijstūri, kura pamats atrodas uz vienas leņķa malas, virsotne pieder pie otras leņķa malas, bet katrs no diviem dotajiem punktiem pieder pie savas trijstūra sānu malas.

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

Dots leņķis $\angle KOL=\alpha$ un punkti $N$ un $M$. Konstruēsim punktu $N_1$, kas simetrisks punktam $N$ pret taisni $OK$; $CH\perp OB$. Tad

$$\angle N_1CM=2\angle OCH=2(90^{\circ}-\alpha)=180^{\circ}-2\alpha,$$

un punktu $C$ atrod kā riņķa līnijas loka (tie ir punkti, no kuriem dotais nogrieznis $MN_1$ redzams dotajā leņķī $180^{\circ}-2\alpha$) un taisnes $OK$ krustpunktu. Velkot taisnes $CN$ un $CM$, atrodam to krustpunktus $A$ un $B$ ar taisni $OL$. $ABC$ ir meklētais trijstūris.

![](LV.AMO.1977.8.3A.png){ width=250px }


# <lo-sample/> LV.AMO.1977.8.4

Plakne nokrāsota $3$ dažādās krāsās tā, ka katrs punkts nokrāsots vienā un tikai vienā krāsā. Pierādīt, ka šajā plaknē var atrast tādu taisnleņķa trijstūri, kura visas virsotnes ir nokrāsotas vienā un tajā pašā krāsā.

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

Izvēlēsimies $3$ punktus $A$, $B$, $C$, kas atrodas uz vienas taisnes un nokrāsoti vienā (teiksim $1$.) krāsā un vilksim trīs taisnes, kas iet caur šiem punktiem perpendikulāri $AB$. Ja uz kādas no šīm taisnēm atrodas punkts $D$, kas nokrāsots $1$. krāsā, tad veidojas taisnleņķa trijstūris ar $1$. krāsas virsotnēm.

Pretējā gadījumā uz šīm taisnēm ir tikai $2$. un $3$. krāsas punkti. Uz vienas no šīm taisnēm (skat. $4.3$. zīm.) izvēlēsimies punktus $M$ un $N$, kas nokrāsoti vienā (teiksim $2$.) krāsā. Caur šiem punktiem vilksim taisnes paralēli $AB$; tās krusto pārējās taisnes punktos $P$, $Q$, $R$ un $S$. Ja kāds no punktiem $P$, $Q$, $R$, $S$ ir nokrāsots $2$. krāsā, tad veidojas taisnleņķa trijstūris ar $2$. krāsas virsotnēm. Pretējā gadījumā $PQR$ ir taisnleņķa trijstūris ar $3$. krāsas virsotnēm.

![](LV.AMO.1977.8.4A.png){ width=200px }


# <lo-sample/> LV.AMO.1977.8.5

Uzzīmēt Dekarta taisnleņķa koordinātu sistēmā to punktu kopu, kuru koordinātas apmierina sakarību

$$0\leq \left[1{,}5\left\{\frac{x-1}{3}\right\}\right]+2\left[\frac{x+1}{3}\right]-y\leq 3\left[1{,}5\left\{\frac{x-1}{3}\right\}\right]+1.$$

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

Prasītā punktu kopa attēlota $4.4$. zīmējumā

![](LV.AMO.1977.8.5A.png){ width=250px }


# <lo-sample/> LV.AMO.1977.9.1

Cik ir tādu septiņciparu skaitļu, kas dalās ar $4$ un kuru decimālajā pierakstā nav ciparu $4$ un $8$?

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

Šāda $7$-ciparu skaitļa pirmais cipars var būt jebkurš no cipariem $1,\ 2,\ 3,\ 5,\ 6,\ 7,\ 9$ ($7$ iespējas); otrais, trešais, ceturtais, piektais - jebkurš no cipariem $0,\ 1,\ 2,\ 3,\ 5,\ 6,\ 7,\ 9$ ($8$ iespējas). Lai skaitlis dalītos ar $4$, pēdējos divus ciparus var izvēlēties $13$ veidos: $00,\ 20,\ 60,\ 12,\ 16,\ 32,\ 36,\ 52,\ 56,\ 72,\ 76,\ 92,\ 96$.

Pavisam kopā ir $7 \cdot 8^4 \cdot 13$ šādi skaitļi.


# <lo-sample/> LV.AMO.1977.9.2

Dots šaurs leņķis. Starp tā malām doti divi punkti. Izmantojot cirkuli un lineālu, konstruēt vienādsānu trijstūri, kura pamats atrodas uz vienas leņķa malas, virsotne pieder pie otras leņķa malas, bet katrs no diviem dotajiem punktiem pieder pie savas trijstūra sānu malas.

<small>

* questionType:
* domain:
* sameAs: LV.AMO.1977.8.3
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Dots leņķis $\angle KOL=\alpha$ un punkti $N$ un $M$. Konstruēsim punktu $N_1$, kas simetrisks punktam $N$ pret taisni $OK$; $CH\perp OB$. Tad

$$\angle N_1CM=2\angle OCH=2(90^{\circ}-\alpha)=180^{\circ}-2\alpha,$$

un punktu $C$ atrod kā riņķa līnijas loka (tie ir punkti, no kuriem dotais nogrieznis $MN_1$ redzams dotajā leņķī $180^{\circ}-2\alpha$) un taisnes $OK$ krustpunktu. Velkot taisnes $CN$ un $CM$, atrodam to krustpunktus $A$ un $B$ ar taisni $OL$. $ABC$ ir meklētais trijstūris.

![](LV.AMO.1977.8.3A.png){ width=250px }


# <lo-sample/> LV.AMO.1977.9.3

Divas riņķa līnijas pieskaras viena otrai ārēji, un abas iekšēji pieskaras trešajai. Visu trīs riņķa līniju centri atrodas uz vienas taisnes $k$. Novilkta vēl ceturtā riņķa līnija, kas pieskaras visām trim dotajām riņķa līnijām. Tās centrs atrodas no taisnes $k$ attālumā $a$. Atrast šīs riņķa līnijas rādiusu.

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

Riņķa rādiuss ir $\frac{a}{3}$.


# <lo-sample/> LV.AMO.1977.9.4

Ar kādām parametra $a$ vērtībām nevienādību sistēmas

$$\begin{cases} x^2+6x+a+7 \leq 0, \\ x^2+4x+7 \leq 4a \end{cases}$$

atrisinājumi veido uz skaitļu ass nogriezni, kas nav īsāks par $1$?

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

Atbilde: $a=1$.


# <lo-sample/> LV.AMO.1977.9.5

Šaha galdiņa rūtiņās no kreisās uz labo pusi, no augšas uz apakšu ierakstīti skaitļi no $1$ līdz $64$. Pēc tam dažās rūtiņās skaitļiem priekšā novietoja $"-$" zīmi tā, ka katrā horizontālē un katrā vertikālē bija $4$ pozitīvi un $4$ negatīvi skaitļi. Pierādīt, ka tagad visu ierakstīto skaitļu summa ir $0$.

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

Virs tabulas kolonām ierakstīsim skaitļus $1,\ 2,\ 3,\ 4,\ 5,\ 6,\ 7,\ 8$, bet blakus katrai rindiņai skaitļus $0,\ 8,\ 16,\ 24,\ 32,\ 40,\ 48,\ 56$. Katrā rūtiņā ir ierakstīta šo skaitļu summa, kas ierakstīti vienā kolonā un vienā rindiņā ar izvēlēto rūtiņu.

Aprēķinot summu ar ierakstītajām zīmēm, katrs no šiem skaitļiem tiks pieskaitīts tikpat reižu cik atņemts; tātad summā būs nulle.


# <lo-sample/> LV.AMO.1977.10.1

Dotas trīs riņķa līnijas, kas visas krustojas vienā punktā $A$. Otrās un trešās riņķa līnijas centri atrodas uz pirmās riņķa līnijas. Pierādīt, ka otrās riņķa līnijas centrs, otrās un trešās riņķa līnijas krustpunkts, kas nav $A$, un pirmās un trešās riņķa līnijas krustpunkts, kas nav $A$, atrodas uz vienas taisnes.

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

Pierādījumā jāizmanto teorēma par ievilktajiem leņķiem.


# <lo-sample/> LV.AMO.1977.10.2

Atrisināt rēbusu sistēmu (zīm.), ja zināms, ka vienādiem burtiem atbilst vienādi cipari, bet dažādiem līdzskaņiem - dažādi cipari.

![](LV.AMO.1977.10.2.png){ width=500px }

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

Atbilde: $A=0$, $E=1$, $I=2$, $P=2$, $T=3$, $O=4$, $N=4$, $L=5$, $K=6$, $S=8$.


# <lo-sample/> LV.AMO.1977.10.3

Vai funkcijas $f=\frac{\sin x}{1+\sqrt{2}\sin^2 x}$ un $g=\frac{\sin x}{1+\sin^2\left(\sqrt{2}x\right)}$ ir periodiskas? Apgalvojumus pamatot.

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

Funkcija $f$ ir periodiska ar periodu $2\pi$; funkcija $g$ nav periodiska.


# <lo-sample/> LV.AMO.1977.10.4

Plakne nokrāsota $3$ dažādās krāsās tā, ka katrs punkts nokrāsots vienā un tikai vienā krāsā. Pierādīt, ka šajā plaknē var atrast tādu taisnleņķa trijstūri, kura visas virsotnes ir nokrāsotas vienā un tajā pašā krāsā.

<small>

* questionType:
* domain:
* sameAs: LV.AMO.1977.8.4
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izvēlēsimies $3$ punktus $A$, $B$, $C$, kas atrodas uz vienas taisnes un nokrāsoti vienā (teiksim $1$.) krāsā un vilksim trīs taisnes, kas iet caur šiem punktiem perpendikulāri $AB$. Ja uz kādas no šīm taisnēm atrodas punkts $D$, kas nokrāsots $1$. krāsā, tad veidojas taisnleņķa trijstūris ar $1$. krāsas virsotnēm.

Pretējā gadījumā uz šīm taisnēm ir tikai $2$. un $3$. krāsas punkti. Uz vienas no šīm taisnēm (skat. $4.3$. zīm.) izvēlēsimies punktus $M$ un $N$, kas nokrāsoti vienā (teiksim $2$.) krāsā. Caur šiem punktiem vilksim taisnes paralēli $AB$; tās krusto pārējās taisnes punktos $P$, $Q$, $R$ un $S$. Ja kāds no punktiem $P$, $Q$, $R$, $S$ ir nokrāsots $2$. krāsā, tad veidojas taisnleņķa trijstūris ar $2$. krāsas virsotnēm. Pretējā gadījumā $PQR$ ir taisnleņķa trijstūris ar $3$. krāsas virsotnēm.

![](LV.AMO.1977.8.4A.png){ width=200px }



# <lo-sample/> LV.AMO.1977.10.5

Kāda valsts izveidota okeānā uz $1977$ salām. No dažām salām uz dažām citām iet satiksmes kuģi; katrs pārbrauciens ilgst vienu dienu. Turklāt no katras salas var aizbraukt uz katru citu salu (varbūt vairākās dienās). Valstī dzīvo detektīvs un laupītājs, un katrs no viņiem vienmēr zina, kur atrodas otrs. Pierādīt, ka detektīvs var noķert laupītāju, ja detektīvs brauc katru dienu, bet laupītājs svētdienās atpūšas.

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

Pieņemsim, ka detektīvs dotajā momentā atrodas uz salas $A$, bet laupītājs uz salas $B$. Tad sākumā viņam jāpārbrauc uz salu $B$, bet pēc tam jāturpina laupītāja maršruts. Tā kā laupītājs katru svētdienu atpūšas, tad katru nedēļu detektīvs viņam tuvosies par vienu pārbraucienu un rezultātā kādā svētdienā nonāks uz salas, kurā atrodas laupītājs.


# <lo-sample/> LV.AMO.1977.11.1

Atrisināt vienādojumu sistēmu
$$\begin{cases}\sin x+\sin y=1,\\ \cos x+\cos y=\sqrt{3}.\end{cases}$$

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

Kāpinot kvadrātā dotās vienādības un summējot, iegūstam vienādību
$$2\sin x\sin y+2\cos x\cos y+2=4,\text{ jeb }\cos(x-y)=1.$$

Tātad $x=y+2\pi k$, un $\sin x=\sin y$, $\cos x=\cos y$. Rezultātā iegūstam vienādības $\sin x=\sin y=\frac{1}{2}$, $\cos x=\cos y=\frac{\sqrt{3}}{2}$.

Atbilde: $x=\frac{\pi}{6}+\pi k,\ y=\frac{\pi}{6}+\pi m,\ k,m\in Z$.


# <lo-sample/> LV.AMO.1977.11.2

Dota rindiņa, kas sastāv no $12$ rūtiņām (2. zīm.). Divi spēlētāji pēc kārtas ieraksta pa ciparam jebkurā vienā vēl neaizņemtā rūtiņā. Tas, kas izdara gājienus kā otrais, grib, lai iegūtais divpadsmitciparu skaitlis dalītos ar $77$. Vai viņš to var panākt?

![](LV.AMO.1977.11.2.png){ width=250px }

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

Otrais spēlētājs to var panākt. Viņš ievēro, ka skaitlis $1001$ dalās ar $77$, un tāpēc visas rūtiņas sadala pāros (ar vienādiem burtiem apzīmējot viena pāra rūtiņas) šādā veidā $a\ b\ c\ a\ b\ c\ d\ e\ f\ d\ e\ f$. Katru reizi, kad pirmais spēlētājs ieraksta kādā rūtiņā ciparu, viņš rūtiņā ar tādu pašu apzīmējumu ieraksta to pašu ciparu, ko ierakstīja pirmais spēlētājs. Rezultātā viņš panāk, ka uzrakstīts skaitlis $\overline{abcabcdefdef}$, kurš dalās ar $1001$, tātad arī ar $77$.


# <lo-sample/> LV.AMO.1977.11.3

Trijstūra piramīdā divas šķērsas šķautnes ir savstarpēji perpendikulāras. To garumi ir $a$ un $b$, bet to kopējā perpendikulāra garums ir $c$. Piramīdā ievilkts kubs tā, ka uz katras piramīdas skaldnes atrodas pa divām kuba virsotnēm. Aprēķināt kuba šķautnes garumu.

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

Kuba šķautnes garums ir $\frac{abc}{ab+ac+bc}$. Pamēģiniet attēlot pareizu zīmējumu!


# <lo-sample/> LV.AMO.1977.11.4

Dota koka lode, cirkulis un lineāls. Kā konstruēt uz papīra nogriezni, kura garums ir vienāds ar lodes rādiusa garumu? Uz lodes virsmas drīkst vilkt riņķus un mērīt ar cirkuli, bet ar lineālu tur nedrīkst darīt neko.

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

Uz lodes izvēlēsimies divus punktus $A$ un $B$ un novilksim divas riņķa līnijas. Pirmo ar centru punktā $A$ un rādiusu $r=AB$, otro ar centru punktā $B$ un rādiusu $r$. Tās krustojas punktos $C$ un $D$. Mums ir jākonstruē ap piramīdu $ABCD$ apvilktās sfēras rādiuss.

Ar $M$ apzīmēsim nogriežņa $AB$ viduspunktu un aplūkosim plakni $CMDO$ ($O$ ir lodes centrs). Plaknē konstruēsim trijstūri $CMD$; attālumu $CD$ izmēra uz lodes, $CM=MD$ atrod kā regulāra trijstūra $ABC$ (ar malu $r$) augstumu (skat. 4.5. zīm.). Tālāk atzīmējam punktus $K$ un $L$ (trijstūru $ABC$ un $ABD$ centri), kas dala nogriežņus $MC$ un $MD$ attiecībā $1:2$. Velkam perpendikulu pret $CM$ punktā $K$ un perpendikulu pret $MD$ punktā $L$. Šo perpendikulu krustpunkts ir punkts $O$. Lodes rādiuss ir nogrieznis $OC$.

![](LV.AMO.1977.11.4A.png){ width=200px }


# <lo-sample/> LV.AMO.1977.11.5

Dots, ka $a$, $b$ un $c$ ir nenegatīvi skaitļi un $a+b+c=1$. Pierādīt, ka $a^2b+b^2c+c^2a\leq \frac{4}{27}$.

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

Aplūkosim doto izteiksmi $a^2b+b^2c+c^2a$. Var pierādīt, ka, ja mazākais no skaitļiem $a$, $b$, $c$ nav $0$, tad dotās izteiksmes vērtību var palielināt. Tātad var uzskatīt, ka $a=0$ un $b+c=1$. Mums ir jāpierāda, ka $b^2c\leq \frac{4}{27}$. Uzrakstīsim nevienādību starp vidējo aritmētisko un vidējo ģeometrisko skaitļiem $b$, $b$ un $2c$. Iegūsim
$$\sqrt[3]{2b^2c}\leq \frac{b+b+2c}{3},\text{ jeb }2b^2c\leq \left(\frac{2}{3}\right)^3(b+c)^3=\frac{8}{27}.$$

Tātad $b^2c\leq \frac{4}{27}$, un prasītais pierādīts.
