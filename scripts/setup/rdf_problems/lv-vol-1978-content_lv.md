# <lo-sample/> LV.VOL.1978.8.1

Kādām sakarībām jāpastāv starp skaitļiem $a$ un $b$, lai vienādojumam

$$
\frac{x}{a}-\frac{1}{bx-ax}-\frac{b}{a^2x-abx}=\frac{2}{a-b}
$$

būtu reālas un dažādas saknes?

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

No dotā $a \ne b$, $a \ne 0$. Vienādojumu pārveido par

$$
x^2(a-b)-2ax+a-b=0.
$$

Lai saknes būtu reālas un dažādas, jābūt vēl $D>0$ jeb

$$
a^2-(a-b)^2>0 \Leftrightarrow b(2a-b)>0.
$$

Tas, ņemot vērā $a\ne b$, izpildās tad un tikai tad, kad vai nu $a>\frac{b}{2}>0$, vai arī $a<\frac{b}{2}<0$.


# <lo-sample/> LV.VOL.1978.8.2

Autobuss pienāk galapunktā $17.00$. Ja tā vidējo ātrumu izmainītu par $10$ km/h, tad autobusa pienākšanas laiks galapunktā mainītos par $1$ stundu vai par $1,5$ stundām. Cikos autobuss izbrauca no sākumpunkta?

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

Uzdevumā nav dots, vai izmaiņas par $1$ stundu atbilst ātruma palielināšanai vai samazināšanai. Apzīmējot ceļu ar $s$ km, bet ātrumu ar $v$ km/h, varam sastādīt divas sistēmas

$$
\begin{cases}
\frac{s}{v}-\frac{s}{v+10}=1,\\
\frac{s}{v-10}-\frac{s}{v}=1{,}5
\end{cases}
\quad \text{vai} \quad
\begin{cases}
\frac{s}{v-10}-\frac{s}{v}=1,\\
\frac{s}{v}-\frac{s}{v+10}=1{,}5
\end{cases}
$$

Dalot pirmo vienādojumu ar otro, iegūst attiecīgi

$$
\frac{(v-10)v}{(v+10)v}=\frac{1}{1{,}5}
\quad \text{un} \quad
\frac{(v+10)v}{(v-10)v}=\frac{1}{1{,}5}.
$$

Pirmajā gadījumā $v=50$, otrajā $v=-50$ (tas neder).

Tātad $s=300$ km un ceļā pavadītais laiks $t=\frac{300}{50}=6$ h. Tas nozīmē, ka autobuss izbrauca plkst. $11.00$.


# <lo-sample/> LV.VOL.1978.8.3

Caur punktu $O$ novilktas divas savstarpēji perpendikulāras taisnes $a$ un $b$, kuras savukārt krusto divas savstarpēji paralēlas taisnes tā, ka punkts $O$ atrodas starp paralēlajām taisnēm. Paralēlo taišņu nogriežņiem, kas atrodas starp perpendikulārajām taisnēm, konstruēti viduspunkti. Caur šiem viduspunktiem novilkta taisne $c$. Pierādīt, ka taisne $c$ iet caur punktu $O$. Vai uzdevuma apgalvojumu var pierādīt jebkuram divu krustisku taišņu $a$ un $b$ stāvoklim?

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

Pieņemsim, ka krustisko taisņu stāvoklis ir patvaļīgs. Divi radušies trijstūri ir homotētiski ar centru punktā $O$. Pie homotētijas malu viduspunkti pāriet par malu viduspunktiem. Bet punkti, kas pie homotētijas pāriet viens par otru, atrodas uz vienas taisnes ar homotētijas centru, t. i. ar $O$.


# <lo-sample/> LV.VOL.1978.8.4

Vienādsānu trapeces diagonāle ar garāko pamatu veido leņķi $\alpha$, bet ar sānu malu leņķi $\beta$. Ap šo trapeci apvilktās riņķa līnijas rādiuss ir $R$. Aprēķināt trapeces laukumu.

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

Trapeces diagonāles garums ir $BC=2\cdot R\sin(\alpha+\beta)$, viduslīnijas garums ir $2\cdot R\sin(\alpha+\beta)\cos\alpha$, augstums $2\cdot R\sin(\alpha+\beta)\sin\alpha$.

Tātad laukums ir $2R^2\sin^2(\alpha+\beta)\sin 2\alpha$.


# <lo-sample/> LV.VOL.1978.8.5

Uz rūtiņu papīra, kura rūtiņas malas garums ir $1$, uzzīmēta riņķa līnija, kas neiet caur nevienas rūtiņas virsotni. Tās centrs $O$ atrodas kādas rūtiņas virsotnē un rādiuss garāks nekā $2$. Sauksim rūtiņas virsotni par robežvirsotni, ja kaut viena no tai kaimiņos esošajām virsotnēm atrodas riņķa līnijas otrā pusē. Atrodiet starpību starp robežvirsotņu skaitu ārpus riņķa līnijas un robežvirsotņu skaitu tās iekšpusē.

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

