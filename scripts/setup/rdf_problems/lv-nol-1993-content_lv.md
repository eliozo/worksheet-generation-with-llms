# <lo-sample/> LV.NOL.1993.5.1

Dota $96$ cm gara taisnstūrveida papīra sloksnīte; tās platums nav zināms. Kā bez mērinstrumentiem var nogriezt no tās $45$ cm garu gabalu?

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

Pārlokot sloksnīti uz pusēm. Iegūstam $48$ cm garu sloksnīti. Pēc tam pārlikam to uz pusēm, un tā $5$ reizes. Tā ar locījuma līnijām sadalīsies $32$ trīs centimetrus garos gabalos. Atskaitīsim $15$ šādus gabalus no sloksnītes gala un nogriezīsim šo gabalu. Šis gabals būs tieši $45$ cm garš.


# <lo-sample/> LV.NOL.1993.5.2

Četras taisnes, krustojot riņķi, sadala to $7$ daļās (skat. 43.1. zīm.).

![](LV.NOL.1993.5.2.png){ width=150px }

43.1. zīm.

Vai var tajās ierakstīt skaitļus no $1$ līdz $7$ (dažādās daļās -- dažādus skaitļus) tā, lai katrai taisnei abās pusēs uzrakstīto skaitļu summa būtu viena un tā pati?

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

To var izdarīt, piemēram, tā, kā parādīts 43.5. zīmējumā.

![](LV.NOL.1993.5.2A.png){ width=150px }

43.5. zīm.

Iespējami arī citi varianti.


# <lo-sample/> LV.NOL.1993.5.3

Cik ciparu ir skaitļu $36\,812\,439$ un $58\,937\,402$ reizinājumā? Ar kādu ciparu tas sākas, ar kādu -- beidzas?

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

Dotais reizinājums ir lielāks par

$$36\,000\,000 \cdot 58\,000\,000 = 2\,088\,000\,000\,000\,000$$

un mazāks par

$$37\,000\,000 \cdot 59\,000\,000 = 2\,203\,000\,000\,000\,000,$$

Tātad tas satur $16$ ciparus un sākas ar $2$.

Reizinājuma pēdējais cipars ir atkarīgs tikai no reizinātāju pēdējā cipara; tā kā $9 \cdot 2 = 18$, tad reizinājuma pēdējais cipars ir $8$.


# <lo-sample/> LV.NOL.1993.5.4

Cik dažādu krustpunktu var būt $6$ taisnes nogriežņiem? Uzrādiet visas iespējas un pierādiet, ka citu bez uzrādītajām nav.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var uzzīmēt nogriežņus tā, lai katrs krustotos ar katru un visi krustpunkti būtu dažādi; piemēram, kā parādīts 43.6. zīmējumā.

![](LV.NOL.1993.5.4A.png){ width=200px }

43.6. zīm.

Šeit veidojas $15$ krustpunkti. Tā kā divi nogriežņi nevar krustoties vairāk kā vienā punktā, tad kopējais krustpunktu skaits nevar būt lielāks par $15$. Pakāpeniski saīsinot no viena gala kādu no nogriežņiem, viens krustpunkts pazudīs. Iegūsim $14$ krustpunktus. Atkārtojot šo procesu iegūsim $13, 12, 11, \ldots, 0$ krustpunktus.

Atbilde: krustpunktu skaits var būt jebkurš vesels skaitlis no $0$ līdz $15$.


# <lo-sample/> LV.NOL.1993.5.5

Pa rūtiņu lapas līnijām uzzīmēta noslēgta līnija, kas ne caur vienu punktu neiet vairāk kā $1$ reizi. Vai tai var būt tieši

**(A)** $10$ stūri,

**(B)** $11$ stūri,

**(C)** $1000$ stūri.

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

**(A)** Jā, tā var būt; skat. 43.7. zīm.

![](LV.NOL.1993.5.5A.png){ width=100px }

43.7. zīm

**(B)** Nē, nevar būt. Ievērosim, ka stūru skaits ir vienāds ar līnijas posmu skaitu. Bet posmu skaitam ir jābūt pāra skaitlim, jo aiz katra horizontālā posma seko vertikālais posms un otrādi. Tas nozīmē, ka horizontālo un vertikālo posmu skaiti ir vienādi, un kopējais posmu skaits ir pāra skaitlis.

**(C)** Jā, tā var būt; zīmējumu veidojam līdzīgi **(A)** punkta zīmējumam, tikai "kāpnīti" ievietojam kvadrātā ar izmēriem $499 \cdot 499$.


# <lo-sample/> LV.NOL.1993.6.1

Atrast kaut vienu tādu skaitli, kura veselās daļas un daļveida daļas reizinājums ir $1993$.

Cik pavisam ir tādu skaitļu?

Par skaitļa $x$ veselo daļu (apzīmē $[x]$) sauc lielāko veselo skaitli, kas nepārsniedz $x$.

