# <lo-sample/> LV.NOL.2000.5.1

Uzrakstīt kaut vienu trīsciparu skaitli, kas ar katru no skaitļiem $654$, $253$ un $673$ vienā šķirā sakrīt, bet divās šķirās atšķiras.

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

Piemēram, $274$.


# <lo-sample/> LV.NOL.2000.5.2

**(A)** Vai var atrast $4$ tādus naturālus skaitļus, ka nekādiem diviem no tiem ne summa, ne starpība, ne reizinājums nebeidzas ar ciparu $0$?

**(B)** Bet vai var atrast $5$ tādus skaitļus?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā. Piemēram, $1;2;3;4$.

**(B)** Nē. Visiem pēdējiem cipariem jābūt dažādiem, un neviens no tiem nav $0$. Ja kāds no tiem ir $5$, tad pārējie var būt tikai $1;3;7;9$, turklāt $1$ un $9$, kā arī $3$ un $7$ reizē nevar būt. Ja $5$ nav, tad no katra no pāriem $(1;9)$, $(2;8)$, $(3;7)$, $(4;6)$ var būt tikai viens pēdējais cipars.


# <lo-sample/> LV.NOL.2000.5.3

Vai taisnstūri, kura izmēri ir

**(A)** $4\cdot 5$,

**(B)** $5\cdot 6$,

**(C)** $6\cdot 7$,

var sagriezt tādās figūrās, kāda parādīta 1. zīm.? Rūtiņas malas garums ir $1$.

![](LV.NOL.2000.5.3.png){ width=100px }

1.zīm.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā.

**(B)** Jā. Abos gadījumos skat. 5. zīm.

![](LV.NOL.2000.5.3A.png){ width=200px }

5. zīm.

**(C)** Nē, jo rūtiņu skaits taisnstūrī nedalās ar $5$.


# <lo-sample/> LV.NOL.2000.5.4

Vai var pa apli izrakstīt naturālos skaitļus no $1$ līdz $9$ (ieskaitot) katru vienu reizi tā, lai nekādu divu blakus uzrakstītu skaitļu summa nedalītos ne ar $3$, ne ar $5$, ne ar $7$?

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

Jā, var. Skat., piem., 6. zīm.

![](LV.NOL.2000.5.4A.png){ width=150px }

6. zīm.


# <lo-sample/> LV.NOL.2000.5.5

Pasaku meža čempionātā piedalās vairākas komandas, katra ar katru spēlē vienu reizi. Pēc votivapu domām, par uzvaru pienāktos $3$ punkti, par neizšķirtu - $1$ punkts, par zaudējumu - $0$ punktu. Pēc šillišallu domām, par uzvaru pienākas $2$ punkti, par neizšķirtu - $1$ punkts, par zaudējumu - $0$ punktu. Vai var gadīties, ka čempionāta noslēgumā tā komanda, kas votivapu vērtējumā ir pirmā, šillišallu vērtējumā ir pēdējā?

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

Jā, tā var gadīties. Piemērs: čempionātā spēlē $13$ komandas. Viena no tām uzvar $5$ spēlēs un zaudē $7$ spēlēs, bet visas citas spēles čempionātā beidzas neizšķirti.


# <lo-sample/> LV.NOL.2000.6.1

Dots, ka $a$, $b$, $c$ - naturāli skaitļi. Cik daudzi no skaitļiem $a+b$, $a+c$, $b+c$ var vienlaikus dalīties ar $3$ ?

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

Jebkurš daudzums no $0$ līdz $3$. Piemēri:

$(1,4,7)$, $(1,3,6)$, $(1,2,5)$, $(3,6,9)$


# <lo-sample/> LV.NOL.2000.6.2

Kvadrāta malas garums ir $10\mathrm{m}$. Vai to var sadalīt divās daļās, kuru perimetri ir

**(A)** $30\mathrm{m}$ un $60\mathrm{m}$,

**(B)** $50\mathrm{m}$ un $100\mathrm{m}$ ?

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

**(A)** jā; skat. 7. zīm.

