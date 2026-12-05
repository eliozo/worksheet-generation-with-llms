# <lo-sample/> LV.AMO.1978.5.1

Kādus ciparus jāieraksta skaitlī $42*7*$ zvaigznīšu vietā, lai iegūtais skaitlis dalītos ar $15$? Atrodiet visas atbildes.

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

Lai skaitlis dalītos ar $3$ un $5$, tā pēdējam ciparam jābūt $0$ vai $5$ un ciparu summai jādalās ar $3$. Tātad der šādi skaitļi: $42270$, $42570$, $42870$, $42075$, $42375$, $42675$, $42975$.


# <lo-sample/> LV.AMO.1978.5.2

Noskaidrojiet, vai taisnstūri ar izmēriem $7\ \text{cm} \times 9\ \text{cm}$ var sagriezt $3$ tādās daļās, no kurām var salikt kvadrātu, kura malas ir veselu skaitu centimetru garas? Saliekot kvadrātu, daļas nedrīkst pārklāties.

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

Nē, nevar. Iegūtā kvadrāta laukums būtu $63\ \text{cm}^2$, taču vesela skaitļa kvadrāts nevar būt $63$.


# <lo-sample/> LV.AMO.1978.5.3

Dots kvadrāts ar izmēriem $4 \times 4$ rūtiņas. Ierakstiet tā rūtiņās skaitļus no $1$ līdz $16$ tā, lai katrā horizontālajā rindiņā ierakstīto skaitļu summa būtu viena un tā pati. Summas skaitļiem, kas ierakstīti vertikālajās rindiņās, var būt dažādas. Katru skaitli drīkst ierakstīt tikai vienā rūtiņā.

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

Viens no atrisinājumiem parādīts 5.1. zīmējumā.

![](LV.AMO.1978.5.3A.png){ width=100px }


# <lo-sample/> LV.AMO.1978.5.4

Plkst. $12.00$ gliemezis sāk rāpties stabā, kura augstums ir $3$ m. Gliemezis rāpjas ar nemainīgu ātrumu - $10$ cm/min, vispirms viņš $3$ minūtes rāpjas uz augšu, pēc tam $2$ minūtes uz leju, tad atkal $3$ minūtes uz augšu un $2$ minūtes uz leju, utt. Cikos gliemezis sasniegs staba augšējo galu?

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

Katrās $5$ minūtēs gliemezis parāpjas $10$ cm uz augšu. Tātad $270$ cm augstumu tas sasniegs $\frac{270 \cdot 5}{10}=135$ minūtēs. Vēl pēc trim minūtēm tas sasniegs staba augšējo galu. Tas notiks plkst. $14.18$.


# <lo-sample/> LV.AMO.1978.5.5

Cik simetrijas asu ir kubam? Norādiet tās visas! (Pierādījumi nav vajadzīgi.)

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kubam ir $9$ simetrijas asis: trīs taisnes, kas iet caur pa pāriem ņemtu pretējo skaldņu centriem, un sešas taisnes, kas iet caur pa pāriem ņemtu pretējo šķautņu viduspunktiem.


# <lo-sample/> LV.AMO.1978.6.1

Atrisiniet vienādojumu $\frac{2x+1}{3}=\frac{0,5x+2}{5}$.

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

Iegūstam $5(2x+1)=3(0,5x+2)$, $8,5x=1$, $x=\frac{2}{17}$.


# <lo-sample/> LV.AMO.1978.6.2

Televīzijas torņa augstums ir $200$ m, tas sver $20\,000$ tonnas. Cik sver šī torņa precīzs modelis, kas izgatavots no tā paša materiāla un kura augstums ir $20$ cm?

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

Līdzīgu no viena materiāla izgatavotu figūru svari attiecas kā to tilpumi, bet tilpumi - kā lineāro izmēru trešās pakāpes. Tāpēc, ja modeļa svaru apzīmējam ar $x$ tonnām, tad $\frac{x}{20000}=\left(\frac{20}{20000}\right)^3$, $x=20\cdot 10^{-6}$. Tātad modelis sver $20$ gramus.


# <lo-sample/> LV.AMO.1978.6.3

