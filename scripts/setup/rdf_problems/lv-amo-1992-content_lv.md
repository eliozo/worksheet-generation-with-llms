# <lo-sample/> LV.AMO.1992.5.1

Vai 46. zīm. attēlotās tabulas tukšajās rūtiņās var ierakstīt ciparus $1$, $2$, $3$, $4$ (katrā rūtiņā - vienu ciparu) tā, lai katrā rindiņā un katrā kolonnā visi ierakstītie cipari būtu dažādi?

![](LV.AMO.1992.5.1.png){ width=150px }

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

Jā, var. Piemēram, tā, kā parādīts 19.1. zīmējumā.

![](LV.AMO.1992.5.1A.png){ width=100px }


# <lo-sample/> LV.AMO.1992.5.2

Ar cipariem $1$, $2,\ldots,9$, katru no tiem lietojot tieši vienu reizi, uzrakstīt trīs trīsciparu skaitļus tā, lai otrais no tiem būtu divas reizes lielāks par pirmo, bet trešais - trīs reizes lielāks par pirmo. Pietiek parādīt vienu veidu, kā to izdarīt.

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

Tie ir skaitļi $192$, $384$ un $576$.


# <lo-sample/> LV.AMO.1992.5.3

Kuba virsotnēs ierakstīts pa naturālam skaitlim. Katras šķautnes vidū uzrakstīta tās galos esošo skaitļu summa; katras skaldnes centrā uzrakstīta tās stūros esošo skaitļu summa. Vai visu $26$ skaitļu summa var būt $1992$?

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

Apzīmēsim kuba virsotnēs ierakstīto skaitļu summu ar $s$. Tad šķautņu vidū uzrakstīto skaitļu summa ir $3s$ (katrs virsotnes skaitlis pieskaitīts trīs šķautnēs); skaldņu centrā ierakstīto skaitļu summa ir $3s$. Iegūstam vienādību $7s=1992$, kas nevar izpildīties, jo $1992$ nedalās ar $7$.


# <lo-sample/> LV.AMO.1992.5.4

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Divas rūtiņas no tā izgrieztas (47. zīm.). Vai atlikušās rūtiņas var apstaigāt, uz katras nonākot tieši vienu reizi un ar katru gājienu pārejot uz tādu jaunu rūtiņu, kurai ar iepriekšējo ir kopīga mala?

![](LV.AMO.1992.5.4.png){ width=150px }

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

Nē, nevar. Ja rūtiņu kvadrātu iekrāsosim šahveida formā, tad atlikušajā daļā būs $32$ baltas un $30$ melnas rūtiņas; apstaigājot rūtiņas, katru reizi mainās lauciņa krāsa, tātad balto un melno rūtiņu skaitam būtu jābūt vienādam.


# <lo-sample/> LV.AMO.1992.5.5

Vienpadsmit skolēniem kopā ir $110$ mācību grāmatas; nekādiem diviem nav vienāds grāmatu skaits. Pierādiet, ka var atrast $5$ skolēnus, kuriem kopā ir vismaz $65$ grāmatas.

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

Skaitļus, kas apzīmē skolēnu grāmatu skaitu, sakārtosim augošā secībā $x_{1}<x_{2}<\ldots<x_{11}$. Pieņemsim pretējo, ka $x_{7}+x_{8}+x_{9}+x_{10}+x_{11}<65$. Tad $x_{7}\leq 10$, jo $11+12+13+14+15=65$. Iegūstam, ka $x_{6}\leq 9$, $x_{5}\leq 8$, $\ldots$, $x_{1}\leq 4$. Tātad $x_{1}+x_{2}+\cdots+x_{11}<4+5+6+7+8+9+65<110$; iegūta pretruna, kas pierāda prasīto apgalvojumu.


# <lo-sample/> LV.AMO.1992.6.1

Kvadrāts sastāv no $3 \times 3$ rūtiņām. Ieraksti rūtiņās pa naturālam skaitlim (tie var būt arī vienādi) tā, lai rindiņās ierakstīto skaitļu summas savā starpā attiektos kā $1:2:3$, bet kolonnās ierakstīto skaitļu summas savā starpā attiektos kā $2:3:5$. Pietiek parādīt vienu veidu, kā to izdarīt.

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

