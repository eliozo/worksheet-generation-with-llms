# <lo-sample/> LV.VOL.2003.9.1

Naturālu skaitli sauc par simetrisku, ja, izlasot tā decimālo pierakstu no otra gala, iegūst to pašu skaitli. Piemēram, simetriski ir skaitļi $111$; $424$; $88$; $5225$; $7$. Ir zināms, ka visi sešciparu simetriskie naturālie skaitļi dalās ar naturālu skaitli $x$. Kādas var būt $x$ vērtības?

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

Vispirms parādīsim, ka katrs $6$-ciparu simetrisks skaitlis dalās ar $11$. Tiešām,
$$
\overline{abccba}=a\cdot 10^5+b\cdot 10^4+c\cdot 10^3+c\cdot 10^2+b\cdot 10+a=
$$
$$
=a\cdot 100001+b\cdot 10010+c\cdot 1100=
$$
$$
=a\cdot 11\cdot 9091+b\cdot 910\cdot 11+c\cdot 11\cdot 100.
$$

Tāpat skaidrs, ka visi skaitļi dalās ar $1$. Tātad iespējamas vērtības $x=1$ un $x=11$. Ievērosim, ka $999999=11\cdot 90909$ un $100001=11\cdot 9091$. Tā kā $9091\cdot 10-90909=1$, tad abu skaitļu $9091$ un $90909$ vienīgais kopējais naturālais dalītājs ir $1$. Tāpēc simetriskajiem skaitļiem $999999$ un $100001$ vienīgie kopējie naturālie dalītāji ir $1$ un $11$. Tātad $x$ nav iespējamas citas vērtības kā $1$ un $11$.


# <lo-sample/> LV.VOL.2003.9.2

Andris izvēlējies $55$ dažādus naturālus skaitļus, no kuriem neviens nepārsniedz $99$. Vai starp Andra izvēlētajiem skaitļiem noteikti ir divi tādi, kuru starpība ir

**(A)** $11$,

**(B)** $12$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Var gadīties, ka nē. Piemēram, Andris var izvēlēties skaitļus
$$
1\div 11,\ 23\div 33,\ 45\div 55,\ 67\div 77\ \text{un}\ 89\div 99.
$$

**(B)** Jā, noteikti. Sadalām naturālos skaitļus no $1$ līdz $99$ piecās grupās:
$$
1,\ 2,\ 3,\ \ldots,\ 23,\ 24
$$
$$
25,\ 26,\ \ldots,\ 47,\ 48
$$
$$
49,\ 50,\ \ldots,\ 71,\ 72
$$
$$
73,\ 74,\ \ldots,\ 95,\ 96
$$
$$
97,\ 98,\ 99.
$$

No Andra izvēlētajiem skaitļiem vismaz $52$ skaitļi atrodas pirmajās $4$ rindās. Tā kā
$$
4\cdot 12=48<52,
$$
tad kādā no šīm rindām atrodas $13$ vai vairāk skaitļu. Ja tā ir rinda
$$
a+1,\ a+2,\ a+3,\ \ldots,\ a+24\ \text{(kur }a\text{ ir }0;\ 24;\ 48\ \text{vai }72\text{),}
$$
apskatām $12$ pārus $(a+1,\ a+13)$, $(a+2,\ a+14)$, $(a+3,\ a+15)$, $\ldots$, $(a+12,\ a+24)$. Vismaz viens no šiem pāriem satur $2$ izvēlētos skaitļus, jo $13>12$. Tie ir meklētie.


# <lo-sample/> LV.VOL.2003.9.3

Trijstūrī $\triangle ABC$ zināms, ka $\angle BAC = 2\angle ACB$ un $AC > AB$. Uz malas $AC$ atzīmēts tāds punkts $D$, ka $CD = AB$. Caur $B$ vilkta taisne $t$ paralēli $AC$. Virsotnes $A$ ārējā leņķa bisektrise krusto $t$ punktā $K$; taisne, kas iet caur $C$ un paralēla $AB$, krusto $t$ punktā $L$. Pierādīt, ka $DK = DL$.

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

Apzīmējam $\angle ACB=\alpha$, tad $\angle BAC=2\alpha$.

![](LV.VOL.2003.9.3A.png){ width=250px }

Tad $\angle KBA=\angle BAC=2\alpha$ un $\angle KAB=\frac{1}{2}(180^{\circ}-2\alpha)=90^{\circ}-\alpha$, tāpēc arī $\angle BKA=90^{\circ}-\alpha$.

Tātad $\triangle KBA$ – vienādsānu un $AB=KB$. Tāpēc $KBCD$ ir paralelograms.

Tāpēc $\angle BKD=\angle BCA=\alpha$. Tā kā $ABLC$ – paralelograms, tad $\angle DCL=180^{\circ}-2\alpha$.

Tā kā $DC=AB=CL$, tad $\triangle DCL$ – vienādsānu, kur $CD=CL$.

