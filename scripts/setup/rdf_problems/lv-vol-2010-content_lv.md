# <lo-sample/> LV.VOL.2010.9.1

Vai iespējams, ka kvadrātvienādojuma $x^{2}-a^{2}x+b^{2}=0$, $a$ un $b$ naturāli
skaitļi, saknes ir divu dažādu naturālu skaitļu kvadrāti?

<small>

* questionType:QTY_Decide
* domain:Alg
* _subdomain: DOM_IntegerEquations
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Saskaņā ar Vjeta teorēmu $x_{1}+x_{2}=a^{2}$ un $x_{1}x_{2}=b^{2}$.

Pieņemsim, ka eksistē divi dažādi naturāli skaitļi $y_{1}$ un $y_{2}$, kuriem būtu
spēkā $x_{1}=y_{1}{ }^{2}$ un $x_{2}=y_{2}{ }^{2}$. Tad
$b^{2}=y_{1}^{2}y_{2}^{2}=\left(y_{1}y_{2}\right)^{2}$, tātad $b=y_{1}y_{2}$ ir
naturāls skaitlis pie visām naturālām $y_{1}$ un $y_{2}$ vērtībām;
$y_{1}^{2}+y_{1}{ }^{2}=a^{2}$. Izvēloties, piem., $y_{1}=3$ un $y_{2}=4$, tātad $a=5$,
iegūstam vienādojumu $x^{2}-5^{2}x+12^{2}=0$, kura saknes ir $3^{2}$ un $4^{2}$.


# <lo-sample/> LV.VOL.2010.9.2

Trijstūrī $ABC$ nogriežņi $AM$ un $CN$ ir bisektrises, un punkts $O$ ir $CN$
viduspunkts. Zināms, ka $\sphericalangle ABC=90^{\circ}$ un caur punktiem $B, M, O$
un $N$ var novilkt riņķa līniju. Atrast $\sphericalangle BAC$ vērtību.

<small>

* questionType:
* domain:
* _subdomain: DOM_CirclesAndRelatedAngles
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Ja caur punktiem $B, M, O$ un $N$ var novilkt riņķa līniju, tad
$\sphericalangle NBM+\sphericalangle NOM=180^{\circ} \quad$ un
$\sphericalangle NOM=90^{\circ}$ (skat. 1.zīm.). Tā kā $OM$ $\triangle NMC$ ir gan
augstums, gan mediāna, tad $\triangle NMC$ ir vienādsānu trijstūris. $CN$ ir bisektrise,
tātad $\sphericalangle ACN=\sphericalangle NCM=\sphericalangle CNM$. No tā seko, ka
$AC || MN$. Tad $\sphericalangle CAM=\sphericalangle NAM=\sphericalangle AMN$, tātad
$\triangle MNA$ ir vienādsānu trijstūris. Iegūstam, ka $AN=MN=MC$ un $ANMC$ ir
vienādsānu trapece, tāpēc $\sphericalangle NAC=\sphericalangle MCA$. Tā kā
$\triangle ABC$ ir vienādsānu taisnleņķa trijstūris, tad
$\sphericalangle BAC=\sphericalangle NAC=45^{\circ}$.

![](LV.VOL.2010.9.2A.png)


# <lo-sample/> LV.VOL.2010.9.3

Par *skaistu* sauksim tādu naturālu skaitli, kas nedalās ne ar vienu no cipariem savā
decimālajā pierakstā (neviens skaitlis nedalās ar $0$).

Kāds lielākais daudzums pēc kārtas sekojošu naturālu skaitļu visi var būt *skaisti*?

<small>

* questionType:QTY_FindOptimal
* domain:NT
* _subdomain: DOM_NumericConstructions
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Aplūkosim $11$ tādus pēc kārtas sekojošus naturālus skaitļus no $k$ līdz $k+10$
(ieskaitot), ka skaitļa $k$ pēdējais cipars ir $1$. Skaitlis $k$ beidzas ar $1$ un
dalās ar $1$; $k+4$ beidzas ar $5$- tātad dalās ar $5$; skaitlis $k+10$ arī beidzas ar
$1$. Tātad, skaitlli $k$, $k+4$ un $k+10$ nav skaisti. Starp $k$ un $k+4$ ir $3$
skaitļi; starp $k+4$ un $k+10$ ir $5$ skaitļi. Tāpēc nevar būt vairāk nekā $5$ pēc
kārtas sekojoši *skaisti* skaitļi.

Piemēram, skaitļi $866, 867, 868, 869, 870$ visi ir *skaisti*, tātad var būt $5$ pēc
kārtas sekojoši *skaisti* skaitļi.


# <lo-sample/> LV.VOL.2010.9.4

Rūtiņu lapā novietoti divi taisnstūri (var būt sakrītoši) tā, ka to malas iet pa rūtiņu
malām. Teiksim, ka punkts pieder taisnstūrim, ja tas atrodas taisnstūra iekšpusē vai
uz tā kontūra.

Cik no $8$ šo divu taisnstūru virsotnēm var vienlaicīgi piederēt arī otram taisnstūrim?

<small>

* questionType:
* domain:
* _subdomain: DOM_IntegerLattices
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

**Atbilde:** no astoņām divu taisnstūru virsotnēm vienlaicīgi otram arī taisnstūrim var
piederēt $0, 2, 3$, $4, 5, 6$ vai $8$ virsotnes, skat., piem., 2.zīm.

![](LV.VOL.2010.9.4A.png)

**Pierādījums.** **(A)**
Pierādīsim, ka otram taisnstūrim nevar piederēt tieši viena virsotne.

Pieņemsim pretējo, ka šāda (*īpaša*) virsotne tomēr atrodas- tā ir vienīgā no astoņām
virsotnēm, kas vienlaicīgi pieder arī otram taisnstūrim. Šī virsotne nevar sakrist ar
kādu no otra taisnstūra virsotnēm, jo tad arī otra taisnstūra virsotnei, ar kuru sakrīt
*īpašā* virsotne, būtu spēkā šī īpašība, t.i., būtu vismaz divas virsotnes ar minēto
īpašību. Tātad *īpašā* virsotne var atrasties tikai otra taisnstūra iekšpusē vai arī uz
kādas no tā malām. 3.zīmējumā ir parādīta situācija, kad īpašā virsotne ir otra
taisnstūra iekšpusē.

![](LV.VOL.2010.9.4B.png)

