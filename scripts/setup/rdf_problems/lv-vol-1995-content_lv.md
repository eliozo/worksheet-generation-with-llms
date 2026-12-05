# <lo-sample/> LV.VOL.1995.9.1

Dots, ka $x^3>2$. Pierādīt, ka

**(A)** $x^6>4$,

**(B)** $x^7>5$.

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

Dotās nevienādības $x^3>2$ abas puses ir pozitīvas. Tāpēc, ceļot to pakāpē ar naturālu kāpinātāju, atkal iegūst patiesas nevienādības.

**(A)** Ceļot $x^3>2$ kvadrātā, iegūst $x^6>4$.

**(B)** Pieņemsim no pretējā, ka $x^7\le 5$. Tad ($x>0$), ceļot šo nevienādību kubā, iegūst $x^{21}\le 125$. Bet, ceļot sākumā doto nevienādību septītajā pakāpē, iegūst $x^{21}>128$. Tā ir pretruna, tātad mūsu pieņēmums nepareizs, un $x^7>5$.


# <lo-sample/> LV.VOL.1995.9.2

Dots, ka $x$ un $y$ — naturāli skaitļi un $x+y=1995$.

Pierādīt, ka $x \cdot y$ nedalās ar $1995$.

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

Ievērosim, ka $1995=3\cdot 5\cdot 7\cdot 19$, kur $3$; $5$; $7$; $19$ — dažādi pirmskaitļi. Pieņemsim no pretējā, ka $x\cdot y$ dalās ar $1995$. Tad $x\cdot y$ dalās ar $3$, tāpēc vai nu $x$, vai $y$ dalās ar $3$. Tā kā $x+y=1995$, tad arī otrs no saskaitāmajiem $x$ un $y$ dalās ar $3$. Līdzīgi pierāda, ka gan $x$, gan $y$ dalās ar $5$; $7$; $19$. Tātad gan $x$, gan $y$ dalās ar $3\cdot 5\cdot 7\cdot 19=1995$. Tātad $x\ge 1995$ un $y\ge 1995$ un $x+y\ge 2\cdot 1995$. Tā ir pretruna ar nosacījumu $x+y=1995$.


# <lo-sample/> LV.VOL.1995.9.3

Divu koncentrisku riņķa līniju rādiusi ir $R$ un $r$ ($R>r$). Taisnstūra $ABCD$ virsotnes $A$ un $B$ atrodas uz lielākās riņķa līnijas, $C$ un $D$ — uz mazākās.

**(A)** Kāds ir lielākais iespējamais taisnstūra $ABCD$ laukums?

**(B)** Atrast, kādi šajā gadījumā ir tā malu garumi!

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Novelkam caur kopīgo centru $O$ taisni $t$, kas paralēla $AD$ un $BC$ un krusto malas $AB$ un $CD$ attiecīgi punktos $M$ un $N$. Tā kā $t\perp CD$, tad $M$ un $N$ ir attiecīgi $AB$ un $CD$ viduspunkti.

![](LV.VOL.1995.9.3A.png){ width=200px }

45.3. zīm.

Figūras $F$ laukumu apzīmēsim ar $[F]$.

**(A)** Iegūstam $[ABCD]=2[CNMB]=4[COB]$. Bet $[COB]\leq \frac{1}{2}OC\cdot OB=\frac{1}{2}R\cdot r$; maksimālais $[COB]$ ir tad, kad $CO\perp BO$, un šādā gadījumā $[COB]=\frac{1}{2}R\cdot r$, bet $[ABCD]=2R\cdot r$.

**(B)** Skaidrs, ka tad

$$BC=\sqrt{R^2+r^2},\quad \text{bet } AB=\frac{[ABCD]}{BC}=\frac{2R\cdot r}{\sqrt{R^2+r^2}}.$$

Vēl jāpaskaidro, ka situācija, kad $CO\perp BO$, ir iespējama.


# <lo-sample/> LV.VOL.1995.9.4

Plaknē doti $1995$ sarkani punkti; nekādi $3$ no tiem neatrodas uz vienas taisnes. Pierādīt, ka var novilkt riņķa līniju, kura iet caur $3$ sarkaniem punktiem un kuras iekšpusē sarkano punktu nav.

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

Aplūkosim visus attālumus starp pa pāriem ņemtiem dotajiem punktiem un atradīsim starp tiem vismazāko. Pieņemsim, ka tas ir starp punktiem $A$ un $B$. No visiem pārējiem dotajiem punktiem atradīsim to, no kura nogriezni $AB$ redz vislielākajā leņķī; pieņemsim, ka tas ir $C$.

![](LV.VOL.1995.9.4A.png){ width=200px }

45.4. zīm.

Mēs apgalvojam, ka punktus $A$, $B$, $C$ var ņemt par meklētajiem. Tiešām, saskaņā ar punktu $A$ un $B$ izvēli $AB\leq AC$ un $AB\leq BC$; tā kā pret garāko malu atrodas lielākais leņķis, tad $\angle ACB$ nav lielāks ne par vienu no abiem pārējiem, tātad $\angle ACB\leq 60^{\circ}$ un tāpēc $\overset{\frown}{AnB}\leq 120^{\circ}<\overset{\frown}{ACB}$. Ja novilktās riņķa līnijas iekšpusē būtu kāds dotais punkts $X$ “virs” taisnes $AB$, tad $\angle AXB>\angle ACB$ — pretruna; ja novilktās riņķa līnijas iekšpusē būtu kāds dotais punkts $Y$ “zem” taisnes $AB$, tad $\angle AYB>\frac{1}{2}\overset{\frown}{ACB}>\frac{1}{2}\overset{\frown}{AnB}=\angle ACB$ — pretruna.


# <lo-sample/> LV.VOL.1995.9.5

Katrs klases skolēns apmeklē divus pulciņus. Katriem diviem skolēniem var atrast vismaz vienu pulciņu, kuru viņi apmeklē. Pierādīt, ka ir pulciņš, kuru apmeklē vismaz divas trešdaļas visu klases skolēnu.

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

Ja ir tāds pulciņš, kuru apmeklē visi skolēni, viss kārtībā. Pieņemsim, ka tāda pulciņa nav. Izvēlamies vienu skolēnu $\alpha$; pieņemsim, ka tas apmeklē pulciņus $A$ un $B$. Jābūt kādam skolēnam $\beta$, kura pulciņu pāris nav $(A,B)$; tā kā $\alpha$ un $\beta$ jābūt kopīgam pulciņam, varam pieņemt, ka $\beta$ apmeklē pulciņus $A$ un $C$. Ir jābūt skolēnam $\gamma$, kas neapmeklē pulciņu $A$ (citādi visi apmeklētu pulciņu $A$, bet tā būtu pretruna ar pieņēmumu); tā kā $\gamma$ jābūt kopīgam pulciņam gan ar $\alpha$, gan ar $\beta$, tad $\gamma$ apmeklē $(B,C)$.

