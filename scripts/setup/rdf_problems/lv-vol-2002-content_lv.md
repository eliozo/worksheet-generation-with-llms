# <lo-sample/> LV.VOL.2002.9.1

Par naturāliem skaitļiem $x$ un $y$ zināms, ka $30<x<40<y<50$ un $xy$ ir kāda vesela skaitļa kubs. Kādas ir $x$ un $y$ vērtības?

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

Reizinājumā $xy$ katram pirmskaitlim, kas tur vispār parādās, jāparādās $3$ vai $6$, vai $9$, vai $12$ ... reizes. Tāpēc $x\ne 31$ ($y$ nedalās ar $31$), $x\ne 33$ ($y$ nedalās ar $11^2$), $x\ne 34$ ($y$ nedalās ar $17$), $x\ne 35$ ($y$ nedalās ar $25$), $x\ne 37$ ($y$ nedalās ar $37$), $x\ne 38$ ($y$ nedalās ar $19$), $x\ne 39$ ($y$ nedalās ar $13$). Ja būtu $x=32=2^5$, tad jābūt $y=2z^3$, tātad $20<z^3<25$. Bet tāda naturāla $z$ nav. Ja $x=36=2\cdot 2\cdot 3\cdot 3$, tad jābūt $y=6z^3$ un $40<6z^3<50$, $6\frac{2}{3}<z^3<8\frac{1}{3}$. Der $z=2$, $y=48$. Tātad vienīgā atbilde ir **$x=36$, $y=48$**.


# <lo-sample/> LV.VOL.2002.9.2

Šaurleņķu trijstūrī $ABC$ augstumi krustojas punktā $H$. Nogrieznis $BD$ ir $\triangle ABC$ apvilktās riņķa līnijas diametrs. Pierādīt, ka $AHCD$ ir paralelograms.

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

Tā kā $BD$ ir diametrs, tad $\angle BCD=90^{\circ}$, tātad $CD\perp BC$. Tā kā $H$ ir augstumu krustpunkts, tad $AH\perp BC$. Tāpēc $AH\parallel CD$. Līdzīgi pierāda, ka $AD\parallel CH$.

![](LV.VOL.2002.9.2A.png){ width=200px }

1. zīm.


# <lo-sample/> LV.VOL.2002.9.3

No regulāra $100$-stūra virsotnēm $10$ nokrāsotas baltas, bet citas $10$ — sarkanas. Pierādiet, ka eksistē $2$ vienādi nogriežņi, no kuriem vienam abas virsotnes ir baltas, bet otram abas virsotnes ir sarkanas.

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

Apvilksim ap $100$-stūri riņķa līniju. Apzīmēsim centra leņķi, kas atbilst vienai $100$-stūra malai, ar $\alpha$. Pagriezīsim balto punktu kopu par leņķiem $\alpha$; $2\alpha$; $3\alpha$; ...; $99\alpha$; $100\alpha$ ap centru. Katrs baltais punkts "izceļo" cauri visiem sarkanajiem, tātad pavisam $100$ reizes sakrīt baltie un sarkanie punkti. Pie pagrieziena par $100\alpha$ iegūta sākotnējā pozīcija, tāpēc tajā neviens baltais punkts nesakrīt ne ar vienu sarkano. Tāpēc $100$ sakrišanas sadalās pa $99$ pozīcijām. Tātad kādā no šīm $99$ pozīcijām $2$ balti punkti sakrīt ar $2$ sarkaniem. Vajadzīgos nogriežņus esam atraduši.


# <lo-sample/> LV.VOL.2002.9.4

Ar kvadrāttrinomu $ax^2+bx+c$ atļauts izdarīt šādas operācijas, ja vien to rezultātā atkal iegūst kvadrāttrinomu:

- mainīt vietām koeficientus $a$ un $c$,
- mainīgo $x$ aizstāt ar $x+t$, kur $t$ — patvaļīgs reāls skaitlis (piemēram, trinomā $x^2+x+1$ aizstājot $x$ ar $x+1$, iegūs $(x+1)^2+(x+1)+1$ jeb $x^2+3x+3$).

Vai ar šādām operācijām (atkārtojot tās, ja vajadzīgs, vairākas reizes) no trinoma $x^2+x-1$ var iegūt

**(A)** trinomu $x^2-x-1$,

**(B)** trinomu $x^2+x+2$,