Aplūkosim, kur var atrasties tās divas virsotnes, kurām ar īpašo virsotni ir kopīga
mala. Vienai virsotnei $(V_{x})$ jāatrodas uz tās pašas horizontāles, uz kuras atrodas
īpašā virsotne. $V_{x}$ nevar atrasties otra taisnstūra iekšpusē vai uz tā malas, jo
tad arī $V_{x}$ būtu ar meklēto īpašību. Citai virsotnei $(V_{y})$ jāatrodas uz tās
pašas vertikāles, uz kuras atrodas īpašā virsotne. $V_{y}$ nevar atrasties otra
taisnstūra iekšpusē vai uz tā malas, jo tad arī $V_{y}$ būtu ar minēto īpašību. Tātad
gan $V_{x}$, gan $V_{y}$ atrodas ārpus otra taisnstūra. Bet tādā gadījumā pirmā
taisnstūra (kura trīs virsotnes ir *īpašā* virsotne, $V_{x}$ un $V_{y}$ iekšpusē
atrodas kāda no otrā taisnstūra virsotnēm.

Līdzīgi analizē gadījumu, kad $īpašā$ virsotne atrodas uz otra taisnstūra kontūra.
Esam ieguvuši pretrunu, tātad nevar būt tieši viena virsotne, kas pieder arī otram
taisnstūrim.

**(B)** Pierādīsim, ka otram taisnstūrim nevar piederēt tieši septiņas virsotnes.

Ieviesīsim koordinātu sistēmu un apskatīsim doto taisnstūru virsotņu koordinātes.
Pieņemsim, ka viena taisnstūra $ABCD$ virsotnes ir ar koordinātām
$A\left(x_{11}; y_{11}\right), B\left(x_{11}; y_{12}\right), C\left(x_{12}; y_{12}\right)$
un $D\left(x_{12}; y_{11}\right)$; un ir spēkā sakarības
$x_{11} < x_{12}$ un $y_{11} < y_{12}$, bet otra
taisnstūra ($KLMN$) virsotnes ir ar koordinātām
$K\left(x_{21}; y_{21}\right), L\left(x_{21}; y_{22}\right), M\left(x_{22}; y_{22}\right)$
un $N\left(x_{22}; y_{21}\right)$.

Pieņemsim pretējo- ir iespējams divus taisnstūrus novietot tā, ka tieši septiņas no
astoņām virsotnēm vienlaikus pieder arī otram taisnstūrim. Šis apgalvojums ir
līdzvērtīgs apgalvojumam, ka var novietot divus taisnstūrus tā, ka **tieši viena** no
astoņām virsotnēm **nepieder** otram taisnstūrim. Varam pieņemt, ka šī vienīgā
"nepiederošā" virsotne ir virsotne $M\left(x_{22}; y_{22}\right)$.

Tātad virsotņu koordinātas vienlaicīgi saista šādas sakarības:

$x_{11} \leq x_{21} \leq x_{12}$ un $y_{11} \leq y_{21} \leq y_{12}$ (jo
$K \left(x_{21} ; y_{21}\right)$ pieder taisnstūrim $ABCD$) $\tag{1}$

$x_{11} \leq x_{21} \leq x_{12}$ un $y_{11} \leq y_{22} \leq y_{12}$ (jo
L( $x_{21}; y_{22}$ ) pieder taisnstūrim $ABCD$) $\tag{2}$

$x_{11} \leq x_{22} \leq x_{12}$ un $y_{11} \leq y_{21} \leq y_{12}$ (jo
$N\left(x_{22}; y_{21}\right)$ pieder taisnstūrim $ABCD$) $\tag{3}$

Bet no (2) un (3) nosacījumiem seko, ka vienlaicīgi


$x_{11} \leq x_{22} \leq x_{12}$ un $y_{11} \leq y_{22} \leq y_{12}$

tātad arī virsotne $M \left(x_{22}; y_{22}\right)$ pieder taisnstūrim $ABCD$. Esam
ieguvuši pretrunu, tātad pieņēmums, ka tieši viena virsotne nepieder otram taisnstūrim,
ir aplams, tāpēc tieši septiņas no astoņām abu taisnstūru virsotnēm nevar vienlaikus
piederēt arī otram taisnstūrim.


# <lo-sample/> LV.VOL.2010.9.5

Taisnstūris ar izmēriem $5 \times n$ rūtiņas izkrāsots šaha galdiņa kārtībā. Vienā
gājienā drīkst mainīt trīs blakus rūtiņu, kas atrodas vienā rindā vai kolonnā,
krāsojumu uz pretējo. Vai, veicot šādus gājienus vairākkārt, var panākt, ka visas
rūtiņas ir vienā krāsā, ja  
**(A)** $n=5$,  
**(B)** $n=3$?

<small>

* questionType:A:
* questionType:B:
* domain:
* _subdomain: DOM_MakingMoves
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

**(A)** Tā kā galarezultātu nosaka tikai tas, cik reizes katrai rūtiņai ir mainīta
        krāsa, nav svarīgi, kādā secībā gājieni tiek izdarīti. 4.zīm. parādīts
		piemērs, kurā ar treknāku līniju apvilktas rūtiņas, kurām tiek mainīta krāsa
		vienā gājienā.

![](LV.VOL.2010.9.5A.png)

**(B)** Katrā rūtiņā ierakstīsim skaitli $1$ vai $2$ kā redzams 5.zīmējumā:

![](LV.VOL.2010.9.5B.png)

Sākumā skaitļu summa pelēkajās rūtiņāas ir $11$. Pilnībā baltam laukumam (nav nevienas
pelēkās rūtiņas) tā ir $0$, bet pilnībā pelēkam laukumam tā ir vienāda ar visus
ierakstīto skaitļu summu, t.i. $20$. Mainot krāsojumu jebkurās trīs secīgās rūtiņās,
skaitļu kopsumma iekrāsotajās rūtiņās mainās (palielinās, samazinās vai nemainās, t.i.,
izmainās par $0$) par pāra skaitli: $(1+1)-2=0$; $(1+2)-1=2$. Tā kā no nepāra skaitļa
$11$, tam pieskaitot vai atņemot pāra skaitļus, nevar iegūt pāra skaitli, uzdevuma
prasības izpildīt nav iespējams.


# <lo-sample/> LV.VOL.2010.10.1

Trijstūra malu garumi ir $a, b$ un $c$. Pierādīt, ka

$$\frac{a}{b+c-a}+\frac{b}{a+c-b}+\frac{c}{a+b-c} \geq 3$$

<small>

* questionType:
* domain:
* _subdomain: DOM_ProvingInequalities
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Apzīmēsim $b+c-a=2x$, $a+c-b=2y$ un $a+b-c=2z$, tātad $a=y+z$, $b=x+z$ un $c=x+y$. Tā
kā $a, b, c$ ir trijstūra malu garumi, tad $x, y, z$ ir pozitīvi skaitļi. Lietojot
ieviestos apzīmējumus, doto nevienādību var pārrakstīt:

$$\begin{equation*}
\frac{y+z}{2x}+\frac{x+z}{2y}+\frac{x+y}{2z}=\frac{1}{2}\left(\left(\frac{y}{x}+\frac{x}{y}\right)+\left(\frac{z}{x}+\frac{x}{z}\right)+\left(\frac{z}{y}+\frac{y}{z}\right)\right) \geq 3 \tag{1}
\end{equation*}$$

Ievērosim, ka patvaļīgiem pozitīviem skaitļiem $x$ un $y$ ir spēkā nevienādība
\begin{equation*} 
\frac{x}{y}+\frac{y}{x} \geq 2 \tag{*}
\end{equation*}

$$\begin{equation*}
\frac{x}{y}+\frac{y}{x} \geq 2 \Rightarrow \frac{x^{2}+y^{2}}{xy} \geq 2 \Rightarrow x^{2}+y^{2}-2xy=(x-y)^{2} \geq 0 \tag{*}
\end{equation*}$$

Pielietojot katrai iekavai pierādāmajā nevienādībā (1) nevienādību (*), iegūstam

$$\frac{1}{2}\left(\left(\frac{y}{x}+\frac{x}{y}\right)+\left(\frac{z}{x}+\frac{x}{z}\right)+\left(\frac{z}{y}+\frac{y}{z}\right)\right) \geq \frac{1}{2}(2+2+2)=3$$

Nevienādība (1) ir patiesa, tātad patiesa ir arī dotā nevienādība.


# <lo-sample/> LV.VOL.2010.10.2

Dots, ka
$\left|a_{1}-a_{2}\right|=2\left|a_{2}-a_{3}\right|=3\left|a_{3}-a_{4}\right|=\ldots=20\left|a_{20}-a_{1}\right|$.

Pierādīt, ka $a_{1}=a_{2}=a_{3}=\ldots=a_{20}$.

<small>

* questionType:
* domain:
* _subdomain: DOM_SequenceProperties
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Apzīmējam kopējo vērtību ar $x$. Tad $a_{1}-a_{2}=\mp x$,
$a_{2}-a_{3}=\mp \frac{x}{2}$, $\ldots$, $a_{20}-a_{1}=\mp \frac{x}{20}$. Saskaitot
$x\left(\mp 1 \mp \frac{1}{2} \mp \ldots \mp \frac{1}{20}\right)=0$. Ja $x \neq 0$, tad
iekava ir $0$. Izsakot to kā racionālu skaitli ar mazāko iespējamo saucēju, saskaitāmajā
$\frac{1}{19}$ skaitītājs nedalīsies ar $19$, bet visos citos- dalīsies (jo $19$ ir
pirmskaitlis). Tāpēc kopējais skaitītājs ar $19$ nedalīsies, un daļa būs nesaīsināma.
Tāpēc tā nav vesels skaitlis, tāpēc nav arī $0$. Pretruna, tāpēc $x=0$.


# <lo-sample/> LV.VOL.2010.10.3

Šaurleņķu trijstūrī $ABC$ leņķa $BAC$ bisektrise krusto malu $BC$ punktā $D$. Punkti
$M$ un $N$ ir attiecīgi malu $AB$ un $AC$ viduspunkti. Pierādīt, ka
$\sphericalangle MDN \geq \sphericalangle BAC$.

<small>

* questionType:
* domain:
* _subdomain: DOM_Triangles
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Ar $E$ apzīmēsim no virsotnes $A$ vilktā augstuma pamatu, ar $F$- malas $BC$
viduspunktu. Pierādīsim, ka $D$ atrodas starp $E$ un $F$ (vai ar tiem sakrīt, ja $ABC$
ir vienādsānu trijstūris) (skat. 6.zīm.).

Ja $AC=AB$ tad punkti $E, D$ un $F$ sakrīt. Ja malas ir dažādas, tad varam pieņemt, ka
$AC < AB$ (otru gadījumu analizē līdzīgi). Tā kā $AD$ ir bisektrise, tad no bisektrišu
īpašības seko, ka $\frac{AC}{AB}=\frac{CD}{DB} < 1=\frac{CF}{FB}$, tātad $D$ ir pa
kreisi (skat. 6.zīm.) no punkta $F$.

Lietojot Pitagora teorēmu, iegūstam

$\frac{CE^{2}}{EB^{2}}=\frac{AC^{2}-AE^{2}}{AB^{2}-AE^{2}} < \frac{AC^{2}}{AB}$,
tātad punkts $E$ atrodas pa kreisi no punkta $F$.

$EM$ it taisnleņķa trijstūra $AEB$ mediāna, tāpēc $EM=AM=MB$. Līdzīgi $EN$ ir
taisnleņķa trijstūra $AEC$ mediāna, tāpēc $EN=AN=NC$. Tātad
$\triangle ANM=\triangle ENM$ ( $mmm$ ), no kurienes seko, ka
$\sphericalangle NAM=\sphericalangle NEM$. Tā kā $N, M$ un $F$ ir attiecīgi malu
$AC, AB$ un $BC$ viduspunkti, tad $\triangle ANM=\triangle FMN$ ( $mmm$ ), tāpēc
$\sphericalangle NAM=\sphericalangle NFM$. Tātad
$\sphericalangle NEM=\sphericalangle NAM=\sphericalangle NFM$, tāpēc caur punktiem
$E, $N, M$ un $F$ var novilkt riņķa līniju. Ja punkti $E$ un $F$ sakrīt ($ABC$
vienādsānu) tad $\sphericalangle NAM=\sphericalangle NDM$. Ja $E$ un $F$ ir dažādi
punkti, tad $D$ atrodas riņķa iekšpusē uz hordas $EF$, tātad
$\sphericalangle NDM > \sphericalangle NEM=\sphericalangle NAM$.

![](LV.VOL.2010.10.3A.png)


# <lo-sample/> LV.VOL.2010.10.4

Mūzikas festivālā piedalās $7$ mūziķi. Katru dienu uzstājas tieši $4$ no viņiem. Kāds
ir mazākais iespējamais dienu skaits festivālā, pēc kura katriem diviem mūziķiem būs
tāda diena, kurā viņi abi ir uzstājušies?

<small>

* questionType:
* domain:
* _subdomain: DOM_CombinatorialStructures
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Mazākais iespējamais dienu skaits festivālā ir $5$.

Apzīmējam mūziķus ar $1,2,3,4,5,6,7$, tad viens iespējams uzstāšanos grafiks, piemēram,
ir:

$1.$ diena: $1,2,3,4$.

$2.$ diena: $1,5,6,7$.

$3.$ diena: $2,5,6,7$.

$4.$ diena: $3,5,6,7$.

$5.$ diena: $4,5,6,7$.

Pierādīsim, ka ar $4$ dienām nepietiek. Ja festivālā ir $4$ dienas, tad kopā ir
$4 \cdot 4=16$ uzstāšanās. Tas nozīmē, ka kāds mūziķis uzstājies ne vairāk kā $2$
dienās. Pieņemsim, ka tas ir mūziķis $1$. Lai $1$ būtu uzstājies kopā ar katru citu
mūziķi, nepieciešams, lai viņš vienā dienā muzicē kopā ar vieniem trīs mūziķiem
(piemēram, $2, 3$ un $4$) un otrā dienā- kopā ar trim pārējiem mūziķiem ( $5, 6$ un $7$).

Ir vēl $2$ dienas, kad uzstājušies $2, 3, 4, 5, 6, 7$ (kaut kādās kombinācijās).
Vismaz viens no viņiem ir uzstājies tikai vienā no šīm divām dienām. Pieņemsim, ka tas
ir $2$. Lai viņš būtu uzstājies kopā ar katru citu mūziķi, nepieciešams, lai vienā
dienā muzicētu kopā, piemēram, $2, 5, 6$ un $7$.

Ja atlikušajā dienā neuzstājas kāds no mūziķiem $3$ vai $4$, tad viņš nebūs muzicējis
kopā ar $5, 6$ un $7$. Savukārt, ja atlikušajā dienā uzstājas gan $3$, gan $4$, tad
noteikti neuzstājas viens no mūziķiem $5, 6, 7$, tad šis mūziķis nav uzstājies kopā ar
$3$ un $4$. Tāpēc ar $4$ dienām nepietiek.


# <lo-sample/> LV.VOL.2010.10.5

Vai kvadrātu ar izmēriem $9 \times 9$ rūtiņas var sadalīt $13$ taisnstūros ar izmēriem
$2 \times 3$ rūtiņas un vienā stūrītī ![](LV.VOL.2010.10.5.png)?

<small>

* questionType:
* domain:
* subdomain:DOM_GridCut
* _subdomain: DOM_CuttingCoversColoring
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Pieņemsim, ka ir izdevies kvadrātu ar izmēriem $9 \times 9$ rūtiņas sagriezt uzdevumā
prasītajās figūrās. Simetrijas dēļ var uzskatīt, ka šajā sadalījumā *stūrītis* ir
orientēts tieši tā kā redzams zīmējumā: ![](LV.VOL.2010.10.5.png). (Ja tā nav, varam
kvadrātu pagriezt ap centru tā, lai *stūrītis* nonāk šādā stāvoklī.) Izkrāsosim kvadrātu
ar izmēriem $9 \times 9$ rūtiņas trīs krāsās, kā parādīts 7.zīmējumā.

Katrā krāsā ir iekrāsots vienāds rūtiņu daudzums- pa $27$ katrā krāsā. Katrs
taisnstūris ar izmēriem $2 \times 3$ rūtiņas pārklāj tieši divas katras krāsas rūtiņas,
tātad $13$ šādi taisnstūri kopā pārklāj pa $26$ katras krāsas rūtiņām.

*Tā kā stūrītis pārklāj divas vienas krāsas rūtiņas, tad prasītais sadalījums neeksistē.*

![](LV.VOL.2010.10.5A.png)


# <lo-sample/> LV.VOL.2010.11.1

Dots, ka $a+b+c+d=8$.

Pierādīt, ka $ab+ac+ad+bc+bd+cd-a^{2}-b^{2}-c^{2}-d^{2} \leq 8$.

<small>

* questionType:
* domain:
* _subdomain: DOM_ProvingInequalities
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1


$$\begin{aligned}
& ab+ac+ad+bc+bd+cd-a^{2}-b^{2}-c^{2}-d^{2}= \\
& =\frac{(a+b+c+d)^{2}}{8}-3 \frac{(a-b)^{2}+(a-c)^{2}+(a-d)^{2}+(b-c)^{2}+(b-d)^{2}+(c-d)^{2}}{8} \leq 8
\end{aligned}$$


## Atrisinājums-2


$$\begin{aligned}
& ab+ac+ad+bc+bd+cd-a^{2}-b^{2}-c^{2}-d^{2} \\
& =\frac{(a+b+c+d)^{2}}{2}-3 \frac{a^{2}+b^{2}+c^{2}+d^{2}}{2} \leq \frac{(a+b+c+d)^{2}}{2}-\frac{3(a+b+c+d)^{2}}{8}=8
\end{aligned}$$

kur otrajā solī izmantota nevienādība starp vidējo aritmētisko un vidējo kvadrātisko.


# <lo-sample/> LV.VOL.2010.11.2

Atrast visas tādas pozitīvu skaitļu virknes $a_{1}, a_{2}, \ldots$, kurām katram
$k \geq 1$ izpildās nosacījums:

$$a_{1}^{3}+a_{2}^{3}+\ldots+a_{k}^{3}=\left(a_{1}+a_{2}+\ldots+a_{k}\right)^{2}$$

<small>

* questionType:
* domain:
* method:MTH_StrongInduction
* _subdomain: DOM_RealSequences
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Izmantosim matemātisko indukciju, lai pierādītu, ka $a_{i}=i, i=1 ; 2 ; \ldots ; n$.

Pie $n=1$ iegūstam $a_{1}^{3}=a_{1}^{2}$, no kurienes $a_{1}=1$.

Pieņemsim, ka jau pierādīts, ka $a_{i}=i$ pie $i=1 ; 2 ; \ldots ; k$. Apskatām vienādību

$$a_{1}^{3}+\ldots+a_{k}^{3}+a_{k+1}^{3}=\left(a_{1}+\ldots+a_{k}+a_{k+1}\right)^{2}$$

Atverot iekavas,

$$\left(a_{1}^{3}+\ldots+a_{k}^{3}\right)+a_{k+1}^{3}=\left(a_{1}+\ldots+a_{k}\right)^{2}+2a_{k+1}\left(a_{1}+\ldots+a_{k}\right)+a_{k+1}^{2}$$

no kurienes, izmantojot doto, dalot ar $a_{k+1}$ un izmantojot induktīvo hipotēzi,

$$a_{k+1}^{2}-a_{k+1}-k(k+1)=0$$

Pēc Vjeta teorēmas vai nu $a_{k+1}=-k$, vai $a_{k+1}=k+1$. Tā kā virkne sastāv no
pozitīviem skaitļiem, der tikai otrā iespēja.


# <lo-sample/> LV.VOL.2010.11.3

Šaurleņķu trijstūrī $ABC$ nogriežņi $BQ$ un $CP$ ir augstumi. Caur punktiem
$A, P$ un $Q$ ir novilkta riņķa līnija $\omega$. No punkta $Q$ pret taisni $AB$
vilktais perpendikuls krusto riņķa līniju $\omega$ punktā $T$. Zināms, ka $TB$ ir r.l.
$\omega$ pieskare un $AT=TB$. Pierādīt, ka $AB=AC$.

<small>

* questionType:
* domain:
* _subdomain: DOM_Triangles, DOM_CirclesAndRelatedAngles
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

1) No dotā seko, ka $\triangle ATB$ ir vienādsānu un
$\sphericalangle TAB=\sphericalangle TBA$ (skat. 8.zīm.).