Par skaitļa $x$ daļveida daļu (apzīmē $\{x\}$) sauc skaitli $x-[x]$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tāds skaitlis, piemēram, ir $1994\frac{1993}{1994}$. Tiešām,

$$
\left[1994\frac{1993}{1994}\right]=1994,\quad \left\{1994\frac{1993}{1994}\right\}=\frac{1993}{1994}\ \text{un}
$$

$$
\left[1994\frac{1993}{1994}\right]\cdot\left\{1994\frac{1993}{1994}\right\}=1994\cdot\frac{1993}{1994}=1993.
$$

Pavisam tādu skaitļu ir bezgalīgi daudz. Varam izvēlēties jebkuru naturālu skaitli $n \ge 1994$ un iegūt prasīto skaitli $n+\frac{1993}{n}$.


# <lo-sample/> LV.NOL.1993.6.2

Vai no figūrām, kāda parādīta 43.2. zīm. var salikt

**(A)** taisnstūri ar izmēriem $5 \cdot 10$,

**(B)** taisnstūri ar izmēriem $3 \cdot 8$?

Figūras var būt novietotas arī citādi.

![](LV.NOL.1993.6.2.png){ width=100px }

43.2. zīm.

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

**(A)** Nē, nevar, jo kopējais taisnstūra rūtiņu skaits nedalās ar $4$, bet katra figūra aizņem $4$ rūtiņas; tātad kopējais noklāto rūtiņu skaits dalīsies ar $4$.

**(B)** Jā, var; skat., piemēram, 43.8. zīm.

![](LV.NOL.1993.6.2A.png){ width=150px }

43.8. zīm.


# <lo-sample/> LV.NOL.1993.6.3

Izrakstām ar zilu tinti rindā augošā kārtībā visus naturālos skaitļus, kas dalās ar $9$. Zem katra skaitļa ar sarkanu tinti uzrakstām tā ciparu summu.

Vai "sarkanajā rindā" ātrāk parādīsies skaitlis $45$ vai piecas reizes pēc kārtas uzrakstīts skaitlis $36$?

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

Skaitlis $45$ sarkanajā rindā pirmo reizi parādās zem skaitļa $99999$. Bet tieši pirms šī skaitļa zilajā rindā atrodas skaitļi

$$99954,\ 99963,\ 99972,\ 99981,\ 99990$$

Zem šiem skaitļiem būs parakstīti skaitļi $36$. Tātad sarkanajā rindā ātrāk parādīsies pieci pēc kārtas skaitļi $36$.


# <lo-sample/> LV.NOL.1993.6.4

Vai kuba šķautnes var sanumurēt ar skaitļiem no $1$ līdz $12$ (katru šķautni -- ar citu skaitli) tā, lai katru tādu triju šķautņu numuru summa, kuras iziet no vienas virsotnes, dalītos ar $3$?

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

Jā, var. Visas šķautnes var iedalīt trīs virzienu grupās (no katras virsotnes iziet pa vienam nogrieznim katrā virzienā; skat. 43.9. zīm.)

![](LV.NOL.1993.6.4A.png){ width=150px }

43.9. zīm.

Visas pirmajā virzienā ejošās šķautnes numurēsim ar skaitļiem $1$, $4$, $7$, $10$ (šie skaitļi, dalot ar $3$, dod atlikumā $1$; tos var pierakstīt kā $3a+1$). Visas otrajā virzienā ejošās šķautnes numurēsim ar skaitļiem $2$, $5$, $8$, $11$ (šie skaitļi, dalot ar $3$, dod atlikumā $2$; tos var pierakstīt kā $3b+2$). Visas trešajā virzienā ejošās šķautnes numurēsim ar skaitļiem $3$, $6$, $9$, $12$ (šie skaitļi, dalot ar $3$, dod atlikumā $0$; tos var pierakstīt kā $3c$). Tad katrā virsotnē ieejošo šķautņu numuru summa ir

$$(3a+1)+(3b+2)+3c=3(a+b+c+1).$$

Šī summa dalās ar $3$.


# <lo-sample/> LV.NOL.1993.6.5

Vai var izrakstīt naturālos skaitļus no $1$ līdz $16$ ieskaitot rindā tādā kārtībā, lai katru triju pēc kārtas uzrakstītu skaitļu summa nepārsniegtu $24$?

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

Nē, nevar. Pieņemsim pretējo, ka to var izdarīt. Visu izrakstīto skaitļu summa ir $136$. Sadalīsim pirmos $15$ izrakstītos skaitļus piecās grupās pa trim pēc kārtas ņemtiem. Katrā šādā grupā skaitļu summa nepārsniedz $24$; tātad pirmo $15$ izrakstīto skaitļu summa nepārsniedz $5 \cdot 24 = 120$. Tā kā visu izrakstīto skaitļu summai jābūt $136$, tad pēdējais skaitlis ir ne mazāks par $136 - 120 = 16$; tātad tas ir skaitlis $16$. Aplūkojot pēdējos $15$ skaitļus, līdzīgi pierāda, ka arī pirmais skaitlis ir $16$. Iegūta pretruna.


