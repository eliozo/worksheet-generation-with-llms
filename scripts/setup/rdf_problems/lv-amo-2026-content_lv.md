# <lo-sample/> LV.AMO.2026.5.1

Skaitli sauksim par *jauku*, ja tam vienlaicīgi izpildās četras īpašības:

- skaitļa pieraksts sākas ar $26$;
- skaitļa pieraksts beidzas ar $26$;
- skaitļa ciparu summa ir $26$;
- skaitlis dalās ar $26$ bez atlikuma.

Vai var atrast *jauku* skaitli, kuram ir tieši:

**(A)** $26$ cipari;

**(B)** $2026$ cipari?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, var. Der, piemēram, $26104\underbrace{000\ldots00}_{16\text{ reizes}}10426$.

**(B)** Jā, var. Der, piemēram, $26104\underbrace{000\ldots00}_{2016\text{ reizes}}10426$.

*Piezīme:* Lai atrastu šos skaitļus, jāievēro, ka tie noteikti saturēs $26$ sākumā un beigās, tātad pārējo ciparu summai jābūt $26-2\cdot(2+6)=10$ un jāizpildās dalāmībai. Visvieglāk prasīto iegūt ar skaitļa $26$ daudzkārtņiem un attiecīgo nuļļu skaitu pa vidu. Piedāvātajā konstrukcijā, dalot ar $26$, tiks iegūts skaitlis formā $1004000\ldots000401$.


# <lo-sample/> LV.AMO.2026.5.2

Doti četri pēc izskata vienādi akmeņi, bet ar dažādu masu, un sviras svari bez atsvariem. Parādi, kā atrast visvieglāko un vissmagāko akmeni ar četrām svēršanām!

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

Vispirms nosver jebkurus divus akmeņus, pa vienam uz katra svaru kausa. Pēc tam nosver atlikušos divus akmeņus, katru uz sava svaru kausa. Trešajā svēršanā salīdzina abus smagākos akmeņus no pirmajām divām svēršanām. Smagākais akmens no trešās svēršanas ir vissmagākais akmens. Ceturtajā svēršanā salīdzina abus vieglākos akmeņus no pirmajām divām svēršanām un vieglākais no tiem ir visvieglākais akmens.


# <lo-sample/> LV.AMO.2026.5.3

Sadalīt $1.$ att. figūru trīs sešstūros (ne obligāti vienādos) tā, lai no tiem var salikt $5 \cdot 5$ kvadrātu! Griezuma līnijas drīkst iet tikai pa rūtiņu līnijām, figūras drīkst pagriezt vai apmest otrādi, bet tās nedrīkst pārklāties.

![](LV.AMO.2026.5.3.png){ width=200px }

$1.$ att.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Sešstūri var sadalīt, piemēram, kā redzams $2.$ att., lai iegūtu $3.$ att. redzamo kvadrātu.

![](LV.AMO.2026.5.3A.png){ width=200px }

$2.$ att.

![](LV.AMO.2026.5.3B.png){ width=150px }

$3.$ att.


# <lo-sample/> LV.AMO.2026.5.4

Kristīnes dzimšanas diena $2025.$ gadā bija svētdienā. Kurā nedēļas dienā tā būs $2026.$ gadā?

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

Tā kā $2025.$ un $2026.$ gads ir īsie ($365$ dienu) gadi, tad starp šīm Kristīnes dzimšanas dienām būs $365$ dienas jeb $365 : 7 = 52$ pilnas nedēļas un $1$ diena. Līdz ar to, tas pats datums $2026.$ gadā būs vienu dienu ”vēlāk” nekā $2025.$ gadā, tātad pirmdienā.


# <lo-sample/> LV.AMO.2026.5.5

Trīs sivēntiņi Lenijs, Karls un Homērs pamanīja, ka kāds ir apēdis cepumu, kas bija cepumu traukā. Zināms, ka tieši viens no sivēntiņiem apēda cepumu un tikai viņš iztaujāšanas laikā melo. Sivēntiņi iztaujāšanā atbild šādi:

- Karls: ”Lenijs apēda cepumu.”
- Lenijs: ”Homērs apēda cepumu.”
- Homērs: ”Karls neapēda cepumu.”

Kurš sivēntiņš apēda cepumu?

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

Pieņemsim, ka Karls apēda cepumu. Tad viņš melo, bet pārējie runā patiesību. Tādā gadījumā Homērs runā patiesību, bet viņš saka, ka Karls neapēda cepumu, kas nevar tā būt. Ja Homērs apēstu cepumu, tad Homērs melotu, kas nozīmē, ka Karls tomēr apēda cepumu, bet nevar būt, ka gan Karls, gan Homērs apēda cepumu. Atliek pārbaudīt versiju, ka Lenijs apēda cepumu. Tad Lenija teiktais, ka Homērs apēda cepumu, ir meli, kas tā arī ir. Karla un Homēra teiktais ir taisnība, tātad šis gadījums der un Lenijs apēda cepumu.


# <lo-sample/> LV.AMO.2026.6.1

Vieglatlētikas sacensībām tika pieteikti $50$ skolēni, tomēr sacensību dienā ieradās mazāk skolēnu. Zināms, ka tāllēkšanā piedalījās tieši $\frac{1}{3}$ no visiem atnākušajiem skolēniem, $800\ \mathrm{m}$ skrējienā piedalījās tieši $\frac{1}{2}$ no visiem atnākušajiem skolēniem un tieši $\frac{1}{7}$ no visiem atnākušajiem skolēniem tika apbalvoti ar medaļām. Cik skolēnu ieradās uz sacensībām?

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

Tā kā cilvēku skaits ir vesels skaitlis un ir zināms, ka $\frac{1}{3}$ visu atnākušo dalībnieku piedalījās tāllēkšanā, tad zināms, ka dalībnieku skaitam jādalās ar $3$. Analogi noskaidrojam, ka atnākušo dalībnieku skaitam jādalās arī ar $2$ un $7$. Vienīgais tāds skaitlis, kas dalās ar $2$, $3$ un $7$, un ir mazāks par $50$, ir $42$. Tātad uz sacensībām ieradās $42$ dalībnieki.


# <lo-sample/> LV.AMO.2026.6.2

Skaitli sauksim par *skaistu*, ja tam vienlaicīgi izpildās šādas četras īpašības:

- skaitļa pieraksts sākas ar $2026$;
- skaitļa pieraksts beidzas ar $2026$;
- skaitļa ciparu summa ir $2026$;
- skaitlis dalās ar $2026$ bez atlikuma.

**(A)** Atrast vienu *skaistu* skaitli!

**(B)** Vai var atrast piecus dažādus *skaistus* skaitļus?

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

**(A)** $2026\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026$.

**(B)** Jā, var.

$$2026\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026,$$

$$20260\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026,$$

$$202600\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026,$$

$$2026000\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026,$$

$$20260000\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026.$$

