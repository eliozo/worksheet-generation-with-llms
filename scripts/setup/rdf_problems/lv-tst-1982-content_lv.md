# <lo-sample/> LV.TST.1982.8_9.1

Atrisināt naturālos skaitļos vienādojumu sistēmu
$$
\begin{cases}
x^3-y^3-z^3=3xyz,\\
x^2=2(y+z).
\end{cases}
$$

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

No pirmā vienādojuma seko, ka $x>y$ un $x>z$. No otrā vienādojuma iegūstam

$$x^2=2\cdot(y+z)<2\cdot(x+x)\quad\Longleftrightarrow\quad x\cdot(x-4)<0.$$

Tā kā $x$ ir naturāls skaitlis, tad der tikai vērtības $x=1$, $x=2$, $x=3$. No otrā vienādojuma seko, ka $x$ ir pāra skaitlis; tātad $x=2$, $x^2=4=2\cdot(y+z)$, $y=z=1$. Pārbaude parāda, ka atrisinājums $(2,1,1)$ apmierina arī pirmo vienādojumu.


# <lo-sample/> LV.TST.1982.8_9.2

$A, B, C, D, E, F$ ir izliekta sešstūra pēc kārtas ņemtu malu viduspunkti. Pierādīt, ka slēgtās lauztās līnijas $ABCDEFA$ garums ir lielāks par šī sešstūra pusperimetru.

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

Skat. 32.4. zīm.

![](LV.TST.1982.8_9.2A.png){ width=300px }

32.4. zīm.

Tā kā $AB$ ir trijstūra $\triangle MKN$ viduslīnija, tad $AB=\frac{1}{2}\cdot MN$. Tāpēc, lai uzdevums būtu atrisināts, pietiek pierādīt, ka sešstūra $MKNLST$ perimetrs mazāks par tā sešu diagonāļu $MN$, $KL$, $NS$, $LT$, $SM$, $TK$ garumu summu. Katrai no diagonālēm aplūkojam divus tās malējos nogriežņus. Piemēram, diagonālei $MN$ tie ir nogriežņi $MA_1$ un $B_1N$. No trijstūra nevienādības seko, ka jau šo diagonāļu daļu summa lielāka par sešstūra perimetru. Tiešām, summējot nevienādības

$$MA_1 + A_1K > MK,\quad KB_1 + B_1N > KN,\quad NC_1 + C_1L > NL,$$

$$LD_1 + D_1S > LS,\quad SE_1 + E_1T > ST,\quad TF_1 + F_1M > TM,$$

iegūsim prasīto nevienādību.


# <lo-sample/> LV.TST.1982.8_9.3

Vai iespējams ar šaha zirdziņu apiet visus lauciņus uz galdiņa ar izmēriem $4\cdot 1982$ lauciņi tā, lai uz katra lauciņa zirdziņš nonāktu tieši vienu reizi un ar pēdējo gājienu atgrieztos uz tā lauciņa, uz kura atrodas sākumā?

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

Vispirms iekrāsosim galdiņu šahveida kārtībā. Skaidrs, ka zirdziņa kustības laikā krāsas mainīsies šādi: $m, b, m, b, m, b, \ldots$. Augšējo un apakšējo galdiņa rindas sauksim par ārējām. Ārējo un iekšējo lauciņu skaits ir vienāds. No katra ārēja lauciņa zirdziņš nonāk iekšējā lauciņā. Tā kā ārējo un iekšējo lauciņu skaits ir vienāds un zirdziņš apiet visus lauciņus, tad no katra iekšēja lauciņa tam jāiet uz ārējo lauciņu. Tas nozīmē, ka apgaitas laikā ārējie un iekšējie lauciņi arī mainīsies šādi: $\text{ā}, \text{ie}, \text{ā}, \text{ie}, \text{ā}, \text{ie}, \ldots$. Tā kā arī lauciņu krāsas mainās pamīšus, tad visu ārējo lauciņu krāsām ir jābūt vienādām. Iegūta pretruna, kas nozīmē, ka apiet šādu galdiņu zirdziņš nevarēs.


