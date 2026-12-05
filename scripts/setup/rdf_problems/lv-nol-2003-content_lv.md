# <lo-sample/> LV.NOL.2003.5.1

Vai naturālos skaitļus no $1$ līdz $20$ ieskaitot var sadalīt $2$ grupās pa $10$ skaitļiem katrā tā, lai nevienā grupā nebūtu tādu divu skaitļu, no kuriem viens ir $2$ reizes lielāks par otru?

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

Jā, var. Vienā grupā, piemēram, iekļaujam $1;3;4;5;7;9;11;12;16;20$, bet otrā – $2;6;8;10;13;14;15;17;18;19$.


# <lo-sample/> LV.NOL.2003.5.2

Kvadrāts sastāv no $6 \times 6$ vienādām kvadrātiskām rūtiņām. Griežot pa rūtiņu līnijām, tas jāsagriež gabalos, no kuriem nekādi divi nav vienādi. Kāds ir lielākais iespējamais gabalu skaits?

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

**(A)** Var iegūt lielākais $10$ gabalus (skat. 1. zīm.).

![](LV.NOL.2003.5.2A.png){ width=200px }

1. zīm.

**(B)** Sauksim figūru par mazu, ja tā satur ne vairāk $4$ rūtiņas, un par lielu pretējā gadījumā. 1.zīm. izmantotas **visas** dažādās mazās figūras. Pārpalikušajās $7$ rūtiņās nevar ievietot vairāk par $1$ lielo figūru. Ja kādu no mazajām figūrām aizstātu ar lielo, tad pēdējām lielajām figūrām rūtiņu paliktu vēl mazāk, un figūru kopējais skaits nepalielinātos. Tāpēc $10$ ir lielākais iespējamais gabalu skaits.

<u>**Komentārs.**</u> Arī tad, ja mēs figūras

![](LV.NOL.2003.5.2B.png){ width=250px }

uzskatītu par atšķirīgām no to spoguļattēliem, līdzīgs spriedums parādītu, ka skaitli $10$ palielināt nevar.


# <lo-sample/> LV.NOL.2003.5.3

Vai naturālos skaitļus no $1$ līdz $10$ ieskaitot var izrakstīt

**(A)** rindā,

**(B)** pa apli

tā, lai katru divu blakus uzrakstītu skaitļu starpība būtu vismaz $5$?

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

**(A)** Var; piemēram, $6;1;7;2;8;3;9;4;10;5$.

**(B)** Nevar, jo skaitlim $6$ var būt tikai viens kaimiņš.


# <lo-sample/> LV.NOL.2003.5.4

Vai tukšajās rūtiņās var ierakstīt pa vienam naturālam skaitlim tā, lai rezultātā būtu ierakstīti visi naturālie skaitļi no $1$ līdz $16$ un katri divi skaitļi, kuru starpība ir $1$, būtu ierakstīti rūtiņās ar kopīgu malu?

![](LV.NOL.2003.5.4.png){ width=150px }

1.zīm.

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

Jā, var. Skat., piem., 2.zīm.

![](LV.NOL.2003.5.4A.png){ width=150px }

2. zīm.


# <lo-sample/> LV.NOL.2003.5.5

Turnīrā katrs dalībnieks ar katru citu sacentās tieši vienu reizi. Par uzvaru dalībnieks saņem $1$ punktu, par neizšķirtu – $0$ punktus, bet par zaudējumu viņam atskaita $1$ punktu. Sākotnēji katram dalībniekam piešķir tik punktus, cik turnīrā vispār ir dalībnieku. Turnīru beidzot, Andim bija $5$ punkti, bet Pēterim – $10$ punkti. Pierādiet, ka vismaz viena sacensība beigusies neizšķirti.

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

Visi dalībnieki izspēlē vienu un to pašu spēļu skaitu. Ja nebūtu neizšķirtu, tad katra spēle mainītu viņa punktu skaitu par $1$ (par nepāra skaitli). Tātad vai nu visiem dalībniekiem beigās būtu pāra skaits punktu, vai arī visiem beigās būtu nepāra skaits punktu – pretruna.


# <lo-sample/> LV.NOL.2003.6.1

Rindā stāv vairāki zēni. Pēteris stāv tieši rindas vidū. Jānis stāv aiz viņa – $9.$ vietā, bet Andris stāv $14.$ vietā. Cik zēnu stāv rindā?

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

Tā kā Pēteris stāv rindas vidū, tad zēnu skaits ir nepāra $(2n+1)$. Tā kā $9>n+1$, tad $n\le 7$. Tā kā $2n+1\ge 14$, tad $n\ge 7$. Tātad $n=7$ un rindā stāv $15$ zēni.


# <lo-sample/> LV.NOL.2003.6.2

Kvadrāts sastāv no $8 \cdot 8$ vienādām kvadrātiskām rūtiņām. Griežot pa rūtiņu līnijām, tas jāsagriež gabalos, no kuriem nekādi divi nav vienādi. Kāds ir lielākais iespējamais gabalu skaits?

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

**(A)** var iegūt $16$ daļas (skat.3.zīm.)

![](LV.NOL.2003.6.2A.png){ width=250px }

3. zīm.

**(B)** to, ka šis skaits nav palielināms pierāda līdzīgi kā 5.2. uzdevuma risinājumā.


