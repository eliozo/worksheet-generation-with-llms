# <lo-sample/> LV.VOL.1985.8.1

Atrisināt vienādojumu  
$\sqrt[11]{x+\sqrt{2x-1}}=2.$

Atbildi centieties pierakstīt parastajā decimālajā pierakstā, neizmantojot pakāpes, saknes zīmes utt.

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

Vienādojumu kāpina $11.$ pakāpē un pēc tam pārveido.

Atbilde: $x=1985$.


# <lo-sample/> LV.VOL.1985.8.2

Četras riņķa līnijas ar vienādiem rādiusiem krustojas vienā punktā $O$. Četrstūra $ABCD$ malas katra pieskaras divām riņķa līnijām (35.1.zīm.). Pierādīt, ka ap četrstūri $ABCD$ var apvilkt riņķa līniju.

![](LV.VOL.1985.8.2.png){ width=200px }

35.1. zīm.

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

Apzīmēsim doto četru riņķa līniju centrus ar $M$, $N$, $P$, $R$. Ap četrstūri $MNPR$ var apvilkt riņķa līniju ar centru punktā $O$. Tā kā četrstūra $ABCD$ malas ir paralēlas četrstūra $MNPR$ malām, tad šo četrstūru atbilstošie leņķi ir vienādi. Tātad arī ap četrstūri $ABCD$ var apvilkt riņķa līniju.


# <lo-sample/> LV.VOL.1985.8.3

Trijstūrī $\triangle ABC$ novilkti nogriežņi $AM$ un $CN$, kas krustojas punktā $O$. Dots, ka trijstūra $\triangle AON$ laukums ir $S_1$, trijstūra $\triangle MOC$ laukums ir $S_2$, bet trijstūra $\triangle AOC$ laukums ir $S_3$ (35.2.zīm.).

**(A)** Pierādīt, ka trijstūra $\triangle MON$ laukums ir $\dfrac{S_1\cdot S_2}{S_3}$.

**(B)** Aprēķināt trijstūra $\triangle ABC$ laukumu.

![](LV.VOL.1985.8.3.png){ width=250px }

35.2.zīm.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 35.5. zīm.

![](LV.VOL.1985.8.3A.png){ width=250px }

35.5. zīm.

**(A)** Trijstūros $MNO$, $CMO$, $ANO$, $ACO$ novilksim augstumus pret taisni $NC$. Trijstūriem $MNO$ un $CMO$ augstumi ir vienādi, apzīmēsim tos ar $h_1$. Trijstūriem $ANO$ un $ACO$ arī ir vienādi, apzīmēsim tos ar $h_2$. Trijstūra $MNO$ laukumu apzīmēsim ar $S_4$.

Tad

$$S_1=NO\cdot\frac{h_2}{2};\quad S_2=OC\cdot\frac{h_1}{2};\quad S_3=OC\cdot\frac{h_2}{2};\quad S_4=ON\cdot\frac{h_1}{2}.$$

No šejienes $S_1S_2=ON\cdot OC\cdot\frac{h_1h_2}{4}=S_3S_4$ un $S_4=\frac{S_1S_2}{S_3}$.

**(B)** Trijstūra $BMN$ laukumu apzīmēsim ar $S_5$. Tad

$$
\frac{S_{BMN}}{S_{ACN}}=\frac{S_5}{S_1+S_4}=\frac{BN}{AN};\quad
\frac{S_{BCN}}{S_{ACN}}=\frac{S_5+S_4+S_2}{S_1+S_3}=\frac{BN}{AN}.
$$

No šejienes $\frac{S_5}{S_1+S_4}=\frac{S_5+S_4+S_2}{S_1+S_3}$. Ievērojot, ka $S_4=\frac{S_1S_2}{S_3}$, iegūstam

$$
S_{ABC}=\frac{S_3\left(S_1S_2+S_1S_3+S_2S_3+S_3^2\right)}{S_3^2-S_1S_2}.
$$


# <lo-sample/> LV.VOL.1985.8.4

Doti $1985$ dažādi akmeņi, kuru svars ir $1\ \mathrm{kg}$, $2\ \mathrm{kg}$, $3\ \mathrm{kg}$, $\ldots$, $1984\ \mathrm{kg}$, $1985\ \mathrm{kg}$. Vai tos var sadalīt $5$ kaudzītēs tā, lai akmeņu skaits visās kaudzītēs būtu vienāds un visu kaudžu svars arī būtu vienāds?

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

To var izdarīt. Vispirms izvietojam pirmos $15$ akmeņus piecas kaudzes pa $3$ akmeņiem ar vienādiem svariem. Kaudzes ir šādas:

$(1,15,8)$, $(2,13,9)$, $(3,11,10)$, $(4,14,6)$, $(5,12,7)$.

Pēc tam pievienojam pa $10$ nākošajiem (katrā kaudzē pa diviem ar vienādu kopējo svaru -- smagākais $+$ vieglākais, utt.).


# <lo-sample/> LV.VOL.1985.8.5

Uz tāfeles uzrakstīti $12$ skaitļi

$$1\quad \frac{1}{2}\quad \frac{1}{3}\quad \frac{1}{4}\ldots\frac{1}{11}\quad \frac{1}{12}.$$