Mēs apgalvojam, ka citu pulciņu nav. Tiešām, ja kāds apmeklētu pulciņu $D$ un vēl kādu pulciņu $X$, tad pārim $(D,X)$ nevar būt kopīgs pulciņš ar pāriem $(A,B)$, $(A,C)$ un $(B,C)$ vienlaicīgi.

Tāpēc katrs skolēns apmeklē divus no trim pulciņiem $A$, $B$, $C$. Pieņemsim, ka skolēnu ir $n$ un katrs uzraksta uz atsevišķām zīmītēm savu pulciņu nosaukumus; kopā ir $n\cdot 2$ zīmītes, kas sadalās pa $3$ pulciņiem. Tāpēc vismaz viena pulciņa nosaukums uzrakstīts uz ne mazāk kā $\frac{1}{3}\cdot 2n=\frac{2}{3}n$ zīmītēm. Šis pulciņš arī ir meklējamais.


# <lo-sample/> LV.VOL.1995.10.1

Dots, ka vienādojuma $x^2+px+1=0$ saknes ir $\alpha$ un $\beta$, vienādojuma $x^2+qx+1=0$ saknes ir $\gamma$ un $\delta$.

Pierādīt, ka $(\alpha-\gamma)(\beta-\gamma)(\alpha-\delta)(\beta-\delta)=(q-p)^2$.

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

Izdarām pārveidojumus, apzīmējot doto izteiksmi ar $S$:

$$
S=(\alpha-\gamma)(\beta-\gamma)(\alpha-\delta)(\beta-\delta)=[\alpha \cdot \beta-(\alpha+\beta)\gamma+\gamma^2]\cdot[\alpha \cdot \beta-(\alpha+\beta)\delta+\delta^2].
$$

Saskaņā ar Vjeta teorēmu $\alpha+\beta=-p$ un $\alpha \cdot \beta=1$. Tāpēc

$$
S=[1-(-p)\cdot\gamma+\gamma^2]\cdot[1-(-p)\delta+\delta^2]=[\gamma^2+p\cdot\gamma+1]\cdot[\delta^2+p\delta+1].
$$

Tālāk summas pārveido, pieskaitot un atņemot vienu un to pašu lielumu, tādējādi

$$
S=[\gamma^2+q\cdot\gamma+1+p\cdot\gamma-q\cdot\gamma]\cdot[\delta^2+q\delta+1+p\delta-q\delta].
$$

Tā kā $\gamma$ un $\delta$ ir vienādojuma $x^2+qx+1=0$ saknes, tad

$$
\gamma^2+q\gamma+1=\delta^2+q\delta+1=0.
$$

Tāpēc, aizstājot izteiksmē $S$ attiecīgās summas ar $0$, iegūst

$$
S=[0+\gamma(p-q)]\cdot[0+\delta(p-q)]=\gamma\cdot\delta\cdot(q-p)^2.
$$

Saskaņā ar Vjeta teorēmu $\gamma\cdot\delta=1$. Tāpēc $S=(q-p)^2$.


# <lo-sample/> LV.VOL.1995.10.2

Neviens no četriem naturāliem skaitļiem $a; b; c; d$ nedalās ar $5$. Pierādīt, ka izteiksmē $\pm a \pm b \pm c \pm d$ var tā izvēlēties “$+$” un “$-$” zīmes skaitļu priekšā, lai iegūtās izteiksmes vērtība dalītos ar $5$.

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

Saskaņā ar doto, katrs no skaitļiem $a$; $b$; $c$; $d$, dalot ar $5$, dod vienu no reducētajiem atlikumiem $1$; $2$; $-1$; $-2$ (atlikumu $3$ aizstājam ar $-2$, atlikumu $4$ aizstājam ar $-1$). Pašu skaitļu kombinācijas vietā varam apskatīt reducēto atlikumu kombināciju. Tā kā $(-1)$ var brīvi pārvērst par $1$ (mainot zīmi) un $(-2)$ – par $2$, tad varam uzskatīt, ka katrs no skaitļiem $a$; $b$; $c$; $d$ aizstāts ar $1$ vai $2$. Tālāk aplūkojam $5$ iespējas:

**(A)** visi $4$ skaitļi aizstāti ar $1$; veidojam $+1-1+1-1=0$,

**(B)** ir $3$ vieninieki un $1$ divnieks, veidojam $+1+1+1+2=5$,

**(C)** ir $2$ vieninieki un $2$ divnieki; veidojam $+1-1+2-2=0$,

**(D)** ir $1$ vieninieks un $3$ divnieki; veidojam $-1+2+2+2=5$,

**(E)** ir $4$ divnieki; veidojam $+2-2+2-2=0$.

Visi gadījumi aplūkoti, uzdevums atrisināts.


# <lo-sample/> LV.VOL.1995.10.3

Izliekta daudzstūra laukums ir $L$ un perimetrs $P$. Tā iekšpusē atrodas riņķis ar rādiusu $R$.

Pierādīt, ka $R \leq \frac{2L}{P}$.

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

Savienojam riņķa centru ar visām daudzstūra virsotnēm; katrā iegūtajā trijstūrī novelkam augstumu no centra $O$ pret daudzstūra malu. Skaidrs, ka šī augstuma garums nav mazāks par $R$. Tāpēc katra trijstūra laukums nav mazāks par $\frac{1}{2}a_i\cdot R$.

Saskaitot visus šos laukumus, iegūstam

$$
L\ge \frac{1}{2}a_1R+\frac{1}{2}a_2R+\ldots+\frac{1}{2}a_nR,\quad L\ge \frac{1}{2}(a_1+\ldots+a_n)\cdot R,\quad L\ge \frac{1}{2}PR,
$$

no kurienes $R\le \frac{2L}{P}$.


# <lo-sample/> LV.VOL.1995.10.4

Turnīrā piedalījās $n$ dalībnieki $(n \geq 2)$. Katrs spēlēja ar katru citu vienu reizi; neizšķirtu nav. Par laureātu sauc katru dalībnieku $A$, kam izpildās sekojoša īpašība: ja $A$ zaudējis kādam dalībniekam $B$, tad eksistē tāds trešais dalībnieks $C$, ka $A$ uzvarējis pret $C$ un $C$ uzvarējis pret $B$.

Zināms, ka turnīrā ir tikai viens laureāts. Pierādīt, ka viņš uzvarējis visus pārējos dalībniekus.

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

