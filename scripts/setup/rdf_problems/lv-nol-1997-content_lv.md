# <lo-sample/> LV.NOL.1997.5.1

Zināms, ka $a, x, y, z$ -- dažādi cipari. Apskatīsim trīsciparu skaitļu virkni $\overline{xzy}, \overline{yaz}, \overline{yax}, \overline{zxa}$. Vai var būt, ka šajā virknē katrs nākošais skaitlis lielāks par iepriekšējo?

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

Pieņemsim, ka šajā virknē katrs nākošais skaitlis lielāks par iepriekšējo. Lielāks ir tas skaitlis, kuram lielāks ir vecākās šķiras cipars. Aplūkojot pirmo, otro un ceturto skaitli, iegūstam, ka $x<y<z$. Salīdzinot $2.$ un $3.$ skaitli, iegūstam $z<x$; tā ir pretruna.


# <lo-sample/> LV.NOL.1997.5.2

Kādu mazāko skaitu mazo trijstūrīšu var nokrāsot melnus tā, lai katram mazajam baltajam trijstūrītim būtu kopīga mala ar vismaz vienu melno (skat. 47.1. zīm.).

![](LV.NOL.1997.5.2.png){ width=150px }

47.1. zīm.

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

Atbilde: $4$. Kā to izdarīt, redzams 48.4. zīmējumā. Ar mazāk nekā četriem iekrāsotiem trijstūriem nepietiek, jo katrā no atzīmētajiem trijstūriem, kas sastāv no četriem maziem trijstūriem, vismaz vienam ir jābūt melnam; citādi centrālajam mazajam trijstūrim uzdevuma prasības neizpildās.

![](LV.NOL.1997.5.2A.png){ width=150px }

48.4. zīm.


# <lo-sample/> LV.NOL.1997.5.3

Divi piecciparu skaitļi katrs satur visus ciparus no $1$ līdz $5$ ieskaitot. Pierādīt, ka to summā vismaz viens cipars ir pāra cipars.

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

Ja kādā šķirā rodas pārnesums, tad pašā labējā no šīm šķirām summā ir pāra cipars $0$. Ja pārnesumu nav, tad summā visi nepāra cipari var būt tikai tad, ja visās šķirās saskaita pāra un nepāra ciparus, bet pāra un nepāra ciparu skaits šiem skaitļiem nevar būt vienāds, jo kopā to ir $5$.


# <lo-sample/> LV.NOL.1997.5.4

Uzrādīt $8$ monētu komplektu, kuru izmantojot, var samaksāt jebkuru naudas summu no $1$ santīma līdz $1$ latam ieskaitot. (Piezīme: maksāšana notiek bez naudas izdošanas. Pieejamas monētas $1$s, $2$s, $5$s, $10$s, $20$s, $50$s, $1$Ls un $2$Ls vērtībā).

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

Der, piemēram, šāda monētu kopa: $1$s, $2$s, $2$s, $5$s, $10$s, $20$s, $20$s, $50$s. Ar pirmajām $4$ monētām var nomaksāt jebkuru summu no $1$s līdz $9$s, ar pēdējām četrām -- jebkuru summu $10$s, $20$s, $\ldots$, $100$s; tātad var samaksāt arī jebkuru divciparu skaitu santīmu.


# <lo-sample/> LV.NOL.1997.5.5

Kāsītis sastāv no diviem vienāda garuma stienīšiem, kas ar galiem salodēti taisnā leņķī viens pret otru (skat. 47.2. zīm.). Vai no vienādiem kāsīšiem var salikt

**(A)** kvadrātisku režģi ar izmēriem $5\cdot 5$ kvadrātiskas rūtiņas (skat. 47. 3. zīm.).

**(B)** taisnstūra režģi ar izmēriem $5\cdot 7$ kvadrātiskas rūtiņas (skat. 47.4. zīm.)?

![](LV.NOL.1997.5.5.png){ width=300px }

47.2. zīm.

47.3. zīm.

47.4. zīm.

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

**(A)** jā, var. Skat. 47.5. zīm.

![](LV.NOL.1997.5.5A.png){ width=100px }

47.5. zīm.

**(B)** nē, to nevar izdarīt. Katrā kāsītī ir viens horizontāls un viens vertikāls posms, bet veidojamajā režģī horizontālo un vertikālo līniju garumi ir dažādi.


# <lo-sample/> LV.NOL.1997.6.1

Vai iespējama vienādība $a,bc=\overline{ab}:c$?

(Piezīme: $a,bc$ ir decimāldaļa ar ciparu $a$ pirms komata un cipariem $b$ un $c$ aiz komata; $\overline{ab}$ ir divciparu skaitlis.)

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