$\sphericalangle BTP=\sphericalangle TAP$ (рēc hordas-pieskares un ievilktā leņķa
īpašībām), Tāpēc $\sphericalangle BTP=\sphericalangle TBP$ un
$\triangle BPT$ ir vienādsānu, t. i., $\underline{TP=BP}$.

2) No tā, ka $\triangle ATB$ ir vienādsānu, seko, ka $AM=MB$. No tā un no
$MQ \perp AB$ savukārt seko, ka $\triangle BQA$ ir vienādsānu. Tāpēc
$\sphericalangle BAQ=\sphericalangle ABQ=45^{\circ}$.
$\sphericalangle PTQ=\sphericalangle PAQ$ kā ievilktie leņķi, kas balstās uz vienu loka.
Tādē] $\underline{\sphericalangle PTQ=\sphericalangle PBQ}$.

No tā, ka $\sphericalangle BTP=\sphericalangle TBP$ un
$\sphericalangle PTQ=\sphericalangle PBQ$, seko, ka
$\sphericalangle BTQ=\sphericalangle TBQ$.

Tāpēc $\triangle TBQ$ ir vienādsānu un $TQ=BQ$. No tā un no 1), 2) seko, ka
$\triangle TPQ=\triangle BPQ$. Tāpēc
$\sphericalangle TQP=\sphericalangle BQP$ (*).