*Piezīme:* Patiesībā var atrast bezgalīgi daudz *skaistu* skaitļu. Konstrukcijai noderēs fakts, ka skaitlis, kas veidots, saliekot kopā vairākus $2026$-niekus, dalīsies ar $2026$ ($20262026\ldots2026:2026=10001000\ldots10001$). Dalāmība saglabāsies arī, ja skaitli veidos $2026$ daudzkārtņi, kā arī, ja starp šiem daudzkārtņiem tiks ievietots patvaļīgs nuļļu skaits. Ievērosim, ka $8\cdot2026=16208$ un $2026=2\cdot(2+0+2+6)+118\cdot(1+6+2+0+8)$, tātad skaitlis $2026\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026$ ir *skaists* un der kā atbilde **(A)** gadījumam. **(B)** der, piemēram, jebkurš skaitlis formā $2026\underbrace{000\ldots00}_{n\ \text{reizes}}\underbrace{16208\ldots16208}_{118\ \text{reizes}}2026$.


# <lo-sample/> LV.AMO.2026.6.3

Dotas sešas pēc izskata vienādas monētas. Četras no tām ir īstas, bet divas ir viltotas. Abas viltotās ir vieglākas nekā īstās, un viltoto masas ir atšķirīgas. Parādi, kā ar trim svēršanām uz sviras svariem bez atsvariem atrast abas viltotās monētas!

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

Apzīmēsim monētu svarus ar $a_1,\ldots,a_6$. Pirmajā svēršanā salīdzinām $a_1$ un $a_2$.

*1. gadījums.* $a_1=a_2$. Tad monētas $1$ un $2$ ir īstas. Salīdzinām monētas $a_3$ un $a_4$. Ja $a_3=a_4$, viltotās monētas ir $a_5$ un $a_6$. Ja $a_3<a_4$, viena no viltotajām monētām ir $a_3$, bet otra atrodas starp $a_4$, $a_5$ un $a_6$ (to atrod, salīdzinot $a_4$ un $a_5$). Gadījums $a_3>a_4$ ir analogs.

*2. gadījums.* $a_1<a_2$. Monēta $a_1$ ir viltota. Otro viltoto monētu atrod, salīdzinot monētas $a_2$ un $a_3$ un monētas $a_4$ un $a_5$ (ja vienā no svēršanām iegūta nevienādība — viltotā ir vieglākā monēta, bet citādi viltotā monēta ir $a_6$).

Gadījums $a_1>a_2$ ir analoģisks *2. gadījumam*.


# <lo-sample/> LV.AMO.2026.6.4

Kāds mazākais rūtiņu skaits jāiekrāso, lai nevarētu izgriezt nevienu 2.att. redzamo figūru (tā var būt arī pagriezta vai apmesta otrādi), kurai visas rūtiņas ir neiekrāsotas?

**(A)** $4 \cdot 4$ rūtiņu kvadrātā.

**(B)** $5 \cdot 5$ rūtiņu kvadrātā.

![](LV.AMO.2026.6.4.png){ width=80px }

2. att.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Mazākais iekrāsojamo rūtiņu skaits ir $2$. Tā kā $4 \cdot 4$ kvadrātā var ietilpt divas dotās figūras, kas nepārklājas (skat. 5. att.), ar vienu iekrāsotu rūtiņu nepietiks. Derīga konstrukcija redzama 6. att., kur viegli pārliecināties, ka 2.att. figūru izgriezt nav iespējams.

![](LV.AMO.2026.6.4A.png){ width=150px }

5. att.

![](LV.AMO.2026.6.4B.png){ width=150px }

6. att.

**(B)** Mazākais iekrāsojamo rūtiņu skaits ir $4$. Lai pierādītu, ka ar trim nepietiek, apskatīsim septiņas 2.att. figūras, kas attēlotas 7. att. Kā redzams, katrā rūtiņā ietilpst ne vairāk kā divas 2.att. figūras, tātad ar trim iekrāsotām rūtiņām par nederīgām var padarīt ne vairāk kā $2 \cdot 3 = 6$ no tām, līdz ar to noteikti paliks vismaz viena, ko joprojām varēs izgriezt. Derīga konstrukcija redzama 8. att., kur viegli pārliecināties, ka 2.att. figūru izgriezt nav iespējams.

![](LV.AMO.2026.6.4C.png){ width=150px }

7. att.

![](LV.AMO.2026.6.4D.png){ width=150px }

8. att.


# <lo-sample/> LV.AMO.2026.6.5

Latvijas komanda, Lietuvas komanda un Igaunijas komanda sacentās par kausu kādās sacensībās. Tieši vienas valsts komanda uzvarēja un saņēma kausu. Par to tika publicēti trīs ziņu virsraksti, bet zināms, ka tikai viens no tiem ir patiess:

1. ”Lietuvas komanda ieguva kausu.”
2. ”Latvijas vai Igaunijas komanda ieguva kausu.”
3. ”Lietuvas vai Igaunijas komanda ieguva kausu.”

Kuras valsts komanda ieguva kausu?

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

Pieņemsim, ka pirmais virsraksts ir patiess. Tādā gadījumā arī trešais ziņu virsraksts ir patiess, bet tā nevar būt. Aplūkojam gadījumu, kad trešais ziņu virsraksts ir patiess. Tad patiess ir arī vai nu pirmais virsraksts (ja uzvarēja Lietuva), vai otrais (ja uzvarēja Igaunija). Jebkurā gadījumā iegūta pretruna, jo patiess ir tikai viens no ziņu virsrakstiem. Tātad patiess ir otrais ziņu virsraksts un uzvarēja Latvija vai Igaunija. Ja tā būtu Igaunija, tad arī trešais ziņu virsraksts būtu patiess, tātad uzvarējusi ir Latvija.

## Atrisinājums-2

Aplūkosim gadījumu, kad kausu iegūst Lietuva. Tādā gadījumā pareizi ir gan $1$., gan $3$. ziņu virsraksts, bet tā nevar būt. Ja pieņemam, ka Igaunija iegūst kausu, tad patiesi ir gan $2$., gan $3$. virsraksts, bet tikai vienam no tiem jābūt patiesam. Ja pieņemam, ka uzvarēja Latvija, tad patiess ir tikai $2$. ziņu virsraksts, tātad tā ir vienīgā derīgā iespēja.


# <lo-sample/> LV.AMO.2026.7.1

Pirmdien desmitnieku matemātikā saņēma pieci klases skolēni, otrdien – astoņi, trešdien – seši, ceturtdien – četri, piektdien – deviņi. Neviens skolēns nesaņēma desmitnieku divas dienas pēc kārtas. Kāds ir mazākais iespējamais skolēnu skaits klasē?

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

Mazākais iespējamais skolēnu skaits klasē ir $14$. Otrdien un trešdien desmitniekus saņēma dažādi skolēni, tātad kopā ir vismaz $8+6=14$ skolēnu. Pierādīsim, ka ar $14$ pietiek. Sanumurēsim skolēnus no $1$ līdz $14$. Tad prasītais izpildās, ja pirmdien desmitnieku saņēma skolēni ar numuriem $10-14$, otrdien skolēni ar numuriem $1-8$, trešdien skolēni ar numuriem $9-14$, ceturtdien skolēni ar numuriem $1-4$, bet piektdien skolēni ar numuriem $6-14$.


# <lo-sample/> LV.AMO.2026.7.2

Dotas astoņas pēc izskata vienādas monētas, starp kurām var būt viena viltota (vieglāka), bet var arī nebūt neviena viltota monēta. Kā ar divām svēršanām uz sviras svariem bez atsvariem atrast viltoto monētu, vai pārliecināties, ka tādas nav?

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

Pirmajā svēršanā uzliksim uz katra svaru kausa jebkuras trīs monētas un atlikušās divas monētas noliksim malā. Iespējami vairāki gadījumi:

* Ja viens kauss vieglāks, viltotā ir starp tām $3$ monētām. Tad otrajā svēršanā nosveram jebkuras divas no šī kausa monētām, vienu atliekot malā. Ja svari ir līdzsvarā, tad viltotā monēta ir malā esošā trešā monēta. Ja viens no kausiem ir vieglāks, tad tajā ir viltotā monēta.
* Ja pirmajā svēršanā ir līdzsvars, šīs $6$ monētas ir īstas. Otrajā svēršanā salīdzinām abas atliktās monētas. Ja viena ir vieglāka, tā ir viltotā. Ja ir līdzsvars, viltotās monētas nav.


# <lo-sample/> LV.AMO.2026.7.3

Dārzniekam ir taisnstūra formas dārzs, kura perimetrs ir $28m$ un laukums ir mazāks nekā $49m^2$. Viss dārzs sadalīts četrās kvadrāta formas dobēs, ne obligāti vienādās. Katras puķu dobes malas garums metros ir naturāls skaitlis. Puķu dobes dārzā ietilpst tieši – bez atstarpēm vai pārklāšanās. Kādi var būt dārza malu garumi?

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

Tā kā perimetrs ir $28$ metri un malu garumi ir veseli skaitļi, tad iespējamie dārza izmēri ir $1 \cdot 13$, $2 \cdot 12$, $3 \cdot 11$, $4 \cdot 10$, $5 \cdot 9$, $6 \cdot 8$ vai $7 \cdot 7$. Gadījumā $1 \cdot 13$, dobju malas garums var būt tikai $1m$, bet četri šādi kvadrāti noklās tikai $4m^2$. Gadījumā $2 \cdot 12$ četras puķu dobes aizņem maksimums $2^2 \cdot 4=16m^2<24m^2$. Gadījumā $3 \cdot 11$ dārza laukums ir $33m^2$, bet derīgās dobes ir ar laukumiem $1$, $4$, $9m^2$, un nevienā to kombinācijā no četrām dobēm nav iespējams summā dabūt $33m^2$. Ja dārzs ir ar izmēru $5 \cdot 9$, tad $45$ var dabūt tikai kā $16+16+9+4$, bet tas nav iespējams, jo kvadrāts $4 \cdot 4$ atstātu kādā no pusēm $1$ metru platu joslu, kurā nevar ietilpt neviena cita dobe. Variantā $7 \cdot 7$ summu ir iespējams dabūt divos veidos: $1+16+16+16=49$ un $4+4+16+25$, bet arī te analogi $5 \cdot 9$ variantam nav iespējams dobes izvietot. Izmēri $6 \cdot 8$ un $4 \cdot 10$ der (skat. $9.$ att.)

![](LV.AMO.2026.7.3A.png){ width=350px }

$9.$ att.


# <lo-sample/> LV.AMO.2026.7.4

Atrast visus tādus pirmskaitļus $p$, kam $p+10$ un $p+20$ arī ir pirmskaitļi!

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

Tāds ir tikai $p=3$. Aplūkosim gadījumu, kad $p>3$. Tad $p$ dod atlikumu $1$ vai $2$, dalot ar $3$, jo $p$ ir pirmskaitlis. Ievērosim, ka $10$ dod atlikumu $1$, dalot ar $3$, bet $20$ dod atlikumu $2$, dalot ar $3$. Tātad vai nu $p+10$ vai $p+20$ dalās ar $3$ un nebūs pirmskaitlis. Gadījumā, kad $p$ dalās ar $3$, tas var būt pirmskaitlis tikai, ja $p=3$. Tādā gadījumā šie skaitļi ir $3$, $13$ un $23$ un tā ir vienīgā iespējamā $p$ vērtība, kam izpildās prasītais.


# <lo-sample/> LV.AMO.2026.7.5

Maisā ir $100$ konfektes. Milana un Kristīne izdara gājienus pēc kārtas un katrā gājienā var paņemt $1$, $2$, $3$, $4$ vai $5$ konfektes; katrā gājienā var ņemt atšķirīgu konfekšu skaitu. Pirmo gājienu veic Milana, pēc tam gājienus izpilda pamīšus. Uzvar tā meitene, kura paņem pēdējo konfekti. Kura meitene vienmēr var uzvarēt?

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

Milana vienmēr var uzvarēt. Ar pirmo gājienu viņa paņem $4$ konfektes, un paliek $96$, kas dalās ar $6$. Tālāk, ja Kristīne paņem $n$ konfektes, Milana paņem $6-n$. Tā pēc katra Milanas gājiena konfekšu skaits dalās ar $6$, un pēdējo konfekti paņem viņa.


# <lo-sample/> LV.AMO.2026.8.1

Milana uzrakstīja divciparu skaitli, kura cipari ir dažādi. Kristīne tam pieskaitīja abus tā ciparus un ieguva divciparu skaitli, kuru veido sākotnējā skaitļa cipari, tikai pretējā secībā. Atrast visus variantus, kādu skaitli varēja uzrakstīt Milana, un pamatot, ka citu nav!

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

Der tikai $45$ ($45+4+5=54$). Ja Milanas skaitlī desmitu cipars ir $a$, bet vienu cipars ir $b$, tad $10a+b+a+b=10b+a$, jeb $10a=8b$. Tad $5a=4b$. Tātad $b$ dalās ar $5$. Ja $b=0$, tad arī $a=0$, kas neder, jo skaitlis nevar sākties ar nulli, tāpēc $b=5$ un $a=4$. Tātad $45$ ir vienīgā atbilde.


# <lo-sample/> LV.AMO.2026.8.2

Dotās sešas pēc izskata vienādas monētas, no kurām divas ir viltotas (viltotās monētas masa ir par $0{,}1$ g lielāka nekā īstās monētas masa), un sviras svari bez atsvariem. Šie svari nav ļoti jutīgi un reaģē uz masu starpību, kas nav mazāka kā $0{,}2$ g, tas ir, tie nosveras uz smagākā kausa pusi tikai tad, ja kausu masu starpība ir vismaz $0{,}2$ g. Ja masu starpība ir mazāka nekā $0{,}2$ g, tad tie paliek līdzsvarā. Kā ar četrām svēršanām atrast abas viltotās monētas?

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

Sanumurēsim monētas ar skaitļiem no $1$ līdz $6$. Pierakstīsim katrā svēršanā, kuras pret kurām monētām svēram.

Pirmā svēršana: $1,2,3$ — $4,5,6$, otrā: $1,2,4$ — $3,5,6$. Ja kādā svēršanā līdzsvars tika izjaukts, tad uz kausa, kas smagāks, divas no trim monētām ir viltotas, uz otra kausa visas monētas ir īstas. Pierādīsim, ka šajā gadījumā viltotās monētas izdalīšanai pietiek ar vēl divām svēršanām. Pieņemsim, ka viltotās monētas atrodas, piemēram, starp monētām $1,2,3$. No tām var izveidot trīs pārus: $(1,2)$; $(2,3)$; $(1,3)$. Salīdzinām pārus $(1,2)$ un $(1,3)$ ar īsto monētu pāri $(4,5)$. Pāris, kas smagāks, ir «viltotais». Ja abos gadījumos ir līdzsvars, tad viltotās monētas ir $2$ un $3$.

