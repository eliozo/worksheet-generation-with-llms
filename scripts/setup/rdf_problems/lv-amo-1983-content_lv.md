# <lo-sample/> LV.AMO.1983.4.1

Cik kopīgu punktu var būt kvadrāta un trijstūra kontūrām?

Uzrādiet visas iespējas un pierādiet, ka citu bez uzrādītajām iespējām nav.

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

Var būt $0,\ 1,\ 2,\ 3,\ 4,\ 5,\ 6$ vai bezgalīgi daudz kopīgu punktu.

Šādus piemērus nav grūti uzkonstruēt. Jāpamato, ka nevar būt galīgs punktu skaits, kas ir lielāks par $6$. Ja tā būtu, tad kādai no trijstūra malām būtu vismaz trīs kopīgi punkti ar kvadrāta kontūru. Taču tādā gadījumā kāda no kvadrāta malām ietu pa šo trijstūra malu, un kvadrāta kontūrai ar trijstūra kontūru būtu bezgalīgs skaits kopīgu punktu.


# <lo-sample/> LV.AMO.1983.4.2

Starp veseliem skaitļiem no $1$ līdz $20$ uzrādiet $10$ skaitļus tā, lai katriem diviem no uzrādītajiem būtu kopīgs dalītājs, kas lielāks par $1$.

Pierādiet, ka, lai arī kā uzrādītu $11$ skaitļus, noteikti starp tiem atradīsies divi tādi, kuriem nav kopīga dalītāja, kas lielāks par $1$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var ņemt visus pāra skaitļus $2,\ 4,\ 6,\ \ldots,\ 20$.

Ja izvēlēti $11$ skaitļi, tad vismaz divi no tiem atradīsies blakus (citādi izvēlēto skaitļu skaits plus pa skaitlim katrā atstarpē pārsniegtu $20$). Blakusstāvošu skaitļu lielākais kopīgais dalītājs ir $1$. Tiešām, ja $d$ dala $n$ un $n+1$, tad $d$ dala arī šo skaitļu starpību - skaitli $1$; tātad $d$ ir $1$.


# <lo-sample/> LV.AMO.1983.4.3

Taisnstūra izmēri ir $10$ cm $\times$ $12$ cm. Parādiet, kā to var sagriezt $5$ taisnstūros, kuru izmēri ir $2$ cm $\times$ $3$ cm, $3$ cm $\times$ $6$ cm, $4$ cm $\times$ $7$ cm, $4$ cm $\times$ $8$ cm un $6$ cm $\times$ $6$ cm.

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

Atrisinājums parādīts $10.1.$ zīmējumā.

![](LV.AMO.1983.4.3A.png){ width=100px }


# <lo-sample/> LV.AMO.1983.4.4

Atrast mazāko veselo pozitīvo skaitli, kura ciparu reizinājums ir $840$ un kas dalās ar $9$.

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

Meklējamais skaitlis ir $11113578$.


# <lo-sample/> LV.AMO.1983.4.5

Uz katras no $19.$ zīmējumā norādītajām līnijām starp $2$ punktiem norādīt ar bultiņu virzienu tā, lai no katra punkta $2$ bultiņas izietu un $2$ tajā ieietu.

Pietiek parādīt vienu veidu, kā to izdarīt.

![](LV.AMO.1983.4.5.png){ width=300px }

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

Viens no atrisinājumiem parādīts $10.2.$ zīmējumā.

![](LV.AMO.1983.4.5A.png){ width=300px }


# <lo-sample/> LV.AMO.1983.5.1

Kvadrāts sadalīts $10 \times 10$ rūtiņās. Iezīmēt dažās rūtiņās pa vienam krustiņam tā, lai katrā kvadrātā, kas satur $3 \times 3$ rūtiņas, būtu iezīmēts tieši viens krustiņš.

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

Viens no iespējamiem atrisinājumiem parādīts 10.3. zīmējumā.

![](LV.AMO.1983.5.1A.png){ width=150px }


# <lo-sample/> LV.AMO.1983.5.2

Vai eksistē tāds vesels pozitīvs skaitlis $n$, ka visu veselo pozitīvo skaitļu no $1$ līdz $n$ (ieskaitot) reizinājums beidzas tieši ar $198$ nullēm (ne vairāk un ne mazāk)?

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