**(C)** trinomu $x^2-4x+3$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** jā, aizstājot $x$ ar $x-1$.

**(B)** ja sākotnējam vienādojumam ir saknes $x_1$ un $x_2$, tad $a$ un $c$ maiņas rezultātā iegūst vienādojumu ar saknēm $\frac{1}{x_1}$ un $\frac{1}{x_2}$, bet "$t$ pieskaitīšanas" rezultātā — vienādojumu ar saknēm $x_1-t$ un $x_2-t$. Tā kā $x^2+x-1=0$ ir divas saknes, bet $x^2+x+2=0$ sakņu nav, tad prasītais nav izdarāms.

**(C)** izdarot atļautās operācijas, vienādojuma diskriminants nemainās. Attiecībā uz $a$ un $c$ maiņu tas ir skaidrs; vienādojuma $a(x+t)^2+b(x+t)+c=0$ jeb $a x^2+(2at+b)x+(at^2+bt+c)=0$ diskriminants ir $(2at+b)^2-4a(at^2+bt+c)=b^2-4ac$.

Tā kā $x^2+x-1=0$ diskriminants ir $5$, bet $x^2-4x+3=0$ diskriminants ir $4$, tad prasītais nav izdarāms.

Piezīme: **(C)** punkta atrisināšanas metode lietojama arī **(B)** punktā.


# <lo-sample/> LV.VOL.2002.9.5

Kvadrāts $ABCD$ sastāv no $7 \cdot 7$ vienādām kvadrātiskām rūtiņām. Šodien dažās no tām apmetās pa vienam rūķītim. Veselu gadu katras turpmākās dienas rītā katrs rūķītis pārcelsies uz rūtiņu, kurai ar viņa iepriekšējās dienas mitekli ir kopīga mala. Turklāt, ja kāds rūķītis vienā rītā pārvietosies paralēli $AB$, tad nākošajā rītā viņš pārvietosies paralēli $BC$, un otrādi: ja kāds rūķītis vienā rītā pārvietosies paralēli $BC$, tad nākošajā rītā viņš pārvietosies paralēli $AB$. Vai var gadīties, ka nekādi divi rūķīši nekad vienlaicīgi nedzīvos vienā rūtiņā, ja rūķīšu skaits ir

**(A)** $36$,

**(B)** $37$?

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

**(A)** var gadīties (skat. 2. zīm.).

**(B)** nevar gadīties.

![](LV.VOL.2002.9.5A.png){ width=200px }

2. zīm.

![](LV.VOL.2002.9.5B.png){ width=200px }

3. zīm.

Pieņemsim pretējo, ka tas ir iespējams. Apzīmēsim sākotnējo rūķīšu skaitu $A$ rūtiņās ar $a$, $C$ rūtiņās ar $c$, bet $B$ rūtiņās ar $b$ (skat. 3. zīm.).

Skaidrs, ka $c\le 9$. Tā kā pēc diviem gājieniem rūķīši no $A$ rūtiņām nonāks $C$ rūtiņās, tad $a\le 9$. Pieņemsim, ka no $B$ rūtiņām $x$ rūķīši pirmajā gājienā pāriet uz $A$ rūtiņām, bet $y$ rūķīši — uz $C$ rūtiņām. Tad $y\le 9$ un arī $x\le 9$ (jo šie $x$ rūķīši vēl pēc diviem gājieniem nonāks $C$ rūtiņās). Tāpēc $b=x+y\le 18$ un $a+b+c\le 9+18+9=36$ — pretruna.


# <lo-sample/> LV.VOL.2002.10.1

Regulāra $1000$-stūra virsotnes sākotnēji ir baltas. Kādu mazāko daudzumu no tām var nokrāsot melnas tā, lai nepaliktu neviens

**(A)** kvadrāts ar visām virsotnēm baltās $1000$-stūra virsotnēs,

**(B)** taisnstūris ar visām virsotnēm baltās $1000$-stūra virsotnēs?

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

**(A)** Ja $1000$-stūris ir $A_1A_2\ldots A_{1000}$, tad kvadrāti ir $A_nA_{n+250}A_{n+500}A_{n+750}$, $n=1;\ 2;\ \ldots;\ 250$. Katrā no tiem jābūt pa melnai virsotnei, tātad jānokrāso vismaz **$250$** virsotnes (katrā kvadrātā pa vienai), un ar to arī pietiek.

