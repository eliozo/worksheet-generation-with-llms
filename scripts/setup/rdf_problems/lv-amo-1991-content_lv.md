# <lo-sample/> LV.AMO.1991.5.1

Divciparu skaitli pareizināja vispirms ar tā pirmo ciparu, bet iegūto rezultātu - ar sākotnējā skaitļa otro ciparu. Ieguva trīsciparu skaitli, kuram visi cipari vienādi. Atrast sākotnējo divciparu skaitli.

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

Tā kā rezultātā iegūtais skaitlis dalās ar $37$ (jo dalās ar $111$), tad arī sākotnējais skaitlis dalās ar $37$. Pārbaude parāda, ka der tikai skaitlis $37$. Tiešām, $37 \cdot 3 \cdot 7=777$; $74 \cdot 7 \cdot 4=2072$.


# <lo-sample/> LV.AMO.1991.5.2

Uzzīmēt tādus sešus nogriežņus, kuriem visiem kopā ir pavisam seši dažādi galapunkti. Vai divi no šiem nogriežņiem var savā starpā krustoties?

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

Jā, var. Piemēram, tā, kā parādīts zīmējumā

![](LV.AMO.1991.5.2A.png){ width=200px }


# <lo-sample/> LV.AMO.1991.5.3

Uz $10$ sarkanām kartiņām uzrakstīti skaitļi $1,\ 2,\ldots,\ 10$ (uz katras kartiņas - cits skaitlis). Uz $10$ zilām kartiņām uzrakstīti skaitļi $11,\ 12,\ldots,\ 20$ (uz katras kartiņas - cits skaitlis). Katru skaitli, kas uzrakstīts uz kādas sarkanas kartiņas, pareizināja ar katru skaitli, kas uzrakstīts uz kādas zilas kartiņas. Atrast visu iegūto reizinājumu summu.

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

Ja visu skaitļu summu, kas uzrakstīta uz zilajām kartiņām, pareizināsim ar visu skaitļu summu, kas uzrakstīta uz sarkanajām kartiņām, tad iegūsim prasīto summu: $(1+2+\cdots+10)(11+12+\cdots+20)=8525$.


# <lo-sample/> LV.AMO.1991.5.4

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Divas rūtiņas no tā izgrieztas (40. zīm.). Vai atlikušās rūtiņas var apstaigāt, uz katras nonākot tieši vienu reizi un ar katru gājienu pārejot uz tādu jaunu rūtiņu, kurai ar iepriekšējo ir kopīga mala?

![](LV.AMO.1991.5.4.png){ width=150px }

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

Nē, nevar. Ja rūtiņu kvadrātu iekrāsosim šahveida formā, tad atlikušajā daļā būs $32$ baltas un $30$ melnas rūtiņas; apstaigājot rūtiņas, katru reizi mainās lauciņa krāsa, tātad balto un melno rūtiņu skaitam būtu jābūt vienādam.


# <lo-sample/> LV.AMO.1991.5.5

Jānis augšējā rindiņā uzrakstīja vienu ciparu $1$, bet pēc tam pēc kaut kāda likuma sāka veidot nākošās rindiņas. Pirmās $7$ rindiņas iznāca šādas:

$1$

$1\ 1$

$2\ 1$

$1\ 2\ 1\ 1$

$1\ 1\ 1\ 2\ 2\ 1$

$3\ 1\ 2\ 2\ 1\ 1$

$1\ 3\ 1\ 1\ 2\ 2\ 2\ 1$

$\ldots$

Kāda pēc Tavām domām būs nākošā rindiņa?

Pacenties atrast iespējami vienkāršāku likumu, kas izskaidro rindiņu veidošanu, un uzraksti to.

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

Nākošā rindiņa būs šāda: $1113213211$, kas veidojās, lasot iepriekšējās rindiņas ciparus šādā veidā: viens vieninieks, viens trijnieks, divi vieninieki, trīs divnieki, viens vieninieks.


# <lo-sample/> LV.AMO.1991.6.1

Vai var atrast $1991$ īstus daļskaitļus, kuru summa lielāka par $1990$?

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

