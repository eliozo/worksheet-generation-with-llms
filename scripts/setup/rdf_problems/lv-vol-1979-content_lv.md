# <lo-sample/> LV.VOL.1979.8.1

Ar kādām parametra $a$ vērtībām vienādojuma $ax^2+(a+2)x+(a+1)=0$ abas saknes ir pozitīvi skaitļi?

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

Abas saknes būs pozitīvas tad un tikai tad, ja

**(A)** tās būs divas (tātad $a\ne 0$),

**(B)** kvadrātvienādojuma diskriminants būs nenegatīvs (t.i., $(a+2)^2-4a(a+1)\ge 0$),

**(C)** gan sakņu summa, gan reizinājums būs pozitīvi, t.i. pēc Vjeta teorēmas $-\frac{a+2}{a}>0$ un $\frac{a+1}{a}>0$.

Risinot sistēmu
$$
\begin{cases}
a\ne 0,\\
(a+2)^2-4a(a+1)\ge 0,\\
\dfrac{a+2}{a}<0,\\
\dfrac{a+1}{a}>0
\end{cases},
$$
no $3.$ un $4.$ nevienādības iegūstam $-2<a<-1$, no $2.$ nevienādības iegūstam $-\frac{2}{\sqrt{3}}\le a\le \frac{2}{\sqrt{3}}$. Tātad uzdevuma atbilde ir $-\frac{2}{\sqrt{3}}\le a<-1$.


# <lo-sample/> LV.VOL.1979.8.2

Vai regulāra trijstūra iekšpusē var atrasties punkts, kura attālumi līdz šī trijstūra virsotnēm ir $1\ \mathrm{cm}$, $1\ \mathrm{cm}$ un $2\ \mathrm{cm}$?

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

Nē, nevar. Apzīmēsim trijstūri ar $ABC$. Pieņemsim no pretējā, ka tāds punkts $M$ eksistē; tad tas atrodas uz vienas malas (pieņemsim, $AC$) vidusperpendikula, tātad ir trijstūra augstuma $BD$ punkts. Tā kā $AD<AM=1$ un $BD>BM=2$, tad $\frac{BD}{AD}>\frac{2}{1}=2$. Bet $\frac{BD}{AD}=\operatorname{tg}60^{\circ}=\sqrt{3}<2$. Iegūtā pretruna atrisina uzdevumu.


# <lo-sample/> LV.VOL.1979.8.3

Trijstūrī $ABC$ leņķis $\angle ABC=60^{\circ}$. Leņķu $\angle BAC$ un $\angle BCA$ bisektrises krusto trijstūra pretējās malas attiecīgi punktos $M$ un $N$, bet savā starpā tās krustojas punktā $O$. Pierādīt, ka $OM=ON$.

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

Tā kā $\angle BAC+\angle BCA=180^{\circ}-\angle ABC=120^{\circ}$, tad $\angle OAC+\angle OCA=\frac{1}{2}\angle BAC+\frac{1}{2}\angle BCA=60^{\circ}$ un $\angle AOC=180^{\circ}-(\angle OAC+\angle OCA)=120^{\circ}$.

Tātad $\angle NBM+\angle NOM=60^{\circ}+120^{\circ}=180^{\circ}$, un ap četrstūri $NBMO$ var apvilkt riņķa līniju. Leņķi $\angle NBO$ un $\angle MBO$ ir šajā riņķa līnijā ievilkti vienādi leņķi ($BO$ ir leņķa $\angle ABC$ bisektrise), tātad tie balstās uz vienādiem lokiem; bet vienādi loki savelk vienādas hordas, kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1979.8.4

Skaitļi $a_1,a_2,a_3,\ldots,a_{10}$ ir veseli pozitīvi skaitļi un $a_1+a_2+a_3+\cdots+a_{10}=1001$. Kādas vērtības var būt skaitļu $a_1,a_2,a_3,\ldots,a_{10}$ lielākajam kopīgajam dalītājam?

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