Pieņemsim, ka vienīgais turnīra laureāts ir $A$. No pretējā pieņemsim, ka $A$ zaudējis kādiem spēlētājiem; apzīmēsim tos ar $B_1,\ B_2,\ldots,\ B_k$. Izvēlēsimies to no spēlētājiem $B_1,\ B_2,\ldots,\ B_k$, kas savstarpējās spēlēs guvis visvairāk uzvaru; apzīmēsim to ar $B$. Mēs apgalvojam, ka $B$ arī ir laureāts.

Tiešām, visi spēlētāji iedalās $3$ grupās:

**(A)** $A$.

**(B)** Spēlētāji, kurus $A$ uzvarējis, (šīs grupas spēlētājus $B$ ir apspēlējis “caur” $A$).

**(C)** Spēlētāji, kam $A$ zaudējis $\{B_1,\ B_2,\ldots,\ B_k\}$.

Lai pierādītu, ka $B$ arī ir laureāts, jāpierāda: ja $B$ zaudējis kādam $B_i$, tad eksistē tāds $B_j$, ka $B\to B_j\to B_i$. Pieņemot pretējo, ka tāda $B_j$ nav, iegūstam, ka visus tos $B_j$, kurus uzvarējis $B$, uzvarējis arī $B_i$. Tā kā $B_i$ uzvarējis arī pret $B$, tad spēlētājam $B_i$ grupas $\{B_1,\ B_2,\ldots,\ B_k\}$ “iekšējā turnīrā” ir vairāk uzvaru nekā $B$; tā ir pretruna ar $B$ izvēli.

Tātad mūsu pieņēmums ir nepareizs, un $A$ nevienam nav zaudējis.


# <lo-sample/> LV.VOL.1995.10.5

Aplūkosim visas ciparu virknes garumā $n$, kas sastāv tikai no nullēm un vieniniekiem (pieļaujamas arī virknes, kurās visi cipari vienādi). Kādu lielāko daudzumu šādu virkņu var izvēlēties, lai katras divas izvēlētās virknes atšķirtos viena no otras vismaz divās pozīcijās? (Saka, ka divas virknes atšķiras $i$-jā pozīcijā, ja vienā no tām $i$-tais cipars ir $0$, bet otrā $i$-tais cipars ir $1$).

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

Pavisam šo virkņīšu ir $2^n$. Skaidrs: ja $n=1$, tad varam izvēlēties tikai vienu no tām. Turpmāk aplūkojam gadījumu, kad $n\ge 2$.

Sadalām katru virkni divās daļās: pirmajā ciparā un “astē”, kas sastāv no $(n-1)$ cipariem. Dažādu astu pavisam ir $2^{n-1}$. Ja izvēlēsimies vairāk par $2^{n-1}$ virkņītēm, tad divām no tām būs vienādas astes; tāpēc tās atšķirsies tikai ar vienu — pirmo — ciparu. Tā nedrīkst būt. Tātad vairāk par $2^{n-1}$ virkņītēm izvēlēties nevar.

Parādīsim, kā var izvēlēties $2^{n-1}$ virknes. Izvēlēsimies visas virknes, kas satur pāra skaitu vieninieku. Viegli pierādīt, ka tādas virknes sastāda tieši pusi no visu virkņu skaita un ka jebkuras divas no tām atšķiras vismaz divās pozīcijās.

Tātad lielākais iespējamais daudzums ir $2^{n-1}$.


# <lo-sample/> LV.VOL.1995.11.1

Atrast kaut vienu tādu naturālu skaitli $A$, kas vienlaicīgi apmierina šādas trīs īpašības:

**(A)** pareizinot $A$ ar $2$, iegūst naturāla skaitļa kvadrātu,

**(B)** pareizinot $A$ ar $3$, iegūst naturāla skaitļa kubu,

**(C)** pareizinot $A$ ar $5$, iegūst naturāla skaitļa piekto pakāpi.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piemēram, tāds ir skaitlis $2^{15}\cdot 3^{20}\cdot 5^{24}$.


# <lo-sample/> LV.VOL.1995.11.2

Uz $n$ kartītēm uzrakstīts pa vienam pozitīvam skaitlim (starp tiem var būt arī vienādi). Ar $b_k$ $(k = 1; 2; 3; \ldots)$ apzīmēsim to kartīšu skaitu, uz kurām uzrakstītie skaitļi nav mazāki par $k$. Pierādīt, ka visu uz kartītēm uzrakstīto skaitļu summa nav mazāka par $b_1 + b_2 + b_3 + \ldots$ (saskaitām visus $b_i$, kas nav $0$). Kad pastāv vienādība?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Attēlosim skaitļus uz kartītēm $(a_1,\ a_2,\ldots,\ a_n)$ ar taisnstūriem; katrs taisnstūris sastāv no zināma skaita veselu kvadrātiņu (skaitļa $a_i$ veselā daļa) un vēl varbūt kāda iesvītrota taisnstūra (skaitļa $a_i$ daļveida daļa), skat. 45.5. zīm.

![](LV.VOL.1995.11.2A.png){ width=300px }

45.5. zīm.

Acīmredzot, $a_i$ ir $i$-tās kolonnas laukums, bet $b_j$ ir vienības kvadrātiņu skaits $j$-jā joslā. Tāpēc $a_1+\ldots+a_n \ge b_1+b_2+\ldots+b_k$, un vienādība pastāv tad un tikai tad, kad iesvītroto daļu nav, t.i., kad visi uz kartītēm uzrakstītie skaitļi ir naturāli.


# <lo-sample/> LV.VOL.1995.11.3

Izliektā četrstūrī $ABCD$ katra mala sadalīta $4$ vienādās daļās, un dalījuma punkti savienoti ar taisnes nogriežņiem (skat. 45.1. zīm.).

![](LV.VOL.1995.11.3.png){ width=200px }

45.1. zīm.

Pierādīt, ka iesvītroto $4$ rūtiņu kopējais laukums ir $\frac{1}{4}$ no $ABCD$ laukuma.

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

Pierāda divus apgalvojumus:

**(A)** Katrs no novilktajiem nogriežņiem sadalās $4$ vienādās daļās.

Aplūkosim 45.6. zīmējumu. Tā kā $MK\parallel AC\parallel LN$ un $KN\parallel BD\parallel ML$, tad $MKNL$ ir paralelograms. Tāpēc $MN$ un $KL$ krustpunktā dalās uz pusēm.

![](LV.VOL.1995.11.3A.png){ width=250px }

45.6. zīm.

Atkārtoti pielietojot šo faktu, iegūstam prasīto.

