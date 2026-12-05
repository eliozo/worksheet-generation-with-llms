# <lo-sample/> LV.NOL.2002.5.1

Vai naturālos skaitļus no $1$ līdz $9$ ieskaitot var sadalīt trijās grupās tā, lai visās grupās skaitļu summas būtu vienādas un nevienā grupā nebūtu divu skaitļu, kuru starpība ir $1$?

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

Jā, piemēram, $1+6+8=2+4+9=3+5+7$.


# <lo-sample/> LV.NOL.2002.5.2

Klasē mācās vairāki bērni. Katram no tiem ir zilas, brūnas vai pelēkas acis un dzelteni, melni vai brūni mati. Vai var būt, ka vienlaicīgi zilacaino bērnu ir vairāk nekā dzeltenmataino, dzeltenmataino — vairāk nekā brūnacaino, brūnacaino — vairāk nekā melnmataino, melnmataino — vairāk nekā pelēkacaino un pelēkacaino — vairāk nekā brūnmataino?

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

Nē. Ja tā būtu, tad visu bērnu skaits, skaitot "pēc acīm", būtu lielāks par visu bērnu skaitu, skaitot "pēc matiem".


# <lo-sample/> LV.NOL.2002.5.3

Uz galda atrodas $6$ aizslēgtas kastītes un $6$ dažādas atslēgas. Ir zināms, ka katra atslēga der tieši vienai kastītei. Jānis $8$ sekunžu laikā var paņemt vienu (jebkuru) atslēgu un pārbaudīt, vai tā der vienai (jebkurai) kastītei. Pierādiet, ka Jānis divu minūšu laikā var noskaidrot, kura atslēga kurai kastītei der.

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

Ar $1.$ atslēgu pārbauda pēc kārtas $\le 5$ kastītes; ja tā neder nevienai, tad tā der sestajai kastītei. Tātad $1.$ atslēgai atbilstošo kastīti atrod ar $\le 5$ pārbaudēm. Ar $2.$ atslēgu pārbauda pēc kārtas $\le 4$ kastītes, utt. Ar $6.$ atslēgu vairs nekas nav jāpārbauda. Pārbaužu skaits nepārsniedz $5+4+3+2+1=15$, tātad laiks nepārsniedz $120$ sekundes jeb $2$ minūtes.


# <lo-sample/> LV.NOL.2002.5.4

Kvadrāts sastāv no $6 \cdot 6$ vienādām kvadrātiskām rūtiņām. Griežot pa rūtiņu līnijām, tas jāsagriež dažādos gabalos. Kāds ir lielākais iespējamais gabalu skaits?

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

**(A)** Var iegūt $10$ daļas (skat. 1. zīm.).

![](LV.NOL.2002.5.4A.png){ width=100px }

1. zīm.

**(B)** Sauksim figūru par mazu, ja tā satur $\le 4$ rūtiņas, un par lielu pretējā gadījumā. 1. zīm. izmantotas **visas** dažādās mazās figūras. Pārpalikušajās $7$ rūtiņās nevar ievietot vairāk par $1$ lielo figūru. Ja kādu no mazajām figūrām aizstātu ar lielo, tad pēdējām lielajām figūrām rūtiņu paliktu vēl mazāk, un figūru kopējais skaits nepalielinātos. Tāpēc $10$ ir lielākais iespējamais gabalu skaits.

**Komentārs.** Arī tad, ja mēs figūras

![](LV.NOL.2002.5.4B.png){ width=100px }

un

![](LV.NOL.2002.5.4C.png){ width=100px }

uzskatītu par atšķirīgām no to spoguļattēliem, līdzīgs spriedums parādītu, ka skaitli $10$ nevar palielināt.


# <lo-sample/> LV.NOL.2002.5.5

Ziemassvētkos Andris $5$ reizes iegriezās saldumu veikalā. Katru reizi pārdevējs vispirms uzdāvināja Andrim tik naudas, cik zēnam šajā brīdī jau bija, un pēc tam Andris nopirka kūku par $32$ santīmiem. Pēc piektā apmeklējuma Andrim naudas vairs nebija. Cik naudas Andrim bija pirms pirmā apmeklējuma? (Ārpus šī veikala Andris naudu nesaņēma un netērēja.)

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

Aprēķinot no beigām, iegūstam

![](LV.NOL.2002.5.5A.png){ width=500px }

Tātad Andrim sākumā bija $31$ santīms.


# <lo-sample/> LV.NOL.2002.6.1

Dots, ka $a$, $b$ un $c$ - naturāli skaitļi. Pierādiet, ka vismaz viens no skaitļiem $a+b$, $a+c$ un $b+c$ dalās ar $2$.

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

Starp skaitļiem $a$, $b$ un $c$ ir vismaz divi ar vienādu paritāti (abi pāra vai nepāra).


# <lo-sample/> LV.NOL.2002.6.2

Velēnu vecītis uzdāvināja Maijai lādīti ar $24$ rubīniem, $24$ smaragdiem un $1$ dimantu. Dārgakmeņu masas ir $1\ \mathrm{g}$, $2\ \mathrm{g}$, $3\ \mathrm{g}$, $\ldots$, $49\ \mathrm{g}$ (nav dots, cik kurš dārgakmens sver). Zināms, ka visi rubīni kopā sver par $600\ \mathrm{g}$ vairāk nekā visi smaragdi kopā. Cik sver dimants?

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

