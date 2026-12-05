# <lo-sample/> LV.AMO.2000.5.1

Cik no $1$ līdz $2000$ ieskaitot ir tādu naturālu skaitļu, katram no kuriem ciparu summa dalās ar $5$?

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

Katrā desmitniekā no $\overline{abc0}$ līdz $\overline{abc9}$ skaitļu ciparu summas ir $10$ pēc kārtas ņemti naturāli skaitļi. Tātad starp šiem skaitļiem tieši $2$ skaitļu ciparu summas dalās ar $5$. Starp pirmajiem $9$ skaitļiem tikai viena skaitļa $5$ ciparu summa dalās ar $5$. Skaitļa $2000$ ciparu summa ar $5$ nedalās.

Tātad pavisam kopā ir $1+199 \cdot 2=399$ naturāli skaitļi, kuru ciparu summa dalās ar $5$.


# <lo-sample/> LV.AMO.2000.5.2

Atrast, kādi cipari saskaitīšanas piemērā aizstāti ar burtiem, ja vienādi cipari aizstāti ar vienādiem burtiem, bet dažādi - ar dažādiem:

![](LV.AMO.2000.5.2.png){ width=300px }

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

Tā kā uzrakstīto skaitļu summa ir lielāka par $1111 \cdot A$, tad $A<4$. Lai iegūtu prasīto vienādību, jābūt $A=3$. Lai pēdējie summas cipari būtu $43$, ir divas iespējas $U=9$ vai $U=8$.

Pārbaudot pirmo iespēju, iegūstām:

![](LV.AMO.2000.5.2A.png){ width=90px }

No šejienes seko, ka $I+D=9$, bet, lai otrā kolonnā veidotos atlikums summā $2$, jābūt $D=8$, taču tad visa summa iznāk vienāda ar $4421$.

Otrajā gadījumā atrodam pareizo piemēru:

![](LV.AMO.2000.5.2B.png){ width=80px }


# <lo-sample/> LV.AMO.2000.5.3

Pasaku mežā dzīvoja triju ķildīgu cilšu rūķīši: votivapas, šillišallas un pukkas. Sākot ar pirmdienas rītu, katru dienu notika sekojošais:

**(A)** brokastlaikā katrs mežā palikušais votivapa padzina no meža vienu šillišallu (katrs citu),

**(B)** pusdienlaikā katrs mežā vēl palikušais pukka padzina no meža vienu votivapu (katrs citu),

**(C)** vakariņu laikā katrs mežā vēl palikušais šillišalla padzina no meža vienu pukku (katrs citu)

Ceturtdien pēc vakariņām mežā palika tikai viens rūķītis. Cik katras cilts rūķīšu bija mežā pirmdien pirms brokastīm?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionType:C: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aprēķinus veicam laikam pretējā secībā. Pēc ceturtdienas vakariņām mežā palika tikai viens rūķītis - tas varēja būt tikai šillišalla, kas vakariņu laikā no meža padzina vienu pukku.

Tālāk izveidosim tabulu, cik pirms katras ēdienreizes mežā bija votivapu, šillišallu un pukku.

Pirms ceturtdienas vakariņām - $(0,\ 1,\ 1)$;

pirms ceturtdienas pusdienām - $(1,\ 1,\ 1)$;

pirms ceturtdienas brokastīm - $(1,\ 1,\ 2)$;

pirms trešdienas vakariņām - $(1,\ 3,\ 2)$;

pirms trešdienas pusdienām - $(4,\ 3,\ 2)$;

pirms trešdienas brokastīm - $(4,\ 3,\ 6)$;

pirms otrdienas vakariņām - $(4,\ 9,\ 6)$;

pirms otrdienas pusdienām - $(13,\ 9,\ 6)$;

pirms otrdienas brokastīm - $(13,\ 9,\ 19)$;

pirms pirmdienas vakariņām - $(13,\ 28,\ 19)$;

pirms pirmdienas pusdienām - $(41,\ 28,\ 19)$;

pirms pirmdienas brokastīm - $(41,\ 28,\ 60)$.

Tātad mežā pirms pirmdienas brokastīm bija $41$ votivapa, $28$ pukkas un $60$ šillišallas.


# <lo-sample/> LV.AMO.2000.5.4

Trīsdesmit zēni nostājušies taisnstūrī piecās rindās un sešās kolonnās. Neviens zēns, kas ir vienā rindā ar Jāni, nav garāks par viņu, un neviens zēns, kas ir vienā kolonnā ar Jāni, nav īsāks par viņu. Tas pats paliek spēkā, ja vārdu "Jānis" aizstāj ar vārdu "Pēteris". Pierādiet, ka Jānis un Pēteris ir vienāda auguma.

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

Ja Jānis un Pēteris atrodas vienā kolonnā vai rindā, tad apgalvojums tieši seko no uzdevuma nosacījumiem.

Pretējā gadījumā atradīsim skolnieku $X$, kurš atrodas vienā rindā ar Pēteri un vienā kolonnā ar Jāni, kā arī skolnieku $Y$, kurš atrodas vienā rindā ar Jāni un vienā kolonnā ar Pēteri.

No dotā seko, ka

$$P \geq X \geq J \quad \text{un}$$

$$P \leq Y \leq J.$$

Tātad Pēteris un Jānis ir vienāda garuma.


# <lo-sample/> LV.AMO.2000.5.5

Kvadrāts sastāv no $8 \times 8$ vienādām kvadrātiskām rūtiņām. Tas sagriezts daļās tā, ka griezumi iet pa rūtiņu robežām.

Kāds lielākais skaits daļu var būt tādas kā 27.1. zīm. attēlotā figūra (figūras var būt pagrieztas jebkurā stāvoklī)?

![](LV.AMO.2000.5.5.png){ width=80px }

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

Tā kā $13 \cdot 5=65>64$, tad vairāk par $12$ norādītajām figūrām izgriezt nevar. Var izgriezt $12$ figūras, piemēram, tā, kā parādīts 27.6. zīmējumā.

![](LV.AMO.2000.5.5A.png){ width=150px }


# <lo-sample/> LV.AMO.2000.6.1

Cik nepāra ciparu uzrakstīts, ja pa reizei uzrakstīti visi naturālie skaitļi no $1$ līdz $100$ ieskaitot?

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

