# <lo-sample/> LV.NOL.1979.4.1

Cik ciparu tiek uzrakstīts, ja pēc kārtas uzraksta visus veselos pozitīvos skaitļus no $1$ līdz $1979$?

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

Šajā intervālā ir $9$ viencipara skaitļi, $90$ divciparu skaitļi (no $10$ līdz $99$), $900$ trīsciparu skaitļi (no $100$ līdz $999$) un $980$ četrciparu skaitļi (no $1000$ līdz $1979$). Tātad kopējais ciparu skaits ir

$$9 \cdot 1 + 90 \cdot 2 + 900 \cdot 3 + 980 \cdot 4 = 6709.$$


# <lo-sample/> LV.NOL.1979.4.2

Klasē ir mazāk nekā $50$ skolēnu. Kādā kontroldarbā puse skolēnu saņēma atzīmi "$5$", trešdaļa – atzīmi "$4$", septītdaļa – atzīmi "$3$", pārējie – atzīmi "$2$". Cik skolēnu saņēma atzīmi "$2$"?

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

No dotā seko, ka skolēnu skaits klasē dalās ar $2$, $3$ un $7$; tātad dalās ar $\operatorname{MKD}(2,3,7)=42$. Tā kā skolēnu skaits klasē ir mazāks par $50$, tad tas ir vienāds ar $42$. Tātad $21$ skolēns saņēma atzīmi "$5$", $14$ skolēni – atzīmi "$4$", $6$ skolēni – atzīmi "$3$". Atlikušie $42-21-14-6=1$ skolēni (precīzāk, skolēns) saņēma atzīmi "$2$".


# <lo-sample/> LV.NOL.1979.4.3

Pierādīt, ka trijstūra un četrstūra apvienojums var būt trijstūris, četrstūris, ... , desmitstūris.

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

Atbilstošie zīmējumi parādīti 29.3. zīmējumā.

![](LV.NOL.1979.4.3A.png){ width=100px }

$3.$

![](LV.NOL.1979.4.3B.png){ width=150px }

$4.$

![](LV.NOL.1979.4.3C.png){ width=100px }

$5.$

![](LV.NOL.1979.4.3D.png){ width=150px }

$6.$

![](LV.NOL.1979.4.3E.png){ width=100px }

$7.$

![](LV.NOL.1979.4.3F.png){ width=100px }

$8.$

![](LV.NOL.1979.4.3G.png){ width=150px }

$9.$

![](LV.NOL.1979.4.3H.png){ width=150px }

$10.$

29.3. zīm.

Zem zīmējuma norādīts atbilstošā daudzstūra virsotņu skaits.


# <lo-sample/> LV.NOL.1979.4.4

Sešpadsmit punkti izvietoti kvadrātiskā režģī, kā parādīts 29.1. zīmējumā. Uzrādiet $16$ nogriežņus, kuru galapunkti ir $2$ no dotajiem punktiem un starp kuriem nav paralēlu nogriežņu.

Vai var uzrādīt $17$ šādus nogriežņus?

![](LV.NOL.1979.4.4.png){ width=100px }

29.2.zīm.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kā novilkt $16$ nogriežņus, parādīts 29.4. zīmējumā.

![](LV.NOL.1979.4.4A.png){ width=100px }

29.4.zīm.

$17$ šādus nogriežņus novilkt nevar. Divi virzieni ir horizontālais un vertikālais. Atliek novilkt $15$ nogriežņus; tie ir divu tipu: "augoši" un "dilstoši". Ja novilkts "augošs" nogrieznis, tad to var paralēli pārbīdīt tā, ka tā viena virsotne nonāk kreisajā apakšējā stūrī (līdzīgi "dilstošos" nogriežņus var vilkt no labā apakšējā stūra). No $15$ nogriežņiem būs vismaz $8$ "augoši" vai $8$ "dilstoši" nogriežņi, taču viegli pārbaudīt, ka no viena stūra var novilkt ne vairāk par $7$ neparalēliem slīpiem nogriežņiem.


# <lo-sample/> LV.NOL.1979.4.5

No stieples gabaliem jāizveido kuba karkass. Stieples gabalu gali drīkst atrasties tikai kuba virsotnēs; stieple nedrīkst divas vai vairākas reizes iet pa vienu un to pašu šķautnes posmu. Kāds ir mazākais stieples gabalu skaits, lai varētu izveidot karkasu?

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

Stieples karkasu var izveidot mazākais no $4$ stieples gabaliem.

No katras kuba virsotnes iziet $3$ nogriežņi, tā kā $3$ ir nepāra skaitlis, tad virsotnē jābūt vismaz vienam stieples galam. Tā kā kubam ir $8$ virsotnes, tad jābūt vismaz $8$ stiepļu galiem – tātad vismaz $4$ stieplēm.

29.5. zīmējumā parādīts, kā kuba karkasu izveidot no $4$ stieples gabaliem.

![](LV.NOL.1979.4.5A.png){ width=200px }