**(B)** Katru divu diametru virsotnes kopā ir taisnstūra virsotnes. Tāpēc augstākais vienā diametrā drīkst palikt $2$ baltas virsotnes, un jānokrāso vismaz **$499$** virsotnes (katrā no $499$ diametriem pa vienai); ar to arī pietiek.


# <lo-sample/> LV.VOL.2002.10.2

Dots, ka $0 \le a_1 \le a_2 \le \ldots \le a_{2002}$ un $a_1+a_2+\ldots+a_{2002}=1$. Pierādīt: ja $n$ - naturāls skaitlis un $1 \le n \le 2002$, tad $\frac{a_1+a_2+\ldots+a_n}{n} \le \frac{1}{2002}$.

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

Pierādīsim, ka pie $n=1;\ 2;\ \ldots;\ 2001$ ir spēkā

$$
\frac{a_1+a_2+\ldots+a_n}{n}\le \frac{a_1+a_2+\ldots+a_n+a_{n+1}}{n+1}
\tag{1}
$$

Tiešām, šī nevienādība ekvivalenta ar

$$
(n+1)\cdot(a_1+a_2+\ldots+a_n)\le n\cdot((a_1+a_2+\ldots+a_n)+a_{n+1})
$$

jeb ar

$$
a_1+a_2+\ldots+a_n\le n\cdot a_{n+1},
$$

kas seko no $a_1\le a_2\le \ldots\le a_{2002}$. Tā kā $\frac{a_1+a_2+\ldots+a_{2002}}{2002}=\frac{1}{2002}$, tad no $(1)$ seko vajadzīgais.


# <lo-sample/> LV.VOL.2002.10.3

Vai kvadrātu, kura malas garums ir $5$ cm, var pilnībā pārklāt ar trim kvadrātiem, kuru malu garumi katram ir $4$ cm? ("Mazie" kvadrāti drīkst daļēji pārklāties viens ar otru).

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

**Atbilde:** jā, tas ir iespējams. Skat. 4. zīm. Trešo kvadrātu novieto simetriski kvadrātam $BEFG$ attiecībā pret $BD$.

![](LV.VOL.2002.10.3A.png){ width=200px }

4. zīm.

Lai risinājums būtu pilnīgs, jāpamato:

**(A)** $BEFG$ pārklāj punktu $K$. Tā tiešām ir, jo $CH>CF=1+CK$.

**(B)** $BEFG$ pārklāj punktu $N$. Tā ir, jo $\operatorname{tg}\alpha=\frac{3}{4}<1$, tāpēc $\angle CBE<45^\circ$ un tātad $\angle CBG>45^\circ=\angle CBN$. Tātad **stars** $BN$ sākumposmā atrodas kvadrāta $BEFG$ iekšpusē. Tā kā $BN=\sqrt{2}<3=BG<BJ$, tad arī punkts $N$ atrodas $BEFG$ iekšpusē.


# <lo-sample/> LV.VOL.2002.10.4

Kādiem naturāliem skaitļiem $n$ skaitlis $n \cdot 2^{n-1}$ ir naturāla skaitļa kvadrāts?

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

Viegli pārbaudīt, ka der atbildes "$n$ – nepāra skaitļa kvadrāts" un "$n=2k^2$, $k$ – jebkurš naturāls skaitlis". Pierādīsim, ka citu tādu nav.

**(A)** Pieņemsim, ka $n$ – nepāra skaitlis, $n=2k-1$ ($k\in N$). Tad

$$
n\cdot 2^{n-1}=(2k-1)\cdot 2^{2k-2}=(2k-1)(2^{k-1})^2.
$$

Ja $k=1$, tad $n=1$; šī atbilde der. Ja $k>1$, tad $2^{k-1}$ ir pāra skaitlis. Tāpēc $2k-1$ un $\left(2^{k-1}\right)^2$ nav kopīgu dalītāju, izņemot $1$. Tāpēc, lai $\left(2k-1\right)\left(2^{k-1}\right)^2$ būtu kvadrāts, arī $2k-1$ jābūt kvadrātam, k.b.j.

**(B)** Pieņemsim, ka $n$ – pāra skaitlis. Izsacīsim $n=2^x \cdot y$, kur $x \geq 1$, $y$ – nepāra skaitlis. Tad

