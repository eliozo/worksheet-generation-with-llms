# <lo-sample/> LV.NOL.1986.4.1

Cik dažādus četrciparu skaitļus var izveidot no cipariem $1$, $9$, $8$, $6$, katru no tiem izmantojot tieši vienu reizi?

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

Aplūkosim četrciparu skaitli $\overline{abcd}$. Pirmo ciparu $a$ var izvēlēties četros veidos; otro -- trīs veidos; trešo -- divos veidos; pēdējais ir viennozīmīgi noteikts. Tātad var izveidot $4 \cdot 3 \cdot 2 \cdot 1=24$ šādus skaitļus.


# <lo-sample/> LV.NOL.1986.4.2

Ciema forma ir taisnstūris. Taisnstūra kontūra ir šoseja. Ciems ar ielām sadalīts $12$ kvadrātiskos kvartālos; katra kvartāla malas garums ir $200$ m. Visu ielu kopējais garums ir $3200$ m (neskaitot šosejas posmus). Atrast šosejas garumu.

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

Tā kā $\frac{3200}{200}=16$, tad kopā jābūt $16$ iekšējiem kvartālu malu nogriežņiem.

Ciema izmēri var būt šādi:

**(A)** $1 \cdot 12$; tad veidojas $11$ iekšējie nogriežņi;

**(B)** $2 \cdot 6$; tad veidojas $16$ iekšējie nogriežņi;

**(C)** $3 \cdot 4$; tad veidojas $17$ iekšējie nogriežņi.

Tātad ciems sadalīts $2 \cdot 6$ kvartālos, un tā perimetrs sastāv no $2 \cdot (2+6)=16$ nogriežņiem; tātad šosejas garums ir $16 \cdot 200=3200$ m.


# <lo-sample/> LV.NOL.1986.4.3

Teiksim, ka trijstūris $X$ balstās uz trijstūra $Y$, ja viena no $X$ virsotnēm atrodas kādas $Y$ malas iekšējā punktā (ne virsotnē), bet citu kopēju punktu trijstūriem $X$ un $Y$ nav (skat. 36.1. zīm.).

![](LV.NOL.1986.4.3.png){ width=200px }

36.1. zīm.

Vai var uzzīmēt

**(A)** tādus trijstūrus $A$, $B$, $C$, ka $A$ balstās uz $B$, $B$ balstās uz $C$ un $C$ balstās uz $A$;

**(B)** tādus trijstūrus $A$, $B$, $C$ un $D$, ka $A$ balstās uz $B$, $B$ balstās uz $C$, $C$ uz $A$, $C$ uz $D$, $A$ uz $D$, $B$ uz $D$;

**(C)** tādus trijstūrus $A$, $B$, $C$, $D$, $E$, ka $A$ balstās uz $B$, $C$, $D$ un $E$, $B$ balstās uz $C$, $D$ un $E$, $C$ balstās uz $D$ un $E$, $D$ balstās uz $E$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** To var izdarīt (skat. 36.3. zīm.).

![](LV.NOL.1986.4.3A.png){ width=150px }

36.3. zīm.

**(B)** To var izdarīt (skat. 36.4. zīm.).

![](LV.NOL.1986.4.3B.png){ width=200px }

36.4. zīm.

**(C)** To nevar izdarīt, jo viens trijstūris $A$ nevar balstīties uz vairāk kā trim trijstūriem, jo tam ir tikai $3$ virsotnes.


# <lo-sample/> LV.NOL.1986.4.4

Kvadrāts sastāv no $1000 \times 1000$ rūtiņām. Tā kreisajā apakšējā stūrī atrodas šaha zirdziņš. Pierādīt, ka ar to var izdarīt pēc kārtas $999$ gājienus tā, ka zirdziņš katrā rindiņā un katrā kolonnā būs atradies tieši vienu reizi (ieskaitot sākuma pozīciju).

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

Pirmos četrus gājienus zirdziņš izdara tā, kā parādīts 36.5. zīm.

![](LV.NOL.1986.4.4A.png){ width=150px }

36.5. zīm.

Tagad katrā no pirmajām četrām rindām un kolonnām zirdziņš atradies vienu reizi un atrodas kvadrāta stūrī, kura izmēri ir $996 \cdot 996$. Turpinot apgaitu šādā veidā, iegūsim prasīto.


# <lo-sample/> LV.NOL.1986.4.5

Rindā uzrakstīti skaitļi

$$1\ 2\ 3\ 4\ 5\ 6\ 7\ 8\ 9.$$

Vai var starp katriem diviem blakus esošiem cipariem ievietot "$+$" vai "$-$" zīmi tā, lai iegūtās izteiksmes vērtība būtu

**(A)** $30$,

**(B)** $31$?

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

**(A)** Dotajā izteiksmē ir pieci nepāra skaitļi; tātad kopējā summa būs nepāra skaitlis, un tas nevar būt vienāds ar $30$.

**(B)** To var izdarīt, piemēram, tā:

$$1+2-3-4+5+6+7+8+9=31.$$


