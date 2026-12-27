# <lo-sample/> LV.VOL.1989.8.1

No naturālu skaitļu virknes izsvītrots vieninieks, kā arī visi pāra skaitļi un visi skaitļi, kas dalās ar $3$. Atlikušie skaitļi veido augošu virkni $a_1, a_2, \ldots, a_n, \ldots$. Pierādīt, ka katram $n$ pastāv nevienādība $a_n > 3n$.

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

Apgalvojums seko no tā, ka no pirmā skaitļu trijnieka tiek izsvītroti $3$ skaitļi, bet no katra nākošā trijnieka pa $2$ skaitļiem.


# <lo-sample/> LV.VOL.1989.8.2

Kvadrātvienādojumiem $x^2 + ax + b = 0$ un $x^2 + px + q = 0$ ir kopīga sakne. Zināms, ka visi šo vienādojumu koeficienti ir veseli skaitļi un ka $(a-p)^2 + (b-q)^2 > 0$. Pierādīt, ka

**(A)** šo vienādojumu otrās saknes ir dažādas;

**(B)** tās ir veseli skaitļi.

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

**(A)** Pieņemsim, ka sakrīt arī abu vienādojumu otrās saknes. Apzīmēsim vienādojumu saknes ar $x_1$ un $x_2$. Tad pēc Vjeta teorēmas

$a=-x_1-x_2=p$ un $b=x_1x_2=q$; tātad $(a-p)^2+(b-q)^2=0$.

Iegūta pretruna.

**(B)** Apzīmēsim vienādojumu kopīgo sakni ar $x_1$. Tad

$x_1^2+ax_1+b=0$ un $x_1^2+px_1+q=0$.

Atņemot no pirmās vienādības otro, iegūstam $(a-p)x_1=q-b$. Ja $a-p=0$, tad arī $q-b=0$, bet tā ir pretruna ar doto. Tātad $x_1=\frac{m}{n}$ -- racionāls skaitlis. Pieņemsim pretējo, ka tas nav vesels skaitlis, t.i., $n>1$. Tad iegūstam

$\left(\frac{m}{n}\right)^2+a\frac{m}{n}+b=0 \quad \Leftrightarrow \quad m^2+amn+bn^2=0 \quad \Leftrightarrow \quad m^2=-n(am+bn)$.

Pēdējās vienādības labā puse dalās ar $n$, bet kreisā nedalās. Tātad $x_1$ ir vesels skaitlis.

No Vjeta teorēmas seko, ka arī pārējās saknes ir veseli skaitļi.


# <lo-sample/> LV.VOL.1989.8.3

Izliekta četrstūra $ABCD$ diagonāles ir savstarpēji perpendikulāras. Caur malu $AB$ un $AD$ viduspunktiem novilktas taisnes, kas perpendikulāras pretējām malām. Pierādīt, ka šīs taisnes krustojas uz taisnes $AC$.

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

Apzīmēsim ar $M$, $N$ un $K$ attiecīgi nogriežņu $AB$, $AC$ un $AD$ viduspunktus. Tā kā trijstūra viduslīnija paralēla tā pamatam, tad abas novilktās taisnes un taisne $AC$ ir taisnes, uz kurām atrodas trijstūra $MNK$ augstumi. Tāpēc tās krustojas vienā punktā (skat. 39.3. zīm.).

![](LV.VOL.1989.8.3A.png){ width=250px }

39.3. zīm.


# <lo-sample/> LV.VOL.1989.8.4

Izliektā $100$-stūrī nekādas $3$ diagonāles nekrustojas vienā punktā. Pierādīt, ka šajā $100$-stūrī var novilkt $50$ diagonāles tā, lai tas tiktu sadalīts tieši $1200$ daļās.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādījums izmanto apgalvojumu, ka, novelkot diagonāli, kas krusto $k$ jau iepriekš novilktās diagonāles, sadala divās daļās $k+1$ apgabalus un tātad palielina apgabalu skaitu par $k+1$.


# <lo-sample/> LV.VOL.1989.8.5

Klasē mācās $n$ skolēnu. Katram no tiem šajā klasē ir tieši $3$ draugi.

**(A)** Pierādīt, ka $n$ ir pāra skaitlis.

