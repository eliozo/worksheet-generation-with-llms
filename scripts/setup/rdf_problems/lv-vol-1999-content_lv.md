# <lo-sample/> LV.VOL.1999.9.1

Dots, ka $a$ un $b$ – pozitīvi skaitļi. Pierādīt, ka vienādojumam $\frac{1}{x-a}+\frac{1}{x}+\frac{1}{x+b}=0$ ir divas saknes, pie tam viena no tām ir pozitīva, bet otra – negatīva.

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

Vienādojumu pakāpeniski pārveidojam par
$$
\frac{x(x+b)+(x-a)(x+b)+x(x-a)}{(x-a)x(x+b)}=0
$$

Vienādojumam $3x^2+2(b-a)x-ab=0$ ir divas saknes, jo tā brīvais loceklis ir negatīvs, tātad $D=(b-a)^2+3ab>0$. Pēc Vjeta teorēmas $x_1x_2=-\frac{ab}{3}<0$, tāpēc viena no vienādojuma $3x^2+2(b-a)x-ab=0$ saknēm ir negatīva, otra ir pozitīva. Vēl jāpārbauda, vai $x_1$ vai $x_2$ nevar būt $0$, $a$ vai $(-b)$:
$$
3\cdot 0^2+2(b-a)\cdot 0-ab=-ab\ne 0
$$
$$
3a^2+2(b-a)\cdot a-ab=a^2+ab>0
$$
$$
3(-b)^2+2(b-a)\cdot(-b)-ab=b^2+ab>0.
$$
Tātad arī sākotnējam vienādojumam ir viena pozitīva un viena negatīva sakne.


# <lo-sample/> LV.VOL.1999.9.2

Dots, ka $ABC$ – vienādmalu trijstūris, $M$ malas $AB$ iekšējais punkts, $CMN$ – vienādmalu trijstūris, pie tam $B$ un $N$ atrodas vienā pusē no taisnes $CM$. Pierādīt, ka $BN\parallel AC$.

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

Tā kā $\angle CBM=\angle CNM=60^{\circ}$, tad ap četrstūri $MCNB$ var apvilkt riņķa līniju. Tad $\angle CBN$ un $\angle CMN$ balstās uz vienu loku, tāpēc $\angle CBN=\angle CMN=60^{\circ}$. Tāpēc $\angle MBN=60^{\circ}+60^{\circ}=120^{\circ}$ un $\angle CAB+\angle NBA=60^{\circ}+120^{\circ}=180^{\circ}$, no kurienes seko vajadzīgais.

![](LV.VOL.1999.9.2A.png){ width=150px }

49.1. zīm.


# <lo-sample/> LV.VOL.1999.9.3

Noskaidrot, kādam lielākajam $n$ eksistē $n$-ciparu naturāls skaitlis, kam vienlaicīgi piemīt šādas divas īpašības:

**(A)** visi tā cipari ir dažādi,

**(B)** tā pirmo $j$ ciparu veidotais skaitlis dalās ar reizinājumu $1\cdot 2\cdot 3\cdot\ldots\cdot j$, ja $j=1;2;\ldots;n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atbilde: $n=4$.

Par piemēru der skaitlis $3240$.

Pierādīsim, ka lielākas $n$ vērtības neder. Apzīmēsim meklējamo skaitli ar $\overline{a_1a_2\ldots a_n}$.

Tā kā $j!$ dalās ar $2$, ja $j\ge 2$, tad visiem cipariem $a_2,a_3,\ldots,a_n$ jābūt pāra skaitļiem.

No tā seko, ka $n\le 6$.

Tā kā $j!$ dalās ar $3$, ja $j\ge 3$, tad $a_1+a_2+\cdots+a_j$ dalās ar $3$, ja $j\ge 3$; tātad cipariem $a_4,a_5,a_6$ jādalās ar $3$. Tā kā tie ir arī pāra skaitļi, tad tie var būt tikai $0$ vai $6$. No tā seko, ka $n\le 5$.

Pieņemsim, ka $n=5$. Tā kā $5!=120$, tad $a_5=0$ un $a_4=6$. Skaitlim $\overline{a_1a_2a_3 60}$ jādalās ar $8$, tomēr tas tā nav: $\overline{a_1a_2a_3 60}=\overline{a_1a_2a_3}\cdot 100+60$; tā kā $a_3$ ir pāra cipars, tad pirmais saskaitāmais dalās ar $8$, bet otrais nē – arī summa ar $8$ nedalās. Tātad $n\ne 5$.


# <lo-sample/> LV.VOL.1999.9.4