# <lo-sample/> LV.NOL.1986.5.1

Uz skaitļu ass atzīmēti vairāki punkti. To attēloto skaitļu summa ir $243$. Visus punktus pabīdīja par $3$ vienībām pa labi. Vai to skaitļu summa, kurus attēlo jauniegūtie punkti, var būt

**(A)** $1986$?

**(B)** $1987$?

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

**(A)** Ja visus skaitļus (to skaits ir $n$) pabīdīja par $3$ vienībām pa labi, tad ieguvām summu $243+3n$. Ja $243+3n=1986$, tad $n=\frac{1986-243}{3}=581$.

Ja izvēlēsimies $581$ punktu, tad iegūsim prasīto.

**(B)** Šajā gadījumā iegūstam vienādību $243+3n=1987$; bet tādā gadījumā $n=\frac{1987-243}{3}=581\frac{1}{3}$ nav vesels skaitlis; pretruna. Tātad tas nav iespējams.


# <lo-sample/> LV.NOL.1986.5.2

Pionieru nometnē atpūšas $100$ bērni. No tiem $95$ ir bijuši Rīgā, $85$ Liepājā, $75$ Cēsīs un $65$ Ventspilī. Pierādiet, ka vismaz $20$ bērni ir bijuši visās četrās pilsētās.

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

No $95$ bērniem, kas ir bijuši Rīgā, vismaz $85-5=80$ ir bijuši Liepājā, vismaz $75-5=70$ ir bijuši Cēsīs un vismaz $65-5=60$ ir bijuši Ventspilī.

Tagad aplūkosim tikai tos $80$ bērnus, kas ir bijuši Rīgā un Liepājā. No šiem $80$ bērniem vismaz $70-15=55$ ir bijuši Cēsīs un vismaz $60-15=45$, kas bijuši Ventspilī.

Tagad aplūkosim tos $55$ bērnus, kas bijuši gan Rīgā, gan Liepājā, gan Cēsīs; no tiem vismaz $45-10=35$ bērni ir bijuši visās četrās pilsētās.


# <lo-sample/> LV.NOL.1986.5.3

Ja dots naturāls skaitlis, tad ar vienu operāciju atļauts tajā atrast vislielāko ciparu, pareizināt to ar $2$ un aizvietot visās vietās šo lielāko ciparu ar iegūto reizinājumu. No sākuma dots skaitlis $37$. Izpildām aprakstīto operāciju; ar iegūto skaitli atkal izpildām aprakstīto operāciju; ar iegūto skaitli atkal izpildām aprakstīto operāciju; utt. Cik ciparu būs skaitlim, ko iegūs pēc $1000$ operāciju izpildes?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzrakstīsim šo skaitļu virkni:

$a_1=37,\quad a_2=314,\quad a_3=318,$  
$a_4=3116,\quad a_5=31112,\quad a_6=61112,$  
$a_7=121112,\quad a_8=141114,\quad a_9=181118,$  
$a_{10}=11611116,\quad a_{11}=1112111112,\quad a_{12}=1114111114,\quad a_{13}=1118111118,$  
$a_{14}=111161111116,\quad a_{15}=11111211111112,\ldots$

Mums ir jāaprēķina, cik ciparu ir skaitlim $a_{1001}$. Ievērosim, ka, sākot ar $a_{10}$, izpildās īpašība: skaitļu virknes indeksam palielinoties par $4$, tā ciparu skaits palielinās par $4$. Tā kā skaitlim $a_{11}$ ir $10$ ciparu, tad skaitlim $a_{1001}$ ir $1000$ ciparu.


# <lo-sample/> LV.NOL.1986.5.4

Vai eksistē tāds divdesmitstūris, ka uz katras taisnes, uz kuras atrodas viena tā mala, atrodas vēl otra tā mala?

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

Jā, tāds divdesmitstūris eksistē; skat. 36.5. zīm.

![](LV.NOL.1986.5.4A.png){ width=150px }

36.5. zīm.


# <lo-sample/> LV.NOL.1986.5.5

Plakne sadalīta kvadrātiņos kā rūtiņu lapa. Rūtiņas malas garums ir $1$. Vienā rūtiņā atrodas figūra "žirafe". Ar vienu gājienu žirafe, kas atrodas patvaļīgā rūtiņā $A$, var pāriet vai nu uz rūtiņu, kas atrodas vienu vienību pa labi vai kreisi un trīs vienības uz leju vai augšu no $A$, vai arī uz rūtiņu, kas atrodas divas vienības pa labi vai kreisi un divas vienības uz leju vai augšu no $A$.

Vai žirafe, daudzkārt izdarot gājienus, var nonākt rūtiņā, kurai ir kopīga mala ar to, kurā žirafe atradās sākumā?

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

Rūtiņas iekrāsosim šahveida kārtībā; tad žirafe vienmēr pāriet uz savas krāsas lauciņu un nevar nonākt rūtiņā, kurai ir kopīga mala ar sākotnējo.


# <lo-sample/> LV.NOL.1986.6.1

