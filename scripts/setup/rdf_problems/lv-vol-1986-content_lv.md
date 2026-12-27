# <lo-sample/> LV.VOL.1986.8.1

Dots ka $A$ un $B$ ir divi naturāli trīsciparu skaitļi. To summa $A+B$ dalās ar $37$. Pierādīt, ka sešciparu skaitlis, ko iegūst, uzrakstot $A$ un $B$ vienu otram galā, arī dalās ar $37$.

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

Ja skaitlim $A$ galā pieraksta skaitli $B$, iegūstam skaitli
$\overline{AB}=1000A+B=999A+(A+B)$.

Tā kā $999$ dalās ar $37$ un $A+B$ arī dalās ar $37$, tad $\overline{AB}$ dalās ar $37$.


# <lo-sample/> LV.VOL.1986.8.2

**(A)** Atrast kaut vienu komplektu tādu veselu skaitļu $a$, $b$, $c$ un $d$, ka $24^a \cdot 25^b \cdot 27^c \cdot 30^d=1$.

**(B)** Atrast divus dažādus tādus komplektus.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vienādību pārveidojam formā

$$2^{3a+d}\cdot 3^{a+3c+d}\cdot 5^{2b+d}=1.$$

Redzam, ka jāatrod tādi veseli skaitļi $a$, $b$, $c$, $d$, kuriem izpildās vienādības

$$
\begin{cases}
3a+d=0,\\
a+3c+d=0,\\
2b+d=0.
\end{cases}
$$

Atrisinot šo vienādojumu sistēmu, iegūstam bezgalīgu atrisinājumu sistēmu
$a=-6k$, $b=-9k$, $c=-4k$, $d=18k$.

Tātad, piemēram, der $k=1$: $a=-6$, $b=-9$, $c=-4$, $d=18$. Divus dažādus komplektus iegūstam, piemēram, ņemot $k=1$ un $k=2$.


# <lo-sample/> LV.VOL.1986.8.3

Dots, ka $(x+y)^2=(x+1)(y-1)$. Atrast $x$ un $y$. (Jāatrod visas iespējas un jāpierāda, ka citu bez atrastajām nav.)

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

Pārveidojam vienādību par kvadrātvienādojumu attiecībā pret $x$:

$$x^2+(y+1)x+(y^2-y+1)=0.$$

Tā diskriminants $D=-3(y-1)^2\leq 0$. Tā kā $x$ – reāls skaitlis, tad jābūt $D=0$, tātad $y=1$. No šejienes $x=-1$.

Tātad vienīgā iespēja ir $x=-1$, $y=1$.


# <lo-sample/> LV.VOL.1986.8.4

Pierādīt, ka katru izliektu daudzstūri var sagriezt tādos četrstūros, ap katru no kuriem var apvilkt riņķa līniju.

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

Vispirms sagriezīsim daudzstūri trijstūros.

Savienosim trijstūrī ievilktās riņķa līnijas centru ar tās pieskaršanās punktiem. Trijstūris tiek sagriezts trijos četrstūros. Katram no šiem četrstūriem divi pretējie leņķi ir taisni; tātad ap katru no tiem var apvilkt riņķa līniju.


# <lo-sample/> LV.VOL.1986.8.5

Figūra $A$ uzzīmēta uz rūtiņu lapas, un tās kontūra iet pa rūtiņu līnijām. Figūrai $A$ piemīt šāda īpašība: lai kuru vienu rūtiņu no tās izgrieztu, atlikumu var sagriezt “stūrīšos”, kas parādīti 36.1.zīmējumā (tie var būt novietoti arī citādi). Figūra $B$ iegūta no figūras $A$, palielinot to divas reizes; $B$ kontūra arī iet pa rūtiņu līnijām. Pierādīt, ka arī figūrai $B$ piemīt iepriekš minētā īpašība.

![](LV.VOL.1986.8.5.png){ width=100px }

36.1.zīm.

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

