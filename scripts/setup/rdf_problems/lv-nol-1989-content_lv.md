# <lo-sample/> LV.NOL.1989.4.1

Kopā saliktas divas skalas. Iezīmes, kas uz pirmās skalas atbilst skaitļiem $10$ un $20$, atrodas pretī iezīmēm, kas uz otras skalas atbilst skaitļiem $15$ un $40$. Kādam skaitlim atbilst tā otrās skalas iezīme, kas atrodas pretī pirmās skalas iezīmei, kura attēlo skaitli $1000$? (Skat. 39.1. zīm.)

![](LV.NOL.1989.4.1.png){ width=250px }

39.1. zīm.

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

Ir jāaprēķina $100$-ais loceklis aritmētiskā progresijā, kuras pirmais loceklis ir $15$ un otrais $40$. Tātad diference ir $25$. Tas nozīmē, ka $100$-ais loceklis būs vienāds ar $15+(100-1)\cdot 25=2490$.


# <lo-sample/> LV.NOL.1989.4.2

Vai taisne var krustot

**(A)** visas piecstūra malas,

**(B)** visas sešstūra malas?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, nevar. Pieņemsim pretējo, ka tas ir iespējams. Dotā piecstūra virsotnes apzīmēsim ar $ABCDE$. Taisne sadala plakni divās pusplaknēs (sauksim tās par pirmo un otro). Ja taisne krusto visas piecstūra malas un punkts $A$ atrodas pirmajā pusplaknē, tad punktam $B$ jāatrodas otrajā pusplaknē, punktam $C$ -- pirmajā pusplaknē, punktam $D$ -- otrajā pusplaknē, punktam $E$ -- pirmajā pusplaknē. Bet tad taisne nekrusto malu $AE$. Pretruna.

**(B)** Jā, var. Skat. 39.5. zīm.

![](LV.NOL.1989.4.2A.png){ width=200px }

39.5. zīm.


# <lo-sample/> LV.NOL.1989.4.3

Skaitlis $A$ ir divciparu skaitlis, un tam ir tieši $6$ dalītāji. Cik dalītāju ir četrciparu skaitlim, kuru iegūst, divas reizes pēc kārtas uzrakstot skaitli $A$?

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

Iegūtais skaitlis ir vienāds ar $\overline{AA}=A\cdot 101$. Ievērosim, ka skaitlis $101$ ir pirmskaitlis. Tātad skaitļa $\overline{AA}$ dalītāji ir visi skaitļa $A$ dalītāji un šie dalītāji, pareizināti ar $101$. Tātad kopējais dalītāju skaits ir $12$.


# <lo-sample/> LV.NOL.1989.4.4

Plaknē novilktas $5$ taisnes, starp kurām nav paralēļu; tās krustojas $10$ dažādos punktos. Pierādīt, ka šos $10$ punktus noteikti var nokrāsot baltā un melnā krāsā tā, ka uz katras taisnes atrodas $2$ balti un $2$ melni punkti.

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

Baltus iekrāsosim taisņu $(1,3)$, $(1,5)$, $(2,3)$, $(2,4)$, $(4,5)$ krustpunktus; pārējos krustpunktus iekrāsojam melnus. Tad uz katras taisnes atradīsies $2$ balti un $2$ melni punkti.


# <lo-sample/> LV.NOL.1989.4.5

Vai 39.2. zīm. parādītās tabulas rūtiņās var ierakstīt dažādus skaitļus tā, lai katrā rindā un katrā kolonnā skaitļi pieaugtu tādā virzienā, kādu norāda bultiņas?

![](LV.NOL.1989.4.5.png){ width=100px }

39.2. zīm.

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

Nē, nevar (skat. 39.6. zīm.).

![](LV.NOL.1989.4.5A.png){ width=150px }

39.6. zīm.

Aplūkosim skaitļus $a$, $b$, $c$, $d$. Tad no dotā seko, ka $a<b<c<d<a$, bet tā ir pretruna.


# <lo-sample/> LV.NOL.1989.5.1

Punkts ar koordinātām $(a,b)$ atrodas tajā koordinātu plaknes ceturtdaļā, kuru ierobežo $Ox$ un $Oy$ asu pozitīvie virzieni. Kurā plaknes ceturtdaļā atrodas punkts ar koordinātēm $(-b,a)$?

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

Punkts atrodas otrajā kvadrantā.


# <lo-sample/> LV.NOL.1989.5.2

Dots, ka
$$|x|=|y+z|,\ |y|=|x+z|,\ |z|=|x+y|.$$
Pierādīt, ka $x+y+z=0$.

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

Ja kaut vienā no vienādībām (piemēram $\lvert x\rvert=\lvert y+z\rvert$) skaitļu zīmes ir pretējas, tad uzreiz iegūstam prasīto vienādību: $-x=y+z \Rightarrow x+y+z=0$.

Ja visās vienādībās skaitļu zīmes ir vienādas, tad $x=y+z$, $y=x+z$, $z=x+y$; saskaitot šīs vienādības, iegūstam prasīto.