Novelkam caur $O$ divas taisnes $45^{\circ}$ leņķī ar rūtiņu līnijām. Aplūkosim $4$ radušos leņķus. Katrā no tiem ārējos un iekšējos punktus var sadalīt pa pāriem tā, ka katram ārējam punktam atbilst iekšējais punkts. Pie taisņu krustpunktiem ar riņķa līniju ārpusē ir par vienu punktu vairāk. Tātad meklējamā starpība ir $4$.


# <lo-sample/> LV.VOL.1978.9.1

Apzīmēsim ar $x+y=a$, $xy=b$. Pierādīt šādu apgalvojumu: ja $n$ ir naturāls skaitlis, $n>1$, tad $x^n+y^n$ var izsacīt kā polinomu ar mainīgajiem $a$ un $b$ un veseliem koeficientiem. Piemēram, $x^2+y^2=a^2-2b$, $x^3+y^3=a^3-3ab$.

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

Apgalvojumu pierādīsim ar matemātisko indukciju.

Ja $n=1$, tad $x+y=a$; ja $n=2$, tad $x^2+y^2=a^2-2b$.

Pieņemsim, ka $x^k+y^k=F_k(a,b)$ un $x^{k+1}+y^{k+1}=F_{k+1}(a,b)$ ir polinomi no $a$ un $b$ ar veseliem koeficientiem.

Tad arī $x^{k+2}+y^{k+2}=a\cdot F_{k+1}(a,b)-b\cdot F_k(a,b)$ ir polinoms no $a$ un $b$ ar veseliem koeficientiem.


# <lo-sample/> LV.VOL.1978.9.2

Vai vairāk ir tādu sešciparu skaitļu, kurus var izsacīt kā divu trīsciparu skaitļu reizinājumu, vai tādu, kurus šādā veidā nevar izsacīt?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Trīsciparu skaitļu ir $900$, tāpēc divu trīsciparu skaitļu reizinājumu ir ne vairāk par

$$
\frac{900\cdot 899}{2}+900<\frac{900\cdot 900}{2}+900=405900.
$$

Bet sešciparu skaitļu ir $900\,000$. Tātad vairāk ir dotajā veidā neizsakāmu sešciparu skaitļu.


# <lo-sample/> LV.VOL.1978.9.3

Dots, ka $\lim\limits_{x\to\infty}\left(\sqrt{x^2+x+1}-kx-b\right)=0$, $k$ un $b$ -- reāli skaitļi. Aprēķināt $k$ un $b$.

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

$$
\sqrt{x^2+x+1}-kx-b=
\frac{\left[\sqrt{x^2+x+1}-(kx+b)\right]\cdot\left[\sqrt{x^2+x+1}+(kx+b)\right]}{\sqrt{x^2+x+1}+(kx+b)}=
$$

$$
=\frac{x^2+x+1-(kx+b)^2}{\sqrt{x^2+x+1}+(kx+b)}
=\frac{(1-k^2)x^2+x(1-2kb)+1-b^2}{\sqrt{x^2+x+1}+(kx+b)}
$$

$$
=\frac{(1-k^2)x+(1-2kb)+\frac{1-b^2}{x}}{\sqrt{1+\frac{1}{x}+\frac{1}{x^2}}+k+\frac{b}{x}}.
$$

Ja $x\to\infty$, tad saucējs tiecas uz $1+k$. Ja $1-k^2\ne 0$ un $1-2kb\ne 0$, tad skaitītāja robeža nav $0$ un arī daļas robeža nav $0$. Tātad $1-k^2=0$ un $1-2kb=0$. Tā kā $k>0$, tad $k=1$ un $b=\frac{1}{2}$.


# <lo-sample/> LV.VOL.1978.9.4

Plaknē no viena punkta iziet trīs stari, kas dala plakni trijos leņķos; katra leņķa lielums mazāks kā $180^{\circ}$. Katra leņķa iekšpusē dots pa punktam. Ar cirkuļa un lineāla palīdzību konstruēt trijstūri, kura katra mala iet caur vienu no dotajiem punktiem, bet katra virsotne atrodas uz viena no dotajiem stariem.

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

Iztēlojamies, ka dotie stari veido trijplakņu kakta attēlu, uz kura šķautnēm dots pa punktam. Tad mums ir jākonstruē šī kakta šķēlums ar plakni, kas iet caur dotajiem punktiem.


# <lo-sample/> LV.VOL.1978.9.5

No visiem četrstūriem ar dotajiem diagonāļu garumiem un doto leņķi starp diagonālēm atrast četrstūri ar vismazāko perimetru.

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

(Skat. 28.1. zīm.)

![](LV.VOL.1978.9.5A.png){ width=250px }

28.1. zīm.

