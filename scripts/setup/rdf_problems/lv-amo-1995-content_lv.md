# <lo-sample/> LV.AMO.1995.5.1

Tabula sastāv no $3 \times 3$ rūtiņām. Katrā rūtiņā jāieraksta vienciparu naturāls skaitlis (tie var būt vienādi), tā, lai katrā rindiņā un katrā kolonnā ierakstīto skaitļu summa būtu

**(A)** $19$,

**(B)** $29$.

Vai to var izdarīt?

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

**(A)** To var izdarīt, piemēram, tā:

| $6$ | $6$ | $7$ |
|---|---|---|
| $6$ | $7$ | $6$ |
| $7$ | $6$ | $6$ |

**(B)** To nevar izdarīt, jo trīs ciparu summa nevar būt lielāka par $3 \times 9 = 27$.


# <lo-sample/> LV.AMO.1995.5.2

Kvadrāts sastāv no

**(A)** $5 \times 5$,

**(B)** $7 \times 7$ rūtiņām.

Parādīt, kā no tā var izgriezt vienu rūtiņu un atlikušo daļu sagriezt taisnstūros ar izmēriem $1 \times 3$ rūtiņas. Gan vienā, gan otrā gadījumā, pietiek uzrādīt vienu veidu, kā to izdarīt.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atrisinājumi parādīti 22.1. zīmējumā.

![](LV.AMO.1995.5.2A.png){ width=200px }


# <lo-sample/> LV.AMO.1995.5.3

Kuba izmēri ir $6 \times 6 \times 6$. Tā virsma nokrāsota. Pēc tam kubu sagrieza mazos kubiņos ar izmēriem $1 \times 1 \times 1$. Cik ir tādu mazo kubiņu, kam daļa virsmas nokrāsota?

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

Ja atmetīsim ārējos kubiņus, tad paliks kubs ar izmēriem $4 \times 4 \times 4$. Tātad iekrāsoto kubiņu skaits ir $6 \cdot 6 \cdot 6 - 4 \cdot 4 \cdot 4 = 152$.


# <lo-sample/> LV.AMO.1995.5.4

Matemātikas pulciņā ir $12$ dalībnieki. Lieldienās katrs no viņiem uzdāvināja pa olai $6$ citiem dalībniekiem. Vai var gadīties, ka nekādi divi dalībnieki neuzdāvināja olas viens otram?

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

Nē, nevar. Pavisam kopā ir $66$ dalībnieku pāri. Uzskatīsim, ka pāris saņem olu, ja viens no pāra dalībniekiem nosūtījis otram olu. Pavisam tika uzdāvinātas $12 \times 6 = 78$ olas. Tātad būs pāris, kurš saņems divas olas. Tas nozīmē, ka šī pāra dalībnieki nosūtījuši olas viens otram.


# <lo-sample/> LV.AMO.1995.5.5

Apskatām naturālos skaitļus no $1$ līdz $1995$ ieskaitot. Vai starp tiem ir vairāk tādu skaitļu, kam ciparu summa ir nepāra skaitlis, vai tādu, kam šī summa ir pāra skaitlis? Par cik vairāk?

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

Katrā pilnā desmitā no $\overline{n0}$ līdz $\overline{n9}$ ir vienāds skaits skaitļu, kuru ciparu summas ir pāra un nepāra. Atliek aplūkot skaitļus $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$, $9$ un $1990$, $1991$, $1992$, $1993$, $1994$, $1995$. Starp šiem skaitļiem ir par vienu vairāk tādu, kuru ciparu summa ir nepāra skaitlis, nekā tādu, kuru ciparu summa ir pāra skaitlis.


# <lo-sample/> LV.AMO.1995.6.1

Ar cik dažādiem naturāliem skaitļiem dalās skaitlis $1995$?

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

