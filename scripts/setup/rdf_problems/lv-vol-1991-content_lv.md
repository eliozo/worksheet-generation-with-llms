# <lo-sample/> LV.VOL.1991.9.1

Naturālu skaitli pareizināja ar tā ciparu summu. Vai rezultāts var būt $1000\ldots0010000\ldots01$?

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

Nē, tā nevar būt. Norādītais skaitlis $A$ dalās ar $3$, bet nedalās ar $9$. Ja sākotnējais skaitlis dalās ar $3$, tad tā ciparu summa dalās ar $3$, un reizinājums dalās ar $9$. Ja sākotnējais skaitlis nedalās ar $3$, tad tā ciparu summa arī nedalās ar $3$, un reizinājums nedalās ar $3$. Redzam, ka nevienā gadījumā nevaram iegūt skaitli $A$.


# <lo-sample/> LV.VOL.1991.9.2

Kvadrātiska tabula sastāv no $10 \times 10$ rūtiņām. Tās rūtiņās ierakstīti naturāli skaitļi no $1$ līdz $100$ (katrā rūtiņā – cits skaitlis). Zināms, ka katrā rindā no kreisās uz labo pusi ierakstītie skaitļi veido augošu aritmētisku progresiju, un katrā kolonnā no apakšas uz augšu ierakstītie skaitļi arī veido augošu aritmētisku progresiju. Atrast visas tabulas ar šādām īpašībām un pierādīt, ka citu nav.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Rūtiņu, kas atrodas $n$-tajā kolonnā (no kreisās puses) un $m$-tajā rindiņā (no apakšas), apzīmēsim $(n,m)$. Tad rūtiņā $(1,1)$ ierakstīts vieninieks, jo ne uz leju, ne pa kreisi no tā nevar atrasties neviens skaitlis. Līdzīgu iemeslu dēļ skaitlis $2$ ierakstīts rūtiņā $(1,2)$ vai $(2,1)$. Uzskatīsim, ka tas ierakstīts rūtiņā $(2,1)$. Tad pirmā rinda ir noteikta; tajā pēc kārtas ierakstīti skaitļi no $1$ līdz $10$.

Analoģiski spriežot, skaitlis $11$ ierakstīts rūtiņā $(1,2)$. Tas nosaka pirmās kolonnas skaitļus: $1, 11, 21, 31, \ldots, 91$. Tā kā rūtiņā $(10,10)$ jābūt skaitlim $100$, tad noteikta ir $10$-tā rindiņa (sākas ar $91$ un beidzas ar $100$) un $10$-tā kolonna (sākas ar $10$ un beidzas ar $100$). Tagad visām rindām un visām kolonnām ir zināmi pirmie un pēdējie elementi; tātad noteikti ir visi to elementi. Rūtiņā $(n,m)$ ir jāieraksta skaitlis $n+10\cdot(m-1)$.

Ja skaitli $2$ ierakstām rūtiņā $(1,2)$, tad iegūstam otru simetrisku tabulu: rūtiņā $(n,m)$ būs ierakstīts skaitlis $10\cdot(n-1)+m$.


# <lo-sample/> LV.VOL.1991.9.3

Kvadrātvienādojuma $x^2+px+q=0$ saknes ir $x_1$ un $x_2$. Zināms, ka $\frac{1}{1+x_1}$ un $\frac{1}{1+x_2}$ arī ir šī kvadrātvienādojuma saknes. Atrast $p$ un $q$.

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

Pastāv divas iespējas.

**(A)** $x_1=\frac{1}{1+x_1}$, $x_2=\frac{1}{1+x_2}$.

Tas nozīmē, ka abas saknes apmierina vienādojumu $x=\frac{1}{1+x}$, kas pārveidojas par $x^2+x-1=0$. Tātad $p=1$, $q=-1$.

**(B)** $x_1=\frac{1}{1+x_2}$, $x_2=\frac{1}{1+x_1}$.

Šajā gadījumā iegūstam, ka abas saknes apmierina vienādojumu $x=\frac{1}{1+\frac{1}{1+x}}$, kas pārveidojas par $x^2+x-1=0$, jeb $x=\frac{1}{1+x}$. Taču tas nozīmē, ka $x_2=\frac{1}{1+x_1}=x_1$, bet tā nevar būt, jo vienādojumam $x^2+x-1=0$ abas saknes ir dažādas. Tātad šis gadījums nav iespējams.


# <lo-sample/> LV.VOL.1991.9.4

Trijstūra $ABC$ laukums ir $S_0$. Punkti $M$ un $N$ ir atbilstoši malu $BC$ un $AC$ iekšējie punkti; taisnes nogriežņi $AM$ un $BN$ krustojas punktā $O$. Zināms, ka trijstūru $AOB$, $MON$ un $CMN$ laukumi ir atbilstoši $S_1$, $S_2$ un $S_3$. Pierādīt, ka $S_0 \cdot S_2 = S_1 \cdot S_3$.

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

Trijstūra laukumu apzīmēsim ar $[ABC]$. Pakāpeniski iegūstam (skat. 41.1. zīm.).

![](LV.VOL.1991.9.4A.png){ width=300px }

41.1. zīm.

$$
\begin{aligned}
\frac{[ABC]}{[MNC]}&=\frac{[ABC]\cdot[BNC]}{[BNC]\cdot[MNC]}=\frac{AC}{NC}\cdot\frac{BC}{MC}=\frac{[AOC]}{[NOC]}\cdot\frac{[BOC]}{[MOC]}=\\
&=\frac{[AOC]}{[MOC]}\cdot\frac{[BOC]}{[NOC]}=\frac{AO}{OM}\cdot\frac{BO}{ON}=\frac{[AOB]}{[OMB]}\cdot\frac{[OMB]}{[MON]}=\frac{[AOB]}{[MON]}.
\end{aligned}
$$

Tātad $\frac{S_0}{S_3}=\frac{S_1}{S_2}$, no kurienes seko prasītais.


