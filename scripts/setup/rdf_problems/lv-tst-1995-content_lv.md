# <lo-sample/> LV.TST.1995.9_12.1

Funkcijas $f(n)$ arguments var pieņemt vērtības $1; 2; 3; \ldots$.

Zināms, ka

**(A)** katram naturālam $n$ $f(f(n))=4n-3$,

**(B)** $f(2^k)=2^{k+1}-1$, ja $k=0; 1; 2; \ldots$.

Aprēķināt $f(8065)$.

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

Pieņemsim, ka izveidota skaitļu virkne $n_0,\quad n_{k+1}=2n_k-1$, un pie tam $f(n_0)=n_1$.

Pierādīsim, ka $f(n_k)=n_{k+1}$. Lietosim matemātisko indukciju.

Ja $k=0$, apgalvojums pareizs. Tālāk pieņemsim, ka $f(n_m)=n_{m+1}$. Tad
$$
f(n_{m+1})=f(f(n_m))=4n_m-3=2\cdot(2n_m-1)-1=2\cdot n_{m+1}-1=n_{m+2},
$$
kas arī bija jāpierāda. Izvēloties $n_0=64$, saskaņā ar doto, $n_1=2\cdot64-1=127$, un tiešām
$$
f(64)=f(2^6)=2^7-1=127.
$$
Tāpēc iegūstam
$$
n_0=64;\quad n_1=127;\quad n_2=253;\quad n_3=505;
$$
$$
n_4=1009;\quad n_5=2017;\quad n_6=4033;\quad n_7=8065.
$$
Tāpēc $f(8065)=n_8=2\cdot8065-1=16129$.


# <lo-sample/> LV.TST.1995.9_12.2

Naturālu skaitli sauksim par baltu, ja tas dod atlikumu $1$, dalot ar $4$, un par melnu, ja tas dod atlikumu $3$, dalot ar $4$.

Pierādīt, ka katram naturālam $n$ balto dalītāju nav mazāk nekā melno.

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

Naturālam skaitlim $n$ ar $B(n)$ apzīmēsim tā balto dalītāju skaitu, ar $M(n)$ — melno dalītāju skaitu. Definēsim $S(n)=B(n)-M(n)$.

Pieņemsim, ka $n_1$ un $n_2$ ir savstarpēji pirmskaitļi un $n=n_1\cdot n_2$; apzīmēsim ar $d$ kādu skaitļa $n$ nepāra dalītāju. Acīmredzot $d=d_1\cdot d_2$, kur $d_1$ un $d_2$ ir attiecīgi skaitļu $n_1$ un $n_2$ nepāra dalītāji. Arī otrādi, ja $d_1$ un $d_2$ ir attiecīgi skaitļu $n_1$ un $n_2$ nepāra dalītāji, tad $d_1\cdot d_2$ ir $n$ nepāra dalītājs.

Izsekojot atlikumiem pēc moduļa $4$, viegli secināt:

ja $d$ ir balts, tad $d_1$ un $d_2$ vai nu abi balti, vai abi melni;

ja $d$ ir melns, tad viens no $d_1$ un $d_2$ ir balts, bet otrs — melns.

Arī otrādi, ja $d_1$ un $d_2$ krāsas sakrīt, tad $d$ ir balts, bet, ja atšķiras, tad melns.

No šejienes seko, ka
$$
B(n_1n_2)=B(n_1)\cdot B(n_2)+M(n_1)\cdot M(n_2),
$$
$$
M(n_1n_2)=B(n_1)\cdot M(n_2)+M(n_1)\cdot B(n_2).
$$
Tāpēc
$$
\begin{aligned}
S(n_1n_2)&=B(n_1)\cdot B(n_2)+M(n_1)\cdot M(n_2)-B(n_1)\cdot M(n_2)-M(n_1)\cdot B(n_2)\\
&=(B(n_1)-M(n_1))\cdot(B(n_2)-M(n_2))=S(n_1)\cdot S(n_2).
\end{aligned}
$$
Tāpēc apgalvojumu $S(n)\ge 0$ pietiek pierādīt pirmskaitļu pakāpēm $p^k$. Ja $p=2$, $S(n)=1-0=1$; ja $p$ ir formā $4t+1$, tad visi $p^k$ dalītāji ir balti, tāpēc $S(n)>0$; ja $p$ ir formā $4t+3$, tad $p^k$ dalītāju virknē $1;\ p;\ p^2;\ \ldots$ balti un melni dalītāji izvietojas pamīšus, tāpēc $S(p^k)=1$ vai $S(p^k)=0$.