Starp skaitļiem no $1$ līdz $9$ ir pieci nepāra cipari; katrā desmitniekā no $\overline{n0}$ līdz $\overline{n9}$ ir pieci nepāra vieninieku cipari. Tātad vieninieku nepāra ciparu ir $50$. Turklāt ir $50$ nepāra desmitnieku ciparu; arī skaitlis $100$ satur nepāra ciparu. Tātad kopā ir $101$ nepāra cipars.


# <lo-sample/> LV.AMO.2000.6.2

Kādas vērtības var pieņemt ciparu summa naturālam skaitlim, kas dalās ar $7$?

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

Skaitlis, kura ciparu summa ir $1$ ir vienāds ar $10^n$ un nedalās ar $7$. Ar matemātisko indukciju pierādīsim, ka eksistē skaitlis ar ciparu summu $n>1$, kurš dalās ar $7$.

Indukcijas bāze: $n=2,\ n=3$.

Skaitļi $1001$ un $21$ ar ciparu summu $2$ un $3$ dalās ar $7$. Pierādīsim, ka, ja eksistē skaitlis $A$ ar ciparu summu $k$, kurš dalās ar $7$, tad eksistē arī skaitlis ar ciparu summu $k+2$, kurš dalās ar $7$.

Līdz ar to būs pierādīts, ka eksistē skaitlis, kura ciparu summa ir $n>1$ un kurš dalās ar $7$.

Lai konstruētu šādu skaitli, aplūkosim skaitli $\overline{1001A}$; šī skaitļa ciparu summa ir $k+2$ un tas dalās ar $7$.


# <lo-sample/> LV.AMO.2000.6.3

Parlamentā ir $100$ deputāti. Tajā nodibinātas $17$ komisijas (katrs deputāts var piedalīties vairākās komisijās). Lai novērstu grūtības balsošanā, katrā komisijā ir nepāra skaits locekļu. Pierādīt, ka vismaz viens deputāts ir iesaistījies pāra skaitā komisiju (deputāts, kurš nav nevienā komisijā, ir pāra skaitā komisiju).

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

Pieņemsim pretējo un saskaitīsim, cik kopā ir deputātu piedalīšanos komisijās. Skaitot pa deputātiem, iegūstam $100$ nepāra skaitļu summu, tātad pāra skaitli. Skaitot pa komisijām, iegūstam $17$ nepāra skaitļu summu, tātad nepāra skaitli. Tā ir pretruna.


# <lo-sample/> LV.AMO.2000.6.4

Kuba virsotnēs ierakstīti naturāli skaitļi no $1$ līdz $8$, katrs vienu reizi. Visās skaldnēs ierakstīto $4$ skaitļu summas ir vienādas.

**(A)** Atrodiet kaut vienu skaitļu izvietojumu ar šo īpašību.

**(B)** Atrodiet trīs dažādus skaitļu izvietojumus ar šo īpašību.

(Divi izvietojumi skaitās dažādi, ja var atrast divus skaitļus, kas vienā izvietojumā atrodas uz vienas šķautnes, bet otrā - nē).

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Zīmējumā parādīti trīs veidi, kā izvietot skaitļus.

![](LV.AMO.2000.6.4A.png){ width=500px }


# <lo-sample/> LV.AMO.2000.6.5

Kvadrāts sastāv no $5 \times 5$ vienādām kvadrātiskām rūtiņām. Tas sagriezts daļās tā, ka griezumi iet pa rūtiņu robežām.

Kāds lielākais skaits daļu var būt tādas kā 27.2. zīm. attēlotā figūra (figūras var būt pagrieztas jebkurā stāvoklī)?

![](LV.AMO.2000.6.5.png){ width=70px }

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

Zīmējumā parādīts, ka var iegūt $4$ dotā veida daļas.

![](LV.AMO.2000.6.5A.png){ width=100px }

Vairāk daļu iegūt nevar. Izkrāsosim figūru divās krāsās kā parādīts 27.9. zīmējumā.

![](LV.AMO.2000.6.5B.png){ width=100px }

Katra daļa nosedz balto un melno rūtiņu skaitu, kas atšķiras par $3$. Tātad $5$ šādas figūras nosegtu balto un melno rūtiņu skaitu par skaitļa $3$ daudzkārtni. Taču melno rūtiņu skaits ir par $5$ lielāks nekā balto rūtiņu skaits, tātad nedalās ar $3$ - pretruna.


# <lo-sample/> LV.AMO.2000.7.1

Dots, ka $a,\ b,\ c,\ d$ - naturāli skaitļi un $ab=cd$. Pierādīt, ka skaitli $a^2+b^2+c^2+d^2$ var izsacīt kā divu veselu skaitļu kvadrātu summu. Vai to noteikti var izsacīt kā divu naturālu skaitļu kvadrātu summu?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apgalvojums seko no vienādības

$$a^2+b^2+c^2+d^2=a^2-2ab+b^2+c^2+2cd+d^2=(a-b)^2+(c+d)^2.$$

Šī skaitļu summa var nebūt naturālu skaitļu kvadrātu summa; piemēram, ja $a=b=c=d=1$, tad $a^2+b^2+c^2+d^2=4$ nav divu naturālu skaitļu kvadrātu summa.


# <lo-sample/> LV.AMO.2000.7.2

Atrast mazāko naturālo skaitli, kam visi cipari ir vienādi un kas dalās ar $49$?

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

Meklējamais skaitlis ir uzrakstāms formā $a\cdot 11\ldots 1$, tātad skaitlim $11\ldots 1$ jādalās ar $7$. Mazākais šāds skaitlis ir $111111$. Mazākais meklējamais skaitlis ir $777777$.


# <lo-sample/> LV.AMO.2000.7.3

Dots, ka $ABC$ ir vienādmalu trijstūris. Uz malas $BC$ ņemts punkts $M$, kas nav trijstūra $ABC$ virsotne.

Taisnes, kas caur $M$ vilktas paralēli $AB$ un $AC$, krusto malas $AC$ un $AB$ atbilstoši punktos $E$ un $F$. Dots, ka $K$ un $L$ ir atbilstoši $BE$ un $CF$ viduspunkti. Pierādīt, ka $MKL$ ir vienādmalu trijstūris.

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

