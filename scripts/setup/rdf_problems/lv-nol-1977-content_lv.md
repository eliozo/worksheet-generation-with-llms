# <lo-sample/> LV.NOL.1977.8.1

Vienkāršot izteiksmi

$$
\left(\frac{1-x}{x^2+x^3-x^4}-\frac{x^3+x-2}{x^5-x^3-2x^2-x}\right):\left(\frac{1+x}{x^3+x^4+x^5}-\frac{1-x+x^2}{x^3}\right).
$$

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

Doto izteiksmi var pārveidot formā

$$
\frac{x-1}{x^2-x-1}.
$$


# <lo-sample/> LV.NOL.1977.8.2

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
x+y+\sqrt{xy}=14\\
x^2+y^2+xy=84
\end{cases}
.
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

Pirmo vienādojumu pārveidojam formā

$$
\begin{aligned}
x+y+\sqrt{xy}=14 &\Leftrightarrow x+y-14=\sqrt{xy} \Rightarrow\\
x^2+y^2+2xy+196-28(x+y)=xy &\Rightarrow\\
x^2+y^2+xy+196-28(x+y)=0 &\Rightarrow\\
84+196-28(x+y)=0 &\Rightarrow x+y=10.
\end{aligned}
$$

Ievietojot $x=10-y$ otrajā vienādojumā, iegūstam kvadrātvienādojumu, kura saknes ir $2$ un $8$.

Atbilde: $\{(2,8),(8,2)\}$. (Nepieciešama pārbaude).


# <lo-sample/> LV.NOL.1977.8.3

Trīs veseli skaitļi veido ģeometrisku progresiju. Ja tās otro locekli palielina par $8$, tad skaitļi veido aritmētisku progresiju, bet, ja vēl palielina trešo locekli par $64$, tad atkal iegūst ģeometrisku progresiju. Atrast sākumā dotos skaitļus.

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

Apzīmēsim dotos skaitļus ar $x$, $y$ un $z$. Tad iegūsim vienādojumu sistēmu

$$
\begin{cases}
xz=y^2,\\
x+z=2\cdot(y+8),\\
x\cdot(z+64)=(y+8)^2.
\end{cases}
$$

Atrisinot šo vienādojumu sistēmu, iegūstam atbildi: $x=4$, $y=12$, $z=36$.


# <lo-sample/> LV.NOL.1977.8.4

Kalna nogāze beidzas ar līdzenumu un veido ar horizontālo līmeni leņķi $\alpha$. Saules stari krīt nogāzes virzienā uz leju un ar nogāzi veido leņķi $\beta$, bet ar horizontālo virzienu leņķi $\alpha+\beta$. Uz nogāzes $a$ metru attālumā no tās pamata aug koks, kura ēnas garums uz zemes ir $b$ metri. Aprēķināt koka augstumu.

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

Ja $b\le a$, tad

$$
h=\frac{b\sin\beta}{\cos(\alpha+\beta)}.
$$

Ja $b>a$, tad

$$
h=a\cdot(\cos\alpha\operatorname{tg}(\alpha+\beta)-\sin\alpha-\operatorname{tg}(\alpha+\beta))+b\cdot\operatorname{tg}(\alpha+\beta).
$$


# <lo-sample/> LV.NOL.1977.8.5

Riņķa līnijā, kuras rādiuss nav lielāks par $12$ cm, ievilkts leņķis. Riņķa centrs zīmējumā nav atzīmēts. Skolēna rīcībā ir tikai viens uzstūris, kura hipotenūzas garums ir ne mazāks par $25$ cm. Kā jārīkojas skolēnam, lai konstruētu ievilktā leņķa bisektrisi?

Uzstūris ir figūra, kas sastāv no diviem savstarpēji perpendikulāriem nogriežņiem ar kopīgiem galapunktiem (skat. 27.1. zīm.).

![](LV.NOL.1977.8.5.png){ width=200px }

27.1. zīm.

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

Ar uzstūra palīdzību ievelk riņķa līnijā divus taisnleņķa trijstūrus. To hipotenūzu krustpunkts $O$ ir riņķa līnijas centrs (skat. 27.4. zīm.).

