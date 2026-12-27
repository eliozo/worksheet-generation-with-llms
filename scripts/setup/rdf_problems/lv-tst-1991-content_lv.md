# <lo-sample/> LV.TST.1991.9_10.1

Doti $33$ dažādi naturāli skaitļi; neviens no tiem nepārsniedz $100$. Pierādīt, ka starp tiem var izvēlēties divus tādus, kuru starpība ir $8$, $9$ vai $17$.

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

Sadalīsim visus naturālos skaitļus no $1$ līdz $100$ četrās grupās pa $25$ sekojošiem skaitļiem. Vienā no šīm grupām ir vismaz $9$ dotie skaitļi. Samazināsim visus šīs grupas skaitļus par vienu un to pašu lielumu tā, lai mazākais no dotajiem skaitļiem kļūtu vienāds ar $1$; tad pārējie no $9$ skaitļiem nepārsniedz $25$. Ja kāds no dotajiem skaitļiem ir $9$, tad realizējas starpība $9-1=8$.

Aplūkojam astoņus skaitļu trijniekus, kas satur visus skaitļus no $1$ līdz $25$ (izņemot $9$):

$(1,10,18)$, $(2,11,19)$, $(3,12,20)$, $(4,13,21)$,

$(5,14,22)$, $(6,15,23)$, $(7,16,24)$, $(8,17,25)$.

Kādā no šiem trijniekiem būs divi dotie skaitļi; starpība starp tiem būs $8$, $9$ vai $17$.


# <lo-sample/> LV.TST.1991.9_10.2

Dots, ka $a$, $b$ un $c$ ir pozitīvi skaitļi un $a+b+c=1$. Pierādīt, ka

$$(1+a)(1+b)(1+c)\ge 8(1-a)(1-b)(1-c).$$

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

No vienādības $a+b+c=1$ seko, ka $1+a=(1-b)+(1-c)$. No nevienādības starp skaitļu vidējo aritmētisko un vidējo ģeometrisko iegūstam

$$1+a=(1-b)+(1-c)\ge 2\sqrt{(1-b)(1-c)}.$$

Līdzīgi

$$1+b\ge 2\sqrt{(1-a)(1-c)},$$

$$1+c\ge 2\sqrt{(1-a)(1-b)}.$$

Sareizinot šīs trīs nevienādības, iegūstam prasīto.


# <lo-sample/> LV.TST.1991.9_10.3

Augoša aritmētiskā progresija sastāv no $12$ naturāliem skaitļiem. Tās diference nepārsniedz $1991$. Pierādīt, ka visi progresijas locekļi nevar vienlaicīgi būt pirmskaitļi.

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

Pieņemsim, ka visi progresijas locekļi ir pirmskaitļi. Ja mēs pierādīsim, ka diferencei $d$ jādalās ar $2$, $3$, $5$, $7$, $11$, tad $d\ge 2\cdot 3\cdot 5\cdot 7\cdot 11=2310$, un būs iegūta pretruna.

Apzīmēsim ar $p$ vienu no minētajiem pirmskaitļiem. Pieņemsim pretējo, ka $d$ nedalās ar $p$. Pierādīsim, ka pirmie $p$ progresijas locekļi dod dažādus atlikumus, dalot ar $p$. Tiešām, ja $a_j$ un $a_i$ dotu vienādus atlikumus, dalot ar $p$, tad $a_j-a_i=d(j-i)$ dalās ar $p$. Tā kā $d$ nedalās ar $p$, tad $(j-i)$ dalās ar $p$. Bet tas nav iespējams, jo $|j-i|<p$.

Tā kā dažādo atlikumu skaits ir $p$, tad starp atlikumiem būs arī skaitlis $0$. Tātad vismaz viens progresijas loceklis dalās ar $p$.

Šis loceklis var būt pirmskaitlis tikai, ja vienāds ar $p$. Tā kā $p<12$, tad jāaplūko gadījums, kad $a_1<12$. Tad aplūkosim progresijas locekli ar numuru $(a_1+1)$ (tas ir viens no aplūkojamajiem $12$ progresijas locekļiem). Šis loceklis ir vienāds ar $a_1+a_1\cdot d=a_1(1+d)$, un, tātad, nav pirmskaitlis ($a_1>1, 1+d>1$). Apgalvojums pierādīts.