Varam uzskatīt, ka figūra $B$ iegūta no figūras $A$, vispirms katru rūtiņu sagriežot četrās mazākās rūtiņās un pēc tam to palielinot divas reizes. Pieņemsim, ka no $B$ izgriezta $1$ rūtiņa. Tā izgriezta no kāda $2\times2$-rūtiņu kvadrāta. Atlikusī šī kvadrāta daļa veido “stūrīti”. Izgriežam to no $B$. Atlikusī $B$ daļa sastāv no $2\times2$-rūtiņu kvadrātiem, kas savā starpā izvietoti tāpat kā rūtiņas figūrā $A$, no kuras izgriezta viena rūtiņa. Tāpēc atlikušo $B$ daļu var sagriezt “divreiz palielinātos stūrīšos”, katru no kuriem var sagriezt parastajos stūrīšos (skat. 36.3. zīm.).

![](LV.VOL.1986.8.5A.png){ width=100px }

36.3. zīm.


# <lo-sample/> LV.VOL.1986.9.1

Uz kvadrāta malām un diagonālēm jāizvēlas virzieni, pārvēršot tās par vektoriem. Kāds var būt iegūto $6$ vektoru summas

**(A)** mazākais garums;

**(B)** lielākais garums?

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

Acīmredzot, visi virzienu izvēles varianti uz diagonālēm ir līdzvērtīgi. Uzskatīsim, ka izvēlēti vektori $\overrightarrow{AC}$, $\overrightarrow{DB}$. To summu var aizstāt ar $2\overrightarrow{AB}$. Virzienu izvēle uz $AB$ un $DC$ ietekmē summas vektora komponenti $AB$ virzienā, bet virzienu izvēle uz $AD$ un $BC$ – komponenti $AD$ virzienā. Ņemot vektorus $\overrightarrow{AB}$ un $\overrightarrow{DC}$, iegūstam pirmās komponentes maksimālo garumu $4a$. Otrās komponentes maksimālo garumu $2a$ iegūstam, ņemot vektorus $\overrightarrow{AD}$ un $\overrightarrow{BC}$. Tātad summas vektora lielākais garums ir $\sqrt{(4a)^2+(2a)^2}=2\sqrt{5}a$. Mazāko garumu – $0$ var iegūt, izvēloties vektorus $\overrightarrow{BA}$, $\overrightarrow{CD}$, $\overrightarrow{AD}$ un $\overrightarrow{CB}$.


# <lo-sample/> LV.VOL.1986.9.2

Skaitļu virkne $(x_n)$, $n=1;2;3;\ldots$ definēta šādi:

$$x_1=1,\quad x_2=2,\quad x_{n+2}=\frac{1}{2}(x_{n+1}+x_n),\ \text{ja } n\geq 1.$$

**(A)** Pierādīt, ka šī virkne ir ierobežota.

**(B)** Aprēķināt $\lim_{n\to\infty} x_n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ar matemātisko indukciju viegli pierādīt, ka visiem naturāliem $n$ izpildās nevienādība $1\le x_n\le 2$. Tātad virkne ir ierobežota.

**(B)** No dotās vienādības seko

$$x_{n+2}-x_{n+1}=\frac{1}{2}(x_n-x_{n+1}).$$

No šejienes iegūstam

$$x_2-x_1=1,\quad x_3-x_2=-\frac{1}{2},\quad x_4-x_3=\frac{1}{4},\ldots,\quad x_{n+2}-x_{n+1}=\frac{(-1)^n}{2^n}.$$

$$x_{n+2}=x_1+(x_2-x_1)+(x_3-x_2)+\cdots+(x_{n+2}-x_{n+1})=$$

$$1+\left(1-\frac{1}{2}+\frac{1}{4}-\frac{1}{8}+\cdots+\frac{(-1)^n}{2^n}\right).$$

Tā kā iekavās ierakstīta dilstošās ģeometriskās progresijas summa, tad

$$\lim_{n\to\infty}x_n=\lim_{n\to\infty}x_{n+2}=1+\frac{2}{3}=\frac{5}{3}.$$


# <lo-sample/> LV.VOL.1986.9.3

Dota trijstūra piramīda $ABCD$ un punkti $P$, $Q$, $R$ un $S$, kas ir attiecīgi šķautņu $AC$, $AB$, $BD$ un $CD$ iekšējie punkti. Taisnes $PR$ un $QS$ krustojas punktā $N$, bet taisnes $PS$ un $QR$ krustojas punktā $M$. Taisne $NM$ krusto plakni $ABC$ punktā $L$. Pierādīt, ka taisnes $AL$, $BP$ un $CQ$ krustojas vienā punktā.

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

