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