**(A)** Pierādīt, ka nevar katram skaitlim priekšā pierakstīt “$+$” vai “$-$” zīmi tā, lai iegūtās summas vērtība būtu $0$.

**(B)** Kādu mazāko daudzumu skaitļu jānodzēš, lai, atlikušajiem priekšā pierakstot “$+$” vai “$-$” zīmes, varētu iegūt summu $0$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim pretējo, ka to var izdarīt. Vienādībā

$$
\pm\frac{1}{1}\pm\frac{1}{2}\pm\frac{1}{3}\pm\cdots\pm\frac{1}{12}=0
$$

novedīsim visus kreisās puses locekļus pie mazākā kopsaucēja $2^3\cdot 3^2\cdot 5\cdot 7\cdot 11$. Papildreizinātāji skaitītājā visiem locekļiem, izņemot $\frac{1}{8}$, būs pāra skaitļi, bet loceklim $\frac{1}{8}$ -- nepāra skaitlis. Tāpēc skaitītājs kreisās puses daļai būs nepāra skaitlis; tātad tas nav $0$, un vienādība neizpildās.

**(B)** Lai arī kādi skaitļi nebūtu nodzēsti, iepriekšējais spriedums paliek spēkā, ja tikai $\frac{1}{8}$ nav nodzēsta. Tātad $\frac{1}{8}$ noteikti jānodzēš.

Aplūkojot dalāmību ar $3$, konstatējam, ka jānodzēš $\frac{1}{9}$.

Līdzīgi pierāda, ka jānodzēš $\frac{1}{7}$ un $\frac{1}{11}$.

Ja $\frac{1}{5}$ un $\frac{1}{10}$ ir ar vienādām zīmēm, tās aizstājam ar vienu daļu $\frac{3}{10}$, ja ar dažādām – ar daļu $\frac{1}{10}$. Aplūkojot dalāmību ar $5$, konstatējam, ka arī šīs daļas jāatmet.

No atlikušajiem skaitļiem var sastādīt prasīto summu

$$
1-\frac{1}{2}-\frac{1}{3}-\frac{1}{4}+\frac{1}{6}-\frac{1}{12}=0.
$$


# <lo-sample/> LV.VOL.1985.9.1

Izliektā četrstūrī $ABCD$ malas $BC$ un $AD$ ir paralēlas. Ir zināms, ka uz četrstūra malām un tā diagonālēm var izvēlēties virzienus (pārvēršot malas un diagonāles par vektoriem) tā, ka iegūto $6$ vektoru summa ir $\vec{0}$. Kāda var būt malu $BC$ un $AD$ garumu attiecība?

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

Aplūkojot dažādus vektoru izvietojumus, iegūstam, ka doto vektoru summa var būt nulle tikai, ja paralēlo malu attiecība ir $1$ vai $3$.


# <lo-sample/> LV.VOL.1985.9.2

Funkcija $f(x)$ definēta visām reālām $x$ vērtībām. Zināms, ka $f(1)=0$ un visiem $x$ un $y$ ir spēkā vienādība

$$|f(x)-f(y)|=|x-y|.$$

Noteikt funkciju $f(x)$. (Mēģiniet atrast visas iespējas un pierādīt, ka citu bez atrastajām nav.)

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

Ņemot $y=1$, iegūstam $|f(x)|=|x-1|$.

No vienādības $|f(x)-f(y)|=|x-y|$ un nepārtrauktas funkcijas definīcijas seko, ka funkcija $f(x)$ ir nepārtraukta.

Tātad iespējami šādi četri varianti.

$$f_1(x)=x-1,$$

$$f_2(x)=1-x,$$

$$
f_3(x)=
\begin{cases}
1-x, & \text{ja } x\le 1,\\
x-1, & \text{ja } x>1.
\end{cases}
$$

$$
f_4(x)=
\begin{cases}
1-x, & \text{ja } x>1,\\
x-1, & \text{ja } x\le 1.
\end{cases}
$$

Viegli redzēt, ka der tikai pirmās divas funkcijas.


# <lo-sample/> LV.VOL.1985.9.3

Kvadrāts sagriezts $5$ taisnstūros, kā parādīts 35.3. zīmējumā. Zināms, ka to četru taisnstūru laukumi, kas piekļaujas kvadrāta malām, ir vienādi. Pierādīt, ka iekšējais taisnstūris ir kvadrāts.

![](LV.VOL.1985.9.3.png){ width=150px }

35.3. zīm.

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

Pierāda sekojošu apgalvojumu: taisnstūri, kas piekļaujas kvadrāta malām, ir vienādi. Pieņemam pretējo, ka tie nav vienādi. Tad no šiem taisnstūriem izvēlas visgarāko (tas ir arī visšaurākais), bet nākamais taisnstūris virzienā pretēji pulksteņa rādītāja virzienam izrādās garāks. Iegūta pretruna, kas pierāda mūsu apgalvojumu. Ja taisnstūri vienādi, tad acīmredzami iekšējais taisnstūris ir kvadrāts.


# <lo-sample/> LV.VOL.1985.9.4

Uz tāfeles uzrakstīja visus naturālos skaitļus no $1$ līdz $n$, katru vienu reizi. Pēc tam vienu nodzēsa. Atlikušo skaitļu vidējais aritmētiskais ir $\frac{602}{17}$. Kādu skaitli nodzēsa?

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