Jānis uzzīmēja funkcijas $y=3x+3$ grafiku. Ļaunais burvis nodzēsa koordinātu asu bultiņas, apzīmējumus un varbūt aizstāja zīmējumu ar spoguļattēlu, vai pagrieza to (skat. 36.2. zīm.).  
Atjaunojiet zīmējumā visu nodzēsto!

![](LV.NOL.1986.6.1.png){ width=250px }

36.2. zīm.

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

Atjaunotais zīmējums parādīts 36.6. zīm.

![](LV.NOL.1986.6.1A.png){ width=250px }

36.6. zīm.


# <lo-sample/> LV.NOL.1986.6.2

Uzzīmēt divus astoņstūrus tā, ka katra no pirmā astoņstūra malām krusto katru no otrā astoņstūra malām.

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

Skat. 36.7. zīmējumu.

![](LV.NOL.1986.6.2A.png){ width=450px }

36.7. zīm.


# <lo-sample/> LV.NOL.1986.6.3

No skaitļa $1985$ atņēma tā ciparu summu, no rezultāta -- tā ciparu summu, utt.

**(A)** Pierādiet, ka noteikti kādreiz iegūsim viencipara skaitli.

**(B)** Kāds tas būs?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Atņemot no skaitļa tā ciparu summu iegūstam skaitli, kas dalās ar $9$. Ja skaitlis nav viencipara, tad tā ciparu summa ir mazāka par pašu skaitli.

**(B)** Iegūt nulli var iegūt tikai no viencipara skaitļa, un rezultātā šajā virknē būs viencipara skaitlis, kas dalās ar $9$ -- tātad tas būs skaitlis $9$.


# <lo-sample/> LV.NOL.1986.6.4

Kvadrāts sastāv no $5 \cdot 5$ rūtiņām. Pierādiet, ka tajā var nokrāsot $9$ rūtiņas tā, lai vienlaicīgi izpildītos šādas īpašības:

**(A)** nevienā kvadrātā $2 \cdot 2$ rūtiņas nav nokrāsots vairāk par divām rūtiņām,

**(B)** lai kuru vēl nenokrāsotu rūtiņu mēs nokrāsosim, **(A)** īpašība vairāk nebūs spēkā.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt, piemēram, kā parādīts 36.8. zīm.

![](LV.NOL.1986.6.4A.png){ width=100px }

36.8. zīm.


# <lo-sample/> LV.NOL.1986.6.5

Uz tāfeles sākumā uzrakstīti skaitļi $1, 2, 3, \ldots, n$. Ar vienu gājienu atļauts nodzēst divus uzrakstītos skaitļus, to vietā uzrakstot viņu vidējo aritmētisko, kas noapaļots uz leju līdz veselam skaitlim. (Piemēram, $3$ un $5$ aizstāj ar $4$; $5$ un $6$ aizstāj ar $5$.) Ar iegūto skaitļu sistēmu atkal atļauts darīt to pašu, utt. Tā rīkojamies, kamēr uz tāfeles paliek viens skaitlis:

**(A)** vai tas var būt $1$?

**(B)** kāda var būt vislielākā šī skaitļa vērtība?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, var iegūt skaitli $1$. Ja mēs pirmo operāciju pielietojam skaitļiem $n$ un $n-1$, tad iegūstam skaitļu kopu $1,\ 2,\ \ldots,\ n-1$. Atkārtojot šo operāciju ar skaitļiem $n-1$ un $n-2$, iegūstam skaitļu kopu $1,\ 2,\ldots,\ n-2$. Atkārtojot šīs operācijas, iegūstam skaitli $1$.

**(B)** Sākot izpildīt šīs operācijas no otra gala, mēs iegūsim skaitli $n-1$. Lielāku skaitli iegūt nevar, jo nevar iegūt otru skaitli $n$, kas būtu vajadzīgs pēdējās operācijas izpildei.


# <lo-sample/> LV.NOL.1986.7.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
\dfrac{3}{x}+\dfrac{4}{y}=11,\\
\dfrac{4}{x}+\dfrac{5}{y}=14.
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

Apzīmēsim $\frac{1}{x}=u$ un $\frac{1}{y}=v$. Iegūsim lineāru vienādojumu sistēmu:

$$
\begin{cases}
3u+4v=11,\\
4u+5v=14
\end{cases}
\Rightarrow 4\cdot(3u+4v)-3\cdot(4u+5v)=4\cdot 11-3\cdot 14
\Rightarrow v=2,\ u=1.
$$

Tātad $x=1$ un $y=\frac{1}{2}$.


# <lo-sample/> LV.NOL.1986.7.2

Vai izliektā četrstūrī $ABCD$ var vienlaicīgi pastāvēt sakarības

$$
BC=8,\quad AD=12,\quad AC=9,\quad BD=11
$$

?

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

Aplūkosim četrstūri $ABCD$ (skat. 36.9. zīm.).

![](LV.NOL.1986.7.2A.png){ width=250px }

36.9. zīm.

No trijstūra malu nevienādības seko, ka