# <lo-sample/> LV.NOL.1989.5.3

Pa apli izrakstīti $10$ skaitļi: trīs "$-1$" un septiņi "$1$". Ar vienu gājienu starp katriem diviem blakus uzrakstītiem skaitļiem ieraksta to reizinājumu. Vai, daudzkārt atkārtojot šādus gājienus, var gadīties, ka visu uzrakstīto skaitļu reizinājums būs "$+1$"?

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

Katru reizi no jauna uzrakstīto skaitļu reizinājums ir iepriekš uzrakstīto skaitļu reizinājuma kvadrāts; tātad vienāds ar $1$. Tas nozīmē, ka visu skaitļu reizinājums nemainās un visu laiku ir negatīvs.


# <lo-sample/> LV.NOL.1989.5.4

Pierādīt, ka $10a+b$ dalās ar $7$ tad un tikai tad, ja $a-2b$ dalās ar $7$ ($a$ un $b$ -- naturāli skaitļi).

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

Ja $10a+b$ dalās ar $7$, tad arī $(10a+b)-7(a+b)=3(a-2b)$ dalās ar $7$; līdz ar to $a-2b$ dalās ar $7$.

Ja $a-2b$ dalās ar $7$, tad  
$3(a-2b)+7(a+b)=10a+b$ dalās ar $7$.


# <lo-sample/> LV.NOL.1989.5.5

Starp katrām divām no dotām septiņām pilsētām nodibināta ekspresautobusa līnija, pa kuru var braukt abos virzienos, neiegriežoties citās pilsētās. Katru līniju apkalpo tikai vienas krāsas autobusi. Zināms, ka ar katras krāsas autobusiem var aizbraukt no katras pilsētas uz katru (varbūt pārsēžoties). Kāds ir lielākais iespējamais krāsu skaits.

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

Pavisam ir $21$ līnija. Lai ar vienas krāsas autobusiem varētu aizbraukt no katras pilsētas uz katru, vajag vismaz $6$ līnijas. Tāpēc vairāk par $3$ krāsām nevar būt. Ar $3$ krāsām uzdevuma nosacījumi ir realizējami:

$A \leftrightarrow B \leftrightarrow C \leftrightarrow D \leftrightarrow E \leftrightarrow F \leftrightarrow G \leftrightarrow A$ $1$. krāsa,

$A \leftrightarrow C \leftrightarrow E \leftrightarrow G \leftrightarrow B \leftrightarrow D \leftrightarrow F \leftrightarrow A$ $2$. krāsa,

$A \leftrightarrow D \leftrightarrow G \leftrightarrow C \leftrightarrow F \leftrightarrow B \leftrightarrow E \leftrightarrow A$ $3$. krāsa.


# <lo-sample/> LV.NOL.1989.6.1

Atrisināt vienādojumu
$$4(3(2x+1)+1)+1=x.$$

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

Atverot iekavas un savelkot līdzīgos locekļus, iegūstam vienādojumu

$$23x+17=0.$$

Atbilde: $x=-\frac{17}{23}$.


# <lo-sample/> LV.NOL.1989.6.2

Pierādīt, ka formula $\frac{1}{2}(x+y+|x-y|)$ izsaka lielāko no skaitļiem $x$ un $y$. Uzrakstīt formulu, kura izsaka mazāko no skaitļiem $x$ un $y$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $x\ge y$, tad $\frac{1}{2}\left(x+y+|x-y|\right)=\frac{1}{2}(x+y+x-y)=x=\max(x,y)$.

Ja $x<y$, tad $\frac{1}{2}\left(x+y+|x-y|\right)=\frac{1}{2}(x+y-x+y)=y=\max(x,y)$.

Formula, kas izsaka mazāko no skaitļiem ir šāda: $\frac{1}{2}\left(x+y-|x-y|\right)$. Pierādījums ir analoģisks iepriekšējam.


# <lo-sample/> LV.NOL.1989.6.3

Taisnā leņķī ievilkta bisektrise. Pēc tam bisektrises ievilktas katrā no radušies leņķiem, pēc tam -- katrā no četriem radušies leņķiem, utt. Vai starp šādi konstruētiem stariem ir tādi, kas veido $30^{\circ}$ lielu leņķi?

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

Tāds leņķis izveidoties nevar.

Starp novilktajiem stariem jebkurš leņķis ir vienāds ar $\frac{90^{\circ}}{2^n}\cdot k$, $k,n\in N$.

No vienādības $\frac{90^{\circ}}{2^n}\cdot k=30^{\circ}$ seko vienādība $3k=2^n$, bet šī vienādība nav iespējama, jo $2^n$ nedalās ar $3$.


# <lo-sample/> LV.NOL.1989.6.4

Pirmais skaitlis ir $11$, bet katrs nākošais -- iepriekšējā skaitļa ciparu kvadrātu summa : otrais skaitlis ir $1^2+1^2=2$, trešais ir $2^2=4$, ceturtais ir $4^2=16$, piektais ir $1^2+6^2=37$, utt. Kāds ir $1989$ skaitlis.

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

