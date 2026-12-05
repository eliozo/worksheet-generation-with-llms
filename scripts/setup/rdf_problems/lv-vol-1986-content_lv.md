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