Trapeces $ABCD$ pamatu $AD$ un $BC$ viduspunkti ir atbilstoši $M$ un $N$. Uz taisnes $MN$ ņemts punkts $S$, kas neatrodas ne uz vienas sānu malas pagarinājuma. Pierādīt, ka trijstūru $ABS$ un $CDS$ laukumi ir vienādi.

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

Skat. 49.2. zīm.

![](LV.VOL.1999.9.4A.png){ width=200px }

49.2. zīm.

**(A)** $S_{ABNM}=S_{MNCD}$, jo šīm trapecēm ir vienādi pamati un augstumi.

**(B)** $S_{ASM}=S_{DSM}$, jo trijstūriem ir vienādi pamati un augstumi.

**(C)** $S_{BSN}=S_{CSN}$, jo trijstūriem ir vienādi pamati un augstumi.

Saskaitot **(A)** un **(C)** un atņemot **(B)**, iegūstam prasīto.


# <lo-sample/> LV.VOL.1999.9.5

Kvadrāts sastāv no $7\cdot 7$ rūtiņām. Vienā no tām ievelk krustiņu. Tālāk krustiņus pa vienam var ievilkt arī citās rūtiņās, ievērojot nosacījumu: jaunu krustiņu drīkst ievilkt tādā rūtiņā, kurai ir kopēja mala ar augstākais vienu aizpildītu rūtiņu. Kādu lielāko daudzumu rūtiņu var aizpildīt ar krustiņiem?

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

Var izvietot $36$ krustiņus, liekot tos zīmējumā parādītajā secībā.

![](LV.VOL.1999.9.5A.png){ width=150px }

49.2 zīm.

Pierādīsim, ka tas ir maksimālais skaits. Zīmējumā pavisam ir $112$ mazo kvadrātu malas. Teiksim, ka krustiņš bloķē malu, ja tas atrodas blakus šai malai. Saskaņā ar uzdevuma nosacījumiem katru malu drīkst bloķēt augstākais vienu reizi un katrs krustiņš, izņemot pirmo, bloķē vismaz $3$ malas. Tāpēc $4+3(n-1)\leq112$; $n\leq36$.


# <lo-sample/> LV.VOL.1999.10.1

Sastādīt kaut vienu vienādojumu ar veseliem koeficientiem, kam viena no saknēm ir $1+\sqrt[3]{2}$.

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

Piemēram, tāds ir vienādojums $(x-1)^3=2$.


# <lo-sample/> LV.VOL.1999.10.2

Atrast mazāko naturālo $n$ ar īpašību: no katriem dažādiem $n$ veseliem skaitļiem var izvēlēties tieši $4$ skaitļus tā, lai izvēlēto skaitļu summa dalītos ar $4$.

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

Ja seši skaitļi, dalot ar $4$, dod atlikumus $0$, $0$, $0$, $1$, $1$, $1$, tad nekādu $4$ skaitļu summa ar $4$ nedalās, jo dod atlikumus $1$, $2$ vai $3$.

Pierādīsim, ka no $7$ skaitļiem var izvēlēties četrus, kuru summa dalās ar $4$. Vispirms no $7$ skaitļiem izvēlamies divus, kuru summa dalās ar $2$: $x_1+x_2=2n_1$; pēc tam no $5$ atlikušajiem skaitļiem izvēlamies divus, kuru summa dalās ar $2$: $x_3+x_4=2n_2$; pēc tam no $3$ atlikušajiem skaitļiem izvēlamies divus, kuru summa dalās ar $2$: $x_5+x_6=2n_3$. No skaitļiem $n_1$, $n_2$, $n_3$ izvēlamies divus ar vienādu paritāti; tad to summa dalās ar $2$. Ja tie, piemēram, ir skaitļi $n_1$ un $n_2$, tad $x_1+x_2+x_3+x_4=2(n_1+n_2)$ dalās ar $4$.


# <lo-sample/> LV.VOL.1999.10.3

Dots, ka $a$, $b$, $c$ – pozitīvi skaitļi. Pierādīt, ka trijstūris ar malu garumiem $a$, $b$, $c$ eksistē tad un tikai tad, ja $a+b-|a-b|>\left|a+b+|a-b|-2c\right|$.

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

Aplūkojot dažādus gadījumus, pārbaudām, ka dotā nevienādība ir ekvivalenta ar trijstūra malu nevienādībām.


# <lo-sample/> LV.VOL.1999.10.4

Uz izliekta četrstūra $ABCD$ malas $BC$ ņemti punkti $M$ un $N$ ($M$ atrodas starp $B$ un $N$). Dots, ka $\angle BAM=\angle CDN$ un $\angle MAN=\angle MDN$. Pierādīt, ka ap $ABCD$ var apvilkt riņķa līniju.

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

