# <lo-sample/> LV.AMO.1989.4.1

Vai vienādība $a(b+c)+b(c+d)+c(d+a)+d(a+b)=8(a+b+c+d)$ pastāv visām iespējamām burtu $a$, $b$, $c$, $d$ vērtībām? Atbildi pamatot.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ne visām. Piemēram, ja $a=b=c=0$, bet $d=1$, tad iegūstam pretrunīgu vienādību $0=8$.


# <lo-sample/> LV.AMO.1989.4.2

Dots, ka $a$ dalās ar $b$, $b$ - ar $c$, $c$ - ar $d$, $d$ - ar $a$. Pierādīt, ka $a+b+c+d$ dalās ar $4$.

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

No dotā $a\mid b$, $b\mid c$, $c\mid d$ seko, ka $a\mid d$. Tā kā arī $d\mid a$, tad $a=d$. Līdzīgi pierāda, ka visi skaitļi $a$, $b$, $c$, $d$ ir vienādi. Tātad $a+b+c+d=4a$ dalās ar $4$.


# <lo-sample/> LV.AMO.1989.4.3

Rindā uzrakstīti visi veselie pozitīvie skaitļi no $1$ līdz $1989$ ieskaitot. Atrast visu uzrakstīto ciparu summu.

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

Šī summa ir vienāda ar $\frac{1989\cdot 1990}{2}$.


# <lo-sample/> LV.AMO.1989.4.4

Uz $27$ kartiņām uzrakstīti visi iespējamie trīsciparu skaitļi, kas sastāv tikai no cipariem $1$, $2$ un $3$ (uz katras kartiņas uzrakstīts cits skaitlis; daži skaitļi satur tikai divus dažādus ciparus, dažiem visi cipari vienādi). Katra kartiņa ielikta vienā no kastītēm $A$, $B$ un $C$. Zināms, ka kartiņas $111$ un $122$ ir ieliktas kastē $A$, kartiņa $222$ - kastē $B$, bet kartiņa $333$ - kastē $C$. Turklāt nekādas divas kartiņas, kurām atšķiras gan vienu, gan desmitu, gan simtu cipari, nav ieliktas vienā un tajā pašā kastē. Parādīt, kā var salikt kastēs pārējās kartiņas, lai šis nosacījums būtu izpildīts. Pietiek parādīt vienu veidu, kā to izdarīt.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kastītē $A$ ieliksim visas kartiņas, kuru pirmais cipars ir $1$; kastītē $B$ - kartiņas, kuru pirmais cipars ir $2$; kastītē $C$ - kartiņas, kuru pirmais cipars ir $3$. Redzam, ka uzdevuma nosacījumi izpildās.


# <lo-sample/> LV.AMO.1989.4.5

Valstī ir $9$ pilsētas. Katras divas no tām savienotas ar ceļu, kas citās pilsētās neieiet. Ceļu krustojumu ārpus pilsētām nav. Vai var uz visiem ceļiem noteikt vienvirziena kustību tā, lai katrā pilsētā pa četriem ceļiem varētu iebraukt un pa četriem - no tās izbraukt?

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

Jā, var. Ievedīsim kustības virzienu šādi:

$$\begin{array}{r}
1\to 2,3,4,5;\quad 2\to 3,4,5,6;\quad 3\to 4,5,6,7;\quad 4\to 5,6,7,8;\quad 5\to 6,7,8,9;\\
6\to 7,8,9,1;\quad 7\to 8,9,1,2;\quad 8\to 9,1,2,3;\quad 9\to 1,2,3,4.
\end{array}$$


# <lo-sample/> LV.AMO.1989.5.1

Atrast visu veselo skaitļu summu no $-1000$ līdz $1005$ ieskaitot.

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

Tā kā veselie skaitļi no $-1000$ līdz $1000$ summā dod $0$ (jo visi nenulles saskaitāmie saīsinās), tad meklējamā summa ir vienāda ar
$$1001+1002+1003+1004+1005=5015.$$


# <lo-sample/> LV.AMO.1989.5.2

