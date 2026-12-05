# <lo-sample/> LV.VOL.1996.9.1

Uz katras no $3$ kartiņām uzrakstīts naturāls skaitlis no $1$ līdz $10$ (starp tiem var būt arī vienādi). Kartiņas izdalīja pa vienai katram no $3$ cilvēkiem, savāca un izdalīja atkal, utt. Pēc vairākām izdalīšanām šie $3$ cilvēki konstatēja, ka viņu saņemto skaitļu summas ir attiecīgi $13$; $15$; $23$. Kādi skaitļi bija uzrakstīti uz kartiņām?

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

Pieņemsim, ka kartiņas tika izdalītas $n$ reizes. Katru reizi tika izdalītas visas trīs kartiņas, tātad kopējā izdalīto skaitļu summa katrā reizē bija viena un tā pati. Apzīmēsim to ar $s$. Tādējādi $n$ reizēs visu izdalīto kartiņu skaitļu summa būs $n\cdot s$.

Tā kā zināmas saņemto skaitļu summas katram cilvēkam atsevišķi, tad kopējo saņemto skaitļu summu var aprēķināt arī šādi: $13+15+23=51=1\cdot 51=3\cdot 17=n\cdot s$.

Tā kā skaitlim $51$ citu sadalījumu naturālos reizinātājos vairs nav, tad iespējamas tikai $4$ situācijas:

**(A)** $n=1$, $s=51$. Tas nav iespējams, jo uz katras kartiņas uzrakstītais skaitlis nav lielāks par $10$; tātad $s\le 3\cdot 10=30<51$.

**(B)** $n=51$, $s=1$. Arī tas nav iespējams, jo uz katras kartiņas uzrakstītais skaitlis nav mazāks par $1$; tātad $s\ge 3\cdot 1=3>1$.

**(C)** $n=17$, $s=3$. Tas nav iespējams, jo tad vienīgā iespēja, kā iegūt $s=3$, būtu, ja uz katras kartiņas uzrakstīts skaitlis $1$. Bet tad visās reizēs visi cilvēki saņemtu vienādu punktu skaitu $(=1)$, tātad $n=17$ reizēs visām summām būtu jābūt vienādām $(=17)$, nevis atšķirīgām $(13$, $15$ un $23)$.

**(D)** $n=3$, $s=17$. Tātad kartiņas tiek dalītas $3$ reizes, un skaitļu summa uz visām trim kartiņām ir $17$.

Apzīmēsim skaitļus uz kartiņām ar $x\le y\le z$. Tad $x+y+z=17$.

Maksimālā summa, kuru viens cilvēks trijās reizēs var iegūt, ir $3\cdot z$. Tā kā lielākā reāli iegūtā summa ir $23$, tad skaidrs, ka $3\cdot z\ge 23$, no kurienes seko, ka $z\ge 8$.

Mēģināsim precīzi noskaidrot $z$ vērtību.

Ja $z=10$, tad $z$ ietilpst kā saskaitāmais augstākais vienā no summām $13$ un $15$. (Ja ietilptu abās, tad skaidrs, ka tieši vienu reizi. Bet tas nozīmē, ka, summējot kopā skaitļus, kurus šie abi cilvēki saņem pārējās divās reizēs, iegūst $2(x+y)$. Reāli šajās reizēs saņemts $(13-10)+(15-10)=3+5=8$; tātad $2(x+y)=8$ jeb $x+y=4$. Bet tad skaitļu summa $x+y+z=4+10=14<17$.)

Tādā gadījumā summā $23$ skaitlim $z$ nākas ietilpt divas reizes. Tad viens no atlikušajiem skaitļiem ($x$ un $y$) ir $23-2\cdot 10=3$. Otru skaitli iegūst, no visu triju skaitļu summas atņemot abus zināmos, t.i., $17-10-3=4$. Bet no šiem trim skaitļiem $3$, $4$ un $10$ nevar rasties summa $13$ (ja summā ņem $10$, tad $13-10=3$, ko nevar iegūt kā divu skaitļu summu; ja summā $10$ neņem, tad lielākā summa, ko var iegūt, ir $3\cdot 4=12<13$). Iegūta pretruna ar doto, tātad $z\ne 10$.

Ja $z=8$, tad, lai iegūtu summu $23$, $y=7$ (pretējā gadījumā, ja $y<7$, tad lielākā iespējamā summa ir $3\cdot z=3\cdot 8=24>23$, bet nākamā lielākā ir $2\cdot z+y=2\cdot 8+y<16+7=23$). Tādā gadījumā $x=17-8-7=2$. Bet no skaitļiem $2$, $7$ un $8$ nevar rasties summa $13$ (šādā summā var ietilpt tikai viens no skaitļiem $7$ un $8$, jo pat $2\cdot 7=14>13$; bet tad lielākā iespējamā summa ir $8+2\cdot 2=12<13$). Atkal pretruna ar doto. Tātad $z\ne 8$.

Lai $8\le z\le 10$, atliek tikai viena iespēja $z=9$. Aplūkosim šo gadījumu. Vismaz viens $z$ piedalās summas $13$ vai $15$ veidošanā (pretējā gadījumā visiem trim $z$ būtu jāietilpst summā $23$, bet $3\cdot z=3\cdot 9=27>23$). Bet tad $2\cdot x\le 15-9=6$ jeb $x\le 3$.

Viegli pārbaudīt, ka neder komplekti $1$; $7$; $9$ vai $2$; $6$; $9$ — vienā gadījumā nevar izveidot summu $13$, otrā — summu $15$.

Der skaitļi $3$; $5$; $9$. Parādīsim, kādus skaitļus uz kartītēm var būt saņēmis katrs cilvēks; šie skaitļi rakstīti saņemšanas secībā:

1. cilvēks: $3$; $5$; $5$ (summa ir $3+5+5=13$)  
2. cilvēks: $9$; $3$; $3$ (summa ir $9+3+3=15$)  
3. cilvēks: $5$; $9$; $9$ (summa ir $5+9+9=23$)


# <lo-sample/> LV.VOL.1996.9.2

Riņķa līnijā ievilktam četrstūrim katra diagonāle vienu leņķi sadala divās vienādās daļās, bet otru – daļās, kuru lielumu attiecība ir $1:2$. Aprēķināt četrstūra leņķus.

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

Pieņemsim, ka uz pusēm tiek dalīti leņķi $A$ un $D$ (sk. 46.1. zīm.). Tad $\angle BAC=\angle CAD$ un $\angle ADB=\angle CDB$. No ievilktu leņķu īpašībām $\angle BAC=\angle BDC$ (tie abi balstās uz vienu loku). Tātad $\angle BAC=\angle CAD=\angle ADB=\angle CDB$. Apzīmējam lokus, uz kuriem balstās šie leņķi, ar $x$.

![](LV.VOL.1996.9.2A.png){ width=200px }

46.1. zīm.

Lai $\angle ABC$ (arī $\angle BCD$) būtu ar četrstūra diagonāli sadalīts daļās, kuru lielumu attiecība ir $1:2$, iespējami divi gadījumi:

**(A)** $\overset{\frown}{AD}=2x$; tad $x+x+x+2x=5x=360^{\circ}$. No šejienes seko, ka $x=72^{\circ}$. Tā kā riņķa līnijā ievilkta leņķa lielums ir puse no tā loka lieluma, uz kura tas balstās, tad leņķi, kuri balstās uz loku, kura lielums ir $x$, ir $36^{\circ}$ lieli, bet tie, kuri balstās uz $2x$ lielo loku, ir $72^{\circ}$ lieli.

