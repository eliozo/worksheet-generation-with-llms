# <lo-sample/> LV.AMO.1997.5.1

Andris paziņo: "Aizvakar man bija $11$ gadi, bet nākošgad man paliks $14$ gadi." Vai tas ir iespējams?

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

Jā, piemēram, Andra dzimšanas diena ir $31$. decembrī, bet minēto frāzi viņš saka $1$. janvārī.


# <lo-sample/> LV.AMO.1997.5.2

Rindā aug $16$ ābeles. Katrās divās blakus augošās ābelēs ābolu daudzumi viens no otra atšķiras par $1$. Vai var būt, ka visās ābelēs kopā ir tieši $1997$ āboli?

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

Nē. Blakus esošām ābelēm ābolu skaita paritātes atšķiras. Tāpēc ir $8$ nepāra saskaitāmie un $8$ pāra saskaitāmie, un to summai jābūt pāra skaitlim.


# <lo-sample/> LV.AMO.1997.5.3

Cik ir tādu naturālu skaitļu no $1$ līdz $1997$, kam ciparu summa dalās ar $5$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No $1$ līdz $9$ tāds ir viens skaitlis, kura ciparu summa dalās ar $5$. No $\overline{n0}$ līdz $\overline{n9}$ tādi skaitļi ir divi (neatkarīgi no $n$). Tāpēc no $10$ līdz $1989$ (kur ir $198$ pilni desmiti) tādu skaitļu kopā ir $198 \cdot 2 = 396$. Starp skaitļiem $1990$; $1991$; ...; $1997$ tādi skaitļi ir divi.

Tātad pavisam to ir $1 + 396 + 2 = 399$.


# <lo-sample/> LV.AMO.1997.5.4

Kādā mājā ir $1996$ stāvi. Tajā ir $2$ lifti. Ar vienu liftu var braukt $3$ stāvus uz augšu; ar otru liftu var braukt $5$ stāvus uz leju. Katru liftu var izsaukt uz jebkuru stāvu. Citu pārvietošanās līdzekļu starp stāviem nav.

Pierādīt, ka no katra stāva var nokļūt uz katru citu, nepieciešamības gadījumā lietojot liftus vairākas reizes.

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

$1 = 3 + 3 - 5$; $(-1) = 3 + 3 + 3 - 5 - 5$. Tātad var pārvietoties par $1$ stāvu uz augšu un par $1$ uz leju; tāpēc var pārvietoties patvaļīgi. Jāievēro, ka saskaitāmo kārtība var tikt mainīta, ja atrodamies tuvu mājas pamatam vai jumtam.


# <lo-sample/> LV.AMO.1997.5.5

Kādā salā dzīvo $100$ cilvēku. Daži no viņiem vienmēr runā patiesību, citi vienmēr melo. Katram mājās paslēpts zelta, sudraba vai vara naudas pods (tieši viens!). Katram cilvēkam uzdeva $3$ jautājumus:

a. Vai Tev mājās ir zelta nauda?  
b. Vai Tev mājās ir sudraba nauda?  
c. Vai Tev mājās ir vara nauda?

Uz pirmo jautājumu "jā" atbildēja $70$, uz otro - $60$, uz trešo - $50$ salinieku. Cik salā meļu?

<small>

* questionType:
* domain:
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Godīgie salinieki katrs atbildējis "jā" uz vienu jautājumu, meļi - katrs uz diviem. Tāpēc kopējais atbilžu "jā" skaits ir salinieku skaits plus meļu skaits. Tāpēc meļu ir $(70 + 60 + 50) - 100 = 80$.


# <lo-sample/> LV.AMO.1997.6.1

Tabula sastāv no $4 \times 4$ rūtiņām. Vai var katrā rūtiņā ierakstīt vienu no burtiem $A$, $B$, $C$, $D$ tā, lai nevienā rindā un nevienā kolonnā nebūtu ierakstīti $2$ vienādi burti?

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

Piemēram, tā, kā parādīts tabulā:

| $A$ | $B$ | $C$ | $D$ |
| --- | --- | --- | --- |
| $D$ | $A$ | $B$ | $C$ |
| $C$ | $D$ | $A$ | $B$ |
| $B$ | $C$ | $D$ | $A$ |


