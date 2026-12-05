# <lo-sample/> LV.NOL.1991.5.1

Dots, ka $a$ un $b$ ir naturāli skaitļi. Zināms arī, ka $a+b$ ir sešciparu skaitlis, bet $a-b$ ir trīsciparu skaitlis. Cik ciparu var būt skaitļiem $a$ un $b$. Norādiet visas iespējas.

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

Ir iespējams, ka abi skaitļi ir sešciparu; piemēram, $111222+111111=222333$ un $111222-111111=111$.

Ir iespējams, ka abi skaitļi ir piecciparu; piemēram, $55666+55555=111221$ un $55666-55555=111$.

Ir iespējams, ka viens no skaitļiem ir sešciparu, bet otrs piecciparu; piemēram $100000+99889=199889$ un $100000-99889=111$.

Citu iespēju nav.


# <lo-sample/> LV.NOL.1991.5.2

Ierakstīt tukšajās vietās pa viencipara skaitlim tā, lai visās trīs rindiņās un visās trīs kolonnās iegūtu pareizas vienādības. Pietiek parādīt vienu veidu, kā to izdarīt.

$$
\begin{array}{cccccc}
[\,] & - & [\,] & + & [\,] & = 8 \\
+ & & \cdot & & : & \\
[\,] & \cdot & [2] & + & [\,] & = 7 \\
\cdot & & + & & + & \\
[\,] & \cdot & [\,] & - & [\,] & = 4 \\
= 8 & & = 7 & & = 2 &
\end{array}
$$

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

To var izdarīt, piemēram, tā ka parādīts 41.3. zīmējumā.

![](LV.NOL.1991.5.2A.png){ width=150px }

41.3. zīm.


# <lo-sample/> LV.NOL.1991.5.3

Katru naturālu skaitli no $1$ līdz $1992$ dala ar $7$ ar atlikumu. Kāda ir visu iegūto atlikumu summa?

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

Sadalām skaitļus grupās pa $7$ pēc kārtas. Vienā grupā atlikumu summa ir $1+2+3+4+5+6+0=21$. Tā kā $1992=7\cdot 284+4$, tad meklējamā summa ir $21\cdot 284+(1+2+3+4)=5974$.


# <lo-sample/> LV.NOL.1991.5.4

Uzzīmēt sešus taisnes nogriežņus tā, lai katrs no tiem krustotos tieši ar $4$ citiem un nogriežņiem nebūtu citu kopīgu punktu bez krustpunktiem.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt, piemēram, tā ka parādīts 41.4. zīmējumā.

![](LV.NOL.1991.5.4A.png){ width=200px }

41.3. zīm.


# <lo-sample/> LV.NOL.1991.5.5

Kādā salā dzīvo cilvēki, kas runā tikai taisnību, un cilvēki, kas tikai melo. Kādā sapulcē, kurā piedalījās $1991$ salas iedzīvotājs, katrs dalībnieks paziņoja visiem pārējiem: "Jūs visi esat meļi." Cik meļu piedalījās šajā sapulcē.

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

Grupā ir tieši viens "patiesis". Ja "patiešu" grupā vispār nebūtu, tad "meļu" apgalvojumi visi būtu patiesi, bet tā nevar būt. Ja "patiešu" būtu vairāk par vienu, tad patiesis, sakot apgalvojumu: "Jūs visi esat meļi", būtu samelojis.

Tātad "patiesis" ir tieši viens, bet meļu skaits ir $1990$.


# <lo-sample/> LV.NOL.1991.6.1

Uz taisnes atzīmēti $3$ stari, kas šo taisni pilnībā pārklāj. Vai taisnība, ka no šiem stariem var izvēlēties divus tādus, kas pilnībā pārklāj taisni.

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skaidrs, ka divi no stariem iet vienā virzienā (teiksim pozitīvajā), bet trešais -- pretējā virzienā. Izvēloties staru, kurš iet negatīvajā virzienā un staru, kuram no abiem "pozitīvajiem" virsotne atrodas pa kreisi no otra, iegūstam divus starus, kas pārklāj visu taisni.


# <lo-sample/> LV.NOL.1991.6.2

Vai uz kuba skaldnēm var uzrakstīt skaitļus no $1$ līdz $6$ (uz katras skaldnes -- citu skaitli) tā, lai katrās trijās skaldnēs, kam ir kopīga virsotne, ierakstīto skaitļu summa būtu nepāra skaitlis?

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

Nē, nevar. Apskatām tās trīs skaldnes, uz kurām uzrakstīti skaitļi $1$, $3$ un $5$. Vismaz divām no tām ir kopēja šķautne. Caur abiem šķautnes galiem iet vēl viena skaldne. Vienā no tām nebūs ierakstīts nepāra skaitlis. Šo trīs skaitļu summa nebūs nepāra skaitlis.


# <lo-sample/> LV.NOL.1991.6.3

Kādā mājā dzīvo tikai ģimenes. Katrā ģimenē ir tēvs, māte un vismaz viens bērns. Zināms, ka katrai meitenei ir brālis, un meiteņu nav mazāk kā zēnu. Vai pieaugušo šajā mājā var būt vairāk nekā bērnu?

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