# <lo-sample/> LV.VOL.1991.9.5

Uz šaha galdiņa ar izmēriem $8 \times 8$ rūtiņas $15$ rūtiņās novietots pa figūriņai. Katrā rindā un katrā kolonnā atrodas vismaz viena figūriņa. Pierādīt, ka vienu no figūriņām var noņemt no galdiņa tā, ka joprojām katrā rindiņā un katrā kolonnā atrodas vismaz viena figūriņa.

Vai uzdevuma apgalvojums paliek spēkā, ja sākumā izvietotas tikai $14$ figūriņas?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No dotajām figūrām izvēlamies $8$, pa vienai katrā kolonnā. Ja tās visas atrodas vienā rindiņā, tad kādu no tām aizvietojam ar citu, kas atrodas tajā pašā kolonnā. Rezultātā šīs figūras “nosedz” visas kolonnas un vismaz $2$ rindiņas. Katrā nenosegtajā rindiņā izvēlamies pa vienai figūrai. Kopā iznāk ne vairāk par $14$ figūrām. Jebkuru no neizmantotajām figūrām var izmest.

Ja uz galdiņa izvietotas tikai $14$ figūras, uzdevuma apgalvojums nepaliek spēkā. Piemēram, ja tās izvietotas, kā parādīts 41.2. zīmējumā.

![](LV.VOL.1991.9.5A.png){ width=150px }

41.2. zīm.


# <lo-sample/> LV.VOL.1991.10.1

Kuram no vienādojumiem $\cos x=\cos 3x$ un $\cos x=\cos 5x$ intervālā $[0,2\pi)$ ir vairāk atrisinājumu?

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

Pārveidojam pirmo vienādojumu formā $2\sin x\cdot \sin 2x=0$ un otro -- $2\sin 2x\cdot \sin 3x=0$.

Pirmajam vienādojumam intervālā $[0,2\pi)$ ir $4$ saknes, bet otrajam vienādojumam šajā intervālā ir $8$ saknes. Tātad vairāk atrisinājumu ir vienādojumam $\cos x=\cos 5x$.


# <lo-sample/> LV.VOL.1991.10.2

Skaitlis $n$ satur vismaz $3$ ciparus, beidzas ar ciparu $5$ un ir kāda naturāla skaitļa kvadrāts. Pierādīt, ka skaitļa $n$ trešais cipars no beigām ir pāra cipars.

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

No dotā $n=(10m+5)^2=100(m^2+m)+25$. Skaitļa $n$ trešais no beigām cipars ir skaitļa $(m^2+m)$ pēdējais cipars. Tā kā $(m^2+m)$ ir pāra skaitlis, tad tā pēdējais cipars ir pāra skaitlis.


# <lo-sample/> LV.VOL.1991.10.3

Dots pusriņķis ar centru $O$ un diametru $AB$. Uz rādiusa $OA$ izvēlēts punkts $S$, kas atšķiras gan no $O$, gan no $A$. No $S$ vienādos leņķos pret diametru $AB$ novilkti stari, kas krusto pusriņķa līniju punktos $K$ un $L$. Punktā $K$ pret staru $SK$ novilkts perpendikuls, kas otrreiz krusto pusriņķa līniju punktā $N$. Zināms, ka $N$ nesakrīt ar $L$. Pierādīt, ka $NL \parallel AB$.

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

Turpinām nogriezni $KS$ līdz krustpunktam $M$ ar riņķa līniju (skat. 40.3. zīm.).

![](LV.VOL.1991.10.3A.png){ width=250px }

40.3. zīm.

$\angle ASK=\angle OSL$ (no dotā) un $\angle ASK=\angle MSO$ (krustleņķi). Tāpēc $\angle OSL=\angle OSM$ un $M$ un $L$ ir simetriski punkti attiecībā pret diametru $AB$.

Tā kā $\angle MKN$ ir taisns, tad arī $\angle MLN$ ir taisns. Tātad $LN\perp LM$ un $AB\perp LM$. No tā seko, ka $LN\parallel AB$.


# <lo-sample/> LV.VOL.1991.10.4

Pierādīt, ka no jebkura vienādsānu trijstūra ar laukumu $S$ var izgriezt trīs vienādus trijstūrus, katram no kuriem laukums pārsniedz $\frac{S}{4}$. Šķirojiet divus gadījumus:

**(A)** dotā trijstūra virsotnes leņķis lielāks par $60^{\circ}$,

**(B)** dotā trijstūra virsotnes leņķis nav lielāks par $60^{\circ}$.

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

Konstrukcijas parādītas 41.4. zīmējumā.

![](LV.VOL.1991.10.4A.png){ width=400px }

41.4. zīm.


# <lo-sample/> LV.VOL.1991.10.5

Doti $n^2+n$ “stūrīši”; katrs no tiem izveidots no diviem metāliskiem stienīšiem ar garumu $1$, salodējot tos ar galiem kopā taisnā leņķī. No šiem stūrīšiem salikts kvadrātisks režģis, kas sastāv no $n^2$ rūtiņām. Pierādīt, ka tādu stūrīšu skaits, kuru malas vērstas no stūrīša virsotnes uz augšu un pa labi, ir tikpat, cik tādu stūrīšu skaits, kuru malas vērstas no stūrīša virsotnes uz leju un pa kreisi.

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

Sanumurēsim visus iegūtā režģa stienīšus, kā parādīts 41.5. zīmējumā $(n=4)$.

![](LV.VOL.1991.10.5A.png){ width=200px }

41.5. zīm.

Viegli pārbaudīt, ka visu numuru summa ir $0$. Sauksim par stūrīša svaru tā malu numuru summu. Stūrīši iedalās $4$ tipos. Katra tipa stūrīšiem ir fiksēts svars. Tas parādīts tabulā.

| Stūrīša tips | $\llcorner$ | $\urcorner$ | $\ulcorner$ | $\lrcorner$ |
|---|---|---|---|---|
| Stūrīšu skaits | $a$ | $b$ | $c$ | $d$ |
| Stūrīša svars | $1$ | $-1$ | $0$ | $0$ |