# <lo-sample/> LV.NOL.2003.6.3

Rindā izrakstīti visi $10$ cipari, katrs vienu reizi (pirmais cipars nav $0$). Apskatām $10$ skaitļus, ko veido pirmais cipars; pirmie $2$ cipari; pirmie $3$ cipari; $\ldots$; pirmie $9$ cipari; visi $10$ cipari. Kāds lielākais un kāds mazākais šo skaitļu daudzums var dalīties ar $3$?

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

**(A)** piemēri $1245780369$ un $2036954871$ parāda, ka var būt $7$ un $1$ skaitļi, kas dalās ar $3$.

**(B)** tā kā $0+1+\ldots+9=45$, tad vismaz viens (desmitciparu) skaitlis noteikti dalās ar $3$.

**(C)** apskatām, kā no kreisās puses virknē parādās cipari, kas nedalās ar $3$ (t.i., $1;2;4;5;7;8$). Divos pēc kārtas ņemtos šādos momentos abos ciparu summas nevar dalīties ar $3$; tāpēc vismaz $3$ skaitļi nedalās ar $3$, un ar $3$ dalās $\le 7$ skaitļi.


# <lo-sample/> LV.NOL.2003.6.4

Vai tukšajās rūtiņās var ierakstīt pa vienam naturālam skaitlim tā, lai rezultātā būtu ierakstīti visi naturālie skaitļi no $1$ līdz $25$ un katri divi skaitļi, kuru starpība ir $1$, būtu ierakstīti rūtiņās ar kopīgu malu?

![](LV.NOL.2003.6.4.png){ width=150px }

2.zīm.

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

Jā. Skat., piem., 4.zīm.

![](LV.NOL.2003.6.4A.png){ width=150px }

4.zīm.


# <lo-sample/> LV.NOL.2003.6.5

Tabula sastāv no $4 \cdot 4$ vienādām kvadrātiskām rūtiņām. Katrā rūtiņā jāieraksta $1$; $2$ vai $3$. Vai ir iespējams, ka

**(A)** visās rindiņās un visās kolonnās ierakstīto skaitļu summas ir dažādas,

**(B)** visās rindiņās, visās kolonnās un vienā diagonālē ierakstīto skaitļu summas ir dažādas?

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

**(A)** Jā. Skat., piem., 5.zīm.

![](LV.NOL.2003.6.5A.png){ width=150px }

5. zīm.

**(B)** Nē. Iespējamas tieši $9$ summu vērtības (no $4$ līdz $12$); tām visām būtu jārealizējas. Summas $1+1+1+1$ un $3+3+3+3$ var realizēties tikai divās kolonnās vai divās rindās (citādi – kas atrastos, piemēram, rindas un kolonnas kopējā rūtiņā?) Varam pieņemt, ka ir rinda ar summu $4$ un rinda ar summu $12$. Bet tad ne kolonnai, ne diagonālei nevar būt ne summa $5$, ne summa $11$. Tātad rindu summas ir $4;5;11;12$. Tātad ir rindas ar $4$ trijniekiem; $4$ vieniniekiem; $3$ vieniniekiem un $1$ divnieku. Tad tajās kolonnās, kurās nav divnieku, summas ir vienādas – pretruna.


# <lo-sample/> LV.NOL.2003.7.1

Koordinātu plaknē atzīmēti $4$ punkti. Vai var gadīties, ka katriem diviem no tiem vai nu abscisu, vai ordinātu reizinājums ir negatīvs?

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

Jā, var. Punktus jāizvēlas pa vienam katra kvadranta iekšpusē.


# <lo-sample/> LV.NOL.2003.7.2

Sešu nogriežņu garumi visi ir dažādi un katrs izsakās ar veselu skaitu centimetru; visu garumu summa ir $43$ cm. Vai noteikti eksistē četrstūris, kura malas vienādas ar četriem no šiem nogriežņiem?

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

Nē. Garumi varētu būt $1;\ 2;\ 3;\ 6;\ 11;\ 20\ \mathrm{cm}$, un no katriem $4$ skaitļiem lielākais ir lielāks par vai vienāds ar triju pārējo summu. Bet četrstūrī katras malas garums ir mazāks par triju pārējo garumu summu.


# <lo-sample/> LV.NOL.2003.7.3

Piecu pēc ārējā izskata vienādu monētu masas ir $1$ g, $2$ g, $3$ g, $5$ g, $6$ g. Uz vienas monētas rakstīts “$1$ g”, uz vienas – “$2$ g” utt. Kā ar $2$ svēršanām uz sviras svariem bez atsvariem pārbaudīt, vai visi uzraksti ir pareizi?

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

Vispirms pārbaudām, vai $\text{“}1\text{”}+\text{“}2\text{”}+\text{“}3\text{”}=\text{“}6\text{”}$. Ja nē, tad vismaz viens uzraksts nav pareizs. Ja jā, tad uz “$6$” un “$5$” ir pareizi uzraksti. Tad otrajā svēršanā pārbaudām, vai $\text{“}1\text{”}+\text{“}6\text{”}<\text{“}3\text{”}+\text{“}5\text{”}$. Ja jā, tad visi uzraksti ir pareizi.


# <lo-sample/> LV.NOL.2003.7.4

