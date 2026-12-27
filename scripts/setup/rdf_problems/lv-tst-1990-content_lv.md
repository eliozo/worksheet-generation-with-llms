# <lo-sample/> LV.TST.1990.9_10.1

Apskatām pirmo $1990$ naturālu skaitļu kopu $S=\{1; 2; 3; \ldots; 1990\}$. Katrai $S$ apakškopai, kas satur vismaz vienu elementu, atrodam šīs apakškopas lielākā un mazākā elementa summu (ja kāda apakškopa $A$ sastāv no viena skaitļa, tad šo skaitli uzskatām gan par $A$ lielāko, gan mazāko elementu). Atrast visu šādi iegūstamo summu vidējo aritmētisko.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katrai kopai $A=\{x_1,x_2,\ldots,x_n\}$ piekārtosim tai simetrisku kopu $\widehat{A}=\{1991-x_1,1991-x_2,\ldots,1991-x_n\}$. Šī simetrija ir viennozīmīgs visu apakškopu kopas attēlojums uz visu apakškopu kopu. Atzīmēsim, ka pirmās kopas minimālais elements pārvēršas par otrās kopas maksimālo elementu un pirmās kopas maksimālais elements pārvēršas par otrās kopas minimālo elementu. No šejienes seko vienādība $S(\widehat{A})=2\cdot 1991-S(A)$ ($S(A)$ ir kopas $A$ lielākā un mazākā elementu summa). Apzīmējot ar $V(X)$ kopas $X$ vidējo aritmētisko, iegūstam $V(\{S(A)\})=V(\{S(\widehat{A})\})=2\cdot 1991-V(\{S(A)\})$, no kurienes seko, ka prasītais vidējais aritmētiskais ir vienāds ar $1991$. (Šeit $\{S(A)\}$ ir kopa, kas sastāv no visu apakškopu mazāko un lielāko elementu summām.)


# <lo-sample/> LV.TST.1990.9_10.2

Uz tāfeles uzrakstīti četri pozitīvi skaitļi $a$, $b$, $c$, $d$, turklāt zināms, ka $a\cdot b+a\cdot c+a\cdot d+b\cdot c+b\cdot d+c\cdot d=1$. Pierādīt, ka var nodzēst vienu no skaitļiem tā, lai atlikušo skaitļu summa būtu mazāka par $\sqrt{2}$.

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

Tā kā uzdevumā skaitļi $a$, $b$, $c$, $d$ ieiet simetriski, tad varam uzskatīt, ka $a\ge b\ge c\ge d$. Izmantojot šīs nevienādības, iegūstam
$$
\begin{aligned}
2&=2\cdot a\cdot b+2\cdot a\cdot c+2\cdot a\cdot d+2\cdot b\cdot c+2\cdot b\cdot d+2\cdot c\cdot d\ge\\
&2\cdot b^2+2\cdot c^2+2\cdot d^2+2\cdot b\cdot c+2\cdot b\cdot d+2\cdot c\cdot d>\\
&b^2+c^2+d^2+2\cdot b\cdot c+2\cdot b\cdot d+2\cdot c\cdot d=(b+c+d)^2.
\end{aligned}
$$
No šejienes $b+c+d<\sqrt{2}$. Tātad, atmetot skaitli $a$, pārējo skaitļu summa ir mazāka par $\sqrt{2}$.


# <lo-sample/> LV.TST.1990.9_10.3

Pierādīt, ka kvadrātu var sagriezt trīs līdzīgos četrstūros, starp kuriem nekādi divi nav vienādi savā starpā.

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

Sadalām kvadrātu kā parādīts 40.8. zīmējumā.

![](LV.TST.1990.9_10.3A.png){ width=250px }

40.8. zīm.

Aprēķinām, ka nogriežņa $NM$ garums ir $6$. Visu trapeču atbilstošie leņķi ir vienādi. Ar aprēķiniem pārliecināmies, ka atbilstošās malas ir proporcionālas. Tāpēc visas trīs trapeces ir līdzīgas.


# <lo-sample/> LV.TST.1990.9_10.4

