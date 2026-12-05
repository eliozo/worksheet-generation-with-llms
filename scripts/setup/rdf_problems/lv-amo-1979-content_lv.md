# <lo-sample/> LV.AMO.1979.4.1

Atrast lielāko veselo četrzīmju skaitli, kas dalās ar $6$ un dalījumā dod trīszīmju skaitli.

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

Tāds skaitlis ir $999 \cdot 6=5994$, jo $999$ ir lielākais trīsciparu skaitlis.


# <lo-sample/> LV.AMO.1979.4.2

Gar taisnu ceļu vienādos attālumos cits no cita aug koki. Attālums no $1.$ līdz $10.$ kokam ir $10$ metru. Cik liels ir attālums no $1.$ līdz $100.$ kokam?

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

Starp pirmo un $10$ koku ir $9$ atstarpes, tātad attālums starp diviem kokiem ir $\frac{10}{9}$ m. Attālums starp $1.$ un $100.$ koku ir $99 \cdot \frac{10}{9}=110$ m.


# <lo-sample/> LV.AMO.1979.4.3

Pašapkalpošanās veikalā Jānis no stenda paņēma krāsu komplektu par $1$ rbl. $16$ kap., papīru par $40$ kap., kā arī $6$ vienādus zīmuļus, kuru cena mums nav zināma (katrs zīmulis maksā veselu skaitu kapeiku). Kasieris pieprasīja no zēna $3$ rbļ. $94$ kap. Noskaidrojiet, vai viņš nav kļūdījies.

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

Jāņa pirkuma kopējā cena dalās ar $3$, bet $394$ ar $3$ nedalās. Tātad kasieris ir kļūdījies.


# <lo-sample/> LV.AMO.1979.4.4

Vai kvadrātu, kas sastāv no $4 \times 4$ rūtiņām, var sagriezt gabalos tā, lai izveidotos viena figūra

![](LV.AMO.1979.4.4.png){ width=30px }

un piecas figūras

?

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

Jā, var. Viens no iespējamiem veidiem parādīts $6.1.$ zīm.

![](LV.AMO.1979.4.4A.png){ width=70px }


# <lo-sample/> LV.AMO.1979.4.5

Atzīmēt plaknē sešus punktus tā, lai būtu iespējams novilkt $12$ nogriežņus, kuru galapunkti ir atzīmētajos punktos un kuriem nav citu kopīgu punktu kā galapunkti.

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

Viens no iespējamajiem punktu izvietojumiem parādīts $6.2.$ zīm.