# <lo-sample/> LV.TST.1982.8_9.4

Riņķa līnijā ievilkts regulārs $10$-stūris un regulārs $9$-stūris, pie tam neviena $10$-stūra virsotne nesakrīt ne ar vienu $9$-stūra virsotni. Pierādīt, ka starp lokiem, kuros daudzstūru virsotnes sadala riņķa līniju, vismaz viena loka lielums nepārsniedz $2^{\circ}$.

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

Deviņstūra virsotnes sadala riņķa līniju $9$ lokos. Vismaz vienam no šiem lokiem pieder divas no desmitstūra virsotnēm. Tātad uz riņķa līnijas secīgi izvietoti punkti $A$, $B$, $C$, $D$, kur $A$ un $D$ — deviņstūra virsotnes, bet $B$ un $C$ — desmitstūra virsotnes.

Tā kā $\cup AD = 40^{\circ}$ un $\cup BC = 36^{\circ}$, tad $\cup AB + \cup CD = 4^{\circ}$. Tātad viens no šiem lokiem nepārsniedz $2^{\circ}$.


# <lo-sample/> LV.TST.1982.8_9.5

Vai var izrakstīt rindā

**(A)** naturālos skaitļus no $1$ līdz $4$,

**(B)** naturālos skaitļus no $1$ līdz $8$,

**(C)** naturālos skaitļus no $1$ līdz $16$ tādā kārtībā, lai nekādu divu uzrakstīto skaitļu vidējais aritmētiskais nebūtu vienāds ar kādu no skaitļiem, kas uzrakstīts starp tiem?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, var.

**(A)** $1, 3, 4, 2$.

**(B)** $2, 6, 8, 4, 1, 5, 7, 3$.

**(C)** $4, 12, 16, 8, 2, 10, 14, 6, 3, 11, 15, 7, 1, 9, 13, 5$.

Šos sakārtojumus iegūst induktīvi. Ja skaitļi $a_1, a_2, \ldots, a_n$ apmierina uzdevuma prasības, tad arī $2n$ skaitļi $2a_1, 2a_2, \ldots, 2a_n, 2a_1 - 1, 2a_2 - 1, \ldots, 2a_n - 1$ apmierina uzdevuma prasības.


# <lo-sample/> LV.TST.1982.10.1

Skaitļa $1982^{1982}+1$ ciparu summa ir $A$. Skaitļa $A$ ciparu summa ir $B$. Skaitļa $B$ ciparu summa ir $C$. Skaitļa $C$ ciparu summa $D$. Atrast $D$.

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

Tā kā $1982^{1982} + 1 < 10000^{2000} = 10^{8000}$, tad sākotnējam skaitlim ir ne vairāk kā $8000$ ciparu. Tāpēc tā ciparu summa $A$ nepārsniedz $9 \cdot 8000 = 72000$. Līdzīgi iegūstam $B \leq 45$, $C \leq 12$, $D \leq 9$. Tā kā skaitlis un tā ciparu summa dod vienādus atlikumus pēc moduļa $9$, tad $1982^{1982} + 1 \equiv D \pmod 9$.

Tālāk veicam aprēķinus pēc moduļa $9$.

$$1982^{1982}+1=2^{6\cdot330+2}+1=64^{330}\cdot2^2+1=1^{330}\cdot4+1=5\pmod{9}.$$

Tātad $D=5$.


# <lo-sample/> LV.TST.1982.10.2

Tenisa turnīrā piedalījās $n$ vīrieši $2n$ jaunieši. Katrs dalībnieks ar katru citu spēlēja tieši vienu reizi (neizšķirtu nebija). Kopējais vīriešu uzvaru skaits attiecas pret kopējo jauniešu uzvaru skaitu kā $7:5$. Atrast $n$.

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

