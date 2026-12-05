# <lo-sample/> LV.AMO.1993.5.1

Kvadrāts sastāv no $5 \times 5$ rūtiņām. Izgriežam tā centrālo rūtiņu. Vai atlikušo daļu var sagriezt tādos “stūrīšos”, kādi parādīti 56. zīm. (stūrīši var būt pagriezti arī citādi)?

![](LV.AMO.1993.5.1.png){ width=50px }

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

Jā, var. Piemēram, tā kā parādīts 20.1. zīmējumā.

![](LV.AMO.1993.5.1A.png){ width=80px }


# <lo-sample/> LV.AMO.1993.5.2

Kvadrāts sastāv no $3 \times 3$ rūtiņām. Parādi, ka tā rūtiņās var ierakstīt ciparus no $1$ līdz $9$ (katrā rūtiņā - citu ciparu) tā, lai nekādās divās blakus rūtiņās ierakstīto ciparu summa nepārsniegtu $11$. Vai var panākt, lai neviena no šīm summām nepārsniegtu $10$? (Rūtiņas sauc par blakus rūtiņām, ja tām ir kopīga mala)

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaitļus var ierakstīt, piemēram, tā, kā parādīts 20.2. zīmējumā.

![](LV.AMO.1993.5.2A.png){ width=60px }

Vismaz viena no summām būs lielāka par $10$, jo skaitlim $9$ blakus atradīsies vismaz $2$ skaitļi, viens no tiem būs lielāks par $1$ un summā ar $9$ dos skaitli lielāku par $10$.


# <lo-sample/> LV.AMO.1993.5.3

Kuba virsotnēs ierakstīja pa naturālam skaitlim. Katras šķautnes vidū ierakstīja tās galos esošo skaitļu summu; katras skaldnes centrā ierakstīja tās stūros esošo skaitļu summu. Vai visu $26$ skaitļu summa var būt $1993$?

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

Apzīmēsim kuba virsotnēs ierakstīto skaitļu summu ar $s$. Tad šķautņu vidū uzrakstīto skaitļu summa ir $3s$ (katrs virsotnes skaitlis pieskaitīts trīs šķautnēs); skaldņu centrā ierakstīto skaitļu summa ir $3s$. Iegūstam vienādību $7s = 1993$, kas nevar izpildīties, jo $1993$ nedalās ar $7$.


# <lo-sample/> LV.AMO.1993.5.4

Kāds atlikums rodas, dalot $\underbrace{111\ldots 11}_{1993\ \text{reizes}}$ ar $1001$?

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

Ievērosim, ka $1001 \cdot 111 = 111111$. Tā kā $1993 = 6k + 1$, tad $\underbrace{111\ldots 11}_{1993}$, dalot ar $1001$, dod atlikumā $1$, jo $\underbrace{111\ldots 110}_{1992}$ dalās ar $1001$.


# <lo-sample/> LV.AMO.1993.5.5

Uz galda atrodas $2$ kaudzītes konfekšu (katrā ne vairāk par $8$ konfektēm). Divi spēlētāji pēc kārtas izdara gājienus. Ar vienu gājienu var vai nu apēst patvaļīgu daudzumu konfekšu no vienas (jebkuras) kaudzītes, vai arī apēst vienādus daudzumus konfekšu no abām. (Katrā gājienā jāēd vismaz viena konfekte.) Kas nevar izdarīt gājienu, zaudē.

Atrodiet visas tās sākuma pozīcijas, kurās otrais spēlētājs var uzvarēt, lai kā arī pirmais necenstos viņam traucēt.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Šīs sākuma pozīcijas ir sekojošas: $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 5)$, $(5, 3)$, $(4, 7)$, $(7, 4)$, $(6, 10)$, $(10, 6)$, u.t.t.


# <lo-sample/> LV.AMO.1993.6.1

No visiem $9$ nenulles cipariem jāizveido trīs trīsciparu skaitļu decimālie pieraksti, katru ciparu lietojot tieši vienu reizi.

**(A)** Kāda ir lielākā iespējamā iegūto skaitļu summas vērtība?