# <lo-sample/> LV.TST.1991.9_10.4

Uz riņķa līnijas fiksēti punkti $A$, $B$, $C$, $D$ (šādā secībā). Uz riņķa līnijas loka $BC$, kas nesatur punktus $A$ un $D$, izvēlamies patvaļīgu punktu $P$, kas nesakrīt ne ar $B$, ne ar $C$. Apzīmēsim taisnes $BC$ krustpunktus ar $AP$ un $DP$ attiecīgi ar $M$ un $N$. Pierādīt, ka $\frac{BM\cdot NC}{MN}$ vērtība nav atkarīga no tā, kurš punkts $P$ izvēlēts.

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

Konstruēsim riņķa līniju caur $D$, $M$ un $P$; apzīmēsim tās otro krustpunktu ar taisni $BC$ ar $K$ (skat. 41.7. zīm.).

![](LV.TST.1991.9_10.4A.png){ width=250px }

41.7. zīm.

Apzīmēsim $\angle APD=\alpha$. Lielums $\alpha$ nav atkarīgs no punkta $P$ izvēles. No vienādības $\angle BKD=\angle MKD=\angle MPD=\alpha$ seko, ka $\angle BKD$ ir konstants lielums $\alpha$. Tātad punkts $K$ ir fiksēts.

No teorēmas par hordu nogriežņu reizinājumiem seko, ka

$$(BM+MN)\cdot NC=PN\cdot ND=MN\cdot NK=MN\cdot (NC+CK),$$

no kurienes

$$\frac{BM\cdot NC}{MN}=CK=\operatorname{const},$$

ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1991.9_10.5

Kongresa delegātiem jāievēl komisija. Katram delegātam ir $10$ viņam tuvas kandidatūras. Komisija apmierina delegātu, ja tajā ir kaut viens viņam tuvs kandidāts. Izrādījās, ka katrus $6$ delegātus var vienlaicīgi apmierināt, ievēlot kādu no $2$ cilvēkiem sastāvošu komisiju. Pierādīt, ka var ievēlēt $10$ cilvēku komisiju, kas vienlaicīgi apmierina visus delegātus.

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

Pieņemsim, ka $A$ ir patvaļīgs kongresa delegāts; apzīmēsim ar $\{K_1,K_2,\ldots,K_{10}\}$ viņa simpātiju kopu. Ja tā apmierina visus delegātus, tad vajadzīgais pierādīts. Pieņemsim, ka tā neapmierina delegātu $B$, kura simpātiju kopa ir $\{S_1,S_2,\ldots,S_{10}\}$ (tai nav kopīgu elementu ar $A$ simpātiju kopu). Apskatīsim četras iespējamās komisijas:

**(A)** $\{K_1,\ldots,K_5,S_1,\ldots,S_5\}$,

**(B)** $\{K_1,\ldots,K_5,S_6,\ldots,S_{10}\}$,

**(C)** $\{K_6,\ldots,K_{10},S_1,\ldots,S_5\}$,

**(D)** $\{K_6,\ldots,K_{10},S_6,\ldots,S_{10}\}$.

Mēs apgalvojam, ka vismaz viena no tām apmierina visus delegātus. Tiešām, pieņemsim pretējo, ka šīs komisijas neapmierina attiecīgi delegātus $C,D,E,F$. Tad viegli pārbaudīt, ka $6$ cilvēku grupu $A,B,C,D,E,F$ neapmierina nekāda divu cilvēku komisija. Prasītais pierādīts.


# <lo-sample/> LV.TST.1991.11.1

Visi skaitļi $a_1,a_2,\ldots,a_n$ lielāki par $1$. Zināms, ka

$$|a_2-a_1|<1,\ |a_3-a_2|<1,\ldots,\ |a_n-a_{n-1}|<1.$$

Pierādīt, ka

$$\frac{a_1}{a_2}+\frac{a_2}{a_3}+\ldots+\frac{a_{n-1}}{a_n}+\frac{a_n}{a_1}<2n-1.$$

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