No $24$ vislielāko iespējamo masu summas atņemot $24$ vismazāko iespējamo masu summu, iegūstam $(49-24)+(48-23)+\ldots+(26-1)=24\cdot 25=600$ (g). Tātad šāda starpība iespējama tikai gadījumā, ja rubīnu masas ir no $26$ g līdz $49$ g, bet smaragdu masas - no $1$ g līdz $24$ g. Tāpēc dimants sver $25$ g.


# <lo-sample/> LV.NOL.2002.6.3

Kvadrāts sastāv no $8\cdot 8$ vienādām kvadrātiskām rūtiņām. Griežot pa rūtiņu līnijām, tas jāsagriež dažādos gabalos. Kāds ir lielākais iespējamais gabalu skaits?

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

**(A)** Var iegūt $16$ daļas (skat. 2. zīm.)

![](LV.NOL.2002.6.3A.png){ width=150px }

2. zīm.

**(B)** To, ka šis skaits nav palielināms, pierāda līdzīgi kā 5.4. uzdevuma risinājumā.


# <lo-sample/> LV.NOL.2002.6.4

Pa apli izrakstīti $64$ naturāli skaitļi (starp tiem var būt arī vienādi). Katru $10$ pēc kārtas uzrakstītu skaitļu summa ir $100$. Viens no uzrakstītajiem skaitļiem ir $11$. Kāds skaitlis uzrakstīts tam blakus pa labi?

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

Tā kā $64=6\cdot 10+4$, tad katru četru pēc kārtas uzrakstītu skaitļu summa ir $S-600$, kur $S$ - visu uzrakstīto skaitļu summa. Tā kā $2=10-2\cdot 4$, tad katru divu pēc kārtas uzrakstītu skaitļu summa ir $100-2(S-600)$, tātad konstanta; tāpēc tā ir $100:5=20$. Tāpēc meklējamais skaitlis ir $20-11=9$. Piemērs, kurā pamīšus uzrakstīti $9$ un $11$, parāda, ka uzdevumā minētā situācija ir iespējama.


# <lo-sample/> LV.NOL.2002.6.5

Sūnu ciemā ir tikai viena taisna iela, uz kuras atrodas autobusu pieturas. Ciemā darbojas $7$ transporta firmas. Katras firmas autobusi kursē abos virzienos, bet apstājas tikai $6$ pieturās (dažādām firmām šīs pieturas var būt dažādas). Ir zināms, ka no katras pieturas nepārsēžoties var aizbraukt uz katru citu. Pierādiet, ka ciemā nav vairāk par $14$ pieturām.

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

Ja ir tāda pietura, kurā apstājas augstākais divu firmu autobusi, tad pārējo pieturu nav vairāk par $5\cdot 2=10$. Ja katrā no $n$ pieturām apstājas **vismaz** triju firmu autobusi, tad $n\cdot 3\le 6\cdot 7$, no kurienes $n\le 14$.

**Komentārs.** Ciems ar $14$ pieturām ir iespējams (skat. 3. zīm.). Skolēniem šis piemērs **nav jāuzrāda.**

![](LV.NOL.2002.6.5A.png){ width=500px }

3. zīm.


# <lo-sample/> LV.NOL.2002.7.1

Dots, ka neviens no skaitļiem $a$, $b$, $c$ nav $0$. Pierādīt, ka vismaz viens no skaitļiem $ab$, $ac$ un $bc$ ir pozitīvs.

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

Starp skaitļiem $a$, $b$, $c$ ir vismaz divi "ar vienādām zīmēm" (abi pozitīvi vai abi negatīvi).


# <lo-sample/> LV.NOL.2002.7.2

Kādu mazāko daudzumu naturālu skaitļu var uzrakstīt uz papīra lapas, lai būtu spēkā īpašība: katrs naturāls skaitlis, kas nav mazāks par $1200$ un nav lielāks par $3600$, atšķiras no kāda no uzrakstītajiem skaitļiem ne vairāk kā par $25\%$ no savas vērtības?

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

**(A)** pietiek ar trim skaitļiem $1500$; $2300$; $2700$. Visiem skaitļiem no $1200$ līdz $2000$ noteikti der $1500$; visiem skaitļiem no $2700$ līdz $3600$ noteikti der $2700$; visiem skaitļiem no $2000$ līdz $2700$ noteikti der $2300$.

**(B)** ar diviem skaitļiem nepietiek. Viens no tiem nedrīkst pārsniegt $1500$ (lai "apkalpotu" skaitli $1200$), otrs nedrīkst būt mazāks par $2700$ (lai "apkalpotu" skaitli $3600$). Bet skaitli $2100$ neapkalpo neviens no tiem abiem.


# <lo-sample/> LV.NOL.2002.7.3

Uz tāfeles uzrakstīti naturālie skaitļi no $3$ līdz $10$ ieskaitot, katrs vienu reizi. Ar vienu gājienu atļauts diviem uz tāfeles esošiem skaitļiem vienlaicīgi pieskaitīt pa vieniniekiem. Kāds lielākais dažādu pirmskaitļu daudzums var vienlaikus atrasties uz tāfeles?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var iegūt $8$ pirmskaitļus, pārveidojot $(3,5)\to(5,7)$, $(4,6)\to(11,13)$, $(7,9)\to(17,19)$, $(8,10)\to(29,31)$.