**(B)** Katrā “rūtiņu” rindā laukumi veido aritmētisko progresiju; tas pats ir arī katrā “rūtiņu kolonnā” (skat. 45.7. zīm.).

![](LV.VOL.1995.11.3B.png){ width=200px }

45.7. zīm.

Iesvītroto trijstūru laukumi veido aritmētisko progresiju, jo pamati ir vienādi, bet augstumi veido aritmētisku progresiju. Tāpat arī neiesvītroto trijstūru laukumi veido aritmētisku progresiju. Saskaitot divas aritmētiskas progresijas, iegūst aritmētisku progresiju.

Izmantojot otro apgalvojumu, pierāda prasīto.


# <lo-sample/> LV.VOL.1995.11.4

Dots, ka saskaitot jebkurus divus no skaitļiem $a_1; a_2; a_3; a_4; a_5$, rezultāts nav negatīvs.

Pierādīt: ja $x_1+x_2+x_3+x_4+x_5=1$ un $x_1; x_2; x_3; x_4; x_5$ nav negatīvi, tad
$$
a_1\cdot x_1+a_2\cdot x_2+a_3\cdot x_3+a_4\cdot x_4+a_5\cdot x_5\ge a_1\cdot x_1^2+a_2\cdot x_2^2+a_3\cdot x_3^2+a_4\cdot x_4^2+a_5\cdot x_5^2.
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

Ievērojam, ka
$$
a_1x_1+a_2x_2+\cdots+a_5x_5=(a_1x_1+a_2x_2+\cdots+a_5x_5)(x_1+x_2+\cdots+x_5)=
$$
$$
=a_1x_1^2+a_2x_2^2+\cdots+a_5x_5^2+(a_1+a_2)x_1x_2+(a_1+a_3)x_1x_3+\cdots+(a_4+a_5)x_4x_5\ge
$$
$$
\ge a_1x_1^2+a_2x_2^2+\cdots+a_5x_5^2.
$$
Saskaņā ar doto, $a_i+a_j\ge 0$ un $x_i\ge 0$.


# <lo-sample/> LV.VOL.1995.11.5

Izliektā $n$-stūrī jānovelk $n-3$ diagonāles tā, lai tas sadalītos $n-2$ trijstūros un lai nekādām divām novilktajām diagonālēm nebūtu citu kopēju punktu, izņemot varbūt galus. Bez tam nepieciešams, lai iegūto nogriežņu sistēmu ($n$-stūra malas un novilktās diagonāles) varētu uzzīmēt kā slēgtu lauztu līniju ar vienu vilcienu, neatraujot zīmuli no papīra un nevienu nogriezni nenovelkot vairāk par vienu reizi. Vai to var izdarīt, ja

**(A)** $n=1994$,

**(B)** $n=1995$?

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

**(B)** Vispirms parādīsim, ka prasītais ir izdarāms, ja $n$ dalās ar $3$. Lietosim matemātisko indukciju:

![](LV.VOL.1995.11.5A.png){ width=200px }

45.8. zīm.

Pie $n=3$ jāzīmē tikai trijstūra kontūra.

Pieņemsim, ka pie $n=3k$ ir uzzīmēta prasītā slēgtā lauztā līnija $w$, kas sadala $n$-stūri $\alpha$ un sākas un beidzas virsotnē $A$.

Skaidrs, ka līnija $NMAwANBKN$ sadala prasītajā veidā $(n+3)$-stūri $\alpha \cup AMNKB$ (45.8. zīm.).

Tātad pie $n=1995$ uzdevuma prasības ir izpildāmas.

**(A)** Tagad pierādīsim, ka citiem $n$ prasītais nav izpildāms. Tādējādi tas nebūtu izdarāms arī pie $n=1994$.

Pieņemsim, ka prasītā slēgtā līnija novilkta. Uz brīdi pieņemsim, ka esam pierādījuši: iegūtos plaknes apgabalus (trijstūrus un bezgalīgo ārējo apgabalu) var katru nokrāsot baltu vai sarkanu tā, ka diviem vienādi nokrāsotiem apgabaliem nav kopīgas malas. Tad katrs nogrieznis ir viena balta un viena sarkana apgabala mala, tāpēc visu sarkano apgabalu malu kopskaits vienāds ar visu balto apgabalu malu kopskaitu. Bet visi apgabali, izņemot ārējo, ir ar $3$ malām, turpretī ārējam apgabalam ir $n$ malas. Iegūstam, ka $n$ jādalās ar $3$.

![](LV.VOL.1995.11.5B.png){ width=200px }

45.9. zīm.

Atliek pierādīt mūsu apgalvojumu par krāsojuma iespējamību.

Iegūtajā triangulācijā eksistē trijstūris, kuram ir divas daudzstūra malas (zīmējumā tas ir $\alpha$); ja tāda nebūtu, tad daudzstūra malu skaits nepārsniegtu $n-2$, un tā ir pretruna.

Nokrāsosim šo trijstūri baltu, tam kaimiņos esošos – sarkanus, tiem kaimiņos esošos – baltus, utt. Skaidrs, ka šādā ceļā katriem diviem blakus esošiem trijstūriem ir dažādas krāsas (kaimiņos jeb blakus esošie trijstūri ir trijstūri ar kopīgu malu), jo katra diagonāle pārdala daudzstūri divās daļās, kurām citu kopīgu nogriežņu bez šīs diagonāles nav.

Lai krāsojums būtu pabeigts, jāpamato, ka visi “uz ārpusi” izejošie trijstūri būs vienā krāsā (tad ārējo apgabalu varēs nokrāsot pretējā krāsā).

Pieņemsim, ka eksistē divi “uz ārpusi” izejoši trijstūri pretējās krāsās. Tad eksistē arī divi šādi trijstūri ar kopēju virsotni. Tā kā starp trijstūriem krāsojuma pretrunu nav, tad šajā virsotnē starp tiem ir vēl pāra skaits citu trijstūru (lai varētu realizēties ķēdīte $bsbs\ldots bsbs$ trijstūru krāsām ap doto virsotni).

Tas nozīmē, ka no šīs virsotnes pavisam iziet nepāra skaits nogriežņu. Bet tā nav taisnība: visi nogriežņi ir uzzīmēti, novelkot slēgtu lauztu līniju, kas katrā virsotnē tik pat reižu ieiet, cik no tās iziet; tāpēc katrā virsotnē “satiekas” pāra skaits nogriežņu. Iegūtā pretruna parāda, ka varēs nokrāsot arī ārējo apgabalu un pabeigt krāsojumu.


# <lo-sample/> LV.VOL.1995.12.1

