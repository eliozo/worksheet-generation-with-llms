# <lo-sample/> LV.AMO.1980.4.1

Ir uzrakstīts sešciparu skaitlis, kura pēdējie trīs cipari ir $261$. Zināms, ka tas dalās ar $29$;

**(A)** kāds ir dalījuma pēdējais cipars?

**(B)** atrodiet kaut vienu tādu sešciparu skaitli, kas apmierina uzdevuma nosacījumus.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Reizinot $29$ ar visiem cipariem pēc kārtas, redzam, ka tikai $29$ reizinājumā ar $9$ pēdējais cipars ir $1$. Tātad dalījuma pēdējais cipars ir $1$. Tā kā $29 \cdot 9=261$, tad skaitlis $261261$ dalās ar $29$. Dalījums ir $9009$.


# <lo-sample/> LV.AMO.1980.4.2

Taisnstūra paralēlskaldnis ar izmēriem $5\ \mathrm{cm} \cdot 6\ \mathrm{cm} \cdot 8\ \mathrm{cm}$ salikts no baltiem kubiņiem, kuru izmēri ir $1\ \mathrm{cm} \cdot 1\ \mathrm{cm} \cdot 1\ \mathrm{cm}$. Paralēlskaldņa ārpuse nokrāsota melnā krāsā. Cik ir tādu kubiņu, kuriem kaut viena skaldne nokrāsota melna?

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

Paralēlskaldnis sastāv no $5 \cdot 6 \cdot 8=240$ kubiņiem. Noņemot visus nokrāsotos kubiņus (katras skaldnes virsējo kārtu), iegūsim paralēlskaldni, kas sastāv no $3 \cdot 4 \cdot 6=72$ kubiņiem. Tātad nokrāsoto kubiņu ir $240-72=168$.


# <lo-sample/> LV.AMO.1980.4.3

Starp ceļotāju kluba biedriem ir $50$ tādi, kas zina angļu valodu, $50$ tādi, kas zina vācu valodu, un $50$ tādi, kas zina spāņu valodu. No šiem cilvēkiem ir $18$ tādi, kas zina tikai vācu valodu, un $14$ tādi, kas zina tikai spāņu valodu, $12$ biedri zina vācu un spāņu valodas, bet nezina angļu valodu; $2$ biedri zina visas valodas. Cik klubā ir biedru, kas zina tikai angļu valodu?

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

Apzīmēsim $X$ kluba biedru skaitu, kas zina valodu $X$, bet ar $\overline{X}$ - biedru skaitu, kas nezina valodu $X$. Piemēram, $A\overline{V}\overline{S}$ norāda biedru skaitu, kas zina tikai angļu valodu.

Dots, ka $A=V=S=50$, $\overline{A}V\overline{S}=18$, $\overline{A}\overline{V}S=14$, $\overline{A}VS=12$, $AVS=2$. No vienādības

$$50=S=AVS+\overline{A}VS+\overline{A}\overline{V}S+A\overline{V}S=2+12+14+A\overline{V}S$$

iegūstam, ka $A\overline{V}S=22$. Līdzīgi, aplūkojot visus vācu valodas pratējus, atrodam, ka $AV\overline{S}=18$. Tagad aplūkosim visus angļu valodas pratējus:

$$50=A=AVS+AV\overline{S}+A\overline{V}S+A\overline{V}\overline{S}=2+18+22+A\overline{V}\overline{S}.$$

Redzam, biedru skaits, kas zina tikai angļu valodu $A\overline{V}\overline{S}$ ir $50-2-18-22=8$.


# <lo-sample/> LV.AMO.1980.4.4

Trīsciparu skaitlī pārlika ciparus citā kārtībā un iegūto skaitli saskaitīja ar sākotnējo. Vai varēja gadīties, ka rezultātā iznāca $999$? Vai izdarot tādu pašu operāciju ar četrciparu skaitli, varēja gadīties, ka rezultāts iznāca $9999$?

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

Summā skaitli $999$ iegūt nevar. Ja doto skaitli apzīmēsim ar $\overline{abc}$, bet skaitli ar pārkārtotajiem cipariem ar $\overline{xyz}$, tad izpildās vienādības $c+z=b+y=a+x=9$. Saskaitot šīs vienādības, iegūsim $27=a+b+c+x+y+z=2(a+b+c)$, jo $x,\ y,\ z$ ir tie paši cipari $a,\ b,\ c$, tikai ņemti citā secībā. Bet tā ir pretruna, jo $27$ ir nepāra skaitlis.

Skaitli $9999$ var iegūt, piemēram šādi: $3456+6543=9999$.


# <lo-sample/> LV.AMO.1980.4.5

Lielu lauku ceļu šķērso taisns ceļš. Laukā ieraktas četras vertikālas asis, katrā pusē ceļam divas, un uz katras ass uzmontēts prožektors, kas apgaismo taisnu leņķi (skat. 6. zīm.). Pierādīt, ka neatkarīgi no tā, kurās vietās ieraktas asis, prožektorus var pagriezt tā, lai viss lauks būtu apgaismots. Pieņemsim, ka nekādas ēnas nerodas.