$$
n \cdot 2^{n-1}=2^x \cdot y \cdot 2^{2^x \cdot y-1}=y \cdot 2^{2^x \cdot y+x-1}.
$$

Tā kā skaitļiem $y$ un $2^{2^x \cdot y+x-1}$ lielākais kopīgais dalītājs ir $1$, tad to reizinājums būs kvadrāts tad un tikai tad, ja katrs no tiem būs kvadrāts. Tāpēc $y$ ir nepāra skaitļa kvadrāts un $x$ – nepāra skaitlis. Tātad

$$
n=y \cdot 2^x=z^2 \cdot 2^{2k-1}=2 \cdot \left(z \cdot 2^{k-1}\right)^2,
$$

k.b.j.


# <lo-sample/> LV.VOL.2002.10.5

Uz tāfeles sākotnēji pa reizei uzrakstīti veselie skaitļi no $0$ līdz $1024$ ieskaitot. Spēlētāji $A$ un $B$ spēlē sekojošu spēli. Vispirms $A$ nodzēš $2^9=512$ skaitļus. Pēc tam $B$ nodzēš $2^8=256$ skaitļus. Pēc tam $A$ nodzēš $2^7=128$ skaitļus. Pēc tam $B$ nodzēš $2^6=64$ skaitļus utt., kamēr ar pēdējo gājienu $B$ nodzēš $2^0=1$ skaitli. Uz tāfeles paliek divi skaitļi; apzīmēsim tos ar $x$ un $y$. Spēlētājs $A$ vēlas, lai $|x-y|$ būtu iespējami liels; $B$ vēlas, lai $|x-y|$ būtu iespējami mazs. Cik lielu $|x-y|$ vērtību $A$ var sasniegt?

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

**Atbilde:** lielākā $A$ sasniedzamā vērtība ir $2^5=32$.

**(A)** Parādīsim, kā $A$ var panākt, ka $|x-y| \geq 32$. Ar katru savu gājienu $A$ izsvītro katru otro no uz tāfeles esošajiem skaitļiem (iedomājoties tos uzrakstītus augošā secībā). Tādējādi $A$ garantē, ka pēc $n$ viņa gājieniem katri divi uz tāfeles palikušie skaitļi atšķiras vismaz par $2^n$. Pie $n=5$ iegūstam vajadzīgo vērtību $32$.

**(B)** Parādīsim, kā $B$ var panākt, ka $|x-y| \leq 32$. Katrā savā gājienā $B$ iztēlojas, ka uz tāfeles palikušie skaitļi uzrakstīti augošā kārtībā. Pēc $A$ pirmā gājiena vai nu segmentā $[0;512)$, vai segmentā $(512;1024]$ nav vairāk par $256$ skaitļiem; $B$ ar savu kārtējo gājienu izsvītro pilnībā šo mazāko grupu (un varbūt vēl kaut ko), tādējādi garantējot, ka pēc $B$ pirmā gājiena neviena starpība starp palikušajiem skaitļiem nav lielāka par $512=2^9$. Līdzīgi $B$ garantē, ka pēc viņa $2$., $3$., $4$., $5$. gājiena neviena starpība starp palikušajiem skaitļiem nav lielāka par attiecīgi $2^8$; $2^7$; $2^6$; $2^5=32$, k.b.j.


# <lo-sample/> LV.VOL.2002.11.1

Kuģa komandā ir $12$ matroži un kapteinis. Komandas vidējais vecums ir par $1$ gadu lielāks nekā matrožu vidējais vecums. Par cik kapteiņa vecums ir lielāks nekā matrožu vidējais vecums?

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

Apzīmēsim matrožu vecumu summu gados ar $x$, kapteiņa vecumu gados ar $y$. No dotā seko, ka

$$
\frac{x+y}{13}-\frac{x}{12}=1 \qquad (1)
$$

Mums jāaprēķina lielums $y-\frac{x}{12}=\frac{12y-x}{12}$. Bet no $(1)$ seko

$$
\frac{12x+12y-13x}{12\cdot 13}=1 \qquad \text{jeb} \qquad \frac{12y-x}{12\cdot 13}=1, \text{ tātad } \frac{12y-x}{12}=13.
$$

**Atbilde:** par $13$ gadiem.


# <lo-sample/> LV.VOL.2002.11.2