Pieņemsim, ka ģimeņu skaits ir $n$. Katrā ģimenē ir vismaz viens dēls. Tātad zēnu skaits ir vismaz $n$. Tā kā meiteņu ir ne mazāk kā zēnu, tad kopā bērnu ir vismaz $2n$, bet vecāku ir tieši $2n$. Tātad pieaugušo mājā nav vairāk par bērniem.


# <lo-sample/> LV.NOL.1991.6.4

Atrodiet kaut vienu tādu naturālu skaitli $n$, ka $n$ dalās ar $6$, $(n+1)$ dalās ar $5$, $(n+2)$ dalās ar $4$, $(n+3)$ dalās ar $3$, $(n+4)$ dalās ar $2$.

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

Tāds skaitlis, piemēram, ir $54$.

Tiešām, $54$ dalās ar $6$; $54+1=55$ dalās ar $5$; $54+2=56$ dalās ar $4$; $54+3=57$ dalās ar $3$; $54+4=58$ dalās ar $2$.

Tādu skaitļu ir bezgalīgi daudz. Piemēram, visi skaitļi, kas uzrakstāmi formā $60k+54$.


# <lo-sample/> LV.NOL.1991.6.5

Uz galda atrodas $20$ konfekšu kaudzīte. Divi spēlētāji pēc kārtas ēd konfektes no kaudzītes. Ar katru gājienu drīkst apēst ne vairāk kā pusi kaudzītē palikušo konfekšu. Kas nevar izdarīt gājienu, zaudē.

Kas uzvar, pareizi spēlējot -- tas, kas izdara pirmo gājienu, vai viņa pretinieks? Kā jāspēlē, lai uzvarētu?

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

Pareizi spēlējot var uzvarēt pirmais spēlētājs. Pirmajā gājienā tas apēd $5$ konfektes un kaudzītē paliek $15$ konfektes. Otrais spēlētājs var apēst ne vairāk kā $7$ konfektes; tas nozīmē, ka kaudzītē paliks no $8$ līdz $14$ konfektēm. Tad pirmais apēd tik konfektes, lai kaudzītē atliktu $7$ konfektes (tas ir iespējams).

Otrais spēlētājs var apēst ne vairāk kā $3$ konfektes; tas nozīmē, ka kaudzītē paliks no $4$ līdz $6$ konfektēm. Tad pirmais apēd tik konfektes, lai kaudzītē atliktu $3$ konfektes (tas ir iespējams).

Tagad otrajam ir jāēd $1$ konfekte, paliek divas. Vienu noēd pirmais spēlētājs, paliek $1$ konfekte, kuru otrs spēlētājs ēst nedrīkst -- līdz ar to viņš ir zaudējis.


# <lo-sample/> LV.NOL.1991.7.1

41.1. zīmējumā attēloti trīs lineāru funkciju $y=a\cdot x+b$, $y=c\cdot x+d$ un $y=e\cdot x+f$ grafiki. Kurš no skaitļiem $a+b$, $c+d$ un $e+f$ ir vislielākais un kurš -- vismazākais.

![](LV.NOL.1991.7.1.png){ width=250px }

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

Aplūkojamās summas ir funkciju vērtības pie $x=1$. Zīmējumā redzams, ka $c+d<e+f<a+b$.

![](LV.NOL.1991.7.1A.png){ width=250px }

41.4. zīm.


# <lo-sample/> LV.NOL.1991.7.2

Dots, ka 41.2. zīmējumā attēlotie trijstūri $ABF$ un $EDF$ ir vienādi. Pierādīt, ka $BC=DC$.

![](LV.NOL.1991.7.2.png){ width=150px }

41.2. zīm.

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

Skat. 41.5. zīm.

![](LV.NOL.1991.7.2A.png){ width=150px }

41.5. zīm.

Tā kā $AF=FE$, tad $\triangle AFE$ ir vienādsānu trijstūris un $\angle FAE=\angle FEA$; līdz ar to iegūstam, ka $\angle CAE=\angle BAF+\angle FAE=\angle DEF+\angle FEA=\angle CEA$. Tas nozīmē, ka $\triangle ACE$ ir vienādsānu trijstūris un $AC=EC$. Tātad $BC=AC-AB=EC-DE=DC$.


# <lo-sample/> LV.NOL.1991.7.3

Uzrakstiet vienādību, kas satur burtu $x$ un ir pareiza, ja $x$ ir viencipara naturāls skaitlis, bet nav pareiza, ja $x$ vērtība ir citādāka.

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

Var uzrakstīt, piemēram, šādu vienādību

$$(x-1)\cdot(x-2)\cdot(x-3)\cdot(x-4)\cdot(x-5)\cdot(x-6)\cdot(x-7)\cdot(x-8)\cdot(x-9)=0.$$


# <lo-sample/> LV.NOL.1991.7.4

Skaitli $A$ pareizinot ar $3$, tā ciparu summa nemainās. Pierādīt, ka $A$ dalās ar $9$.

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

Apzīmēsim $3\cdot A=B$, bet skaitļa $x$ ciparu summu ar $S(x)$. Tad $B$ dalās ar $3$; $S(B)$ dalās ar $3$; $S(A)$ dalās ar $3$. No tā seko, ka $A$ dalās ar $3$ un $B$ dalās ar $9$; Tātad $S(B)$ dalās ar $9$; $S(A)$ dalās ar $9$ un $A$ dalās ar $9$.