![](LV.AMO.1980.4.5.png){ width=300px }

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

Divus prožektorus $A$ un $B$, kas atrodas ceļa vienā pusē, pagriezīsim tā, kā parādīts 7.1. zīmējumā. Tad visa lauka daļa, kas atrodas ceļa pretējā pusē būs apgaismota. Ar pārējiem diviem prožektoriem līdzīgi apgaismosim otru lauka pusi.

![](LV.AMO.1980.4.5A.png){ width=250px }


# <lo-sample/> LV.AMO.1980.5.1

Cik ir tādu veselu skaitļu, kuri ir lielāki par $9123135678$ un reizē mazāki par $11564122251$ un katram no kuriem tā pēdējie $7$ cipari ir savā starpā vienādi?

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

Ja naturālu skaitļu kopas $M=\{9123, 9124, \ldots, 11562, 11563\}$ katram skaitlim labajā pusē pieraksta $6$ ciparus, kas vienādi ar šī skaitļa pēdējo ciparu (piemēram, $9123 \to 9123333333$), tad iegūst visus prasītos veselos skaitļus. Tātad šādu skaitļu pavisam ir $11563 - 9122 = 2441$.


# <lo-sample/> LV.AMO.1980.5.2

Kā sagriezt $7.$ zīmējumā attēloto figūru $3$ daļās, no kurām var salikt kvadrātu? Saliekot daļas nedrīkst pārklāties.

![](LV.AMO.1980.5.2.png){ width=80px }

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

To var izdarīt daudzos veidos; piemēram, kā parādīts $7.2.$ zīm.

![](LV.AMO.1980.5.2A.png){ width=250px }


# <lo-sample/> LV.AMO.1980.5.3

Piecas pilsētas katru ar katru savieno ceļš. No viena ceļa uz otru var nogriezties tikai pilsētās. Autoinspekcija grib, lai pa katru ceļu kustība notiktu tikai vienā virzienā. Vai kustības virzienus uz ceļiem var izvēlēties tā, lai no katras pilsētas uz katru varētu aizbraukt, vai nu pa vienu, vai pa diviem ceļiem?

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

Viens no iespējamiem variantiem parādīts $7.3.$ zīmējumā.

![](LV.AMO.1980.5.3A.png){ width=150px }


# <lo-sample/> LV.AMO.1980.5.4

Dotas $2$ sarkanas, $2$ zilas, $2$ baltas un $2$ melnas lodītes. Divi spēlētāji pēc kārtas novieto pa vienai lodītei kuba virsotnēs. Turklāt tas spēlētājs, kas izdara gājienus otrais, grib, lai nekādas divas vienā krāsā nokrāsotas lodītes neatrastos uz vienas šķautnes. Vai viņš to noteikti var panākt (pat ja pirmais spēlētājs cenšas viņam traucēt)?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Otrais spēlētājs to noteikti var panākt. Viņam jārīkojas sekojoši: katrā gājiena jāņem tās krāsas lodīte, kādu pirms viņa paņēma pirmais spēlētājs, un jāievieto kuba virsotnē, kas ir diametrāli pretēja virsotnei, kurā šīs pašas krāsas lodīti ievietoja pirmais spēlētājs. Jāatzīmē, ka to vienmēr varēs izdarīt.


# <lo-sample/> LV.AMO.1980.5.5

Uz galda atrodas $101$ pēc ārējā izskata pilnīgi vienādas monētas. No tām $51$ ir īstas, bet $50$ - viltotas. Visu īsto monētu svars ir vienāds (nav zināms, kāds), bet dažas viltotās monētas ir par $1$ g smagākas nekā īstās, citas - par $1$ g vieglākas nekā īstās; nav zināms, cik viltoto monētu ir smagākas un cik - vieglākas par īstajām. Jāņa rīcībā ir svari ar diviem svaru kausiem un ciparnīcu, kas parāda uz kausiem uzlikto smagumu starpību gramos. Andris norāda Jānim uz vienu monētu un lūdz noskaidrot, vai tā ir īsta vai viltota. Kā Jānis to var izdarīt, veicot tikai vienu svēršanu? (Ja uz kāda svaru kausa kaut kas tiek mainīts, tā jau skaitās cita svēršana.)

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

Andra norādītā monēta ir jāatliek malā, bet atlikušās $100$ jānovieto pa $50$ uz katra no svaru kausiem. Ja svaru starpība ir pāra skaitlis, tad norādītā monēta ir īsta, ja nepāra skaitlis, tad - viltota. Pamatojiet to !


# <lo-sample/> LV.AMO.1980.6.1

Sastādīt vienādojumu, kura sakņu kopa ir $\{0;\ 1;\ 2\}$.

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

Piemēram, $x(x-1)(x-2)=0$.


# <lo-sample/> LV.AMO.1980.6.2

