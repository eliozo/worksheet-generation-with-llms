# <lo-sample/> LV.NOL.1992.5.1

No cipariem $1$, $2$, $3$, $4$, $5$, $6$, katru no tiem izmantojot tieši vienu reizi, sastādīt divus naturālus skaitļus, kas savā starpā atšķiras mazāk nekā par $50$. Pietiek parādīt vienu veidu, kā to izdarīt.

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

To var izdarīt, piemēram, šādi:

$$
412-365=47<50.
$$

Var pierādīt, ka tas ir vienīgais piemērs.


# <lo-sample/> LV.NOL.1992.5.2

Naturāla skaitļa ciparu summa ir $23$, un tā pierakstā nav nulles. Kāds ir

**(A)** mazākais,

**(B)** lielākais skaitlis ar šādām īpašībām?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Viencipara vai divciparu skaitļu ar ciparu summu $23$ nav; starp trīsciparu skaitļiem vismazākais ir skaitlis, kuram ir mazākais pirmais cipars, tātad skaitlis $599$.

**(B)** Tā kā skaitļa pierakstā nav nullu, tad tam ir ne vairāk par $23$ cipariem; vienīgais $23$-ciparu skaitlis un, tātad, arī lielākais ar dotajām īpašībām ir skaitlis $\underbrace{111\ldots 11}_{23}$.


# <lo-sample/> LV.NOL.1992.5.3

Katru naturālu skaitli no $1$ līdz $1992$ dala ar $7$ ar atlikumu. Kāda ir visu iegūto atlikumu summa?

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

Sadalām skaitļus grupās pa $7$ pēc kārtas. Vienā grupā atlikumu summa ir $1+2+3+4+5+6+0=21$. Tā kā $1992=7\cdot 284+4$, tad meklējamā summa ir $21\cdot 284+(1+2+3+4)=5974$.


# <lo-sample/> LV.NOL.1992.5.4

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

Var uzzīmēt nogriežņus tā, lai katrs krustotos ar katru un visi krustpunkti būtu dažādi; piemēram, kā parādīts 42.4. zīmējumā.

![](LV.NOL.1992.5.4A.png){ width=200px }

42.4. zīm.

Šeit veidojas $15$ krustpunkti. Tā kā divi nogriežņi nevar krustoties vairāk kā vienā punktā, tad kopējais krustpunktu skaits nevar būt lielāks par $15$.

Pakāpeniski saīsinot no viena gala kādu no nogriežņiem, viens krustpunkts pazudīs. Iegūsim $14$ krustpunktus. Atkārtojot šo procesu iegūsim $13$, $12$, $11$, $\ldots$, $0$ krustpunktus.

Atbilde: krustpunktu skaits var būt jebkurš vesels skaitlis no $0$ līdz $15$.


# <lo-sample/> LV.NOL.1992.5.5

Tukšajās rūtiņās (42.1. zīm.) ierakstīti naturāli skaitļi no $5$ līdz $36$ (katrā rūtiņā - cits skaitlis). Pierādīt, ka atradīsies divas rūtiņas ar kopēju malu, kurās ierakstītie skaitļi atšķiras viens no otra vismaz par $16$.

![](LV.NOL.1992.5.5.png){ width=100px }

42.1. zīm.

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

Jau aizpildītajām rūtiņām blakus atrodas $16$ citas (skat. 42.5. zīm.).

![](LV.NOL.1992.5.5A.png){ width=100px }

42.5. zīm.

Lielākais šajās rūtiņās ierakstītais skaitlis būs vismaz $4+16=20$. Tāpēc tā starpība ar blakus esošo jau ierakstīto skaitli būs vismaz $20-4=16$.


# <lo-sample/> LV.NOL.1992.6.1

Visapkārt Smaragda pilsētas galvenajam laukumam uzceltas mājas. Lauva un Putnubiedēklis iet apkārt laukumam, skaitīdami mājas. Viņi iet vienā virzienā, bet kustības dažādās vietās. Tā māja, kas Lauvam bija piektā, Putnubiedēklim bija divpadsmitā; tā māja, kas Putnubiedēklim bija piektā, Lauvam bija trīsdesmitā. Cik māju atrodas apkārt laukumam?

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

Tā kā māja, kas Lauvam bija piektā, bet Putnubiedēklim bija divpadsmitā, tad Putnubiedēklis sāka savu ceļu $7$ mājas pirms Lauvas mājas. Putnubiedēkļa piektā māja atrodas divas mājas pirms Lauvas izejas punkta. Lauvam tā bija trīsdesmitā māja. Tātad kopā ir $30+2=32$ mājas.


# <lo-sample/> LV.NOL.1992.6.2

Jānis sareizināja divus trīsciparu skaitļus. Vai var gadīties, ka visi cipari, kas ietilpst reizinātājos un reizinājumā, ir dažādi?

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

Nē, tā nevar būt. Trīsciparu skaitļu reizinājums ir vismaz piecciparu skaitlis; tātad kopā šiem skaitļiem ir $3+3+5=11$ cipari. No Dirihlē principa seko, ka tie visi nevar būt dažādi.


