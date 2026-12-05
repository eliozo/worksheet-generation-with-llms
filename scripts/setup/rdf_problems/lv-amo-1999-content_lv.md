# <lo-sample/> LV.AMO.1999.5.1

Andris, Bruno, Didzis un Edgars kopā apēda $40$ konfektes, katrs vismaz vienu. Bruno un Didzis kopā apēda vismaz $25$ konfektes; Andris apēda vairāk konfektes nekā jebkurš cits no zēniem.

Cik konfektes apēda Edgars?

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

Viens no zēniem Bruno vai Didzis apēda vismaz $13$ konfektes; Tātad Andris apēda vismaz $14$ konfektes. Kopā Bruno, Didzis un Andris apēda vismaz $25+14=39$ konfektes. Tātad Edgaram palika ne vairāk par $1$ konfekti.

Tā kā katrs zēns noēda vismaz vienu konfekti, tad Edgars noēda tieši vienu konfekti.


# <lo-sample/> LV.AMO.1999.5.2

Cik no $1$ līdz $1999$ ieskaitot ir tādu naturālu skaitļu, kuru ciparu summa dalās ar $5$?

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

Katrā desmitniekā no $\overline{abc0}$ līdz $\overline{abc9}$ skaitļu ciparu summas ir $10$ pēc kārtas ņemti naturāli skaitļi. Tātad starp šiem skaitļiem tieši $2$ skaitļu ciparu summas dalās ar $5$. Starp pirmajiem $9$ skaitļiem tikai viena skaitļa $5$ ciparu summa dalās ar $5$.

Tātad pavisam kopā ir $1+199 \cdot 2=399$ naturāli skaitļi, kuru ciparu summa dalās ar $5$.


# <lo-sample/> LV.AMO.1999.5.3

Apskatām taisnstūrus, kuru malu garumi ir veseli skaitļi un augstums nepārsniedz platumu. Vai vairāk ir dažādu izmēru taisnstūru ar perimetru $200$ vai dažādu izmēru taisnstūru ar perimetru $202$?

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

Aplūkosim taisnstūri, kura perimetrs ir $200$. Palielinot tā augstumu par $1$, mēs iegūstam taisnstūri, kura perimetrs ir $202$. Tātad katram taisnstūrim ar perimetru $200$ atbilst taisnstūris ar perimetru $202$; turklāt visi iegūtie taisnstūri ar perimetru $202$ ir dažādi. Atzīmēsim, ka taisnstūri ar malu garumiem $1$, $100$, kura perimetrs arī ir $202$ šādā veidā iegūt nevar. Tātad vairāk ir taisnstūru ar perimetru $202$.


# <lo-sample/> LV.AMO.1999.5.4

Astoņstūra virsotnēs ierakstīja pa naturālam skaitlim. Katras malas viduspunktā uzrakstīja tās galos esošo skaitļu summu. Pēc tam nodzēsa skaitļus visās virsotnēs un vienas malas viduspunktā $X$; ieguva 26.1. zīmējumā parādīto ainu. Kāds skaitlis bija ierakstīts punktā $X$?

![](LV.AMO.1999.5.4.png){ width=250px }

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

Aplūkosim astoņstūra $4$ malas bez kopīgiem galapunktiem; tajās ierakstīti skaitļi $x$, $11$, $18$, $15$. Šo $4$ skaitļu summa ir visu astoņstūra virsotnēs ierakstīto skaitļu summa. Līdzīgi, aplūkojot pārējās $4$ astoņstūra malas, iegūstam, ka visu astoņstūra virsotnēs ierakstīto skaitļu summa ir skaitļu $10$, $14$, $13$, $21$ summa.

Tātad $x+11+18+15=10+14+13+21 \Rightarrow x=14$.


# <lo-sample/> LV.AMO.1999.5.5

Konferencē piedalījās $17$ zinātnieki. Katrs no viņiem konstatēja, ka konferencē vismaz $8$ zinātnieki ir viņa radinieki. Pierādīt, ka visi $17$ zinātnieki ir radinieki.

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

Aplūkosim divus zinātniekus $A$ un $B$. Pierādīsim, ka viņi ir radinieki. Pieņemsim pretējo, ka $A$ un $B$ nav radinieki. Tad atlikuši ir $15$ zinātnieki, starp kuriem ir $8$ $A$ radinieki un $8$ $B$ radinieki; tā kā kopā sanāk $16$ cilvēki, tad starp tiem ir kopīgs zinātnieks $C$ - viņš ir gan $A$ radinieks, gan $B$ radinieks. Bet tādā gadījumā arī $A$ un $B$ ir radinieki. Iegūta pretruna; tātad jebkuri divi zinātnieki konferencē ir radinieki.


# <lo-sample/> LV.AMO.1999.6.1

Pieci bērni apēd $5$ mandarīnus $5$ minūtēs. Cik bērni apēd $50$ mandarīnus $25$ minūtēs?

(Visi mandarīni ir vienādi, visi bērni ēd vienādi ātri.)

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

Tā kā $5$ bērni apēd $5$ mandarīnus $5$ minūtēs, tad $5$ bērni apēd $25$ mandarīnus $25$ minūtēs.

Tātad $10$ bērni apēd $50$ mandarīnus $25$ minūtēs.


# <lo-sample/> LV.AMO.1999.6.2

Katra kuba skaldne sadalīta $4$ vienādās kvadrātiskās rūtiņās. Vai kuba virsmu var pilnībā aplīmēt ar sešām tādām figūrām, kāda parādīta 26.2. zīm.?

(Katra figūra sastāv no $4$ tādām pašām rūtiņām, kādās sadalītas kuba skaldnes)

![](LV.AMO.1999.6.2.png){ width=90px }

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

To var izdarīt. Kuba trīs skaldnes aplīmēsim tā, kā parādīts 26.3. zīmējumā.

![](LV.AMO.1999.6.2A.png){ width=100px }

Pārējās trīs skaldnes aplīmēsim simetriski.


# <lo-sample/> LV.AMO.1999.6.3

Kādas vērtības var pieņemt ciparu summa naturālam skaitlim, kas dalās ar $7$?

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

Skaitlis, kura ciparu summa ir $1$ ir vienāds ar $10^n$ un nedalās ar $7$. Ar matemātisko indukciju pierādīsim, ka eksistē skaitlis ar ciparu summu $n>1$, kurš dalās ar $7$.

