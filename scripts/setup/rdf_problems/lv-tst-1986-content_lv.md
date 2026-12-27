# <lo-sample/> LV.TST.1986.8_9.1

Taisnstūris sastāv no $19\cdot 86$ rūtiņām. Divi spēlētāji pēc kārtas iekrāso vienu vai vairākas rūtiņas, kas kopā aizpilda kādu kvadrātu. Nevienu rūtiņu otrreiz krāsot nedrīkst. Tas, kas izdara pēdējo gājienu, uzvar. Kurš spēlētājs uzvar, pareizi spēlējot – tas, kas izdara pirmo, vai tas, kas izdara otro gājienu?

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

Parādīsim, kā jārīkojas pirmajam spēlētājam, lai viņš uzvarētu.

Pirmajā gājienā viņš iekrāso kvadrātu ar izmēriem $18\times 18$ rūtiņas, kas novietots simetriski attiecībā pret taisnstūra simetrijas asi, kas paralēla īsākajai malai (skat. 36.5. zīm.). Pēc tam iespējams iekrāsot tikai kvadrātus, kas pilnībā atrodas vienā pusē no simetrijas ass. Ja otrais spēlētājs iekrāso kādu kvadrātu, pirmais nākošajā gājienā iekrāso tam simetrisku (pret atzīmēto asi) kvadrātu. Līdz ar to pirmajam spēlētājam vienmēr būs iespējams izdarīt gājienu pēc otrā spēlētāja gājiena.

![](LV.TST.1986.8_9.1A.png){ width=500px }

36.5. zīm.


# <lo-sample/> LV.TST.1986.8_9.2

Riņķa līnijā ievilkts trijstūris $ABC$ un tā iekšpusē ņemts punkts $S$. Stari $AS$, $BS$ un $CS$ krusto riņķa līniju punktos $A_1$, $B_1$, $C_1$; punkta $S$ projekcijas uz $BC$, $AC$ un $AB$ ir $A_2$, $B_2$, $C_2$. Pierādīt, ka trijstūri $A_1B_1C_1$ un $A_2B_2C_2$ ir līdzīgi.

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

Pierāda, ka trijstūru $A_1B_1C_1$ un $A_2B_2C_2$ atbilstošie leņķi ir vienādi. No tā seko atbilstošo trijstūru līdzība.


# <lo-sample/> LV.TST.1986.8_9.3

Kādiem pirmskaitļiem $p$ skaitlis $2^p+p^2$ arī ir pirmskaitlis?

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

Aplūkosim vairākus gadījumus:

**(A)** $p=2$; tad $2^2+2^2=8$ nav pirmskaitlis.

**(B)** $p=3$; tad $2^3+3^2=17$ ir pirmskaitlis.

**(C)** $p>3$; tad

$2^p+p^2\equiv 2^{2k+1}+(\pm 1)^2\equiv 4^k\cdot 2+1\equiv 1^k\cdot 2+1\equiv 0\pmod{3},$

un skaitlis $2^p+p^2$ nav pirmskaitlis.

Tātad vienīgā $p$ vērtība, kas apmierina uzdevuma nosacījumus, ir $p=3$.


# <lo-sample/> LV.TST.1986.8_9.4

Izliekta četrstūra $ABCD$ laukums ir $L$. Tā iekšpusē atrodas punkts $O$. Dots, ka $2L=OA^2+OB^2+OC^2+OD^2$. Pierādīt, ka $ABCD$ ir kvadrāts un $O$ – tā centrs.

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

Dotā četrstūra laukumu var izteikt formā

$$
\begin{aligned}
L&=S_{ABCD}=S_{AOD}+S_{BOA}+S_{COB}+S_{DOC}=\\
&\frac{1}{2}(OA\cdot OD\sin \angle AOD+OB\cdot OA\sin \angle BOA+OC\cdot OB\sin \angle COB+OD\cdot OC\sin \angle DOC)\le\\
&\frac{1}{2}(OA\cdot OD+OB\cdot OA+OC\cdot OB+OD\cdot OC)\le\\
&\frac{1}{2}(OA^2+OB^2+OC^2+OD^2).
\end{aligned}
$$

(Pēdējā nevienādība seko no nevienādībām starp skaitļu vidējo aritmētisko un vidējo ģeometrisko.)

Tā kā jāizpildās vienādībai, tad jābūt

$\angle AOD=\angle BOA=\angle COB=\angle DOC=90^{\circ}$ un $OA=OB=OC=OD$.

Tas iespējams tikai, ja $ABCD$ ir kvadrāts un $O$ – tā centrs.


# <lo-sample/> LV.TST.1986.8_9.5