Tā kā $a_1+a_2+\cdots+a_{10}=1001$, tad $1001$ dalās ar visu skaitļu $a_1, a_2, \ldots, a_{10}$ kopīgo dalītāju. Tā kā $1001=7\cdot 11\cdot 13$, tad apskatāmo skaitļu lielākais kopīgais dalītājs nevar pieņemt citas vērtības kā $1, 7, 11, 13, 77, 91, 143, 1001$. Vērtības $143$ un $1001$ neder, jo tad katrs skaitlis būtu ne mazāks par $143$ un to summa būtu lielāka par $1001$. Atlikušajām $6$ vērtībām var norādīt atbilstošos piemērus:

$1, 1, 1, 1, 1, 1, 1, 1, 1, 992;\ d=1;$

$7, 7, 7, 7, 7, 7, 7, 7, 7, 938;\ d=7;$

$11, 11, 11, 11, 11, 11, 11, 11, 11, 902;\ d=11;$

$13, 13, 13, 13, 13, 13, 13, 13, 13, 884;\ d=13;$

$77, 77, 77, 77, 77, 77, 77, 77, 77, 308;\ d=77;$

$91, 91, 91, 91, 91, 91, 91, 91, 91, 182;\ d=91$.


# <lo-sample/> LV.VOL.1979.8.5

Visi naturāli skaitļi, sākot ar $1$, pēc kārtas uzrakstīti “pa spirāli” rūtiņu lapā, kā parādīts 29.1. zīmējumā. Aplūkosim iezīmētos skaitļus, kas atrodas horizontālē; tie veido virkni. Šajā virknē pirmie četri locekļi ir $a_1=1$, $a_2=2$, $a_3=11$, $a_4=28$. Atrast formulu, kas izsaka virknes vispārīgo locekli $a_n$ atkarībā no $n$.

![](LV.VOL.1979.8.5.png){ width=200px }

29.1. zīm.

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

Aplūkosim kvadrātu, kura centrā atrodas rūtiņa ar skaitli $1$, bet izmēri ir $(2n-1)\cdot(2n-1)$ rūtiņas. Skaidrs, ka šāda kvadrāta labajā apakšējā stūrī ierakstīts skaitlis $(2n-1)^2$. Blakus šī kvadrāta labējās vertikālās malas vidējai rūtiņai esošajā rūtiņā ierakstīts skaitlis $a_{n+1}=(2n-1)^2+n$. Aizstājot $n$ ar $n-1$, iegūstam

$$
a_n=(2n-3)^2+(n-1)=4n^2-11n+8.
$$


# <lo-sample/> LV.VOL.1979.9.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
(x^2+y^2)x=68,\\
(x^2+y^2)y=17.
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

Dalot pirmo vienādojumu ar otro, iegūstam $x=4y$. Ievietojot pirmajā vienādojumā, iegūstam $17y^2\cdot 4y=68$, $y^3=1$, $y=1$, $x=4$.

Pārbaude rāda, ka šis atrisinājums der.


# <lo-sample/> LV.VOL.1979.9.2

Atrisināt vienādojumus

**(A)** $|x-2|+|x|=1$;

**(B)** $f(1-x)+f(x)=5$, kur $f(x)=\begin{cases}3-x, & \text{ja } x<1,\\ 2x, & \text{ja } x\geq 1.\end{cases}$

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

**(A)** Vienādojumu risina atsevišķi intervālos $x\le 0$, $0<x\le 2$, $x>2$. Vienādojumam atrisinājumu nav.

**(B)** Otro vienādojumu risina atsevišķi intervālos $x\le 0$, $0<x<1$, $x\ge 1$. Tā atrisinājumu kopa ir nogrieznis $[0,1]$.


# <lo-sample/> LV.VOL.1979.9.3

Aplūkojam skaitļu virkni $(a_n)$, kurā $a_1=1$, $a_2=2$ un visiem naturāliem $n$ ir spēkā sakarība $a_{n+2}=a_n+2a_{n+1}$. Pieņemsim, ka eksistē $\lim\limits_{n\to\infty}\frac{a_{n+1}}{a_n}$. Aprēķināt šo robežu.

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

Visi virknes locekļi ir pozitīvi. Apzīmēsim $\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=c$. Tā kā virkne $a_n$ ir augoša, tad $c>0$. No sakarības $a_{n+2}=a_n+2a_{n+1}$ seko, ka

$$
\frac{a_{n+2}}{a_{n+1}}\cdot\frac{a_{n+1}}{a_n}=1+2\frac{a_{n+1}}{a_n}.
$$

