# <lo-sample/> LV.VOL.2000.9.1

Dots, ka $n$ - vesels skaitlis. Cik daudzi no skaitļiem $n^2+1$, $n(n+1)$ un $3n^3-2$ ir pāra skaitļi?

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

Katram veselam $n$ vai nu $n$, vai $n+1$ ir pāra skaitlis. Tāpēc $n(n+1)$ vienmēr ir pāra skaitlis. Ja $n$ - pāra, tad $n^2+1$ ir nepāra, bet $3n^3-2$ ir pāra. Ja $n$ - nepāra, tad $n^2+1$ ir pāra, bet $3n^3-2$ ir nepāra. Tātad vienmēr ir $2$ pāra skaitļi.


# <lo-sample/> LV.VOL.2000.9.2

Skaitļi $a$, $b$, $c$ visi ir dažādi. Bez tam eksistē tāds skaitlis $d$, ka $a^3+a\cdot d=b^3+b\cdot d=c^3+c\cdot d$. Pierādīt, ka $a+b+c=0$.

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

Ja $a^3+ad=b^3+bd$, tad $(a^3-b^3)+d(a-b)=0$ jeb $(a-b)(a^2+ab+b^2+d)=0$. Tā kā $a-b\ne0$, tad $a^2+ab+b^2=-d$. Līdzīgi iegūst $a^2+ac+c^2=-d$ (izmantojot $a-c\ne0$). No vienādības

$$a^2+ab+b^2=a^2+ac+c^2 \text{ seko}$$

$$b^2-c^2+a(b-c)=0 \text{ jeb } (b-c)(a+b+c)=0.$$

Tā kā $b-c\ne0$, tad $a+b+c=0$.


# <lo-sample/> LV.VOL.2000.9.3

No trijstūra $\triangle ABC$ virsotnes $B$ novilkti perpendikuli pret trijstūra leņķu $A$ un $C$ bisektrisēm; šo perpendikulu pamati ir attiecīgi $A_1$ un $C_1$. Pierādīt, ka $2\cdot A_1C_1=AB+BC-AC$.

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

![](LV.VOL.2000.9.3A.png){ width=400px }

2.zīm.

Pagarināsim $BC_1$ un $BA_1$ līdz krustpunktiem $C_2$ resp. $A_2$ ar taisni $AC$. Tā kā trijstūrī $BCC_2$ nogrieznis $CC_1$ ir gan bisektrise, gan augstums, tad tas ir vienādsānu trijstūris; tāpēc $CC_2=BC$. Līdzīgi $AA_2=AB$. Bez tam $C_1$ un $A_1$ ir $BC_2$ resp. $BA_2$ viduspunkti, tāpēc $A_1C_1$ ir $\triangle A_2BC_2$ viduslīnija. Atliek ievērot, ka $C_2A_2=CC_2+AA_2-AC=BC+AB-AC$, tātad $2A_1C_1=BC+AB-AC$, k.b.j.

Pilnīgā risinājumā jāaplūko arī gadījumi, kad abi punkti $A_2$ un $C_2$ pieder malai $AC$ vai arī abi atrodas ārpus tās.


# <lo-sample/> LV.VOL.2000.9.4

Kurus no skaitļiem $1$; $55$; $56$; $7$; $36$ var izsacīt formā $\frac{1}{a_1}+\frac{2}{a_2}+\ldots+\frac{10}{a_{10}}$, kur $a_1$, $a_2$, $\ldots$, $a_{10}$ - naturāli skaitļi, starp kuriem var būt arī vienādi?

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

Ievērosim, ka $1+2+\ldots+10=55$. Tāpēc

**(A)** skaitli $1$ var iegūt, ņemot $a_1=a_2=\ldots=a_{10}=55$,

**(B)** skaitli $55$ var iegūt, ņemot $a_1=a_2=\ldots=a_{10}=1$,

**(C)** skaitli $56$ nevar iegūt, jo vislielākā vērtība iegūstama ar vismazākajiem saucējiem, un tā ir $55$,