Tāds skaitlis neeksistē, jo naturālu skaitļu reizinājums no $1$ līdz $799$ beidzas ar $197$ nullēm, bet naturālu skaitļu reizinājums no $1$ līdz $800$ beidzas ar $199$ nullēm.


# <lo-sample/> LV.AMO.1983.5.3

Ja kvadrātveida istabas vidū novieto sveci, tā pilnībā apgaismo visas šīs istabas sienas. Uzzīmējiet tādu istabu, kurai būtu $15$ sienas un visu sienu pilnīgai apgaismošanai nepieciešamas vismaz $5$ sveces. Pamatojiet savu risinājumu.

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

Tāda istaba attēlota 10.4. zīmējumā.

![](LV.AMO.1983.5.3A.png){ width=300px }


# <lo-sample/> LV.AMO.1983.5.4

Katras divas no $7$ pilsētām $A$, $B$, $C$, $D$, $E$, $F$, $G$ savienotas ar citu ceļu. Vai var uz ceļiem izvēlēties vienvirziena kustību tā, lai no $A$ varētu aizbraukt vismaz $3$ virzienos, no $B$ - vismaz $2$, no $C$ - vismaz $4$, no $D$ - vismaz $3$, no $E$ - vismaz $4$, no $F$ - vismaz $2$ un no $G$ - vismaz $2$ virzienos?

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

Kā to izdarīt, parādīts 10.5. zīmējumā.

![](LV.AMO.1983.5.4A.png){ width=200px }


# <lo-sample/> LV.AMO.1983.5.5

Pa apli stāv $10$ cilvēki. Visiem kopā ir $10$ rubļi. Katram cilvēkam ir divas reizes mazāk naudas nekā viņa labajam un kreisajam kaimiņam kopā.

Pierādiet, ka katram cilvēkam ir tieši $1$ rublis.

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

Izvēlēsimies cilvēku $A$ ar vislielāko naudas daudzumu (ja tādi ir vairāki, tad jebkuru no tiem). Apzīmēsim viņa naudas daudzumu ar $x$, bet viņa kaimiņu naudas daudzumu ar $y$ un $z$. Tad $y \leq x$, $z \leq x$, un pēc dotā $2x = y + z$. Saskaitot nevienādības, iegūstam, ka $y + z \leq 2x$, un vienādība izpildās tikai, ja $y = x$ un $z = x$. Tātad $A$ kaimiņiem $B$ un $C$ ir tikpat daudz naudas kā $A$. Līdzīgi arī $B$ un $C$ kaimiņiem ir tikpat daudz naudas kā $A$. Turpinot šo spriedumu, redzam, ka visiem cilvēkiem ir vienāds naudas daudzums, tātad katram tieši $1$ rublis.


# <lo-sample/> LV.AMO.1983.6.1

Dots, ka $n$ naturāls skaitlis, bet $n^2$ beidzas ar ciparu $6$. Kāds var būt skaitļa $n^2$ priekšpēdējais cipars? Uzrādiet visas iespējas un pierādiet, ka citu bez uzrādītajām iespējām nav.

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

Skaitļa $n^2$ pēdējais ir $6$, ja $n$ pēdējais cipars ir $4$ vai $6$. Tā kā skaitļa $n^2$ pēdējie divi cipari ir atkarīgi tikai no skaitļa $n$ pēdējiem diviem cipariem, tad jāaprēķina, kādi ir divi pēdējie cipari šādu skaitļu kvadrātiem: $4$, $14$, $24$, $34$, $44$, $54$, $64$, $74$, $84$, $94$, $6$, $16$, $26$, $36$, $46$, $56$, $66$, $76$, $86$, $96$.

Pārbaudot, redzam, ka tie var būt šādi: $16$, $36$, $56$, $76$, $96$. Tātad, ja naturāla skaitļa kvadrāta pēdējais cipars ir $6$, tad tā priekšpēdējais cipars var būt $1$, $3$, $5$, $7$ vai $9$.


# <lo-sample/> LV.AMO.1983.6.2

Pozitīvā divciparu skaitlī neviens no cipariem nav $0$. Pierādiet, ka dalot šo skaitli ar tā ciparu reizinājumu, nevar iegūt mazāku dalījumu kā $\frac{11}{9}$.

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