Jā, var. Piemēram, saskaitot $1991$ reizi daļas $\frac{1991}{1992}$, iegūstam skaitli, kas lielāks par $1990$, jo $1991 \cdot \frac{1991}{1992} > 1991 \cdot \frac{1990}{1991} = 1991$.


# <lo-sample/> LV.AMO.1991.6.2

Koordinātu plaknē atzīmēti $5$ punkti; neviens no tiem neatrodas ne uz vienas no koordinātu asīm. Pierādīt, ka no tiem punktiem var izvēlēties divus tā, lai gan to abscisu, gan ordinātu reizinājums būtu pozitīvs.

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

No $5$ punktiem vismaz divi atradīsies vienā no četriem koordinātu plaknes kvadrantiem. Šiem punktiem gan abscisu, gan ordinātu reizinājums ir pozitīvs.


# <lo-sample/> LV.AMO.1991.6.3

Doti $5$ naturāli skaitļi. Katru $3$ skaitļu summa dalās ar $5$. Pierādīt, ka katrs no šiem skaitļiem dalās ar $5$.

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

Apzīmēsim dotos skaitļus ar $a$, $b$, $c$, $d$, $e$. No dotajām kongruencēm $a+c+d \equiv 0 \pmod{5}$ un $b+c+d \equiv 0 \pmod{5}$ seko, ka $a \equiv b \pmod{5}$. Līdzīgi iegūstam, ka $a \equiv c \pmod{5}$. Tātad $3a \equiv a+b+c \equiv 0 \pmod{5}$, un skaitlis $a$ dalās ar $5$. Līdzīgi pierāda, ka arī pārējie skaitļi dalās ar $5$.


# <lo-sample/> LV.AMO.1991.6.4

Kvadrāts sastāv no $3 \times 3$ rūtiņām. Vai tā rūtiņās var ierakstīt skaitļus $+1$, $0$, $-1$ (katrā rūtiņā pa vienam skaitlim) tā, lai visās rindās un visās kolonnās ierakstīto skaitļu summas būtu dažādas?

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

Nē, nevar.


# <lo-sample/> LV.AMO.1991.6.5

Uzzīmējiet divus piecstūrus tā, lai viena piecstūra malas ar otra piecstūra malām krustotos iespējami daudzos punktos.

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

Piecstūri var krustoties $18$ punktos, kā tas redzams $18.2$ zīmējumā.

