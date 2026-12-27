# <lo-sample/> LV.VOL.1977.8.1

Sareizinot ģeometriskās progresijas $1$, $x$, $x^2$, $x^3$, ..., $x^{2n}$ locekļus, kuru kārtas numuri ir nepāra skaitļi, iegūst $64$, bet, sareizinot locekļus, kuru kārtas numuri ir pāra skaitļi, iegūst $32$. Aprēķināt $n$ un $x$.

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

No dotā $x^0 \cdot x^2 \cdot \ldots \cdot x^{2n} = x^{n(n+1)} = 64$ un $x^1 \cdot x^3 \cdot \ldots \cdot x^{2n-1} = x^{n^2} = 32$. Izdalot pirmo reizinājumu ar otro, iegūstam $x^n = 2$. No vienādības $\left(x^n\right)^{n+1} = 64$ seko, ka $n = 5$ un $x = \sqrt[5]{2}$.


# <lo-sample/> LV.VOL.1977.8.2

Starp šaura leņķa $\alpha$ malām dots punkts $P$, kura attālumi līdz šī leņķa malām ir $a$ un $b$. Aprēķināt punkta $P$ attālumu līdz leņķa virsotnei.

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

![](LV.VOL.1977.8.2A.png){ width=250px }

27.1.zīm.

Pagarinām $PB$ līdz punktam $M$. Tad $\angle APM = \angle AOB = \alpha$ (kā leņķi ar savstarpēji perpendikulārām malām). Tātad

$$
MP = \frac{a}{\cos\alpha}, \quad MB = b + \frac{a}{\cos\alpha}, \quad OB = MB \operatorname{ctg}\alpha = b \cdot \operatorname{ctg}\alpha + \frac{a}{\sin\alpha},
$$

$$
OP = \sqrt{OB^2 + PB^2} = \frac{\sqrt{a^2 + 2 \cdot a \cdot b \cdot \cos\alpha + b^2}}{\sin\alpha}.
$$


# <lo-sample/> LV.VOL.1977.8.3

No riņķa līnijas punkta $M$ novilktas trīs hordas. Pierādīt, ka šo hordu viduspunkti un punkts $M$ ir tāda četrstūra virsotnes, ap kuru var apvilkt riņķa līniju.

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

Izmantojot to, ka riņķa līnija (izņemot punktus $A$ un $B$) ir to punktu kopa, no kuriem diametru $AB$ redz taisnā leņķī, kā arī to, ka nogrieznis, kas savieno riņķa līnijas centru ar hordas viduspunktu, ir tai perpendikulārs; pierādām, ka visu apskatāmo hordu viduspunkti pieder riņķa līnijai ar diametru $OM$, kur $O$ ir dotās riņķa līnijas centrs.


# <lo-sample/> LV.VOL.1977.8.4

Divi tūristi dodas no punkta $A$ uz punktu $B$. Pirmais tūrists pirmajā pusē no visa ceļā pavadītā laika iet ar nemainīgu ātrumu $v_1$ km/h, bet otrajā pusē — ar nemainīgu ātrumu $v_2$ km/h. Otrais tūrists pirmo pusi ceļa veic ar ātrumu $v_2$ km/h, bet otro pusi — ar ātrumu $v_1$ km/h, $v_1 \ne v_2$. Kurš no tūristiem ceļu no $A$ uz $B$ veic īsākā laikā?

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

Ja $AB=s$ un tūristu ceļā pavadītie laiki $t_1$ un $t_2$, tad $\frac{t_1}{2}v_1+\frac{t_1}{2}v_2=s$ un $t_2=\frac{s}{2v_1}+\frac{s}{2v_2}$. Tāpēc

$$
t_1-t_2=\frac{2s}{v_1+v_2}-\frac{s(v_1+v_2)}{2v_1v_2}=\frac{4sv_1v_2-s(v_1+v_2)^2}{2(v_1+v_2)v_1v_2}=-\frac{s(v_1-v_2)^2}{2(v_1+v_2)v_1v_2}<0.
$$

Tātad pirmais tūrists ceļu no $A$ uz $B$ veic īsākā laikā.


# <lo-sample/> LV.VOL.1977.8.5

Izliekta $2k$-stūra iekšpusē ņemts punkts $P$. Caur katru virsotni un punktu $P$ vilkta taisne. Pierādīt, ka starp $2k$-stūra malām ir vismaz viena tāda, kuru neviena no novilktajām taisnēm nekrusto iekšējā punktā.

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

Novelkam taisni caur virsotni $A$ un $P$. Vienā tās pusē paliek nepāra skaits daudzstūra malu un virsotņu, otrā pusē — pāra skaits. Bet vienas puses malas var krustot tikai taisnes, kas iet caur otras puses virsotnēm.