Doto vienādību var pārrakstīt šādi: $a+0.1b+0.01c=(10a+b):c$. Pareizinot vienādību ar $100c$, iegūstam $100ac+10bc+c^2=1000a+100b$; tātad $c$ dalās ar $10$, bet tas nav iespējams, jo $c$ ir cipars, kas nav $0$.


# <lo-sample/> LV.NOL.1997.6.2

Vai skaitļu $1+\frac{3}{5}, 1+\frac{3}{6}, 1+\frac{3}{7}, \ldots, 1+\frac{3}{1996}, 1+\frac{3}{1997}$ reizinājums ir vesels skaitlis?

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

Meklējamais reizinājums ir
$$
\frac{8}{5}\cdot\frac{9}{6}\cdot\frac{10}{7}\cdot\frac{11}{8}\cdot\frac{12}{9}\cdot\ldots\cdot\frac{1998}{1995}\cdot\frac{1999}{1996}\cdot\frac{2000}{1997}=\frac{1998\cdot1999\cdot2000}{5\cdot6\cdot7},
$$
kas nav vesels skaitlis, jo neviens no skaitītājā esošajiem reizinātājiem nedalās ar $7$.


# <lo-sample/> LV.NOL.1997.6.3

Pierādīt, ka sešciparu skaitlis dalās ar $13$ tādā un tikai tādā gadījumā, ja ar $13$ dalās tā pirmo trīs ciparu un pēdējo trīs ciparu veidoto skaitļu starpība (mazinātājs varētu sākties ar vienu vai vairākām nullēm).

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

Apgalvojums seko no vienādības
$$
\overline{abcdef}=1000\cdot\overline{abc}+\overline{def}=1001\cdot\overline{abc}+\left(\overline{def}-\overline{abc}\right)=13\cdot77\cdot\overline{abc}+\left(\overline{def}-\overline{abc}\right).
$$
No šejienes redzams, ka $\overline{abcdef}$ dalās ar $13$ tad un tikai tad, kad $\overline{def}-\overline{abc}$ dalās ar $13$.


# <lo-sample/> LV.NOL.1997.6.4

Kvadrāts sastāv no $6\cdot 6$ rūtiņām. Tas pilnībā pārklāts ar $18$ taisnstūriem, katram no kuriem izmēri ir $1\cdot 2$ rūtiņas. Aplūkojam tos $6$ taisnstūrus, kas pārklāj vienas diagonāles rūtiņas. Pierādīt, ka $3$ no tiem vērsti no šīs diagonāles uz vienu pusi, bet $3$ -- uz otru.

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

Izkrāsojam kvadrāta rūtiņas šaha galdiņa kārtībā. Pieņemsim, ka minētie taisnstūri pārklāj melno diagonāli. Katrā pusē no tās balto rūtiņu ir par $3$ vairāk nekā melno. Lai tās pārsegtu, nepieciešami tieši $3$ taisnstūri, kas daļēji atrodas uz minētās diagonāles.


# <lo-sample/> LV.NOL.1997.6.5

Klasē daži skolēni draudzējas, bet citi -- nē (draudzības ir abpusējas). Katram ir vismaz viens draugs. Pierādīt, ka daļa skolēnu var doties uz matemātikas olimpiādi, bet pārējie -- uz fizikas olimpiādi tā, ka katrs skolēns varēs uzzināt informāciju par olimpiādi, kurā nav piedalījies, no kāda sava drauga -- šīs olimpiādes dalībnieka.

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

Piešķiram patvaļīgam skolēnam numuru $1$; viņa draugiem -- numuru $2$; šo draugu draugiem, kam vēl nav numuru, piešķiram numuru $3$, utt. Ja šim procesam beidzoties, visiem skolēniem vēl nav numuru, tad izvēlamies vienu no atlikušajiem, piešķiram tam numuru $1$ un atkārtojam numuru piešķiršanas procedūru. Pēc tam uz matemātikas olimpiādi nosūtām skolēnus ar nepāra numuriem, bet uz fizikas olimpiādi -- skolēnus ar pāra numuriem.


# <lo-sample/> LV.NOL.1997.7.1

Jānim ir trīs reizes vairāk pastmarku nekā Andrim. Ja Jānis atdos $10$ pastmarkas Andrim, tad zēniem piederošo pastmarku attiecība kļūs $2:1$. Cik pastmarku ir Jānim?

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

Apzīmējot Andra pastmarku skaitu ar $x$, iegūstam vienādojumus

$$
\frac{3x-10}{x+10}=2 \quad \text{un} \quad \frac{3x-10}{x+10}=\frac{1}{2},
$$

no kuriem $x=30$ un $x=6$. Tātad Jānim ir $90$ vai $18$ pastmarkas.