Dotas dažas zilas taisnas nūjiņas un dažas sarkanas taisnas nūjiņas. Gan zilo, gan sarkano nūjiņu kopgarums ir $1$ metrs. Pierādīt, ka nūjiņas var salauzt sīkākos gabalos tā, ka visu zilo gabalu garumi ir dažādi un katram zilajam gabalam varēs atrast tāda paša garuma sarkano gabalu.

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

Uz dotā $1$ m gara nogriežņa atzīmējam punktus, kādos to sadala izvietotie zilie un sarkanie nogriežņi. Atliekam papildus punktus tā, lai visi nogriežņi, kādos sadalīts $1$ m nogrieznis būtu dažādi. Visus sākotnējos nogriežņus sadalām tā, kā atzīmēts uz $1$ m nogriežņa. Redzams, ka uzdevuma nosacījumi ir izpildīti.


# <lo-sample/> LV.AMO.1989.5.3

Uz riņķa līnijas pa vienai reizei izrakstīti naturāli skaitļi $1;\ 2;\ 3;\ \ldots;\ 1989$. Katriem diviem blakus uzrakstītiem skaitļiem aprēķināsim to starpības moduli. Pierādīt, ka vismaz divi moduļi ir vienādi.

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

Iespējamie starpības moduļi pieņem vērtības no $1$ līdz $1988$; tātad pieņem $1988$ vērtības. Pavisam ir $1989$ pāri, kuru starpības moduli aprēķina. No Dirihlē principa seko, ka vismaz divi starpību moduļi būs vienādi.


# <lo-sample/> LV.AMO.1989.5.4

**(A)** Plaknē novilktas $n$ taisnes, kas kopā veido $k$ krustpunktus. Vai noteikti var uzzīmēt $n$ taisnes nogriežņus, kas kopā veido $k$ krustpunktus?

**(B)** Plaknē uzzīmēti $x$ taisnes nogriežņi, kas kopā veido $y$ krustpunktus. Vai noteikti var novilkt $x$ taisnes, kas kopā veido $y$ krustpunktus?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, var. Uz katras no dotajām taisnēm jāņem tik gari nogriežņi, kas satur visus taišņu krustpunktus. Tad taišņu un nogriežņu krustpunktu skaits būs vienāds.

**(B)** Nē, ne noteikti. Var uzzīmēt $4$ nogriežņus, kas krustojas $2$ punktos, bet nevar uzzīmēt $4$ taisnes, kas krustojas $2$ punktos.


# <lo-sample/> LV.AMO.1989.5.5

Uz $27$ kartiņām uzrakstīti visi iespējamie trīsciparu skaitļi, kas sastāv tikai no cipariem $1$, $2$ un $3$ (uz katras kartiņas uzrakstīts cits skaitlis; daži skaitļi satur tikai divus dažādus ciparus, dažiem visi cipari vienādi). Katra kartiņa ielikta vienā no kastēm $A$, $B$ vai $C$. Pie tam zināms, ka kartiņas $111$ un $122$ ieliktas kastē $A$, kartiņa $222$ - kastē $B$, bet kartiņa $333$ - kastē $C$. Turklāt nekādas divas kartiņas, kurām atšķiras gan vienu, gan desmitu, gan simtu cipari, nav ieliktas vienā kastē. Kurā kastē ielikta kartiņa $312$? Atbildi pamatot.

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

Aplūkosim kartiņu $211$. Tā nevar atrasties kastē $A$, jo kastē $A$ atrodas kartīte $122$, ar kuru tai nesakrīt neviens cipars; tā nevar atrasties arī kastē $B$, jo tajā atrodas kartiņa $333$. Tātad kartiņa $122$ atrodas kastē $B$. Līdzīgi pamato, ka kartīte $311$ atrodas kastē $B$ (neatrodas kastē $A$, jo nav kopīgu ciparu ar $122$; neatrodas kastē $B$, jo nav kopīgu ciparu ar $222$); kartīte $211$ atrodas kastē $B$; kartīte $133$ atrodas kastē $A$; kartīte $233$ - kastē $B$; kartīte $312$ - kastē $C$.


# <lo-sample/> LV.AMO.1989.6.1

