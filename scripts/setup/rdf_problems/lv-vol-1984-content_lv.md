# <lo-sample/> LV.VOL.1984.8.1

Atrast

**(A)** visu to naturālo skaitļu summu, kas nepārsniedz $1000$ un dalās ar $5$;

**(B)** visu to naturālo skaitļu summu, kas nepārsniedz $1000$ un dalās vai nu ar $3$, vai ar $5$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Šādi skaitļi veido aritmētisku progresiju ar $200$ locekļiem, kurā pirmais loceklis ir $5$ un pēdējais – $1000$. Tāpēc $S_1=\frac{5+1000}{2}\cdot 200=100500$.

**(B)** Skaitļi, kas dalās ar $3$, veido aritmētisku progresiju, kuras summa ir $S_2=166833$. Skaitļi, kas dalās ar $15$, veido aritmētisku progresiju, kuras summa ir $S_3=33165$. Meklējamā summa ir $S_1+S_2-S_3=234168$.


# <lo-sample/> LV.VOL.1984.8.2

Vai var atrast tādus divus skaitļus $a$ un $b$, lai vienlaikus būtu spēkā šādas īpašības:

**(A)** $|a-b|\ge 1984$;

**(B)** vienādojumam $ax^2+(a+b)x+b=x$ nav atrisinājumu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A), (B)** Vienādojumu pārveido formā

$$
ax^2+(a+b-1)x+b=0.
$$

Tā diskriminants ir $D=(a+b-1)^2-4ab=(a-b)^2-2(a+b)+1$. Varam izvēlēties $a-b=1984$ un $a+b=1984^2+1$; tad $D<0$. Tātad $a$ un $b$ var atrast no sistēmas

$$
\begin{cases}
a-b=1984,\\
a+b=1984^2+1.
\end{cases}
$$


# <lo-sample/> LV.VOL.1984.8.3

Trijstūrī $ABC$ novilktas iekšējo leņķu bisektrises, kas to sadala $6$ mazos trijstūrīšos. Zināms, ka četriem no šiem trijstūrīšiem laukumi ir vienādi. Pierādīt, ka

**(A)** $ABC$ ir vienādsānu trijstūris;

**(B)** $ABC$ ir regulārs trijstūris.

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

**(A)** No četriem trijstūriem ar vienādu laukumu divi atrodas pie vienas un tās pašas malas. Pieņemsim, ka tie ir $AOE$ un $BOE$.

![](LV.VOL.1984.8.3A.png){ width=200px }

34.3. zīm.

Šiem trijstūriem augstums no virsotnes $O$ ir viens un tas pats, tātad $AE=EB$. Tātad bisektrise $CE$ ir arī trijstūra $ACB$ mediāna. Tātad $ACB$ ir vienādsānu trijstūris.

**(B)** Pieņemsim, ka $AC=BC=a$, bet $AB=c$. Apzīmēsim trijstūra ievilktās riņķa līnijas rādiusu ar $r$. Tad sešu mazo trijstūrīšu laukumi veido trīs vienādu laukumu pārus:

$$
\frac{rc}{4},\quad \frac{rc}{4};
$$

$$
\frac{r}{2}\cdot \frac{ac}{a+c},\quad \frac{r}{2}\cdot \frac{ac}{a+c};
$$

$$
\frac{r}{2}\cdot \frac{a^2}{a+c},\quad \frac{r}{2}\cdot \frac{a^2}{a+c}.
$$

Tā kā četri laukumi ir vienādi, tad divām no šīm trim vērtībām jābūt vienādām. Ja

$$
\frac{c}{2}=\frac{ac}{a+c},
$$

tad $c(a+c)=2ac$, tātad $c=a$. Ja

$$
\frac{ac}{a+c}=\frac{a^2}{a+c},
$$

tad arī $c=a$. Ja

$$
\frac{c}{2}=\frac{a^2}{a+c},
$$

tad $c^2+ac=2a^2$, jeb $(c-a)(c+2a)=0$, un atkal $c=a$. Tātad visas trijstūra malas ir vienādas, un $ABC$ ir regulārs trijstūris.


# <lo-sample/> LV.VOL.1984.8.4

Kubam katra skaldne sadalīta $4$ vienādos kvadrātos. Katrs no iegūtajiem $24$ kvadrātiem nokrāsots balts, melns vai sarkans. Zināms, ka nekādiem diviem vienā krāsā nokrāsotiem kvadrātiem nav kopīgas malas. Pierādīt, ka katrā krāsā nokrāsoti $8$ kvadrāti. Minēt kādu šādu krāsojuma piemēru.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kuba stūri veido $3$ kvadrāti; katriem diviem no tiem ir kopīga mala. Tātad katrā stūrī jāizmanto visas trīs krāsas, bet stūru pavisam ir $8$.

Zīmējumā parādīts pareizi iekrāsota kuba virsmas izklājums.

![](LV.VOL.1984.8.4A.png){ width=200px }


# <lo-sample/> LV.VOL.1984.8.5

Doti atsperu svari ar skalu, kuras iedaļas vērtība ir $1$ g, un četras monētas. Zināms, ka katra monēta sver vai nu $9$ g, vai $10$ g, bet nav zināms, cik ir viena tipa un cik otra tipa monētu (var pat gadīties, ka visas monētas ir viena tipa). Kā ar $3$ svēršanām noskaidrot katras monētas svaru? (Drīkst svērt arī vairākas monētas reizē.)

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmējam monētas ar $A$, $B$, $C$, $D$, bet to masas ar $a$, $b$, $c$, $d$. Ar pirmo svēršanu nosveram $A$ un $B$. Ja $a+b=18$ (resp. $a+b=20$), tad $a=b=9$ (resp. $a=b=10$); ar abām atlikušajām svēršanām nosveram atsevišķi $C$ un $D$.

Ja $a+b=19$, tad ar otro svēršanu nosveram $A$ un $C$. Ja $a+c=18$ (resp. $a+c=20$), esam noskaidrojuši $A$ un $C$ masas un varam aprēķināt arī $B$ masu; ar trešo svēršanu nosveram $D$.