Indukcijas bāze: $n=2,\ n=3$.

Skaitļi $1001$ un $21$ ar ciparu summu $2$ un $3$ dalās ar $7$. Pierādīsim, ka, ja eksistē skaitlis $A$ ar ciparu summu $k$, kurš dalās ar $7$, tad eksistē arī skaitlis ar ciparu summu $k+2$, kurš dalās ar $7$.

Līdz ar to būs pierādīts, ka eksistē skaitlis, kura ciparu summa ir $n>1$ un kurš dalās ar $7$.

Lai konstruētu šādu skaitli, aplūkosim skaitli $\overline{1001A}$; šī skaitļa ciparu summa ir $k+2$ un tas dalās ar $7$.


# <lo-sample/> LV.AMO.1999.6.4

Pa apli kaut kādā kārtībā uzrakstīti visi nenulles cipari, katrs vienu reizi. Apskatām visus deviņus trīsciparu skaitļus, kas iegūstami, nolasot trīs pulksteņa rādītāja kustības virzienā pēc kārtas uzrakstītos ciparus. Aprēķināt šo $9$ skaitļu summu.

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

Katrs cipars šajā summā vienu reizi uzrakstīts kā vieninieku cipars vienu reizi kā desmitnieku cipars un vienu reizi kā simtnieku cipars. Tāpēc šo skaitļu summa ir vienāda ar
$$(1+2+3+\cdots+9)\cdot 111=45\cdot 111=4995.$$


# <lo-sample/> LV.AMO.1999.6.5

**(A)** Uz riņķa līnijas atzīmēti $10$ punkti. Vai tajos var ierakstīt burtus $A,\ B,\ C,\ D,\ E$ (katrā punktā vienu burtu) tā, lai vienādi burti nekur neatrastos blakus un lai visi blakus esošo burtu pāri būtu dažādi? (Pārus, kas atšķiras tikai ar burtu kārtību, uzskatām par vienādiem).

**(B)** Atrisināt līdzīgu uzdevumu, ja $15$ punktos jāizvieto burti $A,\ B,\ C,\ D,\ E,\ F$.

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

**(A)** To var izdarīt, piemēram, rakstot pa riņķi burtus šādā secībā:
$$A,\ B,\ C,\ D,\ E,\ A,\ C,\ E,\ B,\ D.$$

**(B)** Nē, to nevar izdarīt. Tā kā uzrakstīti $15$ burti, bet burtu pavisam ir $6$, tad kāds burts uzrakstīts vismaz $3$ reizes. Tam blakus atrodas $6$ burti, bet tā kā atliek tikai $5$ dažādi burti, tad kādi no tiem būs vienādi un veidos vienādu burtu pārus.


# <lo-sample/> LV.AMO.1999.7.1

Kādu lielāko daudzumu naturālu skaitļu, kas dalās ar $3$, var uzrakstīt, lietojot katru nenulles ciparu tieši vienu reizi?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ir tikai $3$ viencipara skaitļi, kas dalās ar $3$.

Tā kā pārējiem skaitļiem ir jābūt vismaz divciparu skaitļiem, tad skaitļu kopējais skaits nevar pārsniegt $3+\frac{6}{2}=6$. Sešus šādus skaitļus var uzrakstīt, piemēram, šādi:

$3,\ 6,\ 9,\ 21,\ 45,\ 78$.


# <lo-sample/> LV.AMO.1999.7.2

Rindā stāv $n$ dažāda auguma skolnieki. Pats kreisais no tiem ir īsāks par pašu labējo. Vai noteikti atradīsies tāds skolnieks, kura kaimiņš pa kreisi īsāks nekā viņa kaimiņš pa labi?

Atrisināt uzdevumu, ja

**(A)** $n=10$,

**(B)** $n=11$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, ne noteikti. Piemēram, skolnieku augumi var būt šādi (centimetros): $180,\ 210,\ 175,\ 205,\ 170,\ 200,\ 165,\ 195,\ 160,\ 190$.

**(B)** Jā, atradīsies. Aplūkosim skolniekus ar kārtas numuriem $1,\ 3,\ 5,\ 7,\ 9,\ 11$. Tā kā $11$-ais skolnieks ir garāks par pirmo, tad atradīsies skolnieki, kuri uzrakstītajā virknē stāv blakus un labais ir garāks par kreiso. Izvēloties skolnieku, kurš stāv starp viņiem, atradīsim prasīto skolnieku.


# <lo-sample/> LV.AMO.1999.7.3

Dots, ka $a,\ b,\ c,\ d$ - naturāli skaitļi un $a+b=c+d$. Pierādīt, ka skaitli $a^2+b^2+c^2+d^2$ var izsacīt kā triju veselu skaitļu kvadrātu summu.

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

No dotā seko, ka

$$\begin{aligned}a^2+b^2+c^2+d^2&=a^2+b^2+c^2+(a+b-c)^2=\\&=a^2+b^2+c^2+a^2+b^2+c^2+2ab-2ac-2bc=\\&=(a+b)^2+(a-c)^2+(b-c)^2.\end{aligned}$$


# <lo-sample/> LV.AMO.1999.7.4

Dots, ka $ABC$ ir vienādmalu trijstūris. Uz malas $BC$ ņemts punkts $M$, kas nav trijstūra $ABC$ virsotne. Taisnes, kas caur $M$ vilktas paralēli $AB$ un $AC$, krusto malas $AC$ un $AB$ atbilstoši punktos $E$ un $F$. Dots, ka $K$ un $L$ ir atbilstoši $BE$ un $CF$ viduspunkti. Pierādīt, ka $MKL$ ir vienādmalu trijstūris.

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

Skat. 26.4. zīm.

![](LV.AMO.1999.7.4A.png){ width=150px }

Trijstūri $EMB$ un $CMF$ ir vienādi, jo tiem ir vienādas divas malas $CM=EM$, $MF=MB$ un leņķi starp tām $\angle CMF=\angle EMB=120^{\circ}$. Pagriežot trijstūri $CMF$ ap virsotni $M$ par $60^{\circ}$ iegūstam trijstūri $EMB$. Tātad $CMF$ mediāna $ML$ pāriet par trijstūra $EMB$ mediānu $MK$.