Turnīrā vīrieši savā starpā izspēlēja $\frac{n(n-1)}{2}$ spēles un izcīnīja tikpat uzvaras. Jaunieši izspēlēja $n(2n-1)$ spēles un izcīnīja tikpat uzvaras. Vīrieši pret jauniešiem nospēlēja $2n^2$ spēles. Ja $x$ spēlēs uzvarēja vīrieši, tad kopējais vīriešu uzvaru skaits ir $\frac{n(n-1)}{2}+x$, bet kopējais jauniešu uzvaru skaits ir $n(2n-1)+(2n^2-x)$. Iegūstam vienādojumu

$$\frac{\frac{n(n-1)}{2}+x}{n(2n-1)+2n^2-x}=\frac{7}{5}.$$

To var pārveidot formā $24x=51n^2-9n$. Tā kā $x\leq2n^2$, tad $51n^2-9n\leq48n^2$, t.i. $n(n-3)\leq0$. Tā kā $n\ne0$, tad atliek pārbaudīt tikai vērtības $1$, $2$ un $3$. Izrādās, ka der tikai vērtība $n=3$. Tādā gadījumā $x=18$.

Šī $n$ vērtība der. Ja turnīrā piedalās $3$ vīrieši un $6$ jaunieši un visi vīrieši spēlēs pret jauniešiem izcīna uzvaras, tad kopā vīrieši izcīna $21$ uzvaru, bet jaunieši — $15$ uzvaras.


# <lo-sample/> LV.TST.1982.10.3

Dots, ka $0<x_1,\ x_2,\ x_3,\ x_4<1$. Pierādīt nevienādību
$$
x_1+x_2+x_3+x_4-x_1x_2-x_2x_3-x_3x_4-x_4x_1<2.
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

Pārveidojot doto izteiksmi, iegūstam

$$
\begin{aligned}
x_1+x_2+x_3+x_4-x_1x_2-x_2x_3-x_3x_4-x_4x_1={}&\\
x_1(1-x_2)+x_2(1-x_3)+x_3(1-x_4)+x_4(1-x_1)<{}&\\
(1-x_2)+x_2+(1-x_4)+x_4=2.
\end{aligned}
$$


# <lo-sample/> LV.TST.1982.10.4

Vai plaknē var izvietot galīga skaita punktu sistēmu tā, lai katram punktam starp izvietotajiem punktiem būtu tieši $3$ vistuvākie?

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

Jā, to var izdarīt, piemēram, tā kā parādīts 32.5. zīmējumā. Zīmējumā uzzīmētie nogriežņi visi ir vienādi; to galapunkti atrodas prasītās punktu sistēmas punktos.

![](LV.TST.1982.10.4A.png){ width=250px }

32.5.zīm.


# <lo-sample/> LV.TST.1982.10.5

Dota kvadrātveida tabula, kas sastāv no $5 \cdot 5$ rūtiņām. Katrā rūtiņā ierakstīts naturāls skaitlis. Ar vienu gājienu atļauts izvēlēties jebkuru kvadrātu, kas satur $2 \cdot 2$ vai $3 \cdot 3$ rūtiņas, un katrā šī kvadrāta rūtiņā ierakstītajam skaitlim pieskaitīt vieninieku.

Vai noteikti var panākt, lai visās $25$ rūtiņās ierakstītie skaitļi vienlaikus dalītos ar $5$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ne noteikti.


# <lo-sample/> LV.TST.1982.11.1

Plaknē doti $1982$ punkti, no kuriem nekādi trīs neatrodas uz vienas taisnes. Pierādīt, ka var novilkt $991$ taisni tā, lai tās sadalītu plakni tādos apgabalos, ka neviens apgabals nesatur vairāk par vienu doto punktu. Vai novelkamo taišņu skaitu, t.i., $991$, nevar samazināt?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms parādīsim, ka taišņu skaitu nevar samazināt.

Apskatīsim regulāra $1982$-stūra virsotnes. Lai tās visas atdalītu vienu no otras, katra $1982$-stūra mala ir jākrusto ar vismaz vienu novilkto taisni; ja malu $MN$ nekrusto neviena novilktā taisne, tad virsotnes $M$ un $N$ nebūs atdalītas. Pavisam ir $1982$ malas, bet viena taisne var krustot ne vairāk kā $2$ malas. Tātad nepieciešamas vismaz $\frac{1982}{2}=991$ taisnes.