Viens no atrisinājumiem ir šāds:

$$\begin{array}{ccc}2&3&5\\4&6&10\\6&9&15\end{array}$$


# <lo-sample/> LV.AMO.1992.6.2

No $40$ sērkociņiem izveidots 48. zīm. parādītais kvadrātiskais režģis (katra mazā kvadrātiņa mala ir $1$ sērkociņš). Parādīt, kā var noņemt $9$ sērkociņus, lai neviena kvadrāta (ne no vienas, ne no vairākām rūtiņām sastāvoša) kontūra nepaliktu vesela. Pietiek parādīt vienu veidu, kā to izdarīt.

Ja nevarat tikt galā ar $9$ sērkociņu noņemšanu, noņemiet $10$, $11$, ... - iespējami mazāk sērkociņu.

![](LV.AMO.1992.6.2.png){ width=150px }

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pietiek noņemt $9$ sērkociņus.


# <lo-sample/> LV.AMO.1992.6.3

**(A)** Atrast kaut vienu tādu veselu skaitli, kura reizinājums pašam ar sevi beidzas ar trim četriniekiem;

**(B)** pierādīt, ka tādu skaitļu ir bezgalīgi daudz.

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

**(A)** Piemēram, $38 \times 38 = 1444$.

**(B)** Var ņemt jebkuru skaitli, kura pēdējie $3$ cipari ir $038$.


# <lo-sample/> LV.AMO.1992.6.4

Kvadrāts sastāv no $3 \times 3$ rūtiņām. Vai tā rūtiņās var ierakstīt skaitļus $+1$, $0$, $-1$ (katrā rūtiņā pa vienam skaitlim) tā, lai visās rindās un visās kolonnās ierakstīto skaitļu summas būtu dažādas?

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

Nē, nevar.


# <lo-sample/> LV.AMO.1992.6.5

Kādu lielāko daudzumu "dubulttrijstūru", kāds parādīts 49. zīm., var izgriezt no 50. zīm. attēlotās figūras?

![](LV.AMO.1992.6.5.png){ width=200px }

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

Dotā figūra satur $10$ trijstūrīšus, kuru virsotne vērsta uz leju, un $15$ trijstūrīšus, kuru virsotne vērsta uz augšu. Tā kā katrs dubulttrijstūris satur pa vienam katra veida trijstūrim, tad vairāk kā $10$ šādas figūras izgriezt nevarēs (nepietiks pirmā veida trijstūru). Parādiet, kā izgriezt tieši $10$ figūras.


# <lo-sample/> LV.AMO.1992.7.1

Dotas divas funkcijas $y=ax+b$ un $y=cx+d$. Vai var gadīties, ka pie $x=3$ un $x=5$ pirmās funkcijas vērtība lielāka par otrās funkcijas vērtību, bet pie $x=4$ otrās funkcijas vērtība lielāka par pirmās funkcijas vērtību?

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

Nē, nevar. Ja izpildītos norādītās nevienādības, tad divas taisnes (doto funkciju grafiki) krustotos divos punktos: intervālā $3<x<4$ un $4<x<5$.


# <lo-sample/> LV.AMO.1992.7.2

Vai 51. zīm. attēlotajā figūrā trijstūrīšos var ierakstīt naturālus skaitļus no $1$ līdz $16$ (katrā trijstūrītī - citu skaitli) tā, lai katros divos trijstūrīšos ar kopīgu malu ierakstīto skaitļu summa būtu pirmskaitlis?

![](LV.AMO.1992.7.2.png){ width=70px }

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