Doto skaitļu summa ir $\frac{n(n+1)}{2}$. Pēc tam, kad skaitlis $k$ tika nodzēsts no tāfeles, atlikušo skaitļu vidējais aritmētiskais ir

$$
\frac{\frac{n(n+1)}{2}-k}{n-1}=\frac{n}{2}+\frac{n-k}{n-1}.
$$

Skaitlis $\frac{n}{2}$ ir vai nu vesels skaitlis, vai arī skaitlis, kura daļveida daļa ir $\frac{1}{2}$. Skaitlis $\frac{n-k}{n-1}$ atrodas intervālā $(0,1]$. Ievērojot, ka $\frac{602}{17}=35\frac{7}{17}$, iegūstam divas iespējas:

$$
\begin{cases}
\frac{n}{2}=35,\\
\frac{n-k}{n-1}=\frac{7}{17}
\end{cases}
\quad \text{vai} \quad
\begin{cases}
\frac{n}{2}=34\frac{1}{2},\\
\frac{n-k}{n-1}=\frac{7}{17}+\frac{1}{2}.
\end{cases}
$$

Pirmajā gadījumā vienādojuma atrisinājumi nav veseli skaitļi. Otrajā gadījumā iegūstam $n=69$, $k=7$.

Tātad nodzēsa skaitli $7$.


# <lo-sample/> LV.VOL.1985.9.5

Ap galdu sēž matemātiķi $Z$, $A$ un $B$. Matemātiķis $Z$ saka: “Es esmu iedomājies divus naturālus skaitļus (varbūt vienādus). To summa ir” (iečukst ausī matemātiķim $A$), “bet to kvadrātu summa ir” (iečukst ausī matemātiķim $B$). Pēc tam starp $B$ un $A$ notiek šāda saruna.

$B$: “Es nezinu un nevaru zināt iedomātos skaitļus.”

$A$: “Es nezinu un nevaru zināt iedomātos skaitļus.”

$B$: “Es nezinu un nevaru zināt iedomātos skaitļus.”

$A$: “Es nezinu un nevaru zināt iedomātos skaitļus.”

$B$: “Es nezinu un nevaru zināt iedomātos skaitļus.”

$A$: “Es nezinu un nevaru zināt iedomātos skaitļus.”

$B$: “Tagad es zinu iedomātos skaitļus.”

Kādus skaitļus $Z$ iedomājies? (Visi sarunā izdarītie apgalvojumi ir patiesi.)

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

$Z$ bija iedomājies skaitļus $8$ un $9$.


# <lo-sample/> LV.VOL.1985.10.1

Atrisināt vienādojumu

$$
\sin^{4} x+\cos^{4} x=1.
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

Pārveidojam doto vienādojumu

$$
\sin^4 x+\cos^4 x=1 \quad \Leftrightarrow
$$

$$
\left(\sin^2 x+\cos^2 x\right)^2-2\sin^2 x\cos^2 x=1 \quad \Leftrightarrow
$$

$$
1-2\sin^2 x\cos^2 x=1 \quad \Leftrightarrow \quad 2\sin^2 x\cos^2 x=0.
$$

Atbilde: $x=k\cdot 90^{\circ}$, $k\in \mathbb{Z}$.


# <lo-sample/> LV.VOL.1985.10.2

Kāds mazākais skaits kuba šķautņu jāpārgriež, lai pa atlikušajām šķautnēm ne no vienas virsotnes nevarētu aiziet uz pretējo virsotni?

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

Jāpārgriež četras šķautnes.

Tiešām, ja mēs pārgriezīsim $4$ šķautnes, kas iet vienā virzienā (paralēlas), tad ne no vienas kuba virsotnes nevarēs nokļūt uz pretējo.

Ja pārgriežam tikai $3$ šķautnes, tad atradīsies divas pretējās virsotnes, kas ir savienotas. To pierāda, aplūkojot atsevišķus gadījumus.


# <lo-sample/> LV.VOL.1985.10.3

Istabā atrodas $10$ cilvēki. Vai var gadīties, ka viņiem ir šāds paziņu skaits šajā istabā:

**(A)** $9$; $9$; $9$; $8$; $8$; $8$; $7$; $6$; $4$; $3$;

**(B)** $9$; $9$; $9$; $8$; $8$; $8$; $7$; $6$; $4$; $4$?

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

**(A)** Ja cilvēks $A$ ir pazīstams ar cilvēku $B$, tad cilvēks $B$ ir pazīstams ar cilvēku $A$. Tāpēc kopējai paziņu skaita summai ir jābūt pāra skaitlim, bet pirmajā gadījumā šī summa ir nepāra skaitlis.

**(B)** Apzīmēsim cilvēkus ar burtiem un iekavās pierakstīsim to paziņu skaitu.

$A(9)$, $B(9)$, $C(9)$, $D(8)$, $E(8)$, $F(8)$, $G(7)$, $H(6)$, $I(4)$, $J(4)$.

Tā kā $A$, $B$ un $C$ ir pazīstami ar visiem grupas cilvēkiem, tad $3$ no $I$ un $J$ paziņām ir $A$, $B$ un $C$. $I$ un $J$ katrs no pārējiem cilvēkiem pazīst tikai vienu cilvēku. Tātad vienu no trim cilvēkiem $D$, $E$, $F$ nepazīst ne $I$, ne $J$. Šim cilvēkam nevar būt vairāk par $7$ paziņām. Iegūta pretruna. Tātad arī šāda paziņu skaita konfigurācija nav iespējama.