![](LV.AMO.1991.6.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1991.7.1

Vai var būt, ka 41. zīm. attēlotās taisnes ir funkciju $y=ax+b$, $y=bx+c$, $y=cx+d$, $y=dx+a$ grafiki?

![](LV.AMO.1991.7.1.png){ width=250px }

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

Trīs no taišņu virziena koeficientiem ir pozitīvi skaitļi, bet viens negatīvs. Tātad, starp skaitļiem $a$, $b$, $c$, $d$ tieši trīs ir pozitīvi skaitļi. Aplūkojot taišņu krustpunktus ar $Oy$ asi, redzam, ka no taišņu vienādojumu brīvajiem locekļiem (skaitļiem $a$, $b$, $c$, $d$) divi ir negatīvi. Iegūta pretruna, kas norāda, ka zīmējumā attēlotās taisnes nevar būt doto funkciju grafiki.


# <lo-sample/> LV.AMO.1991.7.2

Pierādīt, ka $\angle ABC<\angle ADC$ (skat. 42. zīm.).

![](LV.AMO.1991.7.2.png){ width=200px }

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

Taisnes $AD$ krustpunktu ar $BC$ apzīmēsim ar $E$ (skat. 18.3. zīm.).

![](LV.AMO.1991.7.2A.png){ width=200px }

Tā kā trijstūra $DEC$ ārējais leņķis $\angle ADC$ ir vienāds ar $\angle AEC$ un $\angle ECD$ summu, tad $\angle ADC>\angle AEC$. Līdzīgi, aplūkojot trijstūri $ABE$, secinām, ka $\angle AEC>\angle ABC$. No šejienes seko prasītā nevienādība.


# <lo-sample/> LV.AMO.1991.7.3

Vai var uz $5$ kartiņām uzrakstīt skaitļus tā, lai, ņemot kartiņas pa $3$, sešos gadījumos uz tām uzrakstīto skaitļu summa būtu $0$? Neviens no skaitļiem, kas uzrakstīts uz kartiņām, pats nedrīkst būt $0$.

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

Jā, var. Uz vienas kartiņas uzrakstīsim skaitli $2$, bet uz pārējām - "$-1$".


# <lo-sample/> LV.AMO.1991.7.4

Pa apli stāv $100$ bērni: $50$ zēni un $50$ meitenes. Divi zēni stāv blakus $17$ vietās. Cik vietās blakus stāv divas meitenes?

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

Apzīmēsim ar $x$ pāru skaitu, kuros stāv blakus divi zēni; ar $y$ - pāru skaitu, kuros stāv blakus meitene un zēns un ar $z$ - pāru skaitu, kuros stāv blakus divas meitenes. Tā kā katrs bērns ieskaitīts divos pāros, tad iegūstam vienādības $100=2x+y$ un $100=2z+y$. No šejienes seko, ka $x=z$. Tātad divas meitenes stāv blakus $17$ vietās.


# <lo-sample/> LV.AMO.1991.7.5

Kāds ir mazākais laidņu skaits, kurus var novietot uz šaha galdiņa tā, lai visi lauciņi būtu apdraudēti? Uzskatām, ka laidnis apdraud arī to lauciņu, uz kura pats atrodas.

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

Mazākais laidņu skaits ir $8$. Tos var novietot, piemēram, uz ceturtās horizontāles. Pierādīsim, ka ar mazāku laidņu skaitu visus lauciņus apdraudēt nevar. Laidņi iedalās divās grupās: melnie, tie, kas apdraud melnos lauciņus un baltie, tie, kas apdraud baltos lauciņus. Pierādīsim, ka nepieciešami vismaz $4$ melnie (baltie) laidņi. Aplūkosim $14$ melnās rūtiņas, kas atrodas pie šaha galdiņa malas. Katrs laidnis var apdraudēt ne vairāk kā $4$ no tām. Tātad trīs melnie laidņi nevar apdraudēt visas šīs rūtiņas. Līdz ar to vajadzīgi vismaz $4$ melnie un vismaz $4$ baltie laidņi.


# <lo-sample/> LV.AMO.1991.8.1

Dots, ka $\frac{a}{b}>\frac{c}{d}$ un $\frac{e}{f}>\frac{g}{h}$ (visi burti apzīmē pozitīvus veselus skaitļus). Vai noteikti $\frac{a+e}{b+f}>\frac{c+g}{d+h}$? Atbildi pamatot.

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

Nē, nevar būt. Piemēram, $\frac{10}{21}>\frac{1}{3}$ un $\frac{3}{4}>\frac{21}{30}$, bet $\frac{13}{25}<\frac{22}{33}$.


# <lo-sample/> LV.AMO.1991.8.2

Vai kvadrātu var sagriezt trapecēs:

**(A)** $8$ trapecēs?

**(B)** $1991$ trapecēs?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, var. Taisnstūri var sagriezt divās vai trīs trapecēs (skat. $18.4.$ zīm.).

![](LV.AMO.1991.8.2A.png){ width=250px }

**(A)** Ar taisnēm, kas paralēlas vienai kvadrāta malai, sadalām kvadrātu četros taisnstūros un katru no tiem divās trapecēs.

**(B)** Ar taisnēm, kas paralēlas vienai kvadrāta malai, sadalām kvadrātu $995$ taisnstūros, $994$ taisnstūrus sadalām divās trapecēs un vienu - $3$ trapecēs.


# <lo-sample/> LV.AMO.1991.8.3

Jānis aprēķināja $\sqrt{a-b}+\sqrt{b-c}+\sqrt{c-d}+\sqrt{d-a}$ vērtību. Kāda tā ir?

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

Tā kā skaitļu $(a-b),(b-c),(c-d),(d-a)$ summa ir $0$, un katrs no šiem skaitļiem ir nenegatīvs, tad tie visi ir vienādi ar nulli. Jāņa iegūtās izteiksmes vērtība ir nulle.


# <lo-sample/> LV.AMO.1991.8.4

Atrisināt vienādojumu $x^4+2x^3+4x^2+3x-4=0$.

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

Sadalot vienādojuma kreiso pusi reizinātājos, iegūstam vienādojumu

$$(x^2+x-1)(x^2+x+4)=0.$$

Atbilde: $x=\frac{-1\pm\sqrt{5}}{2}$.


# <lo-sample/> LV.AMO.1991.8.5

Dotas $6$ pēc ārējā izskata vienādi atsvari, kuru masas ir $1$ g, $2$ g, $3$ g, $4$ g, $5$ g, $6$ g. Uz atsvariem ir uzrakstīts $1$ g, $2$ g, $3$ g, $4$ g, $5$ g, $6$ g (varbūt daži pareizi, bet daži - nepareizi). Kā ar $2$ svēršanām uz sviras svariem var noskaidrot, vai visi uzraksti ir pareizi? (Ja daži uzraksti ir nepareizi, tad nav jānoskaidro, kuri tie ir.)

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pirmajā svēršanā uz viena svaru kausa liekam atsvarus, uz kuriem rakstīti $1$ g, $2$ g, $3$ g; uz otra svaru kausa - $6$ g. Ja svaru kausi ir līdzsvaroti, tad, neatkarīgi no tā, kas ir rakstīts uz atsvariem, uz pirmā svaru kausa ir $1$ g, $2$ g un $3$ g atsvari, $6$ g atsvars apzīmēts pareizi un atlikušie atsvari, kuri apzīmēti ar $4$ g un $5$ g ir $4$ g un $5$ g atsvari, tikai nenoteiktā secībā.

Otrajā svēršanā uz pirmā svaru kausa liekam atsvarus, uz kuriem uzrakstīts $1$ g un $6$ g, bet uz otrā - $5$ g un $3$ g. Tikai gadījumā, ja uz visiem atsvariem ir uzrakstīti pareizie svari, otrais svaru kauss pārsvērs pirmo (pamatojiet to!).


# <lo-sample/> LV.AMO.1991.9.1

Apskatām kvadrātvienādojumus $x^2+nx+n=0$, $n$ - vesels skaitlis. Cik no tiem ir tādu, kam nav atrisinājumu?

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

Kvadrātvienādojuma diskriminantam $n^2-4n$ jābūt negatīvam. Šo nevienādību apmierina veselie skaitļi $1$, $2$ un $3$.


# <lo-sample/> LV.AMO.1991.9.2

Dots, ka $a$, $b$ un $c$ ir trīs dažādi nenulles cipari. Vai var gadīties, ka trīsciparu skaitļi $\overline{abc}$, $\overline{bca}$, $\overline{cab}$ veido aritmētisku progresiju?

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

Jā var gadīties. Piemēram, šie trīsciparu skaitļi var būt $148$; $481$; $814$.


# <lo-sample/> LV.AMO.1991.9.3

Taisnleņķa trijstūrī $ABC$ $\angle C=90^{\circ}$. Uz $AB$ ņemts punkts $M$ un uz $AC$ - punkts $N$ tā, ka $AM=AC$ un taisnes nogrieznis $MN$ dala trijstūri $ABC$ divās daļās ar vienādiem laukumiem. Pierādīt, ka $MN=\frac{1}{2}AB$.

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

No punkta $N$ novelk perpendikulu $NK$ pret malu $AB$. Tālāk pakāpeniski pierāda vienādības: $NK=\frac{1}{2}BC$, $AN=\frac{1}{2}AB$, $S_{AKN}=\frac{1}{4}S_{ABC}$. No dotās laukumu vienādības seko, ka $S_{AKN}=S_{MKN}$. Tātad trijstūri $ANK$ un $MNK$ ir vienādi un $MN=\frac{1}{2}AB$.


# <lo-sample/> LV.AMO.1991.9.4

Plaknē doti $8$ punkti ar veselām koordinātēm; nekādi trīs no tiem neatrodas uz vienas taisnes. Vai noteikti var izvēlēties trīs no šiem punktiem tā, lai to veidotā trijstūra mediānu krustpunkta koordinātas būtu veseli skaitļi?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ne noteikti. Piemēram, varam izvēlēties punktus ar koordinātām $(0,0)$, $(3,3)$, $(0,1)$, $(3,4)$, $(4,0)$, $(4,1)$, $(7,3)$, $(7,4)$. Tad neviena trijstūra, kura virsotnes atrodas dotajos punktos, abas mediānu krustpunkta koordinātas vienlaicīgi nebūs veseli skaitļi.


# <lo-sample/> LV.AMO.1991.9.5

Kāds ir mazākais laidņu skaits, kurus var novietot uz šaha galdiņa tā, lai visi lauciņi būtu apdraudēti? Uzskatām, ka laidnis apdraud arī to lauciņu, uz kura pats atrodas.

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

Mazākais laidņu skaits ir $8$. Tos var novietot, piemēram, uz ceturtās horizontāles. Pierādīsim, ka ar mazāku laidņu skaitu visus lauciņus apdraudēt nevar. Laidņi iedalās divās grupās: melnie, tie, kas apdraud melnos lauciņus un baltie, tie, kas apdraud baltos lauciņus. Pierādīsim, ka nepieciešami vismaz $4$ melnie (baltie) laidņi. Aplūkosim $14$ melnās rūtiņas, kas atrodas pie šaha galdiņa malas. Katrs laidnis var apdraudēt ne vairāk kā $4$ no tām. Tātad trīs melnie laidņi nevar apdraudēt visas šīs rūtiņas. Līdz ar to vajadzīgi vismaz $4$ melnie un vismaz $4$ baltie laidņi.


# <lo-sample/> LV.AMO.1991.10.1

Atrisināt vienādojumu sistēmu
$$\begin{cases}x^2+y^2+xy=19,\\x+y+xy=11.\end{cases}$$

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

Apzīmējam $x+y=u$, $xy=v$.

Atbilde: $\{(2;\ 3),\ (3;\ 2)\}$.


# <lo-sample/> LV.AMO.1991.10.2

Vai eksistē tāda $x$ vērtība, ka katram naturālam $n$ pastāv nevienādība $\sin nx>0$?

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

Nē, neeksistē. Skaidrs, ka mēs varam izvēlēties $x$ tādu, ka $0 \leq x < 2\pi$. Ja $x\geq \pi$, tad pie $n=1$ prasītā nevienādība neizpildās. Tātad $0<x<\pi$. Aplūkosim mazāko skaitli $n$, kuram $nx>\pi$. Tad $(n-1)x \leq \pi$, no kurienes seko, ka $nx<2\pi$. Tādā gadījumā $\sin nx<0$.


# <lo-sample/> LV.AMO.1991.10.3

Dots, ka $ABC$ - regulārs trijstūris; taisne $t$ iet caur virsotni $B$, nekrustojot trijstūri. Riņķa līnijas katra pieskaras taisnēm $m$ un $t$ un vienai trijstūra $ABC$ malai (sk. 43. zīm.). Pierādīt, ka šo riņķa līniju rādiusu summa nav atkarīga no taisnes $t$ stāvokļa.

![](LV.AMO.1991.10.3.png){ width=200px }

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

Apzīmēsim vienas riņķa līnijas centru ar $O_1$ un rādiusu ar $R$, otras riņķa līnijas centru ar $O_2$ un rādiusu ar $r$. Riņķa līnijas $(O_1,R)$ un taisnes $m$ kopīgo punktu apzīmējam ar $M$, kopīgo punktu ar taisni $AB$ - ar $N$, kopīgo punktu ar taisni $t$ - ar $K$. Riņķa līnijas $(O_2,r)$ un taisnes $m$ kopīgo punktu - ar $T$, kopīgo punktu ar taisni $t$ - ar $L$ un kopīgo punktu ar taisni $BC$ - ar $S$. Tā kā $ABC$ ir regulārs trijstūris, tad $\angle O_1AM=\angle O_1AN=\angle O_2CS=\angle O_2CT=60^{\circ}$ un $AM=AN=\frac{R}{\sqrt{3}}$, $CS=CT=\frac{r}{\sqrt{3}}$. Apzīmēsim $AB=BC=CA=a$. Tad $BK=BN=a-\frac{R}{\sqrt{3}}$ un $BL=BS=a-\frac{r}{\sqrt{3}}$, tātad $KL=2a-\frac{R+r}{\sqrt{3}}$. Savukārt $MT=a+\frac{R+r}{\sqrt{3}}$. Tā kā $KL=MT$, tad $2a-\frac{R+r}{\sqrt{3}}=a+\frac{R+r}{\sqrt{3}}$, no kurienes $R+r=\frac{a\sqrt{3}}{2}$, t.i. rādiusu summa vienāda ar trijstūra $ABC$ augstumu.


# <lo-sample/> LV.AMO.1991.10.4

Naturālie skaitļi no $1$ līdz $96$ ieskaitot sadalīti divās daļās. Pierādiet, ka viena no daļām satur trīs dažādus skaitļus $x$, $y$ un $z$, ka $xy=z$.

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

Viena no abām daļām satur skaitli $2$. Apzīmēsim to ar $A$ un otru - ar $B$. Pieņemsim pretējo, ka neviena no daļām nesatur tādus trīs dažādus skaitļus $x$, $y$, $z$, ka $xy=z$. Aplūkojam divus gadījumus:

1) $6\in A$; tad $3\notin A$ un $12\notin A$, jo $2\cdot 3=6$ un $2\cdot 6=12$; tātad $3\in B$ un $12\in B$. Līdzīgi, $4\in A$ ($3\cdot 4=12$), $24\in B$ ($4\cdot 6=24$) un $8\in B$ ($2\cdot 4=8$). Tā ir pretruna, jo $3\cdot 8=24$.