Nē, nevar. Aplūkosim $6$ trijstūrīšus, kuru virsotne pagriezta uz leju, un iekrāsosim tos melnus. Pieņemsim pretējo, ka visas summas ir pirmskaitļi - tātad nepāra skaitļi, jo summa $2$ nav iespējama. Ja kādā melnajā trijstūrī ierakstīts pāra (nepāra) skaitlis, tad kaimiņi baltajās rūtiņās ir nepāra (pāra) skaitļi; savukārt to kaimiņi melnajās rūtiņās ir pāra (nepāra) skaitļi. Tā turpinot iegūstam, ka visās melnajās rūtiņās ir ierakstīti vienas paritātes skaitļi, bet baltajās - pretējās paritātes skaitļi. Taču starp dotajiem $16$ skaitļiem ir vienāds skaits pāra un nepāra skaitļu. Iegūta pretruna, kas pierāda uzdevuma apgalvojumu.


# <lo-sample/> LV.AMO.1992.7.3

Sakārtojiet pasta indeksos izmantojamos ciparus pēc to uzzīmēšanai nepieciešamo līniju garuma (52. zīm.).

![](LV.AMO.1992.7.3.png){ width=300px }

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

Skaitļus jāsakārto šādā secībā: $1$, $7$, $4$, $2$, $3$, $5$, $6$, $9$, $0$, $8$.


# <lo-sample/> LV.AMO.1992.7.4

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


# <lo-sample/> LV.AMO.1992.7.5

Vai taisnstūri, kas sastāv no

**(A)** $19 \times 30$,

**(B)** $16 \times 16$,

**(C)** $10 \times 10$ rūtiņām, var sagriezt tādās figūrās, kādas attēlotas 53. zīm.?

![](LV.AMO.1992.7.5.png){ width=60px }

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nevar, jo rūtiņu skaits nedalās ar $4$.

**(B)** Var, sadalot kvadrātu $16 \times 16$ kvadrātos ar izmēriem $4 \times 4$. Katru kvadrātu $4 \times 4$ var sadalīt šādās figūrās.

**(C)** Nevar. Iekrāsosim kvadrātu $10 \times 10$ divās krāsās kā šaha galdiņu. Tad dotās figūras var iedalīt divās grupās: $n$ figūras, kas nosedz $3$ baltos lauciņus un $m$ figūras, kas nosedz $3$ melnos lauciņus. Iegūstam vienādības

$$\begin{cases}3n+m=50\\ n+3m=50\end{cases}$$

No šejienes seko, ka $n=m=12,5$, bet tā nevar būt, jo $n$ un $m$ ir veseli skaitļi.


# <lo-sample/> LV.AMO.1992.8.1

Jānis aprēķināja $\sqrt{a-b}+\sqrt{b-c}+\sqrt{c-d}+\sqrt{d-a}$ vērtību. Kāda tā ir?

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

Tā kā skaitļu $(a-b)$, $(b-c)$, $(c-d)$, $(d-a)$ summa ir $0$, un katrs no šiem skaitļiem ir nenegatīvs, tad tie visi ir vienādi ar nulli. Jāņa iegūtās izteiksmes vērtība ir nulle.


# <lo-sample/> LV.AMO.1992.8.2

Četrstūrī $ABCD$ pastāv vienādības $AB=AD$ un $CB=CD$. Pierādīt, ka šo četrstūri var sagriezt $3$ daļās, no kurām var salikt trapeci.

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

Četrstūris jāsagriež pa diagonāli $AC$ un pa nogriezni $BM$, kur $M$ - patvaļīgs punkts uz diagonāles $AC$.


# <lo-sample/> LV.AMO.1992.8.3

Jānis uzzīmēja visus dažādos trijstūrus, kuru malu garumi izsakās ar veselu skaitu centimetru un perimetrs ir $36$ cm, bet Pēteris - visus dažādos trijstūrus, kuru malu garumi izsakās ar veselu skaitu centimetru un perimetrs ir $39$ cm. Kuram no zēniem iznāca uzzīmēt vairāk trijstūru?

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


# <lo-sample/> LV.AMO.1992.8.4

Kvadrāts sastāv no $4 \times 4$ rūtiņām. Tā rūtiņās ierakstīts pa nenulles ciparam. Apskatām $8$ četrciparu skaitļus, kas iegūstami, lasot rindiņas no kreisās uz labo pusi un kolonnas no augšas uz leju. Dots, ka $7$ no šiem skaitļiem dalās ar $17$. Pierādīt, ka arī astotais skaitlis dalās ar $17$.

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