Tāpēc tā leņķi pie pamata ir $(180^{\circ}-(180^{\circ}-2\alpha))\cdot \frac{1}{2}=\alpha$.

Tā kā $\angle BLC=2\alpha$ un $\angle DLC=\alpha$, tad $\angle BLD=\alpha$.

Tātad $\triangle KDL$ ir vienādsānu, jo $\angle BKD=\alpha=\angle BLD$. No šejienes seko vajadzīgais.


# <lo-sample/> LV.VOL.2003.9.4

Kādām $a$ vērtībām vienādojumam
$$(x^2 - 2ax - 4a^2 - 4)(x^2 - 4x - 2a^3 - 2a)=0$$
ir tieši trīs dažādas reālas saknes?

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

Dota vienādojuma saknes ir vienādojumu

$$x^2-2ax-4a^2-4=0 \quad \mathbf{(1)} \quad \text{un}$$

$$x^2-4x-2a^3-2a=0 \quad \mathbf{(2)}$$

saknes.

Vienādojuma $(1)$ diskriminants $D_1=a^2+4a^2+4=5a^2+4>0$, tātad tam ir $2$ dažādas reālas saknes. Tāpēc pastāv iespējas:

**(A)** Vienādojumam $(2)$ ir viena sakne, kas nav vienādojuma $(1)$ sakne. Tad jābūt $D_2=4+2a^3+2a=0$, $a^3+a+2=0$, $(a+1)(a^2-a+2)=0$, no kurienes $a=-1$. Tad $(1)$ un $(2)$ pārveidojas par