Tāpēc
$$\angle BAD=\angle BAC+\angle CAD=36^{\circ}+36^{\circ}=72^{\circ};$$
$$\angle ADC=\angle ADB+\angle CDB=36^{\circ}+36^{\circ}=72^{\circ};$$
$$\angle ABC=\angle ABD+\angle DBC=72^{\circ}+36^{\circ}=108^{\circ};$$
$$\angle BCD=\angle BCA+\angle DCA=36^{\circ}+72^{\circ}=108^{\circ}.$$

**(B)** $\overset{\frown}{AD}=\frac{x}{2}$; tad $x+x+x+\frac{x}{2}=3\frac{1}{2}x=360^{\circ}$. No šejienes seko, ka $x=\frac{720^{\circ}}{7}$.

Tā kā uz loku $x$ balstošies leņķi ir $\frac{720^{\circ}}{2\cdot 7}=\frac{360^{\circ}}{7}$ lieli, bet uz loku $\frac{x}{2}$ balstošies — ir $\frac{720^{\circ}}{2\cdot 2\cdot 7}=\frac{180^{\circ}}{7}$ lieli, tad

$$\angle BAD=\angle BAC+\angle CAD=\frac{360^{\circ}}{7}+\frac{360^{\circ}}{7}=\frac{720^{\circ}}{7};$$
$$\angle ADC=\angle ADB+\angle CDB=\frac{360^{\circ}}{7}+\frac{360^{\circ}}{7}=\frac{720^{\circ}}{7};$$
$$\angle ABC=\angle ABD+\angle DBC=\frac{180^{\circ}}{7}+\frac{360^{\circ}}{7}=\frac{540^{\circ}}{7};$$
$$\angle BCD=\angle BCA+\angle DCA=\frac{360^{\circ}}{7}+\frac{180^{\circ}}{7}=\frac{540^{\circ}}{7}.$$


# <lo-sample/> LV.VOL.1996.9.3

Uz trijstūra $\triangle ABC$ malām $BC$, $AC$, $AB$ ņemti attiecīgi punkti $D$, $E$, $F$, kas atšķiras no virsotnēm. Nogriezņi $AD$, $BE$, $CF$ ir vienādi un krustojas vienā punktā $O$. Pierādīt, ka

$$OA+OB+OC=2\cdot(OD+OE+OF).$$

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

Figūras $Q$ laukumu apzīmējam ar $[Q]$.

![](LV.VOL.1996.9.3A.png){ width=300px }

46.2.zīm.

Apzīmējam $AD=BE=CF=a$ (skat. 46.2. zīm.). Novelkam trijstūru $AOC$ un $ABC$ augstumus – attiecīgi $OO_1$ un $BB_1$. Aplūkojam $\triangle B_1BE$ un $\triangle O_1OE$. $OO_1 \parallel BB_1$ kā pret vienu malu vilkti augstumi, $OE$ un $BE$ atrodas uz vienas taisnes; $O_1E$ un $B_1E$ – arī. Tātad abu trijstūru visas malas ir savstarpēji paralēlas un $\triangle B_1BE \sim \triangle O_1OE$. No trijstūru līdzības seko, ka

$$\frac{OE}{BE}=\frac{OO_1}{BB_1}\tag{1}.$$

Tā kā $[AOC]=\frac{OO_1\cdot AC}{2}$ un $[ABC]=\frac{BB_1\cdot AC}{2}$, tad

$$\frac{[AOC]}{[ABC]}=\frac{OO_1\cdot AC\cdot 2}{2\cdot BB_1\cdot AC}=\frac{OO_1}{BB_1}\tag{2}.$$

No (1) un (2), kā arī, ievērojot pieņemto apzīmējumu $BE=a$, seko

$$\frac{[AOC]}{[ABC]}=\frac{OO_1}{BB_1}=\frac{OE}{BE}=\frac{OE}{a}.$$

Līdzīgi spriežot par $\triangle COB$ un $\triangle CAB$, kā arī pēc tam — par $\triangle BOA$ un $\triangle BCA$, iegūst analogas sakarības:

$$\frac{[COB]}{[CAB]}=\frac{OD}{a}\quad \text{un}\quad \frac{[BOA]}{[BCA]}=\frac{OF}{a}.$$

Saskaitot iegūtās vienādības, iegūst:

$$\frac{[AOC]+[COB]+[BOA]}{[ABC]}=\frac{OE+OD+OF}{a}\tag{3}.$$

Tā kā $[AOC]+[COB]+[BOA]=[ABC]$, tad no (3) seko:

$$1=\frac{[ABC]}{[ABC]}=\frac{OE+OD+OF}{a}\quad \text{jeb}\quad a=OE+OD+OF\tag{4}.$$

Viegli ievērot, ka $BO = BE - OE = a - OE$; $OA = AD - OD = a - OD$;

$OC = FC - FO = a - FO$. Tātad

$$BO+OA+OC = (a-OE)+(a-OD)+(a-FO) = 3a-(OE+OD+FO) = 3a-a = 2a.$$

No (4) un tikko aprēķinātā izriet arī vajadzīgā vienādība:

$$OA + OB + OC = 2\cdot(OD + OE + OF).$$


# <lo-sample/> LV.VOL.1996.9.4

Trīs spēlētāji spēlē novusu. Katras partijas zaudētājs noiet malā, dodot vietu tam, kas vērojis iepriekšējo spēli; uzvarētājs paliek pie galda. Pirmais spēlētājs nospēlēja $5$ partijas, otrais – $11$ partijas. Cik partijas nospēlēja trešais spēlētājs?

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

No divām pēc kārtas sekojošām partijām katrs spēlētājs izlaiž augstākais vienu partiju, jo pēc jebkuras partijas, neatkarīgi no tās rezultāta, malā stāvētais tiek atkal iesaistīts nākošajā partijā.

Tā kā zināms, ka viens spēlētājs nospēlējis $5$ partijas, tad skaidrs, ka partiju skaits nav lielāks par $5\cdot2+1=11$ (te tiek ņemts vērā, ka šis spēlētājs var būt izlaidis gan pirmo, gan pēdējo partiju). Tā kā otrs spēlētājs nospēlējis $11$ partijas, tad skaidrs, ka vismaz $11$ partijām ir jābūt. Tātad partiju skaits ir precīzi $11$, bez tam otrais spēlētājs piedalījies visās partijās.

Ja šis otrais spēlētājs piedalījies visās partijās, ar pirmo spēlēdams no tām tikai $5$ partijas, tad skaidrs, ka ar trešo viņš spēlējis visas pārējās jeb $11-5=6$ partijas. Tātad trešais spēlētājs ir nospēlējis $6$ partijas.


# <lo-sample/> LV.VOL.1996.9.5

Tenisa turnīrā piedalījās $10$ spēlētāji. Katrs ar katru spēlēja vienu reizi; neizšķirtu nav. Apzīmēsim spēlētāju uzvaru un zaudējumu skaitus attiecīgi ar $x_i$ un $y_i$, $i=1;2;\ldots;10$. Pierādīt, ka

$$x_1^2+x_2^2+\ldots+x_{10}^2=y_1^2+y_2^2+\ldots+y_{10}^2$$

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

