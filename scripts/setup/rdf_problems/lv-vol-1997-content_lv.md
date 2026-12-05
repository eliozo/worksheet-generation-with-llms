# <lo-sample/> LV.VOL.1997.9.1

Pierādīt, ka izteiksmes

$$\left(a^2+b^2\right)\left(x^2+y^2\right)-(ax+by)^2$$

vērtība nevar būt negatīva.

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

Izteiksmi var pārveidot formā $(ay-bx)^2$, tātad tās vērtība nevar būt negatīva.


# <lo-sample/> LV.VOL.1997.9.2

Ar kādiem pirmskaitļiem var dalīties sešciparu skaitlis $\overline{ababab}$, ja $a$ un $b$ – dažādi cipari ($a \ne 0$)?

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

Doto sešciparu skaitli var pārrakstīt sekojoši:

$$
\overline{ababab}=\overline{ab}\cdot 10101=\overline{ab}\cdot 3\cdot 7\cdot 13\cdot 37.
$$

No sadalījuma reizinātājos skaidri redzams, ka $\overline{ababab}$ nevar dalīties ar pirmskaitļiem, kam ir vairāk nekā divi cipari; tātad mums jāaplūko tikai pirmskaitļi, kuri mazāki par $100$.

Lai divciparu skaitlis dalītos ar $11$, tā abiem cipariem ir jābūt vienādiem. Pēc uzdevuma nosacījumiem $a$ un $b$ ir dažādi, tātad $\overline{ab}$ ar $11$ nedalās. Neviens cits no reizinātājiem arī ar $11$ nedalās; tātad $\overline{ababab}$ ar $11$ nedalās.

Atbilde: $\overline{ababab}$ var dalīties ar visiem pirmskaitļiem, kuri mazāki par $100$, izņemot $11$.


# <lo-sample/> LV.VOL.1997.9.3

Pierādiet, ka 47.1. zīm. redzamo figūru, kas sastāv no vienādām kvadrātiskām rūtiņām, var sadalīt $4$ vienādos daudzstūros tā, ka dalījuma līnijas iet pa rūtiņu malām.

![](LV.VOL.1997.9.3.png){ width=100px }

47.1. zīm.

Centieties atrast vismaz $7$ dažādus sadalījumus, kas viens no otra nav iegūstami ar pagriešanu.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atrisinājums parādīts 47.1. zīmējumā.

![](LV.VOL.1997.9.3A.png){ width=450px }

47.2. zīm.


# <lo-sample/> LV.VOL.1997.9.4

Vienādmalu trijstūra iekšpusē ņemts punkts un savienots ar visām virsotnēm. Bez tam no šī punkta novilkti perpendikuli pret visām trijstūra malām (skat. 47.2. zīm.).

![](LV.VOL.1997.9.4.png){ width=200px }

47.2. zīm.

Pierādīt, ka iesvītroto un neiesvītroto trijstūru laukumu summas ir vienādas.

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

Caur doto punktu (apzīmēsim to ar $O$) novelkam taisnes, kuras paralēlas trijstūra malām (sk. 47.3. zīm.). Rezultātā iegūstam, ka trijstūris sadalīts $12$ mazākos, kuru viena no virsotnēm ir $O$.

![](LV.VOL.1997.9.4A.png){ width=250px }

47.3. zīm.

Pierāda, ka ar vienādiem cipariem apzīmētie trijstūri ir vienādi; no šejienes seko prasītais.


# <lo-sample/> LV.VOL.1997.9.5

Dotas $7$ pēc ārējā izskata vienādas monētas. Sešām no tām ir vienādas masas; septītās monētas masa atšķiras. Mūsu rīcībā ir ierīce, ar kuras palīdzību var vienlaikus pārbaudīt jebkuras $3$ monētas un uzzināt, vai starp tām ir atšķirīgā monēta. Ar kādu mazāko pārbaužu skaitu var garantēti atrast atšķirīgo monētu?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms apskatīsim, vai nepietiek ar divām pārbaudēm.