Visu stūrīšu kopējais svars ir $0$; tātad $a \cdot 1 + b \cdot (-1) + c \cdot 0 + d \cdot 0 = 0$. No kurienes seko vajadzīgais: $a=b$.


# <lo-sample/> LV.VOL.1991.11.1

Dots polinoms $P(x)$; polinoms $F(x)$ ir $P(x)$ atvasinājums. Vai var gadīties tā, ka $P(x)F(x)=x^{100}+19x^3+91$?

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

Nē, nevar. Ja polinoma $P(x)$ pakāpe ir $n$, tad atvasinājuma $F(x)$ pakāpe ir $n-1$ un to reizinājuma pakāpe ir $2n-1$, bet $100$ ir pāra skaitlis.


# <lo-sample/> LV.VOL.1991.11.2

Dots, ka $\cos x+\cos 2x+\cos 3x=3$. Aprēķināt $\sin x+\sin 2x+\sin 3x$.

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

Tā kā $\cos x \le 1$, tad dotā vienādība iespējama tikai, ja

$$\cos x=\cos 2x=\cos 3x=1.$$

Tad $\sin x=\sin 2x=\sin 3x=0$, un meklējamā summa ir vienāda ar $0$.


# <lo-sample/> LV.VOL.1991.11.3

Katrā no kuba virsotnēm sēdēja pa mušai. Tās visas reizē pacēlās gaisā un no jauna nosēdās pa vienai katrā virsotnē (varbūt citā kārtībā nekā no sākuma). Pierādīt, ka var atrast tādas trīs mušas, kas pirms lidojuma un pēc tā atradās divu vienādu trijstūru virsotnēs.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā, izmantojot pagriezienus, kubu var savienot pašu ar sevi tā, lai patvaļīga virsotne pārietu par jebkuru citu, tad pierādījumā varam uzskatīt, ka viena muša $A$ palika uz vietas.

Aplūkosim mušu $B$, kas atrodas kuba pretējā virsotnē. Ja tā arī paliek uz vietas, tad varam ņemt mušas $A$, $B$ un jebkuru mušu $C$. Tas seko no tā, ka visi trijstūri, kuriem divas virsotnes ir kuba pretējās virsotnes, bet trešā -- patvaļīga kuba virsotne, ir vienādi.

Ja muša $B$ pārlido uz citu virsotni, tad par trešo mušu ņemam to, kas pārlido uz virsotni $B$ (pirmās divas ir $A$ un $B$).


# <lo-sample/> LV.VOL.1991.11.4

Vienādmalu trijstūra $ABC$ iekšpusē ņemts punkts $O$. No $O$ pret malām $AB$, $BC$, $CA$ novilkti perpendikuli; perpendikulu pamati ir atbilstoši $M$, $N$ un $K$. Pierādīt, ka

$$
\frac{AO}{MK}=\frac{BO}{MN}=\frac{CO}{NK}.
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

Tā kā $\angle AMO=\angle AKO=90^\circ$, tad ap četrstūri $AMOK$ var apvilkt riņķa līniju ar diametru $AO$ (skat. 41.6. zīm.).

![](LV.VOL.1991.11.4A.png){ width=200px }

41.6. zīm.

Tā kā $\angle MAK=60^{\circ}$, tad $MK=AO\cdot \sin 60^{\circ}$ (pamatojiet to!). Tāpēc $\frac{AO}{MK}=\frac{2}{\sqrt{3}}$.

Līdzīgi $\frac{BO}{MN}=\frac{CO}{NK}=\frac{2}{\sqrt{3}}$.


# <lo-sample/> LV.VOL.1991.11.5

Simts karavīri nostādīti $10$ rindās un $10$ kolonnās. Katrā rindā karavīru augumi neatšķiras vairāk kā par $10$ cm. Pulkvedis lika karavīriem katrā kolonnā pārkārtoties pēc auguma: priekšā – visīsākais, $\ldots$, aizmugurē – visgarākais. Pierādīt, ka arī pēc pārkārtošanās nevienā rindā karavīru augumi neatšķiras vairāk nekā par $10$ cm.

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

Pieņemsim pretējo, ka pēc pārkārtošanās kāds $n$-tās kolonnas karavīrs $n_i$ vairāk nekā par $10$ centimetriem pārsniedz $m$-tās kolonnas karavīru $m_i$. Karavīri tagad kolonnās sakārtoti šādi:

$$
n_1\le n_2\le\cdots\le n_i\cdots\le n_{10}\quad \text{un}\quad m_1\le m_2\le\cdots\le m_i\le\cdots\le m_{10}.
$$

Pirms pārkārtošanās neviens no karavīriem $n_i,\cdots,n_{10}$ nevarēja atrasties vienā rindā ar karavīriem $m_1,\cdots,m_i$, jo visi norādītie $n$-tās kolonnas karavīri vairāk kā par $10\ \mathrm{cm}$ pārsniedz visus norādītos $m$-tās kolonnas karavīrus. Taču šeit norādīti $11$ karavīri, tātad kaut kādi divi atradās vienā rindā. Iegūtā pretruna pierāda prasīto apgalvojumu.


# <lo-sample/> LV.VOL.1991.12.1

Zināms, ka starp skaitļiem $\sin x$, $\cos x$, $\sin y$, $\cos y$ ir tikai divi dažādi. Pierādīt, ka $\cos 4x=\cos 4y$.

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

Ievērojam, ka

$$
\cos 4x-\cos 4y=2(\cos 2x-\cos 2y)\cdot(\cos 2x+\cos 2y).
$$

Viegli pārbaudīt, ka, ja izpildās kaut viena no vienādībām

$$
\cos x=\cos y,\quad \sin x=\sin y,\quad \cos x=\sin y,\quad \cos y=\sin x,
$$

tad dotais reizinājums ir $0$. Tā kā vērtības ir tikai divas, tad atliek vienīgā iespēja