No tā, ka turnīrā piedalījās $10$ spēlētāji un katrs spēlēja ar katru, izriet, ka jebkurš no spēlētājiem ir piedalījies $9$ spēlēs.

Tā kā katrs spēlētājs jebkurā spēlē vai nu uzvarēja, vai zaudēja (neizšķirtu nav), tad skaidrs, ka $i$-tā spēlētāja uzvaru skaitu var izteikt ar zaudējumu skaitu:

$$x_i=9-y_i;$$

tikpat labi spēkā sakarība

$$9-x_i=y_i.$$

Šīs vienādības ceļ kvadrātā un saskaita, iegūstot:

$$x_i^2+(9-x_i)^2 = (9-y_i)^2 + y_i^2,$$

$$x_i^2+81-18x_i+x_i^2 = 81-18y_i+y_i^2+y_i^2,$$

jeb

$$2x_i^2+81-18x_i = 81-18y_i+2y_i^2. \tag{1}$$

Saskaita vienādības (1) pie $i=1;\ 2;\ ...;\ 10$:

$$2\sum x_i^2-18\sum x_i+810 = 2\sum y_i^2-18\sum y_i+810. \tag{2}$$

Tā kā uzvara vienam spēlētājam ir zaudējums kādam citam, tad ar katru spēli nāk klāt pa vienai uzvarai un zaudējumam. Līdz ar to uzvaru un zaudējumu skaits visiem spēlētājiem kopā ir vienāds: $\sum x_i=\sum y_i$.

Ņemot to vērā, izteiksme (2) pārveidojas sekojoši:

$$2\sum x_i^2=2\sum y_i^2,$$

jeb

$$\sum x_i^2=\sum y_i^2,$$

kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1996.10.1

Katram no kvadrātvienādojumiem $ax^2+2bx+a=0$, $cx^2+2ax+c=0$ un $bx^2+2cx+b=0$ ir saknes. Kādas skaitliskas vērtības var pieņemt šīs saknes?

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

No dotā seko, ka visu kvadrātvienādojumu diskriminanti ir nenegatīvi (lai eksistētu saknes); tātad

$$
b^2-a^2\ge 0;\qquad a^2-c^2\ge 0;\qquad c^2-b^2\ge 0
$$

jeb

$$
b^2\ge a^2;\qquad a^2\ge c^2;\qquad c^2\ge b^2.
$$

No šīm nevienādībām acīmredzami seko: $b^2\ge a^2\ge c^2\ge b^2$, no kurienes, savukārt, seko, ka $a^2=b^2=c^2$ un $|a|=|b|=|c|$.

Tātad vienādojumu diskriminanti vienādi ar $0$ (no $a^2=b^2$ seko $b^2-a^2=0$ utt.). Bet tas nozīmē, ka pirmā vienādojuma sakne ir $\frac{-b}{a}$, otrā vienādojuma sakne ir $\frac{-a}{c}$ un trešā vienādojuma sakne ir $\frac{-c}{b}$. Atkarībā no tā, vai skaitļi $a$, $b$ un $c$ ir pozitīvi vai negatīvi, vienādojumu saknes pieņem vērtības $+1$ vai $-1$. Parādīsim, ka abas šīs vērtības iespējamas.

Piemēram, $a=2$, $b=2$, $c=-2$. Tad dotie vienādojumi izskatās šādi: $2x^2+4x+2=0$, $-2x^2+4x-2=0$ un $2x^2-4x+2=0$. Šo vienādojumu saknes ir: 1. vienādojumam $x=\frac{-2}{2}=-1$; 2. vienādojumam $x=\frac{-2}{-2}=1$ un trešajam vienādojumam $x=\frac{-(-2)}{2}=1$.


# <lo-sample/> LV.VOL.1996.10.2

Dots, ka $\triangle ABC$ ir platleņķa trijstūris; $\angle A > 90^{\circ}$. Punkti $I$ un $O$ ir $\triangle ABC$ ievilktā un apvilktā riņķa centri. Zināms, ka trijstūru $\triangle IBC$ un $\triangle OBC$ laukumi ir vienādi. Pierādīt, ka $\triangle IAB$ un $\triangle IOC$ laukumu summa vienāda ar $\triangle ICA$ un $\triangle IBO$ laukumu summu.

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

Figūras $F$ laukumu apzīmēsim ar $[F]$, ievilktās riņķa līnijas rādiusu ar $r$. Tā kā $\angle A>90^{\circ}$, tad apvilktās riņķa līnijas centrs $O$ ir ārpus trijstūra — pretējā pusē nogrieznim $BC$ nekā trijstūrī ievilktās riņķa līnijas centrs $I$ (skat. 46.3. zīm.).

![](LV.VOL.1996.10.2A.png){ width=300px }

46.3. zīm.

Dots, ka $[IBC]=[OBC]$. Tā kā šo trijstūru mala $BC$ ir kopīga, tad no trijstūra laukuma aprēķināšanas formulas seko, ka arī to augstumi pret šo malu $OX=IS$. Tā kā $SI$ ir ievilktās riņķa līnijas rādiuss $r$, tad arī $OX=r$.

$\triangle OXV=\triangle ISV$, jo $\angle OVX=\angle IVS$ kā krustleņķi, $\angle OXV=\angle VSI=90^{\circ}$ un malas $OX=IS$.

Tātad

$$[OXV]=[ISV]. \tag{1}$$

$[IOC]$ var izteikt kā $[IVC]+[VOC]$. No $(1)$ seko, ka

$$[VOC]=[VOX]+[XOC]=[ISV]+[XOC].$$

Tātad

$$[IOC]=[IVC]+[ISV]+[XOC]=[ISC]+[XOC].$$

Izmantojot iepriekš iegūto un to, ka $[IAB]=[IAR]+[IBR]$, izsaka interesējošo summu

$$[IAB]+[IOC]=[IAR]+[IBR]+[ISC]+[XOC]. \tag{2}$$

Tālāk izmanto sekojošus faktus:

1) pieskaru nogriežņi ir vienādi, tātad $RB=SB$, $AR=AT$, $TC=SC$;

2) riņķa līnijas rādiuss, kas vilkts līdz pieskares pieskaršanās punktam, veido ar šo pieskari $90^{\circ}$ leņķi, tātad

$$\angle IRB=\angle IRA=\angle ITA=\angle ITC=\angle ISC=\angle ISB=90^{\circ};$$

3) taisnleņķa trijstūri ir vienādi, ja divas to malas ir atbilstoši vienādas.

Tādējādi:

$$\triangle ISC=\triangle ITC$$

($IC$ — kopīga, $SC=TC$, $\angle ITC=\angle ISC=90^{\circ}$),

$$\triangle IRB=\triangle ISB$$

($IB$ — kopīga, $RB=SB$, $\angle IRB=\angle ISB=90^{\circ}$),

$$\triangle ITA=\triangle IRA$$

($IA$ — kopīga, $AR=AT$, $\angle IRA=\angle ITA=90^{\circ}$).

Ja trijstūri ir vienādi, tad arī to laukumi ir vienādi. Izmantojot iegūtās laukumu vienādības, pārveido izteiksmi $(2)$:

$$[IAB]+[IOC]=[IAR]+[IBR]+[ISC]+[XOC]=[IAT]+[ISB]+[ITC]+[XOC].$$

