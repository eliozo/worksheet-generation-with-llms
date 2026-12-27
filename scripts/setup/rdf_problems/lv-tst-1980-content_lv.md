# <lo-sample/> LV.TST.1980.8_9.1

Atrisināt pozitīvos skaitļos vienādojumu sistēmu

$$
\begin{cases}
x + y^2 + z^3 = 3,\\
x^3 + y + z^2 = 3,\\
x^2 + y^3 + z = 3.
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

Acīmredzot sistēmai ir atrisinājums pozitīvos skaitļos $(1,1,1)$. Pierādīsim, ka cita atrisinājuma pozitīvos skaitļos nav.

Pieņemsim no pretējā, ka tai ir atrisinājums $\left(x, y, z\right)$ pozitīvos skaitļos, kas ir atšķirīgs no $\left(1, 1, 1\right)$. Skaidrs, ka kāds no šiem skaitļiem ir lielāks par $1$ un kāds — mazāks par $1$. Tā kā sistēma ir simetriska attiecībā pret mainīgo $x$, $y$, $z$ ciklisku samainīšanu, tad varam pieņemt, ka

$x>1$.

Apskatīsim vairākus gadījumus (atceroties, ka vai nu $0<y<1$, vai $0<z<1$).

$1.$ $y\geq 1,\quad 0<z<1$.

Tā kā $x^2>x,\quad y^3\geq y^2,\quad z>z^3$, tad $1.$ un $3.$ vienādojumi ir pretrunīgi.

Līdzīgas pretrunas iegūst arī pārējos gadījumos.


# <lo-sample/> LV.TST.1980.8_9.2

Dots, ka $a$, $b$ un $c$ – reāli skaitļi, un visiem $x$ no intervāla $[0; 1]$ pastāv sakarība $\left|ax^2 + bx + c\right| \leq 1$. Atrast izteiksmes $\left|a\right| + \left|b\right| + \left|c\right|$ lielāko iespējamo vērtību.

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

Funkcijas $ax^2+bx+c$ vērtības punktos $0$, $\frac{1}{2}$, $1$ apzīmēsim atbilstoši ar $f_1$, $f_2$, $f_3$. Tad

$$
\begin{cases}
f_1=c,\\
f_2=\frac{1}{4}a+\frac{1}{2}b+c,\\
f_3=a+b+c.
\end{cases}
$$

Atrisinot sistēmu, iegūstam

$$
\begin{cases}
a=2f_1-4f_2+2f_3,\\
b=-3f_1+4f_2-f_3,\\
c=f_1.
\end{cases}
$$

Tā kā $|f_k|\leq 1$, tad $|a|\leq 8$, $|b|\leq 8$, $|c|\leq 1$, un izteiksmes $|a|+|b|+|c|$ vērtība nepārsniedz $17$. Vērtība $17$ realizējas trinomam $8x^2-8x+1$.


# <lo-sample/> LV.TST.1980.8_9.3

Kādā darbnīcā strādā $8$ strādnieki. Katru dienu darbā ierodas tikai $5$ no viņiem (kuri – tas iepriekš nav zināms). Darbnīcā ir $5$ dažādi darbgaldi. Lai vienu strādnieku apmācītu strādāt pie viena darbgalda, jāpatērē $1000$ rubļu.

Kādas ir mazākās apmācības izmaksas, ar kurām var garantēt, ka katru dienu, neatkarīgi no tā, kuri $5$ strādnieki ierodas darbā, visus darbgaldus varēs nodarbināt? (Viens strādnieks vienlaikus var strādāt tikai pie viena darbgalda.)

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

Pierādīsim, ka vismazākās izmaksas, ar kurām tas panākams, ir $20000$ rubļi.

**(A)** Parādīsim, ka ar $20000$ rubļiem pietiek.

![](LV.TST.1980.8_9.3A.png){ width=250px }

