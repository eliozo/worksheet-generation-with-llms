# <lo-sample/> LV.NOL.1978.8.1

Divu trijstūru laukumi ir $50\ \mathrm{cm}^2$ katrs. Pirmā trijstūra pamats ir par $10\ \mathrm{cm}$ garāks nekā otrā trijstūra pamats. Kādās robežās atrodas pirmā trijstūra pamata garums, ja zināms, ka abu trijstūru augstumu garumu starpība nav mazāka kā $\frac{5}{6}\ \mathrm{cm}$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzdevuma noteikumus var pierakstīt sistēmas veidā

$$
\begin{cases}
a_1-a_2=10,\\
h_2-h_1 \ge \frac{5}{6}.
\end{cases}
$$

Izmantojot sakarības

$$
h_2=\frac{100}{a_2}, \quad h_1=\frac{100}{a_1}, \quad a_2=a_1-10,
$$

iegūstam nevienādību

$$
\frac{100}{a_1-10}-\frac{100}{a_1} \ge \frac{5}{6}.
$$

To pārveidojam formā

$$
a_1^2-10a_1-1200 \le 0.
$$

Nevienādības atrisinājums $a_1 \in [-30;40]$.

Tā kā $a_1$ un $a_2=a_1-10$ ir pozitīvi skaitļi, tad pirmā trijstūra pamata garums atrodas robežās

$$
10<a_1\le 40.
$$


# <lo-sample/> LV.NOL.1978.8.2

Trīs skaitļi veido ģeometrisko progresiju. Ja otro skaitli palielina par divi, tad skaitļi veido aritmētisko progresiju, bet, ja vēl trešo skaitli palielina par deviņi, tad skaitļi veido ģeometrisko progresiju. Atrast sākuma dotos skaitļus.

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

Apzīmēsim dotos skaitļus ar $x$, $y$, $z$. Uzdevuma nosacījumus pierakstām vienādojumu sistēmas veidā.

$$
\begin{cases}
xz=y^2,\\
x+z=2(y+2),\\
x(z+9)=(y+2)^2.
\end{cases}
$$

Atņemot no trešā vienādojuma pirmo, iegūstam

$$
9x=4y+4.
$$

Kopā ar otro vienādojumu tie veido lineāru vienādojumu sistēmu, kuru risinot iegūstam

$$
\begin{cases}
x=\frac{4}{9}y+\frac{4}{9},\\
z=\frac{14}{9}y+\frac{32}{9}.
\end{cases}
$$

Ievietojot $x$ un $z$ vērtības vienādojumā $xz=y^2$, pēc pārveidojumiem iegūstam kvadrātvienādojumu

$$
25y^2-184y-128=0.
$$

To atrisinot iegūstam atbildes $y_1=8$, $y_2=-\frac{16}{25}$.

Atbilde: meklētie trīs skaitļi ir $4$, $8$, $16$ vai $\frac{4}{25}$, $-\frac{16}{25}$, $\frac{64}{25}$.


# <lo-sample/> LV.NOL.1978.8.3

Divas riņķa līnijas, kuru rādiusu garumi ir $13\ \mathrm{cm}$ un $14\ \mathrm{cm}$, krustojas, un attālums starp to centriem ir $15\ \mathrm{cm}$. Aprēķināt abu riņķa līniju kopējās hordas garumu.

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

Riņķa līniju centrus apzīmēsim ar $O_1$ un $O_2$, riņķa līniju krustpunktus ar $A$ un $B$. Riņķa līniju kopējā horda ir nogrieznis $AB$, kura garums ir divkāršots trijstūra $O_1AO_2$ augstums pret malu $O_1O_2$.

Trijstūra $O_1AO_2$ malu garumi ir $13\ \mathrm{cm}$, $14\ \mathrm{cm}$ un $15\ \mathrm{cm}$. Tā laukumu aprēķina pēc Hērona formulas:

$$
S=\sqrt{21\cdot 8\cdot 7\cdot 6}=84.
$$

Tātad augstums pret malu $O_1O_2$ ir

$$
h=\frac{2S}{O_1O_2}=\frac{168}{15},
$$

un

$$
AB=2h=\frac{336}{15}=\frac{112}{5}\ \mathrm{cm}.
$$


# <lo-sample/> LV.NOL.1978.8.4

Dots, ka $a+b+c<0$ un vienādojumam $ax^2+bx+c=0$ nav sakņu. Noteikt $c$ zīmi.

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