# <lo-sample/> LV.VOL.1985.10.4

Dota trijstūra piramīda un punkts $M$ tās iekšpusē. Pierādīt, ka uz piramīdas šķautnēm var izvēlēties $4$ punktus tā, lai tie būtu tāda izliekta četrstūra virsotnes, kura diagonāles krustojas punktā $M$. Cik dažādos veidos var izvēlēties šos punktus?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katras šādas četrstūra diagonāles galapunkti atrodas uz pretējām piramīdas šķautnēm. Izvēlēsimies šķautnes $CD$ un $AB$, un pierādīsim, ka diagonāli, kuras galapunkti atrodas uz šīm šķautnēm, var izvēlēties viennozīmīgi. Tiešām, šī diagonāle pieder plaknēm $CDM$ un $ABM$; tātad ir šo plakņu šķēluma līnija.

Trijstūra piramīdai ir $3$ pretēju šķautņu pāri. Katru no tām savieno nogrieznis, kas iet caur punktu $M$. Šie nogriežņi var būt prasīto četrstūru diagonāles. No tiem var izveidot $3$ dažādus prasītos četrstūrus.


# <lo-sample/> LV.VOL.1985.10.5

Funkcija $f(x)$ definēta veselām pozitīvām $x$ vērtībām, un tās vērtības arī ir veseli pozitīvi skaitļi. Zināms, ka vienlaikus ir spēkā šādas trīs īpašības:

$1)$ $f(1)<f(2)<f(3)<\cdots<f(n)<f(n+1)<\cdots$, t.i., funkcija $f(x)$ ir stingri augoša;

$2)$ $f(985)=1985$;

$3)$ ja veseliem pozitīviem skaitļiem $m$ un $k$ lielākais kopīgais dalītājs ir $1$, tad $f(m\cdot k)=f(m)\cdot f(k)$.

Aprēķināt

**(A)** $f(1000)$;

**(B)** $f(3599)$;

**(C)** $f(n)$ patvaļīgam pozitīvam $n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā $f(1)<f(2)<\cdots<f(1985)=1985$ un visas šajā virknē izrakstītās $f$ vērtības ir naturāli skaitļi, tad $f(1)=1$, $f(2)=2,\ldots$, $f(1985)=1985$. Tātad $f(1000)=1000$.

Pierādīsim, ka patvaļīgam naturālam $n$ pastāv vienādība $f(n)=n$.

Ar matemātisko indukciju pierādīsim šādu faktu:

ja $1\le x\le 2^n$, tad $f(x)=x$.

Bāze seko no iepriekš pierādītā.

Pieņemsim, ka apgalvojums pierādīts pie $n=k$.

Ievērosim, ka $f(3\cdot 2^n)=f(3)\cdot f(2^n)=3\cdot 2^n$. Tāpat kā sākotnējā spriedumā, no šejienes seko, ka $f(x)=x$ pie $x=1,2,3,\cdots,3\cdot 2^n$, tātad arī pie visiem $x$ no $1$ līdz $2^{n+1}$. Induktīvā pāreja pierādīta.

Tā kā katrs naturāls skaitlis nepārsniedz kādu divnieka pakāpi, tad apgalvojums pierādīts.

Tātad $f(1000)=1000$, $f(3599)=3599$ un vispār $f(n)=n$ patvaļīgam pozitīvam $n$.


# <lo-sample/> LV.VOL.1985.11.1

Pierādīt, ka $\log_{10}11$ ir iracionāls skaitlis.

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

Pieņemsim pretējo, ka $\log_{10}11=\frac{m}{n}$, kur $m$ un $n$ – naturāli skaitļi. Tad

$$
10^{\frac{m}{n}}=11 \quad \Leftrightarrow \quad 10^m=11^n.
$$

Pēdējā vienādība ir pretrunīga, jo vienādības kreisās puses pēdējais cipars ir $0$, bet labās puses pēdējais cipars ir $1$.


# <lo-sample/> LV.VOL.1985.11.2

**(A)** Pierādīt, ka taisnleņķa trijstūrī ar leņķiem $\alpha$, $\beta$ un $\gamma$, ievilktās riņķa līnijas rādiusu $r$ un apvilktās riņķa līnijas rādiusu $R$, pastāv sakarība

$$\cos\alpha+\cos\beta+\cos\gamma=1+\frac{r}{R}.$$

**(B)** Vai taisnība, ka šāda sakarība pastāv patvaļīgā trijstūrī?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Vienādība izpildās patvaļīgam trijstūrim.

**(B)** Jā; šāda sakarība pastāv patvaļīgā trijstūrī.


# <lo-sample/> LV.VOL.1985.11.3

**(A)** Atrast kaut vai vienu daudzskaldni $M$ ar šādu īpašību: lai kuru $M$ skaldni izvēlētos, visiem $M$ šķēlumiem ar plaknēm, kas paralēlas šai skaldnei, ir viens un tas pats perimetrs.