No $\sphericalangle BMQ=\sphericalangle BPC=90^{\circ}$ izriet, ka $PC || TQ$.
Tāpēc $\underline{\sphericalangle QPC=\sphericalangle TQP}$. Savukārt ap $Q, P, B$
un $C$ var apvilkt riņķa līniju, jo
$\sphericalangle BQC=\sphericalangle BPC=90^{\circ}$. Tādēļ šajā riņķa līnijā
$\underline{\sphericalangle QPC=\sphericalangle QBC}$ un
$\underline{\sphericalangle PQB=\sphericalangle PCB}$ abos gadījumos kā leņķi, kas
balstās uz vienu loku. No tā un no (*) iegūstam, ka
$\underline{\sphericalangle QBC=\sphericalangle PCB}$.

Tālāk $\sphericalangle ACP=90^{\circ}-\sphericalangle PAC=45^{\circ}=\sphericalangle ABQ$.
Iegūstam, ka $\sphericalangle QBC+\sphericalangle ABQ=\sphericalangle PCB+\sphericalangle ACP$
vai $\sphericalangle ABC=\sphericalangle ACB$, no kā seko vajadzīgais.

![](LV.VOL.2010.11.3A.png)


# <lo-sample/> LV.VOL.2010.11.4

Par Fibonači skaitļu virkni sauc virkni $F_{1}=1; F_{2}=1; F_{i+2}=F_{i}+F_{i+1}$ pie
$i \geq 1$. Pierādīt, ka katram naturālam skaitlim $n$ Fibonači skaitļu virknē ir tāds
virknes loceklis, kas dalās ar $n$.

