# <lo-sample/> LV.NOL.1984.4.1

Kvadrāta laukums ir $49\ \mathrm{cm}^2$. Aprēķināt tā perimetru.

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

Ja kvadrāta laukums ir $49\ \mathrm{cm}^2$, tad tā malas garums ir $7\ \mathrm{cm}$, un perimetrs ir $28\ \mathrm{cm}$.


# <lo-sample/> LV.NOL.1984.4.2

Veikalā pārdod konfektes par $3$ kap. gabalā. Jānim ir vairāk naudas nekā Jurim, Andrim -- vairāk nekā Jānim, Aivaram -- vairāk nekā Andrim.

**(A)** Vai Aivars noteikti var nopirkt vairāk konfekšu nekā Juris?

**(B)** Vai Andris noteikti var nopirkt vairāk konfekšu nekā Juris?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jānim ir vismaz par vienu kapeiku vairāk naudas nekā Jurim; Andrim ir vismaz par vienu kapeiku vairāk naudas nekā Jānim -- tātad vismaz par divām kapeikām vairāk naudas nekā Jurim. Aivaram ir vismaz par vienu kapeiku vairāk naudas nekā Andrim -- tātad vismaz par trīs kapeikām vairāk nekā Jurim; un viņš varēs nopirkt par $1$ konfekti vairāk nekā Juris.

**(B)** Nē, ne noteikti. Ja, piemēram, Jurim ir $3$ kap., Jānim ir $4$ kap., bet Andrim $5$ kap., tad Andris nevar nopirkt vairāk konfekšu nekā Juris.


# <lo-sample/> LV.NOL.1984.4.3

Atrast vidējo pēc lieluma (t.i. sešpadsmito pēc lieluma) no sekojošiem $31$ skaitļiem:

$52, 66, 19, 46, 28, 73, 12, 57, 34, 36, 13, 43, 64, 29, 48, 53, 17, 33, 24, 22, 51,$

$79, 31, 45, 21, 62, 14, 42, 26, 38, 58.$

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

Tas ir skaitlis $38$.


# <lo-sample/> LV.NOL.1984.4.4

Deviņi punkti ievietoti kvadrātiskā režģī, kā parādīts 34.1. zīm.

![](LV.NOL.1984.4.4.png){ width=100px }

34.1. zīm.

Uzzīmēt $5$ dažādus septiņstūrus, katram no kuriem visas virsotnes atrodas šajos punktos.

Piezīme: septiņstūri, kas atšķiras tikai ar novietojumu, skaitās vienādi.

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

Skat. 34.5. zīmējumu.

![](LV.NOL.1984.4.4A.png){ width=300px }

34.5 zīm.


# <lo-sample/> LV.NOL.1984.4.5

No astoņiem dažādiem cipariem, no kuriem neviens nav nulle, izveidots astoņciparu skaitlis, kurš dalās ar $9$ bez atlikuma. Kurš nenulles cipars nav izmantots šī skaitļa pierakstā?

Uzrādiet visas iespējas un pierādiet, ka citu bez uzrādītajām nav.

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

Visu deviņu nenulles ciparu summa ir $45$. Lai skaitlis dalītos ar $9$, tā ciparu summai jādalās ar $9$. Tātad $45-x$ dalās ar $9$ ($x$ -- neizmantotais cipars). Tāpēc $x=9$.


# <lo-sample/> LV.NOL.1984.5.1

Vai piecu pēc kārtas ņemtu skaitļu summa var būt $24$? Vai tā var būt $1984$? Vai tā var būt $1985$?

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

Aplūkosim piecu pēc kārtas ņemtu skaitļu summu:
$$
S=(n-2)+(n-1)+n+(n+1)+(n+2)=5n.
$$

Tātad šī summa dalās ar $5$ un nevar pieņemt vērtības $24$ un $1984$, bet var pieņemt vērtību $1985$.


# <lo-sample/> LV.NOL.1984.5.2

Atrodiet tādus astoņus skaitļus $a$, $b$, $c$, $d$, $e$, $f$, $g$, $h$, ka skaitļi $ab$, $cd$, $ef$, $gh$ ir pozitīvi, bet skaitļi $bc$, $de$, $fg$, $ha$ -- negatīvi. (Pietiek atrast vienu šādu skaitļu komplektu).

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

Piemēram, var izvēlēties skaitļus
$$a=b=e=f=1,\quad c=d=g=h=-1.$$


# <lo-sample/> LV.NOL.1984.5.3

Aplūkojam deviņas kvadrātiskā režģī ievietotas rūtiņu virsotnes (skat. 34.2. zīm.).

![](LV.NOL.1984.5.3.png){ width=100px }

34.2. zīm.

Atzīmējiet piecas no šīm virsotnēm tā, lai iegūtajai $5$ punktu sistēmai būtu simetrijas ass.

Centieties atrast iespējami daudzus veidus, kā to izdarīt. (Veidi, kas iegūstami viens no otra, pagriežot zīmējumu, skaitās vienādi.)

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

Visi iespējamie varianti parādīti 34.6. zīm.

![](LV.NOL.1984.5.3A.png){ width=350px }

34.6. zīm.


