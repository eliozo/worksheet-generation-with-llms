# <lo-sample/> LV.VOL.1993.9.1

Vienādmalu trijstūra $ABC$ iekšpusē atrodas punkts $O$. Pierādīt, ka eksistē trijstūris, kura malas vienādas ar $OA$, $OB$ un $OC$.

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

Pagarinām $BO$ līdz krustpunktam $M$ ar $AC$ (skat. 43.2. zīm.).

![](LV.VOL.1993.9.1A.png){ width=150px }

43.2. zīm.

Varam uzskatīt, ka $AM \ge MC$. Acīmredzami $BO < BM < BC = AC < AO + CO$. Līdzīgi pierāda, ka $AO < BO + CO$ un $CO < AO + OB$. Tātad nogriežņu $AO$, $BO$ un $CO$ garumi apmierina trijstūra nevienādību, un no šiem nogriežņiem var izveidot trijstūri.


# <lo-sample/> LV.VOL.1993.9.2

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
xy=x+y,\\
x^2+y^2=1.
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

Apzīmējam $xy = x + y = a$ un pierakstām otro vienādojumu kā
$$(x + y)^2 - 2xy = 1,$$
no kurienes
$$a^2 - 2a - 1 = 0,\ \text{un } a = 1 \pm \sqrt{2}.$$
Ja $a = 1 - \sqrt{2}$ iegūstam atbildes
$$x = \frac{1 - \sqrt{2}}{2} \pm \frac{1}{2}\sqrt{2\sqrt{2} - 1},\quad y = \frac{1 - \sqrt{2}}{2} \mp \frac{1}{2}\sqrt{2\sqrt{2} - 1},$$
pretējā gadījumā atrisinājumu nav.


# <lo-sample/> LV.VOL.1993.9.3

Sešstūris $ABCDEF$ ievilkts riņķī, kura diametri ir $AD$, $BE$ un $CF$. Pierādīt, ka sešstūra $ABCDEF$ laukums divas reizes lielāks par trijstūra $ACE$ laukumu.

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

Skat. zīm. 43.3.

![](LV.VOL.1993.9.3A.png){ width=250px }

43.3. zīm.

Tā kā trijstūriem $ACO$ un $ADO$ ir vienādi pamati $AO$ un $DO$ un kopīgs augstums pret tiem, tad $S_{ACO}=S_{DCO}$. Līdzīgi pierāda, ka $S_{COE}=S_{FEO}$ un $S_{AOE}=S_{DOE}$.

Saskaitot šīs vienādības, iegūstam, ka $S_{ACE}=S_{FCDE}$. Tā kā četrstūri $FCDE$ un $CFAB$ ir simetriski attiecībā pret $O$, tad to laukumi ir vienādi, tāpēc $S_{ABCDEF}=2S_{FCDE}=2S_{ACE}$.


# <lo-sample/> LV.VOL.1993.9.4

Ar $[x]$ apzīmēsim lielāko veselo skaitli, kas nepārsniedz $x$. Cik no $1$ līdz $1000$ ieskaitot ir tādu veselu skaitļu $n$, kas dalās ar $[\sqrt{n}]$?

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

Visus skaitļus sadalām grupās no $k^2$ līdz $(k+1)^2-1$ (pēdējā grupa ir nepilna). Katrā šādā grupā tieši trim skaitļiem izpildās prasītā īpašība: tie ir skaitļi $k^2$, $k^2+k$ un $k^2+2k$. No šejienes seko, ka prasīto skaitļu daudzums ir $92$.


# <lo-sample/> LV.VOL.1993.9.5

Ilīrijas armijā katra karavīra kods ir tikai viņam piešķirta $6$-ciparu virknīte. Pieļaujama jebkura virknīte, bet katriem diviem kodiem jāatšķiras vienam no otra vismaz divās vietās.

Kāds lielākais karavīru skaits var būt Ilīrijas armijā?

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

Pavisam ir $10^6$ dažādu virkņu. Pierādīsim, ka maksimālais kodu skaits ir $10^5$.

**(A)** Pieņemsim, ka kodu skaits ir lielāks par $10^5$. Aplūkosim kodu pirmos piecus ciparus. Variantu skaits ir $10^5$, tātad no Dirihlē principa seko, ka vismaz diviem kodiem pirmie $5$ cipari sakritīs.

**(B)** $10^5$ kodus var izveidot šādi: ņemam virknes, kurām pirmie $5$ cipari ir patvaļīgi (tādu pavisam ir $10^5$); pēdējo ciparu izvēlamies tā, lai skaitļa ciparu summa dalītos ar $10$. Viegli pārbaudīt, ka divas šādas virknes atšķiras vismaz divās vietās.


# <lo-sample/> LV.VOL.1993.10.1

Dots, ka $a+b=1$. Pierādīt, ka $a^3+b^3\geq \frac{1}{4}$.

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