**(B)** Atrast divus šādus daudzskaldņus ar dažādu skaldņu skaitu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Šāda īpašība izpildās paralēlskaldnim.

**(B)** Šāda īpašība izpildās paralēlskaldnim un oktaedram.


# <lo-sample/> LV.VOL.1985.11.4

Doti $5$ dažādi reāli skaitļi. Pierādīt, ka no tiem var izvēlēties divus — $x$ un $y$ — tā, lai būtu spēkā nevienādība

$$0<\frac{x-y}{1+xy}<1.$$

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

Katru no $5$ skaitļiem izteiksim kā kāda leņķa tangensu, uzskatot, ka šie leņķi $\alpha$ atrodas intervālā $\left(-\frac{\pi}{2},\frac{\pi}{2}\right)$.

Ja $x=\operatorname{tg}\alpha$ un $y=\operatorname{tg}\beta$, tad $\frac{x-y}{1+xy}=\operatorname{tg}(\alpha-\beta)$.

Starp pieciem leņķiem, kas atbilst dotajiem skaitļiem, izvēlēsimies divus — $\alpha$ un $\beta$, kuru starpība ir lielāka par $0$ un mazāka par $\frac{\pi}{4}$. Tādi leņķi eksistē, jo starp pieciem leņķiem ir četras atstarpes, bet kopā tās veido mazāk nekā leņķi $\pi$.

Izvēloties skaitļus $x$ un $y$, kas atbilst leņķiem $\alpha$ un $\beta$, iegūstam

$$
\frac{x-y}{1+xy}=\operatorname{tg}(\alpha-\beta).
$$

Tā kā $0<\alpha-\beta<\frac{\pi}{4}$, tad $0<\frac{x-y}{1+xy}<1$.


# <lo-sample/> LV.VOL.1985.11.5

Dots, ka $A$, $B$ un $C$ ir naturāli skaitļi, kas nepārsniedz $100$. Pierādīt, ka var atrast tādus veselus skaitļus $a$, $b$ un $c$, kas visi reizē nav $0$, ka $a\cdot A+b\cdot B+c\cdot C=0$. Turklāt jābūt spēkā nevienādībām $|a|\le18$, $|b|\le18$, $|c|\le18$.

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

Aplūkosim visas summas $aA+bB+cC$, kurām $|a|\leq 9$, $|b|\leq 9$, $|c|\leq 9$. Šādu summu skaits ir $19^3=6859$.

Tā kā $|S|\leq 3\cdot 9\cdot 100=2700$, tad šīs summas var pieņemt $5401$ dažādas vērtības.

Tā kā $5401<6859$, tad vismaz divām summām $a_1A+b_1B+c_1C$ un $a_2A+b_2B+c_2C$ būs vienādas vērtības.

Izvēloties skaitļus $a=a_1-a_2$, $b=b_1-b_2$, $c=c_1-c_2$, uzdevuma nosacījumi izpildīsies.


# <lo-sample/> LV.TST.1985.8_9.1

Dots, ka $a$ un $b$ ir racionāli skaitļi, pie tam $a\ne0$. Pierādīt, ka var atrast tādus četrus racionālus skaitļus (starp tiem var būt arī vienādi), kuru summa ir $a$, bet reizinājums ir $b$.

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

Ja $b=0$, der skaitļi $x_1=a$, $x_2=x_3=x_4=0$.

Ja $b\ne0$ un $b\ne1$, der skaitļi $x$, $-bx$, $\frac{1}{x}$, $-\frac{1}{x}$, kur $x=\frac{a}{1-b}$.

Ja $b=1$, der skaitļi $-\frac{a}{3}$, $\frac{4a}{3}$, $\frac{3}{2a}$, $-\frac{3}{2a}$.


# <lo-sample/> LV.TST.1985.8_9.2

Cik kvadrātos var sagriezt kvadrātu?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kvadrātu var sagriezt četros, sešos, septiņos un astoņos kvadrātos. Gadījumi $n=6,7,8$ parādīti 35.6. zīmējumā.

![](LV.TST.1985.8_9.2A.png){ width=300px }

35.6. zīm.

Ja kvadrātu var sagriezt $k$ kvadrātos, tad to var sagriezt arī $k+3$ kvadrātos, vienu no $k$ kvadrātiem sagriežot četros. No tā seko, ka kvadrātu var sagriezt $n$ kvadrātos jebkuram naturālam $n\ge6$.

Atsevišķi jāpierāda, ka kvadrātu nevar sagriezt $2$, $3$ un $5$ kvadrātos.


# <lo-sample/> LV.TST.1985.8_9.3

Pierādīt, ka katru naturālu skaitli, kas lielāks par $17$, var izsacīt kā triju tādu naturālu skaitļu summu, no kuriem katriem diviem lielākais kopīgais dalītājs ir $1$.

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

Pāra skaitļus izsaka šādi:  
$6k=2+3+(6k-5)$,  
$6k+2=3+4+(6k-5)$,  
$6k+4=2+3+(6k-1)$.

Nepāra skaitļus izsaka šādi:  
$12k+1=(6k-7)+(6k-1)+9$,  
$12k+3=(6k-1)+(6k+1)+3$,  
$12k+5=(6k-5)+(6k+1)+9$,  
$12k+7=(6k+5)+(6k-1)+3$,  
$12k+9=(6k-1)+(6k+1)+9$,  
$12k+11=(6k+1)+(6k+7)+3$.