Veidojas šāda skaitļu virkne:

$$
11,\,2,\,4,\,16,\,37,\,58,\,89,\,145,\,42,\,20,\,4,\ldots
$$

Tā ir periodiska ar perioda garumu $8$. Tā kā $1989=8\cdot248+5$, tad $1989$-ais skaitlis būs vienāds ar piekto skaitli, tātad ar $37$.


# <lo-sample/> LV.NOL.1989.6.5

Melnajās rūtiņās ierakstīti nepāra cipari $1$, $3$, $5$, $7$, $9$. Baltajās rūtiņās ierakstīti pāra cipari $2$, $4$, $6$, $8$ (skat. 39.3. zīm.); katrs cipars vienu reizi. Pēc tam sareizināti visi tie ciparu pāri, kas ierakstīti blakus rūtiņās (kam ir kopīga mala). Pierādīt, ka visu $12$ reizinājumu summa ir mazāka par $500$.

![](LV.NOL.1989.6.5.png){ width=100px }

39.3. zīm.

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

Neatkarīgi no skaitļu izvietojuma aplūkojamā summa ir mazāka par

$$
(1+3+5+7+9)\cdot(2+4+6+8)=25\cdot20=500.
$$


# <lo-sample/> LV.NOL.1989.7.1

Kādi cipari ir jāieraksta dotajā skaitlī zvaigznīšu vietā, lai iegūtu naturāla skaitļa kvadrātu?

$10000\ast000\ast1$.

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

Ievērojam, ka $(10^5)^2=10\,000\,000\,000<10\,000\,\ast00\,0\ast1$.

Izpildās vienādība $(10^5+1)^2=10\,000\,200\,001$.

Ievērosim, ka skaitļu $(10^5+2)^2$, $(10^5+3)^2$, $(10^5+4)^2$ pēdējie cipari nav $1$. Tālākie skaitļi ir ne mazāki par

$(10^5+5)^2=10^{10}+2\cdot5\cdot10^5+25>10^{10}+10^6=10\,001\,000\,000>10\,000\,\ast00\,0\ast1$.

Tātad pirmās zvaigznītes vietā ir jāieraksta cipars $2$, bet otrās zvaigznītes vietā -- cipars $0$.


# <lo-sample/> LV.NOL.1989.7.2

Daļas skaitītājam un saucējam pieskaitot vieninieku, tās vērtība nemainās. Atrast šīs daļas vērtību.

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

Pieņemsim, ka $\frac{a}{b}=\frac{a+1}{b+1}$. Tad iegūstam

$$
\frac{a}{b}=\frac{a+1}{b+1}\Rightarrow a\cdot(b+1)=b(a+1)\Rightarrow
$$

$$
ab+a=ab+b\Rightarrow a=b\Rightarrow \frac{a}{b}=1.
$$


# <lo-sample/> LV.NOL.1989.7.3

Taisnleņķa trijstūrī $ABC$ punkti $P$ un $Q$ dala hipotenūzu $AB$ trijās vienādās daļās. Pierādīt, ka

$$
CP^2+PQ^2+CQ^2=\frac{2}{3}AB^2.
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

Aplūkosim 39.7. zīmējumu.

![](LV.NOL.1989.7.3A.png){ width=250px }

39.7. zīm.

Novilksim perpendikulus $PY$ un $QX$ pret trijstūra katešu malām. Tad no Talesa teorēmas seko, ka $CY=\frac{2}{3}\cdot CA=\frac{2}{3}\cdot b$, $YP=\frac{1}{3}\cdot CB=\frac{1}{3}\cdot a$, $CX=\frac{2}{3}\cdot CB=\frac{2}{3}\cdot a$, $QX=\frac{1}{3}\cdot AC=\frac{1}{3}\cdot b$.

Tālāk, izmantojot Pitagora teorēmu, iegūstam:

$$
CP^2+PQ^2+CQ^2=\left(\frac{2}{3}\cdot a\right)^2+\left(\frac{1}{3}\cdot b\right)^2+\left(\frac{1}{3}\cdot c\right)^2+\left(\frac{1}{3}\cdot a\right)^2+\left(\frac{2}{3}\cdot b\right)^2=
$$

$$
=\frac{5}{9}\cdot\left(a^2+b^2\right)+\frac{1}{9}\cdot c^2=\frac{2}{3}\cdot c^2.
$$


# <lo-sample/> LV.NOL.1989.7.4

Trijstūriem $AEI$ un $KCG$ ir vien un tā pati ievilktā riņķa līnija (skat. 39.4. zīm.).

![](LV.NOL.1989.7.4.png){ width=200px }

39.4. zīm.

Pierādīt, ka

$$
\begin{aligned}
&AB+CD+EF+GH+IJ+KL=\\
&BC+DE+FG+HI+JK+LA.
\end{aligned}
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

Aplūkosim 39.8. zīmējumu.

![](LV.NOL.1989.7.4A.png){ width=200px }

