# <lo-sample/> LV.AMO.1996.5.1

Augošā kārtībā rindā izrakstīti visi naturālie skaitļi, kas nedalās ne ar $2$, ne ar $3$. Kāds skaitlis atrodas

**(A)** $100$-ajā vietā?

**(B)** $1996$-ajā vietā?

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

No katriem $6$ pēc kārtas sekojošiem skaitļiem, rindā ierakstīti divi skaitļi $6k+1$ un $6k+5$; $k=0,\ 1,\ 2,\ 3,\ \ldots$.

**(A)** Tātad $100$-ais skaitlis ir $6 \cdot 49+5=299$.

**(B)** $1996$-ais skaitlis ir $6 \cdot 997+5=5987$.


# <lo-sample/> LV.AMO.1996.5.2

Kvadrāts sastāv no $5 \times 5$ rūtiņām; centrālā rūtiņa izgriezta. Vai atlikušo daļu var sagriezt tādos “stūrīšos”, kādi parādīti 70. zīm.?

![](LV.AMO.1996.5.2.png){ width=50px }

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

To var izdarīt, piemēram, tā kā parādīts 23.1. zīmējumā.

![](LV.AMO.1996.5.2A.png){ width=80px }


# <lo-sample/> LV.AMO.1996.5.3

Kuba izmēri ir $8 \times 8 \times 8$. Tā virsma nokrāsota. Pēc tam kubu sagrieza mazos kubiņos ar izmēriem $1 \times 1 \times 1$. Cik ir tādu mazo kubiņu, kam daļa virsmas nokrāsota?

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

Ja atmetīsim ārējos kubiņus, tad paliks kubs ar izmēriem $6 \times 6 \times 6$. Tātad iekrāsoto kubiņu skaits ir $8 \cdot 8 \cdot 8 - 6 \cdot 6 \cdot 6 = 296$.


# <lo-sample/> LV.AMO.1996.5.4

Kādā mājā ir $1996$ stāvi. Tajā ir divi lifti. Ar vienu liftu var braukt $3$ stāvus uz augšu; ar otru liftu var braukt $5$ stāvus uz leju. Katru liftu var izsaukt uz jebkuru stāvu. Citu pārvietošanās līdzekļu starp stāviem nav.

Pierādīt, ka no katra stāva var nokļūt uz katru citu.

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

Var pārvietoties par vienu stāvu uz augšu, jo $1=3+3-5$, un par vienu stāvu uz leju, jo $-1=3+3+3-5-5$. Tātad var pārvietoties no jebkura stāva uz jebkuru. Jāievēro, ka saskaitāmo secību var mainīt, ja mēs atrodamies tuvu jumtam vai pamatam.


# <lo-sample/> LV.AMO.1996.5.5

Kādā valstī runā $1996$ dažādās valodās. Kāds ir mazākais vārdnīcu skaits, lai ar to palīdzību varētu tulkot no katras valodas uz katru citu (pieļaujamas vairākkārtīgas tulkošanas)? Ar katru vārdnīcu tulko tikai vienā virzienā.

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

Pietiek ar $1996$ vārdnīcām, kas tulko no pirmās valodas uz otro valodu, no otrās uz trešo, $\ldots$, no $1995$-tās valodas uz $1996$-to valodu, no $1996$-tās valodas uz pirmo valodu. Skaidrs, ka mazāk kā ar $1996$ vārdnīcām nepietiek, jo nepieciešama vismaz viena vārdnīca, kas tulkotu no katras valodas.


# <lo-sample/> LV.AMO.1996.6.1

Taisnstūris sastāv no $4 \times 5$ rūtiņām. Tas jāsagriež četrās dažādās figūrās, kas katra sastāv no $5$ rūtiņām (griezumiem jāiet pa rūtiņu līnijām). Pietiek parādīt vienu veidu, kā to izdarīt.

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

To var izdarīt, piemēram, tā, kā parādīts 23.2. zīmējumā.

![](LV.AMO.1996.6.1A.png){ width=80px }


# <lo-sample/> LV.AMO.1996.6.2

Pa apli izrakstīti naturāli skaitļi no $1$ līdz $6991$ ieskaitot kaut kādā kārtībā, katrs vienu reizi. Pierādīt, ka var atrast tādus divus blakus uzrakstītus skaitļus, kuru summa ir pāra skaitlis.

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

Tā kā $6991$ ir nepāra skaitlis, tad aplī kaut kur blakus stāvēs divi vienādas paritātes skaitļi. To summa būs pāra skaitlis.