Kādu mazāko daudzumu no skaitļiem $1$; $2$; $3$; ...; $12$; $13$ var izsvītrot, lai katru divu atlikušo summa būtu salikts skaitlis?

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

Izsvītrojot visus pāra skaitļus (t.i., $6$ skaitļus), katru divu atlikušo (nepāra) skaitļu summa būs pāra skaitlis, kas lielāks par $2$, tātad salikts. Tā kā $1+12=2+11=3+10=4+9=5+8=6+7=13$, tad katrā no pāriem $(1;12)$, $(2;11)$, $(3;10)$, $(4;9)$, $(5;8)$, $(6;7)$ jāizvēlas vismaz viens skaitlis, t.i., jāizsvītro vismaz $6$ skaitļi.


# <lo-sample/> LV.NOL.2003.7.5

Valstī ir $p$ politiķi un $z$ žurnāli. Kādu rītu katrs žurnāls rakstīja par nepāra skaitu politiķu, un katrs politiķis bija aprakstīts nepāra skaitā žurnālu. Vai tas ir iespējams, ja

**(A)** $p=10$, $z=6$,

**(B)** $p=10$, $z=5$?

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

**(A)** Ir iespējams. Skat. 6.zīm., kur rindas attēlo žurnālus un kolonnas – politiķus.

![](LV.NOL.2003.7.5A.png){ width=250px }

6.zīm.

**(B)** Nav iespējams. Skaitot visus aprakstus “pa žurnāliem”, $5$ nepāra skaitļu summa būtu nepāra skaitlis; skaitot tos “pa politiķiem”, $10$ nepāra skaitļu summa būtu pāra skaitlis – pretruna.


# <lo-sample/> LV.NOL.2003.8.1

Dots, ka $x+y=z+t$ un $x+z=y+t$. Pierādīt, ka $x^2+z=t^2+y$.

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

Atņemot vienādības, iegūstam $y=z$, tāpēc arī $x=t$.


# <lo-sample/> LV.NOL.2003.8.2

Vai no četrām izliektu piecstūru formas plāksnītēm var salikt

**(A)** kaut kādu $15$-stūri,

**(B)** izliektu $15$-stūri?

Plāksnītes drīkst saskarties, bet nedrīkst pārklāties.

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

**(A)** Jā. Skat., piem., 7.zīm.

![](LV.NOL.2003.8.2A.png){ width=200px }

7. zīm.

**(B)** Nē. Iegūstamā $15$-stūra virsotņu leņķi mazāki par $180^{\circ}$, tāpēc tie var veidoties vienīgi no $5$-stūru leņķiem. Visu $5$-stūru leņķu lielumu summa ir $4\cdot(3\cdot180^{\circ})=12\cdot180^{\circ}$, un tā ir mazāka par $13\cdot180^{\circ}$.


# <lo-sample/> LV.NOL.2003.8.3

Kādu mazāko daudzumu no naturāliem skaitļiem $1; 2; 3; \ldots; 12$ var izsvītrot, lai atlikušos varētu sadalīt divās grupās ar īpašību: vienas grupas visu skaitļu reizinājums vienāds ar otras grupas visu skaitļu reizinājumu.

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

Tā kā tikai pa vienam skaitlim dalās ar $7$ un $11$, tad tie noteikti jāsvītro. Atlikušajos skaitļos kopā ir $5$ pirmreizinātāji “$3$”, tāpēc jāizsvītro vismaz vēl viens skaitlis. Svītrojot “$3$”, pārējos skaitļus var sadalīt: $4\cdot8\cdot5\cdot9=1\cdot2\cdot6\cdot10\cdot12$.


# <lo-sample/> LV.NOL.2003.8.4

Uz tāfeles uzrakstīti skaitļi $1; \frac{1}{2}; \frac{1}{3}; \ldots; \frac{1}{2003}$. Ar vienu gājienu atļauts izvēlēties divus uzrakstītos skaitļus (apzīmēsim tos ar $x$ un $y$), nodzēst tos un to vietā uzrakstīt uz tāfeles skaitli

$$
3xy-x-y+\frac{2}{3}.
$$

Šādus gājienus izdarot, uz tāfeles beigās paliek viens skaitlis. Kas tas var būt par skaitli?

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

Sākumā uz tāfeles ir skaitlis $\frac{1}{3}$. Ja kādā gājienā to neaiztiek, tas paliek uz tāfeles. Ja $x=\frac{1}{3}$ vai $y=\frac{1}{3}$, tad $3xy-x-y+\frac{2}{3}=\frac{1}{3}$. Tātad beigās noteikti paliek skaitlis $\frac{1}{3}$.


# <lo-sample/> LV.NOL.2003.8.5

Uz tāfeles sākotnēji uzrakstīti pozitīvi skaitļi $a$ un $b$. Jebkurā brīdī var izvēlēties divus uz tāfeles uzrakstītus skaitļus (apzīmēsim tos ar $x$ un $y$) un pievienot uz tāfeles jebkuru no skaitļiem $x^2$, $y^2$, $\frac{1}{x}$, $\frac{1}{y}$, $|x-y|$, $x+y$ (skaitļi $x$ un $y$ netiek nodzēsti; lai iegūtu $|x-y|$, nepieciešams, lai $x\ne y$). Parādiet, kā uz tāfeles iegūt reizinājumu $a\cdot b$.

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