29.5.zīm.


# <lo-sample/> LV.NOL.1979.5.1

Atrast skaitli, kuram ir tieši $12$ pozitīvi dalītāji.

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

Tāds, piemēram, ir skaitlis $2^{11}$. Tā dalītāji ir skaitļi

$$
1=2^0,\ 2^1,\ 2^2,\ 2^3,\ldots,\ 2^{11}.
$$

Kā redzams, šā skaitļa dalītāju skaits ir $12$.


# <lo-sample/> LV.NOL.1979.5.2

Kurš skaitlis lielāks:
$$
\frac{19791979}{19791980}\quad \text{vai}\quad \frac{19791980}{19791981}\ ?
$$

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

Apzīmēsim skaitli $19791980$ ar $n$. Uzdevums ir salīdzināt skaitļus $\frac{n-1}{n}$ un $\frac{n}{n+1}$.

No nevienādības

$$
\frac{n-1}{n}=1-\frac{1}{n}<1-\frac{1}{n+1}=\frac{n}{n+1}
$$

seko, ka pirmais no uzrakstītajiem skaitļiem ir mazāks par otro.


# <lo-sample/> LV.NOL.1979.5.3

Deviņas vienādas grāmatas maksā $11$ rubļus ar kapeikām, bet $13$ tādas pašas grāmatas maksā $15$ rubļus ar kapeikām. Cik maksā $22$ šādas grāmatas?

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

Apzīmēsim vienas grāmatas cenu ar $x$.

No uzdevuma pirmā nosacījuma seko, ka $9x>11 \Rightarrow x>\frac{11}{9}$.

No uzdevuma otrā nosacījuma seko, ka $13x<16 \Rightarrow x<\frac{16}{13}$.

Tātad $1,22<\frac{11}{9}<x<\frac{16}{13}<1,24$.

Ņemot vērā, ka $x$ izsakās rubļos un kapeikās, skaitlim $x$ aiz komata var būt tikai divi cipari; tātad $x=1,23$, un $22$ grāmatu kopējā cena ir $27$ rubļi un $6$ kapeikas (jo $1,23\cdot 22=27,06$).


# <lo-sample/> LV.NOL.1979.5.4

Kvadrāts sastāv no $4\cdot 4$ rūtiņām.

**(A)** Iekrāsot tajā $10$ rūtiņas tā, lai iekrāsotajai figūrai būtu simetrijas ass.

**(B)** Vai var šādi iekrāsot $11$ rūtiņas?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** un **(B)** To var izdarīt abos gadījumos (skat. 29.6. zīm.).

![](LV.NOL.1979.5.4A.png){ width=250px }

29.6. zīm.


# <lo-sample/> LV.NOL.1979.5.5

Skolā saņemta vēstule, kurā starp citu teikts:

"Mūsu klasē ir zēni un meitenes. Ja es, Pēteris un Ilze sevi neskaitām, tad zēnu ir $6$ reizes vairāk nekā meiteņu. Bet, ja es un Ilze tiekam skaitīti (bet Pēteris nē), tad zēnu ir $5$ reizes vairāk nekā meiteņu."

Cik zēnu un cik meiteņu ir šajā klasē?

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

Apzīmēsim ar $m$ meiteņu skaitu klasē, bet ar $z$ – zēnu skaitu klasē. No dotā iegūstam vienādojumu sistēmu

$$
\begin{cases}
(m-1)\cdot 6=z-2\\
m\cdot 5=z-1
\end{cases}
\Leftrightarrow
\begin{cases}
6m=z+4\\
5m=z-1
\end{cases}.
$$

Atņemot no pirmā vienādojuma otro, iegūstam $m=5$, $z=26$.


# <lo-sample/> LV.NOL.1979.6.1

Atrisināt vienādojumu
$$
2\cdot(3{,}5x-6)=\frac{3}{4}x+\frac{7}{10}(x+1).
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

Atbilde: $x=\frac{254}{111}$.


# <lo-sample/> LV.NOL.1979.6.2

Figūra sastāv no $3$ dažādām riņķa līnijām.

Cik simetrijas asu tām var būt?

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

Tā kā visas $3$ riņķa līnijas ir dažādas, tad katrai riņķa līnijai simetrija ir jāattēlo sevī. Tas nozīmē, ka simetrijas ass iet caur visu riņķa līniju centriem. Iespējami $3$ gadījumi:

**(A)** Visu riņķa līniju centri atrodas uz vienas taisnes, bet tie visi nesakrīt; tad šī taisne ir vienīgā figūras simetrijas ass.

**(B)** Visu riņķa līniju centri neatrodas uz vienas taisnes; tad šai figūrai nav simetrijas ass.

**(C)** Visu riņķu līniju centri sakrīt (tas ir punkts $O$); tad jebkura taisne, kas iet caur punktu $O$, ir figūras simetrijas ass.


# <lo-sample/> LV.NOL.1979.6.3