$$
AC+BD=(AO+OD)+(BO+OC)>AD+BC.
$$

Taču $AC+BD=9+11=8+12=BC+AD$; pretruna. Tātad šāds četrstūris neeksistē.


# <lo-sample/> LV.NOL.1986.7.3

Volejbola turnīrā piedalās $10$ komandas. Katra ar katru spēlē vienu reizi. Par uzvaru komanda saņem vienu punktu, par zaudējumu $0$ punktus; neizšķirtu nav. Vai var gadīties, ka pēc visu spēļu izspēlēšanas atradīsies tādas četras komandas, kas kopā saņēmušas tieši $4$ punktus vairāk nekā pārējās?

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

Nē, tā nevar būt. Kopā komandas izspēlējušas $\frac{10\cdot 9}{2}=45$ spēles un saņēmušas $45$ punktus. Ja četras komandas ir kopā ieguvušas $n$ punktus, tad pārējās sešas $n-4$ punktus. Tātad $n+(n-4)=45 \Rightarrow 2n=49 \Rightarrow n=\frac{49}{2}$. Tā ir pretruna, jo $n$ jābūt veselam skaitlim.


# <lo-sample/> LV.NOL.1986.7.4

Plakne sadalīta kvadrātiņos kā rūtiņu lapa; viena kvadrātiņa malas garums ir $1$. Atzīmējam viena kvadrātiņa virsotni $O$. Cik dažādus nogriežņus ar garumu $\sqrt{1985}$ var novilkt tā, lai viens galapunkts atrastos punktā $O$, bet otrs -- kāda kvadrātiņa virsotnē?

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

No Pitagora teorēmas seko, ka mums jāatrod, cik atrisinājumu veselos skaitļos ir vienādojumam $x^2+y^2=1985$. Šim vienādojumam ir $8$ atrisinājumi:  
$(\pm31,\pm32),(\pm32,\pm31)$.


# <lo-sample/> LV.NOL.1986.7.5

Vai kāds no skaitļiem

**(A)** $2^{1986}+1986$,

**(B)** $2^{1986}+1985$ .

ir pirmskaitlis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Šis skaitlis dalās ar $2$; tātad nav pirmskaitlis.

**(B)** No kongruences $2^{1986}+1985\equiv(-1)^{1986}+2\equiv1+2\equiv0\pmod{3}$ seko, ka dotais skaitlis dalās ar $3$; tātad nav pirmskaitlis.


# <lo-sample/> LV.NOL.1986.8.1

Atrast tādu funkciju, kuras grafiks iegūstams no funkcijas $y=x^2$ grafika paralēlajā pārnesē un iet caur punktiem $(1,1)$ un $(2,2)$.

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

Šī ir funkcija $y=x^2+px+q$. Tā kā tās grafiks iet caur punktiem $(1,1)$ un $(2,2)$, tad iegūstam vienādojumu sistēmu

$$
\begin{cases}
1=1+p+q,\\
2=4+2p+q.
\end{cases}
$$

No šejienes iegūstam $p=-2$, $q=2$.

Tātad meklētā funkcija ir

$$
y=x^2-2x+2.
$$


# <lo-sample/> LV.NOL.1986.8.2

Trīs no skaitļiem $1001, 1002, 1003,\ldots,2000$ apzīmēti ar $a$, $b$ un $c$, bet trīs citi ar $d$, $e$ un $f$. Pierādīt, ka nevar gadīties, ka visi skaitļi

$$
\dfrac{a^2+b^2-c^2}{ab},\quad \dfrac{b^2+c^2-a^2}{bc},\quad \dfrac{a^2+c^2-b^2}{ac}
$$

ir lielāki par visiem skaitļiem

$$
\dfrac{d^2+e^2-f^2}{de},\quad \dfrac{d^2+f^2-e^2}{df},\quad \dfrac{f^2+e^2-d^2}{fe}.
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

Katru divu doto skaitļu summa lielāka par jebkuru citu. Tāpēc $a$, $b$, $c$ var uzskatīt par viena trijstūra malu garumiem, bet $d$, $e$, $f$ -- par otra trijstūra malu garumiem.

Tad apskatāmās izteiksmes ir abu trijstūru leņķu divkāršoti kosīnusi. Ja viena trijstūra visu leņķu kosīnusi būtu lielāki par otra trijstūra visu leņķu kosīnusiem, tad pirmā trijstūra visi leņķi būtu mazāki par otrā trijstūra visiem leņķiem, kas nav iespējams, jo katra trijstūra leņķu summa ir $180^{\circ}$.


# <lo-sample/> LV.NOL.1986.8.3

Trijstūrī $\triangle ABC$ novilkta mediāna $AM$. Uz tās ņemts tāds punkts $K$, ka $AK:KM=1:2$. Taisne $BK$ krusto malu $AC$ punktā $L$. Atrast attiecību $AL:LC$ (skat. 36.1. zīm.).

![](LV.NOL.1986.8.3.png){ width=250px }

36.1.zīm.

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

Aplūkosim 36.2. zīmējumu.