Pieņemsim, ka divos mēģinājumos kopā pārbaudītas mazāk par $6$ monētas. Gadījumā, ja neviena no pārbaudēm neuzrāda atšķirīgās monētas klātbūtni, tad palikušas vismaz divas nepārbaudītas monētas, starp kurām noteikti ir arī atšķirīgā, bet nav zināms, kura tieši.

Tagad pieņemsim, ka divi mēģinājumi kopā aptvēruši maksimālo skaitu – sešas monētas (katrā reizē – trīs citas monētas). Bet tad, gadījumā, ja vienā no pārbaudēm uzrādīta atšķirīgās monētas eksistence, nav skaidrs, kura no trijām “aizdomīgajām” tā ir. Tātad ar divām pārbaudēm nepietiek.

Pierādīsim, ka ar trim pārbaudēm pietiek. Parādīsim, kā šīs pārbaudes jāveic.

Apzīmēsim $7$ monētas ar $A$, $B$, $C$, $D$, $E$, $F$ un $G$.

Vispirms pārbaudām monētas $A$, $B$ un $C$.

**(A)** Ja starp tām ir atšķirīgā, tad pārbaudām trijniekus $(A, E, F)$ un $(B, E, F)$; ja kādā no tiem ir atšķirīgā monēta, tad tā ir $A$ – pirmajā gadījumā vai $B$ – otrajā gadījumā; ja šajos trijniekos nav atšķirīgās monētas, tad atšķirīgā ir $C$.

**(B)** Ja starp tām nav atšķirīgās, tad pārbaudām trijnieku $(A, E, F)$, tādējādi noskaidrojot, vai atšķirīgā monēta ir starp monētām $E$, $F$, vai starp atlikušajām $D$, $G$. Pēdējā pārbaudē, ņemot divas īstas un vienu aizdomīgu monētu, noskaidrojam, kura no divām aizdomīgajām monētām ir atšķirīga.


# <lo-sample/> LV.VOL.1997.10.1

Pierādiet: lai kāds arī būtu skaitlis $a$, vienādojumiem
$$x^2+ax+(3a-1)=0 \text{ un } x^2+(a-1)x+(2a+1)=0$$
sakņu kvadrātu summas atšķiras viena no otras.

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

No Vjeta teorēmas seko, ka vienādojumam $x^2+px+q=0$ sakņu kvadrātu summa ir izsakāma šādi:

$$x_1^2+x_2^2=(x_1+x_2)^2-2x_1x_2=p^2-2q.$$

Izmantojot iegūto vienādību, izsacīsim sakņu kvadrātu summu uzdevumā minētajiem vienādojumiem.

Pirmajam vienādojumam tā ir
$$x_1^2+x_2^2=a^2-2\cdot(3a-1)=a^2-6a+2,$$
bet otrajam vienādojumam tā ir
$$a^2-6a-1.$$

Viegli ievērot, ka neatkarīgi no $a$ vērtības sakņu kvadrātu summas minētajiem vienādojumiem atšķiras par $3$, kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1997.10.2

Vai skaitli $1$ var izteikt kā

**(A)** divu dažādu naturālu skaitļu apgriezto lielumu summu?

**(B)** triju dažādu naturālu skaitļu apgriezto lielumu summu?

**(C)** $1997$ dažādu naturālu skaitļu apgriezto lielumu summu?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja viens no diviem dažādajiem naturālajiem skaitļiem, piemēram, $x=1$, tad skaidrs, ka
$$\frac{1}{x}+\frac{1}{y}=\frac{1}{1}+\frac{1}{y}=1+\frac{1}{y}>1.$$
Tādējādi jāaplūko tikai gadījums, kad $x>1$ un $y>1$. Bet tādā gadījumā
$$\frac{1}{x}+\frac{1}{y}<\frac{1}{2}+\frac{1}{3}<1.$$
Tātad kā divu dažādu naturālu skaitļu apgriezto lielumu summu skaitli $1$ izteikt nevar.