Rīkojamies sekojoši: $a\to a^2$; $b\to b^2$; $a,b\to a+b$; $a+b\to(a+b)^2$; $(a+b)^2,a^2\to2ab+b^2$; $2ab+b^2,b^2\to2ab$; $2ab\to\frac{1}{2ab}$ (divas reizes); $\frac{1}{2ab},\frac{1}{2ab}\to\frac{1}{2ab}+\frac{1}{2ab}=\frac{1}{ab}$; $\frac{1}{ab}\to1:\left(\frac{1}{ab}\right)=ab$.


# <lo-sample/> LV.NOL.2003.9.1

Jānis uzrakstīja $n$ pēc kārtas sekojošus naturālus skaitļus. Neviens no tiem nedalās ar trim vai vairāk dažādiem pirmskaitļiem. Kāda ir lielākā iespējamā $n$ vērtība?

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

Pirmo triju (tātad mazāko) pirmskaitļu reizinājums ir $2 \cdot 3 \cdot 5=30$. Tāpēc, uzrakstot $29$ naturālos skaitļus no $1$ līdz $29$ ieskaitot, tie apmierina uzdevuma nosacījumus.

Ja uzraksta $30$ pēc kārtas ņemtus naturālus skaitļus, tad viens no tiem dalās ar $30$, tātad ar $2$; $3$; $5$. Tātad meklējamais maksimums ir $29$.


# <lo-sample/> LV.NOL.2003.9.2

Dots, ka $ABCD$ un $AEFG$ ir paralelogrami; punkti $B$, $D$, $E$, $G$ atrodas uz vienas taisnes. Zināms, ka punkti $C$ un $F$ nesakrīt. Pierādīt, ka $CF \parallel BD$.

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

Diagonāle sadala paralelogramu divos vienādos trijstūros. Vienādos trijstūros augstumi pret atbilstošajām malām ir vienādi. Tāpēc $C$ un $F$ attālumi līdz taisnei $BD$ abi vienādi ar $A$ attālumu līdz šai taisnei. Tāpēc $CF \parallel BD$.


# <lo-sample/> LV.NOL.2003.9.3

Dots, ka $a$ un $b$ – kaut kādi skaitļi. Pierādīt, ka $a^2+ab+b^2 \geq 6(a+b-2)$.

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

Pārnesam visus locekļus nevienādības kreisajā pusē un aplūkojam kreiso pusi kā mainīgā $a$ kvadrātfunkciju:

$$
f(a)=a^2+a(b-6)+(b^2-6b+12)
$$

Atbilstošā kvadrātvienādojuma diskriminants ir:

$$
(b-6)^2-4(b^2-6b+12)=-3b^2+12b-12=-3(b-2)^2 \le 0.
$$

No šejienes seko vajadzīgais.

## Atrisinājums-2

Pārnesot locekļus uz kreiso pusi, pārveidojam to par

$$
(a-2)^2+(a-2)(b-2)+(b-2)^2=x^2+xy+y^2=\left(x+\frac{y}{2}\right)^2+\frac{3}{4}y^2 \ge 0 \quad (x=a-2,\ y=b-2).
$$


# <lo-sample/> LV.NOL.2003.9.4

Dots kvadrāts, kas sastāv no $5 \times 5$ vienādām kvadrātiskām rūtiņām. Ar melnu krāsu atzīmēja $n$ rūtiņu centrus. Pierādiet:

**(A)** ja $n=16$, tad var gadīties, ka nekāds atzīmētais centrs nav viduspunkts nogrieznim, kura abi gali arī atzīmēti,

**(B)** ja $n=17$, tad noteikti atradīsies tāds atzīmēts centrs, kas ir viduspunkts nogrieznim, kura abi gali arī atzīmēti.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** skat. 1. zīm.

![](LV.NOL.2003.9.4A.png){ width=100px }

1. zīm.

**(B)** šķirojam divus gadījumus:

$b^1$) ja kvadrāta vidējās rūtiņas centrs nav atzīmēts, tad vismaz vienā no $8$ trīs rūtiņu taisnstūriem atzīmēti $3$ centri, jo $8 \cdot 2=16<17$ (skat. 2. zīm.). Tie veido vajadzīgo konfigurāciju.

![](LV.NOL.2003.9.4B.png){ width=100px }

2. zīm.

$b^2$) ja kvadrāta vidējās rūtiņas centrs ir atzīmēts, tad vismaz vienā no $12$ pret šo centru simetriskajiem rūtiņu pāriem (skat. 3. zīm.) atzīmēti abi centri (jo $16>12$). Kopā ar vidējās rūtiņas centru tie veido vajadzīgo konfigurāciju.

![](LV.NOL.2003.9.4C.png){ width=150px }

3.zīm.


# <lo-sample/> LV.NOL.2003.9.5

Uz galda atrodas $n$ konfektes. Andris un Pēteris pēc kārtas izdara gājienus; pirmais iet Andris. Ar vienu gājienu tiek paņemtas dažas konfektes; pie tam jāņem vismaz $1$ konfekte, bet nedrīkst ņemt vairāk par pusi uz galda esošo konfekšu. Tas zēns, pēc kura gājiena uz galda paliek $1$ konfekte, zaudē.

Kas uzvar, pareizi spēlējot, ja

**(A)** $n=47$,

**(B)** $n=2003$?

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