Viegli pārbaudīt, ka jebkuru divu skaitļu, kuri ierakstīti summās, lielākais kopīgais dalītājs ir $1$.


# <lo-sample/> LV.TST.1985.8_9.4

Izliektā piecstūrī $ABCDE$ apzīmējam ar $A_1$, $B_1$, $C_1$, $D_1$, $E_1$ attiecīgi diagonāļu $EB$, $AC$, $BD$, $CE$, $DA$ viduspunktus. Dots, ka taisnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ krustojas punktā $O$. Pierādīt, ka arī taisne $EE_1$ iet caur punktu $O$.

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

Vispirms jāpierāda lemma.

*Lemma.* Pieņemsim, ka $M$ ir trijstūra $ABC$ malas $BC$ viduspunkts, bet $O$ – patvaļīgs leņķa $BAC$ iekšējs punkts. Punkts $O$ atrodas uz stara $AM$ tad un tikai tad, kad

$$S_{ABO}=S_{ACO}.$$

Izmantojot lemmu, no dotā seko, ka

$$S_{OAE}=S_{OBA}=S_{OBC}=S_{ODC}=S_{ODE}.$$

No vienādības $S_{OAE}=S_{ODE}$ seko, ka $O$ pieder staram $EE_1$. Ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1985.8_9.5

Funkcijas $f(x)$ argumenta $x$ vērtības var būt naturāli skaitļi $1; 2; 3; \ldots$, bet $f(x)$ vērtības ir nenegatīvi veseli skaitļi. Dots, ka $f(2)=0$, $f(3)>0$, $f(9999)=3333$. Bez tam dots, ka katriem diviem naturāliem skaitļiem $m$ un $n$ (varbūt $m=n$) izteiksmes $f(m+n)-f(n)-f(m)$ vērtība ir $0$ vai $1$. Aprēķināt $f(1985)$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No dotā $f(2)-f(1)-f(1)\in\{0,1\}$. Tā kā $f(2)=0$ un $f(1)\ge 0$, tad $f(1)=0$. No īpašībām $f(3)-f(2)-f(1)\in\{0,1\}$ un $f(3)>0$ seko, ka $f(3)=1$.

No vienādības $f(n+1)-f(n)-f(1)\in\{0,1\}$ seko, ka $f(n)$ ir nedilstoša funkcija.

Tā kā $f(n+3)-f(n)-f(3)\in\{0,1\}$ un $f(3)=1$, tad $f(n+3)\ge f(n)+1$.

No šīs nevienādības seko, ka $f(3k)\ge k$, tātad arī $f(9999)\ge 3333$.

Vienādība $f(9999)=3333$ var izpildīties tikai, ja $f(3k)=k$ visiem $k\le 3333$.

Tāpēc $661\le f(661\cdot 3)\le f(1985)\le f(662\cdot 3)=662$.

Ja $f(1985)=662$, tad $f(1985\cdot 3)\ge f(1985\cdot 2)+f(1985)\ge 3\cdot f(1985)=1986$ — pretruna, jo $f(1985\cdot 3)=1986$.

Tātad $f(1985)=661$.


# <lo-sample/> LV.TST.1985.10.1

Regulārs trijstūris $S$ pilnīgi pārklāts ar pieciem mazākiem vienādiem regulāriem trijstūriem (mazie trijstūri varbūt pārsedz arī kādu plaknes daļu ārpus $S$). Pierādīt, ka $S$ var pārklāt ar četriem tāda paša izmēra regulāriem trijstūriem.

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

Aplūkosim regulāru trijstūri $ABC$ ar malas garumu $2a$. Aplūkosim $6$ punktus – trijstūra virsotnes un tā malu viduspunktus. No $5$ dotajiem trijstūriem vismaz vienam ir jāpārklāj divi no atzīmētajiem punktiem. Tā kā attālums starp atzīmētajiem punktiem ir ne mazāks par $a$, tad pārklājošo trijstūru malas garums ir ne mazāks par $a$. Novel­kot trijstūra $ABC$ viduslīnijas, tas sadalās $4$ regulāros trijstūros ar malas garumu $a$. Tātad trijstūri $ABC$ var pārklāt ar $4$ trijstūriem, kuru malas garums ir ne mazāks kā $a$.


# <lo-sample/> LV.TST.1985.10.2

Skaitļu virkni $(x_n)$ veido šādi:

**(A)** $x_1 = 1$;

**(B)** ja $k \ge 1$, tad $x_{k+1}$ ir skaitļa $1985 \cdot x_k$ ciparu summa.

Pierādīt, ka, sākot no kādas vietas, virkne $(x_n)$ kļūst periodiska.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka visi virknes locekļi ir mazāki par $100$. Tiešām, ja $x_n<100$, tad skaitlim $1985\cdot x_n$ ir ne vairāk par $6$ cipariem, un tā ciparu summa $x_{n+1}$ nepārsniedz $9\cdot 6<100$. Tātad no kādas vietas virkne kļūs periodiska.


# <lo-sample/> LV.TST.1985.10.3