# <lo-sample/> LV.NOL.1993.7.1

No nenulles cipariem, katru izmantojot tieši $1$ reizi, jāizveido triju trīsciparu skaitļu decimālie pieraksti. Vai var gadīties tā, ka

**(A)** neviens no tiem nedalās ar $3$,

**(B)** tie visi dalās ar $3$,

**(C)** divi no tiem dalās ar $3$, bet trešais -- nē?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, var; piemēram, $125$, $368$, $479$.

**(B)** Jā, var; piemēram, $123$, $456$, $789$.

**(C)** Nē, nevar. Visu trīs skaitļu ciparu summu summa ir $45$. Ja izpildās uzdevuma nosacījumi, tad pirmo divu skaitļu ciparu summas dalās ar $3$, bet trešā skaitļa ciparu summa nedalās ar $3$. Tas nozīmē, ka visu trīs skaitļu ciparu summu summa nedalās ar $3$, bet $45$ ar $3$ dalās.


# <lo-sample/> LV.NOL.1993.7.2

Kāds mazākais daudzums pēc kārtas ņemtu naturālu skaitļu, sākot ar $1$, jāsaskaita, lai iegūtā summa pārsniegtu $19930$?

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

Vispirms pierāda formulu $2 \cdot (1 + 2 + 3 + \cdots + n) = n \cdot (n + 1)$.

No nevienādībām

$$199 \cdot 200 = 39800 < 39860 = 2 \cdot 19930 < 40200 = 200 \cdot 201$$

seko, ka mazākais nepieciešamais naturālo skaitļu daudzums ir $200$.


# <lo-sample/> LV.NOL.1993.7.3

Tabula sastāv no $3 \times 5$ rūtiņām. Vai var katrā rūtiņā ierakstīt "$+1$" vai "$-1$" tā, lai katrs ierakstītais skaitlis būtu vienāds ar visu savu kaimiņu reizinājumu? (Divus skaitļus sauc par kaimiņiem, ja tie ierakstīti rūtiņās ar kopīgu malu.) Visi ierakstītie skaitļi nedrīkst būt vienādi.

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

Jā, to var izdarīt, piemēram, kā parādīts 43.10. zīmējumā.

![](LV.NOL.1993.7.3A.png){ width=100px }

43.10. zīm.


# <lo-sample/> LV.NOL.1993.7.4

Kādu mazāko daudzumu mazo trijstūrīšu jāiekrāso 43.3. zīmējumā attēlotajā lielajā trijstūrī, lai katrs "dubulttrijstūris" (skat. 43.4. zīm.) saturētu vismaz vienu iekrāsotu trijstūrīti?

![](LV.NOL.1993.7.4.png){ width=150px }

43.3. zīm.

43.4. zīm.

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

Tā kā no katra 43.11. zīm. attēlotā "dubulttrijstūrīša" jāiekrāso vismaz viens trijstūrītis, tad jāiekrāso vismaz $15$ trijstūrīši. 43.12. zīmējumā parādīts, ka ar $15$ trijstūrīšu iekrāsošanu pietiek.

![](LV.NOL.1993.7.4A.png){ width=150px }

43.11. zīm.

![](LV.NOL.1993.7.4B.png){ width=150px }

43.12. zīm.


# <lo-sample/> LV.NOL.1993.7.5

Dotas $1993$ pēc ārējā izskata vienādas monētas. No tām $1990$ ir īstas (visas ar vienādu masu), bet $3$ -- viltotas (arī visas ar vienādu masu, kas mazāka par īstās monētas svaru). Kā ar $2$ svēršanām uz sviras svariem bez atsvariem var atrast $498$ īstās monētas?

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

Atliekam vienu monētu malā, bet atlikušās $1992$ monētas sadalām $4$ grupās $A$, $B$, $C$, $D$ pa $498$ monētām katrā. Pirmajā svēršanas reizē uz viena svaru kausa noliekam grupas $A$ un $B$, bet uz otras grupas $C$ un $D$.

1) Ja kausi atrodas līdzsvarā, tad malā atliktā monēta ir viltota, un uz katra svaru kausa atrodas tieši viena viltotā monēta. Salīdzinot grupas $A$ un $B$, noskaidrojam to grupu, kurā visas monētas ir īstas (tā ir smagākā grupa).

2) Ja grupa $A$ un $B$ pārsver grupu $C$ un $D$, tad grupās $A$ un $B$ ir ne vairāk par vienu viltotu monētu. Salīdzinot grupas $A$ un $B$, noskaidrojam to grupu, kurā visas monētas ir īstas (tā ir smagākā grupa).


# <lo-sample/> LV.NOL.1993.8.1