Vienā kaudzītē ir $m$ konfektes, otrā - $n$ konfektes. Ar vienu gājienu var vai nu apēst vienu konfekti, vai apēst pa vienai konfektei no katras kaudzītes, vai arī pārlikt vienu konfekti no vienas kaudzītes uz otru. Kas nevar izdarīt gājienu, zaudē. Andris un Juris izdara pa vienam gājienam pēc kārtas; pirmais iet Andris. Kurš uzvar, pareizi spēlējot?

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

Sauksim pozīciju par labu, ja $m$ un $n$ abi ir pāra skaitļi, un par sliktu pretējā gadījumā. Acīmredzami:

**(A)** pozīcija $m=0$; $n=0$, kuru iegūstot uzvar, ir laba,

**(B)** no labas pozīcijas var pāriet **tikai** uz sliktu (ja vispār var izdarīt gājienu),

**(C)** no katras sliktas pozīcijas **ir iespējams** pāriet uz labu pozīciju, pie tam samazinot uz galda esošo konfekšu skaitu (tas garantē, ka spēle beigsies). Tātad tas, kuram ar savu gājienu izdosies iegūt labu pozīciju, uzvarēs. Secinu:

**(D)** ja vai nu $m$, vai $n$ ir nepāra skaitlis, uzvar Andris,

**(E)** ja $m$ un $n$ abi ir pāra skaitļi, uzvar Juris.


# <lo-sample/> LV.VOL.2002.11.3

Ap četrstūri $ABCD$ var apvilkt riņķa līniju.

**(A)** Katra virsotne ar taisnes nogriezni savienota ar pārējo triju virsotņu veidotā trijstūra mediānu krustpunktu. Pierādīt, ka visi četri šādi nogriežņi iet caur tā nogriežņa viduspunktu, kas savieno $ABCD$ diagonāļu viduspunktus.

**(B)** Pierādīt, ka minētie $4$ mediānu krustpunkti atrodas uz vienas riņķa līnijas.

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

**(A)** Pieņemam, ka $T$ ir $\triangle BCD$ mediānu krustpunkts. Atzīmējam $CT$ viduspunktu $R$. No mediānu īpašības seko, ka $CR=RT=TY$. No $\triangle ACT$ viduslīnijas īpašības seko, ka $XR\parallel AT$. Tā kā $T$ ir $RY$ viduspunkts, tad no šejienes $TZ$ ir $\triangle RYX$ viduslīnija, tāpēc $XZ=ZY$, t.i., $AT$ krusto $XY$ tā viduspunktā. Apgalvojumus par trim pārējiem nogriežņiem pierāda līdzīgi.

![](LV.VOL.2002.11.3A.png){ width=250px }

5. zīm.

**Piezīme:** iespējami daudzi citi risināšanas ceļi. Piemēram, var punktos $A$, $B$, $C$, $D$ novietot pa $1$ g masai un meklēt masu centra atrašanās vietu, vai arī izmantot punktu $A$, $B$, $C$, $D$, $X$, $Y$, $Z$, $T$ rādiusvektorus ar patvaļīgu sākumu $O$.

**(B)** No iepriekšējā punkta $ZT=\frac{1}{2}XR=\frac{1}{4}AT$, tātad $ZT:ZA=1:3$. Tātad apskatāmo $4$ mediānu krustpunktu veidotais četrstūris ir homotētisks $ABCD$ homotētijas centru $Z$ un koeficientu $\left(-\frac{1}{3}\right)$. Tā kā $ABCD$ ir ievilkts četrstūris, tad tāds ir arī $ABCD$ attēls homotētijā.


# <lo-sample/> LV.VOL.2002.11.4

Kvadrāts sastāv no $8 \times 8$ rūtiņām. Katrā rūtiņā jāieraksta $0$ vai $1$ tā, lai katrā rindā un katrā kolonnā ierakstīto skaitļu summa būtu pāra skaitlis. Cik ir dažādu kvadrāta aizpildījumu ar šādu īpašību? (Divi aizpildījumi skaitās dažādi, ja tie atšķiras kaut vienā rūtiņā).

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

**Atbilde:** $2^{49}$.