Uzrādīt kopu, kas sastāv no četriem dažādiem veseliem skaitļiem un kurai piemīt īpašība: lai cik un lai kurus šīs kopas skaitļus izvēlētos, izvēlēto skaitļu summa dalīsies ar to skaitu bez atlikuma. Pamatot to, ka atrastajai kopai piemīt prasītā īpašība. Vai var atrast šādu kopu, kas sastāv tikai no nepāra skaitļiem?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ņemsim četrus skaitļus $a=b=c=d=1$. Protams, jebkuru šīs kopas skaitļu summa dalās ar to skaitu, jo šie skaitļi ir vienādi. Tikai uzdevumā bija prasīti dažādi skaitļi. Tā kā skaitļu skaits var būt $1$, $2$, $3$ vai $4$, un $12$ dalās ar visiem šiem skaitļiem, tad, pieskaitot jebkuram no sākotnējiem skaitļiem skaitļa $12$ daudzkārtni, prasītā īpašība saglabāsies. Tāpēc mēs varam izvēlēties, piemēram, šādus skaitļus: $1,\ 13,\ 25,\ 37$.


# <lo-sample/> LV.AMO.1980.6.3

Divi spēlētāji pēc kārtas iekrāso pa vienai rūtiņai kvadrātā, kas sastāv no $8 \times 8$ rūtiņām, pie tam nedrīkst iekrāsot rūtiņu, kurai ir kopīga mala ar kādu jau iekrāsotu. Kas nevar izdarīt gājienu, zaudē. Kurš uzvar - vai tas, kas izdara pirmo gājienu, vai tas, kas izdara otro gājienu, ja abi spēlētāji izvēlas sev visizdevīgākās stratēģijas? Atbildiet uz šo jautājumu arī, ja kvadrāta izmēri ir $9 \times 9$ rūtiņas.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzvar otrais spēlētājs. Katru reizi, kad pirmais spēlētājs iekrāso kādu rūtiņu $A$, otrais iekrāso rūtiņu, kas ir simetriska rūtiņai $A$ attiecībā pret kvadrāta centru.

Ja kvadrāta izmēri ir $9 \times 9$, tad uzvar pirmais spēlētājs, vispirms iekrāsojot centrālo rūtiņu, bet pēc tam spēlējot tāpat (simetriski pret centru) kā pirmajā gadījumā otrais spēlētājs.


# <lo-sample/> LV.AMO.1980.6.4

Izteiksmē $x^2+*x+*$ divi spēlētāji pēc kārtas zvaigznīšu vietā ieraksta pa veselam skaitlim (tātad katrs ieraksta vienu skaitli). Pierādīt, ka otrais var panākt, lai iegūtā izteiksme sadalītos reizinātājos $(x+a)(x+b)$, kur $a$ un $b$ - veseli skaitļi.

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

Iegūtā izteiksme sadalīsies reizinātājos $(x+a)(x+b)$, ja iegūtajam polinomam $x^2+px+q$ būs divas veselas saknes. Rīkosimies tā, lai viena no saknēm būtu $-1$. Tādā gadījumā jāizpildās vienādībai $(-1)^2+p(-1)+q=1-p+q=0$, jeb $p=q+1$. Tātad, ja pirmais spēlētājs ieraksta pirmās zvaigznītes vietā skaitli $n$, tad otrais ieraksta otrās zvaigznītes vietā skaitli $n-1$; ja pirmais spēlētājs ieraksta otrās zvaigznītes vietā skaitli $m$, tad otrais ieraksta pirmās zvaigznītes vietā skaitli $m+1$. Rezultātā abos gadījumos iegūstam polinomu $x^2+(m+1)x+m$, kuru var sadalīt reizinātājos $(x+1)(x+m)$.


# <lo-sample/> LV.AMO.1980.6.5

Kāds ir lielākais iespējamais daļu skaits, kādā plakni var sadalīt $10$ taisnes?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja plaknē jau novilktas $n$ taisnes, tad, velkot jaunu taisni, tā krustojas ar ne vairāk kā $n$ taisnēm, tātad sadala divos apgabalos ne vairāk kā $n+1$ no iepriekšējiem apgabaliem; t.i., palielina apgabalu skaitu ne vairāk kā par $n+1$.

Viena taisne sadala plakni $2$ apgabalos, otrā taisne palielina apgabalu skaitu lielākais par $2$, trešā - par $3$, $\ldots$, desmitā - par $10$. Tātad lielākais iespējamais apgabalu skaits ir $2+2+3+4+\ldots+10=56$. Tāds skaits ir iespējams, ja, vilksim katru nākošo taisni tā, lai tā krustotos ar visām iepriekšējām dažādos punktos.


# <lo-sample/> LV.AMO.1980.7.1

Punkti $A$, $B$, $C$ un $D$ atrodas vienā plaknē. Nogriežņu $AB$, $BC$ un $CD$ vidusperpendikuli krustojas vienā punktā $O$. Pierādīt, ka arī nogriežņa $AD$ vidusperpendikuls iet caur punktu $O$.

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

No teorēmas par nogriežņa vidusperpendikulu seko, ka $OA=OB=OC=OD$; tātad punkts $O$ pieder nogriežņa $AD$ vidusperpendikulam.


# <lo-sample/> LV.AMO.1980.7.2

