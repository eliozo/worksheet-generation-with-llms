# <lo-sample/> LV.AMO.1987.4.1

Uzzīmēt piemēru, kas parāda, ka taisne var sadalīt astoņstūri

**(A)** $2$ daļās;

**(B)** $3$ daļās;

**(C)** $4$ daļās;

**(D)** $5$ daļās.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionType:D: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atrisinājumi parādīti 14.1. zīmējumā.

![](LV.AMO.1987.4.1A.png){ width=450px }


# <lo-sample/> LV.AMO.1987.4.2

Cik ir tādu divciparu skaitļu, kas nesatur ne ciparu $0$, ne ciparu $9$? Atrast visu šādu skaitļu summu.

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

Tā kā katru ciparu var izvēlēties $8$ veidos, tad šādu skaitļu ir $64$. Tos var sadalīt pa pāriem tā, ka katrā pārī skaitļu summa ir $99$. Tātad visu šādu skaitļu summa ir $99 \cdot 32 = 3168$.


# <lo-sample/> LV.AMO.1987.4.3

Naturāla skaitļa $n$ pierakstā ir tikai cipari $0$, $1$ un $2$, turklāt vieninieku ir par $1$ vairāk nekā divnieku. Pierādīt, ka $n + 198619871988$ nedalās ar $6$.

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

Skaitlis $198619871988$ dalās ar $3$, bet skaitlis $n$ ar $3$ nedalās, jo tā ciparu summa ir $2k + (k + 1) = 3k + 1$. Tas nozīmē, ka skaitlis $n + 198619871988$ nedalās ar $3$; tātad nedalās arī ar $6$.


# <lo-sample/> LV.AMO.1987.4.4

Pa Ziedu pilsētas telegrāfu var noraidīt 30. zīmējumā attēlotās zīmes. Pārraidot skaitlisku vienādību, vienā zīmē tika pieļauta kļūda un tika pārraidīta vienādība $9 \cdot 5 + 1038 = 1983$. Kādu vienādību patiesībā vajadzēja pārraidīt?

![](LV.AMO.1987.4.4.png){ width=200px }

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

Vajadzēja pārraidīt vienādību $945 + 1038 = 1983$.


# <lo-sample/> LV.AMO.1987.4.5

Kvadrāts sastāv no $7 \times 7$ rūtiņām. Tās visas sākumā ir baltas. Kāds vismazākais daudzums rūtiņu jānokrāso melnas tā, lai katra 31. zīmējumā attēlotā figūra, lai kā tā arī būtu novietota kvadrāta iekšpusē, saturētu vismaz vienu melnu rūtiņu?

![](LV.AMO.1987.4.5.png){ width=70px }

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

Kvadrātā $7 \times 7$ var novietot $12$ taisnstūrus $1 \times 4$ bez kopīgiem kvadrātiņiem (parādiet kā!). Tātad jānokrāso vismaz $12$ rūtiņas. Tas, ka ar $12$ rūtiņām pietiek, parādīts 14.2. zīmējumā.

![](LV.AMO.1987.4.5A.png){ width=100px }


# <lo-sample/> LV.AMO.1987.5.1

Tabulā ir $2$ rindiņas un $5$ kolonnas (32.zīm.). Katrā rindiņā jāieraksta skaitļi no $1$ līdz $5$ (katrā rūtiņā - citu skaitli) tā, lai ierakstīto skaitļu starpības visās kolonnās būtu dažādas (dažādu skaitļu starpību atrod, no lielākā skaitļa atņemot mazāko).

Vai to var izdarīt?

Vai līdzīgu uzdevumu var atrisināt tabulai ar $2$ rindiņām un $10$ kolonnām?

![](LV.AMO.1987.5.1.png){ width=80px }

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

To var izdarīt šādi:

![](LV.AMO.1987.5.1A.png){ width=100px }

Ar $10$ kolonnām šādu tabulu sastādīt nevar. Starpībām būtu jāpieņem visas vērtības no $0$ līdz $9$; to summa ir $45$, bet šai summai ir jābūt pāra skaitlim. Pamatojiet to!