Doto divciparu skaitli uzrakstīsim formā $10a+b$, kur $a$ un $b$ ir nenulles cipari. Tad izpildās nevienādība

$$\frac{10a+b}{ab}=\frac{10}{b}+\frac{1}{a}\geq \frac{10}{9}+\frac{1}{9}=\frac{11}{9},$$

ko arī vajadzēja pierādīt.


# <lo-sample/> LV.AMO.1983.6.3

Pierādiet, ka kvadrātu var sagriezt

**(A)** $5$,

**(B)** $6$,

**(C)** $1983$ piecstūros, no kuriem neviens nav izliekts.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jebkuru taisnstūri var sadalīt divos un piecos neizliektos piecstūros tā, kā parādīts 10.6. zīmējumā.

![](LV.AMO.1983.6.3A.png){ width=300px }

Tātad

- kvadrātu var sadalīt $5$ neizliektos piecstūros;
- kvadrātu var sadalīt $6$ neizliektos piecstūros, sadalot to $3$ taisnstūros un katru no tiem divos piecstūros;
- kvadrātu var sadalīt $1983$ neizliektos piecstūros, sadalot to $990$ taisnstūros (parādiet kā!); $989$ no tiem sadala divos piecstūros un vienu piecos piecstūros.


# <lo-sample/> LV.AMO.1983.6.4

Divos trijstūros katras malas garums ir $1$ m. Tie novietoti tā, ka to kontūras krustojas $6$ punktos. Pierādīt, ka trijstūru kopējās daļas kontūra garums mazāks par $3$ m. Vai taisnība, ka tas noteikti mazāks par $2,9$ m?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Doto trijstūru $ABC$ un $EFD$ kopīgās daļas kontūra ir $KLMNOP$ (skat. 10.7. zīm.)

![](LV.AMO.1983.6.4A.png){ width=150px }

No trijstūru nevienādības seko, ka $KL<KB+BL$, $MN<MC+CN$, $OP<OA+AP$. Tātad

$$KL+LM+MN+NO+OP+PK<KB+BL+LM+MC+CN+NO+OA+AP+PK=AB+BC+CA=3,$$

kas arī bija jāpierāda.

Kontūra garums var būt lielāks par $2,9$ m; piemēram, ja trijstūri $EFD$ iegūst no trijstūra $ABC$, pagriežot to ap centru par “ļoti” mazu leņķi.


# <lo-sample/> LV.AMO.1983.6.5

Plaknē novietoti vairāki vienādu izmēru riņķi. Daži savā starpā pieskaras, bet nekādi divi riņķi nekrustojas. Vai šos riņķus noteikti var izkrāsot ar $3$ krāsām tā, ka katrs riņķis nokrāsots vienā krāsā un divi vienādi nokrāsoti riņķi nekur nesaskaras?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ne noteikti. Pretpiemērā izmantojam to, ka četru riņķu konfigurācijā (skat. 10.8. zīm.), ja izmantotas tikai $3$ krāsas, riņķiem $A$ un $B$ ir jābūt nokrāsotiem vienā krāsā.

![](LV.AMO.1983.6.5A.png){ width=200px }

No šādiem četriniekiem izveidojam ķēdi, kuras sākuma un beigu riņķi savā starpā saskaras.


# <lo-sample/> LV.AMO.1983.7.1

Kādām veselām $n$ vērtībām skaitlis $\frac{3n+6}{2n+1}$ ir vesels?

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

Doto izteiksmi pārveidojam

$$\frac{3n+6}{2n+1}=\frac{1}{2}\left(\frac{6n+3+9}{2n+1}\right)=\frac{1}{2}\left(3+\frac{9}{2n+1}\right).$$

Tātad $2n+1$ ir skaitļa $9$ dalītājs, t.i. $2n+1$ var pieņemt vērtības $-9$, $-3$, $-1$, $1$, $3$, $9$. Pārbaude parāda, ka visas atbilstošās $n$ vērtības $-5$, $-2$, $-1$, $0$, $1$, $4$ ir derīgas.


# <lo-sample/> LV.AMO.1983.7.2

Cik daļās plakni var sadalīt $3$ riņķa līnijas, no kurām nekādas divas nesakrīt? Atrodiet visas iespējas un pierādiet, ka citu iespēju bez atrastajām nav.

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

