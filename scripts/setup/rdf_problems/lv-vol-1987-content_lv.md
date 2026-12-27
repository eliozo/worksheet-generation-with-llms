# <lo-sample/> LV.VOL.1987.8.1

Dots, ka $a$ un $b$ – kaut kādi skaitļi. Pierādīt, ka vismaz vienam no vienādojumiem

$$
\begin{gathered}
x^2+2ax+b=0;\\
ax^2+2bx+1=0;\\
bx^2+2x+a=0
\end{gathered}
$$

ir atrisinājums.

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

Pieņemsim pretējo. Tad visiem diskriminantiem jābūt negatīviem, t.i.,
$$a^2 < b,\quad b^2 < a,\quad 1 < ab.$$
No pirmajām divām nevienādībām seko, ka $a > 0$ un $b > 0$.

Sareizinot tās un saīsinot abas puses ar $ab$, iegūstam $ab < 1$, kas ir pretrunā ar trešo nevienādību.


# <lo-sample/> LV.VOL.1987.8.2

Trapecē $ABCD$ mala $AD$ ir pamats. Dots, ka $AB=BC$, $AC=CD$, $AD=BC+CD$. Aprēķināt trapeces leņķus.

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

Novelkam $CE \parallel AB$ (skat. 37.2. zīm.).

![](LV.VOL.1987.8.2A.png){ width=250px }

37.2. zīm.

Tad $ABCE$ ir rombs. Tā kā $DE = DA - AE = DA - BC = CD$, tad $CDE$ ir vienādsānu trijstūris. Apzīmējam $\angle CAE = \alpha$ un pakāpeniski iegūstam  
$\angle BAC = \alpha,\quad \angle BCA = \alpha,\quad \angle ABC = 180^{\circ} - 2\alpha,\quad \angle ACE = \alpha,\quad \angle AEC = 180^{\circ} - 2\alpha,$  
$\angle CED = 2\alpha,\quad \angle ECD = 2\alpha,\quad \angle EDC = 180^{\circ} - 4\alpha.$

Tā kā $ACD$ ir vienādsānu trijstūris, tad $\angle CDE = \angle CAD = \alpha$. Tātad $180^{\circ} - 4\alpha = \alpha$ un $\alpha = 36^{\circ}$. Tāpēc trapeces leņķi ir $72^{\circ}, 108^{\circ}, 144^{\circ}, 36^{\circ}$.


# <lo-sample/> LV.VOL.1987.8.3

**(A)** Pierādīt, ka kvadrātu, kura izmēri ir $6\cdot 6$ rūtiņas, var sagriezt 37.1. zīmējumā attēlotajos “stūrīšos” tā, lai neviens mazāka izmēra taisnstūris, kas ietilpst šajā kvadrātā, nebūtu sagriezts “stūrīšos”.

**(B)** Atrisināt tādu pašu uzdevumu kvadrātam, kas sastāv no $24\cdot 24$ rūtiņām.

![](LV.VOL.1987.8.3.png){ width=100px }

37.1. zīm.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Skat. 37.3. zīmējumu.

![](LV.VOL.1987.8.3A.png){ width=100px }

37.3. zīm.

**(B)** Sadalām kvadrātu $24 \times 24$ $16$ kvadrātos ar izmēriem $6 \times 6$ un katru no tiem sagriežam “stūrīšos” kā iepriekšējā gadījumā. Pēc tam aplūkojam $9$ punktus, kuros savienojas $4$ kvadrāti $6 \times 6$. Katrā no tiem griezumus izmainām tā, kā parādīts 37.4. zīmējumā.

![](LV.VOL.1987.8.3B.png){ width=200px }

37.4. zīm.


# <lo-sample/> LV.VOL.1987.8.4

Katrs plaknes punkts var būt nokrāsots baltā vai melnā krāsā. Punktu krāsas var mainīt tikai ar ierīcēm $T_n$ ($n$ – naturāls skaitlis). Ierīce $T_n$ ir regulāra trijstūra formas plāksnīte ar malas garumu $n$, un tā darbojas šādi: ja ar ierīci $T_n$ pieskaras plaknei, tad visi pieskaršanās punkti maina savu krāsu uz pretējo (ierīce $T_n$ var pieskarties plaknei ar virsotni, ar malu vai ar visu trijstūri). Izmantojot ierīces $T_3$ un $T_5$, uzzīmēt baltā plaknē melnu regulāru trijstūri ar malas garumu $11$ (melnām jābūt gan trijstūra virsotnēm, gan malām, gan iekšpusei).

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sadalām regulāro trijstūri ar malas garumu $11$ vairākās daļās (skat. 37.5. zīm.).