# <lo-sample/> LV.NOL.1984.5.4

$64$ traukos atrodas pa $1$ litram šķidruma. Vienā no tiem ir inde, citos -- ūdens. Mūsu rīcībā ir neierobežots daudzums mēģeņu, kurās gatavot dažādus maisījumus, un ļoti jūtīgs reaģents, kas uzrāda vismazāko indes piejaukumu. Kā ar $6$ pārbaudēm noskaidrot, kurā traukā ir inde?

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

Salejam vienā mēģenē nedaudz šķidruma no $32$ traukiem un pārbaudām tās saturu. Ja reaģents uzrāda indi, tad tā ir vienā no šiem $32$ traukiem, ja nē -- tad vienā no $32$ pārējiem.

Tālāk apskatām tikai tos $32$ traukus, vienā no kuriem ir inde. Salejam vienā mēģenē nedaudz šķidruma no $16$ traukiem un pārbaudām tās saturu. Tādējādi pēc otrās pārbaudes jau noskaidroti $16$ trauki, vienā no kuriem ir inde.

Pēc trešās pārbaudes atradīsim $8$ traukus, vienā no kuriem ir inde; pēc ceturtās -- $4$ traukus; pēc piektās -- $2$ traukus; pēc sestās -- vienu īsto trauku, kurā ir inde.


# <lo-sample/> LV.NOL.1984.5.5

Ar naturālu skaitli atļauts izdarīt šādus pārveidojumus:

**(A)** pieskaitīt tam $6$,

**(B)** dalīt ar $2$ (ja tas ir pāra skaitlis),

**(C)** mainīt vietām tā ciparus (skaitļa priekšā nedrīkst nonākt nulle).

Par kādu vismazāko skaitli var pārveidot $76$? Bet $15$?

Piemērs: $62 \to 26 \to 32 \to 16 \to 8 \to 4 \to 2 \to 1$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionType:C: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kā redzams piemērā, skaitli $76$ var pārveidot par skaitli $1$:
$$76 \to 38 \to 44 \to 22 \to 11 \to 17 \to 23 \to$$
$$32 \to 16 \to 8 \to 4 \to 2 \to 1.$$

Ja skaitlis $x$ dalās ar $3$, tad izpildot jebkuru no atļautajām operācijām, rezultāts arī dalās ar $3$. Tātad mazākais skaitlis, ko varētu iegūt no skaitļa $15$, ir $3$; piemērā parādīts, kā iegūt skaitli $3$:
$$15 \to 21 \to 12 \to 6 \to 3.$$


# <lo-sample/> LV.NOL.1984.6.1

Funkcija definēta ar formulu

$$
f=3-0{,}2\cdot x.
$$

**(A)** Ar kādu $x$ vērtību funkcijas vērtība ir $100$?

**(B)** Kādos kvadrantos atrodas tās grafika punkti?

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

**(A)** Risinot vienādojumu $3-0{,}2\cdot x=100$, iegūstam $x=-485$.

**(B)** Taisne krusto pirmo, otro un ceturto kvadrantus (skat. 34.7. zīm.)

![](LV.NOL.1984.6.1A.png){ width=250px }

34.7. zīm.


# <lo-sample/> LV.NOL.1984.6.2

Ar kādu ciparu var beigties naturāla skaitļa sešpadsmitā pakāpe?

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

Naturālu skaitļu kvadrāti var beigties ar cipariem $0$, $1$, $4$, $5$, $6$, $9$.

Ceturtās pakāpes (kvadrātu kvadrāti) var beigties ar cipariem $0$, $1$, $5$, $6$.

Astotās pakāpes (ceturto pakāpju kvadrāti) var beigties ar cipariem $0$, $1$, $5$, $6$.

Sešpadsmitās pakāpes (astoto pakāpju kvadrāti) var beigties ar cipariem $0$, $1$, $5$, $6$.


# <lo-sample/> LV.NOL.1984.6.3

Trijstūrī $ABC$ bisektrise no virsotnes $B$ ir arī augstums. Pierādīt, ka trijstūris $ABC$ ir vienādsānu.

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

Skat. 34.8. zīm. No vienādības

$$
\angle BAD=180^{\circ}-\angle ABD-90^{\circ}=180^{\circ}-\angle CBD-90^{\circ}=\angle BCD
$$

seko, ka trijstūri $\triangle BAD$ un $\triangle BCD$ ir vienādi (taisnleņķa trijstūri ar kopīgu kateti un vienu no šaurajiem leņķiem). Tāpēc $AB=BC$.

![](LV.NOL.1984.6.3A.png){ width=150px }

34.8. zīm.


# <lo-sample/> LV.NOL.1984.6.4

Rindā uzrakstīti skaitļi no $1$ līdz $1984$ (ieskaitot). Divi spēlētāji pēc kārtas izsvītro pa vienam skaitlim no rindas tik ilgi, kamēr rindā paliek tikai divi skaitļi (ar katru gājienu var izsvītrot jebkuru no palikušajiem skaitļiem). Pirmais spēlētājs grib, lai šiem abiem skaitļiem būtu kopīgs dalītājs, kas lielāks par $1$, bet otrais grib viņam traucēt. Vai otrais spēlētājs var izjaukt pirmā nodomus, ja pirmais spēlē tik gudri, cik iespējams?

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