Plaknē doti punkti $A$, $B$, $C$, $D$, $E$. Dots, ka $|AB|=1$ cm, $|BC|=3$ cm, $|CD|=8$ cm, $|DE|=2$ cm, $|AE|=14$ cm. Atrast nogriežņa $BD$ garumu.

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

Pēc dotā $AE=AB+BC+CD+DE$. Šāda vienādība var izpildīties tikai, ja $A$, $B$, $C$, $D$, $E$ atrodas uz vienas taisnes tieši šādā secībā. Tāpēc $BD=BC+CD=11$ cm.


# <lo-sample/> LV.AMO.1978.6.4

Konstruēt vienādsānu trijstūri, ja dots tā pamata garums un augstuma pret sānu malu garums.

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

Ja dotais augstuma garums ir lielāks par pamata garumu vai ir vienāds ar to, atrisinājumu nav. Ja nē, tad konstruējam taisnleņķa trijstūri $ABC$, kura hipotenūza $AB$ ir vienāda ar konstruējamā trijstūra pamatu, bet katete $AC$ - ar doto augstumu. $AB$ vidusperpendikula krustpunktu ar taisni $BC$ apzīmējam ar $O$. Tad $AOB$ ir meklējamais trijstūris.


# <lo-sample/> LV.AMO.1978.6.5

Jānim ir $7$ kartiņas. Uz katras no tām viņš uzrakstījis vienu skaitli - vai nu "$+1$", vai "$-1$". Ar vienu jautājumu Andris var par jebkurām trim uzzināt uz tām uzrakstīto skaitļu reizinājumu (bet pašus skaitļus Jānis viņam nesaka).

Pierādīt, ka ar $2$ jautājumiem Andris nevar uzzināt visu $7$ uz kartiņām uzrakstīto skaitļu reizinājumu.

Noteikt, kāds ir mazākais jautājumu skaits, ar kuru Andris var uzzināt visu $7$ uz kartiņām uzrakstīto skaitļu reizinājumu.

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

1) Ar diviem jautājumiem Andris var aptvert augstākais $6$ skaitļus. Tātad būs vismaz viena kartiņa, par kuru Andris nezin neko. Tātad viņš nevar neko pateikt par visu skaitļu reizinājumu, jo, mainot zīmi šajā kartiņā, mainītos arī visu skaitļu reizinājuma zīme.

2) Apzīmēsim uz kartiņām uzrakstītos skaitļus ar $a$, $b$, $c$, $d$, $e$, $f$, $g$. Andris uzdod Jānim jautājumus par šādiem reizinājumiem: $abc$, $ade$, $afg$. Šo skaitļu reizinājums
$$abc\cdot ade\cdot afg=abcdefg\cdot a^2=abcdefg$$
ir vienāds ar visu doto skaitļu reizinājumu, jo $a^2=1$.


# <lo-sample/> LV.AMO.1978.7.1

Sastādīt nevienādību, kuras atrisinājumu kopa ir
$$(-\infty,0)\cup(3,\infty).$$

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

Tāda nevienādība ir, piemēram, $\frac{x}{x-3}>0$.


# <lo-sample/> LV.AMO.1978.7.2

Atrast divus pēc kārtas sekojošus veselus skaitļus, starp kuriem atrodas izteiksmes $\sqrt{42}+\sqrt{43}$ vērtība.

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

Tā kā $6<\sqrt{42}<7$ un $6<\sqrt{43}<7$, tad $12<\sqrt{42}+\sqrt{43}<14$. Jānoskaidro, kas lielāks: $\sqrt{42}+\sqrt{43}$ vai $13$. Izdarīsim ekvivalentus pārveidojumus.

$$\sqrt{42}+\sqrt{43}>13 \Leftrightarrow 42+43+2\sqrt{42\cdot43}>169 \Leftrightarrow \sqrt{42\cdot43}>42 \Leftrightarrow$$
$$42\cdot43>42^2 \Leftrightarrow 43>42.$$

Tātad dotās izteiksmes vērtība atrodas starp skaitļiem $13$ un $14$.


# <lo-sample/> LV.AMO.1978.7.3