![](LV.NOL.1977.8.5A.png){ width=150px }

27.4. zīm.

Novelk hordu $AC$, uz kuras balstās dotais ievilktais leņķis un rādiusu $OD$, kas perpendikulārs šai hordai; tas dala hordas savilkto loku uz pusēm. Stars, kas vilkts no ievilktā leņķa virsotnes caur loka viduspunktu, ir ievilktā leņķa bisektrise.


# <lo-sample/> LV.NOL.1977.9.1

Atrisināt naturālos skaitļos vienādojumu

$$
11^x-8^y=1.
$$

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

Doto vienādojumu $11^x - 8^y = 1$ pārveidosim šādi:

$$
11^x - 1 = 8^y.
$$

Vienādības kreisās puses pēdējais cipars ir $0$, bet labās puses izteiksmes pēdējais cipars nevar būt $0$; tātad vienādojumam nav atrisinājumu naturālos skaitļos.


# <lo-sample/> LV.NOL.1977.9.2

Pierādīt nevienādību

$$
\sqrt{a_1+\sqrt{a_2+\sqrt{a_3+\cdots+\sqrt{a_n}}}}<3,
$$

ja $0<a_i\le 6$ katram naturālam $i$.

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

No nevienādības $a_i \le 6$ seko nevienādība

$$
\sqrt{a_1+\sqrt{a_2+\sqrt{a_3+\cdots+\sqrt{a_n}}}}
\le
\underbrace{\sqrt{6+\sqrt{6+\sqrt{6+\cdots+\sqrt{6}}}}}_{n\ \sqrt{\ }\ \text{zīmes}}
= x_n.
$$

Ar matemātisko indukciju pierādīsim, ka $x_n < 3$.

Bāze: $x_1 = \sqrt{6} < 3$.

Induktīvā pāreja: pieņemsim, ka $x_k < 3$. Tad

$$
x_{k+1} = \sqrt{6+x_k} < \sqrt{6+3} = 3.
$$

Apgalvojums pierādīts.


# <lo-sample/> LV.NOL.1977.9.3

Trijstūrī $ABC$ pareiza vienādība $m_a^2+m_b^2=5m_c^2$. Pierādīt, ka $ABC$ ir taisnleņķa trijstūris.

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

No kosinusu teorēmas seko, ka (skat. 27.5. zīm.)

![](LV.NOL.1977.9.3A.png){ width=200px }

27.5. zīm.

$$
m_a^2=b^2+\frac{a^2}{4}-ab\cos\angle C,
$$

$$
m_b^2=a^2+\frac{b^2}{4}-ab\cos\angle C,
$$

$$
m_c^2=\frac{a^2+b^2}{4}-\frac{1}{2}ab\cos(\angle A+\angle B)=\frac{a^2+b^2}{4}+\frac{1}{2}ab\cos\angle C.
$$

Ievietojot šīs vienādības dotajā vienādībā, iegūstam

$$
-2ab\cos\angle C=\frac{5}{2}ab\cos\angle C \quad \Rightarrow \quad \cos\angle C=0 \quad \Rightarrow \quad \angle C=90^{\circ}.
$$

Prasītais pierādīts.


# <lo-sample/> LV.NOL.1977.9.4

Dots kubs $ABCDA_1B_1C_1D_1$. Uz šķautnes $AA_1$ atzīmēts viduspunkts $M$, bet skaldnes $ABCD$ plaknē dota taisne $t$. Caur taisni $t$ un punktu $M$ novilkta plakne $P$. Konstruēt figūru, kas veidojas, plaknei $P$ šķeļoties ar kubu, ja taisne $t$ krusto šķautnes $AB$ un $BC$ iekšējos punktos (skat. 27.2. zīm.).

![](LV.NOL.1977.9.4.png){ width=200px }

27.2 zīm.

Noskaidrot, kāds malu skaits var būt šķēluma daudzstūrim atkarībā no $t$ stāvokļa, ja $t$ stāvoklis plaknē $ABCD$ ir patvaļīgs. Katru gadījumu ilustrēt ar zīmējumu.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure,QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Konstrukcijas gaita ir sekojoša (skat. 27.6. zīm.):

