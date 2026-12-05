# <lo-sample/> LV.NOL.1987.4.1

Kvadrāts sastāv no $4 \cdot 4$ vienādām rūtiņām.

Kā šo kvadrātu var sagriezt četrās vienādās daļās tā, lai griezumi ietu pa rūtiņu līnijām?

Atrodiet visas iespējas un pierādiet, ka citu bez Jūsu atrastajām nav.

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

No četrām rūtiņām var izveidot šādas figūras (skat. 37.3. zīm.).

![](LV.NOL.1987.4.1A.png){ width=350px }

37.3. zīm.

Kvadrātu var sagriezt pirmo četru veidu figūrās (skat. 37.4. zīm.).

![](LV.NOL.1987.4.1B.png){ width=350px }

37.4. zīm.

Viegli redzēt, ka piektā veida figūrās kvadrātu sagriezt nevar.


# <lo-sample/> LV.NOL.1987.4.2

Aprēķināt izteiksmes $683957 \cdot 46025 + 316043 \cdot 46026$ vērtību.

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

Pakāpeniski pārveidojot iegūstam

$$
\begin{aligned}
683957 \cdot 46025 + 316043 \cdot 46026 &= \\
683957 \cdot 46025 + 316043 \cdot 46025 + 316043 &= \\
46025 \cdot (683957 + 316043) + 316043 &= \\
46025 \cdot 1000000 + 316043 &= 46025316043.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1987.4.3

Skaitlis $1987$ jāizsaka, neizmantojot neko citu kā vien iekavas, aritmētisko darbību zīmes un trijniekus.

**(A)** Kā to var izdarīt? (Pietiek parādīt vienu piemēru.)

**(B)** Vai to var izdarīt, izmantojot ne vairāk kā $10$ trijniekus?

**(C)** Vai to var izdarīt, izmantojot cik patīk daudz trijnieku, bet neizmantojot dalīšanas zīmi?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $\underbrace{\frac{3}{3}+\frac{3}{3}+\frac{3}{3}+\cdots+\frac{3}{3}+\frac{3}{3}}_{1987\ \text{reizes}}=1987$;

**(B)** $333 \cdot 3 \cdot \left(3-\frac{3}{3}\right)-\frac{33}{3}=1987$;

**(C)** Nē, nevar. Neizmantojot dalīšanas zīmes, mēs varam iegūt tikai skaitļus, kas dalās ar $3$, bet $1987$ ar $3$ nedalās.


# <lo-sample/> LV.NOL.1987.4.4

Doti kaut kādi $4$ dažādi cipari, starp kuriem nav nulles. Pierādīt, ka no tiem var izveidot divus dažādus četrciparu skaitļus (katrs skaitlis satur visus dotos skaitļus) tā, ka abu izveidoto skaitļu starpība nepārsniedz $18$.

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

Uzrakstīsim ciparus augošā secībā $a<b<c<d$. Tā kā

$$
d-a=(b-a)+(c-b)+(d-c)\le 9-1=8,
$$

tad viena no starpībām iekavās nepārsniedz $2$. Apzīmēsim šos skaitļus ar $x$ un $y$ ($x<y$), bet pārējos ar $z$ un $t$. Tad

$$
\overline{ztyx}-\overline{ztxy}=\overline{yx}-\overline{xy}=(10y+x)-(10x+y)=9\cdot(y-x)\le 18.
$$


# <lo-sample/> LV.NOL.1987.4.5

Inta izcepa $n$ apaļas pankūkas; tās visas bija dažāda izmēra. Pankūkas kaut kā tika saliktas uz divām pannām, uz katras kolonnā viena virs otras.

Ar vienu gājienu atļauts paņemt no vienas pankūku kolonnas kaut kādu augšējo daļu (varbūt visu kolonnu) un tādā pašā kārtībā pārcelt uz otru pannu virsū tur jau esošajai kolonnai.

Pierādīt, ka ar $2n - 1$ gājieniem noteikti var panākt, lai visas pankūkas atrastos uz vienas pannas, pie tam apakšā -- pati lielākā, virs tās -- otra lielākā, utt., pašā augšā vismazākā pankūka.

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

Ar pirmo gājienu visas pankūkas saliekam uz pirmo pannu.

Ar otro gājienu uz otro pannu pārceļam tik daudz pankūku, lai apakšējā no tām būtu vislielākā.

Ar trešo gājienu visas pankūkas, izņemot lielāko, pārceļam no otrās pannas uz pirmo.

Ar ceturto gājienu uz otro pannu pārceļam tik daudz pankūku, lai apakšējā no tām būtu otrā lielākā.

Turpinot šo procesu, ar $4.$ un $5.$ gājienu novietosies pareizā secībā divas pankūkas, utt.

Ar $2n-4$ un $2n-3$ gājienu jau pareizi būs novietotas $n-2$ pankūkas.

Protams, ka atlikušās divas pankūkas var pārnest uz otro pannu vai nu vienā gājienā (ja tās saliktas pareizā secībā), vai divos gājienos.


# <lo-sample/> LV.NOL.1987.5.1

Kvadrāts sastāv no $5\cdot 5$ rūtiņām. Atzīmēt daļu no tām tā, lai katrai no $25$ rūtiņām būtu atzīmēts pāra skaits kaimiņa rūtiņu (divas rūtiņas sauc par kaimiņiem, ja tām ir kopīga mala). Pietiek uzrādīt vienu veidu, kā to izdarīt.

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

To var izdarīt, piemēram, kā parādīts 37.5. zīmējumā.

![](LV.NOL.1987.5.1A.png){ width=150px }

37.5. zīm.


# <lo-sample/> LV.NOL.1987.5.2