# <lo-sample/> LV.AMO.1987.5.2

Pa apli uzrakstīti $1987$ skaitļi. Katru skaitli pareizināja ar tam sekojošu pulksteņa rādītāju kustības virzienā. Vai var gadīties, ka

**(A)** no iegūtajiem reizinājumiem tieši $994$ ir pozitīvi un tieši $993$ - negatīvi;

**(B)** no iegūtajiem reizinājumiem tieši $1001$ ir pozitīvi un tieši $986$ - negatīvi?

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

Ejot pa riņķi, skaitīsim cik reizes mainās skaitļa zīme. Tā mainās, ja reizinājums ir negatīvs. Apejot riņķi, pirmā skaitļa zīme nemainījās, tāpēc zīmju maiņu skaits ir pāra skaitlis. Tas nozīmē, ka negatīvo reizinājumu skaits nevar būt $993$. Tas var būt $986$; piemēram, uzrakstot pa riņķi skaitļus $+1$, $-1$, $+1$, $-1$, $\ldots$, $+1$ (kopā $987$ skaitļi) un pārējos $+1$.


# <lo-sample/> LV.AMO.1987.5.3

Istabā vienmērīgi nosēžas putekļi - katru diennakti $1$ g. Mazgājot grīdu, putekļu daudzums samazinās par $90\%$, bet slaukot par $50\%$. Grīdu mazgā reizi nedēļā. Minimāli cik reižu nedēļā grīda jāslauka, lai nevienu brīdi uz grīdas nebūtu vairāk par $4$ g putekļu? Pirmās nedēļas sākumā istaba ir tīra.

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

Tas jādara $2$ reizes nedēļā.


# <lo-sample/> LV.AMO.1987.5.4

Vai var uzcelt mūra sienu astoņstūra formā un ārpus tās nostādīt sargkareivi tā, lai viņš nevienu no astoņiem taisnajiem sienas posmiem neredzētu pilnībā?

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

Jā, var (skat. 14.3. zīm.).

![](LV.AMO.1987.5.4A.png){ width=200px }


# <lo-sample/> LV.AMO.1987.5.5

Karalim ir $33$ bruņinieki; katru vakaru karalis sūta sardzē $9$ vai $10$ no tiem (pēc savas izvēles). Kāds ir mazākais vakaru skaits, pēc kura var gadīties, ka visi bruņinieki devušies sardzē vienādu reižu skaitu?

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

Ja katrs bruņinieks sardzē bijis $k$ reizes, $m$ reizes tie sūtīti pa $9$, bet $n$ reizes pa $10$, tad $33k=9m+10n$. Ja $k=1$, tad šādus skaitļus atrast nevar. Ja $k=2$, tad $m=4$ un $n=3$. Tātad mazākais iespējamais vakaru skaits ir $7$. To var izdarīt $7$ vakaros, nostādot bruņiniekus aplī un katru vakaru sūtot $10$ vai $9$ sekojošos pa apli bruņiniekus.


# <lo-sample/> LV.AMO.1987.6.1

Koordinātu plaknē konstruēti funkciju $y=ax+b$ un $y=cx+d$ grafiki (33. zīm.). Pierādīt, ka $(c-a)(b-d)>0$.

![](LV.AMO.1987.6.1.png){ width=250px }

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

No zīmējuma redzams, ka $c>a$ un $b>0>d$. Tātad $c-a>0$, $b-d>0$, un šo skaitļu reizinājums lielāks par $0$.


# <lo-sample/> LV.AMO.1987.6.2

Vai iespējams taisnstūri ar izmēriem sagriezt tādās figūrās, kāda attēlota 34. zīmējumā?

**(A)** $50 \times 51$ rūtiņas.

**(B)** $20 \times 20$ rūtiņas.

**(C)** $10 \times 10$ rūtiņas.

![](LV.AMO.1987.6.2.png){ width=60px }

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

**(B)** Var, sadalot kvadrātu $20 \times 20$ kvadrātos ar izmēriem $4 \times 4$. Katru kvadrātu $4 \times 4$ var sadalīt šādās figūrās.

