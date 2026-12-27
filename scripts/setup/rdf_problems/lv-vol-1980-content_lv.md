# <lo-sample/> LV.VOL.1980.8.1

Atrisināt vienādojumu $x^2+2x+15=2x\sqrt{2x+15}$.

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

Vienādojumu pārveidojam formā $\left(x-\sqrt{2x+15}\right)^2=0 \Leftrightarrow x=\sqrt{2x+15}$.

Atbilde: $x=5$.


# <lo-sample/> LV.VOL.1980.8.2

$M$ ir paralelograma $ABCD$ malas $BC$ viduspunkts, bet $N$ -- malas $CD$ punkts, kas dala $CD$ attiecībā $CN:ND=1:2$. Dots, ka $\angle BAM=\angle NAD$. Aprēķināt paralelograma $ABCD$ malu garumu attiecību.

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

Tā kā $\angle ABM=\angle ADN$ un $\angle BAM=\angle NAD$ pēc dotā, tad trijstūri $ABM$ un $ADN$ ir līdzīgi. Apzīmējot $AB=CD=x,\ AD=BC=y$, iegūstam $\frac{BM}{AB}=\frac{ND}{AD}$, jeb $\frac{\frac{y}{2}}{x}=\frac{\frac{2}{3}x}{y}$. No šejienes atrodam prasīto attiecību $\frac{x}{y}=\frac{\sqrt{3}}{2}$.

![](LV.VOL.1980.8.2A.png){ width=200px }

30.1. zīm.


# <lo-sample/> LV.VOL.1980.8.3

Atrast visas aritmētiskās progresijas, kas apmierina šādus nosacījumus:

**(A)** tām ir vismaz $3$ locekļi;

**(B)** visi to locekļi ir pirmskaitļi;

**(C)** to diference ir vai nu $10$, vai $100$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionType:C: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja diference ir $10$, tad pirmie $3$ virknes locekļi ir $a,\ a+10$ un $a+20$. Viens no tiem dalās ar $3$, un tas var būt pirmskaitlis tikai, ja ir vienāds ar $3$. Tātad iegūstam progresiju $3$, $13$, $23$.

Otru gadījumu aplūko analogiski, bet šajā gadījumā prasīto virkni neiegūst, jo $203$ nav pirmskaitlis.


# <lo-sample/> LV.VOL.1980.8.4

Ciemi $A$, $B$ un $C$ savienoti cits ar citu ar taisniem ceļiem. Blakus ceļam $AC$ atrodas taisnstūrveida rudzu lauks, kura garums ir $AC$, bet platums ir $1$ km. Blakus ceļam $AB$ atrodas kvadrātveida kviešu lauks, kura malas garums ir $\frac{1}{2}AB$, bet blakus ceļam $BC$ – kvadrātveida kviešu lauks, kura malas garums ir $\frac{1}{3}BC$. Dots, ka rudzu lauka platība ir par $3,25\ \mathrm{km}^2$ lielāka nekā abu kviešu lauku kopējā platība. Aprēķināt attālumus starp ciematiem $A$, $B$ un $C$.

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

Apzīmēsim $AB=x,\ BC=y,\ AC=z$. No dotā iegūstam vienādību: $\left(\frac{1}{2}x\right)^2+\left(\frac{1}{3}y\right)^2=z-3{,}25$. No trijstūra nevienādības izriet, ka $z\le x+y$. Tātad

$$
\left(\frac{1}{2}x\right)^2+\left(\frac{1}{3}y\right)^2+\frac{13}{4}\le x+y \Leftrightarrow \left(\frac{1}{2}x-1\right)^2+\left(\frac{1}{3}y-\frac{3}{2}\right)^2\le 0.
$$

Abiem kvadrātiem jābūt vienādiem ar $0$. Iegūstam $x=2$, $y=\frac{9}{2}$, $z=\frac{13}{2}$.


# <lo-sample/> LV.VOL.1980.8.5