# <lo-sample/> LV.NOL.1997.7.2

Kādu lielāko daudzumu naturālu skaitļu var uzrakstīt rindā tā, ka vienlaicīgi izpildītos $2$ īpašības:

**(A)** katru četru pēc kārtas uzrakstīto skaitļu summa ir nepāra skaitlis,

**(B)** katru piecu pēc kārtas uzrakstīto skaitļu summa ir pāra skaitlis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piemērs $1,1,1,2,1,1,1$ parāda, ka var uzrakstīt $7$ skaitļus. Pierādīsim, ka $8$ skaitļus (tātad arī vairāk) tā uzrakstīt nevar. Apzīmēsim šos skaitļus ar $a,b,c,d,e,f,g,h$. Tā kā skaitļi $a+b+c+d$ un $b+c+d+e$ ir nepāra skaitļi, tad skaitļu $a$ un $e$ paritātes ir vienādas (apzīmēsim $a\approx e$); tā kā skaitļi $a+b+c+d+e$ un $b+c+d+e+f$ ir pāra skaitļi, tad skaitļu $a$ un $f$ paritātes ir vienādas ($f\approx a\approx e$). Līdzīgi pierāda, ka $f\approx g\approx h$. Tātad skaitļu $e,f,g,h$ paritātes ir vienādas, un to summa ir pāra skaitlis; tā ir pretruna.


# <lo-sample/> LV.NOL.1997.7.3

Plaknē uzzīmēti trīs leņķi, kuru kopīgā daļa ir daudzstūris.

**(A)** Pierādīt, ka šim daudzstūrim var būt $3$, $4$, $5$, $6$, $7$, $8$ malas, ja minēto leņķu lielumi var arī pārsniegt $180^{\circ}$.

**(B)** Cik malu var būt šim daudzstūrim, ja zināms, ka minētie leņķi visi mazāki par $180^{\circ}$?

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

**(A)** Skat. 47.6. zīmējumu.

![](LV.NOL.1997.7.3A.png){ width=500px }

47.6. zīm.

**(B)** Šajā gadījumā daudzstūris ir izliekts, tāpēc uz katras leņķa malas atrodas augstākais viena daudzstūra mala, un daudzstūra malu skaits nepārsniedz $6$; piemēros redzams, ka malu skaits var būt $3$, $4$, $5$, $6$.


# <lo-sample/> LV.NOL.1997.7.4

Vai var atrast $10$ tādus naturālus skaitļus, lai katru divu skaitļu summas dalījums ar jebkuru trešo skaitli arī būtu viens no šiem skaitļiem?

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

Nē, nevar. Pieņemsim, ka abi mazākie skaitļi ir $a$ un $b$, bet abi lielākie skaitļi ir $x$ un $y$. Tad $\frac{a+b}{x}$ un $\frac{a+b}{y}$ var pieņemt tikai vērtību $1$; tāpēc $x=y$, bet tā ir pretruna.


# <lo-sample/> LV.NOL.1997.7.5

Dots, ka $n$ -- kaut kāds naturāls skaitlis. Skaitlim $2^n$ atrodam ciparu summu. Iegūtajai summai atkal atrodam ciparu summu, utt. Pieņemsim, ka kādreiz iegūsim desmitciparu skaitli. Pierādīt, ka tam ir vismaz divi vienādi cipari.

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

Ja iegūtajam skaitlim visi cipari būtu dažādi, tad to summa būtu $0+1+2+\cdots+9=45$; t.i., šis skaitlis dalītos ar $9$. Bet tad arī skaitlim $2^n$ jādalās ar $9$, taču $2^n$ ar $9$ nedalās.


# <lo-sample/> LV.NOL.1997.8.1

Mainīgie lielumi $x$ un $y$, kā arī $z$ un $t$ ir apgriezti proporcionāli savā starpā, bet $y$ un $z$ -- tieši proporcionāli savā starpā. Kāda veida proporcionalitāte pastāv starp $x$ un $t$?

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

Dots, ka $x=\frac{a}{y}$, $z=\frac{c}{t}$, $y=b\cdot z$. No šejienes seko, ka $x=\frac{a}{bc}\cdot t$; tātad $x$ un $t$ ir tieši proporcionāli lielumi.


# <lo-sample/> LV.NOL.1997.8.2

Kāds lielākais malu skaits var būt daudzstūrim, kura visu leņķu lielumi izsakās ar veseliem skaitļiem grādu?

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

Lielākais malu skaits šādam daudzstūrim var būt $360$; tiešām regulāram $360$-stūrim visi leņķi ir $179^{\circ}$ lieli. Izliektam $n$-stūrim ārējo leņķu summa ir $360^{\circ}$. Katram ārējam leņķim jābūt vismaz $1^{\circ}$ lielam; tātad $n\leq 360$.


