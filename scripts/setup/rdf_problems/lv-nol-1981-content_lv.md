# <lo-sample/> LV.NOL.1981.4.1

Atrast lielāko piecciparu skaitli, kas dalās ar $3$ un kam visi cipari dažādi.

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

Lielākais piecciparu skaitlis, kas sastāv no dažādiem cipariem, ir $98765$; tas, dalot ar $3$, dod atlikumā $2$. Nākošais lielākais piecciparu skaitlis, kas sastāv no dažādiem cipariem, ir $98764$; tas, dalot ar $3$, dod atlikumā $1$. Nākošais lielākais piecciparu skaitlis, kas sastāv no dažādiem cipariem, ir **$98763$**; tas dalās ar $3$ un ir meklētais skaitlis.


# <lo-sample/> LV.NOL.1981.4.2

Kā jāizvēlas “$+$” un “$-$“ zīmes skaitļu priekšā, lai pastāvētu vienādība

$$81=\pm 64\pm 32\pm 16\pm 8\pm 4\pm 2\pm 1\ ?$$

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

Zīmes jāizvēlas šādi:
$$
81=64+32-16+8-4-2-1.
$$


# <lo-sample/> LV.NOL.1981.4.3

Kādā mēnesī trīs trešdienas bija pāru datumos. Kāda nedēļas diena bija šī mēneša $18.$ datums?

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

Ja kāda no mēneša trešdienām ir pāra datums, tad nākošā ir nepāra datums, un otrādi. Apzīmēsim ar $n$ mēneša pirmās trešdienas, kurai ir pāra datums, datumu. Tad nākošās “pāra” trešdienas datums ir $n+14$, bet trešās “pāra” trešdienas datums ir $n+28$. Tā kā $n+28 \leq 31$, tad $n \leq 3$. Ievērojot, ka $n$ ir pāra skaitlis, iegūstam, ka $n=2$. Tātad mēneša $2.$ un $16.$ datumi ir trešdienas, bet $18.$ datums ir piektdiena.


# <lo-sample/> LV.NOL.1981.4.4

$49$ punkti izvietoti kvadrātiska režģa virsotnēs (skat. 31.1. zīm.) Cik ir kvadrātu ar visām virsotnēm šajos punktos, kuru malas paralēlas režģa līnijām?

![](LV.NOL.1981.4.4.png){ width=100px }

31.1. zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

![](LV.NOL.1981.4.4A.png){ width=100px }

31.5. zīm.

Apzīmēsim ar $A$ viena no iespējamo kvadrātu virsotnēm.

Aplūkosim kvadrātus $1 \cdot 1$. Šādu kvadrātu virsotne $A$ var atrasties vienā no $6 \cdot 6 = 36$ atzīmētajiem punktiem (skat. 31.5. zīm.).

Tātad pavisam ir $36$ kvadrāti $1 \cdot 1$. Līdzīgi pamato, ka ir $5 \cdot 5 = 25$ kvadrāti $2 \cdot 2$, $16$ kvadrāti $3 \cdot 3$, $9$ kvadrāti $4 \cdot 4$, $4$ kvadrāti $5 \cdot 5$ un $1$ kvadrāts $6 \cdot 6$.

Kopā ir
$$36+25+16+9+4+1=91$$
kvadrāts.


# <lo-sample/> LV.NOL.1981.4.5

Pierādīt, ka kubu var sagriezt $148$ kubos.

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

Sākumā sadalām kubu $4 \cdot 4 \cdot 4 = 64$ vienādos kubos. Tad vienu no mazajiem kubiem vēlreiz sadalām $64$ mazākos kubiņos. Kubiņu skaits palielinās par $63$ (rodas $64$ jauni kubiņi, bet pazūd vecais). Tagad kubs sadalīts $127$ kubos. Vienu no tiem sadalām $2\cdot2\cdot2=8$ mazākos kubiņos, tagad kubs sadalīts $127+7=134$ kubos; vēlreiz vienu no sadalījuma kubiem sadalām $8$ kubos: iegūstam sadalījumu no $141$ kuba. Pēdējo reizi sadalām vienu no kubiem $8$ kubos un iegūstam prasīto kuba sadalījumu $148$ kubos.


# <lo-sample/> LV.NOL.1981.5.1

Pierādīt, ka skaitlis $\underbrace{111\ldots 11}_{27\text{ vieninieki}}$ dalās ar $27$.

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

Ievērosim, ka izpildās vienādība
$$\underbrace{111\ldots11}_{27\ \text{vieninieki}}=111\cdot\underbrace{1001001\ldots001}_{9\ \text{vieninieki}}$$
No dalāmības pazīmēm ar $3$ un $9$ seko, ka pirmais reizinātājs dalās ar $3$, bet otrais ar $9$; tātad viss reizinājums dalās ar $27$.


# <lo-sample/> LV.NOL.1981.5.2

Jānim bija vairākas divdesmitkapeiku un vairākas piecpadsmitkapeiku monētas. Piekto daļu savas naudas – divas monētas Jānis atdeva māsai, pusi no atlikušās naudas – trīs monētas – samaksāja par teātra biļeti. Cik naudas Jānim bija sākumā?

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

Iespējami trīs gadījumi:

1) Jānis atdeva māsai $30$ kapeikas; tad sākumā viņam bija $30\cdot5=150$ kapeikas, atlika $120$ kapeikas. Puse no atlikuma – $60$ kapeikas varētu būt $3$ divdesmitkapeiku monētas.

2) Jānis atdeva māsai $35$ kapeikas; tad sākumā viņam bija $35\cdot5=175$ kapeikas, atlika $140$ kapeikas. Bet puse no atlikuma – $70$ kapeikas nevar būt trīs norādīto monētu summa.