Pieņemsim, ka $ABCD$ ir kaut kāds četrstūris ar dotiem diagonāļu garumiem un leņķa lielumu starp tām. Pārbīdīsim to par vektoru $\overline{BD}$ stāvoklī $A_1B_1C_1D_1$. Paralelograms $ACC_1A_1$ būs viens un tas pats visiem četrstūriem $ABCD$. Skaidrs, ka

$$
AB+BC+CD+DA=AB_1+B_1C_1+CB_1+B_1A_1\ge AC_1+CA_1.
$$

Pie tam vienādība pastāv tad un tikai tad, kad punkti $A$, $B_1$, $C_1$ un $C$, $B_1$, $A_1$ atrodas uz vienas taisnes, t.i., kad $ABCD$ ir paralelograms.


# <lo-sample/> LV.VOL.1978.10.1

Atrisināt vienādojumu $\sin 2x+\operatorname{tg} x=2$.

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

Apzīmējot $y=\operatorname{tg}x$, iegūstam vienādojumu
$$
y^3-2y^2+3y-2=0\ \text{jeb}\ (y-1)(y^2-y+2)=0.
$$
Tātad $\operatorname{tg}x=1$, $x=\dfrac{\pi}{4}+\pi n\,(n\in Z)$.


# <lo-sample/> LV.VOL.1978.10.2

Atrast funkciju $f(x)$, kas apmierina šādus nosacījumus:

**(A)** $f(x)$ ir definēta un nepārtraukta katrā skaitļu ass punktā;

**(B)** $f(0)=1$;

**(C)** $f(1)=0$.

Funkcija jādefinē ar formulu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Meklēsim funkciju formā $f(x)=A\sin(x+\varphi)$. Tas nodrošina **(A)** un **(B)** punktu izpildi. Ievietojot $x=1$, iegūstam $\varphi=-1$. Ievietojot $x=0$, iegūstam $A\sin(-1)=1$. Tātad meklējamā funkcija ir
$$
f(x)=-\frac{\sin(x-1)}{\sin 1}.
$$


# <lo-sample/> LV.VOL.1978.10.3

Taisnstūra piramīdas katras šķautnes garums ir $1$ m. Vai iespējams uz piramīdas virsmas atzīmēt četrus punktus tā, lai uz katru piramīdas punktu varētu aiziet no kāda no atzīmētajiem punktiem, ejot tikai pa piramīdas virsmu un veicot ne vairāk kā $0,5$ m?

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

Jā; ņemam $2$ virsotnes un atzīmējam viduspunktus tām četrām, kas iziet no šīm virsotnēm, bet nesavieno tās savā starpā. Jāatzīmē, ka riņķa līnija, kuras centrs ir regulāra trijstūra malas viduspunkts un kas iet caur šīs malas galapunktiem, iet caur abu citu malu galapunktiem.


# <lo-sample/> LV.VOL.1978.10.4

Izsacīt katru naturālu skaitli no $1$ līdz $20$ (ieskaitot) ar tieši sešu sešnieku palīdzību, izmantojot iekavas un četru aritmētisko darbību zīmes.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

$$
\begin{aligned}
1&=\frac{666}{666};&
2&=\frac{66}{66}+\frac{6}{6};&
3&=\frac{6}{6}+\frac{6}{6}+\frac{6}{6};&
4&=6-\frac{6+6}{6}+6-6;\\
5&=\frac{6+6+6+6+6}{6};&
6&=6+666\cdot(6-6);&
7&=6+\frac{6}{6}+6\cdot(6-6);&
8&=6+\frac{6+6}{6}+6-6;\\
9&=6+6-\frac{6+6+6}{6};&
10&=6+\frac{6+6+6+6}{6};&
11&=6+6-\frac{6}{6}+6-6.
\end{aligned}
$$

$$
\begin{aligned}
12&=6+6+66(6-6); \qquad&
13&=6+6+\frac{6}{6}+6-6; \qquad&
14&=6+6+\frac{6}{6}+\frac{6}{6};\\
15&=6+6+\frac{6+6+6}{6};&
16&=6+6+6-\frac{6+6}{6};&
17&=\frac{66}{6}+6+6-6;\\
18&=6+6+6+6(6-6);&
19&=\frac{66+6+6}{6}+6;&
20&=6+6+6+\frac{6+6}{6}.
\end{aligned}
$$


# <lo-sample/> LV.VOL.1978.10.5

No punktiem $A$ un $B$ dažādos laika momentos izbrauc viens otram pretī velosipēdists un motociklists. Viņi satiekas punktā $C$, tūlīt apgriežas un katrs brauc atpakaļ uz savu izejas punktu; nonākuši tur, viņi atkal tūlīt apgriežas un brauc viens otram pretī, kamēr satiekas punktā $D$, atkal tūlīt apgriežas utt. Zināms, ka $AC=5$ km, $CB=10$ km, $AD=6$ km, $DB=9$ km. Kādā attālumā no punkta $A$ notiks abu braucēju $1978$. satikšanās? Katra braucēja ātrums visu laiku ir nemainīgs.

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