Katrā no $10$ kastēm atrodas smalkais cukurs. No cukura, kas atrodas vienā kastē, var veidot cukura paciņas pa $1\ \mathrm{kg}$ katra; ja kastē paliek pāri cukurs, no kura nevar izveidot pilnu paciņu, tad šo cukuru citādi izmantot nedrīkst.  
Zināms, ka no katras kastes var izveidot $10$ pilnas paciņas cukura. Cik paciņas var izveidot, ja visu cukuru vispirms saber vienā kastē? Atrodiet visas iespējas un pamatojiet, ka citu nav.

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

Var būt jebkurš skaitlis no $100$ līdz $109$. Šos piemērus dod gadījumi, kad katrā kastē ir $10$ kg, $10{,}1$ kg, $10{,}2$ kg, …, $10{,}9$ kg cukura.

Vairāk par $109$ paciņām iegūt nevar, jo katrā kastē ir mazāk par $11$ kg cukura; tātad kopā ir mazāk par $110$ kg cukura.


# <lo-sample/> LV.NOL.1987.5.3

Uz koordinātu taisnes atzīmēti $5$ nogriežņi. To labie galapunkti ir $8$, $3\frac{1}{2}$, $7$, $6\frac{1}{2}$, $5$, bet kreisie $0$, $-2$, $2$, $4$, $3$ (nav zināms, kurš kreisais galapunkts atbilst kuram labajam).  
Vai var būt, ka visu nogriežņu garumu summa ir $24$?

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

Nē, nevar. Neatkarīgi no tā, kādi nogriežņi izvēlēti, to garumu summu var aprēķināt šādi. Nogriežņa garums ir starpība starp labā galapunkta koordināti un kreisā punkta koordināti. Summējot šos lielumus, katrs labais galapunkts summā tieši vienu reizi ieies ar zīmi "$+$", bet katrs kreisais -- ar zīmi "$-$". Tāpēc visu nogriežņu summa būs vienmēr vienāda ar
$$(8+3\frac{1}{2}+7+6\frac{1}{2}+5)-(0+(-2)+2+4+3)=23.$$


# <lo-sample/> LV.NOL.1987.5.4

Atrast $1987$ veselus pozitīvus skaitļus, kuru summa vienāda ar to reizinājumu; starp skaitļiem drīkst būt arī vienādi.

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

Tādus skaitļus var izvēlēties, piemēram, šādi:

$\underbrace{1,1,\ldots,1}_{1985},2,1987.$

Gan to summa, gan reizinājums ir vienādi ar $2\cdot 1987$.


# <lo-sample/> LV.NOL.1987.5.5

Spēles laukums ir lenta, kas sadalīta $1987$ kvadrātos (skat. 37.1. zīm.).

![](LV.NOL.1987.5.5.png){ width=250px }

37.1. zīm.

Spēlē izmanto $2$ vai $3$ kauliņus. Divi spēlētāji pēc kārtas izdara pa gājienam. Ar vienu gājienu var vai nu uzlikt jebkurā brīvā rūtiņā kauliņu, kas vēl nav nolikts, vai arī pabīdīt jebkuru jau izliktu kauliņu uz pirmo brīvo rūtiņu pa labi (varbūt pārceļot pāri vienam vai diviem kauliņiem).  
Tas, kam nav iespējams izdarīt gājienu, zaudē.  
Kas uzvar pareizi spēlējot -- tas, kas izdara pirmo gājienu, vai tas, kas izdara otro gājienu? Atrisināt uzdevumu, ja tiek spēlēts ar

**(A)** diviem kauliņiem,

**(B)** trim kauliņiem.

Uzrādiet, kā jāspēlē, lai uzvarētu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideWinner
* _questionType:B: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Šajā gadījumā uzvar otrais spēlētājs. Kad pirmais spēlētājs novietojis kauliņu, otrais saskaita, cik brīvu rūtiņu ir pa labi no tā. Šķiro trīs gadījumus:

1) $2$ rūtiņas,

2) nepāra skaits rūtiņu,

3) pāra skaits rūtiņu (izņemot $2$).

1) Otrais spēlētājs otro kauliņu novieto blakus pa kreisi pirmā spēlētāja novietotajam kauliņam.

2) Otrais spēlētājs savu kauliņu novieto uz pēdējās rūtiņas.

3) Otrais spēlētājs savu kauliņu novieto uz priekšpēdējās rūtiņas.

Viegli pārbaudīt, ka visos gadījumos gājienu pietrūks pirmajam spēlētājam.

**(B)** Šajā gadījumā uzvar pirmais spēlētājs. Pirmo kauliņu viņš novieto pašā pēdējā rūtiņā un tālāk rīkojas tā, it kā būtu otrais spēlētājs spēlē ar diviem kauliņiem.


# <lo-sample/> LV.NOL.1987.6.1

Kvadrāts sastāv no $5 \times 5$ rūtiņām. Atzīmēt tajā $10$ rūtiņas tā, lai $5$ rindiņās, $5$ kolonnās un abās diagonālēs būtu atzīmētas tieši $2$ rūtiņas. Pietiek uzrādīt vienu veidu, kā to izdarīt.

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

Skat. 37.6. zīm.

![](LV.NOL.1987.6.1A.png){ width=150px }

37.6. zīm.


# <lo-sample/> LV.NOL.1987.6.2

Uzzīmēt $8$ taisnes tā, lai tām būtu tieši $13$ krustpunkti. Pietiek uzrādīt vienu veidu, kā to izdarīt.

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

Piemēram, tā, kā parādīts 37.7. zīm.

![](LV.NOL.1987.6.2A.png){ width=150px }

37.7. zīm.


# <lo-sample/> LV.NOL.1987.6.3

Koordinātu plaknē uzzīmēti funkciju $y=x+2$ un $y=-3x+10$ grafiki; tie sadala plakni $4$ daļās. Vai punkti $A\left(1\frac{9}{10},4\frac{2}{5}\right)$ un $B\left(2\frac{1}{10},4\frac{1}{20}\right)$ pieder vienai vai dažādām daļām?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Norādītie punkti pieder dažādām plaknes daļām.

