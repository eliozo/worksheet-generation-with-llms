# <lo-sample/> LV.AMO.1976.7.1

Atrisināt vienādojumu $\left[\left(6\frac{3}{7}-\frac{0,75x-2}{0,35}\right)\cdot 2,8+1,75\right]:0,05=235$.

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

$x=4\frac{2}{3}$.


# <lo-sample/> LV.AMO.1976.7.2

Kvadrātā $ABCD$, kura mala ir $1$ m gara, virsotne $A$ savienota ar virsotni $C$ un ar malas $BC$ viduspunktu $C_1$. Tālāk nogriežņa $AB$ viduspunkts $A_1$ savienots ar punktu $C_1$ un ar $C_1B$ viduspunktu $C_2$. Tālāk $A_1B$ viduspunkts $A_2$ savienots ar $C_2$ un ar $C_2B$ viduspunktu $C_3$, utt. Aprēķināt trijstūru $AA_1C_1$, $A_1A_2C_2$ un $A_5A_6C_6$ laukumus.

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

![](LV.AMO.1976.7.2A.png){ width=150px }

$S_{AA_1C_1}=\frac{1}{2}AA_1\cdot BC_1=\frac{1}{8}$. No trijstūru līdzības iegūstam, ka $S_{A_1A_2C_2}=\frac{1}{4}S_{AA_1C_1}=\frac{1}{32}$.

$S_{A_5A_6C_6}=\left(\frac{1}{4}\right)^5\cdot S_{AA_1C_1}=\frac{1}{2^{13}}$.


# <lo-sample/> LV.AMO.1976.7.3

Skaitlim $34$ pa kreisi un pa labi pierakstīt pa ciparam tā, lai iegūtais skaitlis dalītos ar $45$. Atrast visus variantus.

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

Iegūtajam skaitlim jādalās ar $5$ un $9$; tātad tā pēdējais cipars ir $0$ vai $5$. Pirmo ciparu summa jāizvēlas tā, lai ciparu summa dalītos ar $9$.

Atbilde: $2340$, $6345$.


# <lo-sample/> LV.AMO.1976.7.4

Jānis un Andris pēc kārtas pieskaita nullei skaitli no $1$ līdz $10$. Uzvar tas, kas nosauc $100$. Kas uzvar pareizi spēlējot?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzvar pirmais spēlētājs. Viņš nosauc skaitli $1$, un pēc jebkurām otrā spēlētāja atbildēm, skaitļus $12$, $23$, $34$, $45$, $56$, $67$, $78$, $89$, $100$.


# <lo-sample/> LV.AMO.1976.7.5

Dots riņķis, kurā novilkti $2$ rādiusi. Novilkt hordu, kuru šie rādiusi sadala $3$ vienādās daļās.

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

![](LV.AMO.1976.7.5A.png){ width=250px }

Dotie rādiusi ir $OA$ un $OB$ (skat. 3.2. zīm.). Uz taisnes $AB$ atliekam punktus $K$ un $L$ tā, lai $KA=AB=BL$. Savienojot $K$ un $L$ ar $O$, iegūstam prasītās hordas $MN$ galapunktus.


# <lo-sample/> LV.AMO.1976.8.1

Četri pēc kārtas sekojoši veseli skaitļi ir četrciparu skaitļa tūkstošu, simtu, desmitu un vienu cipari. Par cik palielināsies šis skaitlis, ja tā ciparus uzrakstīs apgrieztā kārtībā?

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

Apzīmēsim šos četrus ciparus ar $n$, $n+1$, $n+2$, $n+3$. Meklējamā starpība ir
$$1000(n+3)+100(n+2)+10(n+1)+n-\left(1000n+100(n+1)+10(n+2)+n+3\right)=$$
$1111n+3210-(1111n+123)=3087$.


# <lo-sample/> LV.AMO.1976.8.2

Kvadrātā $ABCD$, kura malas garums ir $a$, novilkta diagonāle $AC$ un patvaļīga taisne, kas paralēla malai $AB$ un krusto kvadrāta malas $AD$ un $BC$ punktos $M$ un $N$, bet diagonāli $AC$ - punktā $K$. Aprēķināt trijstūru $KDM$ un $KNC$ laukumu summu, ja $AM=x$. Kādam jābūt $x$, lai šī summa būtu