# <lo-sample/> LV.NOL.1997.8.3

Dots, ka $\angle A = \angle B$ (skat. 47.5. zīm.).

![](LV.NOL.1997.8.3.png){ width=250px }

47.5. zīm.

Abu leņķu malas pieskaras riņķa līnijai. Pierādīt, ka trijstūru $BMK$ un $AMN$ perimetri ir vienādi.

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

Katra aplūkojamā trijstūra perimetrs ir no $A$ resp. no $B$ vilkto pieskaru garumu summa (skat. 47.7. zīm.). Tiešām, no pieskaru īpašībām seko, ka

$$AM+AN+MN=(AM+MK)+(AN+NK)=(AM+MP)+(AN+NL)=AP+AL$$

Pieskaru vienādība, kas vilktas no punktiem $A$ un $B$, seko no leņķu $A$ un $B$ vienādības (pagriežot leņķi $A$, tas attēlojas par leņķi $B$).

![](LV.NOL.1997.8.3A.png){ width=200px }

47.7. zīm.


# <lo-sample/> LV.NOL.1997.8.4

Vai eksistē tādi $4$ dažādi naturāli skaitļi, ka katru divu reizinājums dalās ar abu pārējo summu?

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

Jā, var izvēlēties piemēram šādus skaitļus: $7!\cdot 1$, $7!\cdot 2$, $7!\cdot 3$, $7!\cdot 4$.


# <lo-sample/> LV.NOL.1997.8.5

Taisnstūris sadalīts vienādās kvadrātiskās rūtiņās. Divas ārējās rūtiņu joslas gar katru malu ir baltas; dažas no pārējām rūtiņām nokrāsotas melnas, citas baltas. Katrā rūtiņā ierakstām tās blakus rūtiņu skaitu, kam ir cita krāsa nekā šai rūtiņai (rūtiņas sauc par blakus rūtiņām, ja tām ir kopīga mala).

Pierādīt, ka visu ierakstīto skaitļu summa

**(A)** ir pāra skaitlis,

**(B)** dalās ar $4$.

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

**(A)** visu skaitļu summā katrs blakus esošo dažādu krāsu rūtiņu pāris ir ieskaitīts divas reizes; tātad visa summa ir pāra skaitlis;

**(B)** iedomāsimies, ka vienu melnu rūtiņu pārkrāsojam baltu. Ja tā robežojusies ar $x$ baltām un $(4-x)$ melnām rūtiņām, tad ierakstīto skaitļu summa pamazinās par $2x$ un palielinās par $2 \cdot (4-x)$, t.i., mainās par skaitli $8-4x$, tātad par skaitli, kas dalās ar $4$. Kad visas rūtiņas pārkrāsotas baltas, šī summa ir $0$; tātad arī sākumā šī summa dalījās ar $4$.


# <lo-sample/> LV.NOL.1997.9.1

Kādas ir tās $a$ vērtības, pie kurām vienādojumiem

$$x^2 - 6x + a = 0 \quad \text{un} \quad x^2 - 2ax + 25 = 0$$

nav kopēju sakņu, bet abiem kopā ir tieši $3$ dažādas saknes.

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

Vienam diskriminantam jābūt nullei, tātad $a=9$ vai $a=\pm 5$. Šīs vērtības jāpārbauda. Redzam, ka der tikai vērtības $a=9$ un $a=5$. Ja $a=-5$, tad viena sakne vienādojumiem sakrīt.


# <lo-sample/> LV.NOL.1997.9.2

Izliektā četrstūrī $ABCD$ leņķu $\angle ABC$ un $\angle ADC$ bisektrises paralēlas savā starpā. Pierādīt, ka $\angle BAD = \angle BCD$.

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

(Skat. 47.7. zīm.).

![](LV.NOL.1997.9.2A.png){ width=250px }

47.7. zīm.

No bisektrises un kāpšļu leņķu īpašībām iegūstam
$$
\angle C = 180^{\circ} - (\angle CKD + \angle CDK) = 180^{\circ} - (\angle CBL + \angle KDA) =
180^{\circ} - (\angle ABL + \angle BLA) = \angle A.
$$


# <lo-sample/> LV.NOL.1997.9.3

**(A)** Uz šaha galdiņa novietoti $25$ zirdziņi. Pierādīt, ka no tiem var izvēlēties $13$ tā, ka neviens no izvēlētajiem neapdraud nevienu citu izvēlēto;

**(B)** vai noteikti var izvēlēties $14$ zirdziņus ar šādu īpašību?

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

**(A)** Vai nu uz melnajiem, vai baltajiem lauciņiem atrodas vismaz $13$ zirdziņi. Tie noteikti neapdraud viens otru;