![](LV.NOL.2000.6.2A.png){ width=150px }

7. zīm.

**(B)** nē. Ja kopīgās robežas garums ir $L$, tad abu perimetru summa ir $40+2L$ jeb $50+100$. No vienādības $40+2L=150$ iegūstam $L=55$, tāpēc vienas daļas perimetrs nevar būt $50$.


# <lo-sample/> LV.NOL.2000.6.3

Naturāli skaitļi no $1$ līdz $10$ kaut kādā kārtībā izrakstīti pa apli (katrs vienu reizi). Aprēķinātas visas iespējamās triju pēc kārtas uzrakstītu skaitļu summas. Pierādīt, ka starp šīm summām var atrast divas, kas viena no otras atšķiras vismaz par $3$.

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

Atmetot $1$, pārējie deviņi skaitļi sadalās $3$ trijniekos ar kopējo summu $54$; tāpēc vismaz vienam no šiem trijniekiem summa nav mazāka par $18$. Līdzīgi, atmetot $10$, iegūstam trijnieku, kura summa nav lielāka par $15$.


# <lo-sample/> LV.NOL.2000.6.4

Kvadrāts sastāv no $7\times 7$ rūtiņām. Vai var katru rūtiņu nokrāsot vienā no piecām krāsām tā, lai katrā 2. zīm. redzamajā figūrā būtu sastopamas visas piecas krāsas ?

![](LV.NOL.2000.6.4.png){ width=100px }

2. zīm.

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

Jā, var. Skat., piem., 8. zīm.

![](LV.NOL.2000.6.4A.png){ width=150px }

8. zīm.


# <lo-sample/> LV.NOL.2000.6.5

Kuba katra skaldne sadalīta $4$ kvadrātos. Katrā no iegūtajiem kvadrātiem ierakstīts kāds skaitlis. Jānis aprēķināja visas summas, kuras iegūstamas, ja kādā kvadrātā ierakstītajam skaitlim pieskaita visos tā kaimiņos ierakstītos skaitļus (divus kvadrātus sauc par kaimiņiem, ja tiem ir kopīga mala). Visas Jāņa summas ir $17$. Vai visi kvadrātos ierakstītie skaitļi vienlaikus var būt veseli ?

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

Nē, nevar. Apzīmējot ar $x$ patvaļīgu uzrakstīto skaitli, ar $x_1$, $x_2$, $x_3$, $x_4$ tā kaimiņus, un saskaitot visas vienādības $x+(x_1+x_2+x_3+x_4)=17$, iegūstam $5\cdot S=17\cdot24$, kur $S$ - visu uzrakstīto skaitļu summa. Bet $17\cdot24$ nedalās ar $5$.


# <lo-sample/> LV.NOL.2000.7.1

Neviens no skaitļiem $a$, $b$, $c$, $d$ nav nulle. Ir zināms, ka starp skaitļiem $a \cdot b$, $a \cdot c$, $a \cdot d$, $b \cdot c$, $b \cdot d$, $c \cdot d$ ir tieši $n$ negatīvi. Cik negatīvu skaitļu ir starp skaitļiem $\frac{a}{b}$, $\frac{c}{a}$, $\frac{d}{a}$, $\frac{b}{c}$, $\frac{d}{b}$, $\frac{c}{d}$?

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

Arī $n$, jo $xy$, $\frac{x}{y}$ un $\frac{y}{x}$ vienlaicīgi ir pozitīvi vai negatīvi.


# <lo-sample/> LV.NOL.2000.7.2

Melns kvadrāts ar izmēriem $4 \cdot 4$ sagriezts kaut kādos gabalos. Četras tādas baltas figūras, kāda redzama 3. zīm., arī sagrieztas gabalos (rūtiņas malas garums ir $1$, gabalu skaits un forma nav zināma). Pierādīt: melnos un baltos gabalus var sagriezt sīkākās daļās tā, lai visas daļas varētu apvienot pāros, pie tam katrā pārī atrastos viena balta un viena melna daļa, kas savā starpā vienādas.

![](LV.NOL.2000.7.2.png){ width=100px }