Pārejot šajā vienādībā uz robežu, iegūstam $c^2=1+2c$, $c=1+\sqrt{2}$.


# <lo-sample/> LV.VOL.1979.9.4

Doti $n$ dažādi punkti $A_1$, $A_2$, $\ldots$, $A_n$. Tiek aplūkoti visi vektori $\overrightarrow{A_iA_j}$ ($i,j=1,2,3,\ldots,n$; $i\ne j$). Pierādīt, ka

**(A)** starp tiem ir vismaz $2n-2$ dažādi vektori;

**(B)** var izvēlēties punktus $A_1$, $A_2$, $\ldots$, $A_n$ tā, lai starp minētajiem vektoriem būtu tieši $2n-2$ dažādi vektori.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Aplūkosim punktu $A_1, A_2, \ldots, A_n$ izliekto apvalku un uzskatīsim, ka $A_1$ ir viens no apvalka punktiem. Tādā gadījumā visi $2n-2$ vektori $\overrightarrow{A_1A_2}, \overrightarrow{A_1A_3}, \ldots, \overrightarrow{A_1A_n}$ un tiem pretējie ir dažādi.

**(B)** Atliekot uz vienas taisnes vienādos attālumos punktus $A_1, A_2, \ldots, A_n$, iegūstam tieši $2n-2$ dažādus vektorus $\overrightarrow{A_iA_j}$.


# <lo-sample/> LV.VOL.1979.9.5

Piecstūra $ABCDE$ iekšpusē ņemts patvaļīgs punkts $M$. Pierādīt, ka punkta $M$ attālumu summa līdz taisnēm, uz kurām atrodas piecstūra malas, nav atkarīga no $M$ stāvokļa piecstūra iekšpusē, ja

**(A)** $ABCDE$ ir regulārs piecstūris;

**(B)** piecstūra $ABCDE$ visi iekšējie leņķi ir savā starpā vienādi, bet malas nav vienādas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Aplūkosim vispirms regulāru piecstūri. Piecstūra malas garumu apzīmēsim ar $a$, bet laukumu ar $S$. Punkta $M$ attālumu līdz piecstūra malām apzīmēsim ar $h_1, h_2, \ldots, h_5$. Savienosim $M$ ar piecstūra virsotnēm; piecstūris sadalīsies $5$ trijstūros. Tātad

$$
S=\frac{1}{2}a\cdot h_1+\frac{1}{2}a\cdot h_2+\frac{1}{2}a\cdot h_3+\frac{1}{2}a\cdot h_4+\frac{1}{2}a\cdot h_5,
$$

un $h_1+h_2+h_3+h_4+h_5=\frac{2S}{a}$ nav atkarīgs no punkta $M$ stāvokļa piecstūra iekšpusē.

**(B)** Vispārīgo gadījumu pierāda, aplūkojot regulāru piecstūri, kura malas ir paralēlas dotā piecstūra malām un kurš satur doto piecstūri.


# <lo-sample/> LV.VOL.1979.10.1

Pierādīt identitāti $\cos^2\alpha-\sin^2\beta+\cos^2(\alpha-\beta)=2\cos\alpha\cos\beta\cos(\alpha-\beta)$.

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

$$
\cos^2\alpha-\sin^2\beta+\cos^2(\alpha-\beta)=2\cos\alpha\cdot\cos\beta\cdot\cos(\alpha-\beta)\Leftrightarrow
$$

$$
\cos^2\alpha-\sin^2\beta=\cos(\alpha-\beta)\cdot(2\cos\alpha\cdot\cos\beta-\cos(\alpha-\beta))\Leftrightarrow
$$

$$
\cos^2\alpha-\sin^2\beta=\cos(\alpha-\beta)\cos(\alpha+\beta)\Leftrightarrow
$$

$$
\cos^2\alpha-\sin^2\beta=\frac{1}{2}(\cos 2\alpha+\cos 2\beta)\Leftrightarrow
$$

$$
\cos^2\alpha-\sin^2\beta=\frac{1}{2}(2\cos^2\alpha-1+1-2\sin^2\beta).
$$

Identitāte pierādīta.


# <lo-sample/> LV.VOL.1979.10.2

