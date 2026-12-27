# <lo-sample/> LV.TST.1976.8_9.1

Punkti $A$ un $B$ atrodas uz vienas upes. Plosts aizpeld no $A$ uz $B$ $24$ stundās. Motorlaiva ceļu no $A$ uz $B$ un atpakaļ veic ne ātrāk kā $10$ stundās. Ja motorlaivas ātrumu palielinātu par $40\%$, tad ceļu no $A$ uz $B$ un atpakaļ tā veiktu ne ilgāk kā $7$ stundās. Cik ilgi motorlaiva brauktu no $A$ uz $B$ ar nepalielinātu ātrumu? Visas kustības ir vienmērīgas.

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

Pieņemsim, ka $|AB|=s$ km,

laivas ātrums stāvošā ūdenī ir $y$ km/h,

straumes ātrums -- $x$ km/h. Tad

$$
\begin{cases}
\dfrac{s}{x}=24,\\[6pt]
\dfrac{s}{y+x}+\dfrac{s}{y-x}\ge 10,\\[6pt]
\dfrac{s}{1{,}4y+x}+\dfrac{s}{1{,}4y-x}\le 7,\\[6pt]
y>x.
\end{cases}
$$

Mums jāaprēķina $\dfrac{s}{x+y}$.

Ievietojot abās nevienādībās $s=24x$, iegūstam sistēmu

$$
\begin{cases}
24x\left(\dfrac{1}{y+x}+\dfrac{1}{y-x}\right)\ge 10,\\[6pt]
24x\left(\dfrac{1}{1{,}4y+x}+\dfrac{1}{1{,}4y-x}\right)\le 7
\end{cases}
\Rightarrow
\begin{cases}
\dfrac{48xy}{y^2-x^2}\ge 10,\\[6pt]
\dfrac{67{,}2xy}{1{,}96y^2-x^2}\le 7
\end{cases}
\Rightarrow
\begin{cases}
5y^2-24xy-5x^2\le 0,\\
9{,}8y^2-48xy-5x^2\ge 0
\end{cases}
\Rightarrow
$$

$$
\begin{cases}
-\dfrac{1}{5}x\le y\le 5x,\\[6pt]
y\le -\dfrac{10}{98}x \quad \text{vai} \quad y\ge 5x.
\end{cases}
$$

Tā kā $x,y>0$, tad vienīgā iespēja ir $y=5x$. Tāpēc $\dfrac{s}{x+y}=\dfrac{s}{6x}=\dfrac{1}{6}\cdot\dfrac{s}{x}=\dfrac{1}{6}\cdot 24h=4h$.

Atbilde: motorlaiva ceļu veiktu $4$ stundās.


# <lo-sample/> LV.TST.1976.8_9.2

Trijstūra $ABC$ malu garumi ir $a$, $b$, $c$. Tā iekšpusē ņemts punkts $P$ ar šādu īpašību: trīs taisnes, kas vilktas caur $P$ paralēli trijstūra malām, šķēlumā ar trijstūri veido trīs vienādus nogriežņus ar garumu $x$. Aprēķināt $x$.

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

Apzīmējam trijstūru $\triangle M_1PM_2$, $\triangle PN_1N_3$, $\triangle M_3N_2P$ līdzības koeficientus ar trijstūri $\triangle ABC$ ar $k_1$, $k_2$, $k_3$ (skat. 26.2. zīm.). Tad $k_1=\dfrac{|M_1P|}{|AC|}=\dfrac{|AM_3|}{|AC|}$, $k_2=\dfrac{|PN_1|}{|AC|}=\dfrac{|N_2C|}{|AC|}$,

$k_3=\dfrac{|M_3M_2|}{|AC|}$. Saskaitot šīs vienādības, iegūstam $k_1+k_2+k_3=1$.

Līdzīgi iegūstam $k_1+k_2=\dfrac{M_1P+PN_1}{AC}=\dfrac{x}{b}$, $k_1+k_3=\dfrac{x}{a}$, $k_2+k_3=\dfrac{x}{c}$.

Saskaitot šīs $3$ vienādības, dabūjam $2\cdot(k_1+k_2+k_3)=\frac{x}{a}+\frac{x}{b}+\frac{x}{c}$, no kurienes
$$x=\frac{2\cdot a\cdot b\cdot c}{a\cdot b+a\cdot c+b\cdot c}.$$

![](LV.TST.1976.8_9.2A.png){ width=300px }

26.2. zīm.


# <lo-sample/> LV.TST.1976.8_9.3

Dots, ka $n$ -- naturāls skaitlis. Pierādīt, ka $3n+2$ un $7n+5$ ir savstarpēji pirmskaitļi.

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