Ja strādnieki apmācīti tā, kā norādīts tabulā, tad kopējās izmaksas ir $20000$ rubļu.

**(B)** Pierādīsim, ka ar mazāk kā $20000$ rubļiem uzdevuma prasības nav izpildāmas. Tiešām, pieņemsim, ka pietiek ar $19$ apmācību procesiem. Tad atradīsies darbagalds, uz kura apmācījušies ne vairāk par $3$ strādniekiem. Ja šie trīs strādnieki neierodas darbā, tad uz attiecīgā darbagalda neviens nevarēs strādāt.


# <lo-sample/> LV.TST.1980.8_9.4

Ap trijstūri $\triangle ABC$ apvilkta riņķa līnija $\omega$. No tās punkta $M$ vilkti perpendikuli pret taisnēm $AB$ un $AC$, to pamatus apzīmēsim ar $K$ un $N$.

Kādam punkta $M$ stāvoklim uz $\omega$ nogriežņa $KN$ garums ir maksimālais iespējamais?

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

![](LV.TST.1980.8_9.4A.png){ width=150px }

30.3. zīm

Tā kā $\angle AKM = \angle ANM = 90^{\circ}$, tad ap četrstūri $AKMN$ var apvilkt riņķa līniju ar diametru $AM$. Apzīmēsim tās diametru ar $R$. Apzīmēsim fiksēto leņķi $\angle KAN$ ar $\alpha$. Tad $KN = 2 \cdot R \cdot \sin \alpha = AM \cdot \sin \alpha$, tātad $KN$ būs vislielākais tad, kad vislielākais būs $AM$, t.i., kad $A$ un $M$ būs sākotnējās riņķa līnijas diametrāli pretējie punkti.


# <lo-sample/> LV.TST.1980.8_9.5

Kvadrāta iekšpusē atrodas $100$ punkti tā, ka nekādi $3$ no tiem nepieder pie vienas taisnes (un nekādi $2$ neatrodas uz vienas taisnes ar kādu kvadrāta virsotni). Sākam savienot atzīmētos punktus savā starpā un ar kvadrāta virsotnēm, novelkot taisņu nogriežņus tā, ka nekādi divi novilktie nogriežņi nekrustojas savā starpā. Savienošanu turpinām tik ilgi, kamēr vien tā iespējama.

Cik nogriežņu izdosies novilkt? Vai novilkto nogriežņu skaits var būt atkarīgs no savienošanas kārtības?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Brīdī, kad būs novilkti visi iespējamie nogriežņi, kvadrāts būs sadalīts trijstūros, kuru virsotnes atradīsies kvadrāta virsotnēs vai dotajos punktos. Pieņemsim, ka ir novilkti $x$ nogriežņi. Katrs no tiem ir divu trijstūru mala. Pieskaitot arī dotā kvadrāta malas, iegūstam, ka kopā trijstūriem ir $2x+4$ malas. To iekšējo leņķu summa ir $\frac{2x+4}{3}\cdot 180^{\circ}$. No otras puses, visu trijstūru iekšējie leņķi kopā veido $100$ pilnus leņķus ar virsotnēm dotajos punktos un $4$ kvadrāta leņķus, tātad $360^{\circ}\cdot 100+360^{\circ}$. No vienādības $(2x+4)\cdot 60^{\circ}=360^{\circ}\cdot 100+360^{\circ}$ iegūstam, ka $x=301$.


# <lo-sample/> LV.TST.1980.10.1

Cik dažādu skaitļu ir galīgā virknē

$$
\left[\frac{0^2}{1980}\right],\left[\frac{1^2}{1980}\right],\left[\frac{2^2}{1980}\right],\left[\frac{3^2}{1980}\right],\ldots,\left[\frac{1979^2}{1980}\right],\left[\frac{1980^2}{1980}\right]?
$$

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