Ja $a_k<a_{k+1}$, tad $\frac{a_k}{a_{k+1}}<1$. Ja $a_k\ge a_{k+1}$, tad $\frac{a_k}{a_{k+1}}<\frac{a_{k+1}+1}{a_{k+1}}<2$, jo $a_{k+1}>1$.

Pieņemsim, ka $s$ indeksa $k$ vērtībām pastāv nevienādība $a_k<a_{k+1}$, bet $n-1-s$ vērtībām pastāv nevienādība $a_k\ge a_{k+1}$. Tad

$$a_n-a_1=(a_n-a_{n-1})+(a_{n-1}-a_{n-2})+\cdots+(a_2-a_1)\le s.$$

Tāpēc $\frac{a_n}{a_1}\le \frac{a_1+s}{a_1}<s+1$, jo $a_1>1$.

Tātad apskatāmā summa mazāka par

$$s+2\cdot(n-1-s)+s+1=2n-1.$$


# <lo-sample/> LV.TST.1991.11.2

Telpā doti $7$ punkti; nekādi $4$ no tiem neatrodas vienā plaknē. Katrs taisnes nogrieznis, kas savieno divus no šiem punktiem, nokrāsots baltā vai melnā krāsā. Pierādīt, ka var atrast divus trijstūrus, kam nav kopīgas malas un katram no kuriem visas $3$ malas ir vienādi nokrāsotas (varbūt vienam trijstūrim baltas, bet otram — melnas).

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

*Lemma.* Ja uzdevumā norādītajā veidā nokrāsoti nogriežņi, kas savieno $6$ punktus, tad noteikti atradīsies trijstūris, kura visas malas nokrāsotas vienādi.

*Pierādījums.* Izvēlamies vienu punktu. No pieciem nogriežņiem, kas no tā iziet, vismaz trīs nokrāsoti vienādi (pieņemsim, balti). Ja kaut divi no šo nogriežņu otrajiem galapunktiem savienoti ar baltu nogriezni, iegūstam trijstūri ar baltām malām; pretējā gadījumā iegūstam trijstūri ar melnām malām, kura virsotnes ir šo trīs nogriežņu galapunkti. Lemma pierādīta.

Pieņemsim, ka starp $7$ dotajiem punktiem esam atraduši baltu trijstūri $ABC$. Apskatām $6$ punktus bez $A$. Starp tiem jābūt vienkrāsainam trijstūrim. Ja tam nav malas $BC$, esam atraduši prasītos trijstūrus. Tāpēc apskatīsim gadījumu, kad ir vienkrāsains trijstūris $BCA_1$; skaidrs, ka tas ir balts. Līdzīgi atrodam arī baltus trijstūrus $ACB_1$ un $ABC_1$.

Ja kaut divi no punktiem $A_1$, $B_1$, $C_1$ atšķiras (pieņemsim, $A_1$ nav $B_1$), mēs iegūstam prasītos trijstūrus $BCA_1$ un $ACB_1$. Tātad jāaplūko gadījums, kad tie visi ir viens punkts $S$. $ABCS$ sauksim par baltu tetraedru.

Aplūkosim $3$ atlikušos punktus. Ja kaut viens no tiem savienots ar divām baltā tetraedra virsotnēm ar baltiem nogriežņiem (piemēram, $M$ ar $A$ un $B$), iegūsim divus baltus trijstūrus $MAB$ un $CAS$. Tātad balto nogriežņu, kas savieno tetraedru ar pārējiem punktiem, ir ne vairāk kā $3$. Tas nozīmē, ka ir tetraedra virsotne (pieņemsim, $S$), kas savienota ar pārējiem punktiem $M$, $N$, $K$ ar melniem nogriežņiem. Ja visi punkti $M$, $N$, $K$ savienoti savā starpā ar baltiem nogriežņiem, der trijstūri $ABC$ un $MNK$; ja, piemēram, $M$ un $N$ savienoti ar melnu nogriezni, der trijstūri $ABC$ un $MNS$.


# <lo-sample/> LV.TST.1991.11.3