![](LV.AMO.1979.4.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1979.5.1

Atrisināt vienādojumu

$$4-(3-(2-3(2-x)))=2x.$$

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

$x=3$.


# <lo-sample/> LV.AMO.1979.5.2

Noskaidrot, kuri no skaitļiem $42171$, $68975$, $683$, $1010101$ ir pirmskaitļi, kuri nav.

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

$42171$ nav pirmskaitlis, jo tas dalās ar $3$ (tā ciparu summa dalās ar $3$); $68975$ nav pirmskaitlis, jo tas dalās ar $5$; $1010101$ nav pirmskaitlis, jo tas dalās ar $101$.

Skaitlis $683$ ir pirmskaitlis; pārbaudām, ka tas nedalās ar $2$, $3$, $5$, $7$, $11$, $13$, $17$, $19$, $23$; t.i., ar visiem pirmskaitļiem no $2$ līdz $23$. Ja šis skaitlis dalītos ar kādu pirmskaitli $p$, kas lielāks par $23$ (tātad ne mazāks kā $29$), tad tam būtu arī dalītājs $q=\frac{683}{p}<\frac{841}{29}=29$, bet tādu šim skaitlim nav.


# <lo-sample/> LV.AMO.1979.5.3

Koordinātu plaknē atzīmēti punkti $A(0;0)$, $B(0;1)$, $C(0;2)$, $D(1;0)$, $E(1;1)$, $F(1;2)$, $G(2;0)$, $H(2;1)$, $I(2;2)$. Katram nogrieznim, kas savieno divus no šiem punktiem, konstruēts viduspunkts. Cik dažādu viduspunktu ir konstruēti?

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

Visi 6.3. zīm. atzīmētie punkti ir aplūkojamo nogriežņu viduspunkti. Citu punktu nav. Tātad to skaits ir $21$.

![](LV.AMO.1979.5.3A.png){ width=150px }


# <lo-sample/> LV.AMO.1979.5.4

Attēlot koordinātu plaknē punktu kopu $M$, kas sastāv no $20$ punktiem un apmierina šādas īpašības:

**(A)** $M \cup M_1$ sastāv no $24$ punktiem; šeit $M_1$ ir punktu kopa, kas iegūta, paralēli pārnesot kopu $M$ par $1$ vienību pa labi;

**(B)** $M \cup M_2$ sastāv no $25$ punktiem; šeit $M_2$ ir punktu kopa, kas iegūta, paralēli pārnesot kopu $M$ par $1$ vienību uz augšu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Šāda kopa varētu būt, piemēram, visu tādu punktu $(x,y)$ kopa, kur $0 \leq x \leq 4$ un $0 \leq y \leq 3$; $x$ un $y$ - veseli skaitļi.


# <lo-sample/> LV.AMO.1979.5.5

Futbolkomandā ir $11$ spēlētāju. Trijiem no tiem ir uzvārds Alksnis, četriem Bērziņš, diviem Dimants un diviem Egle. Četriem ir vārds Andris, trim Bruno, trim Didzis un vienam Ervīns. Vārtsargu sauc Didzis Egle. Komandā nav divu spēlētāju, kam sakristu gan vārdi, gan uzvārdi. Kā sauc pārējos spēlētājus?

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

Komandā ir šādi spēlētāji: Andris Alksnis, Andris Bērziņš, Andris Dimants, Andris Egle, Bruno Alksnis, Bruno Bērziņš, Bruno Dimants, Didzis Alksnis, Didzis Bērziņš, Didzis Egle, Ervīns Bērziņš.


# <lo-sample/> LV.AMO.1979.6.1

Skolā zilacainu skolēnu skaits attiecas pret brūnacainu skolēnu skaitu kā $4:1$, bet zilacainu skolēnu skaits attiecas pret melnacainu skolēnu skaitu kā $8:1$. Skolēnu ar citu acu krāsu skolā nav. Vai iespējams, ka skolā ir $700$ skolēnu?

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

Apzīmēsim melnacaino skolēnu skaitu ar $x$. Tad zilacaino skolēnu skaits ir $8x$, bet brūnacaino skolēnu skaits ir $2x$. Iegūstam vienādojumu $8x+2x+x=700$. No šejienes $x=\frac{700}{11}=63\frac{7}{11}$, bet tā nevar būt, jo skolēnu skaits ir vesels skaitlis.


# <lo-sample/> LV.AMO.1979.6.2

Kvadrātā, kura izmēri ir $4 \times 4$ rūtiņas, iekrāsot $10$ rūtiņas tā, lai iekrāsotajai figūrai būtu simetrijas centrs. Vai iespējams šajā kvadrātā iekrāsot $11$ rūtiņas tā, lai iekrāsotajai figūrai būtu simetrijas centrs?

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

$10$ rūtiņas var iekrāsot, piemēram, tā kā parādīts $6.4.$ zīm.; $11$ rūtiņas tā iekrāsot nevar.

![](LV.AMO.1979.6.2A.png){ width=70px }


# <lo-sample/> LV.AMO.1979.6.3

Dota taisne $t$ un punkti $A$ un $B$ dažādās pusēs no tās. Izmantojot cirkuli un lineālu, konstruēt uz taisnes $t$ tādu punktu $C$, lai stari $CA$ un $CB$ veidotu vienādus leņķus ar taisni $t$.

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

Aplūkosim gadījumu, kad nogrieznis $AB$ nav perpendikulārs taisnei $t$ (pretējo gadījumu aplūkojiet patstāvīgi). Šajā gadījumā var uzkonstruēt divus tādus punktus $C$, kuriem izpildās uzdevuma nosacījumi.

$1)$ Pirmajā gadījumā punktu $C$ konstruējam kā nogriežņa $AB$ un taisnes $t$ krustpunktu.

$2)$ Otrajā gadījumā konstruējam punktu $A_1$, kas ir simetrisks punktam $A$ attiecībā pret taisni $t$. Punktu $C$ atrodam kā nogriežņa $A_1B$ un taisnes $t$ krustpunktu (ja punkti $A$ un $B$ atrodas vienādā attālumā no taisnes $t$, tad šis gadījums izpaliek).

Pierādiet, ka abos gadījumos izpildās prasītā leņķu vienādība.


# <lo-sample/> LV.AMO.1979.6.4

