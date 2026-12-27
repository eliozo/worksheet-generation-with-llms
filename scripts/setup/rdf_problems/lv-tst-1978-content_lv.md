# <lo-sample/> LV.TST.1978.8_9.1

Trijstūra $ABC$ malu garumi ir $a$, $b$, $c$, turklāt $a\leq b\leq c$. Trijstūra laukums ir $1$. Pierādīt, ka $b\geq \sqrt{2}$.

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

Apzīmēsim leņķa lielumu starp malām $a$ un $b$ ar $\gamma$. Tad

$$
S_{ABC}=\frac{1}{2}ab\sin\gamma.
$$

Tātad

$$
ab=\frac{2S_{ABC}}{\sin\gamma}\geq 2.
$$

Tā kā $a\leq b$, tad $b^2\geq ab\geq 2$ un $b\geq\sqrt{2}$.


# <lo-sample/> LV.TST.1978.8_9.2

Skaitļi $a$, $b$, $c$ ir pozitīvi un mazāki par $1$. Pierādīt, ka vismaz viens no skaitļiem $a(1-b)$, $b(1-c)$, $c(1-a)$ nepārsniedz $0,25$.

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

No nevienādības $x(1-x)\leq\frac{1}{4}$ seko, ka

$$
a(1-b)b(1-c)c(1-a)=a(1-a)b(1-b)c(1-c)\leq\left(\frac{1}{4}\right)^3.
$$

Tātad vismaz viena no dotajām izteiksmēm nepārsniedz $\frac{1}{4}$.


# <lo-sample/> LV.TST.1978.8_9.3

Atrisināt naturālos skaitļos vienādojumu $x^2+8z=2y^2+3$.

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

Redzams, ka $x$ ir nepāru skaitlis. Ievietojot $x=2k+1$, iegūstam

$$
4k(k+1)+8z=2y^2+2.
$$

Iespējami divi gadījumi.

**(A)** $y$ -- pāru skaitlis, $y=2n$. Iegūstam

$$
4k(k+1)+8z=8n^2+2.
$$

Kreisā puse dalās ar $4$, labā nē. Tātad šajā gadījumā atrisinājumu nav.

**(B)** $y$ -- nepāru skaitlis, $y=2n+1$. Iegūstam

$$
4k(k+1)+8z=8(n^2+n)+4.
$$

Vienādības kreisā puse dalās ar $8$, bet labā nedalās. Tātad arī šajā gadījumā vienādojumam atrisinājumu nav.


# <lo-sample/> LV.TST.1978.8_9.4

Definēsim jaunu aritmētisku operāciju $*$ (zvaigznīte): $a*b=1-\frac{a}{b}$ ($b\ne 0$). Piemēram, $1*2=\frac{1}{2}$, $4*4=0$, utt. Izmantojot tikai operāciju $*$, izsacīt $a+b$, $a-b$, $a\cdot b$, $\frac{a}{b}$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pakāpeniski izsakām:

**(A)** $0=a*a$;

**(B)** $1=0*a=(a*a)*a$;

**(C)** $1-x=x*1=x*((x*x)*x)$;

**(D)** $\frac{a}{b}=1-\left(1-\frac{a}{b}\right)=1-a*b$ izmantojam **(C)**;

**(E)** $\frac{1}{b}=\frac{1}{b}$ izmantojam **(B)** un **(D)**;

**(F)** $a\cdot b=\frac{a}{\frac{1}{b}}$ izmantojam **(E)** un **(D)**;

**(G)** $a-b=\frac{a-b}{a}\cdot a=\left(1-\frac{b}{a}\right)\cdot a=(b*a)\cdot a$ izmantojam **(F)**;

**(H)** $-b=0-b$ izmantojam **(A)** un **(G)**;

**(I)** $a+b=a-(-b)$ izmantojam **(H)** un **(G)**.

Uzdevums atrisināts.


# <lo-sample/> LV.TST.1978.8_9.5

Uz rūtiņu papīra uzzīmēts taisnstūris ar izmēriem $2\cdot 6$ rūtiņas. Vai var izkrāsot rūtiņu mezglu punktus, kas atrodas taisnstūra iekšpusē un uz tā kontūra (tādu punktu ir $21$), divās krāsās tā, lai katrs mezglu punkts būtu izkrāsots vienā krāsā un nekādi četri punkti, kas nokrāsoti vienā krāsā, nebūtu taisnstūra virsotnes, kura malas paralēlas rūtiņu līnijām?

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