Izdalām kvadrātā apakškvadrātu ar izmēriem $7\cdot 7$ rūtiņas un aizpildām to ar nullēm un vieniniekiem patvaļīgā secībā. Tā kā šādu aizpildāmu rūtiņu ir $49$, katru aizpilda neatkarīgi no citām un katrā rūtiņā var ierakstīt vienu no diviem skaitļiem, tad dažādo aizpildījumu ir $\underbrace{2\cdot 2\cdot \ldots \cdot 2}_{49}=2^{49}$.

Lai uzdevums būtu atrisināts, mums vēl jāpierāda, ka atlikušo “apmali” var aizpildīt tā, lai uzdevuma nosacījumi izpildītos, un to var izdarīt **vienā vienīgā veidā** (skat. 6. zīm.).

![](LV.VOL.2002.11.4A.png){ width=200px }

6. zīm.

Apgabalos $\alpha$ un $\beta$ ierakstāmie skaitļi ir noteikti **viennozīmīgi**. Iesvītrotajā apgabalā un $\alpha$ ierakstīto skaitļu summa ir pāra skaitlis; tāpat iesvītrotajā apgabalā un $\beta$ ierakstīto skaitļu summa ir pāra skaitlis ($7$ rindiņu resp. $7$ kolonnu summa). Tāpēc $\alpha$ un $\beta$ ierakstītās skaitļu summas vai nu abas ir pāra, vai abas – nepāra. Tāpēc $Z$ skaitli **var ierakstīt**, un tas ir noteikts **viennozīmīgi**.


# <lo-sample/> LV.VOL.2002.11.5

Kuriem naturāliem skaitļiem $n$, kas lielāki par $3$ un nedalās ar $3$, izpildās īpašība: visi tie naturālie skaitļi, kas mazāki par $n$ un kuru lielākais kopīgais dalītājs ar $n$ ir $1$, veido aritmētisku progresiju?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Minētajā progresijā $A$ noteikti ietilpst skaitlis $1$ un skaitlis $n-1$ (tiešām, ja $n\vdots x$ un $n-1\vdots x$, tad arī $n-(n-1)\vdots x$, tātad $1\vdots x$ un $x=1$). Tālāk šķirojam vairākus gadījumus:

**(A)** $n$ – nepāra skaitlis. Tad $1\in A$, $2\in A$; tātad progresija ir $1;\ 2;\ \ldots$. Lai tā saturētu $n-1$, tai jāsatur visi skaitļi $1;\ 2;\ 3;\ \ldots;\ n-2;\ n-1$. Tātad $n$ ir savstarpējs pirmskaitlis ar **visiem** naturāliem $x$, $x\le n-1$. Tad **$n$ ir pirmskaitlis $>3$**. Skaidrs, ka šīs atbildes der.

**(B)** $n$ – pāra skaitlis, $n$ nedalās ar $3$. Tad $1\in A$, $2\notin A$, $3\in A$; tātad šī progresija $A$ ir $1;\ 3;\ 5;\ 7;\ \ldots;\ n-3;\ n-1$. Tātad $n$ nedalās ne ar vienu nepāra skaitli, izņemot $1$. Tātad $n=2^k$, $k\in\mathbb{N}$. Skaidrs, ka šīs atbildes der.


# <lo-sample/> LV.VOL.2002.12.1

Ja $a$ un $b$ - naturāli skaitļi, tad ar $(a,b)$ apzīmējam $a$ un $b$ lielāko kopīgo dalītāju. Atrast lielāko iespējamo $(4n+3,6n+1)$ vērtību, ja $n$ - naturāls skaitlis.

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

Tā kā $3\cdot(4n+3)-2\cdot(6n+1)=7$, tad $7$ dalās ar katru skaitli, ar kuru dalās gan $4n+3$, gan $6n+1$. Tāpēc $(4n+3, 6n+1)\le 7$. Piemērs ar $n=1$ pierāda, ka vērtība $7$ ir sasniedzama.


# <lo-sample/> LV.VOL.2002.12.2

Dots, ka $x_1,x_2,\ldots,x_n$ - dažādi naturāli skaitļi. Pierādīt, ka

$$
\frac{x_1}{2}+\frac{x_2}{8}+\frac{x_3}{24}+\ldots+\frac{x_n}{n \cdot 2^n} \ge 1-\frac{1}{2^n}.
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

Aizstāsim mazāko no $x_i$ ar $1$, otro mazāko ar $2$ utt. Nevienādības kreisā puse no tā var tikai samazināties vai palikt nemainīga.