$1995 = 3 \cdot 5 \cdot 7 \cdot 19$. Šim skaitlim ir $16$ dažādi naturāli dalītāji: $1$, $3$, $5$, $7$, $19$, $3 \cdot 5$, $3 \cdot 7$, $3 \cdot 19$, $5 \cdot 7$, $5 \cdot 19$, $7 \cdot 19$, $3 \cdot 5 \cdot 7$, $3 \cdot 5 \cdot 19$, $3 \cdot 7 \cdot 19$, $5 \cdot 7 \cdot 19$, $3 \cdot 5 \cdot 7 \cdot 19$.


# <lo-sample/> LV.AMO.1995.6.2

Cik dažādos veidos pa 64. zīm. attēlotajiem ceļiem var aiziet no $A$ uz $B$, ja zīmējumā visu laiku jāizvirzās no kreisās uz labo pusi?

![](LV.AMO.1995.6.2.png){ width=350px }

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

To var izdarīt $13$ veidos.


# <lo-sample/> LV.AMO.1995.6.3

Pa apli izrakstīti naturāli skaitļi no $1$ līdz $1995$ ieskaitot kaut kādā kārtībā, katrs vienu reizi. Pierādīt, ka var atrast tādus divus blakus uzrakstītus skaitļus, kuru summa ir pāra skaitlis.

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

Tā kā $1995$ ir nepāra skaitlis, tad aplī kaut kur blakus stāvēs divi vienādas paritātes skaitļi. To summa būs pāra skaitlis.


# <lo-sample/> LV.AMO.1995.6.4

Vai taisnība, ka $\frac{1}{3} + \frac{1}{5} + \frac{1}{7} + \cdots + \frac{1}{61} + \frac{1}{63} > 1$?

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

Jā, taisnība.


# <lo-sample/> LV.AMO.1995.6.5

Kvadrāts sastāv no $8 \times 8$ rūtiņām, iesvītrotās rūtiņas no tā izgrieztas (sk. 65. zīm.). Kādu lielāko daudzumu tādu figūru, kas sastāv no $2$ blakus esošām rūtiņām $1 \times 2$ vai $2 \times 1$, var izgriezt no palikušās kvadrāta daļas?

![](LV.AMO.1995.6.5.png){ width=150px }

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

Iekrāsosim kvadrātu $8 \times 8$ šahveida krāsojumā. Kvadrātā, no kura izgrieztas iesvītrotās rūtiņas, atlikušas $28$ melnas un $32$ baltas rūtiņas. Tā kā katra figūra $1 \times 2$ nosedz vienu melnu un vienu baltu rūtiņu, tad izgriezt var ne vairāk kā $28$ figūras $1 \times 2$. Viegli parādīt, ka $28$ šādas figūras var izgriezt.


# <lo-sample/> LV.AMO.1995.7.1

Kuras no vienādībām ir pareizas ar visām iespējam $x$ un $y$ vērtībām? Kāpēc?

**(A)** $(x + y)^4 = x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + y^4$,

**(B)** $(x + y)^5 = x^5 + 5x^4y + 9x^3y^2 + 11x^2y^3 + 5xy^4 + y^5$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vienādība **(A)** ir pareiza. Vienādība **(B)** nav pareiza, jo, aprēķinot $(x + y)^5$, iegūstam izteiksmi $x^5 + 5x^4y + 10x^3y^2 + 10x^2y^3 + 5xy^4 + y^5$.


# <lo-sample/> LV.AMO.1995.7.2

Rūtiņu lapā uzzīmēti divi nogriežņi $AB$ un $MN$ (skat. 4. zīm.). Kurš no tiem garāks? Atbildi pamatot.

![](LV.AMO.1995.7.2.png){ width=80px }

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

Nogrieznis $MN$ ir garāks par nogriezni $AB$.


# <lo-sample/> LV.AMO.1995.7.3

Uz galda atrodas $n$ konfektes. Divi spēlētāji pēc kārtas ēd vai nu pa $2$, vai pa $4$ konfektēm. Kurš nevar izdarīt gājienu - zaudē. Kas uzvar, pareizi spēlējot - pirmais vai otrais spēlētājs? Atbildiet uz šo jautājumu, ja **(A)** $n=18$, **(B)** $n=19$, **(C)** $n=1995$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideWinner
* _questionType:B: QTY_DecideWinner
* _questionType:C: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Uzvar otrais spēlētājs, atstājot pēc sava gājiena pirmajam spēlētājam $12$, $6$ un $0$ konfektes, neatkarīgi no pirmā spēlētāja gājieniem.