Tā kā $4\frac{1}{10}<2\frac{1}{10}+2$, tad $B$ atrodas zem pirmās taisnes; līdzīgi no nevienādības $4\frac{2}{5}>1\frac{9}{10}+2$ seko, ka punkts $A$ atrodas virs pirmās taisnes; tātad punkti atrodas dažādās plaknes daļās.


# <lo-sample/> LV.NOL.1987.6.4

Sniegbaltīte dažus veselus skaitļus uzskata par laimīgiem. Pie tam zināms, ka starp katriem desmit pēc kārtas ņemtiem veseliem skaitļiem vismaz viens ir laimīgs. Pierādīt, ka eksistē tādi $4$ dažādi veseli laimīgi skaitļi $a$, $b$, $c$ un $d$, ka $a+b=c+d$.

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

Intervālā no $1$ līdz $1000$ atrodas vismaz $100$ laimīgie skaitļi; apzīmēsim tos ar $a_1<a_2<\cdots<a_{100}$. Aplūkosim starpības $a_2-a_1,\ a_4-a_3,\ \ldots,\ a_{100}-a_{99}$. Tā kā šo starpību ir $50$, bet tās var pieņemt tikai $9$ vērtības, tad būs vismaz divas vienādas. No vienādības $a_i-a_{i-1}=a_k-a_{k-1}$ seko prasītā vienādība $a_i+a_{k-1}=a_k+a_{i-1}$.


# <lo-sample/> LV.NOL.1987.6.5

Uz tāfeles uzrakstīts skaitlis $16$. Tam pieskaita viņa ciparu summu un rezultātu uzraksta sākotnējā skaitļa vietā. Ar iegūto rezultātu dara to pašu utt. Uz tāfeles pakāpeniski parādās skaitļi

$$16 \to 23 \to 28 \to 38 \to 49 \to 62 \to 70 \to 77 \to \cdots.$$

Vai uz tāfeles kādreiz parādīsies skaitlis $198519861987$?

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

Skaitļa $198519861987$ šajā virknē nebūs.

Atzīmēsim, ka skaitļa ciparu summa dod tādu pašu atlikumu kā pats skaitlis. Tagad uzrakstīsim aplūkojamo virkni pēc moduļa $3$ (tātad atlikumus, ko dod skaitlis, dalot ar $3$). Iegūstam virkni $1,2,1,2,\ldots$; tā ir periodiska un tajā nav atlikuma $0$. Bet skaitlis $198519861987$ dod atlikumu $0$, dalot ar $3$.


# <lo-sample/> LV.NOL.1987.7.1

Atrisināt vienādojumu

$$\frac{(2x-4)(x-3)}{x-2}=0.$$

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

$x=3$.


# <lo-sample/> LV.NOL.1987.7.2

Aprēķināt izteiksmes vērtību:

$$1987\frac{3}{11}\cdot 1988\frac{3}{11}-1986\frac{3}{11}\cdot 1989\frac{3}{11}.$$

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

Apzīmējam $1986\frac{3}{11}=x$. Tad izteiksmes vērtība ir vienāda ar

$$(x+1)(x+2)-x(x+3)=(x^2+3x+2)-(x^2+3x)=2.$$


# <lo-sample/> LV.NOL.1987.7.3

Kvadrāta $ABCD$ iekšpusē atrodas punkts $M$.

Pierādīt, ka $MA^2+MC^2=MB^2+MD^2$.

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

Novelkam $RT\parallel AD$ un $KL\parallel AB$ (skat. 37.8. zīm.).

![](LV.NOL.1987.7.3A.png){ width=200px }

37.8. zīm.

Tad, izmantojot Pitagora teorēmu, iegūstam prasīto:

$$AM^2+CM^2=(LM^2+RM^2)+(KM^2+TM^2)=$$
$$(RM^2+KM^2)+(LM^2+TM^2)=MB^2+DM^2.$$


# <lo-sample/> LV.NOL.1987.7.4

Vai eksistē izliekts piecstūris, kura malu un diagonāļu garumi centimetros izsakās ar skaitļiem $2; 3; 5; 7; 8; 9; 10; 11; 13; 15$?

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

Tāds piecstūris neeksistē.

Aplūkosim punktus $A$ un $B$, starp kuriem attālums ir $2$. Ir trīs trijstūri, kuri satur šos punktus. To malu garumu starpība ir mazāka par $2$ -- tātad vienāda ar $1$, jo visi dotie skaitļi ir veseli.

Šādi pāri ir $(2, 3)$, $(7, 8)$, $(8, 9)$, $(9, 10)$, $(10, 11)$. Pāri $(2, 3)$ izmantot nevar, jo skaitlis $2$ jau izmantots. No atlikušajiem $4$ pāriem nevar izvēlēties trīs pārus bez kopīgiem skaitļiem, jo trīs pāriem ar atšķirīgiem malu garumiem būtu jāsatur $6$ skaitļus, bet skaitļu ir tikai $5$.


# <lo-sample/> LV.NOL.1987.7.5

Smaragda pilsētā šaha spēlē izmanto arī īpašu figūru "zaķītis". Ar vienu gājienu "zaķītis" var pārvietoties vai nu par vienu lauciņu uz augšu vai par vienu lauciņu pa labi, vai arī pa vienu lauciņu uz leju un pa kreisi (skat. 37.2. zīm.).

![](LV.NOL.1987.7.5.png){ width=100px }

37.2. zīm.

Vai zaķītis var apstaigāt visas $64$ šaha galdiņa rūtiņas tā, lai katrā pabūtu tieši vienu reizi un ar pēdējo gājienu atgrieztos sākumpozīcijā?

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

Šaha dēli iekrāsosim trīs krāsās: baltā, pelēkā un melnā, kā parādīts 37.9. zīmējumā:

![](LV.NOL.1987.7.5A.png){ width=150px }

37.9. zīm.

Ievērosim, ka zaķītis var pārvietoties no baltā lauciņa tikai uz pelēko, no pelēkā -- tikai uz melno, no melnā -- tikai uz balto. Tātad pēc $3n$ gājieniem tas atradīsies sākotnējās krāsas lauciņā. Kopā tam jāizdara $64$ gājieni; $63$-ajā gājienā tas atradīsies sākuma krāsas lauciņā, bet $64$-ajā gājienā viņš būs citas krāsas lauciņā un nevar nonākt sākotnējā lauciņā.


# <lo-sample/> LV.NOL.1987.8.1

Trijstūrī $ABC$ novilkta mediāna $AM$. Uz tās ņemts tāds punkts $K$, ka $AK:KM=1:2$. Taisne $BK$ krusto malu $AC$ punktā $L$. Atrast attiecību $AL:LC$ (skat. 37.1. zīm.).

![](LV.NOL.1987.8.1.png){ width=250px }

37.1.zīm.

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

Aplūkosim 37.4. zīmējumu.

![](LV.NOL.1987.8.1A.png){ width=250px }

37.4.zīm.

Novelkam $MR \parallel BL$. No Talesa teorēmas seko vienādības

$$
\begin{aligned}
\frac{AL}{LR}&=\frac{AK}{KM}=\frac{1}{2},\\
\frac{LR}{RC}&=\frac{BM}{MC}=1 \quad \Rightarrow \quad LC=2\cdot LR \quad \Rightarrow\\
\frac{AL}{LC}&=\frac{AL}{2\cdot LR}=\frac{1}{4}.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1987.8.2

Desmit bezgalīgas augošas aritmētiskas progresijas katra sastāv no naturāliem skaitļiem. Pirmais loceklis tām visām ir viens un tas pats skaitlis. Pierādīt, ka ir bezgalīgi daudzi naturāli skaitļi, katrs no kuriem sastopams visās progresijās.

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

Ja pirmais progresiju loceklis ir $a$, bet diferences $d_1,d_2,\ldots,d_{10}$, tad visām progresijām pieder skaitļi $a+n\cdot \operatorname{MKD}(d_1,d_2,\ldots,d_{10})$.


# <lo-sample/> LV.NOL.1987.8.3

Trijstūrī $ABC$ punkts $M$ ir malas $BC$ viduspunkts. Pierādīt, ka pastāv vienādība
$$
AM=\frac{1}{2}\sqrt{2\cdot(AB^2+AC^2)-BC^2}.
$$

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

Papildinām trijstūri $ABC$ līdz paralelogramam $ABDC$ (skat. 37.5. zīm.).

![](LV.NOL.1987.8.3A.png){ width=300px }

37.5. zīm.

Tad $AD=2AM$, un no kosīnusu teorēmas seko vienādības
$$
\begin{aligned}
BC^2&=AB^2+AC^2-2AB\cdot AC\cdot \cos \angle BAC\\
AD^2&=AC^2+CD^2-2AC\cdot CD\cdot \cos \angle ACD.
\end{aligned}
$$
Saskaitot šīs vienādības un ievērojot, ka $AB=CD$ un $\cos \angle BAC=-\cos \angle ACD$, iegūstam
$$
BC^2+4AM^2=2\cdot\left(AB^2+AC^2\right),
$$
no kurienes seko vajadzīgais.


# <lo-sample/> LV.NOL.1987.8.4

Dots, ka $a^2+ab+ac<0$. Pierādīt, ka $b^2>4ac$.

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

Apskatām kvadrātfunkciju $f(x)=cx^2+bx+a$. Tad $f(0)=a$ un $f(1)=a+b+c$. Pēc dotā $f(0)\cdot f(1)=a^2+ab+ac<0$. Tātad viena no vērtībām $f(0)$ un $f(1)$ ir pozitīva, otra negatīva; tas nozīmē, ka funkcijai $f(x)$ ir saknes. Tātad trinoma $cx^2+bx+a$ diskriminants $b^2-4ac$ ir pozitīvs. No šejienes seko prasītā nevienādība.


# <lo-sample/> LV.NOL.1987.8.5

Divi spēlētāji spēlē šādu spēli. Pirmais uzraksta kādu ciparu; otrais pieraksta tam labajā vai kreisajā pusē kādu ciparu; pirmais pieraksta izveidotajam skaitlim labajā vai kreisajā pusē vēl kādu ciparu; utt. Pierādīt, ka pirmais spēlētājs var spēlēt tā, ka neviens skaitlis, kas rodas pēc otrā spēlētāja gājiena, nav vesela skaitļa kvadrāts.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pirmais spēlētājs kā pirmo uzraksta ciparu $7$. Pārbaude parāda, ka otrais ar savu pirmo gājienu nevar izveidot kvadrātu. Tālāk pirmais visu laiku rakstīs labajā pusē jau esošajam skaitlim ciparus $7$ vai $8$. Ja otrais savu ciparu pierakstīs pa kreisi, tad viņa iegūtais skaitlis beidzas ar $7$ vai $8$ un nav kvadrāts.

Pierādīsim, ka pirmais var garantēt, ka otrais neizveido kvadrātu, pierakstot ciparu pa labi. Tiešām, pieņemsim pretējo, ka otrais spēlētājs izveido skaitli $A$ tā, ka gan pirmā spēlētāja izveidoto skaitli $\overline{A7}$, gan skaitli $\overline{A8}$ otrais var papildināt līdz kvadrātam ar ciparu pa labi. Pieņemsim, ka skaitli $\overline{A7}$ var papildināt līdz kvadrātam ar ciparu $a$, bet $\overline{A8}$ -- ar ciparu $b$. Ievērosim, ka $\overline{A8b}-\overline{A7a}\leq 19$. Bet kvadrāti, kas satur vismaz $3$ ciparus, atšķiras vismaz par $21$. Iegūta pretruna.


