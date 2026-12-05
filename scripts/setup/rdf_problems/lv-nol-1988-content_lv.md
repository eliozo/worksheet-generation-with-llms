# <lo-sample/> LV.NOL.1988.4.1

Iedomāsimies, ka no naturālo skaitļu virknes $1, 2, 3, 4, \ldots$ izsvītroti visi tie skaitļi, kas dalās ar $6$. Atrast, kurš skaitlis starp palikušajiem atrodas

**(A)** desmitajā,

**(B)** $1988$-jā vietā?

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

**(A)** Skaitlis $11$.

**(B)** Mums jāzina, cik skaitļu ir izsvītrots līdz tam skaitlim, kuram pēc izsvītrošanas ir $1988.$ kārtas numurs. Tā kā ir izsvītrots katrs sestais skaitlis, tad atlikušie skaitļi sadalās grupās pa $5$ skaitļiem katrā.

$1988$ skaitļus var sadalīt $397$ grupās pa $5$ skaitļiem katrā un atliek $3$ skaitļi. Tātad izsvītroti ir $397$ skaitļi, un $1988$-ais skaitlis virknē ir $1988+397=2365$.


# <lo-sample/> LV.NOL.1988.4.2

Balta kuba virsmas nokrāsošanai vajag $1$ kg krāsas. Iedomāsimies, ka tas pats baltais kubs sagriezts $10\cdot10\cdot10$ mazākos vienādos kubiņos. Cik krāsas vajag visu šo kubiņu nokrāsošanai? (Pieņemsim, ka abos gadījumos krāsas slāņiem jābūt ar vienādu biezumu)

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

Apzīmēsim mazā kubiņa malas garumu ar $1$. Tad lielā kuba virsmas laukums ir $6\cdot 10^2$, bet visu mazo kubu virsmas laukums ir $10^3\cdot 6$; tātad vajadzēs $10$ reizes vairāk krāsas, t.i. $10$ kg krāsas.


# <lo-sample/> LV.NOL.1988.4.3

**(A)** Pamatojiet, kāpēc nevar aizstāt burtus ar cipariem (vienādus ar vienādiem, dažādus ar dažādiem) tā, lai iegūtu pareizu saskaitīšanas piemēru:

$$
\begin{array}{ccccc}
& D & I & V & I\\
+ & D & I & V & I\\
\hline
\text{Č} & E & T & R & I
\end{array}
$$

**(B)** Vai to var izdarīt, ja diviem dažādiem burtiem (bet ne vairāk) var atbilst vienādi cipari?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** No pēdējiem cipariem redzams, ka $I=0$. Tad $Č\ne 0$ un $T\ne 0$. Bet tādā gadījumā $T=Č=1$, bet tā ir pretruna.

**(B)** Jā, var, piemēram:

$$
\begin{array}{rrrrr}
 & 7 & 0 & 6 & 0 \\
 & 7 & 0 & 6 & 0 \\
\hline
1 & 4 & 1 & 2 & 0
\end{array}
$$


# <lo-sample/> LV.NOL.1988.4.4

Andris saskaitīja sešus viens otram sekojošus naturālus skaitļus un ieguva rezultātu, kurā katrs cipars no $2$ līdz $9$ sastopams vienu reizi, bet cipars $1$ -- divas reizes. Pierādīt, ka Andris kļūdījās.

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

Ievērosim, ka $a+(a+1)+(a+2)+(a+3)+(a+4)+(a+5)=6a+15$ dalās ar $3$, bet Andra iegūtais skaitlis ar $3$ nedalās, jo tā ciparu summa $1+(1+2+3+\ldots+9)=46$ nedalās ar $3$.


# <lo-sample/> LV.NOL.1988.4.5

Uz taisnes sēž trīs sienāži. Ik pa brīdim kāds no tiem pārlec pāri vienam no abiem pārējiem (bet ne abiem reizē). Vai var gadīties, ka pēc tam, kad visi sienāži kopā izdarījuši tieši $1001$ lēcienu, katrs no tiem atrodas tai pašā punktā, kur atradās sākumā?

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

Apzīmēsim sienāžus ar burtiem $A$, $B$, $C$. Viņu izvietojumus uz taisnes sadalīsim divās grupās:

$1.$ grupa: $(A,B,C)$, $(B,C,A)$, $(C,A,B)$;

$2.$ grupa: $(A,C,B)$, $(B,A,C)$, $(C,B,A)$.

Redzams, ka pēc jebkura lēciena mainās izvietojumu grupa. Tāpēc pēc $1001$ lēciena nav iespējams sienāžu sākotnējais izvietojums.


# <lo-sample/> LV.NOL.1988.5.1

Dots, ka $|a|\leq 10$, $|b|\leq 10$, $|c|\leq 10$. Kādu vislielāko vērtību var pieņemt izteiksme $3a-2b+7c$?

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

Dotā izteiksme pieņem vislielāko vērtību, ja $a$ un $c$ pieņem vislielāko iespējamo vērtību, bet $b$ -- vismazāko. Tātad $a=c=10$ un $b=-10$. Iegūstam rezultātu $3a-2b+7c=120$.


# <lo-sample/> LV.NOL.1988.5.2

Šorīt skolēnu teātra trupas dalībnieks Andris sareizināja savu pilno gadu skaitu, dzimšanas datumu un tā mēneša kārtas numuru, kurā viņš dzimis. Iznāca $2821$. Kad Andris dzimis? (Norādiet gadu, mēnesi un datumu.)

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

