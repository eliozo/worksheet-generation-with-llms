# <lo-sample/> LV.TST.1983.8_9.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
x+\frac{2}{x}=2y,\\
y+\frac{2}{y}=2z,\\
z+\frac{2}{z}=2x.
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

Visu skaitļu zīmes ir vienādas. Aplūkosim gadījumu, kad visi skaitļi ir pozitīvi. Vispirms atzīmēsim, ka $2y=x+\frac{2}{x}\geq 2\sqrt{x\cdot\frac{2}{x}}=2\sqrt{2}$. Ievērojot arī pārējās nevienādības, iegūstam, ka $x\geq\sqrt{2}$, $y\geq\sqrt{2}$, $z\geq\sqrt{2}$. Izvēlēsimies lielāko no dotajiem skaitļiem; uzskatīsim, ka tas ir $x$. Pierādīsim, ka $x=\sqrt{2}$; tad arī pārējie skaitļi ir vienādi ar $\sqrt{2}$.

Pieņemsim pretējo, ka $x>\sqrt{2}$. Tā kā $z\leq x$ un $\frac{2}{z}\leq\frac{2}{\sqrt{2}}=\sqrt{2}$, tad

$$
z+\frac{2}{z}\leq x+\sqrt{2}<x+x=2x.
$$

Iegūta pretruna, tātad $x=y=z=\sqrt{2}$.

Ir arī otrs atrisinājums $x=y=z=-\sqrt{2}$.


# <lo-sample/> LV.TST.1983.8_9.2

Caur trijstūra $ABC$ virsotnēm $A$, $B$ un $C$ attiecīgi novilktas paralēlas taisnes $t_A$, $t_B$ un $t_C$. Taisne $t_A$ krusto malu $BC$ iekšējā punktā $A_1$, taisne $t_B$ krusto malas $AC$ pagarinājumu punktā $B_1$, bet taisne $t_C$ krusto malas $AB$ pagarinājumu punktā $C_1$. Pierādīt, ka trijstūra $A_1B_1C_1$ laukums ir divas reizes lielāks par trijstūra $ABC$ laukumu.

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

Tā kā $AA_1BB_1$ -- trapece, tad $S_{AA_1B_1}=S_{AA_1B}$. Līdzīgi pierāda, ka $S_{AA_1C_1}=S_{AA_1C}$. Tāpēc $S_{AA_1B_1}+S_{AA_1C_1}=S_{AA_1B}+S_{AA_1C}=S_{ABC}$. Tā kā $CC_1B_1B$ -- trapece, tad $S_{CC_1B_1}=S_{CC_1B}$. Atņemot no šīs vienādības abām pusēm $S_{CAC_1}$, iegūstam $S_{AB_1C_1}=S_{ABC}$. Tāpēc $S_{A_1B_1C_1}=\left(S_{AA_1C_1}+S_{AA_1B}\right)+S_{AB_1C_1}=S_{ABC}+S_{ABC}=2S_{ABC}$, ko arī vajadzēja pierādīt.

![](LV.TST.1983.8_9.2A.png){ width=250px }

33.5. zīm.


# <lo-sample/> LV.TST.1983.8_9.3

Dots, ka $n$-ciparu skaitlis $\overline{a_1a_2a_3\ldots a_{n-1}a_n}$, starp kura cipariem nav nuļļu, ir pirmskaitlis. Ne visi tā cipari ir vienādi. Pierādīt, ka visi $n$ skaitļi $\overline{a_1a_2\ldots a_{n-1}a_n}$, $\overline{a_2a_3\ldots a_{n-1}a_na_1}$, $\overline{a_3\ldots a_{n-1}a_na_1a_2},\ldots,\overline{a_{n-1}a_na_1a_2\ldots a_{n-2}}$, $\overline{a_na_1a_2\ldots a_{n-1}}$ ir dažādi.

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

Ja kādi divi no dotajiem skaitļiem ir vienādi, tad dotais skaitlis sastāv no periodiski atkārtojošām ciparu grupām $\overline{AA\cdots A}$ ($A$ – ciparu grupa). Šāds skaitlis dalās ar $A$ un nav pirmskaitlis.