# <lo-sample/> LV.AMO.1997.6.2

Dotas $10$ kartiņas; uz tām uzrakstīts pa vienam ciparam (visi cipari dažādi). Kādu mazāko daudzumu kartiņu uz labu laimi jāpaņem, lai no šīm kartiņām noteikti varētu sastādīt skaitli, kas dalās ar $9$? (Skaitļa sastādīšanā var izmantot arī tikai daļu paņemto kartiņu.)

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja gadās paņemt $1;\ 3;\ 4;\ 7$, tad prasīto skaitli izveidot nevar.

Pierādīsim, ka ar piecām kartiņām pietiek.

**(A)** ja starp tām ir $0$ vai $9$, viss kārtībā,

**(B)** ja starp tām nav ne $0$, ne $9$, tad piecas kartiņas pieder $4$ pāriem $(1;\ 8)$, $(2;\ 7)$, $(3;\ 6)$, $(4;\ 5)$, tāpēc vienam pārim pieder $2$ kartiņas, uz kurām uzrakstīto skaitļu summa ir $9$.


# <lo-sample/> LV.AMO.1997.6.3

Rindā izrakstīti naturāli skaitļi no $1$ līdz $100$ ieskaitot, katrs tieši vienu reizi. Vai var katram no tiem priekšā pierakstīt “$+$” vai “$-$” zīmi tā, lai iegūtās izteiksmes vērtība būtu $0$?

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

$(1 - 2 - 3 + 4) + (5 - 6 - 7 + 8) + \cdots + (97 - 98 - 99 + 100) = 0$.


# <lo-sample/> LV.AMO.1997.6.4

Rīmu ciemā dzīvo $7$ rīmas. Pirmais no tiem var apēst milzu torti $3$ dienās, otrais - $4$ dienās, ... , septītais - $9$ dienās.

Kādam mazākajam daudzumam rīmu jāķeras pie ēšanas, lai, ēdot vienlaicīgi, apēstu torti ne ilgākā laikā kā $1$ diena?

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

Iedomāsimies, ka torte sadalīta $60$ daļās. Tad rīmu ēdelība dienā ir šāda:

$20$ daļas, $15$ daļas, $12$ daļas, $10$ daļas, $8\frac{4}{7}$ daļas, utt. Redzam, ka pa četri ēdelīgākie rīmas kopā var apēst tikai $20 + 15 + 12 + 10 = 57$ daļas. Tāpēc vajag vismaz piecus rīmas; acīmredzami ar pieciem pietiek.


# <lo-sample/> LV.AMO.1997.6.5

Vai šaha zirdziņš var pa šaha galdiņu veikt noslēgtu ceļu (t.i., tādu, kas beidzas tai pašā rūtiņā, kurā sācies) nonākot katrā vertikālē un katrā horizontālē tieši vienu reizi? (Uzskatām, ka kopējā sākuma - beigu pozīcijā zirdziņš nonāk vienreiz.)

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

Lai zirdziņš nonāktu uz visām malējām rūtiņu rindām, viņam vertikāli un horizontāli kopā jāpārvietojas vismaz par $2 \times 7 + 2 \times 7 = 28$ rūtiņām. Bet viena gājiena laikā zirdziņš kopā pārvietojas par $3$ rūtiņām. Tāpēc viņam vajag vismaz $10$ gājienus, bet viņa rīcībā ir tikai $8$ gājieni.


# <lo-sample/> LV.AMO.1997.7.1

Izsacīt reizinājumu $2^{197} \cdot 8^{97}$ kā

**(A)** divnieka pakāpi,

**(B)** četrinieka pakāpi.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

$2^{197} \cdot 8^{97}=2^{197} \cdot 2^{3 \cdot 97}=2^{197+291}=2^{488}=4^{244}$.


# <lo-sample/> LV.AMO.1997.7.2

Daudzstūri ar vienu taisnu griezienu sagrieza divās daļās - piecstūrī un sešstūrī. Cik virsotņu varēja būt sākotnējam daudzstūrim?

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

Griezienam ir divi gali. Katrs grieziens palielina kopējo virsotņu skaitu par $0$; $1$; $2$; $3$ vai $4$ (skat. $24.1.$ zīm.), bet ne vairāk kā $4$, jo klāt rodas ne vairāk kā $4$ virsotnes.