Tas nozīmē, ka $ML=MK$ un leņķis $\angle LMK=60^{\circ}$. Tātad $MLK$ ir vienādmalu trijstūris.


# <lo-sample/> LV.AMO.1999.7.5

Dotas $13$ pēc ārējā izskata vienādas monētas. No tām $12$ monētas ir ar vienu masu, bet viena - ar atšķirīgu. Doti arī sviras svari bez atsvariem. Kā ar $2$ svēršanu palīdzību noskaidrot, vai atšķirīgā monēta ir vieglāka vai smagāka par pārējām?

(Pašu monētu atrast nav nepieciešams).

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

Uz viena svaru kausa uzliekam $6$ monētas un uz otra citas $6$ monētas. Ja svaru kausi ir līdzsvarā, tad atšķirīga ir atlikusī monēta un ar vienu svēršanu var noskaidrot vai tā ir vieglāka vai smagāka par pārējām.

Ja svaru kausi nav līdzsvarā, uzskatīsim, ka monētas uz kreisā kausa sver mazāk par monētām uz labā kausa. Uzliksim uz viena svaru kausa trīs monētas no kreisā svaru kausa un atlikušās trīs monētas no kreisā svaru kausa.

Ja svaru kausi līdzsvarojas, tad visas monētas no kreisā svaru kausa ir ar vienādu svaru, un atšķirīgā monēta atradās uz labā svaru kausa - tātad bija smagāka par pārējām.

Ja svaru kausi nav līdzsvarā, tad atšķirīgā monēta atradās uz kreisā svaru kausa - tātad bija vieglāka par pārējām.


# <lo-sample/> LV.AMO.1999.8.1

Dots, ka $a+b+c=0$ un $a \neq 0$. Pierādīt, ka vienādojumam $ax^2+bx+c=0$ ir saknes (varbūt vienādas), un izsacīt tās, neizmantojot kvadrātsaknes zīmi.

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

No vienādības $a+b+c=0$ seko, ka skaitlis $1$ ir vienādojuma $ax^2+bx+c=0$ sakne. Otru vienādojuma sakni atrodam izmantojot Vjeta teorēmu: $x_1=1,\ x_2=-\frac{b}{a}-1$.


# <lo-sample/> LV.AMO.1999.8.2

Dots, ka $ABC$ ir vienādsānu trijstūris, $AB=BC$. Uz malas $AC$ ņemts punkts $M$, kas nesakrīt ne ar $A$, ne ar $C$. Caur $M$ vilkta taisne $t$, kas perpendikulāra $AC$; tā krusto taisni $AB$ punktā $X$ un taisni $BC$ - punktā $Y$. Pierādīt, ka lieluma $MX+MY$ vērtība nav atkarīga no punkta $M$ izvēles uz $AC$.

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

Skat. 26.5. zīm.

![](LV.AMO.1999.8.2A.png){ width=300px }

Trijstūri $AXM$ un $CYM$ ir līdzīgi (taisnleņķa trijstūri ar vienādiem leņķiem). Ar $k$ apzīmēsim šo līdzīgo trijstūru katešu attiecību $k=\frac{XM}{AM}=\frac{YM}{MC}$.

Tad lielums $MX+MY=k \cdot (AM+MC)=k \cdot AC$ nav atkarīgs no punkta $M$ izvēles.


# <lo-sample/> LV.AMO.1999.8.3

Jānis raksta uz tāfeles skaitļus. Pirmais skaitlis ir $23$, katrs nākošais ir divas reizes lielāks par iepriekšējo. (Tātad pirmie uzrakstītie skaitļi ir $23;\ 46;\ 92;\ 184;\ldots$) Vai starp Jāņa uzrakstītajiem skaitļiem atradīsies divi tādi skaitļi, kuru pirmie cipari ir vienādi, otrie - arī vienādi, priekšpēdējie - arī vienādi? (Uzskatām, ka Jānis turpina rakstīšanu neierobežoti ilgi).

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

Aplūkosim katra uzrakstītā skaitļa pirmo, otro, priekšpēdējo un pēdējo ciparus. Ir iespējamas ne vairāk kā $10^4=10000$ dažādas ciparu kombinācijas.

Tikko būs uzrakstīti $10001$ skaitļi, starp kombinācijām vismaz divas būs vienādas; tātad uzrakstītajiem skaitļiem sakritīs pirmie, otrie, priekšpēdējie un pēdējie cipari.


# <lo-sample/> LV.AMO.1999.8.4

Rindā kaut kādā kārtībā jāizraksta naturālie skaitļi no $1$ līdz $13$, katrs tieši vienu reizi. Zināms, ka pirmajam skaitlim jābūt $13$, otrajam jābūt $1$, un katram skaitlim, sākot ar otro, jābūt visu pirms tam uzrakstīto skaitļu summas dalītājam. Kuru skaitli var rakstīt kā trešo?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kā trešo var ierakstīt skaitli $7$, jo virkne

$13,\ 1,\ 7,\ 3,\ 8,\ 4,\ 9,\ 5,\ 10,\ 12,\ 6,\ 2,\ 8$

atbilst uzdevuma nosacījumiem. Var pārbaudīt, ka skaitli $2$ kā trešo ierakstīt nevar.


# <lo-sample/> LV.AMO.1999.8.5

Uz lapas rindā uzrakstīti naturāli skaitļi no $1$ līdz $20$:

$$1\ 2\ 3\ 4\ \ldots\ 19\ 20.$$

Divi spēlētāji pēc kārtas ieraksta pa vienai "$+$", "$-$" vai "$\cdot$" zīmei jebkurā vēl brīvā atstarpē starp blakus uzrakstītajiem skaitļiem. Spēle beidzas, kad ierakstītas visas $19$ zīmes.

Pierādīt, ka spēlētājs, kas izdara pirmo gājienu, var panākt, lai iegūtās aritmētiskās izteiksmes vērtība būtu pāra skaitlis.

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

Pirmajā gājienā pirmais spēlētājs ieraksta reizināšanas zīmi starp skaitļiem $1$ un $2$.