Atliek aplūkot gadījumu, kad arī $a+c=19$. Tad skaidrs, ka $b=c$. Ar trešo svēršanu nosveram $B$, $C$ un $D$.

Ja $b+c+d=27$, tad $b=c=d=9$ un $a=10$.

Ja $b+c+d=28$, tad $b=c=9$ un $a=d=10$.

Ja $b+c+d=29$, tad $b=c=10$ un $a=d=9$.

Ja $b+c+d=30$, tad $b=c=d=10$ un $a=9$.


# <lo-sample/> LV.VOL.1984.9.1

Aplūkosim funkciju $f(x)=ax^3+bx^2+cx+d$ ($a,b,c,d$ -- konstantes). Dots, ka $g(x)=f'(x)$, $h(x)=g'(x)$, $t(x)=h'(x)$. Zināms, ka $t(6)=6$, $h(2)=2$, $g(3)=3$, $f(1)=1$. Aprēķināt $a$, $b$, $c$, $d$.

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

Aprēķinām, ka

$$
g(x)=3ax^2+2bx+c;
$$

$$
h(x)=6ax+2b;
$$

$$
t(x)=6a.
$$

No vienādības $t(6)=6$ atrodam $a=1$; tātad

$$
g(x)=3x^2+2bx+c;
$$

$$
h(x)=6x+2b.
$$

No vienādības $h(2)=2$ atrodam $b=-5$; tātad

$$
g(x)=3x^2-10x+c.
$$

No vienādības $g(3)=3$ atrodam $c=6$; tātad

$$
f(x)=x^3-5x^2+6x+d.
$$

No vienādības $f(1)=1$ atrodam $d=-1$.


# <lo-sample/> LV.VOL.1984.9.2

Plaknē doti $5$ punkti $A$, $B$, $C$, $D$ un $E$. Pierādīt, ka

**(A)** eksistē tāds punkts $M$, ka $\overrightarrow{MA}+\overrightarrow{MB}+\overrightarrow{MC}+\overrightarrow{MD}+\overrightarrow{ME}=\vec{0}$;

**(B)** eksistē tikai viens punkts ar tādu īpašību.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Punkts $M$ ir punktu kopas $A$, $B$, $C$, $D$, $E$ smaguma centrs.

**(A)** Izvēlēsimies patvaļīgu punktu $O$ un atradīsim vektoru summu $\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD}+\overrightarrow{OE}=\vec{a}$. Ja izvēlēsimies punktu $M$ tā, ka $\overrightarrow{OM}=\frac{1}{5}\vec{a}$, tad prasītā vienādība izpildīsies.

**(B)** Pieņemsim, ka atrasti divi tādi punkti $M_1$, $M_2$. Tad

$$
\overrightarrow{M_1A}+\overrightarrow{M_1B}+\overrightarrow{M_1C}+\overrightarrow{M_1D}+\overrightarrow{M_1E}=0
$$

un

$$
\overrightarrow{M_2A}+\overrightarrow{M_2B}+\overrightarrow{M_2C}+\overrightarrow{M_2D}+\overrightarrow{M_2E}=0.
$$

Atņemot pirmo vienādību no otrās, iegūstam $5\overrightarrow{M_2M_1}=0$; tātad punkti $M_1$ un $M_2$ sakrīt.


# <lo-sample/> LV.VOL.1984.9.3

Konstruēt kaut vienu funkciju $f(x)$, kas vienlaikus apmierina šādas trīs īpašības:

**(A)** $f(x)$ definēta visām $x$ vērtībām;

**(B)** eksistē divi tādi skaitļi $a$ un $b$, ka $|f(a)-f(b)|\ne |a-b|$;

**(C)** ja $x-y$ ir racionāls skaitlis, tad $|f(x)-f(y)|=|x-y|$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piemēram, der funkcija

$$
f(t)=
\begin{cases}
t, & \text{ja } t\in \mathbb{Q},\\
t+1, & \text{ja } t\notin \mathbb{Q}.
\end{cases}
$$

**(A)** Tā ir definēta visām $t$ vērtībām.

**(B)** Var ņemt, piemēram, $a=0$, $b=\sqrt2$; tad $|f(a)-f(b)|=\sqrt2+1\ne \sqrt2=|a-b|$.

**(C)** Ja $x-y$ ir racionāls skaitlis, tad $x$ un $y$ abi ir racionāli vai abi ir iracionāli. Abos gadījumos $f(x)-f(y)=x-y$, tātad $|f(x)-f(y)|=|x-y|$.


# <lo-sample/> LV.VOL.1984.9.4

Autobusā brauc $10$ cilvēki. Ir zināms, ka starp jebkuriem trim no šiem cilvēkiem vismaz divi ir savā starpā pazīstami. Pierādīt, ka starp šiem $10$ cilvēkiem var atrast četrus, kas visi ir pa pāriem savā starpā pazīstami.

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

Izvēlēsimies vienu cilvēku $A$. Ja eksistē tādi $4$ cilvēki, kas nav pazīstami ar $A$, tad tie veido prasīto četrinieku.

Atliek aplūkot gadījumu, kad tādu $4$ cilvēku, kas nav pazīstami ar $A$, nav. Tātad varam autobusā izdalīt $6$ cilvēku grupu $S$, kurā visi pazīst $A$. Vienu no šīs grupas locekļiem apzīmēsim ar $B$.

**(A)** $B$ grupā $S$ pazīst ne vairāk kā divus cilvēkus; tātad nepazīst vismaz trīs tās locekļus $X$, $Y$, $Z$. Tādā gadījumā $X$, $Y$, $Z$ visi pazīst viens otru, un kopā ar $A$ tie sastāda prasīto četrinieku.

**(B)** $B$ grupā $S$ pazīst vismaz $3$ cilvēkus $X$, $Y$, $Z$. Skaidrs, ka vismaz divi no tiem savā starpā pazīstami; pieņemsim, ka tie ir $X$ un $Y$. Tad par prasītajiem $4$ cilvēkiem var ņemt $A$, $B$, $X$, $Y$.


# <lo-sample/> LV.VOL.1984.9.5