Nē, nevar. Aplūkosim $7$ kolonas, kas katra sastāv no $3$ nokrāsotiem punktiem. Apzīmēsim krāsas ar $a$ un $b$. Iespējami divi gadījumi.

**(A)** Kādā kolonā visi burti ir vienādi (piemēram, $a$). Ja kādā citā kolonā ir divi burti $a$, tad atradīsies prasītais taisnstūris. Bet tad var būt tikai četras dažādas kolonas: $abb$, $bab$, $bba$, $bbb$. Tātad vismaz $2$ no $6$ atlikušajām kolonām būs vienādas un tajās būs divi vienādi burti. Tie arī veidos prasīto taisnstūri.

**(B)** Nevienā kolonā visi burti nav vienādi. Tad var būt tikai $6$ dažādas kolonas, tātad vismaz $2$ kolonas ir vienādas. Katrā no tām būs divi vienādi burti; tie arī veidos prasīto taisnstūri.


# <lo-sample/> LV.TST.1978.10.1

Četrstūri $ABCD$ malu $AB$ un $CD$ pagarinājumu krustpunkts ir $M$, bet diagonāļu $AC$ un $BD$ viduspunkti ir $E$ un $F$. Pierādīt, ka punkti $M$, $E$ un $F$ neatrodas uz vienas taisnes.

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

Uzdevuma atrisinājums izmanto vektoru pseidoskalārā reizinājuma jēdzienu.

$$
\overline{a}\circ\overline{b}=|\overline{a}|\,|\overline{b}|\sin(\overline{a},\overline{b}).
$$

Trijstūra $ABC$ laukums ir $\frac{1}{2}\overline{AB}\circ\overline{AC}$. Trīs punkti $A$, $B$, $C$ atrodas uz vienas taisnes tad un tikai tad, kad $\overline{AB}\circ\overline{AC}=0$.

Izmantojot vektorus, pierāda, ka trijstūra $MFE$ laukums ir $\frac{1}{4}$ no četrstūra $ABCD$ laukuma, un tātad nav vienāds ar $0$.


# <lo-sample/> LV.TST.1978.10.2

Vai eksistē tāds polinoms ar diviem mainīgajiem $P(x,y)$, ka vienlaikus ir spēkā divas īpašības:

**(A)** visiem reāliem skaitļiem $x$ un $y$ izpildās nevienādība $P(x,y)>0$,

**(B)** ja $a$ -- pozitīvs skaitlis, tad eksistē tādi reāli $x$ un $y$, ka $P(x,y)=a$?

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

Jā, eksistē. Tāds, piemēram, ir polinoms $P(x,y)=x^2+(xy-1)^2$.

Tā kā dotais polinoms ir divu kvadrātu summa, tad tas ir nenegatīvs un vērtību $0$ var pieņemt tikai tad, ja $x=0$ un $xy-1=0$, bet abas šīs vienādības reizē nevar pastāvēt. Tātad visas $P(x,y)$ vērtības ir pozitīvas.

No otras puses, ja $\varepsilon>0$ -- patvaļīgs pozitīvs skaitlis, tad, ņemot $x=\sqrt{\varepsilon}$ un $y=\frac{1}{\sqrt{\varepsilon}}$, iegūstam $P(x,y)=\varepsilon$; tātad šis polinoms pieņem visas pozitīvas vērtības.


# <lo-sample/> LV.TST.1978.10.3

Atrast pēc iespējas lielāku naturālu skaitli $n$ ar šādu īpašību: naturālos skaitļus no $1$ līdz $n$ ieskaitot var sadalīt $2$ grupās tā, ka neviena grupa nesatur aritmētisku progresiju ar četriem locekļiem.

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

Lielākais šāds skaitlis ir $34$. Lūk, kā to var izdarīt:

1. grupa: $1$, $2$, $4$, $5$, $6$, $10$, $12$, $13$, $15$, $16$, $17$, $21$, $23$, $24$, $26$, $27$, $28$, $32$.

2. grupa: $3$, $7$, $8$, $9$, $11$, $14$, $18$, $19$, $20$, $22$, $25$, $29$, $30$, $31$, $33$, $34$.

Rezultāts iegūts ar datoru palīdzību, un tam nav teorētiska izskaidrojuma.


# <lo-sample/> LV.TST.1978.10.4

Virkni $(a_n)$ definē ar formulu