Līdzīgi iegūst pretrunu arī gadījumā, kad $6\in B$.


# <lo-sample/> LV.AMO.1991.10.5

Kvadrāts sastāv no $9\times 9$ rūtiņām. Vai tā rūtiņās var ierakstīt skaitļus $+1$, $0$, $-1$ (katrā rūtiņā pa vienam skaitlim) tā, lai visās rindās un visās kolonnās ierakstīto skaitļu summas būtu dažādas?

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

To izdarīt nevar.


# <lo-sample/> LV.AMO.1991.11.1

Cik atrisinājumu ir vienādojumam

$$\operatorname{tg} x=x?$$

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

Aplūkojot funkciju $y=\operatorname{tg} x$ un $y=x$ grafikus, secinām, ka vienādojumam ir bezgalīgi daudz atrisinājumu.


# <lo-sample/> LV.AMO.1991.11.2

Vai pastāv tādas funkcijas $F(x)$ un $G(x)$, ka visiem reāliem $x$ izpildās nevienādības $F(x)<G(x)$ un $F'(x)>G'(x)$?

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

Jā, piemēram, $F(x)=0$ un $G(x)=e^{-x}$.


# <lo-sample/> LV.AMO.1991.11.3

Atrisināt racionālos skaitļos vienādojumu