**(D)** ņemot $a_6=1$ un citus $a_i=49$ ($i\ne6$), iegūstam summu

$$\frac{1+2+3+4+5+7+8+9+10}{49}+\frac{6}{1}=\frac{49}{49}+\frac{6}{1}=7,$$

**(E)**

$$\frac{1}{1}+\frac{2}{2}+\frac{3}{1}+\frac{4}{4}+\frac{5}{5}+\frac{6}{6}+\frac{7}{7}+\frac{8}{1}+\frac{9}{1}+\frac{10}{1}=1+1+3+1+1+1+1+8+9+10=36.$$

Piezīme: var pierādīt, ka formā $\frac{1}{a_1}+\frac{2}{a_2}+\ldots+\frac{n}{a_n}$ var izsacīt visus naturālos skaitļus no $\left[1;\frac{n(n+1)}{2}\right]$ un nekādus citus.


# <lo-sample/> LV.VOL.2000.9.5

Kvadrāts sastāv no $8\times 8$ vienādām kvadrātiskām rūtiņām. To sagrieza daļās pa rūtiņu līnijām. Kāds lielākais skaits iegūto daļu var būt no $5$ rūtiņām sastāvoši "krusti" (skat. 1. zīm.)?

![](LV.VOL.2000.9.5.png){ width=150px }

1. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

"Krusti" nevar saturēt kvadrāta stūra rūtiņas, un pie katras malas var pieskarties augstākais divi krusti (citādi šai malai blakus esošā "rūtiņu līnijā" jābūt vismaz $9$ rūtiņām - pretruna).

![](LV.VOL.2000.9.5A.png){ width=350px }

✧ $9$ rūtiņas

3.zīm.

Tāpēc bez stūra rūtiņām krustos nevar ietilpt arī vēl $\ge 4$ citas rūtiņas pie katras malas. Tāpēc krustos neietilpst $\ge 4\cdot 4+4=20$ rūtiņas, un tajos ietilpst $\le 64-20=44$ rūtiņas.

Tā kā katrs krusts satur $5$ rūtiņas un $9\cdot 5=45>44$, tad nevar ievietot vairāk par $8$ krustiem. Astoņu krustu ievietojumu skat. 4.zīmējumā.

![](LV.VOL.2000.9.5B.png){ width=200px }

4.zīm.


# <lo-sample/> LV.VOL.2000.10.1

Vienādojumam $x^2-2\cdot a\cdot x-a=0$ ir divas dažādas reālas saknes $x_1$ un $x_2$. Pierādīt, ka $2\cdot a\cdot x_1+x_2^2>a$.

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

Ja $a=0$, tad vienādojumam ir divas vienādas saknes, tāpēc $a\ne 0$. Tā kā $x_2$ ir sakne, tad $x_2^2-2ax_2-a=0$ un $x_2^2=2ax_2+a$. Tāpēc

$$2ax_1+x_2^2=2ax_1+2ax_2+a=2a(x_1+x_2)+a=2a\cdot 2a+a=4a^2+a>a.$$


# <lo-sample/> LV.VOL.2000.10.2

Kādu mazāko naturālo skaitli var iegūt kā vērtību, ievietojot iekavas izteiksmē $15:14:13:12:11:10:9:8:7:6:5:4:3:2$?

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

Sadalot visus skaitļus $15; 14; 13; \ldots; 3; 2$ pirmskaitļu reizinājumā, kopā ir $11$ divnieki, $6$ trijnieki, $3$ piecinieki, $2$ septītnieki un pa vienam reizinātājam $11$ un $13$. Lai kā arī saliktu iekavas, tie kaut kā sadalīsies starp skaitītāju un saucēju, pie tam gan divnieku, gan piecinieku, gan $11$ un $13$ vai nu skaitītājā, vai saucējā būs vairāk. Lai izteiksmes vērtība būtu naturāls skaitlis, tiem jābūt vairāk skaitītājā. Arī trijniekiem un septītniekiem jāsadalās vai nu vienādi, vai jābūt vairāk skaitītājā. Tāpēc iegūstamā naturālā vērtība nevar būt mazāka par $2\cdot 5\cdot 11\cdot 13=1430$. To, ka vērtība $1430$ ir iegūstama, parāda piemērs