# <lo-sample/> LV.NOL.1992.6.3

No visiem $10$ cipariem, izmantojot katru tieši vienu reizi, sastādīt divus naturālus skaitļus, kas savā starpā atšķiras mazāk nekā par $250$. Pietiek parādīt vienu veidu, kā to izdarīt.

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

Piemēram, $50123-49876=247<250$.


# <lo-sample/> LV.NOL.1992.6.4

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

Jā, var. Visas šķautnes var iedalīt trīs virzienu grupās (no katras virsotnes iziet pa vienam nogrieznim katrā virzienā; skat. 42.6. zīm.)

![](LV.NOL.1992.6.4A.png){ width=150px }

42.6. zīm.

Visas pirmajā virzienā ejošās šķautnes numurēsim ar skaitļiem $1$, $4$, $7$, $10$ (šie skaitļi, dalot ar $3$, dod atlikumā $1$; tos var pierakstīt kā $3a+1$). Visas otrajā virzienā ejošās šķautnes numurēsim ar skaitļiem $2$, $5$, $8$, $11$ (šie skaitļi, dalot ar $3$, dod atlikumā $2$; tos var pierakstīt kā $3b+2$). Visas trešajā virzienā ejošās šķautnes numurēsim ar skaitļiem $3$, $6$, $9$, $12$ (šie skaitļi, dalot ar $3$, dod atlikumā $0$; tos var pierakstīt kā $3c$). Tad katrā virsotnē ieejošo šķautņu numuru summa ir

$$(3a+1)+(3b+2)+3c=3(a+b+c+1).$$

Šī summa dalās ar $3$.


# <lo-sample/> LV.NOL.1992.6.5

Uz galda atrodas $20$ konfekšu kaudzīte. Divi spēlētāji pēc kārtas ēd konfektes no kaudzītes. Ar katru gājienu drīkst apēst ne vairāk kā pusi kaudzītē palikušo konfekšu. Kas nevar izdarīt gājienu, zaudē.

Kas uzvar, pareizi spēlējot -- tas, kas izdara pirmo gājienu, vai viņa pretinieks? Kā jāspēlē, lai uzvarētu?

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

Pareizi spēlējot var uzvarēt pirmais spēlētājs. Pirmajā gājienā tas apēd $5$ konfektes un kaudzītē paliek $15$ konfektes. Otrais spēlētājs var apēst ne vairāk kā $7$ konfektes; tas nozīmē, ka kaudzītē paliks no $8$ līdz $14$ konfektēm. Tad pirmais apēd tik konfektes, lai kaudzītē atliktu $7$ konfektes (tas ir iespējams).

Otrais spēlētājs var apēst ne vairāk kā $3$ konfektes; tas nozīmē, ka kaudzītē paliks no $4$ līdz $6$ konfektēm. Tad pirmais apēd tik konfektes, lai kaudzītē atliktu $3$ konfektes (tas ir iespējams).

Tagad otrajam ir jāēd $1$ konfekte, paliek divas. Vienu noēd pirmais spēlētājs, paliek $1$ konfekte, kuru otrs spēlētājs ēst nedrīkst -- līdz ar to viņš ir zaudējis.


# <lo-sample/> LV.NOL.1992.7.1

Andris ieraksta skaitli vienas (jebkuras) zvaigznītes vietā; pēc tam Bruno -- otras, pēc tam Andris -- palikušās zvaigznītes vietā:

$$\ast x+\ast=\ast.$$

Pierādīt, ka Andris var panākt jebkuru no trim situācijām:

**(A)** vienādojumam ir tieši viens atrisinājums,

**(B)** vienādojumam nav atrisinājumu,

**(C)** vienādojumam ir bezgalīgi daudz atrisinājumu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pirmās zvaigznītes vietā Andris ieraksta skaitli $1$, iegūstot vienādojumu

$$1\cdot x+\ast=\ast,$$

kuram neatkarīgi no tā, kādi skaitļi tiks ierakstīti zvaigznīšu vietā, ir tieši viens atrisinājums.

**(B)** Andris ieraksta pirmās zvaigznītes vietā skaitli $0$, bet otrajā gājienā skaitli, kas atšķirīgs no Bruno ierakstītā skaitļa. Iegūts vienādojums

$$0\cdot x+a=b,$$

kuram nav atrisinājumu.

**(C)** Andris ieraksta pirmās zvaigznītes vietā skaitli $0$, bet otrajā gājienā skaitli, kas sakrīt ar Bruno ierakstīto skaitli. Iegūts vienādojums

$$0\cdot x+a=a,$$

kuram ir bezgalīgi daudz atrisinājumu.


# <lo-sample/> LV.NOL.1992.7.2

Pierādīt, ka piecstūra zvaigznes $10$ virsotnes (skat. 42.2. zīm.) var tā sanumurēt ar skaitļiem no $1$ līdz $10$, lai uz katras no $5$ taisnēm esošie $4$ skaitļi būtu izvietoti augošā vai dilstošā secībā.

![](LV.NOL.1992.7.2.png){ width=150px }

42.2. zīm.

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