Skat. 49.3. zīm.

![](LV.VOL.1999.10.4A.png){ width=250px }

49.3. zīm.

No vienādības $\angle MAN=\angle MDN$ seko, ka ap četrstūri $AMND$ var apvilkt riņķa līniju; tāpēc

$$
\angle BAD+\angle BCD=\angle BAM+\angle MAN+\angle NAD+\angle BCD=
$$

$$
(\angle CDN+\angle MDN)+\angle CMD+\angle BCD=
$$

$$
\angle MDC+\angle CDM+\angle MCD=180^{\circ}.
$$

No šejienes seko prasītais apgalvojums.


# <lo-sample/> LV.VOL.1999.10.5

Matemātikas pulciņā darbojas divi Andri, divi Jāņi, divi Pēteri, divi Mārtiņi un divi Zigurgi. Mājās bija uzdoti $n$ uzdevumi. Nekādi divi zēni ar vienādiem vārdiem neatrisināja vienu un to pašu uzdevumu. Katriem diviem zēniem ar dažādiem vārdiem atradās tieši viens uzdevums, ko viņi abi atrisināja. Viens no zēniem atrisināja tieši $2$ uzdevumus. Kāda ir mazākā iespējamā $n$ vērtība?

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

Apzīmējam zēnus ar $A_1,A_2,J_1,J_2,P_1,P_2,M_1,M_2,Z_1,Z_2$. Pieņemsim, ka $A_1$ atrisināja tieši divus uzdevumus; varam pieņemt, ka vienu viņš atrisināja kopā ar $J_1,P_1,M_1,Z_1$, bet otru – ar $J_2,P_2,M_2,Z_2$. (Ar katru no šiem $8$ zēniem viņam ir kopīgs uzdevums, un viņam nevar būt kopīga uzdevuma vienlaikus ar diviem zēniem, kam vienādi vārdi.) Nevienu citu uzdevumu nevar būt atrisinājuši $\ge 3$ zēni no kopām $J,P,M,Z$, jo pretējā gadījumā divi no tiem būtu vienā no sistēmām $\{J_1,P_1,M_1,Z_1\}$ un $\{J_2,P_2,M_2,Z_2\}$, un tad tiem būtu divi kopīgi atrisināti uzdevumi – pretruna. Tāpēc katram no pāriem $\{J_1,P_2\}$, $\{J_1,M_2\}$, $\{J_1,Z_2\}$, $\{P_1,J_2\}$, $\{P_1,M_2\}$, $\{P_1,Z_2\}$, $\{M_1,J_2\}$, $\{M_1,P_2\}$, $\{M_1,Z_2\}$, $\{Z_1,J_2\}$, $\{Z_1,P_2\}$, $\{Z_1,M_2\}$ vajag citu uzdevumu, kas nevar arī sakrist ne ar vienu no $A_1$ atrisinājumiem (tādā gadījumā divi zēni ar vienu vārdu būtu atrisinājuši to pašu uzdevumu.) Esam jau ieguvuši $14$ uzdevumus, tātad $n\ge 14$. Pieņemsim vēl, ka $A_2$ atrisinājis $4$ uzdevumus -- tos, ko atrisināja $\{J_1,P_2\}$, $\{P_1,J_2\}$, $\{Z_1,M_2\}$, $\{M_1,Z_2\}$, tad visi uzdevuma nosacījumi ir izpildīti. Tātad ar $14$ uzdevumiem pietiek.


# <lo-sample/> LV.VOL.1999.11.1

Cik atrisinājumu reālos skaitļos var būt vienādojumam $\left|\left||x-1|-1\right|-1\right|=a$?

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

Zīmējumā parādīts funkcijas $y=\left|\left|\left|x-1\right|-1\right|-1\right|$ grafiks.

![](LV.VOL.1999.11.1A.png){ width=200px }

49.4. zīm.

No šejienes viegli redzēt, ka vienādojumam var būt $0; 2; 3; 4; 6$ atrisinājumi.


# <lo-sample/> LV.VOL.1999.11.2

Vai pozitīviem skaitļiem $x$, $y$, $z$ var vienlaicīgi izpildīties nevienādības $\frac{xy}{z}<x+y-z$, $\frac{xz}{y}<x-y+z$, $\frac{yz}{x}<-x+y+z$?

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

Nē, nevar. Saskaitot šīs nevienādības, iegūstam $\frac{xy}{z}+\frac{xz}{y}+\frac{yz}{x}<x+y+z$, kas pārveidojas par
$$
x^2y^2+x^2z^2+y^2z^2<x^2yz+xy^2z+xyz^2
$$