Pierādiet, ka no $10$ pēc kārtas ņemtiem veseliem pozitīviem skaitļiem ne vairāk kā $5$ ir pirmskaitļi. Vai $5$ no šādiem skaitļiem var būt pirmskaitļi?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja pirmais no $10$ pēc kārtas ņemtiem skaitļiem ir $1$, tad grupā ir četri pirmskaitļi: $2,\ 3,\ 5$ un $7$. Ja pirmais no $10$ pēc kārtas ņemtiem skaitļiem ir $2$, tad grupā ir pieci pirmskaitļi: $2,\ 3,\ 5,\ 7$ un $11$. Ja pirmais no $10$ pēc kārtas ņemtiem skaitļiem ir lielāks par $2$, tad puse no tiem ir pāra skaitļi un tie visi nav pirmskaitļi. Tātad pirmskaitļu ir ne vairāk par pieciem.


# <lo-sample/> LV.AMO.1978.7.4

Izliektu $10$-stūri pilnīgi jāpārklāj ar trijstūriem, kas neiziet ārpus $10$-stūra. Paši trijstūri savā starpā var pārklāties. Noteikt

**(A)** kā to izdarīt ar $8$ trijstūru palīdzību,

**(B)** kāds ir mazākais trijstūru skaits, ar kuru to var izdarīt?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ar $8$ trijstūriem to var izdarīt, piemēram, novelkot visas $10$-stūra diagonāles, kas iziet no vienas virsotnes. Tās sadala $10$-stūri $8$ trijstūros.

**(B)** Pierādīsim, ka ar mazāku trijstūru skaitu iztikt nevar. Katru $10$-stūra virsotni ir jāpārklāj ar trijstūru iekšējiem leņķiem. Tā kā $10$-stūra iekšējo leņķu summa ir $180^{\circ}\cdot(10-2)=180^{\circ}\cdot8$, bet viena trijstūra iekšējo leņķu summa ir $180^{\circ}$, tad pārklāšanā jāizmanto vismaz $8$ trijstūri.


# <lo-sample/> LV.AMO.1978.7.5

Dota taisne $l$ un uz tās punkts $M$. Dots tikai lineāls, kam abas malas paralēlas, un zīmulis. Kā konstruēt perpendikulu pret taisni $l$ punktā $M$?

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

Novietosim lineālu tā, ka viena tā mala iet caur punktu $M$, bet otra krusto taisni $l$ punktā $M_1$, un novilksim divas taisnes $t$ un $t_1$ gar lineāla malām. Pēc tam novietosim lineālu tā, lai viena mala sakristu ar taisni $t$, bet otra krustotu $l$ punktā $M_2$, un novilksim taisni $t_2$ gar otru lineāla malu (skat. $5.2.$ zīm.).

Novietosim tagad lineālu tā, lai tā viena mala ietu caur $M$, otra - caur $M_2$, bet malas nesakristu ar taisnēm $t$ un $t_2$, un novilksim taisni $t_3$ caur $M_2$ gar lineāla malu līdz krustpunktam $M_3$ ar taisni $t_1$.

$MM_3$ ir vajadzīgais perpendikuls. Pierādiet to, izmantojot to, ka $M$ ir vienādsānu trijstūra $M_1M_2M_3$ pamata viduspunkts.

![](LV.AMO.1978.7.5A.png){ width=250px }


# <lo-sample/> LV.AMO.1978.8.1

Virkni $\left(a_k\right)$ definē ar formulu $a_k=k^2+2k+3$, bet virkni $\left(b_k\right)$ - ar formulu $b_k=a_{k+1}-a_k$. Pierādīt, ka $\left(b_k\right)$ ir aritmētiskā progresija un atrast tās diferenci.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aprēķinām $b_k=a_{k+1}-a_k=(k+1)^2+2(k+1)+3-k^2-2k-3=2k+3$. Tātad $b_{k+1}-b_k=2(k+1)+3-2k-3=2$, un $\left(b_k\right)$ ir aritmētiska progresija ar diferenci $2$.


# <lo-sample/> LV.AMO.1978.8.2

Trapecei, kurā ievilkta riņķa līnija ar rādiusu $r$, sānu malas ar vienu no pamatiem veido leņķus $\alpha$ un $\beta$. Aprēķināt trapeces laukumu.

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