39.8. zīm

Pieskaršanās punktus apzīmēsim ar $P, Q, R, S, T, V$.

No teorēmas par pieskaru vienādību iegūstam:

$$
\begin{aligned}
AP&=AT \quad \Rightarrow \quad AB+BP=AL+LT,\\
CF&=CV \quad \Rightarrow \quad CD+DQ=CB+BV,\\
ER&=EP \quad \Rightarrow \quad EF+FR=ED+DP,\\
GS&=GQ \quad \Rightarrow \quad GH+HS=GF+FQ,\\
IT&=TR \quad \Rightarrow \quad IJ+JT=IH+HR,\\
KV&=KS \quad \Rightarrow \quad KL+LV=KJ+JS.
\end{aligned}
$$

Saskaitot šīs vienādības iegūstam
$$
(AB+CD+EF+GH+IJ+KL)+(BP+DQ+FR+HS+JT+LV)=
$$
$$
(AL+CB+ED+GF+IH+KJ)+(LT+BV+DP+FQ+HR+JS)
$$

Izmantojot vēlreiz teorēmu par pieskaru vienādību, iegūstam
$$
BV=BP,\ DP=DQ,\ FQ=FR,\ HR=HS,\ JS=JT,\ LT=LV.
$$

Saskaitot šīs vienādības, iegūstam
$$
(BP+DQ+FR+HS+JT+LV)=
$$
$$
(LT+BV+DP+FQ+HR+JS)
$$

Atņemot šo vienādību no iepriekšējās vienādības, iegūstam prasīto vienādību
$$
(AB+CD+EF+GH+IJ+KL)=
$$
$$
(AL+CB+ED+GF+IH+KJ)
$$


# <lo-sample/> LV.NOL.1989.7.5

Doti $37$ veseli skaitļi. Pierādīt, ka no tiem var atrast septiņus skaitļus, kuru summa dalās ar $7$.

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

Ja starp doto skaitļu atlikumiem pēc moduļa $7$ ir sastopami visi atlikumi no $0$ līdz $6$, tad šo skaitļu summa pēc moduļa $7$ ir vienāda ar
$$
0+1+2+3+4+5+6=0\pmod{7};
$$
tātad dalās ar $7$.

Pretējā gadījumā atlikumu skaits nepārsniedz $6$. Tā kā $37=6\cdot 6+1$, tad no Dirihlē principa seko, ka atradīsies vismaz $7$ skaitļi, kas ir kongruenti pēc moduļa $7$. Protams, ka to summa dalīsies ar $7$.


# <lo-sample/> LV.NOL.1989.8.1

Kādas ir tās burta $a$ vērtības, pie kurām vienādojumiem

$$
1989x^2+ax+9891=0 \quad \text{un} \quad 9891x^2+ax+1989=0
$$

ir kopīga sakne?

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

Pieņemsim, ka skaitlis $s$ ir abu vienādojumu kopīgā sakne; tad
$$
1989s^2+as+9891=0
$$
$$
9891s^2+as+1989=0.
$$

Atņemot no otrās vienādības pirmo un izdalot ar $9891-1989$, iegūstam vienādību
$$
s^2-1=0.
$$

Tātad $s=\pm 1$.

Ja $s=1$, tad $1989+a+9891=0\Rightarrow a=-11880$.

Ja $s=-1$, tad $1989-a+9891=0\Rightarrow a=11880$.


# <lo-sample/> LV.NOL.1989.8.2

Apskatām 39.1. zīm. doto tabulu.

![](LV.NOL.1989.8.2.png){ width=100px }

39.1. zīm.

**(A)** Pierādīt, ka tukšajās rūtiņās var ierakstīt skaitļus tā, lai katrā rindiņā un katrā kolonnā ierakstītie skaitļi veidotu aritmētisku progresiju.

**(B)** Pierādīt, ka to var izdarīt tikai vienā veidā.

**(C)** Kāds skaitlis jāieraksta labajā augšējā stūrī?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Tabulu var aizpildīt tā kā parādīts 39.5. zīmējumā.

![](LV.NOL.1989.8.2A.png){ width=100px }

39.5. zīm.

**(B)** Tabulu var aizpildīt tā kā parādīts 39.5. zīmējumā.

**(C)** Tabulas augšējā labajā stūrī jāieraksta skaitlis $51$.


# <lo-sample/> LV.NOL.1989.8.3

Šaurleņķa trijstūrī $\triangle ABC$ ievilktā riņķa līnija pieskaras malām $AB$ un $CB$ attiecīgi punktos $N$ un $M$. Zināms, ka $AM=NC$. Pierādīt, ka $\triangle ABC$ ir vienādsānu trijstūris.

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

Apskatīsim 39.6. zīmējumu.

![](LV.NOL.1989.8.3A.png){ width=250px }

39.6. zīm.