# <lo-sample/> LV.NOL.1991.7.5

Ilīrijas armijā ir viens ģenerālis, kam tieši pakļauti $7$ pulkveži. Dažiem pulkvežiem tieši pakļauti ir katram $7$ majori, dažiem majoriem -- katram $7$ leitnanti, dažiem leitnantiem -- katram $7$ seržanti, dažiem seržantiem -- katram $7$ ierindnieki.

Neviens karavīrs nav tieši pakļauts vairāk nekā vienam citam; var būt virsnieki un seržanti, kam nav pakļauts neviens karavīrs.

Pavisam ir $100$ karavīri, kam pakļauti citi. Cik pavisam karavīru ir Ilīrijas armijā.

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

Katrs karavīrs, kuram pakļauti citi, papildina armiju ar $7$ karavīriem. Tātad kopā ir $1+7\cdot100=701$ karavīri.


# <lo-sample/> LV.NOL.1991.8.1

Dots, ka $\sqrt{a}=b$, $\sqrt{b}=c$, $\sqrt{c}=d$, $\sqrt{d}=e$ un $e$ -- vesels skaitlis, $a \le 1000000$.

Atrast visas iespējamās $a$ vērtības.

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

Acīmredzot der $e=1$ (tad $a=1^{16}=1$) un $e=2$ (tad $a=2^{16}<1\,000\,000$). Lielākas $e$ vērtības neder, jo tad $a \ge 3^{16} > 1\,000\,000$.


# <lo-sample/> LV.NOL.1991.8.2

Izliektā četrstūrī $ABCD$ trīs punkti -- malas $AB$ viduspunkts un diagonāļu $AC$ un $BD$ viduspunkti -- atrodas uz vienas taisnes.

Pierādīt, ka arī malas $CD$ viduspunkts atrodas uz šīs pašas taisnes.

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

Aplūkosim 41.6. zīm.

![](LV.NOL.1991.8.2A.png){ width=250px }

41.6. zīm.

$MK \parallel AD$ kā trijstūra $ABD$ viduslīnija. Tātad aplūkojamā taisne iet caur $AC$ viduspunktu $N$ paralēli trijstūra $ACD$ pamatam $AD$, tātad tā ir trijstūra $ACD$ viduslīnija un tāpēc krusto malu $CD$ tās viduspunktā.


# <lo-sample/> LV.NOL.1991.8.3

Kādu mazāko daudzumu pirmskaitļu var izveidot no cipariem $1, 2, 3, 4, 5, 6, 7, 8, 9$, katru no tiem lietojot tieši vienu reizi? Atļauts lietot viencipara vai vairākciparu skaitļus, bet nedrīkst lietot darbības zīmes.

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

Var izveidot $6$ pirmskaitļus: $2$, $3$, $5$, $41$, $67$, $89$.

Vairāk par $6$ pirmskaitļiem izveidot nevar. Ja pirmskaitļu būtu ne mazāk par $7$, tad vismaz $6$ no tiem būtu nepāra skaitļi (jo ir tikai viens pāra pirmskaitlis $2$). Bet mums ir tikai $5$ nepāra cipari, ar kuriem būtu jābeidzas nepāra skaitļiem.


# <lo-sample/> LV.NOL.1991.8.4

Dots, ka $a, b, c, d$ -- pozitīvi skaitļi un

$$
\frac{a}{b+c+d}=\frac{b}{a+c+d}=\frac{c}{a+b+d}=\frac{d}{a+b+c}.
$$

Aprēķināt

$$
\frac{a+b}{c+d}+\frac{a+c}{b+d}+\frac{a+d}{b+c}+\frac{b+c}{a+d}+\frac{b+d}{a+c}+\frac{c+d}{a+b}.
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

No dotās vienādības seko vienādība

$$
\frac{b+c+d}{a}=\frac{a+c+d}{b}=\frac{a+b+d}{c}=\frac{a+b+c}{d}
$$

Pieskaitot visiem šīs vienādības locekļiem skaitli $1$ iegūstam vienādību

$$
\frac{a+b+c+d}{a}=\frac{a+b+c+d}{b}=\frac{a+b+c+d}{c}=\frac{a+b+c+d}{d}.
$$

Tā kā visi skaitītāji ir vienādi, tad vienādi ir arī saucēji: $a=b=c=d$. Tātad

$$
\frac{a+b}{c+d}+\frac{a+c}{b+d}+\frac{a+d}{b+c}+\frac{b+c}{a+d}+\frac{b+d}{a+c}+\frac{c+d}{a+b}=6.
$$


# <lo-sample/> LV.NOL.1991.8.5

Rūtiņu lapā jāuzzīmē slēgta lauzta līnija, kas pati sevi nekrusto un kurai ir

**(A)** $11$,

**(B)** $90$,

**(C)** $100$ posmi.

Katrs posms ir viena rūtiņas mala. Sekojošie posmi ir savstarpēji perpendikulāri. Vai to var izdarīt.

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