Jā, var. Otrais spēlētājs domās sadala skaitļus pa pāriem:

$$
(1, 2), (3, 4), \ldots, (1983, 1984).
$$

Ar katru savu gājienu otrais spēlētājs izsvītro otru skaitli no pāra, kurā pirmais spēlētājs izsvītrojis kādu skaitli. Rezultātā pēdējie divi skaitļi būs skaitļi no viena pāra; tātad skaitļi $n$ un $(n+1)$. Šādu skaitļu lielākais kopīgais dalītājs ir $1$. Tiešām, ja $d$ ir skaitļu $n$ un $(n+1)$ dalītājs, tad $d$ ir arī starpības $(n+1)-n=1$ dalītājs -- tātad $d=1$.


# <lo-sample/> LV.NOL.1984.6.5

Uz galda atrodas sviras svari un $8$ atsvari, kuru masas ir $1\mathrm{g}$, $2$ g, $3$ g, $4$ g, $5$ g, $6$ g, $7$ g un $8$ g. Atsvarus pēc kārtas liek uz svaru kausiem (ar vienu gājienu no galda paņem jebkuru atsvaru un uzliek uz viena no kausiem; pēc tam atsvarus no kausiem vairs nenoņem).

**(A)** Pierādīt, ka atsvarus var likt uz kausiem tādā kārtībā, lai vispirms uz leju nosvērtos kreisais kauss, tad labais, tad kreisais, tad labais, tad kreisais, tad labais, tad kreisais, tad labais.

**(B)** Vai var atrast tādu kārtību, lai šī virkne izskatītos tāda: kreisais, kreisais, labais, kreisais, labais, labais, kreisais, labais?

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

**(A)** Pēc kārtas uz kreisā un labā svaru kausa liek atsvarus masu pieaugšanas secībā.

**(B)** Jā, var; skat. 34.9. zīm.

![](LV.NOL.1984.6.5A.png){ width=100px }

34.9. zīm.


# <lo-sample/> LV.NOL.1984.7.1

Atrisināt vienādojumu

$$
\frac{4x+2}{3x+1}=\frac{8x+4}{6x+3}.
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

Vienādojumam nav atrisinājumu. Tiešām

$$
\frac{4x+2}{3x+1}=\frac{8x+4}{6x+3}
\Rightarrow
\frac{4x+2}{3x+1}=\frac{4}{3}
\Rightarrow
$$

$$
3\cdot(4x+2)=4\cdot(3x+1)
\Rightarrow
6=4.
$$

Tā ir pretruna.


# <lo-sample/> LV.NOL.1984.7.2

Trapeces sānu mala sadalīta $3$ vienādās daļās. No dalījuma punktiem līdz otrajai sānu malai novilkti nogriežņi, kas paralēli trapeces pamatiem; šo nogriežņu garumi ir $6$ cm un $8$ cm.

Atrast trapeces pamatu garumus. Skat. 34.3. zīm.

![](LV.NOL.1984.7.2.png){ width=150px }

34.3. zīm.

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

No trapeces viduslīnijas īpašības seko, ka $8+X=2\cdot6$; tātad $X=4$. Līdzīgi pierāda, ka $Y=10$.

![](LV.NOL.1984.7.2A.png){ width=150px }

34.10. zīm.


# <lo-sample/> LV.NOL.1984.7.3

Konstruēt taisnleņķa trijstūri, ja zināma tā hipotenūza, kā arī abu katešu summa.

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

Skat. 34.11. zīm. Konstruējam $45^{\circ}$ leņķi $\angle MON$, atliekam $OA=a+b$ un no punkta $A$ kā centra velkam riņķa līniju ar rādiusu $c$. Tās krustpunktu ar staru $OM$ apzīmējam ar $B$. No $B$ velkam perpendikulu $BC$ pret staru $OA$. Trijstūris $ACB$ ir ir meklētais.

![](LV.NOL.1984.7.3A.png){ width=300px }

34.11. zīm.


# <lo-sample/> LV.NOL.1984.7.4

Dota sekojoša skaitļu tabula:

![](LV.NOL.1984.7.4.png){ width=150px }

34.4. zīm.

Izvēlēties no tās $5$ skaitļus tā, lai nekādi divi no izvēlētajiem skaitļiem neatrastos ne vienā rindā, ne vienā kolonnā, un pie tam mazākais no izvēlētajiem skaitļiem būtu tik liels, cik vien iespējams. Pamatojiet savu izvēli.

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

Vismaz vienam no $5$ skaitļiem jābūt izvēlētam centrālajā $3 \cdot 3$ rūtiņu kvadrātā, jo ārējā kontūrā saskaņā ar nosacījumu var paņemt ne vairāk kā $4$ skaitļus. Lielākais skaitlis iekšējā ir $15$. Tātad mazākais skaitlis no $5$ izvēlētajiem nevar būt lielāks par $15$. Piemērs $\{15, 18, 25, 20, 23\}$ parāda, ka tas var būt $15$.


# <lo-sample/> LV.NOL.1984.7.5