**(B)** Savukārt kā trīs dažādu naturālu skaitļu apgriezto lielumu summu skaitli $1$ izteikt var:
$$\frac{1}{2}+\frac{1}{3}+\frac{1}{6}=1.$$

**(C)** Ar matemātisko indukciju pierādīsim, ka to var izdarīt jebkuram $n\geq 3$.

Bāze: $n=3$.

Induktīvā pāreja: ja
$$1=\frac{1}{x_1}+\frac{1}{x_2}+\cdots+\frac{1}{x_n}\ \text{ un }\ x_1<x_2<\cdots<x_n,$$
tad, izmantojot vienādību
$$\frac{1}{a}=\frac{1}{a+1}+\frac{1}{a(a+1)},$$
iegūstam prasīto vienādību $n+1$ skaitļiem:
$$1=\frac{1}{x_1}+\frac{1}{x_2}+\cdots+\frac{1}{x_n+1}+\frac{1}{x_n(x_n+1)}.$$

Tātad skaitli $1$ var izteikt arī kā $1997$ dažādu naturālu skaitļu apgriezto lielumu summu.


# <lo-sample/> LV.VOL.1997.10.3

Ārpus trijstūra $ABC$ atrodas punkts $M$. No tā novilkti perpendikuli $MC_1$ pret taisni $AB$, $MA_1$ pret taisni $BC$, $MB_1$ pret taisni $AC$. Punkts $C_1$ atrodas uz malas $AB$ pagarinājuma; $A_1$ un $B_1$ ir attiecīgi malu $BC$ un $AC$ iekšējie punkti. Dots, ka $A_1$, $B_1$ un $C_1$ atrodas uz vienas taisnes. Pierādīt, ka $M$ pieder riņķa līnijai, kas apvilkta ap trijstūri $ABC$.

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

Aplūkosim 47.4. zīmējumu.

![](LV.VOL.1997.10.3A.png){ width=300px }

47.4. zīm.

Ap četrstūri $A_1BC_1M$ var apvilkt riņķa līniju, jo $\angle C_1+\angle A_1=180^{\circ}$; tātad varam apzīmēt
$$\angle C_1MB=\angle C_1A_1B=\alpha,$$
jo abi tie ir vienā riņķa līnijā ievilkti leņķi, kas balstās uz vienu loku $BC_1$.

Var apvilkt riņķa līniju arī ap četrstūri $MA_1B_1C$; tāpēc
$$\angle B_1MC=\angle B_1A_1C=\alpha.$$
No šejienes
$$\angle BMC=\angle C_1MB_1=180^{\circ}-\alpha,$$
un prasītais pierādīts.


# <lo-sample/> LV.VOL.1997.10.4

Ar $[a]$ apzīmē lielāko veselo skaitli, kas nepārsniedz $a$.

**(A)** atrast divus vienādojuma
$$[x]\cdot[y]=x+y$$
atrisinājumus pozitīvos skaitļos;

**(B)** atrisināt šo vienādojumu pozitīvos skaitļos.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Divi atrisinājumi ir šādi:
$$x=2,\quad y=2,$$
un
$$x=2{,}5,\quad y=3{,}5.$$

**(B)** Apzīmējam
$$[x]=a,\quad x=a+\alpha,\quad 0\le \alpha<1,$$
$$[y]=b,\quad y=b+\beta,\quad 0\le \beta<1.$$

Pārrakstīsim doto, izmantojot ieviestos apzīmējumus:
$$ab=a+b+(\alpha+\beta).$$

Tā kā $a$ un $b$ ir veseli skaitļi, tad arī $\alpha+\beta$ jābūt veselam skaitlim.

Tā kā $0\le \alpha<1$ un $0\le \beta<1$, tad
$$\alpha+\beta=0 \quad \text{vai} \quad \alpha+\beta=1.$$