# <lo-sample/> LV.NOL.2002.7.4

Sešu nogriežņu garumi visi ir dažādi un katrs izsakās ar veselu skaitu centimetru; šo garumu summa ir $43$ cm.  
Vai noteikti eksistē četrstūris, kura malas vienādas ar četriem no šiem sešiem nogriežņiem?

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

Nē, ne noteikti. Ja garumi ir $1$ cm; $2$ cm; $3$ cm; $6$ cm; $11$ cm; $20$ cm, tad no katriem četriem skaitļiem lielākais nav īsāks par triju pārējo summu (ievērojam, ka $1+2+3=6$; $2+3+6=11$; $3+6+11=20$).


# <lo-sample/> LV.NOL.2002.7.5

Andris, Jānis un Pēteris sacentās, skrienot pa apļveida trasi vienā virzienā. Jānis visu laiku skrēja ātrāk par Pēteri, bet lēnāk par Andri. Zēni vienlaicīgi sāka skriet no vienas vietas un beidza skriet tai brīdī, kad pirmo reizi visi atkal atradās vienuviet. Andris apdzina Pēteri $10$ reizes. Cik apdzīšanu pavisam notika?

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

**Atbilde:** $19$ apdzīšanas.

**Risinājums** balstās uz faktu: $X$ **panāk** $Y$ $n$ reizes tad un tikai tad, ja $X$ noskrien par $n$ apļiem vairāk nekā $Y$. Tātad $X$ **apdzen** $Y$ $n$ reizes tad un tikai tad, ja $X$ noskrien par $n+1$ apļiem vairāk nekā $Y$.

Tātad Andris noskrēja $11$ apļus vairāk nekā Pēteris. Pieņemsim, ka Jānis noskrēja $x$ apļus vairāk nekā Pēteris; tad Andris noskrēja $11-x$ apļus vairāk nekā Jānis. Tātad Jānis apdzina Pēteri $x-1$ reizes, Andris apdzina Jāni $(11-x)-1=10-x$ reizes un kopējais apdzīšanu skaits bija

$$10+(x-1)+(10-x)=19.$$


# <lo-sample/> LV.NOL.2002.8.1

Pierādiet: nevar atrast tādus skaitļus $x$ un $y$, ka

$$x^2+(xy-1)^2=0.$$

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

Lai divu kvadrātu summa būtu $0$, tiem abiem jābūt nullei. Bet, ja $x=0$, tad $xy-1=-1$.


# <lo-sample/> LV.NOL.2002.8.2

Andris un Jānis spēlē spēli. Viņi pamīšus izdara pa vienam gājienam; sāk Andris. Andris ar katru savu gājienu uzraksta vienu no cipariem septiņciparu skaitlī (vispirms pirmo, tad otro, trešo, …), izmantojot tikai ciparus $1$ un $2$. Savukārt Jānis pēc katra Andra gājiena ar savu gājienu vai nu nedara neko, vai arī apmaina vietām divus jau uzrakstītus ciparus. Vai Jānis var panākt, ka beigās iegūtais septiņciparu skaitlis ir simetrisks (t.i., šis skaitlis ir viens un tas pats, lasot to "no sākuma" un "no gala")?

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

**Atbilde:** jā, var.

**Pamatojums.** Savos pirmajos $4$ gājienos Jānis nedara neko. Ja $5$., $6$., $7$. gājienā Andris ieraksta tādu pašu ciparu kā attiecīgi $3$., $2$., $1$. gājienā, Jānis nedara neko. Pretējā gadījumā Jānis apskata abus simetriski novietotos dažādos ciparus un samaina vidējo, $4$. ciparu ar to no šiem abiem, kurš atšķiras no $4$. cipara.


# <lo-sample/> LV.NOL.2002.8.3

Burtnīcā ir $100$ lapas; tās lappuses sanumurētas dabīgā kārtībā ar numuriem no $1$ līdz $200$.

Vai izrauto lappušu numuru summa var būt $1000$, ja tiek izrautas

**(A)** $31$ lapa,

**(B)** $30$ lapas?

(**Piezīme:** lapas var neraut pēc kārtas.)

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

**Atbilde:** **(A)** nē, **(B)** nē.

**Atrisinājums.**

**(A)** Uz katras lapas esošo numuru summa ir nepāra skaitlis, bet $31$ nepāra skaitļa summa nevar būt $1000$.

**(B)** Uz katras lapas ir numuri $2n-1$ un $2n$, $n\in\mathbb{N}$; to summa ir $4n-1$. Trīsdesmit šādu skaitļu summa ir $4(n_1+n_2+\ldots+n_{30})-30$, tātad nedalās ar $4$. Bet $1000$ dalās ar $4$.


# <lo-sample/> LV.NOL.2002.8.4

Trijstūrī $\triangle ABC$ malas $BC$ viduspunkts ir $M$. Taisne, kas caur $M$ vilkta paralēli trijstūra leņķa $A$ bisektrisei, krusto malu $AC$ punktā $K$. Pierādīt, ka $AB+AK=CK$.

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

