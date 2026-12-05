# <lo-sample/> LV.NOL.1998.5.1

Cirkam ir divi autofurgoni. Pārbraucot uz jaunu vietu, līdzi jāved $10$ būri ar dzīvniekiem. Šo būru iecelšanai furgonā nepieciešams atbilstoši $1$ min., $2$ min., $\ldots$, $10$ min. Abus furgonus sāk aizpildīt vienlaicīgi; katrā furgonā vienlaicīgi var celt vienu būri.  
Kāds ir īsākais laiks, pēc kura visi būri var būt iecelti furgonos? Katrā furgonā iespējams ievietot jebkuru būru daudzumu.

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

Tā kā $(1+2+\ldots+10):2>27$, tad vismaz viena furgona piekraušanai vajadzīgs ne mazāk par $28$ minūtēm. Tā kā $10+9+8+1=28$ un $2+3+4+5+6+7=27$, tad $28$ minūtēs visus būrus var iekraut.


# <lo-sample/> LV.NOL.1998.5.2

Kādu mazāko skaitu mazo trijstūrīšu var nokrāsot melnus tā, lai katram mazajam baltajam trijstūrītim būtu kopēja mala ar vismaz vienu melno (skat. 1. zīm.)?

![](LV.NOL.1998.5.2.png){ width=100px }

1.zīm.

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

Atbilde: $4$. Kā to izdarīt, redzams 4. zīm. Ar mazāk nepietiek, jo katrā no četriem izdalītajiem “vidēja lieluma” trijstūriem vismaz vienam mazajam jābūt melnam, citādi centrālajam mazajam trijstūrītim uzdevuma prasības neizpildās.

![](LV.NOL.1998.5.2A.png){ width=150px }

4. zīm.


# <lo-sample/> LV.NOL.1998.5.3

Naturālu skaitli sauc par **interesantu**, ja tā pirmais cipars izsaka nuļļu skaitu šī skaitļa pierakstā, otrais cipars izsaka vieninieku skaitu šī skaitļa pierakstā utt. Piemēram, skaitlis $3211000$ ir interesants.  
Atrodi kaut vienu interesantu četrciparu skaitli.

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

Piemēram, $1210$.


# <lo-sample/> LV.NOL.1998.5.4

Kvadrāts sastāv no $3 \cdot 3$ rūtiņām. Rūtiņās jāieraksta naturāli skaitļi no $1$ līdz $9$, katrs vienu reizi. Katrā rūtiņā ieraksta vienu skaitli.  
Vai var panākt, lai katrās divās rūtiņās ar kopīgu malu ierakstīto skaitļu summa būtu

**(A)** nepāra skaitlis,

**(B)** pāra skaitlis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** jā, skat., piemēram, 5. zīm.

![](LV.NOL.1998.5.4A.png){ width=100px }

5. zīm.

**(B)** nē, jo kaut kur noteikti blakus atrodas pāra un nepāra skaitlis (ja tā nebūtu, tad vai nu visi skaitļi būtu pāra, vai visi nepāra).


# <lo-sample/> LV.NOL.1998.5.5

Pa apli ar seju pret centru stāv vairāki zēni un vairākas meitenes. Daži bērni vienmēr runā patiesību, daži vienmēr melo. Uz jautājumu “kas stāv Tev pa labi?” visi bērni atbildēja: “zēns”. Arī uz jautājumu “kas stāv Tev pa kreisi?” visi bērni atbildēja: “zēns”.

**(A)** pierādīt, ka visi zēni melo,

**(B)** pierādīt, ka zēnu un meiteņu skaits aplī ir vienāds.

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

**(A)** Pieņemam no pretējā, ka kāds zēns runā patiesību. Tad viņam blakus tiešām stāv zēni; tie vismaz vienreiz ir runājuši patiesību, tātad runā patiesību vienmēr; tāpēc viņiem blakus atkal stāv zēni, utt. Iznāk, ka aplī ir tikai zēni - pretruna ar doto.

**(B)** Tātad visi zēni melo; tātad katram zēnam abās pusēs stāv meitenes. Virzoties “pa apli”, pakāpeniski iegūstam, ka visas meitenes runā patiesību un bērni izvietojušies pamīšus: $z$, $m$, $z$, $m$, $\ldots$ . Tāpēc zēnu un meiteņu ir vienāds skaits.


# <lo-sample/> LV.NOL.1998.6.1

Naturāls skaitlis $A$ ir lielāks par naturālu skaitli $B$. Jānis pierakstīja skaitlim $A$ galā skaitli $B$. Pēteris pierakstīja skaitlim $B$ galā skaitli $A$.

