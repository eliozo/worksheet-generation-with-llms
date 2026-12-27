# <lo-sample/> LV.TST.1996.9_12.1

Apskatām kopu $X_n=\{1; 2; \ldots; n\}$, $n\ge 3$. Par tās apakškopas $K$ svaru $S(K)$ sauksim $K$ visu elementu summu; tukšās kopas svars ir $0$. Apakškopu $K$ sauc par pāra, resp., nepāra apakškopu, ja tās svars ir pāra, resp., nepāra skaitlis.

**(A)** Pierādīt, ka pāra apakškopu ir tikpat, cik nepāra.

**(B)** Pierādīt, ka pāra apakškopu svaru summa vienāda ar nepāra apakškopu svaru summu.

**(C)** Aprēķināt visu pāra apakškopu svaru summu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim ar $a_n$ un $b_n$ attiecīgi nepāra un pāra apakškopu skaitu, ar $A_n$ un $B_n$ – attiecīgi nepāra apakškopu svaru summu un pāra apakškopu svaru summu. Tā kā $n$ elementu kopai pavisam ir $2^n$ apakškopas, ieskaitot viņu pašu un tukšo kopu, tad

$$
a_n+b_n=2^n \tag{1}
$$

**(A)** Apzīmēsim pāra skaitļu skaitu kopā $X_n$ ar $\alpha$, bet nepāra skaitļu skaitu tajā – ar $\beta$. Skaidrs, ka $\alpha=\left[\frac{n}{2}\right]$ un $\beta=n-\left[\frac{n}{2}\right]$. Katra nepāra kopa sastāv no dažiem (varbūt neviena) pāra skaitļiem un nepāra daudzuma nepāra skaitļiem. Pāra skaitļus šādam mērķim var izvēlēties $2^\alpha$ veidos, nepāra skaitļus – $2^{\beta-1}$ veidos, jo $C_\beta^1+C_\beta^3+C_\beta^5+\ldots=2^{\beta-1}$, kā zināms no Ņūtona binoma īpašībām.

Tāpēc nepāra kopu var izvēlēties $2^\alpha\cdot 2^{\beta-1}=2^{\alpha+\beta-1}$ veidos. Tā kā $\alpha+\beta=n$, no šejienes iegūstam, ka $a_n=2^{n-1}$, un no $(1)$ seko, ka $b_n=2^{n-1}$. Tātad

$$
a_n=b_n. \tag{2}
$$

**(B)** Šķirosim divus gadījumus.

Ja $n$ – nepāra skaitlis.

Nepāra kopas, kuras var izveidot no $X_n$ elementiem, ir divu veidu: tās nepāra kopas, kas izveidotas no $X_{n-1}=\{1; 2; \ldots; n-1\}$ elementiem, nelietojot skaitli $n$, un tās pāra kopas, kas izveidotas no $X_{n-1}$ elementiem, apvienotas ar nepāra skaitli $n$. Pirmā veida nepāra kopu svaru summa apzīmēta ar $A_{n-1}$. Otrā veida nepāra kopu svaru summa sastāv no $B_{n-1}$ un no $b_{n-1}$ reizes izmantotā skaitļa $n$. Tātad

$$
A_n=A_{n-1}+B_{n-1}+n\cdot b_{n-1}=A_{n-1}+B_{n-1}+n\cdot 2^{n-2}. \tag{3}
$$

Līdzīgi iegūstam:

$$
B_n=B_{n-1}+A_{n-1}+n\cdot a_{n-1}=A_{n-1}+B_{n-1}+n\cdot 2^{n-2}. \tag{4}
$$

No $(3)$ un $(4)$ seko, ka

$$
A_n=B_n,
$$

kur $n$ – nepāra skaitlis. $\tag{5}$

Ja $n$ – pāra skaitlis. Šo gadījumu aplūko līdzīgi iepriekšējam.

**(C)** Katras apakškopas un tās papildinājuma svaru summa ir $1+2+\ldots+n=\frac{1}{2}n(n+1)$. Tā kā kopu ir $2^n$, tad šādu savstarpēji papildinošu apakškopu pāru ir $2^{n-1}$. Tāpēc visu apakškopu svaru summa ir $2^{n-1}\cdot\frac{1}{2}n(n+1)=2^{n-2}\cdot n(n+1)$. No otras puses, šī summa ir $A_n+B_n$. Tā kā $A_n=B_n$, tad $B_n=A_n=2^{n-3}\cdot n(n+1)$.


# <lo-sample/> LV.TST.1996.9_12.2

Riņķa līnijā ievilkts izliekts sešstūris $ABCDEF$. Pierādīt, ka diagonāles $AD$, $BE$, $CF$ krustojas vienā punktā tad un tikai tad, kad

$$
AB\cdot CD\cdot EF=BC\cdot DE\cdot FA.
$$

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

Aplūkosim zīmējumu.

![](LV.TST.1996.9_12.2A.png){ width=200px }

46.6. zīm.

No divu ievilktu leņķu vienādības seko, ka trijstūri $\triangle OAB$ un $\triangle OED$ ir līdzīgi. Tātad

$$
\frac{AB}{ED}=\frac{OA}{OE}=\frac{OB}{OD}.
$$

Līdzīgi

$$
\frac{CD}{AF}=\frac{CO}{OA}=\frac{DO}{OF}
$$

un

$$
\frac{EF}{BC}=\frac{EO}{OC}=\frac{FO}{OB}.
$$

Tātad

$$
\left(\frac{AB}{ED}\cdot\frac{CD}{AF}\cdot\frac{EF}{BC}\right)^2
=
\frac{OA}{OE}\cdot\frac{OB}{OD}\cdot\frac{CO}{OA}\cdot\frac{DO}{OF}\cdot\frac{EO}{OC}\cdot\frac{FO}{OB}=1.
$$