Atrast koeficientu summu polinomam, ko iegūst, atverot iekavas reizinājumā
$$
(5x^2-8x+4)\cdot(4x^2-7x+4)\cdot(3x^2-6x+4).
$$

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

Polinoma $P(x)$ visu koeficientu summa ir vienāda ar polinoma vērtību punktā $x=1$. Tātad mums jāaprēķina dotās izteiksmes vērtība, ja $x=1$. Viegli pārbaudīt, ka tā ir vienāda ar $1$.


# <lo-sample/> LV.NOL.1979.6.4

Figūru $F$ pagriežot ap centru $O$ par $7^{\circ}$ lielu leņķi vai par $9^{\circ}$ lielu leņķi, tā attēlojas pati par sevi.

Pierādīt, ka tas pats notiek, pagriežot $F$ ap $O$ par $1^{\circ}$ lielu leņķi.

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

Pagriežot figūru $F$ par $9^{\circ}$ pulksteņa rādītāja kustības virzienā un pēc tam par $7^{\circ}$ pretējā virzienā, secinām, ka, pagriežot figūru par $2^{\circ}$, tā attēlojas pati sevī. Pagriežot figūru $F$ par $9^{\circ}$ pulksteņa rādītāja kustības virzienā un pēc tam $4$ reizes par $2^{\circ}$ pretējā virzienā, secinām, ka, pagriežot figūru par $1^{\circ}$, tā attēlojas pati sevī.


# <lo-sample/> LV.NOL.1979.6.5

Mainīgie $x$ un $y$ ir proporcionāli. Tabula (skat. 29.2. zīm) paredzēta to vērtību attēlošanai. Neviena no vērtībām nav $0$.

![](LV.NOL.1979.6.5.png){ width=200px }

29.2. zīm.

Kāds ir mazākais tabulas rūtiņu skaits, kuras jāaizpilda, lai pārējās rūtiņas varētu aizpildīt viennozīmīgi?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ierakstot $7$ vērtības, pārējās mainīgo vērtības var noskaidrot viennozīmīgi. Piemēram, mēs varam uzdot visas $x$ vērtības un vienu $y$ vērtību. Sastādot atbilstošu proporciju, tiks atrastas pārējās $y$ vērtības.

Var pierādīt, ka ar mazāku skaitu uzdoto vērtību nepietiek, lai viennozīmīgi noteiktu pārējās vērtības. Tiešām, katrā kolonnā ir jāieraksta viens skaitlis; citādi šajā kolonnā ierakstīto skaitļu vērtības noteikt nevarēs. Tātad ierakstīti jau $6$ skaitļi. Ja citi skaitļi nav ierakstīti, tad jebkurā brīvajā rūtiņā var ierakstīt patvaļīgu skaitli un pārējos noteikt, izejot no proporcijām. Tātad pārējos $6$ skaitļus var izvēlēties daudzos veidos.


# <lo-sample/> LV.NOL.1979.7.1

Atrisināt nevienādību
$$
\frac{3-x}{x+3} \ge 0.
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

Atbilde: $x \in (-3,3]$.


# <lo-sample/> LV.NOL.1979.7.2

Atrisināt vienādojumu
$$
x^8+2x^6+3x^4-6x^2=0.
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

Apzīmēsim $x^2=y$; tad

$$
y^4+2y^3+3y^2-6y=0 \Leftrightarrow
$$

$$
y \cdot (y^3+2y^2+3y-6)=0
$$

Pārveidojam otro reizinātāju:

$$
y^3+2y^2+3y-6=(y^3-y^2)+(3y^2-3y)+(6y-6)=
$$

$$
(y-1)\cdot(y^2+3y+6)
$$

Tā kā vienādojumam $y^2+3y+6$ nav reālu sakņu, tad iegūstam $y=0$, $y=1$.

Atbilde: $x \in \{0,-1,1\}$.


# <lo-sample/> LV.NOL.1979.7.3

Dots, ka $0 \le x \le y \le z \le u \le v \le 10$. Atrast izteiksmes
$$
5x-4y+3z-2u+v
$$
lielāko un mazāko iespējamo vērtību.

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

Doto izteiksmi apzīmēsim ar $A$. Tad

$$
A=x+z+v+4(x-y)+2(z-u)\leq 10+10+10+0+0=30.
$$

Vērtību $30$ var iegūt, ja $x=y=z=u=v=10$.

No otras puses

$A=5x-y-u+3(z-y)+(v-u)\ge 0-10-10+0+0=-20$.

Vērtību $-20$ var iegūt, ja $x=0$, $y=z=u=v=10$.


# <lo-sample/> LV.NOL.1979.7.4

Trijstūrim $ABC$ var konstruēt riņķa līniju, kas pieskaras tā visām malām to viduspunktos. Pierādīt, ka trijstūris $ABC$ ir regulārs.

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

![](LV.NOL.1979.7.4A.png){ width=250px }

29.7. zīm.

Skat. 29.7. zīmējumu.

