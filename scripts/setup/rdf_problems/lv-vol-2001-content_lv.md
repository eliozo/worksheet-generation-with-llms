# <lo-sample/> LV.VOL.2001.9.1

Sienāža lēciena garums ir $5$. Viņš sākotnēji atrodas punktā ar koordinātām $(0;0)$ un var pārvietoties tikai pa punktiem, kam abas koordinātas ir veseli skaitļi.

**(A)** Pierādīt, ka sienāzis var nokļūt punktā ar koordinātām $(1;0)$.

**(B)** Vai sienāzis var nokļūt jebkurā punktā ar veselām koordinātām?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Piemēram, tā: $(0;0)\to(0;5)\to(3;1)\to(0;-3)\to(-4;0)\to(1;0)$.

**(B)** Tā kā sienāzis režģī var nokļūt uz blakus punktu, tad viņš pakāpeniski var nokļūt uz jebkuru režģa punktu.


# <lo-sample/> LV.VOL.2001.9.2

Naturāla skaitļa $A$ ciparus uzrakstīja pretējā secībā un ieguva skaitli $B$. Izrādījās, ka $B$ dalās ar $A$. Kāds var būt dalījums?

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

Apzīmēsim dalījumu ar $k$. Tā kā $A$ un $B$ ir vienāds ciparu skaits ($B\ge A$!), tad $k<10$. Piemēri $A=111$; $A=2178$; $A=1089$ parāda, ka $k$ var būt $1$; $4$; $9$. Pierādīsim, ka citu iespēju nav. Apzīmēsim $A$ un $B$ pirmos ciparus atbilstoši ar $a$ un $b$. Ja $k>1$, tad $a<b$. Ja $k\ge5$, tad $a=1$; tāpēc $k$ nevar būt $5$; $6$; $8$ (jo šajos gadījumos $k\cdot A$ nevar beigties ar ciparu $1$) vai $7$, jo tad $b=3$ un tāpēc $k\cdot A\ge7000>3999\ge B$. Ja $k=3$, tad, lai $A$ un $B$ būtu vienāds ciparu skaits, $a$ jābūt $1$, $2$ vai $3$. No vienādības $\overline{3a...b}=\overline{b...a}$ seko, ka $b$ ir atbilstoši $7$, $4$ vai $1$ (lai sakristu pēdējie cipari); tomēr šajos gadījumos pretruna rodas, aplūkojot pirmos ciparus. Beidzot, ja $k=2$, tad no vienādības $\overline{2a...b}=\overline{b...a}$ pēdējās šķiras seko $2b=a+10$, un no pirmās šķiras seko $b=2a$ vai $b=2a+1$ (atkarībā no tā, vai otrajā šķirā rodas vai nerodas pārnesums). Ne vienā, ne otrā gadījumā $a$ neiznāk vesels.


# <lo-sample/> LV.VOL.2001.9.3

Punkta $O$ attālumi līdz izliekta četrstūra virsotnēm ir $a; b; c; d$, pie tam $a<b<c<d$. Kāds ir lielākais iespējamais četrstūra laukums?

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

Figūras $F$ laukumu apzīmēsim ar $L(F)$. Katrs četrstūra $XYZT$ punkts pieder vismaz vienam no trijstūriem $OXY$; $OYZ$; $OZT$; $OTX$. Tāpēc apskatāmā četrstūra laukums nav lielāks par $L(OXY)+L(OYZ)+L(OZT)+L(OTX)$. Savukārt neviena trijstūra $ABC$ laukums nepārsniedz $\frac{1}{2}AB\cdot AC$. Tāpēc apskatāmā četrstūra laukums nav lielāks par
$$
\frac{1}{2}(OX\cdot OY+OY\cdot OZ+OZ\cdot OT+OT\cdot OX)
$$
un var būt vienāds ar to tikai gadījumā, ja vienlaicīgi

**(A)** $OX\perp OY$, $OY\perp OZ$, $OZ\perp OT$, $OT\perp OX$,

**(B)** trijstūri $OXY$, $OYZ$, $OZT$, $OTX$ nepārklājas.

Tas ir sasniedzams, ja $XYZT$ diagonāles ir perpendikulāras un $O$ ir diagonāļu krustpunkts. Pastāv trīs iespējas (skat. 1. zīm.)