![](LV.NOL.1992.7.2A.png){ width=150px }

42.7. zīm.


# <lo-sample/> LV.NOL.1992.7.3

Kāds mazākais daudzums pēc kārtas ņemtu naturālu skaitļu, sākot ar $1$, jāsaskaita, lai iegūtā summa pārsniegtu $19920$?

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

Vispirms pierāda formulu $2 \cdot (1+2+3+\cdots+n)=n \cdot (n+1)$.

No nevienādībām

$$199 \cdot 200=39800<39860=2 \cdot 19920<40200=200 \cdot 201$$

seko, ka mazākais nepieciešamais naturālo skaitļu daudzums ir $200$.


# <lo-sample/> LV.NOL.1992.7.4

Skaitli $A$ pareizinot ar $3$, tā ciparu summa nemainās.

Pierādīt, ka $A$ dalās ar $9$.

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

Apzīmēsim $3 \cdot A=B$, bet skaitļa $x$ ciparu summu ar $S(x)$. Tad $B$ dalās ar $3$; $S(B)$ dalās ar $3$; $S(A)$ dalās ar $3$. No tā seko, ka $A$ dalās ar $3$ un $B$ dalās ar $9$; Tātad $S(B)$ dalās ar $9$; $S(A)$ dalās ar $9$ un $A$ dalās ar $9$.


# <lo-sample/> LV.NOL.1992.7.5

Kādu mazāko skaitu rūtiņu jānokrāso melnas taisnstūrī ar izmēriem $9 \cdot 15$ rūtiņas, lai katrā taisnstūrī ar izmēriem $3 \cdot 5$ rūtiņas atrastos vismaz viena melna rūtiņa?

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

Taisnstūri $9 \cdot 15$ var sadalīt $9$ taisnstūros ar izmēriem $3 \cdot 5$ rūtiņas. Katrā no tiem jābūt vismaz vienai iekrāsotai rūtiņai, tāpēc iekrāsoto rūtiņu skaits nav mazāks par $9$. Tas, ka pietiek iekrāsot $9$ rūtiņas, redzams 42.8. zīm.

![](LV.NOL.1992.7.5A.png){ width=300px }

42.8. zīm.


# <lo-sample/> LV.NOL.1992.8.1

Vai 42.3. zīm. attēlotie grafiki var būt funkciju $y=\frac{a}{x}$ un $y=\frac{b}{x}$ grafiki pie $x>0$? Mērogi uz asīm var būt atlikti ļoti neprecīzi.

![](LV.NOL.1992.8.1.png){ width=250px }

42.3. zīm.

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

Nē, nevar būt.

![](LV.NOL.1992.8.1A.png){ width=250px }

42.9. zīm.

Šādi divi grafiki nevar krustoties: ja krustpunkta abscisa ir $x$ un ordināta ir $y$, tad $a=x\cdot y=b$, bet tad grafikiem būtu pilnībā jāsakrīt.


# <lo-sample/> LV.NOL.1992.8.2

Izliektā četrstūrī $ABCD$ trīs punkti -- malas $AB$ viduspunkts un diagonāļu $AC$ un $BD$ viduspunkti -- atrodas uz vienas taisnes.

Pierādīt, ka arī malas $CD$ viduspunkts atrodas uz šīs pašas taisnes.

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

Aplūkosim 42.10. zīm.

![](LV.NOL.1992.8.2A.png){ width=250px }

42.10. zīm.

$MK\parallel AD$ kā trijstūra $ABD$ viduslīnija. Tātad aplūkojamā taisne iet caur $AC$ viduspunktu $N$ paralēli trijstūra $ACD$ pamatam $AD$, tātad tā ir trijstūra $ACD$ viduslīnija un tāpēc krusto malu $CD$ tās viduspunktā.


# <lo-sample/> LV.NOL.1992.8.3

Vai pastāv tādi veseli skaitļi $x$, $y$, $z$ un $t$, starp kuriem neviens nav $0$, ka abas vienādības

$$x \cdot z-y \cdot t=1 \quad \text{un} \quad x \cdot t+2 \cdot y \cdot z=1$$

ir pareizas?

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
z\cdot(xt+2yz)-t\cdot(xz-yt)=z-t \quad\Leftrightarrow\quad y\cdot(2z^2+t^2)=z-t.
$$

Taču dots, ka neviens no skaitļiem nav $0$, un tāpēc

$$
\left|y\cdot(2z^2+t^2)\right|\ge 2z^2+t^2>|z-t|.
$$

Tātad šādi veseli skaitļi neeksistē.


# <lo-sample/> LV.NOL.1992.8.4

Uz riņķa līnijas atzīmēti $1992$ punkti, kas to sadala $1992$ vienādos lokos. No šiem punktiem $1500$ nokrāsoti balti, bet $492$ -- melni.

**(A)** Pierādīt, ka ir vismaz $6$ kvadrāti, kam visas virsotnes atrodas atzīmētajos baltajos punktos.

