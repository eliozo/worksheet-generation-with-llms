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