Trīs riņķa līnijas plakni var sadalīt $4$, $5$, $6$, $7$ vai $8$ daļās.


# <lo-sample/> LV.AMO.1983.7.3

Atrast izteiksmes $|x-1|+|x-3|+|x-5|+|x-7|+|x-11|$ mazāko iespējamo vērtību.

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

Ievērosim, ka

$$|x-1|+|x-11|=|x-1|+|11-x|\geq |(x-1)+(11-x)|=10,$$

$$|x-3|+|x-7|=|x-3|+|7-x|\geq |(x-3)+(7-x)|=4.$$

Tātad dotās izteiksmes vērtība jebkurai $x$ vērtībai ir ne mazāka par $14$. Ja $x=5$, tad izteiksmes vērtība ir $14$; tā arī ir izteiksmes mazākā iespējamā vērtība.


# <lo-sample/> LV.AMO.1983.7.4

Dots, ka $ABCD$ - trapece, bet $O$ - viduslīnijas viduspunkts. Caur $O$ novilktā taisne krusto pamatu $AD$ punktā $L$ un sānu malu $CD$ punktā $K$. Kuras daļas laukums lielāks - $ABCKL$ vai $LKD$? Atbildi pamatot, neizdarot mērījumus.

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

Novilksim taisni $CO$ līdz tās krustpunktam $M$ ar malu $AD$ (skat. $10.9.$ zīm.). Tad trapeces $BCMA$ laukums ir vienāds ar trijstūra $MCD$ laukumu, jo tiem ir vienādi augstumi un viduslīnijas. Tā kā trijstūri $OML$ un $OCP$ ir vienādi, tad $S_{\text{OLM}}>S_{\text{OCK}}$; no šejienes seko, ka

$$S_{\text{LKD}}=S_{\text{MCD}}+S_{\text{OML}}-S_{\text{OCK}}>S_{\text{MCD}}=S_{\text{BCMA}}>S_{\text{ABCKL}}.$$

![](LV.AMO.1983.7.4A.png){ width=250px }


# <lo-sample/> LV.AMO.1983.7.5

Kvadrāts sastāv no $4 \times 4$ rūtiņām. Četras rūtiņas nokrāsotas melnas tā, ka katrā rindiņā un katrā kolonnā ir tieši viena melna rūtiņa. Ar vienu gājienu atļauts izvēlēties vienu rindiņu vai vienu kolonnu un mainīt tajā krāsojumu uz pretējo - melnās rūtiņas pārkrāsot baltas, bet baltās - melnas.

**(A)** Vai var gadīties, ka kvadrātā paliek tieši $3$ melnas rūtiņas?

**(B)** Vai melno rūtiņu skaits kvadrātā var kļūt mazāks par $4$?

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

Sadalīsim kvadrāta rūtiņas $4$ grupās $A$, $B$, $C$, $D$. Katrā no šīm grupām, izpildot norādītos pārveidojumus, nemainās melno rūtiņu skaita paritāte. Tā kā sākumā katrā grupā ir tieši viena melna rūtiņa, tad arī beigās katrā grupā būs vismaz viena melna rūtiņa (precīzāk viena vai trīs), un kopā to būs ne mazāk kā $4$.

![](LV.AMO.1983.7.5A.png){ width=80px }


# <lo-sample/> LV.AMO.1983.8.1

Atrast visu to naturālo skaitļu summu, kas lielāki par $1000$, mazāki par $2000$ un dalās ar $7$.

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

Tādu skaitļu pavisam ir $\left[\frac{2000}{7}\right]-\left[\frac{1000}{7}\right]=285-142=143$.


# <lo-sample/> LV.AMO.1983.8.2

Riņķī ievilkts $7$-stūris. Tā visi leņķi ir vienādi. Pierādīt, ka šis $7$-stūris ir regulārs.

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

Tā kā septiņstūra $ABCDEFG$ visi leņķi ir vienādi, tad tie visi savelk vienādus lokus. Arī šo loku papildinājumi līdz pilnai riņķa līnijai ir vienādi. Tātad izpildās vienādības