Aprēķināt

**(A)** $\displaystyle \lim_{x\to 0}\frac{\sin 2x}{x}$;

**(B)** $\displaystyle \lim_{x\to 0}\frac{1-\cos x}{x^2}$.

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

**(A)** $\displaystyle \lim_{x\to 0}\frac{\sin 2x}{x}=2\lim_{x\to 0}\frac{\sin 2x}{2x}=2$.

**(B)** $\displaystyle \lim_{x\to 0}\frac{1-\cos x}{x^2}=\lim_{x\to 0}\frac{2\sin^2\frac{x}{2}}{x^2}=\frac{1}{2}\lim_{x\to 0}\frac{\sin^2\frac{x}{2}}{\left(\frac{x}{2}\right)^2}=\frac{1}{2}$.


# <lo-sample/> LV.VOL.1979.10.3

Trijplakņu kaktam konstruētas triju virsotņu leņķu bisektrises. Caur katru no šīm bisektrisēm perpendikulāri tai trijplakņu kakta skaldnei, kurā bisektrise atrodas, konstruēta plakne. Pierādīt, ka trīs šādi konstruētas plaknes iet caur vienu taisni.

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

Ja $OA_1$, $OA_2$ un $OA_3$ ir dota trijplakņu kakta šķautnes, tad visas norādītās plaknes satur taisni, kas atrodas vienādā attālumā no taisnēm $OA_1$, $OA_2$ un $OA_3$.


# <lo-sample/> LV.VOL.1979.10.4

Atrast izteiksmes $\frac{a}{b}+\frac{c}{d}$ mazāko iespējamo vērtību, ja $1\le a\le b\le c\le d\le 100$.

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

No nevienādības starp vidējo aritmētisko un vidējo ģeometrisko seko, ka

$$
\frac{a}{b}+\frac{c}{d}\ge 2\sqrt{\frac{a}{b}\cdot\frac{c}{d}}\ge 2\sqrt{\frac{1}{b}\cdot\frac{b}{100}}=\frac{2}{10}.
$$

Vienādība iespējama, ja $a=1$, $b=c=10$, $d=100$.


# <lo-sample/> LV.VOL.1979.10.5

Dota bezgalīga rūtiņu lapa. Katrā rūtiņā jāieraksta viens naturāls skaitlis. Turklāt skaitlis $1$ jāieraksta vienā rūtiņā, skaitlis $2$ -- divās rūtiņās, skaitlis $3$ -- trīs rūtiņās, ... , skaitlis $n$ -- $n$ rūtiņās, ... . Vai var ierakstīt skaitļus tā, lai katrās divās rūtiņās, kurām ir kopīga mala, ierakstīto skaitļu starpība būtu vai nu $1$, vai $2$?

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

Jā, var. Zīmējumā parādīts, kā to var izdarīt.

![](LV.VOL.1979.10.5A.png){ width=200px }

29.2. zīm.


# <lo-sample/> LV.VOL.1979.11.1

Atrisināt vienādojumu $(1+\sin2x)(\cos x-\sin x)=1-2\sin^2x$.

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

Doto vienādojumu pārveido formā $\left(\cos^2 x-\sin^2 x\right)\left(\sin x+\cos x-1\right)=0$.

Atbilde: $x=\frac{\pi}{4}+\frac{\pi}{2}\cdot n,\quad x=\frac{\pi}{4}\pm\frac{\pi}{4}+2\pi\cdot k,\quad n,k\in\mathbb{Z}$.


# <lo-sample/> LV.VOL.1979.11.2

Trijstūra piramīdas augstumu garumi ir $h_1$, $h_2$, $h_3$, $h_4$, bet piramīdā ievilktās lodes rādiusa garums ir $r$. Pierādīt, ka $\frac{1}{r}=\frac{1}{h_1}+\frac{1}{h_2}+\frac{1}{h_3}+\frac{1}{h_4}$.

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