Galda tenisa turnīrā katrs dalībnieks spēlē ar katru citu tieši reizi. (Neizšķirtu nav.) Turnīra uzvarētājs (spēlētājs, kas uzvarēja vairāk spēles nekā jebkurš cits) uzvarēja vairāk par $68\%$ un mazāk par $69\%$ savu spēļu. Kāds mazākais dalībnieku skaits varēja būt turnīrā?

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

Apzīmēsim dalībnieku skaitu ar $n+1$ un čempiona uzvaru skaitu ar $k$. Tad

$$
0{,}68n<k<0{,}69n.
$$

Pārveidojot, iegūstam

$$
-0{,}68n>-k>-0{,}69n \Leftrightarrow n-0{,}68n>n-k>n-0{,}69n \Leftrightarrow 0{,}31n<n-k<0{,}32n.
$$

Tātad

$$
0{,}62n<2\cdot(n-k)<0{,}64n<0{,}68n<k<0{,}69n.
$$

Tas nozīmē, ka starp skaitļiem $0{,}62n$ un $0{,}69n$ atrodas divi dažādi veseli skaitļi $2\cdot(n-k)$ un $k$. Tātad $0{,}69n-0{,}62n>1 \Leftrightarrow 0{,}07n>1$ un $n\ge 15$.

Ja $n=15$, tad ievērosim, ka $\frac{10}{15}<0{,}68$, bet $\frac{11}{15}>0{,}69$; tātad $n=15$ neder. Līdz ar to mazākā iespējamā $n$ vērtība ir $16$, un turnīra dalībnieku skaits nav mazāks par $17$.

Turnīrs ar $17$ dalībniekiem, kas apmierina uzdevuma prasības, ir iespējams. Tiešām, ņemot vērā, ka $\frac{11}{16}=0{,}6875$, mums tikai jāuzrāda turnīrs, kurā čempionam ir $11$ uzvaras.


# <lo-sample/> LV.TST.1986.10.1

Naturālu skaitļu virkni $p_1$, $p_2$, $p_3,\ldots$ definē šādi: $p_1=2$; $p_2=3$; $p_{n+1}$ ir lielākais pirmskaitlis, ar kuru dalās $p_1\cdot p_2\cdot p_3\cdots p_n+1$ $(n\ge 2)$.

Pierādīt, ka šajā virknē nav skaitļa $5$.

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

Tā kā visiem $n\ge 3$ reizinājums $p_1\cdot p_2\cdot p_3\cdots p_n$ dalās gan ar $2$, gan ar $3$, tad $p_1\cdot p_2\cdot p_3\cdots p_n+1$ nedalās ne ar $2$, ne ar $3$; tātad visi pirmskaitļi, ar kuriem dalās $p_1\cdot p_2\cdot p_3\cdots p_n+1$, ir ne mazāki par $5$.

Pieņemsim pretējo, ka $p_{k+1}=5$. Tad $p_1\cdot p_2\cdot p_3\cdots p_k+1=5^l$. Taču tādā gadījumā $p_1\cdot p_2\cdot p_3\cdots p_k=5^l-1$ dalās ar $4$, bet tas nav iespējams, jo starp skaitļiem $p_1,p_2,\ldots,p_k$ ir tikai viens pirmskaitlis $2$.


# <lo-sample/> LV.TST.1986.10.2

Grupā mācās $27$ studenti. Jānodibina vairākas komisijas tā, ka jebkuriem diviem studentiem var atrast tieši vienu (ne vairāk un ne mazāk) komisiju, kurā viņi abi piedalās. Vai to var izdarīt? Katrai komisijai jāsastāv no trim studentiem.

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

To var izdarīt. Katru studentu apzīmēsim ar veselu skaitļu trijnieku $(a,b,c)$, kur $a,b,c\in\{0,1,2\}$. Šādu trijnieku skaits ir tieši $27$. Vienā komisijā apvienosim tādus trīs studentus, kuriem

$$
\begin{aligned}
a_1+a_2+a_3 &\equiv 0 \pmod{3},\\
b_1+b_2+b_3 &\equiv 0 \pmod{3},\\
c_1+c_2+c_3 &\equiv 0 \pmod{3}.
\end{aligned}
$$

Viegli pārbaudīt, ka šādām komisijām izpildās uzdevuma nosacījumi. Tiešām, ja mēs izvēlamies divus studentus, tad no dotajām kongruencēm mēs viennozīmīgi nosakām trešā studenta koordinātes, kurš ir vienā komisijā ar pirmajiem diviem. Aprēķiniet komisiju skaitu.


# <lo-sample/> LV.TST.1986.10.3