**(A)** Apejot vienreiz noslēgtu maršrutu pa lauzto līniju, pa labi jāvirzās tikpat reizes, cik pa kreisi. Tātad horizontālo posmu skaits ir pāra skaitlis. Līdzīgi pierāda, ka vertikālo posmu skaits ir pāra skaitlis. Tātad kopējais posmu skaits ir pāra skaitlis un nevar būt vienāds ar $11$.

**(B)** Tā kā aiz katra horizontālā posma seko vertikālais posms, tad horizontālo un vertikālo posmu skaits ir vienāds; tāpēc kopējais posmu skaits dalās ar $4$. Tātad līnijai nevar būt arī $90$ posmi.

**(C)** Kā redzams no 41.7. zīmējuma līnijai var būt $100$ posmi. Pagarinot šo zīmējumu diagonālā virzienā nāk klāt $4$ posmi; šādā veidā var iegūt līniju ar $4k$ posmiem, ja $k \ge 3$.

![](LV.NOL.1991.8.5A.png){ width=150px }

41.7. zīm.


# <lo-sample/> LV.NOL.1991.9.1

Tabula sastāv no $6\cdot 6$ rūtiņām. Vai var rūtiņās ierakstīt pirmos $36$ pirmskaitļus (katrā rūtiņā -- citu) tā, lai ierakstīto skaitļu summas visās rindās un kolonnās būtu vienādas savā starpā?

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

Nē, nevar. No pirmajiem $36$ pirmskaitļiem viens ir pāra skaitlis $2$, bet pārējie nepāra skaitļi. Tāpēc rindiņā, kurā ierakstīts skaitlis $2$, skaitļu summa būs nepāra skaitlis, bet pārējās rindiņās pāra skaitļi. Tāpēc šīs summas nevar būt vienādas.


# <lo-sample/> LV.NOL.1991.9.2

Doti divu kvadrāttrinomu $y=a_1x^2+b_1x+c_1$ un $y=a_2x^2+b_2x+c_2$ grafiki (skat. 41.1. zīm.).

![](LV.NOL.1991.9.2.png){ width=250px }

41.1. zīm.

Kas ir lielāks:

**(A)** $a_1$ vai $a_2$,

**(B)** $b_1$ vai $b_2$,

**(C)** $c_1$ vai $c_2$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 41.5. zīm.

![](LV.NOL.1991.9.2A.png){ width=250px }

41.5. zīm.

**(A)** $a_2>a_1$, jo otrā parabola ir stāvāka par pirmo;

**(B)** Parabolu virsotņu abscisu koordinātes ir $x_1=\frac{-b_1}{2a_1}$ un $x_2=\frac{-b_2}{2a_2}$. Tā kā $a_1$ un $a_2$ pozitīvi skaitļi un no zīmējuma redzams, ka $x_1>0$, bet $x_2<0$, tad $b_1<0<b_2$;

**(C)** $c_1$ un $c_2$ ir kvadrātfunkciju vērtības pie $x=0$; tātad punkti, kuros parabolas krusto $Ox$ asi. Redzam, ka $c_1>c_2$.


# <lo-sample/> LV.NOL.1991.9.3

Trijstūrī $ABC$ no virsotnes $B$ novilkts perpendikuls pret leņķa $A$ bisektrisi. Perpendikula pamatu apzīmējam ar $P$, bet malas $BC$ viduspunktu ar $M$. Dots, ka $AB=c$ un $AC=b$. Aprēķināt $MP$.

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

Pieņemsim, ka $c<b$. Pagarināsim $BP$ līdz krustpunktam $N$ ar $AC$ (skat. 41.6. zīm.).

![](LV.NOL.1991.9.3A.png){ width=250px }

41.6. zīm.

Tad trijstūrī $BAN$ nogrieznis $AP$ ir reizē augstums un bisektrise. Tāpēc $AN=AB=c$, $NC=b-c$ un $BP=PN$. Tātad $PM$ kā trijstūra $NBC$ viduslīnijas garums ir $\frac{b-c}{2}$.

Ja $c\ge b$, tad līdzīgi iegūstam, ka $PM=\frac{c-b}{2}$. Vispārīgajā gadījumā var atbildi pierakstīt šādi: $PM=\left|\frac{c-b}{2}\right|$.


# <lo-sample/> LV.NOL.1991.9.4

Smaragda karalvalsts šahisti spēlē tikai savā starpā. Par uzvaru piešķir $1$ punktu, par neizšķirtu $0{,}5$ punktus, par zaudējumu -- $0$ punktus. Gada laikā neviens šahists neizcīnīja vairāk par $10$ punktiem. Pierādiet, ka vismaz viens šahists šajā gadā neizspēlēja vairāk par $20$ partijām.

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

Pieņemsim, ka karaļvalstī ir $n$ šahisti. Katrā partijā kopā tiek izspēlēts viens punkts; tātad kopā tika izspēlētas ne vairāk kā $10n$ partijas. Katrā partijā piedalījās $2$ šahisti; tātad kopā tie ir piedalījušies $20n$ spēlēs. Ja katrs no tiem būtu izspēlējis vairāk par $20$ partijām, tad kopējais piedalīšanās skaits pārsniegtu $20n$. Tātad vismaz viens no šahistiem neizspēlēja vairāk par $20$ partijām.