3. zīm.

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

No četrām baltajām figūrām sastādām baltu kvadrātu, uzliekam virsū melnajam un sākotnējās griezuma līnijas no katra kvadrāta “pārkopējam” otrā.


# <lo-sample/> LV.NOL.2000.7.3

Plaknē uzzīmēti trīs leņķi, kuru kopīgā daļa ir daudzstūris.

**(A)** pierādīt, ka šim daudzstūrim var būt $3; 4; 5; 6; 7; 8$ malas, ja minēto leņķu lielumi var arī pārsniegt $180^{\circ}$,

**(B)** cik malu var būt šim daudzstūrim, ja zināms, ka minētie leņķi visi mazāki par $180^{\circ}$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** skat. 9. zīm.

![](LV.NOL.2000.7.3A.png){ width=500px }

9. zīm.

**(B)** šai gadījumā daudzstūris ir izliekts, tāpēc uz katra leņķa malas atrodas augstākais viena daudzstūra mala, un tā malu skaits nepārsniedz $6$; iepriekš redzējām, ka tas var būt no $3$ līdz $6$.


# <lo-sample/> LV.NOL.2000.7.4

Naturālu skaitli sauc par interesantu, ja tā ciparu summa dalās ar $5$.

**(A)** atrast kaut vienu tādu interesantu $x$, ka arī $x+9$ ir interesants,

**(B)** cik pavisam ir tādu interesantu $x$, kādi minēti a) punktā?

**(C)** pierādīt: starp jebkuriem $9$ pēc kārtas ņemtiem naturāliem skaitļiem ir vismaz viens interesants.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_FindValue
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** piemēram, $5$.

**(B)** bezgalīgi daudz, piemēram, visi skaitļi $55\ldots505$.

**(C)** sauksim par bloku desmit pēc kārtas ņemtus naturālus skaitļus $\overline{n0}$, $\overline{n1}$, $\overline{n2}$, ..., $\overline{n9}$. No $9$ pēc kārtas ņemtiem naturāliem skaitļiem vismaz $5$ pieder vienam blokam un šo skaitļu ciparu summas pašas ir pēc kārtas ņemti naturāli skaitļi, tāpēc viena no tām dalās ar $5$.


# <lo-sample/> LV.NOL.2000.7.5

Uz tāfeles uzrakstīti skaitļi $\frac{3}{2}; \frac{4}{5}; \frac{5}{3}$. Ar vienu gājienu atļauts izvēlēties divus no uzrakstītajiem skaitļiem (apzīmēsim tos ar $a$ un $b$), nodzēst tos un to vietā uzrakstīt uz tāfeles skaitļus $\frac{b^2}{a}$ un $\frac{a^2}{b}$. Vai, izdarot vairākus šādus gājienus pēc kārtas, var panākt, lai uz tāfeles vienlaicīgi atrastos skaitļi $\frac{4}{3}; \frac{4}{5}; \frac{5}{2}$?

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

Nē, nevar. Izdarot gājienus, uz tāfeles uzrakstīto skaitļu reizinājums nemainās, bet
$$\frac{3}{2}\cdot\frac{4}{5}\cdot\frac{5}{3}\ne\frac{4}{3}\cdot\frac{4}{5}\cdot\frac{5}{2}.$$


# <lo-sample/> LV.NOL.2000.8.1

Katrā rūtiņā ieraksta to divu izteiksmju reizinājumu, kas atrodas tabulas ārpusē vienā kolonnā un vienā rindā ar šo rūtiņu (skat. 4. zīm.). Atrast visās sešās rūtiņās ierakstīto reizinājumu summu pēc tam, kad tajā savilkti līdzīgie locekļi.

![](LV.NOL.2000.8.1.png){ width=150px }

4. zīm.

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

Meklējamā summa ir
$$(x-1+x+2)(1-3x+x+3+2x-3)=(2x+1)\cdot 1=2x+1.$$


# <lo-sample/> LV.NOL.2000.8.2