Punkts $E$ atrodas uz trapeces $ABCD$ pamata $AD$. Dots, ka trijstūru $ABE$, $BEC$ un $CED$ perimetri ir savā starpā vienādi. Pierādīt, ka $E$ ir malas $AD$ viduspunkts.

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

Vilksim taisni caur punktu $E$ paralēli $AB$ līdz tās krustpunktam ar taisni $BC$. Tad $ABKE$ ir paralelograms, un trijstūri $ABE$ un $KEB$ ir vienādi. Tā kā trijstūru $ABE$ un $BCE$ perimetri ir vienādi, tad vienādi ir arī trijstūru $BKE$ un $BCE$ perimetri. No šejienes seko, ka $KC+CE=KE$, ja $K$ pieder nogrieznim $BC$, vai $CK+KE=CE$, ja $C$ pieder nogrieznim $BK$. Abos gadījumos iegūta pretruna ar trijstūra nevienādību trijstūrim $KCE$. Tātad punkts $K$ sakrīt ar punktu $C$, un $EC \parallel AB$. Līdzīgi pierāda, ka $EB \parallel DC$. Redzam, ka $ABCE$ un $EBCD$ ir paralelogrami; tātad $AE=BC=ED$.


# <lo-sample/> LV.AMO.1980.7.3

Izmantojot tikai ciparus $1$, $2$, $3$, $4$ un $5$, uzrakstīt $21$-ciparu skaitli, kura pierakstā divi vienādi cipari nekur nestāv blakus un visi blakus stāvošo ciparu pāri ir dažādi.

Vai var uzrakstīt garāku skaitli ar šādām īpašībām, izmantojot tikai ciparus no $1$ līdz $5$?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No $5$ cipariem var izveidot $20$ dažādus pārus, kuros abi cipari ir dažādi. Ja uzrakstītais skaitlis saturētu vairāk par $21$ ciparu, tad tas saturētu vairāk par $20$ blakusstāvošu ciparu pāriem, un starp tiem būtu vienādi.

$21$-ciparu skaitlis, kas apmierina uzdevuma nosacījumus ir, piemēram, šāds:

$121314152324253435451$.


# <lo-sample/> LV.AMO.1980.7.4

Atrast tādus naturālus skaitļus $a$ un $b$, ka

$$90<a+b<100\text{ un }0,9<\frac{a}{b}<0,91.$$

Jāatrod visas atbildes un jāpierāda, ka citu bez atrastajām nav.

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

No otrās nevienādības seko, ka $0,9b<a<0,91b$. Tātad

$$a+b>0,9b+b>90,\quad 1,9b>90,\quad b>\frac{90}{1,9}>47;$$

$$a+b<0,91b+b<100,\quad 1,91b<100,\quad b<\frac{100}{1,91}<53.$$

Tātad $b$ var pieņemt vērtības $48$, $49$, $50$, $51$, $52$. Ievietojot, šīs $b$ vērtības nevienādībā $0,9b<a<0,91b$, iegūstam divus atrisinājumus veselos skaitļos: $a=46,\ b=51$ un $a=47,\ b=52$. Pārbaude parāda, ka šie skaitļu pāri apmierina visas dotās nevienādības.


# <lo-sample/> LV.AMO.1980.7.5

Dots, ka skaitļu kopā $S$ starp citiem tās elementiem ietilpst visi veselie skaitļi un skaitlis $\sqrt{2}+\sqrt{3}$. Bez tam dots, ka, ja kopai $S$ pieder kaut kādi skaitļi $x$ un $y$, tad tai pieder arī skaitļi $xy$ un $x+y$.

Pierādīt, ka skaitlis $\frac{1}{\sqrt{2}+\sqrt{3}}$ pieder kopai $S$.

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

Tā kā kopai $S$ pieder skaitļi $10$, $-1$ un $\sqrt{2}+\sqrt{3}$, tad tai pieder arī skaitlis

$$10+(-1)\cdot(\sqrt{2}+\sqrt{3})\cdot(\sqrt{2}+\sqrt{3})=5-2\sqrt{6}=(\sqrt{3}-\sqrt{2})^2,$$

un arī skaitlis

$$(\sqrt{3}-\sqrt{2})^2(\sqrt{3}+\sqrt{2})=\sqrt{3}-\sqrt{2}=\frac{1}{\sqrt{2}+\sqrt{3}}.$$


# <lo-sample/> LV.AMO.1980.8.1

Cik ir veselu pozitīvu trīsciparu skaitļu, kas sastādīti no cipariem $1$, $2$ un $3$ un kuriem nekādi divi blakus stāvošie cipari neatšķiras vairāk kā par $1$? Cik ir tādu sešciparu skaitļu?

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

Apzīmēsim ar $a_n$ ($b_n$, $c_n$) to $n$-ciparu skaitļu skaitu, kuriem izpildās uzdevuma nosacījumi un kas sākas ar ciparu $1$ ($2$, $3$). Šādu skaitļu kopas apzīmēsim attiecīgi ar $A_n$, $B_n$, $C_n$. Katru kopas $A_{n+1}$ elementu iegūst no kopas $A_n$ vai $B_n$, pierakstot tam priekšā ciparu $1$. Tāpēc $a_{n+1}=a_n+b_n$. Līdzīgi pierāda sakarības $b_{n+1}=a_n+b_n+c_n$ un $c_{n+1}=b_n+c_n$. Izmantojot šīs sakarības un to, ka $a_1=b_1=c_1=1$, pakāpeniski aizpildām tabulu:

| $n$ | $a_n$ | $b_n$ | $c_n$ |
|---|---:|---:|---:|
| $1$ | $1$ | $1$ | $1$ |
| $2$ | $2$ | $3$ | $2$ |
| $3$ | $5$ | $7$ | $5$ |
| $4$ | $12$ | $17$ | $12$ |
| $5$ | $29$ | $41$ | $29$ |
| $6$ | $70$ | $99$ | $70$ |

Tātad trīsciparu skaitļu skaits, kas apmierina uzdevuma nosacījumus, ir $5+7+5=17$, bet sešciparu skaitļu skaits ir $70+99+70=239$.


# <lo-sample/> LV.AMO.1980.8.2

$ABCDEF$ ir regulārs sešstūris, $M$ - malas $BC$ viduspunkts, $N$ - malas $CD$ viduspunkts, $O$ - nogriežņa $AN$ un $FM$ krustpunkts. Pierādīt, ka trijstūra $AOF$ un četrstūra $MCNO$ laukumi ir vienādi.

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

Viegli redzēt, ka četrstūri $ABMF$ un $BCNA$ ir vienādi. Atņemot no to laukumiem to kopīgās daļas $ABMO$ laukumu, iegūstam prasīto vienādību.


# <lo-sample/> LV.AMO.1980.8.3

Plaknē dotas divas riņķa līnijas. Leņķis, kas izgatavots no caurspīdīga materiāla, slīd tā, ka tā malas katra pieskaras savai riņķa līnijai (8. zīm.). Pierādīt, ka eksistē tāds leņķa punkts, kas šajā kustībā apraksta riņķa līnijas loku.

![](LV.AMO.1980.8.3.png){ width=300px }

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

Caur katru riņķa līnijas centru $O_1$ un $O_2$ novelkam taisni, paralēlu tai leņķa malai, kura pieskaras šim riņķim. Šo taišņu krustpunkts $M$ ir meklētais. Tiešām, leņķa $O_1MO_2$ malas ir paralēlas dotā fiksētā leņķa malām, tātad $\angle O_1MO_2=\alpha$ ($\alpha$ - dotā leņķa lielums). Atliek atcerēties, ka punkti, no kuriem dotais nogrieznis $O_1O_2$ redzams konstantā leņķī, ir divu loku apvienojums.


# <lo-sample/> LV.AMO.1980.8.4

Dots, ka $f(x)=ax^2+bx+c$. Dots arī, ka vienādojumam $f(x)=x$ nav atrisinājuma. Pierādīt, ka arī vienādojumam $f(f(x))=x$ nav atrisinājuma.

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

Ja vienādojumam $f(x)=x$ nav atrisinājumu, tad vai nu visiem $x$ izpildās nevienādība $f(x)>0$, vai $f(x)<0$ (izmantojam to, ka funkcija $f(x)-x$ ir nepārtraukta). Aplūkosim pirmo gadījumu. Tad $f(f(x))>f(x)>x$ visiem $x$, un vienādojumam $f(x)=x$ atrisinājumu nav. Līdzīgi aplūko otro gadījumu.


# <lo-sample/> LV.AMO.1980.8.5

Veselam pozitīvam skaitlim $n$ ir $22$ cipari. Tā pirmie $10$ cipari ir vieninieki, nākošie $11$ cipari ir divnieki. Bez tam zināms, ka $n$ ir kāda vesela skaitļa kvadrāts. Aprēķināt $n$ pēdējo ciparu un noskaidrot, kāda skaitļa kvadrāts tas ir.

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

Var pārbaudīt, ka $\underbrace{11\ldots 1}_{10}\underbrace{22\ldots 2}_{11}5=\left(\underbrace{33\ldots 3}_{10}5\right)^2$.


# <lo-sample/> LV.AMO.1980.9.1

Kā izteikt skaitli $99$ kā

**(A)** divu;

**(B)** triju veselu pozitīvu saskaitāmo summu tā, lai to reizinājums būtu vislielākais iespējamais? Atbildi pamatot.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**Lemma.** Ja divu skaitļu summa ir konstanta, tad to reizinājums ir jo lielāks, jo to starpības modulis ir mazāks.

Apgalvojums seko no vienādības $xy=\frac{(x+y)^2-(x-y)^2}{4}$.

Tātad **(A)** gadījumā jāizvēlas skaitļi $44$ un $45$; to starpības modulis ir mazākais iespējamais; **(B)** gadījumā jāizvēlas skaitļi $33$, $33$ un $33$, jo, izvēloties jebkurus citus trīs skaitļus, atrastos divi, kuru starpība ir lielāka par $1$. Tad, palielinot par $1$ mazāko no tiem un pamazinot par $1$ lielāko, skaitļu reizinājums palielinātos.