Taisnstūrveida tabulā ar sešām rindiņām un piecām kolonām jāieraksta visi veselie skaitļi no $1$ līdz $30$ (katrs skaitlis tieši vienā rūtiņā). Vai to var izdarīt tā, lai

**(A)** visās rindiņās ierakstīto skaitļu summas būtu vienādas,

**(B)** visās kolonās ierakstīto skaitļu summas būtu vienādas?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ierakstīt skaitļus tā, lai visās rindiņās ierakstīto skaitļu summas būtu vienādas, nevar. Tiešām, pieņemsim, ka katrā rindiņā ierakstīto skaitļu summa ir $S$. Tad $6S=1+2+3+\cdots+30=\frac{30\cdot31}{2}\Leftrightarrow S=\frac{5\cdot31}{2}$, bet $S$ jābūt veselam skaitlim.

**(B)** Skaitļus var ierakstīt tā, lai visās kolonās ierakstīto skaitļu summas būtu vienādas. Piemēram, var katrā kolonnā ierakstīt trīs skaitļu pārus ar summu $31$: pirmajā kolonnā pārus $(1,30)$, $(2,29)$, $(3,28)$, otrajā — $(4,27)$, $(5,26)$, $(6,25)$, utt. Tad katras kolonnas summa ir $3\cdot31=93$.


# <lo-sample/> LV.VOL.1980.9.1

Ar naturālu skaitli atļauts izdarīt šādas operācijas:

**(A)** reizināt ar $2$, $3$ vai $5$;

**(B)** dalīt ar $2$, $3$ vai $5$, ja dalījums ir vesels skaitlis;

**(C)** patvaļīgi mainīt ciparu kārtību (aizliegts pārcelt nulli par pirmo ciparu).

Pierādīt, ka katru naturālu skaitli no intervāla $[11;30]$ var pārveidot par viencipara skaitli, pakāpeniski izdarot atļautās operācijas. Piemēram, $801\to108\to54\to45\to9$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To, ka šādi pārveidojumi ir iespējami, parāda katram skaitlim no dotā intervāla. Piemēram, $11\to33\to165\to156\to52\to25\to5$, utt.


# <lo-sample/> LV.VOL.1980.9.2

Atrisināt vienādojumu

$$
3\cdot\left(\frac{x-2}{x+1}\right)^2+\left(\frac{x+2}{x-1}\right)^2-4\cdot\frac{x^2-4}{x^2-1}=0.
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

Apzīmēsim $\frac{x-2}{x+1}=a$, $\frac{x+2}{x-1}=b$. Tad $3a^2-4ab+b^2=0$. Dalot ar $b^2$ un risinot kvadrātvienādojumu, iegūstam $\frac{a}{b}=\frac{1}{3}$ vai $\frac{a}{b}=1$. Ievietojot $a$ un $b$ vietās atbilstošās izteiksmes, iegūstam standarta vienādojumus, kurus atrisinot iegūstam atbildi: $x\in\{0;\ 3\pm\sqrt7\}$.


# <lo-sample/> LV.VOL.1980.9.3

Virknes $(a_n)$ vispārīgo locekli nosaka formula

$$
a_n=\frac{2^3-1}{2^3+1}\cdot\frac{3^3-1}{3^3+1}\cdot\ldots\cdot\frac{n^3-1}{n^3+1}\cdot\frac{(n+1)^3-1}{(n+1)^3+1}.
$$

Aprēķināt $\lim\limits_{n\to\infty}a_n$.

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

Atzīmēsim, ka $n^3-1=(n-1)\cdot(n^2+n+1)$ un $n^3+1=(n+1)\cdot(n^2-n+1)$. Ievērojot vienādību $k^2+k+1=(k+1)^2-(k+1)+1$, dotajā reizinājumā saīsinās visi locekļi, izņemot pirmos un pēdējos. Iegūstam

$$
a_n=\frac{2}{3}\cdot\frac{n^2+3n+3}{n^2+3n+2},
$$

tāpēc

$$
\lim_{n\to\infty} a_n=\frac{2}{3}.
$$


# <lo-sample/> LV.VOL.1980.9.4