**(B)** Uzvar otrais spēlētājs, atstājot pēc sava gājiena pirmajam spēlētājam $13$, $7$ un $1$ konfektes, neatkarīgi no pirmā spēlētāja gājieniem.

**(C)** Uzvar pirmais spēlētājs, pirmajā gājienā apēdot $2$ konfektes, atstājot $1993 = 6k + 1$, un katrā gājienā turpinot atstāt pēc sevis $6k+1$ konfekti.


# <lo-sample/> LV.AMO.1995.7.4

Naturālā skaitlī $A$ pārlika ciparus citā kārtībā un ieguva naturālu skaitli $B$. Vai var gadīties, ka $A \cdot B = \underbrace{111\ldots 11}_{1995\ \text{vieninieki}}$?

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

Nē, tā nevar būt. Skaitlis $\underbrace{111\ldots 11}_{1995}$ dalās ar $3$, bet nedalās ar $9$. Tā kā skaitļa $A$ un $B$ ciparu summas ir vienādas, tad tie vai nu abi dalās ar $3$, vai abi nedalās ar $3$. Tātad, ja to reizinājums dalās ar $3$, tad tam ir jādalās arī ar $9$, bet tas tā nav.


# <lo-sample/> LV.AMO.1995.7.5

Kādu mazāko laidņu skaitu jānovieto uz šaha galdiņa ar izmēriem $8 \times 8$ rūtiņas tā, lai visas neaizņemtās rūtiņas būtu apdraudētas?

Laidnis apdraud visas rūtiņas, kas atrodas ar to vienā diagonālē (skat. 68. zīm.).

![](LV.AMO.1995.7.5.png){ width=90px }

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

Visus lauciņus apdraud $8$ laidņi, kas novietoti uz ceturtās vertikāles. Ar mazāku laidņu skaitu nepietiek. Tiešām, ja laidņu skaits būtu mazāks par $8$, tad laidņu skaits, kas apdraud baltos (vai melnos) lauciņus būtu ne lielāks par $3$. Bet kopā ir $14$ malējie baltie lauciņi, un katrs laidnis var apdraudēt ne vairāk kā četrus no tiem. Tātad kāds no malējiem lauciņiem paliks neapdraudēts.


# <lo-sample/> LV.AMO.1995.8.1

Vai naturālos skaitļus no $1$ līdz $20$ ieskaitot var sadalīt divās grupās tā, lai abās grupās skaitļu reizinājumi būtu vienādi?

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

Nē, to nevar izdarīt. Vienā no grupām atradīsies skaitlis $13$. Šīs grupas skaitļu reizinājums dalās ar $13$, bet otras grupas skaitļu reizinājums ar $13$ nedalās.


# <lo-sample/> LV.AMO.1995.8.2

Cik dažādos veidos pa 69. zīm. attēlotajiem ceļiem var aiziet no $A$ uz $B$, ja visu laiku jāvirzās no kreisās uz labo pusi?

![](LV.AMO.1995.8.2.png){ width=350px }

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

To var izdarīt $24$ veidos. Pakāpeniski, virzoties no $A$, katrā virsotnē jāieraksta skaitlis - cik veidos no $A$ var nokļūt līdz šai virsotnei.


# <lo-sample/> LV.AMO.1995.8.3

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Katrā rūtiņā ierakstīts naturāls skaitlis. Ja divām rūtiņām ir kopīga mala, tajās ierakstītie skaitļi atšķiras ne vairāk kā par $1$. Pierādiet, ka ir skaitlis, kas ierakstīts vismaz $5$ rūtiņās.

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