Sakārtot pēc lieluma skaitļus $2^{2^2}$; $\left(2^2\right)^2$; $\left(2^{2^2}\right)^2$.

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

Dotie skaitļi ir vienādi ar $2^4$, $2^4$, $2^8$; tātad trešais ir lielākais, bet pirmais un otrais ir vienādi.


# <lo-sample/> LV.NOL.1993.8.2

Vai vienādmalu trijstūri var sagriezt $12$ vienādos trijstūros?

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

Jā, to var izdarīt, piemēram, tā kā parādīts 43.13. zīmējumā.

![](LV.NOL.1993.8.2A.png){ width=100px }

43.13. zīm.


# <lo-sample/> LV.NOL.1993.8.3

Vai pastāv tādi veseli skaitļi $x$, $y$, $z$ un $t$, starp kuriem neviens nav $0$, ka abas vienādības

$$xz - yt = 1 \quad \text{un} \quad xt + 2yz = 1$$

ir pareizas.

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

Pareizināsim otro vienādojumu ar $z$ un atņemsim pirmo, pareizinātu ar $t$.

$$
z\cdot(x\cdot t+2\cdot y\cdot z)-t\cdot(x\cdot z-y\cdot t)=z-t \quad \Leftrightarrow \quad y\cdot(2\cdot z^2+t^2)=z-t.
$$

Taču dots, ka neviens no skaitļiem nav $0$, un tāpēc

$$
\left|y\cdot(2\cdot z^2+t^2)\right|\ge 2\cdot z^2+t^2>|z-t|.
$$

Tātad šādi veseli skaitļi neeksistē.


# <lo-sample/> LV.NOL.1993.8.4

Vai sešstūrim var būt tieši

**(A)** seši,

**(B)** pieci

šauri leņķi.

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

**(A)** Nē, nevar būt. Ja sešstūrim visi $6$ iekšējie leņķi būtu šauri, tad to summa būtu mazāka par $6\cdot90^{\circ}=540^{\circ}$, bet tai jābūt $180^{\circ}\cdot(6-2)=720^{\circ}$.

**(B)** Jā, tā var būt. Sešstūris, kas parādīts 43.14. zīmējumā, apmierina uzdevuma nosacījumus. Tas iegūts, krustojot divus vienādsānu šaurleņķu trijstūrus.

![](LV.NOL.1993.8.4A.png){ width=100px }

43.13. zīm.


# <lo-sample/> LV.NOL.1993.8.5

Pa apli kaut kādā kārtībā izrakstīti naturālie skaitļi no $1$ līdz $1993$ ieskaitot (katrs vienu reizi). Divus blakus uzrakstītus skaitļus drīkst mainīt vietām, ja tie atšķiras vairāk nekā par $1$.

Pierādiet, ka skaitļus var pārkārtot tā, lai, ejot pa riņķi no kādas vietas, tie atrastos augošā secībā no $1$ līdz $1993$.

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

Skaitļus kārtosim augošā secībā pēc kārtas. Vieninieks jau atrodas kādā noteiktā vietā. Pieņemsim, ka skaitļi $1, 2, \ldots, k$ jau sakārtoti pēc kārtas. Skaitlis $k+1$ arī atrodas noteiktā vietā. Tātad skaitļi pa riņķi izvietoti šādi: $1, 2, \ldots, k, \ldots, k+1, \ldots$. No skaitļa $k$ līdz skaitlim $k+1$ neatrodas neviens skaitlis, ar kuru nevarētu mainīties vietām skaitlis $k$. Tāpēc mēs viņu varam pārvietot blakus skaitlim $k+1$ un iegūt situāciju: $1, 2, \ldots, k-1, \ldots, k, k+1$. Pēc tam pārvietojam skaitli $k-1$ blakus skaitlim $k$, utt.

Turpinot šo procesu, iegūstam prasīto sakārtojumu.


# <lo-sample/> LV.NOL.1993.9.1

Vienādojumam $x^2+px+q=0$ sakņu nav, bet vienādojumam $x^2+2px+2q=0$ ir viena sakne.

Cik sakņu var būt vienādojumam $x^2+3px+3q=0$?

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

No dotā seko, ka $\frac{p^2}{4}-q<0$ un $p^2-2q=0$. No pirmās nevienādības seko, ka $q>0$. Iegūstam

$$
\left(\frac{3p}{2}\right)^2-3q=\frac{9}{4}(p^2-2q)+\frac{3}{2}q>0.
$$

Tātad kvadrāttrinoma $x^2+3px+3q$ diskriminants ir pozitīvs, un aplūkojamam vienādojumam ir divas saknes.


# <lo-sample/> LV.NOL.1993.9.2

Klases vakarā piedalījās $8$ zēni un $8$ meitenes. Katrs zēns saskaitīja, ar cik meitenēm viņš dejoja šajā vakarā, un katra meitene saskaitīja, ar cik zēniem viņa dejoja šajā vakarā. Vai iegūtie skaitļi var būt