![](LV.NOL.2002.8.4A.png){ width=150px }

4. zīm.

![](LV.NOL.2002.8.4B.png){ width=150px }

5. zīm.

Pagarinām $MK$ līdz krustpunktam $T$ ar taisni $AB$ (skat. 4. zīm.). Krustleņķu un kāpšļu leņķu vienādību dēļ $\triangle TAK$ ir vienādsānu. Tātad jāpierāda, ka $TB=KC$.

Novelkam $BE\perp TK$ un $CF\perp TK$. Tā kā $\triangle BEM=\triangle CFM$ (hl), tad $BE=CF$. Tāpēc $\triangle BTE=\triangle CKF$ (kl); tātad $TB=KC$, k. b. j.


# <lo-sample/> LV.NOL.2002.8.5

Kubs sastāv no $4 \cdot 4 \cdot 4$ vienādiem gaiša koka kubiņiem. Kuba ārpusi nokrāsoja melnu. Vai kubiņus var salikt vienā slānī kvadrāta $8 \cdot 8$ formā tā, lai

**(A)** kvadrāta virspuse būtu izkrāsota kā šaha galdiņš,

**(B)** gan kvadrāta virspuse, gan apakšpuse būtu izkrāsota kā šaha galdiņš?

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

**Atbilde:** **(A)** var, **(B)** nevar.

**Atrisinājums.**

**(A)** Ir pavisam $4\cdot4\cdot4-2\cdot2\cdot2=56$ kubiņi, kam ir vismaz viena melna skaldne; **katram** kubiņam ir vismaz viena balta skaldne. Tāpēc $32$ kubiņus var novietot ar melno un $32$ — ar balto skaldni uz augšu.

**(B)** "Stūra kubiņiem" nav divu pretēju skaldņu, kas abas būtu nokrāsotas vienādi. Tāpēc **katram** kubiņam nepieciešamas divas pretējas skaldnes, no kurām viena ir balta, bet otra — melna. Bet $8$ "centrālajiem" kubiņiem tādu skaldņu nav.


# <lo-sample/> LV.NOL.2002.9.1

Jānis uzrakstīja $n$ pēc kārtas sekojošus naturālus skaitļus. Neviens no tiem nedalās ar diviem vai vairāk dažādiem pirmskaitļiem. Kāda ir lielākā iespējamā $n$ vērtība?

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

**(A)** Piemērs $1; 2; 3; 4; 5$ parāda, ka var būt $n=5$.

**(B)** Viens no sešiem pēc kārtas uzrakstītiem naturāliem skaitļiem dalās ar $6$, tātad ar $2$ un ar $3$. Tāpēc nevar būt $n\ge 6$.


# <lo-sample/> LV.NOL.2002.9.2

Funkcijas $y=x^2+px+q$ grafiks krusto funkciju $y=x$ un $y=2x$ grafikus punktos $A$, $B$, $C$, $D$ tā, kā parādīts 1. zīm.

![](LV.NOL.2002.9.2.png){ width=200px }

1. zīm.

Pierādīt, ka $C_1D_1-A_1B_1=1$, ja $A_1,B_1,C_1,D_1$ ir to perpendikulu pamati, kas vilkti pret $Ox$ asi attiecīgi no punktiem $A$, $B$, $C$, $D$.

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

Ja vienādojuma $x^2+px+q=2x$ saknes ir $a$ un $d$, bet vienādojuma $x^2+px+q=x$ saknes ir $b$ un $c$, tad $C_1D_1=d-c$ un $A_1B_1=b-a$. Tāpēc

$$
C_1D_1-A_1B_1=(d-c)-(b-a)=(a+d)-(b+c).
$$

Bet pēc Vjeta teorēmas $a+d=2-p$ un $b+c=1-p$. Tātad

$$
C_1D_1-A_1B_1=(2-p)-(1-p)=1.
$$


# <lo-sample/> LV.NOL.2002.9.3

Punkts $C$ ir nogriežņa $AB$ iekšējs punkts. Vienādmalu trijstūri $\triangle AMC$ un $\triangle CNB$ atrodas vienā pusē taisnei $AB$. Pierādīt, ka nogriežņa $MN$ viduspunkta attālums līdz $AB$ nav atkarīgs no $C$ stāvokļa uz nogriežņa $AB$.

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

![](LV.NOL.2002.9.3A.png){ width=150px }

3. zīm.

Novelkam $MM_1\perp AB$, $NN_1\perp AB$, $VV_1\perp AB$ (skat. 3. zīm.). Tad $MNN_1M_1$ - taisnleņķa trapece (vai taisnstūris) un $VV_1$ - viduslīnija. Tāpēc

$$
VV_1=\frac{1}{2}(MM_1+NN_1)=\frac{1}{2}\left(AC\cdot\frac{\sqrt{3}}{2}+CB\cdot\frac{\sqrt{3}}{2}\right)=\frac{AC+CB}{4}\cdot\sqrt{3}=\frac{\sqrt{3}}{4}AB,
$$

kas nav atkarīgs no $C$ stāvokļa uz $AB$.


# <lo-sample/> LV.NOL.2002.9.4