Ja dota $x$ vērtība, tad $x^5$ vērtību var aprēķināt, izmantojot četras reizināšanas: $x \cdot x=x^2$, $x^2 \cdot x=x^3$, $x^3 \cdot x=x^4$, $x^4 \cdot x=x^5$. Tomēr to pašu var izdarīt, izmantojot tikai trīs reizināšanas: $x \cdot x=x^2$, $x^2 \cdot x^2=x^4$, $x^4 \cdot x=x^5$. Pacenšaties atrast pēc iespējas mazāku reizināšanu skaitu, ar kuru palīdzību var aprēķināt $x^{47}$, ja dota $x$ vērtība. (Aizliegts lietot dalīšanas un kāpināšanas operācijas.)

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

Parādīsim, kā $x^{47}$ var aprēķināt, izmantojot $8$ reizināšanas.

$1)\ x \cdot x=x^2,$ $2)\ x \cdot x^2=x^3,$ $3)\ x^3 \cdot x^2=x^5,$ $4)\ x^5 \cdot x^5=x^{10},$

$5)\ x^{10} \cdot x^{10}=x^{20},$ $6)\ x^{20} \cdot x^3=x^{23},$ $7)\ x^{23} \cdot x^{23}=x^{46},$ $8)\ x^{46} \cdot x=x^{47}.$


# <lo-sample/> LV.AMO.1979.6.5

Uzrakstīt skaitļus $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$ rindā tādā kārtībā, lai nekādu divu uzrakstīto skaitļu $a$ un $b$ summas puse nebūtu vienāda ne ar vienu skaitli, kas rindā uzrakstīts starp $a$ un $b$.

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

Skaitļus var uzrakstīt, piemēram, šādā kārtībā: $1$, $5$, $3$, $7$, $2$, $6$, $4$, $8$.


# <lo-sample/> LV.AMO.1979.7.1

Atrisināt nevienādību $\frac{x-1}{x-3}\geq 0$.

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

$x\in(-\infty,1]\cup(3,\infty)$.


# <lo-sample/> LV.AMO.1979.7.2

Četrstūra diagonāļu garumi ir $8$ un $10$ cm. Kāds ir lielākais iespējamais šī četrstūra laukums?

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

Novērtēsim četrstūra $ABCD$ laukumu (skat. 6.5. zīm.).

$$S_{ABCD}=S_{ABD}+S_{BCD}=\frac{1}{2}BD\cdot h_1+\frac{1}{2}BD\cdot h_2=\frac{1}{2}BD\cdot(h_1+h_2)\leq$$

$$\frac{1}{2}BD\cdot(AO+OC)=\frac{1}{2}BD\cdot AC=40\ \text{cm}^2.$$

Vienādība izpildās, ja $BD\perp AC$.


# <lo-sample/> LV.AMO.1979.7.3

**(A)** Uz divām trijstūra malām kā uz diametriem konstruētas riņķa līnijas. Pierādīt, ka nav neviena trijstūra punkta, kas atrastos ārpus abām riņķa līnijām;

**(B)** uz katras četrstūra malas kā uz diametra konstruēta riņķa līnija. Pierādīt, ka nav neviena četrstūra punkta, kas atrastos ārpus visām četrām riņķa līnijām;

**(C)** vai līdzīgu apgalvojumu var pierādīt par jebkuru piecstūri?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim, ka riņķa līnijas konstruētas uz trijstūra $ABC$ malām $AB$ un $AC$. Novilksim augstumu $AH$. Tad trijstūri $AHB$ un $AHC$ pārklāj trijstūri $ABC$. Punkts $H$ pieder abām riņķa līnijām (teorēma par ievilkto leņķi), tātad divi dotie riņķi pārklāj trijstūrus $AHB$ un $AHC$, tātad arī trijstūri $ABC$.

**(B)** Sadalīsim četrstūri ar diagonāli divos trijstūros. Tagad apgalvojums seko no uzdevuma **(A)** punkta, jo katru no trijstūriem pārklāj atbilstošie divi riņķi.

**(C)** Nē, tas neizpildās, piemēram, regulāram piecstūrim.


# <lo-sample/> LV.AMO.1979.7.4

Pierādīt identitāti:

$$\frac{2}{x^2-1}+\frac{4}{x^2-4}+\frac{6}{x^2-9}+\cdots+\frac{20}{x^2-100}=$$

$$11\left(\frac{1}{(x-1)(x+10)}+\frac{1}{(x-2)(x+9)}+\cdots+\frac{1}{(x-10)(x+1)}\right)$$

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

Ievērosim, ka pierādāmās identitātes kreisā puse ir vienāda ar