Uz riņķa līnijas atzīmēti $5$ punkti. Kādu lielāko daudzumu hordu ar abiem galapunktiem šajos punktos var novilkt, lai neveidotos neviens četrstūris ar visām virsotnēm atzīmētajos punktos?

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

To, ka var novilkt $8$ nogriežņus, skat. 10. zīm.  
Ja novelk $9$ nogriežņus, tad ir nenovilkta viena mala (11. zīm.) vai viena diagonāle (12. zīm.). Abos gadījumos redzams, ka veidojas četrstūri.

![](LV.NOL.2000.8.2A.png){ width=100px }

10. zīm.

![](LV.NOL.2000.8.2B.png){ width=100px }

11. zīm.

![](LV.NOL.2000.8.2C.png){ width=100px }

12. zīm.


# <lo-sample/> LV.NOL.2000.8.3

Dots, ka $a^3=a+1$. Pierādīt, ka $a^5=a^4+1$.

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

Izmanto identitāti
$$(a^3-a-1)(a^2-a-1)=a^5-a^4-1.$$
Tā kā $a^3-a-1=0$, iegūstam $a^5-a^4-1=0$, tātad $a^5=a^4+1$.

## Atrisinājums-2

$$a^3=a+1\Rightarrow a^4=a^2+a\Rightarrow a^4+a^3-a=a^3+a^2\Rightarrow a^4+1=a^3+a^2=a^2(a+1)=a^2\cdot a^3=a^5.$$


# <lo-sample/> LV.NOL.2000.8.4

Zināms, ka $\triangle ABC$ visas malas vienādas. Uz malām $AB$ un $BC$ attiecīgi ņemti punkti $M$ un $N$ tā, ka $MB+BN=AC$. Pierādīt, ka $\angle MAN+\angle MCN=60^{\circ}$.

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

No dotā seko, ka $AM=BN$. Tāpēc $\triangle ABN=\triangle CAM$ (mlm), tātad $\angle BAN=\angle ACM$, no kurienes seko vajadzīgais.

![](LV.NOL.2000.8.4A.png){ width=200px }

13. zīm.


# <lo-sample/> LV.NOL.2000.8.5

Tabula sastāv no $n\times n$ rūtiņām. Katrā rūtiņā jāieraksta $0$, $1$ vai $2$ tā, lai, aprēķinot rindiņās un kolonnās ierakstīto skaitļu summas, iegūtu visus naturālos skaitļus no $1$ līdz $2n$, katru vienu reizi. Vai to var izdarīt, ja

**(A)** $n=5$,

**(B)** $n=6$?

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

**(A)** nevar. Pieņemsim no pretējā, ka tas ir izdarīts. Saskaitot visu rindiņu un kolonnu summas, iegūsim $1+2+\ldots+10=55$. Bet rezultātam jābūt pāra skaitlim, jo katrā rūtiņā ierakstītais skaitlis “piedalās” summā $55$ kā saskaitāmais divas reizes.

**(B)** skat. 14. zīm.

![](LV.NOL.2000.8.5A.png){ width=150px }

14. zīm.


# <lo-sample/> LV.NOL.2000.9.1

Triju veselu skaitļu summa ir $0$. Vai to kubu summa var būt lielāka par $200020002000$?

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

Ja $n$ - naturāls skaitlis, tad $2n+(-n)+(-n)=0$, bet $(2n)^3+(-n)^3+(-n)^3=6\cdot n^3$. Ja $n$ kļūst pēc patikas liels, $6n^3$ pārsniedz $200020002000$.


# <lo-sample/> LV.NOL.2000.9.2

Kvadrāts sastāv no $3\cdot 3$ rūtiņām. Tajās ieraksta veselus skaitļus no $1$ līdz $9$ (katrā rūtiņā - citu skaitli). Pēc tam katrām divām rūtiņām, kurām ir kopīga mala, aprēķina tajās ierakstīto skaitļu summu (pavisam būs $12$ summas). Kādu mazāko skaitu dažādu vērtību var iegūt?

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