Ievērosim, ka $2821=7\cdot31\cdot13$. Mēneša kārtas numurs var būt tikai $1$ vai $7$. Ja tas būtu $1$, tad vecuma un datuma reizinājums būtu $7\cdot13\cdot31$. Tā kā datums nepārsniedz $31$, tad Andra vecums būtu vismaz $91$ gads. Tā nevar būt, tāpēc Andris ir dzimis jūlijā un viņa vecuma un datuma reizinājums ir $13\cdot31$. Tātad viņa vecums ir $13$ gadi un dzimšanas datums ir $31$.

Tā kā šis uzdevums formulēts $1988.$ gada februārī, tad Andris ir dzimis $1974.$ gada $31.$ jūlijā.


# <lo-sample/> LV.NOL.1988.5.3

Rūtiņu lapā uzzīmēts kvadrāts, kas sastāv no $5\cdot 5$ rūtiņām. Uzzīmēt slēgtu lauztu līniju, kas neiziet ārpus kvadrāta, pati sevi krusto vismaz $10$ punktos un kuras visi posmi iet pa rūtiņu līnijām.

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

To var izdarīt, piemēram, tā, kā parādīts 38.3. zīmējumā.

![](LV.NOL.1988.5.3A.png){ width=100px }

38.3. zīm.


# <lo-sample/> LV.NOL.1988.5.4

Jānis sareizināja visus naturālos skaitļus no $1$ līdz $13$ (ieskaitot) un atrada rezultāta otro pakāpi. Iznāca

$$387757880\ast 3632640000,$$

kur viens cipars aizstāts ar zvaigznīti.

Atrodiet, kāds cipars aizstāts ar zvaigznīti.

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

Jāņa iegūtais reizinājums dalās ar $9$; tātad arī tā ciparu summa dalās ar $9$. Šī ciparu summa ir $77+\ast$. Lai šī summa dalītos ar $9$, ciparam $\ast$ ir jābūt vienādam ar $4$.


# <lo-sample/> LV.NOL.1988.6.1

Dots, ka $a$ un $b$ ir neparalēlas taisnes. Plaknē uzzīmēja vēl $10$ taisnes; katra no tām paralēla vai nu $a$, vai $b$. Pēc tam taisnes $a$ un $b$ nodzēsa.

Cik punktos krustojas palikušās $10$ taisnes?

Atrodiet visas iespējas un pierādiet, ka citu, bez jūsu atrastajām, nav.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Taisnei $a$ var būt $0$, $1$, $2$, $\ldots$, $10$ taisnes; taisnei $b$ -- atbilstoši $10$, $9$, $8$, $\ldots$, $0$ taisnes. Iegūstam, ka krustpunktu skaits var būt $0$, $1\cdot9=9$, $2\cdot8=16$, $3\cdot7=21$, $4\cdot6=24$, $5\cdot5=25$.


# <lo-sample/> LV.NOL.1988.6.2

Koordinātu plaknē atzīmēti punkti $(1,3)$, $(4,2)$, $(7,4)$, $(4,6)$, $(10,6)$. Cik ir tādu lineāru funkciju, kuru grafiki iet caur vismaz diviem no šiem punktiem?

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

Caur pieciem punktiem, izvēloties tos pa diviem, var novilkt $10$ taisnes. Mūsu gadījumā trīs no tām sakrīt un viena ir perpendikulāra abscisu asij. Tātad pavisam ir $7$ funkcijas.


# <lo-sample/> LV.NOL.1988.6.3

Naturālus skaitļus no $1$ līdz $25$ ieskaitot jāsadala vairākās grupās (katram skaitlim jānonāk tieši vienā grupā) tā, lai katrā grupā mazākais skaitlis būtu $8$ reizes mazāks par visu citu šīs grupas skaitļu summu.

Vai to var izdarīt?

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

Saskaņā ar uzdevuma nosacījumiem katrā grupā skaitļu summai jādalās ar $9$; tātad visu skaitļu summai arī jādalās ar $9$, bet $1+2+3+\cdots+25=\frac{25\cdot26}{2}=325$ nedalās ar $9$.

Tas nozīmē, ka to izdarīt nevar.


# <lo-sample/> LV.NOL.1988.6.4

Uz tāfeles uzrakstīts vienādojums

$$13x+41=0.$$

Ar vienu gājienu atļauts palielināt vai pamazināt par $1$ vai nu koeficientu pie $x$, vai brīvo locekli (katrā gājienā tikai vienu no tiem). Daudzkārt izpildot šādus gājienus, jāiegūst vienādojums

$$17x+11=0.$$

Vai to var izdarīt tā, lai nevienam no pārveidojumu gaitā iegūtajiem vienādojumiem nebūtu veselu sakņu?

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

Nē, nevar. Aplūkosim vienādojumu $ax+b=0$. Sākumā starpība $a-b$ ir mazāka par $0$, bet beigās lielāka par $0$. Tā kā šī starpība katrā gājienā mainās par $1$, tad bija tāds moments, kad $a-b$ bija nulle. Šajā brīdī vienādojumam bija vesela sakne "$-1$".


# <lo-sample/> LV.NOL.1988.6.5

