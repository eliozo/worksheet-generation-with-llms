# <lo-sample/> LV.NOL.1976.8.1

Šaha meistars spēlēja simultantspēli pie vairākiem galdiņiem. Pirmajās divās stundās viņš uzvarēja $60\%$ no visiem dalībniekiem, bet divas partijas zaudēja. Nākamo divu stundu laikā meistars spēli pabeidza. $40\%$ no atlikušajiem dalībniekiem viņš uzvarēja, piecas partijas beidzās neizšķirti un vienu zaudēja. Ar cik dalībniekiem meistars spēlēja?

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

Dalībnieku skaitu simultantspēlē apzīmēsim ar $n$.

Tad pirmajās $2$ stundās meistars spēlēja ar $0{,}6\cdot n+2$ dalībniekiem. Atlika $0{,}4\cdot n-2$ dalībnieki. Nākošajās $2$ stundās viņš spēlēja ar $0{,}4\cdot n-2$ dalībniekiem. Iegūstam vienādojumu

$$
0{,}6\cdot n+2+0{,}4\cdot(0{,}4\cdot n-2)+6=n \quad \Leftrightarrow
$$

$$
0{,}24\cdot n=7{,}2 \quad \Leftrightarrow \quad n=30.
$$

Tātad simultantspēlē piedalījās $30$ dalībnieki.


# <lo-sample/> LV.NOL.1976.8.2

Atrast visus divciparu skaitļus, kuru summa ar skaitli, kas pierakstīts ar tiem pašiem cipariem otrādā kārtībā, ir naturāla skaitļa kvadrāts.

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

Apzīmēsim meklējamo skaitli ar $\overline{ab}$. Tad

$$
\overline{ab}+\overline{ba}=(10a+b)+(10b+a)=11(a+b)=n^2.
$$

Tas nozīmē, ka $n$ dalās ar $11$; tāpēc $11(a+b)$ dalās ar $121$. Tas nozīmē, ka $a+b$ dalās ar $11$. Tā kā $a$ un $b$ ir cipari, tad $a+b=11$. Visi šādi skaitļi der, jo rezultātā iegūstam skaitli $121=11^2$.

Atbilde: $29$, $38$, $47$, $56$, $65$, $74$, $83$, $92$.


# <lo-sample/> LV.NOL.1976.8.3

Skaitļi $a^2$, $b^2$, $c^2$ veido aritmētisku progresiju, kuras diference nav $0$. Pierādīt, ka skaitļi $\frac{1}{c+b}$, $\frac{1}{c+a}$, $\frac{1}{a+b}$ arī veido aritmētisku progresiju.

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

Izmantojot ekvivalentus pārveidojumus pierādām, ka no vienādības

$$
a^2+c^2=2b^2
$$

seko vienādība

$$
\frac{1}{c+b}+\frac{1}{a+b}=2\cdot\frac{1}{c+a}.
$$


# <lo-sample/> LV.NOL.1976.8.4

Vienādsānu trapeces pamata mala ir $a$, bet diagonāle veido ar pamata malu leņķi $\alpha$ un ar sānu malu leņķi $\beta$. Aprēķināt pārējo trapeces malu garumus.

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

Skat. 26.1. zīmējumu.

![](LV.NOL.1976.8.4A.png){ width=250px }

26.1.

Ja $\angle BAC=\beta$, tad no sinusu teorēmas trijstūrim $\triangle ABC$ seko, ka

$$
\frac{a}{\sin \angle ACB}=\frac{c}{\sin \angle CAB}\quad \Rightarrow
$$

$$
\frac{a}{\sin(180^{\circ}-\alpha-(\alpha+\beta))}=\frac{c}{\sin\alpha}\quad \Rightarrow
$$

$$
c=\frac{a\sin\alpha}{\sin(2\alpha+\beta)}.
$$

Pielietojot sinusu teorēmu trijstūrim $ADC$, atrodam, ka $b=\frac{a\sin\beta}{\sin(2\alpha+\beta)}$.

Otrajā gadījumā, ja $\angle ACB=\beta$ analoģiski iegūstam

$$
c=\frac{a\sin\alpha}{\sin\beta},\quad b=\frac{a\sin(2\alpha+\beta)}{\sin\beta}.
$$


# <lo-sample/> LV.NOL.1976.8.5