Tagad atlikuši $9$ nepāra skaitļi, kuriem abās pusēs ir brīvas vietas, kuras sadalītas $9$ pāros; uz katru otrā spēlētāja gājienu pirmais spēlētājs pāra otrajā vietā ieliek reizināšanas zīmi. Tas nozīmē, ka rezultātā katrs nepāra skaitlis būs pareizināts ar kādu pāra skaitli un aritmētiskās izteiksmes vērtība būs pāra skaitlis.


# <lo-sample/> LV.AMO.1999.9.1

Atrisināt vienādojumu sistēmu
$$\begin{cases}x^2+y=1,\\x+y^2=1.\end{cases}$$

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

Atņemot no pirmā vienādojuma otro iegūstam:
$$x^2+y-x-y^2=0 \Rightarrow (x-y)\cdot(x+y)=x-y.$$

**(A)** ja $x-y=0$, tad $x=y=-\frac{1}{2}\pm\frac{\sqrt{5}}{2}$;

**(B)** ja $x-y\neq 0$, tad $x+y=1$, $x^2=1-y=x \Rightarrow x\in\{0,\ 1\}$, un iegūstam divus atrisinājumus $\{(1,\ 0),\ (0,\ 1)\}$.

Uzdevumu var atrisināt arī ar ievietošanas metodi.


# <lo-sample/> LV.AMO.1999.9.2

Dots, ka $k$ ir naturāls skaitlis. Pierādīt:

**(A)** ja $k=m+2mn+n$, kur $m$ un $n$ - naturāli skaitļi, tad $2k+1$ nav pirmskaitlis,

**(B)** ja $2k+1$ nav pirmskaitlis, tad eksistē tādi naturāli skaitļi $m$ un $n$, ka $k=m+2mn+n$.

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

**(A)** Ja $k=m+2mn+n$, tad
$$2k+1=2m+4mn+2n+1=(2m+1)\cdot(2n+1).$$

Tā kā $2m+1>1$ un $2n+1>1$, tad $2k+1$ nav pirmskaitlis.

**(B)** Dots, ka $2k+1$ nav pirmskaitlis. Tātad $2k+1=a\cdot b$, kur $a$ un $b$ ir divi nepāra skaitļi, kas lielāki par $1$. Tad, ņemot $m=\frac{a-1}{2}$ un $n=\frac{b-1}{2}$, iegūstam:
$$k=\frac{ab-1}{2}=\frac{a-1}{2}+2\cdot\frac{a-1}{2}\cdot\frac{b-1}{2}+\frac{b-1}{2}=m+2mn+n.$$


# <lo-sample/> LV.AMO.1999.9.3

Punkts $M$ ir paralelograma $ABCD$ malas $AD$ viduspunkts. Punkts $K$ ir tā perpendikula pamats, kas vilkts no $B$ pret taisni $CM$. Pierādīt, ka $AB=AK$.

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

Skat. 26.6. zīm.

![](LV.AMO.1999.9.3A.png){ width=200px }

Pagarinām taisni $CM$ līdz krustpunktam $N$ ar taisni $AB$. Tad trijstūri $AMN$ un $DMC$ ir vienādi (tie ir līdzīgi trijstūri un $AM=MD$). Tātad $AN=CD=AB$. Tas nozīmē, ka $A$ ir taisnleņķa trijstūra $NKB$ hipotenūzas viduspunkts. Tātad $A$ ir trijstūra $NKB$ apvilktās riņķa līnijas centrs, un $AK=AB$.


# <lo-sample/> LV.AMO.1999.9.4

Uz riņķa līnijas atzīmēti $n$ punkti, $n>3$. Pakāpeniski novelkam pa vienam nogrieznim, kas savieno divus no dotajiem punktiem, pie tam neviens no jauna novilkts nogrieznis nekrusto nevienu no iepriekšējiem. Pirmo novilkto nogriezni krāso baltu, otro - sarkanu, trešo - baltu, ceturto - sarkanu, utt. Nogriežņus turpina vilkt, kamēr vien tas iespējams; vilkšanas secība var būt patvaļīga. Kādā krāsā būs pēdējais novilktais nogrieznis.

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