Tālāk izmanto sekojošo: $\triangle OXB=\triangle OXC$ kā taisnleņķa trijstūri, kuru divas malas ir vienādas ($OX$ — kopīga, $BO=CO$ kā apvilktās riņķa līnijas rādiusi). Tātad summu var pārrakstīt vēl savādāk:

$$[IAB]+[IOC]=[IAT]+[ISB]+[ITC]+[XOB]. \tag{3}$$

Viegli ievērot, ka $\triangle IAT$ un $\triangle ITC$ kopā veido $\triangle IAC$. Tātad

$$[ICA]=[IAT]+[ITC]. \tag{4}$$

Var redzēt, ka $[IBO]=[ISB]+[ISV]+[BOV]$. No $(1)$ tālāk iegūst, ka

$$[IBO]=[ISB]+[OXV]+[BOV].$$

Tā kā $[OXB]=[OXV]+[BOV]$, tad

$$[IBO]=[ISB]+[OXB]. \tag{5}$$

Izmantojot $(4)$ un $(5)$, vienādību $(3)$ pārraksta vēl savādāk:

$$[IAB]+[IOC]=([IAT]+[ITC])+([ISB]+[XOB])=[ICA]+[IBO],$$

kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1996.10.3

Vai var rindā izrakstīt $1996$ dažādus skaitļus, kas vienlaikus apmierina šādas divas īpašības:

**(A)** katrs no tiem ir kādam naturālam skaitlim apgriezts skaitlis,

**(B)** otrais skaitlis atšķiras no pirmā par tikpat, par cik trešais no otrā, par cik ceturtais no trešā, ..., par cik $1996$-ais no $1995$-ā?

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

Jā, var. Piemēram, tādi ir skaitļi

$$\frac{1}{1996!},\frac{2}{1996!},\frac{3}{1996!},\ldots,\frac{1996}{1996!}.$$

Katrā no šīm daļām skaitītājā atrodas kāds no $1996!$ dalītājiem, jo visi skaitītāji $\le 1996$, tātad tos var noīsināt, atstājot skaitītājā tikai “$1$”. Tātad izpildās **(A)** nosacījums — katrs no minētajiem ir naturālam skaitlim apgriezts skaitlis.

Tāpat viegli redzēt, ka katrs no šiem skaitļiem no nākošā atšķiras par vienu un to pašu lielumu $\frac{1}{1996!}$, t.i., izpildās arī **(B)** nosacījums.


# <lo-sample/> LV.VOL.1996.10.4

Skaitli $n$ sauc par labu, ja to var izsacīt kā $n = x^2 + 2y^2$, kur $x$ un $y$ — kaut kādi veseli skaitļi. Pierādīt: ja $n$ ir vesels skaitlis un $3n$ ir labs skaitlis, tad $n$ arī ir labs skaitlis.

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

Tā kā $3n$ — labs skaitlis, tad to var izteikt formā

$$3n=x^2+2y^2.$$

Vispirms pierādīsim, ka tad ir spēkā sekojošas vienādības:

$$(1)\quad n=\left(\frac{x+2y}{3}\right)^2+2\cdot\left(\frac{x-y}{3}\right)^2,$$

$$(2)\quad n=\left(\frac{x-2y}{3}\right)^2+2\cdot\left(\frac{x+y}{3}\right)^2.$$

To pārbauda, atverot iekavas.

Atliek pārbaudīt, ka vienā no gadījumiem abi skaitļi iekavās ir veseli skaitļi.

Tā kā $x^2+2y^2$ dalās ar $3$, tad iespējami trīs varianti. Tos atrod, aplūkojot visus gadījumus pēc moduļa $3$.

| $x$ | $0$ | $0$ | $0$ | $1$ | $1$ | $1$ | $2$ | $2$ | $2$ |
|---|---|---|---|---|---|---|---|---|---|
| $y$ | $0$ | $1$ | $2$ | $0$ | $1$ | $2$ | $0$ | $1$ | $2$ |
| $x^2+2y^2$ | $0$ | $2$ | $2$ | $1$ | $0$ | $0$ | $1$ | $0$ | $0$ |

Tātad $x^2+2y^2\equiv 0\pmod{3}$ šādos gadījumos.

**(A)** Gan $x$, gan $y$ dalās ar $3$. Tad gan $x+2y$, gan $x-y$ dalās ar $3$, un izteiksmes abās iekavās ir veseli skaitļi.

**(B)** $x$ un $y$, dalot ar $3$, abi dod atlikumu $1$ vai arī — abi dod atlikumu $2$. Tādā gadījumā $x+2y\equiv 3x\equiv 0\pmod{3}$ un $x-y\equiv 0\pmod{3}$. Arī šajā gadījumā izteiksmes $(1)$ abās iekavās ir veseli skaitļi.

**(C)** $x$ un $y$, dalot ar $3$, dod viens atlikumu $1$, otrs — atlikumu $2$. Šajā gadījumā $x\equiv -y\pmod{3}$; tātad $x-2y\equiv 3x\equiv 0\pmod{3}$ un $x+y\equiv 0\pmod{3}$.

Visi iespējamie gadījumi aplūkoti, un katrā kāda no izteiksmēm der. Tātad, ja $3n$ ir labs skaitlis, tad arī $n$ ir labs skaitlis.


# <lo-sample/> LV.VOL.1996.10.5

Trīs spēlētāji spēlē novusu. Katras partijas zaudētājs noiet malā, dodot vietu tam, kas vērojis iepriekšējo partiju; uzvarētājs paliek pie galda. Pirmais spēlētājs uzvarēja sešās partijās, otrais — astoņās, trešais — desmit.

Cik partijas izspēlēja katrs spēlētājs?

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

Tā kā katrā partijā tieši viens uzvarēja, tad kopējais partiju skaits vienāds ar kopējo uzvaru skaitu, t.i., $6+8+10=24$. Tā kā pirmais spēlētājs uzvarējis $6$ no partijām, tad viņš ir zaudējis vai nav piedalījies pārējās, t.i., $24-6=18$ partijās. Aiz zaudētas partijas vienmēr seko partija, kurā šis spēlētājs nepiedalās (ja vien šī zaudētā partija nav vispār pēdējā). Savukārt pirms partijas, kurā spēlētājs nepiedalās, iepriekšējo viņš noteikti ir zaudējis (ja vien partija, kurā spēlētājs nav piedalījies, nav pati pirmā). Tādējādi izlaisto un zaudēto partiju skaits vienam spēlētājam atšķiras ne vairāk par $1$.

Tā kā pirmajam spēlētājam pavisam ir $18$ tādas partijas (pāra skaitlis), tad viņam izlaisto un zaudēto partiju skaits ir vienāds, t.i., $9$. Tādējādi viņš ir zaudējis $9$ partijās, no kā izriet, ka pavisam piedalījies viņš ir $6$ (uzvarētās) $+$ $9$ (zaudētās) $=15$ partijās.

Līdzīgi analizējam otrā spēlētāja partijas — zaudējis vai izlaidis viņš ir $24-8=16$ partijas, tātad zaudējis ir tieši $8$. No kā var secināt, ka pavisam viņš izspēlējis $8+8=16$ partijas.

Trešais spēlētājs, savukārt, zaudējis vai izlaidis kopā $24-10=14$ partijas; zaudējis — tieši $7$ partijas; tātad pavisam izspēlējis $10+7=17$ partijas.


# <lo-sample/> LV.VOL.1996.11.1