Uz skaitļu taisnes atzīmēti $15$ punkti $1, 2, 3, \ldots, 14, 15$. Vienā no tiem sēž sienāzis. Ar vienu lēcienu sienāzis var pārlēkt pa labi vai kreisi (pēc savas izvēles) par vienu no četriem attālumiem: $4, 5, 6$ vai $7$. Lēkāšanas gaitā sienāzis drīkst nonākt tikai atzīmētajos punktos.

Vai sienāzis var lēkāt tā, lai katrā no atzīmētajiem punktiem nonāktu tieši vienu reizi un ar pēdējo gājienu atgrieztos izejas punktā?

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

Nē, nevar. Nokrāsosim punktus $1$, $2$, $3$, $4$, $12$, $13$, $14$, $15$ zilus, bet citus -- baltus. Sienāzis nevar uzreiz no zila punkta pārlēkt uz zilu. Tātad starp katriem diviem ziliem punktiem, kuros nonāk sienāzis, viņam jānonāk vismaz vienā baltā. No šejienes seko, ka balto punktu skaitam jābūt vismaz $8$, bet to ir tikai $7$.


# <lo-sample/> LV.NOL.1988.7.1

Pierakstiet katram no skaitļiem $11, \sqrt{45}, \sqrt{121}, \sqrt{5}, \sqrt{80}$ "plus" vai "mīnus" zīmi tā, lai iegūto skaitļu summa būtu nulle. Pietiek parādīt vienu veidu, kā to var izdarīt.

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

To var izdarīt, piemēram, šādi:

$$11+\sqrt{45}-\sqrt{121}+\sqrt{5}-\sqrt{80}=11+3\sqrt{5}-11+\sqrt{5}-4\sqrt{5}=0.$$


# <lo-sample/> LV.NOL.1988.7.2

Izliektā četrstūrī $ABCD$ punkti $M, N, P$ un $K$ ir malu $AB$ un $CD$ un diagonāļu $AC$ un $BD$ viduspunkti. Dots, ka nekādi trīs no punktiem $M, N, P$ un $K$ neatrodas uz vienas taisnes. Pierādīt, ka $M, N, P$ un $K$ ir paralelograma virsotnes.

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

Skat. 38.4. zīm.

![](LV.NOL.1988.7.2A.png){ width=200px }

38.4. zīm.

No trijstūru viduslīniju īpašībām seko, ka $MP\parallel BC\parallel KN$ un $MK\parallel AD\parallel PN$. Tātad četrstūris $PNKM$ ir paralelograms.


# <lo-sample/> LV.NOL.1988.7.3

Pierādīt, ka $2^6+2^4\cdot 7^5+7^{10}$ ir salikts skaitlis.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apgalvojums seko no vienādības

$$2^6+2^4\cdot 7^5+7^{10}=\left(2^3\right)^2+2\cdot 2^3\cdot 7^5+\left(7^5\right)^2=\left(2^3+7^5\right)^2.$$


# <lo-sample/> LV.NOL.1988.7.4

Kvadrātiska tabula sastāv no $3\times 3$ rūtiņām. Vai iespējams tās rūtiņās ierakstīt dažādus nenulles ciparus tā, lai no katriem diviem blakus ierakstītajiem cipariem varētu sastādīt pirmskaitli, abus ciparus izmantojot katru tieši vienu reizi?

(Ciparus sauc par blakus ierakstītiem, ja tie atrodas rūtiņās, kurām ir kopīga mala.)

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

Nē, nevar. Cipari $2$, $5$ un $8$ var atrasties blakus tikai ar cipariem $3$ un $9$. Tas seko no tā, ka pirmskaitļa otrais cipars nevar būt $2$, $5$ vai $8$. Tālāk aplūkosim skaitļus $21$, $23$, $24$, $25$, $26$, $27$, $28$, $29$.

Redzam, ka starp tiem tikai $23$ un $29$ ir pirmskaitļi; līdzīgi aplūko ciparus $5$ un $8$. Tātad cipari $2$, $5$ un $8$ atrodas stūros (skat. 38.5. zīm.).

![](LV.NOL.1988.7.4A.png){ width=100px }

38.5. zīm.

Bet tās četras rūtiņas, kas atrodas blakus atzīmētajām rūtiņām, nevar aizpildīt ar diviem cipariem $3$ un $9$.


# <lo-sample/> LV.NOL.1988.7.5

Pa apli ierakstītas "$+$" un "$-$" zīmes, kā parādīts zīmējumā:

![](LV.NOL.1988.7.5.png){ width=250px }

38.1. zīm.

Ar vienu gājienu atļauts mainīt uz pretējām jebkuras divas zīmes. Vai, daudzkārt izpildot šādus gājienus, var iegūt ainu, kas attēlota 38.2. zīmējumā.

38.2. zīm.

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

Nē, nevar. Ja ar vienu gājienu maina divas vienādas zīmes, tad “$+$” zīmju skaits mainās par $2$; pretējā gadījumā “$+$” zīmju skaits nemainās. Tātad “$+$” zīmju skaits vienmēr paliks pāra skaitlis, un iegūt prasīto konfigurāciju nav iespējams.


# <lo-sample/> LV.NOL.1988.8.1

Trijstūrī $ABC$ novilkta mediāna $AM$. Uz tās ņemts tāds punkts $K$, ka $AK:KM=1:2$. Taisne $BK$ krusto malu $AC$ punktā $L$. Atrast attiecību $AL:LC$ (skat. 38.1. zīm.).