**(B)** Cik dažādos veidos šo summu var iegūt? (Divi veidi skaitās dažādi, ja vienā no tiem izmanto saskaitāmo, kādu neizmanto otrajā.)

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Lielākā iespējamā summas vērtība ir $963+852+741=2556$.

**(B)** Par simtnieku cipariem jāizvēlas cipari $9,\ 8,\ 7$; uzskatīsim, ka pirmā skaitļa pirmais cipars ir $9$, otrā skaitļa pirmais cipars ir $8$ un trešā skaitļa pirmais cipars ir $7$. Par desmitnieku cipariem jāizvēlas cipari $6,\ 5$ un $4$; tos var izvietot $6$ veidos. Vieninieku cipari būs $3,\ 2$ un $1$; arī tos var izvietot $6$ veidos. Tātad pavisam ir $6 \cdot 6=36$ iespējas.


# <lo-sample/> LV.AMO.1993.6.2

Kvadrāts sastāv no $4 \times 4$ rūtiņām. Parādīt, ka tā rūtiņās var ierakstīt skaitļus no $1$ līdz $16$ (katrā rūtiņā - citu skaitli) tā, lai nekādās divās blakus rūtiņās ierakstīto skaitļu summa nepārsniegtu $19$. Vai var panākt, lai neviena no šīm summām nepārsniegtu $18$? (Rūtiņas sauc par blakus rūtiņām, ja tām ir kopīga mala.)

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt tā, kā parādīts $20.3.$ zīmējumā.

![](LV.AMO.1993.6.2A.png){ width=90px }

Nevar panākt, lai visas summas nepārsniegtu $18$, jo skaitļiem $16$ un $15$ blakus atrodas vismaz četri skaitļi - viens no tiem ir ne mazāks kā $4$, un summa ar skaitli $15$ vai $16$ ir lielāka par $18$.


# <lo-sample/> LV.AMO.1993.6.3

**(A)** Atrast kaut vienu tādu veselu skaitli, kura reizinājums pašam ar sevi beidzas ar trim četriniekiem.

**(B)** Pierādīt, ka tādu skaitļu ir bezgalīgi daudz.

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

**(A)** $38 \cdot 38=1444$.

**(B)** Jebkura skaitļa kvadrāts, kura pēdējie trīs cipari ir $038$, beidzas ar trim četriniekiem.


# <lo-sample/> LV.AMO.1993.6.4

Dotas $5$ pēc ārējā izskata vienādas monētas; to masas visas ir atšķirīgas. Doti arī sviras svari bez atsvariem. Izstrādāt metodi, kas ļautu sakārtot monētas masu pieaugšanas secībā, izmantojot ne vairāk kā

**(A)** $8$ svēršanas,

**(B)** $7$ svēršanas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructProcedure
* _questionType:B: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pirmajā svēršanā salīdzinām $1.$ un $2.$ monētu: iegūstam, ka $a<b$. Otrajā svēršanā salīdzinām $3.$ un $4.$ monētu, iegūstam, ka $c<d$ ($a$ ir vieglākā monēta pirmajā svēršanā, $c$ ir vieglākā monēta otrajā svēršanā).

Trešajā svēršanā salīdzinām $a$ ar $c$, un tā kā abi gadījumi ir līdzvērtīgi, tad varam uzskatīt, ka $a<c$. Esam ieguvuši sakārtotu monētu virkni $a<c<d$, un zināms, ka $b$ nav pati vieglākā monēta.

Ar nākošajām divām svēršanām, salīdzinot $e$ vispirms ar monētu $c$ un, pēc tam ar monētu $a$ vai $d$, nosakām monētas $c$ vietu šajā rindā.

Ar pēdējām divām svēršanām ievietojam monētu $b$ pareizajā vietā.


# <lo-sample/> LV.AMO.1993.6.5

Uzzīmēt četrstūri un piecstūri tā, lai to kopīgā daļa būtu daudzstūris ar iespējami lielāku malu skaitu (lielākais iespējamais skaits ir $12$).

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atrisinājums parādīts $20.4.$ zīmējumā.

![](LV.AMO.1993.6.5A.png){ width=200px }