$$x^2+2x-8=0 \quad (1')$$

$$x^2-4x+4=0 \quad (2')$$

šiem vienādojumiem ir kopīga sakne $x=2$, tāpēc vērtība $a=-1$ neder.

**(B)** Gan $(1)$, gan $(2)$ ir divas dažādas saknes, un viena no tām ir kopīga. Kopīgā sakne apmierina arī abu vienādojumu starpību

$$ (2a-4)x=2a^3+2a-4a^2-4 $$

$$ (2a-4)x=2a(a^2+1)-4(a^2+1) $$

$$ (a-2)x=(a-2)(a^2+1) $$

Ja $a=2$, tad $(1)$ un $(2)$ sakrīt, tāpēc vērtība $a=2$ neder. Tāpēc $x=a^2+1$. Ievietojam šo vērtību $(1)$; iegūstam

$$ (a^2+1)^2-2a(a^2+1)-4a^2-4=0 $$

$$ a^4-2a^3-2a^2-2a-3=0 $$

$$ (a^2+1)(a^2-2a-3)=0 $$

No šejienes $a^2-2a-3=0$ un $a=-1$ (neder, kā parādīts iepriekš) vai $a=3$. Pārbaude (**tā nepieciešama!**) parāda, ka vērtība $a=3$ der: vienādojumi kļūst par

$$x^2-6x-40=0 \qquad x_1=10;\ x_2=-4$$

$$x^2-4x-60=0 \qquad x_1=10;\ x_2=-6.$$


# <lo-sample/> LV.VOL.2003.9.5

Kādu lielāko daudzumu skaitļu var izrakstīt rindā tā, lai katru $5$ pēc kārtas izrakstītu skaitļu summa būtu negatīva, bet katru $8$ pēc kārtas izrakstītu skaitļu summa – pozitīva?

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

Piemērs

$$5;\ -8;\ 5;\ 5;\ -8;\ 5;\ -8;\ 5;\ 5;\ -8;\ 5$$

parāda, ka prasītajā veidā var izvēlēties $11$ skaitļus. Parādīsim, ka $12$ skaitļus tā izvēlēties nevar. Pieņemsim no pretējā, ka

$$x_1,\ x_2,\ x_3,\ \ldots,\ x_{11},\ x_{12}$$

ir virkne, kas apmierina uzdevuma nosacījumus. Aplūkosim sekojošu tabulu:

![](LV.VOL.2003.9.5A.png){ width=200px }

Saskaņā ar uzdevuma nosacījumiem:

**(A)** Katrā rindā summa pozitīva, tāpēc arī visā tabulā skaitļu summa ir pozitīva.

**(B)** Katrā kolonnā skaitļu summa ir negatīva, tāpēc arī visā tabulā skaitļu summa ir negatīva.

Iegūta pretruna.


# <lo-sample/> LV.VOL.2003.10.1

Atrisināt vienādojumu
$$\frac{1}{|x-2|}=\frac{1}{|x-10a|},$$
kur $a$ – parametrs, bet $x$ – mainīgais.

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

Ja $a=\frac{1}{5}$, tad vienādojums kļūst par $\frac{1}{|x-2|}=\frac{1}{|x-2|}$; tā atrisinājumu kopa ir $(-\infty;2)\cup(2;+\infty)$. Ja $a\ne\frac{1}{5}$, tad $2\ne 10\cdot a$. Tad vienādojums ekvivalents ar sistēmu

$$
(*)\begin{cases}
|x-2|=|x-10\cdot a|\\
x\ne 2,\ x\ne 10\cdot a
\end{cases}
$$

Tā kā $|a-b|$ ir attālums uz skaitļu ass starp punktiem $a$ un $b$, tad sistēmas $(*)$ atrisinājumi ir tie skaitļu ass punkti, kas atrodas vienādos attālumos no punktiem $2$ un $10\cdot a$. Skaidrs, ka der tikai attiecīgā nogriežņa viduspunkts, t.i., $x=\frac{1}{2}\cdot(2+10\cdot a)=5\cdot a+1$.


# <lo-sample/> LV.VOL.2003.10.2

Dots, ka $a$ un $b$ ir naturāli skaitļi, pie tam $a$ nedalās ar $5$. Skaitļu virkni $x_1, x_2, x_3,\ldots$ veido sekojoši: $x_1=5$, $x_{n+1}=ax_n+b$, ja $n=1; 2; 3; \ldots$ . Kādai lielākajai $k$ vērtībai iespējams, ka visi skaitļi $x_1; x_2; x_3; \ldots; x_k$ ir pirmskaitļi?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pie $a=1$ un $b=6$ iegūstam, ka pirmie **pieci** virknes locekļi ir pirmskaitļi:

$$
x_2=11;\ x_3=17;\ x_4=23;\ x_5=29.
$$

Pierādīsim, ka tas ir maksimums. Viegli pārbaudīt, ka

$$
\begin{aligned}
x_1&=5;\\
x_2&=5\cdot a+b;\\
x_3&=5\cdot a^2+a\cdot b+b=5\cdot a^2+(a+1)\cdot b;\\
x_4&=5\cdot a^3+(a^2+a+1)\cdot b;\\
x_5&=5\cdot a^4+(a^3+a^2+a+1)\cdot b;\\
x_6&=5\cdot a^5+(a^4+a^3+a^2+a+1)\cdot b.
\end{aligned}
$$

Skaidrs, ka gan $x_5>5$, gan $x_6>5$. Ja $a$, dalot ar $5$, dod atlikumu $1$, tad $a^4+a^3+a^2+a+1$, dalot ar $5$, dod tādu pašu atlikumu kā $1^4+1^3+1^2+1+1=5$, t.i., dalās ar $5$.

Tātad $x_6$ dalās ar $5$. Tā kā $x_6>5$, tad $x_6$ nav pirmskaitlis.

Ja $a$, dalot ar $5$, dod atlikumus $2$; $3$ vai $4$, tad $a^3+a^2+a+1$ dalās ar $5$, kā to parāda tiešs aprēķins:

$$
2^3+2^2+2^1+1=15
$$

$$
3^3+3^2+3^1+1=40.
$$

$$
4^3+4^2+4^1+1=85
$$

Tātad šajā gadījumā $x_5$ dalās ar $5$. Tā kā $x_5>5$, tad $x_5$ nav pirmskaitlis.


# <lo-sample/> LV.VOL.2003.10.3

Trijstūri $\triangle ABC$ un $\triangle MNL$ ir ievilkti vienā un tai pašā riņķa līnijā, pie tam $AB \parallel MN$ (skat. zīm.). Taisnes $MC$ un $AL$ krustojas punktā $X$; taisnes $BC$ un $LN$ krustojas punktā $Y$. Pierādīt, ka $XY \parallel MN$.

![](LV.VOL.2003.10.3.png){ width=150px }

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

Apzīmējam loka $AMNB$ leņķisko lielumu ar $\alpha$, bet loku $AM$ un $NB$ leņķiskos lielumus ar $\beta$ (tie vienādi, jo $AB\parallel MN$).

![](LV.VOL.2003.10.3A.png){ width=150px }

Tad no ievilkta leņķa īpašībām $\angle XLY=\angle ALN=\frac{1}{2}\overset{\frown}{AMN}=\frac{1}{2}(\alpha-\beta)$ un tāpat $\angle XCY=\frac{1}{2}(\alpha-\beta)$. Tāpēc $\angle XLY=\angle XCY$; tāpēc ap četrstūri $XCLY$ var apvilkt riņķa līniju.

No šajā (jaunajā) riņķa līnijā ievilkto leņķu īpašībām seko, ka $\angle 1=\angle 2$ (ievilkti leņķi, kas balstās uz vienu un to pašu loku). Līdzīgi $\angle 2=\angle 3$ (spriežam par sākotnējā riņķa līnijā ievilktiem leņķiem). Tātad $\angle 1=\angle 3$. Tā kā tie ir kāpšļu leņķi pie taisnēm $XY$ un $AB$, kuras krusto $AL$, tad $XY\parallel AB\parallel MN$.


# <lo-sample/> LV.VOL.2003.10.4

Kvadrāts ar malas garumu $n$ sadalīts $n^2$ vienādās kvadrātiskās rūtiņās, kas izkrāsotas šaha galdiņa kārtībā. Ar vienu gājienu atļauts izvēlēties taisnstūri, kas sastāv no nesadalītām rūtiņām (vismaz divām) un kam visu malu garumi ir ar vienādu paritāti (t.i., visi – pāra skaitļi vai visi – nepāra skaitļi), un šī taisnstūra iekšpusē mainīt rūtiņu krāsas uz pretējo. Kādiem $n$, atkārtojot šādus gājienus, var panākt, lai visas rūtiņas būtu vienā krāsā?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pie $n=1$ nekas nav jāmaina. Pie $n=2$ var mainīt krāsas vienīgi uzreiz visā kvadrātā, tātad prasītais nav sasniedzams. Parādīsim, ka visos citos gadījumos uzdevuma prasības ir izpildāmas.

**(A)** pieņemsim, ka $n$ – nepāra skaitlis. Mainām krāsas $1$., $3$., $5$., ..., $n$-jā kolonā (taisnstūros ar izmēriem $1\times n$). Tagad katra rinda ir vienkrāsaina, un, mainot krāsas $1$., $3$., $5$., ..., $n$-jā rindā, panākam prasīto.

**(B)** pieņemsim, ka $n$ ir pāra skaitlis, kas nav divnieka pakāpe. Tad $n=2^k\cdot a$, $a>1$, $a$ – nepāra. Sadalām doto kvadrātu mazākos kvadrātos ar izmēriem $a\times a$ un katrā no šiem kvadrātiem rīkojamies, kā aprakstīts iepriekš.

**(C)** $n$ – divnieka pakāpe, t.i., $n=2^k$, $k\ge 2$ (par kvadrātu $2\times 2$ jau runājām). Sadalām doto kvadrātu kvadrātos ar izmēriem $4\times 4$. Katrā kvadrātā ar izmēriem $4\times 4$ pārkrāsošanu veicam sekojoši:

![](LV.VOL.2003.10.4A.png){ width=500px }


# <lo-sample/> LV.VOL.2003.10.5

Katrā šaha galdiņa rūtiņā ierakstīts skaitlis, kas pēc moduļa (absolūtās vērtības) nepārsniedz $1$. Ir zināms, ka katrā kvadrātā ar izmēriem $3 \times 3$ rūtiņas ierakstīto skaitļu summa ir $0$. Kāda ir lielākā iespējamā visu $64$ ierakstīto skaitļu summa?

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

Sekojošais piemērs parāda, ka summa var būt $14$ (rūtiņās, kas atstātas tukšas, ieraksta “$-1$”).

![](LV.VOL.2003.10.5A.png){ width=200px }

![](LV.VOL.2003.10.5B.png){ width=200px }

Pierādīsim, ka tā ir lielākā iespējamā vērtība.

Kvadrātā $8\times 8$ ievietoti $6$ kvadrāti ar izmēriem $3\times 3$. Tā kā katrā tādā kvadrātā skaitļu summa ir $0$, tad **visu** skaitļu summa ir $A-B$, kur $A$ ir $12$ ar kvadrātiem nepārklātajās rūtiņās esošo skaitļu summa, bet $B$ ir abās divkārt pārklātajās rūtiņās esošo skaitļu summa. Atliek ievērot, ka neviens no šiem $14$ skaitļiem pēc moduļa nepārsniedz $1$.


# <lo-sample/> LV.VOL.2003.11.1

Atrisināt reālos skaitļos vienādojumu sistēmu
$$
\begin{cases}
x^2+y^2=2z,\\
y^2+z^2=2x,\\
z^2+x^2=2y.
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

No sistēmas viegli secināt, ka $x\ge 0$, $y\ge 0$ un $z\ge 0$, turklāt, ja viens no mainīgajiem ir $0$, tad arī abi pārējie ir $0$. Tāpēc vai nu $x=y=z=0$ (šis atrisinājums der – pārbaude nepieciešama), vai arī visi skaitļi $x$, $y$, $z$ ir pozitīvi. Apskatām otro gadījumu. Atņemot no pirmā vienādojuma otro, iegūstam
$$x^2-z^2=2(z-x)\ \text{jeb}\ (x-z)(x+z+2)=0$$
Tā kā $x+z+2>0$, tad $x=z$. Līdzīgi iegūstam $z=y$. Tāpēc $x=y=z$, no kurienes viegli seko, ka
$$x=y=z=0\ \text{vai}\ x=y=z=1.$$


# <lo-sample/> LV.VOL.2003.11.2

Naturālu skaitļu virknē $a_1,a_2,\ldots$ pirmo locekli $a_1$ izvēlas patvaļīgi, un pie $n\ge 1$ pastāv vienādība $a_{n+1}=a_n^3+2003$. Kāds lielākais daudzums virknes locekļu var būt naturālu skaitļu kvadrāti?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaidrs, ka $a_1$ var būt kvadrāts. Parādīsim, ka neviens cits virknes loceklis nevar būt kvadrāts. Pārbaudīsim, kā savā starpā saistīti $a_n$ un $a_{n+1}$ atlikumi, dalot ar $4$.
$$\text{Ja }a_n\equiv 0\pmod{4},\text{ tad }a_{n+1}\equiv 0^3+2003\equiv 3\pmod{4}$$
$$\text{Ja }a_n\equiv 1\pmod{4},\text{ tad }a_{n+1}\equiv 1^3+2003\equiv 0\pmod{4}$$
$$\text{Ja }a_n\equiv 2\pmod{4},\text{ tad }a_{n+1}\equiv 2^3+2003\equiv 3\pmod{4}$$
$$\text{Ja }a_n\equiv 3\pmod{4},\text{ tad }a_{n+1}\equiv 3^3+2003\equiv 2\pmod{4}$$
No šejienes seko, ka $a_3$, $a_4$, $a_5$, ... dod atlikumus $2$ vai $3$, dalot ar $4$. Bet no vienādībām
$$(2k)^2=4k^2\ \text{un}\ (2k+1)^2=4k^2+4k+1$$
seko, ka naturāla skaitļa kvadrāts dod atlikumu $0$ vai $1$, dalot ar $4$. Tātad kvadrāti varētu būt augstākais $a_1$ un $a_2$. Ja $a_1=x^2$ un $a_2=y^2$ ($x$ un $y$ – naturāli skaitļi), tad
$$y^2=x^6+2003\ \text{un}\ (y-x^3)(y+x^3)=2003.$$
Tā kā $2003$ ir pirmskaitlis, tad vienīgā iespēja ir $y-x^3=1$, $y+x^3=2003$. Tad $y=1002$, $x^3=1001$. Bet $1001$ nav naturāla skaitļa kubs – pretruna.


# <lo-sample/> LV.VOL.2003.11.3

No trijstūra $ABC$ malas $BC$ iekšēja punkta $D$ vilkti perpendikuli pret taisnēm $AB$ un $AC$. Kādam $D$ stāvoklim attālums starp šo perpendikulu pamatiem ir vismazākais?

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

![](LV.VOL.2003.11.3A.png){ width=200px }

![](LV.VOL.2003.11.3B.png){ width=200px }

Ievērojam, ka ap četrstūri $EAFD$ var apvilkt riņķa līniju, kuras diametrs ir $AD$, tāpēc
$$EF=AD\cdot\sin\angle BAC.$$
Ja $\angle B<90^{\circ}$ un $\angle C<90^{\circ}$, tad $AD$ mazākais iespējamais garums tiek sasniegts, ja $D$ ir tā **augstuma pamats**, kas vilkts no virsotnes $A$. Ja $\angle B\ge 90^{\circ}$ vai $\angle C\ge 90^{\circ}$, tad $AD$ mazākās iespējamās vērtības **vispār nav** (jo $D$ ir malas $BC$ **iekšējs** punkts); $AD$ ir jo īsāks, jo tuvāk $D$ ir virsotnei $B$, respektīvi, virsotnei $C$ (garākai projekcijai atbilst garākā slīpne).

Tā kā $\sin\angle BAC$ ir konstants pozitīvs lielums, tad šīs pašas atbildes der arī jautājumam par $EF$ mazāko iespējamo garumu.


# <lo-sample/> LV.VOL.2003.11.4

Deviņu ciparu virkni sauc par labu, ja tā vienlaicīgi apmierina šādus divus nosacījumus:

**(A)** tā satur visus ciparus no $1$ līdz $9$,

**(B)** neviens cipars, sākot ar otro, nav par $1$ lielāks nekā iepriekšējais cipars.

Cik ir labu virkņu?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim ar $f(n)$ tādu virkņu skaitu, kas satur katru no cipariem $1$, $2$, ..., $n$ tieši vienu reizi un kurās neviens cipars nav par $1$ lielāks nekā iepriekšējais; šādas virknes sauksim par $n$ – labām virknēm ($n=1;2;3;\ldots;9$).

Mums jāaprēķina $f(9)$. Viegli saprast, ka $f(1)=1$ un $f(2)=1$ (attiecīgās labās virknes ir $1$ un $2,1$).

Mēs pierādīsim, ka pie $1\le n\le 7$
$$(*)\quad f(n+2)=(n+1)\cdot f(n+1)+n\cdot f(n)$$

Ja tas būs pierādīts, tad

$$
f(3)=2\cdot 1+1\cdot 1=3;
$$

$$
f(4)=3\cdot 3+2\cdot 1=11;
$$

$$
f(5)=4\cdot 11+3\cdot 3=53;
$$

$$
f(6)=5\cdot 53+4\cdot 11=309;
$$

$$
f(7)=6\cdot 309+5\cdot 53=2119;
$$

$$
f(8)=7\cdot 2119+6\cdot 309=16687;
$$

$$
f(9)=8\cdot 16687+7\cdot 2119=148329.
$$

Atliek pierādīt $(*)$.  
Katru $(n+2)$ – labu virkni var iegūt vienā no diviem veidiem:

**(A)** vai nu $(n+1)$ – labai virknei pievienojot ciparu $n+2$ jebkurā no $n+1$ vietām (pirms pirmā cipara, starp jebkuriem diviem blakus esošiem cipariem vai pēc pēdējā cipara, tikai ne tieši pēc cipara $n+1$); šādu $(n+2)$ – labu virkņu ir **$(n+1) f(n+1)$**, un tās ir tās, no kurām izsvītrojot ciparu $(n+2)$, iegūst $(n+1)$ – labu virkni,

**(B)** vai arī ņemot virkni $\alpha$, kas pa reizei satur ciparus $1$, $2$, $3$, ..., $n$, $n+1$ un kurā ir **tieši viens** „aizliegtais” blakus esošo ciparu pāris $(k; k+1)$, un ievietojot ciparu $n+2$, starp šiem cipariem $k$ un $k+1$. Tās ir tās $(n+2)$ – labās virknes, no kurām, izsvītrojot ciparu $n+2$, **neiegūst** $(n+1)$ – labu virkni. Ievērosim, ka katram fiksētam $k$ šādu virkņu $\alpha$ ir tieši $f(n)$. Tiešām, šādas virknes $\alpha$ iegūstamas, $n$ – labā virknē aiz $k$ ievietojot $k+1$, bet veco $k+1$ aizstājot ar $k+2$, $k+2$ – ar $k+3$, $k+3$ – ar $k+4$ utt. Tāpat no virknes $\alpha$ izsvītrojot $k+1$ un aizstājot $k+2$ ar $k+1$, $k+3$ – ar $k+2$ utt., iegūst $n$ – labu virkni.  
Tā kā virknē $\alpha$ cipars $k$ var būt jebkurš no cipariem $1$; $2$; ...; $n$ (virknē $\alpha$ ir arī cipars $k+1$), tad šādu virkņu $\alpha$ ir **$n\cdot f(n)$**.  
Līdz ar to formula $(*)$ pierādīta.


# <lo-sample/> LV.VOL.2003.11.5

Pierādīt, ka pozitīviem $a$, $b$ un $c$
$$
\frac{a^3}{a+b}+\frac{b^3}{b+c}+\frac{c^3}{c+a}\ge \frac{ab+ac+bc}{2}.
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

Vispirms pierādīsim nevienādību

$$
\frac{x^2}{x+y}\ge \frac{3x-y}{4},\ \text{ja } x, y>0.
$$

Tiešām, tā ekvivalenta nevienādībai

$$
4x^2\ge 3x^2-xy+3xy-y^2\ \text{jeb } (x-y)^2\ge 0.
$$

No šejienes seko, ka

$$
\frac{x^3}{x+y}\ge \frac{3x^2-xy}{4}.
$$

Saskaitot šīs nevienādības, kur $(x; y)=(a; b), (b; c), (c; a)$, iegūstam

$$
\frac{a^3}{a+b}+\frac{b^3}{b+c}+\frac{c^3}{c+a}\ge \frac{3(a^2+b^2+c^2)-(ab+ac+bc)}{4}.
$$

Tātad pietiek pierādīt nevienādību

$$
\frac{3(a^2+b^2+c^2)-(ab+ac+bc)}{4}\ge \frac{ab+ac+bc}{2}.
$$

Bet tā ar ekvivalentiem pārveidojumiem pārveidojama par nevienādību

$$
(a-b)^2+(b-c)^2+(c-a)^2\ge 0.
$$


# <lo-sample/> LV.VOL.2003.12.1

Vai eksistē

**(A)** tādi naturāli skaitļi $x$, $y$ un $z$, kas lielāki par $1$, ka $x!\cdot y!=z!$?

**(B)** tādi naturāli skaitļi $a$, $b$, $c$, $d$, $e$, kas lielāki par $1$, ka $a!\cdot b!\cdot c!\cdot d!=e!$?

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

**(A)** jā. Piemēram,
$$6!\cdot 7! = 6!\cdot 1\cdot2\cdot3\cdot4\cdot5\cdot(2\cdot3)\cdot7 = 6!\cdot7\cdot(2\cdot4)\cdot(3\cdot3)\cdot(2\cdot5)=10!.$$

**(B)** jā. Viegli pārbaudīt, ka $(k!)! = k!\cdot(k!-1)!$.

Tāpēc $(10!)! = 10!\cdot(10!-1)! = 6!\cdot7!\cdot(10!-1)!$ – esam ieguvuši $a!\cdot b!\cdot c! = d!$. Līdzīgi var iegūt piemēru $x_1!\cdot x_2!\cdot \ldots \cdot x_n! = x_{n+1}!$ jebkuram $n\geq 2$.


# <lo-sample/> LV.VOL.2003.12.2

Telpā doti $4$ punkti, kas neatrodas vienā plaknē. Cik ir trijstūra prizmu, kurām šie $4$ punkti ir virsotnes?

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

**Atbilde:** $24$ prizmas.

Ja $3$ no dotajiem punktiem pieder vienam pamatam, tad jebkuru no tiem var savienot ar šķautni ar ceturto punktu. Iegūstam $C_4^3\cdot3=4\cdot3=12$ prizmas.

Iespējams, ka $2$ punkti pieder vienam prizmas pamatam, bet $2$ – otram. Sadalīt $4$ punktus pa pāriem var $3$ veidos. Ja viens pāris ir $(A;B)$ un otrs $(C;D)$, tad jebkurš no nogriežņiem $AC$, $AD$, $BC$, $BD$ var būt prizmas sānu šķautne, un prizma līdz ar to ir noteikta viennozīmīgi. Šādu prizmu tātad ir $3\cdot4=12$. Ievērojam, ka $12+12=24$.


# <lo-sample/> LV.VOL.2003.12.3

Dots, ka $ABC$ – šaurleņķu trijstūris ar īsāko malu $AB$. No tā virsotnēm vilkti stari perpendikulāri pretējām malām, kuri krusto šīs malas. Uz stariem atlikti punkti $A_1$, $B_1$, $C_1$ tā, ka $AA_1=BC$, $BB_1=AC$, $CC_1=AB$ ($A_1$ atlikts uz stara, kas vilkts no virsotnes $A$, utt.). Zināms, ka $C_1$ atrodas $ABC$ iekšpusē, $A_1$ un $B_1$ – ārpus $ABC$ un $\angle AC_1B=90^{\circ}$. Pierādiet, ka punkti $A_1$, $B_1$, $C_1$ atrodas uz vienas taisnes.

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

![](LV.VOL.2003.12.3A.png){ width=200px }

Skaidrs, ka stari $AA_1$, $BB_1$, $CC_1$ krustojas $\triangle ABC$ augstumu krustpunktā. Novelkam taisnes nogriežņus $AC_1$ un $BC_1$. Ievērojam, ka $\angle ABB_1=\angle C_1CA$ kā leņķi ar savstarpēji perpendikulārām malām. No šejienes izriet, ka $\triangle ABB_1=\triangle C_1CA$ pēc pazīmes mlm. Tāpēc $AC_1=B_1A$. Vienādo trijstūru $ABB_1$ un $C_1CA$ atbilstošās malas $B_1B$ un $AC$, kā arī $BA$ un $CC_1$ ir savstarpēji perpendikulāras; tā kā šie trijstūri ir vienādi orientēti, tad tie iegūti viens no otra ar pagriezienu par $90^{\circ}$. Tāpēc $C_1A\perp AB_1$ (perpendikulāras arī trešās malas). Tātad $\triangle C_1AB_1$ ir vienādsānu taisnleņķa trijstūris un $\angle AC_1B_1=45^{\circ}$. Līdzīgi pierāda, ka $\angle BC_1A_1=45^{\circ}$. Tāpēc

$$\angle AC_1B_1+\angle AC_1B+\angle BC_1A_1=180^{\circ},$$

t.i., punkti $B_1$, $C_1$, $A_1$ atrodas uz vienas taisnes.

**Piezīme.** To, ka $C_1A\perp AB_1$, var pierādīt arī bez pagrieziena izmantošanas, „skaitļošanas” ceļā.


# <lo-sample/> LV.VOL.2003.12.4

“Tabulā”
$$
\begin{array}{ccccc}
1 & 2 & 3 & 4 & 5\\
 & 3 & 5 & 7 & 9\\
 & & 8 & 12 & 16\\
 & & & 20 & 28\\
 & & & & 48
\end{array}
$$
augšējā rindiņā pēc kārtas izrakstīti naturāli skaitļi no $1$ līdz $5$; nākošajās rindiņās katrs skaitlis vienāds ar abu virs tā uzrakstīto skaitļu summu. Kāds skaitlis atrodas apakšējā “virsotnē” tabulā, kas veidota līdzīgi un kuras augšējā rindiņā izrakstīti naturāli skaitļi no $1$ līdz $2003$ ieskaitot?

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

Pieņemsim, ka apskatāmā tabula uzrakstīta ar zilu krāsu. „Uzliksim” tai virsū ar sarkanu krāsu veidotu tabulu, kuras augšējā rindā no kreisās uz labo uzrakstīti skaitļi $2003$; $2002$; $2001$; ...; $3$; $2$; $1$, bet tālāk tabula veidota pēc tā paša likuma kā „zilā” tabula. Saskaitīsim katrus divus skaitļus, kas uzklājušies viens otram. Augšējā rinda tātad sastāv no $2004$; $2004$; ...; $2004$. Viegli saprast, ka „summas tabulā” $T$ katra nākošā rinda veidojas pēc tā paša likuma kā uzdevuma nosacījumos dotajā. Tāpēc $2$. rinda sastāv no $2002$ skaitļiem, katrs no kuriem ir $2004\cdot2$; $3$. rinda sastāv no $2001$ skaitļa, katrs no kuriem ir $2004\cdot2^2$, utt. Tātad tabulā $T$ apakšējā virsotnē atrodas skaitlis $2004\cdot2^{2002}$.

Tā kā tas ir divu vienādu (zilajā un sarkanajā tabulā apakšā esošo skaitļu) summa, tad zilajā tabulā apakšā atrodas skaitlis $2^{2001}\cdot2004$.

## Atrisinājums-2

Ar matemātisko indukciju viegli pierādīt: ja augšējā rindiņā atrodas $n$ skaitļi $x_1$, $x_2$, ..., $x_n$, tad tabulas apakšā veidojas skaitlis

$$
C_{n-1}^{0}\cdot x_1+C_{n-1}^{1}\cdot x_2+\ldots+C_{n-1}^{n-1}\cdot x_n
$$

(Induktīvajā pārejā izmanto faktu, ka skaitļu $x_1$, $x_2$, ..., $x_n$, $x_{n+1}$ radīto skaitli iegūst, saskaitot komplektu $x_1$, $x_2$, ..., $x_n$ un $x_2$, $x_3$, ..., $x_{n+1}$ radītos skaitļus).

Tātad mums jāaprēķina izteiksmes

$$
1\cdot C_{2002}^{0}+2\cdot C_{2002}^{1}+3\cdot C_{2002}^{2}+\ldots+2003\cdot C_{2002}^{2002}
$$

vērtība. Šī summa izsakāma kā

$$
\left(C_{2002}^{0}+C_{2002}^{1}+\ldots+C_{2002}^{2002}\right)+\left(1\cdot C_{2002}^{1}+2\cdot C_{2002}^{2}+\ldots+2002\cdot C_{2002}^{2002}\right).
$$

Pirmās iekavas vērtība ir $2^{2002}$. Otrā iekava acīmredzami izsaka veidu skaitu, kuros no $2002$ deputātiem var izvēlēties komisiju, ja komisijā jāizvēlas arī priekšsēdētājs. To var izdarīt šādi: izvēlēties priekšsēdētāju un pēc tam jebkuru apakškopu no atlikušajiem $2001$ deputātiem. Dažādo iespēju skaits tātad ir

$$
2002\cdot 2^{2001}.
$$

Tāpēc prasītā summa ir $2^{2002}+2002\cdot 2^{2001}=2\cdot 2^{2001}+2002\cdot 2^{2001}=2004\cdot 2^{2001}$.


# <lo-sample/> LV.VOL.2003.12.5

Atrisināt reālos skaitļos vienādojumu sistēmu
$$
\begin{cases}
x^2+y^2+z^2=2,\\
x+y+z=2+xyz.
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

Viegli redzēt, ka $(1;\ 1;\ 0)$, $(1;\ 0;\ 1)$, $(0;\ 1;\ 1)$ ir atrisinājumi. Pierādīsim, ka citu atrisinājumu nav.

Apzīmēsim $x\cdot y=a$, $x\cdot z=b$, $y\cdot z=c$, $x+y+z=s$, $x\cdot y\cdot z=r$.

Sistēmas pirmo vienādojumu var pārveidot par

$$
x^2+(y-z)^2=2-2c.
$$

Tāpēc $c\le 1$. Līdzīgi iegūstam $a\le 1$ un $b\le 1$. Tāpēc $(1-a)(1-c)(1-b)\ge 0$. Bet

$$
(1-a)(1-c)(1-b)=1-(a+b+c)+(ab+ac+bc)-abc=
$$

$$
=1-\frac{1}{2}\left[(x+y+z)^2-\left(x^2+y^2+z^2\right)\right]+xyz(x+y+z)-x^2y^2z^2=
$$

$$
=1-\frac{1}{2}\left(s^2-2\right)+sr-r^2=2-\frac{1}{2}(s-r)^2-\frac{1}{2}r^2.
$$

Tāpēc $2-\frac{1}{2}(s-r)^2-\frac{1}{2}r^2\ge 0$ un $\frac{1}{2}(s-r)^2\le 2-\frac{1}{2}r^2\le 2$, tātad $|s-r|\le 2$. Bet no sistēmas otrā vienādojuma seko $s-r=2$. Tāpēc nevienādības $|s-r|\le 2$ vietā patiesībā ir vienādība, tātad $2-\frac{1}{2}r^2=2$ un $r=0$. Tātad viens no skaitļiem (vismaz!) $x$, $y$, $z$ ir $0$. Ja, piemēram, $z=0$, tad sistēma pārveidojas par $x^2+y^2=2$, $x+y=2$, no kurienes viegli seko $x=y=1$. Līdzīgi analizē gadījumus $x=0$ un $y=0$.
