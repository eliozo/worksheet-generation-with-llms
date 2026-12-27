# <lo-sample/> LV.TST.1979.8_9.1

Pierādīt, ka bezgalīgi daudziem pirmskaitļiem $p$ var atrast tādus naturālus skaitļus $x$ un $y$, ka $2x^2+2x+1=py$.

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

Jāpierāda, ka polinoma $2x^2+2x+1$ vērtības, kur $x=1,2,3,\ldots,n,\ldots$, dalās ar bezgalīgi daudziem pirmskaitļiem.

Pieņemsim no pretējā, ka šīs vērtības dalās tikai ar galīgu daudzumu pirmskaitļu $P_1$, $P_2$, $P_3$, $\ldots$, $P_n$. Aplūkosim vērtību $x_0=P_1\cdot P_2\cdot P_3\cdots P_n$. Tātad $2x_0^2+2x_0+1$ nedalās ne ar $P_1$, ne ar $P_2$, ne ar $P_3$, $\ldots$ ne ar $P_n$ -- visos gadījumos rodas atlikums $1$. Bet $2x_0^2+2x_0+1$ ar vismaz vienu pirmskaitli (varbūt pats ar sevi) noteikti dalās. Tātad $2x_0^2+2x_0+1$ dalās ar kādu citu pirmskaitli, ne ar $P_1$, $P_2$, $P_3$, $\ldots$, $P_n$. Iegūta pretruna.


# <lo-sample/> LV.TST.1979.8_9.2

Cik virsotņu var būt daudzstūrim, kura visas diagonāles ir vienādas? Daudzstūris ir izliekts.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kvadrātā un regulārā piecstūrī visas diagonāles ir kongruentas. Ja pieņemsim, ka arī trijstūrī “visas diagonāles” ir kongruentas (jo tam diagonāļu nemaz nav), tad redzam, ka šādam daudzstūrim var būt $3$, $4$ vai $5$ malas. Pierādīsim, ka vairāk kā $5$ malas tādam daudzstūrim nevar būt. Ja daudzstūrim ir vismaz sešas virsotnes, tad ņemsim divas secīgas virsotnes $A$ un $B$, un divas tām pretējas $E$ un $F$, tā ka diagonāles $AE$ un $BF$ krustojas. Divu diagonāļu $AE$ un $BF$ summa ir lielāka par četrstūra $ABEF$ malu $BE$ un $AF$ summu. Tātad visi šie nogriežņi nevar būt vienādi.


# <lo-sample/> LV.TST.1979.8_9.3

Dots, ka $n \geq 2$, $x_1+x_2+\cdots+x_n=1$, $x_1\geq 0$, $x_2\geq 0,\ldots,x_n\geq 0$. Aprēķināt izteiksmes $x_1x_2+x_2x_3+\cdots+x_{n-1}x_n$ lielāko iespējamo vērtību.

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

Apzīmēsim $A=x_1+x_3+x_5+\cdots$ un $B=x_2+x_4+\cdots$, tad
$$
x_1x_2+x_2x_3+\cdots+x_{n-1}x_n\le A\cdot B\le \left(\frac{A+B}{2}\right)^2=\frac{1}{4}.
$$
Šī vērtība ir iespējama, ņemot $x_1=x_2=\frac{1}{2}$, $x_3=x_4=\cdots=x_n=0$.


# <lo-sample/> LV.TST.1979.8_9.4

Trijstūra $ABC$ laukums ir $1$. Spēlētājs $X$ izvēlas punktu $A_1$ uz malas $BC$, pēc tam spēlētājs $Y$ izvēlas punktu $B_1$ uz malas $AC$, pēc tam spēlētājs $X$ izvēlas punktu $C_1$ uz malas $AB$. Spēlētājs $X$ grib, lai trijstūra $A_1B_1C_1$ laukums būtu pēc iespējas lielāks, bet $Y$ grib, lai tas būtu pēc iespējas mazāks. Kādu vislielāko trijstūra $A_1B_1C_1$ laukumu var nodrošināt spēlētājs $X$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka $X$ var garantēt, lai $S_{A_1B_1C_1}=\frac{1}{4}$, un nevar garantēt lielāku $S_{A_1B_1C_1}$ vērtību.

**(A)** Izvēloties $A_1$ malas $BC$ viduspunktā un $C_1$ malas $AB$ viduspunktā, $X$ garantē, ka $S_{A_1B_1C_1}=\frac{1}{4}$.

**(B)** Ja $Y$ izvēlas $B_1$ uz malas $AC$ tā, ka $A_1B_1\parallel AB$, tad neatkarīgi no $C_1$ izvēles $S_{A_1B_1C_1}\le\frac{1}{4}$.


