# <lo-sample/> LV.TST.1977.8_9.1

Atrisināt vienādojumu $x(x+1)=4y(y+1)$ naturālos skaitļos.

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

Pieņemsim, ka vienādojumam eksistē atrisinājums naturālos skaitļos $(x,y)$. Tad

$$
x^2+x-4y(y+1)=0,\quad x=\frac{-1\pm\sqrt{1+16y+16y^2}}{2}.
$$

Tā kā $x$ ir naturāls skaitlis, tad $16y^2+16y+1$ ir jābūt naturāla skaitļa kvadrātam, bet tas nav iespējams, jo šis skaitlis atrodas starp diviem sekojošiem naturālu skaitļu kvadrātiem:

$$
(4y+1)^2<16y^2+16y+1<(4y+2)^2.
$$


# <lo-sample/> LV.TST.1977.8_9.2

Divas riņķa līnijas krustojas. Izveidojas trīs ierobežoti plaknes apgabali. Pierādīt, ka neeksistē trešā riņķa līnija, kas katru no šiem trim apgabaliem sadala divās daļās ar vienādiem laukumiem.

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

Pieņemsim, ka šāda riņķa līnija eksistē. Tad tā dala uz pusēm arī katra sākotnējā riņķa laukumu. Tāpēc tai ir jāsatur iekšpusē arī taisnes nogriezni, kas savieno sākotnējo riņķa līniju centrus. Bet, tā kā šis nogrieznis dala abu sākotnējo riņķu šķēlumu vienlielās daļās, tad trešā riņķa līnija šo šķēlumu nedala vienlielās daļās (tās iekšpusē atrodas lielāka daļa).


# <lo-sample/> LV.TST.1977.8_9.3

Pa apli uzrakstīti $30$ nenegatīvi skaitļi, kuru summa ir $1$. Katrs skaitlis vienāds ar to divu skaitļu starpības absolūto vērtību, kuri seko aiz šī skaitļa pulksteņa rādītāja virzienā. Atrast uzrakstītos skaitļus.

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

Apzīmējam ar $M$ vislielāko no uzrakstītajiem skaitļiem (ja tādu ir vairāki, tad vienu no tiem), bet tam pulksteņa rādītāja kustības virzienā sekojošos skaitļus -- ar $x$ un $y$. Tad $M=|x-y|$. Tā kā $0\le x,y\le M$, tad vai nu $x=0,\ y=M$, vai arī $x=M,\ y=0$. Abos gadījumos iegūstam, ka uzrakstītie skaitļi ir

$$
M,M,0,M,M,0,\ldots,M,M,0.
$$

Tā kā visu skaitļu summa ir $1$, tad $M=\frac{1}{20}$.


# <lo-sample/> LV.TST.1977.8_9.4

Gliemezis pārvietojas ar mainīgu ātrumu. Sešu minūšu laikā to novēroja vairāki cilvēki, turklāt nevienu brīdi gliemezis nepalika bez uzraudzības. Bija brīži, kad gliemezi vienlaikus novēroja vairāki novērotāji. Katrs cilvēks novēroja gliemezi tieši vienu minūti un konstatēja, ka šīs minūtes laikā gliemezis pārvietojies tieši par $10\ \text{cm}$. Kāds ir lielākais attālums, ko šajās sešās minūtēs varēja veikt gliemezis?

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

Maksimālais attālums ir $1$ m.

**(A)** Parādīsim, ka var gadīties, ka gliemezis nolien $1$ m. $10$ novērotāji novēros gliemezi šādos laika intervālos:

$$
[0;1],\ [0{,}6;1{,}6],\ [1{,}2;2{,}2],\ [1{,}7;2{,}7],\ [2{,}4;3{,}4],
$$

$$
[2{,}8;3{,}8],\ [3{,}6;4{,}6],\ [3{,}9;4{,}9],\ [4{,}8;5{,}8],\ [5;6].
$$

Ja laikā, kad gliemezi novēro viens novērotājs (tādu periodu ir $10$), gliemezis norāpo $10$ cm, bet pārējā laikā nekustas, tad viņš norāpos $1$ m.

**(B)** *Lemma.* No novērotājiem var izvēlēties dažus tā, ka

1) visu laika periodu kāds no novērotājiem novēro gliemezi,

2) nevienā brīdī gliemezi nenovēro vairāk par $2$ novērotājiem.

Pierādījumā izmanto to, ka, ja kādā laika momentā gliemezi novēro vairāk par $2$ novērotājiem, tad var dažus no novērotājiem izmest, atstājot divus (pirmo un pēdējo no novērotājiem, kas redz doto brīdi).