$$15:(14:13:12:11:10):(9:8:7):6:5:(4:3):2=1430.$$


# <lo-sample/> LV.VOL.2000.10.3

Trijstūrī $\triangle ABC$ zināms, ka $\angle CAB=45^{\circ}$ un $\angle CBA=30^{\circ}$. Punkts $M$ ir malas $BC$ viduspunkts. Aprēķināt $\angle AMC$.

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

![](LV.VOL.2000.10.3A.png){ width=350px }

5. zīm.

Novelkam augstumu $CH$ un savienojam $H$ ar $M$. Tad $\triangle AHC$ ir vienādsānu taisnleņķa trijstūris, tāpēc $AH = HC$. Tā kā $\angle CBA = 30^{\circ}$, tad $BC=2HC$; tātad $MC = MH = MB = CH = HA$.

Tāpēc $\triangle CHM$ ir regulārs un $\angle CHM = 60^{\circ}$; tāpēc $\angle AHM = 90^{\circ} + 60^{\circ} = 150^{\circ}$. No vienādsānu trijstūra $AHM$ seko $\angle AMH = 15^{\circ}$. Tāpēc $\angle AMC = \angle HMC - \angle AMH = 60^{\circ} - 15^{\circ} = 45^{\circ}$.


# <lo-sample/> LV.VOL.2000.10.4

Dots, ka $x$, $y$, $z$ - pozitīvi skaitļi.

**(A)** pierādīt, ka $x^2+y^2+z^2\ge x\cdot y+x\cdot z+y\cdot z$,

**(B)** pieņemsim, ka $x+y+z\ge x\cdot y\cdot z$. Pierādīt, ka $x^2+y^2+z^2\ge x\cdot y\cdot z$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** nevienādība tieši seko no acīmredzama fakta

$$
\frac{1}{2}(x-y)^2 + \frac{1}{2}(x-z)^2 + \frac{1}{2}(y-z)^2 \ge 0.
$$

**(B)** pieņemsim no pretējā, ka $x^2 + y^2 + z^2 < xyz$.

Tad $x^2 < xyz$, tātad $x<yz$. Līdzīgi $y<xz$ un $z<xy$. Tāpēc $x+y+z < xy + xz + yz$. Saskaņā ar **(A)** punktu no šejienes seko, ka $x+y+z < x^2 + y^2 + z^2$, un saskaņā ar pieņēmumu no šejienes seko, ka $x+y+z < xyz$ - pretruna ar doto.


# <lo-sample/> LV.VOL.2000.10.5

Kvadrāts sastāv no $16\times 16$ vienādām kvadrātiskām rūtiņām. Katrā no $13$ krāsām nokrāsotas tieši $5$ rūtiņas, pie tam katrai krāsai šīs $5$ rūtiņas var apzīmēt ar burtiem $a$, $b$, $c$, $d$, $e$ tā, ka rūtiņām $a$ un $b$, $b$ un $c$, $c$ un $d$, $d$ un $e$ ir pa kopējai malai. Pierādiet, ka kādā rūtiņu rindā vai kādā rūtiņu kolonnā sastopamas vismaz $3$ dažādas krāsas. Vai uzdevuma apgalvojums paliek spēkā, ja pavisam izmantotas tikai $12$ dažādas krāsas?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Visi vienā krāsā nokrāsotie apgabali ir kādā no zīmējumā parādītajām $8$ formām (tās iegūtas ar pilno pārlasi):

![](LV.VOL.2000.10.5A.png){ width=350px }

6. zīm.

Viegli pārliecināties: projicējot katru no šiem $8$ apgabaliem uz kvadrāta divām neparalēlām malām, projekciju kopgarums ir vismaz $5$.