![](LV.NOL.1986.8.3A.png){ width=250px }

36.2.zīm.

Novelkam $MR \parallel BL$. No Talesa teorēmas seko vienādības

$$
\frac{AL}{LR}=\frac{AK}{KM}=\frac{1}{2},
$$

$$
\frac{LR}{RC}=\frac{BM}{MC}=1 \Rightarrow LC=2 \cdot LR \Rightarrow
$$

$$
\frac{AL}{LC}=\frac{AL}{2 \cdot LR}=\frac{1}{4}.
$$


# <lo-sample/> LV.NOL.1986.8.4

Skaitļi $x$ un $y$ ir dažādi un apmierina vienādību
$$
\frac{1}{1+x^2}+\frac{1}{1+y^2}=\frac{2}{1+xy}.
$$

Pierādīt, ka $xy=1$.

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

Pakāpeniski pārveidojot, iegūstam

$$
\frac{x^2+y^2+2}{1+x^2+y^2+x^2y^2}=\frac{2}{1+xy} \Rightarrow
$$

$$
2+2x^2+2y^2+2x^2y^2=x^2+y^2+2+x^3y+xy^3+2xy \Rightarrow
$$

$$
x^3y+xy^3-x^2-y^2=2x^2y^2-2xy \Rightarrow
$$

$$
xy(x^2+y^2)-(x^2+y^2)=2xy(xy-1) \Rightarrow
$$

$$
(x-y)^2(xy-1)=0.
$$

Tā kā $x \ne y$, tad $xy=1$.


# <lo-sample/> LV.NOL.1986.8.5

Augošas skaitļu virknes $a_1, a_2, a_3, \ldots$ locekļi ir naturāli skaitļi. Dots, ka $a_1=2$ un katram naturālam $k$ pastāv vienādība
$$
a_{a_k}=2k+1.
$$

Aprēķināt

**(A)** $a_2$,

**(B)** $a_{31}$,

**(C)** $a_{40}$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pakāpeniski atrodam

$$
a_2=a_{a_1}=2 \cdot 1+1=3.
$$

**(B)** Tālāk iegūstam

$$
a_3=a_{a_2}=2 \cdot 2+1=5,
$$

$$
a_5=a_{a_3}=2 \cdot 3+1=7,
$$

$$
a_7=a_{a_5}=2 \cdot 5+1=11,
$$

$$
a_{11}=a_{a_7}=2 \cdot 7+1=15,
$$

$$
a_{15}=a_{a_{11}}=2 \cdot 11+1=23,
$$

$$
a_{23}=a_{a_{15}}=2 \cdot 15+1=31,
$$

$$
a_{31}=a_{a_{23}}=2 \cdot 23+1=47.
$$

**(C)** Vēl

$$
a_{47}=a_{a_{31}}=2 \cdot 31+1=63.
$$

Starp $a_{31}$ un $a_{47}$ atrodas $15$ virknes locekļi. Starp $47$ un $63$ atrodas $15$ naturāli skaitļi.

Tā kā virknes locekļi ir naturāli skaitļi, un virkne ir augoša, tad

$$
a_{32}=48,\ a_{33}=49,\ldots,\ a_{40}=56.
$$


# <lo-sample/> LV.NOL.1986.9.1

Kuba $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir paralēlas; $ABCD$ ir kuba skaldne. Konstruēt zīmējumā kuba šķēlumu ar plakni, kas iet caur šķautņu $AD$ un $CC_1$ viduspunktiem un skaldnes $AA_1B_1B$ centru.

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

Skat. 36.3. zīm.

![](LV.NOL.1986.9.1A.png){ width=350px }

36.3. zīm.

Apzīmēsim šķēlējplakni ar $\alpha$, bet plakni, kas iet caur $AA_1$, $BB_1$, $CC_1$, $DD_1$ viduspunktiem -- ar $\beta$. Tā kā $\beta \parallel ABCD$, tad $\alpha$ šķēluma līnijas ar $\beta$ un $ABCD$ ir paralēlas. Bet $\alpha$ šķēluma līnija ar $\beta$ ir taisne $ON$. Tātad taisne $t$, kas vilkta caur $M$ paralēli $ON$, ir $\alpha$ šķēluma līnija ar $ABCD$. Tālākā konstrukcijas gaita:

$$
K=t\cap CD,
$$

$$
L=t\cap BC,
$$

$$
S=LN\cap BB_1
$$

$$
T=SO\cap AA_1.
$$

Meklējamais šķēlums ir $MKNST$.


# <lo-sample/> LV.NOL.1986.9.2

Atrisināt nevienādību
$$
\frac{(x+1)(x-3)^3\sqrt{5-x}}{x^2-5x+6}\geq 0.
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

Nevienādību pārveidojam formā

$$
\frac{(x+1)(x-3)^3\sqrt{5-x}}{(x-2)(x-3)}\ge 0.
$$

Ievērosim, ka $x\le 5$ un $x\ne 3$. Tālāk nevienādību pārveidojam šādi:

$$
\frac{(x+1)(x-3)^2}{x-2}\ge 0.
$$

Risinot ar intervālu metodi un ievērojot iepriekšējās nevienādības, iegūstam:

$$
x\in(-\infty,-1]\cup(2,3)\cup(3,5].
$$


# <lo-sample/> LV.NOL.1986.9.3

Triju argumentu funkcija $f(x,y,z)$ ir tāda, ka visām $x$, $y$ un $z$ vērtībām izpildās vienādība
$$
f(x,y,z)=2\cdot f(z,x,y).
$$
Atrast visas šādas funkcijas $f$ un pierādīt, ka citu bez atrastajām nav.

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

No dotā seko, ka

$$
f(x,y,z)=2f(z,x,y)=4f(y,z,x)=8f(x,y,z)\quad\Rightarrow
$$

$$
7f(x,y,z)=0.
$$

Pārbaude parāda, ka funkcija $f(x,y,z)=0$ apmierina uzdevuma nosacījumus, un citu šādu funkciju nav.


# <lo-sample/> LV.NOL.1986.9.4

Aprēķināt summu

$$
1+2x+3x^2+4x^3+\cdots+nx^{n-1}.
$$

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

Ievērosim, ka

$$
f(x)'=\left(1+x+x^2+\cdots+x^n\right)'=1+2x+3x^2+\cdots+nx^{n-1}.
$$

Tātad

$$
1+2x+3x^2+\cdots+nx^{n-1}=\left(1+x+x^2+\cdots+x^n\right)'=\left(\frac{x^{n+1}-1}{x-1}\right)'=
$$

$$
\frac{(n+1)x^n(x-1)-\left(x^{n+1}-1\right)}{(x-1)^2}.
$$


# <lo-sample/> LV.NOL.1986.9.5

Doti pieci skaitļi $a, b, c, d, e$. Zināms, ka starp tiem ir tādi, kas nav nulle. Apskatām visas iespējamās šo skaitļu summas pa trīs:

$$
a+b+c,\ a+b+d,\ldots,\ c+d+e.
$$

Kāds ir lielākais iespējamais tādu summu skaits, kuru vērtība ir $0$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sešas summas var būt vienādas ar $0$; piemēram, ja $a=2$, bet $b=c=d=e=-1$, tad

$$
a+b+c=a+b+d=a+b+e=a+c+d=a+c+e=a+d+e=0.
$$

Pieņemsim, ka septiņas summas ir $0$. Tās pavisam satur $21$ saskaitāmo. Tātad vismaz viens saskaitāmais --, piemēram, $a$ sastopams vismaz piecās no šīm summām. Apskatīsim visas sešas summas, kas satur $a$.

$$
\begin{array}{ll}
a+b+c & a+c+d \\
a+b+d & a+c+e \\
a+b+e & a+d+e.
\end{array}
$$

Piecas no tām ir vienādas ar $0$. Acīmredzami visi varianti ir līdzvērtīgi. Pieņemsim, ka

$$
a+b+c=a+b+d=a+b+e=a+c+d=a+c+e=0.
$$

No pirmo triju summu vienādības seko, ka $c=d=e$; tālāk no vienādības $a+b+e=a+c+d$ seko, ka $c=d=e=b$. Apzīmēsim $c=d=e=b=x$; tad $a=-2x$. Tādā gadījumā sešu summu vērtība ir $0$, bet četru summu vērtība ir $3x$. Lai septiņas summas būtu nulle, jābūt $x=0$; bet tad visi skaitļi ir nulles. Tā ir pretruna; tātad septiņas no apskatāmajām summām nevar būt vienādas ar nulli.


# <lo-sample/> LV.NOL.1986.10.1

Dots, ka $\sin\alpha+\cos\alpha=\sin\beta+\cos\beta$. Pierādīt, ka

$$
\sin 2\alpha=\sin 2\beta.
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

Kāpinot doto vienādību kvadrātā, iegūstam

$$
\sin^2\alpha+2\sin\alpha\cos\alpha+\cos^2\alpha=\sin^2\beta+2\sin\beta\cos\beta+\cos^2\beta \Rightarrow
$$

$$
1+\sin 2\alpha=1+\sin 2\beta \Rightarrow \sin 2\alpha=\sin 2\beta.
$$


# <lo-sample/> LV.NOL.1986.10.2

Dots, ka $n$ un $n^3+9$ ir pirmskaitļi. Aprēķināt $n$.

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

Ja $n=2$, tad $n^3+9=17$ arī ir pirmskaitlis.

Ja $n>2$, tad $n$ ir nepāra skaitlis; bet tādā gadījumā $n^3+9$ ir pāra skaitlis, kas lielāks par $2$, tātad nav pirmskaitlis.


# <lo-sample/> LV.NOL.1986.10.3

Telpā dotas divas šķērsas taisnes $t$ un $s$. Uz taisnes $t$ atzīmēti divi punkti $A$ un $B$, kuru attālumi līdz $s$ ir vienādi savā starpā.