Taisnes $QS$, $PR$, $LM$ krustojas vienā punktā. Izpildot centrālo projekciju ar centru punktā $D$ uz plakni $ABC$, tās attēlojas par taisnēm $QC$, $PB$ un $LA$. Tātad šīs taisnes arī krustojas vienā punktā.


# <lo-sample/> LV.VOL.1986.9.4

Funkcija $f(x)$ definēta visiem reāliem $x$, un visiem $x$ ir spēkā vienādība

$$f(x+1)\cdot f(x)+f(x+1)+1=0.$$

Pierādīt, ka $f(x)$ nevar būt nepārtraukta visos skaitļu ass punktos.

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

Pieņemsim pretējo, ka $f(x)$ ir nepārtraukta funkcija. No dotās vienādības seko, ka $f(x+1)\ne 0$. Tātad dotā funkcija ir vai nu visām $x$ vērtībām pozitīva, vai nu visām $x$ vērtībām negatīva. Pirmais gadījums ir pretrunā ar doto vienādību.

Aplūkosim otru gadījumu. No vienādības $f(x+1)=-\frac{1}{f(x)+1}$ un nevienādības $f(x+1)<0$ seko, ka $f(x)+1>0$. Tātad visiem $x$ izpildās $-1<f(x)<0$. Taču $f(x+1)=-1-f(x+1)f(x)<-1$. Iegūta pretruna.


# <lo-sample/> LV.VOL.1986.9.5

Starptautiskā konferencē piedalās $20$ valstu delegācijas. Katrā delegācijā ir prezidents un premjerministrs. Pirms konferences sākuma daži tās dalībnieki apmainījās ar rokasspiedieniem. Turklāt neviens prezidents nespieda roku savam premjerministram un nekādi divi cilvēki nesarokojās vairāk kā vienu reizi. Kad Smaragda pilsētas prezidents pajautāja visiem citiem konferences dalībniekiem, cik rokasspiedienu tie izdarījuši, visas saņemtās atbildes bija dažādas.

Cik rokasspiedienu izdarīja Smaragda pilsētas premjerministrs?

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

Konferencē piedalījās $40$ dalībnieki. Lielākais rokasspiedienu skaits, kāds varēja būt izdarīts, ir $38$. Smaragda pilsētas prezidents saņēma $39$ atšķirīgas atbildes, t.i., tika nosaukti visi skaitļi no $0$ līdz $38$.

Pieņemsim, ka valsts $A_1$ prezidents izdara $38$ rokasspiedienus. Tas nozīmē, ka visi pārējie dalībnieki, izņemot valsts $A_1$ premjerministru, ir izdarījuši vismaz $1$ rokasspiedienu. Tātad vienīgais cilvēks, kurš ir izdarījis $0$ rokasspiedienu, var būt tikai $A_1$ premjerministrs. Analoģiski spriežot, redzam, ka

valsts $A_2$ prezidents un premjerministrs izdarījuši $37$ un $1$ rokasspiedienu,

valsts $A_3$ prezidents un premjerministrs izdarījuši $36$ un $2$ rokasspiedienus,

valsts $A_4$ prezidents un premjerministrs izdarījuši $35$ un $3$ rokasspiedienus, …

valsts $A_{19}$ prezidents un premjerministrs izdarījuši $20$ un $18$ rokasspiedienus.

Bez pāra ir atlicis tikai Smaragda pilsētas premjerministrs, kurš, tātad, ir izdarījis $19$ rokasspiedienus.


# <lo-sample/> LV.VOL.1986.10.1

Atrisināt vienādojumu

$$\frac{\sin x}{\sin 2x}=\frac{\cos x}{\cos 2x}.$$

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

Vienādojums pārveidojas par

$$\frac{1}{2\cos x}=\frac{\cos x}{2\cos^2 x-1}$$

un tālāk par $0=1$. Tātad tam nav atrisinājumu.


# <lo-sample/> LV.VOL.1986.10.2