# <lo-sample/> LV.VOL.1977.9.1

Dots izliekts četrstūris. Ārpus tā novilktas četras riņķa līnijas; katra no tām pieskaras vienai četrstūra malai un divu malu pagarinājumiem. Pierādīt, ka šo četru riņķa līniju centri atrodas uz vienas riņķa līnijas.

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

Ja šo riņķa līniju centrus savieno, tad savienojuma līnijas iet pa dotā četrstūra ārējo leņķu bisektrisēm un rodas jauns četrstūris, kura malas iet caur dotā četrstūra virsotnēm. Ja dotā četrstūra leņķi ir $\alpha$, $\beta$, $\gamma$ un $\delta$, tad jaunā četrstūra leņķi ir $180^{\circ}-\left(\frac{180^{\circ}-\alpha}{2}+\frac{180^{\circ}-\beta}{2}\right)=\frac{\alpha+\beta}{2}$, $\frac{\beta+\gamma}{2}$, $\frac{\gamma+\delta}{2}$, $\frac{\delta+\alpha}{2}$. Tātad pretējo leņķu lielumu summa ir $\frac{\alpha+\beta+\gamma+\delta}{2}=180^{\circ}$, un ap to var apvilkt riņķa līniju.


# <lo-sample/> LV.VOL.1977.9.2

Vai skaitļa $2^n+n^2$ ($n$ -- naturāls skaitlis) pēdējais cipars var būt

**(A)** $5$,

**(B)** $1$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaitļa $2^n$ pēdējais cipars periodiski atkārtojas ar periodu $(2,4,8,6)$, bet skaitļa $n^2$ pēdējais cipars -- ar periodu $(1,4,9,6,5,6,9,4,1,0)$. Mazākais kopīgais periods ir ar garumu $20$. Aplūkosim pēdējos ciparus šī perioda robežās: $(3,8,7,2,7,0,7,0,3,4,9,0,1,0,3,2,1,8,9,6)$.

**(A)** Tātad pēdējais cipars nevar būt $5$.

**(B)** Tātad pēdējais cipars var būt $1$.


# <lo-sample/> LV.VOL.1977.9.3

Divas skaitļu virknes $a_1,a_2,a_3,\ldots$ un $b_1,b_2,b_3,\ldots$ tiek veidotas šādi: $a_1>0$, $b_1>0$, un visiem $n=1,2,3,\ldots$

$$
a_{n+1}=a_n+\frac{1}{b_n},\qquad b_{n+1}=b_n+\frac{1}{a_n}.
$$

Pierādīt, ka $a_{50}+b_{50}>20$.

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

Sareizinot dotās vienādības, iegūstam

$$
a_{n+1}b_{n+1}=a_nb_n+2+\frac{1}{a_nb_n}>a_nb_n+2.
$$

Tātad

$$
a_{50}b_{50}>2\cdot49+a_1b_1+\frac{1}{a_1b_1}\ge 100.
$$

No šejienes iegūstam $a_{50}+b_{50}\ge 2\sqrt{a_{50}b_{50}}>20$.


# <lo-sample/> LV.VOL.1977.9.4

Dots vienādsānu trijstūris $A_1B_1C$ ($CA_1=CB_1$) ar leņķi pie pamata $\alpha$. Velkam leņķa $\angle CA_1B_1$ bisektrisi $A_1B_2$, leņķa $\angle CB_2A_1$ bisektrisi $B_2A_2$, leņķa $\angle CA_2B_2$ bisektrisi $A_2B_3$, utt. Iegūstam leņķu virkni $\angle CA_1B_1$, $\angle CA_2B_2$, $\angle CA_3B_3$, $\ldots$. Pierādīt, ka šo leņķu lielumu virkne konverģē, un atrast $\lim\limits_{n\to\infty}\angle CA_nB_n$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim $\angle CA_nB_n=\beta_n$. Tad

$$
\beta_1=\alpha,\ \beta_2=\alpha+\frac{\beta_1}{4},\ \beta_3=\alpha+\frac{\beta_2}{4},\ldots,\beta_n=\alpha+\frac{\beta_{n-1}}{4}.
$$

Reizinām otro vienādību ar $4^1$, trešo ar $4^2$, ... , pēdējo ar $4^{n-1}$ un visas saskaitām.

Iegūstam $4^{n-1}\beta_n=\alpha(1+4+\cdots+4^{n-1})$ un $\beta_n=\frac{(4^n-1)\alpha}{3\cdot4^{n-1}}$.