Starpība starp diviem blakus esošu skaitļu kvadrātiem ir $(n+1)^2-n^2=2n+1$. Tāpēc virknē $0^2, 1^2, \ldots, 990^2$ starpība starp blakus esošajiem locekļiem ir mazāka par $1980$. Tas nozīmē, ka virknē $\left[\frac{0^2}{1980}\right]$, $\left[\frac{1^2}{1980}\right]$, $\ldots$, $\left[\frac{990^2}{1980}\right]$ blakusstāvošie skaitļi ir vai nu vienādi, vai atšķiras par $1$. Tā kā pirmais loceklis virknē ir $0$, bet pēdējais $495$, tad šajā virknes daļā ir $496$ dažādi skaitļi.

Sākot ar $991^2$, blakus esošu kvadrātu starpība ir lielāka par $1980$, tāpēc visi skaitļi $\left[\frac{991^2}{1980}\right],\ldots,\left[\frac{1980^2}{1980}\right]$ ir savā starpā dažādi un lielāki par $495$. To ir $990$. Tātad pavisam ir $496+990=1486$ dažādi skaitļi.


# <lo-sample/> LV.TST.1980.10.2

Ja $a_1, a_2, a_3, \ldots, a_n, \ldots$ ir skaitļu virkne, tad apzīmēsim $s_n=a_1+a_2+\cdots+a_n$ un $t_n=a_1+a_8+a_{27}+a_{64}+\cdots+a_{n^3}$. Vai eksistē tāda virkne $(a_i)$, ka $\lim\limits_{n\to\infty}s_n=0$, bet $\lim\limits_{n\to\infty}t_n=\infty$?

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

Jā, eksistē. Konstruēsim virkni šādi:

**(A)** $a_{k^3}=\frac{1}{k}$,

**(B)** $a_{k^3+1}=a_{k^3+2}=a_{k^3+3}=\cdots=a_{(k+1)^3-1}=-\frac{1}{k}\cdot\frac{1}{(k+1)^3-k^3}$.

Virknes $s_k$ robeža ir $0$, jo otrās grupas locekļi kompensē pirmās grupas locekļus. Virkne $t_k$ ir neierobežota, jo zināms, ka naturālo skaitļu apgriezto lielumu summa ir neierobežota.


# <lo-sample/> LV.TST.1980.10.3

Vai eksistē tāds izliekts daudzskaldnis, kura katrai skaldnei ir vismaz $6$ šķautnes?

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

Nē, neeksistē.

Pieņemsim no pretējā, ka tāds daudzskaldnis eksistē. Aprēķināsim tā visu skaldņu visu leņķu vidējo aritmētisko $L$.

**(A)** Aplūkosim vienu skaldni. Tā ir $n$-stūris, kuram $n\geq 6$. Tātad tās leņķu vidējais aritmētiskais
$\frac{180^{\circ}(n-2)}{n}=180^{\circ}-\frac{360^{\circ}}{n}\geq 120^{\circ}$. Tātad arī lielums $L$ ir ne mazāks par $120^{\circ}$.

**(B)** Katrā virsotnē saiet vismaz $3$ leņķi, kuru summa ir mazāka par $360^{\circ}$ (jo daudzskaldnis ir izliekts). Tātad katrā virsotnē leņķu vidējais aritmētiskais ir mazāks par $120^{\circ}$; tātad arī $L$ ir mazāks par $120^{\circ}$.

Iegūtā pretruna pierāda mūsu apgalvojumu.


# <lo-sample/> LV.TST.1980.10.4

Joslā starp divām paralēlām taisnēm $t_1$ un $t_2$ doti četri punkti $A$, $B$, $C$ un $D$. Izmantojot cirkuli un lineālu, konstruēt slēgtu lauztu līniju ar četriem posmiem, kuras virsotnes pa divām atrodas uz taisnēm $t_1$ un $t_2$, bet katrs posms iet caur citu no punktiem $A$, $B$, $C$ un $D$.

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