Starp izliekta piecstūra $ABCDE$ malām un diagonālēm nav savstarpēji paralēlu nogriežņu. Apzīmēsim malas $AB$ un diagonāles $CE$ pagarinājumu krustpunktu ar $O$; uz malas $AB$ atzīmēsim bultiņu, kas vērsta uz $O$ pusi. Līdzīgi atzīmējam bultiņas uz citām piecstūra malām. Pierādīt, ka vismaz uz vienu no piecstūra virsotnēm vērstas divas bultiņas.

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

Pieņemsim pretējo. Tad bultiņām pa piecstūra kontūru jāizvietojas pa ciklu (skat. 40.9. zīm.).

![](LV.TST.1990.9_10.4A.png){ width=250px }

40.9. zīm.

Lai bultiņa uz malas $AE$ rādītu uz punktu $A$, nepieciešams, lai $B$ atrastos tuvāk taisnei $AE$ nekā $D$. Tātad $S_{ABE}<S_{ADE}$, jo abiem trijstūriem pamati sakrīt, bet pirmajam augstums mazāks nekā otrajam. Līdzīgi iegūstam nevienādības
$$S_{ADE}<S_{ECD}<S_{DBC}<S_{CAB}<S_{ABE}.$$
No šīm nevienādībām seko, ka $S_{ABE}<S_{ABE}$ -- pretruna. Tātad mūsu pieņēmums ir nepareizs.


# <lo-sample/> LV.TST.1990.9_10.5

Vai var atrast četrus tādus naturālus skaitļus, lai, katru divu reizinājumam pieskaitot $1990$, iegūtu kaut kāda naturāla skaitļa kvadrātu?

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

Naturāla skaitļa kvadrāts, dalot ar $4$, dod atlikumu $0$ vai $1$. Skaitlis $1990$, dalot ar $4$, dod atlikumu $2$. Lai izpildītos prasītais, katru divu izvēlēto skaitļu reizinājumam, dalot ar $4$, jādod atlikums $2$ vai $3$.

Ja divi no izvēlētajiem skaitļiem ir pāra skaitļi, tad to reizinājums dalās ar $4$. Tātad jābūt vismaz trim nepāra skaitļiem. No tiem divi, dalot ar $4$, dod vienādus atlikumus ($1$ vai $3$). Šo divu skaitļu reizinājums, dalot ar $4$, dod atlikumu $1$. Tātad prasītos $4$ skaitļus izvēlēties nevar.


# <lo-sample/> LV.TST.1990.11.1

Uz leņķa malām ņemti punkti $M$ un $N$, kas atšķiras no virsotnes (katrs uz savas leņķa malas). Konstruētas divas dažādas riņķa līnijas, katra no tām pieskaras nogrieznim $MN$ un abām leņķa malām. Caur to centriem novilktas taisnes paralēli $MN$. Pierādīt, ka četrstūrī, kura virsotnes ir šo taisņu krustpunkti ar leņķa malām, var ievilkt riņķa līniju.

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

Apzīmēsim riņķu rādiusus ar $r_1$, $r_2$ un atbilstošos centrus ar $O_1$, $O_2$. Ar $O$ apzīmējam nogriežņa $O_1O_2$ viduspunktu. Pierāda, ka attālums no punkta $O$ līdz visām četrstūra malām ir vienāds ar $\frac{1}{2}(r_1+r_2)$.


# <lo-sample/> LV.TST.1990.11.2

Atrisināt naturālos skaitļos vienādojumu $7^x-3\cdot 2^y=1$.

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

Ja $y=1$, tad iegūstam atrisinājumu $x=1$, $y=1$.

Ja $y>1$, tad pēc moduļa $4$ iegūstam
$$1=7^x-3\cdot 2^y\equiv(-1)^x \pmod{4}.$$
No šejienes seko, ka $x$ ir pāra skaitlis $x=2k$. Iegūstam
$$(7^k+1)(7^k-1)=3\cdot 2^y.$$

Tā kā $7^k+1$ ar $3$ nedalās, tad iegūstam sistēmu

$$
\begin{cases}
7^k+1=2^s\\
7^k-1=3\cdot 2^t
\end{cases}
\Rightarrow \quad 2^s-3\cdot 2^t=2.
$$