**(B)** Vai skolēnus noteikti var sasēdināt solos pa pāriem tā, lai katrā solā sēdētu draugi?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Attēlosim skolēnus ar punktiem. Ja divi skolēni draudzējas, atbilstošos punktus savienosim ar līniju. Katrā punktā sanāk kopā $3$ līniju gali. Tātad pavisam ir $3n$ gali. Tā kā katrai līnijai ir $2$ gali, tad $3n$ ir pāra skaitlis. Tāpēc $n$ ir pāra skaitlis.

**(B)** Var gadīties, ka skolēnus neizdosies nosēdināt solos tā, lai katrā solā sēdētu draugi. Apskatīsim situāciju, kas parādīta 39.4. zīmējumā.

![](LV.VOL.1989.8.5A.png){ width=150px }

39.4.zīm.

Pieņemsim, ka $O$ sēž vienā solā ar $A$ (citi gadījumi ir analoģiski). Tad $5$ skolēni $B$, $D$, $E$, $F$, $G$ var sēdēt kopā tikai ar saviem biedriem no šīs grupas. Bet $5$ skolēnus nevar sasēdināt solos pa $2$.


# <lo-sample/> LV.VOL.1989.9.1

Kubā $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir savstarpēji paralēlas, bet $ABCD$ ir kuba skaldne. Konstruēt zīmējumā kuba šķēlumu ar plakni, kas iet caur $AA_1$ un $B_1C_1$ viduspunktiem un skaldnes $ABCD$ centru. Konstrukcijas pareizību pamatot.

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

Apzīmējam $AA_1$ un $B_1C_1$ viduspunktus attiecīgi ar $M$ un $N$. Atrodam $ABCD$ centru $O$ kā $AC$ un $BD$ krustpunktu. Ar $K$ apzīmējam $N$ projekciju uz $BC$ – $BC$ viduspunktu. Tad $S=MN\cap AK$ pieder gan šķēluma plaknei $\alpha$, gan $ABCD$ plaknei. $SO$ ir $\alpha$ un $ABCD$ šķēluma taisne. Atrodam $R=SO\cap AD$ un $T=SO\cap BC$. Atrodam uz $A_1B_1$ tādu punktu $V$, ka $NV\parallel RT$. Meklējamais šķēlums ir $NVMRT$.


# <lo-sample/> LV.VOL.1989.9.2

Dots, ka $a$ un $b$ – naturāli skaitļi. To lielākais kopīgais dalītājs ir $1$, bet $a+b$ ir pāra skaitlis. Pierādīt, ka $ab(a+b)(a-b)$ dalās ar $24$.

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

Ja kāds no skaitļiem $a$ un $b$ dalās ar $3$, tad dotais reizinājums dalās ar $3$. Ja tie abi dod vienādus atlikumus, dalot ar $3$, tad to starpība dalās ar $3$. Atliek gadījums, kad viens no skaitļiem dod atlikumu $1$, dalot ar $3$, otrs – $2$. Tādā gadījumā $a+b$ dalās ar $3$. Visos gadījumos reizinājums dalās ar $3$.

Tā kā $a+b$ ir pāra skaitlis un $(a,b)=1$, tad abi skaitļi $a$ un $b$ ir nepāra skaitļi.

**(A)** ja $a\equiv b\equiv 1\;(\mathrm{mod}\,4)$, tad $a+b$ dalās ar $2$, bet $a-b$ dalās ar $4$,

**(B)** ja $a\equiv b\equiv -1\;(\mathrm{mod}\,4)$, tad $a+b$ dalās ar $2$, bet $a-b$ dalās ar $4$,

**(C)** ja $a\equiv 1\;(\mathrm{mod}\,4)$ un $b\equiv -1\;(\mathrm{mod}\,4)$, tad $a+b$ dalās ar $4$, bet $a-b$ dalās ar $2$,

**(D)** ja $a\equiv -1\;(\mathrm{mod}\,4)$ un $b\equiv 1\;(\mathrm{mod}\,4)$, tad $a+b$ dalās ar $4$, bet $a-b$ dalās ar $2$.

Redzam, ka visos gadījumos dotais reizinājums dalās ar $8$.

Tā kā reizinājums dalās gan ar $3$, gan ar $8$, tad tas dalās ar $24$.


# <lo-sample/> LV.VOL.1989.9.3

Šaha galdiņa plaknē atzīmēts patvaļīgs punkts $O$. Pierādīt, ka vektoru summa, kas savieno $O$ ar melno rūtiņu centriem, vienāda ar to vektoru summu, kas savieno $O$ ar balto rūtiņu centriem.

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