# <lo-sample/> LV.TST.1983.8_9.4

Kvadrātveida tabula sastāv no $n\times n$ rūtiņām ($n\ge 2$). Katrā rūtiņā ierakstīts pozitīvs skaitlis. Zināms, ka ne visi ierakstītie skaitļi savā starpā vienādi. Zināms arī, ka katrā rindiņā ierakstīto skaitļu summa ir $1$ un katrā kolonnā ierakstīto skaitļu summa arī ir $1$. Pierādīt, ka var tā izvēlēties divas rindiņas un divas kolonnas, kas krustojoties veido “taisnstūra virsotnes”, lai katrs no skaitļiem, kas ierakstīti vienas “diagonāles” galos, būtu lielāks par katru no skaitļiem, kas ierakstīti otras “diagonāles” galos.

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

Tabulā ierakstītos skaitļus apzīmēsim ar $a_{st}$. Pieņemsim, ka $a_{st}$ -- lielākais no tabulas skaitļiem. Tad $a_{st}>\frac{1}{n}$. Apzīmēsim ar $x$ mazāko no skaitļiem, kas atrodas vienā kolonnā vai vienā rindiņā ar izvēlēto skaitli. Uzskatīsim, ka tas ir $a_{sm}$ un atrodas vienā rindiņā ar izvēlēto skaitli. Skaidrs, ka $a_{sm}<\frac{1}{n}$.

Eksistē tāds $i$, ka $a_{it}<a_{im}$; pretējā gadījumā $t$-tajā kolonnā skaitļu summa būtu lielāka nekā $m$-tajā kolonnā.

Izvēloties rindiņas ar numuriem $s$ un $i$ un kolonnas ar numuriem $t$ un $m$, uzdevuma prasības izpildīsies.


# <lo-sample/> LV.TST.1983.8_9.5

Riņķa līnijā novilkta horda $AB$. Atrast uz riņķa līnijas tādu punktu $P$, lai $PA+PB$ būtu ar lielāko iespējamo vērtību.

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

Pierādīsim, ka vienam izvēlētam lokam no tiem diviem, kuros $AB$ sadala riņķa līniju, maksimums tiek sasniegts šī loka viduspunktā $O$.

Novelkam ar centru $O$ un rādiusu $OA=OB$ jaunu riņķa līniju $r$. $P$ – patvaļīgs dotās riņķa līnijas apskatāmā loka punkts, kas atšķiras no $O$; $C$ un $Q$ konstruēti kā $AO$ un $AP$ krustpunkti ar $r$.

Apzīmēsim $\angle ACB=\angle AQB=\alpha$. Tad $\angle AOB=2\alpha$, tātad arī $\angle APB=2\alpha$. No trijstūra $PQB$ ārējā leņķa īpašībām seko, ka $2\alpha=\angle APB=\angle PQB+\angle PBQ=\alpha+\angle PBQ$, tātad $\alpha=\angle PBQ$. No šejienes seko, ka $QPB$ ir vienādsānu trijstūris, un $PQ=PB$.

Tāpēc $AP+PB=AP+PQ=AQ<AC=AO+OB$.


# <lo-sample/> LV.TST.1983.10.1

Dots, ka $a, b, c$ ir kāda trijstūra malu garumi, kas izteikti centimetros, bet $n$ – naturāls skaitlis. Pierādīt, ka arī $\sqrt[n]{a}, \sqrt[n]{b}$ un $\sqrt[n]{c}$ ir kāda trijstūra malu garumi, kas izteikti centimetros.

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

Pieņemsim, ka $c$ ir garākā mala sākotnējā trijstūrī. Tad $\sqrt[n]{c}$ ir lielākais no skaitļiem $\sqrt[n]{a}, \sqrt[n]{b}, \sqrt[n]{c}$. Lai trīs nogriežņi varētu būt trijstūra malas, ir pietiekami, lai garākais no tiem būtu īsāks par pārējo divu summu.

Tāpēc pietiek pierādīt, ka $\sqrt[n]{c}<\sqrt[n]{a}+\sqrt[n]{b}$.

Kāpinot abas puses $n$-tajā pakāpē, iegūstam