Nogriežņu novilkšana beigsies, kad būs uzzīmētas visas daudzstūra malas (jo tās var vilkt jebkurā situācijā) un $n$-stūris būs sadalīts trijstūros (citādi būtu iespējams novilkt kāda daudzstūra diagonāli. Apzīmēsim trijstūru skaitu ar $t$. Šo trijstūru iekšējo leņķu summa ir vienāda ar regulāra $n$-stūra iekšējo leņķu summu; tātad $t\cdot 180^{\circ}=(n-2)\cdot 180^{\circ} \Rightarrow t=n-2$.

Pieņemsim, ka novilktas $d$ $n$-stūra diagonāles. Tad trijstūru kopējais malu skaits ir $3t=n+2d \Rightarrow 3n-6=n+2d \Rightarrow n=d+3$.

Tātad pavisam novilkti $n+d=2n-3$ - nepāra skaits nogriežņu. Tas nozīmē, ka pēdējais no novilktajiem nogriežņiem būs tādā pašā krāsā kā pirmais - tātad baltā krāsā.


# <lo-sample/> LV.AMO.1999.9.5

Vairākās kaudzēs kopā ir $n$ konfektes. Ar vienu gājienu atļauts izvēlēties jebkuras $2$ kaudzes un no lielākās pārlikt mazākajā tik konfekšu, cik mazākajā jau ir (vai apvienot abas kaudzes vienā kaudzē, ja tajās ir vienāds konfekšu daudzums).

Vai taisnība, ka konfektes var apvienot vienā visas kaudzē neatkarīgi no to sākotnējā sadalījuma, ja

**(A)** $n=64$,

**(B)** $n=100$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Tas ir iespējams. Sākumā kaudzīšu ar nepāra skaitu konfekšu ir pāra skaits. Apvienojam tās pa pāriem un no lielākās kaudzītes pārliekam mazākajā kaudzītē atbilstošo konfekšu skaitu. Tagad visās kaudzītēs ir pāra skaits konfekšu. Uzskatīsim, ka mums tagad ir $32$ dubultkonfektes, kuras turpmāk neatdalīsim. Tagad mums ir pāra skaits kaudzīšu, kurās ir nepāra skaits dubultkonfekšu. Atkārtojot iepriekšējo operāciju, iegūstam kaudzītes, kurās kopā ir $16$ kvadrokonfektes. Atkārtojot iepriekšējo operāciju, iegūstam kaudzītes, kurās kopā ir $8$ oktāvkonfektes ($8$ apvienotas konfektes). Līdzīgi iegūstam $4$ $16$-konfektes, $2$ $32$-konfektes un vienu kaudzi ar $64$ konfektēm.

**(B)** Nē, ne vienmēr. Pieņemsim, ka sākumā mums ir $5$ kaudzītes pa $20$ konfektēm katrā. Lai visas konfektes pēdējā gājienā apvienotu vienā kaudzē, iepriekšējā gājienā jāiegūst divas kaudzes ar $50$ konfektēm katrā. Taču visās kaudzēs konfekšu skaits visu laiku dalīsies ar $20$, bet $50$ ar $20$ nedalās.


# <lo-sample/> LV.AMO.1999.10.1

Dots, ka $x^2+y^2=1$, $x$ un $y$ - pozitīvi skaitļi. Kādas vērtības var pieņemt reizinājums $xy$?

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

Ievērojam, ka

$$x^2y^2=x^2(1-x^2)=x^2-x^4=\frac{1}{4}-\left(\frac{1}{2}-x^2\right)^2\leq \frac{1}{4}.$$

Tā kā $x$ un $y$ - pozitīvi skaitļi, tad $0<xy$. Iegūstam:

$$0<xy\leq \frac{1}{2}.$$

Vēl ir jāpierāda, ka, ja $c$ ir patvaļīgs reāls skaitlis, kuram izpildās nevienādības

$$0<c\leq \frac{1}{2},$$

tad sekojošai vienādojumu sistēmai ir reāli atrisinājumi.

$$\begin{cases} x^2+y^2=1,\\ xy=c. \end{cases}$$

Pieskaitot un atņemot otro vienādojumu no pirmā reizinātu ar $2$, iegūstam:

$$x^2+2xy+y^2=1+2c,\quad x^2-2xy+y^2=1-2c.$$

Tātad, pieņemot, ka $x\geq y$, iegūstam:

$$x+y=\sqrt{1+2c},\quad x-y=\sqrt{1-2c}.$$

No šejienes viegli atrast $x$ un $y$ vērtības, kas apmierina uzdevuma nosacījumus:

$$\begin{cases} x=\frac{\sqrt{1+2c}+\sqrt{1-2c}}{2},\\ y=\frac{\sqrt{1+2c}-\sqrt{1-2c}}{2}. \end{cases}$$


# <lo-sample/> LV.AMO.1999.10.2

Atrisināt reālos skaitļos vienādojumu

$$(x^2+x+1)^3+(x^2-2x-2)^3=(2x^2-x-1)^3.$$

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

Apzīmēsim $x^2+x+1=a$, $x^2-2x-2=b$. Tad vienādojumu var pārrakstīt formā:

$$a^3+b^3=(a+b)^3\ \Leftrightarrow\ (a+b)\cdot(a^2-ab+b^2)=(a+b)^3.$$

Jāaplūko divi gadījumi:

1) $a+b=0\ \Leftrightarrow\ 2x^2-x-1=0\ \Leftrightarrow\ x_1=1,\ x_2=-\frac{1}{2}$.

2) $a^2-ab+b^2=(a+b)^2\ \Leftrightarrow\ 3ab=0$.

a) $a=0\ \Leftrightarrow\ x^2+x+1=0$, vienādojumam nav reālu sakņu,

b) $b=0\ \Leftrightarrow\ x^2-2x-2=0$, $x=1\pm\sqrt{3}$.


# <lo-sample/> LV.AMO.1999.10.3

Trijstūrī $ABC$ novilkta bisektrise $BD$. Trijstūrim $BDC$ apvilktā riņķa līnija krusto malu $AB$ punktā $E$, bet trijstūrim $ABD$ apvilktā riņķa līnija krusto malu $BC$ punktā $F$. Pierādīt, ka $AE=CF$.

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

Skat. 26.7. zīm.

![](LV.AMO.1999.10.3A.png){ width=200px }

No teorēmas par sekantes reizinājumu ar tās ārējo daļu iegūstam:

$$\begin{cases} AB\cdot AE=AC\cdot AD,\\ CB\cdot CF=CA\cdot CD. \end{cases}$$

Izdalot šīs vienādības, iegūstam:

$$\frac{AB}{CB}\cdot \frac{AE}{CF}=\frac{AD}{CD}.$$

No trijstūra $ABC$ leņķa bisektrises īpašības zināms, ka

$$\frac{AB}{CB}=\frac{AD}{CD}.$$

Tātad, no iepriekšējās vienādības seko, ka

$$\frac{AE}{CF}=1\ \Rightarrow\ AE=CF,$$

kas arī bija jāpierāda.


# <lo-sample/> LV.AMO.1999.10.4

Uz tāfeles uzrakstīti $1999$ naturāli skaitļi (starp tiem var būt arī vienādi). Ar vienu gājienu atļauts nodzēst divus skaitļus un to vietā uzrakstīt nodzēsto skaitļu lielāko kopīgo dalītāju un mazāko kopīgo dalāmo.

Pierādīt, ka izdarot šādus gājienus pietiekami ilgi, uz tāfeles uzrakstītie skaitļi kādreiz pārstās mainīties.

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

Apzīmēsim $\mathrm{LKD}(x,y)=(x,y)=u$, bet $\mathrm{MKD}(x,y)=[x,y]=v$. No vienādības $u\cdot v=x\cdot y$ seko, ka kopējais skaitļu reizinājums $R$ nemainās. Atzīmēsim, ka no šejienes seko, ka kopējā skaitļu summa nevar palielināties bezgalīgi ilgi. Tiešām, ja skaitļu summa palielinātos bezgalīgi ilgi, tad tā kļūtu lielāka par $1999R$. Tādā gadījumā kāds no skaitļiem būtu lielāks par $R$, un arī viss reizinājums būtu palielinājies.

Atliek pierādīt tikai tādu faktu:

Ja $x<y$, $u<x<y<v$, kur $u,x,y,v$ - reāli skaitļi, $xy=uv$, tad $u+v>x+y$.