# <lo-sample/> LV.TST.1979.8_9.5

Maijā klase devās trijos pārgājienos. Katrs skolnieks piedalījās vismaz vienā pārgājienā. Pirmajā pārgājienā zēnu bija ne vairāk kā puse dalībnieku, otrajā -- ne vairāk kā trešdaļa, trešajā -- ne vairāk kā ceturtdaļa. Klasē pavisam ir $34$ skolnieki. Kāds ir lielākais skaits zēnu, kas tajā var būt?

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

Apzīmēsim zēnu skaitu klasē ar $Z$, zēnu skaitu pārgājienos attiecīgi ar $Z_1$, $Z_2$, $Z_3$, atbilstošos meiteņu skaitus attiecīgi ar $M$, $M_1$, $M_2$, $M_3$. Tad $Z_1\le M_1\le M$, $Z_2\le\frac{M_2}{2}\le\frac{M}{2}$, $Z_3\le\frac{M_3}{3}\le\frac{M}{3}$. Saskaitot $Z_1+Z_2+Z_3\le\frac{11}{6}M$. Tā kā katrs skolēns piedalījās vismaz vienā pārgājienā, tad $Z\le\frac{11}{6}M=\frac{11}{6}(34-Z)$. Atrisinot nevienādību iegūstam, ka $Z\le 22$.

$22$ zēni var būt gadījumā, ja katrā pārgājienā piedalījās visas $12$ meitenes, bet $Z_1=12$, $Z_2=6$, $Z_3=4$ un katrs zēns piedalās tieši vienā pārgājienā.


# <lo-sample/> LV.TST.1979.10.1

Pieņemsim, ka esam pierādījuši, ka katram naturālam $n$ izpildās vienādība $\sin nx=\sin x\cdot Q_{n-1}(\cos x)$, kur $Q_{n-1}(t)$ ir $(n-1)$-ās pakāpes polinoms ar mainīgo $t$. Pierādīt, ka polinoma $Q_{n-1}$ koeficientu summa ir $n$.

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

Pierakstīsim doto vienādību kā $\frac{\sin nx}{\sin x}=Q_{n-1}(\cos x)$. Acīmredzot, $Q_{n-1}$ koeficientu summa ir
$$
Q_{n-1}(1)=\lim_{x\to 0}Q_{n-1}(\cos x)=\lim_{x\to 0}\frac{\sin nx}{\sin x}=n\cdot\lim_{x\to 0}\left(\frac{\sin nx}{nx}\cdot\frac{x}{\sin x}\right)=n.
$$


# <lo-sample/> LV.TST.1979.10.2

Pierādīt, ka eksistē tāds naturāls skaitlis $n$, ka $n^2+1$ dalās ar $5^{1979}$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ar matemātisko indukciju pierādīsim, ka katram $k$ eksistē tāds $n_k$, ka $n_k^2+1$ dalās ar $5^k$.

Ja $k=1$, $n_1=2$, jo $2^2+1$ dalās ar $5$.

Skaitli $n_{k+1}$ meklēsim formā $n_k+l\cdot 5^k$. Ja $n_k^2+1=5^k m$, tad
$$
(n_k+l\cdot 5^k)^2+1=n_k^2+2\cdot l\cdot n_k\cdot 5^k+l^2\cdot 5^{2k}+1
$$
un
$$
(n_k+l\cdot 5^k)^2+1\equiv 0 \pmod{5^{k+1}}
$$
tad un tikai tad, ja
$$
5^k\cdot m+2\cdot l\cdot n_k\cdot 5^k\equiv 0 \pmod{5^{k+1}},
$$
t.i.,
$$
m+2\cdot l\cdot n_k\equiv 0 \pmod{5}.
$$
Tātad
$$
l\equiv -\frac{m}{2\cdot n_k} \pmod{5}.
$$
Šādu $l$ var izvēlēties, jo $n_k$ nedalās ar $5$.


# <lo-sample/> LV.TST.1979.10.3

Dota visur definēta un nepārtraukta funkcija $f(x)$, kas nav konstante, un $T_1$ un $T_2$ ir tās periodi. Pierādīt, ka $\frac{T_1}{T_2}$ ir racionāls skaitlis. Vai to var apgalvot, ja $f$ nav nepārtraukta?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $f$ nav nepārtraukta funkcija, to nevar apgalvot. Kā kontrpiemēru var aplūkot funkciju, kas vienāda ar $1$ punktos $x=a+b\sqrt{2}$, $a$ un $b$ -- racionāli skaitļi; bet pārējos punktos funkcijas vērtība ir $0$. Šīs funkcijas periodi ir skaitļi $1$ un $\sqrt{2}$, kuru attiecība nav racionāls skaitlis.