Taisnleņķa trijstūri $\triangle OAX$ un $\triangle OBX$ ir vienādi, jo tiem ir vienādas abas katetes; tāpat vienādi ir trijstūri $\triangle OAY$ un $\triangle OCY$.

Pieskares, kas vilktas no viena punkta, ir vienādas; tātad $AX=AY$. No šejienes iegūstam, ka trijstūri $\triangle OAX$ un $\triangle OAY$ ir vienādi (vienādas abas katetes).

Tātad $AB=AX+XB=2AX=2AY=AY+YC=AC$.

Līdzīgi pierāda, ka $AB=BC$. Tātad visas trijstūra $\triangle ABC$ malas ir vienādas.


# <lo-sample/> LV.NOL.1979.7.5

Trapeces $ABCD$ diagonāles $AC$ un $BD$ krustojas punktā $O$. Trapeces pamati ir $AD$ un $BC$.

**(A)** Dots, ka $S_{AOB}=1$. Aprēķināt $S_{COD}$.

**(B)** Papildus dots, ka $S_{BOC}=2$. Aprēķināt $S_{AOD}$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.NOL.1979.8.1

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


# <lo-sample/> LV.NOL.1979.8.2

Divu riņķa līniju rādiusu garumi ir $13$ cm un $14$ cm, un attālums starp to centriem ir $15$ cm.  
Aprēķināt šo riņķa līniju kopējās hordas garumu.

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

![](LV.NOL.1979.8.2A.png){ width=100px }

29.3. zīm.

Aplūkosim 29.3. zīm.

Doto riņķa līniju kopīga horda $AB$ ir divas reizes garāka par $AH$ – augstumu trijstūrī $\triangle AO_1O_2$, kura malas ir $13$, $14$ un $15$.

No Herona formulas seko, ka trijstūra $AO_1O_2$ laukums ir $84$ (pārbaudiet to!). No šejienes $AH=\frac{2S}{O_1O_2}=\frac{168}{15}=11,2$ un $AB=22,4$.


# <lo-sample/> LV.NOL.1979.8.3

Skaitļu virknes pirmais loceklis ir $1$, divi nākošie locekļi ir $2$, trīs nākošie locekļi ir $3$, ..., $n$ nākošie locekļi ir $n$, ... . (Tātad virknes sākuma posms ir $1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, \ldots$).  
Aprēķināt šīs virknes $1979$-to locekli.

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

Apzīmēsim meklējamo locekli ar $x$. Acīmredzot, $x$ ir pirmais (mazākais) naturālais skaitlis, kuram izpildās nevienādība

$$
1+2+3+\cdots+x=\frac{x(x+1)}{2}\ge 1979.
$$

Ievērojot, ka

$$
\frac{62\cdot 63}{2}=1953<1979<2016=\frac{63\cdot 64}{2},
$$

iegūstam $x=63$.


# <lo-sample/> LV.NOL.1979.8.4

Dots, ka $x$ un $y$ ir pozitīvi skaitļi, kas apmierina nevienādību sistēmu
$$
\begin{cases}
4x-y \ge 4 \\
y-x \le 2 .
\end{cases}
$$
Aprēķināt vislielāko iespējamo attiecības $\dfrac{y}{x}$ vērtību.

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

Viegli redzēt, ka skaitļi $x=2$ un $y=4$ apmierina dotās nevienādības, un attiecības $\frac{y}{x}$ vērtība ir $2$. Pierādīsim, ka attiecība nevar būt lielāka.

Pieņemsim pretējo, ka $\frac{y}{x}>2$. Iegūstam nevienādību sistēmu (pie kam $x$ un $y$ ir pozitīvi skaitļi):

$$
\begin{cases}
y>2x\\
4x-y\ge 4\\
y-x\le 2
\end{cases}
\Longleftrightarrow
\begin{cases}
y>2x\\
4x\ge y+4\\
x\ge y-2.
\end{cases}
$$

Iegūstam no $1.$ un $3.$ nevienādībām:

$$
x\ge y-2>2x-2 \quad \Rightarrow \quad x<2 \qquad (1).
$$

No $1.$ un $2.$ nevienādībām iegūstam:

$$
4x\ge y+4>2x+4 \quad \Rightarrow \quad x>2 \qquad (2).
$$

Taču nevienādības $(1)$ un $(2)$ ir pretrunīgas.


# <lo-sample/> LV.NOL.1979.8.5

Plaknē dots šaurs leņķis $\alpha$ ar virsotni $O$, kā arī nogrieznis $a$. Konstruēt punktus $A$ un $B$ tā, lai tie katrs piederētu dažādām leņķa $\alpha$ malām, nogrieznis $AB$ būtu vienāds ar nogriezni $a$, un trijstūra $AOB$ laukums būtu vislielākais iespējamais.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nofiksēsim nogriezni $AB$, kas ir vienāds ar nogriezni $a$, un noskaidrosim, kā jānovieto leņķis, kas ir vienāds ar leņķi $\alpha$, lai viena tā mala ietu caur punktu $A$, bet otra – caur $B$ un lai trijstūra laukums, ko nogrieznis $AB$ atšķeļ no leņķa, būtu vislielākais iespējamais.