![](LV.VOL.2001.9.3A.png){ width=350px }

1.zīm.

Laukumi ir attiecīgi $L_1=\frac{1}{2}(a+c)(b+d)$, $L_2=\frac{1}{2}(a+b)(c+d)$, $L_3=\frac{1}{2}(a+d)(b+c)$.

Ievērojam, ka
$$
L_3-L_1=\frac{1}{2}(ab+ac+bd+cd-ab-ad-bc-cd)=\frac{1}{2}(ac+bd-ad-bc)=\frac{1}{2}(a-b)(c-d)>0
$$

Līdzīgi pierāda, ka $L_3>L_2$. Tātad lielākais iespējamais laukums ir $\frac{1}{2}(a+d)(b+c)$.


# <lo-sample/> LV.VOL.2001.9.4

Dots, ka $x$ un $y$ ir dažādi pozitīvi skaitļi un $\frac{x+y}{x-y}+\frac{x-y}{x+y}=a$.

Aprēķināt $\frac{x^2+y^2}{x^2-y^2}+\frac{x^2-y^2}{x^2+y^2}$.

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

No dotā seko $\dfrac{(x+y)^2+(x-y)^2}{x^2-y^2}=a$ jeb $\dfrac{x^2+y^2}{x^2-y^2}=\dfrac{a}{2}$. Dalot skaitītāju un saucēju ar $y^2$ un apzīmējot $\dfrac{x^2}{y^2}=\alpha$, iegūstam $\dfrac{\alpha+1}{\alpha-1}=\dfrac{a}{2}$, no kurienes $\alpha=\dfrac{a+2}{a-2}$. Meklējamā izteiksme ir $\dfrac{(x^2+y^2)^2+(x^2-y^2)^2}{x^4-y^4}=\dfrac{2(x^4+y^4)}{x^4-y^4}=2\cdot\dfrac{\alpha^2+1}{\alpha^2-1}=\dfrac{a^2+4}{2a}$. Viegli pārliecināties, ka visās izteiksmēs saucēji atšķirīgi no $0$ (risinājumā tas nepieciešams!).


# <lo-sample/> LV.VOL.2001.9.5

Kvadrāts sastāv no $8\times 8$ vienādām kvadrātiskām rūtiņām; $n$ rūtiņās atzīmēts pa krustiņam. Vai noteikti var nokrāsot $4$ rindas un $4$ kolonnas tā, lai visi krustiņi būtu nokrāsoti, ja

**(A)** $n=12$,

**(B)** $n=13$?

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

**(A)** Jā, var. Apskatīsim tās $4$ rindas, kurās ir <u>visvairāk</u> krustiņu. Ja tajās kopā būtu mazāk par $8$ krustiņiem, tad vismaz vienā no tām ir $\leq 1$ krustiņš (jo $4\cdot 2=8$); tāpēc kopā būtu mazāk par $12$ krustiņiem (jo četrās citās rindās nav vairāk krustiņu kā tajā no izvēlētajām, kurā ir $\leq 1$ krustiņš) — pretruna. Tātad mūsu apskatāmajās rindās ir vismaz $8$ krustiņi. Nokrāsojam tās. Paliek nenokrāsoti $\leq 4$ krustiņi, kurus var nokrāsot, nokrāsojot $4$ kolonnas.

**(B)** Ne noteikti. Skat.2. zīm.

![](LV.VOL.2001.9.5A.png){ width=200px }

2. zīm.

![](LV.VOL.2001.9.5B.png){ width=100px }

3. zīm.