Trīs vienādas riņķa līnijas krustojas viena punktā $O$. Trijstūra $ABC$ malas katra pieskaras divām riņķa līnijām (35.4. zīm.). Pierādīt, ka trijstūrī $ABC$ ievilktās riņķa līnijas centrs, trijstūrim $ABC$ apvilktās riņķa līnijas centrs un punkts $O$ atrodas uz vienas taisnes.

![](LV.TST.1985.10.3.png){ width=150px }

35.4. zīm.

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

Apzīmēsim ievilktās riņķa līnijas centru ar $I$, apvilktās riņķa līnijas centru ar $Q$, bet trīs doto riņķu centrus ar $O_1,O_2,O_3$ (skat. 35.7. zīm.). Tad $O_1O_2\parallel AB$, $O_1O_3\parallel AC$, $O_2O_3\parallel BC$.

Tātad trijstūri $ABC$ un $O_1O_2O_3$ ir homotētiski; homotētijas centrs ir $I$, jo caur $I$ iet trijstūra $ABC$ bisektrises $AO_1$, $BO_2$ un $CO_3$. Homotētijā trijstūra atbilstošie punkti attēlojas par atbilstošajiem. Tātad $O$ attēlojas par $Q$ (jo $O$ ir trijstūra $O_1O_2O_3$ apvilktās riņķa līnijas centrs). Tā kā homotētijā ar centru punktā $I$ punkts $O$ attēlojas par $Q$, tad punkti $I$, $O$, $Q$ atrodas uz vienas taisnes.

![](LV.TST.1985.10.3A.png){ width=150px }

35.7. zīm.


# <lo-sample/> LV.TST.1985.10.4

Trīs draugi nopirkuši torti. Katram no viņiem ir savs ieskats par dažādu tortes daļu vērtību; domas ir tik dažādas, ka izsacīt atsevišķu daļu vērtību ar vienotu kritēriju, piemēram, naudā, nav iespējams.  
Kā viņiem sadalīt torti, lai katrs uzskatītu, ka neviens cits nav saņēmis vērtīgāku daļu nekā viņš?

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

Vispirms parādīsim, kā $2$ draugi $A$ un $B$ var sadalīt torti divās daļās. $A$ sadala torti divās (pēc viņa uzskatiem) vienādās daļās; pēc tam $B$ izvēlas to daļu, kura pēc viņa uzskatiem ir vērtīgāka.

Tālāk gan $A$, gan $B$ sadala savu tortes daļu $3$ (pēc viņu uzskatiem) vienādās daļās un katrs atļauj $C$ izvēlēties vienu no tām. Tagad katrs no draugiem uzskatīs, ka saņēmis ne sliktāku daļu kā pārējie.


# <lo-sample/> LV.TST.1985.10.5

Dots, ka $p$, $q$ un $r$ ir pozitīvi skaitļi un $p + q + r = 1$. Pierādīt nevienādību $(1 - p^5)^5 + (1 - q^5)^5 + (1 - r^5)^5 > 2$.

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

Aplūkosim tabulu.

| $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|
| $5$ | $1$ | $2$ | $3$ | $4$ |
| $4$ | $5$ | $1$ | $2$ | $3$ |
| $3$ | $4$ | $5$ | $1$ | $2$ |
| $2$ | $3$ | $4$ | $5$ | $1$ |

Par tabulas diagonālēm sauksim rūtiņu kopas, kurās ierakstīts viens skaitlis.

Tabulas katru rūtiņu nokrāsosim vienā no trim krāsām: baltā – ar varbūtību $p$, melnā – ar varbūtību $q$, sarkanā – ar varbūtību $r$. Tad

$p^5$ ir varbūtība, ka viena fiksēta rindiņa ir pilnīgi balta;

$1-p^5$ ir varbūtība, ka viena fiksēta rindiņa nav pilnīgi balta;

**(A)** $\left(1-\left(1-p^5\right)^5\right)$ ir varbūtība, ka kāda no tabulas rindiņām ir pilnīgi balta;

**(B)** $\left(1-\left(1-q^5\right)^5\right)$ ir varbūtība, ka kāda no tabulas kolonām ir pilnīgi melna;

**(C)** $\left(1-\left(1-r^5\right)^5\right)$ ir varbūtība, ka kāda no tabulas diagonālēm ir pilnīgi sarkana.

Notikumi **(A)**, **(B)**, **(C)** ir nesavienojami, tāpēc to varbūtību summa ir mazāka par $1$ (jo var arī neiestāties neviens no tiem). Summējot iegūstam prasīto nevienādību.


# <lo-sample/> LV.TST.1985.11.1

Kā piešķirt skaitļiem $x_1; x_2; x_3; \ldots; x_{1985}$ vērtības $1; 2; 3; \ldots; 1985$ (katram skaitlim – citu vērtību) tā, lai izteiksmes $x_1 \cdot x_2 + x_2 \cdot x_3 + x_3 \cdot x_4 + \cdots + x_{1984} \cdot x_{1985} + x_{1985} \cdot x_1$ vērtība būtu lielākā iespējamā?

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

Skaitļi jāsakārto šādi: $1$, $2$, $4$, $6$, $\ldots$, $1984$, $1985$, $1983$, $\ldots$, $7$, $5$, $3$ (vai arī tos cikliski pārbīdot). To pierāda ar optimizācijas metodi, t.i., jebkuram citam skaitļu sakārtojumam norādām, kā, pārkārtojot skaitļus vietām, dotās summas vērtību palielināt.