$ABCD$ un $CEFG$ ir kvadrāti ar kopīgu virsotni $C$. $M$ ir nogriežņa $BE$ viduspunkts. Pierādīt, ka nogrieznis $CM$ ir perpendikulārs nogrieznim $DG$ un divas reizes īsāks par to.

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

![](LV.VOL.1980.9.4A.png){ width=200px }

30.2. zīm.

Trijstūri $CBE$ papildinām līdz paralelogramam $CBNE$. No dotā redzams, ka trijstūri $CBN$ un $DCG$ ir vienādi (vienādas malas $DC=CB$, $CG=BN$ un leņķi starp tām). Šie trijstūri pagriezti viens pret otru $90^\circ$ leņķī. Tātad $CM\perp DG$ un $CM$ ir divas reizes īsāks par $DG$.


# <lo-sample/> LV.VOL.1980.9.5

$27$ kubiņi ar izmēriem $1\times1\times1$ salikti tā, ka tie veido kubu ar izmēriem $3\times3\times3$. Vienā no kubiņiem atrodas figūra. Ja figūra atrodas kādā kubiņā $A$, tad ar vienu gājienu tā var pāriet uz jebkuru no kubiņiem, kam ir kopīga skaldne ar $A$.

**(A)** Vai figūra var pārvietoties tā, lai katrā kubiņā tā nonāktu tieši vienu reizi un ar pēdējo gājienu tā atgrieztos sākotnējā kubiņā?

**(B)** Viens lielā kuba stūra kubiņš ir noņemts. Vai figūra var pārvietoties tā, lai katrā atlikušajā kubiņā tā nonāktu tieši vienu reizi un ar pēdējo gājienu atgrieztos sākotnējā kubiņā?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, nevar. Iekrāsosim mazos kubiņus šahveida kārtībā (blakusstāvošie dažādās krāsās). Veidojas $14$ melni un $13$ balti kubiņi. Lai figūra apietu visus kubiņus, tai jāizdara $27$ gājieni, katru reizi pārejot uz pretējās krāsas kubiņu. Bet tādā gadījumā pēc $27$ gājiena tā nevarēs atgriezties sākotnējā kubiņā, jo tā atradīsies pretējās krāsas kubiņā.

**(B)** To var izdarīt.


# <lo-sample/> LV.VOL.1980.10.1

Atrisināt vienādojumu $\operatorname{tg}2x\cdot\operatorname{tg}7x=1$.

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

Vienādojumu pārveidojam formā:

$$
\frac{\sin 2x}{\cos 2x}\cdot\frac{\sin 7x}{\cos 7x}=1 \Leftrightarrow \cos 9x=0;\qquad x=\frac{\pi}{18}\cdot(2n+1),\ n\in \mathbb{Z}.
$$

Taču vērtības $n=9k+4$ neder, jo tad nav definēti sākotnējie tangensi.


# <lo-sample/> LV.VOL.1980.10.2

Atrast funkcijas $f(x)=2\sin x+\cos 2x+3$ lielāko iespējamo vērtību.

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

Izpildot pārveidojumus, doto funkciju pārveidojam formā $4\frac{1}{2}-2\left(\sin x-\frac{1}{2}\right)^2$. Tātad tās lielākā iespējamā vērtība ir $4\frac{1}{2}$, kuru tā pieņem visos punktos, kad $\sin x=\frac{1}{2}$.


# <lo-sample/> LV.VOL.1980.10.3

Pierādīt, ka eksistē $5$ dažādi pirmskaitļi $a$, $b$, $c$, $d$ un $e$ ar šādu īpašību: lai kā izvēlētos zīmes izteiksmē $\pm a \pm b \pm c \pm d \pm e$, iegūtais skaitlis nedalās ar $9$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja skaitļus $a$, $b$, $c$, $d$, $e$ izvēlēsimies formā $9k+1$, tad uzdevuma nosacījumi izpildīsies, jo faktiski tā ir piecu vieninieku summa ar dažādām zīmēm pēc moduļa $9$. Šādus piecus pirmskaitļus var izvēlēties, piemēram, šādi: $19$, $37$, $73$, $109$, $127$.