![](LV.NOL.1979.8.5A.png){ width=150px }

29.4. zīm.

No teorēmas par ievilktu leņķi seko, ka visu tādu leņķu virsotnes, kas vienādi ar fiksētu leņķi $\alpha$ un kam viena mala iet caur punktu $A$, bet otra – caur $B$, veido divus riņķa līnijas lokus, no kuru punktiem nogriezni $AB$ redz leņķī $\alpha$ (skat. 29.4. zīm.).

Visiem atšķeltajiem trijstūriem ir kopīgs pamats $AB$; tātad lielākais laukums būs trijstūrim, kuram būs lielākais augstums pret malu $AB$. Viegli redzēt, ka tas būs vienādsānu trijstūra gadījumā, kuram $AB$ ir pamats.

No šejienes izriet konstrukcijas gaita: vispirms konstruējam vienādsānu trijstūri ar pamatu $AB$ un virsotnes leņķi $\alpha$ (aprakstiet šo konstrukciju). Pēc tam trijstūri $ANB$ pārnesam uz prasītās konstrukcijas vietu, savienojot leņķi $ANB$ ar doto leņķi $\alpha$.


# <lo-sample/> LV.NOL.1979.9.1

Dots regulārs trijstūris $ABC$ ar malas garumu $1$, $O$ ir šī trijstūra centrs. $A_1B_1C_1$ ir otrs regulārs trijstūris, kas simetrisks trijstūrim $ABC$ attiecībā pret centru $O$ (skat. 29.1. zīm.).  
Aprēķināt trijstūru $ABC$ un $A_1B_1C_1$ kopējās daļas laukumu.

![](LV.NOL.1979.9.1.png){ width=200px }

29.1. zīm.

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

Viegli pierādīt, ka trijstūru kopīgā daļa ir regulārs sešstūris ar malas garumu $\frac{1}{3}$ (skat. 29.5. zīm.).

![](LV.NOL.1979.9.1A.png){ width=200px }

29.5. zīm.

Tas sastāv no $6$ regulāriem trijstūriem, un tā laukums ir $\frac{\sqrt{3}}{6}$.


# <lo-sample/> LV.NOL.1979.9.2

Dota skaitļu virkne, kuras vispārīgais loceklis ir
$$
x_n=\frac{2n^2+n+1}{n^2+3n+1}.
$$

Pierādīt, ka tās robeža ir $2$,

**(A)** lietojot teorēmas par summas, dalījuma utt. robežām;

**(B)** lietojot robežas definīciju un nelietojot teorēmas par summas, dalījuma utt. robežām.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** 
$$
\lim_{n\to\infty}\frac{2n^2+n+1}{n^2+3n+1}=\lim_{n\to\infty}\frac{2+\frac{1}{n}+\frac{1}{n^2}}{1+\frac{3}{n}+\frac{1}{n^2}}=
$$

$$
\frac{\lim_{n\to\infty}\left(2+\frac{1}{n}+\frac{1}{n^2}\right)}{\lim_{n\to\infty}\left(1+\frac{3}{n}+\frac{1}{n^2}\right)}=\frac{2+0+0}{1+0+0}=2.
$$

**(B)** Veiksim sekojošus pārveidojumus

$$
|x_n-2|=\left|\frac{2n^2+n+1}{n^2+3n+1}-2\right|=\left|\frac{5n+1}{n^2+3n+1}\right|<\left|\frac{6n}{n^2}\right|=\frac{6}{n}.
$$

Katram pozitīvam $\varepsilon$ izvēlēsimies $\delta=\frac{6}{\varepsilon}$. Tad visiem $n>\delta=\frac{6}{\varepsilon}$ izpildās nevienādība

$$
|x_n-2|<\frac{6}{n}<\varepsilon.
$$

Pēc virknes robežas definīcijas pierādīts, ka virknes robeža ir $2$.


# <lo-sample/> LV.NOL.1979.9.3

Pierādīt, ka

**(A)** $\lg 7$ ir iracionāls skaitlis,

**(B)** eksistē tādi iracionāli skaitļi $\alpha$ un $\beta$, ka $\alpha^\beta$ ir racionāls skaitlis.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim, ka $\lg 7=\frac{m}{n}$, kur $m$ un $n$ – naturāli skaitļi. Tad

$$
10^{\frac{m}{n}}=7 \quad \Rightarrow \quad 10^m=7^n.
$$

Acīmredzot, šāda vienādība nevar izpildīties, jo $7^n$ nedalās ar $10$. Tātad $\lg 7$ ir iracionāls skaitlis.

**(B)** $\sqrt{10}$ ir iracionāls skaitlis; kā tikko pierādīts, $2\lg 7$ arī ir iracionāls skaitlis. Bet

$$
(\sqrt{10})^{2\lg 7}=10^{\lg 7}=7
$$

ir racionāls skaitlis.