Lai nokrāsotu krustiņus labajā apakšējā daļā, jānokrāso vismaz $3$ līnijas. Tāpēc 3. zīm. redzamās daļas krāsošanai paliek augstākais $5$ līnijas, pie tam ne vairāk kā $4$ no tām ir rindas un ne vairāk kā $4$ — kolonnas. Tā kā katra līnija te satur $2$ krustiņus, tad jābūt izmantotām $5$ līnijām, lai nokrāsotu $10$ krustiņus. Pieņemam, ka izmantotas $a$ rindas un $b$ kolonnas, $a+b=5$, $1\leq a\leq 4$, $1\leq b\leq 4$. Tāpēc vai nu $a\geq 3$, vai $b\geq 3$. Simetrijas pēc varam pieņemt, ka $a\geq 3$. Tad vai nu $a=3$ un $b=2$, vai $a=4$ un $b=1$. Otrajā gadījumā vienīgā krāsotā kolonna nesatur abus krustiņus, kas atrodas vienīgajā nenokrāsotajā rindiņā. Pirmajā gadījumā abas krāsotās kolonnas nesatur tos $4$ krustiņus, kas atrodas abās nenokrāsotajās rindiņās, jo tad šajās rindiņās krustiņi būtu “vienās un tais pašās vietās”. Tātad 2. zīm. parādītos krustiņus uzdevumā prasītajā veidā nokrāsot nevar.


# <lo-sample/> LV.VOL.2001.10.1

Dots, ka $a$, $b$, $c$ - reāli skaitļi. Cik daudzas no nevienādībām $a^2+ab>2c^2$, $b^2+bc>2a^2$, $c^2+ca>2b^2$ var būt pareizas vienlaicīgi?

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

Varam pieņemt, ka $|a|\geq |b|$ un $|a|\geq |c|$. Tad nevienādība $b^2+bc>2a^2$ nav pareiza. Tātad visas trīs nevienādības noteikti vienlaicīgi nav pareizas. Piemēri $a=b=c=1$; $a=b=100$, $c=1$; $a=100$, $b=c=1$ parāda, ka pareizas var būt $0$; $1$; $2$ no tām.


# <lo-sample/> LV.VOL.2001.10.2

Pierādiet, ka jebkuru trijstūri var sagriezt

**(A)** $2000$ vienādsānu trijstūros,

**(B)** $2001$ vienādsānu trijstūrī.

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

**(A)** Jebkuru trijstūri var sagriezt $1000$ taisnleņķa trijstūros (4. zīm.), katru taisnleņķa trijstūri - divos vienādsānu trijstūros (5. zīm.)

![](LV.VOL.2001.10.2A.png){ width=150px }

4.zīm.

![](LV.VOL.2001.10.2B.png){ width=100px }

5.zīm.

![](LV.VOL.2001.10.2C.png){ width=100px }

6.zīm.

**(B)** No patvaļīga trijstūra var atšķelt šaurleņķu trijstūri tā, ka pāri paliek trijstūris $T$. Tā kā šaurleņķu trijstūrim apcentrs atrodas iekšpusē, to var sagriezt $3$ vienādsānu trijstūros (6. zīm.). Pēc tam $T$ sagriež $1998$ vienādsānu trijstūros kā **(A)** daļas risinājumā.


# <lo-sample/> LV.VOL.2001.10.3

Dots, ka $P(x)$ un $Q(x)$ ir kvadrāttrinomi. Zināms, ka vienādojumam $P(Q(x))=0$ ir četras saknes; trīs no tām ir $3$; $15$; $2001$. Atrast ceturto šī vienādojuma sakni.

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

No dotā seko, ka vienādojumam $P(t)=0$ ir divas saknes $t_1$ un $t_2$, un pa divām saknēm ir vienādojumiem (1) $Q(x)=t_1$ un (2) $Q(x)=t_2$. No Vieta teorēmas seko: ja (1) saknes ir $x_1$ un $x_2$, bet (2) saknes ir $x_3$ un $x_4$, tad $x_1+x_2=x_3+x_4$. Tāpēc $x_4=x_1+x_2-x_3$. Iegūstam trīs dažādas iespējas: $x_4=3+15-2001=-1983$, $x_4=3+2001-15=1989$, $x_4=15+2001-3=2013$. Vēl jāpārbauda, vai atbilstošie polinomi $Q$ un $P$ eksistē. Tā patiešām ir visos gadījumos. Piemēram: $Q(x)=t_1$ ir saknes $3$ un $15$, bet $Q(x)=t_2$ ir saknes $2001$ un $-1983$, tad varam ņemt $Q(x)=x^2-18x$, $t_1=-3\cdot15$, $t_2=2001\cdot1983$ un $P(x)=(x+3\cdot15)(x-2001\cdot1983)$.


# <lo-sample/> LV.VOL.2001.10.4