# <lo-sample/> LV.AMO.1993.7.1

Pierādīt, ka

$$(a-b)(a+b)(a^2+b^2)(a^4+b^4)(a^8+b^8)(a^{16}+b^{16})=a^{32}-b^{32}.$$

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

Vienādības seko no identitātes $(x-y)(x+y)=x^2-y^2$.


# <lo-sample/> LV.AMO.1993.7.2

Pa apli stāv $100$ bērni: $50$ zēni un $50$ meitenes. Divi zēni stāv blakus $17$ vietās. Cik vietās blakus stāv divas meitenes?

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

Apzīmēsim ar $x$ pāru skaitu, kuros stāv blakus divi zēni; ar $y$ - pāru skaitu, kuros stāv blakus meitene un zēns un ar $z$ - pāru skaitu, kuros stāv blakus divas meitenes. Tā kā katrs bērns ieskaitīts divos pāros, tad iegūstam vienādības $100=2x+y$ un $100=2z+y$. No šejienes seko, ka $x=z$. Tātad divas meitenes stāv blakus $17$ vietās.


# <lo-sample/> LV.AMO.1993.7.3

Uz $17$ sarkanām kartītēm uzrakstīti naturāli skaitļi no $1$ līdz $17$ (uz katras kartītes - cits skaitlis). Tas pats izdarīts ar $17$ baltām kartītēm. Pierādīt, ka kartītes var sadalīt pa pāriem tā, lai katrā pārī būtu viena sarkana un viena balta kartīte un pāros esošo kartīšu numuru summas būtu $17$ pēc kārtas ņemti naturāli skaitļi.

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

Atrisinājums parādīts tabulā.

| $1$ | $3$ | $5$ | $7$ | $9$ | $11$ | $13$ | $15$ | $17$ | $2$ | $4$ | $6$ | $8$ | $10$ | $12$ | $14$ | $16$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $9$ | $8$ | $7$ | $6$ | $5$ | $4$ | $3$ | $2$ | $1$ | $17$ | $16$ | $15$ | $14$ | $13$ | $12$ | $11$ | $10$ |
| $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ | $17$ | $18$ | $19$ | $20$ | $21$ | $22$ | $23$ | $24$ | $25$ | $26$ |

Pirmajā rindiņā ierakstīti skaitļi uz sarkanajām kartītēm, otrajā - uz baltajām kartītēm.


# <lo-sample/> LV.AMO.1993.7.4

Uzzīmējiet izliektu desmitstūri, kas nav nekādu $4$ trijstūru kopējā daļa.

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

Uz riņķa līnijas vienādos attālumos atliksim punktus $A_1$, $A_2$, ..., $A_{10}$ tā, lai loks $A_1A_{10}$ būtu mazāks par pusi no riņķa līnijas. Tad $10$-stūris ar virsotnēm šajos punktos apmierinās uzdevuma nosacījumus. Tiešām, neviena trijstūra malas, kas satur šo $10$-stūri, nevar saturēt vairāk par divām no $10$-stūra “īsajām” malām. Īso malu skaits ir $9$, tātad $4$ trijstūri šķēlumā nevar veidot šo $10$-stūri.


# <lo-sample/> LV.AMO.1993.7.5

Plaknē ir atzīmēti $8$ punkti un novilkti visi nogriežņi, kuriem galapunkti ir ik $2$ no šiem punktiem. Zināms, ka $22$ nogriežņu vidusperpendikuli krustojas vienā punktā. Pierādīt, ka arī pārējo nogriežņu vidusperpendikuli iet caur šo punktu!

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

Punkti, kas ir galapunkti nogrieznim, kura vidusperpendikuls iet caur punktu $A$ (kopīgo $22$ vidusperpendikulu krustpunktu) atrodas vienādā attālumā no punkta $A$. Ja tikai $7$ punkti atrastos vienādā attālumā no punkta $A$, tad punktu pāru skaits, kuru vidusperpendikuli iet caur $A$ būtu $21$. Tātad visi $8$ punkti atrodas vienādā attālumā no $A$, un visu nogriežņu vidusperpendikuli iet caur punktu $A$.