Sauksim skaitli $n$ par sliktu, ja spēlētājs, kuram jāizdara gājiens situācijā, kad uz galda ir $n$ konfektes, ir spiests zaudēt (ja vien viņa pretinieks spēlē pareizi). Acīmredzot $2$ ir slikts skaitlis. Pierādīsim: ja $n$ ir slikts skaitlis, tad arī $2n+1$ ir slikts skaitlis. Tiešām, no $2n+1$ konfektēm mēs drīkstam ņemt tikai $1$; $2$; $\ldots$; $n$ konfektes, atstājot attiecīgi $2n$; $2n-1$; $\ldots$; $n+1$ konfektes. Tad pretinieks, ņemot attiecīgi $n$; $n-1$; $\ldots$; $1$ konfekti; atstāj mums $n$ konfektes - sliktu skaitu, un mēs esam spiesti zaudēt. Tātad slikti skaitļi ir $2$; $5$; $11$; $23$; $47$; $95$; $191$; $383$; $767$; $1535$; $3071$; $\ldots$ . No šejienes redzam, ka

**(A)** pie $n=47$, pareizi spēlējot, uzvar Pēteris,

**(B)** pie $n=2003$, pareizi spēlējot, uzvar Andris; viņš ar savu pirmo gājienu ņem $468$ konfektes, atstājot Pēterim sliktu skaitu - $1535$ konfektes.


# <lo-sample/> LV.NOL.2003.10.1

Dots, ka $x$ un $y$ – naturāli skaitļi. Vai var gadīties, ka

**(A)** $(2x+3y)(3x+2y)$ dalās ar $5$, bet nedalās ar $25$?

**(B)** $(2x+3y)(3x+2y)$ dalās ar $2003$, bet nedalās ar $2003^2$?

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

**(A)** nē, nevar. Ievērosim, ka $3(2x+3y)-2(3x+2y)=5y$. Ja $(2x+3y)(3x+2y)$ dalās ar $5$, tad vai nu $2x+3y$, vai $3x+2y$ dalās ar $5$. No minētās vienādības seko, ka tad arī otrs reizinātājs dalās ar $5$ (ja $2x+3y$ dalās ar $5$, tad $2(3x+2y)=3(2x+3y)-5y$ dalās ar $5$, tāpēc $3x+2y$ dalās ar $5$; otru gadījumu apskata analoģiski). Tāpēc reizinājums dalās ar $5 \cdot 5=25$.

**(B)** jā, var; piemēram, $x=1000$ un $y=1$. Tad $2x+3y=2003$, bet $3x+2y=3002$, kas nedalās ar $2003$.


# <lo-sample/> LV.NOL.2003.10.2

Pierādīt, ka katram reālam skaitlim $x$ pastāv vienādība

$$|x-1|+|x+1|+\bigl||x-1|-|x+1|\bigr|=2(|x|+1)$$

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

Aplūko atsevišķi apgabalus $x\le -1$; $-1<x\le 0$; $0<x\le 1$; $1<x$. Var atsaukties uz simetrijām un pārbaudīt tikai $2$ apgabalus.

## Atrisinājums-2

Ievērojam, ka $a+b+|a-b|=2\cdot\max(a,b)$. Tāpēc vienādības kreisajā pusē ir $2\cdot\max(|x-1|, |x+1|)$. Bet $\max(|x-1|, |x+1|)=|x|+1$ (skat. 4. zīm.)

![](LV.NOL.2003.10.2A.png){ width=200px }

4. zīm.


# <lo-sample/> LV.NOL.2003.10.3

Šaurleņķu trijstūrī $ABC$ nogriežņi $BD$ un $CE$ ir augstumi, $H$ – augstumu krustpunkts, $M$ – malas $BC$ viduspunkts, $S$ – nogriežņa $AH$ viduspunkts.

**(A)** pierādīt, ka $DE \perp MS$,

**(B)** pierādīt, ka $DSEM$ ir kvadrāts, ja $\angle BAC = 45^{\circ}$.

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

![](LV.NOL.2003.10.3A.png){ width=200px }

5. zīm.

**(A)** $ES=\frac{1}{2}AH$ un $SD=\frac{1}{2}AH$ kā mediānas taisnleņķa trijstūros pret hipotenūzu $AH$; tāpēc $ES=SD$. Līdzīgi pierāda, ka $ME=MD$. Tāpēc $\triangle SEM=\triangle SDM$. Šajos trijstūros no atbilstošajām virsotnēm $E$ un $D$ velkot perpendikulus pret $SM$ (kas ir atbilstošā mala abos trijstūros), perpendikulu pamati sakrīt. Tāpēc $DE\perp SM$.

**(B)** ja $\angle BAC=45^{\circ}$, tad $\triangle ADB$ - vienādsānu taisnleņķa trijstūris. Tāpēc $AD=BD$. Tā kā $\angle DAH=90^{\circ}-\angle DHA=90^{\circ}-\angle THB=\angle DBC$, tad $\triangle DAH=\triangle DBC$, tātad $AH=BC$. Tā kā mediāna pret hipotenūzu vienāda ar pusi no hipotenūzas, tad $ES=EM$, tātad $DSEM$ ir rombs.

