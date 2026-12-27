# <lo-sample/> LV.TST.1993.9_12.1

Šaurleņķa trijstūrī $ABC$ zināms, ka $AC>AB>BC$. Uz malām $AB$ un $AC$ atlikti atbilstoši punkti $D$ un $E$ tā, ka $BD=CE=BC$. Pierādīt, ka ap $\triangle ADE$ apvilktās riņķa līnijas rādiuss vienāds ar attālumu starp $\triangle ABC$ apvilktās un ievilktās riņķa līniju centriem.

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

*Lemma.* Ievilktā riņķa līnija, pieskaroties trijstūra malām, sadala tās nogriežņos ar garumiem $\frac{a+b-c}{2}$, $\frac{a-b+c}{2}$, $\frac{c+b-a}{2}$ (skat. 43.10. zīm.).

![](LV.TST.1993.9_12.1A.png){ width=200px }

43.10. zīm.

Pierādījums iegūstams, atrisinot vienādojumu sistēmu

$$
\begin{cases}
x+y=c,\\
x+z=a,\\
y+z=b.
\end{cases}
$$

Ar $O$ apzīmēsim ap $\triangle ABC$ apvilktās riņķa līnijas centru, ar $I$ – tajā ievilktās riņķa līnijas centru (skat. 43.11. zīm.).

![](LV.TST.1993.9_12.1B.png){ width=200px }

43.11. zīm.

Novilksim riņķa līniju ar centru $I$ un rādiusu $IO$. Novelkam tajā hordas $OR \parallel AB$ un $OT \parallel AC$. Ja pierādīsim, ka $\triangle EDA = \triangle RTO$, vajadzīgais būs pierādīts.

Apzīmējam $OR$ viduspunktu ar $V$, $AB$ viduspunktu ar $G$, ievilktās riņķa līnijas pieskaršanās punktu malai $AB$ ar $H$. Tad $OG \perp AB$, $OG \perp OR$, $IH \perp AB$, $IV \perp OR$, $AH=\frac{c+b-a}{2}$, $GH=\frac{c+b-a}{2}-\frac{c}{2}=\frac{b-a}{2}$, $OR=2OV=2GH=b-a=AE$.

Līdzīgi pierāda, ka $OT=AD$. Tā kā $\angle TOR=\angle DAE$ kā leņķi ar savstarpēji paralēlām malām, tad vajadzīgā trijstūru vienādība pierādīta.


# <lo-sample/> LV.TST.1993.9_12.2

Dots naturāls skaitlis $a>2$. Pierādīt, ka eksistē tikai galīgs skaits tādu naturālu $n$, ka $a^n-1$ dalās ar $2^n$.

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

Ja $a$ ir pāra skaitlis, tad $a^n-1$ ir nepāra skaitlis, tāpēc tas nedalās ar $2^n$. Tālāk pieņemsim, ka $a$ ir nepāra skaitlis.

Izsacīsim $n=2^k\cdot t$, kur $t$ – nepāra skaitlis. Tad

$$
a^n-1=a^{2^k t}-1=\left(a^{2^k}-1\right)\cdot\left(\left(a^{2^k}\right)^{t-1}+\left(a^{2^k}\right)^{t-2}+\cdots+a^{2^k}+1\right).
$$

Otrajā iekavā ir $t$ nepāra saskaitāmo, tātad tās vērtība ir nepāra skaitlis. Tātad $a^n-1$ dalās ar kādu divnieka pakāpi tad un tikai tad, ja ar šo divnieka pakāpi dalās $a^{2^k}-1$.

Tālāk atzīmēsim, ka

$$
a^{2^k}-1=(a-1)(a+1)(a^2+1)(a^4+1)\cdots\left(a^{2^{k-1}}+1\right).
$$

Tā kā nepāra skaitļa kvadrāts, dalot ar $4$, dod atlikumā $1$, tad $a^{2^l}+1$ ($1\le l\le k-1$) dalās ar $2$, bet nedalās ar $4$. Tātad, ja $k=0$, tad $a^n-1$ dalās ar tādu divnieka pakāpi, ar kādu dalās $a-1$; ja $k>0$, tad $a^n-1$ dalās ar tādu divnieka pakāpi, ar kādu dalās $a^2-1$, un vēl ar $2^{k-1}$.

Tagad aplūkosim atsevišķi pāra un nepāra skaitļus $n$.

**(A)** Ja $n$ – nepāra skaitlis, tad $k=0$. Tad, saskaņā ar minēto, $a^n-1$ dalās ar tādu divnieka pakāpi, ar kādu dalās $a-1$; to ir tikai galīgs skaits. Tātad tādu $n$, ka $a^n-1$ dalās ar $2^n$, ir tikai galīgs skaits.