$$\overset{\frown}{AB}+\overset{\frown}{BC}=\overset{\frown}{BC}+\overset{\frown}{CD}=\overset{\frown}{CD}+\overset{\frown}{DE}=\overset{\frown}{DE}+\overset{\frown}{EF}=\overset{\frown}{EF}+\overset{\frown}{FG}=\overset{\frown}{FG}+\overset{\frown}{GA}=\overset{\frown}{GA}+\overset{\frown}{AB}.$$

No šīm vienādībām seko, ka $\overset{\frown}{AB}=\overset{\frown}{CD}=\overset{\frown}{EF}=\overset{\frown}{GA}=\overset{\frown}{BC}=\overset{\frown}{DE}=\overset{\frown}{FG}$. Vienādas ir arī hordas, kas savelk šos lokus; tātad vienādas ir visas septiņstūra malas, un septiņstūris ir regulārs.


# <lo-sample/> LV.AMO.1983.8.3

Trijstūra malu garumi ir $a$, $b$ un $c$, turklāt $a \leq b \leq c$. Trijstūra laukums ir $S$. Atrast izteiksmes $\frac{S}{b^2}$ lielāko iespējamo vērtību.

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

Ievērosim, ka $S=\frac{1}{2}ah_a \leq \frac{1}{2}ab \leq \frac{1}{2}b^2$. Tātad patvaļīgam trijstūrim $\frac{S}{b^2} \leq \frac{1}{2}$. Vienādība izpildās taisnleņķa trijstūrim, kura katetes ir vienādas. Tas nozīmē, ka prasītās izteiksmes lielākā iespējamā vērtība ir $\frac{1}{2}$.


# <lo-sample/> LV.AMO.1983.8.4

Apskatām visus iespējamos reizinājumus, kas sastādīti no skaitļiem $1$, $2$, $3$, ..., $10$, ņemot vienu, divus, ... , desmit reizinātājus. (Piemērs: no skaitļiem $1$; $2$; $3$ var izveidot $7$ šādus reizinājumus: $1$, $2$, $3$, $1 \cdot 2$, $2 \cdot 3$, $1 \cdot 3$, $1 \cdot 2 \cdot 3$.) Atrast šo reizinājumu apgriezto lielumu summu.

$$(\text{Piemērs: }\frac{1}{1}+\frac{1}{2}+\frac{1}{3}+\frac{1}{1 \cdot 3}+\frac{1}{2 \cdot 3}+\frac{1}{1 \cdot 2 \cdot 3}=3.)$$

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

Visus prasītos saskaitāmos (un tikai tos) iegūstam, atverot iekavas izteiksmē

$$\left(1+\frac{1}{1}\right)\left(1+\frac{1}{2}\right)\left(1+\frac{1}{3}\right)\cdots\left(1+\frac{1}{10}\right)-1.$$

Pārveidojot šo izteiksmi, iegūstam atbildi $\frac{2}{1}\cdot\frac{3}{2}\cdot\frac{4}{3}\cdot\ldots\cdot\frac{10}{9}\cdot\frac{11}{10}-1=11-1=10$.


# <lo-sample/> LV.AMO.1983.8.5

Sadalīt skaitli $2^{1982}+1$ divos veselos reizinātājos,

**(A)** kas abi lielāki par $1$,

**(B)** kas abi lielāki par $1000$.

Risinājumu pamatot.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzdevumā izmanto izteiksmes $4a^4+b^4$ sadalījumu reizinātājos, ko iegūst šādi:

$$4a^4+b^4=4a^4+4a^2b^2+b^4-4a^2b^2=(2a^2+b^2)^2-(2ab)^2=$$

$$(2a^2+2ab+b^2)(2a^2-2ab+b^2).$$

Tātad $2^{1982}+1=4\cdot(2^{495})^4+1^4=(2^{991}+2^{496}+1)(2^{991}-2^{496}+1)$. Viegli redzēt, ka abi reizinātāji ir lielāki par $1000$.


# <lo-sample/> LV.AMO.1983.9.1

Caur kuba centru novilkta plakne. Vai tās šķēlums ar kubu var būt piecstūris? Atbildi pamatot.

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

Nē, nevar. Dotais šķēlums ir centrāli simetrisks daudzstūris, bet šādam daudzstūrim malu skaits ir pāra skaitlis (katrai malai atbilst otra - simetriskā).


# <lo-sample/> LV.AMO.1983.9.2