# <lo-sample/> LV.NOL.1987.9.1

Kuba $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir paralēlas; $ABCD$ ir kuba skaldne. Konstruēt zīmējumā kuba šķēlumu ar plakni, kas iet caur šķautņu $AD$ un $CC_1$ viduspunktiem un skaldnes $AA_1B_1B$ centru.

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

Skat. 37.6. zīm.

![](LV.NOL.1987.9.1A.png){ width=350px }

37.6. zīm.

Apzīmēsim šķēlējplakni ar $\alpha$, bet plakni, kas iet caur $AA_1$, $BB_1$, $CC_1$, $DD_1$ viduspunktiem -- ar $\beta$. Tā kā $\beta\parallel ABCD$, tad $\alpha$ šķēluma līnijas ar $\beta$ un $ABCD$ ir paralēlas. Bet $\alpha$ šķēluma līnija ar $\beta$ ir taisne $ON$. Tātad taisne $t$, kas vilkta caur $M$ paralēli $ON$, ir $\alpha$ šķēluma līnija ar $ABCD$. Tālākā konstrukcijas gaita:

$$
\begin{aligned}
K&=t\cap CD,\\
L&=t\cap BC,\\
S&=LN\cap BB_1,\\
T&=SO\cap AA_1.
\end{aligned}
$$

Meklējamais šķēlums ir $MKNST$.


# <lo-sample/> LV.NOL.1987.9.2

**(A)** Vai eksistē tāds $x$, ka vienlaicīgi pastāv nevienādības

$$
\begin{aligned}
&\sin(ix)<0,\ \text{ja } i=1;3;5;\ldots;1985;\\
&\sin(ix)>0,\ \text{ja } i=2;4;6;\ldots;1986;\\
&\text{un } \sin(1987x)>0.
\end{aligned}
$$

**(B)** Kastē atrodas $100$ vienādas formas un materiāla zīmītes, uz kurām uzrakstīts pa vienam naturālam skaitlim no $1$ līdz $100$ (katrs skaitlis uz vienas zīmītes). Andris un Juris reizē uz labu laimi izvelk pa vienai zīmītei.

Ja izvilkto skaitļu summa ir pāra skaitlis, uzvar Andris; ja tā ir nepāra skaitlis, uzvar Juris. Vai abiem zēniem ir vienādas izredzes uzvarēt?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ņemam $x=\pi+\varepsilon$, kur $\varepsilon$ -- mazs pozitīvs skaitlis. Tad

$$
ix=i\pi+i\varepsilon \quad (i\text{ -- naturāls skaitlis}).
$$

Ja $i\varepsilon<\pi$, tad pie pāra skaitļiem $i$ ir spēkā nevienādība $\sin(ix)>0$, pie nepāra $i$ -- nevienādība $\sin(ix)<0$.

Tātad mūs apmierinās $\varepsilon$, kam izpildās nevienādības

$$
1986\cdot\varepsilon<\pi,\quad 1987\cdot\varepsilon>\pi.
$$

Varam ņemt jebkuru $\varepsilon$ no intervāla $\left(\dfrac{\pi}{1987},\dfrac{\pi}{1986}\right)$.

**(B)** Kastē ir $50$ pāra skaitļu un $50$ nepāra skaitļu. Ja izvelk dažādas paritātes skaitļus (tādu iespēju ir $2\cdot 50\cdot 50$), uzvar Juris. Iespēju izvilkt abus pāra skaitļus ir $50\cdot49$; iespēju izvilkt abus nepāra skaitļus -- tikpat. Tātad Andrim labvēlīgi ir $2\cdot50\cdot49$ gadījumi. Redzam, ka Jura izredzes uzvarēt ir lielākas.


# <lo-sample/> LV.NOL.1987.9.3

Katrs no $25$ kvadrātiņiem (skat. 37.2. zīm.) ir reizē poga un spuldzīte.

![](LV.NOL.1987.9.3.png){ width=100px }

37.2. zīm.

Katra poga-spuldzīte var degt vai nedegt. Nospiežot kādu pogu-spuldzīti, mainās tās stāvoklis, kā arī to pogu-spuldzīšu stāvoklis, kam ar nospiesto ir kopīga mala (t.i. nedegušās iedegas, bet degušās nodziest).

Sākumā neviena poga-spuldzīte nedeg. Vai var panākt, lai tās visas vienlaicīgi degtu?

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

To var izdarīt, piemēram, nospiežot zīmējumā parādītās pogas katru vienu reizi.

![](LV.NOL.1987.9.3A.png){ width=100px }

37.7. zīm.


# <lo-sample/> LV.NOL.1987.9.4

Kvadrāta malas garums ir $1$. Tā iekšpusē atrodas izliekts daudzstūris. Pierādīt, ka tā malu garumu summa nepārsniedz $4$.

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

Apzīmēsim $n$-stūra malu projekciju garumus uz vienas kvadrāta malas ar $a_1, a_2,\ldots,a_n$, bet to projekciju garumus uz perpendikulāro malu ar $b_1,b_2,\ldots,b_n$. Tā kā $n$-stūris ir izliekts, tad

$$
a_1+a_2+\cdots+a_n\le 2,
$$

$$
b_1+b_2+\cdots+b_n\le 2,
$$

jo katrā virzienā vienā punktā projicējas ne vairāk kā divi daudzstūra malu punkti (jāievēro, ka daudzstūris ir izliekts).

Ņemot vērā, ka $a_i\le 1$ un $b_i\le 1$, iegūstam nevienādības

$$
a_1^2+a_2^2+\cdots+a_n^2\le a_1+a_2+\cdots+a_n\le 2,
$$

$$
b_1^2+b_2^2+\cdots+b_n^2\le b_1+b_2+\cdots+b_n\le 2.
$$

Saskaitot šīs nevienādības, iegūstam