![](LV.NOL.1977.9.4A.png){ width=300px }

27.6. zīm.

$$
MK\cap BB_1=R;
$$

šis punkts pieder šķēluma plaknei un plaknei $BB_1C_1C$.

$$
RL \cap CC_1=N;
$$

$$
RL \cap B_1C_1=T.
$$

Punkts $T$ pieder šķēluma plaknei un plaknei $A_1B_1C_1D_1$.

$$
MK \cap A_1B_1=S.
$$

Punkts $S$ pieder šķēluma plaknei un plaknei $A_1B_1C_1D_1$.

$$
ST \cap A_1B_1=Q;
$$

$$
ST \cap B_1C_1=P.
$$

Meklējamais šķēlums ir sešstūris $KMQPNL$.

Šķēlumā var izveidoties arī piecstūris, ja šķēluma plakne krusto nogriezni $BB_1$ tā iekšējā punktā.


# <lo-sample/> LV.NOL.1977.9.5

Kādā pilsētā grupa māņticīgu cilvēku uzskata, ka autobusa biļete ir laimīga, ja tās numuru ciparu summa ir $18$, bet otra grupa par laimīgu uzskata tādu biļeti, kurai pirmo trīs ciparu summa vienāda ar pēdējo trīs ciparu summu. Noskaidrot, cik ir tādu autobusa biļešu numuru, kurus abas māņticīgo cilvēku grupas reizē uzskata par laimīgām. (Numurā ir $6$ cipari, pirmais cipars var būt arī $0$.)

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim biļetes numuru ar $\overline{abcdef}$. Pēc uzdevuma nosacījumiem $a+b+c=d+e+f$. Jānoskaidro, cik dažādos veidos skaitli $9$ var izteikt kā $3$ ciparu summu. Uzrakstīsim virkni $11$ vieniniekus un divus no tiem aizstāsim ar "*":

$111*1*11111$.

Šim sadalījumam viennozīmīgi atbilst ciparu summa (piemēram, konkrētajā gadījumā summa $3+1+5$). Izvēlēties divas zvaigznītes no $11$ elementiem var $C_{11}^{2}=55$ veidos.

Tā kā katrā no trīs ciparu grupām mēs neatkarīgi varam izvēlēties trīs ciparus, kas summā dod $9$, tad kopējais laimīgo biļešu skaits ir $55\cdot 55=3025$.


# <lo-sample/> LV.NOL.1977.10.1

Atrisināt naturālos skaitļos vienādojumu

$$
11^x-8^y=1.
$$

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

Doto vienādojumu $11^x-8^y=1$ pārveidosim šādi:

$$
11^x-1=8^y.
$$

Vienādības kreisās puses pēdējais cipars ir $0$, bet labās puses izteiksmes pēdējais cipars nevar būt $0$; tātad vienādojumam nav atrisinājumu naturālos skaitļos.


# <lo-sample/> LV.NOL.1977.10.2

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
x^2+y^2=x+y,\\
x^4+y^4=\frac{1}{2}(x+y)^2.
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

No vienādojumu sistēmas

$$
\begin{cases}
x^2+y^2=x+y\\
x^4+y^4=\frac{1}{2}(x+y)^2.
\end{cases}
$$

iegūstam

$$
\begin{aligned}
x^4+y^4&=\frac{1}{2}(x+y)^2=\frac{1}{2}(x^2+y^2)^2=\frac{1}{2}x^4+x^2y^2+\frac{1}{2}y^4 \Rightarrow\\
x^4+y^4&=2x^2y^2.
\end{aligned}
$$

No nevienādības starp vidējo aritmētisko un vidējo ģeometrisko seko, ka

$$
x^4+y^4\ge 2\sqrt{x^4y^4}=2x^2y^2,
$$

turklāt vienādība izpildās tikai tad, kad skaitļi $x^4$ un $y^4$ ir vienādi.

**(A)** Ja $x=-y$, tad $x^2+y^2=0 \Rightarrow x=y=0$.

**(B)** Ja $x=y$, tad no pirmā vienādojuma iegūstam

$$2x^2=2x \Rightarrow x=y=0 \text{ vai } x=y=1.$$