Izmantojot kustības grafikus pierāda, ka satikšanās pārmaiņus notiek punktos $C$ un $D$. Tātad $1978.$ satikšanās notiks punktā $D$, t.i., $6$ km attālumā no punkta $A$.


# <lo-sample/> LV.VOL.1978.11.1

Trijstūra piramīdas $ABCD$ augstuma $AH$ pamats ir skaldnes $BCD$ augstumu krustpunkts. Pierādīt, ka arī citu piramīdas augstumu pamati ir attiecīgo skaldņu augstumu krustpunkti.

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

Izmantojot triju perpendikulu teorēmu, pierāda, ka piramīdas $ABCD$ pretējās šķautnes ir pa pāriem perpendikulāras. Pēc tam, atkal izmantojot triju perpendikulu teorēmu, pierāda, ka piramīdā, kurā pretējās šķautnes ir pa pāriem perpendikulāras, katrs piramīdas augstums iet caur pretējās skaldnes augstumu krustpunktu.


# <lo-sample/> LV.VOL.1978.11.2

Atrisināt vienādojumu
$$
\sin 4x \sin x-\sin 3x \sin 2x=\frac{1}{2}\cos 3x+\sqrt{1-\cos x}.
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

Pārejot no reizinājumiem uz summām, iegūstam

$$
-\frac{1}{2}\cos x=\sqrt{1-\cos x}.
$$

Tātad jābūt $\cos x<0$. Kāpinot kvadrātā un risinot kvadrātvienādojumu, dabū $\cos x=-2\pm\sqrt{8}$. Abas šīs saknes neder, jo viena ir pozitīva, bet otra mazāka par $-1$.

Tātad vienādojumam nav atrisinājumu.


# <lo-sample/> LV.VOL.1978.11.3

Atrisināt naturālos skaitļos vienādojumu $3\cdot 2^x+1=y^2$.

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

$y$ ir nepāru skaitlis, $y=2z+1$. No šejienes $3\cdot 2^{x-2}=z(z+1)$. Tātad $x\geq 2$ un skaitļi $z$ un $z+1$ ir savstarpēji pirmskaitļi. Skaitli $3\cdot 2^{x-2}$ var sadalīt divu savstarpēju pirmskaitļu reizinājumā četros veidos:

**(A)** $z=1,\quad 3\cdot 2^{x-2}=z+1;$ tad $3\cdot 2^{x-2}=2$, bet $2$ ar $3$ nedalās;

**(B)** $z=3,\quad 2^{x-2}=z+1;$ tad $x=4,\ y=7$;

**(C)** $z=2^{x-2},\quad 3=z+1;$ tad $x=3,\ y=5$;

**(D)** $z+1=1,\quad z=3\cdot 2^{x-2};$ tad $z=0=3\cdot 2^{x-2}$, bet tas nav iespējams.

Tātad atrisinājumi ir $(x,y)=(4,7)$ un $(x,y)=(3,5)$.


# <lo-sample/> LV.VOL.1978.11.4

Uz regulāra trijstūra $ABC$ malas $AB$ kā uz diametra konstruēta pusriņķa līnija ārpus trijstūra. Punkti $D$ un $E$ atrodas uz šīs riņķa līnijas un dala to trīs vienādos lokos. Pierādīt, ka nogriežņi $CD$ un $CE$ sadala malu $AB$ trijos vienāda garuma nogriežņos.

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

(Skat. 28.2. zīm.)

![](LV.VOL.1978.11.4A.png){ width=150px }

28.2. zīm.

Apzīmējam $AB=a$. Novelkam $CO \perp AB$ un $DK \perp AB$. Tad $AK = AD \cos \angle KAD$. Tā kā loki $AD$, $DE$, $EB$ ir vienādi, tad katrs no tiem ir $60^{\circ}$ liels, tāpēc $AD=\frac{a}{2}$, $\angle KAD=60^{\circ}$ un $AK=\frac{a}{4}$. Savukārt

$$
KD=AD\sin 60^{\circ}=\frac{a\sqrt{3}}{4}, \qquad CO=\frac{a\sqrt{3}}{2},
$$

tātad $\frac{CO}{KD}=2$ un no trijstūru līdzības $\frac{OM}{KM}=2$.

Tātad $OM+KM=OK=OA-AK=\frac{a}{4}$. No šejienes $KM=\frac{a}{12}$, $OM=\frac{a}{6}$ un

$$
AM=AK+KM=\frac{a}{3}.
$$

Līdzīgi iegūst, ka arī otrs no nogriežņiem $CD$ un $CE$ sadala malu $AB$ tā, ka tā tiek sadalīta trijos vienāda garuma nogriežņos.


# <lo-sample/> LV.VOL.1978.11.5