Četrstūris $ABCD$ ir ievilkts riņķī ar diametru $BD$. Punkts $X$ ir simetrisks punktam $A$ attiecībā pret $BD$; taisnes $AX$ un $BD$ krustojas punktā $Y$. Taisne $t$, kas iet caur $Y$ un paralēla $AC$, krusto $CD$ un $BC$ atbilstoši punktos $P$ un $Q$. Pierādiet, ka punkti $P$; $C$; $Q$; $X$ ir taisnstūra virsotnes.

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

![](LV.VOL.2001.10.4A.png){ width=300px }

7. zīm.

Skaidrs, ka $X$ atrodas uz dotās r.l. $\omega$. Tā kā $\angle XAC=\angle XBC$ un $\angle XYQ=\angle XAC$, tad $\angle XYQ=\angle XBQ$, tāpēc $X$, $Y$, $B$, $Q$ pieder riņķa līnijai $\omega_1$. Tāpēc $\angle XQB=\angle XYB=90^{\circ}$, tātad $\underline{\angle XQC=90^{\circ}}$. Tā kā $\angle BCD=90^{\circ}$, tad arī $\underline{\angle PCQ=90^{\circ}}$. Tā kā $\angle XDP=\angle XDC=\angle XAC=\angle XYP$, tad punkti $X$, $P$, $D$, $Y$ atrodas uz vienas r.l. $\omega_2$. Tāpēc $\underline{\angle XPD=180^{\circ}-\angle XYD=90^{\circ}}$. No ar taisnu līniju pasvītrotajām vienādībām seko vajadzīgais.


# <lo-sample/> LV.VOL.2001.10.5

Kādiem naturāliem skaitļiem $n$ piemīt sekojoša īpašība: nosvītrojot skaitļa $2^n$ pirmo ciparu, iegūst divnieka pakāpi ar naturālu kāpinātāju?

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

Skaidrs, ka der $n=5$ ($2^5=32$) un $n=6$ ($2^6=64$). Pierādīsim, ka citu atrisinājumu nav. Pieņemsim, ka no $2^n$ uzdevumā dotajā veidā iegūts $2^m$, nosvītrojot pirmo ciparu $a$; skaitlim $2^m$ ir $k$ ciparu. Tad $2^n=a\cdot 10^k+2^m$ un $2^m(2^{n-m}-1)=a\cdot 10^k$. Tātad $2^{n-m}-1$ dalās ar $5$. Tā kā divnieka pakāpes, dalot ar $5$, cikliski dod atlikumus $2$; $4$; $3$; $1$, tad $n-m=4t$. Tāpēc

$$
a\cdot 10^k=2^m\cdot(2^{2t}+1)\underbrace{(2^t+1)(2^t-1)}_{2^{2t}-1}\quad (*)
$$

Skaitļi $2^t+1$ un $2^t-1$ ir nepāra skaitļi, kuru starpība ir $2$; tāpēc tie ir savstarpēji pirmskaitļi. Tas pats attiecas uz $2^{2t}+1$ un $2^{2t}-1$. Tātad vienādībā $(*)$ labajā pusē ir $3$ nepāra skaitļi, kas ir pa pāriem savstarpēji pirmskaitļi. Ja tie visi $>1$, tad skaitlim kreisajā pusē ir $3$ dažādi nepāra pirmreizinātāji - pretruna, jo $a$ ir cipars. Tāpēc $2^t-1=1$ un $t=1$, $a\cdot 10^k=15\cdot 2^m$. Spriežot par dalīšanos ar $5$, redzam, ka $k=1$ un tāpēc $a=3\cdot 2^{m-1}$. Tā kā $a$ ir cipars, tad der tikai $m=1$ un $m=2$, no kurienes iegūstam sākumā minētās atbildes.


# <lo-sample/> LV.VOL.2001.11.1

Pierādīt, ka $\sqrt[3]{5\sqrt{2}+7}-\sqrt[3]{5\sqrt{2}-7}=2$.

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

Viegli pārbaudīt, ka $\left(\sqrt{2}\pm 1\right)^3=5\sqrt{2}\pm 7$. No šejienes seko vajadzīgais.


# <lo-sample/> LV.VOL.2001.11.2