Četrstūra $ABCD$ diagonāles $AC$ un $BD$ krustojas punktā $O$. Dots, ka $\Delta AOB=\Delta COD$. Pierādīt, ka $\Delta COB=\Delta AOD$.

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

Trijstūru $COB$ un $AOD$ vienādība seko no trijstūru vienādības $2.$ pazīmes. Tiem ir vienādi leņķi $\angle COB=\angle AOD$ un vienādas leņķa $O$ piemalas.


# <lo-sample/> LV.AMO.1989.6.2

Dots, ka $x$, $y$, $a$, $b$, $c$, $d$ - pozitīvi skaitļi un $\frac{x}{y}=\frac{a}{b}=\frac{c}{d}$. Pierādīt, ka $\frac{x+a}{y+b}=\frac{x+a+c}{y+b+d}$.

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

Apzīmēsim attiecību $\frac{x}{y}$ ar $t$. Tad $x=ty$, $a=tb$, $c=td$. No šejienes seko, ka

$$\frac{x+a}{y+b}=\frac{t(y+b)}{y+b}=t=\frac{t(y+b+d)}{y+b+d}=\frac{x+a+c}{y+b+d}.$$


# <lo-sample/> LV.AMO.1989.6.3

Atrast skaitļa $\left(\underbrace{999\ldots 9}_{1989\ \text{cipari}}\right)^2$ ciparu summu.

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

Kāpinot kvadrātā doto skaitli, iegūstam

$$\left(\underbrace{99\ldots 9}_{1989}\right)^2=\underbrace{99\ldots 9}_{1988}8\underbrace{00\ldots 0}_{1988}1.$$

Šāda skaitļa ciparu summa ir $9 \cdot 1989$.


# <lo-sample/> LV.AMO.1989.6.4

Plaknē novilktas $100$ taisnes. Nekādas trīs no tām neiet caur vienu punktu. Pierādīt, ka katru no krustpunktiem var nokrāsot baltā, melnā vai sarkanā krāsā tā, lai ne uz vienas taisnes divi blakus esoši krustpunkti nebūtu nokrāsoti vienādi.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apgalvojumu pierādām ar indukciju pēc taišņu skaita $n$.

Pieņemam, ka $k$ taišņu krustpunkti jau nokrāsoti prasītajā veidā. Tad novelkot nākošo taisni, tā krusto dažās no iepriekšējām. Ja $A$ ir kāds no šiem krustpunktiem, tad to nokrāsojam krāsā, kas nesakrīt ar blakus esošo krustpunktu krāsām. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1989.6.5

Bokas jaunkundzei ir $8 \times 8$ rūtiņu paliktnis, kas pārklāts ar dažiem $2 \times 2$ rūtiņu lieliem šokolādes gabaliņiem un dažiem $1 \times 4$ rūtiņu lieliem šokolādes gabaliņiem (atsevišķi gabaliņi savā starpā nepārklājas; neviena rūtiņa nav brīva). Kamēr jaunkundze izgāja no istabas, Karlsons apēda vienu $2 \times 2$ rūtiņas lielo gabaliņu. Lai to noslēptu, Brālītis no saviem krājumiem atnesa vietā vienu $1 \times 4$ rūtiņas lielu gabalu. Vai var gadīties, ka Brālītim un Karlsonam izdosies pārklāt paliktni pilnībā? Gabalus lauzt nedrīkst.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Viņiem to neizdosies izdarīt. Aplūkosim kvadrātu $8 \times 8$, kurā atzīmētas rūtiņas tā, kā tas parādīts $16.1$ zīm.

![](LV.AMO.1989.6.5A.png){ width=150px }

Katrs kvadrāts $2 \times 2$ pārklāj tieši vienu melno rūtiņu, bet katrs taisnstūris $1 \times 4$ pārklāj pāra skaita melno rūtiņu. Tāpēc, lai pārklātu šo kvadrātu vajag pāra skaitu kvadrātu $2 \times 2$. Ja šādu kvadrātu skaitu izmaina par $1$, tad to vairs izdarīt nevar.


# <lo-sample/> LV.AMO.1989.7.1

Vai var atrast tādus veselus skaitļus $m$ un $n$, ka $\sqrt{3}=\frac{m}{n}$?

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