Dots polinoms $2x^3-60x^2+ax$, $a$ — vesels skaitlis. Zināms, ka, ievietojot $x$ vietā kaut kādus trīs viens otram sekojošus naturālus skaitļus, polinoma vērtība ir trīs viens otram sekojoši naturāli skaitļi. Atrast šīs polinoma vērtības.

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

Apzīmēsim doto polinomu ar $f(x)$. Tad

$$f(n)=m,\quad f(n+1)=m+1,\quad f(n+2)=m+2.$$

Aplūkosim jaunu polinomu $g(x)=f(x)-x-m+n$.

Viegli pārliecināties, ka $g(n)=g(n+1)=g(n+2)=0$.

Tā kā $g(x)$ koeficients pie vecākā locekļa ir $2$, tad

$$g(x)=2(x-n)(x-(n+1))(x-(n+2)).$$

Vienādībā

$$2x^3-60x^2+(a-1)x-m+n=2(x-n)(x-(n+1))(x-(n+2))$$

pielīdzinām koeficientus pie $x^2$; iegūstam $2(n+n+1+n+2)=60$, tātad $n=9$.

Pielīdzinot brīvos locekļus, iegūstam $9-m=-2\cdot 9\cdot 10\cdot 11$, no kurienes $m=1989$.

Tātad meklējamās polinoma vērtības ir $1989$, $1990$, $1991$.


# <lo-sample/> LV.TST.1991.11.4

Uz trijstūra $ABC$ malām $AB$, $BC$, $CA$ ņemti atbilstoši punkti $N$, $M$ un $K$, kas nav virsotnes. Zināms, ka taisnes $AM$, $BK$, $CN$ krustojas vienā punktā. Leņķa $A$ bisektrise krusto malu $BC$ punktā $L$. Zināms, ka punkti $A$, $N$, $L$, $M$, $K$ atrodas uz vienas riņķa līnijas. Pierādīt, ka $AM$ ir trijstūra $ABC$ augstums.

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

No sakarības starp sekanšu nogriežņiem riņķī $BN\cdot BA=BM\cdot BL$ un $CK\cdot CA=CL\cdot CM$. Izdalot šīs vienādības vienu ar otru, iegūstam

$$\frac{BM}{MC}=\frac{BN\cdot AB\cdot CL}{BL\cdot CK\cdot CA}.$$

No bisektrises īpašības seko, ka $\frac{AB}{AC}=\frac{BL}{CL}$; tāpēc $\frac{BM}{MC}=\frac{BN}{CK}$.

No Čevas teorēmas $\frac{BM}{MC}\cdot \frac{CK}{KA}\cdot \frac{AN}{NB}=1$; tāpēc $AN=AK$. No šīs vienādības un no tā, ka $\angle NAL=\angle KAL$, seko trijstūru $ANL$ un $AKL$ vienādība. Tātad $AL$ ir dotā riņķa diametrs, un $\angle AML=90^{\circ}$.


# <lo-sample/> LV.TST.1991.11.5

Funkcija $f(x)$ definēta visām naturālām argumenta vērtībām; tās vērtības ir naturāli skaitļi. Vai var būt, ka visiem naturāliem $x$ pastāv vienādība

$$f(f(x))=x+1991?$$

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

Nē.

Aplūko šīs funkcijas redukciju pēc moduļa $1991$ un pierāda, ka kopā $Z_{1991}=\{0,1,2,\ldots,1990\}$ tai izpildās īpašības

**(A)** $f(x)\equiv y\pmod{1991}\Longleftrightarrow f(y)\equiv x\pmod{1991}$,

**(B)** $f(x)\not\equiv x\pmod{1991}$.

Tātad kopai $Z_{1991}$ jāsadalās skaitļu pāros, bet tas nav iespējams, jo tā satur nepāra skaitu elementu.


# <lo-sample/> LV.TST.1991.12.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
5x\left(1+\frac{1}{x^2+y^2}\right)=12,\\
5y\left(1-\frac{1}{x^2+y^2}\right)=4.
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

Apzīmēsim $\frac{1}{x^{2}+y^{2}}=t$. Tad $x=\frac{12}{5(t+1)}$, $y=\frac{4}{5(1-t)}$. Tāpēc