Vai eksistē funkcija $f(x)$, kas vienlaicīgi apmierina šādus nosacījumus:

**(A)** $f(x)$ definēta visiem reāliem $x$,

**(B)** $f(x)$ vērtības ir reāli skaitļi,

**(C)** katram reālam $x$ pastāv sakarība $f(x^2)-(f(x))^2\geq \frac{1}{4}$,

**(D)** ja $x\ne y$, tad $f(x)\ne f(y)$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionType:D: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, neeksistē. Apzīmēsim $f(0)=a$. Tad no dotā seko $a-a^2\ge \frac{1}{4}$ jeb $\left(a-\frac{1}{2}\right)^2\le 0$, tātad $a=\frac{1}{2}$. Līdzīgi, apzīmējot $f(1)=b$, iegūstam $b=\frac{1}{2}$. Bet tad $f(0)=f(1)$, kas ir pretrunā ar nosacījumu **(D)**.


# <lo-sample/> LV.VOL.2001.11.3

Atrisināt naturālos skaitļos vienādojumu $x^2+3^x=y^2$.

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

Pārveidojam vienādojumu par $(y+x)(y-x)=3^x$. Tāpēc $y-x=3^k$, $y+x=3^{x-k}$ ($0\le k\le x$). Tā kā $y-x<y+x$, tad $k<x-k$ un $k<\frac{x}{2}$. Šķirojam vairākus gadījumus.

**(A)** $k=0$. Tad $y-x=1$, $y+x=3^x$; tāpēc $x+1=3^x-x$ un $2x+1=3^x$. Der $x=1$; pie $x>1$ acīmredzot $3^x=(1+2)^x>1+2x$. Tātad šai gadījumā $x=1$; $y=2$.

**(B)** $k=1$. Tad $y-x=3$, $y+x=3^{x-1}$, tāpēc $x+3=3^{x-1}-x$ un $2x+3=3^{x-1}$. Neder $x=1$ un $x=2$, der $x=3$, $y=6$. Ja $x>3$, iegūstam $3^{x-1}=3\cdot 3^{x-2}=3(1+2)^{x-2}>3(1+2(x-2))=6x-9$. No $2x+3>6x-9$ seko $x<3$ — pretruna.

**(C)** $k\ge 2$. Tad no $y-x=3^k$ un $y+x=3^{x-k}$ seko $y=x+3^k$ un $y=3^{x-k}-x$; tātad $x+3^k=3^{x-k}-x$ un $2x+3^k=3^{x-k}$. Tā kā $x>2k$, tad labā puse dalās ar $3^k$; tāpēc $2x$ un arī $x$ dalās ar $3^k$, $x=3^k\cdot t$, $t\ge 1$. Iegūstam $2\cdot 3^k\cdot t+3^k=3^{3^k\cdot t-k}$ un, dalot ar $3^k$,

$2\cdot t+1=3^{3^k\cdot t-2k}$ $(*)$. Pie $k\ge 2$ iegūstam $3^k=(1+2)^k>1+2k$, tāpēc no $(*)$ seko

$2\cdot t+1>3^{(1+2k)t-2k}\ge 3^t=(1+2)^t\ge 1+2t$ — pretruna.

Tāpēc vienīgie atrisinājumi ir $x=1$; $y=2$ un $x=3$; $y=6$.


# <lo-sample/> LV.VOL.2001.11.4

Četrstūris $ABCD$ ir ievilkts riņķī; tā diagonāles krustojas punktā $X$. Malu $AB$ un $CD$ viduspunkti ir atbilstoši $M$ un $N$. Pierādiet, ka taisnes, kas caur punktiem $X$, $M$ un $N$ vilktas perpendikulāri atbilstoši pret $AD$, $BD$ un $AC$, krustojas vienā punktā.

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

Apzīmēsim no $N$ un $M$ vilkto perpendikulu krustpunktu ar $R$; $P$ un $Q$ ir punkti, kuros šie perpendikuli krusto attiecīgi $AC$ un $BD$. No $X$ vilktā perpendikula pamatu apzīmēsim ar $H$. Mums jāpierāda, ka $R$; $X$; $H$ atrodas uz vienas taisnes. Savienojam $R$ un $X$. Tad $R$; $P$; $X$; $Q$ ir uz vienas riņķa līnijas.