Apzīmēsim piramīdas skaldņu laukumus ar $S_1$, $S_2$, $S_3$, $S_4$, bet piramīdas tilpumu ar $V$. Tad
$$
V=\frac{1}{3}\cdot S_1\cdot h_1=\frac{1}{3}\cdot S_2\cdot h_2=\frac{1}{3}\cdot S_3\cdot h_3=\frac{1}{3}\cdot S_4\cdot h_4=\frac{1}{3}\cdot r\cdot \left(S_1+S_2+S_3+S_4\right);
$$
pēdējo vienādību iegūst, sadalot doto piramīdu $4$ piramīdās ar kopīgu virsotni ievilktās lodes centrā. Ievietojot izteiksmes $S_1=\frac{3\cdot V}{h_1}$, $S_2=\frac{3\cdot V}{h_2}$, $S_3=\frac{3\cdot V}{h_3}$, $S_4=\frac{3\cdot V}{h_4}$ pēdējā vienādībā un saīsinot ar $3$ un $V$, un izdalot ar $r$, iegūstam vienādību

$$
\frac{1}{r}=\frac{1}{h_1}+\frac{1}{h_2}+\frac{1}{h_3}+\frac{1}{h_4}.
$$


# <lo-sample/> LV.VOL.1979.11.3

Dots, ka $n$ ir naturāls skaitlis. Pierādīt, ka skaitlis $6n+2$ nav naturāla skaitļa kvadrāts.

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

$6\cdot n+2\equiv 2\pmod{3}$, bet $x^2$ pēc moduļa $3$ šādu vērtību nepieņem.


# <lo-sample/> LV.VOL.1979.11.4

Dots, ka $a_n=\frac{1}{n+1}+\frac{1}{n+2}+\frac{1}{n+3}+\cdots+\frac{1}{2n}$. Pierādīt, ka

**(A)** $a_n > \ln \frac{2n+1}{n+1}$;

**(B)** $\lim_{n\to\infty} a_n=\ln 2$.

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

**(A)** Apgalvojumu pierāda, aplūkojot funkcijas $y=\frac{1}{x}$ grafiku. Tā kā funkcija $y=\frac{1}{x}$ ir dilstoša, tad
$$
\frac{1}{k}>\int_k^{k+1}\frac{dx}{x}=\ln\frac{k+1}{k}.
$$
Saskaitot šīs nevienādības pie $k=n+1,n+2,\ldots,2n$, iegūstam
$$
a_n>\ln\frac{n+2}{n+1}+\ln\frac{n+3}{n+2}+\cdots+\ln\frac{2n+1}{2n}
=\ln\frac{2n+1}{n+1}.
$$

**(B)** Līdzīgi, aplūkojot funkcijas $y=\frac{1}{x}$ grafiku, iegūstam
$$
\frac{1}{k}<\int_{k-1}^{k}\frac{dx}{x}=\ln\frac{k}{k-1}.
$$
Tāpēc
$$
a_n<\ln\frac{n+1}{n}+\ln\frac{n+2}{n+1}+\cdots+\ln\frac{2n}{2n-1}=\ln 2.
$$
No **(A)** daļas un šīs nevienādības seko
$$
\ln\frac{2n+1}{n+1}<a_n<\ln 2.
$$
Tā kā $\lim\limits_{n\to\infty}\ln\frac{2n+1}{n+1}=\ln 2$, tad $\lim\limits_{n\to\infty}a_n=\ln 2$.


# <lo-sample/> LV.VOL.1979.11.5

![](LV.VOL.1979.11.5.png){ width=200px }

$A, B, C, D, E, F, G, H$ ir pilsētas, dotajā tabulā ierakstītie skaitļi rāda, cik tūkstošus rubļu maksā ceļa uzbūvēšana no vienas pilsētas uz otru. Piemēram, rūtiņa, kas atrodas $C$ rindiņas un $E$ kolonas krustojumā, rāda, ka ceļa uzbūvēšanai no $C$ uz $E$ maksā $73$ tūkst. rbļ. Kādi ceļi jāuzbūvē, lai pa tiem no katras pilsētas varētu aizbraukt uz katru un no kopējās būves izmaksas būtu vismazākās iespējamās? (No viena ceļa uz otru var nogriezties tikai pašās pilsētās; ceļu krustojumu ārpus pilsētām nav.) Pamatojiet savu izvēli.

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

Pierāda apgalvojumu, ka vislētākā sistēma satur vislētāko ceļu. Tālāk, sākot no ceļa $BF$, pakāpeniski konstruē visu ceļu sistēmu.