Ar $p(n)$ apzīmēsim naturāla skaitļa $n$ ciparu reizinājumu. Piemēram, $p(26)=12$; $p(8)=8$; $p(102)=0$. Aprēķināt summu $p(1)+p(2)+p(3)+\ldots+p(2001)+p(2002)$.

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

Ievērojam, ka $p(1)+p(2)+\ldots+p(9)=45$. Tālāk, ja $k$ un $n$ - cipari, tad $p(\overline{k0})+p(\overline{k1})+\ldots+p(\overline{k9})=45\cdot k$ un $p(\overline{nk0})+p(\overline{nk1})+\ldots+p(\overline{nk9})=45\cdot n\cdot k$. Tāpēc

$$
\begin{aligned}
&\bigl(p(1)+\ldots+p(9)\bigr)+\bigl(p(10)+\ldots+p(99)\bigr)+\bigl(p(100)+\ldots+p(999)\bigr)\\
&\quad+\bigl(p(1000)+\ldots+p(1999)\bigr)+p(2000)+p(2001)+p(2002)\\
&=45+45(1+2+\ldots+9)+45(1+2+\ldots+9)^2+45(1+2+\ldots+9)^2+0+0+0\\
&=45+2025+2\cdot 91125=184320.
\end{aligned}
$$


# <lo-sample/> LV.NOL.2002.9.5

Profesors Cipariņš katru dienu pierāda ne vairāk kā $10$ jaunas teorēmas. Turklāt, ja viņš kādu dienu ir pierādījis vairāk nekā $7$ jaunas teorēmas, tad katrā no divām nākošajām dienām viņš pierāda ne vairāk kā $5$ jaunas teorēmas. Kādu lielāko jaunu teorēmu daudzumu Cipariņš var pierādīt $15$ pēc kārtas sekojošās dienās kopā?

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

<u>Atbilde:</u> $108$ teorēmas.

<u>Atrisinājums:</u> Ja Cipariņš pirmās $14$ dienas pierāda pa $7$ teorēmām, bet $15.$ dienā - $10$ teorēmas, tad kopējais pierādīto teorēmu daudzums ir $14\cdot 7+10=108$.

Skaidrs, ka eksistē kaut kāds pierādāmo teorēmu maksimums (tas nav lielāks par $10\cdot 15=150$). Apskatīsim veidu, kā šo maksimumu sasniedz.

Ja $I$-jā dienā ($I=1; 2; \ldots; 13$) Cipariņš pierāda $\ge 8$ teorēmas, tad $(I+1)$-ā un $(I+2)$-ā dienā viņš kopā pierāda ne vairāk kā $10$ teorēmas; tāpēc $I$-jā, $(I+1)$-ā un $(I+2)$-ā dienā kopā tiek pierādītas $\le 10+10=20$ teorēmas. Bet, pierādot šajās trīs dienās pa $7$ teorēmām katrā, maksimumu varētu palielināt, jo $3\cdot 7=21>20$. Tā ir pretruna. Tāpēc, pierādot maksimālo skaitu teorēmu, Cipariņš pirmās $13$ dienas pierāda ne vairāk kā $7$ teorēmas katrā.

Pēdējās divās dienās Cipariņš var pierādīt vai nu $\le 7+\le 10$ jeb $\le 17$, vai arī $\le 10+\le 5$ jeb $\le 15$ teorēmas.

Tātad kopējais pierādāmo teorēmu skaits nepārsniedz $13\cdot 7+17=108$.


# <lo-sample/> LV.NOL.2002.10.1

Pierādīt, ka katram reālam skaitlim $x$ pastāv vienādība
$$
|x-1|+|x+1|+\left||x-1|-x+1\right|=2(|x|+1).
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

Aplūko atsevišķi apgabalus $x\le -1$; $-1<x\le 0$; $0<x\le 1$; $1<x$. Var atsaukties uz simetrijām un pārbaudīt tikai $2$ apgabalus.

## Atrisinājums-2

Ievērojam, ka $a+b+|a-b|=2\max(a,b)$. Tāpēc vienādības kreisajā pusē ir $2\max(|x-1|, |x+1|)$. Bet $\max(|x-1|, |x+1|)=|x|+1$ (skat. 4. zīm.)

![](LV.NOL.2002.10.1A.png){ width=200px }

4. zīm.


# <lo-sample/> LV.NOL.2002.10.2

Divas riņķa līnijas krustojas punktos $A$ un $B$. Novilkta taisne, kas krusto šīs riņķa līnijas punktos $M$, $N$, $K$, $L$, kā parādīts 2. zīm. Pierādiet, ka $\angle MAN=\angle KBL$.

![](LV.NOL.2002.10.2.png){ width=250px }

2. zīm.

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

![](LV.NOL.2002.10.2A.png){ width=200px }

5. zīm.

$\angle MAN=\angle MAB-\angle NAB=\angle MKB-\angle NLB=\angle KBL$ (pēc $\triangle KBL$ ārējā leņķa īpašības).


# <lo-sample/> LV.NOL.2002.10.3

Naturālu skaitļu $m$ un $n$ lielākais kopīgais dalītājs ir $d$, bet mazākais kopīgais dalāmais ir $D$. Pierādiet: $2\cdot m+n=2\cdot D+d$ tad un tikai tad, ja $m$ dalās ar $n$.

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