Ja pirmajās divās svēršanās (trijnieku) līdzsvars nevienu reizi netika izjaukts, tad abas «viltotās» monētas abās svēršanās atradās uz dažādiem svaru kausiem. Tātad «viltotās» var būt tikai $5$ pāri: $(1,5)$; $(1,6)$; $(2,5)$; $(2,6)$; $(3,4)$. Salīdzinām pāra $(1,5)$ svaru ar pāra $(2,6)$ svaru, bet pēc tam pāra $(1,6)$ svaru ar $(2,5)$ svaru. Ja viens no šiem pāriem smagāks, tas ir «viltotais»; ja abos gadījumos ir līdzsvars, viltotās monētas ir $3$ un $4$.


# <lo-sample/> LV.AMO.2026.8.3

Punkti $A$, $B$ un $C$ atrodas uz vienas taisnes tā, ka $CA = AB$. Kvadrāts $ABDE$ un vienādmalu trijstūris $CFA$ ir konstruēti vienā pusplaknē attiecībā pret taisni $CB$. Aprēķināt šauro leņķi starp taisnēm $CE$ un $BF$.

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

Apzīmēsim ar $M$ nogriežņu $CE$ un $BF$ krustpunktu (skat. $10.$ att.). Tad meklētais

![](LV.AMO.2026.8.3A.png){ width=300px }

$10.$ att.

leņķis $\angle EMB$ ir trijstūra $CMB$ ārējais leņķis un ir vienāds ar leņķu $\angle MCB$ un $\angle MBC$ summu. Bet no vienādsānu taisnleņķa trijstūra $CAE$ iegūstam, ka $\angle MCB=45^{\circ}$, savukārt vienādsānu trijstūra $FAB$ ārējais leņķis $\angle FAC=60^{\circ}$, tāpēc iegūstam, ka pamata pieleņķi $\angle MBC=\angle AFB=\frac{1}{2}\cdot 60^{\circ}=30^{\circ}$. Tādējādi $\angle EMB=45^{\circ}+30^{\circ}=75^{\circ}$.


# <lo-sample/> LV.AMO.2026.8.4

Naturālu skaitli sauksim par *smieklīgu*, ja to var uzrakstīt formā $6x + 7y$, kur $x$ un $y$ ir nenegatīvi veseli skaitļi (piemēram, skaitlis $20$ ir *smieklīgs*, jo $20 = 6 \cdot 1 + 7 \cdot 2$). Atrast lielāko naturālo skaiti, kurš nav *smieklīgs*!

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Lielākais naturālais skaitlis, kas nav *smieklīgs*, ir $29$. Tabulā apkopotas visas iespējamās $6x+7y$ vērtības, kas nepārsniedz $29$ ($x$ vērtības horizontāli un $y$ vērtības vertikāli):

![](LV.AMO.2026.8.4A.png){ width=200px }

$29$ tiešām nav *smieklīgs*, tātad atliek pierādīt, ka visi skaitļi, kas lielāki par $29$, ir *smieklīgi*. Ievērosim, ka $30=6 \cdot 5+7 \cdot 0$, $31=6 \cdot 4+7 \cdot 1$, $32=6 \cdot 3+7 \cdot 2$, $33=6 \cdot 2+7 \cdot 3$, $34=6 \cdot 1+7 \cdot 4$, $35=6 \cdot 0+7 \cdot 5$ un, tā kā šie skaitļi aptver visus atlikumus, dalot ar $6$, visus lielākus skaitļus varēs iegūt, kādam no šiem pieskaitot attiecīgu sešinieku skaitu.


# <lo-sample/> LV.AMO.2026.8.5

Doti $67$ kvadrātiņi ar izmēriem $1 \times 1$ vai $2 \times 2$, no katra veida vismaz viens kvadrātiņš. Zināms, ka no tiem var salikt kvadrātu ar laukumu $S$ (kvadrāts ir noklāts pilnībā un mazie kvadrātiņi nepārklājas). Kāda ir mazākā iespējamā $S$ vērtība?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaidrs, ka $S \geq 67 \cdot 1=67$, jo būs izmantoti $67$ kvadrāti, kuru laukumi ir vismaz $1 \cdot 1=1$. Pieņemsim, ka izmantoti $x$ kvadrāti ar laukumu $2 \cdot 2=4$ un attiecīgi $67-x$ kvadrāti ar laukumu $1$. Mazākais kvadrāts, kas nav mazāks par $67$, ir $81$, bet tādā gadījumā $4x+(67-x)=81 \Longrightarrow 3x=14 \Longrightarrow x=\frac{14}{3}$, kas nav derīgs kvadrātu skaits, tātad $S=81$ nevar iegūt. Nākamais mazākais kvadrāts ir $100$, un tad gan $4x+(67-x)=100 \Longrightarrow 3x=33 \Longrightarrow x=11$, tātad, lai iegūtu vismazāko $S$, jāņem $x=11$ kvadrātiņi ar malām $2 \cdot 2$ un $67-x=67-11=56$ kvadrātiņi ar malām $1 \cdot 1$. To iespējams panākt, piemēram, šādi:

![](LV.AMO.2026.8.5A.png){ width=300px }


# <lo-sample/> LV.AMO.2026.9.1

Noskaidrot, vai ir patiess apgalvojums: ja $a$ un $b$ ir naturāli skaitļi un $a^5$ dalās ar $b^2$, tad $a^2$ dalās ar $b$.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nav taisnība. Pietiek ar vienu pretpiemēru: $a = 4$, $b = 32$. Tad $a^5 = 4^5 = 1024 = 32^2 = b^2$, tātad $a^2$ jādalās ar $b$. Taču $a^2 = 16$ nedalās ar $b = 32$.


# <lo-sample/> LV.AMO.2026.9.2

Dotas piecas pēc izskata vienādas monētas. Trīs no tām ir īstas un katras īstās monētas masa ir $10$ grami. Divas monētas ir viltotas: vienas masa ir $9$ grami, bet otras masa ir $11$ grami. Ar trim svēršanām uz sviras svariem bez atsvariem atrodi abas viltotās monētas un noskaidrojiet, kura no tām ir smagāka!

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

Pirmajā svēršanā nosveram divas monētas katrā kausā. Ja svari nostājas līdzsvarā, tad viltotās monētas abas ir vienā kausā. Tad izvēlamies viena kausa saturu un salīdzinām abas monētas. Ja kausi sasveras, esam atraduši meklēto. Ja kausi ir līdzsvarā, tad atkārtojam svēršanu ar otrām divām monētām no pirmās svēršanas un atrodam smagāko.

Ja pirmajā svēršanā svari sasveras, tad iespējams, ka smagākajā kausā ir smagākā monēta, vai vieglākajā kausā ir vieglākā monēta, vai abas situācijas reizē. Izvēlamies monētas no smagākā kausa un salīdzinām tās savā starpā. Ja panākts līdzsvars, tad abas monētas ir vienādas, tātad, īstas. Tas nozīmē, ka smagākā monēta nebija uz svariem un ir malā esošā. Ja svari sasveras, tad esam atraduši smagāko monētu.


# <lo-sample/> LV.AMO.2026.9.3