$$\left(\frac{1}{x-1}-\frac{1}{x+1}\right)+\left(\frac{1}{x-2}-\frac{1}{x+2}\right)+\cdots+\left(\frac{1}{x-10}-\frac{1}{x+10}\right),$$

bet labā ar

$$\left(\frac{1}{x-1}-\frac{1}{x+10}\right)+\left(\frac{1}{x-2}-\frac{1}{x+9}\right)+\cdots+\left(\frac{1}{x-10}-\frac{1}{x+1}\right).$$

Redzam, ka tās sastāv no vieniem un tiem pašiem saskaitāmajiem; tātad tās ir vienādas.


# <lo-sample/> LV.AMO.1979.7.5

No vesela pozitīva četrciparu skaitļa atņēma tā ciparu summu, no rezultāta atkal atņēma šī skaitļa ciparu summu, no iegūtā rezultāta - tāpat, utt. Pierādīt, ka pēc $1000$ atņemšanām iegūstam $0$.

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

Apgalvojums būs pierādīts, ja mēs pierādīsim, ka ne vēlāk kā pēc $999$ atņemšanām iegūsim viencipara skaitli. Ievērosim, ka, atņemot no skaitļa, kam ir vairāk par vienu ciparu, tā ciparu summu, šī skaitļa pilno desmitu skaits samazinās. Tiešām, mēs atņemam skaitļa pēdējo ciparu un vēl kādu pozitīvu skaitli. Tā kā sākotnējā skaitļa pilno desmitu skaits nepārsniedz $999$, tad apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1979.8.1

Ģeometriskās progresijas trešais loceklis ir $24$, septītais loceklis ir $384$, bet ceturtā un piektā locekļa summa ir $48$. Aprēķināt progresijas astoto locekli.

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

Apzīmēsim progresijas pirmo locekli ar $a$, bet kvocientu ar $q$. Pēc dotā $aq^2=24$, $aq^6=384$. Izdalot otro vienādību ar pirmo, iegūstam $q^4=16$, $q=\pm 2$.

Ja $q=2$, tad $a=6$, $a_4=48$, $a_5=96$, un $a_4+a_5\neq 48$; šī $q$ vērtība neder.

Ja $q=-2$, tad $a=6$, $a_4=-48$, $a_5=96$, un $a_4+a_5=48$; tātad $q=-2$ der, un progresijas astotais loceklis ir $-768$.


# <lo-sample/> LV.AMO.1979.8.2

Attēlot koordinātu plaknē $Oxy$ to punktu $(x,y)$ kopu, kas apmierina nevienādību $(x+1-y)(x+1+y)(x-1+y)>0$.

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

Ar $t_1$, $t_2$ un $t_3$ apzīmēsim taisnes, kuru vienādojumi ir attiecīgi $x+1-y=0$, $x+1+y=0$ un $x-1+y=0$. Tās sadala koordinātu plakni sešos apgabalos. Katrā no apgabaliem izteiksmju $x+1-y$, $x+1+y$ un $x-1+y$ zīmes nemainās, tāpēc prasītā nevienādība vai nu izpildās visā apgabalā, vai neizpildās tajā. Pārbaudot pa vienam punktam no katra apgabala, atrodam vajadzīgos. Tie ir 6.6. zīmējumā iesvītrotie apgabali.

![](LV.AMO.1979.8.2A.png){ width=300px }


# <lo-sample/> LV.AMO.1979.8.3

Funkcijas $y=x^2$ grafiku krusto divas paralēlas taisnes. Pirmā taisne krusto parabolu punktos $M$ un $N$, otrā - punktos $K$ un $L$. Pierādīt, ka taisne, kas iet caur nogriežņu $MN$ un $KL$ viduspunktiem, ir perpendikulāra $Ox$ asij.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja taisne $y=kx+b$ krusto parabolu $y=x^2$ punktos $M$ un $N$, tad krustpunktu abscisas $x_M$ un $x_N$ atrod no vienādojuma $x^2=kx+b$, jeb $x^2-kx-b=0$. Nogriežņa $MN$ viduspunkta abscisa ir $\frac{x_M+x_N}{2}=\frac{k}{2}$ (pēc Vjeta teorēmas), tātad nav atkarīga no koeficienta $b$. Tā kā paralēlu taišņu vienādojumi $y=kx+b_1$ un $y=kx+b_2$ atšķiras tikai ar brīvo locekli, tad abu nogriežņu $MN$ un $KL$ viduspunktu abscisas ir vienādas, un taisne, kas iet caur šiem punktiem ir perpendikulāra $Ox$ asij.