**(B)** zirdziņus uz šaha galdiņa izvietosim $12$ pāros (katrā pārī viens zirdziņš apdraud otru) un vēl viens zirdziņš; ja izvēlēsimies $14$ zirdziņus, tad no kāda pāra būs paņemti divi zirdziņi. Tie viens otru apdraudēs.


# <lo-sample/> LV.NOL.1997.9.4

**(A)** Atrast kaut vienu tādu naturālu skaitli $n$, ka $\frac{n}{2}$ ir naturāla skaitļa kubs, $\frac{n}{3}$ ir naturāla skaitļa kvadrāts, bet $\frac{n}{5}$ ir naturāla skaitļa piektā pakāpe;

**(B)** pierādīt, ka ir bezgalīgi daudz šādu naturālu skaitļu $n$.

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

**(A)** skaitli $n$ meklēsim formā $2^a \cdot 3^b \cdot 5^c$. Tad $2^{a-1} \cdot 3^b \cdot 5^c$ ir naturāla skaitļa kubs; tātad skaitļi $a-1$, $b$ un $c$ dalās ar $3$; skaitlis $2^a \cdot 3^{b-1} \cdot 5^c$ ir naturāla skaitļa kvadrāts; tas nozīmē, ka skaitļi $a$, $b-1$ un $c$ dalās ar $2$; līdzīgi iegūstam, ka skaitļi $a$, $b$, $c-1$ dalās ar $5$. Redzam, ka der, piemēram, šādi skaitļi $a=10$, $b=15$, $c=6$.

**(B)** var izvēlēties bezgalīgi daudz šādus skaitļus formā $2^{10} \cdot 3^{15} \cdot 5^6 \cdot m^{30}$.


# <lo-sample/> LV.NOL.1997.9.5

Trijstūrī $ABC$ no virsotnēm $A$ un $B$ novilkti augstumi $AM$ un $BN$. Dots, ka $BC=2\cdot AM$ un $AC=2\cdot BN$.

Aprēķināt trijstūra $ABC$ leņķus.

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

Tā kā $S_{ABC}=\frac{1}{2}BC\cdot AM=AM^2$ un $S_{ABC}=\frac{1}{2}AC\cdot BN=BN^2$, tad $AM=BN$ un $BC=AC$; tas nozīmē, ka trijstūris $ACB$ ir vienādsānu. No taisnleņķa trijstūra $AMC$ seko, ka $\angle C=30^{\circ}$ (šaurais leņķis, kura pretkatete ir puse no hipotenūzas); tāpēc $\angle A=\angle B=75^{\circ}$.


# <lo-sample/> LV.NOL.1997.10.1

Kas lielāks: $\sqrt{1997}-\sqrt{1996}$ vai $\sqrt{1996}-\sqrt{1995}$?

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

No vienādības

$$
\sqrt{a+1}-\sqrt{a}=\frac{(\sqrt{a+1}-\sqrt{a})\cdot(\sqrt{a+1}+\sqrt{a})}{\sqrt{a+1}+\sqrt{a}}=\frac{1}{\sqrt{a+1}+\sqrt{a}}
$$

seko, ka

$$
\sqrt{1997}-\sqrt{1996}=\frac{1}{\sqrt{1997}+\sqrt{1996}}<\frac{1}{\sqrt{1996}+\sqrt{1995}}=\sqrt{1996}-\sqrt{1995}.
$$


# <lo-sample/> LV.NOL.1997.10.2

Taisnleņķa trijstūra katešu garumi ir $a$ un $b$, hipotenūzas garums ir $c$. Pret hipotenūzu novilktā augstuma garums ir $h$. Vai var pastāvēt vienādība

$$c+h=a+b\ ?$$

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

Izsakot trijstūra laukumu divos veidos, iegūstam $a\cdot b=c\cdot h$. Aplūkosim vienādojumu sistēmu

$$
\begin{cases}
a\cdot b=c\cdot h,\\
a+b=c+h;
\end{cases}
$$

no Vjeta teorēmai apgrieztās teorēmas seko, ka $a=c$ un $b=h$, vai $a=h$ un $c=b$; taču vienādības $a=c$ un $c=b$ nav iespējamas, tāpēc aplūkojamā vienādība nav iespējama.


# <lo-sample/> LV.NOL.1997.10.3

Trīs vienādas riņķa līnijas iet caur punktu $C$; divas no tām (ar centriem $A$ un $B$) iet atbilstoši caur $B$ un $A$. Trešā riņķa līnija krusto abas minētās riņķa līnijas punktos $M$ un $N$ (skat. 47.1. zīm.).

![](LV.NOL.1997.10.3.png){ width=150px }