Sanumurēsim izvēlētos novērotājus atbilstoši laikam, kad tie sāk novērot gliemezi. Tā kā nevienā no laika momentiem gliemezi nenovēro $3$ cilvēki, tad laika brīži novērotājiem ar nepāra (pāra) numuriem nepārklājas. Tā kā kopējais laiks ir $6$ minūtes, tad ir ne vairāk kā $5$ novērotāji ar nepāra numuriem un ne vairāk kā $5$ novērotāji ar pāra numuriem, t. i., kopā $10$. Tā kā katra novērotāja laika sprīdī gliemezis nolien $10$ cm, tad kopējais gliemeža veiktais attālums nepārsniedz $1$ m.


# <lo-sample/> LV.TST.1977.8_9.5

Dots šaha galdiņš ar $1000 \cdot 1000$ rūtiņām. Uz tā atrodas melnais karalis un $499$ baltie torņi. Baltie un melnie izdara gājienus pēc kārtas. Pierādīt, ka neatkarīgi no sākotnējā figūru novietojuma un balto gājieniem melno karalis var nostāties pa sitienam kādam no torņiem.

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

Šaha galdiņa lauciņus apzīmēsim ar pāriem $(i,\ j)$, $1\le i,j\le1000$. Sākumā karalis aiziet uz lauciņu $(2,\ 2)$. Ja $1.$ horizontālē vai vertikālē atrodas kāds tornis, tad melnais karalis ar nākošo gājienu uzvar. Tāpēc aplūkosim gadījumu, kad visi torņi atrodas augstāk un pa labi no karaļa. Tad karalis pa diagonāli dodas uz lauciņu $(999,\ 999)$. Tas izpilda $997$ gājienus. Pa šo laiku visiem torņiem jāpārvietojas pa kreisi un zemāk no karaļa, tātad jāizdara $2\cdot499=998$ gājieni, bet tam nepietiek laika.


# <lo-sample/> LV.TST.1977.10.1

Trijplakņu kaktā novilktas visu trīs plakano leņķu bisektrises. Pierādīt, ka leņķi starp tām vai nu visi ir šauri, vai visi taisni, vai visi plati.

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

Uz katras kakta šķautnes novietosim vienības vektoru ar sākumu kakta virsotnē. Apzīmēsim tos ar $\bar a,\bar b,\bar c$. Tad vektori $\bar a+\bar b,\bar b+\bar c,\bar c+\bar a$ ies pa kakta plakano leņķu bisektrisēm. Atradīsim kosinusus leņķiem starp bisektrisēm:

$$
\cos\alpha_1=\frac{(\bar a+\bar b)(\bar b+\bar c)}{|\bar a+\bar b|\,|\bar b+\bar c|}=\frac{1+\bar a\cdot\bar b+\bar a\cdot\bar c+\bar b\cdot\bar c}{|\bar a+\bar b|\,|\bar b+\bar c|},
$$

$$
\cos\alpha_2=\frac{(\bar a+\bar b)(\bar a+\bar c)}{|\bar a+\bar b|\,|\bar a+\bar c|}=\frac{1+\bar a\cdot\bar b+\bar a\cdot\bar c+\bar b\cdot\bar c}{|\bar a+\bar b|\,|\bar a+\bar c|},
$$

$$
\cos\alpha_3=\frac{(\bar a+\bar c)(\bar b+\bar c)}{|\bar a+\bar c|\,|\bar b+\bar c|}=\frac{1+\bar a\cdot\bar b+\bar a\cdot\bar c+\bar b\cdot\bar c}{|\bar a+\bar c|\,|\bar b+\bar c|}.
$$

Izmantojam to, ka $\bar a\cdot\bar a=\bar b\cdot\bar b=\bar c\cdot\bar c=1$. Redzam, ka visi kosinusi vienlaicīgi ir vai nu negatīvi, vai $0$, vai pozitīvi.


# <lo-sample/> LV.TST.1977.10.2

$P(x)$ ir polinoms ar veseliem koeficientiem; $a$, $b$ un $c$ -- dažādi veseli skaitļi. Dots, ka $P(a)=P(b)=P(c)=1$. Pierādīt, ka vienādojumam $P(x)=0$ nav atrisinājumu veselos skaitļos.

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

*Lemma.* Ja $P(x)$ ir polinoms ar veseliem koeficientiem, tad visiem veseliem skaitļiem $a$ un $b$ $P(b)-P(a)$ dalās ar $b-a$.