$$x^2+y^2+xy=2.$$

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

Apzīmēsim $x=\frac{a}{b}$ un $y=\frac{c}{d}$ (daļas ir nesaīsināmas). Iegūstam vienādojumu $a^2d^2+c^2b^2+abcd=2b^2d^2$. Pierādiet, ka no šejienes seko, ka viena no daļām ir saīsināma ar $2$. Iegūta pretruna, kas pierāda, ka vienādojumam nav atrisinājumu racionālos skaitļos.


# <lo-sample/> LV.AMO.1991.11.4

Triju mazo riņķa līniju rādiusi ir $r$; to centri atrodas uz vienas hordas, tās pieskaras viena otrai, un malējās bez tam pieskaras lielajai riņķa līnijai ar rādiusu $R$. Horda $MN$ iet caur vidējās mazās riņķa līnijas centru un pieskaras abām malējām riņķa līnijām (sk. 44. zīm.). Pierādīt, ka $MN=R+3r$.

![](LV.AMO.1991.11.4.png){ width=150px }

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

Aprēķinos izmanto to, ka leņķis starp zīmējumā novilktajām taisnēm ir $30^{\circ}$, un Pitagora teorēmu.


# <lo-sample/> LV.AMO.1991.11.5

Kvadrāts sastāv no $7 \times 7$ rūtiņām. Tas jāsagriež gabalos, katrs no kuriem ir vai nu formā