No taisnleņķa trijstūra $AEB$ (skat. $5.3.$ zīm.) izriet, ka $AB=\frac{2r}{\sin\alpha}$. Līdzīgi $CD=\frac{2r}{\sin\beta}$. Tā kā trapecē var ievilkt riņķa līniju, tad $AB+CD=BC+AD$. Tāpēc

$$L=\frac{1}{2}(AD+BC)\cdot 2r=2r^2\left(\frac{1}{\sin\alpha}+\frac{1}{\sin\beta}\right).$$

![](LV.AMO.1978.8.2A.png){ width=200px }


# <lo-sample/> LV.AMO.1978.8.3

$3.$ zīmējumā parādīts viens no iespējamiem kuba virsmas izklājumiem. Uzzīmēt citus iespējamos kuba virsmas izklājumus, kas sastāv no $6$ kvadrātiņiem.

![](LV.AMO.1978.8.3.png){ width=80px }

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Citi iespējamie kuba virsmas izklājumi, kas sastāv no $6$ kvadrātiņiem, parādīti $5.4.$ zīm.

![](LV.AMO.1978.8.3A.png){ width=450px }


# <lo-sample/> LV.AMO.1978.8.4

Skaitli sauc par līdzsvarotu, ja kāds tā sākuma fragments decimālajā pierakstā sakrīt ar kādu beigu fragmentu decimālajā pierakstā. Piemēram skaitļi $20320$, $1971$, $46146$ ir līdzsvaroti. Pierādīt, ka eksistē skaitlis, kas kļūst līdzsvarots, ja tam labajā pusē pieraksta

**(A)** jebkuru no cipariem $1$ vai $2$,

**(B)** jebkuru no cipariem $1$, $2$, $3$, $4$, $5$,

**(C)** jebkuru ciparu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaitlis $121$ apmierina **(A)** punkta prasību. Tiešām līdzsvarots ir gan skaitlis $\underline{1}21\underline{1}$, gan skaitlis $\underline{12}\underline{12}$.

Skaitlis $1213121$ kļūst līdzsvarots, ja tam labajā pusē pieraksta jebkuru no cipariem $1$, $2$, $3$.

Skaitlis $121312141213121$ kļūst līdzsvarots, ja tam labajā pusē pieraksta jebkuru no cipariem $1$, $2$, $3$, $4$.

Beidzot, skaitlis $1213121412131215121312141213121$ kļūst līdzsvarots, ja tam labajā pusē pieraksta jebkuru no cipariem $1$, $2$, $3$, $4$, $5$; tātad tas apmierina **(B)** punkta prasību.

Turpinot šādu konstrukciju, mēs iegūsim skaitli, kurš kļūst līdzsvarots, ja tam labajā pusē pieraksta jebkuru ciparu.


# <lo-sample/> LV.AMO.1978.8.5

Dots, ka $a>0$, $b>0$, $a^3+b^3=a-b$. Pierādīt, ka $a^2+b^2<1$.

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

Tā kā $a^3+b^3>0$, tad arī $a-b>0$. Tātad $a^3-b^3<a^3+b^3=a-b$, $(a-b)(a^2+ab+b^2)<(a-b)$, $a^2+ab+b^2<1$, $a^2+b^2<1-ab<1$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.AMO.1978.9.1

$f(x)$, $g(x)$, $h(x)$, $v(x)$ ir funkcijas, kurām eksistē atvasinājums. Ar simbolu $\left| \begin{matrix} a & c \\ b & d \end{matrix} \right|$ sapratīsim izteiksmi $ad-bc$. Pierādīt, ka
$$\left| \begin{matrix} f(x) & h(x) \\ g(x) & v(x) \end{matrix} \right|'=\left| \begin{matrix} f'(x) & h'(x) \\ g(x) & v(x) \end{matrix} \right|+\left| \begin{matrix} f(x) & h(x) \\ g'(x) & v'(x) \end{matrix} \right|.$$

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