Ar $O$ apzīmēsim ievilktās riņķa līnijas centru; tad $ON$ un $OM$ ir perpendikuli pret atbilstošajām malām. Taisnleņķa trijstūri $ONB$ un $OMB$ ir vienādi, jo $ON = OM$ un $OB$ kopīga hipotenūza. Tātad $BN = BM$; no dotā $AM = CN$. No šejienes seko trijstūru $AMB$ un $CNB$ vienādība (leņķis $B$ tiem ir kopīgs). Tātad $AB = BC$.


# <lo-sample/> LV.NOL.1989.8.4

Plaknē doti $7$ punkti. Novelkam visus nogriežņus, kam galapunkti ir divi no šiem septiņiem punktiem. Pierādīt, ka starp šiem nogriežņiem ir vismaz $3$ dažāda garuma nogriežņi.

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

Pieņemsim, ka ir tikai divu garumu nogriežņi. Septiņus punktus savieno $21$ nogrieznis; tātad ir vismaz $11$ viena garuma nogriežņi. Tiem ir $22$ galapunkti. Tā kā punktu ir $7$, tad no kāda punkta $O$ iziet vismaz $4$ vienāda garuma nogriežņi. To galapunkti $A$, $B$, $C$, $D$ atrodas uz riņķa līnijas ar centru punktā $O$. Tā kā starp tiem attālumi var pieņemt tikai divas vērtības, tad tiem jāatrodas kvadrāta virsotnēs. Bet tādā gadījumā attālums $AO$ pieņem trešo vērtību. Iegūta pretruna.


# <lo-sample/> LV.NOL.1989.8.5

Doti $69$ dažādi naturāli skaitļi, kas nepārsniedz $100$. Pierādīt, ka vienādojumam

$$
x+y+z=t
$$

eksistē tāds atrisinājums, kura visu mainīgo vērtības ir dotie skaitļi.

(Divu vai vairāku mainīgo vērtības var būt arī vienādas).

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

Apzīmēsim dotos skaitļus ar $x_1 < x_2 < \cdots < x_{69}$. No uzdevuma nosacījumiem seko, ka $x_1 \le 32$. (Ja $x_1 \ge 33$, tad $x_2 \ge 34$, $x_3 \ge 35, \ldots, x_{69} \ge 101$; tā ir pretruna). Apskatīsim $67$ savā starpā atšķirīgus skaitļus $x_1 + x_2, x_1 + x_3, \ldots, x_1 + x_{68}$ un $67$ savā starpā atšķirīgus skaitļus $x_{69} - x_1, x_{69} - x_2, \ldots, x_{69} - x_{68}$.

Tie visi atrodas intervālā no $1$ līdz $132$. Tā kā aplūkojamo skaitļu kopskaits ir $134$, tad kaut kādi divi no tiem ir vienādi; t.i. $x_1 + x_i = x_{69} - x_j$. No šejienes iegūstam prasīto atrisinājumu $x_1 + x_i + x_j = x_{69}$.


# <lo-sample/> LV.NOL.1989.9.1

Konstruēt zīmējumā 39.2. kuba $ABCDA_1B_1C_1D_1$ šķēlumu ar plakni, kas iet caur skaldņu $AA_1B_1B$ un $ABCD$ centriem un šķautnes $B_1C_1$ viduspunktu. Konstrukcijas gaitu pamatot.

![](LV.NOL.1989.9.1.png){ width=150px }

39.2. zīm.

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

Skat. 39.7. zīm.

![](LV.NOL.1989.9.1A.png){ width=200px }

39.7. zīm.

Viegli redzēt, ka taisne $XY$ paralēla plaknei $BB_1C_1C$. Tātad šķēluma līnija $PQ$ jāvelk paralēli $XY$ (t.i. paralēli $CB_1$). Apzīmējam $M=PQ\cap BC$. Velkam taisni $MY$. Tā pieder šķēluma plaknei. Tās krustpunktus ar nogriežņiem $AB$ un $CD$ apzīmējam atbilstoši ar $S$ un $R$. Velkam taisni $SX$. Tās krustpunktu ar nogriezni $A_1B_1$ apzīmējam ar $T$.

Prasītais šķēlums ir piecstūris $PQRST$.


# <lo-sample/> LV.NOL.1989.9.2

Vai var atrast $1989$ dažādus naturālus skaitļus tā, lai neviens no šiem skaitļiem, ne arī to summas pa $2$, pa $3$, $\ldots$, pa $1989$ nebūtu vesela skaitļa kvadrāts?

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

Jā, var. Ņemsim skaitļus $2$, $2^3$, $2^5$, $\ldots$, $2^{3977}$. Aplūkosim jebkuru šo skaitļu summu $2^{k_1}+2^{k_2}+\cdots+2^{k_r}$, $k_1<k_2<\cdots<k_r$. Šī summa dalās ar $2^{k_1}$, bet nedalās ar lielāku divnieka pakāpi; tātad pirmskaitlis $2$ ieiet šajā summā kā reizinātājs nepāra pakāpē, un šī summa nav naturāla skaitļa kvadrāts.


# <lo-sample/> LV.NOL.1989.9.3

Dots, ka $\sin x+\sin y+\sin z=\cos x+\cos y+\cos z=0$.