![](LV.VOL.1987.8.4A.png){ width=200px }

37.5. zīm.

Ar trijstūri $T_3$ izmainām krāsu trijstūriem $APU$, $MPU$, $BQR$, $NQR$, $CST$, $LST$; ar trijstūri $T_5$ izmainām krāsu trijstūriem $PQL$, $RMS$ un $UNT$. Rezultātā viss trijstūris $ABC$ kļūs melns, jo visiem apgabaliem, izņemot $MNL$, krāsa mainīta vienu reizi, bet apgabalam $MNL$ – trīs reizes.

Vēl, ja nepieciešams, jāpārkrāso atsevišķi nogriežņi un punkti.


# <lo-sample/> LV.VOL.1987.8.5

Kādiem naturāliem $n$ skaitlis $\underbrace{144444\ldots 44}_{n}$ ir naturāla skaitļa kvadrāts?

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

Ja $n=1$, tad $14$ nav naturāla skaitļa kvadrāts.

Ja $n=2$, tad $144=12^2$.

Ja $n=3$, tad $1444=38^2$.

Ja $n>3$, tad skaitļa pēdējie cipari ir $4444$, un tas, dalot ar $16$, dod atlikumā $12$. Viegli pārbaudīt, ka naturāla skaitļa kvadrāts pēc moduļa $16$ nedod atlikumu $12$.


# <lo-sample/> LV.VOL.1987.9.1

Dots, ka $ABCDE$ ir izliekts piecstūris, bet $A_1$, $B_1$, $C_1$, $D_1$, $E_1$ -- atbilstoši tā malu $CD$, $DE$, $EA$, $AB$, $BC$ viduspunkti. Pierādīt, ka
$$
\overrightarrow{AA_1}+\overrightarrow{BB_1}+\overrightarrow{CC_1}+\overrightarrow{DD_1}+\overrightarrow{EE_1}=0.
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

Pārveidojot, iegūstam
$$
\begin{aligned}
&\overrightarrow{AA_1}+\overrightarrow{BB_1}+\overrightarrow{CC_1}+\overrightarrow{DD_1}+\overrightarrow{EE_1}=\\
&\left(\overrightarrow{AB}+\overrightarrow{BC}+\frac{1}{2}\overrightarrow{CD}\right)+\left(\overrightarrow{BC}+\overrightarrow{CD}+\frac{1}{2}\overrightarrow{DE}\right)+\left(\overrightarrow{CD}+\overrightarrow{DE}+\frac{1}{2}\overrightarrow{EA}\right)+\\
&\left(\overrightarrow{DE}+\overrightarrow{EA}+\frac{1}{2}\overrightarrow{AB}\right)+\left(\overrightarrow{EA}+\overrightarrow{AB}+\frac{1}{2}\overrightarrow{BC}\right)=\\
&\frac{5}{2}\left(\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}+\overrightarrow{DE}+\overrightarrow{EA}\right)=\vec{0}.
\end{aligned}
$$


# <lo-sample/> LV.VOL.1987.9.2

**(A)** Dota bezgalīga skaitļu virkne $a_1; a_2; \ldots; a_n; \ldots$. Zināms, ka $\lim\limits_{n\to\infty}(2a_{n+1}-a_n)=0$. Pierādīt, ka $\lim\limits_{n\to\infty}a_n=0$.

**(B)** Koordinātu plaknē $Oxy$ attēlot apgabalu, ko aizpilda tie punkti $(x;\ y)$, kuru koordinātas vienlaikus apmierina trīs nevienādības
$$
\begin{aligned}
0 &\le x \le \pi,\\
0 &\le y \le \pi,\\
\sin x &\ge \sin y.
\end{aligned}
$$

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim, ka robeža $\lim\limits_{n\to\infty}a_n$ eksistē un ir vienāda ar $a$. Tad, pārejot uz robežu vienādībā $\lim\limits_{n\to\infty}(2a_{n+1}-a_n)=0$, iegūstam $2a-a=0 \Rightarrow a=0$.

**(B)** Prasītais apgabals attēlots 37.6. zīmējumā.

![](LV.VOL.1987.9.2A.png){ width=250px }

37.6. zīm.