# <lo-sample/> LV.AMO.1996.6.3

Cik ciparu ir skaitlim, kuru iegūst, aprēķinot summas $1+2+3+\cdots+1000$ vērtību?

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

Dotā summa ir vienāda ar $\frac{1000 \cdot 1001}{2}=500500$. Šim skaitlim ir $6$ cipari.


# <lo-sample/> LV.AMO.1996.6.4

Dotas $10$ kartiņas; uz tām uzrakstīts pa vienam ciparam (visi cipari dažādi). Kādu mazāko daudzumu kartiņu uz labu laimi jāpaņem, lai no šīm kartiņām noteikti varētu sastādīt skaitli, kas dalās ar $9$? (Skaitļa sastādīšanā var izmantot arī tikai daļu paņemto kartiņu.)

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

Jāpaņem vismaz $5$ kartiņas, jo paņemot $4$, uz tām varētu būt rakstīti skaitļi $1,\ 3,\ 4,\ 7$, no kuriem summā nevar izveidot skaitli, kas dalās ar $9$. Pierādīsim, ka paņemot $5$ kartiņas, atradīsies summa, kas dalīsies ar $9$. Ja tiks izvēlētas kartiņas ar skaitļiem $0$ vai $9$, tad nosacījums izpildās. Uzskatīsim, ka šādas kartiņas netiks izvēlētas. Pārējās kartiņas sadalīsim $4$ pāros: $(1,\ 8)$, $(2,\ 7)$, $(3,\ 6)$, $(4,\ 5)$. Tā kā izvēlētas piecas kartiņas, tad divas būs no viena pāra. Tās summā dos skaitli $9$, kas dalās ar $9$.


# <lo-sample/> LV.AMO.1996.6.5

Rindā uzrakstīti $1996$ vieninieki. Ar vienu gājienu nosvītro divus pirmos vēl nenosvītrotos skaitļus un rindas galā pieraksta to summu. Tā turpina, kamēr paliek viens vienīgs nenosvītrots skaitlis.

**(A)** Kāds tas ir?

**(B)** Cik skaitļu (nosvītroto un nenosvītroto) kopā šai brīdī uzrakstīts?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Gājienu rezultātā nemainās nenosvītroto skaitļu summa. Tā kā sākumā visu uzrakstīto skaitļu summa ir $1996$, tad pēdējais nenosvītrotais skaitlis ir $1996$.

**(B)** Katrā gājienā nenosvītroto skaitļu skaits samazinās par $1$. Tātad pavisam tiks izdarīti $1995$ gājieni; katrā gājienā klāt tiek pierakstīts viens skaitlis. Tātad beigās (nosvītroto un nenosvītroto) skaitļu skaits būs $1996+1995$.


# <lo-sample/> LV.AMO.1996.7.1

Iedomāsimies, ka tiek atvērtas iekavas izteiksmē $(a+b+c)(a+b+c)(a+b+c)$.

**(A)** Cik saskaitāmo radīsies, ja līdzīgus locekļus nesavilks?

**(B)** Cik saskaitāmo paliks, ja savilks visus līdzīgos locekļus?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $27$ saskaitāmie.

**(B)** $10$ saskaitāmie.


# <lo-sample/> LV.AMO.1996.7.2

Daudzstūri ar vienu taisnu griezienu sagrieza divās daļās - piecstūrī un sešstūrī. Cik virsotņu varēja būt sākotnējam daudzstūrim?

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

Griezieniem ir divi gali. Katrs grieziens palielina kopējo virsotņu skaitu par $0;\ 1;\ 2;\ 3$ vai $4$ (skat. 23.3. zīm.), bet ne vairāk kā $4$, jo klāt rodas ne vairāk kā $4$ virsotnes.

![](LV.AMO.1996.7.2A.png){ width=250px }

Viegli redzēt, kā šos gadījumus var realizēt, lai rastos $5$-stūris un $6$-stūris.

Tātad sākotnējam daudzstūrim varēja būt $5+6=11;\ 10;\ 9;\ 8;\ 7$ virsotnes.


# <lo-sample/> LV.AMO.1996.7.3

Uz galda ir konfektes. Divi spēlētāji pēc kārtas ēd vai nu pa $2$, vai pa $4$ konfektēm. Kas nevar izdarīt gājienu, zaudē. Kas uzvar, pareizi spēlējot - pirmais vai otrais spēlētājs? Atbildēt uz šo jautājumu, ja