**(A)** Kā zināms, $m\cdot n=D\cdot d$. Apzīmējam $m=a\cdot d$, $n=b\cdot d$. Tad dotā vienādība pārveidojas par $2\cdot a\cdot d+b\cdot d=\frac{2\cdot a\cdot d\cdot b\cdot d}{d}+d$ un tālāk par $2\cdot a+b=2\cdot a\cdot b+1$ jeb $(2\cdot a-1)(b-1)=0$. Tā kā $a$ un $b$ - naturāli skaitļi, tad $b=1$, $n=d$; no dotā seko, ka $m=D$, tātad $m$ dalās ar $n$.

**(B)** Ja $m$ dalās ar $n$, tad $m=D$, $n=d$ un pierādāmā vienādība ir acīmredzama.


# <lo-sample/> LV.NOL.2002.10.4

Uz taisnstūra $ABCD$ diagonāles $AC$ ņemts punkts $M$, kas atrodas tuvāk punktam $A$ nekā punktam $C$. Punkti $K$ un $L$ atrodas uz malas $AD$ tā, ka $MK\perp AD$ un $K$ ir $AL$ viduspunkts. Nogriezņi $BL$ un $DM$ krustojas punktā $S$.

Pierādīt, ka trijstūru $BMS$ un $DLS$ laukumi ir vienādi.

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

![](LV.NOL.2002.10.4A.png){ width=200px }

6. zīm.

![](LV.NOL.2002.10.4B.png){ width=150px }

7. zīm.

Tā kā $\triangle AML$ augstums $MK$ ir arī mediāna, tad $\triangle AML$ - vienādsānu. Tāpēc $\angle MLK=\angle MAL=\angle BDA$ (skat. 6. zīm.). Tāpēc $ML\parallel BD$ un attālumi no $M$ un $L$ līdz taisnei $DB$ ir vienādi. Tāpēc $L(DLB)=L(DMB)$. Atņemot no vienādības abām pusēm $L(DSB)$, iegūstam vajadzīgo (skat. 7. zīm.).


# <lo-sample/> LV.NOL.2002.10.5

Dotas $2002$ konfekšu kastes. Katrā kastē ir vismaz viena konfekte, un nekādās divās kastēs konfekšu daudzumi nav vienādi. Nevienā kastē nav vairāk par $2002$ konfektēm. Ar vienu gājienu atļauts no dažām kastēm apēst vienādu skaitu konfekšu (drīkst arī ēst konfektes tikai no vienas kastes).

Kāds ir mazākais gājienu skaits, ar kuru var apēst visas konfektes?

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

Atbilde: $11$ gājieni.

Pierādījums:

**(A)** Parādīsim, ka ar $11$ gājieniem pietiek. Pirmajā gājienā apēdam pa $1$ konfektei no kastēm, kurās ir nepāra skaits konfekšu. Rezultātā visās kastēs konfekšu skaits dalās ar $2$. Otrajā gājienā apēdam pa $2$ konfektēm no tām kastēm, kurās konfekšu skaits nedalās ar $4$. Rezultātā visās kastēs konfekšu skaits dalās ar $4$. Trešajā gājienā apēdam pa $4$ konfektēm no tām kastēm, kurās konfekšu skaits nedalās ar $8$. Rezultātā visās kastēs konfekšu skaits dalās ar $8$. Līdzīgi turpinot, pēc $11$ gājieniem konfekšu skaits visās kastēs dalās ar $2^{11}=2048$. Tā kā nevienā kastē konfekšu skaits nekad nepārsniedz $2002$, tad šai brīdī tas ir $0$.

**(B)** Parādīsim, ka ar $10$ gājieniem nepietiek. No sākuma visās kastēs ir dažāds skaits konfekšu. Tāpēc pēc pirmā gājiena vienādi konfekšu daudzumi var būt augstākais $2$ kastēs, pēc otrā gājiena - augstākais $2+2=4$ kastēs, pēc trešā gājiena - augstākais $4+4=8$ kastēs, $\ldots$, pēc $10$. gājiena - augstākais $2^{10}=1024$ kastēs. Tāpēc pēc $10$. gājiena visas $2002$ kastes nevar būt tukšas.


# <lo-sample/> LV.NOL.2002.11.1

Kādiem naturāliem $k$ skaitlis $k^k+1$ ir pirmskaitlis, kas mazāks par $10^{19}$?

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

Der $k=1$; neder citi nepāra skaitļi $k$, jo tad $k^k+1$ ir pāra skaitlis, kas lielāks par $2$.

Der $k=2$ ($2^2+1=5$) un $k=4$ ($4^4+1=257$).

Ja $k=a\cdot 2^n$, kur $a$ - nepāra skaitlis, kas lielāks par $1$, tad $k^k+1=k^{a\cdot 2^n}+1^a=\left(k^{2^n}\right)^a+1^a$ dalās ar $k^{2^n}+1$, tātad nav pirmskaitlis. Pie $k=8$ iegūstam, ka $8^8+1=(2^8)^3+1^3$ dalās ar $2^8+1$, tātad nav pirmskaitlis; pie $k=16$ iegūstam $16^{16}=2^{64}=2^4\cdot(2^{10})^6>16\cdot(1000)^6=16\cdot 10^{18}>10^{19}$.

