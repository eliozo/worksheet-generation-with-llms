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


# <lo-sample/> LV.TST.1987.8_9.1

Caur divu riņķa līniju krustpunktu $M$ novilktas divas taisnes, kas veido vienādus leņķus ar šo riņķa līniju kopējo hordu. Viena no tām krusto riņķa līnijas vēl punktos $A$ un $B$, bet otra – vēl punktos $C$ un $D$. Pierādīt, ka $AB = CD$.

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

Novelkam $NL \parallel AB$ (skat. 37.10. zīm.).

![](LV.TST.1987.8_9.1A.png){ width=300px }

37.10. zīm.

No simetrijas pret nogriežņa $MN$ vidusperpendikulu seko, ka $CD=KL$. Ja mēs pierādīsim, ka $ABLK$ ir paralelograms, prasītais būs pierādīts. Tā kā $KN\parallel AM$, tad $AKNM$ ir riņķī ievilkta trapece; tāpēc tā ir vienādsānu un $\angle MAK=\angle AMN$. Līdzīgi pierāda, ka $\angle MNL=\angle BLN$. Tā kā $\angle AMN=\angle MNL$, tad $\angle MAK=\angle BLN$. Ņemot vērā šo vienādību un to, ka četrstūra $ABLK$ malas $AB$ un $LK$ ir paralēlas, secinām, ka $ABLK$ ir paralelograms. Prasītais pierādīts.


# <lo-sample/> LV.TST.1987.8_9.2

Skaitļi $x_1, x_2, \ldots, x_n;\ y_1, y_2, \ldots, y_n$ ir pozitīvi. Dots, ka
$$
x_1y_1 < x_2y_2 < \cdots < x_ny_n;
$$
$$
x_1 \ge y_1;
$$
$$
x_1 + x_2 \ge y_1 + y_2;
$$
$$
x_1 + x_2 + x_3 \ge y_1 + y_2 + y_3;
$$
$$
\cdots
$$
$$
x_1 + x_2 + x_3 + \cdots + x_n \ge y_1 + y_2 + y_3 + \cdots + y_n.
$$

Pierādīt, ka
$$
\frac{1}{x_1} + \frac{1}{x_2} + \cdots + \frac{1}{x_n} \le \frac{1}{y_1} + \frac{1}{y_2} + \cdots + \frac{1}{y_n}.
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

Apzīmēsim
$$
S_i=(x_1-y_1)+(x_2-y_2)+\cdots+(x_i-y_i).
$$
Tad
$$
-\left(\frac{1}{x_1}+\frac{1}{x_2}+\cdots+\frac{1}{x_n}\right)+\left(\frac{1}{y_1}+\frac{1}{y_2}+\cdots+\frac{1}{y_n}\right)=
$$
$$
\left(\frac{1}{y_1}-\frac{1}{x_1}\right)+\left(\frac{1}{y_2}-\frac{1}{x_2}\right)+\cdots+\left(\frac{1}{y_n}-\frac{1}{x_n}\right)=
$$
$$
\frac{x_1-y_1}{x_1y_1}+\frac{x_2-y_2}{x_2y_2}+\cdots+\frac{x_n-y_n}{x_ny_n}=
$$
$$
\frac{S_1}{x_1y_1}+\frac{S_2-S_1}{x_2y_2}+\cdots+\frac{S_n-S_{n-1}}{x_ny_n}=
$$
$$
S_1\left(\frac{1}{x_1y_1}-\frac{1}{x_2y_2}\right)+S_2\left(\frac{1}{x_2y_2}-\frac{1}{x_3y_3}\right)+\cdots+S_n\frac{1}{x_ny_n}\geq 0,
$$
ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1987.8_9.3

Kvadrāts sastāv no $8 \cdot 8$ rūtiņām. Sākumā visas rūtiņas ir baltas. Ar vienu gājienu atļauts izvēlēties vienu rindu un vienu kolonnu un mainīt krāsu uz pretējo (no baltas uz melnu vai no melnas uz baltu) visās $15$ rūtiņās, kas atrodas izraudzītajā rindā un kolonnā. Vai, daudzkārt izpildot šādus gājienus, var panākt jebkuru rūtiņu krāsojumu baltā vai melnā krāsā?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izvēlamies patvaļīgu rūtiņu $A$ un apskatām tās $15$ rūtiņas, kas atrodas vienā rindiņā vai vienā kolonnā ar $A$. Izpildām $15$ atļautās maiņas ar “centriem” šajās $15$ rūtiņās. Viegli pārbaudīt, ka rezultātā krāsu mainīs tikai rūtiņa $A$. Tā kā var mainīt patvaļīgas rūtiņas krāsu, tad var iegūt arī patvaļīgu krāsojumu.


# <lo-sample/> LV.TST.1987.8_9.4