**(A)** $n=18$,

**(B)** $n=1996$.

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

**(A)** Uzvar otrais spēlētājs, atstājot pēc sava gājiena pirmajam spēlētājam $12$, $6$ un $0$ konfektes, neatkarīgi no pirmā spēlētāja gājieniem.

**(B)** Uzvar pirmais spēlētājs, pirmajā gājienā apēdot $4$ konfektes, atstājot $1992=6k$, un katrā gājienā turpinot atstāt pēc sevis $6k$ konfektes.


# <lo-sample/> LV.AMO.1996.7.4

Uz tāfeles uzrakstīti $5$ dažādi naturāli skaitļi. Pierādīt, ka no tiem var izvēlēties trīs skaitļus tā, lai izvēlēto skaitļu summa dalītos ar $3$.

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

Ja no šiem $5$ skaitļiem ir trīs, kas atšķirīgi pēc moduļa $3$ - tātad $0,\ 1$ un $2$, tad to summa dalās ar $3$. Pretējā gadījumā tie pieņem tikai divas vērtības pēc moduļa $3$. Tātad no $5$ skaitļiem vismaz trīs ir kongruenti pēc moduļa $3$. To summa dalās ar $3$.


# <lo-sample/> LV.AMO.1996.7.5

Uz tāfeles uzrakstīti skaitļi $2;\ 3;\ 4;\ 5;\ 6$. Ar vienu gājienu atļauts izvēlēties jebkurus divus uzrakstītus skaitļus $a$ un $b$, nodzēst tos un to vietā uzrakstīt skaitļus $a+b$ un $a \cdot b$.

Vai, daudzkārt atkārtojot šādus gājienus, var panākt, lai uz tāfeles vienlaicīgi atrastos $1993;\ 1994;\ 1995;\ 1996;\ 1997$?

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

Nē, nevar. Aplūkojiet pēdējo gājienu.


# <lo-sample/> LV.AMO.1996.8.1

Vienādojumu $x^2+ax+b=0$ un $x^2+px+q=0$ saknes ir naturāli skaitļi; abas pirmā vienādojuma saknes lielākas par abām otrā vienādojuma saknēm. Pierādīt, ka $a<p$ un $b>q$.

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

Apzīmēsim ar $x_1$ un $x_2$ pirmā vienādojuma saknes un ar $x_3$ un $x_4$ otrā vienādojuma saknes. Tad no Vjeta teorēmas seko, ka $a=-(x_1+x_2)<-(x_3+x_4)=p$ un $b=x_1 \cdot x_2>x_3 \cdot x_4=q$.


# <lo-sample/> LV.AMO.1996.8.2

Andris izvēlējās $6$ dažādus naturālus skaitļus un aprēķināja to summas pa diviem. Vai $10$ no iegūtajām summām var būt pirmskaitļi?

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

Ja izvēlēti $m$ pāra skaitļi un $n$ nepāra skaitļi ($m+n=6$), tad būs $n \cdot m$ summas, kas dos nepāra skaitļus. Tā kā $m \cdot n \leq 9$, ja $m+n=6$ (pierādiet to!), tad nepāra skaitļi būs ne vairāk par $9$. Tātad nevar būt $10$ pirmskaitļu, jo pāra skaitļi, kas lielāki par $2$, nav pirmskaitļi.


# <lo-sample/> LV.AMO.1996.8.3

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Katrā rūtiņā ierakstīts naturāls skaitlis. Ja divām rūtiņām ir kopīga mala, tad tajās ierakstītie skaitļi atšķiras viens no otra ne vairāk kā par $1$. Pierādīt, ka ir skaitlis, kas ierakstīts vismaz $5$ rūtiņās.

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


# <lo-sample/> LV.AMO.1996.8.4

Nezinītim ir $15$ pēc ārējā izskata vienādas lodītes; uz tām uzrakstīts attiecīgi "$1\mathrm{g}$", "$2\mathrm{g}$",..., "$15\mathrm{g}$". Ir zināms, ka ne vairāk kā triju lodīšu masa norādītas nepareizi. Kā viņš var noskaidrot, vai lodīte ar uzrakstu "$1\mathrm{g}$" tiešām sver vienu gramu, lietojot sviras svarus bez atsvariem?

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