**(C)** Nevar. Iekrāsosim kvadrātu $10 \times 10$ divās krāsās kā šaha galdiņu. Tad dotās figūras var iedalīt divās grupās: $n$ figūras, kas nosedz $3$ baltos lauciņus un $m$ figūras, kas nosedz $3$ melnos lauciņus. Iegūstam vienādības

$$\begin{cases}3n+m=50\\ n+3m=50\end{cases}$$

No šejienes seko, ka $n=m=12{,}5$, bet tā nevar būt, jo $n$ un $m$ ir veseli skaitļi.


# <lo-sample/> LV.AMO.1987.6.3

Vai var uzcelt mūra sienu sešstūra kontūra formā un tās iekšpusē nostādīt sargkareivi tā, lai viņš nevienu no sešiem taisnajiem sienas posmiem neredzētu pilnībā?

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

Jā, var; skat. 14.4. zīmējumu.

![](LV.AMO.1987.6.3A.png){ width=100px }


# <lo-sample/> LV.AMO.1987.6.4

Vai kvadrātu var sagriezt mazākos kvadrātos tā, lai starp griežot iegūtajiem kvadrātiem būtu tieši $5$ dažādi kvadrāti? Bet tieši $1987$ dažādi?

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

Jā, var. Ar indukciju var pierādīt, ka dažādo izmēru skaits var būt patvaļīgs naturāls skaitlis. Sadalīsim kvadrātu $n$ kvadrātos tā, lai mazāko kvadrātu skaits būtu lielāks par $1$.

Ja $n=1$, tad to izdarīt var, sadalot kvadrātu $4$ vienādos kvadrātos.

Pieņemsim, ka kvadrāts sadalīts kvadrātos, starp kuriem ir tieši $k$ dažādi un mazāko kvadrātu skaits ir lielāks par $1$. Tad, sadalot vienu mazāko kvadrātu $4$ vienādos kvadrātos, mēs iegūstam sadalījumu, kurā ir tieši $k+1$ dažādi kvadrāti, un mazāko kvadrātu skaits ir lielāks par $1$.


# <lo-sample/> LV.AMO.1987.6.5

Uz šaha galdiņa novietoti vairāki torņi tā, ka katrs neaizņemtais lauciņš ir pa sitienam vismaz vienam tornim. Pierādīt, ka daļu torņu var noņemt no galdiņa tā, ka uz tā paliek tikai $8$ torņi un arī tagad katrs neaizņemtais lauciņš ir pa sitienam vismaz vienam tornim. (piezīme: tos $8$ torņus, kas paliek uz galdiņa, aizliegts pārvietot uz citiem lauciņiem.)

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

Pierādīsim, ka torņi izvietoti tā, ka izpildās vismaz viena no šādām iespējām:

**(A)** katrā kolonnā ir tornis,

**(B)** katrā rindiņā ir tornis.

Tiešām, ja neizpildās abi punkti, tad atradīsies kolonna, kurā nav torņa, un rindiņa, kurā nav torņa. Tad šīs kolonnas un rindiņas krustpunktā būs lauciņš, kas nav apdraudēts, bet tā nevar būt.

Ja izpildās iespēja **(A)**, tad atstāsim pa vienam tornim katrā kolonnā; ja izpildās **(B)**, tad atstāsim pa vienam tornim katrā rindiņā.


# <lo-sample/> LV.AMO.1987.7.1

Atrisināt nevienādību $x(x+1)(x+2)>0$.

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

$x\in(-2,-1)\cup(0,\infty)$.


# <lo-sample/> LV.AMO.1987.7.2