# <lo-sample/> LV.AMO.1979.8.4

Pierādīt, ka $31^{11}<17^{14}$.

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

$31^{11}<32^{11}=2^{55}<2^{56}=16^{14}<17^{14}$.


# <lo-sample/> LV.AMO.1979.8.5

Dots, ka $AEFB$, $BFGC$, $CGHD$ ir kvadrāti (skat. 4. zīm.). Pierādīt, ka $\angle AGE+\angle AHE=45^{\circ}$.

![](LV.AMO.1979.8.5.png){ width=200px }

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

Apzīmēsim $\angle AGE=\alpha$, $\angle AHE=\beta$ (skat. 6.7. zīm.). Tad $0<\alpha<45^{\circ}$, $0<\beta<45^{\circ}$, $\operatorname{tg}\alpha=\frac{1}{2}$ un $\operatorname{tg}\beta=\frac{1}{3}$; tātad $\operatorname{tg}(\alpha+\beta)=\frac{\operatorname{tg}\alpha+\operatorname{tg}\beta}{1-\operatorname{tg}\alpha\operatorname{tg}\beta}=1$. Tā kā $0<\alpha+\beta<90^{\circ}$, tad $\alpha+\beta=45^{\circ}$.

![](LV.AMO.1979.8.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1979.9.1

Skaitļu virknē $(x_n)$ pirmais loceklis $x_1=\frac{1}{1979}$, bet katru nākamo locekli aprēķina pēc formulas $x_{n+1}=x_n-x_n^2$, ja $n\geq 1$. Pierādīt, ka

**(A)** $(x_n)$ ir dilstoša virkne;

**(B)** visi tās locekļi ir pozitīvi;

**(C)** eksistē $\lim_{n\to\infty}x_n$; aprēķināt $\lim_{n\to\infty}x_n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveExistence,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

(1) Pierādīsim, ka neviens virknes loceklis nav $1$.

Pirmais loceklis $x_1$ nav $1$. Ja $x_{k+1}=x_k-x_k^2=1$, tad $x_k$ ir kvadrātvienādojuma $x^2-x+1=0$ sakne, bet šim vienādojumam nav sakņu.

(2) Neviens virknes loceklis nav $0$.

$x_1$ nav $0$. Pieņemsim, ka $x_{k+1}$ ir <u>pirmais</u> loceklis, kas ir vienāds ar $0$. Tad $x_{k+1}=x_k(1-x_k)=0$. Tā kā $x_k\neq 0$, tad $x_k=1$, bet tas ir pretrunā ar (1).

(3) Dotā virkne ir dilstoša.

Tā kā $x_k\neq 0$, tad $x_{k+1}=x_k-x_k^2<x_k$.

(4) Visi virknes locekļi ir pozitīvi.

Jau pierādīts, ka neviens virknes loceklis nav $0$. Pieņemsim, ka $x_k$ ir <u>pirmais</u> negatīvais virknes loceklis; tad $k>1$ un $x_{k-1}>0$. Tā kā dotā virkne ir dilstoša, tad $0<x_{k-1}<x_1<1$. Taču tādā gadījumā $x_k=x_{k-1}(1-x_{k-1})>0$, un iegūta pretruna.

(5) Tā kā dotā virkne ir dilstoša un ierobežota no apakšas, tad tai eksistē robeža pēc Veijerštrassa teorēmas.

(6) Apzīmēsim $\lim_{n\to\infty}x_n=c$; tad
$$c=\lim_{n\to\infty}x_{n+1}=\lim_{n\to\infty}(x_n-x_n^2)=c-c^2,\quad c^2=0,\quad c=0.$$


# <lo-sample/> LV.AMO.1979.9.2

Konstruēt kuba šķēlumu ar plakni, kas iet caur trim dotajiem punktiem uz kuba šķautnēm (skat. 5. zīm.).

![](LV.AMO.1979.9.2.png){ width=150px }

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

Konstrukcijas gaita (skat. 6.8. zīm.).

1) Atrodam taišņu $AN$ un $EH$ krustpunktu $K$.

2) Atrodam taišņu $KM$ un $HG$ krustpunktu $L$.

3) Caur $M$ velkam taisni paralēli $AN$ līdz krustpunktam $S$ ar taisni $BF$.

Piecstūris $ASMLN$ ir meklējamais šķēlums.

![](LV.AMO.1979.9.2A.png){ width=300px }


# <lo-sample/> LV.AMO.1979.9.3