# <lo-sample/> LV.AMO.1993.8.1

Pierādīt, ja starp skaitļiem $a$, $b$, $c$ nav savstarpēji pretēju, tad

$$\frac{a^2-b^2}{a+b}+\frac{b^2-c^2}{b+c}+\frac{c^2-a^2}{c+a}=0.$$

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

Tā kā $\frac{x^2-y^2}{x+y}=x-y$, tad doto vienādību var pārveidot šādi:

$$(a-b)+(b-c)+(c-a)=0.$$


# <lo-sample/> LV.AMO.1993.8.2

Jānis uzzīmēja visus dažādos trijstūrus, kuru malu garumi izsakās ar veselu skaitu centimetru un perimetrs ir $36$ cm, bet Pēteris - visus dažādos trijstūrus, kuru malu garumi izsakās ar veselu skaitu centimetru un perimetrs ir $39$ cm. Kuram no zēniem iznāca uzzīmēt vairāk trijstūrus?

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

Ja $a$, $b$, $c$ ir trijstūra malas, kura perimetrs ir $36$, tad $a+1$, $b+1$, $c+1$, ir trijstūra malas, kura perimetrs ir $39$. Tātad katram Jāņa uzzīmētajam trijstūrim atbilst Pētera uzzīmētais trijstūris. Taču trijstūris ar malām $1$, $19$, $19$, kuru uzzīmēja Pēteris, nav šādi iegūstams. Tātad Pēteris uzzīmēja vairāk trijstūru.


# <lo-sample/> LV.AMO.1993.8.3

Tabula sastāv no $10 \times 10$ rūtiņām. Katrā rūtiņā ierakstīts naturāls skaitlis. Ja divām rūtiņām ir kopīga mala, tad tajās ierakstītie skaitļi atšķiras ne vairāk kā par $1$. Pierādiet, ka vismaz viens skaitlis ierakstīts tabulā ne mazāk kā $6$ reizes.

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

Apzīmēsim mazāko no tabulā ierakstītajiem skaitļiem ar $a$. Tā kā no jebkuras rūtiņas uz jebkuru var aiziet ar ne vairāk kā $18$ soļiem, tad lielākais skaitlis tabulā nepārsniedz $a+18$. Tātad tabulā ierakstīti ne vairāk kā $19$ dažādi skaitļi. Ja katrs no tiem būtu ierakstīts ne vairāk kā $5$ reizes, tad kopā tabulā būtu ne vairāk kā $95$ skaitļi; taču skaitļu ir $100$, tāpēc ir skaitļi, kas tabulā ierakstīti ne mazāk kā $6$ reizes.


# <lo-sample/> LV.AMO.1993.8.4

Naturālos skaitļus no $1$ līdz $10$ sadalīja pa pāriem; katra skaitļa pāriem atrada lielāko kopīgo dalītāju. Ar $S$ apzīmējam visu piecu lielāko kopīgo dalītāju summu. Atrast lielāko un mazāko iespējamo $S$ vērtību.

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

Tā kā katrs LKD ir ne mazāks kā $1$, tad summa ir ne mazāka kā $5$. Šādu summu var iegūt, sadalot skaitļus pāros $(1,2)$, $(3,4)$, $(5,6)$, $(7,8)$, $(9,10)$.

Lielāko iespējamo summu - $15$ dod šāds skaitļu sadalījums pa pāriem: $(1,7)$, $(2,6)$, $(3,9)$, $(4,8)$, $(5,10)$.


# <lo-sample/> LV.AMO.1993.8.5

Izliektā sešstūrī $ABCDEF$ pretējās malas pa pāriem vienādas un paralēlas. Pierādīt, ka trijstūra $ACE$ laukums ir vienāds ar pusi no sešstūra laukuma.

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

Doto sešstūri var sadalīt trīs paralelogramos $ABCO$, $CDEO$ un $FAOE$. Diagonāles dala katra paralelograma laukumu uz pusēm. No šejienes seko prasītais.


# <lo-sample/> LV.AMO.1993.9.1