![](LV.VOL.2001.11.4A.png){ width=250px }

8. zīm.

No ievilktiem leņķiem seko, ka $\triangle AXB\sim\triangle DXC$. Tā kā $M$ un $N$ — atbilstošo malu viduspunkti, tad arī $\triangle AXQ\sim\triangle DXP$. Tāpēc $\angle QAX=\angle PDX$; tāpēc $A$; $Q$; $P$; $D$ ir uz vienas riņķa līnijas. Tātad $\angle ADQ=\angle APQ=\angle XPQ=\angle XRQ$. No $\angle ADQ=\angle XRQ$ seko $90^{\circ}-\angle ADQ=90^{\circ}-\angle XRQ$ jeb $\angle\bullet\bullet=\angle\bullet$. Tā kā $QXD$ ir taisne, tad no šejienes seko, ka arī $RXH$ ir taisne.


# <lo-sample/> LV.VOL.2001.11.5

Dažas rūtiņu lapas rūtiņas nokrāsotas zaļas, dažas — sarkanas. Ir zināms: lai kā arī mēs nokrāsotu 1. zīm. attēloto no četrām rūtiņām sastāvošo kvadrātu $A$ (katru rūtiņu — sarkanā vai zaļā krāsā), rūtiņu lapā varēs atrast kvadrātu, kas nokrāsots tieši tāpat kā $A$ un novietots lapā tāpat kā $A$ (piem., kvadrāti 2. zīm. nav novietoti vienādi!) Kāds ir mazākais iespējamais rūtiņu lapā nokrāsoto rūtiņu daudzums?

$A$

![](LV.VOL.2001.11.5.png){ width=200px }

1. zīm.

2. zīm.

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

**(A)** Visas $16$ iespējamās tabulas ar izmēriem $2\times 2$ var atrast 9.zīm.; tātad pietiek nokrāsot $25$ rūtiņas.

![](LV.VOL.2001.11.5A.png){ width=150px }

9.zīm.

**(B)** Parādīsim, ka jānokrāso vismaz $25$ rūtiņas. Katrai no vajadzīgajām $16$ tabulām ir sava kreisā augšējā rūtiņa. Domāsim, kā izvietojas šīs $16$ rūtiņas; pieņemsim, ka tās atrodas $x$ horizontālēs un $y$ vertikālēs. Tā kā $xy\ge 16$, tad $x+y\ge 2\sqrt{xy}\ge 2\cdot 4=8$.

Ievērosim, ka katrā rindā labējai no $16$ apskatītajām “īpašajām” rūtiņām pa labi ir vēl viena “neīpaša”, un katrā kolonnā apakšējai “īpašajai” rūtiņai apakšā ir vēl viena “neīpaša”. Tāpēc apskatāmajās $x$ rindās un $y$ kolonnās ir vēl $x+y$, tātad vismaz $8$ “neīpašas” rūtiņas. Beidzot, no pašas labējās starp apakšējām “īpašajām” rūtiņām diagonāli pa labi un uz leju ir vēl viena “neīpaša” rūtiņa. Tātad pavisam ir vismaz $16+8+1=25$ rūtiņas.


# <lo-sample/> LV.VOL.2001.12.1

Pierādīt, ka patvaļīgiem leņķiem $\alpha$, $\beta$ un $\gamma$ ir pareiza nevienādība
$$14+4\cos(\alpha-\beta)+6\cos(\alpha-\gamma)+12\cos(\beta-\gamma)\ge 0.$$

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

Ievērojam, ka
$$
\begin{aligned}
&14+4\cos(\alpha-\beta)+6\cos(\alpha-\gamma)+12\cos(\beta-\gamma)=\\
&=14+4\cos\alpha\cos\beta+6\cos\alpha\cos\gamma+12\cos\beta\cos\gamma+4\sin\alpha\sin\beta+6\sin\alpha\sin\gamma+12\sin\beta\sin\gamma=\\
&=(\sin\alpha+2\sin\beta+3\sin\gamma)^2+(\cos\alpha+2\cos\beta+3\cos\gamma)^2\ge 0.
\end{aligned}
$$