$$3, 3, 3, 3, 3, 3, 3, 5, 6, 6, 6, 6, 6, 6?$$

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

Nē, nevar būt. Iegūto skaitļu summām jābūt vienādām zēniem un meitenēm. Bet dotos skaitļus nevar sadalīt divās grupās ar vienādām summām, jo visi skaitļi, izņemot vienu, dalās ar $3$; tātad vienas grupas skaitļu summa dalīsies ar $3$, bet otras -- nē, un summas nebūs vienādas.


# <lo-sample/> LV.NOL.1993.9.3

Atrisināt naturālos skaitļos vienādojumu

$$x^2+x=y^2.$$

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

Ievērosim, ka $x^2<x^2+x<(x+1)^2$. Tātad $x^2+x$ nevar būt naturāla skaitļa $y$ kvadrāts, jo atrodas starp diviem sekojošiem naturālu skaitļu kvadrātiem.


# <lo-sample/> LV.NOL.1993.9.4

Pierādīt, ka izliekta četrstūri $ABCD$ diagonāles $AC$ un $BD$ ir savstarpēji perpendikulāras tad un tikai tad, kad

$$AB^2+CD^2=AD^2+BC^2.$$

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

Pieņemsim, ka diagonāles ir perpendikulāras (skat. 43.1. zīm.).

![](LV.NOL.1993.9.4A.png){ width=300px }

43.1. zīm.

Tad pēc Pitagora teorēmas

$$
AB^2+CD^2=\left(AO^2+OB^2\right)+\left(CO^2+OD^2\right)
$$

$$
=\left(AO^2+OD^2\right)+\left(BO^2+OC^2\right)=AD^2+BC^2.
$$

Apgrieztais apgalvojums. Pieņemsim pretējo, ka $AB^2+CD^2=AD^2+BC^2$, bet diagonāles nav savstarpēji perpendikulāras (skat. 43.2. zīm.).

![](LV.NOL.1993.9.4B.png){ width=300px }

43.2. zīm.

Novilksim perpendikulus $BM$ un $DN$ pret diagonāli $AC$. Tā kā $AC$ un $BD$ nav perpendikulāri, tad $MN>0$. Tad

$$
AB^2+CD^2=AM^2+MB^2+CN^2+ND^2,\quad \text{bet}
$$

$$
AD^2+BC^2=AN^2+ND^2+BM^2+MC^2.
$$

No šejienes seko, ka

$$
AM^2+CN^2=AN^2+CM^2.
$$

Bet tā nevar būt, jo $AM<AN$ un $CN<CM$ (vai otrādi). Iegūta pretruna.


# <lo-sample/> LV.NOL.1993.9.5

Parlamentā ir $65$ deputāti. Parlamentā nodibinātas vairākas komisijas. Nevienā komisijā nedarbojas visi deputāti. Katriem diviem deputātiem var atrast tieši vienu komisiju, kurā viņi abi darbojas.

Pierādīt, ka ir vismaz viens tāds deputāts, kurš darbojas ne mazāk kā $9$ komisijās.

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

Ja nevienā komisijā nav vairāk par $8$ deputātiem, tad jebkuram deputātam $A$, lai varētu būt kopā ar $64$ citiem, jāpiedalās vismaz $\frac{64}{7}>9$ komisiju darbā.

Ja ir kāda komisija $K$ ar vismaz $9$ deputātiem, tad aplūkosim deputātu $Z$, kas tajā neietilpst. Ar katru no $9$ komisijas $K$ deputātiem viņš sastopas kādā no komisijām; tātad viņš darbojas ne mazāk kā $9$ komisijās.


# <lo-sample/> LV.NOL.1993.10.1

Trijstūrī $\triangle ABC$ leņķis $\angle A$ ir lielāks par leņķi $\angle B$. Pierādīt, ka

$$BC>\frac{AB}{2}.$$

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

No trijstūra nevienādības seko, ka $BC+CA>AB$. Tā kā $BC>CA$ (jo pret lielāku leņķi atrodas lielāka mala), tad $2BC>AB$, kas arī bija jāpierāda.


# <lo-sample/> LV.NOL.1993.10.2

Kādām $a$ vērtībām vienādojumam

$$x^2=|x-a|$$

ir tieši trīs dažādas saknes?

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

Tā kā $x^2\geq 0$, tad dotais vienādojums ekvivalents apgalvojumam

$$
x^2=x-a \quad \text{vai} \quad x^2=a-x.
$$

Tātad uzrādītajiem vienādojumiem kopā jābūt trim saknēm. Tas iespējams trīs gadījumos:

1) Pirmajam vienādojumam ir divas saknes, otrajam -- viena, atšķirīga no pirmā vienādojuma saknēm. Tātad otrā vienādojuma $x^2+x-a=0$ diskriminants

$$
D=1-4a=0 \quad \Rightarrow \quad a=\frac{1}{4}.
$$