$$
\cos x=\sin x\quad \text{un}\quad \cos y=\sin y.
$$

Vienkārša pārbaude parāda, ka arī šajā gadījumā izpildās vienādība $\cos 4x=\cos 4y$.


# <lo-sample/> LV.VOL.1991.12.2

Trijstūra malu garumi ir $a$, $b$ un $c$, mediānu garumi $m_1$, $m_2$, $m_3$; apvilktā riņķa rādiuss ir $R$. Pierādīt, ka

$$
ab+ac+bc \le 2R(m_1+m_2+m_3).
$$

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim trijstūra laukumu ar $S$, bet augstumus ar $h_a,h_b,h_c$. No formulas $S=\frac{abc}{4R}=\frac{ch_c}{2}$ seko vienādība $ab=2Rh_c$; līdzīgi $ac=2Rh_b$, $bc=2Rh_a$. Iegūstam

$$
ab+ac+bc=2R(h_a+h_b+h_c)\le 2R(m_1+m_2+m_3)
$$

(mediāna ir ne īsāka par atbilstošo augstumu).


# <lo-sample/> LV.VOL.1991.12.3

Atrisināt pozitīvos skaitļos vienādojumu sistēmu

$$
\begin{cases}
x+y^3+z^5=3,\\
x^5+y+z^3=3,\\
x^3+y^5+z=3.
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

Acīmredzot sistēmai ir atrisinājums pozitīvos skaitļos $(1,1,1)$. Pierādīsim, ka cita atrisinājuma pozitīvos skaitļos nav.

Pieņemsim no pretējā, ka tai ir atrisinājums $(x,y,z)$ pozitīvos skaitļos, kas ir atšķirīgs no $(1,1,1)$. Skaidrs, ka kāds no šiem skaitļiem ir lielāks par $1$ un kāds – mazāks par $1$. Tā kā sistēma ir simetriska attiecībā pret mainīgo $x,y,z$ ciklisku samainīšanu, tad varam pieņemt, ka $x>1$.

Apskatīsim vairākus gadījumus (atceroties, ka vai nu $0<y<1$, vai $0<z<1$).

**(A)** $y\ge 1,\quad 0<z<1$.

Tā kā $x^3>x,\quad y^5\ge y^3,\quad z>z^5$, tad 1. un 3. vienādojumi ir pretrunīgi.

Līdzīgas pretrunas iegūst arī pārējos gadījumos.


# <lo-sample/> LV.VOL.1991.12.4

Pilsētai ir daudzstūra forma. Tā ar ielām sadalīta kvartālos – daudzstūros. Visās daudzstūra virsotnēs atrodas laukumi; citu laukumu nav. Katra iela savieno divus laukumus un neiet caur citiem. Katrā ielā ieviesta vienvirziena satiksme. Pie tam izpildās divi nosacījumi:

**(A)** katrā laukumā var gan iebraukt, gan izbraukt no tā,

**(B)** pilsētai var apbraukt apkārt pa tās kontūru.

Pierādīt, ka pilsētā ir tāds kvartāls, kuram var apbraukt pa ielām, kas to ierobežo.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izmantosim matemātisko indukciju pēc kvartālu skaita $n$.

Ja $n=1$, viss ir skaidrs. Pieņemsim, ka apgalvojums jau pierādīts pilsētām, kas satur mazāk nekā $k$ kvartālus, un apskatīsim pilsētu ar $k$ kvartāliem. Šķirosim divus gadījumus.

**(A)** Uz pilsētas kontūra eksistē laukums, no kura var braukt pilsētā iekšā. Sāksim no šī laukuma virzīties pilsētā pa ielām saskaņā ar ieviestajiem virzieniem. Agri vai vēlu notiks viens no diviem: mēs izbrauksim uz kontūra vai arī nonāksim laukumā, kurā jau esam bijuši.

Abos gadījumos būsim ierobežojuši rajonu, kas satur mazāk nekā $k$ kvartālus un kam var apbraukt apkārt pa tā kontūru. Šajā rajonā pēc induktīvā pieņēmuma var atrast vajadzīgo kvartālu.

**(B)** Tāda laukuma uz kontūra nav. Tādā gadījumā sāksim virzīties pilsētā iekšā pretēji norādītajiem virzieniem un izdarīsim tādu pašu spriedumu kā pirmajā gadījumā.


# <lo-sample/> LV.VOL.1991.12.5

Atrisināt naturālos skaitļos vienādojumu

$$
n!+1=(m!-1)^2.
$$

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

Pārbaude parāda, ka $m\ge 3$. Pārveidosim vienādojumu formā

$$
n!=m!(m!-2).
$$

Skaidrs, ka $n>m$. Reizinātājs $m!-2$ nedalās ar $3$. Tātad $n!$ satur pirmreizinātāju $3$ tādā pašā pakāpē kā $m!$. Tas nozīmē, ka $n=m+1$ vai $n=m+2$.

Ja $n=m+1$, iegūstam vienādojumu $3=m!-m$. Tātad $3$ dalās ar $m$, t.i., $m=3$, $n=4$. Pārbaude parāda, ka šis atrisinājums der.

Ja $n=m+2$, iegūstam vienādojumu $m^2+3m+4=m!$. Tātad $4$ dalās ar $m$, t.i., $m=4$, $n=5$. Šīs vērtības neapmierina sākotnējo vienādojumu.


# <lo-sample/> LV.TST.1991.9_10.1

Doti $33$ dažādi naturāli skaitļi; neviens no tiem nepārsniedz $100$. Pierādīt, ka starp tiem var izvēlēties divus tādus, kuru starpība ir $8$, $9$ vai $17$.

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

Sadalīsim visus naturālos skaitļus no $1$ līdz $100$ četrās grupās pa $25$ sekojošiem skaitļiem. Vienā no šīm grupām ir vismaz $9$ dotie skaitļi. Samazināsim visus šīs grupas skaitļus par vienu un to pašu lielumu tā, lai mazākais no dotajiem skaitļiem kļūtu vienāds ar $1$; tad pārējie no $9$ skaitļiem nepārsniedz $25$. Ja kāds no dotajiem skaitļiem ir $9$, tad realizējas starpība $9-1=8$.