Šis fakts nozīmē, ka, aizvietojot skaitļus $x$, $y$ ar to lielāko kopīgo dalītāju un mazāko kopīgo dalāmo visu skaitļu summa palielinās (izņemot gadījumu, kad $x=u$ un $y=v$). Pierādījums:

$$u+v=\sqrt{(u-v)^2+4uv}>\sqrt{(x-y)^2+4xy}=x+y.$$

Tas nozīmē, ka ar laiku iestāsies stabilizācija; no jebkuriem diviem skaitļiem viens būs otra dalītājs un izpildīsies vienādības $u=(x,y)$ un $v=[x,y]$; tātad vai nu $x$ būs skaitļa $y$ dalītājs, vai otrādi.


# <lo-sample/> LV.AMO.1999.10.5

Jānis uzrakstījis naturālus skaitļus no $1$ līdz $20$ (katru vienu reizi) rindā kaut kādā kārtībā; Andris šo kārtību nezina. Ar vienu gājienu Andris var nosaukt jebkurus $10$ skaitļus, un Jānis viņam pasacīs, kādā secībā šie $10$ skaitļi atrodas rindā. Izdomājiet paņēmienu, kas ļauj Andrim atrast Jāņa uzrakstīto virkni, izmantojot iespējami maz jautājumu. **Nav jāpierāda**, ka Jūsu atrastais jautājumu skaits ir vismazākais iespējamais.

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

Pierādīsim, ka Andrim pietiek ar $5$ jautājumiem.

1) Andris uzzina skaitļu $1,\ 2,\ 3,\ldots,10$ relatīvo kārtību;

2) Andris uzzina skaitļu $11,\ 12,\ldots,20$ relatīvo kārtību.

Pieņemsim, ka šīs relatīvās kārtības ir

$$x_1,x_2,\ldots,x_5,x_6,\ldots,x_{10},$$

$$y_1,y_2,\ldots,y_5,y_6,\ldots,y_{10}.$$

3) Andris izveido kopu $\{x_1,x_2,x_3,x_4,x_5,y_1,y_2,y_3,y_4,y_5\}$ un uzzina tās relatīvo kārtību. Pieņemsim, ka tā ir $z_1,\ z_2,\ldots,z_{10}$. Mēs apgalvojam, ka $z_1,\ z_2,\ z_3,\ z_4,z_5$ ir pieci mazākie skaitļi Jāņa izveidotajā virknē. Tiešām visi šie skaitļi sakārtoti augošā secībā un ir mazāki par $15$ skaitļiem

$$\{x_6,\ldots,x_{10},y_6,\ldots,y_{10},z_6,\ldots z_{10}\}.$$

4) Jautājot par $\{x_6,\ldots,x_{10},y_6,\ldots,y_{10}\}$, Andris līdzīgi noskaidro piecus lielākos virknes locekļus un to izkārtojumu.

5) Ar pēdējo jautājumu par atlikušajiem $10$ skaitļiem Andris noskaidro to secību virknē.


# <lo-sample/> LV.AMO.1999.11.1

Doti sviras svari bez atsvariem un sešas pēc ārējā izskata vienādas monētas; to masas visas ir dažādas. Andris norāda Jānim uz divām monētām. Izdomājiet paņēmienu, kas Jānim ar iespējami mazu svēršanu skaitu ļauj noskaidrot, vai šīs monētas atrastos blakus, ja visas sešas monētas saliktu rindā masu pieaugšanas secībā. **Nav jāpierāda**, ka Jūsu atrastais svēršanu daudzums ir mazākais iespējamais.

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

Pieņemsim, ka Andra norādītās monētas ir $a$ un $b$, bet pārējās ir $x,\ y,\ z,\ t$. Jānis salīdzina katru monētu no kopas $\{a,\ b\}$ ar katru monētu no kopas $\{x,\ y,\ z,\ t\}$. Monētas $a$ un $b$ atrodas blakus tad un tikai tad, kad visu svēršanu rezultātos $a$ un $b$ dod vienādas atbildes.

Tātad Jānim pietiek ar $8$ svēršanām. Nav zināms, vai iespējams to izdarīt ar mazāku svēršanu skaitu. Taču, izmantojot datoru un pareizi sastādītu programmu, to varētu noskaidrot.


# <lo-sample/> LV.AMO.1999.11.2

Smaragda pilsētas armijā ir $n$ karavīri. Cik dažādos veidos var sarīkot paaugstināšanu dienesta pakāpē un ordeņa piešķiršanu, ja jāievēro divi nosacījumi:

**(A)** katru, kas saņem ordeni, paaugstina arī dienesta pakāpē;

**(B)** ir karavīri, kurus dienesta pakāpē gan paaugstina, bet ordeni viņi nesaņem.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katram karavīram piešķirsim vienu no trim apzīmējumiem:

$N$ - netiek apbalvots un paaugstināts dienesta pakāpē,

$P$ - tiek paaugstināts, bet nesaņem ordeni,

$O$ - tiek paaugstināts un saņem ordeni.

Tā kā varianti ir $3$, tad ir iespējami $3^n$ apbalvošanu varianti. No šī skaitļa ir jāatņem $2^n$ apbalvošanu varianti, kad nenotiek paaugstināšana dienesta pakāpē, bet tiek piešķirts ordenis. Tātad galīgā atbilde ir $3^n-2^n$.


# <lo-sample/> LV.AMO.1999.11.3

Dots, ka $x^2+y^2+z^2=t^2$, kur $x,\ y,\ z,\ t$ - naturāli skaitļi. Cik no skaitļiem $x,\ y,\ z,\ t$ var būt pāra skaitļi?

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

Vienādības $2^2+2^2+1^2=3^2$ un $4^2+4^2+2^2=6^2$ parāda, ka var būt gan $2$, gan $4$ pāra skaitļi. Acīmredzami nevar būt $1$ vai $3$ pāra skaitļi, jo tad pretējo pušu izteiksmēm būs dažāda paritāte. Atlicis pārliecināties, ka nevar būt arī $0$ pāra skaitļu; tātad, ka visi skaitļi nevar būt nepāra skaitļi. No vienādības

$$(2k+1)^2=4k^2+4k+1$$