# <lo-sample/> LV.NOL.1979.9.4

Vai var novietot $11$ punktus tā, lai, projicējot tos visus paralēli, projekciju plaknē varētu iegūt jebkuru skaitu punktu no $3$ līdz $11$ atkarībā no projicējošo staru virziena?

Ja nevar, tad pierādiet, kāpēc.

Ja var, tad aprakstiet, kā var novietot punktus, un katram veselam skaitlim no $3$ līdz $11$ norādiet tādu projicējošo staru virzienu, ar kuru projekciju plaknē iegūto punktu skaits vienāds ar šo veselo skaitli.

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

Jā, var. Izvietosim šos $11$ punktus vienā plaknē, kā parādīts 29.6. zīmējumā.

![](LV.NOL.1979.9.4A.png){ width=200px }

29.6. zīm.

Patstāvīgi norādiet visus prasītos projekciju virzienus.


# <lo-sample/> LV.NOL.1979.9.5

Atrast divas funkcijas $f(x)$ un $g(x)$ ar īpašībām:

**(A)** funkcijas $f(x)$ un $g(x)$ ir definētas un nepārtrauktas visos skaitļu taisnes punktos;

**(B)** funkcijām $f(x)$ un $g(x)$ eksistē atvasinājums visos skaitļu taisnes punktos, izņemot $x=0$;

**(C)** funkcijām $f(x)+g(x)$ un $f(x)\cdot g(x)$ eksistē atvasinājums visos skaitļu taisnes punktos.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionType:C: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Šādas funkcijas ir, piemēram,

$$
f(x)=|x| \quad \text{un} \quad g(x)=-|x|.
$$

**(A)** Funkcijas $f(x)$ un $g(x)$ ir definētas un nepārtrauktas visos skaitļu taisnes punktos.

**(B)** Funkcijām $f(x)$ un $g(x)$ eksistē atvasinājums visos skaitļu taisnes punktos, izņemot $x=0$.

**(C)** Tad $f(x)+g(x)=0$ un $f(x)\cdot g(x)=-x^2$.

Iespējami daudzi citi funkciju piemēri.


# <lo-sample/> LV.NOL.1979.10.1

Aprēķināt $\operatorname{tg}15^{\circ}$ ar precizitāti līdz $0{,}001$, nelietojot logaritma lineālu, tabulas, kalkulatorus utt.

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

Izpildot pārveidojumus, iegūstam

$$
\operatorname{tg}15^{\circ}=\operatorname{tg}(45^{\circ}-30^{\circ})=\frac{\operatorname{tg}45^{\circ}-\operatorname{tg}30^{\circ}}{1+\operatorname{tg}45^{\circ}\cdot \operatorname{tg}30^{\circ}}=
$$

$$
\frac{1-\frac{\sqrt{3}}{3}}{1+\frac{\sqrt{3}}{3}}=2-\sqrt{3}\approx 0{,}268.
$$


# <lo-sample/> LV.NOL.1979.10.2

Vai taisnība, ka $\sin 18^{\circ}=\frac{\sqrt{5}-1}{4}$?

Pamatojiet savu atbildi.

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

Tā kā

$$
\cos 3x=\cos(x+2x)=\cos x\cos 2x-\sin x\sin 2x=\cos x(1-4\sin^2 x),
$$

tad no vienādības $\sin 36^{\circ}=\cos 54^{\circ}$ iegūstam

$$
2\sin 18^{\circ}\cos 18^{\circ}=\cos 18^{\circ}(1-4\sin^2 18^{\circ}) \quad \Rightarrow
$$

$$
2\sin 18^{\circ}=1-4\sin^2 18^{\circ} \quad \Rightarrow
$$

$$
4\sin^2 18^{\circ}+2\sin 18^{\circ}-1=0 \quad \Rightarrow
$$

$$
\sin 18^{\circ}=\frac{-1\pm\sqrt{5}}{4}.
$$

Tā kā $\sin 18^{\circ}>0$, tad $\sin 18^{\circ}=\frac{\sqrt{5}-1}{4}$.


# <lo-sample/> LV.NOL.1979.10.3

Telpā dotas divas šķērsas taisnes $t_1$ un $t_2$. Punkts $A$ pieder pie taisnes $t_1$; punkts $B$ pieder pie taisnes $t_2$. Punkta $A$ attālums līdz taisnei $t_2$ ir $a$; punkta $B$ attālums līdz taisnei $t_1$ ir $b$. Pierādīt, ka attālums starp taisnēm $t_1$ un $t_2$ nepārsniedz $\frac{a+b}{2}$.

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

Attālums starp šķērsām taisnēm ir īsākais attālums starp punktiem $x$ un $y$, kur punkts $x$ pieder vienai taisnei, bet $y$ -- otrai. Apzīmēsim attālumu starp taisnēm $t_1$ un $t_2$ ar $d$. Uzskatīsim, ka $a\le b$. Tad

$$
d\le a=\frac{a+a}{2}\le \frac{a+b}{2}.
$$