Apzīmēsim $a=\frac{1}{2}+\alpha$; tad $b=\frac{1}{2}-\alpha$ un
$$
a^3+b^3=\left(\frac{1}{2}+\alpha\right)^3+\left(\frac{1}{2}-\alpha\right)^3=
$$
$$
=\frac{1}{8}+\frac{3}{4}\alpha+\frac{3}{2}\alpha^2+\alpha^3+\frac{1}{8}-\frac{3}{4}\alpha+\frac{3}{2}\alpha^2-\alpha^3=
\frac{1}{4}+3\alpha^2\geq\frac{1}{4}.
$$


# <lo-sample/> LV.VOL.1993.10.2

Izliektā četrstūrī $ABCD$ malu $BC$ un $AD$ viduspunkti ir atbilstoši $M$ un $N$. Diagonāle $AC$ dala $MN$ uz pusēm. Pierādīt, ka trijstūru $ABC$ un $ADC$ laukumi ir vienādi.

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

Tā kā trijstūriem, kuru pamati ir vienādi un atbilstošie augstumi ir vienādi, laukumi ir vienādi, tad $S_{AMO}=S_{ANO}$ un $S_{CMO}=S_{CNO}$ (skat. 43.4. zīm.).

![](LV.VOL.1993.10.2A.png){ width=200px }

43.4. zīm.

$$
S_{AMC}=S_{AMO}+S_{CMO}=S_{ANO}+S_{CNO}=S_{ANC}.
$$

Tātad $S_{ABC}=2\cdot S_{AMC}=2\cdot S_{ANC}=S_{ADC}$.


# <lo-sample/> LV.VOL.1993.10.3

Atrisināt naturālos skaitļos vienādojumu
$n^2+(n+1)^2=m^4+(m+1)^4$.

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

Atverot iekavas, pārveidojumu ceļā pakāpeniski iegūstam

$$
\begin{aligned}
n^2+n^2+2n+1&=m^4+m^4+4m^3+6m^2+4m+1,\\
2n^2+2n&=2m^4+4m^3+6m^2+4m,\\
n^2+n+1&=m^4+2m^3+3m^2+2m+1,\\
n^2+n+1&=(m^2+m+1)^2.
\end{aligned}
$$

Bet $n^2+n+1$ nevar būt naturāla skaitļa kvadrāts, jo atrodas starp divu viens otram sekojošu naturālu skaitļu kvadrātiem:

$$
n^2<n^2+n+1<(n+1)^2.
$$

Tātad vienādojumam atrisinājuma naturālos skaitļos nav.


# <lo-sample/> LV.VOL.1993.10.4

Šaurleņķa $\triangle ABC$ riņķa līnija, kas konstruēta uz $AC$ kā diametra, krusto augstumu $BB_1$ un tā pagarinājumus punktos $P$ un $Q$, bet riņķa līnija, kas konstruēta uz $AB$ kā diametra, krusto augstumu $CC_1$ un tā pagarinājumus punktos $M$ un $N$. Pierādīt, ka punkti $P$, $Q$, $M$ un $N$ atrodas uz vienas riņķa līnijas.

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

Saskaņā ar teorēmu par ievilktu leņķi, kas balstās uz diametru, riņķa līnijas iet caur augstuma pamatiem, kā parādīts 43.5. zīmējumā.

![](LV.VOL.1993.10.4A.png){ width=250px }

43.5. zīm.

Saskaņā ar teorēmu par hordu nogriežņu reizinājumiem $HP\cdot HQ=HA\cdot HA_1$ (kreisā riņķa līnija) un $HA\cdot HA_1=HM\cdot HN$ (labā riņķa līnija). Tātad $HP\cdot HQ=HM\cdot HN$.

No pēdējās vienādības seko, ka $\frac{HQ}{HM}=\frac{HN}{HP}$, tātad trijstūri $QHM$ un $NHP$ ir līdzīgi (leņķis un tā piemalu proporcionalitāte). Tāpēc $\angle PQM=\angle PNM$, no kurienes seko arī vajadzīgais.


# <lo-sample/> LV.VOL.1993.10.5

Ar $A$ apzīmēsim patvaļīgu $25$-ciparu skaitli. Pierādīt, ka eksistē tāds trīsciparu skaitlis, kura visi cipari dažādi un kura pierakstu nevar iegūt no $A$ pieraksta, izsvītrojot no tā $22$ ciparus.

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

Apzīmēsim ar $a$ to nenulles ciparu, kas pirmo reizi parādās skaitļa $A$ pierakstā vēlāk par visiem pārējiem; skaidrs, ka $a$ ir devītais vai vēl tālāks cipars. Ar $b$ apzīmēsim to no $a$ atšķirīgo ciparu (varbūt arī $0$), kas pirmo reizi $A$ pierakstā pēc jau minētās $a$ parādīšanās parādās vēlāk par visiem citiem; skaidrs, ka $b$ ir astoņpadsmitais vai vēl tālāks cipars. Aiz $b$ skaitļa $A$ pierakstā ir ne vairāk kā $25-18=7$ cipari, tātad vismaz viens no cipariem, kas atšķiras gan no $a$, gan no $b$, tur nav sastopams; apzīmēsim to ar $c$. Skaidrs, ka $\overline{abc}$ ir trīsciparu skaitlis ar vajadzīgo īpašību.


# <lo-sample/> LV.VOL.1993.11.1

Aprēķināt izteiksmes