No šejienes atrodam prasīto robežu

$$
\lim_{n\to\infty}\beta_n=\lim_{n\to\infty}\frac{4^n-1}{3\cdot 4^{n-1}}\alpha=\frac{4}{3}\alpha.
$$


# <lo-sample/> LV.VOL.1977.9.5

Taisnstūra paralēlskaldni $ABCDA_1B_1C_1D_1$ šķautņu $AA_1$, $AB$ un $AD$ garumi ir attiecīgi $a$, $b$ un $d$. $O$ ir skaldnes $ABCD$ diagonāļu krustpunkts, $O_1$ -- skaldnes $A_1B_1C_1D_1$ diagonāļu krustpunkts. Punkts $E$ dala nogriezni $OO_1$ attiecībā $3:1$. Caur punktu $E$ novilkta plakne, kas šķeļ paralēlskaldni un ir paralēla nogriežņiem $AC_1$ un $BD$. Aprēķināt šķēluma laukumu.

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

Šķēlumā veidojas piecstūris ar laukumu $\frac{7}{16}\sqrt{4\cdot b^2\cdot d^2+a^2\cdot(b^2+d^2)}$.


# <lo-sample/> LV.VOL.1977.10.1

Dots izliekts četrstūris. Ārpus tā novilktas četras riņķa līnijas; katra no tām pieskaras vienai četrstūra malai un divu malu pagarinājumiem. Pierādīt, ka šo četru riņķa līniju centri atrodas uz vienas riņķa līnijas.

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

Ja šo riņķa līniju centrus savieno, tad savienojuma līnijas iet pa dotā četrstūra ārējo leņķu bisektrisēm un rodas jauns četrstūris, kura malas iet caur dotā četrstūra virsotnēm. Ja dotā četrstūra leņķi ir $\alpha$, $\beta$, $\gamma$ un $\delta$, tad jaunā četrstūra leņķi ir $180^{\circ}-\left(\frac{180^{\circ}-\alpha}{2}+\frac{180^{\circ}-\beta}{2}\right)=\frac{\alpha+\beta}{2}$, $\frac{\beta+\gamma}{2}$, $\frac{\gamma+\delta}{2}$, $\frac{\delta+\alpha}{2}$. Tātad pretējo leņķu lielumu summa ir $\frac{\alpha+\beta+\gamma+\delta}{2}=180^{\circ}$, un ap to var apvilkt riņķa līniju.


# <lo-sample/> LV.VOL.1977.10.2

Atrisināt nevienādību

$$
\log_{\frac{9}{2}}\left(4^{x^2+4x}+2^{x^2+4x-1}-\frac{1}{2}\right)<1.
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

Apzīmējot $2^{x^2+4x}=y$, iegūstam, ka $0<y^2+\frac{1}{2}y-\frac{1}{2}<\frac{9}{2}$. Tā kā $y>0$, tad jābūt, ka $\frac{1}{2}<y<2$ jeb $-1<x^2+4x<1$, no kurienes iegūstam atbildi.

Atbilde: $x\in(-2-\sqrt{5},-2-\sqrt{3})\cup(-2+\sqrt{3},-2+\sqrt{5})$.


# <lo-sample/> LV.VOL.1977.10.3

Vai skaitļa $2^n+n^2$ ($n$ -- naturāls skaitlis) pēdējais cipars var būt $5$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaitļa $2^n$ pēdējais cipars periodiski atkārtojas ar periodu $(2,\ 4,\ 8,\ 6)$, bet skaitļa $n^2$ pēdējais cipars -- ar periodu $(1,\ 4,\ 9,\ 6,\ 5,\ 6,\ 9,\ 4,\ 1,\ 0)$. Mazākais kopīgais periods ir ar garumu $20$. Aplūkosim pēdējos ciparus šī perioda robežās:

$(3,\ 8,\ 7,\ 2,\ 7,\ 0,\ 7,\ 0,\ 3,\ 4,\ 9,\ 0,\ 1,\ 0,\ 3,\ 2,\ 1,\ 8,\ 9,\ 6)$. Tātad pēdējais cipars nevar būt $5$.


# <lo-sample/> LV.VOL.1977.10.4

Simtciparu skaitlis vienāds ar savu ciparu summu plus visu iespējamo savu ciparu pāru reizinājumu summu plus visu iespējamo savu ciparu trijnieku reizinājumu summu plus ... plus visu savu ciparu reizinājumu. Atrast visus šādus skaitļus.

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

Apzīmējam meklējamo skaitli ar $\overline{a_1a_2\ldots a_{100}}$. Iegūstam vienādību