Punkti $M$ un $N$ ir attiecīgi taisnstūra $ABCD$ malu $AB$ un $BC$ viduspunkti, bet punkts $P$ ir nogriežņu $CM$ un $AN$ krustpunkts. Zināms, ka $\angle NPC = 30^{\circ}$. Aprēķināt leņķi $\angle MDN$.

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

![](LV.AMO.2026.9.3A.png){ width=350px }

11. att.

Tā kā taisnstūra pretējās malas pa pāriem ir vienādas un $M$ un $N$ ir malu viduspunkti un visi taisnstūra leņķi ir vienādi, tad varam iegūt divus vienādu trijstūru pārus $\triangle ABN = \triangle DCN$ un $\triangle ADM = \triangle BCM$ pēc vienādības pazīmes mala-leņķis-mala. Tādā gadījumā $\angle BAN = \angle NDC = x$ un $\angle ADM = \angle MCB = y$ kā vienādu trijstūru atbilstošie leņķi. Tad trijstūra $ABN$ ārējais leņķis $\angle PNC = \angle ABC + \angle BAN = 90^{\circ} + x$. Tādā gadījumā no trijstūra $PNC$ iekšējo leņķu summas iegūst, ka $30^{\circ} + 90^{\circ} + x + y = 180^{\circ}$, kas nozīmē, ka $x + y = 60^{\circ}$. Aplūkojot $\angle ADC = x + \angle MDN + y = 60^{\circ} + \angle MDN = 90^{\circ}$, no kā seko, ka $\angle MDN = 30^{\circ}$.


# <lo-sample/> LV.AMO.2026.9.4

Sākumā uz tāfeles uzrakstīts skaitlis $8$. Katrā gājienā uz tāfeles tobrīd esošais skaitlis $x$ tiek nodzēsts un vietā uzrakstīts vai nu $x + 30$, vai $7 \cdot x$. Vai iespējams, ka pēc vairākiem šādiem gājieniem uz tāfeles būs uzrakstīts skaitlis

**(A)** $2026$;

**(B)** $20262026$?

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

**(A)** Ievērosim, ka, ja uz tāfeles uzrakstīts skaitlis $x$, tad, dalot ar $6$, skaitļi $x+30$ un $7x$, dod to pašu atlikumu, ko skaitlis $x$. Tātad spēles gaitā visi skaitļi dos to pašu atlikumu, dalot ar $6$, ko sākotnējais skaitlis $x$. Tā kā $8$, dalot ar $6$, dod atlikumu $2$, bet $2026$, dalot ar $6$, dod atlikumu $4$, tad šajā gadījumā prasītais nebūs iespējams.

**(B)** Šajā gadījumā prasītais ir iespējams, jo, piemēram,

$$20262026=8\cdot 7+675399\cdot 30.$$


# <lo-sample/> LV.AMO.2026.9.5

Rindā novietoti $100$ dažādas vērtības žetoni. Divi spēlētāji pēc kārtas ņem pa vienam žetonam no kāda rindas gala. Katrā gājienā var izvēlēties citu rindas galu. Pierādīt, ka spēlētājs, kurš sāk, var savākt žetonus, kuru kopējā vērtība ir vismaz puse no visu žetonu kopējās vērtības!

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

Numurējam žetonus no $1$ līdz $100$. Pirmais spēlētājs salīdzina nepāra un pāra pozīciju summas un izvēlas lielāko, piemēram, nepāra. Viņš ņem žetonu ar numuru $1$, un tagad abos galos ir pāra pozīcijas ($2$ un $100$). Lai ko otrais paņemtu, atveras kāda nepāra pozīcija, un pirmais to paņem. Tā viņš savāc visas nepāra pozīcijas. Analoģiski spēlē, ja lielākā summa ir pāra pozīcijās.


# <lo-sample/> LV.AMO.2026.10.1

Atrast visus veselos skaitļus $n$, kuriem $n^2+2n-120$ ir pirmskaitlis!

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

Sadalām reizinātājos: $n^2+2n-120=(n+12)(n-10)$. Pirmskaitlim ir tikai divi naturāli dalītāji: $1$ un tas pats, tāpēc vienam no reizinātājiem jābūt $1$ vai $-1$. Aplūkojam četrus gadījumus:

* $n+12=1$, tātad $n=-11$: reizinājums ir $1 \cdot (-21)=-21$, nav pirmskaitlis;
* $n+12=-1$, tātad $n=-13$: reizinājums ir $(-1)\cdot(-23)=23$, pirmskaitlis;
* $n-10=1$, tātad $n=11$: reizinājums ir $23\cdot 1=23$, pirmskaitlis;
* $n-10=-1$, tātad $n=9$: reizinājums ir $21\cdot(-1)=-21$, nav pirmskaitlis.

Atbilde: $n=-13$ un $n=11$.


# <lo-sample/> LV.AMO.2026.10.2

Dotas $32$ pēc izskata vienādas lodītes, kurām visām ir atšķirīga masa. Vai, izmantojot sviras svarus bez atsvariem, ar $35$ svēršanām var atrast divas vieglākās lodītes?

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

Jā, var. Sanumurējam visas $32$ lodītes, lai varētu atcerēties svēršanas rezultātus. Sadalām lodītes pāros un nosveram katru pāri ($16$ svēršanas). No katra pāra vieglāko lodīti atstājam vienā kopīgā kaudzē, bet smagāko noliekam malā. Tālāk no atlikušajām $16$ lodītēm atkal izveidojam pārus un nosveram ($8$ svēršanas), atkal atstājot vieglākās lodītes. Šo procesu turpinām ($4$, $2$ un $1$ svēršana), līdz paliek tikai viena lodīte. Tādējādi ar $31$ svēršanu esam atraduši pašu vieglāko lodīti. Tā kā lodītes bija sanumurētas un atceramies visus svēršanas rezultātus, varam noteikt piecas lodītes, kuras katrā atlases kārtā tieši zaudēja pašai vieglākajai lodītei. No šīm piecām lodītēm ar $4$ svēršanām atrodam otro vieglāko lodīti. Tātad kopā veiktas $31+4=35$ svēršanas.


# <lo-sample/> LV.AMO.2026.10.3

Taisne, kas ir paralēla trapeces pamatiem, krusto trapeces sānu malas punktos $K$ un $L$, bet diagonāles — punktos $M$ un $N$ (punkts $M$ atrodas tuvāk punktam $K$). Pierādīt, ka $KM=NL$.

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

Tā kā $KL \parallel DC$, tad $\angle AKN=\angle ADC$ un $\angle DCB=\angle MLB$ kā kāpšļu leņķi pie paralēlām taisnēm (skat. 12. att.).

![](LV.AMO.2026.10.3A.png){ width=400px }

12. att.

Tātad $\triangle DAC \sim \triangle KAN(\ell\ell)$, jo $\angle AKN=\angle ADC$ un $\angle A$ — kopīgs leņķis. No tā varam iegūt, ka $\frac{KN}{DC}=\frac{KA}{AD}$. Analogi $\triangle MBL \sim \triangle DBC(\ell\ell)$, jo $\angle DCB=\angle MLB$ un $\angle B$ ir kopīgs leņķis. No tā seko $\frac{LM}{DC}=\frac{BL}{BC}$. Tā kā $KL \parallel DC \parallel AB$, tad $\frac{AK}{AD}=\frac{BL}{BC}$. Tā kā $\frac{KN}{DC}=\frac{KA}{AD}$ un $\frac{LM}{DC}=\frac{BL}{BC}$, tad $\frac{KN}{DC}=\frac{KA}{AD}=\frac{BL}{BC}=\frac{LM}{DC}$ jeb $\frac{KN}{DC}=\frac{LM}{DC}\to KN=LM$. Tā kā $MN$ ir kopīgā daļa nogriežņos $KN$ un $LM$, tad $KM=NL$.