47.1. zīm.

Pierādīt, ka $MN\parallel AB$.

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

Apzīmēsim trešā riņķa centru ar $S$ (skat 47.8.zīm.).

![](LV.NOL.1997.10.3A.png){ width=150px }

47.8. zīm.

Tad četrstūri $ACSM$ un $BCSN$ ir rombi; tāpēc $NB\parallel SC$ un $SC\parallel MA$. Tā kā bez tam $NB=NA$ (kā vienādu riņķu rādiusi), tad $AMNB$ ir paralelograms, tāpēc $MN\parallel AB$, kas arī bija jāpierāda.


# <lo-sample/> LV.NOL.1997.10.4

Pierādīt, ka no katriem

**(A)** trim,

**(B)** pieciem,

**(C)** septiņiem

pēc kārtas ņemtiem naturāliem skaitļiem var izvēlēties vienu tā, ka tas ir savstarpējs pirmskaitlis ar katru no pārējiem.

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

**(A)** no skaitļiem $n$, $n+1$, $n+2$ var izvēlēties skaitli $n+1$;

**(B)** katri divi no pieciem pēc kārtas ņemtiem skaitļiem atšķiras par $1$, $2$, $3$ vai $4$. No šiem skaitļiem izvēlēsimies tādu, kurš nedalās ne ar $2$, ne ar $3$. Tas būs savstarpējs pirmskaitlis ar visiem pārējiem skaitļiem.

**(C)** katri divi no septiņiem pēc kārtas ņemtiem skaitļiem atšķiras par $1$, $2$, $3$, $4$, $5$ vai $6$. Starp tiem ir vismaz $3$ nepāra skaitļi $n$, $n+2$, $n+4$. No šiem skaitļiem tikai viens var dalīties ar $3$ un viens var dalīties ar $5$. Atlikušais skaitlis apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.NOL.1997.10.5

Iestādē strādā $100$ cilvēku. Katrs draudzējas ar $67$ saviem kolēģiem (draudzības ir abpusējas). Pierādīt, ka var izvēlēties tādus $4$ iestādes darbiniekus, kas visi draudzējas savā starpā.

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

Izvēlēsimies patvaļīgu cilvēku $A$ un apskatīsim tā $67$ draugu kopu $K$. Ņemam patvaļīgu cilvēku $B$ no $K$. Ārpus kopas $K$ ir tikai $33$ cilvēki, tāpēc var atrast tādu cilvēku $C$ no $K$, kas draudzējas ar $B$. Katram no cilvēkiem $B$ un $C$ ārpus kopas $K$ ir augstākais $33$ draugi, tāpēc katram no viņiem ir vismaz $34$ draugi kopā $K$. Tā kā $34+34>67$, tad kopā $K$ ir cilvēks $D$, kas draudzējas gan ar $B$, gan ar $C$. Cilvēku grupa $A,B,C,D$ der par meklējamo.


# <lo-sample/> LV.NOL.1997.11.1

Vai eksistē tādi skaitļi $a,b,c,d,e$, ka

$$|a-b|+|b-c|+|c-d|+|d-e|+|e-a|=1997?$$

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

Izvēlēsimies skaitļus tā, ka izpildās nevienādības $a<b<c<d<e$. Tad dotā summa ir vienāda ar
$$
|a-b|+|b-c|+|c-d|+|d-e|+|e-a|=b-a+c-b+d-c+e-d+e-a=2(e-a).
$$
Ņemot $e=a+\frac{1}{2}\cdot 1997$, iegūstam prasīto vienādību.


# <lo-sample/> LV.NOL.1997.11.2

Dots, ka $a$ un $b$ -- naturāli skaitļi. Zināms, ka eksistē tāds naturāls skaitlis $n$, ka $an+b$ dalās ar $2$, un eksistē tāds naturāls skaitlis $m$, ka $am+b$ dalās ar $3$. Pierādīt, ka eksistē tāds naturāls skaitlis $k$, ka $ak+b$ dalās ar $6$.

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

Izvēlēsimies $k$ tā, lai izpildītos kongruences $k\equiv n \pmod{2}$ un $k\equiv m \pmod{3}$. To var izdarīt, izmantojot šādu tabulu

|  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|
| $n\pmod{2}=$ | $0$ | $0$ | $0$ | $1$ | $1$ | $1$ |
| $m\pmod{3}=$ | $0$ | $1$ | $2$ | $0$ | $1$ | $2$ |
| $k=$ | $6$ | $4$ | $2$ | $3$ | $1$ | $5$ |

Tad $ak+b\equiv an+b\equiv 0 \pmod{2}$ un $ak+b\equiv am+b\equiv 0 \pmod{3}$; tātad $ak+b$ dalās ar $6$.