Pieņemsim, ka mazākais skaitlis tabulā ir $x$. Tā kā no katras rūtiņas uz katru var aiziet ar ne vairāk kā $14$ soļiem un vienā solī skaitlis nevar palielināties vairāk kā par $1$, tad lielākais skaitlis tabulā ir ne lielāks par $x+14$. Tātad pavisam tabulā ir ne vairāk kā $15$ dažādi skaitļi. Ja tie visi būtu ierakstīti tabulā ne vairāk kā $4$ reizes, tad to kopskaits nepārsniegtu $15 \cdot 4=60$. Tā ir pretruna, jo tabulā ierakstīti $64$ skaitļi. Tātad ir skaitlis, kas tabulā ierakstīts ne mazāk kā $5$ reizes.


# <lo-sample/> LV.AMO.1995.8.4

Vasaras brīvdienās $6$ draugi nolēma apciemot cits citu. Katru nedēļu daži draugi dzīvo mājās, bet citi brauc pie viņiem ciemos; nedēļas laikā neviens draugs savu nodarbošanos nemaina. Nedēļas laikā var apmeklēt vairākus draugus. Kāds ir mazākais nedēļu skaits, ar kādu pietiek, lai katrs draugs varētu apciemot katru citu?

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1995.8.5

Vai var plaknē atzīmēt galīgu skaitu punktu zilā krāsā tā, lai attālumā $1$ cm no katra zilā punkta būtu tieši

**(A)** $3$ zili punkti?

**(B)** $5$ zili punkti?

Atbildi pamatot.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Atbilde parādīta 22.2. zīmējumā (iezīmētie nogriežņi ir $1$ cm gari).

![](LV.AMO.1995.8.5A.png){ width=90px }


# <lo-sample/> LV.AMO.1995.9.1

Vienādojumiem $x^2+2ax+b^2=0$ un $x^2+2bx+c^2=0$ katram ir divas dažādas saknes. Pierādīt, ka vienādojumam $x^2+2cx+a^2=0$ sakņu nav.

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

No tā, ka pirmajiem diviem vienādojumiem ir divas dažādas saknes seko, ka šo vienādojumu diskriminanti ir pozitīvi, t.i. $a^2-b^2>0$ un $b^2-c^2>0$. Saskaitot šīs nevienādības, iegūstam, ka $a^2-c^2>0$. Tātad trešā vienādojuma diskriminants $4c^2-4a^2$ ir negatīvs, un šim vienādojumam nav sakņu.


# <lo-sample/> LV.AMO.1995.9.2

Apskatām naturālus skaitļus no $1$ līdz $1995$ ieskaitot. Izvēlamies no tiem kaut kādus $998$ skaitļus. Pierādiet, ka starp izvēlētajiem noteikti ir divi tādi, kuru lielākais kopīgais dalītājs ir $1$.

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

Sadalīsim visus $1995$ skaitļus $997$ grupās. Pirmajā grupā iekļausim skaitļus $1$, $2$, $3$; katrā nākošajā grupā divus sekojošus skaitļus: $(4,\ 5)$, $(6,\ 7)$, ..., $(1994,\ 1995)$. Tā kā ir izveidotas $997$ grupas, bet izvēlēti $998$ skaitļi, tad divi no tiem atradīsies vienā grupā; tie būs savstarpēji pirmskaitļi.


# <lo-sample/> LV.AMO.1995.9.3

Trijstūra malu garumi ir $a$, $b$, $c$, pie tam $a \leq b \leq c$; tā laukums ir $2$. Pierādīt, ka $b \geq 2$.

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

Tā kā $2=S=\frac{1}{2}ab\sin C \leq \frac{1}{2}ab \leq \frac{1}{2}b^2$, tad $b \geq 2$.


# <lo-sample/> LV.AMO.1995.9.4

Naturālu skaitli sauc par līdzsvarotu, ja kāds tā sākuma fragments vienāds ar kādu beigu fragmentu. Piemēram, līdzsvaroti ir skaitļi $\underline{23}0\underline{23}$, $\underline{4}563\underline{4}$.

Pierādīt, ka eksistē skaitlis, kurš kļūst līdzsvarots, ja tam galā pieraksta