# <lo-sample/> LV.VOL.1980.10.4

Jāatrod galīga punktu kopa $M$, kurai piemīt šāda īpašība: katriem diviem dažādiem kopas $M$ punktiem $A$ un $B$ eksistē tādi divi dažādi kopas $M$ punkti $C$ un $D$, ka $AB \parallel CD$.

**(A)** Uzrādīt tādu kopu $M$, kuras visi punkti pieder pie vienas plaknes, bet ne pie vienas taisnes.

**(B)** Vai var atrast tādu kopu $M$, kuras visi punkti nepieder pie vienas plaknes?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Par punktu kopu plaknē, kas apmierina uzdevuma nosacījumus, var ņemt, piemēram, regulāra sešstūra virsotņu kopu.

**(B)** Punktu kopu, kas visa neatrodas vienā plaknē, var iegūt, piemēram, kā divu regulāru sešstūru virsotņu kopu, ja tiem viena galvenā diagonāle ir kopīga, bet plaknes nesakrīt.


# <lo-sample/> LV.VOL.1980.10.5

Kvadrātveida tabulas izmēri ir $n \times n$ rūtiņas. Katras rūtiņas malas garums ir $1$. Tiek novilktas lauztas līnijas, kas sākas kreisajā apakšējā stūrī, iet pa rūtiņu malām un beidzas augšējā labajā stūrī un kuru garums ir $2n$. Kāds mazākais skaits šādu lauztu līniju jānovelk, lai caur katras rūtiņas virsotni ietu vismaz viena no tām?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim kvadrātveida tabulas virsotnes ar $ABCD$, un pieņemsim, ka mums jāvelk lauztas līnijas no $A$ uz $C$. Aplūkosim mezglu punktus, kas atrodas uz diagonāles $BD$. Tādu punktu skaits ir $n+1$. Katra no lauztajām līnijām var saturēt tikai vienu no šiem punktiem. Tātad lauzto līniju skaits ir ne mazāks kā $n+1$. Viegli konstruēt piemēru, kad lauzto līniju skaits ir $n+1$.


# <lo-sample/> LV.VOL.1980.11.1

Atrisināt vienādojumu $\sin 3x+1=\cos 2x+\sin x$.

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

Vienādojumu pārveidojam

$$
\sin 3x+1=\cos 2x+\sin x \Leftrightarrow 1-\cos 2x=\sin x-\sin 3x \Leftrightarrow 2\sin^2 x=-2\sin x\cos 2x
$$

$$
\Leftrightarrow 2\sin x(\sin x+\cos 2x)=0.
$$

Atbilde: $x\in\left\{\pi n,\ \frac{\pi}{2}+2\pi n,\ -\frac{\pi}{6}+2\pi n,\ \frac{7\pi}{6}+2\pi n\right\},\ n\in Z$.


# <lo-sample/> LV.VOL.1980.11.2

Atrisināt vienādojumu $\log_4 4x \cdot \log_4 x+\log_x 2x \cdot \log_x 2+\frac{19}{16}=0$.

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

Apzīmējot $\log_2 x=y$, iegūstam

$$
\frac{y+2}{2}\cdot\frac{y}{2}+\frac{y+1}{y}\cdot\frac{1}{y}+\frac{19}{16}=0.
$$

To var pārveidot formā

$$
\left(y+\frac{2}{y}\right)^2+2\left(y+\frac{2}{y}\right)+\frac{3}{4}=0.
$$

Pastāv divas iespējas: $y+\frac{2}{y}=-\frac{3}{2}$, $y+\frac{2}{y}=-\frac{1}{2}$. Abos gadījumos vienādojumiem nav atrisinājumu.


# <lo-sample/> LV.VOL.1980.11.3

Kubs, kura šķautnes garums ir $1$, rotē ap savu diagonāli (ne ap skaldnes diagonāli). Atrast tās telpas daļas tilpumu, kas kopīga visiem kuba stāvokļiem.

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