Atrisinājuma ideja nepārtrauktai funkcijai seko no tā, ka jebkuriem skaitļiem $a$ un $b$, kuru attiecība ir iracionāls skaitlis, var atrast veselus skaitļus $u$ un $v$, ka izteiksmes $u\cdot a+v\cdot b$ vērtība ir patvaļīgi maza.


# <lo-sample/> LV.TST.1979.10.4

Trijstūris $ABC$ nav regulārs. Tajā ievilktā riņķa līnija pieskaras tā malām punktos $A_1,B_1,C_1$. Trijstūrī $A_1,B_1,C_1$ ievilktā riņķa līnija pieskaras šī trijstūra malām punktos $A_2,B_2,C_2$ utt. Pierādīt, ka starp šiem trijstūriem nav līdzīgu.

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

Apzīmēsim $\triangle ABC$ iekšējo leņķu lielumus ar $A$, $B$, $C$ un $\triangle A_1B_1C_1$ iekšējo leņķu lielumus ar $A_1$, $B_1$, $C_1$ utt.

![](LV.TST.1979.10.4A.png){ width=150px }

29.3. zīm.

Tad $\angle BC_1A_1=\angle BA_1C_1=\frac{180^{\circ}-\angle B}{2}$, $\angle CA_1B_1=\angle CB_1A_1=\frac{180^{\circ}-\angle C}{2}$; tāpēc
$$
\angle A_1=180^{\circ}-\angle BA_1C_1-\angle CA_1B_1=180^{\circ}-\frac{180^{\circ}-\angle B}{2}-\frac{180^{\circ}-\angle C}{2}=\frac{\angle B+\angle C}{2}.
$$
Līdzīgi $B_1=\frac{A+C}{2}$, $C_1=\frac{A+B}{2}$ (leņķa simbolu nerakstīsim).

Sareizinot nevienādības
$$
A_1=\frac{B+C}{2}\geq \sqrt{BC},\quad B_1=\frac{A+C}{2}\geq \sqrt{AC},\quad C_1=\frac{A+B}{2}\geq \sqrt{AB}
$$
iegūstam $A_1B_1C_1>ABC$, jo vienādība iespējama tikai regulāra trijstūra gadījumā. Līdzīgi iegūstam nevienādību virkni
$$
ABC<A_1B_1C_1<A_2B_2C_2<\ldots<A_nB_nC_n\ldots .
$$
Tātad starp aplūkotajiem trijstūriem nav līdzīgu.


# <lo-sample/> LV.TST.1979.10.5

Punkti $A_1,B_1,C_1$ pieder pie vienas taisnes un $B_1$ ir nogriežņa $A_1C_1$ viduspunkts. Punkti $A_2,B_2,C_2$ arī pieder pie vienas taisnes, un $B_2$ ir nogriežņa $A_2C_2$ viduspunkts. Pierādīt, ka nogriežņu $A_1A_2,B_1B_2,C_1C_2$ viduspunkti atrodas uz viena taisnes.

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

Izvēlēsimies plaknē patvaļīgu punktu $O$, un vektoru $\overrightarrow{OX}$ apzīmēsim ar burtu $x$. Uzskatīsim, ka punkti $M$, $N$, $K$ ir attiecīgi nogriežņu $A_1A_2$, $B_1B_2$, $C_1C_2$ viduspunkti. Tad
$$
m=\frac{1}{2}(a_1+a_2),\quad k=\frac{1}{2}(c_1+c_2),\quad b_1=\frac{1}{2}(a_1+c_1),\quad b_2=\frac{1}{2}(a_2+c_2),
$$
$$
n=\frac{1}{4}(a_1+a_2+c_1+c_2).
$$
No šejienes $\overrightarrow{MN}=\overrightarrow{NK}=\frac{1}{4}(c_1+c_2-a_1-a_2)$, kas arī bija jāpierāda.


# <lo-sample/> LV.TST.1979.11.1

Funkcija $f(x)$ ir visur definēta, un tai eksistē atvasinājums visos skaitļu taisnes punktos. Pierādīt, ka eksistē tāda $x$ vērtība, ka $f'(x)<1+(f(x))^2$, $|x|\le 2$.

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