Aplūkojam astoņus skaitļu trijniekus, kas satur visus skaitļus no $1$ līdz $25$ (izņemot $9$):

$(1,10,18)$, $(2,11,19)$, $(3,12,20)$, $(4,13,21)$,

$(5,14,22)$, $(6,15,23)$, $(7,16,24)$, $(8,17,25)$.

Kādā no šiem trijniekiem būs divi dotie skaitļi; starpība starp tiem būs $8$, $9$ vai $17$.


# <lo-sample/> LV.TST.1991.9_10.2

Dots, ka $a$, $b$ un $c$ ir pozitīvi skaitļi un $a+b+c=1$. Pierādīt, ka

$$(1+a)(1+b)(1+c)\ge 8(1-a)(1-b)(1-c).$$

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

No vienādības $a+b+c=1$ seko, ka $1+a=(1-b)+(1-c)$. No nevienādības starp skaitļu vidējo aritmētisko un vidējo ģeometrisko iegūstam

$$1+a=(1-b)+(1-c)\ge 2\sqrt{(1-b)(1-c)}.$$

Līdzīgi

$$1+b\ge 2\sqrt{(1-a)(1-c)},$$

$$1+c\ge 2\sqrt{(1-a)(1-b)}.$$

Sareizinot šīs trīs nevienādības, iegūstam prasīto.


# <lo-sample/> LV.TST.1991.9_10.3

Augoša aritmētiskā progresija sastāv no $12$ naturāliem skaitļiem. Tās diference nepārsniedz $1991$. Pierādīt, ka visi progresijas locekļi nevar vienlaicīgi būt pirmskaitļi.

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

Pieņemsim, ka visi progresijas locekļi ir pirmskaitļi. Ja mēs pierādīsim, ka diferencei $d$ jādalās ar $2$, $3$, $5$, $7$, $11$, tad $d\ge 2\cdot 3\cdot 5\cdot 7\cdot 11=2310$, un būs iegūta pretruna.

Apzīmēsim ar $p$ vienu no minētajiem pirmskaitļiem. Pieņemsim pretējo, ka $d$ nedalās ar $p$. Pierādīsim, ka pirmie $p$ progresijas locekļi dod dažādus atlikumus, dalot ar $p$. Tiešām, ja $a_j$ un $a_i$ dotu vienādus atlikumus, dalot ar $p$, tad $a_j-a_i=d(j-i)$ dalās ar $p$. Tā kā $d$ nedalās ar $p$, tad $(j-i)$ dalās ar $p$. Bet tas nav iespējams, jo $|j-i|<p$.

Tā kā dažādo atlikumu skaits ir $p$, tad starp atlikumiem būs arī skaitlis $0$. Tātad vismaz viens progresijas loceklis dalās ar $p$.

Šis loceklis var būt pirmskaitlis tikai, ja vienāds ar $p$. Tā kā $p<12$, tad jāaplūko gadījums, kad $a_1<12$. Tad aplūkosim progresijas locekli ar numuru $(a_1+1)$ (tas ir viens no aplūkojamajiem $12$ progresijas locekļiem). Šis loceklis ir vienāds ar $a_1+a_1\cdot d=a_1(1+d)$, un, tātad, nav pirmskaitlis ($a_1>1, 1+d>1$). Apgalvojums pierādīts.


# <lo-sample/> LV.TST.1991.9_10.4

Uz riņķa līnijas fiksēti punkti $A$, $B$, $C$, $D$ (šādā secībā). Uz riņķa līnijas loka $BC$, kas nesatur punktus $A$ un $D$, izvēlamies patvaļīgu punktu $P$, kas nesakrīt ne ar $B$, ne ar $C$. Apzīmēsim taisnes $BC$ krustpunktus ar $AP$ un $DP$ attiecīgi ar $M$ un $N$. Pierādīt, ka $\frac{BM\cdot NC}{MN}$ vērtība nav atkarīga no tā, kurš punkts $P$ izvēlēts.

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

Konstruēsim riņķa līniju caur $D$, $M$ un $P$; apzīmēsim tās otro krustpunktu ar taisni $BC$ ar $K$ (skat. 41.7. zīm.).

![](LV.TST.1991.9_10.4A.png){ width=250px }

41.7. zīm.

Apzīmēsim $\angle APD=\alpha$. Lielums $\alpha$ nav atkarīgs no punkta $P$ izvēles. No vienādības $\angle BKD=\angle MKD=\angle MPD=\alpha$ seko, ka $\angle BKD$ ir konstants lielums $\alpha$. Tātad punkts $K$ ir fiksēts.

No teorēmas par hordu nogriežņu reizinājumiem seko, ka

$$(BM+MN)\cdot NC=PN\cdot ND=MN\cdot NK=MN\cdot (NC+CK),$$

no kurienes

$$\frac{BM\cdot NC}{MN}=CK=\operatorname{const},$$

ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1991.9_10.5

Kongresa delegātiem jāievēl komisija. Katram delegātam ir $10$ viņam tuvas kandidatūras. Komisija apmierina delegātu, ja tajā ir kaut viens viņam tuvs kandidāts. Izrādījās, ka katrus $6$ delegātus var vienlaicīgi apmierināt, ievēlot kādu no $2$ cilvēkiem sastāvošu komisiju. Pierādīt, ka var ievēlēt $10$ cilvēku komisiju, kas vienlaicīgi apmierina visus delegātus.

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

Pieņemsim, ka $A$ ir patvaļīgs kongresa delegāts; apzīmēsim ar $\{K_1,K_2,\ldots,K_{10}\}$ viņa simpātiju kopu. Ja tā apmierina visus delegātus, tad vajadzīgais pierādīts. Pieņemsim, ka tā neapmierina delegātu $B$, kura simpātiju kopa ir $\{S_1,S_2,\ldots,S_{10}\}$ (tai nav kopīgu elementu ar $A$ simpātiju kopu). Apskatīsim četras iespējamās komisijas:

**(A)** $\{K_1,\ldots,K_5,S_1,\ldots,S_5\}$,

**(B)** $\{K_1,\ldots,K_5,S_6,\ldots,S_{10}\}$,

**(C)** $\{K_6,\ldots,K_{10},S_1,\ldots,S_5\}$,

**(D)** $\{K_6,\ldots,K_{10},S_6,\ldots,S_{10}\}$.

Mēs apgalvojam, ka vismaz viena no tām apmierina visus delegātus. Tiešām, pieņemsim pretējo, ka šīs komisijas neapmierina attiecīgi delegātus $C,D,E,F$. Tad viegli pārbaudīt, ka $6$ cilvēku grupu $A,B,C,D,E,F$ neapmierina nekāda divu cilvēku komisija. Prasītais pierādīts.


# <lo-sample/> LV.TST.1991.11.1

Visi skaitļi $a_1,a_2,\ldots,a_n$ lielāki par $1$. Zināms, ka

$$|a_2-a_1|<1,\ |a_3-a_2|<1,\ldots,\ |a_n-a_{n-1}|<1.$$

Pierādīt, ka

$$\frac{a_1}{a_2}+\frac{a_2}{a_3}+\ldots+\frac{a_{n-1}}{a_n}+\frac{a_n}{a_1}<2n-1.$$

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

Ja $a_k<a_{k+1}$, tad $\frac{a_k}{a_{k+1}}<1$. Ja $a_k\ge a_{k+1}$, tad $\frac{a_k}{a_{k+1}}<\frac{a_{k+1}+1}{a_{k+1}}<2$, jo $a_{k+1}>1$.

Pieņemsim, ka $s$ indeksa $k$ vērtībām pastāv nevienādība $a_k<a_{k+1}$, bet $n-1-s$ vērtībām pastāv nevienādība $a_k\ge a_{k+1}$. Tad

$$a_n-a_1=(a_n-a_{n-1})+(a_{n-1}-a_{n-2})+\cdots+(a_2-a_1)\le s.$$

Tāpēc $\frac{a_n}{a_1}\le \frac{a_1+s}{a_1}<s+1$, jo $a_1>1$.

Tātad apskatāmā summa mazāka par

$$s+2\cdot(n-1-s)+s+1=2n-1.$$


# <lo-sample/> LV.TST.1991.11.2

Telpā doti $7$ punkti; nekādi $4$ no tiem neatrodas vienā plaknē. Katrs taisnes nogrieznis, kas savieno divus no šiem punktiem, nokrāsots baltā vai melnā krāsā. Pierādīt, ka var atrast divus trijstūrus, kam nav kopīgas malas un katram no kuriem visas $3$ malas ir vienādi nokrāsotas (varbūt vienam trijstūrim baltas, bet otram — melnas).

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

*Lemma.* Ja uzdevumā norādītajā veidā nokrāsoti nogriežņi, kas savieno $6$ punktus, tad noteikti atradīsies trijstūris, kura visas malas nokrāsotas vienādi.

*Pierādījums.* Izvēlamies vienu punktu. No pieciem nogriežņiem, kas no tā iziet, vismaz trīs nokrāsoti vienādi (pieņemsim, balti). Ja kaut divi no šo nogriežņu otrajiem galapunktiem savienoti ar baltu nogriezni, iegūstam trijstūri ar baltām malām; pretējā gadījumā iegūstam trijstūri ar melnām malām, kura virsotnes ir šo trīs nogriežņu galapunkti. Lemma pierādīta.

Pieņemsim, ka starp $7$ dotajiem punktiem esam atraduši baltu trijstūri $ABC$. Apskatām $6$ punktus bez $A$. Starp tiem jābūt vienkrāsainam trijstūrim. Ja tam nav malas $BC$, esam atraduši prasītos trijstūrus. Tāpēc apskatīsim gadījumu, kad ir vienkrāsains trijstūris $BCA_1$; skaidrs, ka tas ir balts. Līdzīgi atrodam arī baltus trijstūrus $ACB_1$ un $ABC_1$.

Ja kaut divi no punktiem $A_1$, $B_1$, $C_1$ atšķiras (pieņemsim, $A_1$ nav $B_1$), mēs iegūstam prasītos trijstūrus $BCA_1$ un $ACB_1$. Tātad jāaplūko gadījums, kad tie visi ir viens punkts $S$. $ABCS$ sauksim par baltu tetraedru.

Aplūkosim $3$ atlikušos punktus. Ja kaut viens no tiem savienots ar divām baltā tetraedra virsotnēm ar baltiem nogriežņiem (piemēram, $M$ ar $A$ un $B$), iegūsim divus baltus trijstūrus $MAB$ un $CAS$. Tātad balto nogriežņu, kas savieno tetraedru ar pārējiem punktiem, ir ne vairāk kā $3$. Tas nozīmē, ka ir tetraedra virsotne (pieņemsim, $S$), kas savienota ar pārējiem punktiem $M$, $N$, $K$ ar melniem nogriežņiem. Ja visi punkti $M$, $N$, $K$ savienoti savā starpā ar baltiem nogriežņiem, der trijstūri $ABC$ un $MNK$; ja, piemēram, $M$ un $N$ savienoti ar melnu nogriezni, der trijstūri $ABC$ un $MNS$.


# <lo-sample/> LV.TST.1991.11.3

Dots polinoms $2x^3-60x^2+ax$, $a$ — vesels skaitlis. Zināms, ka, ievietojot $x$ vietā kaut kādus trīs viens otram sekojošus naturālus skaitļus, polinoma vērtība ir trīs viens otram sekojoši naturāli skaitļi. Atrast šīs polinoma vērtības.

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

Apzīmēsim doto polinomu ar $f(x)$. Tad