Izmantojot funkciju summas, starpības un reizinājuma atvasinājumu formulas, iegūstam
$$\left| \begin{matrix} f & h \\ g & v \end{matrix} \right|'=(fv-hg)'=(fv)'-(hg)'=f'v+fv'-h'g-hg'=(f'v-h'g)+(fv'-hg')=$$
$\left| \begin{matrix} f' & h' \\ g & v \end{matrix} \right|+\left| \begin{matrix} f & h \\ g' & h' \end{matrix} \right|$.


# <lo-sample/> LV.AMO.1978.9.2

Pierādīt, ka jebkuru trijstūra piramīdu var paralēli projicēt plaknē tā, lai projekcijā izveidotos paralelograms.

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

Izvēlamies trijstūra piramīdas $SABC$ pamata $ABC$ plaknē tādu punktu $D$, ka $ABCD$ ir paralelograms. Ja projekcijas virziens ir paralēls taisnei $SD$, tad piramīdas $SABC$ projekcija plaknē $ABC$ būs paralelograms $ABCD$.


# <lo-sample/> LV.AMO.1978.9.3

Attēlot koordinātu plaknē $Oxy$ to punktu $(x,\ y)$ kopu, kas apmierina sakarības $y>x^2-2$ un $|x+y|<1$.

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

Koordinātu plaknē uzzīmēsim parabolu $y=x^2-2$ un taisnes $y=-x+1$, $y=-x-1$. Meklējamā punktu kopa ir iezīmētais apgabals ($5.5.$ zīm.).

![](LV.AMO.1978.9.3A.png){ width=200px }


# <lo-sample/> LV.AMO.1978.9.4

Virkni $(a_n)$ veido šādi: $a_1$ izvēlas patvaļīgi, bet katram veselam pozitīvam $n$ $a_{n+1}=a_n^2-3a_n$. Noteikt,

**(A)** vai var tā izvēlēties $a_1$, lai virknes $(a_n)$ robeža būtu skaitlis $3$,

**(B)** kādi skaitļi var būt virknes $(a_n)$ robeža?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka pie kaut kādas fiksētas $a_1$ vērtības virknei eksistē galīga robeža $\lim_{n\to\infty} a_n=c$. Tādā gadījumā
$$c=\lim_{n\to\infty} a_{n+1}=\lim_{n\to\infty}(a_n^2-3a_n)=c^2-3c$$
Tas nozīmē, ka $c^2-4c=0$, no kurienes seko, ka vai nu $c=0$, vai nu $c=4$. Tātad skaitlis $3$ nevar būt virknes robeža.

Parādīsim, ka virknes robeža var būt gan $0$, gan $4$.

Tiešām, ja $a_1=0$, tad $a_2=0$, $a_3=0$, $\ldots$, $a_n=0$, un $\lim_{n\to\infty} a_n=0$.

Savukārt, ja $a_1=4$, tad $a_2=4$, $a_3=4$, $\ldots$, $a_n=4$, un $\lim_{n\to\infty} a_n=4$.


# <lo-sample/> LV.AMO.1978.9.5

Telpā doti $4$ punkti, kas neatrodas vienā plaknē. Cik ir tādu paralēlskaldņu, kuriem šie $4$ punkti ir virsotnes?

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

Atbilde: pavisam iespējami $29$ šādi paralēlskaldņi.


# <lo-sample/> LV.AMO.1978.10.1

Atrisināt vienādojumu $1+\sin x+\cos x=0$.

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

Izdarot ekvivalentus pārveidojumus, iegūstam

$$(1+\cos x)+\sin x=0 \Leftrightarrow 2\cos^2\frac{x}{2}+2\sin\frac{x}{2}\cos\frac{x}{2}=0 \Leftrightarrow$$

$2\cos\frac{x}{2}\left(\cos\frac{x}{2}+\sin\frac{x}{2}\right)=0$.

Ja $\cos\frac{x}{2}=0$, tad $x=\pi+2\pi n$ ($n\in Z$).

Ja $\cos\frac{x}{2}+\sin\frac{x}{2}=0$, tad, izdalot ar $\cos\frac{x}{2}$ ($\cos\frac{x}{2}\neq 0$), iegūstam $\operatorname{tg}\frac{x}{2}=-1$;