Dots, ka $x^4 + y^4 = x^3y + xy^3$. Pierādīt, ka $x=y$.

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

Doto vienādību pārveido formā
$$(x^3-y^3)(x-y)=0.$$
Tātad $x^3-y^3=0$ vai $x-y=0$. Tātad jebkurā gadījumā $x=y$, kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1996.11.2

Četrstūrī $ABCD$ ievilktā riņķa centrs ir $S$; ap $ABCD$ var arī apvilkt riņķa līniju. Taisne, kas vilkta caur $S$ paralēli $AB$, krusto $AD$ un $BC$ atbilstoši punktos $M$ un $N$. Pierādīt, ka $ABCD$ perimetrs vienāds ar $4\cdot MN$.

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

Vispirms novelkam pieskari $UV\parallel AB$ (bet lai taisnes $AB$ un $UV$ nesakristu). Tad $\angle DUV$ un $\angle DAB$ ir iekšējie vienpusleņķi (skat. 46.4. zīm.), tātad
$\angle DUV+\angle DAB=180^{\circ}$ jeb
$$\angle DUV=180^{\circ}-\angle DAB. \tag{1}$$

![](LV.VOL.1996.11.2A.png){ width=150px }

46.4. zīm.

Tā kā ap četrstūri $DABC$ var apvilkt riņķa līniju, tad $\angle DAB+\angle DCB=180^{\circ}$, jeb $\angle DCB=180^{\circ}-\angle DAB$. Ievērojot arī $(1)$, iegūstam, ka

$\angle DUV=\angle DCB=\angle DCV$.

No šejienes seko, ka $\triangle DUQ=\triangle VCQ$ un četrstūru $ABCD$ un $ABVU$ perimetri ir vienādi.

Tā kā $MN$ ir trapeces $AUVB$ viduslīnija, tad $MN=\frac{1}{2}(AB+UV)$; tā kā

$AB+UV=AU+BV$, tad $MN=\frac{1}{4}(AB+BV+VU+AU)$ jeb, perimetru vienādības dēļ, arī

$ABCD$ perimetrs ir $4MN$. Apgalvojums pierādīts.


# <lo-sample/> LV.VOL.1996.11.3

Pierādīt, ka ne triju, ne četru, ne piecu pēc kārtas sekojošu naturālu skaitļu kvadrātu summa nav kāda naturāla skaitļa kvadrāts.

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

Vispirms aplūkosim triju pēc kārtas sekojošu naturālu skaitļu kvadrātu summu:

$$
n^2+(n+1)^2+(n+2)^2=3(n^2+2n+1)+2.
$$

Šī summa, dalot ar $3$, dod atlikumu $2$. Bet naturāla skaitļa kvadrāts, dalot ar $3$, dod tikai atlikumus $0$ vai $1$. Tātad tiešām aplūkotā summa nevar būt naturāla skaitļa kvadrāts.

Aplūkosim četru pēc kārtas sekojošu naturālu skaitļu kvadrātu summu:

$$
n^2+(n+1)^2+(n+2)^2+(n+3)^2=2(2n^2+6n+7).
$$

Redzams, ka tā dalās ar $2$, bet nedalās ar $4$, tāpēc nevar būt naturāla skaitļa kvadrāts.

Visbeidzot aplūkosim piecu pēc kārtas sekojošu naturālu skaitļu kvadrātu summu:

$$
n^2+(n+1)^2+(n+2)^2+(n+3)^2+(n+4)^2=5(n^2+4n+6).
$$

Lai šī summa varētu būt naturāla skaitļa kvadrāts, ar $5$ jādalās arī skaitlim $n^2+4n+6$.

Pārbaudām, ka pēc moduļa $5$ šī izteiksme nepieņem vērtību $0$.

Tiešām $n^2+4n+6\equiv 0\pmod{5}\ \Leftrightarrow\ (n+2)^2\equiv 3\pmod{5}$, bet pēc moduļa $5$ veselu skaitļu kvadrāti nepieņem vērtību $3$.


# <lo-sample/> LV.VOL.1996.11.4

Dotas $9$ pēc ārējā izskata vienādas monētas. No tām $7$ ir īstas (visas ar vienādu masu), bet $2$ viltotas (arī ar vienādu, bet citādu masu). Kā ar $3$ svēršanām uz sviras svariem bez atsvariem noteikt, vai viltotās monētas vieglākas vai smagākas par īstajām?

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

Pirmajā svēršanā uz katra kausa uzliekam pa $4$ monētām; viena monēta paliek malā. Šķirojam gadījumus:

**(A)** Kausi ir līdzsvarā. Tas iespējams tikai, ja uz katra kausa ir $1$ viltota monēta. Otrajā svēršanā uz katra kausa novietojam pa divām no tām monētām, kas pirmajā svēršanā bija vienā kausā; tagad viens kauss nosveras uz leju. Trešajā svēršanā salīdzinām tās monētas, kas “pārsvera” otrajā reizē. Ja tās vienādas, tad viltotās monētas vieglākas par īstajām, ja nē – smagākas.

**(B)** Kausi pirmajā svēršanā nav līdzsvarā.

Otrajā svēršanā uz katra kausa novietojam pa $2$ monētām no tām $4$, kas pirmajā svēršanā bija vieglākas.

**(B1)** Svari nav līdzsvarā. Tas iespējams tikai, ja starp šīm $4$ ir vismaz viena viltotā monēta; tāpēc viltotās monētas ir vieglākas par īstajām.

**(B2)** Svari ir līdzsvarā. Tas iespējams divos gadījumos:

$(\alpha)$ vai nu viltotās monētas ir vieglākas par īstajām un otrajā svēršanā atradās pa vienai uz katra kausa, vai arī

$(\beta)$ viltotās monētas ir smagākas, un pirmajā svēršanā smagākajā kausā atradās viena vai abas no tām (ja viena, tad otra viltotā ir malā palikusi).

Trešajā svēršanā salīdzinām divas monētas, kas otrajā svēršanā atradās uz viena kausa. Ja kausi ir līdzsvarā, tad ir $(\beta)$ gadījums, ja nē – $(\alpha)$ gadījums.


# <lo-sample/> LV.VOL.1996.11.5

Dots, ka $x_0=1$ un $x_{n+1}=\frac{2x_n+\sqrt{x_n^2+2}}{3}$, $n=0;\ 1;\ 2;\ ...\ .$ Pierādīt, ka $x_{1996} < 37$.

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

Nevienādība starp pozitīvu skaitļu vidējo aritmētisko un vidējo kvadrātisko apgalvo, ka $\frac{a+b+c}{3}\le \sqrt{\frac{a^2+b^2+c^2}{3}}$. No šejienes

$$
x_{n+1}=\frac{x_n+x_n+\sqrt{x_n^2+2}}{3}\le \sqrt{\frac{x_n^2+x_n^2+\left(\sqrt{x_n^2+2}\right)^2}{3}}=\sqrt{\frac{3x_n^2+2}{3}}.
$$

Tātad $x_{n+1}\le \sqrt{x_n^2+\frac{2}{3}}$ un $x_{n+1}^2\le x_n^2+\frac{2}{3}$. Tādējādi

$$
x_{1996}^2\le x_{1995}^2+\frac{2}{3}\le x_{1994}^2+\frac{2}{3}+\frac{2}{3}\le \ldots \le x_0^2+\frac{2}{3}\cdot 1996=1+1330\frac{2}{3}=1331\frac{2}{3}.
$$