Skat. 27.10. zīm.

![](LV.AMO.2000.7.3A.png){ width=150px }

Trijstūri $EMB$ un $CMF$ ir vienādi, jo tiem ir vienādas divas malas $CM=EM$, $MF=MB$ un leņķi starp tām $\angle CMF=\angle EMB=120^{\circ}$. Pagriežot trijstūri $CMF$ ap virsotni $M$ par $60^{\circ}$ iegūstam trijstūri $EMB$. Tātad $CMF$ mediāna $ML$ pāriet par trijstūra $EMB$ mediānu $MK$.

Tas nozīmē, ka $ML=MK$ un leņķis $\angle LMK=60^{\circ}$. Tātad $MLK$ ir vienādmalu trijstūris.


# <lo-sample/> LV.AMO.2000.7.4

Vai naturālos skaitļus

**(A)** no $1$ līdz $12$ ieskaitot,

**(B)** no $1$ līdz $50$ ieskaitot

var tā sadalīt pa pāriem, lai visas pāros ieejošo skaitļu summas būtu dažādas un katra no tām būtu pirmskaitlis?

(Piemēram, skaitļus no $1$ līdz $6$ varētu sadalīt tā: $1+2=3$, $3+4=7$, $5+6=11$).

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

**(A)** Jā, var. Piemēram, $1+4=5$, $2+5=7$, $3+8=11$, $9+10=19$, $11+12=23$, $6+7=13$.

**(B)** Nē, nevar. Mēs varētu iegūt tikai nepāra pirmskaitļus, kas nepārsniedz $99$. Šādu pirmskaitļu ir tikai $24$, bet summām ir jābūt $25$; tātad tās visas nevar būt dažādas.


# <lo-sample/> LV.AMO.2000.7.5

Kvadrāts sastāv no $6 \times 6$ vienādām kvadrātiskām rūtiņām. Kādu mazāko daudzumu figūru, kas vienādas ar 7.3. zīm. redzamo, var no tā izgriezt, lai no atlikušās kvadrāta daļas nevienu citu tādu figūru izgriezt nevarētu? Griezumi pieļaujami tikai pa rūtiņu robežām.

![](LV.AMO.2000.7.5.png){ width=70px }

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

Pietiek izgriezt $3$ figūras kā parādīts 27.11. zīmējumā.

![](LV.AMO.2000.7.5A.png){ width=150px }

Ar divu figūru izgriešanu nepietiek. Aplūkosim 27.12. zīm. attēlotās figūras.

![](LV.AMO.2000.7.5B.png){ width=150px }