![](LV.AMO.1997.7.2A.png){ width=250px }

Viegli redzēt, kā šos gadījumus var realizēt, lai rastos $5$-stūris un $6$-stūris.

Tātad sākotnējam daudzstūrim varēja būt $5+6=11$; $10$; $9$; $8$; $7$ virsotnes.


# <lo-sample/> LV.AMO.1997.7.3

Ievietot izteiksmē $1 : 2 : 3 : 4 : 5 : 6 : 7 : 8 : 9 : 10$ iekavas tā, lai izteiksmes vērtība būtu $7$.

Centieties atrast $3$ dažādus veidus, kā to izdarīt.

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

$$(((((1 : 2) : 3) : 4) : 5) : ((((6 : 7) : 8) : 9) : 10));$$

$$1 : ((2 : (3 : (((4 : 5) : 6) : 7))) : ((8 : 9) : 10));$$

$$1 : ((2 : 3) : ((4 : ((5 : 6) : (7 : 8))) : (9 : 10))).$$


# <lo-sample/> LV.AMO.1997.7.4

Trijstūrī viena mala trīs reizes īsāka par abu pārējo malu garumu summu. Pierādīt, ka tā ir īsākā trijstūra mala.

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

Pieņemam, ka $a=\frac{b+c}{3}$, jeb $3a=b+c$. Ja būtu $a \geq b$, tad $c-a=2a-b \geq 2a-a=a \geq b$, bet no nevienādības $c-a \geq b$ seko, ka $c \geq a+b$, bet tas ir pretrunā ar trijstūra nevienādību. Līdzīgi parāda, ka nav iespējama nevienādība $a \geq c$.


# <lo-sample/> LV.AMO.1997.7.5

Karnevāla zālē karājas $6$ spuldzes. Izņemot vienu spuldžu pāri, kas nav savā starpā savienotas ar lentu, katras divas spuldzes savienotas savā starpā vai nu ar baltu, vai sarkanu lentu.

**(A)** Pierādīt: var gadīties, ka nav tādu $3$ spuldžu, kas visas savā starpā savienotas ar vienas un tās pašas krāsas lentām.

**(B)** Vai tā var gadīties, ja ir $7$ spuldzes?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, var, piemēram, tā, kā parādīts $24.2.$ zīmējumā: nenovilkta ir lenta starp punktiem $X$ un $Y$.

![](LV.AMO.1997.7.5A.png){ width=150px }

**(B)** nē, tā nevar būt. Pieņemsim, ka nav novilkta lenta $XY$. Apskatām visas $6$ lampas izņemot $X$; tās visas savā starpā savienotas ar lentām. No tām var izvēlēties trīs, kas savienotas ar vienādas krāsas lentām.


# <lo-sample/> LV.AMO.1997.8.1

Dots, ka $a+b+c=0$ un $a \neq 0$. Pierādīt, ka vienādojumam $ax^2+bx+c=0$ ir saknes (varbūt vienādas), un izsacīt tās, neizmantojot kvadrātsaknes zīmi.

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

Viegli redzēt, ka viena sakne ir $1$ (jo $a \cdot 1^2+b \cdot 1+c=0$). Tāpēc otrā sakne, saskaņā ar Vjeta teorēmu, ir $\frac{c}{a}$ vai $\left(-\frac{b}{a}-1\right)$.


# <lo-sample/> LV.AMO.1997.8.2

Nezinītim ir $15$ pēc ārējā izskata vienādas lodītes; uz tām uzrakstīts attiecīgi "$1\text{g}$", "$2\text{g}$", $\ldots$, "$15\text{g}$". Ir zināms, ka ne vairāk kā triju lodīšu masa norādīta nepareizi. Kā viņš var noskaidrot, vai lodīte ar uzrakstu "$1\text{g}$" tiešām sver vienu gramu, lietojot sviras svarus bez atsvariem?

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

Uz svariem salīdzinām lodītes, uz kurām ir uzrakstīts:

$1\text{g}+2\text{g}$ un $3\text{g}$, $1\text{g}+4\text{g}$ un $5\text{g}$, $1\text{g}+6\text{g}$ un $7\text{g}$, $1\text{g}+8\text{g}$ un $9\text{g}$,