Trijstūra laukums ir $100\ \mathrm{cm}^2$, bet perimetrs $100\ \mathrm{cm}$. Novilktas trīs taisnes paralēli tā malām attālumā $1\ \mathrm{cm}$ no tām; visas taisnes krusto trijstūri. Šīs taisnes sadala trijstūri $7$ daļās, no kurām trīs ir paralelogrami. Pierādīt, ka paralelogramu laukumu summa ir mazāka par $25\ \mathrm{cm}^2$.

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

Trijstūrī ievilktās riņķa līnijas rādiuss ir $\frac{100}{50}=2\ \mathrm{cm}$. Novelkam caur tās centru taisnes $t_1,t_2,t_3$ paralēli trijstūra malām (skat. 37.11. zīm.). Skaidrs, ka iesvītroto paralelogramu laukumu summa mazāka par trijstūra laukumu, t.i., par $100\ \mathrm{cm}^2$. Uzdevuma nosacījumos minētās taisnes $m_1,m_2,m_3$ atšķeļ melnos paralelogramus, kas ir ceturtdaļa no atbilstošajiem iesvītrotajiem paralelogramiem; tātad to laukumu summa ir mazāka par $25\ \mathrm{cm}^2$.

![](LV.TST.1987.8_9.4A.png){ width=250px }

37.11. zīm.


# <lo-sample/> LV.TST.1987.8_9.5

Kaudzē $1\,987\,000\,000$ akmeņu. Ar vienu gājienu no kaudzes var paņemt $p^k$ akmeņus, kur $p$ – pirmskaitlis, bet $k = 0;\ 1;\ 2;\ 3;\ \ldots$ (piemēram, var ņemt $25$, $1$, $5$, $8$ utt.). Divi spēlētāji pēc kārtas izdara gājienus. Uzvar tas, kas paņem pēdējo akmeni.

Kurš uzvar, pareizi spēlējot, -- tas, kurš izdara pirmo gājienu, vai tas, kurš izdara otro gājienu?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pirmais spēlētājs var uzvarēt, izvēloties šādu stratēģiju. Ievērojot, ka sākotnējais akmeņu skaits nedalās ar $6$, katrā gājienā viņš atņem $1$, $2$, $3$, $4$ vai $5$ akmeņus tā, lai atlikušais akmeņu skaits dalītos ar $6$. Pēc otrā spēlētāja kārtējā gājiena atlikušais akmeņu skaits atkal nedalīsies ar $6$, jo viņš nevar atņemt $6 \cdot k$ akmeņus ($6 \cdot k$ nav pirmskaitļa pakāpe, jo $6 \cdot k$ dalās ar $2$ un $3$). Rezultātā pēdējo akmeni paņems pirmais spēlētājs.


# <lo-sample/> LV.TST.1987.10.1

Uz skaitļu ass atrodas kopa $M$; to var pārklāt ar pieciem vienības nogriežņiem. Apzīmēsim ar $M_1$ to nogriežņu viduspunktu kopu, kuru abi gali pieder kopai $M$. Pierādīt, ka $M_1$ var pārklāt ar $15$ vienības nogriežņiem. Vai $M_1$ noteikti var pārklāt ar $14$ vienības nogriežņiem?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $a$ un $b$ divi nogriežņi, kuru garumi nepārsniedz $1$, tad aplūkosim tādu nogriežņu viduspunktu kopu $c$, kuriem viens galapunkts pieder $a$, bet otrs galapunkts pieder $b$. Arī $c$ ir nogrieznis, kura garums ir $\frac{a+b}{2}$ un, tātad, nepārsniedz $1$. Tātad $M_1$ var pārklāt ar $5$ sākotnējiem nogriežņiem un $10$ nogriežņiem, kas atbilst šo piecu nogriežņu pāriem (to savstarpējo viduspunktu kopām).


# <lo-sample/> LV.TST.1987.10.2

Izliekta piecstūra $A_1A_2A_3A_4A_5$ visi leņķi ir vienādi. Piecstaru zvaigznes $A_1A_3A_5A_2A_4$ virsotņu leņķi arī visi ir vienādi. Pierādīt, ka $A_1A_2A_3A_4A_5$ ir regulārs piecstūris.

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

Vispirms pierāda, ka trijstūri, kas atrodas pie piecstūra malām, ir līdzīgi, un pēc tam, ka tie ir vienādi.


# <lo-sample/> LV.TST.1987.10.3

Pierādīt, ka, lai kāda arī būtu konstante $A$, vienādojumam $x! - y^2 = A$ ir tikai galīgs skaits (varbūt neviena) atrisinājumu naturālos skaitļos.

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

Aplūkosim divus gadījumus.