$$c<\left(\sqrt[n]{a}+\sqrt[n]{b}\right)^n=a+b+Q,$$

kur $Q$ – pozitīvs skaitlis. Tā kā $c<a+b$, tad vajadzīgais ir pierādīts.


# <lo-sample/> LV.TST.1983.10.2

Izliektā daudzskaldnī katrai skaldnei ir pāra skaits malu. Pierādīt, ka katrai slēgtai lauztai līnijai, kas iet pa daudzskaldņa šķautnēm, ir pāra skaits posmu.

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

Apskatīsim patvaļīgu slēgtu lauztu līniju, kas iet pa daudzskaldņa šķautnēm. Katra šāda slēgta lauzta līnija sadala daudzskaldņa virsmu divās daļās. Apskatīsim skaldnes, kuras veido vienu no tām; to šķautņu skaitus apzīmēsim ar $s_1,s_2,\ldots,s_n$. Tad apskatāmās lauztās līnijas posmu skaits ir $N=s_1+s_2+\cdots+s_n-2k$, kur $k$ – to šķautņu skaits, kas atrodas apskatāmā apgabala iekšpusē (lai iegūtu lauztās līnijas posmu skaitu, t.i., kontūra posmu skaitu, no summas $s_1+s_2+\cdots+s_n$ jāatņem visas apgabala iekšējās šķautnes, katra divas reizes). Tā kā visi $s_i$ ir pāra skaitļi, tad arī $N$ ir pāra skaitlis.


# <lo-sample/> LV.TST.1983.10.3

Par skaitļu virkni $(x_n)$ dots, ka $x_1=0$ un katram naturālam $n$ pastāv vienādība

$$
x_{n+1}=5x_n+\sqrt{24x_n^2+1}.
$$

Pierādīt, ka visi šīs virknes locekļi ir veseli skaitļi.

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

Skaidrs, ka $x_1=0$, $x_2=1$. No dotās vienādības iegūstam

$$x_{n+1}-5x_n=\sqrt{24x_n^2+1},$$

$$x_{n+1}^2-10x_{n+1}x_n+25x_n^2=24x_n^2+1,$$

$$(1)\quad x_n^2-10x_{n+1}x_n+\left(x_{n+1}^2-1\right)=0.$$

Ievietojot vienādībā $(1)$ $n$ vietā $n+1$, iegūstam

$$x_{n+1}^{2}-10x_{n+2}x_{n+1}+\left(x_{n+2}^{2}-1\right)=0$$

jeb

$$(2)\quad x_{n+2}^{2}-10x_{n+2}x_{n+1}+\left(x_{n+1}^{2}-1\right)=0.$$

Apskatām kvadrātvienādojumu $t^{2}-10x_{n+1}t+\left(x_{n+1}^{2}-1\right)=0$.

No $(1)$ un $(2)$ redzams, ka gan $x_n$, gan $x_{n+2}$ ir tā saknes. Tā kā $x_{n+2}>x_n$, tad tās ir dažādas, un pēc Vjeta teorēmas

$$x_{n+2}=10x_{n+1}-x_n.$$

Tā kā $x_1$ un $x_2$ -- veseli skaitļi, tad arī $x_3$ un visu citu virknes $(x_n)$ locekļu vērtības būs veseli skaitļi.


# <lo-sample/> LV.TST.1983.10.4

Plakne sadalīta kvadrātos kā rūtiņu lapa. Dots, ka $ABCDE$ ir izliekts piecstūris, kura visas virsotnes atrodas kvadrātu virsotnēs. Pierādīt, ka šī piecstūra iekšpusē (ne uz tā kontūras!) atrodas vismaz viena kvadrāta virsotne.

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

Vispirms pierādīsim palīgrezultātu: vismaz divi no piecstūra $ABCDE$ blakusesošajiem iekšējiem leņķiem ir tādi, ka to lielumu summa pārsniedz $180^{\circ}$. Tiešām, ja pieņemtu pretējo, ka

$$
\begin{aligned}
\angle A+\angle B &\le 180^{\circ}\\
\angle B+\angle C &\le 180^{\circ}\\
\angle C+\angle D &\le 180^{\circ}\\
\angle D+\angle E &\le 180^{\circ}\\
\angle E+\angle A &\le 180^{\circ}
\end{aligned}
$$