Apzīmēsim kvadrāttrinomu $ax^2+bx+c$ ar $f(x)$. Tad

$$
\begin{aligned}
a+b+c&=f(1),\\
c&=f(0).
\end{aligned}
$$

Tā kā $f(1)<0$ un kvadrātvienādojumam $f(x)=0$ nav atrisinājuma, tad pie visām $x$ vērtībām $f(x)$ vērtības ir negatīvas.  
Līdz ar to $c=f(0)<0$.


# <lo-sample/> LV.NOL.1978.8.5

Vai kvadrātisku papīra loksni ar izmēriem $3\times 3$ var salocīt tādā veidā, lai tā apsegtu visu virsmu kubam, kura šķautnes garums ir $1$ (pieļaujot, ka dažās vietās papīrs gulstas vairākās kārtās)? Papīru nedrīkst ieplēst vai saplēst vairākās daļās.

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

Jā, var. Ja kubu uz papīra loksnes novieto tā, kā parādīts 28.1. zīmējumā.

![](LV.NOL.1978.8.5A.png){ width=100px }

28.1. zīm.

Tālāk papīru aplokam ap kubu. Skaitliski aprēķini parāda, ka tiks noklāta arī kuba augšējā skaldne.


# <lo-sample/> LV.NOL.1978.9.1

Pierādīt šādu apgalvojumu: ja $n$ ir naturāls skaitlis, tad $n^3+(n+1)^3+(n+2)^3$ dalās ar $9$.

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

Apgalvojumu pierāda ar matemātisko indukciju. Apzīmēsim doto izteiksmi ar $f(n)$.

Bāze. Ja $n=1$, tad $f(1)=36$ dalās ar $9$.

Induktīvā pāreja. Pieņemam, ka $f(n)$ dalās ar $9$.

Tad $f(n+1)=f(n)+(n+3)^3-n^3$; mums jāpierāda, ka $(n+3)^3-n^3=9(n^2+3n+3)$ dalās ar $9$.


# <lo-sample/> LV.NOL.1978.9.2

Pilsētā ielas iet ziemeļu – dienvidu un austrumu – rietumu virzienos. Cik dažādu īsāko ceļu pa pilsētas ielām savieno ielu krustojumu, kas atrodas $5$ kvartālus uz ziemeļiem un $5$ kvartālus uz rietumiem no dotā?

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

Katrs īsākais ceļš sastāv no $5$ vertikāliem un $5$ horizontāliem posmiem (no krustojuma līdz krustojumam). Šo ceļu var aprakstīt kā $10$ burtu virkni, kura satur piecus burtus $v$ un piecus burtus $h$.

Tātad mums virknē no $10$ burtiem jāizvēlas $5$ vietas, kurās ierakstīti burti $v$ (pārējie būs $h$). To var izdarīt $C_{10}^{5}=\frac{10!}{5!5!}=252$ veidos.

Tātad kopējais īsāko ceļu skaits ir $252$.


# <lo-sample/> LV.NOL.1978.9.3

Skaitļu virkne $(x_n)$ definēta ar vispārīgā locekļa formulu $x_n=\frac{2n^2+n+1}{n^2+3n+1}$. Pierādīt, ka tās robeža ir $2$, lietojot

**(A)** teorēmas par summas, dalījuma utt. robežu,

**(B)** robežas definīciju un nelietojot teorēmas par summas, dalījuma utt. robežu.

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

**(A)** Izdalot $x_n$ saucēju un skaitītāju ar $n^2$, iegūstam

$$
\lim_{n\to\infty} x_n=\lim_{n\to\infty}\frac{2+\frac{1}{n}+\frac{1}{n^2}}{1+\frac{3}{n}+\frac{1}{n^2}}=\frac{2+0+0}{1+0+0}=2.
$$

**(B)**

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.1978.9.4

Trīs vienādas riņķa līnijas krustojas vienā punktā. Jebkuru divu riņķa līniju otrs krustpunkts un trešās riņķa līnijas centrs nosaka taisni. Pierādīt, ka šīs trīs taisnes krustojas vienā punktā.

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

Apzīmēsim riņķa līniju kopīgo krustpunktu ar $O$, to centrus ar $O_1,O_2,O_3$, bet otros krustpunktus ar $A_1,A_2,A_3$ (skat. 28.2. zīm.).

![](LV.NOL.1978.9.4A.png){ width=200px }