Ja $\alpha+\beta=0$, tad $\alpha=\beta=0$ un iegūstam
$$b=1+\frac{1}{a-1};$$
no šejienes $x=y=2$.

Ja $\alpha+\beta=1$, tad
$$ab=a+b+1,$$
no kurienes
$$b=1+\frac{2}{a-1}.$$
Tāpēc $[x]=a=2$ un $[y]=b=3$, vai $[x]=a=3$ un $[y]=b=2$.

Varam pārbaudīt, ka visi šādi atrisinājumu pāri der.


# <lo-sample/> LV.VOL.1997.10.5

Pieņemsim, ka $n$ ir kaut kāds naturāls skaitlis. Doti patvaļīgi $3n+1$ naturāli skaitļi, no kuriem neviens nepārsniedz $4n$. Pierādīt: no šiem skaitļiem var izvēlēties $3$ dažādus skaitļus un apzīmēt tos ar $a$, $b$ un $c$ tā, ka $a$ dalās ar $b$, bet $b$ dalās ar $c$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Visus apskatāmos $3n+1$ skaitļus pierakstām formā $2^k m$, kur $m$ ir nepāra skaitlis. Ja atradīsies trīs skaitļi, kuriem $m$ ir vienāds, tie derēs par meklējamiem.

Katrs nepāra skaitlis, kas lielāks par $2n$, var būt tikai vienu reizi sastopams starp skaitļiem $m$; tādu skaitļu pavisam ir $n$. Tātad vismaz $2n+1$ no apskatāmajiem skaitļiem satur kā reizinātāju $m$ kādu no skaitļiem
$$1,3,5,\ldots,2n-1.$$
Izmantojot Dirihlē principu, no šejienes seko prasītais.


# <lo-sample/> LV.VOL.1997.11.1

**(A)** Pierādīt, ka naturāls divciparu skaitlis ir lielāks par savu ciparu reizinājumu.

**(B)** Pierādīt, ka naturāls $n$-ciparu skaitlis ir lielāks par savu ciparu reizinājumu, ja $n \ge 2$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Patvaļīgu divciparu skaitli pierakstīsim kā $\overline{ab}=10a+b$; no šejienes $\overline{ab}=10a+b\ge 10a>b\cdot a$.

**(B)** Prasītais seko no nevienādībām
$$
\overline{a_0a_1\ldots a_{n-1}}\ge \overline{a_000\ldots 0}=a_0\cdot 10^{n-1}>a_0\cdot a_1\cdots a_{n-1}.
$$


# <lo-sample/> LV.VOL.1997.11.2

Dots, ka $a$, $b$, $c$, $d$ – veseli skaitļi. Pierādīt, ka $|a-b|+|b-c|+|c-d|+|d-a|$ ir pāra skaitlis.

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

Ievērosim, ka $|x-y|\equiv x+y\pmod{2}$. No šejienes iegūstam
$$
|a-b|+|b-c|+|c-d|+|d-a|\equiv (a+b)+(b+c)+(c+d)+(d+a)=2(a+b+c+d)\equiv 0\pmod{2}.
$$


# <lo-sample/> LV.VOL.1997.11.3

Divas riņķa līnijas iekšēji pieskaras punktā $M$. Lielākās riņķa līnijas horda $AB$ pieskaras mazākajai riņķa līnijai punktā $K$. Pierādīt, ka $MK$ ir leņķa $\angle AMB$ bisektrise.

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

Vispirms novelk riņķa līniju kopējo pieskari punktā $M$, uz tās atliek punktu $R$ (skat. 47.5. zīm.).

![](LV.VOL.1997.11.3A.png){ width=250px }

47.5. zīm.

No hordas-pieskares leņķu īpašībām iegūstam
$$
\angle AMK=\angle RMK-\angle RMA=\angle AKM-\angle ABM=\angle KMB,
$$
kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1997.11.4