Nē nevar. Pieņemsim, ka skaitļi $m$ un $n$ ir savstarpēji pirmskaitļi, kuriem izpildās dotā vienādība; tad $3n^2=m^2$. Tātad $m$ dalās ar $3$; $m=3k$. Ievietojot vienādībā, iegūstam $n^2=3k^2$. Tātad arī $n$ dalās ar $3$, un $n$ un $m$ nav savstarpēji pirmskaitļi. Iegūtā pretruna pierāda, ka dotā vienādība nekad neizpildās.


# <lo-sample/> LV.AMO.1989.7.2

Uz taisnleņķa trijstūra $ABC$ hipotenūzas $AB$ ņemts punkts $M$. No $M$ novilkti perpendikuli $ME$ un $MF$ pret katetēm ($E$ un $F$ ir šo perpendikulu pamati). Kur jāizvēlas punkts $M$, lai nogriežņa $EF$ garums būtu mazākais iespējamais?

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

Tā kā $CFME$ ir taisnstūris, tad $FE=CM$. Attālums $CM$ no punkta $C$ līdz taisnes $AB$ punktam būs vismazākais, ja $CM$ būs perpendikuls pret taisni $AB$. Tātad par punktu $M$ ir jāizvēlas augstuma pamats, kas vilkts no virsotnes $C$.


# <lo-sample/> LV.AMO.1989.7.3

Katrs no skaitļiem $x_1;\ x_2;\ x_3;\ \ldots;\ x_{1989}$ ir vai nu $+1$, vai $-1$. Kāda lielākā un kāda mazākā vērtība var būt izteiksmei $x_1x_2+x_2x_3+\ldots+x_{1988}x_{1989}+x_{1989}x_1$?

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

Lielāko vērtību dotā izteiksme sasniedz, ja visi $x_k$ ir vienādi ar $1$; tā ir $1989$. Lai noskaidrotu, kāda ir mazākā izteiksmes vērtība, atzīmēsim, ka visi summas reizinājumi $x_kx_{k+1}$ nevar būt vienādi ar $-1$. Ja tas būtu tā, tad skaitļu $x_k$ un $x_{k+1}$ būtu pretējas visiem $k$. Tas nozīmē, ka tās būtu vienādas visiem pāra skaitlim $k$ un visiem nepāra skaitļiem $k$; bet tādā gadījumā $x_{1989}x_1=-1$. Tātad summā ir vismaz viens skaitlis $-1$; un visa summa ir $-1987$. Tādu summu var iegūt, ņemot $x_i=(-1)^i$.


# <lo-sample/> LV.AMO.1989.7.4

Kādam četrciparu skaitlim visi cipari ir dažādi. Pierādīt, ka tā ciparus var salikt tādā kārtībā, ka iegūtais skaitlis nav pirmskaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja kāds no dotā četrciparu skaitļa cipariem ir pāra skaitlis vai $5$, tad, novietojot to beigās, iegūsim skaitli, kas dalās ar $2$ vai $5$; šis skaitlis nebūs pirmskaitlis. Atliek $4$ cipari $1$, $3$, $7$, $9$. Tā kā dotā skaitļa visi cipari ir dažādi, tad skaitlis sastāv tieši no šādiem cipariem. Tad izvēlēsimies skaitli $1397$, kas nav pirmskaitlis, jo dalās ar $11$.


# <lo-sample/> LV.AMO.1989.7.5

Ir zināms, ka $59^2-43 \cdot 9^2=-2$. Atrodiet tādus naturālus skaitļus $x$ un $y$, ka $x^2-43y^2=1$. Pietiek atrast vienu šādu skaitļu pāri $(x,y)$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tāds pāris ir $(3482,531)$.


# <lo-sample/> LV.AMO.1989.8.1

Regulāra trijstūra un kvadrāta perimetri ir vienādi. Kuram no tiem ir lielāks laukums?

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

Ja figūras perimetrs ir $P$, tad regulāra trijstūra laukums ir $\frac{\sqrt{3}}{36}P^2$, bet kvadrāta laukums ir $\frac{1}{16}P^2$. Salīdzinot šos skaitļus, redzam, ka kvadrāta laukums ir lielāks.