Pieņemsim, ka pēc aizstāšanas kādiem $i$ un $j$ pastāv nevienādības $i<j$ un $x_i>x_j$. Pierādīsim, ka, mainot $x_i$ un $x_j$ vietām, nevienādības kreisā puse samazināsies.

Tiešām, mums jāpierāda, ka

$$
\frac{x_i}{i\cdot 2^i}+\frac{x_j}{j\cdot 2^j}>\frac{x_j}{i\cdot 2^i}+\frac{x_i}{j\cdot 2^j}.
$$

Šī nevienādība ekvivalenta ar

$$
\left(\frac{1}{i\cdot 2^i}-\frac{1}{j\cdot 2^j}\right)(x_i-x_j)>0,
$$

kas ir patiesa.

Izdarām šādas izmaiņas, kamēr vien iespējams. Kad tas vairs nebūs iespējams, būs $x_1=1;\ x_2=2;\ \ldots;\ x_n=n$, un izteiksmes vērtība būs

$$
\frac{1}{2}+\frac{2}{2\cdot 2^2}+\frac{3}{3\cdot 2^3}+\ldots+\frac{n}{n\cdot 2^n}
=\frac{1}{2}+\frac{1}{4}+\ldots+\frac{1}{2^n}=1-\frac{1}{2^n}.
$$

Tā kā mūsu izdarīto izmaiņu rezultātā izteiksmes vērtība varēja tikai samazināties, uzdevums atrisināts.


# <lo-sample/> LV.VOL.2002.12.3

Uz galda atrodas $1001$ viena lata monētas. Katrai no tām uz augšu var būt vai nu ģerbonis, vai lasis. Tiek izdarīti $1000$ gājieni. Ar $n$-to gājienu ($n=1;2;3;\ldots;1000$) izvēlas $n$ monētas un apgriež tās otrādi. Pierādīt:

**(A)** var panākt, lai pēc visu gājienu izdarīšanas visas monētas būtu ar vienu un to pašu pusi uz augšu,

**(B)** to, vai monētas būs ar ģerboni vai lasi uz augšu, viennozīmīgi nosaka monētu sākotnējais novietojums.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ar matemātisko indukciju pierādīsim, ka prasītais sasniedzams patvaļīgam naturālam monētu skaitam $n$, izdarot $1;\ 2;\ \ldots;\ n-1$ apgriešanas $(n\ge 3)$.

**Bāze $n=3$.** Sākotnējā situācija var būt LLL, LLĢ, LĢĢ, ĢĢĢ. Ja tā ir LLL, apgriežam $1$ monētu un pēc tam – abas pārējās. Ja tā ir LLĢ, apgriežam vienu L un pēc tam divus Ģ. Pārējie gadījumi simetriski apskatītajiem.

**Pieņemsim,** ka prasītais izdarāms $2k-1$ monētām, un apskatām $2k+1$ monētas. Šķirojam divus gadījumus.

**1. gadījums.** Sākumā visas monētas ir ar vienu un to pašu pusi uz augšu. Sadalām gājienus pāros: $(1, 2k)$, $(2, 2k-1)$, $\ldots$, $(k, k+1)$. Ar vienā pārī ietilpstošajiem gājieniem griežam apkārt pa reizei visas $2k+1$ monētas. Tad katra monēta tiks apgriezta $k$ reizes, un beigās visas atkal būs ar vienu pusi uz augšu.

**2. gadījums.** Sākumā monēta $A$ ir ar ģerboni uz augšu, bet monēta $B$ – ar lasi uz augšu. Vispirms, izdarot gājienus $1,\ 2,\ \ldots,\ 2k-2$, panākam, ka pārējās $2k-1$ monētas ir ar vienu pusi uz augšu. Tāpēc tagad ir $2k$ vienādi novietotas monētas, bet viena novietota atšķirīgi no tām. Apgriežam $2k-1$ no vienādi novietotajām monētām; atkal ir $2k$ vienādi novietotas un $1$ "citādi" novietota monēta. Ar pēdējo gājienu apgriežam $2k$ vienādi novietotās monētas.