Pierādīt, ka nevar pastāvēt vienādība $x-y=121^{\circ}$.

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

Aplūkosim vienības vektorus ar koordinātēm

$$(\sin x,\cos x),(\sin y,\cos y),(\sin z,\cos z).$$

To summa ir nulles vektors; tātad šie vektori veido regulāra trijstūra kontūru, un leņķi starp tiem ir $120^{\circ}$.

Tātad leņķis starp pirmajiem diviem vektoriem nevar būt $121^{\circ}$, līdz ar to nevar pastāvēt vienādība $x-y=121^{\circ}$.


# <lo-sample/> LV.NOL.1989.9.4

Trijstūra $ABC$ iekšpusē ņemts punkts $P$. Taisņu $AP$, $BP$ un $CP$ krustpunkti ar malām $BC$, $AC$ un $AB$ ir attiecīgi $M$, $N$ un $K$.

Dots, ka punkti $A$, $K$, $M$ un $C$ atrodas uz vienas riņķa līnijas, un punkti $B$, $K$, $N$ un $C$ arī atrodas uz vienas riņķa līnijas. Pierādīt, ka $AM$, $BN$ un $CK$ ir trijstūra $ABC$ augstumi. (Skat. 39.3. zīm.).

![](LV.NOL.1989.9.4.png){ width=250px }

39.3. zīm.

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

Aplūkosim 39.8. zīmējumu.

![](LV.NOL.1989.9.4A.png){ width=250px }

39.8. zīm.

Tā kā $AKMC$ -- ievilkts četrstūris, tad $\angle BKM=180^{\circ}-\angle AKM=\angle ACM$. Līdzīgi pierāda, ka $\angle AKN=\angle ACM$. No ievilkto leņķu īpašības seko, ka $\angle NKC=\angle NBC$ un $\angle MKC=\angle MAC$.

No teorēmas par krustojošos hordu nogriežņu reizinājumiem seko vienādības

$$AP\cdot PM=CP\cdot PK \text{ un } CP\cdot PK=BP\cdot PN.$$

Tātad $AP\cdot PM=BP\cdot PN$ un $\frac{AP}{PN}=\frac{BP}{PM}$; tāpēc trijstūri $APN$ un $BPM$ ir līdzīgi un $\angle PAN=\angle PBM$. No šejienes $\angle AKC=\angle BKC=90^{\circ}$ un $CK$ ir augstums.

Tā kā $\angle PAN=\angle PKN$, tad ap četrstūri $AKPN$ var apvilkt riņķa līniju; tāpēc $\angle ANP=180^{\circ}-\angle AKP=90^{\circ}$ un arī $BN$ ir augstums.

Līdzīgi pierāda, ka $AM$ ir augstums.


# <lo-sample/> LV.NOL.1989.9.5

Rindā stāv $12$ studenti. No tiem jāizveido komanda (tajā jābūt vismaz vienam dalībniekam) tā, lai komandā nebūtu iekļauti tādi studenti, kas stāv blakus. Cik dažādas komandas var izveidot?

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

Ar $a_n$ apzīmēsim, cik komandas var izveidot, ja rindā stāv $n$ studenti (ieskaitot tukšu komandu). Tad redzam, ka $a_1=2$, $a_2=3$.

Pieņemsim, ka rindā stāv $n$ studenti: $x_1,x_2,\ldots,x_n$. Aplūkosim komandas, kurās nepiedalās $x_n$. Tā kā atlikuši $n-1$ studenti, tad šādu komandu skaits ir $a_{n-1}$. Komandās, kurās iekļauts $x_n$, nevar piedalīties $x_{n-1}$; tātad šādu komandu skaits ir $a_{n-2}$. No šejienes iegūstam rekurentu sakarību

$$a_n=a_{n-1}+a_{n-2}.$$

Tālāk pakāpeniski izrēķinām:

$$a_3=2+3=5,\ a_4=3+5=8,\ a_5=5+8=13,\ldots,\ a_{12}=144+233=377.$$

Tā kā tukšo komandu mēs neieskaitām, tad atbilde ir $376$.


# <lo-sample/> LV.NOL.1989.10.1

Funkcijas $y=ax^3+bx^2+cx+d$ atvasinājums ir nulle pie trim dažādām $x$ vērtībām. Pierādīt, ka $f(x)$ ir konstante.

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

Dotās funkcijas atvasinājums ir funkcija $y'=3ax^2+2bx+c$.

Ja $a\ne0$, tad tai ir ne vairāk kā divas saknes; tātad $a=0$. Iegūstam funkciju

$$y'=2bx+c.$$

Ja $b\ne0$, tad tai ir tikai viena sakne; tātad $b=0$.

Ja $c\ne0$, tad funkcijai $y'=c$ vispār nav sakņu; tātad $c=0$. Iegūstam, ka $y=d$, un tātad tā ir konstanta funkcija.


# <lo-sample/> LV.NOL.1989.10.2