Tātad vienīgās $k$ vērtības ir $1$; $2$; $4$.


# <lo-sample/> LV.NOL.2002.11.2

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

Atbilde: $7$ dažādus rezultātus.

Pierādījums.

**(A)** Izvēloties skaitļus $1$; $2$; $3$; $4$; $5$, Andris iegūst summas $3$; $4$; $5$; $6$; $7$; $8$; $9$.

**(B)** Ja $a<b<c<d<e$, tad $a+b<a+c<b+c<b+d<c+d<c+e<d+e$. Tāpēc ir vismaz $7$ dažādas summas.


# <lo-sample/> LV.NOL.2002.11.3

Četrstūris $ABCD$ ievilkts riņķa līnijā, pie tam $\angle ABC=90^{\circ}$. Punkti $X$ un $Y$ ir to perpendikulu pamati, kas no $D$ vilkti attiecīgi pret $AB$ un $AC$.

Pierādīt, ka taisne $XY$ dala uz pusēm nogriezni $BD$.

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

![](LV.NOL.2002.11.3A.png){ width=150px }

8. zīm.

Apzīmējam $XY$ un $BC$ krustpunktu ar $S$. Tā kā ap $AXYD$ var apvilkt riņķa līniju (jo $\angle AXD=\angle AYD$), tad $\angle SXD=\angle CAD$. No ievilktu leņķu īpašībām $\angle CAD=\angle CBD$. Tātad $\angle SXD=\angle SBD$. Tātad ap $SBXD$ var apvilkt riņķa līniju. Tā kā šajā četrstūrī $\angle X$ un $\angle B$ ir taisni, tad tas ir taisnstūris. Bet taisnstūrī diagonāles krustpunktā dalās uz pusēm.


# <lo-sample/> LV.NOL.2002.11.4

Pierādiet, ka pozitīviem skaitļiem $a$, $b$, $c$ pastāv nevienādība
$$\left|\sqrt{a^2+b^2}-\sqrt{a^2+c^2}\right|\le |b-c|$$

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

![](LV.NOL.2002.11.4A.png){ width=200px }

9. zīm.

Skat. 9. zīm., kur $|SB-SX|\le BX$. Iespējami arī daudzi tradicionāla stila risinājumi ar ekvivalentu pārveidojumu palīdzību.


# <lo-sample/> LV.NOL.2002.11.5

Izliekta $n$-stūra virsotnēs kaut kādā kārtībā ierakstīti naturāli skaitļi no $1$ līdz $n$, katrs vienu reizi. Sauksim $n$-stūra diagonāli par labu, ja no viena tās galapunkta iespējams pa daudzstūra kontūru aiziet uz otru, ejot tikai caur tādām virsotnēm, kurās ierakstītie skaitļi ir mazāki par diagonāles abos galapunktos ierakstītajiem skaitļiem. Pierādiet: ir tieši $n-3$ labas diagonāles.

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

Izmantosim matemātisko indukciju. Pie $n=3$ diagonāļu vispār nav. Pie $n=4$ acīmredzami laba ir viena diagonāle - tā, kas savieno virsotnes, kuras ir blakus vieniniekam.

Pieņemsim, ka apgalvojums pareizs $n$-stūrim, kur $n\ge 4$, un apskatīsim $(n+1)$-stūri. Viena laba diagonāle ir tā, kas savieno vieniniekam blakus esošās virsotnes $X$ un $Y$. Skaidrs, ka neviena diagonāle, kas iziet no vieninieku saturošās virsotnes $V$, nav laba.

Nogriežsim no daudzstūra trijstūri $VXY$ un palikušajās virsotnēs (visās, izņemot $V$!) esošos skaitļus samazināsim par $1$. Sākotnējā daudzstūra labās diagonāles, izņemot $XY$, ir tieši tās, kuras ir labas jaunajā daudzstūrī. Atliek pielietot induktīvo hipotēzi.


# <lo-sample/> LV.NOL.2002.12.1

Dots, ka $\sin x$ - racionāls skaitlis. Vai $\sin 2x$ var būt

**(A)** racionāls,

**(B)** iracionāls,

**(C)** nedefinēts?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** jā; piemēram, ja $\sin x=\frac{3}{5}$ un $\cos x=\frac{4}{5}$;

**(B)** jā, piemēram, ja $x=30^{\circ}$;

**(C)** nē, jo sinusa funkcija ir visur definēta.


# <lo-sample/> LV.NOL.2002.12.2

Ņurga izdomājis jaunu darbību ar reāliem skaitļiem. Ja šo darbību pielieto skaitļiem $a$ un $b$, tad rezultātu apzīmē ar $a\ast b$. Ir zināms, ka patvaļīgiem reāliem skaitļiem $a$, $b$ un $c$ (vienalga, dažādiem vai vienādiem) pastāv vienādība

$$(a\ast b)\ast c=a+b+c.$$

Pierādīt, ka

**(A)** ja $x\ast y=x\ast z$, tad $y=z$,

**(B)** $x\ast y=y\ast x$,

**(C)** $x\ast y=x+y$

patvaļīgiem reāliem skaitļiem $x$, $y$, $z$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $x+y+t=(x\ast y)\ast t=(x\ast z)\ast t=x+z+t$, tāpēc $y=z$.