3) Jānis atdeva māsai $40$ kapeikas; tad sākumā viņam bija $40\cdot5=200$ kapeikas, atlika $160$ kapeikas. Bet puse no atlikuma – $80$ kapeikas nevar būt trīs norādīto monētu summa.

Atbilde: Jānim sākumā bija $150$ kapeikas.


# <lo-sample/> LV.NOL.1981.5.3

Vai var astoņstūra virsotnēs ierakstīt skaitļus no $1$ līdz $8$ (katrā virsotnē – citu skaitli) tā, lai, katrai malai aprēķinot tās galos ierakstīto skaitļu starpību, visas astoņas iegūtās starpības būtu dažādas?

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

Astoņstūrim ir $8$ malas; tātad tiks aplūkotas $8$ starpības. Tās var pieņemt tikai $7$ dažādas vērtības no $1$ līdz $7$. No Dirihle principa seko, ka vismaz divas no starpībām būs vienādas.


# <lo-sample/> LV.NOL.1981.5.4

Kā sagriezt kvadrātu $5$ daļās, no kurām viena ir trijstūris, otra – četrstūris, trešā – piecstūris, ceturtā – sešstūris un piektā – septiņstūris.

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

To var izdarīt, piemēram tā, kā parādīts 31.6. zīm.

![](LV.NOL.1981.5.4A.png){ width=150px }

31.6. zīm.


# <lo-sample/> LV.NOL.1981.5.5

Ciemā ir $7$ mājas. Tās ar šoseju savieno ceļi, kā parādīts 31.2. zīmējumā.

![](LV.NOL.1981.5.5.png){ width=150px }

31.2. zīm.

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

Pieturu jāceļ 31.7. zīm. norādītajā punktā $P$.

Tiešām, ja pieturu pārnestu uz augšu par attālumu $a$, tad attālums līdz $5$ mājām palielinātos par $a$, bet līdz diviem ciemiem samazinātos ne vairāk kā par $a$; tātad attālumu summa palielinātos (ne mazāk kā par $3a$).

![](LV.NOL.1981.5.5A.png){ width=150px }

31.7. zīm.

Ja pieturu pārnestu uz leju par attālumu $a$, tad attālums līdz $4$ mājām palielinātos par $a$, bet līdz $3$ ciemiem samazinātos ne vairāk kā par $a$; tātad attālumu summa palielinātos (ne mazāk kā par $a$).


# <lo-sample/> LV.NOL.1981.6.1

Vai eksistē galīga punktu kopa, kas attēlojas pati par sevi, pagriežot to ap centru $O$ par $43^{\circ}$ lielu leņķi? (Kopai jāsatur vairāk par vienu punktu).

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

Jā, tāda kopa eksistē. Riņķa līniju ar centru punktā $O$ un rādiusu $1$ sadalīsim $360$ vienādos lokos (viens loks būs $1^{\circ}$ liels). Loku galapunktu kopu apzīmēsim ar $M$. Tad, pagriežot kopu $M$ ap centru $O$ par jebkuru veselu grādu lielu leņķi, šī kopa attēlosies sevī.


# <lo-sample/> LV.NOL.1981.6.2

Uz skaitļu ass ar punktiem $A,B,C,D,E,F$ attēloja skaitļus $0,1,x,-x,x^2,x^3$ (nav dots, ka tieši tādā secībā).

![](LV.NOL.1981.6.2.png){ width=350px }

31.3. zīm.

Pēc tam punktus pārbīdīja pa skaitļu asi tā, ka to kārtība nemainījās, bet attālumi starp tiem kaut kā mainījās (skat. 31.3. zīmē.)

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

**(A)** No 31.8. zīmējuma redzams, ka skaitlis $(-x)$, ko attēloja punkts $E$, ir lielāks par skaitli $x$, tātad $x$ ir negatīvs skaitlis.

![](LV.NOL.1981.6.2A.png){ width=350px }

31.8. zīm.

**(B)** No **(A)** punkta seko, ka starp dotajiem skaitļiem ir tieši divi negatīvi skaitļi: $x$ un $x^3$. Tātad trešais punkts no kreisās puses – $C$ apzīmē skaitli $0$. Līdz ar to $A$ apzīmē $x^3$. Tā kā $x^3>x$, tad

$$
x\cdot (x^2-1)>0 \quad \Rightarrow \quad x^2-1>0 \quad \Rightarrow \quad x^2>1.
$$

Tas nozīmē, ka $D$ apzīmē skaitli $1$, bet $F$ apzīmē skaitli $x^2$.


# <lo-sample/> LV.NOL.1981.6.3

Katrā mazajā trijstūrītī (skat. 31.4. zīm.) atrodas viena figūriņa.

![](LV.NOL.1981.6.3.png){ width=150px }

31.4. zīm.

Tās novāca nost un pēc tam atkal kaut kā citādi novietoja pa vienai figūrai katrā trijstūrītī. Vai var gadīties tā, ka katra figūriņa nonāca blakus tam trijstūrītim, kurā atradās sākumā?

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

Nē, tā nevar būt. Pieņemsim pretējo, ka katra figūra nonāca blakus lauciņā. Iekrāsosim trijstūrīšus tā, kā parādīts 31.9. zīmējumā. Tad figūras, kas atradās uz melnajiem lauciņiem (tādu ir $10$), pēc pārvietošanas nonāca baltajos lauciņos (tādu ir $6$), jo melnajiem trijstūrīšiem nav kopīgu malu. Taču nav iespējams novietot $10$ figūras sešos lauciņos pa vienai.

![](LV.NOL.1981.6.3A.png){ width=150px }

31.9. zīm


# <lo-sample/> LV.NOL.1981.6.4

