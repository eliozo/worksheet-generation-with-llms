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


# <lo-sample/> LV.TST.1980.8_9.1

Atrisināt pozitīvos skaitļos vienādojumu sistēmu

$$
\begin{cases}
x + y^2 + z^3 = 3,\\
x^3 + y + z^2 = 3,\\
x^2 + y^3 + z = 3.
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

Acīmredzot sistēmai ir atrisinājums pozitīvos skaitļos $(1,1,1)$. Pierādīsim, ka cita atrisinājuma pozitīvos skaitļos nav.

Pieņemsim no pretējā, ka tai ir atrisinājums $\left(x, y, z\right)$ pozitīvos skaitļos, kas ir atšķirīgs no $\left(1, 1, 1\right)$. Skaidrs, ka kāds no šiem skaitļiem ir lielāks par $1$ un kāds — mazāks par $1$. Tā kā sistēma ir simetriska attiecībā pret mainīgo $x$, $y$, $z$ ciklisku samainīšanu, tad varam pieņemt, ka

$x>1$.

Apskatīsim vairākus gadījumus (atceroties, ka vai nu $0<y<1$, vai $0<z<1$).

$1.$ $y\geq 1,\quad 0<z<1$.

Tā kā $x^2>x,\quad y^3\geq y^2,\quad z>z^3$, tad $1.$ un $3.$ vienādojumi ir pretrunīgi.

Līdzīgas pretrunas iegūst arī pārējos gadījumos.


# <lo-sample/> LV.TST.1980.8_9.2

Dots, ka $a$, $b$ un $c$ – reāli skaitļi, un visiem $x$ no intervāla $[0; 1]$ pastāv sakarība $\left|ax^2 + bx + c\right| \leq 1$. Atrast izteiksmes $\left|a\right| + \left|b\right| + \left|c\right|$ lielāko iespējamo vērtību.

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

Funkcijas $ax^2+bx+c$ vērtības punktos $0$, $\frac{1}{2}$, $1$ apzīmēsim atbilstoši ar $f_1$, $f_2$, $f_3$. Tad

$$
\begin{cases}
f_1=c,\\
f_2=\frac{1}{4}a+\frac{1}{2}b+c,\\
f_3=a+b+c.
\end{cases}
$$

Atrisinot sistēmu, iegūstam

$$
\begin{cases}
a=2f_1-4f_2+2f_3,\\
b=-3f_1+4f_2-f_3,\\
c=f_1.
\end{cases}
$$

Tā kā $|f_k|\leq 1$, tad $|a|\leq 8$, $|b|\leq 8$, $|c|\leq 1$, un izteiksmes $|a|+|b|+|c|$ vērtība nepārsniedz $17$. Vērtība $17$ realizējas trinomam $8x^2-8x+1$.


# <lo-sample/> LV.TST.1980.8_9.3

Kādā darbnīcā strādā $8$ strādnieki. Katru dienu darbā ierodas tikai $5$ no viņiem (kuri – tas iepriekš nav zināms). Darbnīcā ir $5$ dažādi darbgaldi. Lai vienu strādnieku apmācītu strādāt pie viena darbgalda, jāpatērē $1000$ rubļu.

Kādas ir mazākās apmācības izmaksas, ar kurām var garantēt, ka katru dienu, neatkarīgi no tā, kuri $5$ strādnieki ierodas darbā, visus darbgaldus varēs nodarbināt? (Viens strādnieks vienlaikus var strādāt tikai pie viena darbgalda.)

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

Pierādīsim, ka vismazākās izmaksas, ar kurām tas panākams, ir $20000$ rubļi.

**(A)** Parādīsim, ka ar $20000$ rubļiem pietiek.

![](LV.TST.1980.8_9.3A.png){ width=250px }

Ja strādnieki apmācīti tā, kā norādīts tabulā, tad kopējās izmaksas ir $20000$ rubļu.

**(B)** Pierādīsim, ka ar mazāk kā $20000$ rubļiem uzdevuma prasības nav izpildāmas. Tiešām, pieņemsim, ka pietiek ar $19$ apmācību procesiem. Tad atradīsies darbagalds, uz kura apmācījušies ne vairāk par $3$ strādniekiem. Ja šie trīs strādnieki neierodas darbā, tad uz attiecīgā darbagalda neviens nevarēs strādāt.


# <lo-sample/> LV.TST.1980.8_9.4

Ap trijstūri $\triangle ABC$ apvilkta riņķa līnija $\omega$. No tās punkta $M$ vilkti perpendikuli pret taisnēm $AB$ un $AC$, to pamatus apzīmēsim ar $K$ un $N$.

Kādam punkta $M$ stāvoklim uz $\omega$ nogriežņa $KN$ garums ir maksimālais iespējamais?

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

![](LV.TST.1980.8_9.4A.png){ width=150px }