# <lo-sample/> LV.NOL.1979.10.4

Kādam jābūt skaitlim $a$, lai taisne $y=4-x$ būtu parabolas $y=ax-x^2$ pieskare?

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

Tā kā dotā taisne nav paralēla parabolas asij, tad tā pieskarsies parabolai tad un tikai tad, kad tai būs vienīgais kopīgais punkts ar parabolu. Tas būs tad, kad vienādojumam $ax-x^2=4-x$ ir viena sakne. Pārveidojam vienādojumu formā $x^2-(a+1)x+4=0$ un uzrakstām tā diskriminantu:

$$
D=(a+1)^2-16=0.
$$

Vienādojuma saknes $a_1=3$, $a_2=-5$ ir meklētās $a$ vērtības.


# <lo-sample/> LV.NOL.1979.10.5

Dots, ka $f(x)$ -- funkcija, kas definēta visos skaitļu taisnes punktos. Pie tam zināms, ka, lai kādi būtu skaitļi $a$ un $b$, ir spēkā nevienādība $|f(a)-f(b)|\leq |a-b|^2$. Pierādīt, ka $f(0)=f(1)$.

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

Ja $n$ ir naturāls skaitlis, tad

$$
0\le |f(0)-f(1)|=
$$

$$
\left|f(0)-f\left(\frac{1}{n}\right)+f\left(\frac{1}{n}\right)-f\left(\frac{2}{n}\right)+f\left(\frac{2}{n}\right)-f\left(\frac{3}{n}\right)+\cdots+f\left(\frac{n-1}{n}\right)-f(1)\right|\le
$$

$$
\left|f(0)-f\left(\frac{1}{n}\right)\right|+\left|f\left(\frac{1}{n}\right)-f\left(\frac{2}{n}\right)\right|+\left|f\left(\frac{2}{n}\right)-f\left(\frac{3}{n}\right)\right|+\cdots+\left|f\left(\frac{n-1}{n}\right)-f(1)\right|\le
$$

$$
\left|0-\frac{1}{n}\right|^2+\left|\frac{1}{n}-\frac{2}{n}\right|^2+\cdots+\left|\frac{n-1}{n}-1\right|^2=n\cdot \frac{1}{n^2}=\frac{1}{n}.
$$

Tā kā nevienādības $0\le |f(0)-f(1)|\le \frac{1}{n}$ ir spēkā visiem naturāliem $n$, un $\lim_{n\to\infty}\frac{1}{n}=0$, tad $|f(0)-f(1)|=0$, t.i., $f(0)=f(1)$.


# <lo-sample/> LV.NOL.1979.11.1

Atrisināt vienādojumu
$$
\log_{(3x-1)}(x-2)=\log_{(9x^2-6x+1)}(2x^2-1).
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

Atbrīvojoties no logaritmiem iegūstam

$$x^2-4x+4=2x^2-1\quad\Rightarrow\quad x_1=1,\ x_2=-5.$$

Taču šīs saknes neder, nepieder vienādojuma definīcijas apgabalam.


# <lo-sample/> LV.NOL.1979.11.2

Dotas divas koncentriskas riņķa līnijas. Iekšējā riņķa līnijā ievilkts kvadrāts. Uz ārējās riņķa līnijas ņemts punkts $M$ un savienots ar visām kvadrāta virsotnēm (skat. 29.2. zīm.). Pierādīt, ka iegūto četru nogriežņu garumu kvadrātu summa nav atkarīga no punkta $M$ stāvokļa uz ārējās riņķa līnijas.

![](LV.NOL.1979.11.2.png){ width=150px }

29.2. zīm.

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

Atzīmēsim punktu $N$, kas ir simetrisks punktam $M$ attiecībā pret riņķa līniju kopīgo centru (skat. 29.7. zīm.).

![](LV.NOL.1979.11.2A.png){ width=150px }

29.7. zīm.

Tad $MANC$ un $NDMB$ ir paralelogrami (jo tie ir četrstūri ar simetrijas centru). No teorēmas par paralelograma malu kvadrātu summu iegūstam:

$$
\left(MA^2+MC^2\right)+\left(MB^2+MD^2\right)=\frac{1}{2}\left(MN^2+AC^2\right)+\frac{1}{2}\left(MN^2+BD^2\right)=D^2+d^2.
$$

kur $D$ un $d$ ir doto riņķa līniju diametru garumi.


# <lo-sample/> LV.NOL.1979.11.3

Regulāras četrstūra piramīdas pamata centra attālums līdz sānu šķautnei ir $a$, bet attālums līdz sānu skaldnei ir $b$. Aprēķināt piramīdas tilpumu.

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

Apzīmēsim piramīdas augstumu ar $y$, bet pamata malas garumu ar $2x$. Plaknē $SOC$ novilksim $OE$ perpendikulāri $SC$ (skat. 29.8. zīm.)

![](LV.NOL.1979.11.3A.png){ width=200px }