$$
\overline{a_1a_2\ldots a_{100}}=(a_1+\cdots+a_{100})+(a_1\cdot a_2+a_1\cdot a_3+\cdots+a_{99}\cdot a_{100})+\cdots+a_1\cdot a_2\cdots a_{100}
$$

jeb

$$
\overline{a_1a_2\ldots a_{100}}=(1+a_1)\cdot(1+a_2)\cdots(1+a_{100})-1.
$$

Ar indukciju pierādīsim, ka $\overline{a_1a_2\cdots a_n}\ge(1+a_1)\cdot(1+a_2)\cdots(1+a_n)-1$ un vienādība pastāv tad un tikai tad, ja $a_2=\cdots=a_n=9$.

Ja $n=1$, tad tas ir acīmredzams. Pieņemsim, ka tas pierādīts, ja $n=k$. Tad

$$
\overline{a_1a_2\cdots a_ka_{k+1}}=10\cdot\overline{a_1a_2\cdots a_k}+a_{k+1}\ge
$$

$$
(1+a_{k+1})\cdot\overline{a_1a_2\cdots a_k}+a_{k+1}\ge(1+a_{k+1})[(1+a_1)\cdots(1+a_k)-1]+a_{k+1}=
$$

$$
(1+a_1)(1+a_2)\cdots(1+a_{k+1})-1
$$

un vienādība pastāv tad un tikai tad, kad $a_2=\cdots=a_k=a_{k+1}=9$. Ar matemātisko indukciju apgalvojums pierādīts. Tātad mūsu meklējamie skaitļi ir šādi: $a99\ldots9$, kur $a$ ir jebkurš cipars, kas nav $0$.


# <lo-sample/> LV.VOL.1977.10.5

Taisnstūra paralēlskaldni $ABCDA_1B_1C_1D_1$ šķautņu $AA_1$, $AB$ un $AD$ garumi ir attiecīgi $a$, $b$ un $d$. $O$ ir skaldnes $ABCD$ diagonāļu krustpunkts, $O_1$ -- skaldnes $A_1B_1C_1D_1$ diagonāļu krustpunkts. Punkts $E$ dala nogriezni $OO_1$ attiecībā $3:1$. Caur punktu $E$ novilkta plakne, kas šķeļ paralēlskaldni un ir paralēla nogriežņiem $AC_1$ un $BD$. Aprēķināt šķēluma laukumu.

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

Šķēlumā veidojas piecstūris ar laukumu $\frac{7}{16}\sqrt{4\cdot b^2\cdot d^2+a^2\cdot(b^2+d^2)}$.


# <lo-sample/> LV.VOL.1977.11.1

Plaknē doti seši nogriežņi, kas vienādi ar piramīdas $ABCD$ šķautnēm (ir zināms, kurš nogrieznis ar kuru šķautni ir vienāds). Izmantojot cirkuli un lineālu, konstruēt plaknē nogriezni, kas vienāds ar piramīdas augstumu pret skaldni $ABC$.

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

No $3$ perpendikulu teorēmas izriet, ka piramīdas augstuma pamata projekcijas uz pamata malām ir sānu skaldņu augstumu pamati. Tāpēc, ja mēs konstruēsim piramīdas izklājumu un novilksim perpendikulus no $D_1$ un $D_2$ pret $AC$ un $BC$, tad to krustpunkts $O$ būs piramīdas augstuma pamats (skat. 27.2. zīm.).

![](LV.VOL.1977.11.1A.png){ width=300px }

27.2. zīm.

Tad $DO$ var konstruēt kā kateti taisnleņķa trijstūrim, kura hipotenūza ir $D_2F$, bet katete ir $OF$.


# <lo-sample/> LV.VOL.1977.11.2

Doti trigonometriskie vienādojumi

$$
\sin 3x+\cos 2x=1+2\sin x\cdot \cos x,
$$

$$
\sin 3x=a\sin x+(4-2|a|)\sin^2 x.
$$

**(A)** Atrisināt pirmo vienādojumu.

**(B)** Noteikt, kādām parametra $a$ vērtībām abu vienādojumu atrisinājumu kopas sakrīt.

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

**(A)** Izmantojot formulas, vienādojumu pārveidojam formā:

$$
3\sin x-4\sin^3 x+1-2\sin^2 x=1+2\sin x(1-2\sin^2 x).
$$

Atrisinot dabū, ka $\sin x\in\left\{0,\frac{1}{2}\right\}$; $x=\pi n\ (n\in \mathbb{Z})$, $x=(-1)^n\frac{\pi}{6}+\pi n\ (n\in \mathbb{Z})$.