seko, ka nepāra skaitļa kvadrāts ir kongruents ar $1$ pēc moduļa $4$. Tātad, ja visi skaitļi būtu nepāra skaitļi, tad no vienādības $x^2+y^2+z^2=t^2$ sekotu kongruence

$$1+1+1\equiv 1\pmod 4,$$

kas nav patiesa. Tātad starp dotajiem skaitļiem var būt $2$ vai $4$ pāra skaitļi.


# <lo-sample/> LV.AMO.1999.11.4

Dots, ka $A_1A_2A_3\ldots A_n$ - regulārs $n$-stūris. Tā virsotnēs atbilstoši dzīvo skudras $S_1,\ S_2,\ \ldots,\ S_n$. Kādu rītu skudra $S_1$ sastādīja plānu, kādā secībā viņa apmeklēs visas pārējās skudras, katru vienu reizi; pieņemsim, ka šī secība bija $S_{i_1},\ S_{i_2},\ \ldots,\ S_{i_{n-1}}$. Sastādījusi plānu, $S_1$ nekavējoties sāka rāpot virsotnes $A_{i_1}$ virzienā. Norāpojusi pusceļu, viņa pārdomāja, pagriezās un sāka rāpot virsotnes $A_{i_2}$ virzienā. Norāpojusi trešdaļu ceļa, viņa pagriezās un sāka rāpot virsotnes $A_{i_3}$ virzienā. Norāpojusi ceturtdaļu ceļa, viņa pagriezās un sāka rāpot virsotnes $A_{i_4}$ virzienā, utt. Kur atradīsies skudra $S_1$ pēc tam, kad tā būs pēdējo reizi mainījusi savas domas un norāpojusi $\frac{1}{n}$ attāluma līdz virsotnei $A_{i_{n-1}}$?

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

Apzīmēsim ar $O$ regulārā $n$-stūra centru.

Ar matemātisko indukciju pierādīsim, ka pēc $k$ posmu veikšanas skudra atradīsies tādā punktā $X_k$, kuram izpildās vienādība

$$\overrightarrow{OX_k}=\frac{\overrightarrow{OA_1}+\overrightarrow{OA_2}+\cdots+\overrightarrow{OA_{k+1}}}{k+1}.$$

Bāze. Ja $k=0$, tad apgalvojums izpildās, jo $\overrightarrow{OX_0}=\overrightarrow{OA_1}=\frac{\overrightarrow{OA_1}}{0+1}$.

Induktīvā pāreja.

$$\overrightarrow{OX_{k+1}}=\overrightarrow{OX_k}+\frac{1}{k+2}\overrightarrow{X_kA_{k+1}}=\overrightarrow{OX_k}+\frac{1}{k+2}\left(\overrightarrow{OA_{k+1}}-\overrightarrow{OX_k}\right)=$$

$$=\frac{k+1}{k+2}\cdot\overrightarrow{OX_k}+\frac{1}{k+2}\overrightarrow{OA_{k+1}}=\frac{\overrightarrow{OA_1}+\cdots+\overrightarrow{OA_{k+2}}}{k+2}.$$

Tas arī bija jāpierāda. Pēc $n-1$ posmu veikšanas skudra atradīsies tādā punktā $B$, ka $\overrightarrow{OB}=\frac{\overrightarrow{OA_1}+\overrightarrow{OA_2}+\cdots+\overrightarrow{OA_n}}{n}$. Tā kā $O$ ir regulāra daudzstūra smaguma centrs, tad pēdējā summa ir vienāda ar $\overrightarrow{0}$. Tas nozīmē, ka skudra beigās atradīsies regulārā daudzstūra centrā.


# <lo-sample/> LV.AMO.1999.11.5

Dots, ka $a+b+c+d=0$ un $a^2+b^2+c^2+d^2=1$. Pierādīt, ka

$$-1\leq ab+bc+cd+da\leq 0.$$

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

$$ab+bc+cd+da=(a+c)(b+d)=-(a+c)^2\leq 0.$$

No otras puses

$$1=a^2+b^2+c^2+d^2\geq \frac{1}{2}\left((a+c)^2+(b+d)^2\right)\geq |a+c|\cdot |b+d|.$$

Pierādījumā tika izmantota nevienādība

$$a^2+c^2\geq \frac{1}{2}(a+c)^2\ \Leftrightarrow\ \frac{1}{2}(a-c)^2\geq 0,$$

kā arī nevienādība

$$\frac{1}{2}\left(x^2+y^2\right)\geq |x|\cdot |y|\ \Leftrightarrow\ \frac{1}{2}\left(|x|-|y|\right)^2\geq 0.$$


# <lo-sample/> LV.AMO.1999.12.1

Cik atrisinājumu reālos skaitļos ir vienādojumam

$$x^{3}+x^{2}+1=0?$$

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

Apskatām funkciju $f(x)=x^{3}+x^{2}$. Ja $x \geq 0$, tā ir monotoni augoša. Tā kā $f(0)=0<1$ un $f(1)=2>1$, tad vienādojumam $x^{3}+x^{2}=1$ eksistē tieši viena pozitīva sakne.

Ja $x<-1$, tad $x^{3}+x^{2}=|x|^{2}-|x|^{3}<0<1$.

Ja $-1 \leq x<0$, tad $x^{3}+x^{2}=|x|^{2}-|x|^{3}<|x|^{2}<1$.

No šīm nevienādībām redzam, ka dotajam vienādojumam negatīvu sakņu nav. Tātad šim vienādojumam ir viena reāla sakne.


# <lo-sample/> LV.AMO.1999.12.2

Funkcija $f(x)$ definēta visiem reāliem $x$ un pieņem reālas vērtības. Zināms, ka vienlaicīgi izpildās sekojošas divas īpašības:

**(A)** visiem reāliem $x$ pastāv nevienādība $f(x) \leq x$,

**(B)** visiem reāliem $x$ un $y$ pastāv nevienādība

$$f(x+y) \leq f(x)+f(y).$$

Atrast visas šādas funkcijas $f(x)$ un pierādīt, ka citu bez atrastajām nav.

<small>

* questionType:
* domain:
* seeAlso: LV.NOL.1981.10.5
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No īpašības **(A)** seko, ka $f(0) \leq 0$.

Ievietojot īpašības **(B)** nevienādībā $x=y=0$, iegūstam