**(B)** apzīmējam $x\ast y=e$, $y\ast x=f$. Tad $e\ast z=x+y+z=y+x+z=f\ast z$. Tāpēc $e+z+t=(e\ast z)\ast t=(f\ast z)\ast t=f+z+t$; tātad $e=f$.

**(C)** apzīmējam $x\ast 0=a$. Tad $a\ast 0=(x\ast 0)\ast 0=x+0+0=x$. Tālāk $2a=a+0+a=(a\ast 0)\ast a=x\ast a=a\ast x=(x\ast 0)\ast x=x+0+x=2x$, tātad $a=x$. Tātad $a\ast 0=a$, tāpēc arī $x\ast 0=x$. Iegūstam $x+y=x+y+0=(x\ast y)\ast 0=x\ast y$, k.b.j.


# <lo-sample/> LV.NOL.2002.12.3

Rombā $ABCD$ zināms, ka $\angle BAD = 60^{\circ}$. Par paralelogramu $DXYZ$ zināms, ka $X$ pieder malai $AD$, $Z$ - malai $CD$ un $Y$ - diagonālei $AC$. Pierādīt, ka $\triangle BXZ$ ir regulārs.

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

![](LV.NOL.2002.12.3A.png){ width=200px }

10. zīm.

Tā kā $YZ\parallel AD$, tad $\angle ZYC=\angle DAC=\angle DCA$. Tāpēc $\triangle YZC$ ir vienādsānu; tāpēc $XD=YZ=ZC$. Tā kā $BD=BC$ un $\angle ADB=\angle DCB$ (jo $\triangle ABD$ un $\triangle DBC$ ir regulāri), tad $\triangle XDB=\triangle ZCB$ (pazīme mlm). Tāpēc $BX=BZ$ un $\angle XBZ=\angle DBC-\angle ZBC+\angle XBD=\angle DBC=60^{\circ}$. Tātad $\triangle XBZ$ ir vienādsānu ar virsotnes leņķi $60^{\circ}$, tātad regulārs.


# <lo-sample/> LV.NOL.2002.12.4

Kvadrāts sastāv no $10\times 10$ rūtiņām; katra rūtiņa var būt balta vai melna. Ja laika momentā $t$ rūtiņa ir melna, tad tā paliek melna arī laika momentā $t+1$. Ja laika momentā $t$ kāda rūtiņa $R$ ir balta un ne vairāk kā viena rūtiņa, kurai ar $R$ ir kopīga mala, ir melna, tad $R$ paliek balta arī laika momentā $t+1$; pretējā gadījumā $R$ kļūst melna. Vai iespējams, ka viss kvadrāts kādreiz kļūs melns, ja laika momentā $t=0$ melno rūtiņu skaits ir

**(A)** $9$,

**(B)** $10$?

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

Atbilde:

**(A)** nē;

**(B)** jā.

Risinājums.

**(A)** viegli izsekot: procesa attīstības gaitā melno apgabalu robežas kopgarums nepalielinās. Tā kā sākumā tas nepārsniedz $36$, tad nekad nevar kļūt $40$.

**(B)** ja sākumā kvadrāta viena diagonāle ir melna, tad pēc $9$ laika vienībām viss kvadrāts būs melns.


# <lo-sample/> LV.NOL.2002.12.5

Caur trijstūra piramīdas katru virsotni un to triju šķautņu viduspunktiem, kuras iziet no šīs virsotnes, novilkta sfēra. Pierādīt, ka šīs $4$ sfēras

**(A)** ir vienādas savā starpā,

**(B)** krustojas vienā punktā.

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

**(A)** no trijstūra viduslīnijas īpašības seko, ka sfēras apvilktas ap $4$ vienādām piramīdām, kas līdzīgas sākotnējai ar līdzības koeficientu $\frac{1}{2}$. Tāpēc tās ir vienādas savā starpā.

**(B)** dosim divus pierādījumus.

A. Apzīmēsim piramīdai $ABCD$ apvilktās lodes centru ar $O$. Tā kā $OA=OB=OC=OD$, tad nogriežņi, kas savieno $O$ ar šķautņu viduspunktiem, ir perpendikulāri šīm šķautnēm. Tāpēc no to šķautņu viduspunktiem, kas iziet no $A$, nogriežņi $OA$ redz taisnā leņķī. Tāpēc šie viduspunkti atrodas uz sfēras ar diametru $OA$. Bet šī sfēra ir uzdevuma nosacījumos minētā caur $A$ vilktā sfēra, kas tātad iet caur $O$. Līdzīgi pierāda, ka arī $3$ citas sfēras iet caur $O$.

B. Apskatām uzdevuma nosacījumos caur virsotni $A$ vilkto sfēru $S$ un pielietojam tai homotētiju ar centru $A$ un koeficientu $2$. Sfēra acīmredzami attēlojas par piramīdai apvilkto sfēru, tāpēc tās centrs $C$ - par piramīdai apvilktās sfēras centru $O$. No otras puses, $C$ ir $S$ diametra viduspunkts, tāpēc šajā homotētijā attēlojas par sfēras $S$ punktu, kas diametrāli pretējs $A$. Tātad $S$ iet caur $O$. Citām sfērām apgalvojumu pierāda līdzīgi.