Centrālajā rūtiņā ierakstītais skaitlis ar saviem kaimiņiem viens pats veido $4$ dažādas summas. Tas, ka var būt tikai $4$ dažādas summas, redzams 2.zīmējumā.

![](LV.NOL.2000.9.2A.png){ width=100px }

2. zīm.


# <lo-sample/> LV.NOL.2000.9.3

Dots, ka $AB$ ir riņķa līnijas diametrs, bet $MN$ - tās horda, kas nav diametrs (visi punkti $A$, $B$, $M$, $N$ ir atšķirīgi). No punktiem $A$ un $B$ pret taisni $MN$ novilkti perpendikuli; to pamati ir attiecīgi $A_1$ un $B_1$. Pierādīt, ka $MA_1=NB_1$.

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

Novelkam no centra $O$ perpendikulu $OT$ pret $MN$. Tā kā $AO=BO$, tad saskaņā ar Talesa teorēmu $A_1T=B_1T=x$. Saskaņā ar teorēmu par diametru, kas perpendikulārs hordai, $MT=NT=y$. Tālāk šķirojam divus gadījumus.

**(A)** horda $MN$ nekrusto diametru $AB$ (3.zīm.).

Redzam, ka vai nu $A_1M=B_1N=x-y$ (3.$^a$ zīm.), vai arī $A_1M=B_1N=x+y$ (3.$^b$ zīm.)

![](LV.NOL.2000.9.3A.png){ width=500px }

3. zīm.

**(B)** horda $MN$ krusto diametru $AB$ (4. zīm.)

![](LV.NOL.2000.9.3B.png){ width=450px }

4. zīm.

Tad vai nu $A_1M=B_1N=y-x$ (4.$^a$ zīm.), vai arī $A_1M=B_1N=y+x$ (4.$^b$ zīm.)


# <lo-sample/> LV.NOL.2000.9.4

Uz $5$ kartītēm uzrakstīts pa naturālam skaitlim (starp tiem var būt arī vienādi). Uz katrām trim kartītēm uzrakstīto skaitļu summa dalās ar to skaitļu summu, kas uzrakstīti uz abām pārējām kartītēm.

**(A)** atrodiet kaut vienu piemēru, kur šis nosacījums izpildās,

**(B)** vai tas var izpildīties, ja uz visām kartītēm uzrakstīti dažādi skaitļi?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** piemēram, der skaitļi $1;1;1;1;2$.

**(B)** nē, nevar. Pieņemsim no pretējā, ka skaitļi $a<b<c<d<e$ apmierina uzdevuma prasības. Apskatām daļu $\frac{a+b+c}{d+e}$. Tās skaitītājs mazāks par $3c$, bet saucējs lielāks par $2c$. Tāpēc tās vērtība mazāka par $1{,}5$. Tā kā tā ir naturāls skaitlis, tad tā ir $1$. Tātad

$$a+b+c=d+e \qquad (1)$$

Apskatām daļu $\frac{a+b+d}{c+e}<\frac{2c+e}{c+e}=1+\frac{c}{c+e}<2$; tā kā tās vērtība ir naturāls skaitlis, tad tā ir $1$. Tātad

$$
a+b+d=c+e \tag{2}
$$

Atņemot $(2)$ no $(1)$, iegūstam $c-d=d-c$, no kurienes $c=d$. Iegūta pretruna.


# <lo-sample/> LV.NOL.2000.9.5

Kvadrāts sastāv no $n\cdot n$ rūtiņām. Rindas sanumurētas no lejas uz augšu ar skaitļiem $1$; $2$; ...; $n$; tāpat sanumurētas kolonnas no kreisās uz labo pusi. Katrā rūtiņā ierakstīts vai nu $+1$, vai $-1$. Ja rindas un kolonnas numuri ir vienādi, tad visu šai rindā ierakstīto skaitļu reizinājums atšķiras no visu šai kolonnā ierakstīto skaitļu reizinājuma.

Vai tas ir iespējams, ja

**(A)** $n=7$,

**(B)** $n=8$?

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