Pierādīt, ka punkti $A$ un $B$ ir simetriski novietoti attiecībā pret taisņu $t$ un $s$ kopīgo perpendikulu.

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

Novelkam caur $t$ un $s$ paralēlas plaknes $\alpha$ un $\beta$; ar $OO_1$ apzīmējam $t$ un $s$ kopīgā perpendikula galapunktus, ar $A_1$ un $B_1$ -- punktu $A$ un $B$ ortogonālās projekcijas plaknē $\beta$, ar $A_2$ un $B_2$ -- punktu $A$ un $B$ ortogonālās projekcijas uz taisnes $s$.

Pēc triju perpendikulu teorēmas $A_1A_2\perp s$ un $B_1B_2\perp s$. Taisnleņķa trijstūros $AA_1A_2$ un $BB_1B_2$ ir vienādas hipotenūzas $AA_2$ un $BB_2$, kā arī katetes $AA_1$ un $BB_1$; tāpēc arī $A_1A_2=B_1B_2$. Tāpēc taisnleņķa trijstūri $O_1A_2A_1$ un $O_1B_2B_1$ ir kongruenti (pēc katetes un šaurā leņķa). Tāpēc $O_1A_1=O_1B_1$, bet tad arī $OA=OB$.


# <lo-sample/> LV.NOL.1986.10.4

Vai var atrast tādu punktu $O$ un slēgtu lauztu līniju, kas pati sevi nekrusto, ka katrai taisnei, kas iet caur $O$ ir tieši $1986$ kopīgi punkti ar lauzto līniju?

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

Jā, var atrast. Tādas lauztas līnijas konstruēšanas shēmu skat. 36.4. zīmējumā; te katrai taisnei ir tieši $6$ kopīgi punkti ar lauzto līniju.

![](LV.NOL.1986.10.4A.png){ width=250px }

36.4. zīm.


# <lo-sample/> LV.NOL.1986.10.5

Barons Minhauzens izgudrojis jaunu aritmētisku operāciju, kas katriem diviem reāliem skaitļiem piekārto trešo, un apzīmējis to ar $*$. Ir zināms, ka visiem $x, y$ un $z$ izpildās vienādības

**(A)** $\ (x+y)(x*y)=x^2*y^2,$

**(B)** $\ x*y=(x+z)*(y+z),$

**(C)** $\ 1*0=1.$

Izsakiet Minhauzena izgudroto operāciju ar jau pazīstamām.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionType:C: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $a$ -- patvaļīgs skaitlis, tad

$$
\left(\frac{a+1}{2}\right)^2 \ast \left(\frac{a-1}{2}\right)^2
=
\left(\frac{a+1}{2}+\frac{a-1}{2}\right)\cdot
\left(\frac{a+1}{2}\ast\frac{a-1}{2}\right)
=
$$

$$
a\cdot\left(\left(1+\frac{a-1}{2}\right)\ast\left(0+\frac{a-1}{2}\right)\right)
=
a\cdot(1\ast0)=a\cdot1=a.
$$

Tātad

$$
\left(\frac{a^2+1}{4}+\frac{a}{2}\right)\ast
\left(\frac{a^2+1}{4}-\frac{a}{2}\right)=a.
$$

jeb, pēc **(B)** īpašības

$$
x\ast y=
\left(\frac{x+y}{2}+\frac{x-y}{2}\right)\ast
\left(\frac{x+y}{2}-\frac{x-y}{2}\right)
=
$$

$$
\left(\frac{x-y}{2}\right)\ast\left(-\frac{x-y}{2}\right)=x-y,
$$

ko arī vajadzēja aprēķināt.


# <lo-sample/> LV.NOL.1986.11.1

Kāds ir lielākais kuba šķautņu skaits, ko var krustot plakne, kas neiet ne caur vienu kuba virsotni? Pamatot savu atbildi.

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

Skaidrs, ka plakne var šķelt $6$ kuba šķautnes. Ja tā krustotu vairāk par $6$ šķautnēm, tad krustojumā veidotos daudzstūris ar vairāk kā $6$ malām, jo katrā vietā, kur plakne krusto šķautni, daudzstūrim ir virsotne.

Bet kubam ir tikai $6$ skaldnes; uz katras no tām var būt tikai viena šķēluma daudzstūra mala. Tātad daudzstūrim nevar būt vairāk par $6$ malām.


# <lo-sample/> LV.NOL.1986.11.2

Dots, ka $f(x)=x^2+px+q$ ($p$ un $q$ -- konstanti skaitļi). Dots, ka vienādojumam $x^2+px+q=0$ ir saknes $x_1$ un $x_2$, pie tam $x_1<x_2$. Pierādīt, ka
$$
\int_{x_1}^{x_2} f(x)\,dx=\frac{1}{6}\cdot(x_1-x_2)^3.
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