Atrisināt vienādojumu

$4\sin x\cdot\cos x=\operatorname{tg}x+\operatorname{ctg}x$.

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

Vienādojumu varam pārveidot par

$$
4\sin x\cos x=\frac{\sin^2 x+\cos^2 x}{\sin x\cos x}
$$

jeb $(2\sin x\cdot \cos x)^2=1$, jeb $\sin 2x=\pm 1$. Tad

$$
2x=\frac{\pi}{2}+\pi\cdot n,\qquad x=\frac{\pi}{4}+\frac{\pi}{2}\cdot n,\qquad n\in \mathbb{Z}.
$$

Visas vērtības pieder definīcijas apgabalam, tātad der par saknēm.


# <lo-sample/> LV.VOL.1995.12.2

Pierādīt, ka katram naturālam $n$

**(A)** $1^3+2^3+\cdots+n^3$ dalās ar $1+2+\cdots+n$,

**(B)** $1^5+2^5+\cdots+n^5$ dalās ar $1+2+\cdots+n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms pierādīsim sekojošās formulas:

$$
1^3+2^3+\ldots+n^3=\left[\frac{n(n+1)}{2}\right]^2 \tag{1}
$$

un

$$
1^5+2^5+\ldots+n^5=\frac{n^2(n+1)^2(2n^2+2n-1)}{12}. \tag{2}
$$

$(1)$ pierādīsim ar matemātisko indukciju.

Bāze, ja $n=1$: tiešām $1^3=\left[\frac{1(1+1)}{2}\right]^2=1$.

Induktīvā pāreja. Pieņemsim, ka vienādība $(1)$ izpildās, ja $n=k$, $k\in \mathbb{N}$:

$$
1^3+2^3+\ldots+k^3=\left[\frac{k(k+1)}{2}\right]^2;\qquad (*)
$$

jāpierāda, ka vienādība izpildās arī, ja $n=k+1$:

$$
1^3+2^3+\ldots+k^3+(k+1)^3=\left[\frac{(k+1)(k+2)}{2}\right]^2\qquad (**).
$$

Pēdējās vienādības $(**)$ kreisās puses pirmos $k$ saskaitāmos aizvietosim ar vienādības $(*)$ labo pusi. Izdarot sekojošus pārveidojumus, iegūstam:

$$
1^3+2^3+\ldots+k^3+(k+1)^3=\left[\frac{k(k+1)}{2}\right]^2+(k+1)^3=
$$

$$
=(k+1)^2\left(\left[\frac{k}{2}\right]^2+(k+1)\right)=(k+1)^2\left(\frac{k^2+4k+4}{4}\right)=(k+1)^2\left(\frac{k+2}{2}\right)^2=
$$

$$
=\left[\frac{(k+1)(k+2)}{2}\right]^2,
$$

jeb tiešām izpildās vienādība $(**)$ un $(1)$.

Izmantojot matemātisko indukciju, pierādīsim arī $(2)$.

Bāze, ja $n=1$: patiešām,

$$
1^5=\frac{1^2(1+1)^2(2\cdot 1^2+2\cdot 1-1)}{12}=\frac{4\cdot 3}{12}=1.
$$

Induktīvā pāreja. Pieņemsim, ka vienādība $(2)$ izpildās, ja $n=k$, $k\in \mathbb{N}$.

$$
1^5+2^5+\ldots+k^5=\frac{k^2(k+1)^2(2k^2+2k-1)}{12}\qquad (*).
$$

Jāpierāda, ka tā izpildās arī, ja $n=k+1$:

$$
1^5+2^5+\ldots+k^5+(k+1)^5=\frac{(k+1)^2(k+2)^2(2(k+1)^2+2(k+1)-1)}{12}\qquad (**).
$$

Vienādības $(**)$ kreisās puses pirmos $k$ saskaitāmos aizstāj ar $(*)$ labo pusi. Iznesot pirms iekavām $\frac{(k+1)^2}{12}$, iegūst:

$$
1^5+2^5+\ldots+k^5+(k+1)^5=\frac{k^2(k+1)^2(2k^2+2k-1)}{12}+(k+1)^5=
$$

$$
=\frac{(k+1)^2}{12}\cdot\left[k^2(2k^2+2k-1)+12\cdot(k+1)^3\right].
$$

Tā kā reizinātājs $\frac{(k+1)^2}{12}$ kopīgs $(**)$ abām pusēm, tad pietiek pierādīt, ka

$$
k^2(2k^2+2k-1)+12\cdot(k+1)^3=(k+2)^2(2(k+1)^2+2(k+1)-1).
$$

To pierāda, atverot iekavas un savelkot līdzīgos locekļus, līdz ar to iegūstot, ka vienādības abas puses vienādas ar sekojošu izteiksmi:

$$
2k^4+14k^3+35k^2+36k+12.
$$

Vienādība $(**)$, līdz ar to arī vienādība $(2)$, pierādīta.

Tai pašā laikā zināms, ka

$$
1+2+\ldots+n=\frac{n(n+1)}{2}.
$$

**(A)** Lai pierādītu šo piemēru, atliek ievērot, ka dalījums $\frac{n(n+1)}{2}$ ir vesels skaitlis visiem naturāliem $n$.

**(B)** Bez tam jāpierāda, ka arī

$$
\frac{n(n+1)(2n^2+2n-1)}{6}
$$

ir vesels skaitlis katram $n$. To pierāda, aplūkojot atsevišķi variantus, kad, dalot ar $3$, $n$ dod atlikumu $0$, $1$ vai $2$.


# <lo-sample/> LV.VOL.1995.12.3

Figūra $CIBA$ sastāv no $4$ vienādiem kubiņiem; daži no tiem saskaras pa skaldnēm (skat. 45.2. zīm.)

![](LV.VOL.1995.12.3.png){ width=100px }

45.2. zīm.

**(A)** pierādīt, ka no figūrām $CIBA$ var salikt paralēlskaldni,

**(B)** vai no figūrām $CIBA$ var salikt kubu (vienalga kādu)?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Sekojošā shēma $1$ (pa kreisi — apakšējais slānis, pa labi — augšējais) parāda, kā no CIBĀM var salikt paralēlskaldni ar izmēriem $2\cdot4\cdot4$.

![](LV.VOL.1995.12.3A.png){ width=250px }

1.shēma

**(B)** Skaidrs, ka no diviem šādiem paralēlskaldņiem var salikt kubu $4\cdot4\cdot4$; saprotams, ka tas ir mazākais no CIBĀM saliekamais kubs.

![](LV.VOL.1995.12.3B.png){ width=250px }

2.shēma

45.10. zīm.