$$f(n)=m,\quad f(n+1)=m+1,\quad f(n+2)=m+2.$$

Aplūkosim jaunu polinomu $g(x)=f(x)-x-m+n$.

Viegli pārliecināties, ka $g(n)=g(n+1)=g(n+2)=0$.

Tā kā $g(x)$ koeficients pie vecākā locekļa ir $2$, tad

$$g(x)=2(x-n)(x-(n+1))(x-(n+2)).$$

Vienādībā

$$2x^3-60x^2+(a-1)x-m+n=2(x-n)(x-(n+1))(x-(n+2))$$

pielīdzinām koeficientus pie $x^2$; iegūstam $2(n+n+1+n+2)=60$, tātad $n=9$.

Pielīdzinot brīvos locekļus, iegūstam $9-m=-2\cdot 9\cdot 10\cdot 11$, no kurienes $m=1989$.

Tātad meklējamās polinoma vērtības ir $1989$, $1990$, $1991$.


# <lo-sample/> LV.TST.1991.11.4

Uz trijstūra $ABC$ malām $AB$, $BC$, $CA$ ņemti atbilstoši punkti $N$, $M$ un $K$, kas nav virsotnes. Zināms, ka taisnes $AM$, $BK$, $CN$ krustojas vienā punktā. Leņķa $A$ bisektrise krusto malu $BC$ punktā $L$. Zināms, ka punkti $A$, $N$, $L$, $M$, $K$ atrodas uz vienas riņķa līnijas. Pierādīt, ka $AM$ ir trijstūra $ABC$ augstums.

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

No sakarības starp sekanšu nogriežņiem riņķī $BN\cdot BA=BM\cdot BL$ un $CK\cdot CA=CL\cdot CM$. Izdalot šīs vienādības vienu ar otru, iegūstam

$$\frac{BM}{MC}=\frac{BN\cdot AB\cdot CL}{BL\cdot CK\cdot CA}.$$

No bisektrises īpašības seko, ka $\frac{AB}{AC}=\frac{BL}{CL}$; tāpēc $\frac{BM}{MC}=\frac{BN}{CK}$.

No Čevas teorēmas $\frac{BM}{MC}\cdot \frac{CK}{KA}\cdot \frac{AN}{NB}=1$; tāpēc $AN=AK$. No šīs vienādības un no tā, ka $\angle NAL=\angle KAL$, seko trijstūru $ANL$ un $AKL$ vienādība. Tātad $AL$ ir dotā riņķa diametrs, un $\angle AML=90^{\circ}$.


# <lo-sample/> LV.TST.1991.11.5

Funkcija $f(x)$ definēta visām naturālām argumenta vērtībām; tās vērtības ir naturāli skaitļi. Vai var būt, ka visiem naturāliem $x$ pastāv vienādība

$$f(f(x))=x+1991?$$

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

Nē.

Aplūko šīs funkcijas redukciju pēc moduļa $1991$ un pierāda, ka kopā $Z_{1991}=\{0,1,2,\ldots,1990\}$ tai izpildās īpašības

**(A)** $f(x)\equiv y\pmod{1991}\Longleftrightarrow f(y)\equiv x\pmod{1991}$,

**(B)** $f(x)\not\equiv x\pmod{1991}$.

Tātad kopai $Z_{1991}$ jāsadalās skaitļu pāros, bet tas nav iespējams, jo tā satur nepāra skaitu elementu.


# <lo-sample/> LV.TST.1991.12.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
5x\left(1+\frac{1}{x^2+y^2}\right)=12,\\
5y\left(1-\frac{1}{x^2+y^2}\right)=4.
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

Apzīmēsim $\frac{1}{x^{2}+y^{2}}=t$. Tad $x=\frac{12}{5(t+1)}$, $y=\frac{4}{5(1-t)}$. Tāpēc

$$
x^{2}+y^{2}=\frac{1}{t}=\frac{144}{25(t+1)^{2}}+\frac{16}{25(t-1)^{2}}.
$$

Pārveidojot, iegūstam

$$
25t^{4}-160t^{3}+206t^{2}-160t+25=0.
$$

Izdalām ar $t^{2}$:

$$
25\left(t^{2}+\frac{1}{t^{2}}\right)-160\left(t+\frac{1}{t}\right)+206=0.
$$

Apzīmējam $t+\frac{1}{t}=z$; tad

$$
25(z^{2}-2)-160z+206=0,\quad z_{1}=\frac{6}{5},\quad z_{2}=\frac{26}{5}.
$$

Pirmajā gadījumā atrisinājumu nav. Otrajā gadījumā $t_{1}=5$, $t_{2}=\frac{1}{5}$.

Atbilstoši $x_{1}=\frac{2}{5}$, $y_{1}=-\frac{1}{5}$ un $x_{2}=2$, $y_{2}=1$.

Pārbaude parāda, ka abi atrisinājumi der.


# <lo-sample/> LV.TST.1991.12.2

No $n^3$ vienādiem kubiņiem salikts kubs. Atzīmēti vairāk nekā $\frac{3}{2}n^2$ mazie kubiņi. Pierādīt, ka var atrast taisnleņķa trijstūri, kura virsotnes atrodas atzīmēto kubiņu centros un katetes paralēlas kuba šķautnēm.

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

Katram atzīmētajam kubiņam aplūkosim $3$ rindas no $n$ kubiņiem katra, kas šo atzīmēto kubiņu satur. Ja prasītā taisnleņķa trijstūra nebūtu, tad vismaz divas no šīm rindām citus atzīmētos kubiņus nesaturētu. Tad šādu rindu iznāktu vairāk nekā $\frac{3}{2}n^{2}\cdot 2=3n^{2}$ (katru rindu var ieskaitīt tikai vienu reizi), bet kubā pavisam ir tikai $3n^{2}$ rindu. (Ar rindu saprotam $n$ kubiņus, kuru centri atrodas uz taisnes, kas paralēla vienai no kuba šķautnēm.)


# <lo-sample/> LV.TST.1991.12.3