Ja $x$ ir doto skaitļu kopīgais dalītājs, tad $x$ dala arī skaitli $3\cdot(7\cdot n+5)-7\cdot(3\cdot n+2)=1$. Tātad tas var būt tikai $1$ vai $-1$.


# <lo-sample/> LV.TST.1976.8_9.4

Plaknē novilktas četras taisnes, starp kurām nekādas divas taisnes nav paralēlas un nekādas trīs neiet caur vienu punktu. Ap katru no četriem trijstūriem, kas rodas no šīm taisnēm, apvilkta riņķa līnija. Pierādīt, ka tās visas krustojas vienā punktā.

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

Apvelkam riņķa līnijas ap trijstūriem $BMN$ un $NCD$ (skat. 26.3. zīm.). To krustpunktu apzīmējam ar $K$. Pierādīsim, ka arī riņķa līnija, kas apvilkta ap trijstūri $ABC$, iet caur punktu $K$. Šai nolūkā jāpierāda, ka $\angle BAC+\angle BKC=180^{\circ}$. Bet $\angle BAC+\angle BKC=\angle BAC+\angle BKN+\angle NKC=\angle BAC+(180^{\circ}-\angle BMN)+\angle NDC=\angle BAC+\angle AMN+\angle NDC=180^{\circ}$, ko arī vajadzēja pierādīt. Līdzīgi pierāda, ka arī riņķa līnija, kas apvilkta ap trijstūri $AMD$, iet caur punktu $K$.

![](LV.TST.1976.8_9.4A.png){ width=200px }

26.3. zīm.


# <lo-sample/> LV.TST.1976.8_9.5

Dotas deviņas monētas, astoņas no tām vienāda svara, bet devītā -- smagāka. Doti arī divi sviras svari. Vieni no tiem ir precīzi, bet otri neprecīzi. Ja uz abiem neprecīzo svaru kausiem uzliek vienādu skaitu monētu, tad svari paliek līdzsvarā neatkarīgi no tā, vai smagākā ir uzlikta uz viena no kausiem vai ne. Ja turpretī uz viena neprecīzo svaru kausa uzliek vairāk monētu nekā uz otra, tad neprecīzie svari izturas tāpat kā precīzie. Nav zināms, kuri svari ir precīzie, kuri neprecīzie. Vai ar trim svēršanām var atrast smagāko monētu?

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

Jā, var. Svēršanas shēma parādīta zīmējumā. Svari apzīmēti ar $A$ un $B$, monētas ar cipariem. Bultiņa, kas vilkta no svaru kausa, norāda, ka šis kauss izrādījies smagāks;

![](LV.TST.1976.8_9.5A.png){ width=250px }

26.4. zīm.

bultiņa, kas vilkta vertikāli lejup caur “$=$” zīmi, norāda, ka kausi bijuši līdzsvarā. Nepasvītrotais cipars norāda, kura monēta ir smagāka. Gadījumā, ja visas trīs reizes kausi palikuši līdzsvarā, mēs smagāko monētu atrodam, bet nenoskaidrojam, kuri svari ir precīzi, kuri neprecīzi. Lasītājam ieteicams noskaidrot, kāds ir minimālais svēršanu skaits $n$ monētu gadījumā, kā arī aplūkot uzdevuma variantu, kad papildus jānosaka, kuri svari ir precīzie.


# <lo-sample/> LV.TST.1976.10.1

No daļu pāra $\left(\frac{a}{b}, \frac{c}{d}\right)$ ir iespējams iegūt jebkuru no trijiem daļu pāriem $\left(\frac{a+b}{b}, \frac{c+d}{d}\right)$, $\left(\frac{a-b}{b}, \frac{c-d}{d}\right)$ un $\left(\frac{b}{a}, \frac{d}{c}\right)$. Vai iespējams no pāra $\left(\frac{1}{2}, \frac{3}{4}\right)$ iegūt pāri $\left(\frac{8}{10}, \frac{10}{12}\right)$?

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

Varam pārbaudīt, ka daļu pārim $\left(\frac{x}{y},\frac{z}{t}\right)$ pieļautie pārveidojumi *nemaina* vērtību $|xt-yz|$. Tiešām,

$$|(a-b)d-(c-d)b|=|ad-bc|,\quad |(a+b)d-(c+d)b|=|ad-bc|,\quad |bc-ad|=|ad-bc|.$$

Sākumā dotajam daļu pārim šis invariants ir $2$, bet iegūstam $4$. Tātad uzdevuma prasība nav izpildāma.


# <lo-sample/> LV.TST.1976.10.2