Vai var uz skaitļu ass atzīmēt $3$ nogriežņus tā, ka katra nogriežņa garums ir pāra skaitlis, bet katru divu nogriežņu kopējās daļas garums - nepāra skaitlis?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, nevar. Apzīmēsim nogriežņu galapunktus ar $a_1$, $b_1$; $a_2$, $b_2$; $a_3$, $b_3$. Tā kā nogriežņu garumi ir pāra skaitļi, tad skaitļu $a_k$ un $b_k$ paritātes ir vienādas. Starp skaitļiem $a_1$, $a_2$, $a_3$ atradīsies divi vienādas paritātes skaitļi (piemēram, $a_1$ un $a_2$). Tad visu skaitļu $a_1$, $b_1$, $a_2$, $b_2$ paritātes ir vienādas, un šo divu nogriežņu kopīgās daļas garums ir pāra skaitlis.


# <lo-sample/> LV.AMO.1987.7.3

No $1987$ vienādiem kubiņiem jāsaliek taisnstūra paralēlskaldnis. Kubiņa izmēri ir $1\ \text{cm}\times 1\ \text{cm}\times 1\ \text{cm}$. Kādi var būt paralēlskaldņa izmēri?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā $1987$ ir pirmskaitlis, tad to var sadalīt trīs naturālu skaitļu reizinājumā tikai šādā veidā $1987=1\times 1\times 1987$. Tādi arī būs paralēlskaldņa izmēri.


# <lo-sample/> LV.AMO.1987.7.4

Sešciparu skaitļa $\overline{abcdef}$ ciparus pārlika citā kārtībā un ieguva skaitli $\overline{fdebca}$. Dotā un iegūtā skaitļu starpība dalās ar $271$. Pierādīt, ka $b=d$ un $c=e$.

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

Dots, ka $99999(a-f)+9900(b-d)+990(c-e)$ dalās ar $271$. Tā kā $99999$ dalās ar $271$, tad arī skaitlim $990(10(b-d)+(c-e))$ jādalās ar $271$. Tā kā $990$ un $271$ ir savstarpēji pirmskaitļi, tad $10(b-d)+(c-e)$ dalās ar $271$. Tā kā uzrakstītā izteiksme nepārsniedz $100$, tad $10(b-d)+(c-e)=0$; tas ir iespējams tikai, ja $b=d$ un $c=e$.


# <lo-sample/> LV.AMO.1987.7.5

Jānim ir $6$ atsvaru komplekts. Ar atsvariem no šī komplekta var līdzsvarot $a+1$ gramus, $a+2$ gramus, $a+3$ gramus, ... , $a+63$ gramus, kur $a$ - kaut kāds vesels skaitlis (atsvarus liek tikai uz viena svaru kausa). Atrast, cik sver Jāņa atsvari.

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

Jāņa atsvari sver $1$, $2$, $4$, $8$, $16$, $32$ gramus.


# <lo-sample/> LV.AMO.1987.8.1

Taisnleņķa trijstūrim apvilktās riņķa līnijas rādiuss ir $10$ cm, ievilktās riņķa līnijas rādiuss ir $2$ cm. Atrast trijstūra malu garumus.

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

No dotā seko, ka $a^2+b^2=c^2=400$ un $a+b-4=c=20$. Atrisinot šo vienādojumu sistēmu, iegūstam atbildes:

$a=12\pm 2\sqrt{14}$, $b=12\mp 2\sqrt{14}$.


# <lo-sample/> LV.AMO.1987.8.2

Dota bezgalīga aritmētiskā progresija $a_1$, $a_2$, $a_3$, ... . Zināms, ka $a_{113}+a_{161}>a_{120}+a_{153}$. Pierādīt, ka progresijā noteikti ir skaitlis, kas lielāks par $1987$.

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

No dotā seko, ka $a_1+112d+a_1+160d>a_1+119d+a_1+152d$; no tā izriet, ka $d>0$. Tāpēc progresija ir augošā, un tā satur patvaļīgi lielus locekļus.


# <lo-sample/> LV.AMO.1987.8.3

Izliektā piecstūrī novilktas visas diagonāles, kas sadala piecstūri $11$ daļās. Pierādīt, ka visu $11$ daļu laukumi nevar būt vienādi.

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