Pa apli izvietotas $10$ monētas (skat. 31.4. zīm.).

![](LV.NOL.1981.6.4.png){ width=200px }

31.4.

Ar vienu gājienu atļauts mainīt vietām jebkuras $2$ monētas, starp kurām atrodas viena cita.

Pierādīt, ka, vairākas reizes atkārtojot šo operāciju, monētas var sakārtot kārtībā, kas pretēja dotajai (numuri pieaugs pretēji pulksteņa rādītāja kustības virzienam).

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

Divu skaitļu $x$ un $y$ apmainīšanu vietām apzīmēsim šādi: $x \leftrightarrow y$.

Izpildīsim šādu pārveidojumu sēriju:

$$2 \leftrightarrow 10,\ 1 \leftrightarrow 3,\ 3 \leftrightarrow 9,\ 1 \leftrightarrow 9.$$

Iegūsim situāciju, kāda parādīta 31.10. zīm.

![](LV.NOL.1981.6.4A.png){ width=200px }

31.10.

Tālāk izpildīsim šādu pārveidojumu sēriju:

$$5 \leftrightarrow 7,\ 4 \leftrightarrow 6,\ 4 \leftrightarrow 8,\ 6 \leftrightarrow 8.$$

Rezultātā iegūsim prasīto situāciju.


# <lo-sample/> LV.NOL.1981.6.5

Dots naturāls skaitlis $n$. Pierādīt, ka abi skaitļi $2n+5$ un $3n+8$ vienlaicīgi nedalās ne ar kādu naturālu skaitli, kas lielāks par $1$.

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

Pieņemsim, ka $2n+5$ un $3n+8$ dalās ar kādu naturālu skaitli $m$. Tad ar $m$ dalās arī skaitlis $3\cdot(2n+5)-2\cdot(3n+8)=1$. Tātad $m=1$.


# <lo-sample/> LV.NOL.1981.7.1

Īsta pozitīva daļskaitļa skaitītājs ir $3$ reizes mazāks par saucēju. Ja skaitītājam pieskaita $1$, bet no saucēja atņem $1$, iegūst skaitli $1$.

Atrast sākumā doto daļskaitli.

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

Doto daļu var uzrakstīt formā $\dfrac{a}{3a}$. No dotā iegūstam:

$$a+1=3a-1 \Rightarrow a=1,$$

tātad meklētā daļa ir $\dfrac{1}{3}$.


# <lo-sample/> LV.NOL.1981.7.2

Pierādīt nevienādību

$$
x^6y+xy^6 \geq x^5y^2+x^2y^5,
$$

ja $x$ un $y$ – pozitīvi skaitļi.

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

Pārveidojot nevienādību, iegūstam

$$
xy(x-y)(x^4-y^4)\ge 0.
$$

Ja $x\ge y$, tad $x-y\ge 0$, $x^4-y^4\ge 0$, un viss reizinājums ir nenegatīvs. Pretējā gadījumā $x-y<0$, $x^4-y^4<0$, un viss reizinājums ir pozitīvs. Nevienādība pierādīta.


# <lo-sample/> LV.NOL.1981.7.3

Atrast vislielāko pozitīvo skaitli, ar kuru dalās katrs skaitlis, kas satur visus ciparus (katru tieši vienu reizi).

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

Meklējamais skaitlis ir $9$. Tiešām, ar $9$ dalās visi skaitļi, kas satur katru ciparu tieši vienu reizi, jo tā ciparu summa $45$ dalās ar $9$.

Ja $k$ ir skaitlis, ar kuru dalās visi “dažādciparu” skaitļi, tad ar $k$ dalās skaitļi $9876543210$ un $9876543201$, tātad ar $k$ dalās arī šo skaitļu starpība – skaitlis $9$. Tātad $k\le 9$.


# <lo-sample/> LV.NOL.1981.7.4

Cik virsotņu ir izliektam daudzstūrim, kuram diagonāļu ir $14$ reizes vairāk nekā malu?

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

Ja daudzstūrim diagonāļu ir $14$ reizes vairāk nekā malu, tad arī no katras virsotnes iziet $14$ reizes vairāk diagonāļu nekā malu. Tātad no vienas virsotnes iziet $28$ diagonāles. Tātad daudzstūrim ir $31$ virsotne (izejas virsotne, divu izejošo malu galapunkti, $28$ izejošo diagonāļu galapunkti).


# <lo-sample/> LV.NOL.1981.7.5

Plaknē doti $1981$ punkti, nekādi $3$ no kuriem neatrodas uz vienas taisnes, nekādi $4$ – uz vienas riņķa līnijas.

Pierādīt, ka var novilkt riņķa līniju, kas iet caur trim no šiem punktiem un kuras iekšpusē ir tieši $1000$ no dotajiem punktiem.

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

Uzzīmējam riņķa līniju, kas iet caur diviem punktiem $A$ un $B$ (visiem pārējiem punktiem jāatrodas vienā pusē no taisnes $AB$), un satur visus pārējos punktus. Tad pakāpeniski samazinām tās rādiusu, līdz $AB$ kļūs par tās diametru, pēc tam palielinām riņķa līniju otrā virzienā (punkti $A$ un $B$ pieder visām šīm riņķa līnijām). Tā kā sākumā šī riņķa līnija saturēja visus dotos punktus, bet beigās nevienu, tad kaut kādā brīdī tā gāja caur kaut kādu trešo punktu $C$ un saturēja tieši $1000$ no dotajiem punktiem (skat. 31.11. zīm.).

![](LV.NOL.1981.7.5A.png){ width=350px }

31.11. zīm.


# <lo-sample/> LV.NOL.1981.8.1

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
x^2-xy+y^2=13,\\
x+y=5.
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