# <lo-sample/> LV.NOL.1997.11.3

Dots, ka $a+b+c+d=0$. Apzīmējam $x=ab+ac+cd$ un $y=ad+bc+bd$. Vai abas izteiksmes $2x+y$ un $2y+x$ var vienlaicīgi būt pozitīvas?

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

Ievērosim, ka
$$
(2x+y)+(x+2y)=3(x+y)=3(ab+ac+cd+ad+bc+bd)=
$$
$$
3\cdot \frac{1}{2}\left((a+b+c+d)^2-a^2-b^2-c^2-d^2\right)=3\left(\frac{1}{2}(-a^2-b^2-c^2-d^2)\right)<0.
$$
Tāpēc abas izteiksmes $2x+y$ un $2y+x$ nevar vienlaicīgi būt pozitīvas.


# <lo-sample/> LV.NOL.1997.11.4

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

Gan $SN$, gan $SM$ ir mediānas taisnleņķa trijstūros, kuru hipotenūza ir $AB$ (skat. 47.9. zīm.).

![](LV.NOL.1997.11.4A.png){ width=250px }

47.9. zīm.

Tāpēc abi šie nogriežņi ir vienādi ar $0.5 \cdot AB$. Aplūkojot vienādsānu trijstūri $ASN$, iegūstam

$$\angle NSA = 180^{\circ} - 2 \cdot \angle A; \text{ līdzīgi } \angle MSB = 180^{\circ} - 2 \cdot \angle B.$$

Tāpēc

$$\angle NSM = 180^{\circ} - (180^{\circ} - 2 \cdot \angle A) - (180^{\circ} - 2 \cdot \angle B) = 2 \cdot (\angle A + \angle B) - 180^{\circ} =$$

$$2 \cdot (180^{\circ} - 45^{\circ}) - 180^{\circ} = 90^{\circ}.$$


# <lo-sample/> LV.NOL.1997.11.5

Jānis un Andris spēlē sekojošu spēli. Rindā uzrakstīti naturāli skaitļi no $1$ līdz $1997$ ieskaitot. Zēni pārmaiņus izsvītro pa vienam vēl neizsvītrotam skaitlim (pirmais svītro Jānis), kamēr paliek tieši divi neizsvītroti skaitļi. Jānis grib, lai to starpības modulis būtu iespējami liels. Kādu lielāko moduli Jānis var panākt, pieņemot, ka Andris traucē viņam, cik iespējams?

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

Atbilde: $999$.

1) Parādīsim, kā Jānis var panākt, lai beigās palikušo skaitļu starpība būtu $999$. Ar pirmo gājienu Jānis izsvītro skaitli $999$. Tālāk Jānis sadala atlikušos skaitļus pāros $(1, 1000)$, $(2, 1001)$, $(3, 1002)$, $\ldots$, $(998, 1997)$. Kad Andris izsvītro kādu skaitli, Jānis sekojošajā gājienā izsvītro otru skaitli no tā paša pāra. Skaidrs, ka beigās paliks skaitļi no viena pāra; to starpība ir $999$.

2) Parādīsim, ka Andris var panākt, lai beigās palikušo skaitļu starpība nepārsniedz $999$. Andris ar katru gājienu svītro mazāko vēl neizsvītroto skaitli. Tā kā Andris izpilda $997$ gājienus, tad skaitļi no $1$ līdz $997$ noteikti būs izsvītroti. Lielākā iespējamā starpība starp atlikušajiem skaitļiem ir $1997 - 998 = 999$.


# <lo-sample/> LV.NOL.1997.12.1

Atrisināt vienādojumu $\sin 3x+\sin 2x=\sin x$.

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

Vienādojumu pārveidojam

$$\sin 3x - \sin x + \sin 2x = 0$$

$$2 \sin x \cos 2x + 2 \sin x \cos x = 0$$

$$2 \sin x \cdot (\cos x + \cos 2x) = 0$$

$$\sin x \cdot (2 \cos^2 x + \cos x - 1) = 0,$$

no kurienes $x = \pi n$, $x = \pm \frac{\pi}{3} + 2\pi k$ $(n, k \in \mathbb{Z})$.


# <lo-sample/> LV.NOL.1997.12.2

Dots, ka $n$ ir pirmskaitlis, $n>5$. Pierādīt, ka

$$
n^4-5n^2+4
$$

dalās ar $45$.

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

Izteiksmi var pārveidot formā

$$
n^4-5n^2+4=(n^2-1)\cdot(n^2-4)=(n-2)\cdot(n-1)\cdot(n+1)\cdot(n+2).
$$