Ap regulāru trijstūri $ABC$ apvilkta riņķa līnija ar rādiusu $R$. Cita riņķa līnija ar centru punktā $O_1$ pieskaras trijstūra malām $AB$ un $BC$ un apvilktajai riņķa līnijai. Atrast attālumu $O_1A$. Noskaidrot, vai $O_1$ atrodas trijstūrī $ABC$ vai ārpus tā.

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

Caur abu riņķa līniju pieskaršanās punktu $D$ velkam pieskari, kas atšķeļ no leņķa $\angle ABC$ regulāru trijstūri $A_1BC_1$ (skat. 26.2. zīm.).

![](LV.NOL.1976.8.5A.png){ width=250px }

26.2. zīm.

Regulārā trijstūra $A_1BC_1$ augstums $BD$ ir vienāds ar $2R$; $O_1$ ir šā trijstūra centrs, tāpēc $O_1D=\frac{2R}{3}$. $DF=\frac{R}{2}$ (pamatojiet šo vienādību!).

Taisnleņķa trijstūrī $AFD$ leņķis $\angle DAF=30^{\circ}$; tātad $AF=\frac{R\sqrt{3}}{2}$.

$$
O_1F=O_1D-DF=\frac{R}{6},\quad AO_1=\sqrt{AF^2+O_1F^2}=\frac{R\sqrt{7}}{3}.
$$

Punkts $O_1$ atrodas trijstūra $ABC$ iekšpusē, jo $O_1D>FD$.


# <lo-sample/> LV.NOL.1976.9.1

Atrisināt nevienādību

$$
\sqrt{\frac{(x^2-3x-4)^2}{x^2-8x+16}}-3>0.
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

Doto nevienādību pārveidojam formā

$$
\frac{|x^2-3x-4|}{|x-4|}>3\quad \Leftrightarrow \quad |x^2-3x-4|>3|x-4|,\ x\ne4.
$$

Risinām to ar intervālu metodi.

$1)$

$$
\begin{cases}
x\le -1,\\
x^2-3x-4>-3x+12
\end{cases}
\quad \Leftrightarrow \quad
\begin{cases}
x\le -1,\\
x^2>16.
\end{cases}
$$

$x \in (-\infty; -4).$

$$
2)\ \begin{cases}
-1 < x < 4,\\
-x^2 + 3x + 4 > -3x + 12
\end{cases}
\Longleftrightarrow
\begin{cases}
-1 < x < 4,\\
x^2 - 6x + 8 < 0.
\end{cases}
$$

$x \in (2; 4).$

$$
3)\ \begin{cases}
x > 4,\\
x^2 - 3x - 4 > -3x + 12
\end{cases}
\Longleftrightarrow
\begin{cases}
x > 4,\\
x^2 - 16 > 0.
\end{cases}
$$

$x \in (4; \infty).$

Atbilde: $x \in (-\infty; -4) \cup (2; 4) \cup (4; \infty).$


# <lo-sample/> LV.NOL.1976.9.2

Dota skaitļu virkne $1, 9, 7, 6, 3, \ldots$, kurā katrs nākamais elements, sākot ar piekto, ir vienāds ar iepriekšējo četru elementu summas pēdējo ciparu. Vai ir iespējams, ka četri cits citam sekojoši virknes elementi ir $1, 8, 7, 6$? Apgalvojumu pamatot.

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

Uzrakstīsim doto skaitļu virkni pēc moduļa $2$:

$$
1,\ 1,\ 1,\ 0,\ 1,\ 1,\ 1,\ 1,\ 0,\ 1,\ 1,\ 1,\ 1,\ \ldots
$$

Tā ir periodiska, ar perioda garumu $5$.

Skaitļu virknē pēc kārta nevar būt uzrakstīti cipari $1,\ 8,\ 7,\ 6$, jo pēc moduļa $2$ tie veido fragmentu $1,\ 0,\ 1,\ 0$, kāds dotajā virknē nav sastopams.


# <lo-sample/> LV.NOL.1976.9.3

Riņķa līnijā ievilkta horda $AB$ un tās galapunktos novilktas pieskares $AC$ un $BC$. No patvaļīga riņķa līnijas punkta $P$ vilkti perpendikuli pret hordu un pieskarēm: $PD$, $PE$, $PF$. Pierādīt, ka $PD^2=PE\cdot PF$.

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