Ievietojot $y=5-x$ pirmajā vienādojumā, iegūstam

$$
\begin{aligned}
x^2-x(5-x)+(5-x)^2&=13 \quad \Leftrightarrow\\
3x^2-15x+12&=0 \quad \Leftrightarrow\\
x_1&=1,\ x_2=4.
\end{aligned}
$$

Atbilde: $\{(1,4),(4,1)\}$.


# <lo-sample/> LV.NOL.1981.8.2

Aritmētiskā progresijā $a_1,a_2,\ldots,a_{1981}$ nepāra vietās esošo locekļu summa vienāda ar pāra vietās esošo locekļu summu, t. i.,
$$
a_1+a_3+a_5+\ldots+a_{1981}=a_2+a_4+\ldots+a_{1980}.
$$
Aprēķināt šīs progresijas visu $1981$ locekļu summu.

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

Acīmredzot, gan pāra vietās esošie locekļi, gan nepāra vietās esošie locekļi veido aritmētiskās progresijas. Tāpēc no dotā iegūstam

$$
\frac{a_1+a_{1981}}{2}\cdot 991=\frac{a_2+a_{1980}}{2}\cdot 990.
$$

Tā kā $a_1+a_{1981}=a_2+a_{1980}=c$, tad $c\cdot 991=c\cdot 990 \Rightarrow c=0$. Tāpēc arī meklējamā summa $\frac{a_1+a_{1981}}{2}\cdot 1981$ ir vienāda ar $0$.


# <lo-sample/> LV.NOL.1981.8.3

Izliekta četrstūra diagonāļu garumi ir $d_1$ un $d_2$, bet šaurais leņķis starp diagonālēm ir $\alpha$. Pierādīt, ka četrstūra laukums ir $\frac{1}{2}d_1d_2\sin\alpha$.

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

Aplūkosim 31.3. zīmējumu.

![](LV.NOL.1981.8.3A.png){ width=250px }

31.3. zīm.

No trijstūra laukuma formulas iegūstam

$$
\begin{aligned}
S_{ABCD}&=S_{AOB}+S_{BOC}+S_{COD}+S_{DOA}=\\
&\frac{1}{2}AO\cdot BO\cdot \sin\alpha+\frac{1}{2}BO\cdot CO\cdot \sin(180^{\circ}-\alpha)+\\
&\frac{1}{2}CO\cdot DO\cdot \sin\alpha+\frac{1}{2}DO\cdot AO\cdot \sin(180^{\circ}-\alpha)=\\
&\frac{1}{2}\sin\alpha\cdot (AO+CO)\cdot (BO+DO)=\frac{1}{2}d_1d_2\sin\alpha.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1981.8.4

Dots, ka $a$, $b$ un $c$ -- dažādi skaitļi. Pierādīt, ka vienādojumam
$$
(x-a)(x-b)+(x-a)(x-c)+(x-b)(x-c)=0
$$
ir divas reālas saknes.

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

Varam uzskatīt, ka $a<b<c$. Vienādojuma kreisās puses izteiksmi apzīmēsim ar $f(x)$. Tad

$$
\begin{aligned}
f(a)&=(a-b)(a-c)>0,\\
f(b)&=(b-a)(b-c)<0,\\
f(c)&=(c-a)(c-b)>0.
\end{aligned}
$$

Tātad polinomam $f(x)$ ir divas reālas saknes; viena -- intervālā $(a,b)$, otra -- intervālā $(b,c)$.


# <lo-sample/> LV.NOL.1981.8.5

**(A)** Sadalīt visus naturālos skaitļus no $1$ līdz $8$ divās grupās bez kopīgiem elementiem tā, lai pirmās grupas skaitļu summa būtu vienāda ar otrās grupas skaitļu summu un pirmās grupas skaitļu kvadrātu summa būtu vienāda ar otrās grupas skaitļu kvadrātu summu.

**(B)** Sadalīt visus naturālos skaitļus no $1$ līdz $16$ divās grupās bez kopīgiem elementiem tā, lai pirmās grupas skaitļu summa būtu vienāda ar otrās grupas skaitļu summu, pirmās grupas skaitļu kvadrātu summa būtu vienāda ar otrās grupas skaitļu kvadrātu summu un pirmās grupas skaitļu kubu summa būtu vienāda ar otrās grupas skaitļu kubu summu.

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

**(A)** Der šādas skaitļu grupas: $\{1,4,6,7\}$ un $\{2,3,5,8\}$.

Skaitļu summas abās grupās ir $18$, bet skaitļu kvadrātu summas ir $102$.

**(B)** Der šādas skaitļu grupas:

$\{1,4,6,7,10,11,13,16\}$ un $\{2,3,5,8,9,12,14,15\}$.


# <lo-sample/> LV.NOL.1981.9.1

Skaitļi $a$, $b$ un $c$ dotajā kārtībā ir pirmais, otrais un trešais loceklis gan aritmētiskajā, gan ģeometriskajā progresijā. Aritmētiskās progresijas ceturtais loceklis ir $5$. Aprēķināt ģeometriskās progresijas ceturto locekli.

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

Ja ģeometriskās progresijas kvocients ir $q$, tad $b=aq$, $c=aq^2$; iegūstam vienādojumu $a+aq^2=2aq$. Tā kā $a\ne0$, tad $q^2-2q+1=0\Rightarrow q=1$. Tāpēc ģeometriskā progresija (un arī aritmētiskā) ir konstanta.

Tātad meklējamais skaitlis ir $5$.


# <lo-sample/> LV.NOL.1981.9.2

Kuba $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir paralēlas; $ABCD$ ir kuba skaldne. Konstruēt šķēlumu, kas iet caur $B_1$ un šķautņu $AA_1$ un $CD$ viduspunktiem. Skat. 31.1. zīm.