![](LV.NOL.1988.8.1.png){ width=250px }

38.1.zīm.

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

Aplūkosim 38.3. zīmējumu.

![](LV.NOL.1988.8.1A.png){ width=250px }

38.3.zīm.

Novelkam $MR \parallel BL$. No Talesa teorēmas seko vienādības

$$
\frac{AL}{LR}=\frac{AK}{KM}=\frac{1}{2},
$$

$$
\frac{LR}{RC}=\frac{BM}{MC}=1 \quad \Rightarrow \quad LC=2\cdot LR \quad \Rightarrow
$$

$$
\frac{AL}{LC}=\frac{AL}{2\cdot LR}=\frac{1}{4}.
$$


# <lo-sample/> LV.NOL.1988.8.2

Andris iedomājies veselu pozitīvu skaitli $x$, kas apmierina nevienādības $1 \le x \le 12$. Juris viņam var uzdot jautājumus: "Vai taisnība, ka Tu esi iedomājies skaitli $y$?" (Juris pats izvēlas $y$ vērtības). Uz katru jautājumu Andris atbild:

**(A)** "Tev ir taisnība", ja $x=y$;

**(B)** "Tu esi tuvu patiesībai", ja $0<|x-y|\le 3$;

**(C)** "Tu esi tālu no patiesības", ja $|x-y|>3$.

Pierādīt, ka Juris var panākt, lai Andris pateiktu "Tev ir taisnība", uzdodot ne vairāk kā $4$ jautājumus.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Juris pirmo jautājumu uzdod par skaitli $6$. Iespējamas trīs atbildes:

$1$) Tev taisnība. Tad viss noskaidrots.

$2$) Tu esi tālu no taisnības. Tad Andris varēja iedomāties skaitļus $1$, $2$, $10$, $11$ vai $12$.

Nākošo jautājumu Juris uzdod par skaitli $10$.

**(A)** Ja atbilde ir “tas ir taisnība”, tad viss skaidrs;

**(B)** Abos pārējos gadījumos atlikuši divi skaitļi; skaidrs ka ar diviem jautājumiem tiks iegūta apstiprinoša atbilde.

$3$) Tu esi tuvu patiesībai. Tad Andris varēja iedomāties skaitļus $3, 4, 5, 7, 8, 9$. Nākošo jautājumu Juris uzdod par skaitli $4$. Vienīgais gadījums, kad atliek $3$ skaitļi ir, ja atbilde ir "Tu esi tuvu patiesībai". Tad šie skaitļi ir $3, 5$ un $7$.

Tagad varam uzdot jautājumu par skaitli $3$. Katra no atbildēm viennozīmīgi norāda, kāds skaitlis iedomāts.


# <lo-sample/> LV.NOL.1988.8.3

Šaurleņķa trijstūrī $ABC$ ievilktā riņķa līnija pieskaras malām $AB$ un $CB$ attiecīgi punktos $N$ un $M$. Zināms, ka $AM=NC$. Pierādīt, ka $ABC$ ir vienādsānu trijstūris.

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

Apskatīsim 38.4. zīmējumu.

![](LV.NOL.1988.8.3A.png){ width=250px }

38.4. zīm.

Ar $O$ apzīmēsim ievilktās riņķa līnijas centru; tad $ON$ un $OM$ ir perpendikuli pret atbilstošajām malām. Taisnleņķa trijstūri $ONB$ un $OMB$ ir vienādi, jo $ON=OM$ un $OB$ kopīga hipotenūza. Tātad $BN=BM$; no dotā $AM=CN$. No šejienes seko trijstūru $AMB$ un $CNB$ vienādība (leņķis $B$ tiem ir kopīgs). Tātad $AB=BC$.


# <lo-sample/> LV.NOL.1988.8.4

Dots, ka vienlaicīgi izpildās vienādības

$$
x+y+z=5 \quad \text{un} \quad x \cdot y+x \cdot z+y \cdot z=3.
$$

Pierādīt, ka $-1 \le z \le \frac{13}{3}$.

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

No dotajām vienādībām iegūstam

$$
x^2+y^2+z^2=(x+y+z)^2-2\cdot(xy+xz+yz)=5^2-2\cdot3=19.
$$

Ja $z<-1$, tad $x+y>6$; no šejienes

$$
x^2+y^2\ge \frac{(x+y)^2}{2}>\frac{36}{2}=18 \quad \Rightarrow
$$

$$
x^2+y^2+z^2>18+1=19.
$$

Iegūta pretruna. Līdzīgi iegūstam pretrunu gadījumā, ja $z>\frac{13}{3}$. Tātad $-1\le z\le \frac{13}{3}$.


# <lo-sample/> LV.NOL.1988.8.5

Atrisināt veselos skaitļos vienādojumu

$$
x^3-y^3=2 \cdot x \cdot y+8,
$$

ja zināms, ka $x \ge 0$ un $y \ge 0$.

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

No nevienādības $x^3-y^3=2xy+8>0$ seko, $x>y$.

Ja $y=0$, tad iegūstam atrisinājumu $x=2$, $y=0$.

Uzskatīsim, ka $y\ne0$. Pieņemsim, ka $x-y\ge2$. Tad