Doti $6$ dažādi naturāli skaitļi; neviens no tiem nepārsniedz $107$. Pierādīt, ka no šiem skaitļiem var izvēlēties $3$ skaitļus tā, lai katru divu izvēlēto skaitļu reizinājums būtu lielāks par trešo.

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

Pieņemsim pretējo, ka tādus $3$ skaitļus izvēlēties nevar. Sakārtosim dotos skaitļus augošā secībā $a_1<a_2<a_3<a_4<a_5<a_6$.

Skaidrs, ka $a_1\ge1$, $a_2\ge2$ un $a_3\ge3$.

Ja $a_4<2\cdot3=6$, tad skaitļu trijnieks $a_2,a_3,a_4$ apmierinātu uzdevuma nosacījumus; tātad $a_4\ge a_2\cdot a_3\ge6$.

Līdzīgi iegūstam $a_5\ge a_3\cdot a_4\ge3\cdot6=18$, $a_6\ge a_4\cdot a_5\ge6\cdot18=108$. Iegūta pretruna ar uzdevuma nosacījumiem; apgalvojums pierādīts.


# <lo-sample/> LV.NOL.1989.10.3

Dots, ka $a^2+b^2=c^2+d^2=e^2+f^2=1$. Pierādīt, ka vismaz viens no skaitļiem $ac+bd,\ ae+bf,\ ce+df$ nav mazāks par $\left(-\frac{1}{2}\right)$.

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

Aplūkosim $3$ vienības vektorus $e_1=(a,b)$, $e_2=(c,d)$, $e_3=(e,f)$. No skalārā reizinājuma formulas seko, ka

$$(e_1,e_2)=|e_1|\cdot |e_2|\cdot \cos(e_1,e_2)=\cos(e_1,e_2)=ac+bd.$$

Līdzīgi iegūstam, ka

$$\cos(e_1,e_3)=ae+bf \quad \text{un} \quad \cos(e_2,e_3)=ce+df.$$

Starp vektoriem $e_1,e_2,e_3$ vismaz viens leņķis nepārsniedz $120^{\circ}$. Pretējā gadījumā leņķi summā pārsniegtu $360^{\circ}$. Šī leņķa kosīnuss nav mazāks par $\left(-\frac{1}{2}\right)$.

Apgalvojums pierādīts.


# <lo-sample/> LV.NOL.1989.10.4

Trijstūra $ABC$ iekšpusē ņemts punkts $P$. Dots, ka $AC=AP$, $PB=PC$ un $\angle ACB=2\angle ABC$. Pierādīt, ka stars $AP$ dala leņķi $\angle BAC$ divās daļās, no kurām viena ir divas reizes lielāka par otru. Skat. 39.4. zīm.

![](LV.NOL.1989.10.4.png){ width=250px }

39.4. zīm.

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

Papildinām trijstūri $ABC$ līdz vienādsānu trapecei $ABCD$; tad $P$ atrodas uz tās simetrijas ass (skat. 39.9. zīm.).

![](LV.NOL.1989.10.4A.png){ width=250px }

39.9. zīm.

Apzīmējam $\angle ABC=\alpha$; tad $\angle BCA=2\alpha$, $\angle DAC=180^{\circ}-2\alpha$. Tā kā $\angle DAB=\angle ABC=\alpha$, tad $\angle BAC=180^{\circ}-3\alpha$.

No vienādības $\angle DBA=\angle DBC-\angle ABC=\angle ACB-\angle ABC=2\alpha-\alpha=\alpha=\angle DAB$ seko, ka trijstūris $BDA$ ir vienādsānu; tātad $BD=DA$. No šejienes seko, ka trijstūris $PDA$ ir regulārs ($PA=PD$ no simetrijas; $PA=AC=BD=DA$); tātad $\angle BAP=60^{\circ}-\alpha=\frac{1}{3}\angle BAC$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.NOL.1989.10.5

Kādu lielāko daudzumu naturālu skaitļu, kas nepārsniedz $100$ var izvēlēties tā, lai neviens no izvēlētajiem skaitļiem nebūtu $2$ reizes lielāks par citu izvēlēto skaitli?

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

Aplūkosim patvaļīgu nepāra skaitli $n$ un skaitļu grupu $n,2n,2^2n,\ldots,2^kn$, kas nepārsniedz $100$. Katrā šādā grupā drīkst izvēlēties katru otro skaitli.

Tātad skaitļu grupā $1,2,4,8,16,32,64$ var maksimāli izvēlēties četrus skaitļus: $1,4,16,64$.

Skaitļu grupā $3,6,12,24,48,96$ var maksimāli izvēlēties $3$ skaitļus: $3,12,48$.

Skaitļu grupā $5,10,20,40,80$ -- $3$ skaitļus: $5,20,80$.

Skaitļu grupā $7,14,28,56$ -- $2$ skaitļus: $7,28$.

Skaitļu grupā $9,18,36,72$ -- $2$ skaitļus: $9,36$.

Skaitļu grupā $11$, $22$, $44$, $88$ -- $2$ skaitļus: $11$, $44$.