Jānis iedomājies naturālu skaitli no $1$ līdz $16$. Andris drīkst viņam uzdot jautājumus, uz kuriem jāatbild ar “jā” vai “nē”.

**(A)** Kā Andris var noskaidrot iedomāto skaitli, uzdodot $4$ jautājumus, ja visas Jāņa atbildes ir pareizas?

**(B)** Kā Andris var noskaidrot iedomāto skaitli, uzdodot $7$ jautājumus, ja uz vienu jautājumu Jānis drīkst atbildēt nepareizi (bet drīkst arī uz visiem jautājumiem atbildēt pareizi)?

**(C)** Vai **(A)** gadījumā Andris var noskaidrot iedomāto skaitli, uzdodot tikai $3$ jautājumus?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructProcedure
* _questionType:B: QTY_ConstructProcedure
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ar pirmo jautājumu Andris noskaidro, vai šis skaitlis ir no $1$ līdz $8$, vai no $9$ līdz $16$. Paliek $8$ skaitļi. Pēc otrā jautājuma paliks $4$ skaitļi, pēc trešā – $2$ skaitļi, pēc ceturtā – viens skaitlis.

**(B)** Iedomāto skaitli apzīmēsim ar $N$ un skaitli $N-1$ pierakstīsim divnieku sistēmā ar četriem cipariem:
$N-1=(x_1x_2x_3x_4)_2$, kur $x_i$ ir $0$ vai $1$.

Andris uzdod šādus $7$ jautājumus:

vai $x_1=1$;

vai $x_2=1$;

vai $x_3=1$;

vai $x_4=1$;

vai $x_1+x_2+x_3$ ir nepāra skaitlis;

vai $x_1+x_2+x_4$ ir nepāra skaitlis;

vai $x_1+x_3+x_4$ ir nepāra skaitlis.

Katram skaitlim atbilst $7$ pareizo atbilžu virkne. Viegli pārbaudīt, ka jebkurām divām dažādām $x_1,x_2,x_3,x_4$ vērtību četriniekām šīs $7$ atbilžu virknes atšķiras vismaz trijās vietās. Tāpēc, ja nepareiza ir ne vairāk kā viena atbilde, iegūtā atbilžu virkne no īstās virknes atšķiras ne vairāk kā vienā vietā un nevar būt tikpat tuvu nevienai citai virknei. Tātad Andris viennozīmīgi nosaka iedomāto skaitli.

**(C)** Ar trim jautājumiem nepietiek, jo atbilžu variantu ir $8$, bet skaitļu ir $16$.


# <lo-sample/> LV.VOL.1984.10.1

Pierādīt identitāti

$$\cos^8\alpha-\sin^8\alpha=\cos 2\alpha\left(1-\frac{1}{2}\sin^2 2\alpha\right).$$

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
\begin{aligned}
\cos^8 \alpha-\sin^8 \alpha
&=(\cos^4 \alpha+\sin^4 \alpha)(\cos^4 \alpha-\sin^4 \alpha)=\\
&=((\cos^2 \alpha+\sin^2 \alpha)^2-2\sin^2 \alpha \cos^2 \alpha)(\cos^2 \alpha-\sin^2 \alpha)(\cos^2 \alpha+\sin^2 \alpha)=\\
&=\left(1-\frac{1}{2}\sin^2 2\alpha\right)\cdot \cos 2\alpha.
\end{aligned}
$$


# <lo-sample/> LV.VOL.1984.10.2

Skolotāja uzrakstīja uz tāfeles naturālu skaitli $n$. Pirmais skolēns apgalvoja, ka $n$ dalās ar $2$. Otrais skolēns apgalvoja, ka $n$ dalās ar $3$. Trešais skolēns apgalvoja, ka $n$ dalās ar $4$, un tā tālāk. Trīsdesmitais skolēns apgalvoja, ka $n$ dalās ar $31$.

Ir zināms, ka divu skolēnu apgalvojumi ir aplami, bet $28$ – patiesi, turklāt abos aplamajos apgalvojumos runa ir par dalīšanos ar skaitļiem, kas viens no otra atšķiras par $1$. Kuri apgalvojumi ir aplami?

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

Apzīmēsim skaitļus, ar kuriem $n$ nedalās, ar $x$ un $x+1$. Atzīmēsim divas šo skaitļu īpašības:

1) $x>15$; pretējā gadījumā no tā, ka skaitlis $n$ dalās ar $2x$, sekotu, ka tas dalās arī ar $x$.

2) $x$ vai $x+1$ nav izsakāmi kā divu savstarpēju pirmskaitļu $a$ un $b$ reizinājums. Pretējā gadījumā no skaitļa $n$ dalāmības ar $a$ un $b$ sekotu tā dalāmība ar $x$ vai $x+1$.

Pārbaudot $x$ vērtības no $16$ līdz $30$, redzam, ka der tikai vērtība $16$. Tātad nepareizi ir apgalvojumi par dalāmību ar $16$ un $17$.


# <lo-sample/> LV.VOL.1984.10.3

Kubs atrodas vienā pusē no plaknes $\alpha$. Pierādīt, ka tā virsotnes var sadalīt divās grupās tā, ka vienas grupas virsotņu attālumu summa līdz plaknei $\alpha$ ir vienāda ar otras grupas virsotņu attālumu summu līdz $\alpha$.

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

Aplūkosim divas kuba pretējās virsotnes $X$ un $Y$, un tā centru $O$ (tas ir nogriežņa $XY$ viduspunkts). No teorēmas par trapeces viduslīniju seko, ka attālumu summa no $X$ un $Y$ līdz plaknei $\alpha$ ir vienāda ar divkāršotu attālumu no $O$ līdz $\alpha$. Tātad, iekļaujot vienā grupā divus kuba pretējo virsotņu pārus, bet otrā grupā — atlikušos divus pretējo virsotņu pārus, uzdevuma prasības būs izpildītas.


# <lo-sample/> LV.VOL.1984.10.4

Apskatām labirintu, kura gaiteņi ir izliekta $n$-stūra visas malas un visas diagonāles. Kāds ir mazākais spuldžu skaits, kas jānovieto labirintā, lai to pilnīgi apgaismotu?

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