Dots, ka kvadrātvienādojuma $x^2+px+q=0$ saknes ir $a$ un $b$. Atrodiet kvadrātvienādojumu, kura saknes ir $2a$ un $2b$ (jaunā kvadrātvienādojuma koeficientus jāizsaka ar $p$ un $q$).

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

No Vjeta teorēmas seko, ka $a+b=-p$ un $ab=q$. Tātad $2a+2b=-2p$ un $(2a)\cdot(2b)=4q$. Tātad meklētais vienādojums ir $x^2+2p+4q=0$.


# <lo-sample/> LV.AMO.1993.9.2

Četrstūris $ABCD$ apvilkts ap riņķa līniju, un tā diagonāles $AC$ un $BD$ ir savstarpēji perpendikulāras. Pierādīt, ka $AB\cdot CD=AD\cdot BC$.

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

Ar $S$ apzīmēsim diagonāļu krustpunktu. No Pitagora teorēmas seko, ka
$$AB^2+CD^2=AS^2+BS^2+CS^2+DS^2=BC^2+AD^2.$$
Tā kā četrstūris ir apvilkts ap riņķa līniju, tad $AB+CD=BC+AD$. Kāpinot kvadrātā šo vienādību un atņemot no tās iepriekšējo, iegūstam prasīto.


# <lo-sample/> LV.AMO.1993.9.3

Uz tāfeles uzrakstīti skaitļi $1;\ 2;\ 3;\ 4;\ 5;\ 6;\ 7$. Ar vienu gājienu var izvēlēties divus uz tāfeles uzrakstītus skaitļus (apzīmēsim tos ar $a$ un $b$), nodzēst tos un uzrakstīt to vietā $|a-b|$ un $a+b$. Vai var panākt, lai uz tāfeles vienlaicīgi atrastos

**(A)** septiņi skaitļi $6$,

**(B)** septiņi skaitļi $16$?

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

**(A)** Nevar, jo pēc katra gājiena lielākais uz tāfeles esošais skaitlis nesamazinās; tātad visi skaitļi nevar kļūt mazāki par $7$.

**(B)** Var. Pielietojam operāciju pāriem $(1,7)$, $(2,6)$, $(3,5)$; iegūstam skaitļus $2,\ 4,\ 4,\ 6,\ 8,\ 8,\ 8$. Pielietojam operāciju pāriem $(2,6)$, $(4,4)$; iegūstam skaitļus $0,\ 4,\ 8,\ 8,\ 8,\ 8,\ 8$. Pielietojam operāciju pāriem $(0,4)$, $(4,4)$; iegūstam skaitļus $0,\ 8,\ 8,\ 8,\ 8,\ 8,\ 8$. Tagad, $3$ reizes pielietojot operāciju pāriem $(8,8)$, iegūstam skaitļus $0,\ 0,\ 0,\ 0,\ 16,\ 16,\ 16,\ 16$. Pielietojot $3$ reizes operāciju pārim $(0,16)$, iegūstam septiņus skaitļus $16$.


# <lo-sample/> LV.AMO.1993.9.4

Izliektā četrstūrī diagonāļu $AC$ un $BD$ viduspunkti $M$ un $N$ ir dažādi. Taisne $MN$ krusto malas $AB$ un $CD$ atbilstoši punktos $R$ un $S$. Pierādīt, ka trijstūru $ABS$ un $CDR$ laukumi ir vienādi.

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

Prasītā vienādība seko no trijstūru $BRS$ un $DSR$ laukumu vienādības.


# <lo-sample/> LV.AMO.1993.9.5

Dots, ka $n$ - naturāls skaitlis. Pierādīt, ka
$$\frac{1\cdot 2}{2}+\frac{2\cdot 3}{2}+\cdots+\frac{n(n+1)}{2}=1\cdot n+2\cdot(n-1)+3\cdot(n-2)+\cdots+(n-1)\cdot 2+n\cdot 1.$$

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

Aplūkosim skaitļu tabulu

![](LV.AMO.1993.9.5A.png){ width=100px }