$$
a_n=\frac{1}{5^1}+\frac{1}{5^8}+\frac{1}{5^{27}}+\cdots+\frac{1}{5^{n^3}}.
$$

Pierādīt, ka virknei $(a_n)$ eksistē robeža, un šī robeža ir iracionāls skaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierakstīsim virknes elementus piecinieku skaitīšanas sistēmā:

$a_1=0{,}1$

$a_2=0{,}10000001$

$a_3=0{,}100000010000000000000000001$ utt.

Skaidrs, ka virknes robeža ir $5$-nieku daļa, kur aiz komata nulles ir visās vietās, izņemot $1.$, $8.$, $27.$, $\ldots$, $n^3$, $\ldots$ vietās. Šāda nuļļu un vieninieku virkne ir neperiodiska, tātad tā izsaka iracionālu skaitli.


# <lo-sample/> LV.TST.1978.10.5

Atrast visus naturālos skaitļus, kurus nevar izsacīt kā dažu (vairāk kā viena) pēc kārtas ņemtu naturālu skaitļu summu.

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

Pieņemsim, ka

$$
N=a+(a+1)+\cdots+b=\frac{b(b+1)}{2}-\frac{(a-1)a}{2}=\frac{(b-a+1)(b+a)}{2}.
$$

Tā kā $b\ne a$, tad $b-a+1>1$ un $b+a>1$. Viens no šiem skaitļiem ir pāra, otrs -- nepāra skaitlis. Skaitli $2N$ izteiksim formā $A\cdot 2^n$, kur $A$ -- nepāra skaitlis. Iegūstam vienādību

$$
(b-a+1)(b+a)=A\cdot 2^n.
$$

Ja $A=1$, tad $b-a+1$ kā mazākajam no reizinātājiem jābūt nepāra skaitlim, bet tad $b-a+1=1$, $b=a$, un uzdevuma prasība nav izpildāma.

Ja $A>1$, tad parādīsim, kā atrast prasītos skaitļus $a$ un $b$.

Ja $A>2^n$, tad meklēsim tādus $a$ un $b$, ka $b-a+1=2^n$, $b+a=A$; iznāk

$$
a=\frac{A-2^n+1}{2},\quad b=\frac{A+2^n-1}{2}.
$$

Ja $A<2^n$, tad meklēsim tādus $a$ un $b$, ka $b-a+1=A$, $b+a=2^n$; iznāk

$$
a=\frac{-A+2^n+1}{2},\quad b=\frac{A+2^n-1}{2}.
$$

Tātad uzdevuma prasība ir izpildāma visiem skaitļiem, kas nav divnieka pakāpes. Meklētie skaitļi ir divnieka pakāpes.


# <lo-sample/> LV.TST.1978.11.1

Dots, ka $x_1+x_2+\cdots+x_k=0$, $m$ un $M$ -- mazākais un lielākais no skaitļiem $x_1,x_2,\ldots,x_k$. Pierādīt, ka

$$
x_1^2+x_2^2+\cdots+x_k^2\le -k\cdot m\cdot M.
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

Ievērosim, ka

$$
\begin{aligned}
&\left(x_1-\frac{m+M}{2}\right)^2+\left(x_2-\frac{m+M}{2}\right)^2+\cdots+\left(x_k-\frac{m+M}{2}\right)^2=\\
&x_1^2-(m+M)x_1+\left(\frac{m+M}{2}\right)^2+x_2^2-(m+M)x_2+\left(\frac{m+M}{2}\right)^2+\cdots\\
&+x_k^2-(m+M)x_k+\left(\frac{m+M}{2}\right)^2=\\
&\left(x_1^2+x_2^2+\cdots+x_k^2\right)+k\cdot\left(\frac{m+M}{2}\right)^2.
\end{aligned}
$$

Tātad

$$
x_1^2+\cdots+x_k^2=\left(x_1-\frac{m+M}{2}\right)^2+\left(x_2-\frac{m+M}{2}\right)^2+\cdots+\left(x_k-\frac{m+M}{2}\right)^2-k\left(\frac{m+M}{2}\right)^2\le
$$

$$
k\left(\frac{m-M}{2}\right)^2-k\cdot\left(\frac{m+M}{2}\right)^2=-kmM.
$$

Pēdējā nevienādība iegūta šādi: ievērojam, ka $x_i$ mainās intervālā $[m,M]$, tāpēc $\left(x_i-\frac{m+M}{2}\right)^2$ pieņem lielāko vērtību intervāla galapunktos, t.i., kad $x_i=m$ vai $x_i=M$; šī vērtība iznāk $\left(\frac{m-M}{2}\right)^2$.