Ja $s$ un $t$ abi lielāki par $1$, tad vienādības kreisā puse dalās ar $4$, tāpēc nav vienāda ar $2$.

Neviens no skaitļiem $s$ un $t$ nav $0$, jo tad vienādības kreisā puse ir nepāra skaitlis.

Atliek aplūkot divus gadījumus.

**(A)** $s=1$, tad $7^k+1=2$; atrisinājumu nav.

**(B)** $t=1$, tad $7^k-1=6$, $k=1$, $x=2$, $y=4$.

Tātad sistēmai ir divi atrisinājumi $(1,1)$ un $(2,4)$.


# <lo-sample/> LV.TST.1990.11.3

Doti $7$ vektori. Katru $3$ vektoru summas garums vienāds ar $4$ pārējo vektoru summas garumu. Pierādīt, ka visu vektoru summa ir nulles vektors.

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

Apzīmējam vektorus ar $\vec{a}_1,\vec{a}_2,\ldots,\vec{a}_7$ un $\vec{A}_i=\vec{a}_i+\vec{a}_{i+1}+\vec{a}_{i+2}$ (numurēšana turpinās pa ciklu). Visu vektoru summu apzīmējam ar $\vec{A}$.

Pēc dotā $\left|\vec{A}_i\right|=\left|\vec{A}-\vec{A}_i\right|$, $i=1,2,\ldots,7$. Ceļot šīs vienādības skalārajā kvadrātā un saskaitot, iegūstam

$$
\sum \left|\vec{A}_i\right|^2
=
7\cdot \vec{A}^{\,2}
-
2\cdot \left(\vec{A},\sum \vec{A}_i\right)
+
\sum \left|\vec{A}_i\right|^2,
$$

$$
2\cdot \left(\vec{A},\sum \vec{A}_i\right)=7\cdot \vec{A}^{\,2}.
$$

Tā kā $\sum \vec{A}_i=3\vec{A}$, tad iegūstam

$$
6\cdot \vec{A}^{\,2}=7\cdot \vec{A}^{\,2}
\Rightarrow
\vec{A}^{\,2}=0
\Rightarrow
\vec{A}=\vec{0},
$$

kas arī bija jāpierāda.


# <lo-sample/> LV.TST.1990.11.4

Dots, ka $x^2+y^2+z^2=2$. Pierādīt, ka $x+y+z\le xyz+2$.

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

Pārveidojot, iegūstam, ka

$$
4\left(4-(x+y+z-xyz)^2\right)=(2-2yz)(2-2xz)(2-2xy)+4x^2y^2z^2.
$$

No nevienādības

$$
2-2yz=x^2+y^2+z^2-2yz=x^2+(y-z)^2\ge 0
$$

un analoģiskām $2-2xz\ge 0$, $2-2xy\ge 0$ seko, ka

$$
4-((x+y+z)-xyz)^2\ge 0
\Rightarrow
x+y+z-xyz\le 2,
$$

kas arī bija jāpierāda.


# <lo-sample/> LV.TST.1990.11.5

Telpā atzīmēti $n$ punkti, $n\ge 4$. Nekādi $4$ no tiem neatrodas vienā plaknē. Daži no tiem savienoti ar taisnes nogriežņiem. Zināms, ka ir spēkā šāda īpašība: lai kādus $4$ atzīmētos punktus mēs izvēlētos, starp tiem var atrast $3$ punktus, kas visi savā starpā savienoti ar nogriežņiem. Kāds var būt mazākais kopējais nogriežņu skaits?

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

Pierādīsim, ka minimālais šķautņu skaits apskatāmajā grafā ir

$$
C_{n-1}^2=\frac{(n-1)(n-2)}{2}.
$$

Kā šāda grafa piemēru var ņemt grafu, kurā $n-1$ virsotne savienotas katra ar katru, bet viena ir izolēta.

Pierādīsim, ka grafā jābūt vismaz $\frac{(n-1)(n-2)}{2}$ šķautnēm.