tad, saskaitot šīs vienādības, iegūtu $\angle A+\angle B+\angle C+\angle D+\angle E\le 450^{\circ}$, kas ir pretrunā ar to, ka piecstūra iekšējo leņķu lielumu summa ir $540^{\circ}$.

Pieņemsim, ka $\angle A+\angle B>180^{\circ}$. Pieņemsim, ka $C$ atrodas tālāk (vai tādā pašā attālumā) no taisnes $AB$ nekā $E$. Apskatām tad paralelograma ceturto virsotni $F$, kura trīs pēc kārtas ņemtas virsotnes ir $B$, $A$, un $E$. Tā kā piecstūra piektā virsotne $D$ atrodas virs $EF$ – citādi piecstūris nebūtu izliekts – tad $F$ atrodas piecstūra $ABCDE$ iekšpusē; tā kā $A$, $B$ un $E$ ir rūtiņu stūros, tad arī $F$ ir rūtiņas stūrī (nogrieznis $BF$ attiecībā pret rūtiņām ir novietots tāpat kā $AE$ – tie ir paralēli un vienāda garuma, un $B$ tāpat kā $A$ ir rūtiņas virsotnē). Vajadzīgais ir pierādīts.


# <lo-sample/> LV.TST.1983.10.5

Pierādīt, ka visiem reāliem $x$ pastāv nevienādība

$$
1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}+\frac{x^6}{720}>0.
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

$$P(x)=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}+\frac{x^6}{720}.$$

$P(x)$ ir pāra pakāpes polinoms; koeficients pie augstākās pakāpes ir pozitīvs. Tātad $P(x)\to\infty$, ja $x\to\pm\infty$. Tāpēc polinoms $P(x)$ savu mazāko vērtību pieņem kādā no lokālā minimuma punktiem, kur $P'(x)=0$. Bet

$$P'(x)=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}.$$

Ja kādai $x$ vērtībai $P'(x)=0$ ($x\ne 0$, jo $P'(0)=1$), tad $P(x)=P'(x)+\frac{x^6}{720}>0$.

Tātad arī minimuma punktos $P(x)>0$. Tas nozīmē, ka $P(x)>0$ visiem reāliem $x$.


# <lo-sample/> LV.TST.1983.11.1

Pa apli izrakstīti daži (vismaz trīs) dažādi skaitļi. Katrs skaitlis vienāds ar abu tam blakus uzrakstīto skaitļu reizinājumu. Cik skaitļu uzrakstīts?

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

Skaidrs, ka neviens no uzrakstītajiem skaitļiem nav $0$. Ja $a$, $b$, $c$ – trīs pēc kārtas uzrakstīti skaitļi, tad

$$a \cdot c=b \quad \Leftrightarrow \quad c=\frac{b}{a}.$$

Līdzīgi iegūstam, ka nākošie skaitļi būs

$$d=\frac{c}{b}=\frac{1}{a},$$

$$e=\frac{d}{c}=\frac{1}{ac},$$

$$f=\frac{e}{d}=\frac{1}{c},$$

$$g=\frac{f}{e}=a.$$

Tā kā visi uzrakstītie skaitļi ir dažādi, tad skaitlim $g$ jābūt pirmajam uzrakstītajam skaitlim $a$, un vairāk par $6$ skaitļiem uzrakstīt nevar.

Sešus skaitļus var izvēlēties šādi: $2$, $3$, $\frac{3}{2}$, $\frac{1}{2}$, $\frac{1}{3}$, $\frac{2}{3}$.

Atsevišķi aplūkojot gadījumus, kad ir $3$, $4$ vai $5$ skaitļi, iegūstam pretrunu.


# <lo-sample/> LV.TST.1983.11.2

Dots, ka $OA_1B_1C_1D_1$ un $OA_2B_2C_2D_2$ -- divi regulāri piecstūri, kas kaut kā novietoti telpā. Pierādīt, ka taisnes $A_1A_2, B_1B_2, C_1C_2, D_1D_2$ visas ir paralēlas vienai plaknei.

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