# <lo-sample/> LV.AMO.1992.8.5

Kvadrāts sastāv no $12 \times 12$ rūtiņām. Kādu mazāko domino kauliņu daudzumu tajā var novietot, lai vairs nepaliktu vietas nevienam citam domino kauliņam? (Katrs domino kauliņš pārklāj tieši divas rūtiņas.)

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

Jānovieto $48$ domino kauliņi, pa $4$ katrā rindā, atstājot $1$ rūtiņu spraugas; katrā nākošajā rindā izdarot nobīdi.


# <lo-sample/> LV.AMO.1992.9.1

Pierādīt, ka nav tādu skaitļu $x$ un $y$, kas vienlaicīgi apmierina abas sakarības:

$x = y^2 + 1$ un $y = x^2 + 1$.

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

Abi dotie skaitļi ir pozitīvi. Izmantojot nevienādību starp vidējo aritmētisko un vidējo ģeometrisko, iegūstam

$$x = y^2 + 1 \geq 2y = 2(x^2 + 1) \geq 4x.$$

Iegūta pretruna, tātad šādu skaitļu nav.


# <lo-sample/> LV.AMO.1992.9.2

Paralelograma $ABCD$ leņķi nav ne $60^{\circ}$, ne $120^{\circ}$ lieli. Uz malām $AB$ un $BC$ kā uz pamatiem ārpus paralelograma konstruēti vienādmalu trijstūri $ABM$ un $BCN$. Pierādīt, ka $\Delta MDN$ ir

**(A)** vienādsānu,

**(B)** vienādmalu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms pierāda, ka trijstūri $MAD$ un $DCN$ ir vienādi. Tālāk pierāda, ka $\angle MDN = 60^{\circ}$. No šejienes seko pierādāmais apgalvojums.


# <lo-sample/> LV.AMO.1992.9.3

Zināms, ka $0 \leq a \leq b \leq c \leq d \leq e$ un $a + b + c + d + e = 100$. Kādu mazāko vērtību var pieņemt summa $a + c + e$?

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

Tā kā $a \geq 0$, $c \geq b$ un $e \geq d$, tad $a + c + e \geq b + d$. Tā kā šo divu skaitļu summa ir $100$, tad $a + c + e \geq 50$. Vērtība $50$ ir iespējama, piemēram, ja $a = b = c = 0$ un $d = e = 50$. Tātad mazākā iespējamā vērtība ir $50$.


# <lo-sample/> LV.AMO.1992.9.4

Taisnleņķa trijstūrī $ACB$ ievilktā riņķa līnija pieskaras hipotenūzai $AB$ punktā $S$. Stars $CS$ krusto hipotenūzas vidusperpendikulu punktā $M$. Kā savā starpā saistīti punkta $M$ attālums līdz hipotenūzai un trijstūra $ACB$ perimetrs?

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

Punkta $M$ attālums līdz hipotenūzai ir puse no trijstūra $ABC$ perimetra.


# <lo-sample/> LV.AMO.1992.9.5

Deviņstūrī novilktas $9$ diagonāles (sk. 54.zīm.). Vai var virsotnēs ierakstīt $9$ dažādus veselus skaitļus no $0$ līdz $18$ tā, lai, aprēķinot starpības starp katras malas un katras novilktās diagonāles galos ierakstītajiem skaitļiem, visu starpību moduļi būtu dažādi?

![](LV.AMO.1992.9.5.png){ width=150px }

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

Nē. Pieņemsim pretējo, ka skaitļus prasītajā veidā izdevies ierakstīt. Tā kā zīmējumā pavisam ir $18$ nogriežņi un starpības var pieņemt $18$ vērtības no $1$ līdz $18$, tad katra no šīm vērtībām tiek pieņemta tieši vienu reizi. Pieņemsim, ka izpildās vienādības

$$\begin{array}{r}
|a(1) - b(1)| = 1\\
|a(2) - b(2)| = 2\\
\ldots\\
|a(18) - b(18)| = 18
\end{array}$$