$$
\left(a_1^2+a_2^2+\cdots+a_n^2\right)+\left(b_1^2+b_2^2+\cdots+b_n^2\right)\le 4.
$$

Bet pēc Pitagora teorēmas nevienādības kreisajā pusē esošā summa ir $n$-stūra visu malu kvadrātu summa.


# <lo-sample/> LV.NOL.1987.9.5

Barons Minhauzens izdomājis jaunu aritmētisku operāciju un apzīmējis to ar aplīti $\circ$. Tā pielietojama katriem diviem veseliem skaitļiem, un tās rezultāts ir vesels skaitlis. Ir zināms, ka visiem veseliem skaitļiem $x$, $y$ un $z$ pastāv vienādība

$$x\circ(y+z)=(y\circ x)+(z\circ x).$$

Pierādiet, ka katriem diviem veseliem skaitļiem $a$ un $b$ pastāv vienādība

$$a\circ b=b\circ a.$$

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

Ievietosim dotajā vienādībā dažādas konkrētas burtu vērtības. Ievietojot $x=y=z=0$, iegūstam

$$
(0\circ0)=2\cdot(0\circ0),
$$

no kurienes

$$
(0\circ0)=0.
$$

Ievietojot $x=z=0$, iegūstam

$$
(0\circ y)=(y\circ0)+(0\circ0),
$$

no kurienes

$$
(0\circ y)=(y\circ0).
$$

Ievietojot $y=z=0$, iegūstam

$$
(x\circ0)=(0\circ x)+(0\circ x)=2\cdot(0\circ x)=2\cdot(x\circ0),
$$

no kurienes

$$
(x\circ 0)=(0\circ x)=0.
$$

Ievietojot $z=0$, iegūstam

$$
(x\circ y)=(y\circ x)+(0\circ x)=(y\circ x),
$$

ko arī vajadzēja pierādīt.


# <lo-sample/> LV.NOL.1987.10.1

Dots, ka $\sin x+\cos x=a$, $\sin y+\cos y=b$.

Aprēķināt $\sin(x+y)\cdot\cos(x-y)$.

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

Kāpinot dotās vienādības kvadrātā, iegūstam

$$
a^2=(\sin x+\cos x)^2=\sin^2 x+2\sin x\cdot\cos x+\cos^2 x=1+\sin 2x\quad\Rightarrow
$$

$$
\sin 2x=a^2-1;
$$

$$
\sin 2y=b^2-1.
$$

Pārveidojot trigonometrisko funkciju reizinājumu summā, iegūstam

$$
\sin(x+y)\cdot\cos(x-y)=\frac{1}{2}(\sin(x+y+x-y)+\sin(x+y-x+y))=
$$

$$
\frac{1}{2}(\sin 2x+\sin 2y)=\frac{a^2+b^2-2}{2}.
$$


# <lo-sample/> LV.NOL.1987.10.2

Dots, ka $n$ un $n^3+9$ ir pirmskaitļi. Aprēķināt $n$.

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

Ja $n=2$, tad $n^3+9=17$ arī ir pirmskaitlis.

Ja $n>2$, tad $n$ ir nepāra skaitlis; bet tādā gadījumā $n^3+9$ ir pāra skaitlis, kas lielāks par $2$, tātad nav pirmskaitlis.

Tātad $n=2$.


# <lo-sample/> LV.NOL.1987.10.3

Veselu pozitīvu skaitļu virknē $(a_n)$ katram naturālam $n$ pastāv vienādība

$$a_{n+3}=a_{n+2}(a_{n+1}+a_n).$$

Dots, ka $a_6=144$. Aprēķināt $a_7$.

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

Ja $a_1=x$, $a_2=y$, $a_3=z$, tad

$$
a_4=z\cdot(x+y),\ a_5=z\cdot(x+y)\cdot(z+y),
$$

$$
a_6=z^2\cdot(x+y)\cdot(y+z)\cdot(x+y+1).
$$

Ievērosim, ka $x+y\ge 2$ un skaitļi $(x+y)$ un $(x+y+1)$ ir divi skaitļa $144$ dalītāji, kas atšķiras par $1$. Iegūstam trīs iespējas:

**(A)** $x+y=2\quad\Rightarrow\quad x=y=1,\quad z^2(z+1)=24.$ Tā kā $z$ -- naturāls skaitlis, tad atrisinājumu nav.

**(B)** $x+y=3$.

**(B1)** $x=1,\ y=2,\ z^2(z+2)=12$. Atrisinājumu nav.

**(B2)** $x=2,\ y=1,\ z^2(z+1)=12$. Tad iegūstam vienīgo atrisinājumu $z=2,\ a_4=6,\ a_5=18,\ a_6=144,\ a_7=144(18+6)=3456$.

**(C)** $x+y=8\quad\Rightarrow\quad z^2(y+z)=2$; tad $y=z=1,\ x=7$, un arī šajā gadījumā $a_6=144$, bet $a_7=144(16+8)=3456$.

Tātad $a_7=3456$.


# <lo-sample/> LV.NOL.1987.10.4

Dots kubs $K_0$. Pievienojam tam visus kubus, kas simetriski kubam $K_0$ pret kādas $K_0$ skaldnes plakni. Iegūto figūru apzīmējam ar $K_1$; $K_1$ sastāv no $7$ kubiem. Pievienojam figūrai $K_1$ tos kubus, kas vēl neietilpst $K_1$ un ir simetriski kādam $K_1$ kubam attiecībā pret kādas $K_0$ skaldnes plakni; iegūto figūru apzīmējam ar $K_2$. Pievienojam figūrai $K_2$ tos kubus, kas vēl neietilpst $K_2$ un ir simetriski kādam $K_2$ kubam attiecībā pret kādas $K_0$ skaldnes plakni. Iegūto figūru apzīmējam ar $K_3$.