$x=-\frac{\pi}{2}+\pi k$ ($k\in Z$).


# <lo-sample/> LV.AMO.1978.10.2

Atrast funkcijas $y=x\cdot\cos x$ atvasinājumu,

**(A)** izmantojot atvasināšanas pamatformulas un teorēmu par reizinājuma atvasinājumu,

**(B)** izmantojot tikai atvasinājuma definīciju.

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

**(A)** $(x\cos x)'=x'\cos x+x(\cos x)'=\cos x-x\sin x$.

**(B)**

$$(x\cos x)'=\lim_{\Delta x\to 0}\frac{(x+\Delta x)\cos(x+\Delta x)-x\cos x}{\Delta x}=$$

$$(x\cos x)'=\lim_{\Delta x\to 0}\frac{(x+\Delta x)(\cos x\cos\Delta x-\sin x\sin\Delta x)-x\cos x}{\Delta x}=$$

$$x\cos x\lim_{\Delta x\to 0}\frac{\cos\Delta x-1}{\Delta x}-x\sin x\lim_{\Delta x\to 0}\frac{\sin\Delta x}{\Delta x}+\cos x\lim_{\Delta x\to 0}\cos\Delta x-\sin x\lim_{\Delta x\to 0}\sin\Delta x=$$

$$\lim_{\Delta x\to 0}\frac{\sin\frac{\Delta x}{2}}{\frac{\Delta x}{2}}\cdot\left(-\sin\frac{\Delta x}{2}\right)-x\sin x+\cos x-0=\cos x-x\sin x.$$

Pārveidojumos izmantota formula $\lim_{t\to 0}\frac{\sin t}{t}=1$.


# <lo-sample/> LV.AMO.1978.10.3

Pierādīt, ka visiem reāliem skaitļiem $x$ un $y$ ir spēkā nevienādība

$$\sqrt{(x-1)^2+y^2}+\sqrt{(x+1)^2+y^2}+\sqrt{x^2+(y-1)^2}+\sqrt{x^2+(y+1)^2}\geq 4.$$

Ar kādām $x$ un $y$ vērtībām pastāv vienādība?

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

Aplūkosim koordinātu sistēmā četrus punktus $A(1,0)$, $B(0,1)$, $C(-1,0)$, $D(0,-1)$. Dotā izteiksme ir attālumu summa no punkta $M(x,y)$ līdz šiem četriem punktiem. Tātad $(MA+MC)+(MB+MD)\geq AC+BD=4$, un vienādība pastāv tad un tikai tad, kad punkts $M$ pieder nogriežņiem $AC$ un $BD$. Šo nogriežņu krustpunkts ir punkts $O(0,0)$; tātad vienādība izpildās tikai skaitļiem $x=0$, $y=0$.


# <lo-sample/> LV.AMO.1978.10.4

Ar $a_n$ apzīmējam skaitlim $\sqrt{2n}$ tuvāko veselo skaitli ($n$ - vesels pozitīvs skaitlis). Piemēram, $a_1=1$, $a_2=2$, $a_4=3$. Atrast

**(A)** virknes $(a_n)$ pirmos desmit locekļus,

**(B)** noskaidrot cik reizes virknē $(a_n)$ atkārtojas skaitlis $1978$.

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

Aprēķini parāda, ka $a_1=1$, $a_2=a_3=2$, $a_4=a_5=a_6=3$, $a_7=a_8=a_9=a_{10}=4$.

Pierādīsim, ka katrs naturāls skaitlis $m$ virknē $(a_n)$ atkārtojas tieši $m$ reizes. Lai to pierādītu, mums ir jāparāda, ka nevienādībai

$$m-\frac{1}{2}<\sqrt{2n}<m+\frac{1}{2}$$

ir tieši $m$ atrisinājumu naturālos skaitļos $n$ ($m$ - fiksēts parametrs). Šī nevienādība ir ekvivalenta ar sekojošu nevienādību:

$$m(m-1)+\frac{1}{4}<2n<m(m+1)+\frac{1}{4}.$$