Sadalīsim šaha galdiņu $16$ kvadrātos pa $4$ rūtiņām katrā un pierādīsim, ka $\overrightarrow{OB_1}+\overrightarrow{OB_2}=\overrightarrow{OM_1}+\overrightarrow{OM_2}$ (skat. 39.5. zīm.). Summējot šādas vienādības, iegūsim prasīto.

![](LV.VOL.1989.9.3A.png){ width=150px }

39.5. zīm.

Ievērosim, ka $B_1B_2$ un $M_1M_2$ viduspunkti sakrīt ar punktu $S$. Tātad

$\overrightarrow{OB_1}+\overrightarrow{OB_2}=2\overrightarrow{OS}=\overrightarrow{OM_1}+\overrightarrow{OM_2}$.


# <lo-sample/> LV.VOL.1989.9.4

Trijstūra iekšpusē atzīmēts punkts $O$. Caur to novilktas taisnes $MN$, $KL$ un $ST$ paralēli trijstūra malām. Novilktas arī taisnes $AK$, $BT$ un $CM$; tās sadala trijstūri $ABC$ trijos četrstūros un četros trijstūros. Pierādīt, ka triju šo trijstūru laukumu summa ir vienāda ar ceturtā trijstūra laukumu.

![](LV.VOL.1989.9.4.png){ width=300px }

39.1. zīm.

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

Apzīmēsim baltā trijstūra laukumu ar $S_1$, pelēko laukumu summu ar $S_2$, bet melno trijstūru laukumu summu ar $S_3$ (skat. 39.6. zīm.). Atzīmēsim, ka $S_1+S_2+S_3=S_{ABC}$.

No otras puses $2S_3+S_2=S_{AMC}+S_{BKA}+S_{CTB}=S_{AOC}+S_{BOA}+S_{BOC}=S_{ABC}$.

Salīdzinot šīs vienādības, iegūstam, ka melno trijstūru laukumu summa $S_3$ ir vienāda ar baltā trijstūra laukumu $S_1$.

![](LV.VOL.1989.9.4A.png){ width=300px }

39.6. zīm.


# <lo-sample/> LV.VOL.1989.9.5

Dota naturālu skaitļu virkne $n_1, n_2, n_3, \ldots$. Zināms, ka katram $k$ pastāv nevienādība $n_{k+1}>n_{n_k}$. Pierādīt, ka katram $k$ ir spēkā vienādība $n_k=k$.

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

Pierādīsim, ka $(n_k)$ ir augoša virkne. Tad $n_k\ge k$, bet no nevienādības $n_{k+1}>n_{n_k}$ seko, ka $n_k<k+1$. Tātad $n_k=k$.

Tā kā jebkuru virknes locekli, izņemot $n_1$, var uzskatīt par $n_{k+1}$, tad jebkuram virknes loceklim, izņemot $n_1$, eksistē par to mazāks loceklis $n_{n_k}$. Tātad $n_1$ ir mazākais virknes loceklis.

No sakarības $n_{k+1}>n_{n_k}$ seko, ka visi citi virknes locekļi, izņemot $n_1$, ir lielāki par $1$.

Apskatām virkni $m_i=n_{i+1}-1$. Viegli pārbaudīt, ka virknei $(m_k)$ piemīt tā pati īpašība, kas sākotnējai virknei. Tāpēc tās mazākais loceklis ir $n_2-1=m_1$, t.i., virknē $(n_k)$ otrais mazākais loceklis ir $n_2$.

Līdzīgi, no virknes $(m_i)$ izveidojot nākošo virkni, iegūstam, ka $(n_k)$ trešais mazākais loceklis ir $n_3$, utt. Tātad $(n_k)$ ir augoša, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.VOL.1989.10.1

Vai var katru kuba virsotni ar vektoru savienot ar vienas skaldnes centru tā, lai visu iegūto astoņu vektoru summa būtu nulles vektors?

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

Jā, var. Piemēram, no visām apakšējās skaldnes virsotnēm novelkam vektorus uz augšējās skaldnes centru, bet no augšējās skaldnes virsotnēm – uz apakšējās skaldnes centru.


# <lo-sample/> LV.VOL.1989.10.2

Atrast izteiksmes $\sin 5x+\sin 1989x$ lielāko iespējamo vērtību.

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