2) Otrajam vienādojumam ir divas saknes, pirmajam -- viena, atšķirīga no otrā vienādojuma saknēm. Līdzīgi iegūstam, ka $a=-\frac{1}{4}$.

3) Abiem vienādojumiem ir divas saknes, bet viena ir kopīga. Apzīmēsim kopīgo sakni ar $c$. Iegūstam divas vienādības

$$
\begin{cases}
c^2=c-a,\\
c^2=a-c
\end{cases}
\quad \Rightarrow \quad c-a=a-c \quad \Rightarrow \quad c=a.
$$

Ievietojot pirmajā vienādībā $c=a$, iegūstam $a^2=a-a=0 \Rightarrow a=0$.

Pārbaude parāda, ka visas trīs iegūtās $a$ vērtības der.


# <lo-sample/> LV.NOL.1993.10.3

Mūsu rīcībā ir $37$ dārgakmeņi, tieši viens no tiem ir radioaktīvs, bet mēs nezinām, kurš. Katru neradioaktīvu dārgakmeni var pārdot par vienu dālderi. Ar vienu pārbaudi par jebkuru dārgakmeņu kaudzīti var uzzināt, vai tajā ir vai nav radioaktīvs dārgakmens, bet, ja tāds ir, tad visi pārbaudītās kaudzītes dārgakmeņi kļūst radioaktīvi; bez tam viena pārbaude arī izmaksā $1$ dālderi. Piedāvāt pārdošanai radioaktīvus dārgakmeņus nedrīkst.

Izstrādājiet metodi, kas ļauj mums nopelnīt vismaz $28$ dālderus.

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

Sadalām dārgakmeņus $8$ kaudzītēs: $37=8+7+6+5+4+3+2+2$. Pārbaudām kaudzītes pēc kārtas, kamēr atrodam radioaktīvo elementu. Ja tas atrodas $i$-tajā kaudzītē, tad esam iztērējuši $i$ dālderus un nevaram pārdot $9-i$. Tātad, pārdodot visus pārējos dārgakmeņus, peļņa būs $(37-(9-i)-i)=28$ dālderi.

Ja $7$ kaudzītes pārbaudītas un radioaktīvu dārgakmeņu nav, tad peļņa būs $35-7=28$ dālderi.


# <lo-sample/> LV.NOL.1993.10.4

Vienādsānu šaurleņķa $\triangle ABC$ zināms, ka $AB=BC$; $D$ ir $AB$ viduspunkts, $O$ ir ap $\triangle ABC$ apvilktās riņķa līnijas centrs; $M$ ir $\triangle DBC$ mediānu krustpunkts.

Pierādīt, ka $MO$ ir perpendikulārs $CD$.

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

Apzīmējam $\angle ABS=\alpha$; tad arī $\angle MDO=\alpha$ kā leņķi ar savstarpēji perpendikulārām malām (skat. 43.3. zīm.).

![](LV.NOL.1993.10.4A.png){ width=200px }

43.3. zīm.

$T$ ir trijstūra $ABC$ mediānu krustpunkts. Tāpēc $\frac{DM}{BT}=\frac{\frac{2}{3}DF}{\frac{2}{3}BS}=\frac{DK}{BS}=\frac{AS}{BS}=\operatorname{tg}\alpha$. Tā kā arī $\frac{OD}{OB}=\operatorname{tg}\alpha$, tad trijstūri $MDO$ un $TDB$ ir līdzīgi; tātad $\angle DMO=\angle DTO$. No šejienes seko, ka $\angle TNO=\angle OVM=90^{\circ}$.


# <lo-sample/> LV.NOL.1993.10.5

No naturāliem skaitļiem, kas nepārsniedz $1993$, izvēlieties $1328$ skaitļus tā, lai starp jebkuriem trim izvēlētajiem būtu vismaz divi, kuru lielākais kopīgais dalītājs pārsniedz vieninieku.

Pietiek uzrādīt vienu šādu $1328$ skaitļu komplektu.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izvēlēsimies skaitļus, kas dalās ar $2$ vai $3$. Šādu skaitļu ir

$$\left[\frac{1993}{2}\right]+\left[\frac{1993}{3}\right]-\left[\frac{1993}{6}\right]=1328.$$

Starp jebkuriem trim no tiem būs vai nu divi, kas dalās ar $2$, vai divi, kas dalās ar $3$.


# <lo-sample/> LV.NOL.1993.11.1

Cik atrisinājumu var būt vienādojumu sistēmai
$$
\begin{cases}
x^2+y^2=1\\
ax+by=1
\end{cases}
$$
atkarībā no parametru $a$ un $b$ vērtībām?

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

Sistēmai var būt $0$, $1$ vai $2$ atrisinājumi. Pirmā vienādojuma atrisinājumu kopa plaknē ir riņķa līnija. Otrā vienādojuma atrisinājumu kopa ir taisne. Taisnei un riņķa līnijai var būt $0$, $1$ vai $2$ kopīgi punkti.