# <lo-sample/> LV.NOL.1977.10.3

Pierādīt, ka taisnleņķa trijstūrī pareiza nevienādība

$$
\frac{r^2}{m_a^2+m_b^2}\leq \frac{3-\sqrt{8}}{5}.
$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Taisnleņķa trijstūrim izpildās vienādības

$$m_a^2+m_b^2=\frac{5}{4}c^2,\quad r=\frac{a+b-c}{2}$$

un nevienādība $a+b \le c\sqrt{2}$ (pierādiet tās!).

Tātad

$$\frac{r^2}{m_a^2+m_b^2}=\frac{(a+b-c)^2}{5c^2}\le \frac{c^2(\sqrt{2}-1)^2}{5c^2}=\frac{3-\sqrt{8}}{5}.$$


# <lo-sample/> LV.NOL.1977.10.4

Dots kubs $ABCDA_1B_1C_1D_1$. Uz šķautnes $AA_1$ atzīmēts viduspunkts $M$, bet skaldnes $ABCD$ plaknē dota taisne $t$. Caur taisni $t$ un punktu $M$ novilkta plakne $P$. Konstruēt figūru, kas veidojas, plaknei $P$ šķeļoties ar kubu, ja taisne $t$ krusto šķautnes $AB$ un $BC$ iekšējos punktos (skat 27.3. zīm.).

![](LV.NOL.1977.10.4.png){ width=200px }

27.3 zīm.

Noskaidrot, kāds malu skaits var būt šķēluma daudzstūrim atkarībā no $t$ stāvokļa, ja $t$ stāvoklis plaknē $ABCD$ ir patvaļīgs. Katru gadījumu ilustrēt ar zīmējumu.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Konstrukcijas gaita ir sekojoša (skat. 27.7. zīm.):

![](LV.NOL.1977.10.4A.png){ width=300px }

27.7. zīm.

$$MK \cap BB_1=R;$$

šis punkts pieder šķēluma plaknei un plaknei $BB_1C_1C$.

$$RL \cap CC_1=N;$$

$$RL \cap B_1C_1=T.$$

Punkts $T$ pieder šķēluma plaknei un plaknei $A_1B_1C_1D_1$.

$$MK \cap A_1B_1=S.$$

Punkts $S$ pieder šķēluma plaknei un plaknei $A_1B_1C_1D_1$.

$$ST \cap A_1B_1=Q;$$

$$
ST\cap B_1C_1=P.
$$

Meklējamais šķēlums ir sešstūris $KMQPNL$.

Šķēlumā var izveidoties arī piecstūris, ja šķēluma plakne krusto nogriezni $BB_1$ tā iekšējā punktā.


# <lo-sample/> LV.NOL.1977.10.5

Pierādīt nevienādību

$$
\frac{\sin^{n+2}x}{\cos^n x}+\frac{\cos^{n+2}x}{\sin^n x}\geq 1,\ \text{ja }0<x<\frac{\pi}{2},\ n\in N.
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

Dotā nevienādība ir ekvivalenta nevienādībai

$$
\frac{\sin^{n+2}x}{\cos^n x}+\frac{\cos^{n+2}x}{\sin^n x}\geq \sin^2 x+\cos^2 x \Longleftrightarrow
$$

$$
\frac{\sin^{n+2}x-\cos^{n+2}x}{\cos^n x}+\frac{\cos^{n+2}x-\sin^{n+2}x}{\sin^n x}\geq 0 \Longleftrightarrow
$$

$$
\frac{\left(\sin^{n+2}x-\cos^{n+2}x\right)\cdot\left(\sin^n x-\cos^n x\right)}{\cos^n x\cdot\sin^n x}\geq 0 \Longleftrightarrow
$$

$$
\left(\sin^{n+2}x-\cos^{n+2}x\right)\cdot\left(\sin^n x-\cos^n x\right)\geq 0.
$$

Ja $\sin x\geq \cos x$, tad abi reizinātāji ir nenegatīvi, un viss reizinājums ir pozitīvs; ja $\sin x<\cos x$, tad abi reizinātāji ir negatīvi, un viss reizinājums ir pozitīvs.