Projicēsim visus $13$ apgabalus uz kvadrāta divām neparalēlām malām. Projekciju kopgarums ir vismaz $13\cdot 5 = 65$. Abu malu kopgarums ir $16 + 16 = 32$. Tā kā $65>32\cdot 2$, tad vismaz vienā vietā projicēsies $\ge 3$ apgabali. Atbilstošā rūtiņu rinda vai kolonna saturēs vismaz $3$ krāsu rūtiņas.

Ja izmantotas tikai $12$ krāsas, uzdevuma apgalvojums nepaliek spēkā. Aplūkosim sekojošu zīmējumu:

![](LV.VOL.2000.10.5B.png){ width=100px }

7. zīm.

Katra rūtiņu rinda (kolonna) te satur augstākais divu krāsu rūtiņas. Novietojot $16\cdot16$ kvadrāta iekšienē trīs šādus kvadrātus "pa diagonāli",

![](LV.VOL.2000.10.5C.png){ width=100px }

8. zīm.

iegūstam vajadzīgo izvietojumu $12$ apgabaliem.


# <lo-sample/> LV.VOL.2000.11.1

Dots, ka $0\le a_1, a_2, \ldots, a_{2000}\le 20$. Pierādīt, ka

$$
\sqrt{a_1+\sqrt{a_2+\sqrt{a_3+\ldots+\sqrt{a_{1999}+\sqrt{a_{2000}}}}}}<5.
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

Tā kā $a_{2000}\le 20$, tad $\sqrt{a_{2000}}<5$. Tāpēc $a_{1999}+\sqrt{a_{2000}}<25$. Tāpēc $\sqrt{a_{1999}+\sqrt{a_{2000}}}<5$. Tāpēc $a_{1998}+\sqrt{a_{1999}+\sqrt{a_{2000}}}<25$, utt. Formālā spriedumā var lietot matemātisko indukciju.


# <lo-sample/> LV.VOL.2000.11.2

Dots, ka $a$ un $b$ - naturāli skaitļi. Ir zināms arī, ka izteiksmes $a+\frac{b}{a}-\frac{1}{b}$ vērtība ir naturāls skaitlis. Pierādīt, ka šīs izteiksmes vērtība ir kāda naturāla skaitļa kvadrāts.

Vai jebkuram naturālam $n$ var atrast tādus naturālus $a$ un $b$, ka $a+\frac{b}{a}-\frac{1}{b}=n^2$?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $n\in\mathbb{N}$, varam paņemt $a=n^2$ un $b=n$; tad $a+\frac{b}{a}-\frac{1}{b}=n^2$.

Pieņemsim, ka $a+\frac{b}{a}-\frac{1}{b}\in\mathbb{N}$; tad arī skaitlis $a\left(a+\frac{b}{a}-\frac{1}{b}\right)=a^2+b-\frac{a}{b}\in\mathbb{N}$. Tāpēc $a$ dalās ar $b$ un $a=n\cdot b$. Iegūstam, ka $a+\frac{b}{a}-\frac{1}{b}=nb+\left(\frac{1}{n}-\frac{1}{b}\right)$ ir naturāls skaitlis. Ja $n=1$, tad jābūt arī $b=1$ un otrādi; tad apskatāmās izteiksmes vērtība ir $1=1^2$. Ja $n>1$ un $b>1$, tad $\left|\frac{1}{n}-\frac{1}{b}\right|<1$; lai $nb+\left(\frac{1}{n}-\frac{1}{b}\right)$ būtu naturāls skaitlis, jābūt $n=b$, un tad izteiksmes $a+\frac{b}{a}-\frac{1}{b}$ vērtība ir $n\cdot b+\left(\frac{1}{n}-\frac{1}{b}\right)=n^2$.


# <lo-sample/> LV.VOL.2000.11.3

Riņķa līnijā ievilkts kvadrāts $ABCD$. Tā iekšpusē ņemts punkts $M$. Stari $AM$, $BM$, $CM$, $DM$ krusto riņķa līniju atbilstoši punktos $A_1$, $B_1$, $C_1$, $D_1$. Pierādīt, ka $A_1B_1\cdot C_1D_1=A_1D_1\cdot B_1C_1$.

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