**(A)** vislielākā,

**(B)** vismazākā,

**(C)** $\frac{1}{4}$ no kvadrāta $ABCD$ laukuma?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionType:C: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

$S_{KDM}+S_{KNC}=\frac{1}{2}(a-x)x+\frac{1}{2}(a-x)^2=\frac{1}{2}a(a-x)$.

**(A)** Summa ir vislielākā, ja $x=0$;

**(B)** vismazākā, ja $x=a$;

**(C)** $\frac{1}{2}a(a-x)=\frac{1}{4}a^2$, ja $x=\frac{a}{2}$.


# <lo-sample/> LV.AMO.1976.8.3

Atrisināt vienādojumu sistēmu
$$\begin{cases}
x_1+x_2+x_3=6\\
x_2+x_3+x_4=9\\
x_3+x_4+x_5=3\\
x_4+x_5+x_6=-3\\
x_5+x_6+x_7=-9\\
x_6+x_7+x_8=-6\\
x_7+x_8+x_1=-2\\
x_8+x_1+x_2=2.
\end{cases}$$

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

Summējot dotās vienādības iegūstam $3(x_1+\ldots+x_8)=0$.

$(x_1+x_2+x_3)+(x_4+x_5+x_6)=6-3=3$. Tātad $x_7+x_8=-3$.

$x_6=(x_6+x_7+x_8)-(x_7+x_8)=-6-(-3)=-3$.

$x_1=(x_7+x_8+x_1)-(x_7+x_8)=-2-(-3)=1$.

Līdzīgi

$(x_2+x_3+x_4)+(x_5+x_6+x_7)=9-9=0$. Tātad $x_8+x_1=0$; $x_7=-2$, $x_2=2$.

Turpinot, iegūstam atbildi.

Atbilde: $x_1=1$, $x_2=2$, $x_3=3$, $x_4=4$, $x_5=-4$, $x_6=-3$, $x_7=-2$, $x_8=-1$.


# <lo-sample/> LV.AMO.1976.8.4

Pierādīt vienādību $\sqrt{\underbrace{111\cdots111}_{2n\ \text{ciparu}}-\underbrace{222\cdots222}_{n\ \text{ciparu}}}=\underbrace{333\cdots333}_{n\ \text{ciparu}}$.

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

Ievērosim, ka skaitli $\underbrace{111\cdots111}_{n}$ var izteikt šādi $\frac{10^n-1}{9}$. Tātad jāpierāda vienādība $\left(\frac{10^n-1}{3}\right)^2=\frac{10^{2n}-1}{9}-2\frac{10^n-1}{9}$, ko pārbauda kāpinot kreisās puses izteiksmi kvadrātā.


# <lo-sample/> LV.AMO.1976.8.5

Konstruēt trijstūri $ABC$, ja dota taisne, uz kuras atrodas mala $AC$, un punkti $M$ un $N$, kuros no virsotnēm $A$ un $C$ vilktie augstumi krusto pretējās trijstūra malas $BC$ un $AB$.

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

Punkti $A$, $N$, $M$ un $C$ atrodas uz riņķa līnijas, kuras diametrs ir $AC$, bet centrs $O$ atrodas uz dotās taisnes. Punktu $O$ atrodam kā nogriežņa $MN$ vidusperpendikula krustpunktu ar doto taisni. Velkot riņķa līniju ar centru punktā $O$ un rādiusu $ON$, atrodam punktus $A$ un $C$. $B$ konstruē kā taišņu $AN$ un $CM$ krustpunktus (3.3. zīm.)