Skaitļu virkni $x_1,x_2,x_3,\ldots$ definē šādi: $1<x_1<2$; $x_{n+1}=1+x_n-\frac{1}{2}x_n^2$, ja $n\ge 1$. Pierādīt, ka indeksa vērtībām $k\ge 3$ ir spēkā nevienādība $\left|x_k-\sqrt{2}\right|<2^{-k}$.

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

Uzdevuma apgalvojumu pierāda ar matemātisko indukciju.

Bāze ir acīmredzama.

Induktīvā pāreja. Pieņemsim, ka $|x_k-\sqrt{2}|<2^{-k}$. Tad

$$
|x_{k+1}-\sqrt{2}|=\left|1+x_k-\frac{1}{2}x_k^2-\sqrt{2}\right|=\frac{1}{2}|x_k-\sqrt{2}|\cdot|2-\sqrt{2}-x_k|<\frac{1}{2}|x_k-\sqrt{2}|<2^{-(k+1)}.
$$

Apgalvojums pierādīts.


# <lo-sample/> LV.TST.1986.10.4

Trijstūru $A_1B_1C_1$ un $A_3B_3C_3$ malas ir attiecīgi paralēlas; apzīmēsim $A_1B_1C_1$ laukumu ar $L_1$, $A_2B_2C_2$ laukumu ar $L_2$, $A_3B_3C_3$ laukumu ar $L_3$. Pierādīt, ka $L_1\cdot L_3=L_2^2$ (36.2. zīm.).

![](LV.TST.1986.10.4.png){ width=250px }

36.2. zīm.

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

Skat. 36.6. zīm.

Apzīmēsim figūras laukumu ar $[ABC]$. Ievērosim, ka

$$
\begin{aligned}
L_2&=[C_2A_3B_3]+[B_2A_3C_3]+[A_2B_3C_3]+[A_3B_3C_3]=\\
&=[C_2A_3B_3]+[C_1A_3C_3]+[C_1B_3C_3]+[A_3B_3C_3]=\\
&=[C_2A_3B_3]+[A_3B_3C_1]=\frac{1}{2}A_3B_3\cdot h,
\end{aligned}
$$

kur $h$ ir trijstūra $A_1B_1C_1$ augstums pret malu $A_1B_1$. Apzīmēsim ar $h_3$ trijstūra $A_3B_3C_3$ augstumu pret malu $A_3B_3$. Tad $\frac{A_3B_3}{h_3}=\frac{A_1B_1}{h}$. No šejienes seko, ka

$$
L_2=\frac{1}{2}A_3B_3\cdot h=\sqrt{\frac{1}{2}A_3B_3\cdot h\cdot\frac{1}{2}A_3B_3\cdot h}=\sqrt{\frac{1}{2}A_3B_3\cdot h\cdot\frac{1}{2}A_1B_1\cdot h_3}=
$$

$$
=\sqrt{\frac{1}{2}A_1B_1\cdot h\cdot\frac{1}{2}A_3B_3\cdot h_3}=\sqrt{L_1L_3}.
$$

Kāpinot vienādību kvadrātā, iegūstam prasīto.

![](LV.TST.1986.10.4A.png){ width=250px }

36.6. zīm.


# <lo-sample/> LV.TST.1986.10.5

Rūtiņu lapā rūtiņas malas garums ir $1$. Tajā uzzīmēts kvadrāts, kura malas garums ir $n$. Pierādīt, ka kvadrāta iekšpusē un uz tā kontūra kopā nav vairāk par $(n+1)^2$ punktiem, kas atrodas rūtiņu virsotnēs.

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

Aplūkosim patvaļīgu kvadrātu ar malas garumu $n$ rūtiņu lapā. Ar $M$ apzīmēsim punktu kopas izliekto apvalku, kas atrodas kvadrāta iekšpusē vai uz tā malām. Uzskatīsim, ka $M$ iekšpusē atrodas $x$ punkti, bet uz tā kontūra $y$ punkti. No Pīka formulas seko, ka

$$
x+\frac{y}{2}-1=S_M\le n^2.
$$

Tā kā $M$ ir izliekts daudzstūris, kas atrodas kvadrāta $n\cdot n$ iekšpusē, tad tā perimetrs nepārsniedz $4n$. Tā kā attālumi starp režģa punktiem nav mazāki par $1$, tad $y\le 4n$.

Tāpēc

$$
x+y=\left(x+\frac{y}{2}-1\right)+\frac{y}{2}+1\le n^2+\frac{1}{2}\cdot 4n+1=(n+1)^2,
$$

ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1986.11.1

Trijstūra piramīdas $ABCD$ šķautņu $AB$ un $CD$ viduspunkti ir attiecīgi $M$ un $N$. Pierādīt, ka katra plakne, kas iet caur $M$ un $N$, dala piramīdas tilpumu uz pusēm.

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