$$
\frac{1}{2-\cfrac{1}{2-\cfrac{1}{\ddots\ \cfrac{1}{2-\cfrac{1}{2}}}}}\quad (1993\ \text{divnieki})
$$

vērtību, izsakot to kā nesaīsināmu daļu.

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

Ievērosim, ka $\frac{1}{2-\frac{1}{2}}=\frac{1}{1\frac{1}{2}}=\frac{2}{3}$ (divi divnieki);

$$
\frac{1}{2-\frac{1}{2-\frac{1}{2}}}=\frac{1}{2-\frac{2}{3}}=\frac{1}{1\frac{1}{3}}=\frac{3}{4}
$$

(trīs divnieki).

Ar matemātisko indukciju pierādīsim, ka tādas izteiksmes vērtība, kas satur $n$ divniekus, ir $\frac{n}{n+1}$. Bāze jau pārbaudīta. Induktīvās pārejas pareizība seko no vienādības

$$
\frac{1}{2-\frac{k}{k+1}}=\frac{1}{\frac{2k+2-k}{k+1}}=\frac{k+1}{k+2}=\frac{k+1}{(k+1)+1}.
$$

Atliek atzīmēt, ka $n$ un $n+1$ ir savstarpēji pirmskaitļi (ja tie abi dalītos ar kādu $d$, tad ar $d$ būtu jādalās arī starpībai $(n+1)-n=1$, bet $1$ no naturāliem skaitļiem dalās tikai ar $1$).

Tātad uzdevuma atbilde ir $\frac{1993}{1994}$.


# <lo-sample/> LV.VOL.1993.11.2

Pierādīt, ka šaurleņķa trijstūrī divu malu reizinājums lielāks par ievilktās un apvilktās riņķa līniju diametru reizinājumu.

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

Apzīmēsim trijstūra malu garumus ar $a$, $b$, $c$, laukumu ar $S$, pusperimetru ar $p$, ievilktās un apvilktās riņķa līniju rādiusus atbilstoši ar $r$ un $R$.

No pazīstamajām formulām

$$
S=\frac{abc}{4R}=pr,
$$

tātad

$$
\frac{abc}{4R}=pr
$$

un

$$
4Rr=\frac{abc}{p},
$$

jeb

$$(2R)\cdot(2r)=ab\cdot\frac{c}{p}.$$

Ja pierādīsim, ka $\frac{c}{p}<1$, tad no pēdējās vienādības seko, ka $ab>(2R)\cdot(2r)$, bet

$$\frac{c}{p}<1 \Leftrightarrow c<\frac{a+b+c}{2} \Leftrightarrow c<a+b,$$

kas ir taisnība saskaņā ar trijstūra nevienādību.

Kā redzams, nekur netika izmantots nosacījums par to, ka trijstūris ir šaurleņķa.


# <lo-sample/> LV.VOL.1993.11.3

Vai var uzzīmēt plaknē galīgu punktu kopu $S$ tā, lai katra tāda nogriežņa vidusperpendikuls, kura gali ir no kopas $S$, saturētu tieši divus $S$ punktus?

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

Jā, var. Piemēram, $8$ punktu kopa, kas sastāv no kvadrāta virsotnēm un tādu vienādmalu trijstūru virsotnēm, kas konstruēti uz kvadrāta malām kā pamatiem tā iekšpusē (skat. 43.6. zīm.).

![](LV.VOL.1993.11.3A.png){ width=200px }

43.6. zīm.

Vienīgais netriviāli pārbaudāmais gadījums – pierādīt, ka $B$ un $C$ atrodas uz $AD$ vidusperpendikula (un vēl $7$ gadījumi, kas reducējas uz šo ar pagriešanu vai spoguļattēlošanu). Par $B$ tas ir skaidrs ($AB=DB$, jo abi nogriežņi vienādi ar kvadrāta malu). Lai pierādītu to par $C$, pietiek pierādīt, ka $\angle CAD=60^{\circ}$; tad vienādsānu $\triangle CAD$ (simetrijas pēc) būs regulārs, tāpēc $CD=CA$. Tā kā $\angle CNM=60^{\circ}$, tad $\angle CNA=30^{\circ}$. Tad vienādsānu $\triangle CAN$ iegūstam $\angle CAN=\frac{180^{\circ}-30^{\circ}}{2}=75^{\circ}$. Tāpēc $\angle BAC=90^{\circ}-75^{\circ}=15^{\circ}$. Analogi $\angle DAN=15^{\circ}$. Tāpēc $\angle CAD=90^{\circ}-15^{\circ}-15^{\circ}=60^{\circ}$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.VOL.1993.11.4

Atrast vislielāko pāra skaitli, kuru nevar izsacīt kā divu saliktu nepāra skaitļu summu.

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

Tāds skaitlis ir $38$.

**(A)** Vienādības

$$
38=\underline{37}+\underline{1}=35+\underline{3}=33+\underline{5}=\underline{31}+\underline{7}=\underline{29}+9=27+\underline{11}=25+\underline{13}=\underline{23}+15=21+\underline{17}=\underline{19}+\underline{19}
$$