**(B)** Pieņemsim, ka no kādas sākotnējās situācijas var iegūt gan "visus ģerboņus", gan "visus lašus". Tad "visus lašus" var pārveidot par "visiem ģerboņiem" ar $(1+2+\ldots+1000)\cdot 2$ apgriešanām. Bet katrai monētai šādai pārveidošanai vajag nepāra skaitu apgriešanu. Tā kā monētu ir nepāra skaits, tad arī kopējam apgriešanu skaitam jābūt nepāra – pretruna.


# <lo-sample/> LV.VOL.2002.12.4

Punkts $C$ ir nogriežņa $AB$ iekšējs punkts. Vienādmalu trijstūri $ACB_1$ un $CBA_1$ atrodas uz vienu pusi no taisnes $AB$, bet vienādmalu trijstūris $ABC_1$ - uz otru pusi. Taisnes $AA_1$ un $BB_1$ krustojas punktā $S$. Pierādīt, ka

**(A)** $\angle B_1SA=60^{\circ}$,

**(B)** punkti $S$, $C$ un $C_1$ atrodas uz vienas taisnes.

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

Skat. 7. zīm.

![](LV.VOL.2002.12.4A.png){ width=400px }

**(A)** Ievērojam, ka, pagriežot $\triangle A_1CA$ par $60^{\circ}$ pulksteņa rādītāja virzienā, tas pārveidojas par $\triangle BCB_1$ (jo $CA_1=CB$, $CA=CB_1$, $\angle A_1CB=\angle ACB_1=60^{\circ}$). Tātad par $60^{\circ}$ pagriežas arī mala $AA_1$, kas pāriet par $B_1B$. Tātad $AA_1$ un $B_1B$ veido $60^{\circ}$ lielu leņķi, k.b.j.

**(B)** Tā kā $\angle ASB+\angle AC_1B=120^{\circ}+60^{\circ}=180^{\circ}$, tad ap $ASBC_1$ var apvilkt riņķa līniju. Tad $\angle C_1SB=\angle C_1AB=60^{\circ}$.

Līdzīgi $\angle A_1SB=60^{\circ}=\angle A_1CB$, tāpēc ap $BA_1SC$ var apvilkt riņķa līniju. No tā savukārt seko, ka $\angle CSB=\angle CA_1B=60^{\circ}$.

Tātad $\angle C_1SB=\angle CSB$. No tā seko, ka $C$ un $C_1$ atrodas uz viena un tā paša stara ar sākumpunktu $S$. Uzdevums atrisināts.


# <lo-sample/> LV.VOL.2002.12.5

Funkcijas $f$ definīcijas apgabals ir kopa $A=\{1;2;3;\ldots;12;13\}$, un šī funkcija pieņem katru vērtību no kopas $A$. Funkcijas $f(f(x))$ vērtības attēlotas tabulā:

| $x$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(f(x))$ | $10$ | $9$ | $12$ | $8$ | $13$ | $3$ | $4$ | $1$ | $5$ | $11$ | $6$ | $2$ | $7$ |

Atrodiet visas iespējamās funkcijas $f$ un pierādiet, ka citu bez jūsu atrastajām nav. (**Piezīme:** atrast funkciju nozīmē uzrādīt tās vērtību tabulu.)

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

Funkcijas $f(f(x))$ "iedarbību" uz kopu $A$ var attēlot ar grafu:

![](LV.VOL.2002.12.5A.png){ width=400px }

Tātad $f(f(x))$ attēlojas ar ciklu. Tāpēc arī $f(x)$ attēlojas ar ciklu; ja $f(x)$ sastāvētu no vairākiem cikliem, tad tiem būtu jāparādās arī $f(f(x))$ grafā.

Turpmāk ar $f^k$ sapratīsim funkciju

$$
\underbrace{f(f(f(\ldots(f)\ldots))}_{k\text{ reizes }f}.
$$

Tā kā $f$ ir cikls, tad $f^{13}$ ir identiskā funkcija: $f^{13}(x)=x$ visiem $x$. Tas nozīmē, ka $f^{14}=f(x)$. Bet $f^{14}(x)=(f(f(x)))^7$. Tātad $f(x)$ vērtību tabulu varam iegūt, $f(f(x))$ grafā katram $x$ atrodot $7$ vietas "uz priekšu" esošo elementu:

| $x$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(x)$ | $9$ | $1$ | $4$ | $12$ | $11$ | $7$ | $3$ | $2$ | $10$ | $5$ | $13$ | $8$ | $6$ |

No risinājuma seko, ka tāda $f$ ir viena vienīga.