Pieņemsim pretējo, ka visi laukumi ir vienādi. Tad no vienādības $S_{ABC}=S_{ACD}$ seko, ka $BC=CD$, jo šo trijstūru augstumi ir vienādi (skat. $14.5.$ zīm.). Tātad $S_{BEC}=S_{CDE}$, jo vienādi ir šo trijstūru pamati ($BC$ un $CD$) un augstumi. Iegūstam $S_{BEC}=S_{CDE}<S_{CEFGD}$, bet tas ir pretrunā ar uzdevuma nosacījumiem. Apgalvojums pierādīts.

![](LV.AMO.1987.8.3A.png){ width=200px }


# <lo-sample/> LV.AMO.1987.8.4

Pierādīt, ka jebkurā izteiksmju sistēmā

$$\begin{cases} a_1x+b_1y+c_1\ast 0\\ a_2x+b_2y+c_2\ast 0\\ a_3x+b_3y+c_3\ast 0 \end{cases}$$

zvaigznītes var aizstāt ar "$>$" vai "$<$" zīmēm tā, lai iegūtajai nevienādību sistēmai nebūtu atrisinājuma ($a_1$, $a_2$, $a_3$, $b_1$, $b_2$, $b_3$, $c_1$, $c_2$, $c_3$ - skaitliski koeficienti).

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

Ģeometriski vienādojums $ax+by+c=0$ apraksta taisni koordinātu plaknē, bet nevienādība izpildās pusplaknē. Izvēloties nevienādības zīmi, mēs izvēlāmies vienu no pusplaknēm. Trīs taisnes sadala plakni augstākais $7$ daļās, bet iespējams zīmes nevienādībās izvēlēties $8$ veidos. Izvēloties zīmes tā, ka nevienādības neizpildās nevienā no sadalījuma apgabaliem, mēs iegūstam nevienādību sistēmu, kurai nav atrisinājumu.


# <lo-sample/> LV.AMO.1987.8.5

Uz tāfeles uzrakstīti veseli pozitīvi skaitļi no $1$ līdz $n$ ieskaitot. Divi spēlētāji pēc kārtas nodzēš pa vienam skaitlim, kamēr uz tāfeles paliek tikai divi skaitļi. Ja tiem ir kopējs dalītājs, kas lielāks par $1$, tad uzvar otrais spēlētājs; pretējā gadījumā uzvar pirmais spēlētājs. Kas uzvar, pareizi spēlējot, ja

**(A)** $n=1986$;

**(B)** $n=1987$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideWinner
* _questionType:B: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Uzvar otrais spēlētājs, dzēšot visu laiku nepāra skaitļus, izņemot $3$ un $9$. Ja pirmais nodzēš skaitli $3$ vai $9$, otrais spēlētājs nodzēš atlikušo no šiem skaitļiem. Beigās atliks vai nu divi pāra skaitļi, vai skaitļi $3$ un $9$. Abos gadījumos tie nav savstarpēji pirmskaitļi.

**(B)** Uzvar pirmais spēlētājs. Pirmajā gājienā viņš nodzēš skaitli $1$. bet pārējos skaitļus domās sadala pāros: $(2,\ 3)$, $(4,\ 5)$, ... ,$(1986,\ 1987)$. Tālāk, tiklīdz otrais spēlētājs nodzēš skaitli no kāda pāra, pirmais spēlētājs nodzēš otru šī pāra skaitli. Rezultātā pirmais spēlētājs panāks, ka atlikušie skaitļi ir no viena pāra, bet divi sekojoši skaitļi vienmēr ir savstarpēji pirmskaitļi.


# <lo-sample/> LV.AMO.1987.9.1

Atrisināt vienādojumu $\cos 2x=\sin x$.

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

Vienādojumu pārveidojam formā

$$2\sin^2 x+\sin x-1=0.$$

No šejienes $\sin x=-1$ vai $\sin x=\frac{1}{2}$. Abu vienādojumu atrisinājumus var apvienot un uzrakstīt formā $x=\frac{\pi}{6}+\frac{2\pi}{3}n$, $n \in Z$.


# <lo-sample/> LV.AMO.1987.9.2