(katrā pārī pasvītroti saskaitāmie, kas nav salikti skaitļi) parāda, ka $38$ nevar izsacīt kā divu nepāra saliktu skaitļu summu.

**(B)** Ja $2n>38$, apskatām vienādības

$$
\begin{aligned}
2n&=(2n-15)+15,\\
2n&=(2n-25)+25,\\
2n&=(2n-35)+35.
\end{aligned}
$$

Saskaitāmie $15$, $25$, $35$ ir salikti nepāra skaitļi; saskaitāmie $(2n-15)$, $(2n-25)$, $(2n-35)$ ir nepāra skaitļi, kas lielāki par $3$. Šķirojot gadījumus atkarībā no tā, kādu atlikumu dod $n$, dalot ar $3$, iegūstam, ka vismaz viens no skaitļiem $(2n-15)$, $(2n-25)$, $(2n-35)$ dalās ar $3$. Tiešām:

$$
2\cdot 3k-15 \text{ dalās ar } 3;
$$

$$
2\cdot(3k+1)-35=6k-33 \text{ dalās ar } 3;
$$

$$
2\cdot(3k+2)-25=6k-21 \text{ dalās ar } 3.
$$

Atbilstošā vienādība arī norāda, ka atbilstošo skaitli $2n$ var izsacīt kā divu saliktu nepāra skaitļu summu.


# <lo-sample/> LV.VOL.1993.11.5

Pēc parlamenta ievēlēšanas izveidoja $12$ frakcijas (katrs deputāts ietilpa tieši vienā frakcijā). Pēc pirmās plenārsēdes deputātu uzskati mainījās, un viņi apvienojās $16$ jaunās frakcijās (katrs deputāts joprojām ietilpa tieši vienā frakcijā). Pierādīt, ka vismaz $5$ deputāti tagad atrodas mazākās frakcijās nekā uzreiz pēc parlamenta ievēlēšanas.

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

Ja deputāts ietilpst frakcijā, kurā pavisam ir $x$ dalībnieki, teiksim, ka viņam ir svars $\frac{1}{x}$. Pieņemsim, ka deputātu svari pirmajā sadalījumā bija $a_1,a_2,\ldots,a_n$, bet otrajā — atbilstoši $b_1,b_2,\ldots,b_n$. Mums jāpierāda, ka vismaz pieciem dažādiem indeksiem $i$ pastāv nevienādība

$$
b_i>a_i.
$$

Skaidrs, ka visu svaru summa pirmajā sadalījumā ir $12$, bet otrajā tā ir $16$, un neviena deputāta svars nav lielāks par $1$. Ja tikai četru (vai mazāk) deputātu svari ir palielinājušies, tad kopējā palielināšanās notikusi par lielumu, kas mazāks par $4$ (jo deputāta svars palielinās no pozitīva skaitļa līdz skaitlim, kas nepārsniedz $1$), un kopējā summa nevar pieaugt no $12$ līdz $16$.


# <lo-sample/> LV.VOL.1993.12.1

Riņķī ar rādiusu $R$ novilktas divas savstarpēji perpendikulāras hordas. Divos to veidotajos krustleņķos ievilkts pa riņķa līnijai, kas iekšēji pieskaras arī sākotnējai riņķa līnijai. Pierādīt, ka to rādiusu summa nepārsniedz lielumu $2(\sqrt{2}-1)R$.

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

![](LV.VOL.1993.12.1A.png){ width=150px }

43.7. zīm.

Apzīmēsim abu ievilkto riņķa līniju rādiusus ar $a$ un $b$, centrus ar $O_a$ un $O_b$, lielā riņķa centru ar $O$, abu hordu krustpunktu ar $S$. Aplūkosim trijstūri $O_aO_bO$. Skaidrs, ka

$$
OO_b=R-b,\quad OO_a=R-a,\quad O_aO_b=O_aS+SO_b=a\sqrt{2}+b\sqrt{2}.
$$

No trijstūru nevienādības trijstūrim $O_aO_bO$ seko, ka

$$
(R-a)+(R-b)>(a+b)\sqrt{2},
$$

jeb

$$
2R>(a+b)(\sqrt{2}+1);
$$

tātad

$$
a+b<\frac{2R}{\sqrt{2}+1}=2R(\sqrt{2}-1).
$$

Ja trijstūris $O_aO_bO$ deģenerējas par nogriezni, nevienādības vietā pastāv vienādība.


# <lo-sample/> LV.VOL.1993.12.2

Izsacīt izteiksmi $a^4+b^4+c^4+d^4-4abcd$ kā tādu izteiksmju kvadrātu summu, kurās ar lielumiem $a$, $b$, $c$, $d$ veiktas tikai reizināšanas, saskaitīšanas un atņemšanas operācijas.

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

Der, piemēram, vienādība

$$
a^4+b^4+c^4+d^4-4abcd=(a^2-b^2)^2+(c^2-d^2)^2+(ab-cd)^2+(ab-cd)^2.
$$


# <lo-sample/> LV.VOL.1993.12.3

Izliektā četrstūrī $ABCD$ zināms, ka $\cos A+\cos B+\cos C+\cos D=0$. Pierādīt, ka $ABCD$ ir vai nu trapece, vai arī riņķī ievilkts četrstūris.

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