Pietiek ar $n-1$ lampām, kuras var novietot jebkurās $n-1$ labirinta virsotnēs. Tiešām, bez lampas paliek tikai viena virsotne, bet katram gaitenim ir gali divās virsotnēs.

Parādīsim, ka ar mazāk lampām nepietiek. Pieņemsim, ka labirintā izvietotas $n-2$ lampas. Apskatīsim virsotni $A$, kurā lampa nav novietota, un tos $n-1$ gaiteņus, kas iziet no $A$. Katra gaiteņa apgaismošanai vajag citu lampu (jo tiem nav citu kopīgu punktu bez $A$, bet punktā $A$ lampa nav novietota). Tātad vajadzīgas vismaz $n-1$ lampas.


# <lo-sample/> LV.VOL.1984.10.5

Pa apli pēc kārtas izrakstīti $64$ skaitļi $a_1; a_2; \ldots; a_{64}$; katrs no tiem ir $+1$ vai $-1$. Aprēķinām reizinājumus $b_1 = a_1 \cdot a_2; b_2 = a_2 \cdot a_3; b_3 = a_3 \cdot a_4; \ldots; b_{63} = a_{63} \cdot a_{64}; b_{64} = a_{64} \cdot a_1$ un pēc tam aizvietojam $a_1$ ar $b_1$, $a_2$ ar $b_2$, $\ldots$, $a_{64}$ ar $b_{64}$. Ar iegūto skaitļu sistēmu atkārtojam tādu pašu operāciju, ar iegūto atkal, utt. Pierādīt, ka kādreiz iegūsim situāciju, kurā visi $64$ skaitļi ir $+1$.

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

Pierādīsim, ka tā notiks gadījumā, ja pa apli izrakstīti $2^n$ skaitļi, $n=1; 2; 3; \ldots$, katrs no kuriem ir “$+1$” vai “$-1$”. Pierādījumā izmantosim matemātisko indukciju pēc $n$.

Ja $n=1$, tad pēc divām operācijām abi skaitļi būs vienādi ar $+1$.

Pieņemsim, ka apgalvojums pierādīts, ja $n=k$. Apskatīsim situāciju, kad $n=k+1$. Apzīmēsim skaitļus pēc kārtas ar

$$
x_1, y_1, x_2, y_2, x_3, y_3, \ldots, x_{2^k}, y_{2^k}.
$$

Pēc pirmā gājiena rodas situācija

$$
x_1 \cdot y_1,\ y_1 \cdot x_2,\ x_2 \cdot y_2,\ y_2 \cdot x_3,\ \ldots,\ x_{2^k} \cdot y_{2^k},\ y_{2^k} \cdot x_1.
$$

Ievērojot, ka $x_i^2=y_i^2=1$, pēc otrā gājiena veidojas situācija

$$
x_1 \cdot x_2,\ y_1 \cdot y_2,\ x_2 \cdot x_3,\ y_2 \cdot y_3,\ \ldots,\ x_{2^k} \cdot x_1,\ y_{2^k} \cdot y_1.
$$

Redzam, ka $2^{k+1}$ skaitļu gadījumā divi gājieni ir ekvivalenti vienam gājienam atsevišķi to $2^k$ skaitļu gadījumā, kas uzrakstīti pāra vietās: skaitļi $x_i$ reizinās neatkarīgi no skaitļiem $y_i$ un otrādi. Saskaņā ar induktīvo hipotēzi tie katrs atsevišķi pārveidosies par vieniniekiem.


# <lo-sample/> LV.VOL.1984.11.1

$ABCD$ – trijstūra piramīda. Pierādīt, ka

**(A)** šķautņu $AC$, $CB$, $AD$ un $DB$ viduspunkti atrodas vienā plaknē;

**(B)** plakne, kas novilkta caur šiem viduspunktiem, dala piramīdas tilpumu uz pusēm.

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

![](LV.VOL.1984.11.1A.png){ width=250px }

34.4. zīm.

**(A)** No trijstūra viduslīniju īpašības seko, ka $KM \parallel DC \parallel LN$. Tā $KM \parallel LN$, tad $K$, $M$, $L$, $N$ atrodas vienā plaknē.

**(B)** Daļu $AMNBLK$ sadalām divās daļās: trijstūra piramīdā $AMNK$ ar pamatu $AMN$ un virsotni $K$, kā arī četrstūra piramīdā $AKLBN$ ar virsotni $N$ un pamatu $AKLB$. Trijstūra piramīdas $AMNK$ pamata $AMN$ laukums ir ceturtdaļa no lielās piramīdas $ABCD$ pamata $ABC$ laukuma, bet augstums no $K$ -- puse no augstuma lielajā piramīdā no $D$. Tātad $AMNK$ tilpuma ir $\frac{1}{8}$ no $ABCD$ tilpuma. Līdzīgi $AKLB$ laukums ir $\frac{3}{4}$ no $ABD$ laukuma, bet augstums no $N$ pret $AKLB$ ir puse augstuma no $C$ pret $ABD$; tātad $AKLBN$ tilpums ir $\frac{3}{8}$ no $ABCD$ tilpuma. Atliek ievērot, ka

$$
\frac{1}{8}+\frac{3}{8}=\frac{1}{2}.
$$


# <lo-sample/> LV.VOL.1984.11.2

Pierādīt, ka patvaļīgiem reāliem skaitļiem $a$, $b$, $c$, $d$ un $e$ pastāv nevienādība
$a^2 + b^2 + c^2 + d^2 + e^2 \geq a(b + c + d + e)$.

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

Nevienādību ar identiskiem pārveidojumiem pārvēršam par

$$
\left(b-\frac{a}{2}\right)^2+\left(c-\frac{a}{2}\right)^2+\left(d-\frac{a}{2}\right)^2+\left(e-\frac{a}{2}\right)^2 \ge 0,
$$

kas ir acīmredzami pareiza.


# <lo-sample/> LV.VOL.1984.11.3