Nezinītim jāizpilda $14$ svēršanas, noliekot uz viena svaru kausa lodītes, uz kurām rakstīts $1\mathrm{g}$ un $x\ \mathrm{g}$, bet uz otra - lodīti, uz kuras rakstīts $(x+1)\ \mathrm{g}$. Ja lielākajā daļā svēršanu ir līdzsvars, tad lodīte, uz kuras rakstīts $1\mathrm{g}$, tiešām sver $1\mathrm{g}$.


# <lo-sample/> LV.AMO.1996.8.5

Novilktas $5$ taisnes (skat. 71. zīm.). Vai nogriežņu garumi var būt tādi, kā norādīti zīmējumā?

![](LV.AMO.1996.8.5.png){ width=250px }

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

Nē, tā nevar būt.


# <lo-sample/> LV.AMO.1996.9.1

Kādām $n$ vērtībām vienādojumam $x^2+nx+6n=0$ eksistē vismaz viena sakne?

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

Vienādojumam eksistē sakne, ja tā diskriminants $n^2-24n \geq 0$.

Atbilde: $n \leq 0$ vai $n \geq 24$.


# <lo-sample/> LV.AMO.1996.9.2

Trijstūra malu garumi ir $a$, $b$, $c$; pie tam $a \leq b \leq c$. Tā laukums ir $2$. Pierādīt, ka $b \geq 2$.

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


# <lo-sample/> LV.AMO.1996.9.3

Uz tāfeles uzrakstīti $50$ dažādi naturāli skaitļi, kas nepārsniedz $100$. Pierādīt, ka no tiem var izvēlēties dažus (varbūt vienu pašu) tā, lai izvēlēto skaitļu summa būtu kāda naturāla skaitļa kvadrāts.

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

Visus naturālos skaitļus sadalīsim sekojošās grupās $100$; $50$; $(1, 99)$; $(2, 98)$; $(3, 97)$; ... ; $(49, 51)$. Ja starp uzrakstītajiem $50$ skaitļiem ir skaitlis $100$, tad to var arī izvēlēties. Pretējā gadījumā $50$ skaitļi pieder $50$ grupām. Ja kādā no grupām ir divi skaitļi, tad tie summā dod $100$ - naturālu skaitļu kvadrātu. Ja nevienā grupā nav divu skaitļu, tad katrā grupā ir viens no uzrakstītajiem skaitļiem; Tāds ir arī grupā $(36, 64)$. To var izvēlēties, jo šie abi skaitļi ir naturālu skaitļu kvadrāti.


# <lo-sample/> LV.AMO.1996.9.4

Riņķī ievilkts sešstūris $ABCDEF$. Tā diagonāles $AD$, $BE$, $CF$ krustojas vienā punktā. Pierādīt, ka $AB \cdot CD \cdot EF = BC \cdot DE \cdot FA$.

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

No trijstūru $\Delta ABO$ un $\Delta DEO$ līdzības seko, ka $\frac{AO}{OE}=\frac{AB}{ED}$. Līdzīgi pierāda, ka $\frac{EO}{OC}=\frac{EF}{BC}$ un $\frac{OC}{AO}=\frac{CD}{AF}$. Sareizinot šīs vienādības, iegūstam prasīto.


# <lo-sample/> LV.AMO.1996.9.5

Darbnīcā strādā $7$ strādnieki; tajā ir $5$ dažādi darbgaldi. Katru dienu darbā ierodas tikai $5$ strādnieki. Apmācīt vienu strādnieku strādāt uz viena darbgalda izmaksā $100$ latus. Kādas ir mazākās apmācības izmaksas, ar kurām var garantēt, ka visi darbgaldi varēs strādāt neatkarīgi no tā, kuri strādnieki ieradīsies darbā? (Katrs strādnieks vienlaicīgi strādā tikai pie viena darbgalda.)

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

Mazākās apmācības izmaksas ir $1500$ lati.


# <lo-sample/> LV.AMO.1996.10.1

Apskatām visus vienādojumus $x^2+px+q=0$, kur $p$ un $q$ - naturāli skaitļi, kas nepārsniedz $10$. Cik starp tiem ir tādu, kam ir vismaz viena sakne?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vienādojumam ir saknes, ja tā diskriminants nav negatīvs, t.i. $p^2-4q \geq 0$. Naturālu skaitļu pāru $(p,q)$, kuriem izpildās šī nevienādība, ir $62$.


# <lo-sample/> LV.AMO.1996.10.2