$$f(0) \leq f(0)+f(0) \Rightarrow f(0) \geq 0.$$

Tātad $f(0)=0$.

Ievietojot īpašības **(B)** nevienādībā $y=-x$, iegūstam

$$f(x)+f(-x) \geq f(0)=0.$$

Saskaitot nevienādības $f(x) \leq x$ un $f(-x) \leq -x$, iegūstam nevienādību

$$f(x)+f(-x) \leq 0.$$

Tātad $f(x)+f(-x)=0$, turklāt šī vienādība var izpildīties tikai, ja $f(x)=x$ un $f(-x)=-x$.

Tas nozīmē, ka vienīgā funkcija, kurai var izpildīties dotās īpašības ir funkcija $f(x)=x$. Pārbaude parāda, ka šai funkcijai izpildās abi uzdevuma nosacījumi.


# <lo-sample/> LV.AMO.1999.12.3

Vai telpā var novietot $5$ punktus tā, lai vienlaicīgi izpildītos sekojošas īpašības:

**(A)** nekādi $4$ no tiem neatrodas vienā plaknē,

**(B)** visi attālumi starp tiem ir dažādi,

**(C)** visām $5$ posmu slēgtām lauztām līnijām, kuru virsotnes ir šie $5$ punkti, garumi savā starpā ir vienādi?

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

Jā, var. Telpā aplūkosim $5$ lodes, kuras savstarpēji ārēji pieskaras viena otrai un jebkuru divu ložu rādiusu garumu summas nav vienādas. Protams, ka šādas konstrukcijas iespējamību ir jāpamato.

Lai to izdarītu var aplūkot četras lodes ar rādiusiem $M+1$, $M+2$, $M+4$, $M+8$, kas savstarpēji pieskaras ($M$ ir liels skaitlis) un vienu lodi, kas pieskaras šīm četrām.

Piecus punktus izvēlēsimies kā konstruēto ložu centrus. Tad acīmredzami izpildās uzdevuma pirmie divi nosacījumi. Trešais nosacījums seko no tā, ka jebkura $5$ posmu lauzta līnija, kuras virsotnes ir ložu centri, sastāv no visu piecu ložu diviem rādiusiem; tātad tās garums ir šo piecu ložu diametru summa.


# <lo-sample/> LV.AMO.1999.12.4

Katram naturālam skaitlim no $1$ līdz $2^{n}$ atrodam lielāko nepāra skaitli, ar kuru tas dalās. Atrodiet šo lielāko nepāra dalītāju summu.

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

Apzīmēsim meklējamo summu ar $S(n)$. Skaidrs, ka $S(1)=2$.

Salīdzināsim kopas $\{1,\ 2,\ \ldots,\ 2^{n}\}$ un $\{1,\ 2,\ \ldots,\ 2^{n},\ 2^{n}+1,\ \ldots,\ 2^{n+1}\}$.

Otru kopu no pirmās var iegūt šādi: pareizināt visus pirmās kopas skaitļus ar $2$ (šo skaitļu lielākie nepāra dalītāji nemainīsies) un pievienot visus nepāra skaitļus no $1$ līdz $2^{n+1}-1$. Šo nepāra skaitļu lielākie nepāra reizinātāji ir paši skaitļi.

Ievērosim, ka $1+3+\cdots+(2^{n+1}-1)=4^{n}$. Tātad

$$S(n+1)=S(n)+4^{n}.$$

No šejienes iegūstam

$$S(n)=2+4^{1}+4^{2}+\cdots+4^{n-1}=1+(1+4^{1}+4^{2}+\cdots+4^{n-1})=1+\frac{4^{n}-1}{4-1}=\frac{4^{n}+2}{3}.$$


# <lo-sample/> LV.AMO.1999.12.5

Koordinātu plaknē punktos ar veselām koordinātēm atrodas $4$ figūriņas. Ar vienu gājienu var izvēlēties trīs figūriņas $A$, $B$, $C$ un pārbīdīt figūriņu $A$ par nogriezni, kas vienāds un paralēls ar $BC$.

Andris norāda uz divām figūriņām. Pierādīt, ka ar šādu gājienu palīdzību norādītās $2$ figūriņas var sabīdīt vienā punktā.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms pierādīsim lemmu.

_Lemma._ Ja trīs figūras atrodas uz vienas rūtiņu līnijas (sakrīt vai nu $x$ vai $y$ koordināte), tad var panākt, ka jebkuras divas no šīm figūriņām atradīsies vienā punktā.

_Pierādījums._ Pieņemsim, ka punkti $A$, $B$, $C$ novietoti uz taisnes uzrakstītajā secībā un $AB \geq BC$ (otrs gadījums ir simetrisks). Tādā gadījumā punktu $C$ pārbīdām par vektoru $\overrightarrow{BA}$. Visu attālumu summa starp punktiem $A$, $B$, $C$ nepalielināsies. Pēc zināma laika tā būs konstanta. Tas nozīmēs, ka divi no punktiem, teiksim, $A$ un $B$ sakrīt.

Ja būtu jāsakrīt punktiem $A$ un $C$ (vai $B$ un $C$), tad izpildīsim vēl operāciju: pārbīdām $A$ par vektoru $\overrightarrow{BC}$.

Tagad apskatīsim četras figūriņas $A$, $B$, $C$, $D$ un to projekcijas $A_x$, $B_x$, $C_x$, $D_x$ uz koordinātu ass $Ox$. Jāpanāk, lai savienotos punkti $A$ un $B$. No lemmas seko, ka, izmantojot punktus $A$, $B$, $C$, mēs varam panākt, ka $A_x=B_x$. Pēc tam punktus $A$ un $B$ pārbīdīsim vienu pēc otra, saglabājot vienādību $A_x=B_x$. Tagad aplūkosim punktu $A$, $C$, $D$ projekcijas uz $Ox$ ass $A_x$, $C_x$, $D_x$. No lemmas seko, ka mēs varam panākt, lai $A_x=C_x$.

Tas nozīmē, ka tagad punktu $A$, $B$, $C$ koordinātes $A_x$, $B_x$, $C_x$ ir vienādas; tātad šie punkti atrodas uz vienas taisnes, kas paralēla $Oy$ asij. No lemmas seko, ka punktus $A$ un $B$ var sabīdīt vienā punktā.