Tātad ir jānosaka, cik pāra skaitļu atrodas starp pāra skaitli $m(m-1)$ (neieskaitot) un pāra skaitli $m(m+1)$ (ieskaitot). Tādu skaitļu pavisam ir $\frac{m(m+1)-m(m-1)}{2}=m$.

Tātad skaitlis $1978$ dotajā virknē sastopams $1978$ reizes.


# <lo-sample/> LV.AMO.1978.10.5

Trijstūra piramīdas $ABCD$ katrai virsotnei atrodam $3$ punktus, kas tai simetriski attiecībā pret pārējām piramīdas virsotnēm. Aplūkojam izliektu daudzskaldni ar virsotnēm iegūtajos $12$ punktos. Piramīdas tilpums ir $V$. Aprēķināt minētā daudzskaldņa tilpumu.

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

Ar $X_Y$ apzīmēsim punktu, kas simetrisks punktam $X$ attiecībā pret $Y$.

Iegūtais daudzskaldnis sastāv no šādiem daudzskaldņiem:

**(A)** četrām piramīdām, kas ir vienādas ar sākotnējo (pa vienai pie katras no sākotnējās piramīdas virsotnēm); viena no tām ir $AB_AC_AD_A$,

**(B)** četrām nošķeltām piramīdām (pa vienai pie katras no sākotnējās piramīdas skaldnēm); $BCDA_BA_CA_D$,

**(C)** sešiem daudzskaldņiem (pa vienam pie katras piramīdas šķautnes); $ABC_AD_AD_BC_B$.

Aprēķinot visu šo daudzskaldņu kopīgo tilpumu, iegūstam, ka tas vienāds ar $63V$.

Daudzskaldņa $ABC_AD_BC_B$ tilpumu aprēķina, papildinot to ar piramīdu $AB_AC_AD_A$ līdz prizmai.


# <lo-sample/> LV.AMO.1978.11.1

Atrisināt nevienādību $\sin 2x>\cos^4\frac{x}{2}-\sin^4\frac{x}{2}$.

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

Tā kā $\cos^4\frac{x}{2}-\sin^4\frac{x}{2}=\left(\cos^2\frac{x}{2}+\sin^2\frac{x}{2}\right)\left(\cos^2\frac{x}{2}-\sin^2\frac{x}{2}\right)=\cos x$, tad dotā nevienādība ir ekvivalenta ar nevienādību

$$\sin 2x>\cos x\ \Leftrightarrow\ 2\sin x\cos x-\cos x>0\ \Leftrightarrow\ \cos x\left(\sin x-\frac{1}{2}\right)>0.$$

Ja $\cos x>0$ un $\sin x>\frac{1}{2}$, tad $x\in\left(\frac{\pi}{6}+2\pi n,\frac{\pi}{2}+2\pi n\right)$, $n\in\mathbb{Z}$.

Ja $\cos x<0$ un $\sin x<\frac{1}{2}$, tad $x\in\left(\frac{5\pi}{6}+2\pi n,\frac{3\pi}{2}+2\pi n\right)$, $n\in\mathbb{Z}$.


# <lo-sample/> LV.AMO.1978.11.2

Dotas $k$ aritmētiskas progresijas, $k\geq 2$. Katram $m$ ($m=1,2,\ldots,k$) un katram veselam pozitīvam $n$ $m$-tās progresijas pirmo $n$ locekļu summa ir $m\cdot n^2$.

**(A)** Atrast $m$-tās progresijas diferenci ($m=1,2,\ldots,k$).

**(B)** Noskaidrot, vai visu $k$ progresiju diferenču summa var būt vesela skaitļa kvadrāts.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim ar $S_n^l$ $l$-tās progresijas pirmo $n$ locekļu summu, ar $a_n^l$ - $l$-tās progresijas $n$-to locekli, ar $d^l$ - $l$-tās progresijas diferenci. Tad

$$a_n^l=S_n^l-S_{n-1}^l=l\cdot n^2-l\cdot(n-1)^2=l\cdot(2n-1),$$

$$d^l=l\cdot(2n-1)-l\cdot(2(n-1)-1)=2l.$$