**(B)** Ja $n$ – pāra skaitlis, tad, saskaņā ar minēto, lai $a^n-1$ dalītos ar $2^n$, jābūt $\operatorname{ord}_2(a^2-1)+k-1\ge n$; $\operatorname{ord}_2(a^2-1)$ ir konstante $c$ un $k\le \log_2 n$. Tātad jābūt

$$c+\log_2 n\ge n.$$

Skaidrs, ka šāda nevienādība izpildās tikai galīgam skaitam $n$ vērtību.


# <lo-sample/> LV.TST.1993.9_12.3

Skaitļu virkni $x_0,x_1,\ldots$ definē ar nosacījumiem

$$x_0=1993,\quad x_n=-\frac{1993}{n}(x_0+x_1+\cdots+x_{n-1}),\ \text{ja } n=1,2,\ldots .$$

Aprēķināt izteiksmes $2^0\cdot x_0+2^1\cdot x_1+\cdots+2^{1993}\cdot x_{1993}$ vērtību.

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

Ja $n\ge 2$, no dotās formulas iegūstam vienādības

$$
\begin{aligned}
n x_n&=-1993(x_0+x_1+\cdots+x_{n-1})\ \text{un}\\
(n-1)x_{n-1}&=-1993(x_0+x_1+\cdots+x_{n-2}).
\end{aligned}
$$

Atņemot no pirmās vienādības otro un pārveidojot, iegūstam

$$n x_n-(n-1)x_{n-1}=-1993x_{n-1}\quad\Rightarrow\quad x_n=-\frac{1993-(n-1)}{n}x_{n-1}.$$

Viegli pārbaudīt, ka šī formula pareiza arī pie $n=1$. Tādēļ

$$
x_n=-\frac{1993-(n-1)}{n}x_{n-1}
=\frac{1993-(n-1)}{n}\cdot\frac{1993-(n-2)}{n-1}\cdot x_{n-2}=\cdots=
$$

$$
=(-1)^n\frac{1993\cdot1992\cdots(1993-(n-1))}{1\cdot2\cdots n}x_0
=(-1)^n\cdot C_{1993}^n\cdot1993.
$$

Tāpēc prasītā summa ir

$$
2^0\cdot1993-2^1\cdot C_{1993}^1\cdot1993+2^2\cdot C_{1993}^2\cdot1993-\cdots+(-1)^{1993}\cdot2^{1993}\cdot C_{1993}^{1993}\cdot1993=
$$

$$
1993\cdot(1-2)^{1993}=-1993.
$$

Izmantota Ņūtona binoma formula.


# <lo-sample/> LV.TST.1993.9_12.4

Turnīrā piedalās $n$ komandas, $n\geq 2$. Katra spēlē ar katru tieši vienu reizi; neizšķirtu nav. Pierādīt, ka pēc turnīra beigām noteikti pastāv viena no divām iespējām:

**(A)** visas komandas var sanumurēt ar numuriem $1, 2, \ldots, n$ tā, ka pirmā komanda uzvarējusi otro, otrā – trešo, $\ldots$, $(n-1)$-ā uzvarējusi $n$-to, $n$-tā – pirmo,

**(B)** visas komandas var sadalīt divās grupās tā, ka katra pirmās grupas komanda uzvarējusi katru otrās grupas komandu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim atbilstošo orientēto grafu. Pieraksts $A\to B$ nozīmē, ka komanda $A$ uzvarējusi komandu $B$.

Apskatīsim maksimālo ciklu, kāds izveidojas pēc turnīra beigām:

$$K_1\to K_2\to\cdots\to K_m\to K_1.$$

Ja $m=n$, tad izpildās **(A)** punkts.

Pieņemsim, ka $m<n$. Aplūkosim vairākus gadījumus.

**(A)** $m=2$. Skaidrs, ka tā nevar būt.

**(B)** $m=1$ (t.i. ciklu vispār nav). Tātad izpildās tranzitivitāte:

$$\text{ja }(A\to B)\text{ un }(B\to C)\text{, tad }(A\to C).$$

Šajā gadījumā komanda $A$ ar lielāko uzvaru skaitu ir uzvarējusi visas pārējās. Tiešām, ja kāda cita komanda būtu uzvarējusi $A$, tad tai būtu vairāk uzvaru. Tāpēc šī komanda $A$ var veidot vienu grupu, bet pārējās – otru grupu.