Uz šaurleņķa trijstūra $ABC$ malām kā pamatiem ārpus $ABC$ konstruēti regulāri trijstūri. Pierādīt, ka šiem regulārajiem trijstūriem apvilktās riņķa līnijas krustojas vienā punktā.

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


# <lo-sample/> LV.AMO.1996.10.3

Vai var atrast tādus $5$ dažādus naturālus skaitļus, lai katru četru summa dalītos ar piekto? Vai var atrast tādus $1996$ dažādus naturālus skaitļus, lai katru $1995$ skaitļu summa dalītos ar atlikušo?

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

Var izvēlēties piecus šādus skaitļus: $1,\ 2,\ 3,\ 6,\ 12$.

Ar indukciju pierāda, ka var izvēlēties arī $n$ šādus skaitļus, sākot ar norādītajiem un katru nākošo ņemot kā visu iepriekšējo skaitļu summu.


# <lo-sample/> LV.AMO.1996.10.4

Izveidojam no skaitļiem $1;\ 2;\ 3;\ldots;\ n$ visas iespējamās virknes garumā $4$ (pieļaujamas arī virknes, kurās daži vai visi locekļi ir vienādi).

Pierādīt, ka visu virkņu minimālo elementu summa ir $1^4+2^4+\ldots+n^4$.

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

Pierādījumā izmantojam to, ka sastādām tabulu, kuras summu aprēķinām divējādi: summējot skaitļus pa rindiņām un pēc tam aprēķinot to summu, un summējot skaitļus pa kolonām un pēc tam aprēķinot to summu.


# <lo-sample/> LV.AMO.1996.10.5

Ar $a(n)$ apzīmējam skaitlim $\sqrt{2n}$ tuvāko veselo skaitli.

Aprēķināt summu $\frac{1}{a(1)}+\frac{1}{a(2)}+\cdots+\frac{1}{a(1996)}$.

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

Vispirms pierādām, ka starp virknes $a(n)$ locekļiem katrs naturāls skaitlis $k$ parādās tieši $k$ reizes. Tātad visus dotās summas locekļus, izņemot pēdējos, var sagrupēt grupās (katrā grupā ir $k$ locekļi, vienādi ar $\frac{1}{k}$), kuru summas ir $1$. Ir $62$ tādas pilnas grupas un atliek grupa, kura satur $43$ locekļus $\frac{1}{63}$. Tātad visa summa ir vienāda ar $62\frac{43}{63}$.


# <lo-sample/> LV.AMO.1996.11.1

Kvadrātvienādojuma $x^2+px+q=0$ saknes $x_1$ un $x_2$. Izsacīt izteiksmes $x_1^6x_2^2+x_1^2x_2^6$ vērtību ar $p$ un $q$ palīdzību, nelietojot kvadrātsaknes zīmi.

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

$$x_1^6x_2^2+x_1^2x_2^6=x_1^2x_2^2\left((x_1+x_2)^4-6x_1^2x_2^2-4x_1x_2\left((x_1+x_2)^2-2x_1x_2\right)\right)=$$
$$q^2\left((-p)^4-6q^2-4q\left((-p)^2-2q\right)\right)=q^2(p^4-4qp^2+2q^2)$$


# <lo-sample/> LV.AMO.1996.11.2

Dots, ka $a+b+c>0$, $ab+ac+bc>0$ un $abc>0$. Pierādīt, ka $a$, $b$, $c$ visi ir pozitīvi skaitļi.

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

No nevienādības $abc>0$ seko, ka vai nu visi skaitļi $a$, $b$, $c$, ir pozitīvi (un tad apgalvojums pierādīts), vai arī divi no tiem, teiksim $a$ un $b$, ir negatīvi, bet $c$ pozitīvs. Aplūkosim šo gadījumu: $a<0$, $b<0$, $c>0$. No nevienādības $a+b+c>0$ seko, ka $|c|>|a|$.

Izdalot otro no dotajām nevienādībām ar pozitīvu skaitli $abc$, iegūstam nevienādību $\frac{1}{c}+\frac{1}{b}+\frac{1}{a}>0$. Tā kā tikai saskaitāmais $\frac{1}{c}$ ir pozitīvs, tad $\left|\frac{1}{c}\right|>\left|\frac{1}{a}\right|$, bet tas ir pretrunā ar nevienādību $|c|>|a|$. Tātad visi dotie skaitļi ir pozitīvi.


# <lo-sample/> LV.AMO.1996.11.3

Atrisināt naturālos skaitļos vienādojumu $x^2+x=y^7$.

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