Trijstūra piramīdas visu šķautņu garumi ir $1$. Piramīda tiek šķelta ar plakni un šķēlumā iegūts četrstūris. Pierādīt, ka tā perimetrs nav mazāks par $2$.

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

Uzzīmēsim piramīdas skaldnes plaknē tā, kā parādīts 36.4. zīmējumā.

![](LV.VOL.1986.10.2A.png){ width=250px }

36.4. zīm.

Redzams, ka šķēluma $MLKN$ perimetrs $M_1L+LK+KN+NM_2\ge M_1M_2=2$.


# <lo-sample/> LV.VOL.1986.10.3

Dots trijstūris $ABC$. Ap katras malas viduspunktu kā centru konstruēta riņķa līnija, kuras diametrs vienāds ar pusi no attiecīgās malas garuma. Dots, ka katrām divām konstruētajām riņķa līnijām ir kopīgs punkts. Pierādīt, ka $ABC$ ir regulārs trijstūris.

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

Pieņemsim pretējo, ka $\triangle ABC$ nav regulārs trijstūris un $AB$ ir tā garākā mala. Tad $AB \ge AC$ un $AB \ge BC$, pie tam vismaz viena no nevienādībām ir stingra. Apskatīsim riņķa līnijas ar centriem $M$ un $N$ (tie ir attiecīgi malu $AC$ un $CB$ viduspunkti). Ja tām būtu kopīgs punkts $X$, tad no trijstūra nevienādības sekotu

$$
\frac{1}{2}AB=MN \le MX+XN=\frac{1}{4}(AC+BC)<\frac{1}{4}(AB+AB)=\frac{1}{2}AB.
$$

Iegūta pretruna. Tātad dotais trijstūris ir regulārs.


# <lo-sample/> LV.VOL.1986.10.4

Dota vienādojumu sistēma

$$
\begin{cases}
2^{bx}+(a+1)by^2=a^2,\\
(a-1)x^3+y^3=1,
\end{cases}
$$

kur $a$ un $b$ – parametri, bet $x$ un $y$ – mainīgie.

Kādas ir tās parametra $a$ vērtības, ar kurām sistēmai eksistē atrisinājums katrai parametra $b$ vērtībai?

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

Ja $b=0$, tad no pirmā vienādojuma iegūstam $a=\pm1$. Tātad jāaplūko tikai parametra $a$ vērtības $a=\pm1$.

Ja $a=1$, tad no otrā vienādojuma $y=1$, un pirmais vienādojums pārveidojas formā

$$
2^{bx}+2b=1.
$$

Tam nav atrisinājumu, piemēram, ja $b=1$. Tātad $a$ vērtība $1$ neder.

Ja $a=-1$, tad iegūstam vienādojumu sistēmu

$$
\begin{cases}
2^{bx}=1,\\
-2x^3+y^3=1,
\end{cases}
$$

kurai vienmēr eksistē atrisinājums $x=0$, $y=1$. Tātad vienīgā parametra $a$ vērtība, kurai izpildās uzdevuma nosacījumi, ir $a=-1$.


# <lo-sample/> LV.VOL.1986.10.5

Uz lapas rindā uzrakstīti naturāli skaitļi no $1$ līdz $1986$: $1\ 2\ 3\ \ldots\ 1985\ 1986$. Divi spēlētāji pēc kārtas ieraksta pa vienai “$+$”, “$-$” vai “$\times$” zīmei kādā brīvā vietā starp blakus uzrakstītajiem skaitļiem. Spēle beidzas, kad ierakstītas visas 1985 zīmes. Pierādīt, ka spēlētājs, kas izdara pirmo gājienu, var panākt, lai iegūtās izteiksmes vērtība būtu pāra skaitlis.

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

Pirmais spēlētājs pirmajā gājienā ieraksta reizināšanas zīmi starp $1$ un $2$. Veidojas $1985$ skaitļi (pamīšus iet pāra un nepāra skaitļi). Katram nepāra skaitlim abās pusēs atrodas divas atstarpes. Lai kādu zīmi vienā no šīm atstarpēm ieraksta otrais spēlētājs, pirmais spēlētājs otrajā atstarpē ieraksta reizināšanas zīmi. Rezultātā katrs no nepāra skaitļiem būs sareizināts ar kādu no pāra skaitļiem, un visu skaitļu summa būs pāra skaitlis.


