# <lo-sample/> LV.TST.1997.9_12.1

Dots, ka $a$ un $b$ – dažādi naturāli skaitļi. Pierādīt, ka eksistē bezgalīgi daudz tādu naturālu skaitļu $n$, ka $a+n$ un $b+n$ lielākais kopīgais dalītājs ir $1$.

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

Varam pieņemt, ka $a>b$. Apzīmēsim $a-b=d$. Ņemot $n=k\cdot d+1-a$, $k=1,2,3,\ldots$, iegūstam prasīto. Tiešām $(a+n,b+n)=(a+n,(b+n)-(a+n))=(a+n,d)=(kd+1,d)=(1,d)=1$.


# <lo-sample/> LV.TST.1997.9_12.2

Vai eksistē funkcija $f(x)$, kas definēta visiem reāliem skaitļiem un kas katram $x$ apmierina sakarības
$$
f(1+f(x))=1-x
$$
un
$$
f(f(x))=x.
$$

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, tādas funkcijas nav. No pirmās sakarības iegūstam

$$
f\left(f(1+f(x))\right)=f(1-x);
$$

lietojot otro sakarību, iegūstam

$$
1+f(x)=f(1-x).
$$

Ievietojot $x=0$ un $x=1$, iegūstam

$$
1+f(0)=f(1) \quad \text{un} \quad 1+f(1)=f(0).
$$

Šīs vienādības ir pretrunīgas.


# <lo-sample/> LV.TST.1997.9_12.3

Telpā doti $9$ punkti; nekādi $4$ no tiem neatrodas vienā plaknē. Atrast mazāko naturālo $n$ ar īpašību: lai kādus $n$ nogriežņus, kam abi galapunkti ir divi no šiem $9$ punktiem, mēs novilktu, un lai kā izkrāsotu dažus nogriežņus baltus, bet pārējos – melnus, noteikti atradīsies trijstūris, kuram visas malas ir vienā krāsā.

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

Pavisam $9$ punktus savieno $36$ nogriežņi. Pierādīsim, ka meklējamais minimums ir $33$.

**(A)** Pieņemsim, ka novilkti $33$ nogriežņi. Tad ir $3$ nogriežņi, kas nav novilkti. Aplūkojam tādus $3$ punktus $A$, $B$, $C$, ka katram nenovilktajam nogrieznim vismaz viens galapunkts ir $A$, $B$ vai $C$. Tad visi nogriežņi, kas savieno atlikušos $6$ punktus, ir novilkti. Tas, ka starp tiem atradīsies vienkrāsains trijstūris, ir vispārzināms fakts.

**(B)** Piemēru ar $32$ šķautnēm veido induktīvi, izejot no piecstūra, kura malas nokrāsotas melnas, bet diagonāles baltas; šādā grafā nav vienkrāsainu trijstūru.

Tālāk izvēlamies vienu virsotni $A$ un savienojam jaunu virsotni $B$ ar visām grafā virsotnēm, izņemot $A$. Šķautni $BX$ nokrāsojam tāpat, kā nokrāsota $AX$. Viegli pārbaudīt, ka arī jaunajā grafā nav vienkrāsainu trijstūru. Pievienojot virsotni, katru reizi nenovelkam tieši vienu šķautni. Četras reizes atkārtojot šo operāciju, iegūstam prasīto grafu ar $9$ virsotnēm un $32$ šķautnēm.


# <lo-sample/> LV.TST.1997.9_12.4

Dots, ka $a$ un $b$ – pozitīvi skaitļi, $n$ – naturāls skaitlis. Pierādīt nevienādību
$$
\frac{1}{a+b}+\frac{1}{a+2b}+\frac{1}{a+3b}+\ldots+\frac{1}{a+n\cdot b}<\frac{n}{\sqrt{a(a+n\cdot b)}}.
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

Nevienādību pierāda ar matemātisko indukciju.

Ja $n=1$, tā pārveidojas par nevienādību

$$
\frac{1}{a+b}<\frac{1}{\sqrt{a(a+b)}} \quad \Leftrightarrow \quad a^2+ab<a^2+2ab+b^2,
$$

kas ir acīmredzama.

Pieņemsim, ka nevienādība ir pareiza visiem $n<k$; pierādīsim to pie $n=k$.

**(A)** $k=2t$. Tad saskaņā ar induktīvo pieņēmumu

$$
\frac{1}{a+b}+\frac{1}{a+2b}+\cdots+\frac{1}{a+tb}<\frac{t}{\sqrt{a(a+tb)}} \quad \text{un}
$$

$$
\frac{1}{(a+tb)+b}+\frac{1}{(a+tb)+2b}+\cdots+\frac{1}{(a+tb)+tb}<\frac{t}{\sqrt{(a+tb)(a+2tb)}}.
$$

Mums jāpierāda, ka

$$
\frac{t}{\sqrt{a(a+tb)}}+\frac{t}{\sqrt{(a+tb)(a+2tb)}}<\frac{2t}{\sqrt{a(a+2tb)}}.
$$

Tā reducējas par nevienādību

$$
\sqrt{a+2tb}+\sqrt{a}<2\sqrt{a+tb} \quad \Leftrightarrow
$$

$$
2a+2tb+2\sqrt{a(a+2tb)}<4a+4tb \quad \Leftrightarrow
$$

$$
\sqrt{a(a+2tb)}<a+tb \quad \Leftrightarrow
$$

$$
0<t^2b^2,
$$

kas vienmēr izpildās. Nevienādība pierādīta.


# <lo-sample/> LV.TST.1997.9_12.5

Taisnei $t$ nav kopīgu punktu ar riņķa līniju $\omega$, kuras centrs ir $O$. Uz $t$ atrasts punkts $E$ tā, ka $OE \perp t$; uz $t$ izvēlēts arī vēl cits punkts $M$. Pieskares, kas no $M$ novilktas riņķa līnijai $\omega$, pieskaras tai punktos $A$ un $B$; $AB$ krusto $OE$ punktā $X$.

Pierādīt, ka punkts $X$ nav atkarīgs no $M$ izvēles.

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

Aplūkosim 47.8. zīmējumu.

![](LV.TST.1997.9_12.5A.png){ width=300px }

47.8. zīm.

Skaidrs, ka $AB\perp OM$. Četrstūra $SXEM$ pretējo leņķu summa ir $180^{\circ}$, tātad ap to var apvilkt riņķa līniju; tāpēc $OX\cdot OE=OS\cdot OM$.

No līdzīgiem taisnleņķa trijstūriem $\triangle OSA$ un $\triangle OAM$ iegūstam
$$
\frac{OS}{OA}=\frac{OA}{OM}\quad\Rightarrow\quad OS\cdot OM=OA^2.
$$
Tātad $OX=\frac{OA^2}{OE}$ ir konstants lielums.