Dots, ka $0 \le x \le 1$ un $0 \le y \le 1$. Atrast izteiksmes $x^2y-y^2x$ lielāko iespējamo vērtību.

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

Ja $x=0$, tad izteiksmes $x^2y-y^2x$ vērtība ir $0$. Ja $x\ne 0$, tad doto izteiksmi pārveidojam sekojoši:
$$
x^2y-y^2x=x^3\left(\frac{y}{x}-\left(\frac{y}{x}\right)^2\right)=x^3\left[\frac{1}{4}-\left(\frac{1}{2}-\frac{y}{x}\right)^2\right]\le 1\cdot\frac{1}{4}=\frac{1}{4}.
$$
Vērtība $\frac{1}{4}$ tiek sasniegta, ja $x=1$ un $y=\frac{1}{2}$.


# <lo-sample/> LV.VOL.1997.11.5

Uz riņķa līnijas sākotnēji atzīmēti $n$ sarkani punkti, $n \ge 3$. Sienāzis, kas sākumā atrodas vienā no šiem punktiem, lec pa riņķa līniju pulksteņa rādītāja kustības virzienā, ar katru lēcienu pārlecot pāri diviem jau atzīmētiem sarkaniem punktiem un piezemējoties pirms nākošā sarkanā punkta. Katrā sienāža piezemēšanās vietā tiek atzīmēts jauns sarkans punkts. Šis process turpinās neierobežoti ilgi. Vai var gadīties, ka sienāzis nekad nenonāk kādā riņķa līnijas lokā, kura galapunkti ir divi sākotnēji blakus atzīmēti sarkanie punkti?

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

Nē, tā gadīties nevar. Pieņemsim, ka lokā starp sākotnējiem punktiem $A$ un $B$ sienāzis nekad nenonāk. Tad brīdi pa brīdim notiek sienāža lēcieni pāri sarkano punktu pārim $(A,B)$. Pieņemsim, ka sarkano punktu daudzums pirms viena šāda lēciena ir $x$; tieši pirms nākošā lēciena pār $(A,B)$ sarkano punktu daudzums ir $\frac{3}{2}\cdot x$, tieši pirms nākošā lēciena pār $(A,B)$ sarkano punktu daudzums ir $\left(\frac{3}{2}\right)^2 x$, utt. Bet visi skaitļi $\left(\frac{3}{2}\right)^k x$ nevar būt veseli.


# <lo-sample/> LV.VOL.1997.12.1

Pierādīt, ka visiem $x$ pastāv nevienādība

$$0<\sin^2 x+\cos^4 x \le 1$$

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

Tā kā $\sin x$ un $\cos x$ vienlaicīgi nav nulles, tad

$$\sin^2 x+\cos^4 x>0.$$

Tā kā $|\cos x|\le 1$, tad $\cos^4 x\le \cos^2 x$. No šejienes seko, ka

$$\sin^2 x+\cos^4 x\le \sin^2 x+\cos^2 x=1.$$


# <lo-sample/> LV.VOL.1997.12.2

**(A)** atrodiet trīs mazākos naturālos $n$, kuriem $2^n+1$ dalās ar $5$,

**(B)** kādiem naturāliem $n$ skaitlis $2^n+1$ dalās ar $5$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzrakstīsim skaitļu virkni $2^n+1$ pēc moduļa $5$:

$$3,0,4,2,3,0,4,2,\ldots\ .$$

Tā ir periodiska ar perioda garumu $4$. Redzam, ka skaitlis $2^n+1$ dalās ar $5$ tad un tikai tad, ja $n=4k+2$.

Tātad trīs mazākās naturālās $n$ vērtības ir $2$, $6$, $10$.


# <lo-sample/> LV.VOL.1997.12.3

Trapeces diagonāles ir savstarpēji perpendikulāras.

**(A)** Pierādiet, ka sānu malu garumu kvadrātu summa vienāda ar pamatu garumu kvadrātu summu.