Aprēķinām šīs tabulas skaitļu summu divos dažādos veidos: vispirms, aprēķinot rindiņu summas un summējot šos skaitļus, iegūstam vienādības kreisās puses izteiksmi; pēc tam, aprēķinot kolonu summas un summējot šos skaitļus, iegūstam vienādības labās puses izteiksmi. Protams, abas šīs summas ir vienādas.


# <lo-sample/> LV.AMO.1993.10.1

Atrisināt naturālos skaitļos vienādojumu

$$x+\frac{1}{y+\frac{1}{z}}=\frac{47}{21}.$$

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

No dotā vienādojuma seko, ka $x$ ir skaitļa $\frac{47}{21}$ veselā daļa; tātad $x=2$ un $\frac{1}{y+\frac{1}{z}}=\frac{5}{21}$. No šejienes seko, ka $y+\frac{1}{z}=4+\frac{1}{5}$. Tātad $y=4$ un $z=5$.


# <lo-sample/> LV.AMO.1993.10.2

Paralelogramiem $ABCD$ un $BMNK$ ir kopīga virsotne $B$; $C$ atrodas uz malas $MN$, $K$ - uz malas $AD$ (57. zīm). Pierādīt, ka abu paralelogramu laukumi ir vienādi.

![](LV.AMO.1993.10.2.png){ width=150px }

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

Izmantojot to, ka paralelograma laukums vienāds ar pamata un augstuma reizinājumu, iegūstam, ka abu apskatāmo paralelogramu laukumi ir vienādi ar paralelograma $KBCT$ laukumu, tātad vienādi arī savā starpā.


# <lo-sample/> LV.AMO.1993.10.3

Izliekta daudzstūra visas virsotnes atrodas rūtiņu virsotnēs; nevienas malas garums nepārsniedz $4$ (rūtiņas malas garums ir $1$). Kāds lielākais malu skaits var būt šādam daudzstūrim?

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

Lielākais malu skaits šādam daudzstūrim var būt $32$.


# <lo-sample/> LV.AMO.1993.10.4

Ar $p_1$, $p_2$, ..., $p_n$ apzīmējam augošā kārtībā pirmos $n$ pirmskaitļus. Pierādīt, ka $p_1\cdot p_2\cdot \ldots \cdot p_n+1$ nav naturāla skaitļa kvadrāts.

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

Tā kā $p_1=2$, tad $p_1p_2\ldots p_n+1$ var būt tikai nepāra skaitļa kvadrāts. Tātad

$$p_1p_2\ldots p_n+1=(2k+1)^2,\quad\text{jeb}\quad p_1p_2\ldots p_n=4k^2+4k$$

bet kreisās puses izteiksme nedalās ar $4$, jo tikai pirmskaitlis $2$ dalās ar $2$.


# <lo-sample/> LV.AMO.1993.10.5

Uz tāfeles sākumā uzrakstīti $1993$ vieninieki. Ar vienu gājienu atļauts nodzēst jebkurus $2$ uzrakstītus skaitļus (apzīmēsim tos ar $a$ un $b$) un to vietā uzrakstīt skaitli $\sqrt{2ab}$. Tā turpinām, kamēr uz tāfeles paliek viens skaitlis.

Pierādīt, ka tas nepārsniedz $45$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā $a^2+b^2\geq 2ab=(\sqrt{2ab})^2$, tad operāciju rezultātā uzrakstīto skaitļu kvadrātu summa nepalielinās. Sākumā tā ir $1983$; beigās, kad uz tāfeles uzrakstīts viens skaitlis $x$, tā ir $x^2$. Tātad $x^2\leq 1983<45^2$, tāpēc $x<45$.


# <lo-sample/> LV.AMO.1993.11.1

Kāds ir mazākais naturālais $n$ ar īpašību: skaitļa $n^n$ decimālais pieraksts satur vismaz $201$ ciparu?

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

Skaitlis $100^{100}=1\underbrace{00\ldots 00}_{200}$ satur $201$ ciparu. Tātad $100$ ir mazākais skaitlis, kam izpildās uzdevuma nosacījumi, jo, ja $n<100$, tad $n^n<100^{100}$, un skaitlim $n^n$ ir ne vairāk kā $200$ ciparu.