Tā kā $x_1$ un $x_2$ ir vienādojuma saknes, tad
$$
p=-(x_1+x_2),\qquad q=x_1x_2.
$$
Tāpēc
$$
\begin{aligned}
\int_{x_1}^{x_2} f(x)\,dx
&=\int_{x_1}^{x_2} x^2\,dx-(x_1+x_2)\int_{x_1}^{x_2} x\,dx+x_1x_2\int_{x_1}^{x_2} dx=\\
&=\left.\frac{x^3}{3}\right|_{x_1}^{x_2}-(x_1+x_2)\left.\frac{x^2}{2}\right|_{x_1}^{x_2}+x_1x_2\cdot\left.x\right|_{x_1}^{x_2}=\\
&=\frac{x_2^3-x_1^3}{3}-(x_1+x_2)\frac{x_2^2-x_1^2}{2}+x_1x_2(x_2-x_1)=\\
&=\frac{1}{6}(x_1-x_2)^3.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1986.11.3

Dots, ka $n$ ir naturāls skaitlis. Atrisināt vienādojumu
$$
\cos^n x-\sin^{n+1}x=1.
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

Ja $n=1$, tad iegūstam
$$
\cos x-\sin^2 x=1,
$$
$$
\cos x-(1-\cos^2 x)=1,
$$
$$
\cos^2 x+\cos x-2=0.
$$
Tātad

a) $\cos x=1;\quad x=2\pi k\ (k\in\mathbb Z)$;

b) $\cos x=-2;$ neder.

Ja $n\ge 2$, pārrakstām vienādojumu formā
$$
\cos^n x-\sin^{n+1}x=\cos^2 x+\sin^2 x,
$$
$$
(\cos^2 x-\cos^n x)+(\sin^2 x+\sin^{n+1}x)=0. \qquad (*)
$$

Tā kā $0\le |\cos x|\le 1$ un $0\le |\sin x|\le 1$, tad
$$
\cos^2 x\ge \cos^n x\ \text{ un }\ \sin^2 x\ge -\sin^{n+1}x.
$$

Vienādība $(*)$ iespējama tikai tad, ja
$$
\cos^2 x=\cos^n x\ \text{ un }\ \sin^2 x+\sin^{n+1}x=0.
$$

Analizējot visas iespējas, iegūstam atbildi:
$$
x=2\pi k\ (k\in\mathbb Z), \text{ ja } n \text{ ir nepāra skaitlis;}
$$
$$
x=\pi k\ (k\in\mathbb Z),\quad x=2\pi k+\frac{3\pi}{2}\ (k\in\mathbb Z), \text{ ja } n \text{ ir pāra skaitlis.}
$$


# <lo-sample/> LV.NOL.1986.11.4

Riņķī ievilkts četrstūris $ABCD$ ar savstarpēji perpendikulārām diagonālēm (skat. 36.1. zīm.).

![](LV.NOL.1986.11.4.png){ width=200px }

36.1. zīm.

Riņķa centrs $O$ atrodas četrstūra iekšpusē. Pierādīt, ka $O$ attālums līdz malai $CD$ vienāds ar pusi no malas $AB$ garuma.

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

Apzīmēsim riņķa rādiusu ar $R$, bet $\angle ACB=\alpha$.

![](LV.NOL.1986.11.4A.png){ width=200px }

36.5. zīm.

No sinusu teorēmas $AB=2R\sin\alpha$. Tā kā $AC\perp BD$, tad $\angle DBC=90^{\circ}-\alpha$. Tad loka $\overset{\frown}{DC}$ leņķiskais lielums ir $\angle COD=180^{\circ}-2\alpha$; tāpēc $\angle COS=90^{\circ}-\alpha$. Bet tad
$$
OS=OC\cdot\cos(90^{\circ}-\alpha)=R\sin\alpha=\frac{1}{2}AB,
$$
ko arī vajadzēja pierādīt.


# <lo-sample/> LV.NOL.1986.11.5

Bezgalīgā naturālu skaitļu virknē $(a_n)$ visiem naturāliem $n$ izpildās vienādība
$$
a_{n+1}=\sqrt{\frac{a_n^2+a_{n+2}^2}{2}}.
$$
Dots arī, ka $a_1=1$. Aprēķināt $a_{1986}$.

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

Doto vienādību var pārveidot formā
$$
a_{n+1}^2=\frac{a_n^2+a_{n+2}^2}{2}.
$$

Tātad naturālu skaitļu kvadrāti $a_1^2,a_2^2,a_3^2,\ldots$ veido aritmētisku progresiju. Tā kā kvadrāti nav negatīvi, tad progresija ir konstanta vai augoša. Pierādīsim, ka tā nav augoša. Tad tā ir konstanta, tātad $a_{1986}=a_1=1$.

Pieņemsim pretējo, ka progresija $a_1^2,a_2^2,a_3^2,\ldots$ ir augoša ar diferenci $d$. Atradīsies tāds $a_k$, ka $a_k>d$. Tāpēc
$$
a_{k+1}^2-a_k^2\geq (a_k+1)^2-a_k^2=2a_k+1>d.
$$

Bet jābūt $a_{k+1}^2-a_k^2=d$. Iegūtā pretruna pierāda, ka progresija nevar būt augoša.