**(A)** nē. Apzīmēsim rindiņās resp. kolonnās ierakstīto skaitļu reizinājumus ar $r_1$, $r_2$, ..., $r_7$ resp. $k_1$, $k_2$, ..., $k_7$. Ja $r_1\cdot k_1=r_2\cdot k_2=\ldots=r_7\cdot k_7=-1$, tad $(r_1\cdot r_2\cdot\ldots\cdot r_7)\cdot(k_1\cdot k_2\cdot\ldots\cdot k_7)=-1$.

Bet šis reizinājums ir visu tabulā ierakstīto skaitļu reizinājuma kvadrāts - pretruna.

**(B)** jā. Skat., piem., 5.zīm.; tukšajās rūtiņās ierakstīts $+1$.

![](LV.NOL.2000.9.5A.png){ width=200px }

5. zīm.


# <lo-sample/> LV.NOL.2000.10.1

Dots, ka $A$ un $B$ ir trīsciparu naturāli skaitļi, pie tam $A$ simtu cipars sakrīt ar $B$ vienu ciparu. Zināms arī, ka $A-B=297$ un $B$ ciparu summa ir $23$. Atrast $A$ un $B$.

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

Apzīmējam $A=\overline{xyz}=100x+10y+z$, tad $B=\overline{ztx}=100z+10t+x$. Iegūstam vienādojumus

$$
99(x-z)+10(y-t)=297 \tag{1}
$$

$$
z+t+x=23 \tag{2}
$$

Ievērojam, ka $|y-t|\le 9$, tāpēc $|10(y-t)|\le 90$.

Tā kā $99\cdot 2=198$ un $99\cdot 4=396$, no $(1)$ seko $x-z=3$; tad $y-t=0$ un $y=t$. No $(2)$ iegūstam $2z+3+t=23$ un $t=20-2z$.

Tā kā $t$ ir cipars, tad $z\ge 6$; tā kā $x=z+3$ ir cipars, tad $z\le 6$. Tāpēc $z=6$, $x=9$, $y=t=8$ un $A=986$, $B=689$.


# <lo-sample/> LV.NOL.2000.10.2

Kvadrāts sastāv no $3\cdot 3$ rūtiņām. Katrā rūtiņā jāieraksta pa naturālam skaitlim, kas nepārsniedz $n$ (visiem skaitļiem jābūt dažādiem) tā, lai no katriem diviem skaitļiem, kas ierakstīti rūtiņās ar kopīgu malu, viens dalītos ar otru.

Vai to var izdarīt, ja

**(A)** $n=15$,

**(B)** $n=13$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** jā, var. Skat., piem., 6.zīm.

![](LV.NOL.2000.10.2A.png){ width=100px }

6. zīm.

![](LV.NOL.2000.10.2B.png){ width=100px }

7. zīm.

**(B)** nē, nevar. Pieņemsim no pretējā, ka to izdevies izdarīt. Katram tabulā ierakstītam skaitlim ir vismaz divi kaimiņi. Tā kā $13$; $11$; $7$ var atrasties blakus tikai ar $1$, tad šo skaitļu tabulā nav. Ja tabulā būtu $5$, tad tas atrastos stūrī ar kaimiņiem $1$ un $10$; bet tad skaitlim $10$ abas pārējās blakus rūtiņas vienlaicīgi aizpildīt nevar, jo izmantojams tikai skaitlis $2$ (skat. 7.zīm.). Tātad arī skaitļa $5$ tabulā nav, un tā aizpildīta ar skaitļiem $1$; $2$; $3$; $4$; $6$; $8$; $9$; $10$; $12$.

Tagad $9$ var atrasties blakus tikai ar $1$ un $3$, $10$ - tikai ar $1$ un $2$. Iegūstam 8.zīm. attēloto ainu.

![](LV.NOL.2000.10.2C.png){ width=100px }

8. zīm.

Skaidrs, ka skaitļiem $6$ un $12$ jāatrodas rūtiņās $x$ un $y$. Abos gadījumos rūtiņā $z$ nevar ierakstīt ne $4$, ne $8$ - pretruna.


# <lo-sample/> LV.NOL.2000.10.3