Skaidrs, ka dotās izteiksmes vērtība nav lielāka par $2$. Lai tā būtu $2$, jāatrod tādi veseli $m$, $n$ un tāds $x$, ka vienlaicīgi $5x=\frac{\pi}{2}+2\pi n$ un $1989x=\frac{\pi}{2}+2\pi m$. Var ņemt, piemēram, šādas vērtības: $n=1$, $m=497$, $x=\frac{\pi}{2}$.


# <lo-sample/> LV.VOL.1989.10.3

Trijstūrī $ABC$ ievilkta riņķa līnija, kas pieskaras malām punktos $M$, $N$ un $K$. Dots, ka $MNK$ ir regulārs trijstūris. Pierādīt, ka $ABC$ ir regulārs trijstūris.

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

Apzīmēsim trijstūra $ABC$ leņķus ar $\alpha$, $\beta$ un $\gamma$ (skat. 39.7. zīm.).

![](LV.VOL.1989.10.3A.png){ width=250px }

39.7. zīm.

Tā kā $MBN$ ir vienādsānu trijstūris, tad $\angle BMN=90^{\circ}-\frac{\beta}{2}$. Līdzīgi $\angle AMK=90^{\circ}-\frac{\alpha}{2}$; tāpēc $60^{\circ}=\angle NMK=\frac{\alpha+\beta}{2}$. Analoģiski iegūstam, ka $\frac{\alpha+\gamma}{2}=60^{\circ}$ un $\frac{\beta+\gamma}{2}=60^{\circ}$. No šīm vienādībām seko, ka $\alpha=\beta=\gamma=60^{\circ}$.


# <lo-sample/> LV.VOL.1989.10.4

Pļavā stāv $1989$ skolēni; visi attālumi starp viņiem ir atšķirīgi. Katram rokās ir ūdens pistole. Pēc komandas katrs no viņiem šauj uz sev tuvāko skolēnu. Pierādīt, ka vismaz viens skolēns paliks sauss.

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

Apskatām tos skolēnus, starp kuriem attālums ir vismazākais. Skaidrs, ka viņi šauj viens uz otru. Ja vēl kāds šauj uz vienu no šiem abiem, tad, tā kā divi skolēni šauj uz vienu un to pašu, tad būs tāds skolēns, uz kuru nešauj neviens.

Ja uz šiem skolēniem neviens nešauj, tad varam tos atmest un līdzīgi aplūkot atlikušos $1987$ skolēnus, utt., kamēr paliks viens skolēns, uz kuru nav kam šaut.


# <lo-sample/> LV.VOL.1989.10.5

Doti $n$ skaitļi $x_1, x_2, \ldots, x_n$; katrs no tiem ir vai nu “$+1$” vai “$-1$”. Zināms, ka

$$
x_1 \cdot x_2 \cdot x_3 \cdot x_4 + x_2 \cdot x_3 \cdot x_4 \cdot x_5 + \cdots + x_{n-2} \cdot x_{n-1} \cdot x_n \cdot x_1 + x_{n-1} \cdot x_n \cdot x_1 \cdot x_2 + x_n \cdot x_1 \cdot x_2 \cdot x_3 = 0.
$$

Pierādīt, ka $n$ dalās ar $4$.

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

Katrs no $n$ saskaitāmajiem ir vienāds ar “$+1$” vai “$-1$”. Tā kā to summa ir $0$, tad $n$ ir pāra skaitlis.

Pieņemsim, ka $\frac{n}{2}$ ir nepāra skaitlis. Ievērosim, ka starp saskaitāmajiem ir $\frac{n}{2}$ skaitļi “$+1$” un $\frac{n}{2}$ skaitļi “$-1$”. Tātad visu saskaitāmo reizinājums būtu “$-1$”, bet šis reizinājums satur katru skaitli $x_i$ ceturtajā pakāpē, tātad nevar būt negatīvs. Iegūtā pretruna pierāda, ka $\frac{n}{2}$ ir pāra skaitlis un $n$ dalās ar $4$.


# <lo-sample/> LV.VOL.1989.11.1

Dots, ka funkcijai $f(x)$ eksistē atvasinājums visos skaitļu ass punktos.

**(A)** Atrast kaut vienu tādu funkciju $f(x)$, ka katram $x$ pastāv vienādība $f'(x) = f(0)$.

**(B)** Atrast visas šādas funkcijas.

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