**(A)** vai var būt, ka Jāņa iegūtais skaitlis vienāds ar Pētera iegūto?

**(B)** vai var būt, ka Jāņa iegūtais skaitlis mazāks par Pētera iegūto?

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

**(A)** jā; piemēram, $A=111$ un $B=1$.

**(B)** jā; piemēram, $A=11$ un $B=2$.


# <lo-sample/> LV.NOL.1998.6.2

Pierādīt: sešciparu skaitlis dalās ar $13$ tādā un tikai tādā gadījumā, ja ar $13$ dalās tā pirmo trīs ciparu un pēdējo trīs ciparu veidoto skaitļu starpība (mazinātājs varētu sākties ar vienu vai vairākām nullēm).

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

$\overline{abcdef}=\overline{abc}\cdot1000+\overline{def}=13\cdot77\cdot\overline{abc}-(\overline{abc}-\overline{def})$.


# <lo-sample/> LV.NOL.1998.6.3

Atrodi desmit pēc kārtas ņemtus naturālus skaitļus, kuru summas ciparu summa ir $10$ (pietiek ar vienu piemēru).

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

Piemēram, $10+11+\ldots+19=145$.


# <lo-sample/> LV.NOL.1998.6.4

Kvadrāts sastāv no $5 \times 5$ vienādām kvadrātiskām rūtiņām ar malas garumu $1$ (skat. 2.zīm.).

![](LV.NOL.1998.6.4.png){ width=150px }

2. zīm.

No virsotnes $A$ jāaiziet uz virsotni $B$, ejot tikai pa rūtiņu malām un nevienā punktā nenonākot vairāk nekā vienu reizi.

**(A)** atrast ceļu, kura garums ir $34$,

**(B)** pierādīt, ka nav ceļa ar garumu $36$ vai vairāk,

**(C)** vai ir ceļš ar garumu $35$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** skat., piemēram, 6. zīm.

![](LV.NOL.1998.6.4A.png){ width=150px }

6. zīm.

**(B)** ar katru gājienu jāieiet jaunā rūtiņas virsotnē. Tā kā pavisam jāieiet $\leq 35$ virsotnēs, tad izdara ne vairāk kā $35$ gājienus, katru ar garumu $1$.

**(C)** Izkrāsojot rūtiņu virsotnes šaha galdiņa kārtībā, redzam, ka pēc $35$ gājieniem mēs atradīsimies citas krāsas virsotnē nekā $A$; bet $A$ un $B$ ir vienas krāsas virsotnes.


# <lo-sample/> LV.NOL.1998.6.5

Pa apli ar seju pret centru stāv vairāki zēni un vairākas meitenes. Daži bērni vienmēr runā patiesību, daži vienmēr melo.

Katram bērnam uzdeva divus jautājumus “Kas stāv Tev pa labi?” un “Kas stāv Tev pa kreisi?” Katrs bērns uz vienu jautājumu atbildēja “zēns”, bet uz otru - “meitene” (nav zināms, uz kuru jautājumu kura atbilde). Pierādīt, ka zēnu un meiteņu skaits aplī ir vienāds.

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

Neatkarīgi no tā, vai bērns runā patiesību vai melo, viņam blakus stāv viens zēns un viena meitene (pārbauda abus gadījumus). No šejienes iegūstam, ka bērnu izvietojums ir $\ldots zzmmzzmm\ldots$

Apvienojot blakusstāvošos zēnus un meitenes, iegūstam vajadzīgo:

$\ldots z)(zm)(mz)(zm)(m\ldots$


# <lo-sample/> LV.NOL.1998.7.1

Divdesmit rūķīši dalīja saldējumu. Pirmais paņēma $\frac{1}{20}$ visa saldējuma, otrais - $\frac{1}{19}$ atlikuma, trešais - $\frac{1}{18}$ atlikuma, $\ldots$, priekšpēdējais - pusi atlikuma, pēdējais - visu atlikumu. Kurš no rūķīšiem paņēma visvairāk saldējuma?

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

Visi rūķīši saņēma vienādus daudzumus saldējuma. Visvienkāršāk to iegūst, iztēlojoties, ka sākumā saldējums sadalīts $20$ vienādās porcijās.


# <lo-sample/> LV.NOL.1998.7.2

Zināms, ka $a$ un $b$ ir divciparu naturāli skaitļi, kas viens no otra iegūti, apmainot ciparus vietām. Vai izteiksmes $2-\frac{a}{b}$ vērtība var būt pozitīva, bet mazāka par $\frac{1}{35}$?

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

Jā: $2-\frac{73}{37}=\frac{1}{37}<\frac{1}{35}$.


# <lo-sample/> LV.NOL.1998.7.3

Plaknē uzzīmēti trīs leņķi, kuru kopīgā daļa ir daudzstūris.

**(A)** pierādīt, ka šim daudzstūrim var būt $3;\ 4;\ 5;\ 6;\ 7;\ 8$ malas, ja minēto leņķu lielumi var arī pārsniegt $180^{\circ}$;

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

**(A)** skat. 7. zīm.

![](LV.NOL.1998.7.3A.png){ width=450px }

7. zīm.

**(B)** šai gadījumā daudzstūris ir izliekts, tāpēc uz katra leņķa malas atrodas augstākais viena daudzstūra mala, un tā malu skaits nepārsniedz $6$; iepriekš redzējām, ka tas var būt no $3$ līdz $6$.


# <lo-sample/> LV.NOL.1998.7.4

Kvadrāts sastāv no $3\cdot 3$ rūtiņām. Rūtiņās jāieraksta naturāli skaitļi no $1$ līdz $9$, katrs vienu reizi. Katrā rūtiņā ieraksta vienu skaitli.

**(A)** vai var panākt, lai visās rindiņās un visās kolonnās ierakstīto skaitļu summas būtu pāra skaitļi?

**(B)** vai var panākt, lai visās rindiņās un visās kolonnās ierakstīto skaitļu summas būtu dažādi nepāra skaitļi?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** nē, jo tad visu ierakstīto skaitļu summai jābūt pāra skaitlim, bet tā ir $45$;

**(B)** jā; skat., piemēram, 8. zīm.

![](LV.NOL.1998.7.4A.png){ width=100px }

8. zīm.


# <lo-sample/> LV.NOL.1998.7.5

Naturālu skaitli sauc par interesantu, ja tā pirmais cipars izsaka nuļļu skaitu šī skaitļa pierakstā, otrais cipars izsaka vieninieku skaitu šī skaitļa pierakstā utt. Piemēram, skaitlis $3211000$ ir interesants.

**(A)** pierādi, ka nav trīsciparu interesantu skaitļu,

**(B)** atrodi kaut vienu desmitciparu interesantu skaitli.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** izmantojot acīmredzamu īpašību, ka interesanta skaitļa ciparu summa vienāda ar tā ciparu skaitu (šai gadījumā ar $3$), viegli pārbaudīt visas iespējas.

**(B)** piemēram, $6210001000$.


# <lo-sample/> LV.NOL.1998.8.1

Ar $[x]$ apzīmē lielāko veselo skaitli, kas nepārsniedz $x$. Piemēram, $[4{,}8]=4$; $[5]=5$.

**(A)** atrast kaut vienu tādu naturālu $n$, ka

$$
\frac{n}{2}+\frac{n}{3}+\frac{n}{5}=\left[\frac{n}{2}\right]+\left[\frac{n}{3}\right]+\left[\frac{n}{5}\right]
$$

**(B)** pierādīt, ka tādu naturālu skaitļu $n$ ir bezgalīgi daudz.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** piemēram, $n=30$.

**(B)** jebkurš $n$, kas dalās ar $30$.


# <lo-sample/> LV.NOL.1998.8.2

Dots, ka $\angle A=\angle B$ (skat. 3. zīm.); abu leņķu malas pieskaras riņķa līnijai. Pierādīt, ka trijstūru $BMK$ un $AMN$ perimetri ir vienādi.

![](LV.NOL.1998.8.2.png){ width=200px }

3. zīm.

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

Katra trijstūra perimetrs ir no $A$ resp. $B$ vilkto pieskaru garumu summa (skat. 9.zīm.); šo pieskaru vienādība (jāpamato!) seko no leņķu $A$ un $B$ vienādības.

![](LV.NOL.1998.8.2A.png){ width=200px }

9.zīm.


# <lo-sample/> LV.NOL.1998.8.3

Šaha turnīrā piedalās $5$ dalībnieki, katrs ar katru spēlē tieši vienu reizi. Vai var gadīties, ka starp **katriem** trim dalībniekiem var atrast kādu, kas uzvarējis vienu no abiem pārējiem, bet ar otru nospēlējis neizšķirti?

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

Jā; skat., piem., 10.zīm., kur

![](LV.NOL.1998.8.3A.png){ width=100px }

nozīmē, ka $A$ uzvarējis pret $B$, bet ar līniju nesavienoti spēlētāji savā starpā spēlējuši neizšķirti.

![](LV.NOL.1998.8.3B.png){ width=150px }

10. zīm.


# <lo-sample/> LV.NOL.1998.8.4

Taisnstūris sastāv no $3 \times 4$ rūtiņām. Rūtiņās ierakstīti naturāli skaitļi no $1$ līdz $12$, katrs vienu reizi. Vai var gadīties, ka

**(A)** visās rindiņās ierakstīto skaitļu summas savā starpā ir vienādas?

**(B)** visās kolonnās ierakstīto skaitļu summas ir savā starpā vienādas?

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

**(A)** jā; skat., piem., 11.zīm.

![](LV.NOL.1998.8.4A.png){ width=200px }

11. zīm.

**(B)** nē; tādā gadījumā visu skaitļu summai jādalās ar $4$, bet tā ir $78$.


# <lo-sample/> LV.NOL.1998.8.5

No viena punkta uz apļveida šosejas vienlaicīgi startē $3$ automašīnas: $A$ un $B$ - vienā virzienā, $C$ - pretējā. Katra automašīna brauc ar nemainīgu ātrumu. $C$ vispirms sastop $A$, pēc tam - $B$.

**(A)** vai var būt, ka turpmāk $C$ vēl divas reizes sastop $A$, šai laika posmā nesastopot $B$?

**(B)** vai var būt, ka turpmāk $C$ vēl trīs reizes sastop $A$, šai laika posmā nesastopot $B$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Varam pieņemt, ka $C$ stāv uz vietas (tad $A$ un $B$ ātrumi attiecīgi palielinās). No uzdevuma nosacījumiem seko, ka $A$ “jaunais” ātrums lielāks par $B$ “jauno” ātrumu, bet **mazāks par divkāršotu $B$ “jauno” ātrumu.**

**(A)** jā; piemēram, ja $A$ “jaunais” ātrums ir $1{,}99$ reizes lielāks par $B$ “jauno” ātrumu.

**(B)** nē; starp otro un ceturto $C$ satikšanos ar $A$ mašīna $A$ būtu veikusi divus apļus, bet mašīna $B$ - pat ne vienu pilnu apli, tā ir pretruna ar augstāk izcelto faktu.


# <lo-sample/> LV.NOL.1998.9.1

Atrisināt vienādojumu

$$\frac{1}{x}+\frac{1}{a}+\frac{1}{b}=\frac{1}{x+a+b},$$

ja $a$ un $b$ - pozitīvi skaitļi.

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

Pēc pārveidojumiem iegūst $(a+b)(x+a)(x+b)=0$ vai arī atbilstošu kvadrātvienādojumu. Saknes ir $x=-a$ un $x=-b$.


# <lo-sample/> LV.NOL.1998.9.2

**(A)** Uz šaha galdiņa novietoti $25$ zirdziņi. Pierādīt, ka no tiem var izvēlēties $13$ tā, ka neviens no izvēlētajiem neapdraud nevienu citu izvēlēto;

**(B)** vai noteikti var izvēlēties $14$ zirdziņus ar šādu pašu īpašību?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Vai nu uz melnajiem, vai uz baltajiem lauciņiem atrodas vismaz $13$ zirdziņi. Tie noteikti neapdraud viens otru;

**(B)** pieņemsim, ka zirdziņi izvietoti sešos tādos “kvartetos”, kāds redzams zīmējumā, un viens zirdziņš ir novietots patvaļīgi.

![](LV.NOL.1998.9.2A.png){ width=100px }

No katra “kvarteta” var izvēlēties augstākais $2$ zirdziņus, tātad kopā šajā gadījumā var izvēlēties ne vairāk kā $6\cdot 2+1=13$ zirdziņus.


# <lo-sample/> LV.NOL.1998.9.3

Riņķī ievilktu četrstūri ar diagonāli sadala divos trijstūros. Cik no šiem trijstūriem var būt šaurleņķu trijstūri?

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

Neviens vai viens (jāuzzīmē vai jāapraksta piemēri):

![](LV.NOL.1998.9.3A.png){ width=100px }

![](LV.NOL.1998.9.3B.png){ width=100px }

Tā kā četrstūra pretējo leņķu summa ir $180^{\circ}$, tie abi nevar būt šauri, tātad divi šaurleņķu trijstūri būt nevar.


# <lo-sample/> LV.NOL.1998.9.4

Naturālu skaitli sauc par **skaistu**, ja to var izsacīt gan kā triju, gan kā četru, gan kā piecu pēc kārtas ņemtu naturālu skaitļu summu.

**(A)** atrast kaut vienu skaistu naturālu skaitli,

**(B)** atrast vismaz $3$ skaistus naturālus skaitļus,

**(C)** pierādīt, ka ir bezgalīgi daudz skaistu naturālu skaitļu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** piemēram, $30=9+10+11=6+7+8+9=4+5+6+7+8$;

**(B)** piemēram, $90$ un $150$;

**(C)** der skaitļi $30+60\cdot n$, $n\in N$:

$60n+30=(20n+9)+(20n+10)+(20n+11)$ utt.

Iespējami apsvērumi skaitļa atrašanai varētu būt šādi: triju pēc kārtas ņemtu naturālu skaitļu summa vienāda ar trīskāršotu vidējo skaitli, tātad skaitlis dalās ar $3$, tāpat pierāda, ka tas dalās ar $5$. Atliek atrast tādu naturālu $n$, ka $(n+1)+(n+2)+(n+3)+(n+4)=15k$, $k\in N$.


# <lo-sample/> LV.NOL.1998.9.5

Smaragda pilsētu apdzīvo rūķīši. Rūķīti sauc par kautrīgu, ja viņš draudzējas ar ne vairāk kā četriem citiem rūķīšiem. Ir zināms, ka katram rūķītim ir vismaz četri kautrīgi draugi.  
Pierādiet, ka visi rūķīši Smaragda pilsētā ir kautrīgi.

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

Pieņemsim no pretējā, ka rūķītis $A$ nav kautrīgs, tad viņam ir vismaz $5$ draugi. Ņemam vienu no viņa kautrīgajiem draugiem $B$. Rūķītim $B$ ir vismaz $4$ kautrīgi draugi un vēl draugs $A$, tātad kopā vismaz $5$ draugi - pretruna ar to, ka $B$ ir kautrīgs. Tātad mūsu pieņēmums nepareizs.


# <lo-sample/> LV.NOL.1998.10.1

Dots, ka $x \cdot y^3+1=x+y^3$. Pierādīt, ka $y \cdot x^3+1=y+x^3$.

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

Pirmā vienādība pārveidojas par $(x-1)(y-1)(y^2+y+1)=0$, otrā par $(x-1)(y-1)(x^2+x+1)=0$. Atliek ievērot, ka $y^2+y+1\ne 0$, tātad $(x-1)(y-1)=0$.


# <lo-sample/> LV.NOL.1998.10.2

Riņķī ievilkts piecstūris ar diagonālēm sadalīts trijos trijstūros. Pierādīt: ne vairāk kā viens no šiem trijstūriem ir šaurleņķu trijstūris.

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

Šaurleņķu trijstūrim apvilktā riņķa centrs atrodas tā iekšpusē. Skaidrs, ka dotā riņķa centrs var atrasties iekšpusē augstākais vienam no minētajiem trijstūriem.


# <lo-sample/> LV.NOL.1998.10.3

Pierādīt, ka no katriem pēc kārtas ņemtiem naturāliem skaitļiem var izvēlēties vienu tā, ka izvēlētā skaitļa lielākais kopīgais dalītājs ar katru no pārējiem ir $1$, ja šo skaitļu ir

**(A)** trīs,

**(B)** pieci,

**(C)** septiņi.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaidrs, ka no **(C)** seko **(A)** un **(B)**. Tomēr dosim atsevišķu risinājumu katram variantam.

Visi risinājumi balstīsies uz faktu: ja divi skaitļi dalās ar $d$, tad arī to starpība dalās ar $d$.

**(A)** no trim pēc kārtas ņemtiem naturāliem skaitļiem vidējais acīmredzami apmierina uzdevuma prasības;

**(B)** katri divi no pieciem pēc kārtas ņemtiem naturāliem skaitļiem atšķiras par $1$, $2$, $3$ vai $4$; tādas var būt divu skaitļu lielākā kopīgā dalītāja vērtības. Ja starp šiem skaitļiem atradīsim kādu, kas nedalās ne ar $2$, ne ar $3$, tas derēs par meklējamo.

Ievērosim, ka starp mūsu pieciem skaitļiem var atrast divus nepāra skaitļus, kas atšķiras viens no otra par $2$; vismaz viens no tiem nedalās ar $3$ un ir meklējamais;

**(C)** spriežot kā iepriekš, starp septiņiem skaitļiem meklēsim tādu, kas nedalās ne ar $2$, ne ar $3$, ne ar $5$. Seši pirmie pēc kārtas ņemtie naturālie skaitļi, dalot ar $6$, dod visus iespējamos atlikumus no $0$ līdz $5$; tie, kas dod atlikumus $1$ un $5$, nedalās ne ar $2$, ne ar $3$.

Šie skaitļi ir vai nu $6k+1$ un $6k+5$ ($k$ - vesels), vai $6k+5$ un $6k+7$ ($k$ - vesels); abos gadījumos vismaz viens no tiem nedalās ar $5$ un der par meklējamo.


# <lo-sample/> LV.NOL.1998.10.4

Izliekta četrstūra $ABCD$ malu $AB$ un $CD$ viduspunkti ir attiecīgi $M$ un $N$. Nogriezņi $BN$ un $CM$ krustojas punktā $S$. Dots, ka stari $AS$ un $DS$ sadala malu $BC$ trīs vienādās daļās. Pierādīt, ka $ABCD$ ir paralelograms.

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

Tā kā $MK$ ir $\triangle ABL$ viduslīnija, tad $MK\parallel AL$. Tāpēc no Talesa teorēmas $MS=SC$. Līdzīgi pierāda, ka $BS=SN$. Tā kā $MBCN$ diagonāles krustojoties dalās uz pusēm, tad $MBCN$ ir paralelograms. No tā seko vajadzīgais.

![](LV.NOL.1998.10.4A.png){ width=100px }


# <lo-sample/> LV.NOL.1998.10.5

Sprīdītis, ierodoties Lutaušu zemē, zina, ka katrs lutausis vai nu vienmēr melo, vai vienmēr runā patiesību, pie tam ne visi ir meļi. Katru dienu Sprīdītis drīkst sapulcināt dažus (vai pat visus) lutaušus (viņš pats izvēlas, cik un kurus) un katram no klātesošajiem pajautāt, cik starp viņiem ir meļu.

Izdomājiet, kā Sprīdītis iespējami mazā dienu skaitā var par katru lutausi uzzināt, vai tas melo, vai runā patiesību.

<u>Nav jāpierāda</u>, ka jūsu piedāvātais dienu skaits ir mazākais iespējamais.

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

Parādīsim, ka Sprīdītis to var izdarīt $2$ dienās.

Pirmajā dienā Sprīdītis sasauc visus lutaušus. Ja visi dod vienādas atbildes, tad visi runā patiesību, un otrā diena nav nepieciešama. Pieņemsim, ka tiek iegūtas $n$ dažādas atbildes, $n\geq 2$. Otrajā dienā Sprīdītis sasauc tādus $n$ lutaušus, kas pirmajā dienā devuši dažādas atbildes (tieši viena šīm atbildēm ir pareiza). Tas lutausis, kas otrajā dienā dos atbildi $n-1$, un tie, kas pirmajā dienā deva tādu pašu atbildi kā viņš, runā taisnību, bet pārējie melo.

(Var pierādīt, ka vienā dienā Sprīdītis uzdevumu ar garantiju veikt nevar.)


# <lo-sample/> LV.NOL.1998.11.1

Dots, ka $0<A<B<C<D$. Pierādīt, ka
$$(A+C)(B+D)<(A+D)(B+C)$$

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

Pierādāmā nevienādība pārveidojas par $(A-B)(D-C)<0$, kas ir acīmredzama.


# <lo-sample/> LV.NOL.1998.11.2

Funkcijas $y=x^2+px+q$ grafiks krusto koordinātu asis trīs dažādos punktos. Vai šo punktu attālumi līdz koordinātu sākumpunktam var būt $3$, $4$ un $5$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Attālumi uz $0x$ ass ir vienādojuma $x^2+px+q=0$ sakņu moduļi, bet attālums uz $0y$ ass ir $|q|$; saskaņā ar Vjeta teorēmu divu pirmo attālumu reizinājumam jābūt vienādam ar trešo. Ar dotajām vērtībām tas nav iespējams.


# <lo-sample/> LV.NOL.1998.11.3

Šaurleņķu trijstūrī $ABC$ zināms, ka $\angle BCA=45^{\circ}$; $AM$ un $BN$ ir šī trijstūra augstumi, $S$ ir malas $AB$ viduspunkts.

Pierādīt, ka nogriežņi $SM$ un $SN$ ir vienādi un perpendikulāri savā starpā.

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

Gan $SN$, gan $SM$ ir mediāna taisnleņķa trijstūrī, kura hipotenūza ir $AB$; tāpēc abi šie nogriežņi vienādi ar $0,5AB$. Tālāk, no $\triangle ASN$ seko, ka $\angle NSA=180^{\circ}-2\cdot \angle A$; līdzīgi $\angle MSB=180^{\circ}-2\cdot \angle B$. Tāpēc $\angle NSM=180^{\circ}-(180^{\circ}-2\cdot \angle A)-(180^{\circ}-2\cdot \angle B)=2(\angle A+\angle B)-180^{\circ}=2(180^{\circ}-45^{\circ})-180^{\circ}=90^{\circ}$.

![](LV.NOL.1998.11.3A.png){ width=150px }


# <lo-sample/> LV.NOL.1998.11.4

Atrast mazāko pozitīvo vērtību, ko var pieņemt izteiksme $56^x-5^y$, ja $x$ un $y$ ir naturāli skaitļi.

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

Skaitlis $56^x$ beidzas ar ciparu $6$, skaitlis $5^y$ - ar ciparu $5$. Tāpēc mazākās hipotētiskās vērtības ir $1$ un $11$. Viegli pārbaudīt, ka $56^2-5^5=3136-3125=11$. Parādīsim, ka nevar būt $56^x-5^y=1$; tad būs parādīts, ka mazākā vērtība ir $11$.

Atverot iekavas vienādībā $56^x=(4+1)^y+1$, redzam, ka labā puse dod atlikumu $2$, dalot ar $4$; savukārt kreisā puse dalās ar $4$. Tāpēc šāda vienādība nevar pastāvēt.


# <lo-sample/> LV.NOL.1998.11.5

Šaha galdiņš sastāv no $8\times 8$ kvadrātiskām rūtiņām ar malas garumu $1$. Karalis apstaigāja visas rūtiņas, katru tieši vienu reizi, un ar pēdējo gājienu atgriezās sākotnējā rūtiņā. (Ar vienu gājienu karalis var pārvietoties par vienu rūtiņu pa horizontāli, pa vertikāli vai pa diagonāli). Kad pēc kārtas savienoja karaļa apstaigāto rūtiņu centrus, attēlojot viņa veikto maršrutu, ieguva slēgtu lauztu līniju, kas pati sevi nekrusto. Kāds ir mazākais un kāds - lielākais iespējamais šīs līnijas garums?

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

Sekojošie zīmējumi parāda, ka ir iespējami garumi $64$ un $36\sqrt{2}+28$.

![](LV.NOL.1998.11.5A.png){ width=200px }

![](LV.NOL.1998.11.5B.png){ width=200px }

Katrs karaļa gājiens ir ar garumu $1$ vai $\sqrt{2}$; tātad mazāks garums par $64$ nav iespējams. Parādīsim, ka maršrutā jābūt vismaz $28$ gājieniem ar garumu $1$; tad būs parādīts, ka $36\sqrt{2}+28$ ir lielākais iespējamais garums.

Aplūkosim tos momentus, kuros karalis nonāk pie kvadrāta malām. Aplūkosim divus viens otram sekojošus šādus momentus. Ja karalis šajos momentos nenonāk blakus rūtiņās, tad šaha galdiņš ar viņa veikto maršrutu tiek sadalīts divās atsevišķās daļās.

Lai tās abas apstaigātu, karaļa maršrutam pašam sevi jākrusto, bet tā ir pretruna. Tātad šaha galdiņa malējās rūtiņas tiek apmeklētas pēc kārtas. Bet divas blakusrūtiņas ir dažādās krāsās. ”Slīpo” gājienu rezultātā karalis savas atrašanās vietas krāsu nemaina. Tātad starp katrām divām secīgām parādīšanās reizēm pie kvadrāta malām karalim jāizdara vismaz viens “taisns” gājiens. Malējo rūtiņu ir $28$, tātad arī “taisno” gājienu ir vismaz $28$.


# <lo-sample/> LV.NOL.1998.12.1

Vai eksistē tādi skaitļi $x$ un $y$, ka vienlaicīgi pastāv vienādības $\operatorname{tg} x = \sin y$ un $\operatorname{ctg} x = \cos y$?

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

Nē, neeksistē; $\operatorname{tg} x \cdot \operatorname{ctg} x=1$, bet $\sin y \cdot \cos y=0,5\sin 2y\leq 0,5$.


# <lo-sample/> LV.NOL.1998.12.2

Atrisināt naturālos skaitļos vienādojumu
$$
x^2 + y^2 = 8z + 6.
$$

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

Skaitļiem $x$ un $y$ jābūt ar vienādām paritātēm. Ja $x=2m$, $y=2n$, tad kreisā puse dalās ar $4$, bet labā puse nedalās (pretruna); ja $x=2m+1$, $y=2n+1$, tad pēc pārveidojumiem iegūstam $m(m+1)+n(n+1)=2z+1$. Tā kā pie $x\in N$ vai nu $x$, vai $x+1$ ir pāra skaitlis, tad kreisajā pusē ir pāra skaitlis, bet labajā - nepāra (pretruna).

Tātad atrisinājuma nav.


# <lo-sample/> LV.NOL.1998.12.3

Izliektā četrstūrī $ABCD$ virsotnes savienotas ar patvaļīgiem malu iekšējiem punktiem (skat. zīm.) Pierādīt: nav iespējams, ka ap visiem iesvīrotajiem četrstūriem var apvilkt riņķa līnijas.

![](LV.NOL.1998.12.3.png){ width=200px }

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

Pieņemsim pretējo. Tad $\angle 1=180^{\circ}-\alpha$; tā kā arī $\angle 5=180^{\circ}-\alpha$, tad $\angle 1=\angle 5$. Līdzīgi $\angle 2=\angle 6$, $\angle 3=\angle 7$, $\angle 4=\angle 8$. Tāpēc $\angle 1+\angle 2+\angle 3+\angle 4=\angle 5+\angle 6+\angle 7+\angle 8=360^{\circ}$. Bet $\angle 1+\angle 2+\angle 3+\angle 4<\angle A+\angle B+\angle C+\angle D=360^{\circ}$ - pretruna.

![](LV.NOL.1998.12.3A.png){ width=200px }


# <lo-sample/> LV.NOL.1998.12.4

Atrast mazāko no tādiem naturāliem $n$, ka nevienādība
$$
|x - 1| + |x - 2| + \ldots + |x - n| \geq 1998
$$
izpildās visām $x$ vērtībām.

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

Ja $n=2k+1$, $k\leq 44$, tad pie $x=k+1$ summas vērtība ir
$$
k+(k-1)+\ldots+2+1+0+1+2+\ldots+k=2(1+2+\ldots+k)=k(k+1)\leq 44\cdot 45=1980<1998.
$$

Ja $n=2k$, $k\leq 44$, tad pie $x=k+0,5$ summas vērtība ir
$$
(k-0,5)+(k-1,5)+\ldots+0,5+0,5+\ldots+(k-0,5)=1+3+\ldots+(2k-1)=k^2\leq 44^2=1936<1998.
$$

Ja $n=90$, tad
$$
S=(|x-1|+|90-x|)+(|x-2|+|89-x|)+\ldots+(|x-45|+|46-x|)\geq
$$
$$
\geq |x-1+90-x|+|x-2+89-x|+\ldots+|x-45+46-x|=1+3+\ldots+87+89=45^2=2025>1998.
$$

Tātad meklējamā vērtība ir $90$.


# <lo-sample/> LV.NOL.1998.12.5

Kādā pilsētā dzīvo $3n$ iedzīvotāji, $n$ - naturāls skaitlis. Katriem diviem iedzīvotājiem ir vismaz viens kopīgs paziņa. Pierādīt, ka var izvēlēties $n$ iedzīvotājus tā, ka katrs no pārējiem $2n$ iedzīvotājiem pazīst vismaz vienu izvēlēto.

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

Ja $n=1$, tas ir acīmredzami. Pieņemam, ka $n>1$.

Sauksim iedzīvotāju grupu par labu, ja katrs no pārējiem iedzīvotājiem pazīst vismaz vienu šajā grupā. Katra iedzīvotāja visi paziņas veido labu grupu (jāpierāda!). Pieņemsim no pretējā, ka nav labas grupas ar $\leq n$ iedzīvotājiem, tad katram iedzīvotājam ir $\geq n+1$ paziņa. Aplūkosim kādu iedzīvotāju $X$ un $n-1$ no viņa paziņām. Saskaņā ar pieņēmumu var atrast tādu $Y$, kas nepazīst nevienu no šiem $n$ cilvēkiem. Tā kā $Y$ ir vismaz $n+1$ paziņa, tad ir ne vairāk kā $3n-(n+1)-(n-1)-2=n-2$ cilvēki, kas nepazīst ne $X$, ne $Y$. Šie cilvēki kopā ar $X$ un $Y$ veido labu grupu ar $\leq n$ cilvēkiem (jāpierāda!). Iegūta pretruna, tātad eksistē laba grupa ar $\leq n$ cilvēkiem. Pievienojot tai, ja vajadzīgs, dažus patvaļīgus citus cilvēkus, iegūstam labu grupu ar tieši $n$ cilvēkiem.