![](LV.AMO.1991.11.5.png){ width=90px }

, vai formā

.

**(A)** Pierādīt, ka to var izdarīt;

**(B)** pierādīt, ka kvadrāts ir tikai viens.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Piemēru skat. 18.5. zīmējumā.

![](LV.AMO.1991.11.5A.png){ width=250px }

**(B)** Pierādīsim **(B)** punktā prasīto. Pieņemsim, ka stūrīšu skaits ir $x$ un kvadrātu skaits ir $y$. Tad $3x+4y=49$. Katrs stūrītis pārsedz ne vairāk kā $1$ iekrāsoto rūtiņu (skat. 18.5. zīm.); katrs kvadrāts pārsedz tieši $1$ iekrāsoto rūtiņu. Tāpēc $x+y \geq 16$. No šejienes seko, ka $3x+3y \geq 48$. Tātad $y \leq 1$. Skaidrs, ka nevar būt $y=0$, jo tad $3x=49$, un $x$ nav vesels skaitlis. Tātad tiešām $y=1$.


# <lo-sample/> LV.AMO.1991.12.1

Dots, ka $x$, $y$, $z$ - naturāli skaitļi, pie tam $x^3$ dalās ar $y^2z$, $y^3$ dalās ar $z^2x$, $z^3$ dalās ar $x^2y$. Pierādīt, ka $x=y=z$.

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