Racionālu skaitli $x=\frac{p}{q}$ pārveido par $\frac{x-1}{2}$, ja $x\geq 1$, un par $\frac{2x}{1-x}$, ja $0\leq x<1$. Ar iegūto rezultātu dara to pašu, utt.

Pierādiet: ja $\frac{p}{q}>0$, tad šādā ceļā no $\frac{p}{q}$ var iegūt tikai galīgu skaitu dažādu skaitļu.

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

Ja kādā solī rodas $0$, tad arī visu laiku paliek $0$.

Pieņemsim, ka nulle nerodas.

Ja $x=\frac{p}{q}\ge 1$, tad tas pārveidojas par

$$
\frac{\frac{p}{q}-1}{2}=\frac{p-q}{2q};
$$

pretējā gadījumā par

$$
\frac{\frac{2p}{q}}{1-\frac{p}{q}}=\frac{2p}{q-p}.
$$

Abos gadījumos skaitītāja un saucēja summa ir tāda pati, kā skaitlim $x$ (vai arī samazinās, ja notiek saīsināšana). Tā kā visi iegūstāmie skaitļi ir pozitīvi, varam uzskatīt, ka saucējs un skaitītājs ir pozitīvi skaitļi. Bet pozitīvus skaitļus $a$ un $b$, kuru summa nepārsniedz noteiktu lielumu, var izvēlēties tikai galīgā skaitā veidu.


# <lo-sample/> LV.NOL.1984.8.1

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
x+y=8 \\
x^2+3xy+y^2=79.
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

Ievietojot $x=8-y$ otrajā vienādojumā, iegūstam vienādojumu $y^2-8y+15=0$. Sistēmas atrisinājums ir $(3,5),(5,3)$.


# <lo-sample/> LV.NOL.1984.8.2

Izliektā četrstūrī $ABCD$ punkts $M$ ir malas $BC$ viduspunkts, bet punkts $N$ ir malas $CD$ viduspunkts. Pierādīt, ka trijstūra $\triangle AMN$ laukums mazāks par pusi no $ABCD$ laukuma. (Skat. 34.1. zīm.).

![](LV.NOL.1984.8.2.png){ width=250px }

34.1. zīm.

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

Skat. 34.4. zīm.

![](LV.NOL.1984.8.2A.png){ width=250px }

34.4. zīm.

Trijstūru $AMB$ un $AMC$ laukumi ir vienādi, jo tiem ir vienādi pamati $BM$ un $MC$ un augstumi; arī trijstūru $CAN$ un $AND$ laukumi ir vienādi. Tātad

$$
S_{AMN}<S_{AMCN}=S_{AMC}+S_{ACN}=\frac{1}{2}(S_{ABC}+S_{ACD})=\frac{1}{2}(S_{ABCD}).
$$


# <lo-sample/> LV.NOL.1984.8.3

$ABCD$ -- taisnstūris, $P$ -- punkts tā iekšpusē. Pierādīt, ka
$$
PA^2+PC^2=PB^2+PD^2.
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

Skat. 34.5. zīm.

![](LV.NOL.1984.8.3A.png){ width=250px }

34.5. zīm.

No Pitagora teorēmas seko, ka

$$
\begin{aligned}
PA^2+PC^2&=(PM^2+PK^2)+(PL^2+PN^2)=\\
&=(PL^2+PN^2)+(PM^2+PK^2)=\\
&=PB^2+PD^2.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1984.8.4

Dots, ka $a>b>0$ un $a^2+b^2=14ab$.

Izsacīt $\sqrt{3}$ ar naturālu skaitļu $a$ un $b$ palīdzību, izmantojot jebkurā Jums vajadzīgajā daudzumā četru aritmētisko darbību zīmes un iekavas.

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

Dalot vienādību $a^2+b^2=14ab$ ar $b^2$, iegūstam

$$
\left(\frac{a}{b}\right)^2-14\cdot\frac{a}{b}+1=0
\quad\Rightarrow\quad
\frac{a}{b}=7\pm4\sqrt{3}.
$$

Tā kā $\frac{a}{b}>1$, tad $\frac{a}{b}=7+4\sqrt{3}$. Tāpēc

$$
\sqrt{3}=\frac{1}{4}\cdot\left(\frac{a}{b}-7\right).
$$


# <lo-sample/> LV.NOL.1984.8.5

Augoša ģeometriska progresija sastāv no $10$ locekļiem. Zināms, ka visi tās locekļi ir lielāki par $500$, mazāki par $20000$ un ir veseli skaitļi.

**(A)** pierādīt, ka kvocients nav vesels skaitlis,

**(B)** atrast kaut vienu tādu progresiju,

**(C)** noskaidrot, cik tādu progresiju ir.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja kvocients būtu vesels skaitlis, tad, tā kā progresija ir augoša un tās locekļi ir pozitīvi, tas būtu vismaz $2$. Tad
$$
a_{10}=a_1q^9>500\cdot 2^9>20000,
$$
kas ir pretrunā ar uzdevuma nosacījumiem.

**(B)** Viena no meklētajām progresijām ir progresija, kur $a_1=512$ un $q=\frac{3}{2}$; tad $a_{10}=19683<20000$, un visi progresijas locekļi ir veseli skaitļi.