Katra no uzzīmētajām figūrām var šķelt augstākais $2$ no uzzīmētajām figūrām. Pieņemsim, ka pirmā figūra šķeļ divas augšējās figūras, bet otrā - divas apakšējās figūras. Lai šķeltu divas augšējās figūras ir divas iespējas (pārējās divas ir simetriskas (skat. 27.13. zīm.).

![](LV.AMO.2000.7.5C.png){ width=350px }

Kā redzam augšējā daļā vēl var izvietot vienu dotā veida figūru.


# <lo-sample/> LV.AMO.2000.8.1

Dots, ka $a+b+c=0$ un $a\neq 0$. Pierādīt, ka vienādojumam $ax^2+bx+c=0$ ir saknes (varbūt vienādas), un izsacīt tās, neizmantojot kvadrātsaknes zīmi.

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

No vienādības $a+b+c=0$ seko, ka skaitlis $1$ ir vienādojuma $ax^2+bx+c=0$ sakne. Otru vienādojuma sakni atrodam izmantojot Vjeta teorēmu:
$$x_1=1,\quad x_2=-\frac{b}{a}-1.$$


# <lo-sample/> LV.AMO.2000.8.2

**(A)** Vai eksistē tāds trijstūris $ABC$, ka $AB=2\cdot AC$ un $\angle CAB=2\cdot \angle ABC$?

**(B)** Trijstūrī $ABC$ zināms, ka $AB=2\cdot AC$ un $\angle CAB=2\cdot \angle ABC$. Aprēķināt $\angle ACB$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā tāds, piemēram, ir taisnleņķa trijstūris ar leņķiem $\angle CAB=60^{\circ}$ un $\angle CBA=30^{\circ}$.

**(B)** Skat. 27.14. zīmējumu.

![](LV.AMO.2000.8.2A.png){ width=200px }

Novelkam leņķa $A$ bisektrisi $AN$ un perpendikulu pret malu $AB$ - $NM$. Trijstūri $ACN$ un $AMN$ ir vienādi (tiem ir vienādi leņķi un piemalas $AC=\frac{1}{2}AB=AM$, $AN$ - kopīga mala). Tā kā $\angle AMN=90^{\circ}$, tad arī $\angle ACB=\angle ACN=90^{\circ}$.


# <lo-sample/> LV.AMO.2000.8.3

Uz katras no vairākām kartītēm uzrakstīts pa naturālam skaitlim (starp tiem var būt arī vienādi); uz visām kartītēm uzrakstīto skaitļu summa ir $100$. Vai noteikti var atrast tādas kartītes (varbūt vienu pašu), uz kurām uzrakstīto skaitļu summa ir $50$, ja kartīšu skaits ir

**(A)** $50$,

**(B)** $51$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, ne noteikti. Piemēram, uz vienas kartītes var būt uzrakstīts skaitlis $51$, bet uz pārējām $1$. Skaidrs, ka tādā gadījumā summu $50$ savākt nevar.

**(B)** Jā. Sadalīsim riņķa līniju $100$ vienādos lokos un $51$ dalījuma punktus atzīmēsim tā, ka mazo loku skaits starp atzīmētajiem punktiem sakrīt ar uzrakstītajiem skaitļiem. Pavisam ir $50$ diametrāli pretēji punktu pāri. Tā kā dalījuma punktu skaits ir $51$, tad divi no dalījuma punktiem atradīsies diametrāli pretējos punktos. Skaitļu summa, kas atbilst lokiem vienā pusriņķī ir vienāda ar $50$.


# <lo-sample/> LV.AMO.2000.8.4

Riņķa līnija ar $2000$ punktiem sadalīta $2000$ vienādos lokos. Puse no dalījuma punktiem ir balti, puse - sarkani. Novilktas visas hordas, kas savieno dalījuma punktus.

Pierādīt, ka to hordu garumu summa, kurām abi gali ir balti, ir vienāda ar to hordu garumu summu, kurām abi gali ir sarkani.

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

Aplūkosim hordas, kas savelk $n$ mazos lociņus, $n=1,\ 2,\ \cdots,\ 1000$. Pagriezīsim riņķa līniju par $n$ mazajiem lociņiem. Ja $x$ balti punkti šajā pagriezienā pāriet baltajos punktos, tad $1000-x$ balti punkti pāriet sarkanajos punktos; tātad $1000-(1000-x)=x$ sarkani punkti pāriet sarkanajos punktos. Tātad ir vienāds skaits hordu, kurām abi gali ir balti un abi gali ir sarkani un kas savelk $n$ mazos lociņus. Tā kā šis apgalvojums ir spēkā jebkuram $n$, tad arī visu hordu garumu summa, kurām abi gali ir balti, ir vienāda ar visu hordu garumu summu, kurām abi gali ir sarkani.


# <lo-sample/> LV.AMO.2000.8.5

Kvadrāts sastāv no $6\times 6$ vienādām kvadrātiskām rūtiņām. Tas sagriezts daļās tā, ka griezumi iet pa rūtiņu robežām.

Kāds lielākais skaits daļu var būt tādas kā 27.4. zīm. attēlotā figūra (figūras var būt pagrieztas jebkurā stāvoklī)?

![](LV.AMO.2000.8.5.png){ width=70px }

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

Tā kā $8\cdot 5=40>36$, tad vairāk par $7$ figūrām izgriezt nevar. 27.15. zīmējumā parādīts kā izgriezt $6$ figūras.

![](LV.AMO.2000.8.5A.png){ width=150px }

Pieņemsim, ka izgrieztas $7$ figūras. Tad 27.16. zīmējumā paliks viena nenoklāta rūtiņa, tātad noklātajam iekrāsoto un neiekrāsoto rūtiņu skaitam ir jāatšķiras par $1$. Bet katra dotā figūra nosedz par $3$ vienas krāsas rūtiņām vairāk nekā otras krāsas rūtiņas. Tātad nosegto iekrāsoto un neiekrāsoto rūtiņu skaitam būtu jāatšķiras par skaitļa $3$ daudzkārtni; pretruna.

![](LV.AMO.2000.8.5B.png){ width=150px }


# <lo-sample/> LV.AMO.2000.9.1

Atrisināt vienādojumu sistēmu
$$\begin{cases} x^2+y=1, \\ x+y^2=1. \end{cases}$$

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

Atņemot no pirmā vienādojuma otro iegūstam:
$$x^2+y-x-y^2=0 \ \Rightarrow \ (x-y)\cdot (x+y)=x-y.$$

**(A)** ja $x-y=0$, tad $x=y=-\frac{1}{2}\pm\frac{\sqrt{5}}{2}$;

**(B)** ja $x-y \neq 0$, tad $x+y=1$, $x^2=1-y=x \ \Rightarrow \ x \in \{0,\ 1\}$, un iegūstam divus atrisinājumus $\{(1,\ 0),\ (0,\ 1)\}$.

Tā kā pārveidojumi nav ekvivalenti, tad pārbaude ir obligāta.

Uzdevumu var atrisināt arī ar ievietošanas metodi.


# <lo-sample/> LV.AMO.2000.9.2

Vai skaitli

**(A)** skaitli $2$,

**(B)** skaitli $\frac{1}{8}$

var izsacīt kā četriem dažādiem naturālu skaitļu kvadrātiem apgriezto lielumu summu?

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

**(A)** Nē, nevar. Četru dažādu apgriezto skaitļu summa nepārsniedz
$$\frac{1}{1^2}+\frac{1}{2^2}+\frac{1}{3^2}+\frac{1}{4^2}<1+\frac{1}{4}+\frac{1}{4}+\frac{1}{4}<2.$$

**(B)** Jā, var.
$$\frac{1}{8}=\frac{1}{9}+\frac{1}{72}=\frac{1}{9}+\frac{1}{144}+\frac{1}{144}=\frac{1}{9}+\frac{1}{144}+\frac{1}{3^2\cdot 4^2}=$$
$$\frac{1}{9}+\frac{1}{144}+\frac{3^2+4^2}{3^2\cdot 4^2\cdot 5^2}=\frac{1}{3^2}+\frac{1}{12^2}+\frac{1}{15^2}+\frac{1}{20^2}.$$


# <lo-sample/> LV.AMO.2000.9.3

Caur taisnleņķa trijstūrī ievilktās riņķa līnijas centru novilktas taisnes paralēli tā malām. Šīs taisnes sadala katru no trijstūra malām trīs nogriežņos. Pierādīt, ka hipotenūzas vidējā nogriežņa garums vienāds ar katešu vidējo nogriežņu summu.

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

Aplūkosim 27.17. zīmējumu.

![](LV.AMO.2000.9.3A.png){ width=150px }

Tā kā $BNOS$ ir paralelograms ar vienādiem augstumiem (riņķa līnijas rādiusiem), tad tas ir rombs (pierādiet to!). Tāpēc $BN=BS$. Vienādība $BL=BT$ seko no tā, ka no punkta $B$ ir vilktas divas pieskares vienai riņķa līnijai. No šīm vienādībām seko, ka $LS=NT$. Analoģiski pierāda, ka $PM=KT$. Saskaitot šīs vienādības, iegūstam prasīto.


# <lo-sample/> LV.AMO.2000.9.4

Apskatām pirmos $n$ naturālos skaitļus. No tiem jāizvēlas divus tā, lai to reizinājums būtu vienāds ar visu pārējo skaitļu summu. Vai tas ir iespējams, ja

**(A)** $n=10$,

**(B)** $n=15$?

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

**(A)** Apzīmēsim izvēlētos skaitļus ar $x$ un $y$. Tā kā $1+2+\cdots+10=55$, tad iegūstam vienādību $xy=55-(x+y)$, kuru var pārveidot formā
$$(x+1)\cdot (y+1)=56.$$

Varam izvēlēties skaitļus $x=6,\ y=7$.

**(B)** Līdzīgā ceļā iegūstam vienādojumu
$$(x+1)\cdot (y+1)=121.$$

Pastāv divas iespējas:

1) $x+1=y+1=11$; šī iespēja neder, jo skaitļiem jābūt dažādiem;