Ja $a$ - mazākais no skaitļiem $x$, $y$, $z$, bet $b$ un $c$ - abi pārējie, tad $a^3$ dalās ar $b^2c$; tātad $a^3 \geq b^2c$. Tas iespējams vienīgi, ja $a=b=c$.


# <lo-sample/> LV.AMO.1991.12.2

Atrisināt vienādojumu
$$(2\sin x+1)(\operatorname{tg} x-1)=2,\quad \text{ja } x \in [0,\pi].$$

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

Pārbaude parāda, ka der $x=\pi/3$. Citu sakņu nav, jo pie $0 \leq x < \pi/2$ vienādojuma kreisajā pusē ir monotoni augoša funkcija, bet pie $\pi/2 < x \leq \pi$ tā ir negatīva.


# <lo-sample/> LV.AMO.1991.12.3

Kvadrātiska papīra lapa $ABCD$ pārlocīta pa nogriezni $MN$ tā, ka virsotne $A$ nonāk stāvoklī $A_1$ uz malas $CD$ (sk. 45. zīm.). Pierādīt, ka $B_1K$ vienāds ar trijstūrī $KCA_1$ ievilktās riņķa līnijas rādiusu.

![](LV.AMO.1991.12.3.png){ width=150px }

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

Pierādījumā izmanto to, ka taisnleņķa trijstūrī ievilktās riņķa līnijas rādiuss ir vienāds ar $\frac{a+b-c}{2}$.


# <lo-sample/> LV.AMO.1991.12.4

Vai vienādojumam
$$x_1^2+x_2^2+\cdots+x_{18}^2=18x_1x_2\cdots x_{18}$$
eksistē atrisinājums naturālos skaitļos, kur visu mainīgo vērtības pārsniedz $1991$?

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

Vienādojumam ir acīmredzams atrisinājums $x_1=x_2=\cdots=x_{12}=1$.

Ja $(a_1,a_2,\ldots,a_{12})$ ir dotā vienādojuma atrisinājums, tad arī $(a_2,a_3,\ldots,a_{12},12a_2a_3\ldots a_{12}-a_1)$ ir vienādojuma atrisinājums naturālos skaitļos.

Ar šī pārveidojuma palīdzību, pielietojot to sākotnējam atrisinājumam atkārtoti, iegūstam vajadzīgo atrisinājumu.


# <lo-sample/> LV.AMO.1991.12.5

Šaurleņķa trijstūris $ABC$ ievilkts riņķī. Tā bisektrišu pagarinājumi krusto riņķa līniju punktos $M$, $N$ un $K$. Pierādīt, ka trijstūra $MNK$ laukums nav mazāks par trijstūra $ABC$ laukumu.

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

Pierādījumā izmantojam to, ka trijstūra $MNK$ augstumi ir trijstūra $ABC$ bisektrises.