**(C)** Pierādīsim, ka citu progresiju nav. Pieņemsim, ka kvocients ir nesaīsināma daļa $\frac{m}{n}$, $n\ge 2$, $m>n$. Tā kā $a_{10}=a_1\cdot\left(\frac{m}{n}\right)^9$. Tad $a_1$ dalās ar $n^9$. Ja $n=3$, tad $a_1\ge 3^9=19683$, $q\ge \frac{4}{3}$, tāpēc jau $a_2\ge 20000$ -- pretruna.

Ja $n\ge 4$, tad $a_1\ge 4^9>20000$ -- pretruna; tāpēc $n=2$. Tā kā $a_1$ dalās ar $2^9$, tad $a_1\ge 512$. Ja $m\ge 4$, tad $q\ge 2$, un tad $a_7>20000$.

Tāpēc $m=3$ un $q=\frac{3}{2}$. Ja $a_1>512$, tad $a_1\ge 1024$ un

$$
a_{10}=a_1\cdot\left(\frac{3}{2}\right)^9\ge 2\cdot 3^9>20000\text{ -- pretruna.}
$$

Tāpēc $a_1=512$, $q=\frac{3}{2}$. Tātad ir tieši viena šāda progresija.


# <lo-sample/> LV.NOL.1984.9.1

Kuba $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir paralēlas; $ABCD$ ir kuba skaldne. Konstruēt šķēlumu, kas iet caur $B_1$ un šķautņu $AA_1$ un $CD$ viduspunktiem. Skat. 34.2. zīm.

![](LV.NOL.1984.9.1.png){ width=200px }

34.2. zīm.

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

Skat. 34.6. zīm.

![](LV.NOL.1984.9.1A.png){ width=300px }

34.6. zīm.

Konstrukcijas gaita:

$1)$ $K=(NS)\cap(AB)$;

punkts $K$ pieder šķēluma plaknei, jo punkti $N$ un $S$ pieder šķēluma plaknei;

$2)$ $M=(KB_1)\cap(AA_1)$;

punkts $M$ pieder šķēluma plaknei, jo punkti $K$ un $B_1$ pieder šķēluma plaknei;

$3)$ $T=(NS)\cap(BC)$;

punkts $T$ pieder šķēluma plaknei, jo punkti $N$ un $S$ pieder šķēluma plaknei;

$4)$ $L=(TB_1)\cap(CC_1)$;

punkts $L$ pieder šķēluma plaknei, jo punkti $T$ un $B_1$ pieder šķēluma plaknei.

Meklētais šķēlums ir piecstūris $B_1LSNM$.


# <lo-sample/> LV.NOL.1984.9.2

Kādam trīsciparu veselam skaitlim vienlaicīgi piemīt trīs sekojošas īpašības?

**(A)** tas nesatur ciparu $9$,

**(B)** tas ir vesela skaitļa kvadrāts,

**(C)** palielinot katru ciparu par $1$, atkal iegūst trīsciparu skaitli, kas ir vesela skaitļa kvadrāts.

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

Apzīmēsim doto trīsciparu skaitli ar $n^2$; palielinot visus tā ciparus, iegūstam skaitli $n^2+111$; tātad

$$
n^2+111=m^2 \quad \Rightarrow \quad (m-n)\cdot(m+n)=111=3\cdot37 \quad \Rightarrow \quad
\begin{cases}
m-n=1\\
m+n=111,
\end{cases}
\quad \text{vai} \quad
\begin{cases}
m-n=3\\
m+n=37.
\end{cases}
$$

Tātad $m=56$, $n=55$ vai $m=20$, $n=17$.

Pirmajā gadījumā $n^2=3025$ nav trīsciparu skaitlis. Otrajā gadījumā $n^2=289$ satur ciparu $9$, kas nav atļauts. Tātad skaitļa ar prasītajām īpašībām nav.


# <lo-sample/> LV.NOL.1984.9.3

Vai eksistē tāds ķermenis, kuru ar paralēliem stariem var projicēt plaknē gan par četrstūri, gan par sešstūri, bet nevar projicēt par piecstūri? Pamatojiet savus apgalvojumus.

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

Jā, eksistē. Piemēram, tāds ir kubs. Acīmredzami to var projicēt par četrstūri (kvadrātu) un arī par sešstūri (skat. 34.7. zīm.).

![](LV.NOL.1984.9.3A.png){ width=150px }

34.7. zīm.

Kubs ir centrāli simetriska figūra; tātad tā projekcija arī ir centrāli simetriska figūra un tā nevar būt piecstūris, jo centrāli simetrisks daudzstūris satur pāra skaitu virsotņu (tās sadalās pa simetrisku virsotņu pāriem).


# <lo-sample/> LV.NOL.1984.9.4

Funkcija $f(t)$ definēta visiem $t \ge 0$, un katram $x \ge 0$ un katram $y \ge 0$ pastāv vienādība

$$
f(x) \cdot f(y)=f\left(\frac{x+y}{2}\right).
$$

**(A)** Kādas vērtības var pieņemt $f(x)$?

**(B)** Kādas nepārtrauktas funkcijas $f(x)$ apmierina uzdevuma nosacījumus?