<u>Piezīme.</u> Ja salikts jebkurš paralēlskaldnis ar izmēriem $a\cdot b\cdot c$, tad, protams, var salikt kubu ar šķautnes garumu $abc$ (“platumā” jāņem $ab$ paralēlskaldņi, “dziļumā” $ac$ paralēlskaldņi un “augstumā” $bc$ paralēlskaldņi). Tam var izmantot, piemēram, shēmu $2$, kur parādīts, kā salikt “mazāku” paralēlskaldni $2\cdot 3\cdot 4$.


# <lo-sample/> LV.VOL.1995.12.4

Konferencē piedalās $25$ zinātnieki; daži no tiem ir pazīstami savā starpā. (Uzskatām: ja $A$ pazīst $B$, tad $B$ pazīst $A$.) Neviens zinātnieks nepazīst visus pārējos; ja divi zinātnieki viens otru nepazīst, tad tiem ir vismaz viens kopīgs paziņa. Pierādīt: ja katram zinātniekam aprēķina viņa paziņu skaitu un iegūtos skaitļus saskaita, tad summa nav mazāka par $72$.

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

Pierādīsim, ka nav cilvēka, kam ir tikai viens paziņa. Tiešām, ja cilvēkam $A$ <u>vienīgais</u> paziņa būtu $B$, tad $B$ jāpazīst arī jebkuru citu cilvēku $C$ (jo $A$ nepazīst $C$, tātad $A$ un $C$ jābūt kopīgam paziņam, bet tāds var būt vienīgi $B$). Iznāk, ka $B$ pazīst visus — pretruna. Līdzīgi pierāda, ka nav arī cilvēka, kam nav neviena paziņas. Tātad katram ir vismaz divi paziņas.

Pieņemsim no pretējā, ka pazīšanos summa $S$ ir mazāka par $72$. Tā kā $S$ ir pāra skaitlis (katra pazīšanās ieskaitīta tajā divas reizes), tad $S\le 70$. Saskaņā ar Dirihlē principu kādam cilvēkam (sauksim to par profesoru) ir tieši divi paziņas (sauksim tos par docentiem). Pārējos $22$ zinātniekus sauksim par maģistriem. Neviens maģistrs nepazīst profesoru, tāpēc katrs maģistrs pazīst kādu no docentiem. Tāpēc docentu pazīšanos ar maģistriem kopskaits ir <u>vismaz</u> $22$, bet docentu <u>visu</u> pazīšanos kopskaits ir vismaz $22+2$. Tāpēc pilnīgi visu pazīšanos kopskaits ir <u>vismaz</u>

$2$ (profesoram) $+$ $2$ (docentiem ar profesoru) $+$ $22$ (docentiem ar maģistriem) $+$

$22\cdot 2$ (maģistriem) $=70$. Redzam, ka citu pazīšanos bez minētajām nevar būt, tātad

1) docenti savā starpā nav pazīstami,

2) katrs maģistrs pazīstams ar vienu docentu,

3) katrs maģistrs pazīstams tieši ar vienu citu maģistru.

Ar vienu no abiem docentiem $D_1$ pazīstami vismaz $11$ maģistri. Lai docentam $D_2$ būtu kopīgi paziņas ar katru no maģistriem, katram no $D_2$ “apakšmaģistriem” jāpazīst kādu $D_1$ “apakšmaģistru”, pie tam katram citu (jo katram $D_1$ apakšmaģistram ir tieši $2$ paziņas). Tāpēc gan $D_1$, gan $D_2$ katrs pazīst tieši $11$ maģistrus, kas savā starpā pazīstas pa pāriem (viens no $D_1$ grupas, otrs no $D_2$ grupas). Bet tad, ja divi maģistri (viens no $D_1$ grupas, otrs no $D_2$ grupas) viens otru nepazīst, tiem nav kopīga paziņas. Pretruna. Tātad mūsu pieņēmums nepareizs, un $S\ge 72$.


# <lo-sample/> LV.VOL.1995.12.5

Ar $a_n$ apzīmējam to dažādo veidu skaitu, kuros $n$ var izsacīt kā tādu saskaitāmo summu, kas nepieņem citas vērtības kā $1; 3; 4$. Pieļaujamas arī summas, kas sastāv no viena saskaitāmā. Veidus, kas atšķiras tikai ar saskaitāmo kārtību, uzskatām par dažādiem.

Piemēram, $a_1=1; a_2=1; a_3=2; a_4=4$.

Pierādīt: ja $n$ — pāra skaitlis, tad $a_n$ ir naturāla skaitļa kvadrāts.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā

$1=1$;

$2=1+1$;

$3=3=1+1+1$;

$4=1+1+1+1=1+3=3+1=4$;

$5=1+1+1+1+1=1+1+3=1+3+1=3+1+1=1+4=4+1$;

$$
6 = 1+1+1+1+1+1 = 1+4+1 = 4+1+1 = 1+1+4 = 3+3 =
$$

$$
= 3+1+1+1 = 1+3+1+1 = 1+1+3+1 = 1+1+1+3,
$$

tad redzam, ka

$$
a_1=1;\quad a_2=1;\quad a_3=2;\quad a_4=4;\quad a_5=6;\quad a_6=9.
$$

Līdzīgi iegūstam

$$
a_7=15,\quad a_8=25.
$$

Rodas hipotēze, ka $a_{2n}=F_n^2,\quad a_{2n+1}=F_n\cdot F_{n+1}$, kur $F_0;\ F_1;\ F_2;\ \ldots$ ir Fibonači virkne:

$$
F_0=1,\quad F_1=1,\quad F_{n+2}=F_n+F_{n+1}.
$$

Pierādīsim to ar matemātisko indukciju.

Pierādījumā galveno lomu spēlē sakarība

$$
a_n=a_{n-1}+a_{n-3}+a_{n-4}.
$$

Tiešām, skaitli $n$ izsakošā summa var sākties ar saskaitāmo $1$ (tad atlikušo saskaitāmo summa ir $n-1$, tāpēc summu skaits ir $a_{n-1}$), ar saskaitāmo $3$ (šādu summu skaits ir $a_{n-3}$) vai ar saskaitāmo $4$ (šādu summu skaits ir $a_{n-4}$).

<u>Bāze.</u> Apgalvojums pareizs pie $n=1;\ 2;\ 3;\ 4;\ 5;\ 6$.

<u>Pāreja.</u> Pieņemsim, ka apgalvojums pareizs visiem indeksiem, kas mazāki par $n$. Aplūkosim $a_n$. Šķirosim divus gadījumus:

**(A)** $n$ — pāra skaitlis, $n=2k$. Tad