28.2. zīm.

Veidojas sešstūris, kas sadalās trīs rombos, ar vienāda garuma malām. No šejienes seko, ka $A_1A_3O_1O_3$ ir paralelograms ($O_3A_1$ vienāds un paralēls $O_1A_3$).

No šejienes seko, ka $O_1A_1$ un $O_2A_2$ krustojoties dalās uz pusēm. To pašu var teikt arī par abiem pārējiem aplūkojamo nogriežņu pāriem.

Tātad visi aplūkojamie nogriežņi krustojas punktā, kas ir visu šo nogriežņu viduspunkts.


# <lo-sample/> LV.NOL.1978.9.5

Dotas divas plaknes $P$ un $Q$, kas šķeļas pa taisni $t$. Plaknē $P$ doti punkti $A$ un $C$, plaknē $Q$ — punkts $B$; punkti $A$, $B$, $C$ nepieder pie taisnes $t$. Ar cirkuļa un lineāla palīdzību konstruēt plaknē $Q$ punktu $D$ tā, lai četri punkti $A$, $B$, $C$, $D$ būtu trapeces virsotnes ($AB \parallel CD$). Konstrukcijas drīkst izdarīt tikai plaknēs $P$ un $Q$ un nekādās citās plaknēs; konstrukcijās drīkst izmantot taisni $t$. Attālums starp punktiem drīkst ar cirkuļa palīdzību pārnest no vienas no plaknēm $P$ vai $Q$ uz otru plakni.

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

Punktu $D$ konstruē izmantojot faktu, ka punkts $D$ ir punkta $C$ paralēlā projekcija plaknē, kuras virzienu nosaka taisne $AB$.


# <lo-sample/> LV.NOL.1978.10.1

Atrast četrciparu skaitli, kas dalās ar $7$ un ir izsakāms kā kāda naturāla skaitļa kvadrāta un kuba summa.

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

Tāds, piemēram, ir skaitlis $13^2+13^3=2366$.


# <lo-sample/> LV.NOL.1978.10.2

Pārveidot par reizinājumu izteiksmi $2+\cos \alpha+\sqrt{3}\sin \alpha$.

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

Atbilde: $\sin\left(\alpha+\frac{2\pi}{3}\right)\cdot\cos\left(\alpha-\frac{\pi}{3}\right)$.


# <lo-sample/> LV.NOL.1978.10.3

Kādam jābūt skaitlim $a$, lai taisne $y=4-x$ būtu parabolas $y=ax-x^2$ pieskare?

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

Ja taisne pieskaras parabolai, tad tām ir tieši viens kopīgs punkts; tas nozīmē, ka vienādojumam
$$
4-x=a\cdot x-x^2 \Longleftrightarrow x^2-(a+1)\cdot x+4=0
$$
jābūt tieši vienai saknei. Tātad
$$
D=a^2+2\cdot a-15=0.
$$
Atbilde: $a\in\{-5;3\}$.


# <lo-sample/> LV.NOL.1978.10.4

Doti skaitļi $a$, $b$, $c$, $d$, $e$, $f$, $g$, $h$. Pierādīt, ka vismaz viens no skaitļiem $ac+bd$, $ae+bf$, $ag+bh$, $ce+df$, $cg+dh$, $eg+fh$ nav negatīvs.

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

Aplūkosim $4$ vektorus
$$
v_1=(a,b),\ v_2=(c,d),\ v_3=(e,f),\ v_4=(g,h).
$$
Aplūkojamie $6$ skaitļi ir visu iespējamo $4$ vektoru pāru skalārie reizinājumi.

Vismaz viens no leņķiem starp $4$ vektoriem nepārsniedz $90^{\circ}$. Šo vektoru skalārais reizinājums ir nenegatīvs; tātad atbilstošais skaitlis arī nav negatīvs.


# <lo-sample/> LV.NOL.1978.10.5

Dotas divas plaknes $P$ un $Q$, kas šķeļas pa taisni $t$. Plaknē $P$ doti punkti $A$ un $C$, plaknē $Q$ — punkts $B$; punkti $A$, $B$, $C$ nepieder pie taisnes $t$. Ar cirkuļa un lineāla palīdzību konstruēt plaknē $Q$ punktu $D$ tā, lai četri punkti $A$, $B$, $C$, $D$ būtu trapeces virsotnes ($AB \parallel CD$). Konstrukcijas drīkst izdarīt tikai plaknēs $P$ un $Q$ un nekādās citās plaknēs; konstrukcijās drīkst izmantot taisni $t$. Attālums starp punktiem drīkst ar cirkuļa palīdzību pārnest no vienas no plaknēm $P$ vai $Q$ uz otru plakni.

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