Skaitļu grupā $13$, $26$, $52$ -- $2$ skaitļus: $13$, $52$.

Skaitļu grupā $15$, $30$, $60$ -- $2$ skaitļus: $15$, $60$.

Skaitļu grupā $17$, $34$, $68$ -- $2$ skaitļus: $17$, $68$.

Skaitļu grupā $19$, $38$, $76$ -- $2$ skaitļus: $19$, $76$.

Skaitļu grupā $21$, $42$, $84$ -- $2$ skaitļus: $21$, $84$.

Skaitļu grupā $23$, $46$, $92$ -- $2$ skaitļus: $23$, $92$.

Skaitļu grupā $25$, $50$, $100$ -- $2$ skaitļus: $25$, $100$.

Grupās, kas atbilst pārējiem nepāra skaitļiem no $27$ līdz $99$ (tādu ir $37$) ir ne vairāk kā divi skaitļi; no tiem var izvēlēties tikai vienu. Kopā iznāk, ka var izvēlēties $67$ skaitļus.


# <lo-sample/> LV.NOL.1989.11.1

Dots, ka $a$ un $b$ -- naturāli skaitļi un $a^2+b^2$ dalās ar $3$. Pierādīt, ka $a^2+b^2$ dalās ar $9$.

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

Skaitļu kvadrāti pēc moduļa $3$ pieņem vērtības $0$ un $1$. Tātad no kongruences

$$
a^2+b^2\equiv 0 \pmod{3}
$$

seko, ka $a\equiv b\equiv 0 \pmod{3}$. Tā kā $a$ un $b$ dalās ar $3$, tad $a^2$ un $b^2$ dalās ar $9$; līdz ar to arī $a^2+b^2$ dalās ar $9$.


# <lo-sample/> LV.NOL.1989.11.2

Atrisināt vienādojumu

$$\sin^2 x+\sin^2 2x=1.$$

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

Vienādojumu pārveidojam:

$$
\begin{aligned}
\sin^2 x+\sin^2 2x&=1 \quad \Longleftrightarrow \quad \sin^2 2x-\cos^2 x=0 \quad \Longleftrightarrow\\
4\sin^2 x\cdot \cos^2 x-\cos^2 x&=0 \quad \Longleftrightarrow \quad \cos^2 x\cdot (4\sin^2 x-1)=0 \quad \Longleftrightarrow\\
\cos^2 x\cdot (2-2\cos 2x-1)&=0 \quad \Longleftrightarrow \quad \cos^2 x\cdot (1-2\cos 2x)=0.
\end{aligned}
$$

Atbilde: $x\in\left\{\dfrac{\pi}{2}+\pi k,\ \pm\dfrac{1}{2}\arccos\dfrac{1}{2}+\pi k\right\}$, $k\in \mathbb{Z}$.


# <lo-sample/> LV.NOL.1989.11.3

Vai eksistē tāds izliekts daudzskaldnis, kura katrai skaldnei ir vismaz sešas malas?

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

Nē, tāds daudzskaldnis neeksistē.

Pieņemsim pretējo, ka katrai skaldnei ir vismaz $6$ malas. Aplūkosim visu daudzskaldņa skaldņu leņķu vidējo lielumu $S$.

Katrai skaldnei leņķu vidējais lielums ir ne mazāks par $120^{\circ}$; tātad $S\ge 120^{\circ}$.

Leņķu summa pie izliekta daudzskaldņa virsotnes ir mazāka par $360^{\circ}$; tā kā leņķu ir vismaz $3$, tad leņķu vidējais lielums pie virsotnes ir mazāks par $120^{\circ}$. No šejienes seko, ka $S<120^{\circ}$. Iegūta pretruna.


# <lo-sample/> LV.NOL.1989.11.4

Plaknē novilktas vairākas taisnes, kurām pavisam kopā ir $n$ krustpunktu. Pierādīt, ka krustpunktus var sanumurēt ar skaitļiem no $1$ līdz $n$ tā, ka uz katras taisnes numuri izvietojas monotonā kārtībā.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.1989.11.5

Dots, ka $0<\alpha<\frac{\pi}{2}$, $n$ -- naturāls skaitlis. Pierādīt, ka

$$\frac{\alpha}{n}\cdot\left(\sin\frac{\alpha}{n}+\sin\frac{2\alpha}{n}+\sin\frac{3\alpha}{n}+\cdots+\sin\frac{n\alpha}{n}\right)>1-\cos\alpha.$$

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

Apskatām funkcijas $y=\sin t$ grafiku intervālā $t\in[0,\alpha]$.

![](LV.NOL.1989.11.5A.png){ width=300px }

40.8. zīm.

Pierādāmā nevienādība izsaka faktu, ka pakāpienveida figūras laukums lielāks par laukumu zem funkcijas grafika, kas ir vienāds ar $\int_0^\alpha \sin t\cdot dt=1-\cos\alpha$. Protams šeit tiek izmantots fakts, ka funkcija $y=\sin t$ dotajā intervālā ir augoša.