# <lo-sample/> LV.AMO.2026.10.4

**(A)** Atrast vienu naturālu skaitli $n$, kuram skaitlis $2^{2026}+4^n+1$ ir naturāla skaitļa kvadrāts!

**(B)** Kāds ir lielākais naturālais skaitlis $n$, kuram $2^{2026}+4^n+1$ ir naturāla skaitļa kvadrāts?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $n=2025$ der, jo

$$2^{2026}+4^{2025}+1=2 \cdot 2^{2025}+\left(2^2\right)^{2025}+1=\left(2^{2025}\right)^2+2 \cdot 2^{2025}+1=\left(2^{2025}+1\right)^2.$$

**(B)** Tā arī ir lielākā $n$ vērtība, kas der. Ja $n>2025$, tad

$$\left(2^n\right)^2=4^n<2^{2026}+4^n+1<2^{n+1}+4^n+1=\left(2^n+1\right)^2,$$

tātad dotā izteiksme atrodas stingri starp secīgiem naturālu skaitļu kvadrātiem, līdz ar to nevar pati būt naturāla skaitļa kvadrāts.


# <lo-sample/> LV.AMO.2026.10.5

Spēles sākumā $10 \times 10$ rūtiņu laukuma augšējā labajā stūrī atrodas šaha karalis. Markuss un Tomass pēc kārtas, sākot ar Markusu, pārvieto karali par vienu rūtiņu pa kreisi, uz leju vai pa diagonāli uz leju un pa kreisi (skat. 3. att.), turklāt, ja tika veikts gājiens kādā virzienā, nākamo gājienu tādā pašā virzienā veikt ir aizliegts. Karalis nedrīkst iziet ārpus laukuma, un spēlētājs, kurš nevar izdarīt gājienu, zaudē. Kurš no spēlētājiem vienmēr var uzvarēt, neatkarīgi no tā, kā spēlē viņa pretinieks?

![](LV.AMO.2026.10.5.png){ width=90px }

3. att.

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

Uzvar Tomass. Apzīmēsim ar $a$ un $b$ rūtiņu skaitu attiecīgi pa kreisi un uz leju no karaļa. Sākumā $a=b=9$.

Parādīsim, ka Tomass var spēlēt tā, lai pēc katra viņa gājiena spēkā būtu $a=2x+y$ un $b=x+2y$, kur $x$ un $y$ ir naturāli skaitļi. Spēles sākumā $x=y=3$.

Ja Markuss iet pa kreisi, kad $x>0$, Tomass atbild ar diagonālu gājienu. Tādējādi $a$ samazinās par $2$, bet $b$ par $1$, tātad $x$ samazinās par $1$, bet $y$ nemainās. Līdzīgi, ja Markuss iet uz leju un $y>0$, Tomass atbild ar diagonālu gājienu, samazinot $y$ par $1$. Ja Markuss iet pa diagonāli, Tomass iet pa kreisi, ja $x>0$, bet citādi uz leju (tad $y>0$). Arī šajā gadījumā viens no skaitļiem $x$ un $y$ samazinās par $1$, bet otrs nemainās. Tomass turpinās spēlēt pēc aprakstītās stratēģijas, kamēr gan $x$, gan $y$ lielāki par $0$.

Ja $x=0$ un Markuss iet pa kreisi, Tomass atbild ar gājienu uz leju. Pēc šī gājiena ir $b=2a+1$. Turpmāk Tomass pēc katra Markusa gājiena iet uz leju. Tā kā Markuss nedrīkst iet uz leju, viņam jāiet pa kreisi vai pa diagonāli, abos gadījumos samazinot $a$ par $1$. Pēc katra Tomasa gājiena saglabājas nevienādība $b \ge 2a+1$, tāpēc Tomass vienmēr var izdarīt gājienu uz leju. Kad $a=0$, Markuss vairs nevar izdarīt nevienu atļautu gājienu un zaudē. Ja $y=0$ un Markuss iet uz leju, Tomass analoģiski atbild ar gājienu pa kreisi un turpmāk pēc katra Markusa gājiena iet pa kreisi. Šajā gadījumā pēc katra Tomasa gājiena ir $a \ge 2b+1$, un Markuss zaudē, kad $b=0$.

Tātad, pēc katra Tomasa gājiena summa $x+y$ samazinās par $1$. Līdz ar to agri vai vēlu vai nu $x=y=0$, un karalis atrodas apakšējā kreisajā stūrī, vai arī $x=0$ vai $y=0$ un tad Tomass pāriet uz vienu no noslēguma stratēģijām. Abos gadījumos Tomass garantēti uzvar.


# <lo-sample/> LV.AMO.2026.11.1

Doti reāli skaitļi $a$ un $b$. Vienādojuma $x^2+ax+b+1=0$ saknes ir naturāli skaitļi. Pierādīt, ka $a^2+b^2$ ir salikts skaitlis!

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

Pēc Vieta formulām $b+1=x_1x_2$ un $a=-(x_1+x_2)$. Tad $a^2+b^2=(x_1x_2-1)^2+(x_1+x_2)^2=x_1^2x_2^2+x_1^2+x_2^2+1=(x_1^2+1)(x_2^2+1)$. Tā kā $x_1$ un $x_2$ ir naturāli skaitļi, tad abi reizinātāji ir lielāki nekā $1$, tātad $a^2+b^2$ ir salikts skaitlis.


# <lo-sample/> LV.AMO.2026.11.2

Doti sviras svari un četras vienāda izskata monētas, no kurām viena ir viltota un pēc masas atšķiras no pārējām. Pierādīt, ka ar divām svēršanām nepietiek, lai noteikti atrastu viltoto monētu un noteiktu, vai tā ir vieglāka vai smagāka par pārējām!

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

Ja pirmajā svēršanā uz svaru kausiem uzliek pa $2$ monētām, tad svari noteikti sasvērsies, bet nevarēs zināt, vai viltotā monēta ir smagākajā vai vieglākajā kausā un ar atlikušo vienu svēršanu to nav iespējams noskaidrot un atrast pašu viltoto monētu, jo vēl joprojām viltotā monēta var būt jebkura no $4$ monētām, bet vienas svēršanas iznākumu skaits ir ne vairāk kā $3$.

Ja pirmajā svēršana uz katra svaru kausa uzlikta $1$ monēta, tad, gadījumā, kad tiek panākts līdzsvars, nav iespējams noteikt, vai viltotā monēta ir smagāka vai vieglāka, jo viltotā monēta ir kāda no atlikušajām. Sverot tās savā starpā, to nav iespējams noskaidrot, bet sverot vienu no atlikušajām pret kādu no jau nosvērtajām monētām, var gadīties, ka no atlikušajām monētām tiek izvēlēta īstā monēta un svari atkal nostājas līdzsvarā.


# <lo-sample/> LV.AMO.2026.11.3