Pēc pierādītā $\angle MDB=\angle SDA$ (leņķi vienādos trijstūros starp atbilstošajām malām un mediānām). Tāpēc $\angle SDM=\angle SDH+\angle MDB=\angle SDH+\angle SDA=\angle BDA=90^{\circ}$. Tāpēc $MESD$ kā rombs ar taisnu leņķi ir kvadrāts.


# <lo-sample/> LV.NOL.2003.10.4

Kvadrāts sastāv no $n \times n$ vienādām kvadrātiskām rūtiņām. Katrā rūtiņā jāieraksta pa skaitlim tā, lai katrā diagonālē ierakstīto skaitļu summa būtu $1$ (daži no skaitļiem var būt arī vienādi).  
Vai to var izdarīt, ja

**(A)** $n=7$,

**(B)** $n=8$?

**Paskaidrojums:** ja caur kādas rūtiņas centru novelk taisni $45^{\circ}$ leņķī pret kvadrāta malām, tad visas tās rūtiņas, caur kuru centriem iet šī taisne, veido diagonāli. Piemēram, $8 \times 8$ kvadrātam ir $30$ diagonāles ($15$ vienā virzienā, $15$ – otrā; arī viena pati stūra rūtiņa veido diagonāli.)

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

**(A)** jā. Augšējā un apakšējā rindā katrā rūtiņā ierakstām "$+1$", centrālajā rūtiņā "$-1$", citās rūtiņās - "$0$".

**(B)** nē. Izkrāsosim rūtiņas šaha galdiņa kārtībā. Apskatīsim baltās diagonāles. Vienā virzienā iet $8$ baltās diagonāles, otrā - $7$. Gan viena, gan otra grupa kopā satur visas baltās rūtiņas. Tātad visās baltās rūtiņās ierakstīto skaitļu summa būtu gan $8$, gan $7$ - pretruna.


# <lo-sample/> LV.NOL.2003.10.5

Plakne sadalīta kvadrātiņos kā rūtiņu lapa. Tajā uzzīmēts daudzstūris, uz kura kontūra neatrodas neviena rūtiņu virsotne, bet iekšpusē atrodas $101$ rūtiņu virsotne. Pierādīt, ka daudzstūra kontūrs krusto rūtiņu līnijas vismaz $42$ punktos.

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

Apskatīsim rūtiņu līnijas, kuras iet caur uzdevumā minētajām $101$ virsotnēm; pieņemsim, ka starp tām ir $x$ horizontālas un $y$ vertikālas līnijas. Skaidrs, ka $x\cdot y\ge 101$, jo $x\cdot y$ ir apskatāmo līniju krustpunktu skaits, un katrs no uzdevumā minētajiem $101$ punktiem ir divu līniju krustpunkts. Pēc nevienādības starp vidējo aritmētisko un vidējo ģeometrisko

$$
x+y\ge 2\cdot\sqrt{101}>20,
$$

tātad $x+y\ge 21$. Katra no $x+y$ līnijām krusto kontūru vismaz $2$ punktos. Tātad meklējamo krustpunktu ir vismaz $2\cdot 21=42$.


# <lo-sample/> LV.NOL.2003.11.1

Andris izvēlējās $5$ dažādus naturālus skaitļus un katriem diviem izvēlētajiem skaitļiem aprēķināja to summu. Kādu mazāko daudzumu dažādu rezultātu Andris varēja iegūt?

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

Pieņemsim, ka Andris izvēlējies $5$ skaitļus $a<b<c<d<e$. Viegli saprast, ka
$$a+b<a+c<a+d<a+e<b+e<c+e<d+e,$$
tātad ir vismaz $7$ dažādas summas. Izvēloties skaitļus $1$; $2$; $3$; $4$; $5$, iegūst tieši $7$ dažādas summas (no $3$ līdz $9$). Tātad meklējamais minimums ir $7$.


# <lo-sample/> LV.NOL.2003.11.2

Fibonači skaitļu virkni $F_1, F_2, F_3, \ldots$ definē šādi: $F_1=1$, $F_2=1$, $F_{n+2}=F_{n+1}+F_n$ pie $n=1; 2; 3; \ldots$.

Pierādīt, ka visiem naturāliem $n$ un $k$
$$
F_1^k+F_2^k+\ldots+F_n^k \le F_{n+2}^k-1.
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

Pie $k=1$ ir spēkā vienādība
$$F_1+F_2+F_3+\ldots+F_n=F_{n+2}-1.$$
To pierāda standartceļā ar matemātisko indukciju. Pierādīto vienādību pārveidojam par
$$F_1+F_2+F_3+\ldots+F_n+1=F_{n+2}.$$
Ceļot to $k$-jā pakāpē, kur $k>1$, kreisajā pusē bez $F_1^k$, $\ldots$, $F_n^k$ un $1$ parādās arī šo skaitļu reizinājumi. Tāpēc
$$F_1^k+F_2^k+F_3^k+\ldots+F_n^k+1<F_{n+2}^k.$$


# <lo-sample/> LV.NOL.2003.11.3

Dots, ka $ABC$ – šaurleņķu trijstūris, bet $BEFC$ un $ACMN$ – kvadrāti, kas konstruēti ārpus $\triangle ABC$. Taisne $t_1$ iet caur $B$ un ir perpendikulāra $AE$; taisne $t_2$ iet caur $A$ un ir perpendikulāra $BN$; taisne $t_3$ iet caur $C$ un ir perpendikulāra $AB$. Pierādīt, ka $t_1$, $t_2$ un $t_3$ krustojas vienā punktā.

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