# <lo-sample/> LV.TST.1995.9_12.3

Dots, ka $0<x_1\le x_2\le \ldots \le x_{n-1}\le x_n$. Pierādīt, ka
$$
\frac{x_1}{x_2}+\frac{x_2}{x_3}+\ldots+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_1}\ge \frac{x_2}{x_1}+\frac{x_3}{x_2}+\ldots+\frac{x_n}{x_{n-1}}+\frac{x_1}{x_n}.
$$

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

Vispirms pierādīsim nevienādību, ja $n=3$:
$$
\frac{x_1}{x_2}+\frac{x_2}{x_3}+\frac{x_3}{x_1}-\frac{x_2}{x_1}-\frac{x_3}{x_2}-\frac{x_1}{x_3}=
$$
$$
\frac{x_1^2x_3+x_2^2x_1+x_3^2x_2-x_2^2x_3-x_3^2x_1-x_1^2x_2}{x_1x_2x_3}=
$$
$$
\frac{(x_3-x_1)(x_3-x_2)(x_2-x_1)}{x_1x_2x_3}\ge 0.
$$
Prasīto iegūsim, saskaitot nevienādības
$$
\frac{x_1}{x_2}+\frac{x_2}{x_3}+\frac{x_3}{x_1}\ge \frac{x_2}{x_1}+\frac{x_3}{x_2}+\frac{x_1}{x_3}\qquad (x_1,x_2,x_3),
$$
$$
\frac{x_1}{x_3}+\frac{x_3}{x_4}+\frac{x_4}{x_1}\ge \frac{x_3}{x_1}+\frac{x_4}{x_3}+\frac{x_1}{x_4}\qquad (x_1,x_3,x_4),
$$
$$
\frac{x_1}{x_4}+\frac{x_4}{x_5}+\frac{x_5}{x_1}\ge \frac{x_4}{x_1}+\frac{x_5}{x_4}+\frac{x_1}{x_5}\qquad (x_1,x_4,x_5),
$$
$$
\vdots \qquad \vdots
$$
$$
\frac{x_1}{x_{n-1}}+\frac{x_{n-1}}{x_n}+\frac{x_n}{x_1}\ge \frac{x_{n-1}}{x_1}+\frac{x_n}{x_{n-1}}+\frac{x_1}{x_n}\qquad (x_1,x_{n-1},x_n).
$$


# <lo-sample/> LV.TST.1995.9_12.4

Trijstūra leņķu lielumi ir $\frac{\pi}{7}$, $\frac{2\pi}{7}$ un $\frac{4\pi}{7}$. Pierādīt, ka tā malu viduspunkti un augstumu pamati ir regulāra septiņstūra virsotnes.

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

Apskatām riņķī ievilktu regulāru $14$-stūri. Aplūkojamais trijstūris ir $ABC$ (skat. 45.11 zīm.).

![](LV.TST.1995.9_12.4A.png){ width=300px }

45.11. zīm.

No teorēmām par iekšējo un ārējo leņķi seko, ka trijstūra $ABC$ augstumi atrodas uz taisnēm $\alpha_1\beta_6$, $\alpha_5\beta_5$ un $\alpha_6\beta_3$. Apzīmēsim to krustpunktu ar $H$.

Apskatīsim homotētiju ar centru $H$ un koeficientu $\frac{1}{2}$. Ievērosim, ka $\beta_1\alpha_5$ — diametrs, tāpēc $\alpha_6\beta_1\parallel\alpha_1H$; pēc teorēmas par lokiem starp paralēlām hordām $H\alpha_6\parallel\alpha_1\beta_1$. Tāpēc $H\alpha_1\beta_1\alpha_6$ ir paralelograms, un $\beta_1$ attēlojas par $AB$ viduspunktu. Līdzīgi iegūstam, ka $\beta_2$ attēlojas par $AC$ viduspunktu un $\beta_4$ attēlojas par $BC$ viduspunktu (attiecīgi paralelogrami $H\alpha_1\beta_2\alpha_5$ un $H\alpha_6\beta_4\alpha_5$).