Precīzāk: ja $a^2+b^2>1$, sistēmai ir $2$ atrisinājumi; ja $a^2+b^2=1$, sistēmai ir $1$ atrisinājums; ja $a^2+b^2<1$, sistēmai nav atrisinājumu.


# <lo-sample/> LV.NOL.1993.11.2

Regulārs trijstūris atrodas vienā pusē no plaknes $\pi$; tā malas veido ar plakni leņķus $\alpha$, $\beta$ un $\gamma$; pie tam $\alpha>\beta$ un $\alpha>\gamma$.

Pierādīt, ka
$$
\sin\alpha=\sin\beta+\sin\gamma.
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

Novelkam caur plaknei $\pi$ tuvāko virsotni plakni $\pi_1$, kas paralēla $\pi$. Leņķi ar plakni $\pi_1$ ir tādi paši kā ar plakni $\pi$.

Tālākās virsotnes "augstums" virs $\pi_1$ ir $a\sin\alpha$ (skat. 43.4. zīm.)

![](LV.NOL.1993.11.2A.png){ width=150px }

43.4. zīm.

Tas sastāv no diviem nogriežņiem, kuru garumi ir $a\cdot\sin\beta$ un $a\cdot\sin\gamma$. Tātad

$$
\sin\alpha=\sin\beta+\sin\gamma.
$$


# <lo-sample/> LV.NOL.1993.11.3

Naturāla skaitļa $n$ visi pozitīvie dalītāji ir $d_1,d_2,\ldots,d_k$. Pierādiet, ka
$$
\frac{d_1}{\sqrt{n}}+\frac{d_2}{\sqrt{n}}+\cdots+\frac{d_k}{\sqrt{n}}=\frac{\sqrt{n}}{d_1}+\frac{\sqrt{n}}{d_2}+\cdots+\frac{\sqrt{n}}{d_k}.
$$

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

Izdalot skaitli $n$ ar tā dalītāju, iegūstam skaitļa $n$ dalītāju; vēl vairāk, izdalot $n$ pēc kārtas ar visiem tā dalītājiem, mēs iegūstam visus $n$ dalītājus. Pareizinot doto vienādību ar $\sqrt{n}$, iegūstam

$$
d_1+d_2+\cdots+d_k=\frac{n}{d_1}+\frac{n}{d_2}+\cdots+\frac{n}{d_k}.
$$

Šī vienādība, protams, ir pareiza, jo abās tās pusēs uzrakstīta visu skaitļa $n$ dalītāju summa.


# <lo-sample/> LV.NOL.1993.11.4

Zināms, ka $a^2-2a\le b^2-1\le a^2+2a$.

Pierādīt, ka $b^2-2b\le a^2-1\le b^2+2b$,

ja $a$ un $b$ -- pozitīvi skaitļi, kas lielāki par $1$.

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

Pieskaitot dotajām nevienādībām vieninieku, iegūsim nevienādības

$$
(a-1)^2\le b^2\le (a+1)^2 \quad \Leftrightarrow \quad |a-1|\le b\le |a+1| \quad \Rightarrow \quad |b-1|\le a\le |b+1| \quad \Rightarrow
$$

$$
(b-1)^2\le a^2\le (b+1)^2 \quad \Leftrightarrow \quad b^2-2b\le a^2-1\le b^2+2b.
$$


# <lo-sample/> LV.NOL.1993.11.5

Izliektam sešstūrim visas malas ir vienādi garas. Riņķa līnija krusto katru malu iekšējos punktos. Tādējādi sešstūra malas sadalās $18$ nogriežņos. Nokrāsojam tos, sākot no vienas virsotnes, pēc kārtas trīs krāsās: balts, zaļš, sarkans, balts, zaļš, sarkans, $\ldots$, balts, zaļš, sarkans. Pierādīt, ka visu balto nogriežņu garumu summa vienāda ar visu sarkano nogriežņu summu.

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

Aplūkosim 43.5. zīmējumu.

![](LV.NOL.1993.11.5A.png){ width=150px }

43.5. zīm.

Apzīmēsim sešstūra malas garumu ar $a$, bet nogriežņu garumus pēc kārtas ar $b_1,z_1,s_1,\ldots,b_6,z_6,s_6$. Katrai sešstūra virsotnei uzrakstīsim formulu par sekantes un tās ārējās daļas reizinājumu:

$$
b_1(a-s_1)=s_6(a-b_6)
$$

$$
b_2(a-s_2)=s_1(a-b_1)
$$

$$
\ldots
$$

$$
b_6(a-s_6)=s_5(a-b_5).
$$

Saskaitot šīs vienādības, savelkot līdzīgos locekļus un saīsinot ar $a$ iegūstam

$$
b_1+\cdots+b_6=s_1+\cdots+s_6.
$$


# <lo-sample/> LV.NOL.1993.12.1