![](LV.NOL.2003.11.3A.png){ width=200px }

6. zīm.

Apzīmējam $t_1$ un $t_3$ krustpunktu ar $S$. Tad $\angle AEB=\angle SBC$ un $\angle EAB=\angle BSC$ kā leņķi ar savstarpēji perpendikulārām malām. Bez tam $EB=BC$. Tāpēc $\triangle ABE=\triangle SCB$, tātad $SC=AB$. Līdzīgi pierāda, ka $t_2$ krusto $t_3$ tādā punktā $S_1$, ka $S_1C=AB$. No šejienes seko uzdevuma apgalvojums, jo abas krustošanās notiek "virs" $C$.


# <lo-sample/> LV.NOL.2003.11.4

Ir zināms, ka skaitlis $38$ ir mazākais naturālais skaitlis, kura kvadrāts beidzas ar $3$ četriniekiem: $38^2=1444$.

**(A)** vai šādu naturālu skaitļu ir bezgalīgi daudz?

**(B)** atrodiet otro mazāko naturālo skaitli ar šādu īpašību.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** der, piemēram, visi skaitļi $n$, kuru $3$ pēdējie cipari ir $038$ (pierādījumam pietiek iztēloties šāda skaitļa reizināšanu ar sevi "stabiņā").

**(B)** apzīmēsim meklējamo skaitli ar $x=38+a$. Tad
$$x^2=1444+76a+a^2=1444+a(76+a).$$
Skaitlim $a(76+a)$ jābeidzas ar $000$, tātad jādalās ar $1000$. Tā kā abi skaitļi $a$ un $76+a$ nevar vienlaicīgi dalīties ar $5$, tad viens no tiem dalās ar $125$. Tātad $a$ pirmās "aizdomīgās" vērtības ir
$$49;\ 125;\ 174;\ 250;\ 299;\ 375;\ 424;\ \ldots.$$
Pārbaudot atbilstošās vērtības $x=38+a$, redzam, ka mazākā derīgā ir
$$x=38+424=462.$$


# <lo-sample/> LV.NOL.2003.11.5

Lai iekļūtu pilī, kurā ļaunais burvis tur nolaupīto Sniegbaltīti, jāatbild uz $34$ jautājumiem. Katrs no $7$ rūķīšiem zina atbildes uz dažiem jautājumiem. Ir dots, ka katri $4$ rūķīši kopā zina atbildes uz visiem jautājumiem. Vai noteikti var atrast tādus $3$ rūķīšus, kas kopā zina atbildes uz visiem jautājumiem?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka tādu $3$ rūķīšu nav. Tad katriem trim rūķīšiem var atrast jautājumu, uz kuru neviens no viņiem nespēj atbildēt. Dažādu rūķīšu trijnieku ir $C_7^3=35$. Tā kā $35>34$, tad eksistē divi rūķīšu trijnieki, kam šis jautājums ir viens un tas pats. Bet šajos trijniekos kopā ir vismaz $4$ dažādi rūķīši. Tātad eksistē rūķīšu četrinieks, kas nespēj iekļūt pilī — pretruna ar doto.


# <lo-sample/> LV.NOL.2003.12.1

Skaitļu virknē pirmais un otrais loceklis abi ir $1$, bet katrs nākošais vienāds ar abu iepriekšējo summu. Vai ar $5$ dalās šīs virknes

**(A)** $20$-ais,

**(B)** $2003$-ais loceklis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katra nākošā virknes locekļa atlikumu, dalot ar $5$, iegūst, saskaitot abu iepriekšējo locekļu atlikumus, ja tos dala ar $5$, un iegūto summu dalot ar $5$ ar atlikumu. To ievērojot, virknes pirmo $22$ locekļu atlikumi, dalot ar $5$, ir sekojoši:
$$1,1,2,3,0,3,3,1,4,0,4,4,3,2,0,2,2,4,1,0,1,1,\ldots$$

**(A)** No šejienes jau redzam, ka $20$-ais virknes loceklis dalās ar $5$.

**(B)** Tā kā $1.$ un $2.$ locekļu atlikumi ($1,1$) ir tādi paši kā $21.$ un $22.$ locekļu atlikumi, tad atlikumu virkne ir periodiska ar periodu $20$. Tāpēc virknes $2003$-ais loceklis nedalās ar $5$.


# <lo-sample/> LV.NOL.2003.12.2

Taisnleņķa trijstūrī $ABC$ no taisnā leņķa virsotnes novilkts augstums $CH$. Trijstūros $ACH$ un $BCH$ ievilkto riņķu radiusu garumu summa ir $\frac{1}{4} AB$. Aprēķināt $\triangle ABC$ leņķus.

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

Apzīmēsim trijstūra $ABC$ katetes ar $a$ un $b$, hipotenūzu ar $c$. Viegli redzēt, ka, apzīmējot ievilktās riņķa līnijas rādiusu ar $r$, pastāv sakarība $2r+c=a+b$ (skat. 7. zīm.)

![](LV.NOL.2003.12.2A.png){ width=150px }

7. zīm.