30.3. zīm

Tā kā $\angle AKM = \angle ANM = 90^{\circ}$, tad ap četrstūri $AKMN$ var apvilkt riņķa līniju ar diametru $AM$. Apzīmēsim tās diametru ar $R$. Apzīmēsim fiksēto leņķi $\angle KAN$ ar $\alpha$. Tad $KN = 2 \cdot R \cdot \sin \alpha = AM \cdot \sin \alpha$, tātad $KN$ būs vislielākais tad, kad vislielākais būs $AM$, t.i., kad $A$ un $M$ būs sākotnējās riņķa līnijas diametrāli pretējie punkti.


# <lo-sample/> LV.TST.1980.8_9.5

Kvadrāta iekšpusē atrodas $100$ punkti tā, ka nekādi $3$ no tiem nepieder pie vienas taisnes (un nekādi $2$ neatrodas uz vienas taisnes ar kādu kvadrāta virsotni). Sākam savienot atzīmētos punktus savā starpā un ar kvadrāta virsotnēm, novelkot taisņu nogriežņus tā, ka nekādi divi novilktie nogriežņi nekrustojas savā starpā. Savienošanu turpinām tik ilgi, kamēr vien tā iespējama.

Cik nogriežņu izdosies novilkt? Vai novilkto nogriežņu skaits var būt atkarīgs no savienošanas kārtības?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Brīdī, kad būs novilkti visi iespējamie nogriežņi, kvadrāts būs sadalīts trijstūros, kuru virsotnes atradīsies kvadrāta virsotnēs vai dotajos punktos. Pieņemsim, ka ir novilkti $x$ nogriežņi. Katrs no tiem ir divu trijstūru mala. Pieskaitot arī dotā kvadrāta malas, iegūstam, ka kopā trijstūriem ir $2x+4$ malas. To iekšējo leņķu summa ir $\frac{2x+4}{3}\cdot 180^{\circ}$. No otras puses, visu trijstūru iekšējie leņķi kopā veido $100$ pilnus leņķus ar virsotnēm dotajos punktos un $4$ kvadrāta leņķus, tātad $360^{\circ}\cdot 100+360^{\circ}$. No vienādības $(2x+4)\cdot 60^{\circ}=360^{\circ}\cdot 100+360^{\circ}$ iegūstam, ka $x=301$.


# <lo-sample/> LV.TST.1980.10.1

Cik dažādu skaitļu ir galīgā virknē

$$
\left[\frac{0^2}{1980}\right],\left[\frac{1^2}{1980}\right],\left[\frac{2^2}{1980}\right],\left[\frac{3^2}{1980}\right],\ldots,\left[\frac{1979^2}{1980}\right],\left[\frac{1980^2}{1980}\right]?
$$

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Starpība starp diviem blakus esošu skaitļu kvadrātiem ir $(n+1)^2-n^2=2n+1$. Tāpēc virknē $0^2, 1^2, \ldots, 990^2$ starpība starp blakus esošajiem locekļiem ir mazāka par $1980$. Tas nozīmē, ka virknē $\left[\frac{0^2}{1980}\right]$, $\left[\frac{1^2}{1980}\right]$, $\ldots$, $\left[\frac{990^2}{1980}\right]$ blakusstāvošie skaitļi ir vai nu vienādi, vai atšķiras par $1$. Tā kā pirmais loceklis virknē ir $0$, bet pēdējais $495$, tad šajā virknes daļā ir $496$ dažādi skaitļi.

Sākot ar $991^2$, blakus esošu kvadrātu starpība ir lielāka par $1980$, tāpēc visi skaitļi $\left[\frac{991^2}{1980}\right],\ldots,\left[\frac{1980^2}{1980}\right]$ ir savā starpā dažādi un lielāki par $495$. To ir $990$. Tātad pavisam ir $496+990=1486$ dažādi skaitļi.


# <lo-sample/> LV.TST.1980.10.2

Ja $a_1, a_2, a_3, \ldots, a_n, \ldots$ ir skaitļu virkne, tad apzīmēsim $s_n=a_1+a_2+\cdots+a_n$ un $t_n=a_1+a_8+a_{27}+a_{64}+\cdots+a_{n^3}$. Vai eksistē tāda virkne $(a_i)$, ka $\lim\limits_{n\to\infty}s_n=0$, bet $\lim\limits_{n\to\infty}t_n=\infty$?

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

Jā, eksistē. Konstruēsim virkni šādi:

**(A)** $a_{k^3}=\frac{1}{k}$,

**(B)** $a_{k^3+1}=a_{k^3+2}=a_{k^3+3}=\cdots=a_{(k+1)^3-1}=-\frac{1}{k}\cdot\frac{1}{(k+1)^3-k^3}$.