1) $A$ nav naturāla skaitļa kvadrāts. Tad $A$ satur kādu pirmskaitli $p$ nepāra pakāpē $2 \cdot k+1$. Pietiekami lieliem $x$ skaitlis $x!$ dalās ar $p^{2 \cdot k+2}$. Tas nozīmē, ka $x!-A$ dalās ar $p^{2 \cdot k+1}$, bet nedalās ar $p^{2 \cdot k+2}$, un nevar būt naturāla skaitļa kvadrāts.

2) $A$ ir naturāla skaitļa kvadrāts $3^{2 \cdot k} \cdot m^2$, kur $m$ nedalās ar $3$. Pietiekami lieliem $x$ skaitlis $x!$ dalās ar $3^{2 \cdot k+1}$. Ja izpildītos vienādība $x!-A=y^2$, tad, izdalot šo vienādību ar $3^{2 \cdot k}$, iegūstam $3 \cdot l=\frac{x!}{3^{2 \cdot k}}=n^2+m^2$, kur $n$ un $m$ nedalās ar $3$ ($n^2=\frac{y^2}{3^{2 \cdot k}}$). Bet $n^2+m^2\equiv 1+1 \pmod{3}$ nedalās ar $3$.


# <lo-sample/> LV.TST.1987.10.4

Dots, ka skaitļu virknē $(x_n)$ pastāv sakarības $0 < x_1 < 1$; $x_{n+1}=x_n(1-x_n)$, $n=1,2,3,\ldots$. Pierādīt, ka $\lim_{n\to\infty} nx_n=1$.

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

Pakāpeniski pierāda šādus apgalvojumus:

1) sākot no $n=2$, virkne $nx_n$ ir nedilstoša;

2) tā ir ierobežota no augšas ar skaitli $1$;

3) tās robeža ir $1$.


# <lo-sample/> LV.TST.1987.10.5

$A$ un $B$ ir regulāra $n$-stūra blakusvirsotnes ($n\ge 5$), $n$-stūra centrs ir $O$. Trijstūris $\triangle XYZ$, kas ir vienāds ar trijstūri $\triangle OAB$, sākumā sakrīt ar to, pēc tam kustas $n$-stūra plaknē tā, ka $Y$ un $Z$ paliek uz $n$-stūra kontūra, bet $X$ — tā iekšpusē. Kādu figūru “uzzīmēs” punkts $X$, kad $Y$ un $Z$ veiks katrs pilnu apgriezienu pa $n$-stūra kontūru?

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

Aplūkojam patvaļīgu trijstūra $XYZ$ stāvokli (37.12. zīm.).

![](LV.TST.1987.10.5A.png){ width=250px }

37.12. zīm.

Ievērosim, ka $\angle ABC=\frac{180^{\circ}(n-2)}{n}$, bet $\angle YXZ=\frac{360^{\circ}}{n}$. Tāpēc

$\angle ABC+\angle YXZ=180^{\circ}$. Tātad ap četrstūri $YXZB$ var apvilkt riņķa līniju. Tā kā hordas $XY$ un $XZ$ ir vienādas, tad leņķi $\angle XBY$ un $\angle XBZ$ ir vienādi. Tātad punkts $X$ atrodas uz leņķa $ABC$ bisektrises.

Tātad $X$ apraksta figūru, kas sastāv no $n$ vienādiem nogriežņiem ar kopīgu galapunktu $O$. Nogriežņi atrodas uz taisnēm, kas savieno $O$ ar $n$-stūra virsotnēm.


# <lo-sample/> LV.TST.1987.11.1

Regulāra trijstūra malu iekšpuses ir spoguļi. Trijstūrī palaida gaismas staru. Daudzkārt atstarodamies no malām, tas caur kādu punktu $O$ gāja $7$ reizes. Pierādīt, ka stars vēlreiz ies caur punktu $O$.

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

Vispirms pierāda, ka stars, atspoguļojoties no trijstūra malām, var iet tikai $6$ virzienos $\alpha$, $-\alpha$, $\alpha-120^{\circ}$, $120^{\circ}-\alpha$, $\alpha-240^{\circ}$, $240^{\circ}-\alpha$. Tātad no minētajām $7$ reizēm stars vismaz divas reizes caur punktu $O$ gāja vienā un tajā pašā virzienā. Tātad kustība ir periodiska, un stars caur punktu $O$ ies vēl bezgalīgi daudzas reizes.


# <lo-sample/> LV.TST.1987.11.2

Telpiskas lauztas līnijas garumu apzīmēsim ar $l$, bet tās projekciju garumus koordinātu plaknē — ar $a$, $b$ un $c$.

**(A)** Atrast attiecības $\frac{a+b+c}{l}$ maksimālo vērtību.