# <lo-sample/> LV.AMO.1989.8.2

Atrast visu to naturālo skaitļu summu, kas nepārsniedz $1000$ un nedalās ne ar $2$, ne ar $5$.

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

Skaitļus, kas nepārsniedz $1000$ un nedalās ar $2$ vai $5$, var uzrakstīt formā

$$10k+1,\quad 10k+3,\quad 10k+7,\quad 10k+9,\quad 0 \leq k \leq 99.$$

Aprēķinot šādu $4$ aritmētisko progresiju summu, iegūsim atbildi $200000$.


# <lo-sample/> LV.AMO.1989.8.3

Visi skaitļi $x_1;\ x_2;\ \ldots;\ x_n$ pēc moduļa mazāki par $1$. Dots, ka

$$|x_1|+|x_2|+|x_3|+\ldots+|x_n|=10+|x_1+x_2+\ldots+x_n|.$$

Kāda ir mazākā iespējamā $n$ vērtība?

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

Ja $n<10$, tad prasītā vienādība neizpildās, jo vienādības kreisā puse mazāka par $10$, bet labā ir ne mazāka par $10$. Vērtība $n=10$ der, jo varam ņemt šādas mainīgo vērtības $x_1=x_2=x_3=x_4=x_5=1,\ x_6=x_7=x_8=x_9=x_{10}=-1$.


# <lo-sample/> LV.AMO.1989.8.4

Dots leņķis un uz tā malas punkts $A$, kas nesakrīt ar leņķa virsotni. Tiek aplūkoti visi iespējamie trijstūri $ABC$, kuru virsotnes $B$ un $C$ atrodas uz vienas leņķa malas, bet apvilktā riņķa līnija pieskaras otrai leņķa malai punktā $A$. Pierādīt, ka visos šajos trijstūros ievilkto riņķa līniju centri atrodas uz vienas taisnes.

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

Ar $S$ apzīmēsim dotā leņķa virsotni, ar $O$ - trijstūrī $ABC$ ievilktās riņķa līnijas centru. Pierāda, ka $\angle SAO$ lielums ir fiksēts.


# <lo-sample/> LV.AMO.1989.8.5

Kastes izmēri ir $25 \cdot 89 \cdot 1989$. Vai to var piepildīt ar klucīšiem, kuru izmēri ir $1 \cdot 5 \cdot 5$? Kastē nedrīkst palikt tukšas vietas; klucīši nedrīkst daļēji sniegties ārā no kastes.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, nevar. Pieņemsim pretējo, ka to izdevies izdarīt. Tādā gadījumā kastes skaldne ar izmēriem $89 \cdot 1989$ pārklāta ar klucīšu skaldnēm, kuru izmēri ir $1 \cdot 5$ vai $5 \cdot 5$. Tātad skaldnes laukumam būtu jādalās ar $5$, bet tas tā nav. Iegūta pretruna.


# <lo-sample/> LV.AMO.1989.9.1

Dots, ka $\sin 3x=\sin 5x=0$. Pierādīt, ka $\sin x=0$.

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

Pakāpeniski iegūstam

$$\begin{array}{r}
\sin 2x=\sin(5x-3x)=\sin 5x \cdot \cos 3x-\cos 5x \cdot \sin 3x=0;\\
\sin x=\sin(3x-2x)=\sin 3x \cdot \cos 2x-\cos 3x \cdot \sin 2x=0.
\end{array}$$


# <lo-sample/> LV.AMO.1989.9.2

Izmantojot aritmētisko operāciju zīmes, kvadrātsaknes un absolūtās vērtības (moduļa) zīmes, kā arī nevienādības zīmes, uzrakstīt nevienādību, kuras atrisinājumu kopa ir visu pozitīvo skaitļu pāri $(x,y)$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piemēram, tā: $(x+|x|)\cdot(y+|y|)>0$.


# <lo-sample/> LV.AMO.1989.9.3

Vai regulāra $64$-stūra virsotnes var savienot pa pāriem ar taisnes nogriežņiem tā, lai katra virsotne būtu savienota tieši ar vienu citu un visi $32$ nogriežņi būtu dažāda garuma?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, var. Savienosim ar hordām virsotnes ar numuriem