**(C)** Vai eksistē kaut viena funkcija, kas kaut vienā punktā ir pārtraukta un apmierina uzdevuma nosacījumus?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ievietojot $x=y$, iegūstam $(f(x))^2=f(x)$, no kurienes seko $f(x)=1$ vai $f(x)=0$. Tātad funkcija var pieņemt vērtības $0$ un $1$.

**(B)** Nepārtraukta funkcija var pieņemt tikai vienu no šīm vērtībām; pretējā gadījumā tā pieņemtu visas vērtības no $0$ līdz $1$. Tātad tās ir funkcijas

$$
f(x)=0 \text{ un } f(x)=1.
$$

**(C)** Pārtraukta funkcija, kas apmierina uzdevuma nosacījumus, ir šāda:

$$
f(x)=
\begin{cases}
1, & \text{ja } x=0,\\
0, & \text{ja } x\ne 0.
\end{cases}
$$


# <lo-sample/> LV.NOL.1984.9.5

Koordinātu sistēmā $Oxy$ aplūkojam kvadrātu, kura virsotņu koordinātes ir $(0;0)$, $(0;1)$, $(1;0)$, $(1;1)$. Novelkam kvadrātam vertikālo simetrijas asi un kvadrāta daļu pa labi no tās nokrāsojam melnu. Atlikušajai nenokrāsotajai daļai novelkam horizontālo simetrijas asi un daļu virs tās nokrāsojam melnu. Atlikušajai nenokrāsotajai daļai novelkam vertikālo simetrijas asi un daļu pa kreisi no tās nokrāsojam melnu. Atlikušajai nenokrāsotajai daļai novelkam horizontālo simetrijas asi un daļu virs tās nokrāsojam melnu. (Skat.34.3. zīm.) Ar atlikušo balto kvadrātu izdara tādu pašu operāciju, ar atlikušo -- atkal, utt. Atrast tā punkta koordinātas, ap kuru "savelkas" pakāpeniski iegūstamo kvadrātu virkne.

![](LV.NOL.1984.9.5.png){ width=200px }

34.3. zīm.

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

Katra nākošā baltā kvadrāta mala ir $4$ reizes īsāka par iepriekšējā kvadrāta malu (skat. 34.8. zīm.).

![](LV.NOL.1984.9.5A.png){ width=200px }

34.8. zīm.

Katra nākošā baltā kvadrāta labais augšējais stūris atrodas iepriekšējā baltā kvadrāta centrā, tātad attiecībā pret iepriekšējā baltā kvadrāta labo augšējo stūri pārbīdīts pa kreisi par pusi no iepriekšējā kvadrāta malas garuma. Tātad tas tiecas uz punktu, kura abscise ir vienāda ar

$$
1-\frac{1}{2}\left(1+\frac{1}{4}+\frac{1}{4^2}+\cdots+\frac{1}{4^n}+\cdots\right)=1-\frac{2}{3}=\frac{1}{3}.
$$

Līdzīgi aprēķinām šī punkta ordināti. Punkta koordinātes ir $\left(\frac{1}{3},\frac{1}{3}\right)$.


# <lo-sample/> LV.NOL.1984.10.1

Pierādīt, ka visiem $\alpha$ un $\beta$ pastāv vienādība
$$
\sin(\alpha+\beta)\cdot\sin(\alpha-\beta)=\sin^2\alpha-\sin^2\beta.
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