$$
x^3-y^3=(x-y)\cdot(x^2+xy+y^2)\ge2\cdot3xy=2xy+4xy\ge2xy+12>2xy+8.
$$

Tātad prasītā vienādība nevar izpildīties.

Tātad $x-y=1$. Ievietojot $x=y+1$ dotajā vienādojumā, iegūstam

$$
3y^2+3y+1=2y^2+2y+8 \Longleftrightarrow
$$

$$
y^2+y-7=0.
$$

Šim vienādojumam nav atrisinājumu veselos skaitļos. Tātad vienīgais atrisinājums ir $x=2,\ y=0$.


# <lo-sample/> LV.NOL.1988.9.1

Četrstūra piramīdā $ABCDS$ punkts $S$ ir virsotne, $ABCD$ -- pamats. Konstruēt zīmējumā piramīdas šķēlumu ar plakni, kas iet caur šķautņu $SA$ un $CD$ viduspunktiem un skaldnes $SBC$ mediānu krustpunktu.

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

Apzīmēsim ar $K$ šķautnes $SA$ viduspunktu, ar $L$ -- šķautnes $DC$ viduspunktu, ar $M$ -- skaldnes $SBC$ mediānu krustpunktu.

Apzīmēsim ar $R$ šķautnes $BC$ viduspunktu. Tad plaknē $ASR$ atradīsim taisņu $KM$ un $AR$ krustpunktu $T$.

Tagad piramīdas pamatplaknē mums ir divi punkti $L$ un $T$, kas pieder šķēluma plaknei. Novelkam taisni $LT$, iegūstam plaknes šķēluma nogriezni $LP$ ar piramīdas pamata plakni ($P\in BC$). Tālākā konstrukcijas gaita ir standarta:

$PM\cap SB=Q,\ PL\cap AD=U,\ UK\cap SD=V$.

Meklētais šķēlums ir piecstūris $PQKVL$.


# <lo-sample/> LV.NOL.1988.9.2

Vai var atrast $1988$ dažādus naturālus skaitļus tā, lai neviens no šiem skaitļiem, ne arī to summas pa $2$, pa $3$, $\ldots$, pa $1988$ nebūtu vesela skaitļa kvadrāts?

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

Jā, var. Ņemsim skaitļus $2,\ 2^3,\ 2^5,\ldots,\ 2^{2\cdot 1988-1}$. Aplūkosim jebkuru šo skaitļu summu $2^{k_1}+2^{k_2}+\cdots+2^{k_r}$, $k_1<k_2<\cdots<k_r$. Šī summa dalās ar $2^{k_1}$, bet nedalās ar lielāku divnieka pakāpi; tātad pirmskaitlis $2$ ieiet šajā summā kā reizinātājs nepāra pakāpē, un šī summa nav naturāla skaitļa kvadrāts.


# <lo-sample/> LV.NOL.1988.9.3

**(A)** Vai eksistē tāds $x$, ka vienlaicīgi pastāv nevienādības

$$
\sin(i \cdot x)<0,\ \text{ja } i=1;3;5;\ldots;1985;
$$

$$
\sin(i \cdot x)>0,\ \text{ja } i=2;4;6;\ldots;1986;
$$

un $\sin(1987 \cdot x)>0$.

**(B)** Kastē atrodas $100$ vienādas formas un materiāla zīmītes, uz kurām uzrakstīts pa vienam naturālam skaitlim no $1$ līdz $100$ (katrs skaitlis uz vienas zīmītes). Andris un Juris reizē uz labu laimi izvelk pa vienai zīmītei.

Ja izvilkto skaitļu summa ir pāra skaitlis, uzvar Andris; ja tā ir nepāra skaitlis, uzvar Juris. Vai abiem zēniem ir vienādas izredzes uzvarēt?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ņemam $x=\pi+\varepsilon$, kur $\varepsilon$ -- mazs pozitīvs skaitlis. Tad

$$ix=i\pi+i\varepsilon\quad (i\text{ -- naturāls skaitlis}).$$

Ja $i\varepsilon<\pi$, tad pie pāra skaitļiem $i$ ir spēkā nevienādība $\sin(ix)>0$, pie nepāra $i$ -- nevienādība $\sin(ix)<0$.

Tātad mūs apmierinās $\varepsilon$, kam izpildās nevienādības

$$1986\cdot \varepsilon<\pi,\quad 1987\cdot \varepsilon>\pi.$$

Varam ņemt jebkuru $\varepsilon$ no intervāla $\left(\dfrac{\pi}{1987},\dfrac{\pi}{1986}\right)$.

**(B)** Kastē ir $50$ pāra skaitļu un $50$ nepāra skaitļu. Ja izvelk dažādas paritātes skaitļus (tādu iespēju ir $2\cdot 50\cdot 50$), uzvar Juris. Iespēju izvilkt abus pāra skaitļus ir $50\cdot 49$; iespēju izvilkt abus nepāra skaitļus -- tikpat. Tātad Andrim labvēlīgi ir $2\cdot 50\cdot 49$ gadījumi. Redzam, ka Jura izredzes uzvarēt ir lielākas.


# <lo-sample/> LV.NOL.1988.9.4

Dots izliekts četrstūris $ABCD$ ar laukumu $S$. No punkta $O$ atlikti vektori
$\overrightarrow{OM}=\overrightarrow{AB}$, $\overrightarrow{ON}=\overrightarrow{BC}$, $\overrightarrow{OK}=\overrightarrow{CD}$, $\overrightarrow{OL}=\overrightarrow{DA}$.