No cik tādiem kubiem, kas vienādi ar $K_0$, sastāv $K_2$? No cik tādiem kubiem, kas vienādi ar $K_0$, sastāv $K_3$?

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

Tā kā visas figūras $K_0$, $K_1$, $K_2$, $K_3$ ir simetriskas attiecībā pret plaknēm, kas iet caur $K_0$ centru perpendikulāri tā skaldnēm, tad katra nākošā figūra $K_{i+1}$ šajā virknē tiek iegūta, apvienojot iepriekšējo figūru $K_i$ ar tām, kas iegūstamas no $K_i$ ar paralēlo pārnesi par $K_0$ šķautnes garumu sešos virzienos perpendikulāri $K_0$ skaldnēm. Tātad $K_{i+1}$, salīdzinot ar $K_i$, pievienojas visi tie telpiskā kubiskā režģa kubi, kam ir kopēja skaldne ar kādu no $K_i$ kubiņu.

No 37.8. zīmējuma redzams, ka $K_2$, salīdzinot ar $K_1$, satur $6+12=18$ jaunus kubus.

Tātad $K_2$ sastāv no $7+18=25$ kubiem.

![](LV.NOL.1987.10.4A.png){ width=150px }

37.8.zīm.

No 37.9. zīmējuma, kur parādīta $K_2$ daļa vienā oktantā, redzams, ka $K_3$, salīdzinot ar $K_2$, satur $6+12\cdot 2+8\cdot 1=38$ jaunus kubus, tātad $K_3$ sastāv no $63$ kubiem.

![](LV.NOL.1987.10.4B.png){ width=150px }

37.9. zīm.


# <lo-sample/> LV.NOL.1987.10.5

Desmit rūtiņās ierakstīti katrā pa vienam skaitlim: vienā vieninieks, deviņās -- nulles. Ar vienu gājienu atļauts izvēlēties jebkurus divus skaitļus un katru no tiem aizstāt ar to abu vidējo aritmētisko. Kāds vismazākais skaitlis var parādīties rūtiņā, kurā sākumā bija vieninieks, ja šādus gājienus atkārto daudzas reizes?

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

Pielietojot gājienu $1.$ un $2.$, $1.$ un $3.$, $\ldots$, $1.$ un $10.$ rūtiņai, pirmajā rūtiņā iegūsim

$$
\frac{1}{2^9}=\frac{1}{512}.
$$

Pierādīsim, ka mazākais pozitīvais skaitlis, kas kādā brīdī ierakstīts tabulā, nevar būt mazāks par $\frac{1}{512}$. No tā seko, ka arī pirmajā rūtiņā ierakstītais skaitlis nevar būt mazāks par $\frac{1}{512}$, jo tas vienmēr ir pozitīvs.

Tiešām, noskaidrosim, kādā ceļā var pamazināties mazākā pozitīva tabulas vērtība. Tā var pamazināties tikai, ja gājiens tiek pielietots pozitīvam skaitlim un nullei. Tad nuļļu skaits tabulā samazinās. Tā kā jaunas nulles nerodas, tad šādu gājienu ir ne vairāk kā deviņi. Pēc katra šāda gājiena mazākā pozitīva ieraksta vērtība pamazinās ne vairāk kā divas reizes. Tā kā sākumā mazākais pozitīvais ieraksts ir $1$, tad tas nevar kļūt mazāks par $\frac{1}{2^9}=\frac{1}{512}$.


# <lo-sample/> LV.NOL.1987.11.1

Dots, ka $f(x)=x^2+px+q$ ($p$ un $q$ -- konstanti skaitļi). Dots, ka vienādojumam $x^2+px+q=0$ ir saknes $x_1$ un $x_2$, pie tam $x_1<x_2$. Pierādīt, ka
$$
\int_{x_1}^{x_2} f(x)\cdot dx=\frac{1}{6}\cdot (x_1-x_2)^3.
$$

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

Ievērosim, ka $f(x)=(x-x_1)(x-x_2)=x^2-x(x_1+x_2)+x_1x_2$. Tāpēc

$$
\int_{x_1}^{x_2} f(x)dx=\int_{x_1}^{x_2} x^2dx-(x_1+x_2)\int_{x_1}^{x_2} xdx+x_1x_2\int_{x_1}^{x_2} dx=
$$

$$
=\left.\frac{x^3}{3}\right|_{x_1}^{x_2}-(x_1+x_2)\left.\frac{x^2}{2}\right|_{x_1}^{x_2}+x_1x_2\cdot \left.x\right|_{x_1}^{x_2}=
$$

$$
=\frac{x_2^3-x_1^3}{3}-(x_1+x_2)\frac{x_2^2-x_1^2}{2}+x_1x_2(x_2-x_1)=
$$

$$
=\frac{1}{6}(x_1-x_2)^3.
$$


# <lo-sample/> LV.NOL.1987.11.2

Vai var atrast galīgu skaitu ģeometrisku progresiju, kas katra ir bezgalīga un sastāv no naturāliem skaitļiem, lai katrs naturāls skaitlis piederētu vismaz vienai no tām?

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

Nē, nevar. Skaidrs, ka šo progresiju kvocienti ir naturāli skaitļi. Ja progresiju pirmie locekļi ir $a_1,a_2,\ldots,a_n$, bet kvocienti $q_1,q_2,\ldots,q_n$, tad nevienā progresijā neietilpst pirmskaitļi, kas lielāki par visiem skaitļiem $a_i$ un $q_i$.


# <lo-sample/> LV.NOL.1987.11.3

Četrstūrī $ABCD$ dots, ka $AB=CD=1$, $\angle BAD=90^{\circ}$, $\angle DAC=30^{\circ}$ (skat. 37.3. zīm.). Aprēķināt $BD$.

![](LV.NOL.1987.11.3.png){ width=250px }

37.3. zīm.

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

Skat. 37.10. zīm.