Izmantojot identiskus pārveidojumus, iegūstam
$$
\sin(\alpha+\beta)\cdot\sin(\alpha-\beta)=(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\cdot(\sin\alpha\cos\beta-\cos\alpha\sin\beta)=
$$
$$
=\sin^2\alpha\cos^2\beta-\cos^2\alpha\sin^2\beta=\sin^2\alpha(1-\sin^2\beta)-(1-\sin^2\alpha)\sin^2\beta=
$$
$$
=\sin^2\alpha-\sin^2\beta.
$$


# <lo-sample/> LV.NOL.1984.10.2

**(A)** Vai var būt, ka $\operatorname{tg}\alpha$ ir racionāls, bet $\operatorname{tg}2\alpha$ -- iracionāls skaitlis?

**(B)** Vai var būt, ka $\operatorname{tg}\alpha$ ir iracionāls, bet $\operatorname{tg}2\alpha$ -- racionāls skaitlis?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, nevar būt. Ja $\operatorname{tg}\alpha=x$, tad
$$
\operatorname{tg}2\alpha=\frac{2\cdot\operatorname{tg}\alpha}{1-\operatorname{tg}^2\alpha}=\frac{2x}{1-x^2}
$$
-- racionāls skaitlis.

**(B)** Jā, var būt. Piemēram, ja $\alpha=22^{\circ}30'$, tad
$$
\operatorname{tg}2\alpha=\frac{2\cdot\operatorname{tg}\alpha}{1-\operatorname{tg}^2\alpha}=\operatorname{tg}45^{\circ}=1,
$$
no kurienes
$$
\operatorname{tg}^2\alpha+2\operatorname{tg}\alpha-1=0\quad\Rightarrow\quad \operatorname{tg}\alpha=-1+\sqrt{2}.
$$


# <lo-sample/> LV.NOL.1984.10.3

Kvadrāta $ABCD$ virsotnes atrodas vienā pusē no plaknes $\pi$; $ABCD$ ortogonāla projekcija plaknē $\pi$ ir kvadrāts.

Pierādīt, ka virsotnes $A$, $B$, $C$ un $D$ atrodas vienādos attālumos no plaknes $\pi$.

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

Apzīmēsim kvadrāta projekcijas ar $A_1B_1C_1D_1$. Pieņemsim no pretējā, ka ne visi punkti $A$, $B$, $C$, $D$ atrodas vienādos attālumos no plaknes $\pi$. Pieņemsim, ka $A$ ir tā kvadrāta virsotne, kas atrodas vistuvāk $\pi$ (skat. 34.8. zīm.).

![](LV.NOL.1984.10.3A.png){ width=150px }

34.8. zīm.

Novelkam $AM \perp BB_1$ un $AN \perp DD_1$. Tad $B$ un $D$ atrodas ne zemāk par $M$ un $N$. Tā kā $AB = AD$ un $AM = AN$, tad arī $BM = DN$ un $BB_1 = DD_1$. Apzīmēsim $ABCD$ diagonāļu krustpunktu ar $O$ un šķirosim divus gadījumus:

**(A)** $BM = DN = 0$. Tad no augstāk pierādītā seko, ka $A$, $B$ un $D$ atrodas vienādā attālumā no $\pi$. Tā kā $O \in BD$, tad arī $O$ atrodas šādā attālumā no $\pi$, bet tad $AO \parallel \pi$. Tā kā $C \in AO$, tad arī $C$ atrodas tādā pašā attālumā no $\pi$.

**(B)** $BM = DN > 0$. Tad $B$, $D$ un tāpēc arī $O$ atrodas tālāk no $\pi$ nekā no $A$. Tāpēc $AC$ nav paralēls $\pi$, un $A_1C_1 < AC$. Bet $BD \parallel \pi$, tāpēc $B_1D_1 = BD = AC$. Tātad $B_1D_1 > A_1C_1$, kas nav iespējams. Tātad **(B)** gadījums nevar būt.


# <lo-sample/> LV.NOL.1984.10.4

$M$ ir punkts uz parabolas -- funkcijas $y=x^2$ grafika. $N$ ir punkts uz taisnes -- funkcijas $y=x-4$ grafika. Atrast $MN$ mazāko iespējamo vērtību.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 34.9. zīm.

![](LV.NOL.1984.10.4A.png){ width=200px }

34.9. zīm.

Atradīsim pieskari parabolai, kas paralēla taisnei $y=x-4$. Tad attālums starp pieskaršanās punktu $M$ un tā projekciju $N$ uz taisnes $y=x-4$ būs meklētais mazākais attālums.

Lai atrastu punktu $M$, jāatrod punkts, kurā funkcijas atvasinājums ir $1$.

$$
(x^2)'=2x=1 \Rightarrow x=\frac{1}{2},\ y=\frac{1}{4}.
$$

Rakstām taisnes vienādojumu, kas iet caur punktu $M$ perpendikulāri taisnei $y=x-4$:

$$
y-\frac{1}{4}=-\left(x-\frac{1}{2}\right) \Rightarrow y+x-\frac{3}{4}=0.
$$

Lai atrastu punkta $N$ koordinātes, risinām sistēmu

$$
\begin{cases}
y+x-\frac{3}{4}=0,\\
y=x-4
\end{cases}
\Rightarrow x=2\frac{3}{8},\ y=-1\frac{5}{8}.
$$

Tālāk atrodam attālumu starp punktiem $M$ un $N$:
$$
MN=\sqrt{\left(2\frac{3}{8}-\frac{1}{2}\right)^2+\left(-1\frac{5}{8}-\frac{1}{4}\right)^2}
=\sqrt{\left(\frac{15}{8}\right)^2+\left(-\frac{15}{8}\right)^2}
=\frac{15\sqrt{2}}{8}.
$$


# <lo-sample/> LV.NOL.1984.10.5

Pierādīt, ka eksistē

**(A)** divciparu,

**(B)** trīsciparu,

**(C)** desmitciparu,

**(D)** $n$-ciparu ($n\ge 1$) skaitlis $A$ ar īpašību: skaitļu $A$ un $2A$ ciparu summas ir vienādas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionType:D: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Divciparu skaitlis ar prasīto īpašību ir skaitlis $18$.

**(B)** Trīsciparu skaitlis ar prasīto īpašību ir, piemēram, $918$.

**(C)** Desmitciparu skaitlis ar prasīto īpašību ir, piemēram, $1818181818$.

**(D)** Par $2k$-ciparu skaitli var ņemt skaitli $\underbrace{1818\ldots18}_{k\ \text{reizes }18}$.

Par $(2k+1)$-ciparu skaitli var ņemt skaitli $9\underbrace{1818\ldots18}_{k\ \text{reizes }18}$.


# <lo-sample/> LV.NOL.1984.11.1

Vai eksistē tāds $x$, ka $0<\sin x<\frac{1}{10}$ un $\sin 3x>\frac{1}{3}$?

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

Izmantojot formulas, iegūstam

$$
\begin{aligned}
\sin 3x&=\sin(2x+x)=\sin 2x\cdot \cos x+\cos 2x\cdot \sin x=\\
&=2\sin x\cdot \cos^2 x+\sin x\cdot (1-2\sin^2 x)=\\
&=2\sin x\cdot (1-\sin^2 x)+\sin x\cdot (1-2\sin^2 x)=\\
&=3\sin x-4\sin^3 x.
\end{aligned}
$$

Ja $0<\sin x<\frac{1}{10}$, tad $\sin 3x<3\sin x$. Tāpēc $\sin 3x<\frac{3}{10}$, un nevar izpildīties nevienādība $\sin 3x>\frac{1}{3}$.


# <lo-sample/> LV.NOL.1984.11.2

Izliektam daudzskaldnim ir $n$ skaldnes, un tās visas ir trijstūri. Kāda var būt $n$ vērtība?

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

Viegli pierādīt, ka $n$ jābūt pāra skaitlim; tiešām, ja daudzskaldnim ir $s$ šķautņu, tad jāizpildās vienādībai $3n=2s$. No šejienes seko, ka $n$ ir pāra skaitlis.

Skaidrs, ka $n\ge 4$. Piemēru ar $n=4$ dod trijstūra piramīda.

Ja $n=2k$, $k\ge 3$, tad ar pamatiem savienojam divas regulāras $k$-stūru piramīdas, un izveidosies $n$-skaldnis, kam visas skaldnes ir trijstūri.

Atbilde: $n$ -- jebkurš pāra skaitlis, kas lielāks par $2$.


# <lo-sample/> LV.NOL.1984.11.3

Izliektā četrstūrī $ABCD$ diagonāles ir savstarpēji perpendikulāras.

**(A)** pierādīt, ka malu viduspunkti atrodas uz vienas riņķa līnijas,

**(B)** pierādīt, ka uz šīs pašas riņķa līnijas atrodas arī katras malas viduspunkta ortogonālā projekcija uz pretējās malas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Apzīmēsim malu viduspunktus ar $E$, $F$, $G$, $H$ (skat. 34.10. zīm.).

![](LV.NOL.1984.11.3A.png){ width=250px }

34.10. zīm.

No trijstūra viduslīniju īpašībām seko, ka $EF \parallel AC \parallel HG$ un $EH \parallel BD \parallel FG$; tā kā $AC \perp BD$, tad $EFGH$ ir taisnstūris. Tātad ap to var apvilkt riņķa līniju, kuras diametri ir $EG$ un $HF$.

**(B)** Tā kā $\angle HMF = 90^{\circ}$, tad arī $M$ atrodas uz šīs riņķa līnijas. Līdzīgi pierāda, ka arī pārējās projekcijas atrodas uz šīs riņķa līnijas.


# <lo-sample/> LV.NOL.1984.11.4

Dots, ka $p$, $q$, $\sqrt{p}+\sqrt{q}$ ir racionāli skaitļi. Pierādīt, ka arī $\sqrt{p}$ un $\sqrt{q}$ ir racionāli skaitļi.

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

Apgalvojums seko no vienādībām
$$
\sqrt{p}=\frac{\left(\sqrt{p}+\sqrt{q}\right)^2+(p-q)}{2\cdot\left(\sqrt{p}+\sqrt{q}\right)}
$$
un
$$
\sqrt{q}=\left(\sqrt{p}+\sqrt{q}\right)-\sqrt{p}.
$$


# <lo-sample/> LV.NOL.1984.11.5

Ar $[a]$ apzīmējam skaitļa $a$ veselo daļu. Definējam skaitļu virkni $a_n$, $n=1,2,3,\ldots$, ar formulu
$$
a_n=\left[\sqrt{n}+\frac{1}{2}\right]+n.
$$

**(A)** Vai skaitlis $10$ ir šīs virknes loceklis?

**(B)** Vai skaitlis $100$ ir šīs virknes loceklis?

**(C)** Uzrādīt bezgalīgi daudzus naturālus skaitļus, kas nav šīs virknes locekļi.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaidrs, ka virkne $(a_n)$ ir stingri augoša.

**(A)** $a_7=\left[\sqrt{7}+\frac{1}{2}\right]+7=3+7=10$.

**(B)** Skaitlis $100$ nav aplūkojamās virknes loceklis, jo
$$
a_{90}=\left[\sqrt{90}+\frac{1}{2}\right]+90=99,\ \text{bet}\ a_{91}=\left[\sqrt{91}+\frac{1}{2}\right]+91=101.
$$

**(C)** Neviens naturāla skaitļa kvadrāts nav aplūkojamās virknes loceklis. Tiešām
$$
a_{k^2+k}=\left[\sqrt{k^2+k}+\frac{1}{2}\right]+\left(k^2+k\right)=k^2+2k<(k+1)^2,
$$
bet
$$
a_{k^2+k+1}=\left[\sqrt{k^2+k+1}+\frac{1}{2}\right]+\left(k^2+k+1\right)=(k+1)+\left(k^2+k+1\right)=k^2+2k+2>(k+1)^2.
$$