**(A)** jebkuru no cipariem $1$, $2$, $3$,

**(B)** jebkuru no cipariem $1$, $2$, $3$, $4$, $5$,

**(C)** jebkuru nenulles ciparu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Der skaitlis $1213121$.

**(B)** Der skaitlis $1213121412131215121312141213121$.

**(C)** Vispārīgajā gadījumā, ja ir $n$ cipari, skaitli konstruē induktīvi. Ja $A$ ir līdzsvarots skaitlis $k-1$ ciparam, tad $\overline{AkA}$ ir līdzsvarots skaitlis $k$ cipariem.


# <lo-sample/> LV.AMO.1995.9.5

Uz trijstūra $ABC$ malām $AB$, $AC$, $BC$ ņemti attiecīgi punkti $M$, $N$, $K$. Pierādīt, ka riņķa līnijas, kas apvilktas ap trijstūriem $AMN$, $BMK$, $CNK$, krustojas vienā punktā.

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

Apzīmēsim ar $O$ ap trijstūriem $AMN$ un $BKM$ apvilkto riņķa līniju krustpunktu, kas nav $M$. No teorēmas par ievilktu četrstūri seko, ka $\angle MON=180^{\circ}-\angle BAC$ un $\angle MOK=180^{\circ}-\angle ABC$. No šejienes seko, ka

$$\angle NOK=360^{\circ}-\angle MON-\angle MOK=\angle BAC+\angle ABC=180^{\circ}-\angle ACB,$$

un ap četrstūri $CKON$ var apvilkt riņķa līniju. Tas nozīmē, ka arī trijstūrim $CNK$ apvilktā riņķa līnija ies caur punktu $O$.


# <lo-sample/> LV.AMO.1995.10.1

Divi krēgi, trīs terbuki un pieci dilleri kopā maksā $53$ santīmus, bet trīs krēgi, pieci terbuki un deviņi dilleri kopā maksā $91$ santīmu. Cik kopā maksā viens krēgs, viens terbuks un viens dillers?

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

Sastādām vienādojumu sistēmu ($k$ - krēga cena, $t$ - terbuka cena, $d$ - dillera cena).
$$\begin{cases}2k+3t+5d=53,\\3k+5t+9d=91.\end{cases}$$
Pareizinot pirmo vienādību ar $2$ un atņemot otro, iegūstam, ka $k+t+d=15$. Tātad viens krēgs, viens terbuks un **viens dillers kopā maksā tikai $15$ santīmus.**


# <lo-sample/> LV.AMO.1995.10.2

Naturāla skaitļa ciparu summu apzīmēsim ar $S(x)$. Pierādīt, ka

**(A)** katram naturālam $n$ pastāv nevienādība
$$S(8n)\geq \frac{1}{8}\cdot S(n),$$

**(B)** bezgalīgi daudziem naturāliem $n$ pastāv vienādība
$$S(8n)=\frac{1}{8}\cdot S(n).$$

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ievērojot to, kā izpildās reizināšana stabiņā, pierādiet nevienādību
$$S(a\cdot b)\leq S(a)\cdot S(b).$$
No šejienes seko prasītais:
$$\frac{1}{8}S(n)=\frac{1}{8}S(1000\cdot n)=\frac{1}{8}S(125\cdot 8n)\leq \frac{1}{8}S(125)\cdot S(8n)=\frac{1}{8}\cdot 8\cdot S(8n)=S(8n).$$

**(B)** Vienādība pastāv visiem skaitļiem $n=12500\ldots0$.


# <lo-sample/> LV.AMO.1995.10.3

Uz šaurleņķa trijstūra $ABC$ malām kā pamatiem ārpus $ABC$ konstruēti regulāri trijstūri. Pierādīt, ka ap šiem regulārajiem trijstūriem apvilktās riņķa līnijas krustojas vienā punktā.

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