$$
2x^2y^2+2x^2z^2+2y^2z^2-2xy\cdot xz-2xy\cdot yz-2xz\cdot yz<0
$$

$$
(xy-xz)^2+(xy-yz)^2+(xz-yz)^2<0
$$

— pretruna.


# <lo-sample/> LV.VOL.1999.11.3

Šaha galdiņš sastāv no $8\times 8$ lauciņiem. Lauciņos novietoti kviešu graudi; to skaits redzams zīmējumā. Šaha zirdziņš, sākot no kāda lauciņa, izdara virkni gājienu.

![](LV.VOL.1999.11.3.png){ width=300px }

Gājiena rezultātā nonākot kādā lauciņā, zirdziņš apēd visus tur esošos graudus (bet viņš neapēd sākuma lauciņā esošos graudus pirms sava pirmā gājiena). Tikko zirdziņš aiziet no lauciņa, kurā viņš graudus apēdis, mēs novietojam tur tikpat graudu, cik tajā nupat tika apēsts. Pēc kāda laika zirdziņš atgriežas sākuma lauciņā un apēd tur esošos graudus. Pierādiet, ka šai brīdī viņa apēsto graudu skaits dalās ar $3$.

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

Ievērosim, ka $2^{2n+1}=4^n\cdot 2\equiv 2\pmod{3}$, bet $2^{2n}=4^n\equiv 1\pmod{3}$. Izkrāsojot šaha galdiņu parastajā veidā, redzam: melnajās rūtiņās esošo kviešu graudu skaits dod atlikumu $1$, dalot ar $3$, bet baltajās rūtiņās esošo kviešu graudu skaits dod atlikumu $2$, dalot ar $3$.

Atzīmēsim, ka zirdziņš no melna lauciņa vienmēr pāriet uz baltu, bet no balta — uz melnu. Tāpēc brīdī, kad viņš atgriežas izejas pozīcijā, viņš izdarījis pāra skaitu gājienu. Katros divos pēc kārtas izdarītos gājienos viņš kopā apēdis tādu graudu skaitu, kas dalās ar $3$. No šejienes seko vajadzīgais.


# <lo-sample/> LV.VOL.1999.11.4

Četrstūris $ABCD$ ievilkts riņķa līnijā. Uz stara $BC$ atlikts punkts $M$ tā, ka $BM=BD$; uz stara $AD$ atlikts punkts $N$ tā, ka $AN=AC$. Pierādīt, ka $MN\parallel AB$.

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

Tā kā $\angle CBD$ un $\angle CAD$ balstās uz vienu un to pašu loku, tad $\angle MBD=\angle CAN$.

![](LV.VOL.1999.11.4A.png){ width=200px }

49.5. zīm.

Tā kā $\triangle MBD$ un $\triangle CAN$ ir vienādsānu, tad no $\angle MBD=\angle CAN$ seko, ka tie ir līdzīgi, tāpēc $\angle CMD=\angle CND$. Tāpēc ap četrstūri $CMND$ var apvilkt riņķa līniju. No šejienes seko, ka $\angle CMN=180^{\circ}-\angle CDN=\angle CDA=180^{\circ}-\angle CBA$, tātad $\angle CMN+\angle CBA=180^{\circ}$, no kurienes seko vajadzīgais.


# <lo-sample/> LV.VOL.1999.11.5

Kvadrāts ar izmēriem $4\cdot 4$ sadalīts $16$ rūtiņās ar izmēriem $1\cdot 1$. Noskaidrot, kādu lielāko daudzumu no $25$ rūtiņu virsotnēm var nokrāsot sarkanas tā, lai vienlaicīgi izpildītos divas prasības:

**(A)** nekādi trīs sarkanie punkti neatrodas uz vienas taisnes,

**(B)** katram trijstūrim, kuram visas virsotnes ir sarkanas, laukums ir lielāks par $2$.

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

Tas, ka var izvietot $5$ punktus, redzams 49.6. zīmējumā.

![](LV.VOL.1999.11.5A.png){ width=150px }

49.6.1. zīm.

![](LV.VOL.1999.11.5B.png){ width=150px }

49.6.2. zīm.

![](LV.VOL.1999.11.5C.png){ width=150px }

49.6.3. zīm.

Pieņemsim, ka izdevies izvietot $6$ punktus. Tad katrā no 2. zīmējumā redzamajām daļām atrodas ne vairāk kā $2$ punkti (neliela gadījumu pārlase); tātad katrā no tām ir <u>tieši</u> $2$ punkti.

