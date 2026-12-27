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