Līdz ar to $x_{1996}^2<1369=37^2$, jeb $x_{1996}<37$; kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1996.12.1

Dots, ka skaitļi $\frac{a+b}{2}$, $\frac{b+c}{2}$, $\frac{c+d}{2}$, $\frac{d+e}{2}$, $\frac{e+a}{2}$ ir tie paši skaitļi $a$, $b$, $c$, $d$, $e$, tikai varbūt citā secībā. Pierādīt, ka $a=b=c=d=e$.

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

Saskaņā ar doto

$$
a^2+b^2+c^2+d^2+e^2=\left(\frac{a+b}{2}\right)^2+\left(\frac{b+c}{2}\right)^2+\left(\frac{c+d}{2}\right)^2+\left(\frac{d+e}{2}\right)^2+\left(\frac{e+a}{2}\right)^2.
$$

Pārveidojot iegūstam

$$(a-b)^2+(b-c)^2+(c-d)^2+(d-e)^2+(e-a)^2=0.$$

Tātad $a-b=0$; $b-c=0$; $c-d=0$; $d-e=0$; $e-a=0$.

No šejienes seko, ka $a=b=c=d=e$. Apgalvojums pierādīts.


# <lo-sample/> LV.VOL.1996.12.2

Dots, ka $x$ un $y$ – naturāli skaitļi, kuru lielākais kopīgais dalītājs ir $1$, un $x^{1996}+y^{1996}$ dalās ar $x+y$. Atrast $x$ un $y$.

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

Ja $x=y$, tad jābūt $x=y=1$ (citādi lielākais kopīgais dalītājs būs lielāks par $1$). Šis gadījums der, jo $(1^{1996}+1^{1996})=2$, kas dalās ar $1+1=2$.

Tālāk pieņemam, ka $x\ne y$. Tā kā $x^{1996}-y^{1996}=(x^2)^{998}-(y^2)^{998}$ dalās ar $x^2-y^2=(x+y)(x-y)$, tad $x^{1996}-y^{1996}$ dalās ar $x+y$. Tā kā arī $x^{1996}+y^{1996}$ dalās ar $x+y$, tad (saskaitot un atņemot) iegūstam, ka $2x^{1996}$ un $2y^{1996}$ dalās ar $x+y$. Bet $x$ un $y$ ir savstarpēji pirmskaitļi, tāpēc ne $x^{1996}$, ne $y^{1996}$ pat nesaīsinās ar $x+y$; tāpēc $2$ dalās ar $x+y$; līdz ar to $x+y=2$ un $x=y=1$. Tā ir pretruna, jo pieņēmām, ka $x\ne y$.

Tātad vienīgā iespēja ir $x=y=1$.


# <lo-sample/> LV.VOL.1996.12.3

Četrstūris ievilkts riņķa līnijā. No katras malas viduspunkta novilkts perpendikuls pret pretējo malu.

Pierādīt, ka šie $4$ perpendikuli krustojas vienā punktā.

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

Apzīmējam malu viduspunktus ar $M$, $N$, $K$, $L$ (skat. 46.5. zīm.). Tad pēc trijstūru viduslīniju īpašības $MN\parallel AC\parallel LK$ un $NK\parallel BD\parallel ML$, tāpēc $MNKL$ – paralelograms. Apzīmējam tā diagonāļu krustpunktu ar $S$; tas ir šī paralelograma simetrijas centrs.

![](LV.VOL.1996.12.3A.png){ width=150px }

46.5. zīm.

Perpendikuli caur $L$, $K$, $N$, $M$ pret malām, uz kurām tie atrodas, iet caur riņķa centru $O$ (jo ap jebkuru četrstūri apvilktās riņķa līnijas centrs atrodas šī četrstūra vidusperpendikulu krustpunktā).

Tāpēc uzdevumā apskatāmie perpendikuli iet caur punktu, kas simetrisks centram $O$ attiecībā pret $S$, t.i., tiešām krustojas vienā punktā.


# <lo-sample/> LV.VOL.1996.12.4

Kādā valstī ir $n$ pilsētas un vismaz $2n-1$ vienvirziena ceļi. Ceļu krustojumu ārpus pilsētām nav (izmantoti viadukti). Zināms, ka no katras pilsētas var aizbraukt uz katru citu, braucot pa vienu vai vairākiem ceļiem saskaņā ar kustības virzieniem. Pierādīt, ka vienu no ceļiem var slēgt tā, lai joprojām no katras pilsētas varētu aizbraukt uz katru citu.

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

Izmantosim matemātisko indukciju.

Bāze pie $n=2$ ir acīmredzama. No katras pilsētas jābūt ceļam uz otro, lai izpildītos uzdevumā dotais. Pēc uzdevuma nosacījumiem ceļu skaits ir ne mazāks par $3$. Liekos ceļus neatkarīgi no tā, kurp tie ved, tātad, var slēgt.

Pieņemsim, ka pilsētu skaitam, kas mazāks par $n$, apgalvojums jau pamatots. Aplūkosim $n$ ($n\ge 3$) pilsētas.

Iesāksim patvaļīgā veidā braukt pa ceļiem, līdz kādā pilsētā $A$ nonākam otro reizi (tāda reize pienāks, jo pilsētu skaits ir galīgs). Aplūkosim atbilstošo ciklu (no pilsētas $A$ izbraucot līdz pilsētai $A$, tajā iebraucot) ar $k$ ($k\ge 2$) pilsētām.

Apvienosim visas cikla pilsētas vienā lielā pilsētā $S$. Pilsētu $S$ savienosim ar citām pilsētām ar ceļiem pēc šāda likuma:

ja no kādas ciklā ietilpstošas pilsētas (jeb, īsāk, cikla pilsētas) veda ceļš uz $B$, tad no $S$ uzzīmēsim ceļu uz $B$;

ja no $B$ veda ceļš uz kādu cikla pilsētu, tad no $B$ ved ceļš uz $S$.

Jaunajā valstī ir $n-k+1<n$ pilsēta ($k$ pilsētu vietā ieviesta viena). Tajā ir $2n-1-k$ ceļi (netika ņemti vērā tikai ciklu veidojušie $k$ ceļi; pārējie respektēti pēc iepriekšminētā likuma). Bet

$$
2n-1-k \ge 2(n-k+1)-1,
$$

jo $k\ge 2$. Līdz ar to jaunajā valstī ir mazāks pilsētu skaits nekā sākotnējā valstī. Apzīmēsim to ar $y<n$. Bez tam ceļu skaits tajā ir vismaz $2\cdot y-1$. Tā kā jaunajā valstī no katras pilsētas var aizbraukt uz katru (jo to varēja vecajā), tad saskaņā ar induktīvo pieņēmumu vienu no ceļiem jaunajā valstī var slēgt, lai joprojām tajā varētu no katras pilsētas aizbraukt uz katru.

Šo pašu ceļu var slēgt arī vecajā valstī. Tiešām, katru braucienu jaunajā valstī var pārvērst par braucienu vecajā valstī: ja maršruts iet caur pilsētu $S$, tad vecajā valstī, iebraucot attiecīgajā cikla pilsētā, pa cikla ceļiem var aizbraukt līdz tai cikla pilsētai, no kuras jāizbrauc tālāk. Tātad pēc šī ceļa slēgšanas arī sākotnējā valstī no katras pilsētas joprojām var aizbraukt uz katru citu. Apgalvojums pierādīts.