Punktus $B$ un $C$ atrod uz taisnēm, kas iet atbilstoši caur punktiem $A$ un $D$ paralēli taisnei $c$.


# <lo-sample/> LV.NOL.1978.11.1

Atrisināt nevienādību

$$8\sin^6 x+3\cos 2x+2\cos 4x+1>0.$$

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

Apzīmēsim $y=\sin^2 x$. Tad

$$\cos 2x=1-2y,\qquad \cos 4x=1-8y+8y^2.$$

Tāpēc

$$
\begin{aligned}
8\sin^6 x+3\cos 2x+2\cos 4x+1
&=8y^3+3(1-2y)+2(1-8y+8y^2)+1\\
&=8y^3+16y^2-22y+6\\
&=2(2y-1)^2(y+3).
\end{aligned}
$$

Tā kā $y=\sin^2 x\ge 0$, tad $y+3>0$. Tātad izteiksme ir pozitīva visiem $x$, izņemot gadījumus, kad

$$2\sin^2 x-1=0.$$

Tāpēc nevienādības atrisinājumi ir visi $x$, kuriem

$$\sin^2 x\ne \frac12,$$

jeb

$$x\ne \frac{\pi}{4}+\frac{k\pi}{2},\quad k\in\mathbb Z.$$


# <lo-sample/> LV.NOL.1978.11.2

Dotas divas koncentriskas riņķa līnijas. Iekšējā riņķa līnijā ievilkts kvadrāts. Uz ārējās riņķa līnijas ņemts punkts $M$ un savienots ar visām kvadrāta virsotnēm. Pierādīt, ka iegūto četru nogriežņu garumu kvadrātu summa nav atkarīga no punkta $M$ stāvokļa uz ārējās riņķa līnijas.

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

Izmantosim šādu faktu: ja $M$ ir trijstūra $\triangle ABC$ malas $BC$ viduspunkts, tad

$$
AB^2+AC^2=2\cdot AM^2+2\cdot MB^2.
$$

Pierādījums seko no kosinusu teorēmas.

Apzīmēsim mazās riņķa līnijas rādiusu ar $r$, lielās — ar $R$, riņķu kopīgo centru ar $O$, kvadrāta virsotnes ar $A,B,C,D$. Tad

$$
\begin{aligned}
MA^2+MC^2+MB^2+MD^2&=\\
(2\cdot MO^2+2\cdot AO^2)+(2\cdot MO^2+2\cdot BO^2)&=\\
(2\cdot R^2+2\cdot r^2)+(2\cdot R^2+2\cdot r^2)&=4\cdot R^2+4\cdot r^2.
\end{aligned}
$$

Redzam, ka šis lielums nav atkarīgs no punkta $M$ izvietojuma uz lielās riņķa līnijas.


# <lo-sample/> LV.NOL.1978.11.3

**(A)** Dots, ka $n>7$ ir naturāls skaitlis. Pierādīt, ka eksistē daudzskaldnis ar $n$ šķautnēm.

**(B)** Noskaidrot, vai eksistē daudzskaldnis ar $7$ šķautnēm.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Četrstūra piramīdai ir $8$ šķautnes; piecstūra piramīdai ir $10$ šķautnes; savienojot ar pamatiem divas trijstūra piramīdas, iegūstam daudzskaldni ar $9$ šķautnēm.

Parādīsim, kā daudzskaldnim, kam ir vismaz viena skaldne ir trijstūris, šķautņu skaitu palielināt par $3$. Lai to izdarītu, pievienosim daudzskaldnim trijstūra piramīdu, kuras pamats sakrīt ar dotā daudzskaldņa skaldni — trijstūri.

Skaidrs, ka tādā veidā no sākotnējiem daudzskaldņiem ar $8$, $9$, $10$ šķautnēm pakāpeniski varam iegūt daudzskaldni ar patvaļīgu šķautņu skaitu $n>7$.