Skat. 26.3. zīm.

![](LV.NOL.1976.9.3A.png){ width=200px }

26.3. zīm.

No ievilkto leņķu un leņķa starp hordu un pieskari īpašībām seko vienādība

$$
\angle EAP = \frac{1}{2}\overset{\frown}{AP} = \angle PBD.
$$

No šejienes seko taisnleņķa trijstūru $PEA$ un $PDB$ līdzība. Tātad

$$
\frac{PE}{PD} = \frac{PA}{PB}.
$$

Analoģiski pierāda vienādību

$$
\frac{PF}{PD} = \frac{PB}{PA}.
$$

Sareizinot šīs vienādības iegūstam

$$
\frac{PE\cdot PF}{PD^2}=1 \Rightarrow PD^2=PE\cdot PF.
$$


# <lo-sample/> LV.NOL.1976.9.4

Izmantojot tikai lineālu, sadalīt doto trapeci divās daļās, kuru laukumi ir vienādi.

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

Skat. 26.4. zīm.

![](LV.NOL.1976.9.4A.png){ width=200px }

26.4. zīm.

Konstrukcijas gaita ir sekojoša.

Atrodam taisņu $AB$ un $DC$ krustpunktu $X$.

Atrodam nogriežņu $AC$ un $BD$ krustpunktu $O$.

Taisne $OX$ dala trapeces $ABCD$ laukumu uz pusēm.

Pierādījums. No trijstūru līdzībām

$$
\triangle AOY \approx \triangle ZOC,\quad \triangle BOC \approx \triangle DOA,\quad \triangle ZOB \approx \triangle YOD
$$

seko, ka

$$
\frac{AY}{ZC}=\frac{AO}{OC}=\frac{DO}{BO}=\frac{YD}{BZ}.
$$

No trijstūru līdzībām

$$
\triangle XAY \approx \triangle XBZ,\quad \triangle XYD \approx \triangle XZC
$$

seko, ka

$$
\frac{AY}{BZ}=\frac{XY}{XZ}=\frac{YD}{ZC}.
$$

Sareizinot iegūtās vienādības, iegūstam $AY^2=YD^2 \Rightarrow AY=YD$.

Līdzīgi pierāda, ka $BZ=ZC$.

Tātad trapecēm $ABZY$ un $YZCD$ ir vienādi augstumi un vienādas pamatu malas; līdz ar to trapeču laukumi ir vienādi.


# <lo-sample/> LV.NOL.1976.9.5

Dots taisnstūris, kura malas ir $11$ m un $17$ m. Taisnstūra centrā tup pele, bet vienā virsotnē -- kaķis. Kaķis var skriet tikai pa taisnstūra malām, bet pele -- pa malām un diagonālēm. Kaķa ātrums ir $10$ reizes lielāks par peles ātrumu. Gan kaķis, gan pele var mainīt kustības virzienu tikai taisnstūra virsotnēs vai centrā. Viņi abi sāk skriet reizē un skrien bez apstāšanās. Kaķis vienmēr zina, kur atrodas pele, bet pele nekad nezina, ko dara un kur atrodas kaķis. Vai pele var paglābties no kaķa?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Dotā taisnstūra diagonāle $\sqrt{410}$ nav samērojama ar taisnstūra malām, bet kaķa un peles ātrumi ir samērojami. Tādēļ pele var paglābties no kaķa, ja tā skries tikai pa diagonālēm.


# <lo-sample/> LV.NOL.1976.10.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
\left(x+y^2+y\sqrt{x}\right)\sqrt{x+y^2}=65,\\
\left(x+y^2-y\sqrt{x}\right)\sqrt{x+y^2}=185.
\end{cases}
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

Sasummējot dotos vienādojumus, iegūstam

$$
\left(\sqrt{x+y^2}\right)^3=125 \Rightarrow x+y^2=25 \text{ un } y\sqrt{x}=-12.
$$

No šejienes iegūstam atrisinājumus: $\{(16,-3),(9,-4)\}$.


# <lo-sample/> LV.NOL.1976.10.2

Noskaidrot, ar kādām $a$ vērtībām vienādojumam

$$
\sin^6 x+\cos^6 x=a\left(\sin^4 x+\cos^4 x\right)
$$

eksistē atrisinājums, un atrast šo atrisinājumu.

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

Vienādojumu var pārveidot formā