$1 - 33,\ 2 - 32,\ 3 - 31,\ \ldots,\ 16 - 18;\ 34 - 63,\ 35 - 62,\ \ldots,\ 40 - 57;$

$43 - 56,\ 44 - 55,\ \ldots,\ 48 - 51;\ 17 - 50;\ 41 - 42;\ 49 - 64.$


# <lo-sample/> LV.AMO.1989.9.4

Uz taisnleņķa trijstūra $ABC$ katetēm $AC$ un $BC$ ņemti attiecīgi iekšējie punkti $E$ un $F$. Pierādīt, ka to perpendikulu pamati, kas no $C$ vilkti pret taisnēm $AB$, $AF$, $BE$, $EF$, atrodas uz vienas riņķa līnijas.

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

Pierādījums balstās uz teorēmu par ievilktajiem leņķiem.


# <lo-sample/> LV.AMO.1989.9.5

Dots, ka $a$, $b$ un $c$ pozitīvi skaitļi. Pierādīt nevienādību

$$a^2b+ab^2+a^2c+ac^2+bc^2+b^2c \leq a^3+b^3+c^3+3abc.$$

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

Varam uzskatīt, ka $a \leq b \leq c$. Pierādāmo nevienādību iegūstam, saskaitot divas acīmredzamas nevienādības $a(b-a)(c-a)\geq 0$ un $(c-b)^2(c+b-a)\geq 0$.


# <lo-sample/> LV.AMO.1989.10.1

Dots, ka $\sin x=\sin y$.

**(A)** Vai noteikti $\sin 2x=\sin 2y$?

**(B)** Vai noteikti $|\sin 2x|=|\sin 2y|$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē; piemēram, tas tā nav, ja $x=30^{\circ}$ un $y=150^{\circ}$.

**(B)** Jā, jo $|\cos x|=\sqrt{1-\sin^2 x}=\sqrt{1-\sin^2 y}$, un tāpēc $|2\sin x\cos x|=|2\sin y\cos y|$.


# <lo-sample/> LV.AMO.1989.10.2

Dots, ka $a$, $b$, $c$ un $d$ ir pozitīvi skaitļi un $a^2<b$, $b^2<c$, $c^2<d$, $d^2<a$. Pierādīt, ka visi skaitļi $a$, $b$, $c$ un $d$ nevar būt lielāki par $1$.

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

Dotās nevienādības sareizinot un rezultāta abas puses izdalot ar $abcd$, iegūstam $abcd<1$. Tas nevar būt, ja skaitļi $a$, $b$, $c$, $d$ visi ir lielāki par $1$.


# <lo-sample/> LV.AMO.1989.10.3

Trijstūra $ABC$ malas $AC$ viduspunkts ir $M$; $E$ un $F$ ir malu $AB$ un $BC$ iekšējie punkti. Pierādīt, ka trijstūra $EFM$ laukums mazāks par trijstūra $AEM$ un $MFC$ laukumu summu.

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

Uz malas $AC$ izvēlamies punktus $T$ un $V$ tā, ka $ET\parallel FV$ un $TM=MV$. Tad $TEFV$ ir trapece, $M$ - malas $TV$ viduspunkts. Tātad

$$S_{EFM}=S_{ETM}+S_{FMV}<S_{AEM}+S_{MFC}.$$


# <lo-sample/> LV.AMO.1989.10.4

Taisnleņķa trijstūra $ABC$ malu garumi ir veseli skaitļi; $M$ - tā mediānu krustpunkts. Pierādīt, ka trijstūru $ABM$, $BCM$, $ACM$ laukumi ir pāra skaitļi.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim dotā trijstūra malas ar $a$, $b$, $c$. Tad visu aplūkojamo trijstūru $ABM$, $BCM$, $ACM$ laukumi ir vienādi ar $\frac{1}{6}ab$. Tātad mums ir jāpierāda, ka veseliem skaitļiem $a$, $b$, $c$, kuriem $a^2+b^2=c^2$, skaitlis $ab$ dalās ar $12$. Atsevišķi pierāda, ka $ab$ dalās ar $3$ un ar $4$.