Doti $50$ veseli skaitļi, kuru summa ir $0$. No tiem jāizvēlas $2$ skaitļi tā, lai to summa nebūtu negatīva. Pierādīt, ka to var izdarīt vismaz $49$ veidos. Vai to noteikti var izdarīt $50$ veidos?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sadalīsim dotos skaitļus $25$ pāros. Skaidrs, ka vismaz vienā pārī skaitļu summa nav negatīva, jo pretējā gadījumā, saskaitot visas šīs summas, mēs iegūtu, ka visu doto skaitļu summa ir negatīva, bet tas ir pretrunā ar uzdevuma nosacījumiem.

Lai pierādītu uzdevuma apgalvojumu, jāizveido $49$ tādi skaitļu sadalījumi pa pāriem, kuros neviens pāris neatkārtojas. Tad no katra šāda sadalījuma var ņemt pa pārim un iegūt prasītos $49$ pārus.

Vairāk nekā $49$ pārus, kuros abu skaitļu summa nebūtu negatīva, var arī neizdoties atrast. Piemēram, ja ņemam vienu skaitli $49$ un pārējos $-1$, tad ir tikai $49$ iespējas izvēlēties pāri ar nenegatīvu summu.


# <lo-sample/> LV.AMO.1983.9.3

Šaurleņķa trijstūra $ABC$ iekšpusē ņemts punkts $O$. Taisne $AO$ krusto $BC$ punktā $A_1$, taisne $BO$ krusto $AC$ punktā $B_1$, taisne $CO$ krusto $AB$ punktā $C_1$. Dots $AO \cdot OA_1=BO \cdot OB_1=CO \cdot OC_1$. Pierādīt, ka $AA_1$, $BB_1$, $CC_1$ ir trijstūra $ABC$ augstumi.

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

No dotajām vienādībām seko, ka $\frac{AO}{BO}=\frac{OB_1}{OA_1}$; līdz ar to trijstūri $BOA_1$ un $AOB_1$ ir līdzīgi. Tātad $\angle OAB_1=\angle OBA_1$ un $\angle OB_1A=\angle OA_1B$. Līdzīgi pierāda vienādības $\angle C_1AO=\angle A_1CO$, $\angle OC_1A=\angle OA_1C$, $\angle C_1BO=\angle B_1CO$, $\angle OC_1B=\angle OB_1C$. Tā kā $\angle BC_1O+\angle OC_1A=180^{\circ}$ un $\angle CB_1O+\angle OB_1A=180^{\circ}$, bet $\angle CB_1O=\angle BC_1O$, tad vienādi arī otri saskaitāmie: $\angle OC_1A=\angle OB_1A$. Šiem leņķiem attiecīgi vienādi ir leņķi $\angle CA_1O$ un $\angle BA_1O$, kuri summā dod $180^{\circ}$, un tādēļ šie leņķi ir taisni. Tātad nogriežņi $BB_1$ un $CC_1$ ir augstumi (protams arī nogrieznis $AA_1$ ir augstums).


# <lo-sample/> LV.AMO.1983.9.4

Uz taisnes $t$ ņemts punkts $O$. No tā atlikti $1983$ vienības vektori tā, ka to galapunkti visi atrodas vienā pusē no $t$. Pierādīt, ka šo vektoru summas garums lielāks nekā $1$. Vai taisnība, ka tas noteikti lielāks nekā $1,1$? Vai uzdevuma apgalvojums paliek spēkā, ja vektoru skaits ir $1982$?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apgalvojumu pierāda ar indukciju pēc vektoru skaita.


# <lo-sample/> LV.AMO.1983.9.5

Skaitļu virknē $(a_n)$ katru nākamo locekli iegūst no iepriekšējā ar formulu $a_{n+1}=\left[\frac{3a_n}{2}\right]+1$, $n=1,\ 2,\ 3,\ldots$. Vai var tā izvēlēties $a_1$, lai virknes pirmie $4$ locekļi būtu pāra skaitļi, bet piektais loceklis - nepāra skaitlis?

Vai var tā izvēlēties $a_1$, lai virknes pirmie $1983$ locekļi būtu pāra skaitļi, bet $1984$. loceklis - nepāra skaitlis?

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

Ja izvēlamies $a_1=2^n-2$, tad dotās virknes pirmie $n$ locekļi ir pāra skaitļi, bet $a_{n+1}$ ir nepāra skaitlis.