Dotas $6$ pēc ārējā izskata vienādas monētas. Zināms, ka starp tām nav divu monētu ar vienādu svaru. Jūsu rīcībā ir sviras svari bez atsvariem. Uz katra svaru kausa var uzlikt vienu vai vairākas monētas un ar vienu svēršanu noskaidrot, kurš kauss smagāks. Kāds ir vismazākais svēršanu skaits, ar kuru noteikti pietiek, lai sakārtotu visas monētas svaru pieaugšanas kārtībā?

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

Mazākais iespējamais svēršanu skaits ir $10$.

**(A)** Pierādīsim, ka ar $10$ svēršanām uzdevums ir atrisināms.

*Lemma.* Ja piecas monētas jau ir sakārtotas svaru augšanas kārtībā, tad sestās monētas vietu šajā virknē var atrast ar trim svēršanām.

Pieņemsim, ka $A<B<C<D<E$.

Ar pirmo svēršanu salīdzinām $F$ ar $C$. Ja $F<C$, tad, salīdzinot $F$ ar $A$ un $B$, $F$ vieta ir atrasta. Otrajā gadījumā rīkojamies līdzīgi.

Ar trim svēršanām iegūstam situāciju $A<B$, $C<D$, $B<D$.

Salīdzinām $E$ ar $B$.

Ja $E<B$, tad salīdzinām $E$ ar $A$. Tagad mums ir zināma četru monētu $A,E,B,D$ svaru kārtība un bez tam zināms, ka $C<D$. Ar pēdējām divām svēršanām nosakām $C$ vietu šajā virknē.

Gadījumu $B<E$ aplūko līdzīgi.

**(B)** Pierādīsim, ka ar $9$ svēršanām nepietiek. Sešas monētas var tikt izvietotas $6! = 720$ veidos, bet ar $9$ svēršanām iespējami tikai $2^9 = 512$ dažādi varianti; tātad nebūs iespējams atšķirt visus $720$ dažādos variantus.


# <lo-sample/> LV.TST.1978.8_9.1

Trijstūra $ABC$ malu garumi ir $a$, $b$, $c$, turklāt $a\leq b\leq c$. Trijstūra laukums ir $1$. Pierādīt, ka $b\geq \sqrt{2}$.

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

Apzīmēsim leņķa lielumu starp malām $a$ un $b$ ar $\gamma$. Tad

$$
S_{ABC}=\frac{1}{2}ab\sin\gamma.
$$

Tātad

$$
ab=\frac{2S_{ABC}}{\sin\gamma}\geq 2.
$$

Tā kā $a\leq b$, tad $b^2\geq ab\geq 2$ un $b\geq\sqrt{2}$.


# <lo-sample/> LV.TST.1978.8_9.2

Skaitļi $a$, $b$, $c$ ir pozitīvi un mazāki par $1$. Pierādīt, ka vismaz viens no skaitļiem $a(1-b)$, $b(1-c)$, $c(1-a)$ nepārsniedz $0,25$.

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

No nevienādības $x(1-x)\leq\frac{1}{4}$ seko, ka

$$
a(1-b)b(1-c)c(1-a)=a(1-a)b(1-b)c(1-c)\leq\left(\frac{1}{4}\right)^3.
$$

Tātad vismaz viena no dotajām izteiksmēm nepārsniedz $\frac{1}{4}$.


# <lo-sample/> LV.TST.1978.8_9.3

Atrisināt naturālos skaitļos vienādojumu $x^2+8z=2y^2+3$.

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

Redzams, ka $x$ ir nepāru skaitlis. Ievietojot $x=2k+1$, iegūstam

$$
4k(k+1)+8z=2y^2+2.
$$

Iespējami divi gadījumi.

**(A)** $y$ -- pāru skaitlis, $y=2n$. Iegūstam

$$
4k(k+1)+8z=8n^2+2.
$$

Kreisā puse dalās ar $4$, labā nē. Tātad šajā gadījumā atrisinājumu nav.

**(B)** $y$ -- nepāru skaitlis, $y=2n+1$. Iegūstam

$$
4k(k+1)+8z=8(n^2+n)+4.
$$

Vienādības kreisā puse dalās ar $8$, bet labā nedalās. Tātad arī šajā gadījumā vienādojumam atrisinājumu nav.


# <lo-sample/> LV.TST.1978.8_9.4

Definēsim jaunu aritmētisku operāciju $*$ (zvaigznīte): $a*b=1-\frac{a}{b}$ ($b\ne 0$). Piemēram, $1*2=\frac{1}{2}$, $4*4=0$, utt. Izmantojot tikai operāciju $*$, izsacīt $a+b$, $a-b$, $a\cdot b$, $\frac{a}{b}$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pakāpeniski izsakām:

**(A)** $0=a*a$;

**(B)** $1=0*a=(a*a)*a$;

**(C)** $1-x=x*1=x*((x*x)*x)$;