Skaitļi $a(k)$ un $b(k)$ apzīmē $k$-tā nogriežņa galapunktos ierakstītos skaitļus. Tā kā $|x - y| \equiv x + y \pmod{2}$, tad, summējot šīs vienādības un ievērojot, ka katrs no $9$ virsotnēs ierakstītajiem skaitļiem parādās vienādībās $4$ reizes, iegūstam

$$4S \equiv 1 + 2 + \ldots + 18 = 171 \pmod{2}.$$

Ar $S$ apzīmēta visu virsotnēs ierakstīto skaitļu summa. Iegūta pretruna, kas pierāda, ka $9$-stūra virsotnēs nevar ierakstīt skaitļus tā, lai izpildītos uzdevuma nosacījumi.


# <lo-sample/> LV.AMO.1992.10.1

Kādiem naturāliem $n$ skaitlis $n^2+2$ dalās ar $n+2$?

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

Ja skaitlis $n^2+2$ dalās ar $n+2$, tad arī skaitlis $6=n^2+2-(n+2)(n-2)$ dalās ar $n+2$. Tātad $n=1$ vai $n=4$.


# <lo-sample/> LV.AMO.1992.10.2

Horda $AB$ nav diametrs. Punkti $M$ un $N$ sadala mazāko no lokiem $AB$ trīs vienādās daļās, bet punkti $M_1$ un $N_1$ sadala hordu $AB$ trīs vienādās daļās. Dots, ka $O$ ir riņķa centrs un $MM_1$ krusto $NN_1$ punktā $S$. Pierādīt, ka $\angle ASB=\frac{1}{3}\angle AOB$. (sk. 55. zīm.)

![](LV.AMO.1992.10.2.png){ width=150px }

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

Pierādījumā izmanto līdzīgus trijstūrus.


# <lo-sample/> LV.AMO.1992.10.3

Taisnleņķa trijstūra katetes ir $a$ un $b$, bet hipotenūza $c$. Pierādīt, ka

$$c^3+(a+b)(ab+c^2)>6abc.$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izmantojot Pitagora teorēmu un nevienādību starp vidējo aritmētisko un vidējo ģeometrisko, iegūstam

$$c^3+(a+b)(ab+c^2)>c^3+2\sqrt{ab}\cdot 2\sqrt{abc^2}=c^3+4cab=c(c^2+4ab)=c(a^2+b^2+4ab)=c((a-b)^2+6ab)\geq 6abc.$$


# <lo-sample/> LV.AMO.1992.10.4

Dots, ka $f(t)$ ir monotoni augoša funkcija, kas definēta visām $t$ vērtībām. Bez tam visiem $x$ un $y$ pastāv vienādība

$$f(f(x)+y)=f(x+y)+f(0).$$

Atrast visas šādas funkcijas $f(t)$.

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

Ievietojot $y=-x$, iegūstam $f(f(x)-x)=2f(0)=\operatorname{const}$. Tā kā $f$ ir monotoni augoša funkcija, tad no šejienes seko, ka eksistē tāda konstante $c$, ka $f(x)-x=c$ un $f(x)=x+c$. Pārbaude parāda, ka visas šādas funkcijas apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.AMO.1992.10.5

Ap apaļu galdu brokastīs sēdēja $1992$ cilvēki. Vakarā visi nosēdās ap šo pašu galdu citā kārtībā. Pierādīt, ka var atrast divus tādus cilvēkus, starp kuriem gan brokastīs, gan vakariņās sēdēja vienāds galdabiedru skaits.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1992.11.1

Dots, ka $k$ - naturāls skaitlis. Pierādīt, ka $7^k+7$ nav naturāla skaitļa kvadrāts.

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

Ja $k=1$, tad $7^k+7=14$ nav kvadrāts.

Ja $k>1$, tad $7^k+7=7(7^{k-1}+1)$ dalās ar $7$, bet nedalās ar $7^2$, tātad nav kvadrāts.


# <lo-sample/> LV.AMO.1992.11.2