Pierādījums seko no tā, ka $b^n-a^n$ dalās ar $b-a$.

Pieņemsim, ka $x_0$ ir vienādojuma $P(x)=0$ vesela sakne. Tad

$$
1=P(a)-P(x_0)=P(b)-P(x_0)=P(c)-P(x_0)
$$

dalās ar $a-x_0$, $b-x_0$, $c-x_0$. Bet skaitlis $1$ nevar dalīties ar trim dažādiem skaitļiem.


# <lo-sample/> LV.TST.1977.10.3

Pierādīt, ka starp jebkuriem $24$ cilvēkiem var atrast vai nu $4$ tādus, kas visi savā starpā pazīstami, vai arī $4$ tādus, starp kuriem pat divi nav savā starpā pazīstami.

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

Izvēlamies vienu cilvēku $A$. Starp atlikušajiem $23$ cilvēkiem ir vai nu vismaz $12$ tādi, ar kuriem $A$ ir pazīstams, vai vismaz $12$ tādi, ar kuriem $A$ nav pazīstams. Uzskatīsim, ka $A$ ir pazīstams ar $12$ cilvēkiem.

Izvēlamies starp šiem cilvēkiem kādu cilvēku $B$. Starp atlikušajiem ir vai nu vismaz $6$ tādi, ar kuriem $B$ ir pazīstams, vai arī vismaz $6$ tādi, ar kuriem $B$ nav pazīstams.

**(A)** Starp atlikušajiem $11$ ir vismaz $6$ tādi, ar kuriem $B$ ir pazīstams. Ja starp šiem $6$ ir divi, kas savstarpēji pazīstami, tad tie kopā ar $A$ un $B$ veido meklējamo $4$ cilvēku grupu, kurā visi pazīst viens otru. Ja tādu divu nav, tad mums ir $6$ cilvēki, kas cits citu nepazīst.

**(B)** Starp atlikušajiem $11$ ir vismaz $6$ tādi, ar kuriem $B$ nav pazīstams. Turpmāk aplūkosim tikai šos $6$ cilvēkus. Izvēlēsimies vienu no tiem -- $C$.

**(C)** Starp atlikušajiem pieciem ir $3$ tādi, ar kuriem $C$ ir pazīstams. Ja starp šiem $3$ kaut divi ir savstarpēji pazīstami, tad viņi kopā ar $C$ un $A$ veido prasīto četrinieku; ja tādu divu cilvēku nav, tad šie trīs kopā ar $B$ veido četrinieku, kurā neviens nepazīst otru.

**(D)** Starp atlikušajiem pieciem ir $3$ tādi, ar kuriem $C$ nav pazīstams. Ja starp šiem $3$ ir kaut divi, kas viens otru nepazīst, tad viņi kopā ar $B$ un $C$ veido prasīto grupu. Ja visi $3$ viens otru pazīst, tad viņi kopā ar $A$ veido grupu, kurā katrs pazīst katru.


# <lo-sample/> LV.TST.1977.10.4

Pierādīt, ka katru naturālu skaitli $x$ var bezgalīgi daudz veidos izsacīt formā

$$
x=\pm 1^2 \pm 2^2 \pm 3^2 \pm \cdots \pm n^2,
$$

kur $n$, kā arī plus un mīnus zīmes kvadrātu priekšā izvēlas atkarībā no $x$.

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

$$
1=1^2,\quad 2=-1^2-2^2-3^2+4^2,\quad 3=-1^2+2^2,\quad 4=-1^2-2^2+3^2.
$$

No vienādības

$$
A+4=A+(n+1)^2-(n+2)^2-(n+3)^2+(n+4)^2
$$

izriet, ka, ja skaitli $A$ var izteikt prasītajā veidā, tad arī skaitli $A+4$ var izteikt prasītajā veidā. Ar matemātisko indukciju pierādīts, ka katru naturālu skaitli var izteikt prasītajā veidā.

Pieskaitot un atņemot četrinieku, katram skaitlim var atrast bezgalīgi daudzas prasītā veida izteiksmes.


# <lo-sample/> LV.TST.1977.10.5

Skaitļu virkni $a_1$, $a_2$, $a_3$, ... veido šādi:

$$
a_1=1,\quad a_{n+1}=\frac{a_n}{2}+\sqrt{\frac{a_n^2}{4}+\frac{1}{a_n}},\text{ ja } n\ge 1.
$$

Pierādīt:

**(A)** šī virkne nav ierobežota,

**(B)** $a_{250}<10$.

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