![](LV.VOL.2000.11.3A.png){ width=200px }

9.zīm.

![](LV.VOL.2000.11.3B.png){ width=150px }

10.zīm.

No ievilkto leņķu īpašībām seko, ka $\triangle XMZ \sim \triangle YMT$ (10.zīm.), tāpēc $\frac{XZ}{YT}=\frac{XM}{YM}=\frac{ZM}{TM}$. No šejienes iegūstam (skat. 9.zīm.)

$$
\frac{A_1B_1}{AB}=\frac{MB_1}{MA}\qquad (1)
$$

$$
\frac{B_1C_1}{BC}=\frac{MB_1}{MC}\qquad (2)
$$

$$
\frac{C_1D_1}{CD}=\frac{MD_1}{MC}\qquad (3)
$$

$$
\frac{D_1A_1}{DA}=\frac{MD_1}{MA}\qquad (4)
$$

No $(1)$ un $(3)$ sareizinot iegūstam $\frac{A_1B_1}{AB}\cdot\frac{C_1D_1}{CD}=\frac{MB_1}{MA}\cdot\frac{MD_1}{MC}$; līdzīgi no $(2)$ un $(4)$ iegūstam $\frac{B_1C_1}{BC}\cdot\frac{D_1A_1}{DA}=\frac{MB_1}{MC}\cdot\frac{MD_1}{MA}$.

Tāpēc $\frac{A_1B_1}{AB}\cdot\frac{C_1D_1}{CD}=\frac{B_1C_1}{BC}\cdot\frac{D_1A_1}{DA}$. Tā kā $AB=BC=CD=DA$, no šejienes seko vajadzīgais.


# <lo-sample/> LV.VOL.2000.11.4

Doti seši dažādi iracionāli skaitļi. Pierādīt, ka no tiem var izvēlēties $3$ skaitļus (apzīmēsim tos ar $x$, $y$, $z$) tā, ka visi trīs skaitļi $x+y$, $x+z$, $y+z$ ir iracionāli.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<u>Lemma.</u> Ja katri $2$ no sešiem punktiem savienoti ar baltu vai sarkanu līniju, tad eksistē $3$ tādi punkti, kas visi savā starpā savienoti ar vienas un tās pašas krāsas līnijām.

<u>Pierādījums.</u> Ņemam vienu punktu $A$. No tā iziet vismaz $3$ līnijas vienā krāsā; pieņemsim, ka līnijas $AM$, $AN$ un $AK$ ir baltas. Ja kaut viena no līnijām $MN$, $MK$, $NK$ ir balta, iegūstam baltu trijstūri; ja tās visas ir sarkanas, iegūstam sarkanu trijstūri $MNK$. Lemma pierādīta.

Attēlosim tagad dotos $6$ iracionālos skaitļus ar punktiem. Savienosim divus punktus ar baltu līniju, ja attiecīgo skaitļu summa ir racionāls skaitlis, un ar sarkanu, ja tā ir iracionāls skaitlis. Saskaņā ar lemmu eksistē "vienkrāsains" trijstūris. Pierādīsim, ka tas nevar būt balts. Tiešām, ja $\alpha+\beta=c$, $\alpha+\gamma=b$ un $\beta+\gamma=a$ ($a$, $b$, $c$ - racionāli), tad $\alpha=\frac{c+b-a}{2}$ - racionāls skaitlis, un tā ir pretruna. Tātad "vienkrāsainais" trijstūris ir sarkans, kas dod vajadzīgos $3$ skaitļus.


# <lo-sample/> LV.VOL.2000.11.5