**(B)** Apzīmējam $\sin x=y$ un iegūstam vienādojumu

$$
3y-4y^3=ay+(4-2|a|)y^2.
$$

Viens tā atrisinājums ir $y=0$; paliek kvadrātvienādojums $4y^2+(4-2|a|)y+a-3=0$. Ja abi vienādojumi ekvivalenti, tad viens tā atrisinājums ir $\frac{1}{2}$; ievietojot dabū $a=|a|$, $a\geq 0$. No Vjeta teorēmas seko, ka otra sakne ir $\frac{a-3}{4\cdot\frac{1}{2}}=\frac{a-3}{2}$. Vienādojumi būs ekvivalenti, ja tā būs $0$, $\frac{1}{2}$ vai arī pēc moduļa lielāka par $1$.

Atbilde: $a\in[0,1)\cup\{3\}\cup\{4\}\cup(5,\infty)$.


# <lo-sample/> LV.VOL.1977.11.3

$F_n=2^{2^n}+1$, kur $n=1,2,3,\ldots$. Pierādīt, ka katram naturālam $n$ skaitlis $2^{F_n}-2$ dalās ar $F_n$.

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

Tā kā $2^{F_n}-2=2^{2^{2^n}+1}-2=2\left(2^{2^{2^n}}-1\right)$ un $\left(2^{2^n}+1\right)\left(2^{2^n}-1\right)=2^{2^{n+1}}-1$, tad pietiek pierādīt, ka $2^{2^{2^n}}-1$ dalās ar $2^{2^{n+1}}-1$. Tā kā $a^{kb}-1$ dalās ar $a^b-1$, tad pietiek pierādīt, ka $2^{2^n}$ dalās ar $2^{n+1}$. Tas seko no nevienādības $2^n \ge n+1$, ko pierāda ar matemātisko indukciju.


# <lo-sample/> LV.VOL.1977.11.4

Jūsu rīcībā ir $n$ dažādi atsvari, to svars ir $1$ kg, $2$ kg, $3$ kg, ..., $n$ kg. Atsvari jāsakārto trijās pēc svara vienādās kaudzēs.

Vai to var izdarīt, ja **(A)** $n=1977$; **(B)** $n=1978$?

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

Atsvaru kopējais svars ir $\frac{n(n+1)}{2}$. Tātad vai nu $n$ vai $n+1$ jādalās ar $3$.

Ja $n=2$ vai $n=3$, prasība nav izpildāma.

Ja $n=5$ vai $n=6$, tad atsvarus var salikt šādi:  
$(1,4),(2,3),5$ vai $(1,6),(2,5),(3,4)$.

Ja $n$ atsvari jau salikti, tad arī $n+3$ atsvarus var salikt. Atsvaru $n+3$ kg novieto tajā kaudzē, kurā ir $1$ kg, atsvarus $1$ kg un $n+1$ kg novieto otrajā kaudzē, bet atsvaru $n+2$ kg -- trešajā kaudzē. Tātad $n$ atsvarus var salikt tad un tikai tad, ja $n\ge 5$ un vai nu $n$, vai nu $n+1$ dalās ar $3$.

**(A)** Tā kā $1977$ dalās ar $3$, atsvarus var sakārtot trijās pēc svara vienādās kaudzēs.

**(B)** Tā kā ne $1978$, ne $1979$ nedalās ar $3$, atsvarus nevar sakārtot trijās pēc svara vienādās kaudzēs.


# <lo-sample/> LV.VOL.1977.11.5

Riņķa līnija, kuras garums ir $1$, bez slīdēšanas ripo pa ārpusi riņķa līnijai, kuras garums ir $\sqrt{2}$. Kustības sākumā abu riņķa līniju saskarsmes punkts ir nokrāsots. Kustības laikā jau nokrāsotie punkti nokrāso tos tīros punktus, ar kuriem tie saskaras. Cik nekustīgās riņķa līnijas punkti būs nokrāsoti brīdī, kad kustīgā riņķa līnija būs $100$ reizes apriņķojusi ap nekustīgo?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms pierāda, ka no jauna iezīmētie kustīgās riņķa līnijas punkti paši jaunus punktus neiezīmē, bet vienmēr nonāk pretī tiem punktiem, kurus iezīmējis pirmais iezīmētais kustīgās riņķa līnijas punkts. Kad kustīgā riņķa līnija $100$ reizes apriņķojusi nekustīgo, tās noklātais ceļš uz nekustīgās riņķa līnijas ir $100\sqrt{2}=141,4\ldots$. Tātad no jauna šajā laikā iezīmēts $141$ nekustīgās riņķa līnijas punkts, bet kopā -- $142$.