$$
\sin 2x=\pm 2\sqrt{\frac{a-1}{2a-3}}.
$$

Atrisinājums eksistē, ja $\frac{1}{2}\leq a\leq 1$.

$$
x=\pm \frac{1}{2}\arcsin\left(2\sqrt{\frac{a-1}{2a-3}}\right)+\frac{\pi n}{2},\ n\in Z.
$$


# <lo-sample/> LV.NOL.1976.10.3

Atrast skaitļa $\left(\underbrace{888\cdots 88}_{1976}\right)^{\overbrace{333\cdots33371}^{1976}}$ pēdējo ciparu.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzrakstīsim virkni $8^n$ pēc moduļa $10$. Iegūstam

$$
8,4,2,6,8,4,2,6,\ldots
$$

Tā ir periodiska ar perioda garumu $4$. Tā kā $\overbrace{33\ldots371}^{1976}=4k+3$, tad

$$
\left(\underbrace{888\ldots88}_{1976}\right)^{\overbrace{333\ldots33371}^{1976}}\equiv 8^3\equiv 2\pmod {10}.
$$

Tātad dotā skaitļa pēdējais cipars ir $2$.


# <lo-sample/> LV.NOL.1976.10.4

Aprēķināt leņķi starp mediānu un bisektrisi, kas vilktas taisnleņķa trijstūrī no šaurā leņķa $\alpha$ virsotnes.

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

Aplūkosim 26.5. zīmējumu ($AM$ -- mediāna, $AD$ -- bisektrise).

![](LV.NOL.1976.10.4A.png){ width=250px }

26.5. zīm.

Meklējamo leņķi $\angle DAM$ apzīmēsim ar $x$. Tad

$$
\operatorname{tg}\left(\frac{\alpha}{2}+x\right)=\frac{CM}{CA}=\frac{1}{2}\cdot\frac{CB}{CA}=\frac{\operatorname{tg}\alpha}{2}\Rightarrow
$$

$$
\frac{\alpha}{2}+x=\operatorname{arctg}\frac{\operatorname{tg}\alpha}{2}\Rightarrow x=\operatorname{arctg}\frac{\operatorname{tg}\alpha}{2}-\frac{\alpha}{2}.
$$


# <lo-sample/> LV.NOL.1976.10.5

Dotas $n$ taisnes. Jebkuras divas no tām krustojas. Pierādīt, ka visas dotās taisnes atrodas vienā plaknē vai arī iet caur vienu punktu.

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

Aplūkosim $2$ no dotajām taisnēm $a$ un $b$, to krustpunktu $O$ un plakni $\pi$, kurai tās pieder. Pastāv divas iespējas:

**(A)** Visas pārējās taisnes pieder plaknei $\pi$.

**(B)** Kāda no taisnēm $c$ nepieder plaknei $\pi$; tā kā tā krustojas ar abām taisnēm $a$ un $b$, tad tā iet caur punktu $O$. Jebkura no atlikušajām taisnēm arī ies caur punktu $O$, jo pretējā gadījumā tā nevarēs krustot taisnes $a$, $b$ un $c$.


# <lo-sample/> LV.NOL.1976.11.1

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
\frac{x(y^2+1)}{x^2+y^2}=\frac{3}{5},\\
\frac{y(x^2-1)}{x^2+y^2}=\frac{4}{5}.
\end{cases}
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

Kāpināsim abus vienādojumus kvadrātā un saskaitīsim:

$$
\begin{aligned}
\frac{x^2\left(y^4+2y^2+1\right)+y^2\left(x^4-2x^2+1\right)}{\left(x^2+y^2\right)^2}&=1 \quad \Leftrightarrow\\
\frac{x^2+y^2+x^2y^2\left(x^2+y^2\right)}{x^2+y^2}&=1 \quad \Leftrightarrow\\
1+x^2y^2&=x^2+y^2 \quad \Leftrightarrow \quad \left(x^2-1\right)\left(y^2-1\right)=0.
\end{aligned}
$$

Tā kā $x^2-1\ne 0$ (tas seko no otrā vienādojuma), tad $y=\pm1$.

Atbilde: $(x,y)\in\left\{(3,1),\left(\frac{1}{3},-1\right)\right\}$.


# <lo-sample/> LV.NOL.1976.11.2