# <lo-sample/> LV.AMO.1989.10.5

Uz tāfeles cits aiz cita uzrakstīti $4$ skaitļi: $9725$, $7461$, $6966$, $9$. Aiz šiem skaitļiem pierakstām to summu; ja tā ir piecciparu skaitlis, atmetam desmittūkstošu ciparu. Pēc tam pirmo skaitli nodzēšam, bet ar atlikušajiem atkārtojam tādu pašu operāciju, utt. Vai pienāks brīdis, kad uz tāfeles būs četri skaitļi $1989$, $1989$, $1989$, $1989$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkosim procesu, kas sākas ar skaitļiem $1989$, $1989$, $1989$, $1989$. Pārbaudiet, ka pēc dažiem soļiem mēs iegūsim skaitļus $9725$, $7461$, $6966$, $9$ ! Tā kā aprakstītais process ir ciklisks, tad skaitļu grupa $1989$, $1989$, $1989$, $1989$ atkal atkārtosies. Tas nozīmē ka no skaitļiem $9725$, $7461$, $6966$, $9$ pēc kāda laika tiks iegūta skaitļu grupa $1989$, $1989$, $1989$, $1989$.


# <lo-sample/> LV.AMO.1989.11.1

Atrisināt vienādojumu $\sin x+\cos x=\cos 2x$.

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

Vienādojumu pārveido formā $(\sin x+\cos x)(\cos x-\sin x-1)=0$.


# <lo-sample/> LV.AMO.1989.11.2

Kādiem naturāliem $n$ skaitlis $n^2+1$ dalās ar $n+1$?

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

Ja skaitlis $n^2+1$ dalās ar $n+1$, tad arī skaitlis $2=(n^2+1)-(n-1)(n+1)$ dalās ar $n+1$. Tātad $n=1$.


# <lo-sample/> LV.AMO.1989.11.3

Kādu maksimālo daudzumu torņu var novietot uz šaha galdiņa tā, lai katru torni apdraudētu ne vairāk kā viens cits? (Divi torņi apdraud viens otru, ja tie atrodas vienā vertikālē vai vienā horizontālē un starp tiem neatrodas citas figūras.)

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

Parādiet, ka $10$ torņus var izvietot tā, ka uzdevuma nosacījumi izpildās.

Pierādīsim, ka lielāku torņu skaitu izvietot nevar. Ja torņu skaits būtu lielāks par $10$, tad atrastos trīs horizontāles, katrā no kurām ir $2$ torņi. Tiem visiem jāatrodas dažādās vertikālēs. Šajās $6$ vertikālēs citu torņu nav; atlikušajās $2$ vertikālēs var novietot ne vairāk par $4$ torņiem. Kopā iznāk ne vairāk kā $10$ torņi.


# <lo-sample/> LV.AMO.1989.11.4

Dots, ka $n$ - naturāls skaitlis. Pierādīt, ka eksistē tādi veseli skaitļi $a$ un $b$, kuriem ir spēkā nevienādības $n\leq a^2+b^2\leq n+3\sqrt[4]{n}$.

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

Izvēlamies tādu skaitli $a$, kuram $a^2\leq n<(a+1)^2$, un tādu skaitli $b$, kuram $(b-1)^2<n-a^2<b^2$. Pārbaudiet, ka šiem skaitļiem izpildās prasītās nevienādības.


# <lo-sample/> LV.AMO.1989.11.5

Trijstūrveida lapas laukums ir $1$. Pierādīt, ka šo lapu var vienreiz pārlocīt tā, lai, noliekot salocīto lapu uz galda, tās pārklātais laukums būtu mazāks par $\frac{\sqrt{5}-1}{2}$.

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

Trijstūri jāpārloka pār vienu no tā bisektrisēm. Ja trijstūra malu garumi ir $a\leq b\leq c$, tad iegūto figūru laukumi būs $\frac{b}{a+b}$, $\frac{c}{a+c}$, $\frac{c}{b+c}$. Jāpierāda, ka vismaz viens no šiem skaitļiem ir mazāks par $\frac{\sqrt{5}-1}{2}$.