Bet gadījumā “simetrijas dēļ” katrā no 3. zīmējumā attēlotajām daļām atrodas divi punkti, tātad pavisam to ir vismaz $2\cdot 4=8$ — pretruna. Tātad mūsu pieņēmums nepareizs, un $6$ punktus prasītajā veidā izvietot nevar.


# <lo-sample/> LV.VOL.1999.12.1

Atrisināt vienādojumu $2\cos x=x^2-2x+3$.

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

Pārrakstām vienādojumu formā $2\cos x=(x-1)^2+2$.

Acīmredzot, $(x-1)^2+2\ge 2$ un $2\cos x\le 2$. Tāpēc vienādība varētu pastāvēt tikai tad, ja $(x-1)^2+2=2$, t.i., ja $x=1$. Bet $0<1<\frac{\pi}{2}$, tāpēc $\cos 1<1$ un $2\cos 1<2$. Tātad vienādojumam atrisinājuma nav.


# <lo-sample/> LV.VOL.1999.12.2

Divas riņķa līnijas $\omega_1$ un $\omega_2$ ar centriem atbilstoši $O_1$ un $O_2$ krustojas punktos $A$ un $B$. Punkts $M$ ir nogriežņa $AB$ iekšējais punkts, kas nav $AB$ viduspunkts. Taisne, kas caur $M$ vilkta perpendikulāri $O_1M$, krusto $\omega_1$ punktos $X$ un $Y$; taisne, kas caur $M$ vilkta perpendikulāri $O_2M$, krusto $\omega_2$ punktos $T$ un $Z$. Pierādīt, ka $X$, $Y$, $T$, $Z$ ir taisnstūra virsotnes.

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

![](LV.VOL.1999.12.2A.png){ width=250px }

49.7. zīm.

Saskaņā ar teorēmu par hordu nogriežņu reizinājumiem $MX\cdot MY=MA\cdot MB$. Tā kā $O_1M\perp XY$, tad $XM=YM$; tāpēc $MX=MY=\sqrt{MA\cdot MB}$. Līdzīgi pierāda, ka $MT=MZ=\sqrt{MA\cdot MB}$, turklāt acīmredzami taisnes $XY$ un $ZT$ nesakrīt, jo tās perpendikulāras neparalēliem nogriežņiem $O_1M$ un $O_2M$.

![](LV.VOL.1999.12.2B.png){ width=100px }

49.8. zīm.

Acīmredzami ar centru $M$ var novilkt riņķa līniju, kas iet caur $X$, $Y$, $Z$, $T$ un kam $XY$ un $ZT$ ir diametri. No tā arī seko četrstūra $XZYT$ leņķu lielumu vienādība ar $90^{\circ}$ -- tie ir ievilkti leņķi, kas balstās uz diametriem.


# <lo-sample/> LV.VOL.1999.12.3

Trijstūra piramīdā $ABCD$ ievilkta lode. Katrai skaldnei novilkta tai paralēla plakne, kas pieskaras lodei; šī plakne atšķeļ no $ABCD$ mazāku piramīdu. Pierādīt, ka četru atšķelto piramīdu visu $24$ šķautņu garumu summa ir divas reizes lielāka par $ABCD$ visu šķautņu garumu summu.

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

Acīmredzami, ka visas piramīdas ir līdzīgas sākotnējai. Pietiks pierādīt, ka līdzības koeficientu summa ir $2$.

![](LV.VOL.1999.12.3A.png){ width=200px }

49.9. zīm.

Apzīmējot piramīdas skaldņu laukumus ar $S_1,S_2,S_3,S_4$, atbilstošos augstumus ar $h_1,h_2,h_3,h_4$, ievilktās lodes rādiusu ar $r$, tilpumu ar $V$, iegūstam: līdzības koeficients vienāds ar atbilstošo augstumu garumu attiecību, tāpēc mums jāpierāda, ka

$$
\frac{h_1-2r}{h_1}+\frac{h_2-2r}{h_2}+\frac{h_3-2r}{h_3}+\frac{h_4-2r}{h_4}=2 \quad \text{jeb}
$$

$$
\frac{1}{h_1}+\frac{1}{h_2}+\frac{1}{h_3}+\frac{1}{h_4}=\frac{1}{r}.
$$

Pēdējo vienādību iegūst, izdarot pārveidojumus:

$$
\frac{1}{r}=\frac{S}{3V}=\frac{S_1+S_2+S_3+S_4}{3V}=\frac{S_1}{S_1h_1}+\frac{S_2}{S_2h_2}+\frac{S_3}{S_3h_3}+\frac{S_4}{S_4h_4}=\frac{1}{h_1}+\frac{1}{h_2}+\frac{1}{h_3}+\frac{1}{h_4}.
$$