# <lo-sample/> LV.VOL.2001.12.2

Telpā caur vienu punktu novilktas $n$ taisnes. Tās visas pa pāriem savā starpā veido vienādus leņķus. Kāda ir lielākā iespējamā $n$ vērtība?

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

Ir iespējams, ka $n=6$ (piemēram, taisnes, kas savieno ikosaedra pretējās virsotnes pa pāriem). Pierādīsim, ka $n\le 6$. Pieņemsim, ka $t_1$ un $t_2$ ir divas no apskatāmajām taisnēm. Rotēsim taisni $t_1$ ap $t_2$; rodas virsma $S$, kas sastāv no divu bezgalīgu konusu sānu virsmām (skat. 10. zīm.).

![](LV.VOL.2001.12.2A.png){ width=150px }

10. zīm.

Līdzīgi iegūst virsmu $Q$, rotējot taisni $t_2$ ap $t_1$. Visas citas taisnes ir $S$ un $Q$ šķēluma līnijas. Bet $S$ un $Q$ var šķelties pa augstākais $4$ taisnēm. Tātad kopā taišņu nav vairāk par $2+4=6$.


# <lo-sample/> LV.VOL.2001.12.3

Atrisināt naturālos skaitļos vienādojumu $x^2-y!=2001$. (Piezīme: ar $y!$ saprot visu naturālo skaitļu reizinājumu no $1$ līdz $y$ ieskaitot.)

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

Ja $y\ge 6$, tad $y!$ dalās ar $9$. Skaitlis $2001$ dalās ar $3$, bet nedalās ar $9$. Tātad $y!+2001$ dalās ar $3$, bet nedalās ar $9$. Tātad $y!+2001$ nav naturāla skaitļa kvadrāts. Pārbaudot $y=1; 2; 3; 4; 5$, der tikai $y=4$; tad $x=45$.


# <lo-sample/> LV.VOL.2001.12.4

Riņķa līnijas $\omega_1$ un $\omega_2$, kuru centri ir atbilstoši $O_1$ un $O_2$, krustojas punktos $A$ un $B$. Stari $O_1B$ un $O_2B$ krusto atbilstoši $\omega_2$ un $\omega_1$ punktos $E$ un $F$. Taisne, kas caur $B$ vilkta paralēli $EF$, krusto $\omega_1$ un $\omega_2$ atbilstoši vēl punktos $M$ un $N$. Pierādīt, ka

**(A)** $A$, $O_1$, $O_2$, $E$, $F$ atrodas uz vienas riņķa līnijas,

**(B)** $MN=AE+AF$.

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

![](LV.VOL.2001.12.4A.png){ width=250px }

11. zīm.

**(A)** tā kā $O_1B=O_1F$, tad $\angle O_2FO_1=\angle FBO_1$. Tā kā $\triangle O_1AO_2=\triangle O_1BO_2$ (mmm), tad $\angle O_2AO_1=\angle O_2BO_1$. Tāpēc $\angle O_2FO_1+\angle O_2AO_1=\angle FBO_1+\angle O_1BO_2=180^{\circ}$. Tāpēc ap $O_1FO_2A$ var apvilkt riņķa līniju. Tāpat pierāda, ka ap $O_1EO_2A$ var apvilkt riņķa līniju. Bet tā ir viena un tā pati r.l. (tā, kas apvilkta ap $\triangle O_1AO_2$).

**(B)** skat. 11. zīm.

No **(A)** punktā pierādītā $\angle FEB=\angle FO_2O_1$ (ievilkti leņķi, kas balstās uz vienu loku).

Bet $\angle FEB=\angle EBN$, tāpēc $\angle EBN=\angle BO_2O_1$. Tāpēc $\frac{1}{2}\overset{\frown}{EN}=\overset{\frown}{BX}$ un $\overset{\frown}{EN}=2\overset{\frown}{BX}=\overset{\frown}{BXA}$. Tāpēc hordas $BE$ un $AN$ ir paralēlas. Tāpēc $ABEN$ ir trapece. Tā kā tā ir ievilkta riņķa līnijā, tad tā ir vienādsānu. Tāpēc $AE=BN$. Līdzīgi pierāda, ka $AF=BM$. No tā seko vajadzīgais.