# <lo-sample/> LV.VOL.1986.11.1

Trijstūra malu garumi ir $6$ cm, $8$ cm un $10$ cm. Pierādīt, ka eksistē tieši viena taisne, kas dala uz pusēm gan trijstūra laukumu, gan perimetru.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkojam $3$ gadījumus, kad taisne krusto divas katetes, hipotenūzu un garāko kateti, hipotenūzu un īsāko kateti. Tikai otrajā gadījumā eksistē atrisinājums, un tas ir vienīgais.


# <lo-sample/> LV.VOL.1986.11.2

Atrisināt vienādojumu

$$
\sin x+\cos x=4y^2+4y+3.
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

Vienādojumu pārveidojam formā

$$
\sqrt{2}\left(\frac{1}{\sqrt{2}}\cos x+\frac{1}{\sqrt{2}}\sin x\right)=(2y+1)^2+2,
$$

$$
\sqrt{2}\cos\left(x-\frac{\pi}{4}\right)=(2y+1)^2+2.
$$

Vienādības kreisās puses izteiksme nepārsniedz $\sqrt{2}$, bet labās puses izteiksme ir ne mazāka par $2$. Tā kā $\sqrt{2}<2$, tad vienādojumam nav atrisinājumu.


# <lo-sample/> LV.VOL.1986.11.3

Kuba šķautnes garums ir $1$. Vai tajā var ievietot divas tādas trijstūra piramīdas, kurām katras šķautnes garums ir $1$? (Piramīdas drīkst pieskarties kuba robežai un savā starpā, bet tām nedrīkst būt kopīgi iekšējie punkti.)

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

Ar $M$ un $N$ apzīmēsim dotā kuba $ABCDA_1B_1C_1D_1$ šķautņu viduspunktus. Trijstūra piramīdai ar šķautnes garumu 1 attālums starp pretējām šķautnēm ir $\frac{\sqrt{2}}{2}$. Tāds pats attālums ir starp taisnēm $AA_1$ un $MN$ (pamatojiet to). Tāpēc pirmās trijstūra piramīdas divas virsotnes var izvēlēties kā $A$ un $A_1$, bet pārējās divas uz nogriežņa $MN$. Otrās piramīdas divas virsotnes izvēlēsimies kā $C$ un $C_1$, bet pārējās divas uz nogriežņa $MN$.


# <lo-sample/> LV.VOL.1986.11.4

Funkcija $f(x)$ definēta veseliem $x$. Zināms, ka katriem diviem veseliem skaitļiem $m$ un $n$ pastāv vienādība $f(m+n)+f(m-n)=f(3m)$. Atrast funkciju $f(x)$.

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

Ievietosim $m$ un $n$ vietā dažādas vērtības.

1) $m=n=0$; tad $f(0)+f(0)=f(0)$, tātad $f(0)=0$.

2) $m=n$; tad $f(3n)=f(2n)+f(0)=f(2n)$.

3) $m=3n$; tad

$$
f(4n)+f(2n)=f(9n)=f(3\cdot 3n)=f(2\cdot 3n)=f(3\cdot 2n)=f(2\cdot 2n)=f(4n).
$$

Tāpēc $f(2n)=0$ un arī $f(3n)=0$.

4) $n=0$; tad $f(m)+f(m)=f(3m)=0$.

Tātad $f(m)=0$ visiem veseliem $m$.


# <lo-sample/> LV.VOL.1986.11.5

Ar $d(k)$ apzīmējam naturāla skaitļa $k$ dažādu veselo pozitīvo dalītāju skaitu, ieskaitot $1$ un $k$; piemēram, $d(10)=4$.

Pierādīt, ka

$$
d(1)+d(2)+d(3)+\cdots+d(n)=\left[\frac{n}{1}\right]+\left[\frac{n}{2}\right]+\left[\frac{n}{3}\right]+\cdots+\left[\frac{n}{n}\right].
$$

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

Sauksim skaitļu pāri $(l,k)$ par “labu”, ja $l$ dalās ar $k$.

Abās vienādības pusēs aprēķināts “labo” pāru skaits, ja $1\le l,k\le n$. Tātad šie skaitļi sakrīt.