# <lo-sample/> LV.NOL.1991.9.5

Šaurleņķa trijstūrī $ABC$ punkts $O$ ir apvilktās riņķa līnijas centrs, bet $AA_1$ un $CC_1$ -- augstumi. Pierādiet, ka nogriežņi $OB$ un $A_1C_1$ ir savstarpēji perpendikulāri.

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

Skat. 41.7. zīm.

![](LV.NOL.1991.9.5A.png){ width=300px }

41.7. zīm.

No trijstūru $AA_1B$ un $CC_1B$ līdzības seko, ka $\frac{BC_1}{BA_1}=\frac{BC}{BA}$. No šejienes seko trijstūru $BAC$ un $BC_1A_1$ līdzība. Tātad $\angle BC_1A_1=\angle BCA$.

Novilksim perpendikulu $OY$ no punkta $O$ pret taisni $AB$. Tā kā $\angle BCA$ ir ievilktais leņķis, tad $\angle BOY = \frac{1}{2}\angle BOA = \angle BCA = \angle BC_1X$.

Tā kā leņķis $B$ trijstūriem $BYO$ un $BXC_1$ ir kopīgs, tad no divu leņķu vienādības seko, ka tie ir līdzīgi. Tātad $90^{\circ} = \angle BYO = \angle BXC_1$, no kurienes seko prasītais.


# <lo-sample/> LV.NOL.1991.10.1

Dots, ka $\sin\alpha+\sin\beta=0$. Pierādiet, ka $\cos2\alpha=\cos2\beta$.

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

$\cos 2\alpha = 1 - 2\sin^2\alpha = 1 - 2 \cdot (-\sin\beta)^2 = 1 - 2\sin^2\beta = \cos 2\beta$


# <lo-sample/> LV.NOL.1991.10.2

Uz taisnleņķa trijstūra $ABC$ malām kā uz diametriem konstruētas pusriņķa līnijas (skat. 41.2. zīm.). Pierādiet, ka iekrāsoto laukumu summa ir vienāda ar trijstūra $ABC$ laukumu.

![](LV.NOL.1991.10.2.png){ width=150px }

41.2. zīm.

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

Aplūkosim 41.8. zīmējumu.

![](LV.NOL.1991.10.2A.png){ width=150px }

41.8. zīm.

Trijstūra $ABC$ un pelēko figūru laukumu summa ir

$$S_{ABC} + S_p = \pi \cdot \frac{AB^2}{8}.$$

Melno figūru laukumi summā ar pelēko figūru laukumiem arī dod tādu pašu summu:

$$
S_m + S_p = \pi \cdot \frac{1}{8}(AC^2 + BC^2) = \pi \cdot \frac{AB^2}{8}.
$$

No šejienes seko prasītais.


# <lo-sample/> LV.NOL.1991.10.3

Skaitļu virkne $(a_i)$ tiek definēta šādi:

$$a_1=19,\ a_2=32;\quad a_{n+2}=a_n+a_{n+1},\ \text{ja } n=1,\ 2,\ 3,\ldots .$$

Atrast skaitļu $a_{1991}$ un $a_{1992}$ lielāko kopīgo dalītāju.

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

Atzīmēsim lielākā kopīgā dalītāja pamatīpašību:

$$
(a, b) = (a, b + ka),
$$

kur $k$ -- patvaļīgs vesels skaitlis. Tātad

$$
(a_{1991}, a_{1992}) = (a_{1991}, a_{1992} - a_{1991}) = (a_{1991}, a_{1990}) = (a_{1991} - a_{1990}, a_{1990}) =
$$

$$
(a_{1989}, a_{1990}) = \cdots = (a_1, a_2) = (19, 32) = 1.
$$


# <lo-sample/> LV.NOL.1991.10.4

Zināms, ka funkcija $f(x)$ definēta visām reālām argumenta vērtībām, un visiem $x$ pastāv vienādība

$$2f(x)+f(1-x)=2x.$$

Aprēķināt $f(1991)$.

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

Ievietojot dotajā vienādībā $x$ vietā $(1-x)$, iegūstam vienādojumu

$$
f(x)+2\cdot f(1-x)=2(1-x).
$$

Apvienojot ar pirmo vienādojumu, iegūstam sistēmu

$$
\begin{cases}
2\cdot f(x)+f(1-x)=2x,\\
f(x)+2\cdot f(1-x)=2\cdot(1-x).
\end{cases}
$$

Pareizinot pirmo vienādojumu ar $2$ un atņemot otru vienādojumu, iegūstam

$$
3\cdot f(x)=2\cdot 2x-2\cdot(1-x)=6x-2
$$

$$
f(x)=2x-\frac{2}{3}
$$

$$
f(1991)=3981\frac{1}{3}.
$$


# <lo-sample/> LV.NOL.1991.10.5

Kādā valstī ir $29$ pilsētas. No katras pilsētas iziet tieši $11$ vienvirziena autostrādes, un katrā pilsētā ieiet tieši $11$ vienvirziena autostrādes; katra autostrāde savieno divas pilsētas, neiegriežoties citās. Katras divas pilsētas savieno ne vairāk kā viena autostrāde.