$$
a_n=a_{n-1}+a_{n-3}+a_{n-4}=a_{2k-1}+a_{2k-3}+a_{2k-4}=
$$

$$
=a_{2(k-1)+1}+a_{2(k-2)+1}+a_{2(k-2)}=
$$

$$
=F_{k-1}\cdot F_k+F_{k-2}\cdot F_{k-1}+F_{k-2}^2=F_{k-1}\cdot F_k+F_{k-2}\cdot(F_{k-1}+F_{k-2})=
$$

$$
=F_{k-1}\cdot F_k+F_{k-2}\cdot F_k=F_k(F_{k-1}+F_{k-2})=F_k^2.
$$

**(B)** $n$ — nepāra skaitlis, $n=2k+1$. Tad

$$
a_n=a_{2k}+a_{2k-2}+a_{2k-3}=F_k^2+F_{k-1}^2+F_{k-2}\cdot F_{k-1}=
$$

$$
=F_k^2+F_{k-1}(F_{k-1}+F_{k-2})=F_k^2+F_{k-1}\cdot F_k=F_k(F_k+F_{k-1})=F_k\cdot F_{k+1}.
$$

Induktīvā pāreja izdarīta, apgalvojums pierādīts.


# <lo-sample/> LV.TST.1995.9_12.1

Funkcijas $f(n)$ arguments var pieņemt vērtības $1; 2; 3; \ldots$.

Zināms, ka

**(A)** katram naturālam $n$ $f(f(n))=4n-3$,

**(B)** $f(2^k)=2^{k+1}-1$, ja $k=0; 1; 2; \ldots$.

Aprēķināt $f(8065)$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka izveidota skaitļu virkne $n_0,\quad n_{k+1}=2n_k-1$, un pie tam $f(n_0)=n_1$.

Pierādīsim, ka $f(n_k)=n_{k+1}$. Lietosim matemātisko indukciju.

Ja $k=0$, apgalvojums pareizs. Tālāk pieņemsim, ka $f(n_m)=n_{m+1}$. Tad
$$
f(n_{m+1})=f(f(n_m))=4n_m-3=2\cdot(2n_m-1)-1=2\cdot n_{m+1}-1=n_{m+2},
$$
kas arī bija jāpierāda. Izvēloties $n_0=64$, saskaņā ar doto, $n_1=2\cdot64-1=127$, un tiešām
$$
f(64)=f(2^6)=2^7-1=127.
$$
Tāpēc iegūstam
$$
n_0=64;\quad n_1=127;\quad n_2=253;\quad n_3=505;
$$
$$
n_4=1009;\quad n_5=2017;\quad n_6=4033;\quad n_7=8065.
$$
Tāpēc $f(8065)=n_8=2\cdot8065-1=16129$.


# <lo-sample/> LV.TST.1995.9_12.2

Naturālu skaitli sauksim par baltu, ja tas dod atlikumu $1$, dalot ar $4$, un par melnu, ja tas dod atlikumu $3$, dalot ar $4$.

Pierādīt, ka katram naturālam $n$ balto dalītāju nav mazāk nekā melno.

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

Naturālam skaitlim $n$ ar $B(n)$ apzīmēsim tā balto dalītāju skaitu, ar $M(n)$ — melno dalītāju skaitu. Definēsim $S(n)=B(n)-M(n)$.

Pieņemsim, ka $n_1$ un $n_2$ ir savstarpēji pirmskaitļi un $n=n_1\cdot n_2$; apzīmēsim ar $d$ kādu skaitļa $n$ nepāra dalītāju. Acīmredzot $d=d_1\cdot d_2$, kur $d_1$ un $d_2$ ir attiecīgi skaitļu $n_1$ un $n_2$ nepāra dalītāji. Arī otrādi, ja $d_1$ un $d_2$ ir attiecīgi skaitļu $n_1$ un $n_2$ nepāra dalītāji, tad $d_1\cdot d_2$ ir $n$ nepāra dalītājs.

Izsekojot atlikumiem pēc moduļa $4$, viegli secināt:

ja $d$ ir balts, tad $d_1$ un $d_2$ vai nu abi balti, vai abi melni;

ja $d$ ir melns, tad viens no $d_1$ un $d_2$ ir balts, bet otrs — melns.

Arī otrādi, ja $d_1$ un $d_2$ krāsas sakrīt, tad $d$ ir balts, bet, ja atšķiras, tad melns.

No šejienes seko, ka
$$
B(n_1n_2)=B(n_1)\cdot B(n_2)+M(n_1)\cdot M(n_2),
$$
$$
M(n_1n_2)=B(n_1)\cdot M(n_2)+M(n_1)\cdot B(n_2).
$$
Tāpēc
$$
\begin{aligned}
S(n_1n_2)&=B(n_1)\cdot B(n_2)+M(n_1)\cdot M(n_2)-B(n_1)\cdot M(n_2)-M(n_1)\cdot B(n_2)\\
&=(B(n_1)-M(n_1))\cdot(B(n_2)-M(n_2))=S(n_1)\cdot S(n_2).
\end{aligned}
$$
Tāpēc apgalvojumu $S(n)\ge 0$ pietiek pierādīt pirmskaitļu pakāpēm $p^k$. Ja $p=2$, $S(n)=1-0=1$; ja $p$ ir formā $4t+1$, tad visi $p^k$ dalītāji ir balti, tāpēc $S(n)>0$; ja $p$ ir formā $4t+3$, tad $p^k$ dalītāju virknē $1;\ p;\ p^2;\ \ldots$ balti un melni dalītāji izvietojas pamīšus, tāpēc $S(p^k)=1$ vai $S(p^k)=0$.


# <lo-sample/> LV.TST.1995.9_12.3

Dots, ka $0<x_1\le x_2\le \ldots \le x_{n-1}\le x_n$. Pierādīt, ka
$$
\frac{x_1}{x_2}+\frac{x_2}{x_3}+\ldots+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_1}\ge \frac{x_2}{x_1}+\frac{x_3}{x_2}+\ldots+\frac{x_n}{x_{n-1}}+\frac{x_1}{x_n}.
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