**(A)** Der, piemēram, funkcija $f(x)=0$.

**(B)** Apzīmēsim $f(0)$ ar $a$. Tad no vienādības $f^{\prime}(x)=a$ seko, ka $f(x)=ax+b$. Tālāk iegūstam
$$
b=f(0)=f^{\prime}(x)=(ax+b)^{\prime}=a.
$$
Pārbaude parāda, ka jebkura funkcija $f(x)=ax+a$ apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.VOL.1989.11.2

Trijstūrī novilktas mediānas, kas sadala to sešos mazos trijstūrīšos; ap katru no šiem sešiem trijstūrīšiem apvilkta riņķa līnija. Pierādīt, ka triju riņķa līniju rādiusu reizinājums vienāds ar triju citu riņķa līniju reizinājumu.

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

Vispirms pierāda, ka visu $6$ mazo trijstūru laukumi ir vienādi. Tālāk katram no šiem trijstūriem uzrakstām formulu
$$
R=\frac{abc}{4S}.
$$
Tagad, sanumurējot trijstūrīšus pēc kārtas, viegli pārbaudīt, ka
$$
R_1R_3R_5=R_2R_4R_6.
$$


# <lo-sample/> LV.VOL.1989.11.3

Kvadrāts, kura izmēri ir $10 \times 10$ rūtiņas, pārklāts ar $50$ domino kauliņiem. Vai var gadīties tā, ka puse kauliņu ir novietoti horizontāli, bet puse – vertikāli?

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

Nokrāsosim kvadrāta horizontāles pamīšus melnā un baltā krāsā. Katrs horizontāli novietots kauliņš noklāj pāra skaitu baltās rūtiņas. Katrs vertikāli novietots kauliņš pārklāj $1$ balto rūtiņu. Tā kā pavisam ir $50$ baltas rūtiņas, tad vertikāli novietoto kauliņu skaitam ir jābūt pāra skaitlim; tāpēc to skaits nevar būt $25$.


# <lo-sample/> LV.VOL.1989.11.4

Dots, ka $a$ un $b$ ir pozitīvi skaitļi un ir spēkā vienādība

$$
\frac{\sin^4 x}{a} + \frac{\cos^4 x}{b} = \frac{1}{a + b}.
$$

Pierādīt, ka katram naturālam $n$ pastāv vienādība

$$
\frac{\sin^{2n} x}{a^{n-1}} + \frac{\cos^{2n} x}{b^{n-1}} = \frac{1}{(a+b)^{n-1}}.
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

Pārveidojot doto vienādību, iegūstam sakarību
$$
\frac{\sin^2 x}{a}=\frac{\cos^2 x}{b};
$$
apzīmēsim
$$
\frac{\sin^2 x}{a}=\frac{\cos^2 x}{b}=M.
$$
Tad
$$
(a+b)M=\sin^2 x+\cos^2 x=1,
$$
tātad $M=\frac{1}{a+b}$.

Pierādāmo vienādību var pierakstīt formā
$$
a\cdot M^n+b\cdot M^n=(a+b)\cdot M^n,
$$
kas, ņemot vērā $M=\frac{1}{a+b}$, ir acīmredzama.


# <lo-sample/> LV.VOL.1989.11.5

Pierādīt, ka nevar atrast tādu skaitli $c$, lai vienādojumam
$$
x \cdot (x^2 - 1) \cdot (x^2 - 10) = c
$$
būtu $5$ veselas saknes.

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

Apskatīsim funkcijas $y=x\cdot(x^2-1)\cdot(x^2-10)$ grafiku (skat. 39.8. zīm.).

![](LV.VOL.1989.11.5A.png){ width=450px }

39.8. zīm.

Aplūkosim taisni $y=c$, kur $c>0$. Tā var krustot funkcijas grafiku $5$ punktos: divos starp $-\sqrt{10}$ un $-1$, divos starp $0$ un $1$ un vienā aiz $\sqrt{10}$. Starp $0$ un $1$ nav veselu skaitļu; tātad vienādojumam
$$
x\cdot(x^2-1)\cdot(x^2-10)=c
$$
nevar būt vairāk par $3$ veselām saknēm. Līdzīgi aplūko gadījumu $c<0$.

Ja $c=0$, tad veselās saknes var būt tikai $x=-1$, $x=0$, $x=1$; tātad arī šajā gadījumā nav $5$ veselu sakņu.