Dots, ka $0<y<1$. Pierādīt, ka $y$ var izsacīt kā $10$ bezgalīgu decimāldaļu summu, katrai no kurām aiz komata ir tikai cipari $0$ un $7$ (varbūt arī tikai viens no tiem).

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

Skaitli $\frac{y}{7}$ izteiksim kā $9$ bezgalīgu decimāldaļu summu, katrai no kurām aiz komata ir tikai cipari $0$ vai $1$ (pamatojiet, ka to var izdarīt!). Tad, katru no šīm daļām pareizinot ar $7$, iegūsim prasītās daļas.


# <lo-sample/> LV.AMO.1987.9.3

Dots, ka $f(x)=\frac{x^2}{1+x^2}$. Aprēķināt summu

$$f\left(\frac{1}{100}\right)+f\left(\frac{2}{100}\right)+\ldots+f\left(\frac{99}{100}\right)+f\left(\frac{100}{100}\right)+f\left(\frac{100}{99}\right)+\ldots+f\left(\frac{100}{2}\right)+f\left(\frac{100}{1}\right).$$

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

Pārbaudām, ka $f\left(\frac{k}{100}\right)+f\left(\frac{100}{k}\right)=1$ un $f(1)=\frac{1}{2}$. Tāpēc meklējamā summa ir $99\frac{1}{2}$.


# <lo-sample/> LV.AMO.1987.9.4

Kāds mazākais daudzums tādu figūru, kas parādītas 35.zīmējumā, jāievieto kvadrātā $8 \times 8$ rūtiņas, lai tajā vairs nevarētu novietot nevienu tādu figūru bez pārklāšanās ar jau novietotajām? Figūru kontūras iet pa kvadrāta malām vai rūtiņu līnijām.

![](LV.AMO.1987.9.4.png){ width=60px }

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

Sadalīsim kvadrātu ar izmēriem $8 \times 8$ $16$ kvadrātos ar izmēriem $2 \times 2$. Katrā no šiem kvadrātiem jābūt aizņemtām vismaz $2$ rūtiņām (citādi šajā kvadrātā var ievietot stūrīti). Tātad kopā jābūt aizņemtām vismaz $32$ rūtiņām; tas nozīmē, ka jāievieto vismaz $11$ stūrīši (jo $10 \cdot 3<32$). Parādiet zīmējumā, ka ar $11$ stūrīšiem pietiek.


# <lo-sample/> LV.AMO.1987.9.5

Kvadrāts sastāv no $3 \times 3$ rūtiņām. Rūtiņās jāieraksta pa vienam veselam pozitīvam skaitlim (tiem visiem deviņiem ir jābūt dažādiem) tā, lai visās trijās rindiņās un visās trijās kolonnās ierakstīto skaitļu reizinājumi būtu vienādi.

**(A)** Pierādīt, ka to var izdarīt.

**(B)** Pierādīt, ka to var izdarīt tā, lai visi reizinājumi būtu vienādi ar $120$.

**(C)** Vai var panākt, lai reizinājumi būtu mazāki par $120$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** un **(B)** punktu atrisinājums redzams tabulā

| $10$ | $4$ | $3$ |
|---|---|---|
| $12$ | $2$ | $5$ |
| $1$ | $15$ | $8$ |


# <lo-sample/> LV.AMO.1987.10.1

Atrisināt vienādojumu $\cos 2x=\sin x+\cos x$.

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

Vienādojumu pārveidojam šādi:

$$(\cos x+\sin x)(\cos x-\sin x-1)=0.$$

Atbilde: $x=-\frac{\pi}{4}+\pi n,\ x=-\frac{\pi}{4}\pm\frac{\pi}{4}+2\pi n,\ n\in Z$.


# <lo-sample/> LV.AMO.1987.10.2

Trijstūra $ABC$ iekšpusē atrodas punkts $O$. Taisnes $AO$, $BO$, $CO$ sadala $ABC$ sešos mazos trijstūrīšos. Ir zināms, ka piecu trijstūrīšu laukumi ir vienādi. Pierādīt, ka sestā trijstūrīša laukums ir tāds pats.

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