Virknes $s_k$ robeža ir $0$, jo otrās grupas locekļi kompensē pirmās grupas locekļus. Virkne $t_k$ ir neierobežota, jo zināms, ka naturālo skaitļu apgriezto lielumu summa ir neierobežota.


# <lo-sample/> LV.TST.1980.10.3

Vai eksistē tāds izliekts daudzskaldnis, kura katrai skaldnei ir vismaz $6$ šķautnes?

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

Nē, neeksistē.

Pieņemsim no pretējā, ka tāds daudzskaldnis eksistē. Aprēķināsim tā visu skaldņu visu leņķu vidējo aritmētisko $L$.

**(A)** Aplūkosim vienu skaldni. Tā ir $n$-stūris, kuram $n\geq 6$. Tātad tās leņķu vidējais aritmētiskais
$\frac{180^{\circ}(n-2)}{n}=180^{\circ}-\frac{360^{\circ}}{n}\geq 120^{\circ}$. Tātad arī lielums $L$ ir ne mazāks par $120^{\circ}$.

**(B)** Katrā virsotnē saiet vismaz $3$ leņķi, kuru summa ir mazāka par $360^{\circ}$ (jo daudzskaldnis ir izliekts). Tātad katrā virsotnē leņķu vidējais aritmētiskais ir mazāks par $120^{\circ}$; tātad arī $L$ ir mazāks par $120^{\circ}$.

Iegūtā pretruna pierāda mūsu apgalvojumu.


# <lo-sample/> LV.TST.1980.10.4

Joslā starp divām paralēlām taisnēm $t_1$ un $t_2$ doti četri punkti $A$, $B$, $C$ un $D$. Izmantojot cirkuli un lineālu, konstruēt slēgtu lauztu līniju ar četriem posmiem, kuras virsotnes pa divām atrodas uz taisnēm $t_1$ un $t_2$, bet katrs posms iet caur citu no punktiem $A$, $B$, $C$ un $D$.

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

Jāiedomājas, ka mēs konstruējam tetraedra $MNLK$ zīmējumu plaknē, kura divas malas $NL$ un $MK$ atrodas uz dotajām taisnēm, bet pārējās (tās veido četru posmu prasīto līniju) iet caur dotajiem punktiem.


# <lo-sample/> LV.TST.1980.10.5

Uz lapas, kuras laukums ir $1$, uzkrituši $5$ dažādu krāsu traipi. Neviena traipa laukums nav mazāks par $\frac{1}{2}$. Pierādīt, ka starp šiem traipiem var atrast divus tādus, kuru kopējās daļas laukums ir vismaz $\frac{1}{5}$. Vai var garantēt, ka noteikti izdosies atrast divus traipus, kuru kopējās daļas laukums ir lielāks nekā $\frac{1}{5}$?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aizstāsim katru traipu ar mazāku traipu, kura laukums ir tieši $\frac{1}{2}$. Acīmredzot, uzdevuma apgalvojumu pietiek pierādīt jaunajai traipu sistēmai. Apzīmēsim tās daļas laukumu, ko pārklāj tieši $n$ traipi, ar $x_n$. Tātad

$x_0+x_1+x_2+x_3+x_4+x_5=1$ (lapas kopējais laukums),

$x_1+2x_2+3x_3+4x_4+5x_5=\frac{5}{2}$ (traipu kopējais laukums).

Aplūkosim visus iespējamos divu traipu šķēlumus (tādu pavisam ir $10$). To laukumu summa ir

$$
x_2+3x_3+6x_4+10x_5\ge -3x_0-x_1+x_2+3x_3+5x_4+7x_5=
$$

$$
2(x_1+2x_2+3x_3+4x_4+5x_5)-3(x_0+x_1+x_2+x_3+x_4+x_5)=2\cdot\frac{5}{2}-3\cdot1=2.
$$

Ja $10$ šķēlumu laukumu summa ir $2$, tad vismaz vienam no šiem šķēlumiem laukums ir vismaz $\frac{1}{5}$.

Piemēru, kad visu šķēlumu laukumi ir $\frac{1}{5}$, iegūst šādi. Lapu sadala $20$ vienādās daļās. Katrā krāsā iekrāso $10$ daļas tā, lai nekādas divas krāsas neatrastos vairāk kā $4$ daļās. Tātad nevar garantēt, ka noteikti izdosies atrast divus traipus, kuru kopējās daļas laukums ir lielāks nekā $\frac{1}{5}$.


# <lo-sample/> LV.TST.1980.11.1

Dots, ka $m$ un $n$ naturāli skaitļi, $m>n$, $x$ – pozitīvs skaitlis, kas nav vienāds ar $1$. Pierādīt, ka $\frac{x^m-1}{m}>\frac{x^n-1}{n}$.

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

Pieņemsim, ka $x>1$. Izdalot dotās nevienādības abas puses ar $x-1$, iegūstam ekvivalentu nevienādību