Apskatām taisni $t$, kas pieskaras funkcijas $y=\frac{1}{x}$ grafikam punktā $M$ ($M$ atrodas I kvadrantā). Pieņemsim, ka $t$ krusto koordinātu asis punktos $A$ un $B$. Pierādīt, ka $MA=MB$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim punkta $M$ koordinātes ar $x_0$ un $y_0$; $y_0=\frac{1}{x_0}$. Pieskares $t$ vienādojums ir $y-y_0=y'(x_0)(x-x_0)$, jeb $y-\frac{1}{x_0}=-\frac{1}{x_0^2}(x-x_0)$. Pieskares krustpunktu ar asi $Ox$ atrod, ievietojot pieskares vienādojumā $y=0$. Iegūstam $x=2x_0$. Tātad punkta $B$ koordinātes ir $(2x_0,\ 0)$. Līdzīgi, ievietojot vienādojumā $x=0$, atrodam punkta $A$ koordinātes $(0,\ \frac{2}{x_0})$. Tātad $\overline{AM}=\overline{MB}=\left(x_0,\ -\frac{1}{x_0}\right)$, un, protams, nogriežņi $AM$ un $MB$ ir vienādi.


# <lo-sample/> LV.AMO.1979.9.4

Kā zināms, lai noskaidrotu, vai skaitlis $N$ dalās ar $3$ vai ar $9$, nav svarīga skaitļa $N$ ciparu kārtība, bet tikai šo ciparu summa. Vai ir vēl kādi citi naturāli skaitļi bez $3$ un $9$, dalīšanās ar kuriem nav atkarīga no dalāmā ciparu kārtības? Kādi tie ir?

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

Pieņemsim, ka $M$ ir tāds skaitlis, dalīšanās ar kuru nav atkarīga no dalāmā ciparu kārtības.

1) $M$ nedalās ar $2$. Starp skaitļiem $Mk$ var atrast skaitli, kura pirmais cipars ir $1$. Pārliekot to uz skaitļa beigām, iegūsim skaitli, kurš nedalās ar $2$, tātad nedalās ar $M$; skaitlim $M$ prasītā īpašība neizpildās.

Pareizinot nepāra skaitli ar $k$ var iegūt skaitli $kM$, kura pēdējais cipars ir $1$ (pārbaudiet to). Skaitlis $10k\cdot M=\overline{a_1a_2\ldots a_n10}$ dalās ar $M$. Tātad arī skaitlim $\overline{a_1a_2\ldots a_n01}$ jādalās ar $M$. Arī šo skaitļu starpībai - skaitlim $9$ ir jādalās ar $M$. Tātad $M$ var būt $9$, $3$ vai $1$.


# <lo-sample/> LV.AMO.1979.9.5

Apskatām rūtiņu lapu. Rūtiņas malas garums ir $1$. Atrast minimālo perimetru izliektam $32$-stūrim, kura virsotnes atrodas rūtiņu virsotnēs.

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

Apskatīsim jebkuru izliektu $32$-stūri $A_1A_2\ldots A_{32}$, kura virsotnes atrodas rūtiņu virsotnēs. Aplūkosim vektorus $\overline{A_1A_2}$, $\overline{A_2A_3}$, $\ldots$, $\overline{A_{31}A_{32}}$, $\overline{A_{32}A_1}$. Tā kā apskatāmais daudzstūris ir izliekts, tad visi šie vektori ir dažādi, un starp tiem nav paralēlu vienādi vērstu vektoru. Atliksim visus šos vektorus no vienas rūtiņas virsotnes $O$; to galapunktiem jānonāk atšķirīgās virsotnēs. 6.9. zīm. parādīts, kādiem jābūt šiem vektoriem, lai to garumu summa būtu vismazākā (izmantoti visi īsākie vektori). To garumu summa, un tātad minimālais $32$-stūra perimetrs ir $4+4\sqrt{2}+8(\sqrt{5}+\sqrt{10}+\sqrt{13})$. Ievērosim, ka šo vektoru summa ir $0$. tātad tie kalpo par izliekta $32$-stūra malu vektoriem.