# <lo-sample/> LV.AMO.1993.11.2

Kubs sastāv no $4 \times 4 \times 4$ maziem vienādiem kubiņiem. Saka, ka taisne krusto kubiņu, ja tā iet caur šī kubiņa iekšējo punktu. Kādu lielāko mazo kubiņu skaitu var krustot viena taisne?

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

Apskatīsim $9$ plaknes, kas sagriež kubu slāņos ar biezumu $1$. Taisne, ieejot jaunā kubiņā, krusto vismaz vienu no šīm plaknēm. Tā kā taisne krusto plakni ne vairāk kā vienā punktā, tad tā var krustot ne vairāk kā $9+1=10$ kubiņus. Taisni, kas krusto $10$ kubiņus, var novilkt caur diviem punktiem $M$ un $N$, kas atrodas diagonāli pretējos kubiņos. Punkti jāizvēlas tā, lai taisne $MN$ neietu ne caur viena mazā kubiņa šķautni.


# <lo-sample/> LV.AMO.1993.11.3

Atrisināt veselos skaitļos vienādojumu

$$(x^2+y)(x+y^2)=(x+y)^2.$$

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

Vienādojumu pārveidojam formā $xy((x-3)(y-3)-8)=0$. Jāatrisina $3$ vienādojumi: $x=0$; $y=0$; $(x-3)(y-3)=8$. Lai atrisinātu pēdējo vienādojumu, ievērojam, ka skaitli $8$ var sadalīt divu veselu skaitļu reizinājumā $8$ veidos: $1 \times 8$, $2 \times 4$, $4 \times 2$, $8 \times 1$, $(-1) \times (-8)$, $(-2) \times (-4)$, $(-4) \times (-2)$, $(-8) \times (-1)$. Katram no šiem reizinājumiem $a \times b$ atbilst atrisinājums $x=a+3$, $y=b+3$. Jāatceras, ka vēl ir divas bezgalīgas atrisinājumu sērijas $x=0$, $y \in Z$; $x \in Z$, $y=0$.


# <lo-sample/> LV.AMO.1993.11.4

Vai regulāru trijstūri var sagriezt $5$ vienādsānu trijstūros, no kuriem tieši $2$ (ne vairāk un ne mazāk) ir regulāri?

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

Jā var, piemēram, tā kā parādīts $20.5.$ zīmējumā.

![](LV.AMO.1993.11.4A.png){ width=150px }


# <lo-sample/> LV.AMO.1993.11.5

Boksa sacensībās bokseri sadalīti $12$ svara kategorijās un pavisam pārstāv $6$ komandas. Pierādīt: var atrast vismaz $7$ tādus bokserus, kam komandas biedru čempionātā ir vairāk nekā sāncenšu viņu svara kategorijā.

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

Piešķirsim $i$-tajam bokserim divus raksturojumus: $s_i=\frac{1}{x}$, kur $x$ ir viņa svara kategorijā esošo dalībnieku skaits, kā arī $k_i=\frac{1}{y}$, kur $y$ ir viņa komandu pārstāvošo dalībnieku skaits. Skaidrs, ka $\sum_i(s_i-k_i)=12-6=6$. Tā kā $s_1-k_1<1$, tad summā ir jābūt vismaz $7$ pozitīviem saskaitāmajiem; tiem atbilst $7$ bokseri, kuriem komandas biedru ir vairāk nekā sāncenšu viņa svara kategorijā.


# <lo-sample/> LV.AMO.1993.12.1

Atrisināt vienādojumu

$$\sin x+\cos x=\operatorname{tg} x+\operatorname{ctg} x.$$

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

Vienādojumam nav atrisinājumu, jo $|\sin x+\cos x|<2$, bet $|\operatorname{tg} x+\operatorname{ctg} x|=\left|\operatorname{tg} x+\frac{1}{\operatorname{tg} x}\right|\geq 2$.


# <lo-sample/> LV.AMO.1993.12.2