$$
\frac{1+x+x^2+\cdots+x^{m-1}}{m}>\frac{1+x+x^2+\cdots+x^{n-1}}{n}.
$$

Nevienādības kreisajā pusē ir augošās ģeometriskas progresijas $1,x,x^2,\ldots,x^k$ pirmo $m$ locekļu summa, bet otrajā šīs progresijas pirmo $n$ locekļu summa. Ja virkne aug, tad palielinās arī tās pirmo locekļu vidējais aritmētiskais.

Gadījumu, kad $0<x<1$, apskata analoģiski.


# <lo-sample/> LV.TST.1980.11.2

Katra no izliekta četrstūra malām sadalīta trīs vienādās daļās. Pretējo malu atbilstošie dalījuma punkti savienoti ar nogriežņiem tā, ka četrstūris sadalās deviņos mazos četrstūros. Pierādīt, ka vidējā četrstūra laukums ir $\frac{1}{9}$ no sākotnējā četrstūra laukuma.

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

Uzdevuma atrisinājums seko no divām lemmām.

*Lemma.* Katrs no novilktajiem nogriežņiem tā krustpunktos ar citiem dalās $3$ vienādās daļās.

Pierādījums izmanto smaguma centra jēdzienu.

*Lemma.* Ja $BE=EF=FG$ un $AG=GH=HD$, tad četrstūra $GEFH$ laukums ir viena trešdaļa no četrstūra $ABCD$ laukuma.

![](LV.TST.1980.11.2A.png){ width=200px }

30.4. zīm.

Pierādījums seko no tā, ka trijstūru $AEG$, $GFH$, $HCD$ (arī $BAE$, $EGF$, $FHC$) laukumi veido aritmētisku progresiju.


# <lo-sample/> LV.TST.1980.11.3

Volejbola turnīrā piedalījās $10$ komandas. Tās spēlē divos apļos; katrā aplī katra komanda ar katru spēlē vienu reizi. Neizšķirtu nav.

Pierādīt, ka pēc turnīra nobeiguma var atrast vai nu trīs tādas komandas, kuru visas savstarpējās spēles abos apļos beigušās vienādi (otrajā aplī uzvarējušas tās pašas komandas, kuras pirmajā), vai arī trīs tādas komandas, kuru visas savstarpējās spēles otrajā aplī beigušās pretēji nekā pirmajā aplī (otrajā aplī uzvarējušas tās komandas, kurām pirmajā zaudējušas).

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

Atzīmēsim bez pierādījuma sekojošu vispārzināmu lemmu.

*Lemma.* Ja $6$ punkti katrs ar katru savienoti ar nogriežņiem, kuri nokrāsoti vienā no divām dotajām krāsām, tad atradīsies $3$ punkti, kas savā starpā savienoti ar vienas krāsas nogriežņiem.

Izvēlēsimies patvaļīgas $6$ komandas (uzskatīsim tās par punktiem plaknē). Savienosim tās ar zilu nogriezni, ja tās savā starpā abās kārtās nospēlēja vienādi, un ar sarkanu nogriezni pretējā gadījumā. No lemmas seko, ka starp šīm komandām var izvēlēties $3$, kas savā starpā savienotas ar vienas krāsas nogriežņiem. Acīmredzot, šīm komandām izpildās uzdevuma prasības.


# <lo-sample/> LV.TST.1980.11.4

Rūtiņu lapā uzzīmēts daudzstūris, kura malas iet pa rūtiņu līnijām. Katra daudzstūra malējā rūtiņā ierakstīts skaitlis. Jānis grib ierakstīt arī katrā daudzstūra iekšējā rūtiņā pa skaitlim tā, lai katrā iekšējā rūtiņā ierakstītais skaitlis būtu četrās blakus rūtiņās ierakstīto skaitļu vidējais aritmētiskais. Pierādīt, ka Jānis to var izdarīt.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzdevuma atrisinājums seko no lineāro vienādojumu teorijas.


# <lo-sample/> LV.TST.1980.11.5

Atrisināt vienādojumu sistēmu

$$
x^4-17=y^4-7=z^4+13=t^4+11=xyzt.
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

Saskaitot visus vienādojumus, iegūstam $x^4+y^4+z^4+t^4=4\cdot x\cdot y\cdot z\cdot t$. Tātad $\frac{|x|^4+|y|^4+|z|^4+|t|^4}{4}=|x|\cdot|y|\cdot|z|\cdot|t|$. No nevienādības par skaitļu vidējo aritmētisko un vidējo ģeometrisko seko, ka šī vienādība var izpildīties tikai, ja visi skaitļi $|x|$, $|y|$, $|z|$, $|t|$ ir vienādi, bet tad $x^4-17\ne y^4-7$. Tātad sistēmai nav atrisinājumu.