Viens no $5$ pēc kārtas ņemtiem skaitļiem $n-2; n-1; n; n+1; n+2$ dalās ar $5$ (bet tas nav $n$, jo $n$ ir pirmskaitlis); tāpēc reizinājums dalās ar $5$. Tā kā $n$ nedalās ar $3$, tad no diviem skaitļiem $n-2$ un $n-1$ viens dalās ar $3$; ja $n-2$ dalās ar $3$, tad arī $n+1$ dalās ar $3$; ja $n-1$ dalās ar $3$, tad arī $n+2$ dalās ar $3$. Tātad viss reizinājums dalās ar $9$. Ja skaitlis dalās ar $5$ un $9$, tad tas dalās ar $45$.


# <lo-sample/> LV.NOL.1997.12.3

Izliektā četrstūrī $ABCD$ virsotnes savienotas ar patvaļīgiem malu iekšējiem punktiem (skat. 48.1. zīm.).

Pierādīt, ka nav iespējams ap visiem iezīmētajiem četrstūriem apvilkt riņķa līnijas.

![](LV.NOL.1997.12.3.png){ width=200px }

48.6. zīm.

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

Skat. 47.10. zīm. Ja ap iekrāsotajiem četrstūriem var apvilkt riņķa līnijas, tad, izmantojot vienādību, ka ievilkta četrstūra pretējo leņķu summa ir $180^{\circ}$, iegūstam

![](LV.NOL.1997.12.3A.png){ width=250px }

47.10. zīm.

$\angle 1=\angle 5$, $\angle 2=\angle 6$, $\angle 3=\angle 7$, $\angle 4=\angle 8$. Taču

$\angle 1+\angle 2+\angle 3+\angle 4<\angle A+\angle B+\angle C+\angle D=360^{\circ}$, bet

$\angle 5+\angle 6+\angle 7+\angle 8=360^{\circ}$; tā ir pretruna.


# <lo-sample/> LV.NOL.1997.12.4

Dots, ka $a, b, c, d$ -- pozitīvi skaitļi. Pierādīt, ka

$$
2\cdot \frac{(c+d)^2}{c^2+d^2}\le \frac{(a+b)^2}{ab}.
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

Vispirms ievērosim, ka

$$
2\cdot\frac{(c+d)^2}{c^2+d^2}=2\cdot\frac{c^2+d^2+2cd}{c^2+d^2}\le 2\cdot\frac{c^2+d^2+c^2+d^2}{c^2+d^2}=4.
$$

Līdzīgi iegūstam, ka

$$
\frac{(a+b)^2}{ab}\ge \frac{a^2+b^2+2ab}{ab}\ge \frac{4ab}{ab}=4.
$$

No šejienes seko prasītā nevienādība.


# <lo-sample/> LV.NOL.1997.12.5

Dots, ka $M$ kaut kāda racionālu skaitļu kopa.

Zināms, ka:

**(A)** ja $M$ satur $a$ un $M$ satur $b$ (varbūt $a=b$), tad $M$ satur arī skaitļus $a+b$ un $a\cdot b$;

**(B)** ja $r$ ir no nulles atšķirīgs racionāls skaitlis, tad $M$ satur tieši vienu no skaitļiem $r$ un $-r$.

Pierādīt, ka

**(A)** $M$ satur visus naturālos skaitļus,

**(B)** $M$ satur visus pozitīvos racionālos skaitļus.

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

**(A)** Pieņemsim, ka $1 \notin M$; tad $-1 \in M$ un arī $(-1) \cdot (-1) = 1 \in M$. Tātad $1 \in M$.

Mūsu pieņēmums ir pretrunīgs, tātad $1 \in M$. No šejienes pakāpeniski iegūstam, ka $2 = 1 + 1 \in M$, $3 = 2 + 1 \in M$, $4 = 3 + 1 \in M$; tātad visi naturālie skaitļi pieder kopai $M$.

**(B)** Pieņemsim, ka kādam naturālam skaitlim $n$ skaitlis $\frac{1}{n} \notin M$; tad $-\frac{1}{n} \in M$ un

$$
\underbrace{\left(-\frac{1}{n}\right) + \left(-\frac{1}{n}\right) + \cdots + \left(-\frac{1}{n}\right)}_{n\text{ reizes}} = -1 \in M,
$$

bet tā ir pretruna.

Tātad visiem naturāliem $n$ skaitlis $\frac{1}{n}$ pieder kopai $M$. Līdz ar to katrs racionāls pozitīvs skaitlis $\frac{m}{n}$ arī pieder kopai $M$, jo

$$
\frac{m}{n} = \underbrace{\left(\frac{1}{n}\right) + \left(\frac{1}{n}\right) + \cdots + \left(\frac{1}{n}\right)}_{m\text{ reizes}}.
$$