<small>

* questionType:QTY_Prove
* domain:NT
* _subdomain: DOM_IntegerSequences
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Katram naturālam $n$ aplūkosim virkni $\left\{G_{i}\right\} i \geq 1$, kur $G_{i}$ ir
atlikums, ko iegūst $F_{i}$ dalot ar $n$. Ja $n=1$, tad katrs Fibonači virknes loceklis
dalās ar $n$.

Ja $n > 1$, tad $F_{1}$ un $F_{2}$ atlikums, dalot ar $n$, ir $1$, tātad
$G_{1}=G_{2}=1$.

Aplūkosim virknes $G$ īpašības:

1) Virkne $\left\{G_{i}\right\}$ ir periodiska, jo katrai fiksētai $n$ vērtībai virknes
$\left\{G_{i}\right\}$ elementi var pieņemt vērtības no $0$ līdz $n-1$, tātad divu
secīgu elementu pāris var pieņemt $n^{2}$ dažādas vērtības. Tā kā virkne ir bezgalīga,
tad kāds no pāriem atkārtosies, un tā kā divi secīgi virknes $\left\{G_{i}\right\}$
elementi viennozīmīgi nosaka visus tālākos virknes elementus, tad virkne
$\left\{G_{i}\right\}$ būs periodiska.

2) Tā kā no katriem diviem Fibonači virknes locekļiem viennozīmīgi var iegūt visus
iepriekšējos ( $F_{i-2}=F_{i}-F_{i-1}, i \geq 3$ ), arī no katriem diviem secīgiem
virknes $\left\{G_{i}\right\}$ elementiem viennozīmīgi var atjaunot iepriekšējos
elementus, tāpēc virknei $\left\{G_{i}\right\}$ nav priekšperioda.

No 1) un 2) seko, ka virknē $\left\{G_{i}\right\}$ noteikti ir tāds $k$, ka
$G_{k}=G_{k+1}=1$, $k > 2$, tad $G_{k-1}=0$. Tātad eksistē tāds Fibonači virknes
loceklis $F_{k-1}$, kas dalās ar $n$.