# <lo-sample/> LV.AMO.1980.9.2

Izvēloties uz kuba šķautnes virzienu, iegūstam vektoru.

**(A)** Vai var izvēlēties virzienu uz visām $12$ kuba šķautnēm tā, lai visu $12$ iegūto vektoru summa būtu nulles vektors?

**(B)** Vai virzienus var izvēlēties tā, lai visu vektoru summa būtu nulles vektors, bet nevienā skaldnē esošo $4$ vektoru summa nebūtu nulles vektors? (Katra vektora garums vienāds ar kuba šķautnes garumu.)

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, var. $7.4.$ zīmējumā attēlota atbilde uz abiem jautājumiem.

![](LV.AMO.1980.9.2A.png){ width=150px }


# <lo-sample/> LV.AMO.1980.9.3

Skaitļu virknē $(a_n)$ pirmais loceklis $a_1>0$, bet visiem naturāliem $n$ pastāv vienādība $a_{n+1}=\sqrt{a_n+1}$.

**(A)** Aprēķināt $\lim_{n\to\infty} a_n$, ja atļauts izmantot faktu, ka šī robeža eksistē.

**(B)** Pierādīt, ka $\lim_{n\to\infty} a_n$ eksistē.

**(C)** Pierādīt, ka virknē ir vismaz viens iracionāls loceklis.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja eksistē $\lim_{n\to\infty} a_n=c$, tad

$$c=\lim_{n\to\infty} a_{n+1}=\lim_{n\to\infty}\sqrt{a_n+1}=\sqrt{c+1},\quad c^2-c-1=0,\quad c=\frac{1\pm\sqrt{5}}{2}.$$

**(B)** Robežas eksistence seko no tā, ka virkne ir monotona un ierobežota.


# <lo-sample/> LV.AMO.1980.9.4

Dots, ka $0<a<b<c<d$. Pierādīt, ka $\frac{a}{b}+\frac{b}{c}+\frac{c}{d}+\frac{d}{a}>\frac{b}{a}+\frac{c}{b}+\frac{d}{c}+\frac{a}{d}$.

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


# <lo-sample/> LV.AMO.1980.9.5

Tabula sastāv no $n \times n$ rūtiņām. Katrā rūtiņā ierakstīts kāds burts. Tabulas katras divas rindiņas atšķiras viena no otras vismaz vienā vietā.

Pierādīt, ka tabulā ir tāda kolonna, kuru izsvītrojot, atlikušajā tabulas daļā joprojām katras divas rindiņas atšķiras viena no otras vismaz vienā vietā.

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

Pieņemam pretējo, ka izmetot jebkuru kolonu, tabulā atradīsies divas vienādas rindiņas. Tā kā kolonu skaits ir $n$, tad no atbilstošo rindiņu pāriem var izveidot šādu ciklu: rindiņas $r_1$ un $r_2$ atšķiras tikai kolonā $k_1$, rindiņas $r_2$ un $r_3$ atšķiras tikai kolonā $k_2$, ... , rindiņas $r_m$ un $r_1$ atšķiras tikai kolonā $k_m$. Tas nozīmē, ka kolonā $k_m$ šādās rindiņās ir ierakstīti vienādi burti: rindiņās $r_1$ un $r_2$, rindiņās $r_2$ un $r_3$, ... , rindiņās $r_{m-1}$ un $r_m$. Tātad kolonā $k_m$ rindiņās $r_m$ un $r_1$ ir ierakstīti vienādi burti, bet tas ir pretrunā ar to, ka rindiņas $r_m$ un $r_1$ atšķiras tikai kolonā $k_m$. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1980.10.1

Divi spēlētāji pēc kārtas ieraksta izteiksmē $x^3+*x^2+*x+*$ zvaigznīšu vietā veselus skaitļus. (Tātad pirmais spēlētājs ieraksta divus skaitļus, otrais - vienu.) Pierādīt, ka pirmais spēlētājs var panākt, lai izteiksme sadalītos reizinātājos $(x+a)(x+b)(x+c)$ ar veseliem skaitļiem $a$, $b$ un $c$.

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

Ierakstot pēdējās zvaigznītes vietā $0$, pirmais spēlētājs nodrošina reizinātāja $(x+0)$ eksistenci. Mēs iegūstam izteiksmi $x(x^2+*x+*)$. Tālāk pirmajam spēlētājam jārīkojas tā, kā rīkojās otrais spēlētājs 7.14. uzdevuma atrisinājumā.


# <lo-sample/> LV.AMO.1980.10.2

Pierādīt, ka visiem $x$ pastāv nevienādība $\sin^4 x+\cos^4 x\geq \frac{1}{2}$.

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

$\sin^4 x+\cos^4 x=(\sin^2 x+\cos^2 x)^2-2\cdot \sin^2 x\cdot \cos^2 x=1-\frac{1}{2}\sin^2 x\geq \frac{1}{2}$.


# <lo-sample/> LV.AMO.1980.10.3