29.8. zīm.

Tad $OC=x\sqrt{2}$, $SC=\sqrt{y^2+2x^2}$.

Taisnleņķa trijstūrī $SOC$ nogrieznis $OE$ ir augstums, tātad

$$
a=OE=\frac{OS\cdot OC}{SC}=\frac{x\sqrt{2}\cdot y}{\sqrt{2x^2+y^2}}.
$$

No šejienes iegūstam sakarību

$$
\frac{1}{2x^2}+\frac{1}{y^2}=\frac{1}{a^2}\quad (1).
$$

Savienojot $S$ un $O$ ar $CD$ viduspunktu $K$, iegūstam taisnleņķa trijstūri $SOK$, kura augstums pret hipotenūzu ir otrs dotais attālums $b$. No šejienes iegūstam sakarību

$$
\frac{1}{x^2}+\frac{1}{y^2}=\frac{1}{b^2}\quad (2).
$$

No sakarībām $(1)$ un $(2)$ iegūstam

$$
\frac{1}{x^2}=2\left(\frac{1}{b^2}-\frac{1}{a^2}\right),\quad \frac{1}{y^2}=\frac{2}{a^2}-\frac{1}{b^2}.
$$

Izmantojot piramīdas tilpuma formulu, iegūstam

$$
V=\frac{2a^3b^3}{3(a^2-b^2)\sqrt{2b^2-a^2}}.
$$


# <lo-sample/> LV.NOL.1979.11.4

Vai eksistē tāds naturāls skaitlis $n$ un tādi skaitļi $a_1,a_2,a_3,\ldots,a_n$, ka visām $x$ vērtībām ir spēkā nevienādība
$$
a_1\cos x+a_2\cos 2x+\cdots+a_n\cos nx>0.
$$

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

Pieņemsim, ka tādi skaitļi eksistē, un aplūkosim funkciju

$$
f(x)=a_1\cos x+a_2\cos 2x+\cdots+a_n\cos nx.
$$

Tā ir nepārtraukta funkcija un pozitīva visām $x$ vērtībām. Tāpēc integrālis $\int_0^{2\pi} f(x)dx$ eksistē un ir pozitīvs, bet

$$
\int_0^{2\pi} f(x)dx=\sum_{i=1}^n a_i\int_0^{2\pi}\cos ix\,dx=\sum_{i=1}^n a_i\cdot 0=0.
$$

Iegūta pretruna, tātad skaitļi, kādi bija prasīti uzdevuma nosacījumos, neeksistē.


# <lo-sample/> LV.NOL.1979.11.5

Kaudzītē ir $n>1$ sērkociņu. Divi spēlētāji pēc kārtas ņem no kaudzītes jebkuru skaitu (ne nulli) sērkociņu, ievērojot vienu noteikumu: visus kaudzītē esošos sērkociņus spēlētājs drīkst ņemt tikai tad, ja to skaits nepārsniedz sērkociņu skaitu, ko iepriekšējā gājienā paņēmis pretinieks. Uzvar tas, kas paņem pēdējo sērkociņu. Kas uzvar, ja abi spēlētāji izvēlas sev visizdevīgākās stratēģijas — tas, kas izdara pirmo gājienu, vai tas, kas izdara otro gājienu? Atbildiet uz šo jautājumu

**(A)** ja $n=31$,

**(B)** vispārīgā gadījumā.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideWinner
* _questionType:B: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Uzvar tas, kas izdara pirmo gājienu, jo $31$ nav divnieka pakāpe.

**(B)** Aplūkosim uzreiz vispārīgo gadījumu. Apzīmēsim spēlētāju, kas izdara pirmo gājienu ar $A$, bet viņa pretinieku ar $B$.

1. Pieņemsim, ka $n$ nav divnieka pakāpe ar naturālu kāpinātāju. Tad eksistē tāds naturāls skaitlis $k$, ka $2^k<n<2^{k+1}$. Parādīsim, ka šajā gadījumā $A$ var uzvarēt. Ar savu pirmo gājienu $A$ paņem $(n-2^k)$ sērkociņus, atstājot kaudzē $2^k$ sērkociņus. Ievērosim, ka $B$ tagad nevar paņemt visus sērkociņus, jo viņš nedrīkst ņemt vairāk sērkociņus, kā paņēma $A$. Ja $B$ ņem pusi vai vairāk par atlikušajiem sērkociņiem, tad zaudē, jo nākošajā gājienā $A$ drīkst paņemt visus atlikušos. Ja turpretī $B$ ņem mazāk par $2^{k-1}$ sērkociņiem, tad $A$ rīcībā nonāk kaudzīte ar $n_1$ sērkociņiem, kur $2^{k-1}<n_1<2^k$. Rīkojoties atkārtoti, kā pirmajā gājienā, $A$ panāk uzvaru.

2. $n=2^k$; šajā gadījumā var uzvarēt spēlētājs $B$, ja viņš spēlē tā, kā $A$ spēlēja pirmajā gadījumā.