**(A)** Pierādīt identitāti  
$\sin 4\alpha = 8 \sin \alpha \sin \left(\alpha + \frac{\pi}{4}\right) \sin \left(\alpha + \frac{2\pi}{4}\right) \sin \left(\alpha + \frac{3\pi}{4}\right)$.

**(B)** Vispārināt to gadījumam, kad $\sin 4\alpha$ kreisajā pusē aizstāts ar $\sin 2^k \alpha$, $k \in N$, un pierādīt vispārināto identitāti.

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

**(A)** Ar identiskiem pārveidojumiem iegūstam:

$$
8\cdot \sin\alpha \cdot \sin\left(\alpha+\frac{\pi}{4}\right)\cdot \sin\left(\alpha+\frac{2\pi}{4}\right)\cdot \sin\left(\alpha+\frac{3\pi}{4}\right)=
$$

$$
8\cdot \sin\alpha \cdot \sin\left(\alpha+\frac{\pi}{4}\right)\cdot \cos\alpha \cdot \cos\left(\alpha+\frac{\pi}{4}\right)=
$$

$$
2\left(2\cdot \sin\alpha \cdot \cos\alpha\right)\cdot \left(2\cdot \sin\left(\alpha+\frac{\pi}{4}\right)\cdot \cos\left(\alpha+\frac{\pi}{4}\right)\right)=
$$

$$
2\cdot \sin 2\alpha \cdot \sin\left(2\alpha+\frac{\pi}{2}\right)=2\cdot \sin 2\alpha \cdot \cos 2\alpha=\sin 4\alpha.
$$

**(B)** Ar matemātisko indukciju var pierādīt formulu

$$
\sin\left(2^k\alpha\right)=2^{2^k-1}\cdot \sin\alpha \cdot \sin\left(\alpha+1\cdot \frac{\pi}{2^k}\right)\cdot \sin\left(\alpha+2\cdot \frac{\pi}{2^k}\right)\cdot \sin\left(\alpha+3\cdot \frac{\pi}{2^k}\right)\cdot \ldots \cdot \sin\left(\alpha+\left(2^k-1\right)\cdot \frac{\pi}{2^k}\right).
$$


# <lo-sample/> LV.VOL.1984.11.4

Kvadrātiska tabula sastāv no $n \times n$ rūtiņām. Šajās rūtiņās ierakstīti skaitļi no $1$ līdz $n^2$ (katrs skaitlis vienā rūtiņā), turklāt tā, ka skaitļu summas visās rindiņās un kolonnās savā starpā vienādas. Apzīmēsim vienas rindiņas skaitļu summu ar $M(n)$.

**(A)** Pierādīt, ka $M(n)$ nav pirmskaitlis.

**(B)** Kāda ir vismazākā $n$ vērtība, kurai atbilstošā summa $M(n)$ dalās ar $1984$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Visu tabulā ierakstīto skaitļu summa ir $1+2+3+\ldots+n^2=\frac{n^2\left(n^2+1\right)}{2}$. Tātad

$$
M(n)=\frac{n\left(n^2+1\right)}{2}.
$$

**(A)** Ja $n=1$, tad $M(n)=1$ un nav pirmskaitlis. Ja $n=2$, apskatāmā tabula neeksistē. Ja $n\geq 3$ un $n$ — pāra skaitlis, tad $M(n)$ sadalās reizinātājos $\frac{n}{2}\cdot \left(n^2+1\right)$, kas abi lielāki par $1$, tātad $M(n)$ nav pirmskaitlis; ja $n\geq 3$ un $n$ — nepāra skaitlis, tad $M(n)$ sadalās reizinātājos $n\cdot \frac{n^2+1}{2}$, kas abi lielāki par $1$, tātad $M(n)$ nav pirmskaitlis.

**(B)** Mazākā $n$ vērtība ir $3968$.


# <lo-sample/> LV.VOL.1984.11.5

Plakne sadalīta kvadrātiņos kā rūtiņu lapa; rūtiņas malas garums ir $1$ m. Pa dalījuma līnijām uzbūvēta augsta noslēgta siena, kas dala plakni divos apgabalos: iekšējā un ārējā. Blakus sienai no zemes izlien kurmis, kas redz tikai $1$ m attālumā un prot skaitīt tikai līdz $10$. Vai kurmis var uzzināt, kur viņš atrodas – sienas iekšpusē vai ārpusē?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim vispirms gadījumu, kad sienas kontūrs ir taisnstūris.

Kurmis varētu rīkoties šādi. Izlīdis no zemes, viņš nostājas tā, ka siena ir pa labi, un sāk rāpot gar to. Pa ceļam kurmis skaita labos un kreisos pagriezienus tik ilgi, kamēr nonāk atpakaļ pie savas izraktās alas. Ja kurmis atrodas sienas iekšpusē, viņš būs saskaitījis $4$ kreisos un $0$ labos pagriezienus; ja kurmis atrodas sienas ārpusē, viņš būs saskaitījis $0$ kreisos un $4$ labos pagriezienus.

Viegli saprast, ka, līdzīgi rīkojoties patvaļīga kontūra gadījumā, starpība starp labo un kreiso pagriezienu skaitu kustības beigās būs $4$, ja kurmis atrodas ārpusē, un būs $(-4)$, ja viņš atrodas iekšpusē.

Tā kā kurmis māk skaitīt tikai līdz $10$ un kustības laikā starpība starp labo un kreiso pagriezienu skaitu var kļūt patvaļīgi liela, tad kurmim jāskaita pēc moduļa $10$.


# <lo-sample/> LV.TST.1984.8_9.1

Pierādīt, ka katrā augošā aritmētiskā progresijā ir bezgalīgi daudz skaitļu, kas nav vesela skaitļa pakāpes ar kāpinātāju, lielāku par $1$.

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

Pieņemsim, ka dota progresija $a_k=a\cdot k+b$. Izvēlēsimies patvaļīgu pirmskaitli $p>a+b$. Tā kā $a$ un $p^2$ ir savstarpēji pirmskaitļi, tad eksistē tādi naturāli skaitļi $x$ un $y$, ka $a\cdot x-p^2\cdot y=1$.