Uz riņķa līnijas atzīmēti $100$ punkti. Tiem pierakstīti naturāli skaitļi no $1$ līdz $100$ (katram punktam cits skaitlis). Pierādīt, ka visus punktus var pa pāriem savienot ar $50$ hordām tā, ka nekādām divām hordām nav kopīgu punktu un katras hordas galos ierakstīto skaitļu starpība nepārsniedz $74$ (no lielākā skaitļa atņemam mazāko).

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sauksim skaitļus $1;\ 2;\ 3;\ \ldots;\ 25$ un $76;\ 77;\ \ldots;\ 100$ par malējiem, bet skaitļus $26;\ 27;\ \ldots;\ 74;\ 75$ par vidējiem. Aplūkosim visus iespējamos $50$ hordu komplektus, kur katra horda savieno vienu vidējo un vienu malējo skaitli un katrs skaitlis ir ar kādu savienots; šādu komplektu ir galīgs skaits. Izvēlēsimies komplektu ar vismazāko hordu garumu summu (ja tādi ir vairāki, tad ņemam jebkuru no tiem). Mēs apgalvojam, ka nekādas divas hordas nekrustojas. Tiešām, ja tās krustotos (skat. 11.zīm.), tad

$$
V_1M_1+V_2M_2=V_1O+OM_1+V_2O+OM_2=
$$

$$
=(V_1O+OM_2)+(V_2O+OM_1)>V_1M_2+V_2M_1,
$$

un tā ir pretruna ar hordu komplekta garumu summas minimalitāti.

![](LV.VOL.2000.11.5A.png){ width=200px }

11.zīm.

Atliek ievērot, ka starpība starp malējo un vidējo skaitli nav lielāka par $74$.


# <lo-sample/> LV.VOL.2000.12.1

Dots, ka $\alpha$ un $\beta$ ir šauri leņķi un $\sin^2\alpha+\sin^2\beta=\cos^2\alpha+\cos^2\beta$. Pierādīt, ka $\alpha+\beta=90^{\circ}$.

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

Doto vienādību pārveidojam par

$$(\cos^2\alpha-\sin^2\alpha)+(\cos^2\beta-\sin^2\beta)=0$$

un tālāk par

$$\cos 2\alpha+\cos 2\beta=0,$$

$$2\cos(\alpha+\beta)\cos(\alpha-\beta)=0.$$

Ja $\alpha$ un $\beta$ ir šauri leņķi, tad $|\alpha-\beta|<90^{\circ}$ un $\cos(\alpha-\beta)\ne0$.

Tāpēc $\cos(\alpha+\beta)=0$, $\alpha+\beta=90^{\circ}+180^{\circ}\cdot n$, $n\in\mathbb{Z}$. Tā kā $\alpha$, $\beta$ — šauri leņķi, tad der tikai $\alpha+\beta=90^{\circ}$.

Iespējami daudzi citi risinājumi.


# <lo-sample/> LV.VOL.2000.12.2

Aplūkosim vienādojumu sistēmu

$$
\begin{cases}
x^3=2y-1,\\
y^3=2z-1,\\
z^3=2x-1.
\end{cases}
$$

**(A)** atrast vienu tās atrisinājumu reālos skaitļos,

**(B)** atrast trīs tās atrisinājumus reālos skaitļos,

**(C)** pierādīt, ka sistēmai nav vairāk par trim atrisinājumiem reālos skaitļos.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Acīmredzami, der $x=y=z=1$.

**(B)** Meklēsim atrisinājumus, kur $x=y=z$. Tad sistēma ekvivalenta ar vienādojumu $x^3-2x+1=0$ jeb ar $(x-1)(x^2+x-1)=0$. No šejienes iegūstam atrisinājumus $x=y=z=1$ un $x=y=z=\frac{-1\mp\sqrt{5}}{2}$.

**(C)** Ja $x<y$, tad $x^3<y^3$; tāpēc no pirmā un otrā vienādojuma seko $y<z$. Līdzīgi no otrā un trešā vienādojuma seko $z<x$. Nevienādības $x<y<z<x$ dod pretrunu. Līdzīgi pretrunu iegūst, ja pieņem, ka $x>y$. Tāpēc jābūt $x=y$; tad no pirmā un otrā vienādojuma $y=z$, un esam nonākuši pie **(B)** gadījuma.


# <lo-sample/> LV.VOL.2000.12.3