Izvēloties uz trijstūra piramīdas šķautnes virzienu, iegūstam vektoru. Vai ir tāda piramīda, uz kuras šķautnēm var izvēlēties virzienus tā, lai visu $6$ iegūto vektoru summa būtu nulles vektors? (Katra vektora garums vienāds ar atbilstošās šķautnes garumu.)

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

Nē, tādas piramīdas nav. Aplūkosim taisni, kas perpendikulāra piramīdas $ABCO$ pamata plaknei, un visus vektorus noprojicēsim uz šo taisni. Tad pamata plaknes vektoru projekcijas būs nulles vektori, bet vektori, kas atbilst šķautnēm $AO$, $BO$, $CO$, projicēsies par vienāda garuma vektoriem uz taisnes. Skaidrs, ka trīs vienāda garuma vektori uz taisnes summā nevar dot nulles vektoru. Ja vektoru projekciju summa nav nulles vektors, tad arī pašu vektoru summa nav nulles vektors.


# <lo-sample/> LV.AMO.1980.10.4

Andris ierakstījis katrā šaha galdiņa rūtiņā naturālu skaitli no $1$ līdz $64$ (katrā citu). Jānis ar vienu jautājumu par jebkuru rūtiņu kopu var uzzināt to skaitļu kopu, kas ierakstīti norādītajās rūtiņās. (Bet ne to, kurš skaitlis kurā rūtiņā ierakstīts.) Kāds vismazākais jautājumu skaits Jānim jāizmanto, lai uzzinātu par visiem skaitļiem no $1$ līdz $64$, kurā rūtiņā kurš skaitlis ierakstīts?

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

Pierādīsim, ka mazākais iespējamais jautājumu skaits ir $6$.

Vispirms parādīsim, kā to izdarīt ar $6$ jautājumiem. Atzīmēsim, ka Jānim pietiek noskaidrot, kādi skaitļi ierakstīti katrā kolonā un katrā rindiņā; tad katrā rūtiņā atrastos vienīgais skaitlis, kas atrodas gan tajā rindiņā, gan tajā kolonā, kas satur norādīto rūtiņu. Parādīsim, kā ar $3$ jautājumiem noskaidrot, kādi skaitļi ierakstīti katrā rindiņā (protams, ar kolonām var rīkoties līdzīgi).

Ar pirmo jautājumu Jānis noskaidro, kādi skaitļi ierakstīti $1.$, $2.$, $3.$ un $4.$ rindiņā; ar otro - $1.$, $2.$, $5.$ un $6.$ rindiņā; ar trešo - $1.$, $3.$, $5.$ un $7.$ rindiņā. Tagad Jānim ir skaidrs skaitļu izvietojums pa rindiņām. Piemēram, pirmajā rindiņā atrodas skaitļi, kas pieder visām nosauktajām grupām, otrajā - kas pieder pirmajai un otrai grupai, bet nepieder trešajai grupai, u.t.t.

Tagad pierādīsim, ka ar $5$ jautājumiem nepietiek. Katra rūtiņa var vai nu piederēt rūtiņu grupai, par kuru uzdots jautājums, vai nu nepiederēt tai. Tā kā uzdoti $5$ jautājumi, tad katrai rūtiņai ir iespējami $2^5=32$ dažādi stāvokļi attiecībā uz piederību jautājumu rūtiņu kopām. Tā kā rūtiņu ir pavisam $64$, tad noteikti atradīsies divas rūtiņas, kuras katrai jautājuma kopai pieder vai nepieder vienlaicīgi. Tādā gadījumā, samainot skaitļus, kas ierakstīti šajās rūtiņās, vietām, Andra atbildes nemainīsies, un Jānis precīzi noskaidrot situāciju nevarēs.


# <lo-sample/> LV.AMO.1980.10.5

Dots, ka $0<a_1,\ a_2,\ a_3,\ldots,\ a_n<90^{\circ}$ un $(1+\cos a_1)+(1+\cos a_2)+\ldots+(1+\cos a_n)$ - nepāra skaitlis. Pierādīt, ka $\sin a_1+\sin a_2+\ldots+\sin a_n\geq 1$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkojot taisnleņķa trijstūri ar hipotenūzu $1$ un leņķi $a$, secinām, ka visiem $0<a<90^{\circ}$ izpildās nevienādība $\cos a+\sin a>1$. Tāpēc

$$(\cos a_1+\cos a_2+\ldots+\cos a_n)+(\sin a_1+\sin a_2+\ldots+\sin a_n)>n. \quad (*)$$

No nevienādības $\cos a\leq 1$ seko, ka

$$(1+\cos a_1)+(1+\cos a_2)+\ldots+(1+\cos a_n)\leq 2n,$$

bet, ņemot vērā, ka kreisās puses izteiksme ir nepāra skaitlis, iegūstam nevienādību

$$(1+\cos a_1)+(1+\cos a_2)+\ldots+(1+\cos a_n)\leq 2n-1.$$

Tātad $\cos a_1+\cos a_2+\ldots+\cos a_n\leq n-1.\quad (**)$

Atņemot no nevienādības $(*)$ nevienādību $(**)$, iegūsim prasīto.


# <lo-sample/> LV.AMO.1980.11.1