$1\text{g}+10\text{g}$ un $11\text{g}$, $1\text{g}+12\text{g}$ un $13\text{g}$, $1\text{g}+14\text{g}$ un $15\text{g}$.

Ja vairāk kā puse no tām izrādās pareizas, tad lodīte, uz kuras uzrakstīts $1\text{g}$, tiešām sver $1\text{g}$, pretējā gadījumā - nē.


# <lo-sample/> LV.AMO.1997.8.3

Trīs riņķa līnijas pa pāriem ārēji pieskaras $3$ dažādos punktos $A$, $B$, $C$. Tām novilktas kopējās iekšējās pieskares. Vai šīs pieskares var cita ar citu krustoties $3$ dažādos punktos?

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

Pieņemsim, ka pieskares krustojas trīs dažādos punktos, kā redzams 24.3. zīmējumā. $A$, $B$, $C$ ir riņķa līniju pieskaršanās punkti.

![](LV.AMO.1997.8.3A.png){ width=150px }

Saskaņā ar pieskaru īpašībām:

$BZ+ZX=AX$, $AX+XY=YC$, $YC+ZY=BZ$,

saskaitot vienādību labās un kreisās puses, iegūstam, ka $XY+ZY+XZ=0$. Iegūta pretruna, tātad pieskares nevar krustoties trīs dažādos punktos.


# <lo-sample/> LV.AMO.1997.8.4

Atrast kaut vienu naturālu skaitli, kas dalās ar $13$, kura ciparu summa ir $13$ un divi pēdējie cipari ir $1$ un $3$ (pēdējais cipars ir $3$).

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

Piemēram, skaitlis $11713$.


# <lo-sample/> LV.AMO.1997.8.5

Kvadrāts sastāv no $8 \times 8$ rūtiņām. No tā izgrieztas četras stūra rūtiņas. Vai atlikušo daļu var sagriezt tādās figūrās, kāda redzama 72. zīmējumā?

![](LV.AMO.1997.8.5.png){ width=60px }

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

Nē, nevar. Iekrāsojam rūtiņas, kā parādīts 24.4. zīmējumā.

![](LV.AMO.1997.8.5A.png){ width=100px }

Pieņemsim, ka $15$ dotās figūras pārklāj kvadrātu bez stūrīšiem. Katra no tām satur nepāra skaitu balto rūtiņu, tātad kopā tām jāsatur nepāra skaitu balto rūtiņu; bet kvadrātā (bez stūra rūtiņām) balto rūtiņu skaits ir pāra skaitlis.


# <lo-sample/> LV.AMO.1997.9.1

Atrast sešus dažādus naturālus skaitļus, kuru reizinājums ir $1152$. Pietiek uzrādīt vienu šādu skaitļu komplektu.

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

Ievērojam, ka $1152 = 128 \cdot 9 = 2^7 \cdot 3^2 = (1) \cdot (2^1) \cdot (3^1) \cdot (2^2) \cdot (2 \cdot 3) \cdot (2^3)$.


# <lo-sample/> LV.AMO.1997.9.2

Pierādīt: neatkarīgi no tā, kādi ir skaitļi $a$ un $b$, vienādojumam $x^2 - 2(a + b)x + (2ab + a + b - \frac{1}{2}) = 0$ ir sakne.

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

Pierādīsim, ka vienādojuma diskriminants ir nenegatīvs skaitlis.

$$D = (a + b)^2 - (2ab + a + b - \frac{1}{2}) = (a^2 - a + \frac{1}{4}) + (b^2 - b + \frac{1}{4}) = (a - \frac{1}{2})^2 + (b - \frac{1}{2})^2 \geq 0.$$


# <lo-sample/> LV.AMO.1997.9.3

Uz tāfeles uzrakstīti $50$ dažādi naturāli skaitļi, kas nepārsniedz $100$. Pierādīt, ka no tiem var izvēlēties dažus (varbūt vienu pašu) tā, lai izvēlēto skaitļu summa būtu kāda naturāla skaitļa kvadrāts.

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

Apskatām skaitļu sagrupējumu:

$$50,\ \overbrace{100,\ \underset{49}{\underbrace{(1;\ 99),\ (2;\ 98),\ldots,\ (49;\ 51)}}}^{Q}$$

Vismaz $49$ no uzrakstītajiem skaitļiem atrodas daļā $Q$. Ja kāds no tiem ir $100$, viss kārtībā. Ja starp tiem nav $100$, tie sadalās pa $49$ pāriem. Ja kaut vienā pārī ir $2$ uzrakstītie skaitļi, tad to summa ir $100$, un viss kārtībā. Ja nevienā pārī nav divu uzrakstīto skaitļu, tad katrā pārī ir viens uzrakstītais skaitlis; tāds ir arī pārī $(36;\ 64)$ un tas der par meklējamo.


# <lo-sample/> LV.AMO.1997.9.4

Punkts $M$ ir paralelograma $ABCD$ malas $AD$ viduspunkts. Punkts $K$ ir tā perpendikula pamats, kas no $B$ novilkts pret taisni $CM$. Pierādīt, ka $AB = AK$.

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

Novelkam $AN$, kur $N$ ir $BC$ viduspunkts (skat. $24.5.$ zīm.). Tā kā $AM \parallel NC$ un $AM = NC$, tad $ANCM$ ir paralelograms: tāpēc $AN \parallel CM$ un $AN \perp BK$. No Talesa teorēmas seko, ka $BQ = QK$. Tātad trijstūra $BAK$ augstums $AQ$ ir arī mediāna; līdz ar to $BAK$ ir vienādsānu trijstūris, un $AB = AK$.

![](LV.AMO.1997.9.4A.png){ width=250px }


# <lo-sample/> LV.AMO.1997.9.5

Kādām naturālām $n$ vērtībām vienādmalu trijstūri ar malas garumu $n$ var sagriezt trapecēs, katrai no kurām malu garumi ir $1;\ 1;\ 1;\ 2$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt, ja $n$ dalās ar $3$.


# <lo-sample/> LV.AMO.1997.10.1

Atrisināt vienādojumu sistēmu

$$\begin{cases}x+y=1,\\ \frac{1}{x}+\frac{1}{y}=1997.\end{cases}$$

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

No otrā vienādojuma $\frac{x+y}{xy}=1997$ un vienādības $x+y=1$, seko, ka $xy=\frac{1}{1997}$. No Vjeta teorēmas seko, ka $x$ un $y$ ir divas vienādojuma $t^2-t+\frac{1}{1997}=0$ saknes; tātad ir divi atrisinājumi: $x=\frac{1}{2}\pm\sqrt{\frac{1995}{3994}},\ y=\frac{1}{2}\mp\sqrt{\frac{1995}{3994}}$.


# <lo-sample/> LV.AMO.1997.10.2

Uz šaurleņķu trijstūra $ABC$ malām kā pamatiem ārpus $ABC$ konstruēti regulāri trijstūri. Pierādīt, ka šiem regulārajiem trijstūriem apvilktās riņķa līnijas krustojas vienā punktā.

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

Apzīmēsim ar $O$ riņķa līniju krustpunktu, kas apvilkta ap diviem no dotajiem trijstūriem. Izmantojot teorēmu par ievilkta četrstūra pretējo leņķu summu, iegūstam, ka $\angle AOB=\angle BOC=120^{\circ}$. Tātad arī $\angle COA=120^{\circ}$, un arī trešā riņķa līnija iet caur punktu $O$.


# <lo-sample/> LV.AMO.1997.10.3

Dots, ka skaitļi $x$ un $y$ atšķiras no nulles. Pierādīt, ka

$$x^4+y^4+\frac{2}{x^2y^2}\geq 4.$$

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

Izmantojot teorēmu par vidējo aritmētisko un vidējo ģeometrisko pakāpeniski iegūstam:

$$x^4+y^4+\frac{2}{x^2y^2}\geq 2\sqrt{x^4y^4}+\frac{2}{x^2y^2}=2\left(x^2y^2+\frac{1}{x^2y^2}\right)\geq 2\cdot 2\sqrt{x^2y^2\cdot\frac{1}{x^2y^2}}=4.$$


# <lo-sample/> LV.AMO.1997.10.4

