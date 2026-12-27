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