Acīmredzot pietiek pierādīt, ka kaut kādu divu no leņķiem $A$, $B$, $C$, $D$ summa ir $180^{\circ}$. Ja tie ir pēc kārtas ņemti četrstūra leņķi, tas ir trapece; ja tie ir pretēji leņķi, četrstūris ir ievilkts riņķa līnijā.

Ievērosim, ka $A+B+C+D=360^{\circ}$; tāpēc

$$
\frac{A+B}{2}=180^{\circ}-\frac{C+D}{2}.
$$

No šejienes iegūstam:

$$
\begin{aligned}
\cos A+\cos B+\cos C+\cos D
&=2\cos\frac{A+B}{2}\cos\frac{A-B}{2}
+2\cos\frac{C+D}{2}\cos\frac{C-D}{2}\\
&=2\cos\frac{A+B}{2}\left[\cos\frac{A-B}{2}-\cos\frac{C-D}{2}\right]=0.
\end{aligned}
$$

Ja $\cos\frac{A+B}{2}=0$, tad iegūstam $A+B=180^{\circ}$.

Ja

$$
\cos\frac{A-B}{2}-\cos\frac{C-D}{2}=0,
$$

tad iegūstam

$$
-2\sin\frac{A-B+C-D}{4}\sin\frac{A-B-C+D}{4}=0.
$$

Ievērosim, ka

$$
\left|\frac{A-B+C-D}{4}\right|<\left|\frac{A+B+C+D}{4}\right|=90^{\circ}.
$$

Tāpēc, ja $\sin\frac{A-B+C-D}{4}=0$, tad $A-B+C-D=0^{\circ}$ un $A+C=B+D=180^{\circ}$, kas arī bija jāpierāda. Līdzīgi aplūko gadījumu, kad $\sin\frac{A-B-C+D}{4}=0$.


# <lo-sample/> LV.VOL.1993.12.4

Daudzskaldnim, kas attēlots 43.1. zīmējumā, diagonāles $AC$, $BD$ un $MN$ pa pāriem savstarpēji perpendikulāras un krustojas vienā punktā.

![](LV.VOL.1993.12.4.png){ width=250px }

43.1. zīm.

Pierādīt, ka

$$
[AMD]^2+[BMC]^2+[DNC]^2+[ANB]^2=[AMB]^2+[DMC]^2+[AND]^2+[BNC]^2,
$$

kur $[F]$ apzīmē figūras $F$ laukumu.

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

Figūras $F$ laukumu apzīmēsim ar $[F]$.

*Lemma.* Ja trijstūra piramīdā $SABC$ pastāv sakarības $SA\perp SB$, $SA\perp SC$ un $SB\perp SC$, tad $[ABC]^2=[SAB]^2+[SAC]^2+[SBC]^2$ (skat. 43.8. zīm.).

![](LV.VOL.1993.12.4A.png){ width=250px }

43.8. zīm.

Novelkam $SH \perp AC$. Pēc triju perpendikulu teorēmas arī $BH \perp AC$.

Apzīmēsim $SA = a$, $SB = b$, $SC = c$. Tā kā $\frac{ac}{2} = [ASC]$, tad

$$
SH = \frac{ac}{\sqrt{a^2 + c^2}}.
$$

Apzīmēsim $\angle BHS = \varphi$. Iegūstam

$$
\operatorname{tg}\varphi = \frac{b\sqrt{a^2 + c^2}}{ac}.
$$

$$
\cos\varphi = \frac{1}{\sqrt{1 + \operatorname{tg}^2\varphi}} = \frac{ac}{\sqrt{a^2c^2 + a^2b^2 + b^2c^2}}.
$$

Tāpēc

$$
[ABC] = \frac{[ASC]}{\cos\varphi} = \frac{ac}{2} \cdot \frac{\sqrt{a^2c^2 + a^2b^2 + b^2c^2}}{ac} =
$$

$$
= \sqrt{\left(\frac{ac}{2}\right)^2 + \left(\frac{ab}{2}\right)^2 + \left(\frac{bc}{2}\right)^2} = \sqrt{[ASC]^2 + [ASB]^2 + [BSC]^2}.
$$

Lemma pierādīta.

Aplūkosim zīmējumu 43.9.

![](LV.VOL.1993.12.4B.png){ width=250px }

43.9. zīm.

Tagad viegli pierādīt, ka

$$
[AMD]^2 + [BMC]^2 + [DNC]^2 + [ANB]^2 = [AMB]^2 + [DMC]^2 + [AND]^2 + [BNC]^2.
$$

Tiešām, izmantojot lemmu un izsakot visu astoņu skaldņu laukumu kvadrātus ar to taisnleņķa trijstūru laukumu kvadrātiem, kuru taisnā leņķa virsotne ir $S$, iegūstam, ka abās vienādības pusēs ir visu $12$ šo taisnleņķa trijstūru laukumu kvadrātu summa.


# <lo-sample/> LV.VOL.1993.12.5