Atrast četrstūra $MNKL$ laukumu.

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

Aplūkosim 38.5. zīmējumu.

![](LV.NOL.1988.9.4A.png){ width=400px }

38.5. zīm.

No dotā seko, ka $OM=AB$, $ON=BC$, $\angle ABC=180^{\circ}-\angle MON$; tātad

$$
S_{ABC}=\frac{1}{2}AB\cdot BC\cdot \sin \angle ABC=\frac{1}{2}OM\cdot ON\cdot \sin \angle MON=S_{MON}.
$$

Līdzīgi pierāda, ka $S_{BCD}=S_{NOK}$, $S_{CDA}=S_{KOL}$, $S_{DAB}=S_{LOM}$.

Summējot šīs vienādības iegūstam

$$
\begin{aligned}
S_{MNLK}&=S_{MON}+S_{NOK}+S_{KOL}+S_{LOM}=\\
&=S_{ABC}+S_{BCD}+S_{CDA}+S_{DAB}=2\cdot S_{ABCD}=2\cdot S.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1988.9.5

Pozitīvi skaitļi $a$, $b$ un $c$ ir trijstūra malu garumi un apmierina vienādību

$$
2\left(bc^2+ca^2+ab^2\right)=b^2c+c^2a+a^2b+3abc.
$$

Pierādīt, ka šis trijstūris ir vienādmalu.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No teorēmas par vidējo aritmētisko un vidējo ģeometrisko seko nevienādība

$$
bc^2+ca^2+ab^2\ge 3\sqrt[3]{bc^2\cdot ca^2\cdot ab^2}=3abc.
$$

Pieņemsim, ka $a\le b\le c$. Tad

$$
0\ge (a-b)\cdot(a-c)\cdot(b-c)=b^2c+c^2a+a^2b-bc^2-ca^2-ab^2 \quad \Rightarrow
$$

$$
bc^2+ca^2+ab^2\ge b^2c+c^2a+a^2b.
$$

Summējot šīs divas nevienādības, iegūstam

$$
2\cdot\left(bc^2+ca^2+ab^2\right)\ge b^2c+c^2a+a^2b+3abc.
$$

Ievērosim, ka, lai izpildītos vienādība, arī abām sākotnējām nevienādībām ir jābūt vienādībām. Pirmajā nevienādībā vienādība iespējama tikai, ja $bc^2=ca^2=ab^2$. No šejienes seko, ka $a^2=bc$, $b^2=ac$, $c^2=ab$. Pieņemsim, ka nevienādībā $a\le b\le c$ kāda nevienādība ir stingra; tad $c^2>ab$. Iegūta pretruna; tātad $a=b=c$.


# <lo-sample/> LV.NOL.1988.10.1

Dots, ka $\sin x+\cos x=a$, $\sin y+\cos y=b$.

Aprēķināt $\sin(x+y)\cdot\cos(x-y)$.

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

Kāpinot dotās vienādības kvadrātā, iegūstam

$$
a^2=(\sin x+\cos x)^2=\sin^2 x+2\sin x\cos x+\cos^2 x=1+\sin 2x \quad \Rightarrow
$$

$$
\sin 2x=a^2-1;
$$

$$
\sin 2y=b^2-1.
$$

Pārveidojot trigonometrisko funkciju reizinājumu summā, iegūstam

$$
\begin{aligned}
\sin(x+y)\cdot \cos(x-y)
&= \frac{1}{2}(\sin(x+y+x-y)+\sin(x+y-x+y))=\\
&= \frac{1}{2}(\sin 2x+\sin 2y)=\frac{a^2+b^2-2}{2}.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1988.10.2

Doti $6$ dažādi naturāli skaitļi; neviens no tiem nepārsniedz $107$. Pierādīt, ka no šiem skaitļiem var izvēlēties $3$ skaitļus tā, lai katru divu izvēlēto skaitļu reizinājums būtu lielāks par trešo.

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

Pieņemsim pretējo, ka tādus $3$ skaitļus izvēlēties nevar. Sakārtosim dotos skaitļus augošā secībā $a_1<a_2<a_3<a_4<a_5<a_6$.

Skaidrs, ka $a_1\geq 1$, $a_2\geq 2$ un $a_3\geq 3$.

Ja $a_4<2\cdot 3=6$, tad skaitļu trijnieks $a_2$, $a_3$, $a_4$ apmierinātu uzdevuma nosacījumus; tātad $a_4\geq a_2\cdot a_3\geq 6$.

Līdzīgi iegūstam $a_5\geq a_3\cdot a_4\geq 3\cdot 6=18$, $a_6\geq a_4\cdot a_5\geq 6\cdot 18=108$. Iegūta pretruna ar uzdevuma nosacījumiem; apgalvojums pierādīts.


# <lo-sample/> LV.NOL.1988.10.3

Riņķa līnijā $\omega$ novilkta horda $AB$, kas nav diametrs. Uz šīs hordas atzīmēts punkts $N$, kas nesakrīt ne ar $A$, ne ar $B$. Konstruētas divas dažādas riņķa līnijas $\omega_1$ un $\omega_2$; katra no tām pieskaras hordai $AB$ punktā $N$ un riņķa līnijai $\omega$.