$$
x^{2}+y^{2}=\frac{1}{t}=\frac{144}{25(t+1)^{2}}+\frac{16}{25(t-1)^{2}}.
$$

Pārveidojot, iegūstam

$$
25t^{4}-160t^{3}+206t^{2}-160t+25=0.
$$

Izdalām ar $t^{2}$:

$$
25\left(t^{2}+\frac{1}{t^{2}}\right)-160\left(t+\frac{1}{t}\right)+206=0.
$$

Apzīmējam $t+\frac{1}{t}=z$; tad

$$
25(z^{2}-2)-160z+206=0,\quad z_{1}=\frac{6}{5},\quad z_{2}=\frac{26}{5}.
$$

Pirmajā gadījumā atrisinājumu nav. Otrajā gadījumā $t_{1}=5$, $t_{2}=\frac{1}{5}$.

Atbilstoši $x_{1}=\frac{2}{5}$, $y_{1}=-\frac{1}{5}$ un $x_{2}=2$, $y_{2}=1$.

Pārbaude parāda, ka abi atrisinājumi der.


# <lo-sample/> LV.TST.1991.12.2

No $n^3$ vienādiem kubiņiem salikts kubs. Atzīmēti vairāk nekā $\frac{3}{2}n^2$ mazie kubiņi. Pierādīt, ka var atrast taisnleņķa trijstūri, kura virsotnes atrodas atzīmēto kubiņu centros un katetes paralēlas kuba šķautnēm.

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

Katram atzīmētajam kubiņam aplūkosim $3$ rindas no $n$ kubiņiem katra, kas šo atzīmēto kubiņu satur. Ja prasītā taisnleņķa trijstūra nebūtu, tad vismaz divas no šīm rindām citus atzīmētos kubiņus nesaturētu. Tad šādu rindu iznāktu vairāk nekā $\frac{3}{2}n^{2}\cdot 2=3n^{2}$ (katru rindu var ieskaitīt tikai vienu reizi), bet kubā pavisam ir tikai $3n^{2}$ rindu. (Ar rindu saprotam $n$ kubiņus, kuru centri atrodas uz taisnes, kas paralēla vienai no kuba šķautnēm.)


# <lo-sample/> LV.TST.1991.12.3

Trijstūrī $ABC$ mazākais leņķis ir $\angle BAC=30^{\circ}$. Uz malām $AB$ un $AC$ atlikti attiecīgi punkti $M$ un $N$ tā, ka $BM=CN=BC$. Pierādīt, ka nogrieznis $MN$ perpendikulārs nogrieznim, kas savieno ievilktā un apvilktā riņķu centrus, un vienāds ar to.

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

Apzīmēsim ievilktā riņķa centru ar $I$, apvilktā riņķa centru ar $O$, punktu, kur $BI$ pagarinājums krusto apvilkto riņķa līniju, ar $K$ (skat. 41.8. zīm.).

![](LV.TST.1991.12.3A.png){ width=300px }

41.8. zīm.

Mēs pierādīsim, ka trijstūri $CNM$ un $KOI$ ir vienādi; no tā sekos, ka $NM = OI$. Mēs pierādīsim, ka trijstūris $CNM$ iegūstams no trijstūra $KOI$ ar pagriezienu par $90^{\circ}$; no tā sekos, ka $NM \perp OI$.

Apzīmēsim riņķa rādiusu ar $R$. Tad $BC = 2R \sin A = R$; tātad arī $BM = CN = R$. Tā kā $BI$ ir $\angle B$ bisektrise, tad $K$ ir loka $AC$ viduspunkts, tāpēc $OK \perp NC$; skaidrs arī, ka $OK = NC$.

Ievērosim, ka $\triangle MBK = \triangle CBK$ (pēc divām malām un leņķa starp tām). Tāpēc $MK = CK$. Tā kā $\angle BKC = \angle BAC = 30^{\circ}$, tad $\angle MKC = 60^{\circ}$; $MKC$ ir vienādmalu trijstūris, un tātad $MC = CK$.

No trijstūra $BIC$ ārējā leņķa īpašības seko, ka