**(B)** Pierādīt, ka var gadīties, ka vairāk par $6$ šādiem kvadrātiem nav.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ievērosim, ka $1992=498\cdot4$. Visus punktus sadalīsim $498$ četriniekos; vienā četriniekā iekļausim punktus ar kārtas numuriem

$$
\begin{array}{rrrr}
1, & 498+1, & 2\cdot498+1, & 3\cdot498+1;\\
2, & 498+2, & 2\cdot498+2, & 3\cdot498+2;\\
\ldots\\
498 & 498+498, & 2\cdot498+498, & 3\cdot498+498.
\end{array}
$$

Šie četrinieki ir visu iespējamo kvadrātu virsotņu komplekti. Tā kā četrinieku ir $498$, bet melno punktu ir tikai $492$, tad ir vismaz $498-492=6$ četrinieki, kuriem visas virsotnes ir baltas.

**(B)** Ja visi melnie punkti pieder dažādiem četriniekiem, tad "balto" kvadrātu skaits ir tieši seši.


# <lo-sample/> LV.NOL.1992.8.5

Par četrām sudraba monētām zināma to masu secība: kura ir visvieglākā, kura -- otra vieglākā utt. Tas pats zināms par četrām zelta monētām. Par zelta un sudraba monētu masu attiecībām zināms tikai tas, ka nav divu monētu ar vienādu masu. Doti sviru svari bez atsvariem; uz katra to kausa vienlaicīgi var atrasties augstākais viena monēta.

**(A)** Pierādīt, ka ar $7$ svēršanām var noskaidrot visu $8$ monētu secību.

**(B)** Pierādīt, ka $7$ ir mazākais svēršanu skaits, kas garantē šīs secības atrašanu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructProcedure
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Apzīmēsim sudraba monētu masas ar $s_1<s_2<s_3<s_4$, bet zelta monētu masas ar $z_1<z_2<z_3<z_4$.

Ar pirmo svēršanu salīdzinām $s_1$ ar $z_1$. Vieglāko no tām iekļaujam kopīgajā sarakstā kā vieglāko vispār. Katrā kārtējā solī salīdzinām vieglāko vēl kopējā sarakstā neiekļauto sudraba un vieglāko vēl kopējā sarakstā neiekļauto zelta monētu; vieglāko no tām iekļaujam kā kārtējo kopējā sarakstā. Vēlākais pēc $7$ svēršanām vai nu sudraba, vai zelta monētu saraksts būs izsmelts, un atlikušās monētas no otra saraksta pievienosim kopējā saraksta galā jau zināmajā secībā.

**(B)** Tagad pierādīsim, ka ar $6$ svēršanām nepietiek. Apskatīsim $7$ monētu pārus

$$
(s_1,z_1),\ (s_2,z_2),\ (s_3,z_3),\ (s_4,z_4),\ (s_2,z_1),\ (s_3,z_2),\ (s_4,z_3).
$$

Pieņemsim, ka izdarītas jau $6$ svēršanas, kas visas beigušās ar rezultātiem

$$
\begin{aligned}
s_i&<z_k,\ \text{ja } i\le k,\ \text{un}\\
s_i&>z_k,\ \text{ja } i>k.
\end{aligned}
$$

Svēršanas stratēģijai jābūt gatavai sakārtot monētas arī šādā situācijā. Vismaz viena minētā pāra monētas nav salīdzinātas savā starpā. Ja tas ir pāris $(s_i,z_i)$, tad nav iespējams atšķirt sakārtojumu

$$
s_1<z_1<\cdots<s_i<z_i<s_{i+1}<z_{i+1}<\cdots<s_4<z_4
$$

no sakārtojuma

$$
s_1<z_1<\cdots<s_{i-1}<z_{i-1}<z_i<s_i<s_{i+1}<\cdots<s_4<z_4.
$$

Ja tas ir pāris $(s_{i+1},z_i)$, tad nav iespējams atšķirt sakārtojumu

$$
s_1<z_1<\cdots<s_i<z_i<s_{i+1}<z_{i+1}<\cdots<s_4<z_4
$$

no sakārtojuma

$$
s_1<z_1<\cdots<s_{i-1}<z_{i-1}<s_i<s_{i+1}<z_i<z_{i+1}<\cdots<s_4<z_4.
$$

Tātad noteikti vajadzīga vēl viena svēršana.


# <lo-sample/> LV.NOL.1992.9.1

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
x^2+y^2=7\\
x+y=4.
\end{cases}
$$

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

Izsakot no otrā vienādojuma $y=4-x$ un ievietojot pirmajā vienādojumā, iegūsim vienādojumu

$$2x^2-8x+9=0.$$

Tā kā vienādojuma diskriminants $D=8^2-4\cdot 2\cdot 9$ mazāks par $0$, tad vienādojumam un arī sākotnējai vienādojumu sistēmai nav atrisinājumu.


# <lo-sample/> LV.NOL.1992.9.2

Trijstūrī $ABC$ no virsotnes $B$ novilkts perpendikuls pret leņķa $A$ bisektrisi. Perpendikula pamatu apzīmējam ar $P$, bet malas $BC$ viduspunktu ar $M$. Dots, ka $AB=c$ un $AC=b$. Aprēķināt $MP$.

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