Rindā izrakstīti $64$ naturāli skaitļi; starp tiem ir tikai $6$ dažādi. Pierādīt, ka var atrast dažus pēc kārtas izrakstītus skaitļus (varbūt vienu pašu) tā, lai to reizinājums būtu naturāla skaitļa kvadrāts.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka dotie skaitļi ir sakārtoti virknē

$$
s_1, s_2, s_3, \ldots, s_{63}, s_{64},
$$

un to dažādās vērtības ir $a, b, c, d, e, f$.

Katram $n$ no $1$ līdz $64$ apskatīsim reizinājumu $s_1s_2 \cdot \ldots \cdot s_n$ un piekārtosim tam sešu burtu virknīti, kas sastāv no burtiem $p$ un $n$.

Pirmais burts norāda, vai šajā reizinājumā $a$ ir ar pāra vai nepāra kāpinātāju; otrais burts – vai $b$ tajā ir ar pāra vai nepāra kāpinātāju, utt.

Pavisam iespējamas $64$ burtu $p$ un $n$ virknes garumā $6$. Aplūkosim divus gadījumus.

**(A)** Kāda no piekārtotajām virknītēm ir $pppppp$. Tad atbilstošais reizinājums ir kvadrāts.

**(B)** Virknītes $pppppp$ starp piekārtotajām nav. Tad divas piekārtotās virknītes ir vienādas. Ja tās piekārtotas reizinājumiem $s_1s_2 \cdot \ldots \cdot s_k$ un $s_1s_2 \cdot \ldots \cdot s_t$ ($k<t$), tad reizinājums $s_{k+1}s_{k+2} \cdot \ldots \cdot s_t$ katru no reizinātājiem $a, b, c, d, e, f$ satur ar pāra kāpinātāju, tātad ir naturāla skaitļa kvadrāts.


# <lo-sample/> LV.TST.1993.9_12.1

Šaurleņķa trijstūrī $ABC$ zināms, ka $AC>AB>BC$. Uz malām $AB$ un $AC$ atlikti atbilstoši punkti $D$ un $E$ tā, ka $BD=CE=BC$. Pierādīt, ka ap $\triangle ADE$ apvilktās riņķa līnijas rādiuss vienāds ar attālumu starp $\triangle ABC$ apvilktās un ievilktās riņķa līniju centriem.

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

*Lemma.* Ievilktā riņķa līnija, pieskaroties trijstūra malām, sadala tās nogriežņos ar garumiem $\frac{a+b-c}{2}$, $\frac{a-b+c}{2}$, $\frac{c+b-a}{2}$ (skat. 43.10. zīm.).

![](LV.TST.1993.9_12.1A.png){ width=200px }

43.10. zīm.

Pierādījums iegūstams, atrisinot vienādojumu sistēmu

$$
\begin{cases}
x+y=c,\\
x+z=a,\\
y+z=b.
\end{cases}
$$

Ar $O$ apzīmēsim ap $\triangle ABC$ apvilktās riņķa līnijas centru, ar $I$ – tajā ievilktās riņķa līnijas centru (skat. 43.11. zīm.).

![](LV.TST.1993.9_12.1B.png){ width=200px }

43.11. zīm.

Novilksim riņķa līniju ar centru $I$ un rādiusu $IO$. Novelkam tajā hordas $OR \parallel AB$ un $OT \parallel AC$. Ja pierādīsim, ka $\triangle EDA = \triangle RTO$, vajadzīgais būs pierādīts.

Apzīmējam $OR$ viduspunktu ar $V$, $AB$ viduspunktu ar $G$, ievilktās riņķa līnijas pieskaršanās punktu malai $AB$ ar $H$. Tad $OG \perp AB$, $OG \perp OR$, $IH \perp AB$, $IV \perp OR$, $AH=\frac{c+b-a}{2}$, $GH=\frac{c+b-a}{2}-\frac{c}{2}=\frac{b-a}{2}$, $OR=2OV=2GH=b-a=AE$.

Līdzīgi pierāda, ka $OT=AD$. Tā kā $\angle TOR=\angle DAE$ kā leņķi ar savstarpēji paralēlām malām, tad vajadzīgā trijstūru vienādība pierādīta.


# <lo-sample/> LV.TST.1993.9_12.2

Dots naturāls skaitlis $a>2$. Pierādīt, ka eksistē tikai galīgs skaits tādu naturālu $n$, ka $a^n-1$ dalās ar $2^n$.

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

Ja $a$ ir pāra skaitlis, tad $a^n-1$ ir nepāra skaitlis, tāpēc tas nedalās ar $2^n$. Tālāk pieņemsim, ka $a$ ir nepāra skaitlis.

Izsacīsim $n=2^k\cdot t$, kur $t$ – nepāra skaitlis. Tad

$$
a^n-1=a^{2^k t}-1=\left(a^{2^k}-1\right)\cdot\left(\left(a^{2^k}\right)^{t-1}+\left(a^{2^k}\right)^{t-2}+\cdots+a^{2^k}+1\right).
$$

Otrajā iekavā ir $t$ nepāra saskaitāmo, tātad tās vērtība ir nepāra skaitlis. Tātad $a^n-1$ dalās ar kādu divnieka pakāpi tad un tikai tad, ja ar šo divnieka pakāpi dalās $a^{2^k}-1$.