![](LV.AMO.1979.9.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1979.10.1

Pierādīt identitāti $\cos^2 x-\cos^2 2x-\cos^2 3x+\cos^2 4x=-2\sin x\sin 2x\cos 5x$.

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

$$\cos^2 x-\cos^2 2x-\cos^2 3x+\cos^2 4x=$$

$$\frac{1+\cos 2x}{2}-\frac{1+\cos 4x}{2}-\frac{1+\cos 6x}{2}+\frac{1+\cos 8x}{2}=$$

$$\frac{1}{2}(\cos 2x+\cos 8x)-\frac{1}{2}(\cos 4x+\cos 6x)=$$

$$\cos 5x(\cos 3x-\cos x)=-2\sin x\cdot\sin 2x\cdot\cos 5x.$$


# <lo-sample/> LV.AMO.1979.10.2

Kvadrāta malas garums ir $1$. Konstruēti četri riņķi ar centriem kvadrāta virsotnēs un rādiusu garumiem $1$. Aprēķināt šo riņķu kopējās daļas laukumu.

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

Meklējamais laukums ir $\frac{\pi}{3}+1-\sqrt{3}$.


# <lo-sample/> LV.AMO.1979.10.3

Dots, ka $\cos x=y$ un $\cos y=x$. Pierādīt, ka

**(A)** $x>0$ un $y>0$;

**(B)** $x=y$.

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

**(A)** Tā kā $-1\leq \cos x\leq 1$, tad $-1\leq y\leq 1$, un $x=\cos y>0$. Līdzīgi pierāda, ka $y>0$.

**(B)** Tātad esam pierādījuši, ka $0<x\leq 1$ un $0<y\leq 1$. Pieņemsim pretējo, ka $x\neq y$, piemēram, $x>y$. Tad $x-y=\cos x-\cos y=2\sin\frac{x+y}{2}\sin\frac{x-y}{2}$, jeb

$$\frac{\sin\frac{x-y}{2}}{\frac{x-y}{2}}=\frac{1}{\sin\frac{x+y}{2}}>1,$$

bet tas ir pretrunā ar zināmo nevienādību $\sin x\leq x$, ja $x\geq 0$. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1979.10.4

Viena trijstūra piramīda atrodas otras iekšpusē. Vai iekšējās piramīdas šķautņu garumu summa vienmēr ir mazāka nekā ārējās piramīdas šķautņu garumu summa?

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

Nē, ne vienmēr. Izvēlēsimies regulāru ārējo piramīdu $ABCD$, kuras pamata malas $AB$, $AC$, $BC$ ir ļoti mazas salīdzinot ar sānu šķautnēm. Punktu $M$ izvēlēsimies uz šķautnes $CD$ ļoti tuvu punktam $D$. Tad iekšējās piramīdas $ABMD$ šķautņu garumu summa būs lielāka par ārējās piramīdas $ABCD$ šķautņu garumu summu.


# <lo-sample/> LV.AMO.1979.10.5

Kādā valstī ir vairākas pilsētas. Katra pilsēta savienota ar dažām citām ar abpusējiem aviosakariem (ja ir reiss no $A$ uz $B$, tad ir arī reiss no $B$ uz $A$). Turklāt

**(A)** no katras pilsētas bez pārsēšanās var aizlidot ne vairāk kā uz trim citām pilsētām;

**(B)** no katras pilsētas uz katru var aizlidot vai nu bez pārsēšanās, vai izdarot vienu pārsēšanos.

Pierādīt, ka šajā valstī nav vairāk kā $10$ pilsētu. Vai var būt, ka tajā ir $10$ pilsētas?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkosim kādu pilsētu $A$. Ir ne vairāk kā $3$ pilsētas, uz kurām no $A$ var aizlidot bez pārsēšanās. Noskaidrosim, cik var būt tādu pilsētu, uz kurām no $A$ var aizlidot ar vienu pārsēšanos. Tādu ir ne vairāk kā $3\cdot 2=6$, jo no katras pilsētas, kurās mēs ielidojam no $A$ ne vairāk kā $2$ reisi ved uz citām pilsētām (viens reiss ved uz $A$). Tātad kopējais pilsētu skaits valstī nepārsniedz $1+3+6=10$. Zīmējumā 6.10. redzams, ka valstī var būt $10$ pilsētas tā, lai uzdevuma nosacījumi izpildītos.

![](LV.AMO.1979.10.5A.png){ width=250px }


# <lo-sample/> LV.AMO.1979.11.1

Atrisināt vienādojumu $\sin^4 x+\sin^4 2x+\sin^4 3x=\cos^4 x+\cos^4 2x+\cos^4 3x$.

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

Pakāpeniski pārveidojot vienādojumu, iegūstam

$$\cos^4 x-\sin^4 x+\cos^4 2x-\sin^4 2x+\cos^4 3x-\sin^4 3x=0,$$

$$(\cos^2 x-\sin^2 x)(\cos^2 x+\sin^2 x)+(\cos^2 2x-\sin^2 2x)(\cos^2 2x+\sin^2 2x)+$$

$$(\cos^2 3x-\sin^2 3x)(\cos^2 3x+\sin^2 3x)=0,$$

$$\cos 2x+\cos 4x+\cos 6x=0,\quad \cos 4x(2\cos 2x+1)=0.$$

$x=\pi/8+\pi \cdot n/4,\ n \in Z;\quad x=\pm 2\pi/3+2\pi n,\ n \in Z$.


# <lo-sample/> LV.AMO.1979.11.2

Atrisināt vienādojumu $x^2=2^x$, ja $x>0$. Cik tam ir atrisinājumu, ja $x \leq 0$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vienādojumam ir divi atrisinājumi $x=2$ un $x=4$, ja $x>0$, un viens atrisinājums, ja $x \leq 0$.


# <lo-sample/> LV.AMO.1979.11.3

Dota rūtiņu papīra lapa, kuras rūtiņas malas garums ir $1$. Aplūkojam trijstūri, kura virsotnes atrodas rūtiņu virsotnēs.

**(A)** Vai šī trijstūra laukums var būt $4\frac{1}{3}$?

**(B)** Kāds ir mazākais iespējamais šāda trijstūra laukums?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katru trijstūri, kura virsotnes atrodas rūtiņu virsotnēs, var iekļaut mazākajā taisnstūrī, kura malas iet pa rūtiņu līnijām. Visos gadījumos trijstūra laukums ir starpība starp taisnstūra laukumu (veselu skaitli) un vairāku taisnleņķa trijstūru laukumiem, kuru katetes iet pa rūtiņu līnijām un kuru garumi ir veseli skaitļi. Šādu trijstūru laukumi ir veseli skaitļi, dalīti ar $2$. Tātad arī aplūkojamā trijstūra laukums ir vesels skaitlis, dalīts ar $2$, un tas nevar būt vienāds ar $4\frac{1}{3}$. Mazākais tāda trijstūra laukums var būt $\frac{1}{2}$, un šādu trijstūri ir viegli konstruēt.


# <lo-sample/> LV.AMO.1979.11.4

Naturāliem skaitļiem $a_1,\ a_2,\ldots,\ a_n$ pa pāriem nav kopīgu dalītāju, kas lielāki nekā $1$; visi skaitļi $a_1,\ a_2,\ldots,\ a_n$ ir lielāki par $1$ un mazāki par $(2n-1)^2$. Pierādīt, ka vismaz viens no tiem ir pirmskaitlis.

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

Pieņemsim pretējo, ka neviens no skaitļiem $a_1,\ a_2,\ldots,\ a_n$ nav pirmskaitlis. Tad katrs no šiem skaitļiem satur vismaz $2$ pirmreizinātājus (varbūt arī vienādus), turklāt atšķirīgi skaitļi satur atšķirīgus pirmreizinātājus. Katram skaitlim $a_i$ piekārtosim tā mazāko pirmreizinātāju $b_i$. Tad $b_i^2 \leq a_i$, tātad $b_i<2n-1$, un visi pirmskaitļi $b_i$ ir dažādi. Taču ir ne vairāk kā $n-1$ pirmskaitļu, kas mazāki par $2n-1$, jo visi pirmskaitļi, izņemot $2$, ir nepāra skaitļi. Iegūta pretruna, kas pierāda, ka uzdevuma apgalvojums ir patiess.


# <lo-sample/> LV.AMO.1979.11.5

Trijstūra piramīdas iekšpusē ņemts punkts $O$. Caur $O$ paralēli katrai piramīdas šķautnei vilkta taisne. Aplūkosim šo taišņu nogriežņus, kas atrodas piramīdas iekšpusē un katra šāda nogriežņa garuma attiecību pret tam paralēlās šķautnes garumu. Pierādīt, ka visu sešu šādu attiecību summa ir $3$.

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

Izmantojot līdzīgus trijstūrus vispirms pierādiet uzdevuma analogu plaknē.

Dots trijstūris ar malu garumiem $a,\ b,\ c$. Caur punktu $O$ tā iekšpusē novilktas taisnes paralēli trijstūra malām. Šo taišņu nogriežņu garumus trijstūra iekšpusē apzīmēsim ar $l_a,\ l_b,\ l_c$. Pierādīt, ka $\frac{l_a}{a}+\frac{l_b}{b}+\frac{l_c}{c}=2$.