Dots izliekts piecstūris. Tā diagonāles nošķeļ no piecstūra trijstūrus, kuru laukumi ir $s$, $s$, $s$, $s$, $\frac{3s}{2}$. Aprēķināt piecstūra laukumu.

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

Pieņemsim, ka $S_{ABC}=S_{BCD}=S_{CDE}=S_{ABE}=s$, bet $S_{ADE}=\frac{3s}{2}$ (skat. 26.5. zīm.). Tā kā trijstūru $ABC$ un $DBC$ augstumi pret pamatu $BC$ ir vienādi, tad $AD||BC$.

Analoģiski iegūstam, ka $BE\parallel CD$ un $CE\parallel AB$. Tātad $ABCF$ un $GBCD$ ir paralelogrami. Tātad $|AF|=|BC|=|GD|$, tāpēc $|AG|=|FD|$. Bet no šejienes seko, ka $S_{AGE}=S_{EFD}=x$. Apzīmējam $S_{GEF}=y$ un iegūstam vienādojumu $2x+y=\frac{3s}{2}$.

Bez tam $S_{CFD}=s-x$, $S_{ACF}=S_{ABC}=s$, $S_{AFE}=x+y$.

Tā kā $\frac{S_{AFC}}{S_{FCD}}=\frac{AF}{FD}=\frac{S_{AFE}}{S_{FED}}$, tad iegūstam vienādojumu $\frac{s}{s-x}=\frac{x+y}{x}$. Risinot sistēmu

$$
\begin{cases}
2x+y=\frac{3s}{2},\\[4pt]
\frac{s}{s-x}=\frac{x+y}{x},\\[4pt]
x<\frac{3s}{2}
\end{cases}
$$

iegūstam, ka $x=y=\frac{s}{2}$. Piecstūra laukums ir

$$
S_{ABCF}+S_{CFD}+S_{ADE}=2s+\left(s-\frac{s}{2}\right)+\frac{3s}{2}=4s.
$$

![](LV.TST.1976.10.2A.png){ width=250px }

26.5. zīm.


# <lo-sample/> LV.TST.1976.10.3

Pierādīt, ka vienādojumam $x^2-6y^2=1$ ir bezgalīgi daudz atrisinājumu naturālos skaitļos.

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

Viens dotā vienādojuma atrisinājums ir $(5,\,2)$. Pieņemsim, ka vienādojuma atrisinājums naturālos skaitļos ir $(a,\,b)$. Tad doto vienādojumu uzrakstām formā $a^2-6b^2=1$. Kāpinām abas puses kvadrātā: $a^4-12a^2b^2+36b^4=1$, jeb $(a^2+6b^2)^2-6(2ab)^2=1$, tātad arī skaitļu pāris $(a^2+6b^2,\,2ab)$ ir atrisinājums. Šādā veidā no sākotnējā atrisinājuma varam iegūt bezgalīgu atrisinājumu sēriju. Skaitļu pāris $(5a+12b,\,2a+5b)$ arī ir dotā vienādojuma atrisinājums, jo $(5a+12b)^2-6(2a+5b)^2=a^2-6b^2$.


# <lo-sample/> LV.TST.1976.10.4

Doti $20$ punkti, no kuriem nekādi $3$ punkti neatrodas uz vienas taisnes. Daži no šiem punktiem jāsavieno ar taisnes nogriežņiem tā, lai neizveidotos neviens trijstūris ar visām trim virsotnēm dotajos punktos. Kāds ir maksimālais nogriežņu skaits, ko var novilkt, lai šī prasība izpildītos?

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

Pierādīsim, ka maksimālais novelkamo nogriežņu skaits ir $100$.

Pierādīsim, ka $100$ nogriežņus var novilkt. Nokrāsosim $10$ punktus zilā, bet $10$ -- sarkanā krāsā, un novilksim visus $100$ nogriežņus, kas savieno divus dažādas krāsas punktus. Trijstūris neveidojas, jo no jebkuriem $3$ punktiem vismaz $2$ ir vienādā krāsā, un tie ar nogriezni nav savienoti.

Pieņemsim, ka ir novilkts kaut kāds nogriežņu daudzums. Aplūkosim punktu $A$, no kura iziet visvairāk nogriežņu; šo nogriežņu skaitu apzīmēsim ar $n$. Tie $n$ punkti, ar kuriem $A$ savienots, savā starpā nedrīkst būt savienoti, tātad katrs no tiem var būt savienots ar augstākais $20-n$ punktiem. No otras puses, $A$ un tie $19-n$ punkti, ar kuriem $A$ nav savienots, katrs var būt savienots ar ne vairāk kā $n$ punktiem (pēc $n$ definīcijas). Tātad nogriežņu skaits nevar pārsniegt
$$
\frac{1}{2}\left(n(20-n)+(20-n)n\right)=n(20-n)=100-(10-n)^2\le 100.
$$