**(A)** Pieņemsim, ka virkne ir ierobežota. Tā kā virkne ir monotoni augoša, tad tai eksistē robeža $c$. Dotajā vienādībā, pārejot uz robežu pie $n \to \infty$, iegūstam

$$
c=\frac{c}{2}+\sqrt{\frac{c^2}{4}+\frac{1}{c}},
$$

no kurienes $\frac{1}{c}=0$, kas nav iespējams. Tātad virkne nav ierobežota.

**(B)** Kāpinot doto vienādību kubā, pakāpeniski iegūstam

$$
\begin{aligned}
a_{n+1}^3
&=\frac{a_n^3}{2}+\frac{3}{2}+\frac{a_n}{2}\sqrt{1+\frac{4}{a_n^3}}\left(a_n^2+\frac{1}{a_n}\right)\\
&<\frac{a_n^3}{2}+\frac{3}{2}+\frac{a_n}{2}\left(1+\frac{2}{a_n^3}\right)\left(a_n^2+\frac{1}{a_n}\right)\\
&=a_n^3+3+\frac{1}{a_n^3}\leq a_n^3+4.
\end{aligned}
$$

No šejienes iegūstam, ka $a_{250}^3 \leq 1+4\cdot 249$. Tātad $a_{250}\leq \sqrt[3]{997}<10$.


# <lo-sample/> LV.TST.1977.11.1

Uz viesībām atnāca $m$ skolēni un katrs atnesa $10$ konfektes. Tās kaut kā salika uz $m$ šķīvīšiem pa $10$ konfektēm uz katra. Pierādīt, ka šķīvīšus skolēniem var izdalīt tā, lai katram tiktu vismaz viena viņa atvestā konfekte.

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

Pieņemsim, ka šķīvīši kaut kā sadalīti starp skolēniem. Ja katram jau tikusi kaut kāda viņa atnestā konfekte, tad viss kārtībā. Pretējā gadījumā ir tāds skolēns $A_1$, kurš saņēmis šķīvīti bez savām konfektēm.

Var pierādīt, ka tādā gadījumā var atrast tādus skolēnus $A_2$, $A_3$, ... , $A_n$, ka uz $A_2$ šķīvīša ir $A_1$ atnestā konfekte, uz $A_3$ šķīvīša ir $A_2$ atnestā konfekte, ... , uz $A_n$ šķīvīša ir $A_{n-1}$ atnestā konfekte, uz $A_1$ šķīvīša ir $A_n$ atnestā konfekte. Izdarot maiņas pa ciklu, visiem skolēniem $A_1$, $A_2$, ... , $A_n$ būs šķīvīši ar viņu atnestajām konfektēm.

Tā kā katru reizi pēc šādas operācijas skolēnu skaits, kas saņēmuši savu konfekti, palielinās, tad pēc galīga soļu skaita visiem skolēniem uz šķīvīša tiks sava konfekte.


# <lo-sample/> LV.TST.1977.11.2

Polinoms $P(x)=ax^4+bx^3+cx^2+dx+e$ ir ar šādu īpašību: ja $|x|\leq 1$, tad $|P(x)|\leq 1$. Pierādīt, ka $|a|\leq 8$.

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

Ņemot $x$ vērtības $1$, $-1$, $0$, $\frac{1}{\sqrt{2}}$, $-\frac{1}{\sqrt{2}}$, iegūstam nevienādības

$$
(1)\quad |a+b+c+d+e|\leq 1,
$$

$$
(2)\quad |a-b+c-d+e|\leq 1,
$$

$$
(3)\quad |e|\leq 1,
$$

$$
(4)\quad \left|\frac{a}{4}+\frac{b}{2\sqrt{2}}+\frac{c}{2}+\frac{d}{\sqrt{2}}+e\right|\leq 1,
$$

$$
(5)\quad \left|\frac{a}{4}-\frac{b}{2\sqrt{2}}+\frac{c}{2}-\frac{d}{\sqrt{2}}+e\right|\leq 1.
$$

No $(1)$ un $(2)$ izriet, ka

$$
(6)\quad 2|a+c+e|\leq |a+b+c+d+e|+|a-b+c-d+e|\leq 2.
$$

Līdzīgi no $(4)$ un $(5)$ izriet, ka

$$
(7)\quad \left|\frac{a}{2}+c+2e\right|\leq 2.
$$

No $(6)$ un $(7)$ izriet, ka

$$
(8)\quad \left|\frac{a}{2}-e\right|\leq 3.
$$