Pieņemsim, ka $c<b$. Pagarināsim $BP$ līdz krustpunktam $N$ ar $AC$ (skat. 42.3. zīm.).

![](LV.NOL.1992.9.2A.png){ width=250px }

42.3. zīm.

Tad trijstūrī $BAN$ nogrieznis $AP$ ir reizē augstums un bisektrise. Tāpēc $AN=AB=c$, $NC=b-c$ un $BP=PN$. Tātad $PM$ kā trijstūra $NBC$ viduslīnijas garums ir $\frac{b-c}{2}$.

Ja $c\ge b$, tad līdzīgi iegūstam, ka $PM=\frac{c-b}{2}$. Vispārīgajā gadījumā var atbildi pierakstīt šādi: $PM=\left|\frac{c-b}{2}\right|$.


# <lo-sample/> LV.NOL.1992.9.3

Pārveidojot daļu $\frac{5}{2}$ decimāldaļskaitlī, tās pierakstā izmanto tos pašus ciparus tai pašā daudzumā, ko sākotnējās daļas pierakstā: $\frac{5}{2}=2{,}5$. Cik ir daļu ar šādu īpašību? (Skaitītājam un saucējam jābūt naturāliem skaitļiem, kas nedalās ar $10$; nulles decimāldaļas beigās netiek rakstītas.)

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

Tādu daļu ir bezgalīgi daudz; piemēram, der daļas

$$\frac{59}{2}=29{,}5;\ \frac{599}{2}=299{,}5;\ldots$$


# <lo-sample/> LV.NOL.1992.9.4

Pierādīt, ka izliektā četrstūrī $ABCD$ diagonāles $AC$ un $BD$ ir savstarpēji perpendikulāras tad un tikai tad, kad
$$
AB^2+CD^2=AD^2+BC^2.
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

Pieņemsim, ka diagonāles ir perpendikulāras (skat. 42.4. zīm.).

![](LV.NOL.1992.9.4A.png){ width=300px }

42.4. zīm.

Tad pēc Pitagora teorēmas

$$
\begin{aligned}
AB^2+CD^2&=(AO^2+OB^2)+(CO^2+OD^2)\\
&=(AO^2+OD^2)+(BO^2+OC^2)=AD^2+BC^2.
\end{aligned}
$$

Apgrieztais apgalvojums. Pieņemsim pretējo, ka $AB^2+CD^2=AD^2+BC^2$, bet diagonāles nav savstarpēji perpendikulāras (skat. 42.5. zīm.).

![](LV.NOL.1992.9.4B.png){ width=300px }

42.5. zīm.

Novilksim perpendikulus $BM$ un $DN$ pret diagonāli $AC$. Tā kā $AC$ un $BD$ nav perpendikulāri, tad $MN>0$. Tad

$$
AB^2+CD^2=AM^2+MB^2+CN^2+ND^2,
$$

bet

$$
AD^2+BC^2=AN^2+ND^2+BM^2+MC^2.
$$

No šejienes seko, ka

$$
AM^2+CN^2=AN^2+CM^2.
$$

Bet tā nevar būt, jo $AM<AN$ un $CN<CM$ (vai otrādi). Iegūta pretruna.


# <lo-sample/> LV.NOL.1992.9.5

Tabula sastāv no $4 \cdot 4$ rūtiņām. Vai var rūtiņās ierakstīt naturālus skaitļus (tiem visiem jābūt dažādiem), kas nepārsniedz $100$, lai visās rindiņās un visās kolonnās četru ierakstīto skaitļu reizinājumi būtu vienādi.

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

To var izdarīt, piemēram, tā kā parādīts 42.6. zīm.

![](LV.NOL.1992.9.5A.png){ width=150px }

42.6. zīm.


# <lo-sample/> LV.NOL.1992.10.1

Bezgalīgas aritmētiskas progresijas locekļi sadalīti grupās pa desmit: pirmie desmit locekļi, otrie desmit locekļi, utt. Pierādīt, ka šo grupu skaitļu summas arī veido aritmētisku progresiju.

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

Aplūkosim aritmētisko progresiju, kuras pirmais loceklis ir $a$, bet diference ir $d$. Tad desmit pirmo locekļu summa ir

$$
a_1+a_2+a_3+\cdots+a_{10}=s_1.
$$

Nākošo desmit locekļu summa ir

$$
\begin{aligned}
a_{11}+a_{12}+\cdots+a_{20}&=(a_1+10d)+(a_2+10d)+\cdots+(a_{10}+10d)=\\
&=a_1+a_2+\cdots+a_{10}+100d=s_1+100d.
\end{aligned}
$$

Līdzīgi pierāda, ka katru nākošo $10$ locekļu summa ir par $100d$ lielāka par iepriekšējo; tātad šīs summas veido aritmētisku progresiju.


# <lo-sample/> LV.NOL.1992.10.2

Skaitļu virkne $(a_i)$ tiek definēta šādi:

$$a_1=19,\ a_2=32;\quad a_{n+2}=a_n+a_{n+1}, \text{ ja } n=1,2,3,\ldots .$$