**(B)** Daudzskaldnis ar $7$ šķautnēm neeksistē. Ja daudzskaldnim ir $4$ virsotnes, tā ir trijstūra piramīda, kurai ir $6$ šķautnes. Ja tam ir vismaz $5$ virsotnes, tad, ņemot vērā, ka no katras virsotnes iziet vismaz $3$ šķautnes, tā kopējais šķautņu skaits ir ne mazāks par $\frac{5\cdot 3}{2}>7$.


# <lo-sample/> LV.NOL.1978.11.4

Pierādīt nevienādību

$$2^{n-1}\cdot n!\leq n^n,$$

ja $n$ – naturāls skaitlis.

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

Uzrakstīsim nevienādību starp vidējo aritmētisko skaitļiem $1$, $2$, $3$, ..., $n$.

$$
\sqrt[n]{1\cdot 2\cdots n}\le \frac{1+2+\cdots n}{n}\Leftrightarrow
$$

$$
\sqrt[n]{n!}\le \frac{n\cdot(n+1)}{2n}\Leftrightarrow \sqrt[n]{n!}\le \frac{(n+1)}{2}\Leftrightarrow
$$

$$
2^n\cdot n!\le (n+1)^n\Leftrightarrow 2^n\cdot(n+1)!\le (n+1)^{n+1}.
$$

Tagad atliek ievietot $n$ vietā $(n-1)$, un prasītā nevienādība iegūta.


# <lo-sample/> LV.NOL.1978.11.5

$A$ un $B$ spēlē šādu spēli. $B$ iedomājas $16$ dažādus skaitļus $x_1, x_2, x_3,\ldots,x_{16}$. $A$ uzdod viņam jautājumus: "Vai taisnība, ka $x_i < x_j$?" un pēc katra jautājuma saņem atbildi "jā" vai "nē".

**(A)** Kāds ir mazākais jautājumu skaits, kas jāuzstāda spēlētājam $A$, lai noteikti uzzinātu, kurš no $B$ iedomātajiem skaitļiem ir vislielākais? Kā to izdarīt?

**(B)** Kāds ir mazākais jautājumu skaits, kas jāuzstāda spēlētājam $A$, lai noteikti varētu uzzināt gan to, kurš no $B$ iedomātajiem skaitļiem ir vislielākais, gan to, kurš ir otrais lielākais? Kā to izdarīt?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal,QTY_ConstructProcedure
* _questionType:B: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Mazākais jautājumu skaits ir $15$. To var izdarīt, piemēram, sarīkojot "olimpisko turnīru": vispirms sadalīt skaitļus $8$ pāros un ar $8$ jautājumiem noskaidrot $8$ lielākos; pēc tam sadalīt tos $4$ pāros un noskaidrot $4$ lielākos, utt, līdz paliks pēdējais skaitlis, kurš noteikti būs lielākais, jo visi pārējie kādā no salīdzināšanām ir bijuši mazāki par kādu citu skaitli.

Ar mazāku skaitu salīdzināšanu nepietiek, jo, kamēr skaitlis kādā no salīdzināšanām nav izrādījies mazāks par otru, nevar apgalvot, ka tas nav lielākais no visiem skaitļiem. Katrā salīdzināšanā no pretendentiem uz lielākā skaitļa lomu izkrīt $1$ skaitlis; tātad lai izkristu $15$ skaitļi vajag vismaz $15$ salīdzināšanas.

**(B)** Mazākais jautājumu skaits ir $18$.

To var izdarīt, rīkojot to pašu "olimpisko turnīru". Ar $15$ salīdzināšanām noskaidro lielāko skaitli. Šis skaitlis turnīra gaitā ir tieši salīdzināts ar $4$ skaitļiem. Otrais lielākais skaitlis var būt tikai viens no šiem $4$ skaitļiem, jo visi pārējie ir zaudējuši kādam skaitlim, kas nav lielākais. Tāpēc no šiem $4$ skaitļiem vēl ar $3$ salīdzināšanām noskaidro lielāko. Tas arī būs otrais lielākais no visiem $16$ skaitļiem.

Tātad pietiek ar

$$15+3=18$$

jautājumiem. Mazāk nepietiek: lai atrastu lielāko, vajag vismaz $15$ salīdzināšanas, bet skaitlim, kas izrādās lielākais, jābūt salīdzinātam vismaz ar $4$ citiem skaitļiem; pretējā gadījumā uz otrā lielākā skaitļa lomu paliktu vairāk nekā $4$ iespējamie pretendenti, kurus nevarētu atšķirt ar mazāku salīdzināšanu skaitu.