Trijstūra $ABC$ leņķu $A$, $B$ un $C$ bisektrises krusto apvilkto riņķa līniju atbilstoši punktos $A_1$, $B_1$, $C_1$. Pierādīt, ka $AA_1 \perp B_1C_1$.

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

$\angle AOC_1=\frac{1}{2}\left(\overset{\frown}{AC_1}+\overset{\frown}{B_1C}+\overset{\frown}{CA_1}\right)=\frac{1}{4}\left(\overset{\frown}{AB}+\overset{\frown}{AC}+\overset{\frown}{BC}\right)=\frac{1}{4}\cdot 360^{\circ}=90^{\circ}$.


# <lo-sample/> LV.AMO.1992.11.3

Atrisināt vienādojumu sistēmu

$$\begin{cases}2x(1+y+y^2)=3(1+y^4)\\2y(1+z+z^2)=3(1+z^4)\\2z(1+x+x^2)=3(1+x^4)\end{cases}$$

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

Visi skaitļi $x$, $y$, $z$ ir pozitīvi. Uzskatīsim, ka $x$ ir lielākais no tiem. No pēdējā vienādojuma seko, ka $2x(1+x+x^2)\geq 3(1+x^4)$, t.i. $(3x^2+4x+3)(x-1)^2\leq 0$. No šejienes iegūstam, ka $x=1$. Tālāk no sistēmas seko, ka $y=1$ un $z=1$.


# <lo-sample/> LV.AMO.1992.11.4

Doti $1992$ iracionāli skaitļi. Pierādīt, ka tos var sakārtot virknē tā, ka pirmo divu, pirmo triju,$\ldots$, pirmo $1991$ virknes locekļu summas arī ir iracionāli skaitļi.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Acīmredzot pietiek pierādīt, ka no katriem $n$ iracionāliem skaitļiem ($n\geq 2$) var atrast $n-1$ skaitli, kuru summa ir iracionāla; tad pielietojot šo rezultātu $1992$ skaitļiem, $1991$ skaitļiem, $\ldots$, $2$ skaitļiem, iegūsim prasīto secību, ja pirmo izmesto skaitli uzskatīsim par pēdējo, otro izmesto skaitli - par priekšpēdējo, u.t.t.

Pierādījumā aplūko $2$ gadījumus.

1) Doto skaitļu $x_1$, $x_2$, $\ldots$, $x_n$ summa $S$ ir racionāls skaitlis. Tad pirmo $n-1$ skaitļu summa ir vienāda ar $S-x_n$, un tas ir iracionāls skaitlis.

2) Doto skaitļu $x_1$, $x_2$, $\ldots$, $x_n$ summa $S$ ir iracionāls skaitlis. Tad aplūkojam visas summas ar $n-1$ locekļiem. To summa ir vienāda ar $(n-1)S$ (tas ir iracionāls skaitlis); tātad vismaz viena no šīm summām ir iracionāls skaitlis.


# <lo-sample/> LV.AMO.1992.11.5

Gar viensliežu dzelzceļa posmu novietoti $n$ stopsignāli ($n\geq 2$). Vilciens nedrīkst pabraukt garām stopsignālam, ja starp šo un nākošo stopsignālu pārvietojas kāds cits vilciens (tad signālā deg sarkanā gaisma). Pie katra signāla var vienlaicīgi gaidīt neierobežots skaits vilcienu (tiem katram garums ir $0$).

Kustības sākumā pie pirmā stopsignāla nostājās $k$ vilcieni; katra vilciena ātrums ir konstants, un tie visi ir atšķirīgi. Pierādiet, ka neatkarīgi no tā, kādā kārtībā vilcieni sakārtoti, paies viens un tas pats laika posms no brīža, kad pirmais vilciens pabrauc garām pirmajam stopsignālam, līdz brīdim, kad pēdējais vilciens ierodas pie pēdējā stopsignāla. Protams, ka katrs vilciens vienmēr uzsāk vai turpina kustību, tiklīdz attiecīgais stopsignāls to pieļauj. Vilcienu kārtība kustības laikā nemainās.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierāda ar indukciju pēc vilcienu skaita.


# <lo-sample/> LV.AMO.1992.12.1