Atrisināt vienādojumu $\operatorname{tg}^2 x+\cos 4x=0$.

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

Pārveidojot doto vienādojumu, iegūstam

$$
\begin{aligned}
\frac{\sin^2 x}{\cos^2 x}+\cos4x&=0 \quad \Leftrightarrow\\
\frac{1-\cos2x}{1+\cos2x}+2\cos^2 2x-1&=0 \quad \Leftrightarrow\\
\begin{cases}
2\cos^3 2x+2\cos^2 2x-2\cos2x=0\\
\cos2x\ne -1
\end{cases}
&\quad \Leftrightarrow
\end{aligned}
$$

$$
\cos2x=0 \quad \text{vai} \quad \cos^2 2x+\cos2x-1=0.
$$

Atbilde: $x\in\left\{\frac{\pi}{4}+\frac{\pi}{2}n,\ \pm\frac{1}{2}\arccos\frac{\sqrt5-1}{2}+\pi n;\ n\in Z\right\}$.


# <lo-sample/> LV.NOL.1976.11.3

Atrisināt nevienādību $\log_{\frac{1}{2}}(\log_x(x+2))\ge -1$.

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

Dotā nevienādība ekvivalenta nevienādībai

$$
\log_x(x+2)\le 2.
$$

Jāanalizē $2$ gadījumi: $x>1$ un $0<x<1$.

Atbilde: $x\ge 2$.


# <lo-sample/> LV.NOL.1976.11.4

Dots kubs $ABCDA'B'C'D'$. Caur virsotni $A$, šķautnes $DD'$ viduspunktu un skaldnes $BB'C'C$ centru novilkta plakne. Atrast to daļu tilpumu attiecību, kurās šī plakne sadala kubu.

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

Šķautnes $CC_1$ krustpunktu ar novilkto plakni apzīmējam ar $C_2$. Viegli pierādīt, ka $CC_2=\frac{3}{4}a$. Caur punktu $C_2$ velkam plakni $A_2B_2C_2D_2$ paralēli kuba skaldnei $ABCD$. Tad paralēlskaldņa $ABCDA_2B_2C_2D_2$ tilpums ir vienāds ar $\frac{3}{4}a^3$. No simetrijas seko, ka vienas atšķeltās daļas tilpums ir puse no šā paralēlskaldņa tilpuma; tātad $\frac{3}{8}a^3$. Otras atšķeltās daļas tilpums ir $\frac{5}{8}a^3$, un šo daļu tilpumu attiecība ir $\frac{3}{5}$.


# <lo-sample/> LV.NOL.1976.11.5

$n$ taisnleņķa trijstūros dots pa katetei ar garumiem $a_1,a_2,\ldots,a_n$, bet $n$ pārējo katešu garumu summa ir $b$. Kādiem jābūt šo katešu garumiem, lai visu trijstūru hipotenūzu garumu summa būtu vismazākā iespējamā? Atrisināt uzdevumu, ja

**(A)** $n=2$,

**(B)** $n=3$,

**(C)** vispārīgajā gadījumā.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionType:C: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Dotos taisnleņķa trijstūrus izvietosim tā, kā parādīts 26.6. zīmējumā.

![](LV.NOL.1976.11.5A.png){ width=300px }

26.6. zīm.

Doto trijstūru hipotenūzu summa ir lauzta līnija, kas savieno punktus $A$ un $B$; tā būs vismazākā, ja šī līnija būs nogrieznis $AB$. Tātad pārējo katešu $b_1, b_2, \ldots, b_n$ garumiem jābūt proporcionāliem doto katešu garumiem. Tātad

$$
b_i=\frac{b\cdot a_i}{a_1+a_2+\cdots+a_n}.
$$

Ja $n=2$, tad

$$
b_1=\frac{b\cdot a_1}{a_1+a_2},\quad b_2=\frac{b\cdot a_2}{a_1+a_2}.
$$

**(B)** Ja $n=3$, tad

$$
b_1=\frac{b\cdot a_1}{a_1+a_2+a_3},\quad b_2=\frac{b\cdot a_2}{a_1+a_2+a_3},\quad b_3=\frac{b\cdot a_3}{a_1+a_2+a_3}.
$$

**(C)** Vispārīgajā gadījumā

$$
b_i=\frac{b\cdot a_i}{a_1+a_2+\cdots+a_n}.
$$