![](LV.NOL.1987.11.3A.png){ width=150px }

37.10. zīm.

Apzīmēsim $BD=x$ un papildinām līdz taisnleņķa $\triangle BEC$. Tad $\angle ACE=\angle DAC=30^{\circ}$. Pēc Talesa teorēmas $\frac{AB}{BD}=\frac{AE}{DC}$, tāpēc $AE=\frac{1}{x}$; tālāk $CE=\frac{\sqrt{3}}{x}$. Pielietojot Pitagora teorēmu $\triangle EBC$, iegūstam

$$
\left(1+\frac{1}{x}\right)^2+\left(\frac{\sqrt{3}}{x}\right)^2=(x+1)^2.
$$

Pēc pārveidojumiem iegūstam

$$
x^4+2x^3-2x-4=0 \quad \Rightarrow
$$

$$
(x^3-2)(x+2)=0 \quad \Rightarrow \quad x=\sqrt[3]{2}.
$$


# <lo-sample/> LV.NOL.1987.11.4

Taisnā trijstūra prizmā $M$ un $M_1$ ir pamatu mediānu krustpunkti, $O$ -- nogriežņa $MM_1$ viduspunkts. Caur $O$ novilkta plakne, kas krusto visas prizmas sānu šķautnes.

Pierādīt, ka tā dala prizmas tilpumu uz pusēm.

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

Apzīmējam prizmas pamata laukumu ar $S$. Uzdevuma atrisinājums acīmredzami seko no diviem apgalvojumiem (skat. 37.11. zīm.).

![](LV.NOL.1987.11.4A.png){ width=200px }

37.11. zīm.

(1) $ABCPTR$ tilpums ir $\frac{1}{3}S\cdot(AP+CR+BT)$; tad analoģiski $A_1B_1C_1PTR$ tilpums ir $\frac{1}{3}S\cdot(A_1P+C_1R+B_1T)$.

(2) $AP+CR+BT=3\cdot MC$; tad analoģiski $A_1P+C_1R+B_1T=3\cdot M_1C$.

Uzskatīsim, ka $P$ ir viszemākais no punktiem $P$, $R$, $T$. Novelkam caur $P$ plakni $PKL$, kas paralēla piramīdas pamata plaknei (skat. 37.12. zīm.).

![](LV.NOL.1987.11.4B.png){ width=250px }

37.12. zīm.

Ķermenis $PLKRT$ sastāv no divām piramīdām $LPKR$ un $PRKT$. Otra no tām ir vienliela ar piramīdu $PLKT$ (tām ir kopīga skaldne $PKT$ un vienādi augstumi pret to, jo $KL$ paralēla $PTK$).

Tāpēc $V_{PLKRT}=V_{PLKR}+V_{PLKT}=\frac{1}{3}\cdot S\cdot(LR+KT)$. Tāpēc

$$
V_{ABCPTR}=\frac{1}{3}\cdot S\cdot(LR+KT)+S\cdot AP=
$$

$$
\frac{1}{3}\cdot S\cdot(AP+(LR+AP)+(KT+AP))=\frac{1}{3}\cdot S\cdot(AP+CR+BT).
$$

Pirmais apgalvojums pierādīts.

Apskatām prizmas šķēlumu ar plakni $BB_1M_1M$. Tā krusto šķautnes $A_1C_1$ un $AC$ to viduspunktos $Z_1$ un $Z$, tātad arī $PR$ tā viduspunktā $N$ (skat. 37.13. zīm.).

No trapeces $APRC$ seko, ka $PA+RC=2\cdot NZ$.

No trijstūru $NEO$ un $OFT$ līdzības (skat. 37.13. zīm.) seko, ka

$$
\frac{OE}{TF}=\frac{NE}{OF}=\frac{ZM}{MB}=\frac{1}{2},
\text{ tātad } \frac{OM-NZ}{TB-OM}=\frac{1}{2};
$$

no šejienes $2\cdot NZ+TB=3\cdot MO$, tātad $PA+RC+TB=3\cdot MO$. Otrais apgalvojums pierādīts.

![](LV.NOL.1987.11.4C.png){ width=200px }

37.13. zīm.


# <lo-sample/> LV.NOL.1987.11.5

Ilīrijā tiek lietota algebriska operācija, kas tiek apzīmēta ar aplīti $\circ$. Šī operācija tiek pielietota visiem skaitļiem, un tās rezultāts arī ir skaitlis. Ir zināms, ka visiem $x$ un $y$ pastāv vienādības

$1)$ $x\circ(x\circ y)=y$,

$2)$ $(x\circ y)\circ y=x$.

**(A)** Pierādiet, ka katriem diviem skaitļiem $x$ un $y$ pastāv vienādība
$$
x\circ y=y\circ x.
$$

**(B)** Vai var pierādīt, ka katriem trim skaitļiem $a$, $b$ un $c$ pastāv vienādība
$$
(a\circ b)\circ c=a\circ(b\circ c)?
$$

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pirmo īpašību var pierakstīt šādi:

$$
x\circ y=z \quad \Rightarrow \quad x\circ z=y;
$$

Otro īpašību var pierakstīt šādi:

$$
x\circ y=z \quad \Rightarrow \quad z\circ y=x.
$$

**(A)** Komutivitāte pierādās šādi:

$$
x\circ y=z \overset{2}{\Rightarrow} z\circ y=x \overset{1}{\Rightarrow} z\circ x=y \overset{2}{\Rightarrow} y\circ x=z.
$$

**(B)** Asociativitāti pierādīt nav iespējams. Viegli pārbaudīt, ka operācijai $x\circ y=-x-y$ izpildās dotās īpašības, bet šī operācija nav asociatīva, jo

$$
(a\circ b)\circ c=-(-a-b)-c=a+b-c, \text{ bet}
$$

$$
a\circ(b\circ c)=-a-(-b-c)=-a+b+c.
$$