Trijstūrī $ABC$ mazākais leņķis ir $\angle BAC=30^{\circ}$. Uz malām $AB$ un $AC$ atlikti attiecīgi punkti $M$ un $N$ tā, ka $BM=CN=BC$. Pierādīt, ka nogrieznis $MN$ perpendikulārs nogrieznim, kas savieno ievilktā un apvilktā riņķu centrus, un vienāds ar to.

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

Apzīmēsim ievilktā riņķa centru ar $I$, apvilktā riņķa centru ar $O$, punktu, kur $BI$ pagarinājums krusto apvilkto riņķa līniju, ar $K$ (skat. 41.8. zīm.).

![](LV.TST.1991.12.3A.png){ width=300px }

41.8. zīm.

Mēs pierādīsim, ka trijstūri $CNM$ un $KOI$ ir vienādi; no tā sekos, ka $NM = OI$. Mēs pierādīsim, ka trijstūris $CNM$ iegūstams no trijstūra $KOI$ ar pagriezienu par $90^{\circ}$; no tā sekos, ka $NM \perp OI$.

Apzīmēsim riņķa rādiusu ar $R$. Tad $BC = 2R \sin A = R$; tātad arī $BM = CN = R$. Tā kā $BI$ ir $\angle B$ bisektrise, tad $K$ ir loka $AC$ viduspunkts, tāpēc $OK \perp NC$; skaidrs arī, ka $OK = NC$.

Ievērosim, ka $\triangle MBK = \triangle CBK$ (pēc divām malām un leņķa starp tām). Tāpēc $MK = CK$. Tā kā $\angle BKC = \angle BAC = 30^{\circ}$, tad $\angle MKC = 60^{\circ}$; $MKC$ ir vienādmalu trijstūris, un tātad $MC = CK$.

No trijstūra $BIC$ ārējā leņķa īpašības seko, ka

$$\angle CIK = \angle CBK + \angle ICB = \frac{1}{2}(\angle ABC + \angle BCA).$$

Tai pašā laikā

$$\angle ICK = \angle ICA + \angle ACK = \frac{1}{2}\angle BCA + \angle ABK = \frac{1}{2}(\angle BCA + \angle ABC).$$

Tātad $\angle CIK = \angle ICK$, $IKC$ ir vienādsānu trijstūris un $CK = IK$. Tā kā jau pierādīts, ka $MC = CK$, iegūstam, ka $MC = IK$.

Trijstūris $MBC$ ir vienādsānu, tātad tā virsotnes leņķa bisektrise ir arī augstums; tāpēc $IK \perp MC$. Beidzot, $\angle OKI = \angle NCM$ kā leņķi ar savstarpēji perpendikulārām malām. Tāpēc $\triangle OKI = \triangle NCM$ pēc divām malām un leņķa starp tām. Divu malu pāru perpendikularitāte nosaka to, ka tie iegūstami viens no otra ar pagriezienu par $90^{\circ}$.

Līdz ar to prasītais pierādīts.


# <lo-sample/> LV.TST.1991.12.4

No koordinātu plaknes punkta $(x,y)$ ar vienu gājienu drīkst pāriet uz jebkuru no punktiem $(x,y+2x)$, $(x,y-2x)$, $(x-2y,y)$, $(x+2y,y)$. Ja ar kādu gājienu pāriets no $A$ uz $B$, tad ar tieši sekojošo gājienu nedrīkst iet uzreiz atpakaļ uz $A$. Pierādīt, ka, izejot no punkta $(2,\sqrt{2})$, un ar pirmo gājienu nepārejot uz punktu $(2-2\sqrt{2},\sqrt{2})$, izejas punktā vairs nav iespējams atgriezties.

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

Aplūkojam, kā mainās attāluma kvadrāts no punkta līdz koordinātu sākumpunktam. Pieņemsim, ka esam nonākuši punktā, kuram attāluma kvadrāts līdz koordinātu sākumpunktam ir maksimālais. Var pierādīt, ka tas var samazināties tikai gadījumā, ja tas ir pretējs iepriekšējam gājienam, bet tas ir aizliegts. Tāpēc attālums visu laiku palielināsies un atgriezties sākumpunktā nav iespējams.


# <lo-sample/> LV.TST.1991.12.5

Dots, ka $n_1,n_2,\ldots,n_k$ — naturāli skaitļi, pie tam $2^{n_1}-1$ dalās ar $n_2$, $2^{n_2}-1$ dalās ar $n_3$, $\ldots$, $2^{n_{k-1}}-1$ dalās ar $n_k$, $2^{n_k}-1$ dalās ar $n_1$.

Pierādīt, ka $n_1=n_2=\cdots=n_k=1$.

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

Ja kāds $n_i=1$, tad viegli iegūt, ka arī pārējie $n_k$ ir vieninieki. Tāpēc pieņemsim, ka visi $n_i$ ir atšķirīgi no $1$. Protams, tie ir nepāra skaitļi. Apzīmēsim skaitļa $n_i$ mazāko pirmreizinātāju ar $p_i$.

No kongruences $2^{n_i}\equiv 1\pmod{n_{i+1}}$ seko, ka $2^{n_i}\equiv 1\pmod{p_{i+1}}$.

No Fermā mazās teorēmas seko, ka $2^{p_{i+1}-1}\equiv 1\pmod{p_{i+1}}$.

Apzīmēsim ar $x$ mazāko naturālo skaitli, kuram $2^x\equiv 1\pmod{p_{i+1}}$; skaidrs, ka $x>1$.

Tad $x\mid n_i$ un $x\mid p_{i+1}-1$.

No pirmās dalāmības seko, ka $p_i\le x$ (jo $p_i$ ir mazākais $n_i$ dalītājs, neskaitot $1$); no otrās dalāmības seko, ka $p_{i+1}>x$.

Rezultātā iegūstam, ka $p_i<p_{i+1}$ visiem $i$. Šīs nevienādības cikliski dod pretrunu.

Apgalvojums pierādīts.