Visu $k$ diferenču summa ir $2\cdot 1+2\cdot 2+\ldots+2\cdot k=k(k+1)$. Šis skaitlis nav vesela skaitļa kvadrāts, jo $k^2<k(k+1)<(k+1)^2$, bet starp diviem sekojošiem naturālu skaitļu kvadrātiem nevar atrasties naturāla skaitļa kvadrāts.


# <lo-sample/> LV.AMO.1978.11.3

Atrisināt pozitīvos skaitļos vienādojumu

$$\left(\log_7 16807-1\right)^{x^5+y^5+z^5+u^5+1}=\left(\frac{\lg 225}{\lg 3+\lg 225\cdot\log_{225}5}\right)^{10xyzu}.$$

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

Tā kā $16807=7^5$, tad $\log_7 16807-1=4$;

$$\frac{\lg 225}{\lg 3+\lg 225\cdot\log_{225}5}=\frac{\lg 225}{\lg 3+\lg 5}=\frac{\lg 225}{\lg 15}=\log_{15}225=2.$$

Tāpēc doto vienādojumu var pārrakstīt formā

$$4^{x^5+y^5+z^5+u^5+1}=2^{10xyzu}\ \Leftrightarrow\ 4^{x^5+y^5+z^5+u^5+1}=4^{5xyzu}\ \Leftrightarrow$$

$$x^5+y^5+z^5+u^5+1=5xyzu\ \Leftrightarrow$$

$$\frac{x^5+y^5+z^5+u^5+1}{5}=\sqrt[5]{x^5\cdot y^5\cdot z^5\cdot u^5\cdot 1}.$$

Atceroties, ka $n$ pozitīvu skaitļu vidējais aritmētiskais vienmēr ir lielāks vai vienāds ar šo pašu $n$ skaitļu vidējo ģeometrisko, un vienādība pastāv tad un tikai tad, kad visi skaitļi savā starpā vienādi, no pēdējās vienādības iegūstam, ka

$$x^5=y^5=z^5=u^5=1\quad \text{un}\quad x=y=z=u=1.$$


# <lo-sample/> LV.AMO.1978.11.4

Sadalīt plaknes punktus divās kopās tā, lai katrs šīs plaknes nogrieznis saturētu punktus gan no vienas kopas, gan no otras.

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

Izvēlēsimies plaknē vienu fiksētu punktu $O$. Visus plaknes punktus sadalīsim divās kopās $X$ un $Y$. Kopā $X$ iekļausim visus punktus, kuru attālums līdz punktam $O$ ir racionāls skaitlis. Kopā $Y$ iekļausim visus punktus, kuru attālums līdz punktam $O$ ir iracionāls skaitlis. Skaidrs, ka katrs plaknes punkts pieder tieši vienai no šīm kopām.

Pārbaudiet, ka šīs kopas apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.AMO.1978.11.5

Planētu sauc par apgaismotu, ja katrs tās virsmas punkts ir apgaismots. Noteikt

**(A)** kāds ir mazākais punktveida sauļu skaits, kas var apgaismot vienu lodveida planētu,

**(B)** kāds ir mazākais punktveida sauļu skaits, kas var apgaismot $n$ lodveida planētas?

Gan saules, gan planētas var novietot visizdevīgākajā stāvoklī, lai sauļu skaitu varētu minimizēt.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Izvēlēsimies trijstūra piramīdu, kuras iekšienē atrodas lodveida planēta. Novietojot katrā piramīdas virsotnē pa punktveida saulei, visa planēta būs pilnīgi apgaismota. Pierādīsim, ka ar trim saulēm nepietiek. Pieņemsim, ka saules atrodas punktos $A$, $B$, $C$, un apskatīsim lodveida planētu $S$. Novilksim planētai $S$ pieskarplakni, kas paralēla plaknei $ABC$; no abām šādām plaknēm izvēlēsimies to, kas atrodas tālāk no plaknes $ABC$. Tad neviena no trim saulēm neapgaismo pieskaršanās punktu. Tātad minimālais punktveida sauļu skaits, kas var apgaismot vienu lodveida planētu, ir $4$.

**(B)** Var pierādīt, ka pie jebkura naturāla $n$ var tā novietot $n$ lodveida planētas un $4$ punktveida saules, ka visas $n$ planētas ir pilnīgi apgaismotas.