# <lo-sample/> LV.VOL.1987.9.3

Izliektā sešstūrī $ABCDEF$ dots, ka $AB\parallel CF$, $CD\parallel BE$, $EF\parallel AD$. Pierādīt, ka trijstūru $ACE$ un $BDF$ laukumi ir vienādi.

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

Figūras laukumu apzīmēsim ar $[F]$. Tad (skat. 37.7. zīm.)
$$
\begin{aligned}
[ACE]&=[ABCDEF]-[ABC]-[CDE]-[AFE],\\
[BDF]&=[ABCDEF]-[BCD]-[DEF]-[FAB].
\end{aligned}
$$

Trijstūru $ABC$ un $FAB$ laukumi ir vienādi, jo tiem ir kopīgs pamats $AB$ un vienādi augstumi (attālumi starp paralēlām taisnēm $AB$ un $FC$). Līdzīgi pierāda, ka $[CDE]=[BCD]$ un $[AFE]=[DEF]$. No šejienes seko prasītā vienādība $[ACE]=[BDF]$.

![](LV.VOL.1987.9.3A.png){ width=250px }

37.7. zīm.


# <lo-sample/> LV.VOL.1987.9.4

Pierādīt identitāti
$$
\left|\left|\left|\left||x|-8\right|-4\right|-2\right|-1\right|
=
\underbrace{\left|\ldots\left|\left|\left|x\right|-1\right|-1\right|\ldots-1\right|}_{15\ \text{vieninieku}}.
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

Identitāti pierāda, pakāpeniski konstruējot vienādības labajā un kreisajā pusē esošo funkciju grafikus. Atcerēsimies, ka $y=|f(x)|$ grafiku iegūst, atspoguļojot pret $Ox$ asi simetriski to funkcijas $y=f(x)$ grafika daļu, kas atrodas zem $Ox$ ass.


# <lo-sample/> LV.VOL.1987.9.5

Šaha galdiņš sastāv no $8\times 8$ lauciņiem. Tā kreisajā apakšējā stūrī kvadrāta $3\times 3$ formā novietotas $9$ figūriņas. Figūriņa var pārlēkt uz brīvu lauciņu pāri blakus stāvošai figūriņai, t.i., atspoguļoties simetriski attiecībā pret tās centru (lēkt var pa horizontāli, pa diagonāli un pa vertikāli). Ar vairākiem gājieniem visas figūriņas jānovieto citā stūrī, atkal izkārtojot tās kvadrāta $3\times 3$ formā. Vai figūriņas var novietot

**(A)** kreisajā augšējā stūrī;

**(B)** labajā augšējā stūrī?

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

Iekrāsosim šaha dēlīti tā, kā parādīts 37.8. zīmējumā.

![](LV.VOL.1987.9.5A.png){ width=150px }

37.8. zīm.

Figūra var no baltā lauciņa pārvietoties tikai uz balto, un no melnā – tikai uz melno. Sākumā uz melnajiem lauciņiem atrodas tikai $1$ figūra. Augšējā kreisajā stūrī ir $2$ melni lauciņi, augšējā labajā – $4$. Tas nozīmē, ka prasīto nevarēsim izpildīt ne vienā, ne otrā gadījumā.


# <lo-sample/> LV.VOL.1987.10.1

Pierādīt identitāti
$$
\sin x+\sin 3x+\sin 5x+\sin 7x=4\cos x\cos 2x\sin 4x.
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

Pārveidojot, iegūstam

$$
\begin{aligned}
\sin x+\sin 3x+\sin 5x+\sin 7x&=\\
(\sin x+\sin 7x)+(\sin 3x+\sin 5x)&=\\
2\sin 4x\cos 3x+2\sin 4x\cos x&=\\
2\sin 4x(\cos 3x+\cos x)&=\\
4\cos x\cos 2x\sin 4x.
\end{aligned}
$$


# <lo-sample/> LV.VOL.1987.10.2

Dotas četras monētas: $1$, $2$, $3$ un $5$ kap. Zināms, ka tieši viena no tām ir viltota, t.i., pēc svara atšķiras no īstās monētas. Vai ar divām svēršanām uz sviras svariem bez atsvariem var atrast viltoto monētu, ja zināms, ka īsto monētu svars ir atbilstoši $1\text{g}$, $2\text{g}$, $3\text{g}$ un $5\text{g}$?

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

Izdarām $2$ svēršanas:

1) $2$ un $3$ kapeiku monētas salīdzinām ar $5$ kapeiku monētu,

2) $1$ un $2$ kapeiku monētas salīdzinām ar $3$ kapeiku monētu.

Ja kādā no svēršanām svari atrodas līdzsvarā, tad viltota ir attiecīgi nesvērtā monēta.

Pārbaudām, ka arī visos pārējos $4$ gadījumos var viennozīmīgi noteikt viltoto monētu.


# <lo-sample/> LV.VOL.1987.10.3

Izliektā četrstūrī $ABCD$ pastāv vienādība $AB=CD$; turklāt diagonāļu $AC$ un $BD$ viduspunkti $M$ un $N$ nesakrīt viens ar otru. Pierādīt, ka taisne $MN$ veido vienādus leņķus ar malām $CD$ un $AB$.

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

Apzīmēsim $AD$ viduspunktu ar $E$ (skat. 37.9. zīm.).

![](LV.VOL.1987.10.3A.png){ width=250px }

37.9. zīm.

$ME$ ir trijstūra $ACD$ viduslīnija, tāpēc $ME=\frac{1}{2}CD$.

Līdzīgi $EN=\frac{1}{2}AB$. Tā kā $AB=CD$, tad $ME=EN$, un $MEN$ ir vienādsānu trijstūris. Tātad $\angle NME=\angle MNE$.

Tā kā $ME\parallel CD$ un $EN\parallel AB$, tad leņķis starp taisnēm $MN$ un $CD$ ir vienāds ar $\angle NME$, bet leņķis starp taisnēm $MN$ un $AB$ ir vienāds ar $\angle MNE$. Tāpēc taisne $MN$ veido vienādus leņķus ar malām $CD$ un $AB$.


# <lo-sample/> LV.VOL.1987.10.4

Dots, ka $a>0$, $a+b\geq 0$, $a+b+c\geq 0$, $a+b+c+d\geq 0$. Pierādīt, ka vienādojumam $ax^3+bx^2+cx+d=0$ nav sakņu, kas lielākas par $1$.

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

Doto polinomu pārveidosim formā

$$
ax^3+bx^2+cx+d=ax^2(x-1)+(a+b)x(x-1)+(a+b+c)(x-1)+(a+b+c+d).
$$

Ja $x$ vietā ievietojam skaitli, kas pārsniedz $1$, tad visi saskaitāmie ir nenegatīvi, bet pirmais – pozitīvs. Pozitīva ir arī to summa. Tātad dotajam vienādojumam nav sakņu, kas lielākas par $1$.


# <lo-sample/> LV.VOL.1987.10.5

Klases vakarā neviens zēns nedejoja ar visām meitenēm, bet katra meitene dejoja ar vismaz vienu zēnu. Pierādīt, ka var atrast divus zēnus $Z_1$ un $Z_2$ un divas meitenes $M_1$ un $M_2$ tā, ka $Z_1$ dejoja ar $M_1$, $Z_2$ dejoja ar $M_2$, $Z_1$ nedejoja ar $M_2$, $Z_2$ nedejoja ar $M_1$.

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

Ar $Z_1$ apzīmēsim zēnu, kas dejojis ar visvairāk meitenēm. Ar $M_2$ apzīmēsim jebkuru meiteni, kas nav dejojusi ar $Z_1$. Meitene $M_2$ noteikti ir dejojusi ar kādu citu zēnu $Z_2$.

Meiteņu skaits, ar kurām ir dejojis $Z_1$, ir ne mazāks par meiteņu skaitu, ar kurām dejojis $Z_2$. Tā kā $Z_2$ ir dejojis ar $M_2$, bet $Z_1$ nē, tad eksistē meitene $M_1$, ar kuru $Z_1$ ir dejojis, bet $Z_2$ nav. Šie četri skolēni atbilst uzdevuma nosacījumiem.


# <lo-sample/> LV.VOL.1987.11.1

Dots, ka $\alpha$ un $\beta$ — šauri leņķi. Pierādīt nevienādību
$$
1+\cos(\alpha-\beta)\geq \cos\alpha+\cos\beta.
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

Ar ekvivalentiem pārveidojumiem pārveidojam doto nevienādību

$$
1+\cos(\alpha-\beta)\geq \cos\alpha+\cos\beta \Leftrightarrow
$$
$$
1+\cos\alpha\cdot\cos\beta+\sin\alpha\cdot\sin\beta\geq \cos\alpha+\cos\beta \Leftrightarrow
$$
$$
(1-\cos\alpha)\cdot(1-\cos\beta)+\sin\alpha\cdot\sin\beta\geq 0.
$$