Pierādīt, ka $\omega_1$ un $\omega_2$ rādiusu attiecība (mazākais pret lielāko) nav atkarīga no punkta $N$ stāvokļa uz hordas $AB$.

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

Aplūkosim 38.6. zīmējumu.

![](LV.NOL.1988.10.3A.png){ width=200px }

38.6. zīm.

Apzīmēsim $NT=OK=a$, $OT=h$, riņķa līnijas $\omega$ rādiusu ar $R$, riņķa līnijas $\omega_1$ rādiusu ar $x$, riņķa līnijas $\omega_2$ rādiusu ar $y$.

No taisnleņķa trijstūra $OKM$ iegūstam:

$$
\begin{aligned}
(R-x)^2 &= a^2+(h+x)^2 \quad \Rightarrow\\
R^2-2Rx+x^2 &= a^2+h^2+2hx+x^2 \quad \Rightarrow\\
x &= \frac{R^2-a^2-h^2}{2R+2h},
\end{aligned}
$$

No taisnleņķa trijstūra $OKL$ iegūstam:

$$
\begin{aligned}
(R-y)^2 &= a^2+(y-h)^2 \quad \Rightarrow\\
R^2-2Ry+y^2 &= a^2+y^2-2yh+h^2 \quad \Rightarrow\\
y &= \frac{R^2-a^2-h^2}{2R-2h}.
\end{aligned}
$$

No šejienes $\frac{x}{y}=\frac{R-h}{R+h}$; tātad aplūkojamā attiecība nav atkarīga no punkta $N$ novietojuma uz hordas $AB$.


# <lo-sample/> LV.NOL.1988.10.4

Uz katras no piramīdas $ABCD$ šķautnēm atzīmēts vektors ar garumu $1$. Kādas vērtības var pieņemt visu šo vektoru summas garums (modulis)?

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

Šo vektoru summas garums ir lielāks par $0$ un mazāks par $6$.


# <lo-sample/> LV.NOL.1988.10.5

Skaitļi $a_0$, $a_1,\ldots,a_{17}$ izvēlēti tā, ka vienādība

$$
1+x+x^2+x^3+x^4+\cdots+x^{16}+x^{17}=
$$

$$
a_0+a_1(x+1)+a_2(x+1)^2+\cdots+a_{17}(x+1)^{17}
$$

ir identitāte.

**(A)** atrast $a_0$,

**(B)** atrast $a_1$.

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

**(A)** Ievietojot dotajā vienādojumā $x=-1$, iegūstam

$$1+(-1)+(-1)^2+\cdots+(-1)^{17}=a_0.$$

No šejienes $a_0=0$.

**(B)** Aplūkosim doto izteiksmju atvasinājumus. Iegūsim vienādību

$$1+2x+3x^2+4x^3+\cdots+17x^{16}=a_1+2a_2(x+1)+3a_3(x+1)^2+\cdots+17a_{17}(x+1)^{16}.$$

Ievietojot šajā vienādībā $x=-1$, iegūstam

$$a_1=1+2\cdot(-1)+3\cdot(-1)^2+\cdots+17\cdot(-1)^{16}=$$

$$(1-2)+(3-4)+(5-6)+\cdots+(15-16)+17=25.$$


# <lo-sample/> LV.NOL.1988.11.1

Regulāra trijstūra $ABC$ iekšpusē ņemts punkts $P$ (skat. 38.2. zīm.). Pierādīt, ka var atrast trijstūri, kura malas vienādas ar $PA$, $PB$ un $PC$.

![](LV.NOL.1988.11.1.png){ width=200px }

38.2. zīm.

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

Skat. 38.7. zīmējumu.

![](LV.NOL.1988.11.1A.png){ width=200px }

38.7. zīm.

Ievērosim, ka $PA+PB>AB>PC$, jo trijstūra iekšpusē jebkurš nogrieznis ir īsāks par trijstūra garāko malu.

Līdzīgi pierāda, ka $PA+PC>PB$ un $PB+PC>PA$. Tas nozīmē, ka no nogriežņiem $PA$, $PB$ un $PC$ var izveidot trijstūri.


# <lo-sample/> LV.NOL.1988.11.2

Dots, ka $a$ un $b$ -- naturāli skaitļi un $a^2+b^2$ dalās ar $3$. Pierādīt, ka $a^2+b^2$ dalās ar $9$.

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

Skaitļu kvadrāti pēc moduļa $3$ pieņem vērtības $0$ un $1$. Tātad no kongruences

$$a^2+b^2\equiv 0\pmod{3}$$

seko, ka $a\equiv b\equiv 0\pmod{3}$. Tā kā $a$ un $b$ dalās ar $3$, tad $a^2$ un $b^2$ dalās ar $9$; līdz ar to arī $a^2+b^2$ dalās ar $9$.


# <lo-sample/> LV.NOL.1988.11.3

Taisnā trijstūra prizmā $M$ un $M_1$ ir pamatu mediānu krustpunkti, $O$ -- nogriežņa $MM_1$ viduspunkts. Caur $O$ novilkta plakne, kas krusto visas prizmas sānu šķautnes.

Pierādīt, ka tā dala prizmas tilpumu uz pusēm.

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

Apzīmējam prizmas pamata laukumu ar $S$. Uzdevuma atrisinājums acīmredzami seko no diviem apgalvojumiem (skat. 38.8. zīm.).