# <lo-sample/> LV.TST.1985.11.2

Pierādīt, ka eksistē $1985$ pēc kārtas ņemti naturāli skaitļi, no kuriem neviens nav naturāla skaitļa pakāpe, augstāka par pirmo.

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

No ķīniešu teorēmas seko, ka eksistē tāds skaitlis $M$, kurš, dalot ar $p_i^2$, dod atlikumu $p_i-i$ ($p_i$ -- $i$-tais pirmskaitlis), $i=1,2,3,\ldots,1985$. Tad skaitlis $M+i$ dalās ar $p_i$, bet nedalās ar $p_i^2$, tātad nav naturāla skaitļa pakāpe ar kāpinātāju, kas lielāks par $1$. Tātad skaitļi $M+1,M+2,\ldots,M+1985$ apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.TST.1985.11.3

Ziedu pilsētā ir $25$ dārziņi; tie ir kvadrāti ar izmēriem $1 \cdot 1$ un kopā veido lielu kvadrātu ar izmēriem $5 \cdot 5$. Dārziņi jāpiešķir $25$ rūķīšiem. Katrs no viņiem sastrīdējušies ar ne vairāk kā trim. Pierādīt, ka dārziņus var piešķirt tā, lai nekādiem diviem rūķīšiem, kas sastrīdējušies, nebūtu piešķirti dārziņi ar kopēju malu.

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

Norunāsim celt starp diviem zemes gabaliem sētu, ja tie piešķirti rūķīšiem, kuri sastrīdējušies. Vispirms piešķirsim rūķīšiem zemes gabalus kā pagadās. Pierādīsim šādu apgalvojumu: ja ir uzcelta kāda sēta $\alpha$, kas atdala $A$ un $B$ zemes gabalus, tad $B$ var apmainīt savu zemes gabalu ar citu rūķīti tā, ka sētu $\alpha$ var nojaukt, bet jaunas nav jāceļ.

Lai to varētu izdarīt, pietiekams, lai izpildītos šādi četri nosacījumi: rūķītis, ar kuru mainās $B$,

**(A)** nav $A$,

**(B)** nav sastrīdējies ne ar vienu no tiem, kam pašreiz ir kopēja robeža ar $B$,

**(C)** pašreiz neaizņem zemes gabalu, kam ir kopēja robeža ar $A$,

**(D)** pašreiz neaizņem zemes gabalu, kam ir kopēja robeža ar citu no rūķīšiem, kas sastrīdējušies ar $B$.

Ievērosim, ka

**(A)** nosacījumu varētu neapmierināt $1$ rūķītis;

**(B)** nosacījumu varētu neapmierināt $12$ rūķīši;

**(C)** nosacījumu varētu neapmierināt $4$ rūķīši;

**(D)** nosacījumu varētu neapmierināt $4\cdot2$ rūķīši.

Pie tam **(B)** un **(C)** nosacījumus neapmierina pats $B$. Tātad kaut vienu nosacījumu neapmierina ne vairāk kā $1+12+4+8-1=24$ rūķīši. Tā kā pavisam ir $25$ rūķīši, tad eksistē tāds rūķītis, kurš var apmierināt visus nosacījumus. Ar to arī $B$ mainās. Pakāpeniski izdarot šādas maiņas, tiek nojauktas visas sētas.


# <lo-sample/> LV.TST.1985.11.4

Sfērā, kuras rādiuss ir $1$, ievilkta trijstūra piramīda; sfēras centrs atrodas piramīdas iekšpusē. Pierādīt, ka piramīdas šķautņu garumu summa ir lielāka par $6$.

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

Apzīmēsim ar $\vec{e}_1, \vec{e}_2, \vec{e}_3, \vec{e}_4$ vienības vektorus, kas savieno sfēras centru ar piramīdas virsotnēm. Izmantojot vektoru algebru, pierādām nevienādību $|\vec{e}_1+\vec{e}_2+\vec{e}_3+\vec{e}_4|<2$, no kuras viegli iegūt prasīto nevienādību.


# <lo-sample/> LV.TST.1985.11.5

Skaitļu virkni $\left(x_n\right)$ veido pēc likuma $x_1=1$; $x_{n+1}=x_n+\frac{1}{x_n}$. Pierādīt, ka

**(A)** šī virkne ir neierobežota;

**(B)** $x_{1000}>44$;

**(C)** $\lim_{n \to \infty}\frac{x_n}{\sqrt{n}}=\sqrt{2}$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Skaidrs, ka virkne ir augoša. Ja tā būtu ierobežota, tad pēc Veijerštrāsa teorēmas tai eksistētu robeža $c$. Pārejot dotajā vienādībā uz robežu, mēs iegūtu vienādību $c=c+\frac{1}{c}\Leftrightarrow \frac{1}{c}=0$, bet tas nav iespējams.

**(B)** Tā kā $x_{n+1}^2=x_n^2+2+\frac{1}{x_n^2}>x_n^2+2$, tad $x_2^2>3, x_3^2>5, x_4^2>7, \ldots, x_{1000}^2>1999$ un $x_{1000}>\sqrt{1999}>44$.

**(C)** <!-- TODO: atrisinājums nav atrasts -->