![](LV.NOL.1981.9.2.png){ width=200px }

31.1. zīm.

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

Skat. 31.4. zīm.

![](LV.NOL.1981.9.2A.png){ width=300px }

31.4. zīm.

Konstrukcijas gaita:

1) $K=(NS)\cap(AB)$;

punkts $K$ pieder šķēluma plaknei, jo punkti $N$ un $S$ pieder šķēluma plaknei;

2) $M=(KB_1)\cap(AA_1)$;

punkts $M$ pieder šķēluma plaknei, jo punkti $K$ un $B_1$ pieder šķēluma plaknei;

3) $T=(NS)\cap(BC)$;

punkts $T$ pieder šķēluma plaknei, jo punkti $N$ un $S$ pieder šķēluma plaknei;

4) $L=(TB_1)\cap(CC_1)$;

punkts $L$ pieder šķēluma plaknei, jo punkti $T$ un $B_1$ pieder šķēluma plaknei.

Meklētais šķēlums ir piecstūris $B_1LSNM$.


# <lo-sample/> LV.NOL.1981.9.3

No koordinātu sistēmas $Oxy$ sākumpunkta $(0,0)$ izrāpo skudra. Vispirms tā norāpo attālumu $1$ $Ox$ ass virzienā, nonākot punktā $(1,0)$. Pēc tam skudra pagriežas par $90^{\circ}$ pa kreisi un norāpo jaunajā virzienā attālumu $\frac{1}{2}$, nonākot punktā $\left(1,\frac{1}{2}\right)$. Pēc tam skudra atkal pagriežas par $90^{\circ}$ pa kreisi un norāpo jaunajā virzienā attālumu $\frac{1}{4}$, nonākot punktā $\left(\frac{3}{4},\frac{1}{2}\right)$, utt. Skudra turpina kustību, pēc katra taisnveida posma pagriežoties pa kreisi par $90^{\circ}$ un jaunajā virzienā norāpojot divas reizes īsāku ceļu nekā iepriekšējā virzienā.  
Atrast tā punkta koordinātes, kuram skudra pakāpeniski tuvojas.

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

Skudras pārvietošanās $Ox$ ass virzienā ietekmē vienīgi pirmais, trešais, piektais, ... , posmi. Skudra $Ox$ ass virzienā pārvietosies par attālumu

$$
1-\frac{1}{4}+\frac{1}{16}-\frac{1}{64}+\cdots=\frac{1}{1-\left(-\frac{1}{4}\right)}=\frac{4}{5}.
$$

Līdzīgi pierāda, ka skudras pagriezienu punktu ordinātes tiecas uz

$$
\frac{1}{2}-\frac{1}{8}+\frac{1}{32}-\frac{1}{128}+\cdots=\frac{\frac{1}{2}}{1-\left(-\frac{1}{4}\right)}=\frac{2}{5}.
$$

Tātad skudras pagriezienu punktu virkne tiecas uz punktu $\left(\frac{4}{5},\frac{2}{5}\right)$. Tā kā attālumi starp diviem viens otram sekojošiem pagrieziena punktiem tiecas uz $0$, un skudra starp tiem kustās pa taisni, tad skudra pakāpeniski tuvojas šim punktam.


# <lo-sample/> LV.NOL.1981.9.4

Vai eksistē bezgalīga ciparu virkne $a_1,a_2,a_3,\ldots$, kas vienlaicīgi apmierina divas šādas īpašības:

**(A)** sākot no kādas vietas (bet ne no sākuma), šī virkne satur visus skaitļa $\sqrt{2}=1{,}4142\ldots$ ciparus tādā kārtībā, kādā tie parādās $\sqrt{2}$ pierakstā (t.i., eksistē tāds $n$, ka $a_n=1$, $a_{n+1}=4$, $a_{n+2}=1$, $a_{n+3}=4$, $a_{n+4}=2,\ldots$);

**(B)** sākot no kādas vietas, skaitļa $\sqrt{2}$ ciparu virkne satur visus virknes $(a_n)$ ciparus tādā kārtībā, kādā tie parādās virknē $(a_n)$?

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

Nē, neeksistē. Pieņemsim pretējo, ka tāda virkne $\left(a_k\right)$ eksistē. Sāksim izrakstīt pēc kārtas virknē visus skaitļa $\sqrt{2}$ ciparus. Fiksēsim to brīdi, kad mēs sākam rakstīt virknes $\left(a_k\right)$ ciparus. No šī brīža, kaut arī mēs joprojām izrakstām $\sqrt{2}$ ciparus, varam uzskatīt, ka izrakstām virknes $\left(a_k\right)$ ciparus. Eksistē brīdis, kad, izrakstīdami virknes $\left(a_k\right)$ ciparus, mēs sāksim izrakstīt $\sqrt{2}$ ciparus.

Pieņemsim, ka līdz šim brīdim izrakstīti cipari $c_1, c_2, \ldots, c_n$. Tālāk atkal tiks izrakstīti cipari $c_1, c_2, \ldots, c_n$ utt., t.i., $\sqrt{2}$ ciparu virkne ir periodiska. Bet tas ir pretrunā ar to, ka $\sqrt{2}$ ir iracionāls skaitlis.


# <lo-sample/> LV.NOL.1981.9.5

Kādā mežā dzīvo triju dažādu veidu rūķīši: votivapas, šillišallas un puikas. Daži no viņiem savā starpā draudzējas. Ir zināms, ka izpildās šādi četri nosacījumi (sauksim tos par aksiomām):