**(C)** $m\ge 3$. Apzīmēsim ar $Y$ patvaļīgu komandu, kas atšķiras no $K_1,K_2,\ldots,K_m$.

Skaidrs, ka vai nu $Y$ uzvarējusi pret visām šī cikla komandām, vai arī pret visām tām zaudējusi: pretējā gadījumā atrastos divas tādas blakus komandas ciklā, ka $K_i\to Y\to K_{i+1}$, un ciklu varētu pagarināt.

Tātad visas komandas var sadalīt trīs grupās:

grupa $C$: maksimālā cikla komandas;

grupa $U$: tās komandas, kas uzvarējušas pret visām $C$ komandām;

grupa $Z$: tās komandas, kas zaudējušas pret visām $C$ komandām.

Neviena grupas $Z$ komanda $z$ nevar būt uzvarējusi nevienu grupas $U$ komandu $u$. Pretējā gadījumā ciklu varētu pagarināt, izmantojot virkni $K_1\to z\to u\to K_2$.

Vai nu grupa $U$, vai grupa $Z$ nav tukšas. Pirmajā gadījumā varam ņemt par pirmo grupu $U$ un par otro — pārējos; otrajā gadījumā par pirmo grupu ņemam pārējos un par otro — grupu $Z$.


# <lo-sample/> LV.TST.1993.9_12.5

Funkcija $f(n)$ definēta visām veselām $n$ vērtībām, un tās vērtības ir veseli skaitļi. Zināms arī, ka

**(A)** visiem veseliem $m$ un $n$ pastāv vienādība
$$f(m+n)+f(m-n)=2f(m)\cdot f(n),$$

**(B)** funkcija $f(n)$ ir ierobežota.

Atrast visas šādas funkcijas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim doto vienādību
$$
f(m+n)+f(m-n)=2f(m)f(n). \tag{1}
$$

Ievietojot vienādībā $(1)$ $m=n=0$, iegūstam
$$
2f(0)=2(f(0))^2,
$$
no kurienes vai nu $f(0)=0$, vai $f(0)=1$.

**(A)** Ja $f(0)=0$, ievietojam vienādībā $(1)$ $n=0$; iegūstam $2f(m)=0$, no kurienes $f(m)=0$. Šī funkcija apmierina uzdevuma nosacījumus.

**(B)** Ja $f(0)=1$, ievietojam vienādībā $(1)$ $n=m$. Tad
$$
f(2n)=2(f(n))^2-1.
$$
Ja $|f(n)|>1$, tad, izmantojot iepriekšējo formulu, viegli pierādīt, ka $f(x)$ ir neierobežota. Tāpēc $f(n)\in\{-1;0;1\}$.

Ievietojot vienādībā $(1)$ $m=0$, iegūstam
$$
f(-n)=2f(n)f(0)-f(n)=f(n). \tag{2}
$$

**(C)** Ja $f(1)=1$, tad, ievietojot vienādībā $(1)$ $m=n=1$, iegūstam
$$
f(2)=2(f(1))^2-f(0)=1.
$$
Ievietojot vienādībā $(1)$ $m=2,n=1$, iegūstam
$$
f(3)=2f(2)f(1)-f(1)=1,
$$
utt.; visiem naturāliem $n$ izpildās vienādība $f(n)=1$. No sakarības $(2)$ seko, ka tā izpildās visiem veseliem skaitļiem. Tātad $f(n)=1$ ir otra funkcija, kas apmierina uzdevuma nosacījumus.

**(D)** Ja $f(1)=-1$, tad no $(1)$ seko

$$
\begin{aligned}
m=1,\ n=1 &\Rightarrow f(2)=2\cdot(f(1))^2-f(0)=1,\\
m=2,\ n=1 &\Rightarrow f(3)=2\cdot f(2)\cdot f(1)-f(1)=-1,\\
m=3,\ n=1 &\Rightarrow f(4)=2\cdot f(3)\cdot f(1)-f(2)=1,\quad \text{utt.}
\end{aligned}
$$

Ar matemātisko indukciju pierādām, ka $f(n)=(-1)^n$; pārbaude parāda, ka arī šī funkcija apmierina uzdevuma nosacījumus.

**(E)** Ja $f(1)=0$, ar līdzīgām metodēm šajā gadījumā iegūstam funkciju

$$
f(n)=
\begin{cases}
0, & \text{ja } n=2k+1,\\
1, & \text{ja } n=4m,\\
-1, & \text{ja } n=4m+2.
\end{cases}
$$

Pārbaude parāda, ka arī šī funkcija apmierina uzdevuma nosacījumus. Tātad atrastas visas šādas funkcijas.