Zināma teorēma, ka punkti, kas simetriski ortocentram attiecībā pret malām, atrodas uz apvilktās riņķa līnijas. No šejienes secinām, ka $\beta_3$ attēlojas par augstuma $BH$ pamatu, $\beta_5$ — par augstuma $CH$ pamatu, $\beta_6$ — par augstuma $AH$ pamatu.

Tātad mūs interesējošie $6$ punkti ir $\beta_1$, $\beta_2$, $\beta_3$, $\beta_4$, $\beta_5$, $\beta_6$ homotētiskie attēli. Atliek ievērot, ka $\beta_1\beta_2\beta_3\beta_4\beta_5\beta_6\beta_7$ ir regulārs septiņstūris.


# <lo-sample/> LV.TST.1995.9_12.5

Vai no naturāliem skaitļiem, kas mazāki par $100$, var izvēlēties $n$ skaitļus tā, lai visas izvēlēto skaitļu summas pa $1$, pa $2,\ldots$, pa $n$ būtu dažādas?

Atrisināt uzdevumu, ja

**(A)** $n=10$,

**(B)** $n=8$,

**(C)** $n=9$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, nevar. Izvēlētu $10$ skaitļu gadījumā būtu $2^{10}-1=1023$ netukšas apakškopas, bet apakškopas elementu summa $S$ ir naturāls skaitlis, kas noteikti apmierina nevienādības $1\le S\le 990$. Tāpēc starp apakškopām būs divas ar vienādām summām.

**(B)** Jā, var. Piemēram, varam izvēlēties skaitļus
$$
3\cdot 2^0;\ 3\cdot 2^1;\ 3\cdot 2^2;\ 3\cdot 2^3;\ 3\cdot 2^4;\ 3\cdot 2^5;\ 3\cdot 2^5-1;\ 3\cdot 2^5+1.
$$

**(C)** Nē, nevar. Pieņemsim no pretējā, ka esam izvēlējušies $9$ skaitļus
$$
a_1<a_2<\cdots<a_9.
$$
Aplūkosim vispirms apakškopas, kas satur $3;\ 4;\ 5$ vai $6$ elementus. Tādu pavisam ir
$$
C_9^3+C_9^4+C_9^5+C_9^6=84+126+126+84=420.
$$
Tā kā visām šīm apakškopām summas dažādas, tad lielākā summa pārsniedz mazāko vismaz par $419$. Tāpēc
$$
(a_4+a_5+a_6+a_7+a_8+a_9)-(a_1+a_2+a_3)\ge 419.
$$
Tagad aplūkosim apakškopas, kurās ir $2,\ 3$ vai $4$ elementi, kuri nav mazāki par $a_4$, un varbūt vēl kādi citi. Tādu pavisam ir
$$
2^3\cdot(C_6^2+C_6^3+C_6^4)=8\cdot(15+20+15)=400.
$$
Līdzīgi kā iepriekš iegūstam
$$
(a_9+a_8+a_7+a_6+a_1+a_2+a_3)-(a_4+a_5)\ge 399.
$$
Saskaitot iegūtās nevienādības, iegūstam
$$
2\cdot(a_6+a_7+a_8+a_9)\ge 818,
$$
$$
a_6+a_7+a_8+a_9\ge 409.
$$
Ja $a_9\le 100$, tad tā nevar būt. Tiešām,

ja $a_9\le 100$, tad $a_8\le 99$, $a_7\le 98$, $a_6\le 97$, tāpēc
$$
a_9+a_8+a_7+a_6\le 100+99+98+97<400
$$
— pretruna.

Tātad mūsu pieņēmums nepareizs un $9$ skaitļus ar prasītajām īpašībām izvēlēties nevar.