Pierādīt, ka no katras pilsētas uz katru citu var atbraukt, braucot augstākais pa trim autostrādēm.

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

Aplūkosim patvaļīgas divas pilsētas $A$ un $B$; ar $X$ apzīmēsim to $11$ pilsētu kopu, kur ieiet autostrādes, izejošas no $A$, un ar $Y$ -- to $11$ pilsētu kopu, no kurām autostrādes ieiet pilsētā $B$.

Ja $A\cup X$ un $B\cup Y$ ir kopīga pilsēta, tad no $A$ uz $B$ var nokļūt pa $1$ vai $2$ autostrādēm.

Ja $A\cup X$ un $B\cup Y$ nav kopīgu punktu, tad aplūkosim visus ceļus, kas iziet no $X$ pilsētām. Tādu kopā ir $121$. No tiem $C_{11}^{2}=55$ var atgriezties kopā $A\cup X$. Tātad vismaz $121-55=66$ iziet ārpus kopas $A\cup X$. Tātad tie ieiet vismaz $6$ pilsētās. Tā kā kopas $A\cup X$ un $B\cup Y$ satur $24$ pilsētas, un kopā to ir $29$, tad atlikušo skaits ir $5$. Tas nozīmē, ka no $X$ kāda autostrāde vedīs uz $B\cup Y$ pilsētu. Tad no $A$ uz $B$ varēs aizbraukt pa $2$ vai $3$ autostrādēm.


# <lo-sample/> LV.NOL.1991.11.1

Vai eksistē tādi polinomi $P(x)$, $G(x)$ un $F(x)$, kas nav konstantes un kas apmierina sakarības

$$P'(x)=G(x),\quad G'(x)=F(x),\quad F'(x)=P(x)?$$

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

Nē, neeksistē. Polinoma $F(x)$ pakāpi apzīmēsim $\deg F(x)$. Ja polinoms $F(x)$ nav konstante, tad tā atvasinājuma pakāpe ir par $1$ mazāka nekā polinoma $F(x)$ pakāpe. Tad no dotajām vienādībām iegūstam

$$
\deg P(x)=\deg G(x)-1=\deg F(x)-2=\deg P(x)-3.
$$

Iegūta pretruna.


# <lo-sample/> LV.NOL.1991.11.2

Trijstūra piramīdā $SABC$ katras divas pretējās šķautnes ir savstarpēji perpendikulāras; $SH$ ir piramīdas augstums (skat. 41.3. zīm.).

![](LV.NOL.1991.11.2.png){ width=200px }

41.3. zīm.

Kā zīmējumā konstruēt piramīdas sānu skaldņu augstumus no virsotnes $S$? Konstrukciju pamatot.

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

Ar $\alpha$ apzīmēsim plakni, kas satur punktus $S$, $A$ un $H$. (Skat. 41.9. zīm.)

![](LV.NOL.1991.11.2A.png){ width=200px }

41.9. zīm.

Tā kā $SH \perp BC$ un $SA \perp BC$, tad plakne $\alpha$ ir perpendikulāra nogrieznim $BC$. Tā kā taisne $AH$ pieder plaknei $\alpha$, tad $AH \perp BC$. Arī $SM$ perpendikulārs $BC$, jo pieder plaknei $\alpha$.

Konstrukcijas gaita ir sekojoša. Konstruējam $AH$ krustpunktu ar $BC$, ko apzīmējam ar $M$, un savienojam $M$ ar $S$. $MS$ ir skaldnes $SBC$ augstums.


# <lo-sample/> LV.NOL.1991.11.3

Taisnleņķa trijstūrī hipotenūza un mediāna pret vienu no katetēm veido leņķi $\alpha$. Pierādiet, ka $\sin \alpha \leq \frac{1}{3}$.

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

Aplūkosim 41.10. zīm.

![](LV.NOL.1991.11.3A.png){ width=200px }

41.10. zīm.

Pret trijstūra $ABC$ hipotenūzu $AB$ novelkam mediānu $CS$. Tad $CS=\frac{1}{2}AB=AS$.

Apzīmēsim mediānu krustpunktu ar $O$. Tad $OS=\frac{1}{3}CS=\frac{1}{3}AS$. No šejienes seko prasītais:
$$
\sin \alpha=\frac{SP}{AS}\le \frac{OS}{AS}=\frac{1}{3}.
$$


# <lo-sample/> LV.NOL.1991.11.4

Dotas divas funkcijas $f(x)$ un $g(x)$ un pozitīva konstante $c$. Zināms, ka

1) $f(x)$ -- pāra funkcija,

2) $g(x)$ -- nepāra funkcija,

3) visiem $x$ pastāv vienādība $g(x)=f(x-c)$.

Jūsu uzdevums:

**(A)** uzrādīt kaut vienu šādu funkciju piemēru,

**(B)** pierādīt: ja $f$ nav konstanta funkcija, tad tā ir periodiska, un viens tās periods ir $4c$.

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

**(A)** Piemēram, $f(x)=g(x)=0$.

**(B)** Prasītais seko no vienādībām
$$
f(y)=g(y+c)=-g(-y-c)=-f(-y-c-c)=-f(-y-2c)=
$$
$$
-f(y+2c)=-g(y+3c)=g(-y-3c)=f(-y-3c-c)=f(y+4c).
$$