Kādiem naturāliem $n$ skaitlis $(n-1)!$ dalās ar $n+1$?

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

Tie ir visi skaitļi, kas lielāki par $4$, un kuriem $n+1$ nav pirmskaitlis.


# <lo-sample/> LV.AMO.1992.12.2

Uz trijstūra $ABC$ malām $AB$ un $AC$ ņemti attiecīgi punkti $P$ un $Q$, kas nesakrīt ar virsotnēm, pie tam $BP:PQ:QC=AC:CB:BA$. Pierādīt, ka punkti $P$, $Q$, $A$ atrodas uz vienas riņķa līnijas ar trijstūrim $ABC$ apvilktās riņķa līnijas centru.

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

Pierādījumā izmanto līdzīgu trijstūru īpašības.


# <lo-sample/> LV.AMO.1992.12.3

Funkcija $f(t)$ definēta visiem $-1 \leq t \leq 1$; tās vērtības pēc moduļa nepārsniedz $1$. Visām pieļaujamām $x$ un $y$ vērtībām pastāv nevienādība

$$|xf(y)-yf(x)| \geq x-y.$$

Atrast visas šādas funkcijas $f(t)$.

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

Vispirms pārbaudām, ka der šādas funkcijas:

$$f(x)=1;\quad f(x)=-1;\quad f(x)=\begin{cases}1, \text{ ja } x \neq 0,\\ -1, \text{ ja } x=0;\end{cases}\quad f(x)=\begin{cases}-1, \text{ ja } x \neq 0,\\ 1, \text{ ja } x=0.\end{cases}$$

Pierādīsim, ka citu funkciju nav.

Ievietojot $x=1$ un $y=0$, iegūstam $|f(0)| \geq 1$, no kurienes $|f(0)|=1$.

Ievietojot $y=-x$, $x>0$, iegūstam $|f(-x)+f(x)| \geq 2$; no šejienes seko ka $|f(x)|=1$ visiem $x$ no definīcijas apgabala. Tālāk pierāda, ka $f(x)=f(y)$ visiem $x$, $y$, kas nav nulle. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1992.12.4

Telpā dots punkts $A$ un galīgs skaits nogriežņu, kuru garumu summa ir $1992$. Pierādīt, ka var novilkt plakni, kurai nav kopīgu punktu ne ar vienu no šiem nogriežņiem un kuras attālums no $A$ nepārsniedz $600$.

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

Aplūkosim Dekarta koordinātu sistēmu telpā un nogriezni ar garumu $a$; tā projekcijas uz koordinātu asīm apzīmēsim ar $a_1$, $a_2$, $a_3$. No nevienādības starp vidējo aritmētisko un vidējo kvadrātisko seko, ka $a_1+a_2+a_3 \leq \sqrt{3}a$. Tātad visu nogriežņu visu projekciju garumu summa nepārsniedz $1992\sqrt{3}$; uz vienas no asīm projekciju garumu summa nepārsniedz $\frac{1}{3}\cdot 1992\sqrt{3}$. Tātad uz šīs ass ir projekciju nepārklāts punkts attālumā mazākā par $\frac{1}{6}\cdot 1992\sqrt{3}<600$ no $A$. Caur šo punktu velkam plakni perpendikulāri asij; tā ir meklētā plakne.


# <lo-sample/> LV.AMO.1992.12.5

Uz seifa durvīm atrodas trīs slēdži; katrs no tiem var atrasties $8$ dažādos stāvokļos neatkarīgi no pārējiem. Paredzēts, ka seifs atveras, ja katrs slēdzis atrodas vienīgajā sev pareizajā stāvoklī. Mehānisma defekta dēļ seifs patiesībā atveras, ja jebkuri $2$ slēdži atrodas pareizos stāvokļos, neatkarīgi no trešā slēdža stāvokļa.

Kāds mazākais skaits kombināciju jāpārbauda, lai garantēti atvērtu seifu? (No katras slēdžu kombinācijas var uzreiz pāriet uz jebkuru citu.)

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

Pietiek pārbaudīt $32$ kombinācijas.