**A1.** Ja kāds votivapa $v$ un kāds puika $p$ draudzējas ar vienu un to pašu šillišallu $s$, tad $v$ un $p$ draudzējas savā starpā.  
**A2.** Ja vieni un tie paši divi dažādi votivapas draudzējas ar šillišallu $s$ un puiku $p$, tad $s$ un $p$ draudzējas savā starpā.  
**A3.** Ja divi šillišallas $s_1$ un $s_2$ draudzējas savā starpā, tad var atrast votivapu, kas draudzējas gan ar $s_1$, gan ar $s_2$.  
**A4.** Katram votivapam $v$ un katram šillišallam $s$ var atrast tādu puiku $p$, ka $p$ draudzējas gan ar $v$, gan ar $s$.

Pierādīt šādu teorēmu:  
Ja trīs dažādi šillišallas visi pa pāriem savā starpā draudzējas un, ja nav votivapas, kas draudzējas ar tiem visiem trim, tad ir tāds puika, kas draudzējas ar visiem trim šillišallām.

Katru reizi, kad spriedumā tiek izmantota kāda no aksiomām, tas jānorāda.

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

Rūķīšus apzīmēsim ar punktiem; ja divi rūķīši draudzējas, savienosim atbilstošos punktus ar līniju.

Aplūkosim trīs dažādas šillišallas $s_1, s_2$ un $s_3$, kas visi draudzējas savā starpā. Pēc aksiomas $A3$ eksistē votivapa $v_1$, kas draudzējas ar $s_2$ un $s_3$, votivapa $v_2$, kas draudzējas ar $s_1$ un $s_3$, un votivapa $v_3$, kas draudzējas ar $s_1$ un $s_2$. Ja kaut divi no votivapām $v_1, v_2$ un $v_3$ ir viens un tas pats votivapa, tad tas ir votivapa, kas draudzējas ar visiem trim šillišallām. Tāpēc aplūkosim gadījumu, kad $v_1, v_2$ un $v_3$ -- dažādi rūķīši. Iegūstam 31.5. zīm. parādīto ainu:

![](LV.NOL.1981.9.5A.png){ width=200px }

31.5. zīm.

Pēc aksiomas $A4$ eksistē tāds puika $p$, kas draudzējas ar votivapu $v_3$ un šillišallu $s_3$. Iegūstam ainu:

![](LV.NOL.1981.9.5B.png){ width=200px }

31.6. zīm.

Tā kā $p$ un $v_1$ draudzējas ar šillišallu $s_3$, tad pēc aksiomas $A1$ $p$ draudzējas ar $v_1$.

Līdzīgi pierāda, ka $p$ draudzējas $v_2$. Iegūstam ainu:

![](LV.NOL.1981.9.5C.png){ width=200px }

31.7. zīm.

Tā kā $v_3$ un $v_1$ draudzējas ar $s_2$ un ar $p$, tad pēc aksiomas $A2$ $p$ draudzējas ar $s_2$.

Līdzīgi pierāda, ka $p$ draudzējas ar $s_1$.

Tātad $p$ draudzējas ar visām šillišallām $s_1$, $s_2$ un $s_3$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.NOL.1981.10.1

Telpā dotas divas šķērsas taisnes $t_1$ un $t_2$. Punkts $A$ pieder taisnei $t_1$, punkts $B$ pieder taisnei $t_2$. Punkta $A$ attālums līdz taisnei $t_2$ ir $a$, punkta $B$ attālums līdz taisnei $t_1$ ir $b$.

Pierādīt, ka attālums starp taisnēm $t_1$ un $t_2$ nepārsniedz $\sqrt{ab}$.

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

Attālums starp šķēršām taisnēm ir īsākais attālums starp punktiem $x$ un $y$, kur punkts $x$ pieder vienai taisnei, bet $y$ -- otrai. Apzīmēsim attālumu starp taisnēm $t_1$ un $t_2$ ar $d$. Uzskatīsim, ka $a \le b$. Tad

$$
d \le a = \sqrt{aa} \le \sqrt{ab}.
$$


# <lo-sample/> LV.NOL.1981.10.2

Pierādīt identitāti

$$\cos^2 \alpha+\cos^2(\alpha+120^{\circ})+\cos^2(\alpha-120^{\circ})=\frac{3}{2}.$$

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

Pārveidojam vienādības kreisās puses izteiksmi

$$
\begin{aligned}
&\cos^2 \alpha+\cos^2(\alpha+120^{\circ})+\cos^2(\alpha+240^{\circ})=\\
&\frac{1}{2}(\cos 2\alpha+1)+\frac{1}{2}(\cos(2\alpha+240^{\circ})+1)+\frac{1}{2}(\cos(2\alpha+120^{\circ})+1)=\\
&\frac{3}{2}+\frac{1}{2}(\cos 2\alpha+\cos(2\alpha+240^{\circ})+\cos(2\alpha+120^{\circ}))=\\
&\frac{3}{2}+\frac{1}{2}(\cos 2\alpha+2\cdot\cos(2\alpha+180^{\circ})\cdot\cos 60^{\circ})=\\
&\frac{3}{2}+\frac{1}{2}\left(\cos 2\alpha-2\cdot\cos 2\alpha\cdot\frac{1}{2}\right)=\frac{3}{2}.
\end{aligned}
$$

Identitāte pierādīta.


# <lo-sample/> LV.NOL.1981.10.3

Punktu kopas $M$ ortogonālās projekcijas uz trim savstarpēji perpendikulārām plaknēm visas ir tādas, kādas parādītas 31.2. zīmējumā.

![](LV.NOL.1981.10.3.png){ width=100px }

31.2. zīm.

(Punkti izvietoti kvadrātiska režģa virsotnēs).

Kāds ir mazākais iespējamais punktu skaits kopā $M$ ?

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