# <lo-sample/> LV.AMO.1983.10.1

Kurš no skaitļiem $\frac{\sin 2}{2}$ vai $\frac{\sin 3}{3}$ ir lielāks? Pamatot atbildi, neizmantojot tabulas vai kalkulatoru.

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

Tā kā funkcija $y=\sin x$ intervālā $[\pi/2,\ \pi]$ ir dilstoša un pozitīva, tad $\sin 2>\sin 3>0$. No šejienes seko nevienādība
$$\frac{\sin 2}{2}>\frac{\sin 3}{2}>\frac{\sin 3}{3}.$$


# <lo-sample/> LV.AMO.1983.10.2

Kādām naturālām $n$ vērtībām $\left[\frac{n^2}{3}\right]$ ir pirmskaitlis?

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

Aplūkosim trīs gadījumus:

- $n=3k$; tad $\left[\frac{n^2}{3}\right]=3k^2$ ir pirmskaitlis tikai, ja $k=1$, t.i. $n=3$.

- $n=3k+1$; tad $\left[\frac{n^2}{3}\right]=\left[\frac{9k^2+6k+1}{3}\right]=3k^2+2k=k(3k+2)$ var būt pirmskaitlis tikai, ja $k=1$; pārbaudām, ka šī $n$ vērtība $4$ ir derīga.

- $n=3k-1$; tad $\left[\frac{n^2}{3}\right]=\left[\frac{9k^2-6k+1}{3}\right]=3k^2-2k=k(3k-2)$ var būt pirmskaitlis tikai, ja $k=1$, taču arī šī vērtība neder, jo tad $\left[\frac{n^2}{3}\right]=1$ nav pirmskaitlis.

Atbilde: $n \in \{3,\ 4\}$.


# <lo-sample/> LV.AMO.1983.10.3

Apskatām visus tādus trijstūrus, kam visas $3$ virsotnes atrodas dota regulāra $217$-stūra virsotnēs. No šiem trijstūriem izvēlamies trijstūri ar vislielāko laukumu. Atrast tā leņķu lielumus.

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

Trijstūra leņķi ir $\frac{6}{17}\pi,\ \frac{6}{17}\pi,\ \frac{5}{17}\pi$. Ja izvēlamies citādu trijstūri, tad palielinot mazāko leņķi un pamazinot lielāko par $\frac{1}{17}\pi$, mēs iegūsim trijstūri ar lielāku laukumu.


# <lo-sample/> LV.AMO.1983.10.4

Pierādīt, ka telpā iespējams konstruēt $9$ posmu slēgtu lauztu līniju tā, ka tās visi posmi ir vienāda garuma un ik divi blakus esošie posmi ir savstarpēji perpendikulāri.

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

Uz kuba trīs skaldnēm novilksim diagonāles, kas veido regulāru trijstūri, un uz šīm diagonālēm uz kuba ārpusi konstruēsim kvadrātus (viena mala ir izvēlētā diagonāle), kuru plaknes ir perpendikulāras atbilstošajām kuba skaldnēm.

Konstruēto kvadrātu pārējās trīs malas veido $9$ posmu lauztu līniju, kurai visi posmi ir vienāda garuma un blakusstāvošie posmi ir perpendikulāri.


# <lo-sample/> LV.AMO.1983.10.5

Apzīmējam ar $x_i=\frac{i}{11}$, $i=0,\ 1,\ 2,\ldots,\ 11$. Aprēķināt
$$\frac{x_0^3}{1-3x_0+3x_0^2}+\frac{x_1^3}{1-3x_1+3x_1^2}+\cdots+\frac{x_{11}^3}{1-3x_{11}+3x_{11}^2}.$$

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

Apzīmēsim $a_i=\frac{x_i^3}{1-3x_i+3x_i^2}$. Pārveidojot iegūstam, ka $a_i=\frac{i^3}{(11-i)^3+i^3}$. No šejienes seko, ka $a_i+a_{11-i}=1$. Apvienojot pa pāriem dotās summas locekļus, redzam, ka dotā summa ir vienāda ar $6$.


# <lo-sample/> LV.AMO.1983.11.1

Atrast izteiksmes $\sin^8 x+\cos^8 x$ iespējamo vērtību kopu.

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