Vispirms pierādīsim nevienādību, ja $n=3$:
$$
\frac{x_1}{x_2}+\frac{x_2}{x_3}+\frac{x_3}{x_1}-\frac{x_2}{x_1}-\frac{x_3}{x_2}-\frac{x_1}{x_3}=
$$
$$
\frac{x_1^2x_3+x_2^2x_1+x_3^2x_2-x_2^2x_3-x_3^2x_1-x_1^2x_2}{x_1x_2x_3}=
$$
$$
\frac{(x_3-x_1)(x_3-x_2)(x_2-x_1)}{x_1x_2x_3}\ge 0.
$$
Prasīto iegūsim, saskaitot nevienādības
$$
\frac{x_1}{x_2}+\frac{x_2}{x_3}+\frac{x_3}{x_1}\ge \frac{x_2}{x_1}+\frac{x_3}{x_2}+\frac{x_1}{x_3}\qquad (x_1,x_2,x_3),
$$
$$
\frac{x_1}{x_3}+\frac{x_3}{x_4}+\frac{x_4}{x_1}\ge \frac{x_3}{x_1}+\frac{x_4}{x_3}+\frac{x_1}{x_4}\qquad (x_1,x_3,x_4),
$$
$$
\frac{x_1}{x_4}+\frac{x_4}{x_5}+\frac{x_5}{x_1}\ge \frac{x_4}{x_1}+\frac{x_5}{x_4}+\frac{x_1}{x_5}\qquad (x_1,x_4,x_5),
$$
$$
\vdots \qquad \vdots
$$
$$
\frac{x_1}{x_{n-1}}+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_1}\ge \frac{x_{n-1}}{x_1}+\frac{x_n}{x_{n-1}}+\frac{x_1}{x_n}\qquad (x_1,x_{n-1},x_n).
$$


# <lo-sample/> LV.TST.1995.9_12.4

Trijstūra leņķu lielumi ir $\frac{\pi}{7}$, $\frac{2\pi}{7}$ un $\frac{4\pi}{7}$. Pierādīt, ka tā malu viduspunkti un augstumu pamati ir regulāra septiņstūra virsotnes.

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

Apskatām riņķī ievilktu regulāru $14$-stūri. Aplūkojamais trijstūris ir $ABC$ (skat. 45.11 zīm.).

![](LV.TST.1995.9_12.4A.png){ width=300px }

45.11. zīm.

No teorēmām par iekšējo un ārējo leņķi seko, ka trijstūra $ABC$ augstumi atrodas uz taisnēm $\alpha_1\beta_6$, $\alpha_5\beta_5$ un $\alpha_6\beta_3$. Apzīmēsim to krustpunktu ar $H$.

Apskatīsim homotētiju ar centru $H$ un koeficientu $\frac{1}{2}$. Ievērosim, ka $\beta_1\alpha_5$ — diametrs, tāpēc $\alpha_6\beta_1\parallel\alpha_1H$; pēc teorēmas par lokiem starp paralēlām hordām $H\alpha_6\parallel\alpha_1\beta_1$. Tāpēc $H\alpha_1\beta_1\alpha_6$ ir paralelograms, un $\beta_1$ attēlojas par $AB$ viduspunktu. Līdzīgi iegūstam, ka $\beta_2$ attēlojas par $AC$ viduspunktu un $\beta_4$ attēlojas par $BC$ viduspunktu (attiecīgi paralelogrami $H\alpha_1\beta_2\alpha_5$ un $H\alpha_6\beta_4\alpha_5$).

Zināma teorēma, ka punkti, kas simetriski ortocentram attiecībā pret malām, atrodas uz apvilktās riņķa līnijas. No šejienes secinām, ka $\beta_3$ attēlojas par augstuma $BH$ pamatu, $\beta_5$ — par augstuma $CH$ pamatu, $\beta_6$ — par augstuma $AH$ pamatu.

Tātad mūs interesējošie $6$ punkti ir $\beta_1$, $\beta_2$, $\beta_3$, $\beta_4$, $\beta_5$, $\beta_6$ homotētiskie attēli. Atliek ievērot, ka $\beta_1\beta_2\beta_3\beta_4\beta_5\beta_6\beta_7$ ir regulārs septiņstūris.


# <lo-sample/> LV.TST.1995.9_12.5

Vai no naturāliem skaitļiem, kas mazāki par $100$, var izvēlēties $n$ skaitļus tā, lai visas izvēlēto skaitļu summas pa $1$, pa $2,\ldots$, pa $n$ būtu dažādas?

Atrisināt uzdevumu, ja

**(A)** $n=10$,

**(B)** $n=8$,

**(C)** $n=9$.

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

**(A)** Nē, nevar. Izvēlētu $10$ skaitļu gadījumā būtu $2^{10}-1=1023$ netukšas apakškopas, bet apakškopas elementu summa $S$ ir naturāls skaitlis, kas noteikti apmierina nevienādības $1\le S\le 990$. Tāpēc starp apakškopām būs divas ar vienādām summām.

**(B)** Jā, var. Piemēram, varam izvēlēties skaitļus
$$
3\cdot 2^0;\ 3\cdot 2^1;\ 3\cdot 2^2;\ 3\cdot 2^3;\ 3\cdot 2^4;\ 3\cdot 2^5;\ 3\cdot 2^5-1;\ 3\cdot 2^5+1.
$$

**(C)** Nē, nevar. Pieņemsim no pretējā, ka esam izvēlējušies $9$ skaitļus
$$
a_1<a_2<\cdots<a_9.
$$
Aplūkosim vispirms apakškopas, kas satur $3;\ 4;\ 5$ vai $6$ elementus. Tādu pavisam ir
$$
C_9^3+C_9^4+C_9^5+C_9^6=84+126+126+84=420.
$$
Tā kā visām šīm apakškopām summas dažādas, tad lielākā summa pārsniedz mazāko vismaz par $419$. Tāpēc
$$
(a_4+a_5+a_6+a_7+a_8+a_9)-(a_1+a_2+a_3)\ge 419.
$$
Tagad aplūkosim apakškopas, kurās ir $2,\ 3$ vai $4$ elementi, kuri nav mazāki par $a_4$, un varbūt vēl kādi citi. Tādu pavisam ir
$$
2^3\cdot(C_6^2+C_6^3+C_6^4)=8\cdot(15+20+15)=400.
$$
Līdzīgi kā iepriekš iegūstam
$$
(a_9+a_8+a_7+a_6+a_1+a_2+a_3)-(a_4+a_5)\ge 399.
$$
Saskaitot iegūtās nevienādības, iegūstam
$$
2\cdot(a_6+a_7+a_8+a_9)\ge 818,
$$
$$
a_6+a_7+a_8+a_9\ge 409.
$$
Ja $a_9\le 100$, tad tā nevar būt. Tiešām,

ja $a_9\le 100$, tad $a_8\le 99$, $a_7\le 98$, $a_6\le 97$, tāpēc
$$
a_9+a_8+a_7+a_6\le 100+99+98+97<400
$$
— pretruna.

Tātad mūsu pieņēmums nepareizs un $9$ skaitļus ar prasītajām īpašībām izvēlēties nevar.