# <lo-sample/> LV.VOL.1996.12.5

Funkcija $f(t)$ definēta visiem reāliem $t$, un zināms, ka vienādība $f(xy+x+y)=f(xy)+f(x)+f(y)$ ir identitāte.

Pierādīt, ka arī vienādība $f(x+y)=f(x)+f(y)$ ir identitāte.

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

Dotajā vienādībā ievietojam $y=a+b+a\cdot b$.

$$
\begin{aligned}
&f(x\cdot a+x\cdot b+x\cdot a\cdot b+x+a+b+a\cdot b)=\\
&f(x\cdot a+x\cdot b+x\cdot a\cdot b)+f(x)+f(a+b+a\cdot b)=\\
&f(x\cdot a+x\cdot b+x\cdot a\cdot b)+f(x)+f(a)+f(b)+f(a\cdot b).
\end{aligned}
$$

Šajā vienādībā samaina vietām $x$ un $a$. Kreisā puse nemainās, tātad jābūt vienādām arī labajām, t.i.,

$$
\begin{aligned}
&f(x\cdot a+x\cdot b+x\cdot a\cdot b)+f(x)+f(a)+f(b)+f(a\cdot b)=\\
&f(x\cdot a+a\cdot b+x\cdot a\cdot b)+f(x)+f(a)+f(b)+f(x\cdot b).
\end{aligned}
$$

Ievietojot $x=1$, iegūstam

$$
f(a+b+a\cdot b)+f(a\cdot b)=f(a+2\cdot a\cdot b)+f(b).
$$

Aizvietojot $f(a+b+a\cdot b)$ ar $f(a)+f(b)+f(a\cdot b)$, iegūstam

$$
f(a)+2\cdot f(a\cdot b)=f(a+2\cdot a\cdot b). \tag{1}
$$

No (1), ievietojot $b=0$, iegūstam

$$
f(0)=0. \tag{2}
$$

Savukārt no (1), ievietojot $b=-1$, iegūstam

$$
f(a)+2\cdot f(-a)=f(-a),\quad \text{jeb}\quad f(-a)=-f(a). \tag{3}
$$

No (1), ievietojot $b=-\frac{1}{2}$, iegūstam

$$
f(a)+2\cdot f\left(-\frac{1}{2}\cdot a\right)=f\left(a-2\cdot \frac{1}{2}\cdot a\right)=f(0)=0.
$$

Tā kā $f\left(-\frac{1}{2}\cdot a\right)=-f\left(\frac{1}{2}\cdot a\right)$, tad no augstāk uzrakstītās vienādības seko, ka

$$
f(a)=2\cdot f\left(\frac{1}{2}\cdot a\right),\quad \text{jeb}\quad f(2\cdot a)=2\cdot f(a). \tag{4}
$$

No (1) un (4) tagad seko, ka

$$
f(a)+f(2\cdot a\cdot b)=f(a+2\cdot a\cdot b). \tag{5}
$$

Apskatām vienādību $f(x+y)=f(x)+f(y)$. Ja gan $x=0$, gan $y=0$, tad pareizība seko no (2).

Ja, piemēram, $x\ne 0$, tad, izmantojot (5), iegūstam:

$$
f(x+y)=f\left(x+2x\frac{y}{2x}\right)=f(x)+f\left(2x\frac{y}{2x}\right)=f(x)+f(y).
$$

Analogi iegūstam prasīto arī, ja $y\ne 0$.


# <lo-sample/> LV.TST.1996.9_12.1

Apskatām kopu $X_n=\{1; 2; \ldots; n\}$, $n\ge 3$. Par tās apakškopas $K$ svaru $S(K)$ sauksim $K$ visu elementu summu; tukšās kopas svars ir $0$. Apakškopu $K$ sauc par pāra, resp., nepāra apakškopu, ja tās svars ir pāra, resp., nepāra skaitlis.

**(A)** Pierādīt, ka pāra apakškopu ir tikpat, cik nepāra.

**(B)** Pierādīt, ka pāra apakškopu svaru summa vienāda ar nepāra apakškopu svaru summu.

**(C)** Aprēķināt visu pāra apakškopu svaru summu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim ar $a_n$ un $b_n$ attiecīgi nepāra un pāra apakškopu skaitu, ar $A_n$ un $B_n$ – attiecīgi nepāra apakškopu svaru summu un pāra apakškopu svaru summu. Tā kā $n$ elementu kopai pavisam ir $2^n$ apakškopas, ieskaitot viņu pašu un tukšo kopu, tad

$$
a_n+b_n=2^n \tag{1}
$$

**(A)** Apzīmēsim pāra skaitļu skaitu kopā $X_n$ ar $\alpha$, bet nepāra skaitļu skaitu tajā – ar $\beta$. Skaidrs, ka $\alpha=\left[\frac{n}{2}\right]$ un $\beta=n-\left[\frac{n}{2}\right]$. Katra nepāra kopa sastāv no dažiem (varbūt neviena) pāra skaitļiem un nepāra daudzuma nepāra skaitļiem. Pāra skaitļus šādam mērķim var izvēlēties $2^\alpha$ veidos, nepāra skaitļus – $2^{\beta-1}$ veidos, jo $C_\beta^1+C_\beta^3+C_\beta^5+\ldots=2^{\beta-1}$, kā zināms no Ņūtona binoma īpašībām.

Tāpēc nepāra kopu var izvēlēties $2^\alpha\cdot 2^{\beta-1}=2^{\alpha+\beta-1}$ veidos. Tā kā $\alpha+\beta=n$, no šejienes iegūstam, ka $a_n=2^{n-1}$, un no $(1)$ seko, ka $b_n=2^{n-1}$. Tātad

$$
a_n=b_n. \tag{2}
$$

**(B)** Šķirosim divus gadījumus.

Ja $n$ – nepāra skaitlis.

Nepāra kopas, kuras var izveidot no $X_n$ elementiem, ir divu veidu: tās nepāra kopas, kas izveidotas no $X_{n-1}=\{1; 2; \ldots; n-1\}$ elementiem, nelietojot skaitli $n$, un tās pāra kopas, kas izveidotas no $X_{n-1}$ elementiem, apvienotas ar nepāra skaitli $n$. Pirmā veida nepāra kopu svaru summa apzīmēta ar $A_{n-1}$. Otrā veida nepāra kopu svaru summa sastāv no $B_{n-1}$ un no $b_{n-1}$ reizes izmantotā skaitļa $n$. Tātad

$$
A_n=A_{n-1}+B_{n-1}+n\cdot b_{n-1}=A_{n-1}+B_{n-1}+n\cdot 2^{n-2}. \tag{3}
$$

Līdzīgi iegūstam:

$$
B_n=B_{n-1}+A_{n-1}+n\cdot a_{n-1}=A_{n-1}+B_{n-1}+n\cdot 2^{n-2}. \tag{4}
$$

No $(3)$ un $(4)$ seko, ka

$$
A_n=B_n,
$$

kur $n$ – nepāra skaitlis. $\tag{5}$

Ja $n$ – pāra skaitlis. Šo gadījumu aplūko līdzīgi iepriekšējam.