Pieņemsim, ka vienādi ir piecu neiezīmēto trijstūru laukumi (skat. $14.7.$ zīm.).

![](LV.AMO.1987.10.2A.png){ width=200px }

No trijstūru $AOC_1$ un $BOC_1$ laukumu vienādības seko, ka $AC_1=BC_1$; no trijstūru $BOA_1$ un $COA_1$ laukumu vienādības seko, ka $BA_1=CA_1$. Tātad $AA_1$ un $CC_1$ ir mediānas, $O$ ir mediānu krustpunkts; $BB_1$ arī ir mediāna, $AB_1=CB_1$ un tāpēc $S_{AOB_1}=S_{COB_1}$.


# <lo-sample/> LV.AMO.1987.10.3

Tenisa turnīrā piedalījās $10$ tenisisti. Katrs spēlēja ar katru citu vienu spēli (neizšķirtu nav). Pirmais spēlētājs guva $x_1$ uzvaras un piedzīvoja $y_1$ zaudējumus, otrais guva $x_2$ uzvaras un piedzīvoja $y_2$ zaudējumus, utt. Pierādīt, ka

$$x_1^2+x_2^2+\cdots+x_{10}^2=y_1^2+y_2^2+\cdots+y_{10}^2.$$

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

Pierakstīsim formulu veidā divus šādus apgalvojumus:

- katrs spēlētājs izspēlēja $9$ spēles: $x_1+y_1=x_2+y_2=\ldots=x_{10}+y_{10}$;
- uzvaru kopskaits ir vienāds ar zaudējumu kopskaitu:

$$x_1+x_2+\ldots+x_{10}=y_1+y_2+\ldots+y_{10}.$$

Pierādāmo vienādību var pārveidot formā

$$(x_1-y_1)(x_1+y_1)+\ldots+(x_{10}-y_{10})(x_{10}+y_{10})=0,\quad \text{jeb}\quad (x_1-y_1)+\ldots+(x_{10}-y_{10})=0.$$

Šī vienādība seko no otrās vienādības.


# <lo-sample/> LV.AMO.1987.10.4

Vai kubu, kura izmēri ir $6 \times 6 \times 6$, var sagriezt $20$ daļās tā, lai no tām varētu salikt taisnstūra paralēlskaldni, kura izmēri ir $1 \times 1 \times 216$?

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

Nē, nevar. Katrā daļā, kas izgriezta no kuba, lielākais attālums starp punktiem nepārsniedz $6\sqrt{3}$ (kuba diagonāles garums). Ja savienosim šīs $20$ daļas, tad lielākais attālums starp punktiem nepārsniegs $120\sqrt{3}<216$, un taisnstūri ar izmēriem $1 \times 1 \times 216$ iegūt nevar.


# <lo-sample/> LV.AMO.1987.10.5

Divi spēlētāji pēc kārtas raksta uz tāfeles naturālus skaitļus, kas nepārsniedz $10$. Aizliegts rakstīt tādus skaitļus, kas ir jau uzrakstīto skaitļu dalītāji. Zaudē tas, kas nevar izdarīt gājienu.

Noskaidrot, kuram spēlētājam ir uzvaroša stratēģija, un atrast to.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pirmais spēlētājs var uzvarēt. Ar savu pirmo gājienu viņš uzraksta skaitli $6$; pēc tam spēlē drīkst izmantot tikai skaitļus $4$, $5$, $7$, $8$, $9$, $10$. Domās viņš sadala šos skaitļus pāros $(9,\ 7)$, $(8,\ 10)$, $(4,\ 5)$. Uz katru otrā spēlētāja uzrakstīto skaitli $a$ viņš atbild, uzrakstot to skaitli, kas ir vienā pārī ar $a$. Redzams, ka šādi spēlējot, pirmais spēlētājs uzvarēs.


# <lo-sample/> LV.AMO.1987.11.1

Kādiem naturāliem $n$ skaitlis $2^n + 65$ ir naturāla skaitļa kvadrāts?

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