# <lo-sample/> LV.VOL.2010.11.5

Starp $10$ pilsētām ir uzbūvēti $24$ ceļi. Katrs ceļš savieno divas pilsētas un starp
katrām $2$ pilsētām ir ne vairāk kā viens ceļš, ceļi ārpus pilsētām nekrustojas. Zināms,
ka no katras pilsētas ir iespējams aizbraukt uz katru citu, braucot tikai pa ceļiem
(iespējams, caur citām pilsētām).

**(A)** Pierādīt, ka no katras pilsētas ir iespējams aizbraukt uz katru citu, izbraucot
        caur ne vairāk kā $3$ pilsētām.

**(B)** Pierādīt, ka, ja ir tikai $23$ ceļi, (A) punkta apgalvojums nav spēkā.

<small>

* questionType:A:
* questionType:B:
* domain:
* _subdomain: DOM_Graphs
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

**(A)** Pieņemsim, ka ir $2$ pilsētas, īsākais ceļš starp kurām iet caur vismaz četrām
citām pilsētām. Tad šajā ceļā noteikti ir $2$ tādas pilsētas, starp kurām īsākais ceļš
iet tieši caur $4$ citām pilsētām.

Apzīmēsim šīs $2$ pilsētas ar $A_{1}$ un $A_{6}$, bet četras pilsētas starp tām- ar
$A_{2}, A_{3}, A_{4}$ un $A_{5}$ (skat. 9.zīm.). Ja kāda cita pilsēta $B$ ir savienota
ar $4$ vai vairāk no $A_{1}, A_{2}, \ldots A_{6}$, tad šo pilsētu var izmantot, lai
"saīsinātu" īsāko ceļu starp $A_{1}$ un $A_{6}$. Piemēram, zīmējumā redzamajā gadījumā
posmu $A_{2}-A_{3}-A_{4}-A_{5}$ var aizstāt ar $A_{2}-B-A_{5}$. Tāpēc šāda situācija
nav iespējama.

Tāpēc, katra cita pilsēta $B$ var būt savienota ne vairāk kā ar $3$ no
$A_{1}, A_{2}, \ldots A_{6}$. Līdz ar to, ceļu skaits ir ne vairāk kā:

- $5$ ceļi ceļā no $A_{1}$ uz $A_{6}$;

- Pa $3$ ceļiem no katras citas pilsētas $B$ uz $A_{1}, A_{2}, \ldots A_{6}$ (kopā, tas
  var dot $4 \cdot 3=12$ ceļus, jo ir $4$ citas pilsētas $B$).
  
- $6$ ceļi starp pārējām $4$ pilsētām $B_{1}, B_{2}, B_{3}, B_{4}$, jo no $4$ pilsētām
  var izveidot $(4:3):2=6$ pilsētu pārus.

Tātad ir ne vairāk kā $5+12+6=23$ ceļi.

![](LV.VOL.2010.11.5A.png)

**(B)** Ja $A_{1}, A_{2}, \ldots A_{6}$ savieno, kā parādīts zīmējumā, katru citu pilsētu
        $\mathrm{B}_{i}, i=1, \ldots, 4$, savieno ar $A_{4}$, $A_{5}$ un $A_{6}$ un
		katras $2$ pilsētas $B_{i}$ un $B_{j}$ savieno savā starpā, tad izveidojas
		$23$ ceļi un īsākajā ceļā starp $A_{1}$ un $A_{6}$ ir $4$ pilsētas. (Tajā
		noteikti jābūt $A_{2}, A_{3}, A_{4}$ un vēl vienai pilsētai starp $A_{4}$ un
		$A_{6}$.)


# <lo-sample/> LV.VOL.2010.12.1

Doti $n$ skaitļi $-2 \leq x_{1}, x_{2}, \ldots, x_{n} \leq 2$, kuru summa ir $0$.
Pierādīt, ka

$$\left|x_{1}^{3}+x_{2}^{3}+\ldots+x_{n}^{3}\right| \leq 2 n$$

<small>

* questionType:
* domain:
* _subdomain: DOM_Inequalities, DOM_ProvingInequalities
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Varam apzīmēt $x_{i}=2 \cos \alpha_{i}, i=1,2, \ldots, n$. Ievērojam, ka

$$\cos 3 \alpha=\cos 2 \alpha \cos \alpha-\sin 2 \alpha \sin \alpha=4 \cos ^{3} \alpha-3 \cos \alpha$$

no kurienes $2 \cos 3 \alpha=8 \cos ^{3} \alpha-6 \cos \alpha$. Tāpēc

$x_{1}^{3}+x_{2}^{3}+\ldots+x_{n}^{3}=\left(2 \cos 3 \alpha_{1}+\ldots+2 \cos 3 \alpha_{n}\right)+6\left(\cos \alpha_{1}+\ldots+\cos \alpha_{n}\right)$.
Tā kā otrā iekava ir $0$, tad

$$\left|x_{1}^{3}+\ldots+x_{n}^{3}\right| \leq\left|2 \cos 3 \alpha_{1}\right|+\ldots+\left|2 \cos 3 \alpha_{n}\right| \leq 2n$$, k.b.j.


# <lo-sample/> LV.VOL.2010.12.2

Dota skaitļu virkne $a_{1}=1$; $a_{2}=1$; $a_{i}=p \cdot a_{i-1}+q \cdot a_{i-2}$ pie
$i \geq 3$ ($p,q$- doti naturāli skaitļi). Zināms, ka katram naturālam skaitlim $n$
eksistē tāds virknes loceklis $a_{k}$, ka $a_{k}$ dalās ar $n$.

Pierādīt, ka $p=q=1$.

<small>

* questionType:QTY_Prove
* domain:NT
* method:MTH_StrongInduction
* _subdomain: DOM_IntegerSequences
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Apskatīsim virknes, kurām vismaz viens no koeficientiem $p$ vai $q$ ir lielāks nekā $1$
jeb $p+q > 2$. Ar matemātisko indukciju pierādīsim, ka visi virknes
$\left\{a_{i}\right\}$ locekļi dod atlikumu $1$, dalot ar $p+q-1$ (tā kā
$p+q > 2$, tad $p+q-1 > 1$).

**Indukcijas bāze:**

$a_{1}=a_{2}=1$, tātad atlikums, dalot tos ar $p+q-1$, arī ir $1$.