Atrast skaitļu $a_{1991}$ un $a_{1992}$ lielāko kopīgo dalītāju.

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

Atzīmēsim lielākā kopīgā dalītāja pamatīpašību:

$$(a,b)=(a,b+ka),$$

kur $k$ -- patvaļīgs vesels skaitlis. Tātad

$$(a_{1991},a_{1992})=(a_{1991},a_{1992}-a_{1991})=(a_{1991},a_{1990})=(a_{1991}-a_{1990},a_{1990})=(a_{1989},a_{1990})=\cdots=(a_1,a_2)=(19,32)=1.$$


# <lo-sample/> LV.NOL.1992.10.3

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

$$x^2=x-a \quad \text{vai} \quad x^2=a-x.$$

Tātad uzrādītajiem vienādojumiem kopā jābūt trim saknēm. Tas iespējams trīs gadījumos:

1) Pirmajam vienādojumam ir viena sakne, otrajam -- divas, atšķirīgas no pirmā vienādojuma saknes. Tātad pirmā vienādojuma $x^2-x+a=0$ diskriminants

$$D=1-4a=0 \quad \Rightarrow \quad a=\frac{1}{4}.$$

2) Otrajam vienādojumam ir viena sakne, pirmajam -- divas, atšķirīgas no otrā vienādojuma saknes. Līdzīgi iegūstam, ka $a=-\frac{1}{4}$.

3) Abiem vienādojumiem ir divas saknes, bet viena ir kopīga. Apzīmēsim kopīgo sakni ar $c$. Iegūstam divas vienādības

$$\begin{cases}
c^2=c-a,\\
c^2=a-c
\end{cases}
\quad \Rightarrow \quad c-a=a-c \quad \Rightarrow \quad c=a.$$

Ievietojot pirmajā vienādībā $c=a$, iegūstam $a^2=a-a=0 \quad \Rightarrow \quad a=0$.

Pārbaude parāda, ka visas trīs iegūtās $a$ vērtības der.


# <lo-sample/> LV.NOL.1992.10.4

Uz trijstūra $\triangle ABC$ malām $AB$, $BC$, $CA$ ņemti atbilstoši punkti $M$, $N$, $K$; nogriežņi $AN$, $BK$, $CM$ krustojas punktā $O$. Pierādīt, ka

$$\frac{ON}{AN}+\frac{OK}{BK}+\frac{OM}{CM}=1.$$

Skat. 42.1. zīm.

![](LV.NOL.1992.10.4.png){ width=200px }

42.1. zīm.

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

Aplūkosim 42.7. zīm.

![](LV.NOL.1992.10.4A.png){ width=200px }

42.7. zīm.

Trijstūra $CAB$ augstums pret malu $CB$ attiecas pret trijstūra $COB$ augstumu pret malu $CB$ tāpat kā $AN$ pret $ON$. No šejienes seko, ka $\frac{ON}{AN}=\frac{S_{COB}}{S_{CAB}}$. Līdzīgi pierāda vienādības $\frac{OK}{BK}=\frac{S_{AOB}}{S_{ACB}}$ un $\frac{OM}{CM}=\frac{S_{BOC}}{S_{ABC}}$. Tātad

$$
\frac{ON}{AN}+\frac{OK}{BK}+\frac{OM}{CM}=\frac{S_{COB}}{S_{CAB}}+\frac{S_{AOB}}{S_{ACB}}+\frac{S_{BOC}}{S_{ABC}}=\frac{S_{ABC}}{S_{ABC}}=1.
$$


# <lo-sample/> LV.NOL.1992.10.5

Trijstūrī $\triangle ABC$ punkts $M$ ir malas $BC$ viduspunkts. Zināms, ka $\angle MAC=15^{\circ}$ un $\angle BAM=\angle ACB$ (skat. 42.2. zīm.). Aprēķināt leņķi $\angle ACB$.

![](LV.NOL.1992.10.5.png){ width=250px }

42.2. zīm.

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

Aplūkosim zīm. 42.8.

![](LV.NOL.1992.10.5A.png){ width=250px }

42.8. zīm.

Apzīmēsim ap trijstūri $AMC$ apvilktās riņķa līnijas $\omega$ centru ar $O$, bet rādiusu ar $R$. Tad $\angle MOC=2\angle MAC=30^{\circ}$ (kā centra leņķis un ievilktais leņķis, kas balstās uz vienu loku).

Tā kā $\angle MCA$ ir ievilkts leņķis un $\angle MCA=\angle MAB$, tad $\angle MAB$ ir hordas pieskares leņķis un $AB$ ir riņķa līnijas $\omega$ pieskare; tātad $\angle OAB=90^{\circ}$.

Punkta $M$ attālums līdz $OC$ ir $OM\cdot \sin \angle MOC=\frac{R}{2}$, tāpēc $B$ attālums līdz $OC$ ir $2\cdot \frac{R}{2}=R=OA$. Tāpēc

$$
AB\parallel OC;\ \angle AOC=90^{\circ}\ \text{un}\ \angle CAO=\angle ACO=45^{\circ}.
$$