Nogriežnis $AD$ ir trijstūra $ABC$ bisektrise. Riņķa līnija $\omega_1$ ir apvilkta ap trijstūri $ABD$. Pieskare, kas novilkta riņķa līnijai $\omega_1$ punktā $B$, krusto $AD$ pagarinājumu punktā $K$. Riņķa līnija $\omega_2$, kas apvilkta ap trijstūri $CKD$, otrreiz krusto riņķa līniju $\omega_1$ punktā $P$, turklāt punkts $P$ atrodas uz malas $AC$. Aprēķināt leņķa $ABC$ lielumu!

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

Tā kā $AD$ ir trijstūra $ABC$ bisektrise, tad $\angle CAD=\angle DAB$ (skat. $13.$ att.).

![](LV.AMO.2026.11.3A.png){ width=200px }

$13.$ att.

Tā kā četrstūris $APDB$ ir ievilkts riņķa līnijā $\omega_1$, tad tā pretējo leņķu summa ir $180^{\circ}$ un $\angle APD=180^{\circ}-\angle ABC$. Tā kā punkti $A$, $P$ un $C$ atrodas uz vienas taisnes, no blakusleņķiem iegūstam $\angle CPD=180^{\circ}-\angle APD=\angle ABC$.

Četrstūris $CPDK$ ir ievilkts riņķa līnijā $\omega_2$, tāpēc $\angle CKD=180^{\circ}-\angle CPD=180^{\circ}-\angle ABC$. Tāpat $\angle DAB = \angle DBK$ kā hordas-pieskares leņķis. Tātad $\angle CAD = \angle CBK$. No tā seko, ka punkti $A$, $B$, $K$ un $C$ atrodas uz vienas riņķa līnijas un $\angle ABC = \angle AKC$ kā ievilkti leņķi. Līdz ar to

$$\angle ABC = \angle AKC = \angle CKD = 180^{\circ} - \angle ABC$$

$$2\angle ABC = 180^{\circ}$$

$$\angle ABC = 90^{\circ}$$


# <lo-sample/> LV.AMO.2026.11.4

Doti veseli skaitļi $a$ un $b$, kam ir spēkā sakarība $a>b>1$ un $b$ ir lielākais skaitļa $a$ dalītājs, kas nav vienāds ar $a$. Pierādīt, ka neeksistē tāds vesels skaitlis $k$, ka $a+b=2^k$.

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

Apzīmēsim skaitļa $a$ mazāko dalītāju, kas nav vienāds ar $1$, ar $d$. Tādā gadījumā $a = bd$ un $a + b = b(d + 1)$. Lai $b(d + 1)$ būtu divnieka pakāpe, katram no reizinātājiem jābūt divnieka pakāpei, līdz ar to $b$ jābūt pāra skaitlim un $d$ jābūt nepāra skaitlim. Bet, ja $d$ ir nepāra, tad tas būs lielāks nekā $2$, no kā izriet, ka $a$ nedalās ar $2$, tātad $a$ jābūt nepāra. Bet, ja $a$ ir nepāra un $b$ ir pāra, tad $a + b$ būs nepāra skaitlis, kas nekad nebūs divnieka pakāpe.


# <lo-sample/> LV.AMO.2026.11.5

Kāds mazākais rūtiņu skaits jāiekrāso $6 \cdot 6$ rūtiņu kvadrātā, lai nevarētu izgriezt nevienu $4.$ att. redzamo figūru (tā var būt arī pagriezta vai apmesta otrādi), kurai visas rūtiņas ir neiekrāsotas?

![](LV.AMO.2026.11.5.png){ width=80px }

$4.$ att.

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

Mazākais iekrāsojamo rūtiņu skaits ir $8$. Lai pierādītu, ka ar mazāk nepietiek, sadalīsim doto kvadrātu četros $3 \times 3$ kvadrātos. Ja katrā no šiem kvadrātiem ir vismaz divas iekrāsotas rūtiņas, tad kopā būs vismaz $8$, ko arī vēlējāmies sasniegt. Atliek apskatīt gadījumu, kad kādā kvadrātā ir mazāk par divām iekrāsotām rūtiņām (nezaudējot vispārīgumu, pieņemsim, ka tas ir augšējais labais kvadrāts). Tad, kā redzams $15.$ att., mēs varam izvēlēties divus $4.$ att. pentamino, kas pārklājas tikai centra rūtiņā, tātad, lai kopumā būtu ne vairāk par divām iekrāsotām rūtiņām, šai centra rūtiņai jābūt iekrāsotai. Taču tādā gadījumā mēs varam izvēlēties trīs citus $4.$ att. pentamino, kā redzams $16.$ att., kuru atbilstošajām iekrāsotajām rūtiņām jābūt blakus kvadrātā, un, tā kā šie pentamino nepārklājas blakus kvadrātā, visas trīs iekrāsotās rūtiņas būs atšķirīgas. Analoģiski iegūstam, ka arī apakšējā kreisajā rūtiņā jābūt vismaz trīs iekrāsotām rūtiņām, un, tā kā apakšējā labajā kvadrātā arī būs vismaz viena iekrāsota rūtiņa, kopumā esam ieguvuši vismaz $1 + 3 + 3 + 1 = 8$ iekrāsotas rūtiņas, kas arī bija jāpierāda. Derīga konstrukcija ar astoņām iekrāsotām rūtiņām redzama $17.$ att.

![](LV.AMO.2026.11.5A.png){ width=150px }

$15.$ att.

![](LV.AMO.2026.11.5B.png){ width=150px }

$16.$ att.

![](LV.AMO.2026.11.5C.png){ width=150px }

$17.$ att.


# <lo-sample/> LV.AMO.2026.12.1

Pierādīt, ka neeksistē tādi naturāli skaitļi $a$ un $b$, ka gan $a^2+2b$, gan $b^2+2a$ ir naturāla skaitļa kvadrāts!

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

Pieņemsim, ka $b<a$. Tad $a^2<a^2+2b<a^2+2a+1=(a+1)^2$, bet neeksistē naturāla skaitļa kvadrāts, kas ir starp diviem sekojošiem naturālu skaitļu kvadrātiem.


# <lo-sample/> LV.AMO.2026.12.2

Starp $n$ monētām ($n \ge 3$) tieši viena ir viltota, turklāt viltotā monēta pēc masas atšķiras no īstajām, kurām visām ir vienāda masa. Kāds ir mazākais iespējamais svēršanu skaits, lai uz sviras svariem bez atsvariem noteiktu, vai viltotā monēta ir vieglāka vai smagāka par īsto? Viltotā monēta nav jāatrod.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ar vienu svēršanu noteikti nepietiks. Ja uzliksim uz svariem visas monētas, tad mēs nevarēsim pateikt, vai viltotā ir smagajā vai vieglajā kausā. Savukārt, ja kādu monētu atstāsim malā, tad līdzsvara gadījumā atkal nevarēsim pateikt, vai viltotā ir smagāka, vai vieglāka. Taču ar divām svēršanām gan vienmēr pietiks. Aplūkosim gadījumus $n=3k$, $n=3k+1$, $n=3k+2$. Pirmajā no tiem sadalīsim monētas trīs kaudzītēs pa $k$ monētām katrā. Ja, sverot divas kaudzītes, svari būs līdzsvarā, tad viltotā monēta ir trešajā kaudzītē. Tad, sverot trešo kaudzīti ar vienu no divām, noteiksim, vai viltotā monēta ir smagāka vai vieglāka. Bet, ja, sverot divas kaudzītes, svari nebūs līdzsvarā, tad visas monētas trešajā kaudzītē ir īstas. Tālāk salīdzinām vienu no kaudzītēm ar trešo, kurā visas monētas ir īstas. Gadījumā $n=3k+1$ sadalām uz kaudzītēm $k$, $k$ un $k+1$ monētu, bet gadījumā $n=3k+2$ — kaudzītēs $k$, $k+1$ un $k+1$ monētu. Tālāk analogi pirmajam gadījumam divām svēršanām nosakām, vai viltotā monēta ir vieglāka vai smagāka, salīdzinot divas kaudzītes ar vienādu monētu skaitu tajās. Ja panākts līdzsvars, tad uz svariem šobrīd ir tikai īstās monētas un viltotā ir atlikušajā kaudzītē. Izmantojot īstās monētas varam reducēt vai palielināt monētu skaitu līdz tādam, kas sakrīt ar trešo kaudzīti un veikt otro salīdzināšanu.