Apzīmēsim regulāros trijstūrus ar $ABD$, $BCE$ un $ACF$. Apzīmēsim ar $O$ ap trijstūriem $ABD$ un $BCE$ apvilkto riņķa līniju krustpunktu (kas nav $B$). No teorēmas par ievilktiem četrstūriem seko, ka $\angle BOA=\angle BOC=120^{\circ}$. Tātad arī leņķis $AOC$ ir vienāds ar $120^{\circ}$, un ap četrstūri $AOCF$ var apvilkt riņķa līniju. Tas nozīmē, ka arī trešā riņķa līnija, kas apvilkta ap trijstūri $ACF$ ies caur punktu $O$, un tās visas krustojas vienā punktā.


# <lo-sample/> LV.AMO.1995.10.4

Dotas $5$ bezgalīgas augošas aritmētiskas progresijas, kas sastāv no naturāliem skaitļiem. To diferences ir $a$, $b$, $c$, $d$, $e$, pie tam pastāv nevienādība
$$\frac{1}{a}+\frac{1}{b}+\frac{1}{c}+\frac{1}{d}+\frac{1}{e}<1.$$
Pierādīt, ka eksistē tāds naturāls skaitlis, kurš nepieder nevienai no šīm progresijām.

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

Aplūkosim skaitļu intervālu $[1,\ n]$, $n=abcde$. Šajā intervālā $\frac{n}{a}$ skaitļu pieder pirmajai progresijai, $\frac{n}{b}$ - otrajai, utt. Kopā progresijas satur ne vairāk kā $\frac{n}{a}+\frac{n}{b}+\frac{n}{c}+\frac{n}{d}+\frac{n}{e}<n$ skaitļu. Tā kā intervālā $[1,\ n]$ ir $n$ skaitļi, tad kāds no tiem nepiederēs nevienai no dotajām progresijām.


# <lo-sample/> LV.AMO.1995.10.5

Caur trijstūra $ABC$ virsotnēm vilktas savstarpēji paralēlas taisnes līdz krustpunktiem ar pretējām malām vai to pagarinājumiem. Pierādīt, ka tā trijstūra laukums, kura virsotnes ir šie krustpunkti, ir divas reizes lielāks par trijstūra $ABC$ laukumu.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1995.11.1

Pierādīt, ka neatkarīgi no tā, kādi ir skaitļi $a_1$, $b_1$, $c_1$, $a_2$, $b_2$, $c_2$, $a_3$, $b_3$, $c_3$ (zināms, ka neviens no tiem nav $0$), sistēmā

$$\begin{cases} a_1x+b_1y\ *\ c_1 \\ a_2x+b_2y\ *\ c_2 \\ a_3x+b_3y\ *\ c_3 \end{cases}$$

katras zvaigznītes vietā var ievietot zīmi "$<$" vai "$>$" tā, lai iegūtajai nevienādību sistēmai nebūtu atrisinājuma.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1995.11.2

Atrisināt naturālos skaitļos vienādojumu

$$x(x+1)=y^7.$$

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

Tā kā skaitļi $x$ un $x+1$ ir savstarpēji pirmskaitļi un to reizinājums ir naturāla skaitļa septītā pakāpe, tad arī $x$ un $x+1$ jābūt naturālu skaitļu septītajām pakāpēm. Bet, tā kā divas septītās pakāpes naturālo skaitļu rindā neatrodas blakus, tad dotajam vienādojumam atrisinājumu nav.


# <lo-sample/> LV.AMO.1995.11.3

Telpā doti $4$ punkti, kas neatrodas vienā plaknē. Cik ir tādu paralēlskaldņu, kam šie $4$ punkti ir virsotnes?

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

Paralēlskaldņu skaits ir $29$.


# <lo-sample/> LV.AMO.1995.11.4

Uz izliekta četrstūra $ABCD$ malām $AB$, $BC$, $CD$, $DA$ atrodas attiecīgi punkti $M$, $N$, $P$, $Q$. Zināms, ka $MNPQ$ ir kvadrāts un $MN=NC=PD=QA$. Pierādīt, ka $ABCD$ ir kvadrāts.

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