2) $x+1=1,\ y+1=121$; arī šī iespēja neder, $x=0$ un $y=120$ nav dotās kopas skaitļi.


# <lo-sample/> LV.AMO.2000.9.5

Karnevāla zālē katras divas lampas savienotas ar baltu vai sarkanu vītni (tikai vienu).

Pierādīt, ka zirneklītis var izvēlēties vienu no šīm krāsām tā, ka, rāpojot tikai pa izvēlētās krāsas vītnēm, viņš var nokļūt no jebkuras lampas uz jebkuru citu, pa ceļam apmeklējot augstākais $3$ no pārējām lampām.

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

Apskatīsim lampu, no kuras iziet lielākais daudzums vienas krāsas vītņu; pieņemsim, ka tā ir lampa $A$, no kuras iziet lielākais daudzums $x$ baltas vītnes, un šīs vītnes iet uz lampām $L_1,\ L_2,\ \ldots,\ L_x$. Pieņemsim, ka ir vēl kāda lampa $B$. Ja $B$ ar visām lampām $L_1,\ L_2,\ \ldots,\ L_x$ būtu savienota ar sarkanām vītnēm, tad no $B$ izietu vairāk kā par $x$ sarkanām vītnēm ($B$ ar $A$ arī ir savienota ar sarkanu vītni), bet tā ir pretruna ar lampas $A$ izvēli.

Tātad no lampas $A$ uz jebkuru lampu $B$ var aizrāpot ne vairāk kā pa divām baltām vītnēm. Tāpēc no jebkuras lampas uz jebkuru citu var aizrāpot, pa ceļam apmeklējot augstākais $3$ lampas; vispirms jāiet uz lampu $A$, pēc tam uz vajadzīgo lampu.


# <lo-sample/> LV.AMO.2000.10.1

Dots, ka $x^2+y^2=1$, $x>0$ un $y>0$. Kādas vērtības var pieņemt reizinājums $xy$?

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

Ievērojam, ka

$$x^2y^2=x^2(1-x^2)=x^2-x^4=\frac{1}{4}-\left(\frac{1}{2}-x^2\right)^2\leq \frac{1}{4}.$$

Tā kā $x$ un $y$ - pozitīvi skaitļi, tad $0<xy$. Iegūstam:

$$0<xy\leq \frac{1}{2}.$$

Vēl ir jāpierāda, ka, ja $c$ ir patvaļīgs reāls skaitlis, kuram izpildās nevienādības

$$0<c\leq \frac{1}{2},$$

tad sekojošai vienādojumu sistēmai ir reāli atrisinājumi.

$$\begin{cases}x^2+y^2=1,\\ xy=c.\end{cases}$$

Pieskaitot un atņemot otro vienādojumu, reizinātu ar $2$, pirmajam, iegūstam:

$$x^2+2xy+y^2=1+2c,\quad x^2-2xy+y^2=1-2c.$$

Tātad, pieņemot, ka $x\geq y$, iegūstam:

$$x+y=\sqrt{1+2c},\quad x-y=\sqrt{1-2c}.$$

No šejienes viegli atrast $x$ un $y$ vērtības, kas apmierina uzdevuma nosacījumus:

$$\begin{cases}x=\frac{\sqrt{1+2c}+\sqrt{1-2c}}{2},\\ y=\frac{\sqrt{1+2c}-\sqrt{1-2c}}{2}.\end{cases}$$


# <lo-sample/> LV.AMO.2000.10.2

Divu pirmskaitļu starpība ir $100$. Uzrakstot pirmo galā otrajam, atkal iegūst pirmskaitli. Atrast šos pirmskaitļus un pierādīt, ka citu bez Jūsu atrastajiem nav.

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

Atcerēsimies, ka skaitlis un tā ciparu summa dod vienādus atlikumus, dalot ar $3$. Apzīmēsim dotos pirmskaitļus ar $x$ un $y$.

**(A)** $x\equiv 2\pmod{3}$; tad $y=x+100\equiv 0\pmod{3}$ un $y$ nav pirmskaitlis;

**(B)** $x\equiv 1\pmod{3}$; tad $\overline{xy}\equiv \overline{yx}\equiv 1+2\equiv 0\pmod{3}$ un skaitlis, kas iegūts vienu skaitli otrajam galā, nav pirmskaitlis;

**(C)** $x\equiv 0\pmod{3}$; $x$ var būt pirmskaitlis tikai, ja $x=3$. Tādā gadījumā $y=103$ un, ievērojot, ka $1033$ arī ir pirmskaitlis, iegūstam vienīgo uzdevuma atbildi: $3$, $103$, $1033$.


# <lo-sample/> LV.AMO.2000.10.3

Šaurleņķa trijstūrim $ABC$ apvilkta riņķa līnija. Punkts $D$ atrodas uz riņķa līnijas tā loka $BC$, kas nesatur $A$ ($D$ nesakrīt ne ar $B$, ne ar $C$). Punkts $E$ ir simetrisks punktam $D$ attiecībā pret $BC$; punkts $M$ ir $AE$ viduspunkts.

Pierādīt, ka $M$ atrodas uz tās riņķa līnijas, kas iet caur trijstūra $ABC$ malu viduspunktiem.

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

Skat. $27.18.$ zīmējumu.

![](LV.AMO.2000.10.3A.png){ width=200px }

No trijstūra viduslīniju īpašībām seko, ka $MC_1\parallel EB$ un $MB_1\parallel EC$, tāpēc $\angle C_1MB_1=\angle BEC$. No simetrijas seko, ka trijstūri $BEC$ un $BDC$ ir vienādi. Tā kā $C_1A_1B_1A$ ir paralelograms, tad

$$\angle C_1MB_1+\angle CA_1B_1=\angle BEC+\angle C_1AB_1=\angle BDC+\angle BAC=180^{\circ}.$$

Tas nozīmē, ka ap četrstūri $C_1MB_1A_1$ var apvilkt riņķa līniju, kas arī bija jāpierāda.