Cik atrisinājumu, kas apmierina nosacījumu $0 \le x < \pi$ ir vienādojumam

$$\cos 91x=\cos 39x.$$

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

Vienādojumu var pārveidot formā $\sin 65x\cdot\sin 26x=0$; no kurienes $x=\frac{\pi n}{65}$, $x=\frac{\pi n}{26}$. Pirmā sērija dod $65$ atrisinājumus, otrā -- $26$ atrisinājumus; starp tiem ir $13$ sakrītoši. Tātad meklējamais atrisinājumu skaits ir $65+26-13=78$.


# <lo-sample/> LV.NOL.1993.12.2

Divi vienādi regulāri trijstūri novietoti tā, ka to kopējā daļa ir sešstūris. Viena trijstūra malas ir baltas, otra -- sarkanas. Pierādīt, ka sešstūra balto malu garumu kvadrātu summa ir vienāda ar sešstūra sarkano malu garumu kvadrātu summu.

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

Visi trijstūri, kas atrodas ārpus iekšējā sešstūra ir līdzīgi (tas seko no atbilstošo leņķu vienādības). Skat. 43.6. zīm.

![](LV.NOL.1993.12.2A.png){ width=200px }

43.6. zīm.

Trīs trijstūru, kuru divas malas ir sarkanās (zīmējumā tumšākās), laukumu summa ir vienāda ar pārējo trijstūru laukumu summu. Atliek atzīmēt, ka līdzīgu trijstūru laukumi proporcionāli atbilstošo malu kvadrātiem; tātad

$$(A_1A_2)^2+(A_3A_4)^2+(A_5A_6)^2=(A_2A_3)^2+(A_4A_5)^2+(A_6A_1)^2.$$


# <lo-sample/> LV.NOL.1993.12.3

Dots, ka $0 \le x,\ y,\ z \le 1$. Atrast izteiksmes

$$S=x^3+y^3+z^3-x^2y-y^2z-z^2x$$

lielāko iespējamo vērtību.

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

Ja $0 \le x \le y \le z \le 1$, tad

$$1-S=(1-z^3)+x^2(y-x)+y^2(z-y)+z^2x \ge 0.$$

Ja $0 \le y \le x \le z \le 1$, tad

$$1-S=(1-z^3)+x(z^2-x^2)+y(x^2-y^2)+y^2z \ge 0.$$

Citi gadījumi reducējas uz vienu no apskatītajiem. Tātad $S \le 1$. Ja, piemēram, $x=1$ un $y=z=0$, tad $S=1$. Tātad meklējamais maksimums ir $1$.


# <lo-sample/> LV.NOL.1993.12.4

No vienas taisnstūra paralēlskaldņa virsotnes novilktas triju skaldņu diagonāles. Pierādiet, ka to triju leņķu lielumu summa, kurus veido šīs diagonāles, ir $180^{\circ}$.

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

Aplūkosim 43.7. zīm.

![](LV.NOL.1993.12.4A.png){ width=250px }

43.7. zīm.

No taisnstūru $ABB_1A_1$ un $DCC_1D_1$ vienādības seko, ka to diagonāles $AB_1$ un $CD_1$ ir vienādas. Līdzīgi pamato vienādību $AD_1=CB_1$.

Tātad trijstūri $AD_1B_1$ un $CB_1D_1$ ir vienādi (viena mala kopīga, pārējās atbilstoši vienādas). No šejienes seko, ka $\angle D_1AB_1=\angle D_1CB_1$. Līdzīgi pierāda, ka $\angle D_1AC=\angle D_1B_1C$ un $\angle CAB_1=\angle CD_1B_1$.

Tātad leņķu lielumu summa, kurus veido diagonāles, kas iziet no virsotnes $A$, ir vienāda ar trijstūra $CB_1D_1$ iekšējo leņķu summu, t.i. ar $180^{\circ}$.


# <lo-sample/> LV.NOL.1993.12.5

Pavisam ir $7n-2$ vairāku krāsu zīmuļi, $n$ -- naturāls skaitlis. Pierādīt, ka katram no $n$ bērniem var uzdāvināt pa 3 zīmuļiem tā, lai vai nu visi $3n$ uzdāvinātie zīmuļi būtu vienas un tās pašas krāsas, vai arī katrs bērns saņemtu triju dažādu krāsu zīmuļus.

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

Ja ir $3n$ vienas krāsas zīmuļi, tad visiem bērniem var uzdāvināt pa trim vienas krāsas zīmuļiem. Pretējā gadījumā katras krāsas zīmuļu ir ne vairāk kā $3n-1$; tātad divu krāsu zīmuļu ir ne vairāk kā $6n-2$. Tas nozīmē, ka ārpus jebkurām divām krāsām ir ne mazāk kā $(7n-2)-(6n-2)=n$ zīmuļu; tātad katram bērnam var iedot triju dažādu krāsu zīmuļus.