# <lo-sample/> LV.TST.1976.10.5

Naturālie skaitļi no $1$ līdz $65$ kaut kādā kārtībā uzrakstīti rindā. Pierādīt, ka no tiem var izvēlēties $9$ skaitļus tā, ka tie ir uzrakstīti vai nu augošā, vai dilstošā kārtībā. Vai var garantēt, ka izdosies izvēlēties $10$ skaitļus ar šādu īpašību?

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

Var gadīties, ka $10$ skaitļus nevar izvēlēties, piemēram: $8, 7, 6, 5, 4, 3, 2, 1, 16, 15, 14, 13, 12, 11, 10, 9, 24, 23, 22, 21, 20, 19, 18, 17, 32, 31, 30, 29, 28, 27, 26, 25, 40, 39, 38, 37, 36, 35, 34, 33, 48, 47, 46, 45, 44, 43, 42, 41, 56, 55, 54, 53, 52, 51, 50, 49, 64, 63, 62, 61, 60, 59, 58, 57, 65$.

Pierādīsim, ka $9$ skaitļus vienmēr var izvēlēties. Apzīmēsim doto skaitļu virkni ar $a_1, a_2, \ldots, a_{64}, a_{65}$. Izdalīsim no tās augošu apakšvirkni $a_{1,1}, a_{1,2}, \ldots$ šādā veidā:

**(A)** $a_{1,1}=a_1$.

**(B)** Ja $a_{1,n}$ jau izvēlēts, tad $a_{1,n+1}$ ir nākamais skaitlis šajā virknē aiz $a_{1,n}$, kas ir lielāks par $a_{1,n}$.

Iegūsim galīgu augošu virkni $a_{1,1}<a_{1,2}<\cdots<a_{1,n_1}$.

Ja $n_1\ge 9$, tad esam atraduši monotoni augošu apakšvirkni ar vismaz $9$ locekļiem. Ja $n\le 8$, tad veidojam citu apakšvirkni $a_{2,1}, a_{2,2}, \ldots$ šādi:

**(A)** $a_{2,1}$ ir pirmais vēl neizmantotais dotās virknes loceklis.

**(B)** Ja $a_{2,n}$ jau izvēlēts, tad $a_{2,n+1}$ ir nākamais vēl neizmantotais skaitlis dotajā virknē, kas lielāks par $a_{2,n}$.

Turpinām šo veidošanu, kamēr tā iespējama un katrs dotās virknes skaitlis iekļauts kādā apakšvirknē.

Ja kādā apakšvirknē ir vismaz $9$ locekļi, tad vajadzīgais iegūts. Ja turpretī katrā mūsu konstruētajā augošajā apakšvirknē ir ne vairāk par $8$ locekļiem, tad pašu apakšvirkņu ir vismaz $9$. Pierādīsim, kā tad konstruēt monotoni dilstošu apakšvirkni ar $9$ locekļiem. Mēs to konstruēsim no otra gala.

Pēdējais tās loceklis būs $a_{9,n_9}$. Pirms locekļa $a_{9,n_9}$ dotajā virknē jāatrodas tādam $8$. apakšvirknes loceklim $a_{8,m_8}$, ka $a_{8,m_8}>a_{9,n_9}$. Tiešām, ja pēdējais pirms $a_{9,n_9}$ esošais $8.$ apakšvirknes loceklis būtu mazāks par $a_{9,n_9}$, tad $a_{9,n_9}$ būtu ierakstīts nevis devītajā, bet astotajā apakšvirknē. Tātad tāds $a_{8,m_8}$ eksistē. Tas būs konstruējamās apakšvirknes otrais loceklis no beigām. Līdzīgi pierāda, ka pirms $a_{8,m_8}$ dotajā virknē jāatrodas tādam $a_{7,m_7}$, ka $a_{7,m_7}>a_{8,m_8}$, kas būs konstruējamās virknes trešais loceklis no beigām, utt.


# <lo-sample/> LV.TST.1976.11.1

Volejbola turnīrā piedalījās $14$ komandas. Katra ar katru spēlēja vienu reizi; volejbolā neizšķirtu nav. Pierādīt, ka var atrast trīs tādas komandas $A$, $B$, $C$, ka katra no citām turnīrā spēlējušām komandām zaudējusi vai nu pret $A$, vai pret $B$, vai pret $C$.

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