Šī nevienādība izpildās, jo $\alpha$ un $\beta$ ir šauri leņķi.


# <lo-sample/> LV.VOL.1987.11.2

Riņķa līnija neiet ne caur vienu izliekta $1987$-stūra virsotni, un tai ar katru šī $1987$-stūra malu ir tieši viens kopīgs punkts. Pierādīt, ka riņķa līnija pieskaras vismaz vienai šī $1987$-stūra malai.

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

Pieņemsim pretējo, ka riņķa līnija nepieskaras nevienai $1987$-stūra malai. Tad daudzstūra virsotne $A_1$ atrodas ārpus riņķa līnijas. Tā kā riņķa līnija krusto malu $A_1A_2$, tad virsotne $A_2$ atrodas riņķa līnijas iekšpusē. Līdzīgi — $A_3$ atrodas ārpus riņķa līnijas, bet $A_4$ atrodas riņķa līnijas iekšpusē. Šādi turpinot, iegūstam, ka $A_{1987}$ atrodas ārpus riņķa līnijas, bet $A_1$ atrodas riņķa līnijas iekšpusē. Iegūta pretruna, kas pierāda, ka uzdevuma apgalvojums ir pareizs.


# <lo-sample/> LV.VOL.1987.11.3

$1987$ vieninieki uzrakstīti rindā. Pirmos divus skaitļus nosvītro un rindas galā pieraksta to summu. Pēc tam atkal nosvītro pirmos divus vēl nenosvītrotos skaitļus un rindas galā uzraksta to summu, utt. Tā turpina, kamēr paliek viens nenosvītrots skaitlis.

**(A)** Cik skaitļu šajā brīdī uzrakstīts?

**(B)** Kāds ir vienīgais nenosvītrotais skaitlis?

**(C)** Kāda ir visu šajā brīdī uzrakstīto skaitļu summa?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ar katru gājienu nenosvītroto skaitļu skaits samazinās par vienu. Tātad ir izdarīti $1986$ gājieni. Pie dotajiem $1987$ vieniniekiem tātad pierakstīti vēl $1986$ skaitļi. Kopā uzrakstīti $1987+1986=3973$ skaitļi.

**(B)** Nenosvītroto skaitļu summa visu laiku paliek nemainīga. Tātad pēdējais skaitlis ir $1987$.

**(C)** Visu uzrakstīto skaitļu summa ir $23783$.


# <lo-sample/> LV.VOL.1987.11.4

Vai, šķeļot ar plakni daudzskaldni, kuram ir $6$ virsotnes, var šķēlumā iegūt astoņstūri?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Prasīto daudzskaldni iegūst no regulāra oktaedra, mazliet nobīdot tā virsotnes, lai plakne varētu šķelt visas tā skaldnes. Tādā gadījumā šķēlums būs astoņstūris.


# <lo-sample/> LV.VOL.1987.11.5

Pēc klases vakara skolēni steidzās mājās un steigā sajauca cepures. Savu kļūdu visi pamanīja tikai otrā rītā. Pierādīt, ka divās dienās visi var atgūt savas cepures, ja katrā dienā katrs skolēns var augstākais vienu reizi samainīties cepurēm ar vienu savu biedru.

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

Sadalām skolniekus “ciklos” $A_1 \to A_2 \to \cdots \to A_n \to A_1$. Bultiņa $A \to B$ nozīmē, ka $B$ uzvilcis $A$ cepuri. Atliek pierādīt, ka katram šādam ciklam divās dienās iespējams atgriezt cepures saviem īpašniekiem.

Pirmajā dienā samainām cepures pāriem
$$
(A_1,A_n),\ (A_2,A_{n-1}),\ (A_3,A_{n-2}),\ldots
$$
kamēr pāri nepārklājas.

Otrajā dienā samainām cepures pāriem
$$
(A_1,A_{n-1}),\ (A_2,A_{n-2}),\ (A_3,A_{n-3}),\ldots
$$
kamēr pāri nepārklājas. Tieši pārbaudot, pēc šīm divām dienām katrs cikla skolēns ir atguvis savu cepuri. Tā kā dažādi cikli nesatur kopīgus skolēnus, visus ciklus var sakārtot vienlaikus.