Vispirms izvēlēsimies virzienu tā, lai šajā virzienā neietu neviena no taisnēm, kas savieno dotos punktus. Izvēloties taisni šajā virzienā un paralēli to pārvietojot, novietosim to tā, ka taisnes $t$ abās pusēs atrodas vienāds skaits (t.i. $991$) punktu. Pēc tam izvēlamies taisni $l_1$, kas savieno divus punktus $M$ un $N$ taisnes $t$ dažādās pusēs un visi pārējie punkti atrodas vienā pusē no $l_1$. To nedaudz paralēli pārbīdot, punkti $M$ un $N$ būs atdalīti no citiem punktiem, kā arī savstarpēji ar taisni $t$. Turpinot šo procesu, katra nākošā taisne atdalīs $2$ punktus no visiem pārējiem. Skaidrs, ka pēdējie $2$ punkti atdalīsies automātiski. Tātad kopā būs vajadzīgas $1+\frac{1982-2}{2}=991$ taisnes.


# <lo-sample/> LV.TST.1982.11.2

Kāds ir mazākais šaurlenķa trijstūru skaits, kādā var sagriezt kvadrātu? Neviena dalījuma trijstūra virsotne nedrīkst atrasties cita trijstūra malas iekšējā punktā.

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

Kvadrātu var sagriezt $8$ šaurleņķa trijstūros tā kā parādīts zīmējumā.

![](LV.TST.1982.11.2A.png){ width=200px }

32.6. zīm.


# <lo-sample/> LV.TST.1982.11.3

Taisne $t$ krusto trīs trijstūra piramīdas augstumus. Pierādīt, ka $t$ krusto arī ceturto šīs piramīdas augstumu. (Ar piramīdas augstumu šeit saprotam taisni, kas iet caur virsotni perpendikulāri pretējai skaldnei.)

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

Apgalvojumu pierāda, izmantojot spēka momenta jēdziena matemātisko interpretāciju.


# <lo-sample/> LV.TST.1982.11.4

Dots, ka vienādojumam $x^4+ax^3+bx+c=0$ ir četras dažādas reālas saknes. Pierādīt, ka $ab<0$.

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

Uzdevuma pierādījums balstās uz faktu, ka taisne izliektas funkcijas grafiku var krustot ne vairāk kā divos punktos.


# <lo-sample/> LV.TST.1982.11.5

Katrā no trim valstīm dzīvo tieši $n$ zinātnieki. Katrs no viņiem sarakstās ar tieši $n+1$ zinātniekiem no abām pārējām valstīm kopā. Pierādīt, ka var izvēlēties katrā valstī pa vienam zinātniekam tā, ka visi trīs izraudzītie zinātnieki savā starpā sarakstās.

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

Aprēķināsim katra zinātnieka korespondentu skaitu gan vienā ārvalstī, gan otrā ārvalstī. Starp šiem $6n$ skaitļiem eksistē vismazākais (vai arī vairāki vismazākie); pieņemsim, ka tas ir $x$, un valsts $A$ zinātniekam $a$ valstī $B$ ir $x$ korespondentu. Tad valstī $C$ zinātniekam $a$ ir $n+1-x$ korespondentu.

Pieņemsim, ka $b$ ir viens no zinātnieka $a$ korespondentiem valstī $B$. Saskaņā ar skaitļa $x$ izvēli zinātniekam $b$ valstī $C$ ir vismaz $x$ korespondenti. Tātad zinātniekiem $a$ un $b$ valstī $C$ kopā ir vismaz $n+1-x+x=n+1$ korespondentu. Tā kā valstī $C$ ir tikai $n$ zinātnieku, tad tajā atradīsies tāds zinātnieks $c$, kas sarakstās gan ar $a$, gan ar $b$. Zinātniekus $a$, $b$, $c$ var pieņemt par meklētajiem zinātniekiem.