Katra komanda izspēlējusi $13$ spēles. Tāpēc eksistē vismaz viena komanda, kurai ir vismaz $7$ uzvaras; apzīmējam to ar $A$. Aplūkojam tās $6$ komandas, pār kurām $A$ nav izcīnījusi minētās $7$ uzvaras. Starp šīm komandām ir risinājies iekšējais turnīrs. Šajā iekšējā turnīrā vismaz vienai komandai -- $B$ ir vismaz $3$ uzvaras. Aplūkosim $2$ iekšējā turnīra komandas, pār kurām $B$ nav izcīnījusi minētās $3$ uzvaras; viena no tām ir uzvarējusi otru, to arī izvēlēsimies par $C$.


# <lo-sample/> LV.TST.1976.11.2

Dots, ka $f(x)=\frac{4^x}{4^x+2}$.

Aprēķināt $f\left(\frac{1}{m}\right)+f\left(\frac{2}{m}\right)+\cdots+f\left(\frac{m-1}{m}\right)+f(1)$, ja $m$ ir naturāls skaitlis.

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

Ievērojam, ka $f(t)+f(1-t)=1$. Apzīmēsim

$$
S=f(0)+f\left(\frac{1}{m}\right)+f\left(\frac{2}{m}\right)+\cdots+f\left(\frac{m-1}{m}\right)+f(1),
$$

$$
S=f(1)+f\left(\frac{m-1}{m}\right)+f\left(\frac{m-2}{m}\right)+\cdots+f\left(\frac{1}{m}\right)+f(0).
$$

Summējot iegūstam $2S=m+1$. Tāpēc

$$
f\left(\frac{1}{m}\right)+f\left(\frac{2}{m}\right)+\cdots+f\left(\frac{m-1}{m}\right)+f(1)=S-f(0)=\frac{m+1}{2}-\frac{1}{3}=\frac{3m+1}{6}.
$$


# <lo-sample/> LV.TST.1976.11.3

Kubs, kura šķautnes garums ir $a$, rotē ap savu diagonāli. Aprēķināt rotācijas ķermeņa tilpumu.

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

Kopējais rotācijas tilpums ir $\frac{\pi a^3\sqrt{3}}{3}$.


# <lo-sample/> LV.TST.1976.11.4

Dots lineāls, kuram ir tikai viena taisna mala un tās garums nepārsniedz $1$ cm. Izmantojot tikai šo lineālu, savienot ar taisni divus dotos punktus $A$ un $B$, ja $AB=10$ cm.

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

Konstrukcijas gaita izmanto sekojošu teorēmu. Ja leņķa $\angle MON$ malas krusto trīs stari, kas iet caur vienu punktu, tad taisne, kas novilkta caur divu radušos četrstūru diagonāļu krustpunktiem, iet caur punktu $O$.


# <lo-sample/> LV.TST.1976.11.5

Pierādīt, ka eksistē tikai galīgs skaits tādu naturālu skaitļu $n$, ka skaitļa $5^n$ ciparu summa ir mazāka par $1976^{1976}$.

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

To naturālo skaitļu $n$ kopu, kuriem $5^n$ ciparu summa mazāka par $1976^{1976}$, apzīmēsim ar $S$. Ar $S_{k_mk_{m-1}\cdots k_1}$ apzīmēsim to naturālo skaitļu kopu no $S$, kuru pēdējie cipari ir $k_m\ldots k_2k_1$. Pieņemsim no pretējā, ka $S$ ir bezgalīga kopa. Tad eksistē tāds cipars $a_1$, ka kopa $S_{a_1}$ ir bezgalīga. Tad eksistē tāds cipars $a_2$, ka kopa $S_{a_2a_1}$ ir bezgalīga utt. Ja mēs pierādīsim, ka virknē $a_1,a_2,\ldots,a_m,\ldots$ bezgalīgi daudz cipari atšķirsies no $0$, tad būsim ieguvuši pretrunu ar $S$ definīciju.

Pieņemsim no pretējā, ka virknē $a_1,a_2,\ldots,a_m,\ldots$, sākot no $a_m$, ir tikai nulles. Tas nozīmē, ka eksistē piecinieka pakāpe, kura beidzas ar cipariem $00\ldots0a_ma_{m-1}\ldots a_1$, un nuļļu skaits ir patvaļīgi liels. Tādā gadījumā skaitli $a_ma_{m-1}\ldots a_1$ var izteikt kā patvaļīgi lielas piecinieka pakāpes un skaitļa, kas beidzas ar patvaļīgi lielu skaitu nullēm, starpību. Šādam skaitlim jādalās ar patvaļīgi lielu piecinieka pakāpi, bet tas nav iespējams.