Apzīmēsim $n=(p-b)\cdot x$. Tad $a_n=a\cdot(p-b)\cdot x+b=p\cdot(p^2\cdot y-p\cdot b\cdot y+1)$. Tātad $a_n$ dalās ar $p$, bet nedalās ar $p^2$, un tas nevar būt vesela skaitļa pakāpe ar kāpinātāju, kas lielāks par $1$. Ņemot skaitļus $n+p^2\cdot l$, iegūsim bezgalīgi daudz prasītos skaitļus.


# <lo-sample/> LV.TST.1984.8_9.2

Riņķa līnija $\omega_1$ pieskaras riņķa līnijai $\omega$ punktā $B$ un atrodas tās iekšpusē. Riņķa līnija $\omega_2$, vienāda ar $\omega_1$, pieskaras tai ārēji punktā $A$ un krusto $\omega$ divos punktos $P$ un $Q$. Zināms, ka $\omega$ rādiuss ir divas reizes lielāks par $\omega_1$ rādiusu. Pierādīt, ka $A$, $B$ un viens punktiem $P$ un $Q$ atrodas uz vienas taisnes.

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

Izdarām homotētiju ar centru punktā $B$ un koeficientu $2$. Tad $\omega_1$ attēlojas par $\omega$, tāpēc $A$ attēlojas par kaut kādu $\omega$ punktu. No otras puses, $A$ attēlojas par punktu, kas simetrisks punktam $B$ attiecībā pret $A$, tātad – par riņķa līnijas $\omega_2$ punktu (jo $\omega_2$ un $\omega_1$ ir simetriskas attiecībā pret $A$). Tātad $A$ attēlojas par $\omega$ un $\omega_2$ krustpunktu.

Tas nozīmē, ka $A$, $B$ un viens no punktiem $P$ un $Q$ atrodas uz vienas taisnes.


# <lo-sample/> LV.TST.1984.8_9.3

Kādu lielāko daudzumu vienādu kvadrātu var novietot tā, lai tie nepārklātos un nesaskartos, bet katrs no tiem krustotu Dekarta koordinātu sistēmas $Oxy$ abas asis?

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

Četrus kvadrātus tā var novietot (parādiet kā!).

Uzskatīsim, ka novietojamo kvadrātu malu garums ir $1$; tad novietojamo kvadrātu centriem jāatrodas attālumā, mazākā par $\frac{\sqrt{2}}{2}$ no abām koordinātu asīm (citādi tie nekrustotu koordinātu asis). Tātad šiem centriem jāatrodas kvadrātā ar malas garumu $\sqrt{2}$, kuru koordinātu asis dala četros mazos kvadrātos $k_1,k_2,k_3,k_4$. Ja būtu novietoti $5$ kvadrāti, tad divu novietoto kvadrātu centri atrastos vienā no kvadrātiem $k_i$, bet tādā gadījumā šie kvadrāti šķeltos.


# <lo-sample/> LV.TST.1984.8_9.4

Šaha zirdziņam jāapstaigā kvadrāts ar izmēriem $5\times 5$ rūtiņas, katrā rūtiņā nonākot tieši vienu reizi (izejas pozīcijā nav jānonāk). Vai to var izdarīt, ja zirdziņš sākumā atrodas

**(A)** rūtiņā $A$,

**(B)** rūtiņā $B$ (skat. 34.1. zīm.)

![](LV.TST.1984.8_9.4.png){ width=100px }

34.1. zīm.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nevar. Zirdziņa maršrutā krāsas mainās, tātad pēc $24$ gājieniem tas būs nonācis uz $12$ baltiem un $12$ melniem lauciņiem. Bet ar šiem gājieniem viņam bija jānonāk uz $13$ melniem un $11$ baltiem lauciņiem (lauciņa $A$ krāsa ir balta).

**(B)** To var izdarīt (uzzīmējiet maršrutu!).


# <lo-sample/> LV.TST.1984.8_9.5

Pilsētā ir seši uz abām pusēm bezgalīgi bulvāri, kurus krusto bezgalīgi daudz tiem perpendikulāru galīgu ielu, veidojot kvadrātiskus kvartālus (tādējādi pilsētas plāns atgādina rūtiņu lapas joslu ar platumu $5$ rūtiņas, kas ir bezgalīga uz abām pusēm).

Punktā $M$ atrodas divi miliči, bet kaut kur pilsētā slēpjas noziedznieks. Miliči pamana noziedznieku, ja atrodas ar to uz vienas ielas vai viena bulvāra. Miliču un noziedznieka maksimālie ātrumi ir vienādi. Vai miliči var rīkoties tā, lai garantēti pamanītu noziedznieku, ja

**(A)** zināms, ka sākumā noziedznieks nav vairāk kā $1000$ kvartālu malas garumu attālumā;

**(B)** par noziedznieka atrašanās vietu nekas nav zināms?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideWinner
* _questionType:B: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt abos gadījumos.


# <lo-sample/> LV.TST.1984.10.1

Dots, ka $ABCD$ – izliekts četrstūris, bet $M_1$, $M_2$, $M_3$, $M_4$ ir atbilstoši trijstūru $BCD$, $ACD$, $ABD$ un $ABC$ mediānu krustpunkti. Pierādīt, ka $ABCD$ un $M_1M_2M_3M_4$ ir līdzīgi četrstūri.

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

Novietosim punktos $A$, $B$, $C$, $D$ pa $1$ kg masai; ar $O$ apzīmēsim to masu centru. Punkts $M_1$ ir $B$, $C$, $D$ masu centrs; tajā koncentrējas $3$ kg. Punktu $O$ var iegūt kā $M_1$ un $A$ masas centru; pēc Arhimēda likuma $O$ atrodas uz nogriežņa $M_1A$ un $M_1O:OA=1:3$. Līdzīgas sakarības izpildās arī pārējiem punktiem. Tātad $O$ ir $ABCD$ un $M_1M_2M_3M_4$ homotētijas centrs ar koeficientu $-\frac{1}{3}$.


# <lo-sample/> LV.TST.1984.10.2