# <lo-sample/> LV.VOL.1999.12.4

Pieņemsim, ka $p_1,p_2,\ldots,p_n$ ir pirmskaitļi, kas nepārsniedz $10000$ (katrs vienu reizi). Pierādīt, ka

$$
\frac{p_1}{p_1-1}\cdot\frac{p_2}{p_2-1}\cdot\ldots\cdot\frac{p_n}{p_n-1}>1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}+\ldots+\frac{1}{10000}.
$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ievērosim, ka, sadalot skaitļus no $1$ līdz $10000$ pirmskaitļu reizinājumā, neparādīsies neviens cits pirmskaitlis bez $p_1,p_2,\ldots,p_n$. Skaidrs, ka katram no šiem pirmskaitļiem eksistē tāds $\alpha_i$, ka $p_i^{\alpha_i}>10000$. Tad

$$
1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{10000}<\left(1+\frac{1}{p_1}+\cdots+\frac{1}{p_1^{\alpha_1}}\right)\left(1+\frac{1}{p_2}+\frac{1}{p_2^2}+\cdots+\frac{1}{p_2^{\alpha_2}}\right)\cdots\left(1+\frac{1}{p_n}+\frac{1}{p_n^2}+\cdots+\frac{1}{p_n^{\alpha_n}}\right),
$$

jo, labajā pusē atverot iekavas, parādās daļas, kuru saucējs ir visi iespējamie reizinājumi $p_1^{x_1}p_2^{x_2}\cdots p_n^{x_n}$, $x_j\leq \alpha_j$, tātad starp citu arī visi skaitļi $1,2,\ldots,10000$ (un vēl daudzi citi). Tālāk iegūstam

$$
\begin{aligned}
1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{10000}
&<\left(1+\frac{1}{p_1}+\frac{1}{p_1^2}+\cdots\right)\left(1+\frac{1}{p_2}+\frac{1}{p_2^2}+\cdots\right)\cdots\left(1+\frac{1}{p_n}+\frac{1}{p_n^2}+\cdots\right)=\\
&=\frac{1}{1-\frac{1}{p_1}}\cdot\frac{1}{1-\frac{1}{p_2}}\cdots\frac{1}{1-\frac{1}{p_n}}=\frac{p_1}{p_1-1}\cdot\frac{p_2}{p_2-1}\cdots\frac{p_n}{p_n-1},
\end{aligned}
$$

k.b.j.


# <lo-sample/> LV.VOL.1999.12.5

Telpā doti $8$ punkti. Katri divi no tiem savienoti ar līniju, kas neiet caur citiem punktiem; līnijām nav citu kopīgu punktu kā galapunkti.

**(A)** dažas līnijas nokrāsotas baltas, dažas – melnas, bet dažas atstātas nenokrāsotas tā, ka pavisam nokrāsotas $26$ līnijas. Pierādīt, ka var atrast tādus trīs punktus, kas visi savā starpā savienoti ar vienas un tās pašas krāsas līnijām,

**(B)** vai tādus trīs punktus noteikti var atrast, ja pavisam nokrāsotas $25$ līnijas?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Uzdevuma pierādījums seko no klasiskas lemmas.

*Lemma.* Ja katri divi no $6$ punktiem savienoti ar baltu vai melnu līniju, tad var atrast trīs no tiem, kas visi savienoti ar vienas un tās pašas krāsas līnijām.

*Pierādījums.* Izvēlamies vienu punktu $A$. No tā iziet $5$ līnijas. Var atrast $3$ no tām, kas ir vienā krāsā (teiksim baltā). Pieņemsim, ka tās iet uz punktiem $B$, $C$, $D$. Ja kāda no līnijām $BC$, $BD$, $CD$ ir balta, veidojas balts trijstūris; ja tās visas ir melnas, veidojas melns trijstūris $BCD$.

Tagad pārejam pie uzdevuma atrisinājuma.

**(A)** Tā kā pavisam $8$ punktus savieno $28$ līnijas, tad nenokrāsotas ir tikai $2$. Iespējami divi gadījumi:

a1) abiem nenokrāsotajiem nogriežņiem ir kopīgs galapunkts $X$. Tad nenokrāsoti ir nogriežņi $XA$ un $XB$. Punkts $A$ un atlikušie $5$ punkti visi savienoti ar nokrāsotām līnijām; no lemmas seko prasītais;

a2) nenokrāsoti ir nogriežņi $XX_1$ un $YY_1$. Tad punkti $X$, $Y$ un atlikušie četri veido prasīto sešu punktu kopu.