# <lo-sample/> LV.AMO.2000.10.4

Kvadrāts sastāvēja no $n\times n$ kvadrātiskām rūtiņām. Tās četras stūra rūtiņas (katru savā stūrī) izgrieza. Atlikušo daļu jāsagriež figūrās, kas visas vienādas ar $27.5.$ zīm. attēloto. Vai to var izdarīt, ja

**(A)** $n=6$,

**(B)** $n=7$,

**(C)** $n=8$.

![](LV.AMO.2000.10.4.png){ width=70px }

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

**(A)** Jā, to var izdarīt, piemēram, tā, kā parādīts $27.19.$ zīmējumā.

![](LV.AMO.2000.10.4A.png){ width=150px }

**(B)** To nevar izdarīt, jo atlikušo rūtiņu skaits $45$ nedalās ar $4$.

**(C)** To nevar izdarīt. Aplūkosim $27.20.$ zīmējumu.

![](LV.AMO.2000.10.4B.png){ width=150px }

Katrā norādītās formas figūrā starpība starp iekrāsotajām rūtiņām un neiekrāsotajām ir $2$. Tā kā figūru skaitam ir jābūt nepāra skaitlim $15$, tad iekrāsoto un neiekrāsoto skaitļu starpībai ir jābūt skaitlim $4k+2$, taču šī starpība ir $4$; tātad prasītais sadalījums nav iespējams.


# <lo-sample/> LV.AMO.2000.10.5

Kvadrāts sastāv no $8\times 8$ vienādām kvadrātiskām rūtiņām. To centrus savieno slēgta lauzta līnija, kuras posmi paralēli kvadrāta malām; līnijas virsotnes atrodas tikai rūtiņu centros, un tā iet caur katras rūtiņas centru tieši vienu reizi.

**(A)** Uzzīmēt šādu līniju ar iespējami daudzām virsotnēm,

**(B)** pierādīt, ka tādai līnijai ir ne vairāk kā $60$ virsotnes,

**(C)** pierādīt, ka tādai līnijai ir ne vairāk kā $56$ virsotnes.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** var uzzīmēt lauztu līniju ar $56$ virsotnēm (skat. $27.21.$ zīm.).

![](LV.AMO.2000.10.5A.png){ width=200px }

**(B)** Turpmāk sauksim rūtiņu par īpašu, ja lauztās līnijas virsotņu tajā nav. Katrai no stūra virsotnēm blakus ir vismaz viena īpaša rūtiņa; pretējā gadījumā lauztā līnija ieietu vienā rūtiņā divas reizes (skat. $27.22.$ zīm.).

![](LV.AMO.2000.10.5B.png){ width=80px }

**(C)** Līdzīgi var pierādīt, ka katrā no kvadrāta ceturtdaļām ir vēl vismaz viena īpaša rūtiņa. Tātad, vismaz $8$ rūtiņas ir īpašas un lauztajai līnijai ir ne vairāk kā $56$ virsotnes.


# <lo-sample/> LV.AMO.2000.11.1

Dots, ka $x^2+y^2+z^2=t^2$, kur $x,\ y,\ z,\ t$ - naturāli skaitļi. Cik no skaitļiem $x,\ y,\ z,\ t$ var būt pāra skaitļi?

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

Vienādības $2^2+2^2+1^2=3^2$ un $4^2+4^2+2^2=6^2$ parāda, ka var būt gan $2$ gan $4$ pāra skaitļi. Acīmredzami nevar būt $1$ vai $3$ pāra skaitļi, jo tad pretējo pušu izteiksmēm būs dažāda paritāte. Atlicis pārliecināties, ka nevar būt arī $0$ pāra skaitļu; tātad, ka visi skaitļi nevar būt nepāra skaitļi. No vienādības

$$(2k+1)^2=4k^2+4k+1$$

seko, ka nepāra skaitļa kvadrāts ir kongruents ar $1$ pēc moduļa $4$. Tātad, ja visi skaitļi būtu nepāra skaitļi, tad no vienādības $x^2+y^2+z^2=t^2$ sekotu kongruence

$$1+1+1\equiv 1\pmod{4},$$

kas nav patiesa. Tas nozīmē, ka starp dotajiem skaitļiem var būt $2$ vai $4$ pāra skaitļi.


# <lo-sample/> LV.AMO.2000.11.2

Paralelograma $ABCD$ iekšpusē atrodas punkts $M$. Ir zināms, ka $\angle AMB+\angle CMD=180^{\circ}$. Pierādīt, ka $\angle CBM=\angle CDM$.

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

Pārbīdīsim paralelogramu par vektoru $\overrightarrow{BC}$ (skat. $27.23.$ zīm.).

![](LV.AMO.2000.11.2A.png){ width=250px }

Tad $\angle CMD+\angle CM_1D=\angle CMD+\angle AMD=180^{\circ}$; tāpēc ap četrstūri $MCM_1D$ var apvilkt riņķa līniju. Tātad $\angle CDM=\angle CM_1M$. Bet tā kā $BCM_1M$ ir paralelograms, tad $\angle CM_1M=\angle CBM$. Prasītais pierādīts.


# <lo-sample/> LV.AMO.2000.11.3

Izliekta $n$-stūra $A_1A_2\ldots A_n$ iekšēju punktu $P$ sauc par īpašu, ja stari $A_1P,\ A_2P,\ \ldots,\ A_nP$ krusto dažādas $n$-stūra malas to iekšējos punktos.

Pierādīt:

**(A)** Izliektā $2000$-stūrī nav neviena īpaša punkta,

**(B)** eksistē $9$-stūris, kurā nav neviena īpaša punkta.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Aplūkosim staru $A_1P$. No stara vienā pusē atrodas vienāds skaits $x$ virsotnes un malas un otrā pusē vienāds skaits $y$ virsotnes un malas. Kopējais atlikušo virsotņu un malu skaits ir $1999$. Katru virsotni no stara $A_1P$ vienas puses jāsavieno ar nogriezni no stara otras puses. Tas nozīmē, ka jāizpildās vienādībai $x=y$; bet tā kā $1999$ ir nepāra skaitlis, tad tas nav iespējams.

**(B)** Skat. $27.24.$ zīmējumu.