Dots, ka $x_1$, $x_2$, $\ldots$, $x_n$ ir dažādi naturāli skaitļi, kas lielāki par $1$. Pierādīt, ka
$$
\frac{1}{x_1^2}+\frac{1}{x_2^2}+\cdots+\frac{1}{x_n^2}<\frac{3}{4}.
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

Skaidrs, ka

$$
\frac{1}{x_1^2}+\frac{1}{x_2^2}+\cdots+\frac{1}{x_n^2}\leq \frac{1}{2^2}+\frac{1}{3^2}+\cdots+\frac{1}{(n+1)^2}<\frac{1}{4}+\frac{1}{2\cdot 3}+\frac{1}{3\cdot 4}+\cdots+\frac{1}{n\cdot(n+1)}=
$$

$$
=\frac{1}{4}+\left(\frac{1}{2}-\frac{1}{3}\right)+\left(\frac{1}{3}-\frac{1}{4}\right)+\cdots+\left(\frac{1}{n}-\frac{1}{n+1}\right)=\frac{1}{4}+\frac{1}{2}-\frac{1}{n+1}<\frac{3}{4}.
$$


# <lo-sample/> LV.TST.1984.10.3

Dots, ka $A$, $B$, $C$ – pozitīvi skaitļi un $A+B+C=\pi$. Pierādīt, ka $A\cos B+\sin A\cdot\cos C>0$.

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

Aplūkosim divus gadījumus.

**(A)** $0<B<\frac{\pi}{2}$. Tad $\cos B>0$, $A>\sin A>0$ un $A\cdot\cos B>\sin A\cdot\cos B$.

Tā kā $0<C=\pi-(A+B)<\pi-B<\pi$, tad $\cos C>\cos(\pi-B)=-\cos B$. Tāpēc $A\cdot\cos B+\sin A\cdot\cos C>\sin A\cdot(\cos B+\cos C)>0$.

**(B)** Līdzīgi aplūko gadījumu, kad $\frac{\pi}{2}\le B<\pi$.


# <lo-sample/> LV.TST.1984.10.4

Tenisa turnīrā katrs spēlētājs spēlē ar katru vienu reizi, neizšķirtu nav. Saka, ka spēlētājs $A$ pārspēj $B$, ja $A$ vai nu uzvarējis $B$, vai arī uzvarējis tādu spēlētāju $C$, kas savukārt uzvarējis $B$. Par čempionu sauc tādu spēlētāju, kas pārspēj visus citus. Vai ir iespējams tāds turnīrs, kurā ir tieši divi čempioni?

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

*Lemma.* Spēlētājs ar vislielāko uzvaru skaitu turnīrā ir šī turnīra čempions.

Pieņemsim, ka $A$ ir visvairāk uzvaru, bet viņš nav čempions. Ar $X$ apzīmēsim to cilvēku grupu, kas uzvarējuši $A$, bet ar $Y$ --, kas zaudējuši $A$. Tad $A$ nav pārspējis kādu spēlētāju $B$ no grupas $X$. Tas nozīmē, ka $B$ ir uzvarējis visus spēlētājus no $Y$, kā arī spēlētāju $A$; bet tas nozīmē, ka $B$ ir izcīnījis vairāk uzvaru par $A$. Tas ir pretrunā ar $A$ izvēli.

Pieņemsim tagad, ka kādā turnīrā ir $2$ čempioni $X$ un $Y$, pie tam $X$ ir uzvarējis pret $Y$. Aplūkosim to spēlētāju grupu, kas uzvarējuši $X$ (tādi eksistē, jo $Y$ ir čempions). Viegli pārbaudīt, ka šīs spēlētāju grupas apakšturnīra čempions arī ir visa turnīra čempions. Tātad ir vismaz $3$ čempioni.


# <lo-sample/> LV.TST.1984.10.5

Funkcija $f(x)$ ir stingri augoša, definēta naturālām argumenta vērtībām, tās vērtības ir naturāli skaitļi, $f(2)=2$. Ja $m$ un $n$ ir tādi naturāli skaitļi, kuru lielākais kopīgais dalītājs ir $1$, tad $f(m\cdot n)=f(m)\cdot f(n)$. Pierādīt, ka visiem $x$ pastāv vienādība $f(x)=x$.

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

Tā kā $f(1)<f(2)=2$, tad $f(1)=1$. Tā kā $f(x)$ ir stingri augoša, tad
$$
f(n+m)\ge f(n)+m.
$$

Apzīmēsim $f(3)=a$. Tad
$$
f(5)\ge a+2,
$$
$$
f(15)=f(3\cdot 5)=f(3)\cdot f(5)\ge a(a+2)=a^2+2a,
$$
$$
f(18)=f(15+3)\ge a^2+2a+3.
$$

No otras puses,
$$
f(6)=f(3)\cdot f(2)=2a,
$$
$$
f(5)\le f(6)-1=2a-1,
$$
$$
f(10)=f(2)\cdot f(5)\le 4a-2,
$$
$$
f(9)\le 4a-3,
$$
$$
f(18)=f(2)\cdot f(9)\le 2(4a-3)=8a-6.
$$

Tātad, $a^2+2a+3\le 8a-6\ \Rightarrow\ a^2-6a+9\le 0\ \Rightarrow\ (a-3)^2\le 0\ \Rightarrow\ a=3$.

Tālāk ar matemātisko indukciju pierādīsim, ka $f(2^k+1)=2^k+1$.

Bāze, kad $k=1$, ir pierādīta.

Induktīvā pāreja: $f(2^{k+1}+2)=f(2)\cdot f(2^k+1)=2(2^k+1)=2^{k+1}+2$; tāpēc
$$
f(2^{k+1}+1)\le 2^{k+1}+1.
$$

Tā kā $f(n)\ge n$, tad $f(2^{k+1}+1)=2^{k+1}+1$. Prasītais pierādīts.

Tā kā $f(x)$ ir stingri augoša funkcija, tad vienādība $f(n)=n$ izpildās visām naturālām $n$ vērtībām.


# <lo-sample/> LV.TST.1984.11.1