Tā kā jebkuri divi nekolineāri vektori plaknē veido bāzi, tad

$$\overrightarrow{OC_1}=\alpha \overrightarrow{OA_1}+\beta \overrightarrow{OB_1},$$

$$\overrightarrow{OC_2}=\alpha \overrightarrow{OA_2}+\beta \overrightarrow{OB_2}.$$

Ievērojot, ka piecstūri ir līdzīgi, koeficienti $\alpha$ un $\beta$ vienādībās ir vienādi. Atņemot no pirmās vienādības otro, iegūstam

$$\overrightarrow{C_1C_2}=\alpha \overrightarrow{A_1A_2}+\beta \overrightarrow{B_1B_2}.$$

Tas nozīmē, ka taisne $C_1C_2$ ir paralēla plaknei, kuru nosaka vektori $\overrightarrow{A_1A_2}$ un $\overrightarrow{B_1B_2}$. To pašu iegūstam arī taisnei $D_1D_2$.


# <lo-sample/> LV.TST.1983.11.3

Dots, ka vienādojumam

$$
x^n+a_1x^{n-1}+a_2x^{n-2}+\cdots+a_{n-1}x+a_n=0
$$

ir $n$ dažādas saknes. Pierādīt, ka starp tām var atrast tādu sakni $r$, ka $|r|\ge \frac{|a_1|}{n}$.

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

No Vjeta teorēmas $n$-tās pakāpes vienādojumam seko, ka $r_1+r_2+\cdots+r_n=-a_1$.

Tātad $|r_1|+|r_2|+\cdots+|r_n|\geq |r_1+r_2+\cdots+r_n|=|a_1|$, un eksistē tāds $i$, ka $|r_i|\geq \frac{|a_1|}{n}$.


# <lo-sample/> LV.TST.1983.11.4

Pierādīt, ka katram pirmskaitlim $p$ var atrast tādus naturālus skaitļus $x$ un $y$, ka $x^2 + y^2 + 1$ dalās ar $p$.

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

Ja $p=2$, var ņemt $x=1$, $y=2$. Pieņemsim, ka $p$ – nepāra skaitlis. Apskatīsim $\frac{p+1}{2}$ skaitļus $0,1,2,\ldots,\frac{p-1}{2}$. Pierādīsim, ka to kvadrāti dod dažādus atlikumus, dalot ar $p$.

Tiešām, ja $x_1^2$ un $x_2^2$ dotu vienādus atlikumus, dalot ar $p$, tad $x_1^2-x_2^2=(x_1+x_2)(x_1-x_2)$ dalās ar $p$. Bet tā nevar būt, jo $0<|x_1+x_2|<p$ un $0<|x_1-x_2|<p$.

Līdzīgi arī $\frac{p+1}{2}$ skaitļi $-0^2-1,-1^2-1,-2^2-1,\ldots,-\left(\frac{p-1}{2}\right)^2-1$ dod dažādus atlikumus, dalot ar $p$.

Abās apskatāmajās skaitļu grupās kopā ir $p+1$ skaitļi. Tāpēc vismaz divi no tiem dod vienādus atlikumus, dalot ar $p$. Viens no šiem skaitļiem ir $x^2$, otrs ir $-y^2-1$. To starpība $x^2+y^2+1$ dalās ar $p$.


# <lo-sample/> LV.TST.1983.11.5

Telpā doti $3n$ punkti. Nekādi $3$ no tiem neatrodas uz vienas taisnes un nekādi $4$ nepieder pie vienas plaknes. Tieši $n$ no šiem punktiem nokrāsoti sarkani, tieši $n$ – zili un tieši $n$ – zaļi. Pierādīt, ka var izveidot $n$ trijstūrus tā, ka katram trijstūrim viena virsotne ir sarkana, viena -- zila un viena – zaļa, un turklāt nekādiem diviem dažādiem trijstūriem nav kopīgu punktu.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No visiem sadalījumiem $n$ trijniekos (katrā trijniekā ir dažādu krāsu punkti) izvēlēsimies sadalījumu, kuram trijstūru laukumu summa ir vismazākā. Var pierādīt, ka tādā gadījumā trijstūri nešķeļas.