**(B)** Vai eksistē slēgta lauzta līnija, kurai šis maksimums tiek sasniegts?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Apzīmēsim $i$-tā posma projekciju garumus uz koordinātu asīm ar $x_i$, $y_i$, $z_i$, bet projekciju garumus koordinātu plaknēs ar $a_i$, $b_i$, $c_i$; paša posma garums ir $l_i$. Tad

$$
a_i^2=y_i^2+z_i^2,\quad b_i^2=x_i^2+z_i^2,\quad c_i^2=x_i^2+y_i^2,
$$

$$
l_i^2=x_i^2+y_i^2+z_i^2=\frac{1}{2}\left(a_i^2+b_i^2+c_i^2\right).
$$

Tāpēc

$$
\begin{aligned}
(a_i+b_i+c_i)^2&=a_i^2+b_i^2+c_i^2+2a_i b_i+2a_i c_i+2b_i c_i\le \\
&\le a_i^2+b_i^2+c_i^2+\left(a_i^2+b_i^2\right)+\left(a_i^2+c_i^2\right)+\left(b_i^2+c_i^2\right)= \\
&=3\left(a_i^2+b_i^2+c_i^2\right)=6l_i^2\quad\Rightarrow\quad a_i+b_i+c_i\le \sqrt{6}l_i.
\end{aligned}
$$

Summējot šīs nevienādības visiem $i$, iegūstam $\frac{a+b+c}{l}\le \sqrt{6}$.

**(B)** Šādu attiecību var iegūt, piemēram, slēgtai lauztai līnijai, kas savieno punktus

$(0, 0, 0)$, $(1, 1, 1)$, $(2, 2, 0)$, $(3, 1, -1)$, $(2, 0, -2)$, $(1, -1, -1)$.


# <lo-sample/> LV.TST.1987.11.3

Dots, ka

$$
\frac{1}{1\cdot 2\cdot 3}+\frac{1}{4\cdot 5\cdot 6}+\cdots+\frac{1}{1984\cdot 1985\cdot 1986}=\frac{m}{n};
$$

kur $m$ un $n$ – naturāli skaitļi. Pierādīt, ka $m$ dalās ar $1987$.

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

Apzīmēsim $1987$ ar $p$ ($p$ ir pirmskaitlis). Aplūkosim dotajā summā locekļus, kas atrodas vienādā attālumā no summas galiem.

$$
\frac{1}{(n-2)(n-1)n}+\frac{1}{(p-n)(p-n+1)(p-n+2)}=
$$

$$
\frac{(p-n)(p-(n-1))(p-(n-2))+n(n-1)(n-2)}{n(n-1)(n-2)(p-n)(p-n+1)(p-n+2)}.
$$

Skaitītājā atverot iekavas, $n(n-1)(n-2)$ saīsinās; tātad skaitītājs dalās ar $p$. Šis $p$ nesaīsinās ar saucēju, jo $p$ ir pirmskaitlis, bet saucējā visi reizinātāji ir mazāki par $p$. Saskaitot $k$ šādas daļas, arī rezultātā skaitītājs dalās ar $p$, un reizinātājs $p$ nesaīsinās (jo kopsaucējā visi reizinātāji mazāki par $p$).


# <lo-sample/> LV.TST.1987.11.4

$M$ ir koordinātu plaknes punktu galīga kopa; visiem $M$ punktiem abas koordinātas ir veseli skaitļi. Vai vienmēr var nokrāsot daļu kopas $M$ punktu baltā, bet pārējos – sarkanā krāsā tā, lai uz katras taisnes, kas paralēla vienai no koordinātu asīm, balto un sarkano punktu skaits atšķirtos ne vairāk kā par $1$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Punktus tā var izkrāsot. Apgalvojumu pierāda ar matemātisko indukciju pēc punktu skaita $n$.


# <lo-sample/> LV.TST.1987.11.5

Katra regulāra piecstūra virsotnē ierakstīts vesels skaitlis tā, ka visu ierakstīto skaitļu summa ir pozitīva. Ja trijās pēc kārtas ņemtās virsotnēs ierakstīti skaitļi ir $x$, $y$ un $z$, turklāt $y<0$, tad šos skaitļus atļauts aizstāt attiecīgi ar $x+y$, $-y$, $y+z$. Šādas operācijas turpina, kamēr vēl ir kaut viens negatīvs skaitlis. Vai var gadīties, ka aprakstītais process nekad nebeidzas?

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

Apzīmēsim virsotnēs ierakstītos skaitļus ar $A$, $B$, $C$, $D$, $E$. Aplūkosim lielumu $S=(A-C)^2+(B-D)^2+(C-E)^2+(D-A)^2+(E-B)^2$.

Pārbaudām, ka operācijas rezultātā šis lielums samazinās. Tā kā $S$ ir vesels nenegatīvs skaitlis, tad tas nevar pamazināties bezgalīgi ilgi. Tātad apskatāmais process nevar turpināties bezgalīgi.