![](LV.NOL.1988.11.3A.png){ width=200px }

38.8. zīm.

(1) $ABCPTR$ tilpums ir $\frac{1}{3}S\cdot(AP+CR+BT)$; tad analoģiski $A_1B_1C_1PTR$ tilpums ir $\frac{1}{3}S\cdot(A_1P+C_1R+B_1T)$.

(2) $AP+CR+BT=3\cdot MO$; tad analoģiski $A_1P+C_1R+B_1T=3\cdot M_1O$.

Uzskatīsim, ka $P$ ir viszemākais no punktiem $P$, $R$, $T$. Novelkam caur $P$ plakni $PKL$, kas paralēla prizmas pamata plaknei (skat. 38.9. zīm.).

![](LV.NOL.1988.11.3B.png){ width=250px }

38.9. zīm.

Ķermenis $PLKRT$ sastāv no divām piramīdām $LPKR$ un $PRKT$. Otra no tām ir vienliela ar piramīdu $PLKT$ (tām ir kopīga skaldne $PKT$ un vienādi augstumi pret to, jo $KL$ paralēla $PTK$).

Tāpēc $V_{PLKRT}=V_{PLKR}+V_{PLKT}=\frac{1}{3}\cdot S\cdot(LR+KT)$. Tāpēc

$$
V_{ABCPTR}=\frac{1}{3}\cdot S\cdot (LR+KT)+S\cdot AP=
$$

$$
\frac{1}{3}\cdot S\cdot (AP+(LR+AP)+(KT+AP))=\frac{1}{3}\cdot S\cdot (AP+CR+BT).
$$

Pirmais apgalvojums pierādīts.

Apskatām prizmas šķēlumu ar plakni $BB_1M_1M$. Tā krusto šķautnes $A_1C_1$ un $AC$ to viduspunktos $Z_1$ un $Z$, tātad arī $PR$ tā viduspunktā $N$ (skat. 38.10. zīm.).

No trapeces $APRC$ seko, ka $PA+RC=2\cdot NZ$.

No trijstūru $NEO$ un $OFT$ līdzības (skat. 38.10. zīm.) seko, ka

$$
\frac{OE}{TF}=\frac{NE}{OF}=\frac{ZM}{MB}=\frac{1}{2},\text{ tātad }\frac{OM-NZ}{TB-OM}=\frac{1}{2};
$$

no šejienes $2\cdot NZ+TB=3\cdot MO$, tātad $PA+RC+TB=3\cdot MO$. Otrais apgalvojums pierādīts.

![](LV.NOL.1988.11.3C.png){ width=200px }

38.10. zīm.


# <lo-sample/> LV.NOL.1988.11.4

Vai eksistē tāda visur definēta funkcija $f(x)$, ka visiem $x$ ir pareiza vienādība

$$
f(f(x))=\sin x\ ?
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

Tāda funkcija eksistē. Acīmredzot to pietiek definēt nogrieznī $\left[0,\frac{\pi}{2}\right]$ ar vērtībām šajā pašā nogrieznī. Tad varam definēt funkciju $f(x)$ pārējiem punktiem šādi: ja $\sin y=\sin x$, $x\in\left[0,\frac{\pi}{2}\right]$, tad $f(y)=f(x)$; ja $\sin y=-\sin x$, $x\in\left[0,\frac{\pi}{2}\right]$, tad $f(y)=-f(x)$.

Šo funkciju definēsim šādi:

$$
f(x)=x+\frac{1}{2}-\frac{\pi}{4},\quad \text{ja }x\in\left[\frac{\pi}{4}+\frac{1}{2},\frac{\pi}{2}\right],
$$

$$
f(x)=\sin\left(x-\frac{1}{2}+\frac{\pi}{4}\right),\quad \text{ja }x\in\left[1,\frac{\pi}{4}+\frac{1}{2}\right].
$$

Pārējos nogriežņa punktos $\left[0,\frac{\pi}{2}\right]$, tātad intervāla $[0,1]$ punktos funkciju definē induktīvi: ja $a=f(b)$, tad $f(a)=\sin b$; $f(0)=0$.


# <lo-sample/> LV.NOL.1988.11.5

Skaitļi $x_1,x_2,x_3,\ldots,x_n$ ir no intervāla $[0,1]$.

Pierādīt, ka var atrast tādu skaitli $a$ no šī intervāla, ka

$$
|a-x_1|+|a-x_2|+\cdots+|a-x_n|=\frac{n}{2}.
$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkosim nepārtrauktu funkciju

$$
f(x)=|x-x_1|+|x-x_2|+\cdots+|x-x_n|.
$$

No vienādības $|0-x_j|+|1-x_j|=x_j+1-x_j=1$ seko, ka

$$
f(0)+f(1)=n.
$$

Tātad, ja $f(0)\leq \frac{n}{2}$, tad $f(1)\geq \frac{n}{2}$; un otrādi, ja $f(0)\geq \frac{n}{2}$, tad $f(1)\leq \frac{n}{2}$.

Tā kā nepārtraukta funkcija nogrieznī $[a,b]$ pieņem visas vērtības no $f(a)$ līdz $f(b)$, tad atradīsies $x=a$, kuram $f(a)=\frac{n}{2}$. Tas arī bija jāpierāda.