**(B)** Ar piemēru var parādīt, ka, ja novilktas $25$ līnijas, tad vienkrāsainu trijstūri var neatrast.


# <lo-sample/> LV.TST.1999.9_12.1

Atrast vislielāko tādu konstanti $C$, ka visiem pozitīviem $x_1, x_2, \ldots, x_{10}$ izpildās nevienādība

$$
\frac{x_1}{x_{10}+x_2}+\frac{x_2}{x_1+x_3}+\frac{x_3}{x_2+x_4}+\cdots+\frac{x_9}{x_8+x_{10}}+\frac{x_{10}}{x_9+x_1}\ge C.
$$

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

Palielinot daļu saucējus līdz $x_1+x_3+x_5+x_7+x_9$ vai $x_2+x_4+x_6+x_8+x_{10}$, iegūstam

$$
\frac{x_1}{x_{10}+x_2}+\frac{x_2}{x_1+x_3}+\frac{x_3}{x_2+x_4}+\cdots+\frac{x_9}{x_8+x_{10}}+\frac{x_{10}}{x_9+x_1}>
$$

$$
\frac{x_1+x_3+x_5+x_7+x_9}{x_2+x_4+x_6+x_8+x_{10}}+\frac{x_2+x_4+x_6+x_8+x_{10}}{x_1+x_3+x_5+x_7+x_9}=
$$

$$
\frac{N}{P}+\frac{P}{N}\ge 2.
$$

Tātad par skaitli $C$ var izvēlēties $2$. Pierādīsim, ka izteiksme var kļūt cik patīk tuva skaitlim $2$; skaidrs, ka tādā gadījumā $C$ nevar būt lielāks par $2$.

Izvēlēsimies lielu skaitli $M$ un

$x_1=1$, $x_2=M$, $x_3=M^2$, $\ldots$, $x_8=M^7$, $x_9=M^8$, $x_{10}=M^8$. Tad vajadzīgais tiek sasniegts.


# <lo-sample/> LV.TST.1999.9_12.2

Uz trijstūra $ABC$ malām $AB$, $BC$, $CA$ ņemti atbilstoši punkti $K$, $L$, $M$ tā, ka

$$
\frac{AK}{KB}=\frac{BL}{LC}=\frac{CM}{MA}=\frac{1}{2}.
$$

Ap trijstūriem $AKM$, $BLK$, $CML$ apvilkto riņķu rādiusi ir vienādi. Pierādīt, ka arī tajos ievilkto riņķu rādiusi ir vienādi.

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

Pierādām, ka trijstūris $ABC$ ir regulārs, no kā seko uzdevuma apgalvojums.

![](LV.TST.1999.9_12.2A.png){ width=200px }

49.10. zīm.

Ja minēto rādiusu garums ir $R$, tad

$$
KM=2R\sin A
$$

$$
KL=2R\sin B
$$

$$
LM=2R\sin C;
$$

tāpēc $KM:KL:LM=\sin A:\sin B:\sin C=a:b:c$. Tad $\triangle LMK$ līdzīgs ar $\triangle ABC$.

Tā kā saskaņā ar formulu $S=\frac{1}{2}ab\sin\gamma$, tad $S_{AMK}=S_{CLM}=S_{BKL}=\frac{2}{9}S_{ACB}$, un $S_{LMK}=\frac{1}{3}S_{ABC}$. Tāpēc līdzības koeficients ir $\frac{1}{\sqrt{3}}$.

No kosinusu teorēmas trijstūrim $ABC$ $a^2=b^2+c^2-2bc\cos A$.

No kosinusu teorēmas trijstūrim $AKM$ $\left(\frac{1}{\sqrt{3}}a\right)^2=\left(\frac{2b}{3}\right)^2+\left(\frac{c}{3}\right)^2-2\cdot\frac{2b}{3}\cdot\frac{c}{3}\cdot\cos A$.

Tātad $2bc\cos A=b^2+c^2-a^2$ un $2bc\cos A=\frac{1}{2}\left(4b^2+c^2-3a^2\right)$. Tāpēc $2b^2+2c^2-2a^2=4b^2+c^2-3a^2$ un $a^2+c^2=2b^2$. Līdzīgi iegūstam $a^2+b^2=2c^2$ un $b^2+c^2=2a^2$. No šīm vienādībām seko, ka $a=b=c$.


# <lo-sample/> LV.TST.1999.9_12.3

Funkcija $f(x)$ definēta visiem $x\ne 0$, tās vērtības ir reāli skaitļi. Zināms, ka

$$
f(x)=x\cdot f\left(\frac{1}{x}\right), \text{ ja } x\ne 0 \text{ un}
$$