$$\angle CIK = \angle CBK + \angle ICB = \frac{1}{2}(\angle ABC + \angle BCA).$$

Tai pašā laikā

$$\angle ICK = \angle ICA + \angle ACK = \frac{1}{2}\angle BCA + \angle ABK = \frac{1}{2}(\angle BCA + \angle ABC).$$

Tātad $\angle CIK = \angle ICK$, $IKC$ ir vienādsānu trijstūris un $CK = IK$. Tā kā jau pierādīts, ka $MC = CK$, iegūstam, ka $MC = IK$.

Trijstūris $MBC$ ir vienādsānu, tātad tā virsotnes leņķa bisektrise ir arī augstums; tāpēc $IK \perp MC$. Beidzot, $\angle OKI = \angle NCM$ kā leņķi ar savstarpēji perpendikulārām malām. Tāpēc $\triangle OKI = \triangle NCM$ pēc divām malām un leņķa starp tām. Divu malu pāru perpendikularitāte nosaka to, ka tie iegūstami viens no otra ar pagriezienu par $90^{\circ}$.

Līdz ar to prasītais pierādīts.


# <lo-sample/> LV.TST.1991.12.4

No koordinātu plaknes punkta $(x,y)$ ar vienu gājienu drīkst pāriet uz jebkuru no punktiem $(x,y+2x)$, $(x,y-2x)$, $(x-2y,y)$, $(x+2y,y)$. Ja ar kādu gājienu pāriets no $A$ uz $B$, tad ar tieši sekojošo gājienu nedrīkst iet uzreiz atpakaļ uz $A$. Pierādīt, ka, izejot no punkta $(2,\sqrt{2})$, un ar pirmo gājienu nepārejot uz punktu $(2-2\sqrt{2},\sqrt{2})$, izejas punktā vairs nav iespējams atgriezties.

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

Aplūkojam, kā mainās attāluma kvadrāts no punkta līdz koordinātu sākumpunktam. Pieņemsim, ka esam nonākuši punktā, kuram attāluma kvadrāts līdz koordinātu sākumpunktam ir maksimālais. Var pierādīt, ka tas var samazināties tikai gadījumā, ja tas ir pretējs iepriekšējam gājienam, bet tas ir aizliegts. Tāpēc attālums visu laiku palielināsies un atgriezties sākumpunktā nav iespējams.


# <lo-sample/> LV.TST.1991.12.5

Dots, ka $n_1,n_2,\ldots,n_k$ — naturāli skaitļi, pie tam $2^{n_1}-1$ dalās ar $n_2$, $2^{n_2}-1$ dalās ar $n_3$, $\ldots$, $2^{n_{k-1}}-1$ dalās ar $n_k$, $2^{n_k}-1$ dalās ar $n_1$.

Pierādīt, ka $n_1=n_2=\cdots=n_k=1$.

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

Ja kāds $n_i=1$, tad viegli iegūt, ka arī pārējie $n_k$ ir vieninieki. Tāpēc pieņemsim, ka visi $n_i$ ir atšķirīgi no $1$. Protams, tie ir nepāra skaitļi. Apzīmēsim skaitļa $n_i$ mazāko pirmreizinātāju ar $p_i$.

No kongruences $2^{n_i}\equiv 1\pmod{n_{i+1}}$ seko, ka $2^{n_i}\equiv 1\pmod{p_{i+1}}$.

No Fermā mazās teorēmas seko, ka $2^{p_{i+1}-1}\equiv 1\pmod{p_{i+1}}$.

Apzīmēsim ar $x$ mazāko naturālo skaitli, kuram $2^x\equiv 1\pmod{p_{i+1}}$; skaidrs, ka $x>1$.

Tad $x\mid n_i$ un $x\mid p_{i+1}-1$.

No pirmās dalāmības seko, ka $p_i\le x$ (jo $p_i$ ir mazākais $n_i$ dalītājs, neskaitot $1$); no otrās dalāmības seko, ka $p_{i+1}>x$.

Rezultātā iegūstam, ka $p_i<p_{i+1}$ visiem $i$. Šīs nevienādības cikliski dod pretrunu.

Apgalvojums pierādīts.