Izliektā piecstūrī $ABCDE$ katra diagonāle paralēla kādai malai. Bez tam $AB=BC=CD$. Pierādīt, ka visas piecstūra malas ir vienādas savā starpā.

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

No $BC=CD$ seko $\angle CBD=\angle CDB=\alpha$. $\triangle BCD$ un $\triangle AFE$ ir ar atbilstoši paralēlām malām, tātad līdzīgi; tāpēc arī $\angle FAE=\angle FEA=\alpha$. No iekšējo šķērsleņķu īpašībām $\angle DBE=\angle BDA=\alpha$. Tāpēc $\triangle BFD$ un $\triangle AFE$ ir vienādsānu, no kurienes seko $BE=AD$.

Trapeces $ABDE$ diagonāles ir vienādas, tātad tā ir vienādsānu. Tāpēc $DE=AB$. Līdzīgi pierāda, ka $AE=BC$.

![](LV.NOL.2000.10.3A.png){ width=150px }

9. zīm.


# <lo-sample/> LV.NOL.2000.10.4

**Ieliektā** četrstūrī $ABCD$ leņķu $A$, $B$ un $D$ lielumi ir $45^{\circ}$. Pierādīt, ka $ABCD$ malu viduspunkti ir taisnstūra virsotnes.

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

Ievērosim, ka četrstūra $ABCD$ atvērtā leņķa $C$ lielums ir $360^{\circ}-3\cdot45^{\circ}=225^{\circ}$. Atrodam taisņu $BC$ un $DC$ krustpunktus $N$ un $M$ atbilstoši ar malām $AD$ un $AB$. Tad $\angle MCB=\angle C-180^{\circ}=45^{\circ}$ un $\angle NCD=\angle C-180^{\circ}=45^{\circ}$. Tad no $\triangle BMC$ un $\triangle CND$ iekšējo leņķu summām seko, ka $DM\perp AB$, $BN\perp AD$. Tāpēc $C$ ir $\triangle ABD$ augstumu krustpunkts. Tāpēc, ja $AC$ pagarina līdz krustpunktam $K$ ar $BD$, iegūstam, ka $AK\perp BD$ (skat. 10. zīm.).

![](LV.NOL.2000.10.4A.png){ width=250px }

10. zīm.

![](LV.NOL.2000.10.4B.png){ width=250px }

11. zīm.

Pieņemsim, ka $X$, $Y$, $Z$, $T$ ir attiecīgi $AB$, $BC$, $CD$ un $DA$ viduspunkti (skat. 11. zīm.).

No viduslīniju īpašībām seko, ka $XY\parallel AC\parallel TZ$ un $YZ\parallel BD\parallel XT$, tāpēc $XYZT$ ir paralelograms; tā kā $AC\perp BD$, tad tas ir taisnstūris.

Piezīme: patiesībā var pierādīt pat vairāk - ka $XYZT$ ir kvadrāts.


# <lo-sample/> LV.NOL.2000.10.5

No pirmajiem $20$ naturālajiem skaitļiem izvēlēti $10$ skaitļi tā, ka to summa ir $105$, bet nekādu divu izvēlēto skaitļu summa nav $21$. Aprēķināt visu izvēlēto skaitļu kvadrātu summu.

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

Apzīmēsim izvēlētos skaitļus ar $x_1$, $x_2$, ..., $x_{10}$, bet neizvēlētos - ar $y_1$, $y_2$, ..., $y_{10}$. Ievērosim, ka $1+2+\ldots+20=(20+1)\cdot10=210=2\cdot105$, tāpēc

$$x_1+\ldots+x_{10}=y_1+y_2+\ldots+y_{10}.$$

Saskaņā ar “nosacījumu par $21$” skaitļi $21-x_1$, $21-x_2$, ..., $21-x_{10}$ ir tie paši skaitļi $y_1$, $y_2$, ..., $y_{10}$, varbūt citā kārtībā.

Tāpēc arī $21-y_1$, $21-y_2$, ..., $21-y_{10}$ ir tie paši skaitļi $x_1$, $x_2$, ..., $x_{10}$, tikai varbūt citā kārtībā.