**(D)** $\frac{a}{b}=1-\left(1-\frac{a}{b}\right)=1-a*b$ izmantojam **(C)**;

**(E)** $\frac{1}{b}=\frac{1}{b}$ izmantojam **(B)** un **(D)**;

**(F)** $a\cdot b=\frac{a}{\frac{1}{b}}$ izmantojam **(E)** un **(D)**;

**(G)** $a-b=\frac{a-b}{a}\cdot a=\left(1-\frac{b}{a}\right)\cdot a=(b*a)\cdot a$ izmantojam **(F)**;

**(H)** $-b=0-b$ izmantojam **(A)** un **(G)**;

**(I)** $a+b=a-(-b)$ izmantojam **(H)** un **(G)**.

Uzdevums atrisināts.


# <lo-sample/> LV.TST.1978.8_9.5

Uz rūtiņu papīra uzzīmēts taisnstūris ar izmēriem $2\cdot 6$ rūtiņas. Vai var izkrāsot rūtiņu mezglu punktus, kas atrodas taisnstūra iekšpusē un uz tā kontūra (tādu punktu ir $21$), divās krāsās tā, lai katrs mezglu punkts būtu izkrāsots vienā krāsā un nekādi četri punkti, kas nokrāsoti vienā krāsā, nebūtu taisnstūra virsotnes, kura malas paralēlas rūtiņu līnijām?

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

Nē, nevar. Aplūkosim $7$ kolonas, kas katra sastāv no $3$ nokrāsotiem punktiem. Apzīmēsim krāsas ar $a$ un $b$. Iespējami divi gadījumi.

**(A)** Kādā kolonā visi burti ir vienādi (piemēram, $a$). Ja kādā citā kolonā ir divi burti $a$, tad atradīsies prasītais taisnstūris. Bet tad var būt tikai četras dažādas kolonas: $abb$, $bab$, $bba$, $bbb$. Tātad vismaz $2$ no $6$ atlikušajām kolonām būs vienādas un tajās būs divi vienādi burti. Tie arī veidos prasīto taisnstūri.

**(B)** Nevienā kolonā visi burti nav vienādi. Tad var būt tikai $6$ dažādas kolonas, tātad vismaz $2$ kolonas ir vienādas. Katrā no tām būs divi vienādi burti; tie arī veidos prasīto taisnstūri.


# <lo-sample/> LV.TST.1978.10.1

Četrstūri $ABCD$ malu $AB$ un $CD$ pagarinājumu krustpunkts ir $M$, bet diagonāļu $AC$ un $BD$ viduspunkti ir $E$ un $F$. Pierādīt, ka punkti $M$, $E$ un $F$ neatrodas uz vienas taisnes.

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

Uzdevuma atrisinājums izmanto vektoru pseidoskalārā reizinājuma jēdzienu.

$$
\overline{a}\circ\overline{b}=|\overline{a}|\,|\overline{b}|\sin(\overline{a},\overline{b}).
$$

Trijstūra $ABC$ laukums ir $\frac{1}{2}\overline{AB}\circ\overline{AC}$. Trīs punkti $A$, $B$, $C$ atrodas uz vienas taisnes tad un tikai tad, kad $\overline{AB}\circ\overline{AC}=0$.

Izmantojot vektorus, pierāda, ka trijstūra $MFE$ laukums ir $\frac{1}{4}$ no četrstūra $ABCD$ laukuma, un tātad nav vienāds ar $0$.


# <lo-sample/> LV.TST.1978.10.2

Vai eksistē tāds polinoms ar diviem mainīgajiem $P(x,y)$, ka vienlaikus ir spēkā divas īpašības:

**(A)** visiem reāliem skaitļiem $x$ un $y$ izpildās nevienādība $P(x,y)>0$,

**(B)** ja $a$ -- pozitīvs skaitlis, tad eksistē tādi reāli $x$ un $y$, ka $P(x,y)=a$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, eksistē. Tāds, piemēram, ir polinoms $P(x,y)=x^2+(xy-1)^2$.

Tā kā dotais polinoms ir divu kvadrātu summa, tad tas ir nenegatīvs un vērtību $0$ var pieņemt tikai tad, ja $x=0$ un $xy-1=0$, bet abas šīs vienādības reizē nevar pastāvēt. Tātad visas $P(x,y)$ vērtības ir pozitīvas.

No otras puses, ja $\varepsilon>0$ -- patvaļīgs pozitīvs skaitlis, tad, ņemot $x=\sqrt{\varepsilon}$ un $y=\frac{1}{\sqrt{\varepsilon}}$, iegūstam $P(x,y)=\varepsilon$; tātad šis polinoms pieņem visas pozitīvas vērtības.


# <lo-sample/> LV.TST.1978.10.3

Atrast pēc iespējas lielāku naturālu skaitli $n$ ar šādu īpašību: naturālos skaitļus no $1$ līdz $n$ ieskaitot var sadalīt $2$ grupās tā, ka neviena grupa nesatur aritmētisku progresiju ar četriem locekļiem.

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