![](LV.AMO.2000.11.3A.png){ width=150px }

Spriežot līdzīgi kā iepriekš, punktam $P$ būtu jāatrodas visos iesvītrotajos trijstūros (tad katram novilktajam staram abās pusēs atrastos $4$ virsotnes un $4$ malas). Taču šo trijstūru šķēlums ir tukša kopa un šajā $9$-stūrī nav neviena īpaša punkta.


# <lo-sample/> LV.AMO.2000.11.4

Funkcijas $f(x)$ argumenti un vērtības ir naturāli skaitļi. Katram naturālam $x$ izpildās vienādība

$$f(f(x))+f(x)=2x.$$

Atrast visas šādas funkcijas $f(x)$ un pierādīt, ka citu bez atrastajām nav.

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

Viegli redzēt, ka funkcija $f(x)=x$ apmierina uzdevuma nosacījumus. Pierādīsim, ka citu funkciju, kas apmierina uzdevuma nosacījumus, nav.

Ievietojot $x=1$, iegūstam $f(f(1))+f(1)=2$. Tā kā funkcijas $f$ vērtības ir naturāli skaitļi, tad $f(1)=f(f(1))=1$.

Pieņemsim, ka $a\neq b$. Tādā gadījumā $f(a)\neq f(b)$. Savādāk vienādība

$$2a=f(f(a))+f(a)=f(f(b))+f(b)=2b$$

dotu pretrunu.

Ar matemātisko indukciju pierādīsim, ka $f(n)=n$.

Bāze ir jau pierādīta.

Pieņemsim, ka apgalvojums pierādīts visiem naturāliem skaitļiem no $1$ līdz $n-1$. Pierādīsim apgalvojumu skaitlim $n$.

Pieņemsim pretējo, ka $f(n)\neq n$. Tā kā visas funkcijas $f(x)$ vērtības no $1$ līdz $n-1$ jau aizņemtas, tad $f(f(n))+f(n)>n+n=2n$; bet tas ir pretrunā ar uzdevuma nosacījumiem. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.2000.11.5

Volejbola turnīrā piedalās $(n+2)\cdot 2^{n-1}-3$ komandas ($n$ - naturāls skaitlis), katra ar katru spēlē tieši vienu reizi (neizšķirtu nav). Pierādīt, ka pēc turnīra beigām var izvēlēties $n$ no šīm komandām tā, ka katra no pārējām zaudējusi vismaz vienai no izvēlētajām $n$ komandām.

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

Atzīmēsim, ka jebkurā turnīrā, kurā piedalās $2k$ komandas, vismaz vienai ir ne mazāk par $k$ uzvarām. Pretējā gadījumā kopējais zaudējumu skaits, kas ir vienāds ar kopējo uzvaru skaitu, būtu lielāks par kopējo uzvaru skaitu.

Tātad ir tāda komanda $A_1$, kurai ir ne vairāk kā $(n+2)2^{n-2}-2$ zaudējumi. Starp komandām, kuras uzvarējuši $A_1$, atrodam komandu $A_2$, kura zaudējusi ne vairāk kā $(n+2)2^{n-3}-2$ komandām, utt.

Līdzīgi turpinot atrodam komandas $A_1,\ A_2,\ \ldots,\ A_{n-1}$. Pēdējā komanda ir zaudējusi ne vairāk kā $n$ komandām.

Aplūkojam divus gadījumus:

**(A)** Eksistē tāda komanda $B$, kurai zaudējušas visas atlikušās komandas, no tām (ne vairāk par $n$), kurām zaudēja komanda $A_{n-1}$. Pievienojot šo komandu grupai $A_1,\ A_2,\ \ldots,\ A_{n-1}$, iegūstam prasītās $n$ komandas.

**(B)** Nav komandas, kurai zaudējušas visas atlikušās komandas. Pievienojot, ja nepieciešams, šai grupai patvaļīgas komandas, lai to kopskaits būtu $n$, iegūstam prasīto grupu.


# <lo-sample/> LV.AMO.2000.12.1

Cik atrisinājumu reālos skaitļos ir vienādojumam

$$x^{3}+x^{2}+1=0?$$

<small>

* questionType:
* domain:
* sameAs: LV.AMO.1999.12.1
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatām funkciju $f(x)=x^{3}+x^{2}$. Ja $x \geq 0$, tā ir monotoni augoša. Tā kā $f(0)=0<1$ un $f(1)=2>1$, tad vienādojumam $x^{3}+x^{2}=1$ eksistē tieši viena pozitīva sakne.

Ja $x<-1$, tad $x^{3}+x^{2}=|x|^{2}-|x|^{3}<0<1$.

Ja $-1 \leq x<0$, tad $x^{3}+x^{2}=|x|^{2}-|x|^{3}<|x|^{2}<1$.

No šīm nevienādībām redzam, ka dotajam vienādojumam negatīvu sakņu nav. Tātad šim vienādojumam ir viena reāla sakne.


# <lo-sample/> LV.AMO.2000.12.2

Atrisināt naturālos skaitļos vienādojumu

$$(2a+b)\cdot(2b+a)=2^{c}.$$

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

Izteiksim skaitļus $a$ un $b$ formā: $a=2^{x}\cdot n,\ b=2^{y}\cdot m$, kur $n$ un $m$ - nepāra skaitļi. Uzskatīsim, ka $x \geq y$. Tad

$$2a+b=2^{y}\left(2^{x+1-y}\cdot n+m\right).$$

Tā kā reizinātājs $\left(2^{x+1-y}\cdot n+m\right)$ ir nepāra skaitlis, kurš lielāks par $1$, tad tas nevar būt skaitļa $2^{c}$ dalītājs. Tātad dotajam vienādojumam nav atrisinājumu naturālos skaitļos.


# <lo-sample/> LV.AMO.2000.12.3

Trijstūra piramīdas šķautņu garumi ir $17$, $18$, $19$, $20$, $21$, $23$. Vai eksistē lode, kas pieskaras visām tās šķautnēm.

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

Nē, tādas lodes nevar būt. Pieņemsim, ka tāda lode eksistē. Ievērosim, ka pieskares lodei, kas novilktas no viena punkta, ir vienādas savā starpā. Tiešām, ja attālums no lodes centra līdz dotajam punktam ir $x$, bet lodes rādiuss ir $r$, tad abu pieskaru garumi ir $\sqrt{x^{2}-r^{2}}$. No šejienes seko, ka piramīdai $ABCD$ izpildās vienādības