No $(8)$ un $(3)$ izriet, ka

$$
\left|\frac{a}{2}\right|=\left|\frac{a}{2}-e+e\right|\leq \left|\frac{a}{2}-e\right|+|e|\leq 4,
$$

jeb $|a|\leq 8$.

Vienīgais polinoms, kuram izpildās uzdevuma nosacījumi un $a=8$, ir $8x^4-8x^2+1$.


# <lo-sample/> LV.TST.1977.11.3

Skaitļu virkni $a_1$, $a_2$, $a_3$, ... veido šādi:

$$
a_1=1,\quad a_{n+1}=\frac{a_n}{2}+\sqrt{\frac{a_n^2}{4}+\frac{1}{a_n}},\text{ ja } n\ge 1.
$$

Pierādīt:

**(A)** šī virkne nav ierobežota,

**(B)** $a_{250}<10$.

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

**(A)** Pieņemsim, ka virkne ir ierobežota. Tā kā virkne ir monotoni augoša, tad tai eksistē robeža $c$. Dotajā vienādībā, pārejot uz robežu pie $n\to\infty$, iegūstam

$$
c=\frac{c}{2}+\sqrt{\frac{c^2}{4}+\frac{1}{c}},
$$

no kurienes $\frac{1}{c}=0$, kas nav iespējams. Tātad virkne nav ierobežota.

**(B)** Kāpinot doto vienādību kubā, pakāpeniski iegūstam

$$
\begin{aligned}
a_{n+1}^3
&=\frac{a_n^3}{2}+\frac{3}{2}+\frac{a_n}{2}\sqrt{1+\frac{4}{a_n^3}}\left(a_n^2+\frac{1}{a_n}\right)\\
&<\frac{a_n^3}{2}+\frac{3}{2}+\frac{a_n}{2}\left(1+\frac{2}{a_n^3}\right)\left(a_n^2+\frac{1}{a_n}\right)\\
&=a_n^3+3+\frac{1}{a_n^3}\leq a_n^3+4.
\end{aligned}
$$

No šejienes iegūstam, ka $a_{250}^3\leq 1+4\cdot 249$. Tātad $a_{250}\leq \sqrt[3]{997}<10$.


# <lo-sample/> LV.TST.1977.11.4

Atrisināt naturālos skaitļos vienādojumu $x(x+1)=p^{2n}\cdot y(y+1)$, ja $p$ -- pirmskaitlis, $n$ -- naturāls skaitlis.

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

Tā kā $x$ un $x+1$ ir savstarpēji pirmskaitļi, tad vai nu $x$, vai $x+1$ dalās ar $p^{2n}$. Abos gadījumos $x+1\geq p^{2n}$. Pamatsakarību pārveidojam formā

$$
p^{2n}-1=\left(p^n(2y+1)+(2x+1)\right)\left(p^n(2y+1)-(2x+1)\right).
$$

Tātad

$$
p^{2n}-1\geq p^n(2y+1)+(2x+1)>2x+1.
$$

No šejienes $p^{2n}>2x+2\geq 2p^{2n}$. Iegūta pretruna, kas pierāda, ka dotajam vienādojumam nav atrisinājumu naturālos skaitļos.


# <lo-sample/> LV.TST.1977.11.5

Dots kvadrāts. Kāds ir mazākais taisnu griezienu skaits, kāds jāizdara, lai sagrieztu kvadrātu tādās daļās, starp kurām būtu $100$ divdesmitstūru? Ar vienu griezienu nevar griezt vairākus gabalus.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vienu reizi griežot, kopējais apgabalu skaits palielinās par $1$. Pēc $n$ griezieniem kopējais apgabalu skaits būs $n+1$. Ar katru griezienu kopējais virsotņu skaits var pieaugt par $2$, $3$ vai $4$. Tātad pēc $n$ griezieniem virsotņu skaits nepārsniedz $4n+4$.

Ja pēc $x$ griezieniem būs radušies $100$ divdesmitstūru, tad citu apgabalu skaits būs vismaz $3(x-99)+100\cdot 20=3x+1703$. Tātad

$$
3x+1703\le 4x+4;\quad x\ge 1699.
$$

Parādīsim, ka ar $1699$ griezieniem uzdevuma prasību var izpildīt. Vispirms ar $99$ griezieniem sagriežam kvadrātu $100$ taisnstūros, bet pēc tam katru taisnstūri, $16$ reizes nogriežot stūrus, pārveidojam par $20$-stūri. Kopējais griezienu skaits ir

$$
99+16\cdot 100=1699.
$$