Trijstūra $\triangle ABC$ iekšpusē ņemts punkts $T$. Caur to novilktas taisnes paralēli $ABC$ malām. Šo taišņu krustpunkti ar $ABC$ malām atrodas uz vienas riņķa līnijas. Trijstūra $ABC$ virsotnes un minētie $6$ krustpunkti uz $ABC$ kontūra atrodas secībā $A$, $C_1$, $C_2$, $B$, $A_1$, $A_2$, $C$, $B_1$, $B_2$.

**(A)** pierādīt, ka trijstūris $\triangle C_1A_1B_1$ līdzīgs trijstūrim $\triangle ABC$,

**(B)** pierādīt, ka trijstūri $\triangle A_1B_1C_1$ un $\triangle A_2B_2C_2$ ir savā starpā vienādi.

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

![](LV.VOL.2000.12.3A.png){ width=300px }

12.zīm.

**(A)** Tā kā loki starp paralēlām hordām ir vienādi, tad $\overset{\frown}{C_2A_1}=\overset{\frown}{A_2B_1}=\overset{\frown}{B_2C_1}$ (12.zīm.) Tāpēc

$$\angle A_1C_1B_1=\frac{1}{2}\left(\overset{\frown}{A_1A_2}+\overset{\frown}{A_2B_1}\right)$$

$$=\frac{1}{2}\left(\overset{\frown}{A_1A_2}+\overset{\frown}{C_1B_2}\right)=\angle C_1TB_2.$$

Tā kā $AC_1TB_2$ ir paralelograms, tad $\angle A_1C_1B_1=\angle C_1AB_2=\angle BAC$. Līdzīgi pierāda, ka $\angle C_1A_1B_1=\angle ABC$. Prasītā līdzība seko no pazīmes LL.

**(B)** Tāpat kā **(A)** pierāda, ka $\triangle A_2B_2C_2$ ir līdzīgs ar $\triangle ABC$. Tāpēc $\triangle A_1B_1C_1$ un $\triangle A_2B_2C_2$ ir līdzīgi savā starpā. Tā kā tiem ir vienādi apvilktās riņķa līnijas rādiusi (tie ir ievilkti vienā un tai pašā riņķa līnijā), tad tie ir vienādi savā starpā.


# <lo-sample/> LV.VOL.2000.12.4

Komisijā ir $7$ cilvēki. Ierodoties uz sēdi, daži no viņiem sarokojās. Kāds ir mazākais iespējamais sarokošanos skaits, lai no katriem trim komisijas locekļiem varētu atrast divus, kas savā starpā sarokojušies?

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

Komisijas locekļus attēlosim ar punktiem, bet sarokošanos — ar līniju starp atbilstošajiem punktiem.

Parādīsim, ka meklētais minimums ir $9$.

**A.** Kā redzams 13.zīm., ar $9$ līnijām pietiek.

![](LV.VOL.2000.12.4A.png){ width=100px }

13. zīm.

Tiešām, no jebkuriem $3$ punktiem divi atrodas vienā daļā, un tie ir savā starpā savienoti.

**B.** Pieņemsim, ka novilktas $8$ līnijas. Tad ir $16$ līniju gali. Tā kā $7\cdot 3=21>16$, tad eksistē punkts, no kura iziet ne vairāk kā $2$ līnijas. Tālāk šķirojam iespējas.

**B1)** No šī punkta neiziet neviena līnija. Tad visiem citiem punktiem jābūt pa pāriem savienotiem, un tad līniju ir $C_6^2=15$ — pretruna.

**B2)** No šī punkta — sacīsim, $A$ — iziet viena līnija uz punktu $B$. Tad $A$ nav savienots ar $5$ citiem punktiem. Visiem šiem $5$ punktiem jābūt pa pāriem savienotiem, tātad līniju ir $1+C_5^2=11$ — pretruna.

**B3)** No šī punkta, sacīsim, no $A$, iziet $2$ līnijas. Tad $A$ nav savienots ar $4$ citiem punktiem. Visiem šiem punktiem jābūt pa pāriem savienotiem. Tas jau dod $2+C_4^2=8$ līnijas, tātad citu līniju vairs nav.