Šī telpas daļa sastāv no diviem konusiem, kuru virsotnes atrodas kuba virsotnēs. Tās tilpums ir $\frac{\pi\sqrt{3}}{8}$.


# <lo-sample/> LV.VOL.1980.11.4

Dots, ka $m<n<100$, $m$ un $n$ – naturāli skaitļi. Pierādīt, ka, pārveidojot $\frac{m}{n}$ bezgalīgā periodiskā decimāldaļā, tās pirmie trīs cipari aiz komata nevar būt $167$. Vai kaut kur šīs daļas pierakstā var atrasties triju pēc kārtas sekojošu ciparu grupa $167$?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka ciparu grupa $167$ nevar atrasties nekur šādas daļas pierakstā. Pieņemsim no pretējā, ka $\frac{m}{n}=0{,}a_1a_2\ldots a_k167\ldots$. Tad

$$
\frac{10^k\cdot m-n\cdot \overline{a_1a_2\ldots a_k}}{n}=\frac{r}{n}=0{,}167\ldots .
$$

Tas nozīmē, ka $0{,}167\leq \frac{r}{n}\leq 0{,}168$.

Pareizinot šo nevienādību ar $6$, iegūstam $1{,}002\leq \frac{6r}{n}\leq 1{,}008$. Tā kā $\frac{6r}{n}\geq 1{,}002$, tad $\frac{6r}{n}>1$, tātad $6r>n$; tā kā $n$ un $6r$ ir veseli skaitļi, tad $6r\geq n+1$ un $\frac{6r}{n}\geq \frac{n+1}{n}=1+\frac{1}{n}>1{,}01$ (jo $n<100$). Tas ir pretrunā ar to, ka $\frac{6r}{n}<1{,}008$.


# <lo-sample/> LV.VOL.1980.11.5

Uz rūtiņu lapas uzzīmēts daudzstūris, kura malas iet pa rūtiņu līnijām. Katrā daudzstūra malējā rūtiņā ierakstīts skaitlis. Jānis grib ierakstīt arī katrā daudzstūra iekšējā rūtiņā pa skaitlim tā, lai katrā iekšējā rūtiņā ierakstītais skaitlis būtu četrās blakus esošajās rūtiņās ierakstīto skaitļu vidējais aritmētiskais. (Divas rūtiņas sauc par blakus esošām, ja tām ir kopīga mala.) Pierādīt, ka Jānis to var izdarīt ne vairāk kā vienā veidā.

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

Pieņemsim no pretējā, ka Jānim izdevies aizpildīt daudzstūra iekšējās rūtiņas ar skaitļiem divos dažādos veidos. Atņemsim no vienas tabulas skaitļiem otras tabulas skaitļus (no katras atbilstošās rūtiņas pirmās tabulas skaitļa atņem otrās tabulas skaitli). Iegūsim tabulu, kuras malējās rūtiņās ierakstītas nulles, bet eksistē iekšēja rūtiņa, kurā ir ierakstīts nenulles skaitlis. Uzskatīsim, ka tas ir pozitīvs. Starp visiem tabulas skaitļiem izvēlēsimies vislielāko. Aplūkosim rūtiņu, kurā ierakstīts šis skaitlis $a$. Tad šai rūtiņai blakusstāvošajās rūtiņās arī visiem skaitļiem jābūt vienādiem ar $a$. Tiešām, vidējais skaitlis ir blakusstāvošo skaitļu vidējais aritmētiskais, bet tie visi nepārsniedz $a$, tātad ir vienādi ar $a$. Tas nozīmē, ka katrai rūtiņai, kurā ierakstīts skaitlis $a$, blakusstāvošajās rūtiņās arī ierakstīts skaitlis $a$. Tā kā no jebkuras rūtiņas var aiziet uz jebkuru rūtiņu, vairākas reizes pārejot uz blakusstāvošo, tad visi skaitļi tabulā ir vienādi ar $a$. Iegūta pretruna, jo tabulas malējās rūtiņās ierakstītas nulles.