Tā kā no viena punkta vienā ortogonālajā projekcijā rodas tikai viens punkts - attēls, tad $M$ nevar saturēt mazāk nekā $9$ punktus. 31.8. zīmējumā parādīta $9$ punktu kopa, kas apmierina uzdevuma nosacījumus. Punkti novietoti kuba virsotnēs, centrā un šķautņu viduspunktos.

![](LV.NOL.1981.10.3A.png){ width=150px }

31.8. zīm.


# <lo-sample/> LV.NOL.1981.10.4

Dots, ka $a^2+b^2=c^2+d^2=1$. Pierādīt, ka

$$|ac-bd+ad+bc|\leq \sqrt{2}.$$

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

Izvēlēsimies leņķus $\alpha$ un $\beta$ tā, ka $\cos \alpha = a$, $\sin \alpha = b$, $\cos \beta = c$, $\sin \beta = d$. Tad

$$
\begin{aligned}
\left| ac - bd + ad + bc \right| & = \\
\left| \cos \alpha \cos \beta - \sin \alpha \sin \beta + \cos \alpha \sin \beta + \sin \alpha \cos \beta \right| & = \\
\left| \cos(\alpha+\beta) + \sin(\alpha+\beta) \right| & = \\
\sqrt{\left(\cos(\alpha+\beta)+\sin(\alpha+\beta)\right)^2} & = \sqrt{1+2\sin(\alpha+\beta)\cos(\alpha+\beta)} = \\
\sqrt{1+\sin 2(\alpha+\beta)} & \leq \sqrt{2}.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1981.10.5

Funkcija $f(x)$ definēta visiem reāliem $x$. Zināms, ka katram $x$ pastāv nevienādība $f(x)\leq x$, un zināms, ka katriem diviem skaitļiem $x$ un $y$ pastāv nevienādība

$$f(x+y)\leq f(x)+f(y).$$

Pierādīt, ka katram $x$ pastāv vienādība

$$f(x)=x.$$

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

Izmantojot dotās sakarības, patvaļīgam skaitlim $x$ iegūstam

$$
\begin{aligned}
0 & = f(x) - f(x) = f(2x-x) - f(x) = \\
& f(2x+(-x)) - f(x) \leq f(2x) + f(-x) - f(x) = \\
& f(x+x) + f(-x) - f(x) \leq f(x) + f(x) + f(-x) - f(x) = \\
& f(x) + f(-x) \leq f(x) + (-x) = f(x) - x \leq x - x = 0.
\end{aligned}
$$

Esam ieguvuši, ka $0 \leq f(x) - x \leq 0$; tātad $f(x)=x$ visiem $x$.


# <lo-sample/> LV.NOL.1981.11.1

Atrisināt vienādojumu

$$(\sin(x+y)+1)\cdot(2\sin(2x-y)+1)=6.$$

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

Pirmās iekavas vērtība atrodas starp $0$ un $2$; otrās iekavas vērtība atrodas starp $(-1)$ un $3$. Tāpēc vienādība var pastāvēt tad un tikai tad, ja

$$
\begin{cases}
\sin(x+y)=1,\\
\sin(2x-y)=1
\end{cases}
\Longleftrightarrow
\begin{cases}
x+y=\dfrac{\pi}{2}+2\pi n,\\
2x-y=\dfrac{\pi}{2}+2\pi k.
\end{cases}
$$

Atbilde:
$$
\begin{cases}
x=\dfrac{\pi}{3}+\dfrac{2\pi(n+k)}{3},\\[4pt]
y=\dfrac{\pi}{6}+\dfrac{2\pi(2n-k)}{3},
\end{cases}
\quad n,k\in Z.
$$


# <lo-sample/> LV.NOL.1981.11.2

Regulārā četrstūra piramīdā caur pamata šķautni $AB$ vilkta plakne, kas sadala piramīdas sānu virsmas laukumu uz pusēm. Atrast attiecību, kādā šī plakne sadala tās skaldnes laukumu, kas ir pretēja šķautnei $AB$.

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

Skat. 31.9. zīm. Tā kā $MN$ ir skaldnes $DSC$ šķēluma taisne ar plakni, kas iet caur $AB$, un $AB\parallel DC$, tad $MN\parallel DC$.

Apzīmēsim piramīdas sānu skaldnes laukumu ar $L$, bet $\dfrac{SM}{SD}=\dfrac{SN}{SC}=x$. Tad trijstūru $ASM$ un $BSN$ laukumi ir $L\cdot x$, bet trijstūra $MSN$ laukums ir $L\cdot x^2$ (pēc teorēmas par līdzīgu trijstūru malu attiecību). Tad piramīdas sānu virsmas augšējā daļa ir $L+2Lx+Lx^2$, un iegūstam vienādojumu
$$
\dfrac{Lx^2+2Lx+L}{4L}=\dfrac{1}{2},
$$
no kurienes $x^2+2x-1=0\Rightarrow x=\sqrt{2}-1$. Tāpēc meklējamā attiecība ir
$$
\dfrac{Lx^2}{L-Lx^2}=\dfrac{x^2}{1-x^2}=\dfrac{3-2\sqrt{2}}{2\sqrt{2}-2}=\dfrac{\sqrt{2}-1}{2}.
$$

![](LV.NOL.1981.11.2A.png){ width=200px }

31.9. zīm.


# <lo-sample/> LV.NOL.1981.11.3

Vai eksistē tāds polinoms $P(x)$, ka visiem $x$ no intervāla $[0,1]$ pastāv vienādība
$$P(x)=\sin x.$$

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