![](LV.AMO.1976.8.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1976.9.1

Ja vilciens brauc ar ātrumu $60$ km/h, tad tā ekspluatācijas izdevumi stundas laikā ir vienādi ar ienākumiem stundas laikā. Palielinot ātrumu, izdevumi aug proporcionāli ātruma pieauguma kvadrātam, bet ienākumi - proporcionāli ātruma pieaugumam. Braucot ar ātrumu $80$ km/h, izdevumi atkal vienādi ar ienākumiem. Ar kādu ātrumu jābrauc vilcienam, lai tā ekspluatācija stundas laikā būtu visizdevīgākā?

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

Vilciens brauc ar ātrumu $70$ km/h.


# <lo-sample/> LV.AMO.1976.9.2

Pierādīt nevienādību $\underbrace{\sqrt{c+\sqrt{c+\sqrt{c+\cdots+\sqrt{c}}}}}_{n\ \mathrm{saknes}}<\frac{1+\sqrt{4c+1}}{2}$,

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

Pierādīsim apgalvojumu ar indukciju.

$n=1$, $\sqrt{c}=\frac{\sqrt{4c}}{2}<\frac{1+\sqrt{4c+1}}{2}$.

Pieņemsim, ka nevienādība izpildās, $n=k$, t.i.

$a=\underbrace{\sqrt{c+\sqrt{c+\cdots+\sqrt{c}}}}_{k\ \mathrm{saknes}}<\frac{1+\sqrt{4c+1}}{2}$.

Jāpierāda, ka $\sqrt{c+a}<\frac{1+\sqrt{4c+1}}{2}$.

Kāpinot kvadrātā, iegūstam ekvivalentu nevienādību

$c+a<\frac{4c+2+2\sqrt{4c+1}}{4}\Leftrightarrow a<\frac{1+\sqrt{4c+1}}{2}$, kas izpildās pēc pieņēmuma.


# <lo-sample/> LV.AMO.1976.9.3

Noskaidrot, cik atrisinājumu ir vienādojumu sistēmai atkarībā no parametra $a$ vērtības ($a\neq 0$):

$$\begin{cases}6x^2-2y=\left(1+\frac{a}{|a|}\right)\left(x^4-y-\frac{4}{5}\right),\\ x^2+y^2=a^2.\end{cases}$$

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

Atkarībā no tā, $a<0$ vai $a\geq 0$, ir jāizpēta sistēmas

$\begin{cases}6x^2-2y=0,\\ x^2+y^2=a^2\end{cases}$ vai $\begin{cases}5x^4-15x^2-4=0,\\ x^2+y^2=a^2\end{cases}$.


# <lo-sample/> LV.AMO.1976.9.4

Dots taisnstūris un patvaļīgs punkts $M$, kurš nesakrīt ar tā virsotnēm. Zināmi trīs attālumi $a$, $b$, $c$ no punkta $M$ līdz taisnstūra virsotnēm. Aprēķināt punkta $M$ attālumu līdz ceturtajai taisnstūra virsotnei.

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

Dots, ka $MA=a$, $MB=b$, $MC=c$. Attālumus no $M$ līdz taisnēm $AB$, $BC$, $CD$ un $AD$ apzīmēsim atbilstoši ar $x$, $y$, $z$ un $v$, tad

$$a^2=x^2+v^2$$

$$b^2=x^2+y^2$$

$$c^2=y^2+z^2$$

$$d^2=z^2+v^2,$$

no kurienes $a^2+c^2=b^2+d^2$, un meklējamo attālumu atradīsim kā $d=\sqrt{a^2+c^2-b^2}$.


# <lo-sample/> LV.AMO.1976.9.5

Divas riņķa līnijas ārēji pieskaras punktā $P$. Tām novilkta kopējā ārējā pieskare $MN$. Caur punktiem $M$ un $P$ novilktā taisne krusto otru riņķa līniju punktā $K$. Dots, ka $MN=a$ un $MP=b$. Aprēķināt $PK$.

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

No leņķa $\angle MNP$ un $\angle MKN$ vienādības seko, ka trijstūri $MNP$ un $MKN$ ir līdzīgi, tātad $\frac{MN}{MP}=\frac{MK}{MN}$. Līdz ar to $MK=\frac{MN^2}{MP}=\frac{a^2}{b}$ un $PK=\frac{a^2}{b}-b$.

![](LV.AMO.1976.9.5A.png){ width=200px }


# <lo-sample/> LV.AMO.1976.10.1

Atrisināt vienādojumu $\operatorname{tg}^{2} x=\frac{1-\cos |x|}{1-\sin |x|}$.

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

Aplūkojam divus gadījumus.

$(1)$ $x \geq 0$; $\operatorname{tg}^{2} x=\frac{1-\cos x}{1-\sin x}$ $\frac{\sin^{2} x}{\cos^{2} x}=\frac{(1-\cos x)(1+\sin x)}{\cos^{2} x}$

$$\sin^{2} x=1-\cos x-\cos x \sin x+\sin x$$

$$(1-\cos x)(1+\cos x)=(1-\cos x)(1+\sin x)$$

$$(1-\cos x)(\cos x-\sin x)=0.$$

$(2)$ $x<0$; $\operatorname{tg}^{2} x=\frac{1-\cos x}{1+\sin x}$ $\frac{\sin^{2} x}{\cos^{2} x}=\frac{(1-\cos x)(1-\sin x)}{\cos^{2} x}$

$$(1-\cos x)(\cos x+\sin x)=0.$$

Atbilde: $x=2\pi k,\ k\in \mathbb{Z}$; $x=\frac{\pi}{4}+\pi k,\ k\in\{0,\ 1,\ 2,\ldots\}$

$x=-\frac{\pi}{4}+\pi k$, $k$ ir vesels negatīvs skaitlis.


# <lo-sample/> LV.AMO.1976.10.2

Regulāras sešstūra piramīdas sānu skaldnes laukums ir $S$. Atrast tā šķēluma laukumu, kas vilkts caur piramīdas augstuma viduspunktu paralēli tās sānu skaldnei.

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

Šķēlums ir trapece, kuras laukums ir $\frac{5}{4}S$.


# <lo-sample/> LV.AMO.1976.10.3

Atrast visus desmitciparu skaitļus, kuru pirmais cipars vienāds ar nuļļu skaitu šī skaitļa pierakstā, otrais cipars - ar vieninieku skaitu tā pierakstā,..., desmitais cipars - ar devītnieku skaitu tā pierakstā.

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

Šis skaitlis ir $6210001000$.


# <lo-sample/> LV.AMO.1976.10.4

Kādām naturālām $n$ vērtībām eksistē slēgta lauzta līnija ar $n$ posmiem, kas katru savu posmu krusto tieši vienu reizi?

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

Tādas līnijas eksistē, ja $n \geq 6$ ir pāra skaitlis. Līnija, ja $n=6$ un $n>6$ attēlota zīm. 3.5.

![](LV.AMO.1976.10.4A.png){ width=450px }

Nepāra skaitļiem $n$ to nevar izdarīt, jo šāda konstrukcija sadala visus līnijas posmus pa pāriem (posmi, kuri krustojas savā starpā). Vēl jāpamato, ka nav šādas līnijas ar $2$ un $4$ posmiem.


# <lo-sample/> LV.AMO.1976.10.5

Vai eksistē tādi polinomi $f(x,y,z,\alpha,\beta,\gamma)$, $g(x,y,z,\alpha,\beta,\gamma)$ un $h(x,y,z,\alpha,\beta,\gamma)$ ar veseliem koeficientiem un argumentiem $x$, $y$, $z$, $a$, $b$, $g$, ka visiem $x$, $y$, $z$, $a$, $b$, $g$, ir spēkā identitāte $(x^{2}+y^{2}+z^{2})(\alpha^{2}+\beta^{2}+\gamma^{2})=f^{2}+g^{2}+h^{2}$?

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

Ja šāda vienādība pastāvētu, tad ievietosim $x=y=z=1$ un $a=1$, $b=2$, $g=0$; tad $3 \cdot 5=a^{2}+b^{2}+c^{2}$, kur $a$, $b$, $c\in \mathbb{Z}$; taču šādu veselu skaitļu nav. Tātad prasītā polinoma nav.


# <lo-sample/> LV.AMO.1976.11.1

Dots regulārs trijstūris, kura mala ir $100$ m gara. Tā virsotnēs pulksteņa rādītāju kustības virzienā stāv cilvēki $A$, $B$, $C$. Vienā un tajā pašā laika momentā viņi sāk iet ar ātrumu $1$ m/s, turklāt cilvēks $A$ visu laiku iet tieši uz cilvēku $B$, cilvēks $B$ - tieši uz cilvēku $C$, bet cilvēks $C$ - tieši uz cilvēku $A$. Kur viņi sastapsies? Cik garu ceļu katrs no viņiem būs nogājis līdz sastapšanās brīdim?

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

Pēc $66\frac{2}{3}$ sekundēm tie satiksies trijstūra centrā, jo katrā sekundē tie tuvojas viens otram par $\frac{3}{2}$ m.


# <lo-sample/> LV.AMO.1976.11.2

Vai uz riņķa līnijas var uzrakstīt skaitļus $1$, $2$, $3,\ldots$, $11$, $12$, $13$ tā, lai katru divu blakus esošo skaitļu starpība būtu vai nu $3$, vai $4$, vai $5$? (Pieļaujamas dažādas starpības.)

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

Skaitļi $1$, $2$, $3$, $11$, $12$, $13$ nevar atrasties viens otram blakus, tātad starp tiem atrodas citi skaitļi, veidojot $5$ spraugas pa $1$ skaitlim un $1$ spraugu ar $2$ skaitļiem. Skaitļiem $4$ un $10$ var būt tikai viens no norādītajiem kaimiņiem; tātad tie atrodas spraugā no $2$ elementiem - t.i. blakus, bet tā nevar būt. Tātad izvietot šādi norādītos skaitļus nevar.


# <lo-sample/> LV.AMO.1976.11.3

Ap šaurleņķa trijstūri apvilktās riņķa līnijas rādiuss ir $R$. Ap trijstūri, ko veido tā augstumu pamati, apvilktās riņķa līnijas rādiuss ir $r$. Pierādīt, ka $R=2r$.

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

Aplūkosim riņķa līniju, kas iet caur dotā trijstūra $\Delta ABC$ malu viduspunktiem $A_1$, $B_1$, $C_1$. Pierāda, ka šī riņķa līnija iet arī caur dotā trijstūra augstuma pamatiem. Tā kā $\Delta ABC$ un $\Delta A_1B_1C_1$ ir līdzīgi ar līdzības koeficientu $2$, tad ap $\Delta ABC$ apvilktās riņķa līnijas rādiuss ir $2$ reizes lielāks nekā ap $\Delta A_1B_1C_1$ apvilktās riņķa līnijas rādiuss, t.i. $R=2r$.


# <lo-sample/> LV.AMO.1976.11.4

Dots izliekts daudzskaldnis ar tukšu iekšpusi. Katra tā skaldne izstaro gaismu perpendikulāri sev daudzskaldņa iekšpusē. Daudzskaldnī lido muša. Vai var gadīties, ka muša atrod tādu punktu, kurš nebūtu apgaismots?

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

Nē, nevar. Katram punktam $P$ daudzskaldņa iekšpusē izvēlēsimies skaldni, kas atrodas **vistuvāk** punktam $P$. Perpendikuls, kas vilkts no punkta $P$ pret šo skaldni, krusto plakni skaldnes iekšpusē (citādi atrastos kāda tuvāka skaldne; pamatojiet to!). Līdz ar to pierādīts, ka katrs punkts ir apgaismots.


# <lo-sample/> LV.AMO.1976.11.5

Atrisināt naturālos skaitļos vienādojumu $x^4+x^3+x^2+x=y^2+y$.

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

Pārveidosim doto vienādojumu šādā formā:

$$4(x^2+x^3+x^2+x)+1=(2y+1)^2.$$

Ja $|x|\geq 3$, tad izpildās nevienādība

$$(2x^2+x)^2<4(x^2+x^3+x^2+x)+1<(2x^2+x+1)^2.$$

Tātad $4(x^2+x^3+x^2+x)+1$ nevar būt naturāla skaitļa kvadrāts. Pārbaudot atlikušās $x$ vērtības, atrodam sekojošus atrisinājumus: $\{(-1,-1);\ (-1,0);\ (0,-1);\ (0,0);\ (2,-6);\ (2,5)\}$.