# <lo-sample/> LV.AMO.2026.12.3

Atrisināt doto vienādojumu reālos skaitļos!

$$x^2 - 6[x] + 7 = 0$$

*Piezīme.* Ar $[x]$ apzīmē reāla skaitļa $x$ veselo daļu jeb lielāko veselo skaitli, kas mazāks vai vienāds ar $x$, piemēram, $[5{,}7]=5$, $[-2{,}4]=[-3]=-3$.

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

Apzīmēsim $[x]=a\in\mathbb{Z}$ un ievērosim, ka $a\leq x\leq a+1$. Tālāk var pamanīt, ka $6a-7=x^2\geq 0\Longrightarrow a\geq \frac{7}{6}$. Tā kā $a$ jābūt veselam skaitlim, varam apgalvot, ka $a\geq 2$, un tas nozīmē, ka $x$ noteikti būs pozitīvs, līdz ar to $6a-7=x^2\Longrightarrow \sqrt{6a-7}=x\geq a$. Kāpinot abas puses kvadrātā, iegūst $a^2\leq 6a-7$, un, atrisinot kvadrātnevienādību, iegūst $3-\sqrt{2}\leq a\leq 3+\sqrt{2}$. Tā kā $a$ jābūt veselam, iespējami $3$ varianti:

$$\begin{aligned} a&=2 \Longrightarrow x=\sqrt{6\cdot 2-7}=\sqrt{5}\\ a&=3 \Longrightarrow x=\sqrt{6\cdot 3-7}=\sqrt{11}\\ a&=4 \Longrightarrow x=\sqrt{6\cdot 4-7}=\sqrt{17} \end{aligned}$$

Viegli pārliecināties, ka šīs trīs $x$ vērtības tiešām apmierina vienādojumu.


# <lo-sample/> LV.AMO.2026.12.4

Dots taisnleņķa trijstūris $ABC$ ($\angle ACB = 90^{\circ}$), punkts $M$ ir šim trijstūrim apvilktās riņķa līnijas loka $BAC$ viduspunkts, bet punkts $L$ ir nogriežņu $CM$ un $AB$ krustpunkts. Uz taisnes $AL$ (tuvāk punktam $L$ nekā punktam $A$) izvēlēts tāds punkts $T$, ka $TL=LA$. Pierādīt, ka riņķa līnija ar centru punktā $T$ un rādiusu $TL$ pieskaras taisnei $BC$.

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

![](LV.AMO.2026.12.4A.png){ width=300px }

18. att.

Novelkam $TD \perp BC$ un $TE \perp AC$ (skat. $18.$ att.). Tā kā $LE$ ir taisnleņķa trijstūra $AET$ mediāna, kas novilkta pret hipotenūzu, tad $LE = TL = LA$, un, tā kā $TDCE$ ir taisnstūris, $TD = CE$.

Apzīmēsim $\angle BAC = x$. Tad $\angle BMC = \angle BAC = x$ kā ievilkti leņķi un $\angle BCM = \angle CBM = 90^{\circ} - \frac{x}{2}$ (jo $BM = MC$, tāpēc ka $M$ ir loka $BAC$ viduspunkts), $\angle LCE = 90^{\circ} - \angle BCM = \frac{x}{2}$, $\angle LEA = \angle BAC = x$ un no trijstūra ārēja leņķa īpašības $\angle CLE = \angle LEA - \angle LCE = \frac{x}{2} = \angle LCE$. Tātad trijstūris $LEC$ ir vienādsānu un $LE = EC$, bet $TL = LE = CE = TD$, kas nozīmē, ka riņķa līnija ar centru punktā $T$ pieskaras $BC$ punktā $D$.


# <lo-sample/> LV.AMO.2026.12.5

Klasē ir $n$ skolēni. Starp jebkuriem pieciem skolēniem ir vismaz viens pāris, kas savā starpā nedraudzējas. Turklāt katram šādam pārim vismaz viens no atlikušajiem trim grupas skolēniem draudzējas ar abiem šī pāra skolēniem. Kāda ir lielākā iespējamā $n$ vērtība?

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

Pierādīsim, ka lielākā iespējamā $n$ vērtība ir $16$. Vispirms parādīsim, ka $n = 16$ ir iespējams. Sadalīsim $16$ skolēnus $4$ grupās, katrā pa $4$ skolēniem. Pieņemsim, ka vienas grupas skolēni savā starpā nedraudzējas, bet jebkuri divi skolēni no dažādām grupām draudzējas. Starp jebkuriem $5$ skolēniem pēc Dirihlē principa vismaz divi ir no vienas grupas, tātad nedraudzējas. Turklāt, tā kā katrā grupā ir tikai $4$ skolēni, starp šiem $5$ skolēniem ir vismaz viens skolēns no citas grupas, kurš draudzējas ar abiem nedraudzīgā pāra skolēniem. Tātad uzdevuma nosacījumi izpildās.

Tagad pierādīsim, ka $n \leq 16$. Ievērosim, ka katram skolēnam var būt ne vairāk kā $3$ nedraugi. Tiešām, ja kādam skolēnam būtu vismaz $4$ nedraugi, tad, izvēloties šo skolēnu un $4$ viņa nedraugus, iegūtu $5$ skolēnus, starp kuriem neviens nedraudzējas ar izvēlēto skolēnu. Tātad nevienam pārim, kurā ietilpst šis skolēns, nebūtu kopīga drauga starp pārējiem $3$ skolēniem. Tā ir pretruna uzdevuma nosacījumiem. Pieņemsim, ka $n \geq 17$. Izvēlēsimies vienu skolēnu un izslēgsim no klases viņu un visus viņa nedraugus, kopā ne vairāk kā $4$ skolēnus. Atkārtosim šo darbību vēl $3$ reizes. Tā kā katrā solī izslēdzam ne vairāk kā $4$ skolēnus, pēc $4$ soļiem būs palicis vismaz viens skolēns. Četri izvēlētie skolēni un viens no atlikušajiem skolēniem visi savā starpā draudzējas, jo katrā solī tika izslēgti visi izvēlētā skolēna nedraugi. Esam ieguvuši $5$ skolēnus, kuri visi savā starpā draudzējas, kas ir pretrunā uzdevuma nosacījumiem. Tātad $n \leq 16$, un lielākā iespējamā vērtība ir $n = 16$.