**Induktīvais pieņēmums:**

Pieņemsim, ka katram $i \leq k$ dotās virknes loceklis $a_{i}$ dod atlikumu $1$, dalot
ar $p+q-1$.

**Induktīvā pāreja:**

Apskatīsim virknes locekli $a_{k+1}$ pēc moduļa $p+q-1$:

Saskaņā ar induktīvo pieņēmumu, $a_{k}$ un $a_{k-1}$ dod atlikumu $1$, dalot ar
$p+q-1$.

Tātad $a_{k+1}=p \cdot a_{k}+q \cdot a_{k-1} \equiv p \cdot 1+q \cdot 1=p+q=(p+q-1)+1$,
t.i., $a_{k+1}$ arī dod atlikumu $1$, dalot ar $p+q-1$.

Tātad, ja $p+q > 2$, ir tāda $n$ vērtība $n=p+q-1$, kurai neviens virknes
$\left\{a_{i}\right\}$ loceklis nedalās ar $n$.

Tā kā zināms, ka katram naturālam skaitlim $n$ eksistē tāds virknes loceklis $a_{k}$,
ka $a_{k}$ dalās ar $n$, tad nevar būt $p+q > 2$. Bet $p$ un $q$ ir naturāli skaitļi,
tātad $p=q=1$.

*Piezīme.* Pie $p=q=1$ tiek iegūta Fibonači skaitļu virkne, kurai minētās īpašības
pierādījums dots 11.4.uzdevuma risinājumā.


# <lo-sample/> LV.VOL.2010.12.3

Trijstūrī $ABC$ mediānas $AK, BG$ un $CF$ krustojas punktā $O$. Uz malas $CB$ atzīmēti
punkti $P$ un $Q$ tā, ka $CP=BQ < CK$. $AP$ krusto $BG$ punktā $D$, bet $CF$- punktā
$H$. $AQ$ krusto $BG$ punktā $J$, bet $CF$ punktā $E$.

Pierādīt, ka trijstūru $OHD$ un $OEJ$ laukumi ir vienādi.

<small>

* questionType:
* domain:
* _subdomain: DOM_Area
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Izmantosim īpašību, ka ja diviem trijstūriem ir vienādi augstumi, tad pamatu garumu
attiecība ir vienāda ar trijstūru laukumu attiecību. No trijstūru mediānu attiecībām
iegūstam, ka

$L_{OAG}=L_{OGC}=L_{OAF}=L_{OFB}=L_{OBK}=L_{OCK}=L^{*}$

Vienlielus trijstūrus apzīmēsim ar vienādiem cipariem, mūs interesējošos trijstūrus
atzīmēsim ar $x$ un $y$ (skat. 10.zīm.).

$L_{ADO}=L_{ODC}$, tātad $L_{2}=L_{x}+L_{5} \tag{1}$ \\
un $L_{AOE}=L_{OEB}$, tātad $L$_{3}=L_{y}+L_{6} \tag{2}$ \\

$\frac{L_{ADC}}{L_{ADB}}=\frac{CP}{CB-CP}=\frac{BQ}{CB-BQ}=\frac{L_{ABE}}{L_{ACE}}$.

![](LV.VOL.2010.12.3A.png)

$$\begin{align*}
& \frac{2L_{1}}{L_{2}+2L^{*}}=\frac{2L_{4}}{L_{3}+2L^{*}} \\
& \frac{2L_{1}}{3L^{*}-L_{1}}=\frac{2L_{4}}{3L^{*}-L_{4}}
\end{align*}$$

Tātad $L_{1}=L_{4}$ un $L_{2}=L_{3} \tag{3}$.

$L_{AOJ}=2L_{OJK}}$ un $L_{OHA}=2L_{OHK}$


$L_{3}+L_{y}=2L_{8} \tag{4}$ \\
un $L_{2}+L_{x}=2L_{7} \tag{5}$ \\
$\frac{L_{ABJ}}{L_{AKJ}}=\frac{L_{ACH}}{L_{AHK}}$ \\
$\frac{2L_{4}+L_{6}}{L_{3}+L_{y}+L_{8}}=\frac{2L_{1}+L_{5}}{L_{2}+L_{x}+L_{7}}$

Izmantojot vienādības (4) un (5), iegūstam:

$\frac{2L_{4}+L_{6}}{\frac{3}{2}\left(L_{3}+L_{y}\right)}=\frac{2L_{1}+L_{5}}{\frac{3}{2}\left(L_{2}+L_{x}\right)}$.

Pareizinām abas puses ar $\frac{3}{2}$ un ievietojam $L_{6}=L_{3}-L_{y}$ (no (1)), un
$L_{5}=L_{2}-L_{x}$ (no (2)):

$$\frac{2L_{4}+L_{3}-L_{y}}{\left(L_{3}+L_{y}\right)}=\frac{2L_{1}+L_{2}-L_{x}}{\left(L_{2}+L_{x}\right)}$$

No (3) ievietojam $L_{4}=L_{1}$ un $L_{3}=L_{2}$:

$$\begin{aligned}
& \frac{2L_{1}+L_{2}-L_{y}}{\left(L_{2}+L_{y}\right)}=\frac{2L_{1}+L_{2}-L_{x}}{\left(L_{2}+L_{x}\right)} \\
& 2\left(L_{1}+L_{2}\right)\left(L_{x}-L_{y}\right)=0
\end{aligned}$$

$L_{1}+L_{2} \neq 0$, tad jābūt $L_{x}-L_{y}=0$ jeb $L_{x}=L_{y}$, k.b.j.


# <lo-sample/> LV.VOL.2010.12.4

Naturāli skaitļi no $1$ līdz $k$ kaut kādā secībā ir uzrakstīti pa apli (katrs tieši
vienu reizi). Zināms, ka katram $d$, $2 \leq d \leq k-1$, izpildās sekojoša īpašība:
dalot ar $k$ visas iespējamās $d$ pēc kārtas sekojošu skaitļu summas, iegūst visus
iespējamos atlikumus.

Vai ir iespējams, ka **(A)** $k=7$, **(B)** $k=8$?

<small>

* questionType:A: QTY_Decide
* questionType:B: QTY_Decide
* domain:NT
* _subdomain: DOM_Congruences
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

**(A)** To var izdarīt, piemēram, izvietojot skaitļus pa apli pēc kārtas: $1234567$.