Pieņemsim pretējo, ka intervālā $[-2,2]$ visur $f'(x)\geq 1+(f(x))^2$. Tad šajā intervālā $\frac{f'(x)}{1+(f(x))^2}\geq 1$. Tāpēc
$$
\int_{-2}^{2}\frac{f'(x)}{1+(f(x))^2}\,dx\geq 4.
$$
Bet
$$
\int_{-2}^{2}\frac{f'(x)}{1+(f(x))^2}\,dx=\int_{-2}^{2}d(\operatorname{arctg} f(x))=\operatorname{arctg} f(2)-\operatorname{arctg} f(-2)<\frac{\pi}{2}-\left(-\frac{\pi}{2}\right)=\pi<4.
$$


# <lo-sample/> LV.TST.1979.11.2

Vai var atrast plaknē $1979$ punktus, no kuriem nekādi $3$ neatrodas uz vienas taisnes un attālums starp jebkuriem diviem ir vesels skaitlis?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, var.

Vispirms atzīmēsim, ka mums pietiek konstruēt punktus, attālumi starp kuriem ir racionāli skaitļi. Jo palielinot šo zīmējumu $n$ reizes, kur $n$ ir visu attālumu kopsaucējs, iegūsim prasīto konfigurāciju.

Izvēlamies leņķi $\frac{\alpha}{2}$ (pietiekoši mazu), kura sinuss un kosinuss ir racionāli. Tādu leņķi var izvēlēties taisnleņķa trijstūrī ar malām $2n$, $n^2-1$, $n^2+1$. Uz riņķa līnijas ar rādiusu $1$ atliekam $1979$ punktus, kurus atdala loki ar doto leņķa lielumu $\alpha$. Attālums starp šādiem punktiem ir racionāls skaitlis $2\sin\frac{m\alpha}{2}$, jo to var izteikt kā polinomu no $\sin\frac{\alpha}{2}$ un $\cos\frac{\alpha}{2}$.


# <lo-sample/> LV.TST.1979.11.3

Pierādīt, ka eksistē bezgalīgi daudz naturālu skaitļu, kas nav izsakāmi kā $1979$ naturālu skaitļu $1979$-o pakāpju summas.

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

Aplūkosim skaitļus, kas ir mazāki par $n^{1979}$. Izsakot tos kā $1979$-to pakāpju summas, var izmantot tikai $n-1$ skaitļus $1^{1979},2^{1979},\ldots,(n-1)^{1979}$. Tātad var sastādīt ne vairāk kā $(n-1)^{1979}$ summas ar $1979$ locekļiem. Tā kā $n^{1979}-(n-1)^{1979}\to\infty$, tad bezgalīgi daudz skaitļu prasītajā formā nav izsakāmi.


# <lo-sample/> LV.TST.1979.11.4

Dots, ka $p+q=1$, $0<p<1$, bet $m$ un $n$ ir naturāli skaitļi. Pierādīt, ka
$$(1-p^m)^n+(1-q^n)^m\geq 1.$$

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

Aplūkosim taisnstūri ar $m\times n$ rūtiņām. Pieņemsim, ka katrā rūtiņā ar varbūtību $p$ ierakstīts $1$, bet ar varbūtību $q$ ierakstīts $0$. Tad $p^m$ ir varbūtība, ka vienā fiksētā rindiņā visās rūtiņās ierakstīts $1$; bet $1-p^m$ ir varbūtība, ka vienā fiksētā rindiņā ir vismaz viena vērtība $0$. Tātad, $(1-p^m)^n$ ir varbūtība, ka katrā no $n$ rindiņām ir vismaz viena $0$; bet $(1-q^n)^m$ ir varbūtība, ka katrā kolonā ir vismaz viens $1$.

Atliek pierādīt, ka vismaz viens no šiem apgalvojumiem vienmēr izpildās. Pretējā gadījumā būtu rindiņa, kas sastāv tikai no vieniniekiem, un kolona, kas sastāv tikai no nullēm. Kas varētu būt to krustojumā?


# <lo-sample/> LV.TST.1979.11.5

Divu cilindru rādiusu garumi ir $1$, augstumu garumi ir $10$, to asis ir perpendikulāras un krustojas augstumu viduspunktos. Aprēķināt abu cilindru kopējās daļas tilpumu.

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

Konstruēsim sfēru, kura pieskaras abiem cilindriem no iekšpuses. Tās tilpums ir $\frac{4}{3}\pi$. Aplūkosim plakni, kas paralēla abu cilindru asīm. Tās šķēlums ar cilindru kopējo daļu ir kvadrāts, kas apvelk riņķi, kas ir konstruētās sfēras šķēlums. Kvadrāta un tai ievilktā riņķa laukumu attiecība ir $4:\pi$. No Kavaljēri principa seko, ka tā saglabājas arī tilpumiem. Tātad kopējās daļas tilpums ir
$$
\frac{4}{3}\pi\cdot\frac{4}{\pi}=\frac{16}{3}.
$$