# <lo-sample/> LV.VOL.2001.12.5

Profesora Cipariņa kopoto rakstu $10$ sējumi atrodas plauktā vienā rindā. Ar vienu gājienu atļauts paņemt jebkuru daudzumu blakus stāvošu sējumu (varbūt vienu pašu sējumu) un tai pašā secībā, neapgriežot otrādi, novietot jebkurā vietā plauktā (vienā galā, otrā galā vai starp diviem plauktā palikušiem sējumiem). Profesors Cipariņš grib pārkārtot sējumus apgrieztā secībā. Atrodiet iespējami mazu naturālu skaitli $x$ un iespējami lielu naturālu skaitli $y$ ar īpašību:

**(A)** Cipariņš var sasniegt savu mērķi ar $x$ gājieniem,

**(B)** Cipariņš nevar sasniegt savu mērķi ar $y$ gājieniem.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal,QTY_ConstructProcedure
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka sākumā sējumu secība ir $1; 2; \ldots; 10$.

**(A)** pierādīsim, ka der $x=6$. Ievietojam  
$(7, 8)$ starp $1$ un $2$; $(6, 9)$ starp $7$ un $8$;  
$(5, 10)$ starp $6$ un $9$; $4$ starp $5$ un $10$;  
$(1, 7, 6, 5, 4)$ starp $2$ un $3$; $(2, 1)$ aiz $3$.

**(B)** dosim pēc kārtas vairākus “apakšējos novērtējumus”. Sauksim par nekārtību divu blakus stāvošu grāmatu pāri, ja pa kreisi esošajai grāmatai ir mazāks numurs nekā pa labi esošajai. (Tātad viena grāmata var piedalīties arī divās nekārtībās.) Sākumā ir $9$ nekārtības. Izceļot no plaukta grāmatu grupu, mēs likvidējam augstākais $2$ nekārtības; ievietojot to plauktā, mēs likvidējam augstākais $1$ nekārtību. <u>Tātad vajadzīgi vismaz $3$ gājieni.</u> Tomēr *pirmais* gājiens kopā samazina nekārtību skaitu par augstākais $2$. Tiešām, ņemot grāmatas no sākuma vai beigām, mēs likvidējam $1$ nekārtību; ņemot tās no vidus, mēs noteikti radām vienu nekārtību. <u>Tātad nepieciešami vismaz $4$ gājieni.</u>

Tagad parādīsim, ka *neviens* gājiens nesamazina nekārtību skaitu par vairāk nekā $2$. Tiešām, pieņemsim, ka kāds gājiens samazina nekārtību skaitu par $3$. Tas iespējams tikai tad, ja pie grāmatu izņemšanas tiek likvidētas $2$ nekārtības un pie ievietošanas — $1$ nekārtība, pie tam jaunas nekārtības nerodas. Skaidrs, ka tā nenotiek, ja grāmatas ņem no sākuma vai no beigām vai arī novieto sākumā vai beigās. Aplūkosim gājienu, kad grāmatas ņem “no vidus” un novieto “vidū”:

![](LV.VOL.2001.12.5A.png){ width=100px }

12. zīm.

Lai notiktu mums vajadzīgais, jābūt $a<b$, $c<d$, $a>d$, $e<f$, $e>b$, $c>f$. Bet šīs nevienādības ir pretrunīgas: $a<b<e<f<c<d<a$. Tātad arī ar šādu gājienu nevar samazināt nekārtību skaitu par $3$. <u>Tātad nepieciešami vismaz $5$ gājieni.</u>

Apskatot visas iespējas pirmajam gājienam (vai grāmatas ņem no gala vai no vidus un vai tās novieto galā vai vidū), viegli iegūt, ka pirmais gājiens samazina nekārtību skaitu par $\leq 1$. Simetrijas pēc tas pats attiecas uz pēdējo gājienu. Bez šiem diviem gājieniem jālikvidē vēl $\geq 7$ nekārtības; saskaņā ar iepriekšējo tam nepieciešami $\geq 4$ gājieni. <u>Tātad kopā nepieciešami vismaz $6$ gājieni.</u>

Tāpēc der $y=5$. Skaidrs, ka rezultāts $x=6; y=5$ nav uzlabojams.