**(B)** pierādiet, ka sānu malu garumu reizinājums lielāks par pamatu garumu reizinājumu.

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

Nogriežņu garumus apzīmēsim kā parādīts 47.6. zīmējumā.

![](LV.VOL.1997.12.3A.png){ width=250px }

47.6 zīm.

**(A)** No Pitagora teorēmas iegūstam:

$$x^2+y^2=(m^2+l^2)+(n^2+k^2)=(m^2+n^2)+(l^2+k^2)=a^2+b^2.$$

**(B)** Izpildot identiskus pārveidojumus, iegūstam:

$$
\begin{aligned}
x^2y^2-a^2b^2&=(m^2+l^2)(n^2+k^2)-(m^2+n^2)(l^2+k^2)=\\
&=m^2n^2+m^2k^2+l^2n^2+l^2k^2-m^2l^2-m^2k^2-l^2n^2-n^2k^2=\\
&=m^2n^2+l^2k^2-m^2l^2-n^2k^2=\\
&=(m^2-k^2)\cdot(n^2-l^2).
\end{aligned}
$$

Trijstūri pie trapeces paralēlajām malām ir līdzīgi, tāpēc vai nu $m>k$ un $n>l$, vai arī $m<k$ un $n<l$. Abos gadījumos $\left(m^2-k^2\right)\cdot\left(n^2-l^2\right)>0$. Tātad $x^2y^2>a^2b^2$, un $xy>ab$.


# <lo-sample/> LV.VOL.1997.12.4

Divām četrstūra piramīdām $MABCD$ un $KABCD$ pamati $ABCD$ sakrīt, bet virsotnes $M$ un $K$ nesakrīt. Augstumi, kas $MABCD$ sānu skaldnēs novilkti no virsotnes $M$, un augstumi, kas $KABCD$ sānu skaldnēs novilkti no virsotnes $K$, visi astoņi ir vienāda garuma.

Vai taisne $MK$ noteikti perpendikulāra plaknei $ABCD$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, taisne $MK$ var nebūt perpendikulāra pamata plaknei. Aplūkosim pamata plakni (skat. 47.7 zīm.).

![](LV.VOL.1997.12.4A.png){ width=350px }

47.7. zīm.

Ja $M$ projekcijas punktā $O_1$, bet $K$ projekcijas punktā $O_2$, tad katrā piramīdā atsevišķi minētie sānu skaldņu augstumi ir vienādi savā starpā. Variējot $M$ un $K$ attālumus no plaknes $ABCD$, viegli panākt visu astoņu augstumu vienādību.


# <lo-sample/> LV.VOL.1997.12.5

Ap apaļu galdu sēž un spēlējas $10$ rūķīši. Spēles sākumā vienam no tiem ir $10$ zelta gabali. Ik pēc minūtes rūķīši noskaidro, vai kādam no viņiem ir vairāk nekā viens zelta gabals. Ja tādi rūķīši ir, tad tieši viens no viņiem iedod pa vienam zelta gabalam abiem saviem kaimiņiem. Spēle beidzas, ja nevienam rūķītim nav vairāk par vienu zelta gabalu.

Pierādīt, ka spēle nekad nebeigsies, lai kā arī rūķīši censtos to pabeigt.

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

Piešķirsim rūķīšiem numurus no $1$ līdz $10$ pēc kārtas; numuru $1$ piešķirsim rūķītim, kam sākumā ir visi $10$ zelta gabali. Aplūkosim sekojošu summu:

$$
S=1\cdot n_1+2\cdot n_2+\cdots+10\cdot n_{10},
$$

kur $n_i$ ir zelta gabalu skaits, kas kādā momentā ir $i$-tajam rūķītim.

Sākumā $S=10$; lai spēle beigtos, jābūt $S=1+2+\cdots+10=55$. Katrā gājienā summa pēc moduļa $10$ nemainās. Tātad no sākotnējās situācijas nav iespējams iegūt beigu situāciju.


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