Doto izteiksmi var pārveidot formā $1-\sin^2 2x+\frac{1}{8}\sin^4 2x$. Tā kā funkcijas $y=\sin^2 2x$ vērtību kopa ir nogrieznis $[0,1]$, tad mums ir jāatrod, kādas vērtības pieņem funkcija $y=1-t+\frac{1}{8}t^2$ nogrieznī $[0,1]$. Izpētot funkcijas grafiku, secinām, ka vērtību kopa ir $\left[\frac{1}{8},1\right]$.


# <lo-sample/> LV.AMO.1983.11.2

Trijstūra piramīdā novilktas visu skaldņu mediānas. Katras divas mediānas, kas beidzas vienā un tai pašā šķautnes viduspunktā, ir vienādas. Pierādīt, ka visas piramīdas skaldnes ir vienādas.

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

Dotajā trijstūra piramīdā $ABCD$ aplūkojam šķautņu $AB$ un $CD$ viduspunktus $E$ un $F$. $EF$ ir vienādsānu trijstūra $DEC$ mediāna, tātad arī augstums. Līdzīgi pierāda, ka $AB$ perpendikulārs $EF$.

Pagriezīsim piramīdu $ABCD$ ap nogriezni $EF$ par $180^{\circ}$. Tad mainīsies vietām virsotnes $A$ un $B$, kā arī $C$ un $D$. Tātad $AD=BC$ un $AC=BD$. Līdzīgi pierāda, ka $AB=CD$. No šejienes seko, ka piramīdas visas skaldnes ir vienādas.


# <lo-sample/> LV.AMO.1983.11.3

Regulāra $n$-stūra iekšpusē ņemts punkts $O$. No tā novilkti perpendikuli pret visām $n$-stūra malām; perpendikulu pamati ir malu iekšējie punkti. Perpendikulu pamati un $n$-stūra virsotnes sadala tā kontūru $2n$ nogriežņos. Sanumurēsim tos pēc kārtas ar skaitļiem $1$; $2$; $3$; $\ldots$; $2n$. Pierādīt, ka to nogriežņu garumu summa, kuru numuri ir pāra skaitļi, vienāda ar to nogriežņu garumu summu, kuru numuri ir nepāra skaitļi, ja

**(A)** $n=6$;

**(B)** $n=5$;

**(C)** vispārīgajā gadījumā.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms atzīmēsim, ka norādītās garumu summas ir vienādas, ja $O$ ir regulārā daudzstūra centrs. Pēc tam pierāda, ka šo summu starpība nemainās, ja punktu $O$ pārvieto perpendikulāri kādai no daudzstūra malām (tas seko no simetrijas). Uzdevuma apgalvojums tagad seko no tā, ka ar šādiem pārvietojumiem punktu $O$ var pārvietot uz jebkuru vietu.


# <lo-sample/> LV.AMO.1983.11.4

Atrisināt naturālos skaitļos vienādojumu $x!+15=y^2$.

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

Ja $x \geq 6$, tad $x!$ dalās ar $9$; tātad $x!+15$ dalās ar $3$, bet nedalās ar $9$, un nevar būt vesela skaitļa kvadrāts. Pārbaudot pārējās $x$ vērtības, atrodam atrisinājumu $x=1$, $y=4$.


# <lo-sample/> LV.AMO.1983.11.5

Uz plaknes novietota trijstūra piramīda, kuras visas šķautnes vienādas. Ar vienu gājienu atļauts piramīdu “pārvelt” pār vienu pamata šķautni tā, ka tagad tā balstās plaknē ar skaldni, kas iepriekš bija sānu skaldne. Vai pēc $1983$ gājieniem piramīda var atrasties sākotnējā pozīcijā?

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

Nē, nevar. Visu bezgalīgo plakni sadalīsim regulāros trijstūros, kurus iekrāsosim divās krāsās, kā parādīts $10.11.$ zīmējumā. Ja piramīda sākumā stāv uz melnā trijstūra, tad pēc viena gājiena tā stāvēs uz baltā trijstūra, pēc diviem - uz melnā trijstūra, $\ldots$, pēc $1983$ gājieniem tā stāvēs uz baltā trijstūra; tātad neatradīsies savā pozīcijā.

![](LV.AMO.1983.11.5A.png){ width=100px }