No šejienes seko, ka

$$
\angle ACB=\angle MAB=\angle BAC-\angle MAC=45^{\circ}-15^{\circ}=30^{\circ}.
$$


# <lo-sample/> LV.NOL.1992.11.1

Atrast visus tādus polinomus $P(x)$ un $Q(x)$, ka
$$
\left(P(x)\cdot Q(x)\right)'=P'(x)\cdot Q'(x).
$$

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

Ja $P(x)$ vai $Q(x)$ ir nulles polinoms, tad otrs var būt jebkāds polinoms (to var viegli pārbaudīt).

Ja viens no polinomiem ir konstante, piemēram, $P(x)=a,\ a\ne 0$. Tad $P'(x)=0$ un $(a\cdot Q(x))'=0\cdot Q'(x)=0$; tātad $Q'(x)=0$ un $Q(x)=b$. Tātad otrs variants ir, ka abi polinomi ir patvaļīgas konstantes.

Ja neviens no polinomiem nav konstante un $P(x)$ pakāpe ir $n$, bet $Q(x)$ pakāpe ir $m$, tad $(P(x)Q(x))'$ pakāpe ir $m+n-1$, bet $P'(x)Q'(x)$ pakāpe ir $m+n-2$. Tātad šajā gadījumā vienādība nav iespējama.


# <lo-sample/> LV.NOL.1992.11.2

Taisnleņķa trijstūrī hipotenūza un mediāna pret vienu no katetēm veido leņķi $\alpha$. Pierādiet, ka $\sin\alpha\leq \frac{1}{3}$.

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

Aplūkosim 42.9. zīm.

![](LV.NOL.1992.11.2A.png){ width=200px }

42.9. zīm.

Pret trijstūra $ABC$ hipotenūzu $AB$ novelkam mediānu $CS$. Tad $CS=\frac{1}{2}AB=AS$.

Apzīmēsim mediānu krustpunktu ar $O$. Tad $OS=\frac{1}{3}CS=\frac{1}{3}AS$. No šejienes seko prasītais:

$$
\sin\alpha=\frac{SP}{AS}\leq\frac{OS}{AS}=\frac{1}{3}.
$$


# <lo-sample/> LV.NOL.1992.11.3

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

![](LV.NOL.1992.11.3A.png){ width=150px }

43.4. zīm.

Tas sastāv no diviem nogriežņiem, kuru garumi ir $a\sin\beta$ un $a\sin\gamma$. Tātad

$$
\sin\alpha=\sin\beta+\sin\gamma.
$$


# <lo-sample/> LV.NOL.1992.11.4

Pārveidojot daļu $\frac{5}{2}$ decimāldaļskaitlī, tās pierakstā izmanto tos pašus ciparus tai pašā daudzumā, ko sākotnējās daļas pierakstā: $\frac{5}{2}=2{,}5$. Vai pastāv tāds naturāls $m$, ka tāda pati īpašība piemīt daļai

**(A)** $\frac{m}{1992}$,

**(B)** $\frac{m}{8}$,

**(C)** $\frac{m}{16384}$?

(Skaitītājam $m$ jābūt naturālam skaitlim, kas nedalās ar $10$; nulles decimāldaļas beigās netiek rakstītas.)

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, tādu daļu nav. Sadalīsim skaitli $1992$ pirmreizinātājos:

$$
1992=2^3\cdot 3\cdot 83;
$$

Nesaīsināma racionāla daļa pārveidojas par galīgu decimālskaitli tad un tikai tad, kad tās saucējs satur tikai pirmreizinātājus $2$ un $5$; šajā gadījumā ir arī pirmreizinātājs $3$, tātad rezultātā iegūsim bezgalīgu periodisku decimāldaļu, un prasītā vienādība nav iespējama.

**(B)** Tas ir iespējams; piemēram,
$$
\frac{22514}{8}=2814{,}25.
$$

**(C)** Nē, tādu daļu nav. Šāda vienādība dod pretrunu pēc moduļa $9$.


# <lo-sample/> LV.NOL.1992.11.5

Funkcija $f(n)$ definēta naturālām $n$ vērtībām, un tās vērtības ir naturāli skaitļi. Visiem naturāliem $a$ un $b$ pastāv vienādība
$$
f(f(a)+f(b))=a+b.
$$
Atrast visas tādas funkcijas $f(n)$.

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

Vispirms pierādīsim, ka funkcija $f$ ir injektīva. Ja $f(u)=f(v)$, tad jebkuram naturālam $c$ ir
$$
f(f(u)+f(c))=u+c,\qquad f(f(v)+f(c))=v+c.
$$
Kreisās puses ir vienādas, tātad $u+c=v+c$ un $u=v$.

Tāpēc, ja $a+b=c+d$, tad
$$
f(f(a)+f(b))=a+b=c+d=f(f(c)+f(d)),
$$
un no injektivitātes seko
$$
f(a)+f(b)=f(c)+f(d).
$$
Tātad $f(a)+f(b)$ vērtība ir atkarīga tikai no skaitļu $a$ un $b$ summas. Tas nozīmē, ka
$$
f(n+1)+f(1)=f(n)+f(2),
$$
tātad
$$
f(n+1)-f(n)=f(2)-f(1).
$$