# <lo-sample/> LV.NOL.1977.11.1

Atrisināt naturālos skaitļos vienādojumu

$$
11^x-8^y=1.
$$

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

Doto vienādojumu $11^x-8^y=1$ pārveidosim šādi:

$$
11^x-1=8^y.
$$

Vienādības kreisās puses pēdējais cipars ir $0$, bet labās puses izteiksmes pēdējais cipars nevar būt $0$; tātad vienādojumam nav atrisinājumu naturālos skaitļos.


# <lo-sample/> LV.NOL.1977.11.2

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
\cos x+\dfrac{1}{\cos x}=9\operatorname{tg} y,\\[6pt]
\sin x+\dfrac{1}{\sin x}=\dfrac{1}{2}\operatorname{ctg} y.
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

Sareizināsim divus dotos vienādojumus:

$$
\left(\cos x+\frac{1}{\cos x}\right)\cdot\left(\sin x+\frac{1}{\sin x}\right)=\frac{9}{2}\Rightarrow
$$

$$
\frac{(\cos^2 x+1)(\sin^2 x+1)}{\cos x\sin x}=\frac{9}{2}\Rightarrow
$$

$$
\frac{\cos^2 x\sin^2 x+2}{\cos x\sin x}=\frac{9}{2}\Rightarrow
$$

$$
\sin x\cos x+\frac{2}{\sin x\cos x}=\frac{9}{2}.
$$

Apzīmēsim $t=\sin 2x$; tad iegūsim

$$
\frac{t}{2}+\frac{4}{t}=\frac{9}{2}\Rightarrow t_1=1,\ t_2=8\ (\text{neder}).
$$

Tātad $\sin 2x=1$; un

$$
x=\frac{\pi}{4}+\pi k,\quad
y=\operatorname{arctg}\frac{1}{9}\left(\sqrt{2}+\frac{1}{\sqrt{2}}\right)+\pi n,\quad k,n\in Z.
$$


# <lo-sample/> LV.NOL.1977.11.3

Atrast tās parametra $a$ vērtības, ar kurām funkcijas

$$
f(x)=x^2+(a+1)^2+2|x+a-1|
$$

minimums lielāks nekā $4$.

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

Atbilde: $a\in(-\infty,-\sqrt{2})\cup(\sqrt{2},\infty)$.


# <lo-sample/> LV.NOL.1977.11.4

Vai vienādsānu taisnleņķa trijstūri var sagriezt galīgā skaitā šaurleņķa trijstūru? Atbildi pamatot.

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

Jā, to var izdarīt, piemēram, tā, kā parādīts 27.8. zīm.

![](LV.NOL.1977.11.4A.png){ width=150px }

27.8. zīm.


# <lo-sample/> LV.NOL.1977.11.5

Perpendikulāri plaknei krīt paralēlu staru kūlis. Jūsu rīcībā ir taisnstūra paralēlskaldnis, kura šķautņu garumi ir $3$ cm, $4$ cm un $5$ cm. Atrast maksimālo ēnas laukumu, kādu var iegūt plaknē ar šo paralēlskaldni. Atbildi pamatot.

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

Taisnstūra paralēlskaldņa ortogonālā projekcija (ēna) attēlota 27.9. zīmējumā,

![](LV.NOL.1977.11.5A.png){ width=250px }

27.9. zīm.

Tā kā $S_{A_1D_1D}=\frac{1}{2}S_{A_1D_1DA}$, $S_{D_1A_1C_1}=\frac{1}{2}S_{A_1B_1C_1D_1}$, $S_{DD_1C_1}=\frac{1}{2}S_{DD_1C_1C}$, tad ēnas laukums ir vienāds ar divkāršotu trijstūra $A_1C_1D$ laukumu. Trijstūra laukums projekcijā ir maksimālais, ja staru kūlis perpendikulārs trijstūra plaknei; tad trijstūra ēnas laukums ir vienāds ar trijstūra laukumu, ko aprēķina pēc Herona formulas. Iegūstam, ka taisnstūra mestās ēnas maksimālais laukums ir $\sqrt{769}\ \text{cm}^2$.