Lielākais šāds skaitlis ir $34$. Lūk, kā to var izdarīt:

1. grupa: $1$, $2$, $4$, $5$, $6$, $10$, $12$, $13$, $15$, $16$, $17$, $21$, $23$, $24$, $26$, $27$, $28$, $32$.

2. grupa: $3$, $7$, $8$, $9$, $11$, $14$, $18$, $19$, $20$, $22$, $25$, $29$, $30$, $31$, $33$, $34$.

Rezultāts iegūts ar datoru palīdzību, un tam nav teorētiska izskaidrojuma.


# <lo-sample/> LV.TST.1978.10.4

Virkni $(a_n)$ definē ar formulu

$$
a_n=\frac{1}{5^1}+\frac{1}{5^8}+\frac{1}{5^{27}}+\cdots+\frac{1}{5^{n^3}}.
$$

Pierādīt, ka virknei $(a_n)$ eksistē robeža, un šī robeža ir iracionāls skaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierakstīsim virknes elementus piecinieku skaitīšanas sistēmā:

$a_1=0{,}1$

$a_2=0{,}10000001$

$a_3=0{,}100000010000000000000000001$ utt.

Skaidrs, ka virknes robeža ir $5$-nieku daļa, kur aiz komata nulles ir visās vietās, izņemot $1.$, $8.$, $27.$, $\ldots$, $n^3$, $\ldots$ vietās. Šāda nuļļu un vieninieku virkne ir neperiodiska, tātad tā izsaka iracionālu skaitli.


# <lo-sample/> LV.TST.1978.10.5

Atrast visus naturālos skaitļus, kurus nevar izsacīt kā dažu (vairāk kā viena) pēc kārtas ņemtu naturālu skaitļu summu.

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

Pieņemsim, ka

$$
N=a+(a+1)+\cdots+b=\frac{b(b+1)}{2}-\frac{(a-1)a}{2}=\frac{(b-a+1)(b+a)}{2}.
$$

Tā kā $b\ne a$, tad $b-a+1>1$ un $b+a>1$. Viens no šiem skaitļiem ir pāra, otrs -- nepāra skaitlis. Skaitli $2N$ izteiksim formā $A\cdot 2^n$, kur $A$ -- nepāra skaitlis. Iegūstam vienādību

$$
(b-a+1)(b+a)=A\cdot 2^n.
$$

Ja $A=1$, tad $b-a+1$ kā mazākajam no reizinātājiem jābūt nepāra skaitlim, bet tad $b-a+1=1$, $b=a$, un uzdevuma prasība nav izpildāma.

Ja $A>1$, tad parādīsim, kā atrast prasītos skaitļus $a$ un $b$.

Ja $A>2^n$, tad meklēsim tādus $a$ un $b$, ka $b-a+1=2^n$, $b+a=A$; iznāk

$$
a=\frac{A-2^n+1}{2},\quad b=\frac{A+2^n-1}{2}.
$$

Ja $A<2^n$, tad meklēsim tādus $a$ un $b$, ka $b-a+1=A$, $b+a=2^n$; iznāk

$$
a=\frac{-A+2^n+1}{2},\quad b=\frac{A+2^n-1}{2}.
$$

Tātad uzdevuma prasība ir izpildāma visiem skaitļiem, kas nav divnieka pakāpes. Meklētie skaitļi ir divnieka pakāpes.


# <lo-sample/> LV.TST.1978.11.1

Dots, ka $x_1+x_2+\cdots+x_k=0$, $m$ un $M$ -- mazākais un lielākais no skaitļiem $x_1,x_2,\ldots,x_k$. Pierādīt, ka

$$
x_1^2+x_2^2+\cdots+x_k^2\le -k\cdot m\cdot M.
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

Ievērosim, ka

$$
\begin{aligned}
&\left(x_1-\frac{m+M}{2}\right)^2+\left(x_2-\frac{m+M}{2}\right)^2+\cdots+\left(x_k-\frac{m+M}{2}\right)^2=\\
&x_1^2-(m+M)x_1+\left(\frac{m+M}{2}\right)^2+x_2^2-(m+M)x_2+\left(\frac{m+M}{2}\right)^2+\cdots\\
&+x_k^2-(m+M)x_k+\left(\frac{m+M}{2}\right)^2=\\
&\left(x_1^2+x_2^2+\cdots+x_k^2\right)+k\cdot\left(\frac{m+M}{2}\right)^2.
\end{aligned}
$$

Tātad

$$
x_1^2+\cdots+x_k^2=\left(x_1-\frac{m+M}{2}\right)^2+\left(x_2-\frac{m+M}{2}\right)^2+\cdots+\left(x_k-\frac{m+M}{2}\right)^2-k\left(\frac{m+M}{2}\right)^2\le
$$