No šejienes seko prasītā vienādība. Apgriezto apgalvojumu pierāda, aplūkojot sešstūri, kuram viena virsotne nobīdīta tā, lai tā diagonāles krustotos vienā punktā.


# <lo-sample/> LV.TST.1996.9_12.3

Atrast visus tādus pirmskaitļus $p$, ka $p \cdot (2^{p-1}-1)$ ir naturāla skaitļa pakāpe, augstāka par pirmo, un pierādīt, ka citu bez atrastajiem nav.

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

Apzīmējam

$$
p(2^{p-1}-1)=x^k,\qquad k>1.
$$

Skaidrs, ka $p\ne 2$. Tad $p$ ir nepāra pirmskaitlis; $p=2q+1$. Tā kā $x$ dalās ar $p$, tad $x=p^m y$, kur $y$ nedalās ar $p$; iegūstam

$$
p(2^{2q}-1)=(p^m y)^k
$$

un

$$
(2^q-1)(2^q+1)=p^{mk-1}y^k.
$$

Skaitļi $2^q-1$ un $2^q+1$ ir savstarpēji pirmskaitļi; tas seko no tā, ka to starpība ir $2$, tātad vienīgais kopīgais dalītājs varētu būt $2$, kas nepāra skaitļiem neder.

Tātad tā no iekavām $2^q-1$ un $2^q+1$, kas nedalās ar $p$, ir kāda naturāla skaitļa $k$-tā pakāpe. Šķirosim divus gadījumus.

**(A)** $2^q-1=z^k$. Tad $z$ – nepāra skaitlis. Ja $k$ ir pāra skaitlis un $q>1$, tad iegūstam pretrunu pēc moduļa $4$. Tāpēc $q=1$, $p=3$. Pārbaude parāda, ka tas der.

Ja $k$ – nepāra, tad

$$
2^q=(z+1)(z^{k-1}-z^{k-2}+\cdots+1);
$$

otrajā iekavā ierakstīts nepāra skaitlis, lielāks par $1$, bet tas nav iespējams.

**(B)** $2^q+1=z^k$, $z$ – nepāra. Ja $k$ – nepāra, tad pretrunu iegūst kā iepriekš. Ja $k=2t$, tad

$$
(z^t-1)(z^t+1)=2^q.
$$

Skaitļiem $z^t-1$ un $z^t+1$ jābūt divnieka pakāpēm, kas atšķiras viena no otras par $2$. Tātad tās ir $2$ un $4$. Tāpēc $z^t-1=2$, $z=3$, $t=1$, $q=3$, $p=7$.

Pārbaude parāda, ka $p$ vērtība $7$ der.


# <lo-sample/> LV.TST.1996.9_12.4

Katra kuba skaldne sadalīta $n \times n$ vienādos kvadrātiņos. Pa kuba virsmu novilkta slēgta lauzta līnija, kas iet pa kvadrātiņu malām un katra kvadrātiņa katrā virsotnē ieiet tieši vienu reizi.

Pierādīt, ka to daļu laukumi, kurās tā sadala kuba virsmu, ir vienādi.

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

Katrs no apskatāmajiem apgabaliem veidojams, pakāpeniski pievienojot pa vienai rūtiņai tā, lai apgabala iekšienē neatrastos nevienas rūtiņas neviena virsotne un lai pievienojamai rūtiņai būtu kopīga mala ar tieši vienu no rūtiņām, kas jau iepriekš iekļautas apgabalā.

Pieņemot rūtiņas malas garumu par $1$ un apzīmējot apgabala laukumu ar $L$, bet perimetru ar $P$, ar matemātiskās indukcijas palīdzību viegli pierāda formulu

$$
L=\frac{1}{2}P-1.
$$

Indukciju izdara pēc apgabala rūtiņu skaita.

Tā kā abiem apgabaliem ir kopīga robeža – novilktā lauztā līnija, tad to perimetri ir vienādi. Tāpēc ir vienādi arī to laukumi.


# <lo-sample/> LV.TST.1996.9_12.5

Apskatām skaitļus $3^n-2^n$, $n=1; 2; 3; \ldots$.

Pierādīt, ka nekādi trīs no tiem neveido ģeometrisku progresiju.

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

Virkne $a_n=3^n-2^n$ acīmredzami ir augoša.

Pieņemsim, ka trīs šīs virknes locekļi $a_m$, $a_n$, $a_k$ ($m<n<k$) veido ģeometrisku progresiju. Tad

$$
a_m a_k=a_n^2. \tag{1}
$$

Pierādīsim nevienādības:

$$
a_m a_{2n-m}<a_n^2, \tag{2}
$$

$$
a_m a_{2n-m+1}>a_n^2. \tag{3}
$$

Tad no virknes monotonitātes seko, ka $2n-m<k<2n-m+1$, kas nav iespējams, jo $2n-m$ un $2n-m+1$ ir divi viens otram sekojoši naturāli skaitļi, starp kuriem nevar atrasties neviens naturāls skaitlis $k$.

Nevienādība $(2)$ pārveidojas par

$$
\left(\frac{3}{2}\right)^{n-m}+\left(\frac{2}{3}\right)^{n-m}>2,
$$

kas seko no nevienādības starp vidējo aritmētisko un vidējo ģeometrisko.

Nevienādība $(3)$ identisku pārveidojumu ceļā pārveidojas par acīmredzamu nevienādību

$$
(3^{m-1}-2^{m-1})(2\cdot 3^{2n-m+1}-2^{2n-m+1})+2^{n+1}3^{m-1}(3^{n-m+1}-2^{n-m+1})>0.
$$