Nē, neeksistē. Pieņemsim pretējo, ka eksistē tāds $n$-tās pakāpes polinoms, ka intervālā $[0,1]$ izpildās vienādība
$$
P(x)=\sin x.
$$
Atvasināsim šo vienādību $4k$ reizes, kur $4k>n$. Tā kā $\sin x$ ceturtais atvasinājums ir $\sin x$, bet, atvasinot polinomu, tā pakāpe samazinās par $1$, tad iegūsim vienādību
$$
0=\sin x,
$$
kas izpildās visiem $x$ intervālā $[0,1]$, bet tā ir pretruna.


# <lo-sample/> LV.NOL.1981.11.4

Kādiem naturāliem skaitļiem $n$ visi skaitļi
$$n,\ n+6,\ n+8,\ n+12,\ n+14$$
ir pirmskaitļi?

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.1981.11.5

Rindā uzrakstīti $30$ pirmie naturālie skaitļi
$$1\quad 2\quad 3\quad \ldots\quad 29\quad 30.$$
Divi spēlētāji pēc kārtas raksta šiem skaitļiem priekšā "$+$" un "$-$" zīmes (katrs var rakstīt jebkuru zīmi jebkura vēl brīva skaitļa priekšā; ar vienu gājienu katrs uzraksta tikai vienu zīmi).

Pirmais spēlētājs grib panākt, lai pēc tam, kad uzrakstītas visas 30 zīmes, iegūtās summas modulis būtu pēc iespējas mazāks.

Kādu vislielāko summas moduli var panākt otrais spēlētājs, ja pirmais spēlē sev visizdevīgākajā veidā?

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

Maksimālais summas modulis, ko otrais var panākt pie vislabākās pirmā spēlētāja aizsardzības, ir $45$.

**(A)** Pierādīsim, ka otrais spēlētājs var panākt, lai summas modulis būtu vismaz $45$, neatkarīgi no tā, kā spēlē pirmais spēlētājs.

Otrais spēlētājs domās sadala visus uzrakstītos skaitļus $15$ pāros: $(1,2)$, $(3,4)$, ..., $(29,30)$. Ja pirmais spēlētājs ar savu gājienu pieliek zīmi priekšā kādam skaitlim $x$ no pirmajiem $28$ skaitļiem, otrais spēlētājs ar savu sekojošo gājienu pieliek pretēju zīmi priekšā tam skaitlim, kas atrodas vienā pārī ar $x$. Ja pirmais spēlētājs ar savu gājienu pieliek zīmi priekšā kādam no skaitļiem $29$ un $30$, otrais spēlētājs ar savu sekojošo gājienu pieliek otram no šiem skaitļiem priekšā tādu pašu zīmi.

Kad visas zīmes uzrakstītas, katrā no pirmajiem $14$ pāriem ieejošo skaitļu summa ir $\pm 1$, bet pēdējā pārī ieejošo skaitļu summa ir $\pm 59$. Tāpēc visu skaitļu summas modulis nav mazāks par $59-14=45$.

**(B)** Pierādīsim, ka pirmais spēlētājs var panākt, lai summas modulis pēc visu zīmju uzrakstīšanas nepārsniegtu $45$, neatkarīgi no tā, kā spēlē otrais spēlētājs.

Pirmais spēlētājs rīkojas šādi: ar katru savu gājienu viņš apskata vislielāko skaitli, kuram priekšā vēl nav pielikta zīme, un raksta šī skaitļa priekšā zīmi, kas pretēja līdz šim izveidotās summas zīmei. Ja līdz šim izveidotā summa ir $0$, pirmais spēlētājs liek zīmi "$+$", tāpēc viņa pirmais gājiens ir "$+30$".

Pierādīsim, ka, rīkojoties pēc šādas stratēģijas, pirmais spēlētājs panāk, lai pēc visu zīmju uzrakstīšanas summas modulis nepārsniedz $45$.

Aplūkosim patvaļīgu partiju. Sadalīsim tajā izdarītos gājienus pa pāriem: pirmā spēlētāja pirmais gājiens – otrā spēlētāja pirmais gājiens, pirmā spēlētāja otrais gājiens – otrā spēlētāja otrais gājiens, ..., pirmā spēlētāja piecpadsmitais gājiens – otrā spēlētāja piecpadsmitais gājiens. Apskatīsim izveidotās summas pirms katra gājienu pāra. Sauksim gājienu pāri par sevišķu, ja vai nu summas, kas izveidotas pirms un pēc tā, ir ar pretējām zīmēm, vai arī pirms tā izveidotā summa ir $0$ (tad pēc tā izveidotā summa nav $0$).

Apskatīsim pēdējo sevišķo pāri; pieņemsim, ka tas ir $k$-tais ($k=1, 2, \ldots, 15$). Pirms šī pāra katrs spēlētājs izdarījis $(k-1)$ gājienu; tāpēc (pamatojoties uz pirmā spēlētāja stratēģiju) vismaz $k-1$ lielāko skaitļu $30$, $30-1$, $\ldots$, $30-(k-2)$ priekšā jau pierakstītas zīmes. Tātad abi lielākie vēl brīvie skaitļi ir ne lielāki par $30-(k-1)$ un $30-k$. Tā kā $k$-tais pāris ir sevišķs, tad pēc $k$-tā pāra gājienu izdarīšanas izveidotās summas modulis nepārsniedz

$$(30-(k-1))+(30-k)=61-2k.$$

Nākošo gājienu pāru rezultātā summas zīme nemainās (jo $k$-tais bija pēdējais sevišķais pāris). Ievērojot pirmā spēlētāja stratēģiju, katrs no nākošajiem $15-k$ gājienu pāriem pamazina izveidotās summas moduli vismaz par $1$, tāpēc pēc visu gājienu izdarīšanas summas modulis nepārsniedz

$$61-2k-(15-k)=46-k\le 45,\quad \text{jo } k\ge 1.$$