Ar kādu lielāko skaitu vienādu, no nulles atšķirīgu ciparu, var beigties naturāla skaitļa kvadrāts?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kvadrāti var beigties ar $0$, $1$, $4$, $5$, $6$, $9$; mums $0$ neder. Skaitlis $k^2$, dalot ar $4$, dod atlikumus $0$ vai $1$. Tāpēc kvadrāti nevar beigties ar cipariem $11$, $55$, $66$, $99$.

Atliek tikai $44$. Ievērosim, ka $38^2=1444$. Četri četrinieki kvadrāta beigās nevar būt, jo tāds skaitlis, dalot ar $16$, dod atlikumu $12$, bet kvadrāts šādu atlikumu pēc moduļa $16$ nepieņem (pārbaudiet to!).


# <lo-sample/> LV.TST.1984.11.2

Dots, ka $\alpha$ un $\beta$ ir dažādi šauri leņķi, bet $k$ – naturāls skaitlis. Pierādīt, ka

$$
\left|\frac{\cos k\alpha\cdot\cos\beta-\cos k\beta\cdot\cos\alpha}{\cos\alpha-\cos\beta}\right|<k^2-1.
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

Apzīmēsim $x=\frac{\alpha+\beta}{2}$, $y=\frac{\alpha-\beta}{2}$. Aplūkojamās daļas skaitītāju var pārveidot formā  
$-\sin(k+1)y\cdot\sin(k-1)x-\sin(k-1)y\cdot\sin(k+1)x$,  
bet saucēju formā $-2\sin x\sin y$.

Tātad apskatāmā izteiksme
$$
S\leq \frac{1}{2}\left(\left|\frac{\sin(k-1)x}{\sin x}\right|\cdot\left|\frac{\sin(k+1)y}{\sin y}\right|+\left|\frac{\sin(k-1)y}{\sin y}\right|\cdot\left|\frac{\sin(k+1)x}{\sin x}\right|\right)<
$$
$$
<\frac{1}{2}\left((k-1)(k+1)+(k-1)(k+1)\right)=k^2-1.
$$

Šeit izmantota nevienādība $|\sin nt|<n|\sin t|$, ko pierāda ar matemātisko indukciju.


# <lo-sample/> LV.TST.1984.11.3

Dots, ka $P(x)$ ir $n$-tās pakāpes polinoms, $n>1$. Pierādīt, ka ne no viena Dekarta koordinātu plaknes punkta funkcijas $y=P(x)$ grafikam nevar novilkt vairāk nekā $n$ pieskares.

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

Pieņemsim, ka $A$ – koordinātu sistēmas punkts, no kura tiek vilktas pieskares. Pārnesīsim koordinātu sistēmas sākumpunktu uz punktu $A$. Pieņemsim, ka novilkta pieskare polinoma grafikam, un tā pieskaras grafikam punktā $(z_0, Q(z_0))$. Pieskares vienādojums ir $t=Q'(z_0)\cdot z$. Tā kā pieskaršanās punkts pieder pieskarei, tad iegūstam vienādību $Q'(z_0)\cdot z_0=Q(z_0)$. Abās vienādības pusēs ir $n$-tās pakāpes polinomi. Šādam vienādojumam nevar būt vairāk par $n$ saknēm. Atsevišķi jāpierāda, ka dotā vienādība nav identitāte.


# <lo-sample/> LV.TST.1984.11.4

Apskatīsim slēgtu lauztu līniju ar $2n$ posmiem, kuras virsotnes atrodas regulāra $2n$-stūra virsotnēs. Pierādīt, ka starp tās posmiem ir vismaz divi, kas ir paralēli savā starpā.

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

Sanumurēsim regulāra $2n$-stūra virsotnes pēc kārtas ar numuriem $1$, $2$, $3,\ldots,2n$. Par nogriežņa svaru sauksim tā galapunktu numuru summu. Novilksim nogriežņus $A_1A_2$, $A_1A_3,\ldots$, $A_1A_{2n}$, kā arī nogriezni $A_{2n}A_2$; to svari ir attiecīgi $3$, $4$, $5,\ldots$, $2n+1$, $2n+2$. Starp šiem nogriežņiem nav paralēlu, un katrs nogrieznis, kas savieno divas $2n$-stūra virsotnes, paralēls vienam no šiem nogriežņiem. Vēl jāatzīmē, ka divi nogriežņi ir paralēli tad un tikai tad, kad to svari ir vienādi vai atšķiras par $2n$.

Pieņemsim no pretējā, ka izdevies uzzīmēt tādu slēgtu lauztu līniju, kurai nav paralēlu posmu. Tā kā tās posmiem iespējami tikai $2n$ dažādi virzieni, tad tie visi realizējas; tāpēc šīs līnijas visu posmu svaru summai jābūt
$$
S=3+4+5+\cdots+(2n+1)+(2n+2)+k\cdot 2n=2n\left(k+n+\frac{5}{2}\right).
$$

No otras puses, summā $S$ katras virsotnes numurs ieskaitīts tieši divas reizes; tāpēc

$$
S=2(1+2+3+\cdots+2n)=2n(2n+1).
$$

No šejienes iegūstam
$$
2n\left(k+n+\frac{5}{2}\right)=2n(2n+1)\ \Rightarrow\ k+n+\frac{5}{2}=2n+1\Rightarrow n-k=\frac{3}{2}.
$$

Tā ir pretruna, jo $n$ un $k$ ir veseli skaitļi.


# <lo-sample/> LV.TST.1984.11.5

Dots, ka trijstūru $\triangle AC_1D_1$, $\triangle BD_1E_1$, $\triangle CE_1A_1$, $\triangle DA_1B_1$ un $\triangle EB_1C_1$ laukumi ir $1$. Aprēķināt piecstūra $A_1B_1C_1D_1E_1$ laukumu (skat. 34.2. zīm.).

![](LV.TST.1984.11.5.png){ width=250px }

34.2. zīm.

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

Pierāda, ka šim trijstūrim izpildās īpašība $AC\parallel A_1C_1$ (un četras analogiskas paralelitātes). Tālāk, veicot aprēķinus, iegūstam, ka meklētā piecstūra laukums ir $\sqrt{5}$.