Pierādījumā izmanto pagriezienus pa $90^{\circ}$.


# <lo-sample/> LV.AMO.1995.11.5

Kvadrātiska tabula sastāv no $n \times n$ rūtiņām, $n \geq 2$. Katrā rūtiņā ierakstīts kaut kāds burts. Zināms, ka katras divas rindiņas atšķiras viena no otras vismaz vienā vietā.

Pierādīt, ka var izsvītrot vienu kolonnu tā, ka palikušajā tabulā katras divas rindiņas atšķirsies viena no otra vismaz vienā vietā.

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

Uzdevums jāinterpretē grafu teorijas valodā.


# <lo-sample/> LV.AMO.1995.12.1

Atrisināt vienādojumu

$$\cos x \cdot \cos 2x \cdot \cos 3x = 1.$$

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

Tā kā $|\cos y| \leq 1$, tad prasītā vienādība var izpildīties tikai, ja $|\cos x|=|\cos 2x|=|\cos 3x|=1$. Vienādība $|\cos x|=1$ izpildās, ja $x=\pi n$. Viegli pārbaudīt, ka visas šīs vērtības apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.AMO.1995.12.2

Izliektam daudzskaldnim visas skaldnes ir trijstūri. Cik tam var būt skaldņu?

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

Ja daudzskaldnim visas skaldnes ir trijstūri un to skaits ir $n$, tad daudzskaldnim ir $\frac{3n}{2}$ šķautņu (katram trijstūrim ir $3$ malas, bet katra šķautne tiek skaitīta divas reizes). Tas nozīmē, ka $n$ ir pāra skaitlis. Skaidrs, ka $n>2$.

Visiem pāra skaitļiem, kas lielāki par $2$, šādu daudzskaldni var uzrādīt. Ja $n=4$, tad ņemam trijstūra piramīdu. Ja $n=2k>4$, tad savienojam ar pamatiem divas $k$-stūru piramīdas.


# <lo-sample/> LV.AMO.1995.12.3

Vai eksistē divu argumentu polinoms $P(x,y)$, kam vienlaicīgi piemīt sekojošas divas īpašības:

**(A)** katram $x$ un $y$ $P(x,y)>0$,

**(B)** katram pozitīvam skaitlim $c$ eksistē tādi $x$ un $y$, ka $P(x,y)=c$.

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

Jā, eksistē. Uzdevuma nosacījumiem atbilst, piemēram, polinoms

$$P(x,y)=(xy-1)^2+x^2.$$

Redzams, ka šis polinoms ir pozitīvs visām argumentu $x$, $y$ vērtībām. Tas pieņem jebkuru pozitīvu vērtību $c$, piemēram, ja $x=\sqrt{c}$ un $y=\frac{1}{\sqrt{c}}$.


# <lo-sample/> LV.AMO.1995.12.4

Ar $S(x)$ apzīmēsim naturāla skaitļa $x$ ciparu summu. Pieņemsim, ka $A$ ir patvaļīgs fiksēts skaitlis. Pierādīt, ka ir tikai galīgs skaits tādu naturālu $n$, ka $S(2^n)<A$.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1995.12.5

Četru vienādu riņķa līniju centri atrodas kvadrāta virsotnēs. Kā jāizvēlas punkti $A$, $B$, $C$, $D$, lai katrs no tiem piederētu savai riņķa līnijai un četrstūra $ABCD$ laukums būtu maksimāli liels?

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

Aplūkosim riņķa līniju, kas pieskaras visām četrām riņķa līnijām no ārpuses. Tad četrstūris $ABCD$ atradīsies šīs riņķa līnijas iekšpusē. No visiem četrstūriem, kas atrodas riņķa līnijas iekšpusē, lielākais laukums ir riņķa līnijā ievilktajam kvadrātam. Tātad punktus $A$, $B$, $C$, $D$ jāizvēlas kā šīs riņķa līnijas un sākotnējo četru riņķa līniju pieskaršanās punktus, kas veido konstruētajā riņķa līnijā ievilktu kvadrātu.