Jāiedomājas, ka mēs konstruējam tetraedra $MNLK$ zīmējumu plaknē, kura divas malas $NL$ un $MK$ atrodas uz dotajām taisnēm, bet pārējās (tās veido četru posmu prasīto līniju) iet caur dotajiem punktiem.


# <lo-sample/> LV.TST.1980.10.5

Uz lapas, kuras laukums ir $1$, uzkrituši $5$ dažādu krāsu traipi. Neviena traipa laukums nav mazāks par $\frac{1}{2}$. Pierādīt, ka starp šiem traipiem var atrast divus tādus, kuru kopējās daļas laukums ir vismaz $\frac{1}{5}$. Vai var garantēt, ka noteikti izdosies atrast divus traipus, kuru kopējās daļas laukums ir lielāks nekā $\frac{1}{5}$?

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

Aizstāsim katru traipu ar mazāku traipu, kura laukums ir tieši $\frac{1}{2}$. Acīmredzot, uzdevuma apgalvojumu pietiek pierādīt jaunajai traipu sistēmai. Apzīmēsim tās daļas laukumu, ko pārklāj tieši $n$ traipi, ar $x_n$. Tātad

$x_0+x_1+x_2+x_3+x_4+x_5=1$ (lapas kopējais laukums),

$x_1+2x_2+3x_3+4x_4+5x_5=\frac{5}{2}$ (traipu kopējais laukums).

Aplūkosim visus iespējamos divu traipu šķēlumus (tādu pavisam ir $10$). To laukumu summa ir

$$
x_2+3x_3+6x_4+10x_5\ge -3x_0-x_1+x_2+3x_3+5x_4+7x_5=
$$

$$
2(x_1+2x_2+3x_3+4x_4+5x_5)-3(x_0+x_1+x_2+x_3+x_4+x_5)=2\cdot\frac{5}{2}-3\cdot1=2.
$$

Ja $10$ šķēlumu laukumu summa ir $2$, tad vismaz vienam no šiem šķēlumiem laukums ir vismaz $\frac{1}{5}$.

Piemēru, kad visu šķēlumu laukumi ir $\frac{1}{5}$, iegūst šādi. Lapu sadala $20$ vienādās daļās. Katrā krāsā iekrāso $10$ daļas tā, lai nekādas divas krāsas neatrastos vairāk kā $4$ daļās. Tātad nevar garantēt, ka noteikti izdosies atrast divus traipus, kuru kopējās daļas laukums ir lielāks nekā $\frac{1}{5}$.


# <lo-sample/> LV.TST.1980.11.1

Dots, ka $m$ un $n$ naturāli skaitļi, $m>n$, $x$ – pozitīvs skaitlis, kas nav vienāds ar $1$. Pierādīt, ka $\frac{x^m-1}{m}>\frac{x^n-1}{n}$.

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

Pieņemsim, ka $x>1$. Izdalot dotās nevienādības abas puses ar $x-1$, iegūstam ekvivalentu nevienādību

$$
\frac{1+x+x^2+\cdots+x^{m-1}}{m}>\frac{1+x+x^2+\cdots+x^{n-1}}{n}.
$$

Nevienādības kreisajā pusē ir augošās ģeometriskas progresijas $1,x,x^2,\ldots,x^k$ pirmo $m$ locekļu summa, bet otrajā šīs progresijas pirmo $n$ locekļu summa. Ja virkne aug, tad palielinās arī tās pirmo locekļu vidējais aritmētiskais.

Gadījumu, kad $0<x<1$, apskata analoģiski.


# <lo-sample/> LV.TST.1980.11.2

Katra no izliekta četrstūra malām sadalīta trīs vienādās daļās. Pretējo malu atbilstošie dalījuma punkti savienoti ar nogriežņiem tā, ka četrstūris sadalās deviņos mazos četrstūros. Pierādīt, ka vidējā četrstūra laukums ir $\frac{1}{9}$ no sākotnējā četrstūra laukuma.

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