$$AB+CD=AD+BC=AC+BD.$$

Visas summas sastāv no četru pieskaru summām, kas vilktas no punktiem $A,\ B,\ C,\ D$.

Tātad visu $6$ nogriežņu summa ir vienāda ar $3\cdot(AB+CD)$ un tai ir jādalās ar $3$, bet doto skaitļu summa ar $3$ nedalās.


# <lo-sample/> LV.AMO.2000.12.4

Riņķī ar rādiusu $1$ atrodas $2000$ punkti. Novilkti visi iespējamie nogriežņi, katrs no kuriem savieno kaut kādus divus no dotajiem $2000$ punktiem. Kāds lielākais skaits šo nogriežņu var būt garāki par $\sqrt{3}$?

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

Uzdevuma risinājums balstās uz divām lemmām.

**1. lemma.** Ja trijstūra visas malas garākas par $\sqrt{3}$, tad tas nevar atrasties riņķī ar rādiusu $1$.

Pieņemsim, ka trijstūris $ABC$ atrodas riņķa iekšpusē. Pagarinot trijstūra malas, iespējams panākt, ka visas trijstūra virsotnes atrodas uz riņķa līnijas. Šādā gadījumā vismaz viens no lokiem $AB$, $BC$, $CA$ nepārsniedz $120^{\circ}$ un atbilstošā horda nepārsniedz $\sqrt{3}$.

**2. lemma.** Ja ir $2n$ punkti un daži no tiem savienoti ar nogriežņiem tā, ka nav izveidojies neviens trijstūris ar virsotnēm šajos punktos, tad nogriežņu skaits nepārsniedz $n^{2}$.

Aplūkosim punktu $P$, no kura iziet lielākais nogriežņu skaits $x$ uz punktiem $A_{1},\ A_{2},\ldots,\ A_{x}$. Tad nekādi no punktiem $A_{i}$ savā starpā nav savienoti. Tāpēc no katra no tiem iziet ne vairāk par $2n-x$ nogriežņiem. No pārējiem $2n-x$ punktiem iziet ne vairāk par $x$ nogriežņiem (tā bija izvēlēts skaitlis $x$).

Tātad kopējais nogriežņu galapunktu skaits nepārsniedz

$$x\cdot(2n-x)+(2n-x)\cdot x$$

un kopējais nogriežņu skaits nepārsniedz

$$x\cdot(2n-x)=n^{2}-(n-x)^{2}\leq n^{2}.$$

Tagad ir skaidrs, ka riņķī nevar būt vairāk par $1000^{2}$ nogriežņiem, kas garāki par $\sqrt{3}$. Pretējā gadījumā riņķī atrastos trijstūris, kam visas malas garākas par $\sqrt{3}$. $1000^{2}$ šādus nogriežņus var novilkt, ja $1000$ punktus izvēlamies riņķa diametra $AB$ viena galapunkta tuvumā, bet citus $1000$ punktus izvēlamies riņķa diametra $AB$ otra galapunkta tuvumā.


# <lo-sample/> LV.AMO.2000.12.5

Naturālu skaitļu virkni sauc par $F$-virkni, ja tā ir augoša, bezgalīga un katrs tās loceklis, sākot ar trešo, vienāds ar abu iepriekšējo locekļu summu. Vai eksistē

**(A)** galīgs daudzums,

**(B)** bezgalīgs daudzums

$F$-virkņu ar īpašību: katrs naturāls skaitlis pieder tieši vienai no tām.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, neeksistē. Pieņemsim, ka izdevies atrast $n$ šādas virknes. Aplūkosim skaitļus $3n+2,\ 3n+3,\ldots,\ 6n+3$. To pavisam ir $3n+2$. Ja kādai $F$-virknei skaitlis $a$ ir pirmais loceklis no dotā intervāla un $b$ - otrais, tad virknes nākošais loceklis jau ir ne mazāks par $(3n+2)+(3n+2)>6n+3$.

Tātad katrai $F$-virknei aplūkojamā intervālā ir ne vairāk par diviem locekļiem; tātad visas tās kopā satur ne vairāk kā $2n$ skaitļus no šī intervāla. Tā kā intervālā ir $3n+2$ skaitļi, tad daži no tiem nepieder nevienai no izvēlētajām $F$-virknēm.

**(B)** Jā, eksistē. Aplūkosim Fibonači skaitļu virkni:

$$f_{1}=1,\ f_{2}=2,\ f_{n+2}=f_{n+1}+f_{n}.$$

Protams, ka tā arī ir $F$-virkne. Fibonači skaitļu teorijā ir labi zināma teorēma: katru naturālu skaitli var vienīgajā veidā izsacīt kā dažādu Fibonači skaitļu summu tā, lai nekādi divi saskaitāmie nebūtu Fibonači virknes blakus locekļi. (Pierādiet šo faktu ar matemātisko indukciju).

Aplūkosim pozicionālu skaitīšanas sistēmu, kurā bāzes skaitļi ir Fibonači skaitļi, bet cipari ir skaitļi $1$ un $0$; turklāt cipari $1$ nedrīkst atrasties blakus. Piemēram,

$$1010001_{F}=1\cdot f_{7}+0\cdot f_{6}+1\cdot f_{5}+0\cdot f_{4}+0\cdot f_{3}+0\cdot f_{2}+1\cdot f_{1}=30.$$

No teorēmas seko, ka šajā sistēmā katram naturālam skaitlim eksistē pieraksts, un tas ir vienīgais.

Ar $x$ apzīmēsim jebkuru galīgu vieninieku un nuļļu virkni, kas sākas ar $1$, beidzas ar $1$ un nekādi divi vieninieki neatrodas blakus. Ar $F_{x}$ apzīmēsim virkni

$$x_{F},\ x0_{F},\ x00_{F},\ x000_{F},\ldots.$$

Viegli pārbaudīt, ka $F_{x}$ ir $F$-virkne, un visas dažādās virknes $F_{x}$ kopā katru naturālo skaitli satur tieši vienu reizi.