Plaknē doti $2n$ punkti; nekādi $3$ no tiem neatrodas uz vienas taisnes. Pierādīt, ka caur diviem no tiem var novilkt taisni tā, lai katrā pusē no tās atrastos tieši $n-1$ no dotajiem punktiem.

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

Izvēlēsimies punktu $A$ vienā no doto punktu izliektā apvalka virsotnēm un griezīsim taisni $AX$ ap punktu $A$. Sākumā taisnes vienā pusē būs $0$ punkti, beigās visi $2n-1$ punkti. Tā kā, griežot taisni $AX$, punktu skaits taisnes vienā pusē visu laiku palielinās par $1$, tad būs tāds moments, kad taisnes abās pusēs atradīsies tieši $n-1$ punkts.


# <lo-sample/> LV.AMO.1993.12.3

Šaurleņķa trijstūrī $ABC$ punkti $F$, $D$, $E$ ir atbilstoši malu $AB$, $BC$, $CA$ viduspunkti. $H$ ir trijstūra $ABC$ augstumu krustpunkts. Riņķa līnija ar centru $H$ krusto taisni $DE$ punktos $P$ un $Q$, taisni $EF$ punktos $R$ un $S$, taisni $FD$ punktos $T$ un $U$. Pierādīt, ka

$$CP=CQ=AR=AS=BT=BU.$$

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

Tā kā $AH\perp BC$, tad $AH\perp FE$; tāpēc $AR=AS$. Līdzīgi pierāda, ka $CP=CQ$ un $BT=BU$. Vienādība $AS=BT$ (un citas līdzīgās) seko no vienādībām

$$AS^2+HF^2=AF^2+HS^2\quad \text{un}\quad BT^2+HF^2=BF^2+HT^2.$$


# <lo-sample/> LV.AMO.1993.12.4

Ar $a_1,\ a_2,\ \ldots,\ a_n$ apzīmēsim skaitļu $1;\ 2;\ \ldots;\ n$ izkārtojumu virknē kaut kādā kārtībā. Kādiem $n$ iespējams, ka

$$|a_1-1|=|a_2-2|=\ldots=|a_n-n|\neq 0?$$

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $n=2k$ ir pāra skaitlis, tad šāds sakārtojums ir iespējams:

$$k+1,\ k+2,\ \ldots,\ 2k,\ 1,\ 2,\ \ldots,\ k.$$

Ja $n$ ir nepāra skaitlis, tad šāds sakārtojums nav iespējams. Tiešām, no vienādības

$$0=(a_1+\ldots+a_n)-(1+2+\ldots+n)=(a_1-1)+\ldots+(a_n-n)=\pm c\pm c\pm\ldots\pm c$$

seko, ka $c=0$, jo saskaitāmo $c$ skaits ir nepāra skaitlis.


# <lo-sample/> LV.AMO.1993.12.5

Dots, ka $x_1,\ x_2,\ \ldots,\ x_n$ - pozitīvi skaitļi un $x_1\cdot x_2\cdot\ldots\cdot x_n=1$.

Pierādīt, ka naturāliem $k$ pastāv nevienādība

$$(k+x_1)(k+x_2)\ldots(k+x_n)\geq (k+1)^n.$$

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

Tā kā $\sqrt[k+1]{x_1x_2\ldots x_n}=1$, tad nevienādības kreisā puse nemainīsies, ja katru tās reizinātāju $(k+x_i)$ izdalīsim ar $\sqrt[k+1]{x_i}$. Lai pierādītu prasīto nevienādību, pietiek pierādīt, ka tagad katrs no reizinātājiem ir ne mazāks kā $k+1$. Tas seko no nevienādības par vidējo aritmētisko un vidējo ģeometrisko. Tiešām, apzīmējot $x_i$ ar $x$ un $\sqrt[k+1]{x_i}$ ar $a$, iegūstam

$$\frac{k+x}{a}=\frac{1+1+\ldots+1+x}{a}=\frac{1}{a}+\ldots+\frac{1}{a}+\frac{x}{a}\geq (k+1)\sqrt[k+1]{\frac{1}{a}\cdot\ldots\cdot\frac{1}{a}\cdot\frac{x}{a}}=(k+1).$$