Uzrakstīt nevienādību, kuras atrisinājumu kopa ir $(-\infty;-3]\cup\{2;4\}\cup(6;8)\cup[10;+\infty)$.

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

Der, piemēram, nevienādība

$$\frac{(x+3)(x-10)(x-2)^2(x-4)^2}{(x-6)(x-8)}\geq 0.$$


# <lo-sample/> LV.AMO.1980.11.2

Atrisināt vienādojumu $\sin x+\sin 1=\sin(x+1)$.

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

Pārveidojot, iegūstam

$$2\sin\frac{x+1}{2}\cos\frac{x-1}{2}=2\sin\frac{x+1}{2}\cos\frac{x+1}{2}\ \Leftrightarrow\ \sin\frac{x+1}{2}\left(\cos\frac{x-1}{2}-\cos\frac{x+1}{2}\right)=0\ \Leftrightarrow$$

$$2\sin\frac{x+1}{2}\sin\frac{x}{2}\sin\frac{1}{2}=0\ \Leftrightarrow\ \sin\frac{x+1}{2}=0\ \text{vai}\ \sin\frac{x}{2}=0.$$

$x=2\pi n-1$, $n\in Z$; $x=2\pi k$, $k\in Z$.


# <lo-sample/> LV.AMO.1980.11.3

Divplakņu kakta skaldnes ir $P$ un $Q$, bet šaurais leņķis ir $\alpha$; kakta šķautne ir taisne $l$. Skaldnē $P$ novilkta taisne $t$, kas ar $l$ veido leņķi $\beta$. Cik lielu leņķi ar $l$ veido taisnes $t$ projekcija skaldnē $Q$?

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

Izvēlēsimies uz taisnes $t$ punktu $A$ un novilksim no tā perpendikulu $AB$ pret skaldni $Q$. No $B$ novilksim perpendikulu $BC$ pret $l$ skaldnē $Q$. Taišņu $t$ un $l$ krustpunktu apzīmēsim ar $D$. Pēc triju perpendikulu teorēmas $DC\perp CA$. Apzīmēsim $AB=h$; tad $AC=\frac{h}{\sin\alpha}$, $BC=h\cdot\operatorname{ctg}\alpha$, $DC=AC\cdot\operatorname{ctg}\beta=\frac{h\cdot\operatorname{ctg}\beta}{\sin\alpha}$ un $\operatorname{tg}\angle BDC=\frac{CB}{DC}=\operatorname{tg}\beta\cos\alpha$. Tāpēc meklējamais leņķis ir $\operatorname{arctg}(\operatorname{tg}\beta\cos\alpha)$.


# <lo-sample/> LV.AMO.1980.11.4

Funkcija $f(x)$ ir definēta visām reālām $x$ vērtībām. Bez tam visām reālām $a$ un $x$ vērtībām ir spēkā nosacījums: ja $a<x<a+100$, tad $a<f(x)<a+100$.

Atrast visas funkcijas $f(x)$, kas apmierina šos nosacījumus.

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

Viena no funkcijām, kas apmierina uzdevuma nosacījumus, ir $f(x)=x$. Pierādīsim, ka citu tādu funkciju nav.

Pieņemsim, ka $f(x)$ ir cita funkcija, kas apmierina uzdevuma nosacījumus. Tad vai nu eksistē tāds $x_0$, ka $x_0<f(x_0)$, vai arī eksistē tāds $x_0$, ka $x_0>f(x_0)$. Pirmajā gadījumā izvēlēsimies skaitli $a$ tā, ka $a<x_0<a+100<f(x_0)$. To var izdarīt, piemēram, ņemot par $a+100$ mazāko no skaitļiem $x_0+1$ un $\frac{x_0+f(x_0)}{2}$. Tad $a<x_0<a+100$, bet nevienādība $f(x_0)<a+100$ neizpildās; tas ir pretrunā ar uzdevuma nosacījumiem. Līdzīgi aplūko otru gadījumu.


# <lo-sample/> LV.AMO.1980.11.5

Skaitļu virkni $(a_n)$ veido šādi:

$$a_1=1,\quad a_2=2^2,\quad a_3=3^{3^3},\quad a_4=4^{4^{4^4}},\ldots,\quad a_n=\underbrace{n^{n^{\cdot^{\cdot^{\cdot^n}}}}}_{n\ \text{reizes}},\ldots;$$

$b_n$ ir skaitļa $a_n$ pēdējais cipars. Noskaidrot,

**(A)** kādas skaitliskās vērtības var būt virknes $(b_n)$ locekļiem;

**(B)** vai $(b_n)$ ir periodiska, un, ja ir, tad atrast tās mazāko periodu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_DecideExistence,QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Virknes $b_n$ locekļi pieņem visas vērtības no kopas $\{0,1,3,4,5,6,7,9\}$.

Virkne ir periodiska ar perioda garumu $20$, un tas sastāv no cipariem

$7,\ 6,\ 5,\ 6,\ 3,\ 6,\ 9,\ 0,\ 1,\ 6,\ 3,\ 6,\ 5,\ 6,\ 7,\ 6,\ 9,\ 0,\ 1,\ 6$.