Aplūkosim divas virsotnes $A$ un $B$, kas nav savienotas ar šķautni. Tad pārējām virsotnēm jābūt savienotām katrai ar katru. Ja $C$ un $D$ nebūtu savienotas, tad punkti $A$, $B$, $C$, $D$ veidotu konfigurāciju, kas ir pretrunā ar uzdevuma nosacījumiem.

Tagad aplūkosim patvaļīgu punktu $C$ (atšķirīgu no $A$ un $B$). Tam noteikti jābūt savienotam ar $A$ vai $B$, citādi konfigurācija $A$, $B$, $C$, $D$ ($D$ – patvaļīgs punkts) ir pretrunīga. Tātad vēl jābūt vismaz $n-2$ šķautnēm.

Kopā iegūstam $C_{n-2}^2+(n-2)=\frac{(n-1)(n-2)}{2}$ šķautnes. Prasītais pierādīts.


# <lo-sample/> LV.TST.1990.12.1

Funkcija $f(x)$ definēta pozitīviem $x$, un tās vērtības ir pozitīvi skaitļi. Zināms, ka, ja $a$, $b$ un $c$ ir trijstūra malu garumi, tad $f(a)$, $f(b)$, $f(c)$ arī ir kaut kāda trijstūra malu garumi. Pierādīt, ka eksistē tādi pozitīvi skaitļi $A$ un $B$, ka katram $x$ pastāv nevienādība

$$f(x)\le Ax+B$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka $0<x<2$. Eksistē trijstūris ar malu garumiem $1$, $1$, $x$. Tāpēc eksistē trijstūris ar malu garumiem $f(1)$, $f(1)$, $f(x)$. Tātad
$$
f(x)<2f(1).
$$
Ar līdzīgiem spriedumiem, izmantojot matemātisko indukciju, pierādām, ka naturāliem $n\ge 2$
$$
f(n)\le (n-1)f(2).
$$
Izmantojot trijstūri ar malām $x$, $[x]$, $1$ prasīto novērtējumu iegūst skaitļiem $x$, kas nav veseli.


# <lo-sample/> LV.TST.1990.12.2

Plaknē doti $n$ punkti, $n\ge 3$. Atrodam visus attālumus starp diviem no tiem. Pierādīt, ka mazākā iegūtā vērtība nav sastopama vairāk nekā $3n-6$ reizes.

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

Apskatīsim grafu, kura virsotnes ir dotie punkti, bet taisnas šķautnes novilktas starp tiem punktiem, starp kuriem attālums ir minimālais.

Šīm šķautnēm nav citu kopīgu punktu, izņemot galapunktus. Citādi atrastos nesavienoti punkti ar mazāku attālumu. Veidojas plakans grafs ar $n$ virsotnēm, $s$ šķautnēm, $a$ apgabaliem un $k$ komponentēm. Novilksim vēl $k-1$ papildšķautnes, kas savieno atšķirīgās komponentes; izveidojas viena komponente, bet jauni apgabali neveidojas. Pēc Eilera formulas plakanam grafam
$$
n-s-(k-1)+a=2,
$$
tātad $s\le n+a-2$.

Katram apgabalam ir vismaz $3$ šķautnes, un katra šķautne pieder diviem apgabaliem, tātad $3a\le 2s$; no šejienes
$$
s\le n+\frac{2}{3}s-2 \text{ un } s\le 3(n-2),
$$
ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1990.12.3

Vai eksistē tāda punktu kopa telpā, ka katra plakne satur tikai galīgu skaitu punktu (vismaz vienu) no šīs kopas?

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

Apskatām Dekarta koordinātu telpā līniju, kuras parametriskais vienādojums ir
$$
x=t,\quad y=t^3,\quad z=t^5.
$$
Plakne, kuras vienādojums ir

$$Ax+By+Cz+D=0,$$

krusto šo līniju punktos, kuru parametru $t$ var atrast no vienādojuma

$$At+Bt^3+Ct^5+D=0.$$

Tā kā vismaz viens no skaitļiem $A$, $B$, $C$ nav $0$, tad vienādojuma pakāpe ir nepāra skaitlis, kas nepārsniedz $5$. Tātad vienādojumam ir vismaz $1$ un ne vairāk kā $5$ atrisinājumi.