Uzdevuma atrisinājums seko no divām lemmām.

*Lemma.* Katrs no novilktajiem nogriežņiem tā krustpunktos ar citiem dalās $3$ vienādās daļās.

Pierādījums izmanto smaguma centra jēdzienu.

*Lemma.* Ja $BE=EF=FG$ un $AG=GH=HD$, tad četrstūra $GEFH$ laukums ir viena trešdaļa no četrstūra $ABCD$ laukuma.

![](LV.TST.1980.11.2A.png){ width=200px }

30.4. zīm.

Pierādījums seko no tā, ka trijstūru $AEG$, $GFH$, $HCD$ (arī $BAE$, $EGF$, $FHC$) laukumi veido aritmētisku progresiju.


# <lo-sample/> LV.TST.1980.11.3

Volejbola turnīrā piedalījās $10$ komandas. Tās spēlē divos apļos; katrā aplī katra komanda ar katru spēlē vienu reizi. Neizšķirtu nav.

Pierādīt, ka pēc turnīra nobeiguma var atrast vai nu trīs tādas komandas, kuru visas savstarpējās spēles abos apļos beigušās vienādi (otrajā aplī uzvarējušas tās pašas komandas, kuras pirmajā), vai arī trīs tādas komandas, kuru visas savstarpējās spēles otrajā aplī beigušās pretēji nekā pirmajā aplī (otrajā aplī uzvarējušas tās komandas, kurām pirmajā zaudējušas).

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

Atzīmēsim bez pierādījuma sekojošu vispārzināmu lemmu.

*Lemma.* Ja $6$ punkti katrs ar katru savienoti ar nogriežņiem, kuri nokrāsoti vienā no divām dotajām krāsām, tad atradīsies $3$ punkti, kas savā starpā savienoti ar vienas krāsas nogriežņiem.

Izvēlēsimies patvaļīgas $6$ komandas (uzskatīsim tās par punktiem plaknē). Savienosim tās ar zilu nogriezni, ja tās savā starpā abās kārtās nospēlēja vienādi, un ar sarkanu nogriezni pretējā gadījumā. No lemmas seko, ka starp šīm komandām var izvēlēties $3$, kas savā starpā savienotas ar vienas krāsas nogriežņiem. Acīmredzot, šīm komandām izpildās uzdevuma prasības.


# <lo-sample/> LV.TST.1980.11.4

Rūtiņu lapā uzzīmēts daudzstūris, kura malas iet pa rūtiņu līnijām. Katra daudzstūra malējā rūtiņā ierakstīts skaitlis. Jānis grib ierakstīt arī katrā daudzstūra iekšējā rūtiņā pa skaitlim tā, lai katrā iekšējā rūtiņā ierakstītais skaitlis būtu četrās blakus rūtiņās ierakstīto skaitļu vidējais aritmētiskais. Pierādīt, ka Jānis to var izdarīt.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzdevuma atrisinājums seko no lineāro vienādojumu teorijas.


# <lo-sample/> LV.TST.1980.11.5

Atrisināt vienādojumu sistēmu

$$
x^4-17=y^4-7=z^4+13=t^4+11=xyzt.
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

Saskaitot visus vienādojumus, iegūstam $x^4+y^4+z^4+t^4=4\cdot x\cdot y\cdot z\cdot t$. Tātad $\frac{|x|^4+|y|^4+|z|^4+|t|^4}{4}=|x|\cdot|y|\cdot|z|\cdot|t|$. No nevienādības par skaitļu vidējo aritmētisko un vidējo ģeometrisko seko, ka šī vienādība var izpildīties tikai, ja visi skaitļi $|x|$, $|y|$, $|z|$, $|t|$ ir vienādi, bet tad $x^4-17\ne y^4-7$. Tātad sistēmai nav atrisinājumu.