# <lo-sample/> LV.NOL.1991.11.5

Mežā dzīvo $12$ rūķīši; daži no tiem savā starpā draudzējas (visas draudzības ir abpusējas). Katram rūķītim ir nepāra skaits draugu. Katrs rūķītis dzīvo baltā vai sarkanā mājiņā. Katra gada $i$-tajā mēnesī $i$-tais rūķītis apmeklē visus savus draugus; $(i=1,2,\ldots,12)$. Ja vairums no tiem dzīvo citas krāsas mājiņā nekā viņš pats, tad rūķītis pēc atgriešanās mājās pārkrāso savu mājiņu tādā krāsā, kāda ir viņa draugu vairuma mājiņas.

Pierādīt, ka agri vai vēlu pārkrāsošana beigsies. (Rūķīši savas simpātijas vai antipātijas nemaina un dzīvo mūžīgi).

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

Apzīmēsim ar $S$ rūķīšu pāru skaitu, kuri draudzējas, bet kuru mājas ir dažādās krāsās. Viegli redzēt, ka katrā apmeklējumā, kad rūķītis pārkrāso savu māju, šis skaitlis samazināsies. Tā kā tas nevar turpināties bezgalīgi, tad pēc kāda laika skaitlis $S$ nemainīsies un pārkrāsošanās izbeigsies.


# <lo-sample/> LV.NOL.1991.12.1

Dots, ka $a$ un $n$ -- naturāli skaitļi, $n>1$.

**(A)** Pierādīt, ka $a^4-1$ nav pirmskaitlis.

**(B)** Pierādīt: ja $a^n-1$ ir pirmskaitlis, tad $a=2$ un $n$ ir pirmskaitlis.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $a^4-1=(a^2-1)(a^2+1)$.

Ja $a=1$, tad $a^4-1=0$ nav pirmskaitlis.

Ja $a>1$, tad $a^2-1>1$ un $a^2+1>1$, tātad $a^4-1$ sadalās divos reizinātājos lielākos par $1$ un tas nav pirmskaitlis.

**(B)** Ja $n$ nav pirmskaitlis, tad $n=m\cdot k$, un $a^n-1$ dalās ar $a^m-1$, tātad nav pirmskaitlis. Ja $a>2$, tad
$$
a^n-1=(a-1)(a^{n-1}+a^{n-2}+\cdots+1),
$$
no kurienes seko, ka $a^n-1$ nav pirmskaitlis.


# <lo-sample/> LV.NOL.1991.12.2

Dots, ka $x>1$ un $y>1$. Pierādīt, ka $\log_x y+\log_y x\ge 2$.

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

Ievērosim, ka $\log_x y\cdot \log_y x=\log_x x=1$. Apzīmēsim $\log_x y=a$. Tad mums ir jāpierāda nevienādība

$$a+\frac{1}{a}\ge 2,$$

kur $a$ pozitīvs skaitlis.

Tā seko no nevienādības starp skaitļu vidējo aritmētisko un vidējo ģeometrisko. Tiešām

$$a+\frac{1}{a}\ge 2\sqrt{a\cdot \frac{1}{a}}=2.$$


# <lo-sample/> LV.NOL.1991.12.3

Divas riņķa līnijas $\omega_1$ un $\omega_2$ atrodas viena ārpus otras. Novilkta taisne caur to centriem; tās krustpunktus ar $\omega_1$ un $\omega_2$, kas atrodas vistālāk viens no otra, apzīmējam attiecīgi ar $M$ un $N$. No $M$ novilktas divas pieskares riņķa līnijai $\omega_2$, no $N$ -- divas pieskares riņķa līnijai $\omega_1$. Riņķa līnijas $\omega_1$ iekšpusē konstruēta riņķa līnija $\omega_3$, kas pieskaras $\omega_1$ un abām no $M$ novilktajām pieskarēm; līdzīgi $\omega_2$ iekšpusē konstruēta riņķa līnija $\omega_4$, kas pieskaras $\omega_2$ un abām no $N$ novilktajām pieskarēm. Pierādīt, ka $\omega_3$ un $\omega_4$ rādiusi ir vienādi (skat. 41.4. zīm.).

![](LV.NOL.1991.12.3.png){ width=300px }

41.4. zīm.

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

![](LV.NOL.1991.12.3A.png){ width=300px }

41.11. zīm.

Apzīmēsim riņķa līniju $\omega_1$ un $\omega_2$ rādiusus attiecīgi ar $R_1$ un $R_2$, bet to centru attālumu ar $d$.

No punkta $M$ novilktās pieskares veido leņķi, kura bisektrise ir taisne $MN$. Ja $\varphi$ ir šī leņķa puse, tad
$$
\sin\varphi=\frac{R_2}{d+R_1}.
$$
Ja $r_3$ ir riņķa līnijas $\omega_3$ rādiuss, tad tās centrs atrodas uz taisnes $MN$, un attālums no $M$ līdz šim centram ir $2R_1-r_3$. Tāpēc
$$
r_3=(2R_1-r_3)\cdot \frac{R_2}{d+R_1}.
$$
No šejienes
$$
r_3(d+R_1+R_2)=2R_1R_2.
$$