$$
k\left(\frac{m-M}{2}\right)^2-k\cdot\left(\frac{m+M}{2}\right)^2=-kmM.
$$

Pēdējā nevienādība iegūta šādi: ievērojam, ka $x_i$ mainās intervālā $[m,M]$, tāpēc $\left(x_i-\frac{m+M}{2}\right)^2$ pieņem lielāko vērtību intervāla galapunktos, t.i., kad $x_i=m$ vai $x_i=M$; šī vērtība iznāk $\left(\frac{m-M}{2}\right)^2$.


# <lo-sample/> LV.TST.1978.11.2

Kādam izliektam daudzskaldnim piemīt šāda īpašība: tā iekšpusē atrodas tāds punkts $O$, ka jebkura plakne, kas iet caur $O$, dala daudzskaldni divās vienlielās daļās. Pierādīt, ka $O$ ir daudzskaldņa simetrijas centrs.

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

Jāaplūko trijstūra piramīdas ar virsotni punktā $O$, kas veidojas, šķeļot doto daudzskaldni ar plaknēm, kas iet caur punktu $O$. Leņķiem pie virsotnes $O$ jābūt tik maziem, ka šķēlumā veidojas trijstūra piramīda.


# <lo-sample/> LV.TST.1978.11.3

Parkā ir $4$ taisni celiņi. Nekādi $2$ no tiem nav paralēli un nekādi $3$ neiet caur vienu punktu. Pa katru celiņu ar konstantu ātrumu iet gājējs. Ir zināms, ka $1.$ gājējs satiekas ar $2.$, $3.$ un $4.$ gājēju, $2.$ gājējs satiekas ar $3.$ un $4.$ gājēju. Pierādīt, ka arī $3.$ gājējs satiekas ar ceturto.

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

Aplūkojam $3$-dimensionālu koordinātu sistēmu $Oxyt$, kur $x$, $y$ -- plaknes koordinātes, bet $t$ -- laiks. Šajā koordinātu sistēmā katra gājēja ceļu attēlo taisne. Starp $4$ taisnēm nav paralēlu. Apzīmēsim tās ar $l_1,l_2,l_3,l_4$. Faktu, ka $2$ gājēji sastopas, ģeometriski varam izsacīt ar to, ka attiecīgas taisnes krustojas. Tātad nekādas $3$ taisnes neiet caur $1$ punktu. Pēc dotā $l_1,l_2$ un $l_3$ pa pāriem krustojas. Tās nosaka plakni $Q$. Taisne $l_4$ krusto taisnes $l_1$ un $l_2$, pie tam atšķirīgos punktos, tātad $l_4$ pieder plaknei $Q$. Bet tas nozīmē, ka taisne $l_4$ krusto arī taisni $l_3$, respektīvi, $4.$ un $3.$ gājēji sastopas.


# <lo-sample/> LV.TST.1978.11.4

$p$ ir pirmskaitlis, $p>5$. Pierādīt, ka bezgalīgā decimāldaļā $\frac{1}{p}$ perioda ciparu summa dalās ar $9$.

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

Pierādīsim vispirms, ka, pārveidojot bezgalīgā periodiskā decimāldaļā, periods rodas tūlīt aiz komata. Atceroties, kā notiek dalīšana, redzam, ka pietiek pierādīt, ka kādreiz radīsies atlikums $1$, jeb, citiem vārdiem, ka eksistē tāds naturāls skaitlis $n$, ka $10^n-1$ dalās ar $p$. Tas seko no MFT, jo $10^{p-1}-1$ dalās ar $p$.

Ja perioda garums ir $n$, tad periodu veidojošais skaitlis ir

$$
\frac{10^n-1}{p}.
$$

Tā kā $10^n-1$ dalās ar $9$ un $p$ ir savstarpējs pirmskaitlis ar $9$, tad $\frac{10^n-1}{p}$ dalās ar $9$. Skaitļa atlikums, dalot ar $9$, sakrīt ar tā ciparu summas atlikumu, dalot ar $9$, tātad perioda ciparu summa dalās ar $9$.


# <lo-sample/> LV.TST.1978.11.5

Atrast pēc iespējas lielāku naturālu skaitli $n$ ar šādu īpašību: naturālos skaitļus no $1$ līdz $n$ ieskaitot var sadalīt $2$ grupās tā, ka neviena grupa nesatur aritmētisku progresiju ar četriem locekļiem.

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

Lielākais šāds skaitlis ir $34$. Lūk, kā to var izdarīt:

1. grupa: $1, 2, 4, 5, 6, 10, 12, 13, 15, 16, 17, 21, 23, 24, 26, 27, 28, 32$.

2. grupa: $3, 7, 8, 9, 11, 14, 18, 19, 20, 22, 25, 29, 30, 31, 33, 34$.

Rezultāts iegūts ar datoru palīdzību, un tam nav teorētiska izskaidrojuma.