# <lo-sample/> LV.TST.1990.12.4

Kvadrāts sastāv no $n\times n$ rūtiņām un izkrāsots šaha galdiņa kārtībā. Ar vienu gājienu atļauts mainīt krāsu uz pretējo jebkurās $4$ rūtiņās, kuras var pārklāt ar 40.3. zīmējumā attēloto figūru. Vai, daudzkārt atkārtojot šādus gājienus, var iegūt sākotnējam krāsojumam pretēju krāsojumu $(n\ge 10)$?

![](LV.TST.1990.12.4.png){ width=100px }

40.3. zīm.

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

Ja $n$ ir nepāra skaitlis, tad kvadrātam ir nepāra skaits rūtiņu. Katrā gājienā tiek izmainīts pāra skaits rūtiņu, tātad pēc jebkāda skaita gājienu būs izmainīta krāsa pāra skaitam rūtiņu, un visu kvadrātu pārkrāsot nevarēs.

Ja $n$ ir pāra skaitlis, tad to izdarīt var. Zīmējumā parādīts kā, izmantojot trīs pārkrāsošanas, var pārkrāsot tieši divas blakusrūtiņas. Sadalot kvadrātu šādos blakusrūtiņu pāros, varam pārkrāsot visu kvadrātu.

![](LV.TST.1990.12.4A.png){ width=250px }

40.10. zīm.


# <lo-sample/> LV.TST.1990.12.5

$A$ ir bezgalīga naturālu skaitļu kopa. Katrs $A$ elements ir ne vairāk kā $1990$ dažādu pirmskaitļu reizinājums. Pierādīt, ka eksistē tāds skaitlis $p$ un tāda kopas $A$ bezgalīga apakškopa $B$, ka katru divu dažādu $B$ elementu lielākais kopīgais dalītājs ir $p$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim ar matemātisko indukciju līdzīgu apgalvojumu, kur $1990$ aizstāts ar $k$. Ja $k=1$, visi $A$ skaitļi ir pirmskaitļi; tātad var ņemt $B=A$ un $p=1$.

Pieņemsim, ka apgalvojums pareizs visiem $k<n$, un pierādīsim, ka tas izpildās, ja $k=n$.

Aplūkosim divus gadījumus.

**(A)** Eksistē tāds naturāls skaitlis $a$, ka $a>1$ un $a$ ir bezgalīgi daudzu kopas $A$ elementu dalītājs; apzīmēsim šo elementu veidoto $A$ apakškopu ar $A_1$. Izveidojam kopu

$$\overline{A}=\left\{\frac{x}{a}\ \middle|\ x\in A_1\right\}.$$

Tad $\overline{A}$ ir bezgalīga, un katrs $\overline{A}$ elements ir ne vairāk kā $n-1$ pirmskaitļu reizinājums (jo $a$ satur vismaz vienu pirmskaitli kā reizinātāju). No $\overline{A}$ izvēlamies apakškopu $\overline{B}$ un skaitli $\overline{p}$, kam izpildās uzdevuma nosacījumi; tad kopa $B=\{x\cdot a\mid x\in \overline{B}\}$ un $p=\overline{p}\cdot a$ der par meklējamiem.

**(B)** Katram naturālam $a$ eksistē tikai galīgs daudzums tādu $A$ elementu, kas dalās ar $a$. Ņemam patvaļīgu $a_1\in A$. Ir tikai galīgs skaits $A$ elementu, kas dalās ar kādu no $a_1$ pirmreizinātājiem. Atrodam tādu $a_2$, kas ne ar vienu no tiem nedalās. Pēc tam atrodam tādu $a_3$, kas nedalās ne ar vienu no $a_1$ un $a_2$ pirmreizinātājiem, utt. Iegūstam bezgalīgu kopas $A$ elementu virkni $a_1,a_2,a_3,\ldots$. Šīs virknes elementi veido kopu $B$, kurā jebkuru divu elementu lielākais kopīgais dalītājs ir $1$. Apgalvojums pierādīts.