Tā kā mums svarīgs tikai atlikums, dalot ar $7$, tad vajadzības gadījumā pēc $7$
sekojošos skaitļus $1, 2 , 3 \ldots$ varam aizvietot ar $8, 9, 10 \ldots$ un uzskatīt,
ka visas blakusesošo skaitļu summas ir secīgu naturālu skaitļu summas:

$$m+(m+1)+\ldots+(m+d-1)=\frac{(2m+d-1)d}{2}=md+\frac{(d-1)d}{2}$$

Pie fiksēta $d$, paņemot divus dažādus $m$ : $m_{1} < m_{2}$, šo vērtību atlikumi nevar
sakrist, jo to starpība $\left(m_{2}-m_{1}\right)d$ ar $7$ nedalās ( $d$ ir skaitlis no
$2$ līdz $6$, $\left(m_{2}-m_{1}\right)$- skaitlis no $1$ līdz $6$). Tāpēc visām
dažādām $m$ vērtībām no $1$ līdz $7$ visi atlikumi ir dažādi, tātad katrs no tiem
parādās tieši vienu reizi.

**(B)** To nevar izdarīt. Nevar pat panākt, lai aprakstītā īpašība izpildītos pie
$d=2$: visu dažādo divu blakusesošo elementu summu summa ir $2(1+2+\ldots+8)=72$, kas
dalās ar $8$, bet visu iespējamo atlikumu, dalot ar $8$, summa ir $0+1+2+\ldots+7=28$,
kas ar $8$ nedalās.


# <lo-sample/> LV.VOL.2010.12.5

Dotas $100$ kredītkartes, katrā no kurām atrodas dažādas naudas summas. Ir pieejama
tāda ierīce, kurā ieliekot $4$ kredītkartes, tā paziņo, kurā no šīm četrām kredītkartēm
ir otra lielākā naudas summa.

Pierādīt, ka lietojot šo ierīci **(A)** $100$ reizes, **(B)** $99$ reizes, var
noskaidrot, kurā no visām kredītkartēm ir lielākā naudas summa.

<small>

* questionType:A: QTY_Prove
* questionType:B:
* domain:Comb
* method:MTH_StrongInduction
* _subdomain: DOM_CombinatorialAlgorithms
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-6.1-terra
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1

Dosim risinājumu **(B)** gadījumam. Skaidrs, ka, ja uzdevuma prasības var izpildīt ar
$99$ ierīces lietojumiem, tad ar $100$ lietojumiem to arī var izdarīt.

Ar matemātisko indukciju pierādīsim, ka, ja ir $n$ kredītkartes, ( $n \geq 5$ ), tad ar
$n-1$ ierīces lietojumiem pietiek, lai atrastu gan kredītkarti ar vislielāko naudas
summu, gan kredītkarti ar otro lielāko naudas summu.

**Induktīvā bāze.** Pierādīsim, ka starp $5$ kredītkartēm ar $4$ ierīces lietojumiem
var atrast kredītkarti ar lielāko naudas summu.

Apzīmēsim kredītkartes ar $1, 2, 3, 4, 5$. Pieņemsim, ka kredītkartē $1$ ir vislielākā
naudas summa, kredītkartē $2$- otra lielākā, utt., kredītkartē $5$- starp šīm piecām
vismazākā naudas summa.

Iespējami $5$ veidi, kā lietot ierīci:

a. Ievieto $1, 2, 3, 4$. Ierīce paziņo- $2$.
b. Ievieto $1, 2, 3, 5$. Ierīce paziņo- $2$.
c. Ievieto $1, 2, 4, 5$. Ierīce paziņo- $2$.
d. Ievieto $1, 3, 4, 5$. Ierīce paziņo- $3$.
e. Ievieto $2, 3, 4, 5$. Ierīce paziņo- $3$.

Tātad ierīce vienmēr paziņos $2$ vai $3$. Tāpēc iespējams šāds algoritms kredītkaršu
$1$ un $2$ identificēšanai.

1. Ievietosim ierīcē jebkuras $4$ kredītkartes. Pieņemsim, ka ierīce paziņo $A$. Tad
   $A=2$ vai $A=3$.   
2. Izmēģināsim visas četru kredītkaršu kombinācijas, kas satur $A$. (Tādu pavisam ir
   $4$, un viena no tām jau ir izmēģināta.)

   a. Ja trijos no četriem gadījumiem ierīce pazino $A$ , tad $A=2$. $1$ ir kredītkarte,
      kas nebija ievietota ierīcē vienīgajā gadījumā, kad ierīce neziņoja $2$ (tad bija
      ievietotas kredītkartes $2, 3, 4, 5$.)
   b. Ja divos no četriem gadījumiem ierīce paziņo $A$, tad $A=3$. $2$ ir kredītkarte, ko
      ierīce paziņo pārējos divos gadījumos. $1$ ir kredītkarte, kas nebija ievietota
      ierīcē tajā reizē, kad ierīcē bija gan $2$, gan arī $A=3$, un ierīce paziņoja
      $A(=3)$.

**Induktīvais pieņēmums.** Pieņemsim, ka starp $5 \leq k \leq n$ kredītkartēm, lietojot
ierīci $k-1$ reizi, var noteikt kartes ar vislielāko un otro lielāko naudas summu.

**Induktīīā pāreja.** Ja mums ir $n+1$ kredītkarte, tad:

1. Izvēlēsimies $n$ kredītkartes (visas, atskaitot karti $X$). Saskaņā ar induktīvo
   pieņēmumu, starp tām ar $n-1$ ierīces lietojumu var atrast kredītkartes $A$ un $B$,
   kas satur lielāko un otro lielāko naudas summu starp šīm $n$ kredītkartēm.   
2. $n$-tajā ierīces lietošanas reizē ievietosim ierīcē kredītkartes $X, A, B$ un
   jebkuru citu kredītkarti. Iespējami šādi varianti:

   a. Ierīce pazino, ka otrā lielākā naudas summa ir kartē $B$. Tad kredītkartē $X$
    	ir mazāk naudas nekā kredītkartēs $A$ un $B$, tātad $A$ un $B$ joprojām paliek
		kartes ar vislielākajām naudas summām.

   b. Ierīce paziņo, ka otrā lielākā naudas summa ir kartē $A$. Tad kredītkartē $X$
    	ir visvairāk naudas, kartē $A$ ir otra lielākā naudas summa.

   c. Ierīce paziņo, ka otrā lielākā naudas summa ir kartē $X$. Tad kartē $A$ ir
    	visvairāk naudas, bet kartē $X$- otra lielākā naudas summa.