# <lo-sample/> LV.TST.1978.11.2

Kādam izliektam daudzskaldnim piemīt šāda īpašība: tā iekšpusē atrodas tāds punkts $O$, ka jebkura plakne, kas iet caur $O$, dala daudzskaldni divās vienlielās daļās. Pierādīt, ka $O$ ir daudzskaldņa simetrijas centrs.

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

Jāaplūko trijstūra piramīdas ar virsotni punktā $O$, kas veidojas, šķeļot doto daudzskaldni ar plaknēm, kas iet caur punktu $O$. Leņķiem pie virsotnes $O$ jābūt tik maziem, ka šķēlumā veidojas trijstūra piramīda.


# <lo-sample/> LV.TST.1978.11.3

Parkā ir $4$ taisni celiņi. Nekādi $2$ no tiem nav paralēli un nekādi $3$ neiet caur vienu punktu. Pa katru celiņu ar konstantu ātrumu iet gājējs. Ir zināms, ka $1.$ gājējs satiekas ar $2.$, $3.$ un $4.$ gājēju, $2.$ gājējs satiekas ar $3.$ un $4.$ gājēju. Pierādīt, ka arī $3.$ gājējs satiekas ar ceturto.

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

Aplūkojam $3$-dimensionālu koordinātu sistēmu $Oxyt$, kur $x$, $y$ -- plaknes koordinātes, bet $t$ -- laiks. Šajā koordinātu sistēmā katra gājēja ceļu attēlo taisne. Starp $4$ taisnēm nav paralēlu. Apzīmēsim tās ar $l_1,l_2,l_3,l_4$. Faktu, ka $2$ gājēji sastopas, ģeometriski varam izsacīt ar to, ka attiecīgas taisnes krustojas. Tātad nekādas $3$ taisnes neiet caur $1$ punktu. Pēc dotā $l_1,l_2$ un $l_3$ pa pāriem krustojas. Tās nosaka plakni $Q$. Taisne $l_4$ krusto taisnes $l_1$ un $l_2$, pie tam atšķirīgos punktos, tātad $l_4$ pieder plaknei $Q$. Bet tas nozīmē, ka taisne $l_4$ krusto arī taisni $l_3$, respektīvi, $4.$ un $3.$ gājēji sastopas.


# <lo-sample/> LV.TST.1978.11.4

$p$ ir pirmskaitlis, $p>5$. Pierādīt, ka bezgalīgā decimāldaļā $\frac{1}{p}$ perioda ciparu summa dalās ar $9$.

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

Pierādīsim vispirms, ka, pārveidojot bezgalīgā periodiskā decimāldaļā, periods rodas tūlīt aiz komata. Atceroties, kā notiek dalīšana, redzam, ka pietiek pierādīt, ka kādreiz radīsies atlikums $1$, jeb, citiem vārdiem, ka eksistē tāds naturāls skaitlis $n$, ka $10^n-1$ dalās ar $p$. Tas seko no MFT, jo $10^{p-1}-1$ dalās ar $p$.

Ja perioda garums ir $n$, tad periodu veidojošais skaitlis ir

$$
\frac{10^n-1}{p}.
$$

Tā kā $10^n-1$ dalās ar $9$ un $p$ ir savstarpējs pirmskaitlis ar $9$, tad $\frac{10^n-1}{p}$ dalās ar $9$. Skaitļa atlikums, dalot ar $9$, sakrīt ar tā ciparu summas atlikumu, dalot ar $9$, tātad perioda ciparu summa dalās ar $9$.


# <lo-sample/> LV.TST.1978.11.5

Atrast pēc iespējas lielāku naturālu skaitli $n$ ar šādu īpašību: naturālos skaitļus no $1$ līdz $n$ ieskaitot var sadalīt $2$ grupās tā, ka neviena grupa nesatur aritmētisku progresiju ar četriem locekļiem.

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

Lielākais šāds skaitlis ir $34$. Lūk, kā to var izdarīt:

1. grupa: $1, 2, 4, 5, 6, 10, 12, 13, 15, 16, 17, 21, 23, 24, 26, 27, 28, 32$.

2. grupa: $3, 7, 8, 9, 11, 14, 18, 19, 20, 22, 25, 29, 30, 31, 33, 34$.

Rezultāts iegūts ar datoru palīdzību, un tam nav teorētiska izskaidrojuma.