Līdzīgi, aplūkojot no punkta $N$ novilktās pieskares riņķa līnijai $\omega_1$, iegūstam
$$
r_4(d+R_1+R_2)=2R_1R_2.
$$

Tātad $r_3=r_4$.


# <lo-sample/> LV.NOL.1991.12.4

Pierādīt identitāti

$$
\sin^3 \frac{\alpha}{3}+3\sin^3 \frac{\alpha}{3^2}+3^2\sin^3 \frac{\alpha}{3^3}+\cdots+3^{n-1}\sin^3 \frac{\alpha}{3^n}
=
\frac{1}{4}\left(3^n\sin \frac{\alpha}{3^n}-\sin \alpha\right).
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

Vienādību pierādīsim ar matemātisko indukciju.

Ja $n=1$, tad pārbaudām vienādību
$$
\sin^3\frac{\alpha}{3}=\frac{1}{4}\left(3\sin\frac{\alpha}{3}-\sin\alpha\right).
$$
Tā seko no identitātes

$$\sin3x=3\sin x-4\sin^3x.$$

To pierāda šādi

$$
\sin3x=\sin(2x+x)=\sin2x\cos x+\sin x\cos2x=
$$

$$
2\sin x\cos^2x+\sin x(1-2\sin^2x)=
$$

$$
2\sin x(1-\sin^2x)+\sin x-2\sin^3x=3\sin x-4\sin^3x.
$$

No šejienes seko arī formula

$$
\sin x=\frac{1}{3}\sin3x+\frac{4}{3}\sin^3x. \tag{1}
$$

Induktīvā pāreja. Pieņemsim, ka formula izpildās, ja $n=k$.

$$
\sin^3\frac{\alpha}{3}+3\sin^3\frac{\alpha}{3^2}+3^2\sin^3\frac{\alpha}{3^3}+\cdots+3^{k-1}\sin^3\frac{\alpha}{3^k}=
$$

$$
\frac{1}{4}\left(3^k\sin\frac{\alpha}{3^k}-\sin\alpha\right).
$$

Pārbaudīsim, ka tā izpildās, ja $n=k+1$.

$$
\sin^3\frac{\alpha}{3}+3\sin^3\frac{\alpha}{3^2}+3^2\sin^3\frac{\alpha}{3^3}+\cdots+3^{k-1}\sin^3\frac{\alpha}{3^k}+3^k\sin^3\frac{\alpha}{3^{k+1}}=
$$

$$
\frac{1}{4}\left(3^k\sin\frac{\alpha}{3^k}-\sin\alpha\right)+3^k\sin^3\frac{\alpha}{3^{k+1}}=
$$

$$
\frac{1}{4}\left(3^{k+1}\left(\frac{1}{3}\sin\frac{\alpha}{3^k}+\frac{4}{3}\sin^3\frac{\alpha}{3^{k+1}}\right)-\sin\alpha\right)=
$$

$$
\frac{1}{4}\left(3^{k+1}\sin\frac{\alpha}{3^{k+1}}-\sin\alpha\right).
$$

Identitāte pierādīta.


# <lo-sample/> LV.NOL.1991.12.5

Jānis uz vienas sarkanas un $100$ zilām kartiņām uzrakstījis dažādus naturālus skaitļus. Ar vienu jautājumu Andris var norādīt uz jebkurām $15$ kartiņām un uzzināt no Jāņa, vai uz tām uzrakstīto skaitļu summa ir pāra vai nepāra skaitlis. Kāds ir mazākais jautājumu skaits, ar kuru Andris var uzzināt, vai uz sarkanās kartiņas uzrakstīts pāra vai nepāra skaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal,QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Andris to var uzzināt ar trim jautājumiem. Skaitli, kas uzrakstīts uz sarkanās kartiņas, apzīmēsim ar $a$. Patvaļīgu uz zilās kartiņas uzrakstīto skaitli apzīmēsim ar $b$. Septiņu citu uz zilajām kartiņām uzrakstīto skaitļu grupu apzīmēsim ar $X$. Vēl divas septiņu atšķirīgu skaitļu grupas apzīmēsim ar $Y$ un $Z$. Andris var uzdot jautājumu par skaitļu summām, kas ietilpst kopās

$$
\begin{gathered}
\{a,X,Y\}\\
\{b,X,Z\}\\
\{b,Y,Z\}.
\end{gathered}
$$

Summējot šos skaitļus pēc moduļa $2$, Andris noskaidros skaitļa $a$ paritāti.

Tātad ar trim jautājumiem Andris var uzzināt skaitļa $a$ paritāti. Ar diviem jautājumiem nepietiek. Ja izvēlētas tikai divas kopas $A$ un $B$, tad aplūkosim trīs skaitļus: pirmo -- $x$, kas pieder $A$ un nepieder $B$; otro -- $y$, kas pieder gan $A$, gan $B$; trešo -- $z$, kas pieder $B$ un nepieder $A$. Izmainot šo skaitļu paritāti, skaitļu summu paritāte grupās $A$ un $B$ nemainās. Tātad, zinot grupu $A$ un $B$ summu paritātes, nevar noteikt neviena skaitļa paritāti.