**(C)** Katras apakškopas un tās papildinājuma svaru summa ir $1+2+\ldots+n=\frac{1}{2}n(n+1)$. Tā kā kopu ir $2^n$, tad šādu savstarpēji papildinošu apakškopu pāru ir $2^{n-1}$. Tāpēc visu apakškopu svaru summa ir $2^{n-1}\cdot\frac{1}{2}n(n+1)=2^{n-2}\cdot n(n+1)$. No otras puses, šī summa ir $A_n+B_n$. Tā kā $A_n=B_n$, tad $B_n=A_n=2^{n-3}\cdot n(n+1)$.


# <lo-sample/> LV.TST.1996.9_12.2

Riņķa līnijā ievilkts izliekts sešstūris $ABCDEF$. Pierādīt, ka diagonāles $AD$, $BE$, $CF$ krustojas vienā punktā tad un tikai tad, kad

$$
AB\cdot CD\cdot EF=BC\cdot DE\cdot FA.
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

Aplūkosim zīmējumu.

![](LV.TST.1996.9_12.2A.png){ width=200px }

46.6. zīm.

No divu ievilktu leņķu vienādības seko, ka trijstūri $\triangle OAB$ un $\triangle OED$ ir līdzīgi. Tātad

$$
\frac{AB}{ED}=\frac{OA}{OE}=\frac{OB}{OD}.
$$

Līdzīgi

$$
\frac{CD}{AF}=\frac{CO}{OA}=\frac{DO}{OF}
$$

un

$$
\frac{EF}{BC}=\frac{EO}{OC}=\frac{FO}{OB}.
$$

Tātad

$$
\left(\frac{AB}{ED}\cdot\frac{CD}{AF}\cdot\frac{EF}{BC}\right)^2
=
\frac{OA}{OE}\cdot\frac{OB}{OD}\cdot\frac{CO}{OA}\cdot\frac{DO}{OF}\cdot\frac{EO}{OC}\cdot\frac{FO}{OB}=1.
$$

No šejienes seko prasītā vienādība. Apgriezto apgalvojumu pierāda, aplūkojot sešstūri, kuram viena virsotne nobīdīta tā, lai tā diagonāles krustotos vienā punktā.


# <lo-sample/> LV.TST.1996.9_12.3

Atrast visus tādus pirmskaitļus $p$, ka $p \cdot (2^{p-1}-1)$ ir naturāla skaitļa pakāpe, augstāka par pirmo, un pierādīt, ka citu bez atrastajiem nav.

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

Apzīmējam

$$
p(2^{p-1}-1)=x^k,\qquad k>1.
$$

Skaidrs, ka $p\ne 2$. Tad $p$ ir nepāra pirmskaitlis; $p=2q+1$. Tā kā $x$ dalās ar $p$, tad $x=p^m y$, kur $y$ nedalās ar $p$; iegūstam

$$
p(2^{2q}-1)=(p^m y)^k
$$

un

$$
(2^q-1)(2^q+1)=p^{mk-1}y^k.
$$

Skaitļi $2^q-1$ un $2^q+1$ ir savstarpēji pirmskaitļi; tas seko no tā, ka to starpība ir $2$, tātad vienīgais kopīgais dalītājs varētu būt $2$, kas nepāra skaitļiem neder.

Tātad tā no iekavām $2^q-1$ un $2^q+1$, kas nedalās ar $p$, ir kāda naturāla skaitļa $k$-tā pakāpe. Šķirosim divus gadījumus.

**(A)** $2^q-1=z^k$. Tad $z$ – nepāra skaitlis. Ja $k$ ir pāra skaitlis un $q>1$, tad iegūstam pretrunu pēc moduļa $4$. Tāpēc $q=1$, $p=3$. Pārbaude parāda, ka tas der.

Ja $k$ – nepāra, tad

$$
2^q=(z+1)(z^{k-1}-z^{k-2}+\cdots+1);
$$

otrajā iekavā ierakstīts nepāra skaitlis, lielāks par $1$, bet tas nav iespējams.

**(B)** $2^q+1=z^k$, $z$ – nepāra. Ja $k$ – nepāra, tad pretrunu iegūst kā iepriekš. Ja $k=2t$, tad

$$
(z^t-1)(z^t+1)=2^q.
$$

Skaitļiem $z^t-1$ un $z^t+1$ jābūt divnieka pakāpēm, kas atšķiras viena no otras par $2$. Tātad tās ir $2$ un $4$. Tāpēc $z^t-1=2$, $z=3$, $t=1$, $q=3$, $p=7$.

Pārbaude parāda, ka $p$ vērtība $7$ der.


# <lo-sample/> LV.TST.1996.9_12.4

Katra kuba skaldne sadalīta $n \times n$ vienādos kvadrātiņos. Pa kuba virsmu novilkta slēgta lauzta līnija, kas iet pa kvadrātiņu malām un katra kvadrātiņa katrā virsotnē ieiet tieši vienu reizi.

Pierādīt, ka to daļu laukumi, kurās tā sadala kuba virsmu, ir vienādi.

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

Katrs no apskatāmajiem apgabaliem veidojams, pakāpeniski pievienojot pa vienai rūtiņai tā, lai apgabala iekšienē neatrastos nevienas rūtiņas neviena virsotne un lai pievienojamai rūtiņai būtu kopīga mala ar tieši vienu no rūtiņām, kas jau iepriekš iekļautas apgabalā.

Pieņemot rūtiņas malas garumu par $1$ un apzīmējot apgabala laukumu ar $L$, bet perimetru ar $P$, ar matemātiskās indukcijas palīdzību viegli pierāda formulu

$$
L=\frac{1}{2}P-1.
$$

Indukciju izdara pēc apgabala rūtiņu skaita.

Tā kā abiem apgabaliem ir kopīga robeža – novilktā lauztā līnija, tad to perimetri ir vienādi. Tāpēc ir vienādi arī to laukumi.


# <lo-sample/> LV.TST.1996.9_12.5

Apskatām skaitļus $3^n-2^n$, $n=1; 2; 3; \ldots$.

Pierādīt, ka nekādi trīs no tiem neveido ģeometrisku progresiju.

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

Virkne $a_n=3^n-2^n$ acīmredzami ir augoša.

Pieņemsim, ka trīs šīs virknes locekļi $a_m$, $a_n$, $a_k$ ($m<n<k$) veido ģeometrisku progresiju. Tad

$$
a_m a_k=a_n^2. \tag{1}
$$

Pierādīsim nevienādības:

$$
a_m a_{2n-m}<a_n^2, \tag{2}
$$

$$
a_m a_{2n-m+1}>a_n^2. \tag{3}
$$

Tad no virknes monotonitātes seko, ka $2n-m<k<2n-m+1$, kas nav iespējams, jo $2n-m$ un $2n-m+1$ ir divi viens otram sekojoši naturāli skaitļi, starp kuriem nevar atrasties neviens naturāls skaitlis $k$.

Nevienādība $(2)$ pārveidojas par

$$
\left(\frac{3}{2}\right)^{n-m}+\left(\frac{2}{3}\right)^{n-m}>2,
$$

kas seko no nevienādības starp vidējo aritmētisko un vidējo ģeometrisko.

Nevienādība $(3)$ identisku pārveidojumu ceļā pārveidojas par acīmredzamu nevienādību

$$
(3^{m-1}-2^{m-1})(2\cdot 3^{2n-m+1}-2^{2n-m+1})+2^{n+1}3^{m-1}(3^{n-m+1}-2^{n-m+1})>0.
$$