**(A)** Atrast kaut vienu naturālu piecciparu skaitli, kas sastāv tikai no cipariem $1$ un $2$ un dalās ar $32$;

**(B)** atrast kaut vienu naturālu desmitciparu skaitli, kas sastāv tikai no cipariem $1$ un $2$ un dalās ar $1024$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Tāds ir, piemēram, skaitlis $22112=32\cdot 691$.

**(B)** Meklējamais skaitlis ir $1212122112$.


# <lo-sample/> LV.AMO.1997.10.5

Spēlētāji $A$ un $B$ spēlē sekojošu spēli. Vispirms $A$ nokrāso vienu plaknes punktu sarkanu. Pēc tam $B$ nokrāso $1997$ vēl nenokrāsotus plaknes punktus melnus. Pēc tam $A$ nokrāso vienu vēl nenokrāsotu plaknes punktu sarkanu. Pēc tam $B$ nokrāso $1997$ vēl nenokrāsotus plaknes punktus melnus, utt. Spēlētājs $A$ grib, lai kādreiz izveidotos vienādmalu trijstūris, kam visas virsotnes ir sarkanas; $B$ viņam traucē. Vai $A$ noteikti var sasniegt savu mērķi?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Spēlētājs $A$ to var izdarīt, nokrāsojot uz vienas taisnes $1999$ sarkanus punktus. Katri divi no tiem nosaka divus vienādmalu trijstūrus. Tātad pavisam kopā trešo virsotņu skaita ir $2\cdot C_{1999}^2=2\cdot\frac{1999\cdot 1998}{2}>1999\cdot 1997$ un spēlētājs $B$ tos visus nevar $1999$ gājienos iekrāsot melnus. Pēdējā gājienā spēlētājs $A$ nokrāso neiekrāsoto virsotni sarkanu.


# <lo-sample/> LV.AMO.1997.11.1

Atrast kaut vienu naturālu nepāra skaitli, kas, dalot ar $5$, dod atlikumā $4$, bet, dalot ar $7$, dod atlikumā $6$.

Cik pavisam ir šādu skaitļu?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Piemēram, $69$.

**(B)** Tādu ir bezgalīgi daudz, piemēram, $69+70\cdot n$, $n=0;\ 1;\ 2;\ \ldots$


# <lo-sample/> LV.AMO.1997.11.2

Apskatām vienādojumu $x^2-y=\sqrt{x-y}-\frac{1}{2}$.

**(A)** atrast vienu tā atrisinājumu,

**(B)** pierādīt, ka vienādojumam ir tikai viens atrisinājums.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $x=\frac{1}{2}$, $y=\frac{1}{2}$.

**(B)** Pārveidojam vienādojumu: $\left(x^2-x+\frac{1}{4}\right)+\left(x-y-\sqrt{x-y}+\frac{1}{4}\right)=0$

$\left(x-\frac{1}{2}\right)^2+\left(\sqrt{x-y}-\frac{1}{2}\right)^2=0$, no kurienes seko prasītais.


# <lo-sample/> LV.AMO.1997.11.3

Kāds kvadrāts sagriezts taisnleņķa trijstūros, katram no kuriem katešu garumi ir $3$ un $4$.

**(A)** Pierādīt kaut vienu veidu, kā to var izdarīt,

**(B)** pierādīt, ka trijstūru skaits noteikti ir pāra skaitlis.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Taisnstūri $3 \times 4$ var sadalīt divos šādos trijstūros. No tiem var salikt kvadrātu ar izmēriem $12 \times 12$.

**(B)** Viena trijstūra laukums ir $6$. Ja kvadrāta malas garums ir $a$ un trijstūru skaits ir $k$, tad iegūstam vienādību $a^2=6k$. No šejienes seko, ka $a$ ir pāra skaitlis, $a=2t$; tātad $4t^2=6k$, $2t^2=3k$, un $k$ dalās ar $2$.


# <lo-sample/> LV.AMO.1997.11.4

Dots, ka $ABC$ ir šaurleņķa trijstūris un $\angle BAC=60^{\circ}$. Novelkam taisnes, uz kurām atrodas trijstūra augstumi, kas vilkti no virsotnēm $B$ un $C$. Pierādīt, ka trijstūrim $ABC$ apvilktās riņķa līnijas centrs atrodas vienādos attālumos no tām.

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