$$
f(x)+f(y)=1+f(x+y), \text{ ja } x\ne 0,\ y\ne 0,\ x+y\ne 0.
$$

Atrast funkciju $f$.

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

Viegli redzēt, ka

$$
\begin{aligned}
2f(x)&=2x f\left(\frac{1}{x}\right)=x\cdot\left(f\left(\frac{1}{x}\right)+f\left(\frac{1}{x}\right)\right)=\\
&=x\cdot\left(1+f\left(\frac{2}{x}\right)\right)=x\cdot\left(1+\frac{2}{x}f\left(\frac{x}{2}\right)\right)=\\
&=x+2f\left(\frac{x}{2}\right)=x+\left(f\left(\frac{x}{2}\right)+f\left(\frac{x}{2}\right)\right)=x+1+f(x).
\end{aligned}
$$

Tātad $f(x)=x+1$. Nepieciešama pārbaude.


# <lo-sample/> LV.TST.1999.9_12.4

Kopā $A$ ir $n$ elementi, $n\ge 6$. Dotas kaut kādas sešas dažādas $A$ apakškopas; katrā no tām ir $3$ elementi. Pierādīt, ka $A$ elementus var nokrāsot baltā un melnā krāsā (katru elementu – vienā krāsā), lai neviens no $6$ dotajām apakškopām nebūtu vienkrāsaina. (Ja vispārīgais gadījums rada grūtības, apskatiet tikai gadījumu, kad $n=6$.)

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

Apskatām gadījumu $n=6$. Kopai $A$ ir $C_6^3=\frac{6\cdot 5\cdot 4}{1\cdot 2\cdot 3}=20$ triju elementu apakškopas. Tā kā $20>6\cdot 2$, tad eksistē tāda triju elementu apakškopa $T$, kas atšķiras gan no visām sešām dotajām apakškopām, gan no to papildinājumiem: tātad šķeļas gan ar katru no $6$ dotajām apakškopām, gan ar katru no to papildinājumiem. Ja $T$ elementus nokrāso baltus, bet $T$ papildinājuma elementus – melnus, vajadzīgais ir iegūts.

Apgalvojumu tālākajām $n$ vērtībām pierādīsim ar matemātisko indukciju.


# <lo-sample/> LV.TST.1999.9_12.5

Skaitļu virkni $a_1, a_2, a_3, \ldots$ veido sekojoši:

$a_1=99$;

$a_{n+1}=a_n+p(a_n)$, kur ar $p(x)$ apzīmēts lielākais pirmskaitlis, ar kuru dalās $x$.

Aprēķināt $a_{1999}$.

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

Viegli pārbaudīt, ka

$$
\begin{aligned}
a_1&=99;\\
a_2&=99+11=110;\\
a_3&=110+11=121=11^2;\\
a_4&=11^2+11=11\cdot 12;\\
a_5&=11\cdot 12+11=11\cdot 13;\\
a_6&=11\cdot 13+13=12\cdot 13;\\
a_7&=12\cdot 13+13=13^2.
\end{aligned}
$$

*Lemma.* Ja $a_x=p^2$, $p$ – pirmskaitlis, un nākamais pirmskaitlis aiz $p$ ir $q$, tad $a_{x+2(q-p)}=q^2$.

*Pierādījums.* Ja $a_x=p^2$, tad $a_{x+1}=p^2+p=p(p+1)$. Skaitļa $p+1$ pirmreizinātāji ir mazāki par $p$, tāpēc $a_{x+2}=p(p+1)+p=p(p+2)$. Skaitļa $p+2$ pirmreizinātāji ir mazāki par $p$, tāpēc $a_{x+3}=p(p+2)+p=p(p+3)$.

Arī tālāk lielākais pieskaitāmais pirmreizinātājs būs $p$, kamēr mēs iegūsim $a_{x+(q-p)}=p\cdot q$. Tālāk $q-p$ reizes tiks pieskaitīts $q$, kamēr iegūsim $a_{x+2(q-p)}=q^2$.

Lemma pierādīta.

No lemmas izriet: ja $p_1<p_2<\ldots<p_k$ ir augoša visu pirmskaitļu virkne (sākot ar kaut kādu $p_1$), un $a_x=p_1^2$, tad $a_{x+2(p_2-p_1)}=p_2^2$, utt.,

$$
a_{x+2(p_k-p_1)}=p_k^2.
$$

Tā kā $a_3=11^2$, $a_{1999}=a_{3+2(1009-11)}$ un gan $11$, gan $1009$ ir pirmskaitļi, iegūstam $a_{1999}=1009^2$.