# <lo-sample/> LV.AMO.1996.11.4

Dots, ka $ABC$ ir šaurleņķa trijstūris un $\angle BAC=60^{\circ}$. Novelkam taisnes, uz kurām atrodas trijstūra augstumi, kas vilkti no virsotnēm $B$ un $C$. Pierādīt, ka $\triangle ABC$ apvilktās riņķa līnijas centrs atrodas vienādos attālumos no tām.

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

Pierādījumā izmanto teorēmu par ievilktajiem leņķiem.


# <lo-sample/> LV.AMO.1996.11.5

Trīs valstīs katrā dzīvo pa $n$ zinātniekiem. Katram no viņiem abās pārējās valstīs kopā ir tieši $n+1$ paziņas. (Uzskatām: ja $A$ pazīst $B$, tad $B$ pazīst $A$.) Pierādīt: var izvēlēties katrā valstī pa vienam zinātniekam tā, ka trīs izvēlētie katrs pazīst katru.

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

Pierādījumā izmanto Dirihlē principu.


# <lo-sample/> LV.AMO.1996.12.1

Atrisināt vienādojumu $\sin x \sin 2x = \sin 3x \sin 4x$.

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

Vienādojumu var pārveidot formā $\cos 7x = \cos 3x$.


# <lo-sample/> LV.AMO.1996.12.2

Izliektam daudzskaldnim ir $n$ skaldnes; tās visas ir trijstūri. Kāds var būt $n$?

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


# <lo-sample/> LV.AMO.1996.12.3

**(A)** Vai eksistē tādi pirmskaitļi $x$, $y$ un $z$, ka $x^2+y^2=z^2$?

**(B)** Vai eksistē tādi pirmskaitļi $x$, $y$, $z$, $u$, $v$, ka $x^2+y^2=z^2+u^2+v^2$?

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

**(A)** No vienādības seko, ka vismaz viens no skaitļiem $x$, $y$, $z$ ir pāra skaitlis, tātad vienāds ar $2$. Skaidrs, ka $z \neq 2$. Tā kā gadījumi $x=2$ un $y=2$ ir līdzvērtīgi, tad uzskatīsim, ka $x=2$. Iegūsim vienādojumu $4=z^2-y^2=(z-y)(z+y)$, kuram nav atrisinājuma naturālos skaitļos.

**(B)** Šādi pirmskaitļi neeksistē: pretruna iegūstama pēc moduļa $8$.


# <lo-sample/> LV.AMO.1996.12.4

Šaurleņķa trijstūrī $ABC$ bisektrise no virsotnes $A$, mediāna no virsotnes $B$ un augstums no virsotnes $C$ krustojas vienā punktā.

Pierādīt, ka $\angle BAC \geq 45^{\circ}$.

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


# <lo-sample/> LV.AMO.1996.12.5

Viesībās piedalās $2n$ cilvēki; katrs no viņiem pazīst vismaz $n$ citus (ja $A$ pazīst $B$, tad $B$ pazīst $A$). Pierādīt: viesus var nosēdināt ap apaļu galdu tā, lai katram abās pusēs sēdētu viņa paziņas.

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

Vispirms nosēdinām viesus patvaļīgi. Ja blakus sēž tikai paziņas, tad viss kārtībā. Pieņemsim tomēr, ka šajās viesībās blakus sasēdināti cilvēki, kuri nepazīst viens otru. Apzīmēsim tos ar $A$ un $B$. Tālāk aplūkosim pārējos viesus, virzoties no $A$ un $B$ pulksteņa rādītāju kustības virzienā. Pieņemsim, ka ir izdevies atrast tādus divus blakussēdošus viesus $C$ un $D$, ka $A$ ar $C$ ir pazīstami un $B$ ar $D$ arī ir pazīstami. Tādā gadījumā visu viesu rindu no $B$ līdz $C$ apgriež otrādā secībā. Pārējo viesu secību atstāj nemainītu. Šīs procedūras rezultātā blakussēdošo pazīstamo skaits ir palielinājies. Šo procedūru atkārto, kamēr visi blakussēdošie ir paziņas. Atliek pierādīt, ka tiešām katru reizi, kad atrasts pāris no viens otru nepazīstošiem blakussēdētājiem (kā $A$ un $B$), izdosies atrast vēl vienu pāri (kā $C$ un $D$), lai izdarītu attiecīgās izmaiņas. To var pierādīt izmantojot Dirihlē principu.