Pierādījumā izmanto teorēmu par ievilktajiem leņķiem.


# <lo-sample/> LV.AMO.1997.11.5

Katrā no diviem šaha turnīriem piedalās vieni un tie paši $2n$ šahisti; katrs šahists katrā turnīrā ar katru citu spēlē vienu reizi. Par uzvaru spēlētājs saņem $1$ punktu, par neizšķirtu $\frac{1}{2}$ punkta, par zaudējumu $0$ punktus. Ir zināms, ka katram spēlētājam abos turnīros iegūto punktu summas atšķiras viena no otras vismaz par $n$. Pierādīt, ka katram spēlētājam šīs summas atšķiras viena no otras tieši par $n$.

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

Pierādījumā jāaplūko divas spēlētāju grupas: tie, kas palielinājuši savu punktu skaitu, un tie, kas pamazinājuši savu punktu skaitu.


# <lo-sample/> LV.AMO.1997.12.1

Dots, ka $\sin x=\sin y$ un $\cos x\neq 0$. Pierādīt, ka $|\operatorname{tg} x|=|\operatorname{tg} y|$.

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

No vienādības $|\cos x|=\sqrt{1-\sin^2 x}=\sqrt{1-\sin^2 y}=|\cos y|$ seko, ka $|\operatorname{tg} x|=\frac{|\sin x|}{|\cos x|}=\frac{|\sin y|}{|\cos y|}=|\operatorname{tg} y|$.


# <lo-sample/> LV.AMO.1997.12.2

Vai eksistē tādi pirmskaitļi $x$, $y$ un $z$, ka $x^2+y^2=z^2$?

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

Nē. Skaidrs, ka vienam no tiem būtu jābūt pāra skaitlim, tātad $2$. Varam pieņemt, ka $x=2$. Tad $z^2-y^2=4$, $(z+y)(z-y)=4$; bet šāda vienādība nav iespējama, jo $(z+y)(z-y)>(z+y)>4$, ja $z$ un $y$ ir nepāra pirmskaitļi.


# <lo-sample/> LV.AMO.1997.12.3

Vai var četras no kuba virsotnēm nokrāsot baltas, bet atlikušās četras - melnas tā, lai nevienā plaknē neatrastos $4$ vienas krāsas virsotnes?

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

Jā, var. Aplūkosim kubu $ABCDA_1B_1C_1D_1$. Iekrāsosim melnas virsotnes $A$, $B$, $C$ un $A_1$, bet pārējās baltas.


# <lo-sample/> LV.AMO.1997.12.4

Izliektā sešstūrī $AXBYCZ$ pastāv vienādības $AX=AZ$, $BX=BY$, $CY=CZ$ un $\angle A+\angle B+\angle C=\angle X+\angle Y+\angle Z$.

Pierādīt, ka trijstūra $ABC$ laukums ir puse no sešstūra $AXBYCZ$ laukuma.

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

Tā kā $(\angle A+\angle B+\angle C)+(\angle X+\angle Y+\angle Z)=180^{\circ}\cdot 4$, tad no dotā seko, ka $\angle X+\angle Y+\angle Z=360^{\circ}$. Tāpēc no trijstūriem $\Delta AXB$, $\Delta BYC$, $\Delta CZA$ var salikt vienu trijstūri ar malām $AB$, $BC$, $CA$, t.i. trijstūri, kas vienāds ar $\Delta ABC$. No šejienes seko prasītais.


# <lo-sample/> LV.AMO.1997.12.5

Ballē ieradušies $n$ zēni un $n+1$ meitene. Kādām $n$ vērtībām iespējams, ka visas meitenes pazīst dažādu skaitu zēnu, bet visi zēni pazīst vienu un to pašu skaitu meiteņu?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ar $x$ apzīmēsim, cik meitenes pazīst katrs zēns. Saskaitot kopējo pazīstamo pāru skaitu, iegūstam vienādību $nx=\frac{n(n+1)}{2}$ jeb $x=\frac{n+1}{2}$. Tātad $n$ ir nepāra skaitlis.

Ar piemēru parāda, ka katram nepāra skaitlim $n$ prasīto ir iespējams izpildīt.