Tālāk atzīmēsim, ka

$$
a^{2^k}-1=(a-1)(a+1)(a^2+1)(a^4+1)\cdots\left(a^{2^{k-1}}+1\right).
$$

Tā kā nepāra skaitļa kvadrāts, dalot ar $4$, dod atlikumā $1$, tad $a^{2^l}+1$ ($1\le l\le k-1$) dalās ar $2$, bet nedalās ar $4$. Tātad, ja $k=0$, tad $a^n-1$ dalās ar tādu divnieka pakāpi, ar kādu dalās $a-1$; ja $k>0$, tad $a^n-1$ dalās ar tādu divnieka pakāpi, ar kādu dalās $a^2-1$, un vēl ar $2^{k-1}$.

Tagad aplūkosim atsevišķi pāra un nepāra skaitļus $n$.

**(A)** Ja $n$ – nepāra skaitlis, tad $k=0$. Tad, saskaņā ar minēto, $a^n-1$ dalās ar tādu divnieka pakāpi, ar kādu dalās $a-1$; to ir tikai galīgs skaits. Tātad tādu $n$, ka $a^n-1$ dalās ar $2^n$, ir tikai galīgs skaits.

**(B)** Ja $n$ – pāra skaitlis, tad, saskaņā ar minēto, lai $a^n-1$ dalītos ar $2^n$, jābūt $\operatorname{ord}_2(a^2-1)+k-1\ge n$; $\operatorname{ord}_2(a^2-1)$ ir konstante $c$ un $k\le \log_2 n$. Tātad jābūt

$$c+\log_2 n\ge n.$$

Skaidrs, ka šāda nevienādība izpildās tikai galīgam skaitam $n$ vērtību.


# <lo-sample/> LV.TST.1993.9_12.3

Skaitļu virkni $x_0,x_1,\ldots$ definē ar nosacījumiem

$$x_0=1993,\quad x_n=-\frac{1993}{n}(x_0+x_1+\cdots+x_{n-1}),\ \text{ja } n=1,2,\ldots .$$

Aprēķināt izteiksmes $2^0\cdot x_0+2^1\cdot x_1+\cdots+2^{1993}\cdot x_{1993}$ vērtību.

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

Ja $n\ge 2$, no dotās formulas iegūstam vienādības

$$
\begin{aligned}
n x_n&=-1993(x_0+x_1+\cdots+x_{n-1})\ \text{un}\\
(n-1)x_{n-1}&=-1993(x_0+x_1+\cdots+x_{n-2}).
\end{aligned}
$$

Atņemot no pirmās vienādības otro un pārveidojot, iegūstam

$$n x_n-(n-1)x_{n-1}=-1993x_{n-1}\quad\Rightarrow\quad x_n=-\frac{1993-(n-1)}{n}x_{n-1}.$$

Viegli pārbaudīt, ka šī formula pareiza arī pie $n=1$. Tādēļ

$$
x_n=-\frac{1993-(n-1)}{n}x_{n-1}
=\frac{1993-(n-1)}{n}\cdot\frac{1993-(n-2)}{n-1}\cdot x_{n-2}=\cdots=
$$

$$
=(-1)^n\frac{1993\cdot1992\cdots(1993-(n-1))}{1\cdot2\cdots n}x_0
=(-1)^n\cdot C_{1993}^n\cdot1993.
$$

Tāpēc prasītā summa ir

$$
2^0\cdot1993-2^1\cdot C_{1993}^1\cdot1993+2^2\cdot C_{1993}^2\cdot1993-\cdots+(-1)^{1993}\cdot2^{1993}\cdot C_{1993}^{1993}\cdot1993=
$$

$$
1993\cdot(1-2)^{1993}=-1993.
$$

Izmantota Ņūtona binoma formula.


# <lo-sample/> LV.TST.1993.9_12.4

Turnīrā piedalās $n$ komandas, $n\geq 2$. Katra spēlē ar katru tieši vienu reizi; neizšķirtu nav. Pierādīt, ka pēc turnīra beigām noteikti pastāv viena no divām iespējām:

**(A)** visas komandas var sanumurēt ar numuriem $1, 2, \ldots, n$ tā, ka pirmā komanda uzvarējusi otro, otrā – trešo, $\ldots$, $(n-1)$-ā uzvarējusi $n$-to, $n$-tā – pirmo,

**(B)** visas komandas var sadalīt divās grupās tā, ka katra pirmās grupas komanda uzvarējusi katru otrās grupas komandu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim atbilstošo orientēto grafu. Pieraksts $A\to B$ nozīmē, ka komanda $A$ uzvarējusi komandu $B$.

Apskatīsim maksimālo ciklu, kāds izveidojas pēc turnīra beigām:

$$K_1\to K_2\to\cdots\to K_m\to K_1.$$

Ja $m=n$, tad izpildās **(A)** punkts.

Pieņemsim, ka $m<n$. Aplūkosim vairākus gadījumus.

**(A)** $m=2$. Skaidrs, ka tā nevar būt.

**(B)** $m=1$ (t.i. ciklu vispār nav). Tātad izpildās tranzitivitāte:

$$\text{ja }(A\to B)\text{ un }(B\to C)\text{, tad }(A\to C).$$

Šajā gadījumā komanda $A$ ar lielāko uzvaru skaitu ir uzvarējusi visas pārējās. Tiešām, ja kāda cita komanda būtu uzvarējusi $A$, tad tai būtu vairāk uzvaru. Tāpēc šī komanda $A$ var veidot vienu grupu, bet pārējās – otru grupu.

**(C)** $m\ge 3$. Apzīmēsim ar $Y$ patvaļīgu komandu, kas atšķiras no $K_1,K_2,\ldots,K_m$.

Skaidrs, ka vai nu $Y$ uzvarējusi pret visām šī cikla komandām, vai arī pret visām tām zaudējusi: pretējā gadījumā atrastos divas tādas blakus komandas ciklā, ka $K_i\to Y\to K_{i+1}$, un ciklu varētu pagarināt.

Tātad visas komandas var sadalīt trīs grupās:

grupa $C$: maksimālā cikla komandas;

grupa $U$: tās komandas, kas uzvarējušas pret visām $C$ komandām;

grupa $Z$: tās komandas, kas zaudējušas pret visām $C$ komandām.

Neviena grupas $Z$ komanda $z$ nevar būt uzvarējusi nevienu grupas $U$ komandu $u$. Pretējā gadījumā ciklu varētu pagarināt, izmantojot virkni $K_1\to z\to u\to K_2$.

Vai nu grupa $U$, vai grupa $Z$ nav tukšas. Pirmajā gadījumā varam ņemt par pirmo grupu $U$ un par otro — pārējos; otrajā gadījumā par pirmo grupu ņemam pārējos un par otro — grupu $Z$.


# <lo-sample/> LV.TST.1993.9_12.5

Funkcija $f(n)$ definēta visām veselām $n$ vērtībām, un tās vērtības ir veseli skaitļi. Zināms arī, ka

**(A)** visiem veseliem $m$ un $n$ pastāv vienādība
$$f(m+n)+f(m-n)=2f(m)\cdot f(n),$$

**(B)** funkcija $f(n)$ ir ierobežota.

Atrast visas šādas funkcijas.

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

Apskatīsim doto vienādību
$$
f(m+n)+f(m-n)=2f(m)f(n). \tag{1}
$$

Ievietojot vienādībā $(1)$ $m=n=0$, iegūstam
$$
2f(0)=2(f(0))^2,
$$
no kurienes vai nu $f(0)=0$, vai $f(0)=1$.

**(A)** Ja $f(0)=0$, ievietojam vienādībā $(1)$ $n=0$; iegūstam $2f(m)=0$, no kurienes $f(m)=0$. Šī funkcija apmierina uzdevuma nosacījumus.

**(B)** Ja $f(0)=1$, ievietojam vienādībā $(1)$ $n=m$. Tad
$$
f(2n)=2(f(n))^2-1.
$$
Ja $|f(n)|>1$, tad, izmantojot iepriekšējo formulu, viegli pierādīt, ka $f(x)$ ir neierobežota. Tāpēc $f(n)\in\{-1;0;1\}$.

Ievietojot vienādībā $(1)$ $m=0$, iegūstam
$$
f(-n)=2f(n)f(0)-f(n)=f(n). \tag{2}
$$

**(C)** Ja $f(1)=1$, tad, ievietojot vienādībā $(1)$ $m=n=1$, iegūstam
$$
f(2)=2(f(1))^2-f(0)=1.
$$
Ievietojot vienādībā $(1)$ $m=2,n=1$, iegūstam
$$
f(3)=2f(2)f(1)-f(1)=1,
$$
utt.; visiem naturāliem $n$ izpildās vienādība $f(n)=1$. No sakarības $(2)$ seko, ka tā izpildās visiem veseliem skaitļiem. Tātad $f(n)=1$ ir otra funkcija, kas apmierina uzdevuma nosacījumus.

**(D)** Ja $f(1)=-1$, tad no $(1)$ seko

$$
\begin{aligned}
m=1,\ n=1 &\Rightarrow f(2)=2\cdot(f(1))^2-f(0)=1,\\
m=2,\ n=1 &\Rightarrow f(3)=2\cdot f(2)\cdot f(1)-f(1)=-1,\\
m=3,\ n=1 &\Rightarrow f(4)=2\cdot f(3)\cdot f(1)-f(2)=1,\quad \text{utt.}
\end{aligned}
$$

Ar matemātisko indukciju pierādām, ka $f(n)=(-1)^n$; pārbaude parāda, ka arī šī funkcija apmierina uzdevuma nosacījumus.

**(E)** Ja $f(1)=0$, ar līdzīgām metodēm šajā gadījumā iegūstam funkciju

$$
f(n)=
\begin{cases}
0, & \text{ja } n=2k+1,\\
1, & \text{ja } n=4m,\\
-1, & \text{ja } n=4m+2.
\end{cases}
$$

Pārbaude parāda, ka arī šī funkcija apmierina uzdevuma nosacījumus. Tātad atrastas visas šādas funkcijas.