Ja $n$ ir nepāra skaitlis, tad $2^n + 65$ pēc moduļa $5$ nav kvadrāts; tātad $2^n + 65$ nav vesela skaitļa kvadrāts. Tātad jāaplūko gadījums, kad $n=2k$. Iegūstam vienādojumu $2^{2k} + 65 = y^2$, ko pārveidojam šādi:

$$65=\left(y-2^k\right)\left(y+2^k\right).$$

Ņemot vērā, ka $y - 2^k < y + 2^k$, pastāv šādas iespējas:

$$\begin{cases} y-2^k=1, \\ y+2^k=65 \end{cases}\quad\text{un}\quad\begin{cases} y-2^k=5, \\ y+2^k=13. \end{cases}$$

Katrai sistēmai ir viens atrisinājums, kuriem atbilst $n$ vērtības $10$ un $4$.


# <lo-sample/> LV.AMO.1987.11.2

Trijstūrī $ABC$ leņķi $A$ un $B$ sadalīti katrs $5$ vienādās daļās. Pierādīt, ka $\angle AMN = \angle BMN$ (36.zīm.)

![](LV.AMO.1987.11.2.png){ width=250px }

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

Atzīmēsim, ka $AN$ un $BN$ ir trijstūra $ABM$ bisektrises; tātad $N$ ir bisektrišu krustpunkts; no tā seko, ka arī $MN$ ir trijstūra $ABM$ bisektrise. No šejienes seko prasītā leņķu vienādība.


# <lo-sample/> LV.AMO.1987.11.3

Pierādīt, ka katrā trijstūrī, kura leņķa lielumi ir $\alpha$, $\beta$ un $\gamma$, pastāv nevienādība $\cos^2\alpha + \cos^2\beta + \cos^2\gamma > \frac{3}{4}$.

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

Ievietojot $\gamma = \pi - (\alpha + \beta)$, ar identiskiem pārveidojumiem pārveidojam pierādāmo nevienādību par

$$\cos(\alpha+\beta)\cdot(1-\cos(\alpha-\beta))<\frac{1}{4}.$$

Ja $\cos(\alpha+\beta)\leq 0$, tad šī nevienādība ir acīmredzama.

Pretējā gadījumā nevienādību pierāda izmantojot nevienādību starp vidējo aritmētisko un vidējo ģeometrisko.


# <lo-sample/> LV.AMO.1987.11.4

Kvadrāts sastāv no $n \times n$ rūtiņām. Katrā rūtiņā ierakstīts skaitlis; neviens ierakstītais skaitlis nav lielāks par $1$ un nav mazāks par $-1$. Bez tam zināms, ka katrā kvadrātā, kas sastāv no $2 \times 2$ rūtiņām, ierakstīto skaitļu summa ir $0$. Kāda vislielākā vērtība var būt visu kvadrātā ierakstīto skaitļu summai?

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

Ja $n=2k$, tad sadalīsim doto kvadrātu $k^2$ kvadrātos ar izmēriem $2 \times 2$. Tā kā katrā mazajā kvadrātā ierakstīto skaitļu summa ir $0$, tad arī kopīgā visu ierakstīto skaitļu summa ir $0$.

Ja $n=2k+1$, tad sadalīsim kvadrātu $2k+1$ joslā pa horizontālēm. Pirmajā joslā ierakstīsim $+1$, otrajā ierakstīsim $-1$, trešajā ierakstīsim $+1$, u.t.t. Tabulā izpildīsies uzdevuma nosacījumi, un visu tabulas skaitļu summa būs vienāda ar $n$.

Ar indukciju pierāda, ka šī summa nevar būt lielāka par $2k+1$.


# <lo-sample/> LV.AMO.1987.11.5

Divas vienādas regulāras četrstūra piramīdas novietotas tā, ka to pamati sakrīt, bet virsotnes nesakrīt. Apskatām tās astoņas plaknes, kurās atrodas šo piramīdu sānu skaldnes. Cik daļās šīs plaknes sadala telpu?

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

Telpa sadalās $59$ daļās.