Tāpēc

$$x_1^2+\ldots+x_{10}^2=(21-y_1)^2+\ldots+(21-y_{10})^2=$$

$$=10\cdot 21^2-2\cdot 21\cdot(y_1+\ldots+y_{10})+(y_1^2+\ldots+y_{10}^2)=$$

$$=10\cdot 21^2-2\cdot 21\cdot 105+(y_1^2+\ldots+y_{10}^2)=y_1^2+\ldots+y_{10}^2$$

Tāpēc izvēlēto skaitļu kvadrātu summa ir $\frac{1}{2}(1^2+2^2+\ldots+20^2)=1435$.


# <lo-sample/> LV.NOL.2000.11.1

Ar $[a]$ apzīmējam lielāko veselo skaitli, kas nepārsniedz $a$. Piemēram, $[4,8]=4$; $[5]=5$. Atrisināt pozitīvos skaitļos vienādojumu

$$x\cdot [x\cdot [x]]=41$$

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.11.2

Kvadrāts sastāv no $3\times 3$ vienādām kvadrātiskām rūtiņām (skat. 1. zīm.). Kas lielāks: $\angle MNK$ vai $\angle ABC$?

![](LV.NOL.2000.11.2.png){ width=150px }

1. zīm.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.11.3

Četrstūris $ABCD$ ievilkts riņķa līnijā; $AB$ ir tās diametrs. Diagonāles $AC$ un $BD$ krustojas punktā $S$. Uz $AB$ ņemts tāds punkts $M$, ka $SM\perp AB$. Pierādīt, ka $\angle DMS = \angle CMS$.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.11.4

Naturāls skaitlis $n$, kas nedalās ar $4$, vienāds ar savu četru mazāko naturālo dalītāju kvadrātu summu.

**(A)** pierādīt, ka $n$ noteikti ir pāra skaitlis,

**(B)** atrast vienu tādu skaitli $n$,

**(C)** pierādīt, ka citu tādu $n$ nav.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.11.5

Kvadrāts sastāv no $n\times n$ vienādām kvadrātiskām rūtiņām, kur $n\ge 2$. Kādu lielāko daudzumu rūtiņu centru var atzīmēt, lai nebūtu tāda paralelograma, kam visas virsotnes atzīmētas?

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.12.1

Skaitļu virknē pirmais un otrais loceklis abi ir $1$, bet katrs nākošais vienāds ar abu iepriekšējo summu. Vai ar $5$ dalās šīs virknes

**(A)** $21$-ais,

**(B)** $2000$-ais loceklis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.12.2

Trijstūra malu garumi ir $a$, $b$ un $c$, bet malu pretleņķu lielumi ir atbilstoši $\alpha$, $\beta$ un $\gamma$. Pierādīt, ka
$$
\left(\frac{b}{c}+\frac{c}{b}\right)\cos\alpha+\left(\frac{c}{a}+\frac{a}{c}\right)\cos\beta+\left(\frac{a}{b}+\frac{b}{a}\right)\cos\gamma=3.
$$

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.12.3

Kubs ar šķautnes garumu $3$ sastāv no $27$ kubiņiem ar šķautnes garumu $1$. Caur lielā kuba centru perpendikulāri vienai no tā diagonālēm novilkta plakne. Cik mazos kubiņus tā šķeļ?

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.12.4

Atrisināt vienādojumu

**(A)** $4x(2x^2-1)=1,$

**(B)** $8x(2x^2-1)(8x^4-8x^2+1)=1.$

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.2000.12.5

Pa apli novietotas $2000$ konfektes. Divi spēlētāji pārmaiņus apēd pa trim patvaļīgām konfektēm, kamēr aplī paliek $2$ konfektes.

Ja tās spēles sākumā atradās blakus, uzvar otrais spēlētājs; ja tās spēles sākumā neatradās blakus, uzvar pirmais spēlētājs.

Kas uzvar, pareizi spēlējot?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<!-- TODO: atrisinājums nav atrasts -->