Tātad $f(n)$ ir aritmētiska progresija: $f(n)=dn+c$.

Tālāk, ievietojot pamatidentitātē vērtības $a=1$, $b=1$ un $a=2$, $b=1$, iegūstam
$$
f(f(1)+f(1))=2,
$$
$$
f(f(2)+f(1))=3.
$$
Tā kā $f(n)=dn+c$, tad
$$
f(1)=d+c,\qquad f(2)=2d+c.
$$
Tāpēc
$$
f(f(1)+f(1))=f(2d+2c)=d(2d+2c)+c=2,
$$
$$
f(f(2)+f(1))=f(3d+2c)=d(3d+2c)+c=3.
$$
Risinot vienādojumu sistēmu
$$
\begin{cases}
2d^2+2dc+c=2,\\
3d^2+2dc+c=3,
\end{cases}
$$
iegūstam $d^2=1$ (tātad $d=1$, jo funkcijas vērtības ir naturāli skaitļi) un $c=0$.

Tātad
$$
f(n)=n.
$$


# <lo-sample/> LV.NOL.1992.12.1

Atrisināt vienādojumu
$$
\sin x\cdot \sin 2x=1.
$$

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

No nevienādībām $|\sin x|\le 1$ un $|\sin 2x|\le 1$ seko, ka prasītā vienādība var izpildīties tikai, ja $\sin x=\sin 2x=\pm 1$. Taču tas nav iespējams, jo no vienādības $\sin x=\pm 1$ seko, ka $\cos x=0$ un $\sin 2x=2\sin x\cdot \cos x=0$.

Tātad vienādojumam nav atrisinājumu.


# <lo-sample/> LV.NOL.1992.12.2

Dots, ka $x>1$ un $y>1$. Pierādīt, ka $\log_x y+\log_y x\geq 2$.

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

Ievērosim, ka $\log_x y\cdot \log_y x=\log_x x=1$. Apzīmēsim $\log_x y=a$. Tad mums ir jāpierāda nevienādība

$$a+\frac{1}{a}\ge 2,$$

kur $a$ pozitīvs skaitlis.

Tā seko no nevienādības starp skaitļu vidējo aritmētisko un vidējo ģeometrisko. Tiešām

$$a+\frac{1}{a}\ge 2\sqrt{a\cdot\frac{1}{a}}=2.$$


# <lo-sample/> LV.NOL.1992.12.3

Trijstūra piramīdas iekšpusē atrodas punkts $P$. Caur to novilktas četras dažādas plaknes, kas katra paralēla vienai no piramīdas skaldnēm. Cik daļās šīs plaknes sadala piramīdu?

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

Piramīda sadalās $14$ daļās.


# <lo-sample/> LV.NOL.1992.12.4

Dots, ka $0 \leq x, y, z \leq 1$. Atrast izteiksmes
$$
S = x^3 + y^3 + z^3 - x^2y - y^2z - z^2x
$$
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

$$
1-S=(1-z^3)+x^2(y-x)+y^2(z-y)+z^2x \ge 0.
$$

Ja $0 \le y \le x \le z \le 1$, tad

$$
1-S=(1-z^3)+x(z^2-x^2)+y(x^2-y^2)+y^2z \ge 0.
$$

Citi gadījumi reducējas uz vienu no apskatītajiem. Tātad $S \le 1$. Ja, piemēram, $x=1$ un $y=z=0$, tad $S=1$. Tātad meklējamā lielākā vērtība ir $1$.


# <lo-sample/> LV.NOL.1992.12.5

Kvadrāts sastāv no $12 \cdot 12$ rūtiņām. Figūra “tīģeris” ar vienu gājienu pārvietojas vienlaicīgi par $2$ rūtiņām horizontālā un $3$ rūtiņām vertikālā virzienā vai par $3$ rūtiņām horizontālā un $2$ rūtiņām vertikālā virzienā, protams, neizejot ārpus kvadrāta robežām.

Vai “tīģeris” var apstaigāt visas rūtiņas, katrā nonākot tieši vienu reizi, un ar pēdējo gājienu atgriezties sākotnējā rūtiņā?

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

Nē, nevar. Iekrāsosim rūtiņas šaha galdiņa kārtībā. Skaidrs, ka katrā gājienā tīģeris pāriet uz pretējās krāsas lauciņu.

No otras puses, sauksim $1.$, $2.$, $6.$, $7.$, $11.$, $12.$ horizontāles par labām, bet citas -- par sliktām. Labo un slikto rūtiņu skaits ir vienāds. No katras labās rūtiņas tīģeris var aiziet tikai uz slikto rūtiņu. Tas nozīmē, ka arī no sliktās rūtiņas viņam jāatgriežas labā rūtiņā. Bet, tātad, viņam jāmaina labās un sliktās rūtiņas tādā pašā kārtībā kā baltās un melnās; tas nozīmē, ka visas labās rūtiņas ir vienas krāsas, bet tā ir pretruna.