![](LV.VOL.2000.12.4B.png){ width=150px }

Skaidri redzams, ka trīs nesavienotus punktus var izvēlēties $4$ veidos: $B$, $C$ un jebkurš punkts no “četrinieka”. Iegūta pretruna.


# <lo-sample/> LV.VOL.2000.12.5

Doti $12$ dažādi naturāli skaitļi. Katriem $5$ no tiem mazākais kopīgais dalāmais ir viens un tas pats skaitlis $M$. Ir zināms, ka no dotajiem $12$ skaitļiem var izvēlēties $x$ skaitļus tā, ka katri divi no izvēlētajiem ir savstarpēji pirmskaitļi.

**(A)** pierādīt, ka $x\le 4$,

**(B)** pierādīt: var gadīties, ka $x=4$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim no pretējā, ka izdevies izvēlēties $5$ skaitļus, kas ir pa pāriem savstarpēji pirmskaitļi; apzīmēsim tos ar $a_1$, $a_2$, $a_3$, $a_4$, $a_5$. Šo skaitļu MKD ir $a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$, tāpēc jebkuru piecu skaitļu MKD ir $a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$. Apzīmēsim ar $y$ patvaļīgu no mūsu $12$ skaitļiem, kas nav ne $a_1$, ne $a_2$, ..., ne $a_5$. Apskatīsim $5$ skaitļus $y$, $a_2$, $a_3$, $a_4$, $a_5$. To MKD noteikti satur reizinājumu $a_2\cdot a_3\cdot a_4\cdot a_5$ un vēl tos pirmreizinātājus, kas jāpievieno, lai šis MKD dalītos ar $y$. No otras puses, šis MKD ir $(a_2\cdot a_3\cdot a_4\cdot a_5)\cdot a_1$. Tāpēc $a_1$ noteikti ieiet kā reizinātājs skaitlī $y$, tātad $y$ dalās ar $a_1$. Līdzīgi pierāda, ka $y$ dalās ar $a_2$, ..., ar $a_5$; tā kā $a_1$, ..., $a_5$ ir pa pāriem savstarpēji pirmskaitļi, tad $y$ dalās ar $a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$. Tāpēc $y\ge a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$. No otras puses, $\operatorname{MKD}(y,a_2,\ldots,a_5)=a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$, tāpēc $a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$ dalās ar $y$ un tātad $a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5\ge y$. Tāpēc $y=a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$. Iznāk, ka <u>katrs</u> mūsu kopas skaitlis, kas nav $a_1$, $a_2$, $a_3$, $a_4$, $a_5$, ir vienāds ar $a_1\cdot a_2\cdot a_3\cdot a_4\cdot a_5$. Tā ir pretruna.

**(B)** Pieņemsim, ka $p_1$, $p_2$, ..., $p_8$ ir dažādi pirmskaitļi. Apskatām skaitļus

$$p_1,\quad p_2,\quad p_3,\quad p_4\cdot p_5\cdot p_6\cdot p_7\cdot p_8,$$

kā arī visus šo $8$ pirmskaitļu reizinājumus pa $7$. Kopā mums ir $4+8=12$ skaitļi; pirmie $4$ no tiem ir pa pāriem savstarpēji pirmskaitļi. Aplūkosim patvaļīgus $5$ no šiem $12$ skaitļiem. Ja starp tiem ir vismaz divi “reizinājumi pa $7$”, tad ar to jau pietiek, lai MKD būtu $p_1\cdot p_2\cdots p_7\cdot p_8$. Ja “reizinājums pa $7$” starp tiem ir tikai viens, tad pārējie $4$ skaitļi ir $p_1$, $p_2$, $p_3$, $p_4\cdot p_5\cdot p_6\cdot p_7\cdot p_8$, un atkal MKD ir $p_1\cdot p_2\cdots p_7\cdot p_8$. Tātad visi uzdevuma nosacījumi izpildīti.