Katru no piramīdas daļām sadala divās piramīdās – trijstūra un četrstūra. Pierāda, ka atbilstošo piramīdu tilpumi ir vienādi.


# <lo-sample/> LV.TST.1986.11.2

Dots, ka $p$ – pirmskaitlis. Pierādīt, ka $2^p+3^p$ nav naturāla skaitļa pakāpe ar kāpinātāju, lielāku par $1$.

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

Ja $p=2$, tad $2^p+3^p=13$.

Ja $p$ ir nepāra pirmskaitlis, tad

$$
2^p+3^p\equiv 2^{2k+1}+(-2)^{2k+1}\equiv 2^{2k+1}-2^{2k+1}\equiv 0\pmod{5}.
$$

Atliek pierādīt, ka šis skaitlis nedalās ar $25$.

Aplūkojot virknes $2^n+3^n$ atlikumus pēc moduļa $25$, redzam, ka tā ir periodiska ar periodu $20$, un ar $25$ šajā virknē dalās tikai skaitļi $2^n+3^n$, kuriem $n=5+10k$. Starp šādiem skaitļiem $n$ tikai skaitlis $5$ ir pirmskaitlis. Taču arī $2^5+3^5=275$ nav naturāla skaitļa pakāpe ar kāpinātāju, lielāku par $1$.


# <lo-sample/> LV.TST.1986.11.3

Doti $7$ nenegatīvi skaitļi $a_1,a_2,a_3,a_4,a_5,a_6,a_7$, turklāt $a_1=a_7=0$.

**(A)** Pierādīt, ka eksistē tāds $i$, $i\in\{2,3,4,5,6\}$, ka $a_{i+1}+a_{i-1}\le a_i\sqrt{3}$.

**(B)** Vai šo nevienādību var pastiprināt, pamazinot konstanti $\sqrt{3}$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim pretējo, ka

$(1)\quad a_1+a_3>a_2\sqrt{3},$

$(2)\quad a_2+a_4>a_3\sqrt{3},$

$(3)\quad a_3+a_5>a_4\sqrt{3},$

$(4)\quad a_4+a_6>a_5\sqrt{3},$

$(5)\quad a_5+a_7>a_6\sqrt{3}.$

No $(1)$ iegūstam, ka $a_3>a_2\sqrt{3}$, no $(2)$, ka $a_2+a_4>3a_2$; t.i., $a_4>2a_2$. Līdzīgi pierāda, ka $a_4>2a_6$. Tātad $a_4>a_2+a_6$.

Bet no $(2)$ un $(4)$ iegūstam $a_2+2a_4+a_6>(a_3+a_5)\sqrt{3}>3a_4\Rightarrow a_2+a_6>a_4$. Iegūta pretruna.

**(B)** <!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.TST.1986.11.4

Kvadrāts sadalīts $2n\times 2n$ rūtiņās. Tā iekšpusē novietotas $2n$ plāksnītes ar izmēriem $1\times n$, kas savā starpā nepārklājas; to malas iet pa rūtiņu līnijām.

**(A)** Pierādīt, ka kvadrātā var ievietot vēl vienu tādu plāksnīti ar malām pa rūtiņu līnijām, kas nepārklājas ne ar vienu jau ievietoto.

**(B)** Vai apgalvojums ir spēkā arī tad, ja sākumā kvadrātā ievietotas $2n+1$ plāksnītes?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņem pretējo, un pierāda, ka kolonnas, kas nesatur plāksnītes, izvietotas pēc kārtas, un rindas, kuras nesatur plāksnītes, arī izvietotas pēc kārtas. Ar $a$ apzīmēsim tukšo kolonnu skaitu, ar $b$ – tukšo rindiņu skaitu. Uzskatīsim, ka $a,b\ge 1$ (atlikušais gadījums jāaplūko atsevišķi). Tā kā $a+b\ge 2n$, tad viens no skaitļiem (teiksim $a$) ir ne mazāks par $n$. Tā kā $b \ge 1$, tad ir tukša rindiņa. Tā kā $a \ge n$, tad šajā rindiņā var izvietot plāksnīti.

**(B)** <!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.TST.1986.11.5

Doti $19$ veseli skaitļi. Pierādīt, ka no tiem var izvēlēties tieši $10$ skaitļus tā, ka visu izraudzīto skaitļu summa dalās ar $10$.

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

No katriem trim skaitļiem var izvēlēties divus, kuru summa ir pāra skaitlis. Tāpēc no $19$ skaitļiem pakāpeniski var izvēlēties $9$ skaitļu pārus, kuru summas ir pāra skaitļi. Tālāk atliek no šiem $9$ pāriem izvēlēties $5$ pārus, kuru summa dalās ar $5$. To pierāda, aplūkojot dažādus gadījumus pēc moduļa $5$.