Pielietojot šo formulu trijstūriem $ACH$ un $BCH$ un ievērojot, ka $a\cdot b=2L(ABC)=c\cdot CH$, tātad $CH=\frac{ab}{c}$, kā arī atceroties to, ka $AH=\frac{b^2}{c}$ un $BH=\frac{a^2}{c}$, iegūstam

$$
\frac{a^2}{c}+\frac{ab}{c}-a+\frac{b^2}{c}+\frac{ab}{c}-b=\frac{c}{2}
$$

kas viegli pārveidojama par

$$
c^2-2c(a+b)+4ab=0
$$

(aizstājot $a^2+b^2$ ar $c^2$). No šejienes $(c-2a)(c-2b)=0$, tātad vai nu $c=2a$, vai $c=2b$. Abos gadījumos $\triangle ABC$ leņķi ir $90^{\circ}; 30^{\circ}; 60^{\circ}$.


# <lo-sample/> LV.NOL.2003.12.3

Dots, ka $a$, $b$, $c$, $d$ – reāli skaitļi, kam pastāv sakarības $a^2 + b^2 = c^2 + d^2$, $a \cdot b + c \cdot d > 0$ un $a \cdot c + b \cdot d > 0$. Pierādīt, ka $a \cdot d + b \cdot c > 0$.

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

No uzdevumā dotā seko, ka $a^2+b^2=c^2+d^2>0$. Varam apzīmēt $a^2+b^2=c^2+d^2=M^2$, $M>0$. Tad varam uzskatīt, ka $a=M\sin\alpha$, $b=M\cos\alpha$, $c=M\sin\beta$, $d=M\cos\beta$. No dotā seko, ka $\sin2\alpha+\sin2\beta>0$ un $\cos(\alpha-\beta)>0$. Tā kā $\sin2\alpha+\sin2\beta=2\sin(\alpha+\beta)\cos(\alpha-\beta)$, tad secinām, ka $\sin(\alpha+\beta)>0$. Bet

$$
\sin(\alpha+\beta)=\frac{1}{M^2}(ad+bc).
$$


# <lo-sample/> LV.NOL.2003.12.4

Plakne sadalīta vienādās kvadrātiskās rūtiņās ar malas garumu $1$; rūtiņas izkrāsotas šaha galdiņa kārtībā. Apskatām daudzstūri, kura visas malas iet pa rūtiņu līnijām. Pierādiet:

**(A)** ja visu malu garumi ir pāra skaitļi, tad daudzstūra iekšpusē atrodas tikpat melno rūtiņu, cik balto,

**(B)** ja visu malu garumi ir nepāra skaitļi, tad melno rūtiņu daudzums daudzstūra iekšpusē nav vienāds ar balto rūtiņu daudzumu daudzstūra iekšpusē.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Varam apskatīt režģi, kas sastāv no kvadrātiem ar izmēriem $2\times2$; daudzstūra kontūrs iet arī pa šī režģa līnijām. Tātad daudzstūris sastāv no vairākiem šādiem kvadrātiem; bet katrā kvadrātā ir $2$ melnas un $2$ baltas rūtiņas.

**(B)** Daudzstūra iekšpusē ir vienāds skaits melno rūtiņu malu un balto rūtiņu malu (tās pa pāriem saskaras). Tā kā daudzstūra malu garumi ir nepāra skaitļi, tad ārpusē uz katras daudzstūra malas vienas krāsas rūtiņu malu ir par $1$ vairāk nekā otras krāsas rūtiņu malu, turklāt uz visām daudzstūra malām pārsvarā ir viena un tā pati krāsa. Tāpēc vienas krāsas rūtiņu malu ir par $n$ vairāk nekā otras; tāpēc vienas krāsas rūtiņu ir par $\frac{n}{4}$ vairāk nekā otras, kur $n$ – daudzstūra malu skaits.

Piezīme: nav taisnība, ka **(B)** gadījumā daudzstūris noteikti satur nepāra skaitu rūtiņu; skat., piem., 8. zīm.

![](LV.NOL.2003.12.4A.png){ width=100px }

8. zīm.


# <lo-sample/> LV.NOL.2003.12.5

Vai eksistē tādas $12$ ģeometriskas progresijas, kas sastāv no reāliem skaitļiem, ka katrs naturāls skaitlis no $1$ līdz $100$ ieskaitot pieder vismaz vienai no šīm progresijām?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atbilde: nē, neeksistē.

Pieņemsim, ka esam pierādījuši lemmu: nekādi $3$ pirmskaitļi nevar piederēt vienai un tai pašai ģeometriskai progresijai. Tad uzdevuma apgalvojums seko no fakta, ka $[1;100]$ satur $25$ pirmskaitļus un $25>12\cdot2$.

Pierādīsim lemmu. Pieņemsim no pretējā, ka $x<y<z$ – dažādi pirmskaitļi, $x=aq^m$, $y=aq^n$, $z=aq^k$, kur $m<n<k$. Tad $\frac{y}{x}=q^{n-m}$ un $\frac{z}{y}=q^{k-n}$. Tāpēc

$$
\left(\frac{y}{x}\right)^{k-n}=\left(\frac{z}{y}\right)^{n-m},
$$

no kurienes seko $y^{k-m}=z^{n-m}\cdot x^{k-n}$. Tas nav iespējams, jo kreisā puse dalās ar $y$, bet labā – nē.
