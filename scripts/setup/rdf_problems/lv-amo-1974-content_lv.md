# <lo-sample/> LV.AMO.1974.7.1

Trijstūra $ABC$ leņķis $\angle ABC=70^{\circ}$. Aprēķināt šauro leņķi, kādā krustojas leņķu $\angle BAC$ un $\angle BCA$ bisektrises.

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

Bisektrišu krustpunktu apzīmēsim ar $O$. Tad $\angle AOC=180^{\circ}-\angle OAC-\angle OCA=180^{\circ}-\frac{1}{2}(\angle BAC+\angle BCA)=180^{\circ}-\frac{1}{2}(180^{\circ}-\angle ABC)=180^{\circ}-\frac{1}{2}(180^{\circ}-70^{\circ})=125^{\circ}$, bet šaurais leņķis, ko veido norādīto leņķu bisektrises ir $180^{\circ}-125^{\circ}=55^{\circ}$.


# <lo-sample/> LV.AMO.1974.7.2

Dots, ka $p$ ir pirmskaitlis un $p>2$. Pierādīt, ka $p^2-1$ dalās ar $8$.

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

Pirmskaitlis, kas lielāks par $2$ ir nepāra skaitlis. Tātad $p=2k+1$, $p^2-1=(2k+1)^2-1=4k^2+4k=4k(k+1)$. Tā kā no skaitļiem $k$ un $k+1$ viens dalās ar $2$, tad $p^2-1$ dalās ar $8$.


# <lo-sample/> LV.AMO.1974.7.3

Ezerā ietek upe. Pie ietekas atrodas ciems $A$. Pa upi uz augšu atrodas ciems $B$, bet ezera krastā ciems $C$. Attālums pa upi starp ciemiem $A$ un $B$ vienāds ar attālumu pa ezeru starp ciemiem $A$ un $C$. Zvejnieks brauc ar laivu no $A$ uz $C$ un pēc tam atpakaļ. Otrā dienā zvejnieks brauc ar laivu no $A$ uz $B$ un atpakaļ. Kurā dienā zvejnieks braucienam patērēja vairāk laika?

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

Apzīmēsim attālumu no $A$ līdz $B$ (arī $C$) ar $S$, laivas ātrumu ar $x$, upes straumes ātrumu ar $y$. Pierādīsim, ka otrajā dienā zvejnieks patērēja vairāk laika. Tātad jāpierāda nevienādība

$$\frac{S}{x}+\frac{S}{x}<\frac{S}{x+y}+\frac{S}{x-y}.$$

Izdalot ar $S$ un saskaitot daļas, iegūstam ekvivalentu nevienādību

$$\frac{2}{x}<\frac{2x}{x^2-y^2},\ \text{jeb}\ x^2-y^2<x^2,$$

kas vienmēr izpildās.


# <lo-sample/> LV.AMO.1974.7.4

Rajonā ir $16$ ciemi. Visi attālumi starp tiem ir dažādi. Katru ciemu ar tam tuvāko savieno taisns ceļš. Pierādīt, ka ceļu krustojumu ārpus ciematiem nav.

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

Pieņemsim pretējo, ka divi ceļi - tuvākais no $A$ un tuvākais no $B$ (starp ciematiem $A$ un $C$ un ciematiem $B$ un $D$) krustojas. Tad

$$AC+BD=(AO+OD)+(BO+OC)>AD+BC.$$

Taču šī nevienādība ir pretrunā ar nevienādībām $AC\leq AD$ un $BD\leq BC$, kas seko no tā, ka $C$ ir tuvākais ciems ciemam $A$ un $D$ ir tuvākais ciems ciemam $B$. Iegūtā pretruna pierāda uzdevuma apgalvojumu.


# <lo-sample/> LV.AMO.1974.7.5

Ar cirkuļa un lineāla palīdzību konstruēt taisnstūri, kura perimetrs ir $14$ cm, bet diagonāle $5$ cm gara.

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

Jākonstruē taisnstūris ar malām $3$ cm un $4$ cm.


# <lo-sample/> LV.AMO.1974.8.1

Kārbiņā novietoti vairāki no kartona izgriezti trijstūri, četrstūri un piecstūri. Visu šo figūru kopējais virsotņu skaits ir $150$. Četrstūru ir vairāk nekā trijstūru, trijstūru vairāk nekā piecstūru, bet visu piecstūru virsotņu skaits vienāds ar divkāršotu četrstūru skaitu. Cik katra veida figūru ir kārbiņā?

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

Kārbiņā ir $10$ trijstūri, $20$ četrstūri un $8$ piecstūri.


# <lo-sample/> LV.AMO.1974.8.2

Kādam nosacījumam jāpastāv starp skaitļiem $a$ un $b$, lai vienādojumu sistēmai

$$\begin{cases} |x|+y=a, \\ |y|+x=b \end{cases}$$

eksistētu atrisinājums?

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

Tā kā $|x| \geq x$ un $|y| \geq y$, tad, sasummējot dotās nevienādības, iegūstam, ka $a+b \geq 0$. Ja šī nevienādība izpildās, tad var atrast atbilstošās $x$ un $y$ vērtības.


# <lo-sample/> LV.AMO.1974.8.3

Vienādojumu $a x^2 + b x + c = 0$ un $a'x^2 + b'x + c' = 0$ saknes ir atbilstoši $x_1$, $x_2$ un $x'_1$, $x'_2$. Sastādīt vienādojumu, kura saknes būtu $x_1 + x'_1$ un $x_2 + x'_2$. Izteikt tā koeficientus ar doto vienādojumu koeficientiem.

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

<!-- TODO: atrisinājums nav atrasts -->


# <lo-sample/> LV.AMO.1974.8.4

Atrast paņēmienu, kā ar cirkuļa un lineāla palīdzību konstruēt $1^{\circ}$ lielu leņķi, ja dots $11^{\circ}$ liels leņķis.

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

Atliekot $131$ reizi $11^{\circ}$ lielu leņķi, mēs iegūsim $131 \cdot 11^{\circ}=1441^{\circ}=360^{\circ} \cdot 4+1^{\circ}$ lielu leņķi, jeb $1^{\circ}$ lielu leņķi.


# <lo-sample/> LV.AMO.1974.8.5

Pierādīt, ka katrā trijstūrī mediāna ir lielāka vai vienāda ar bisektrisi, kas vilkta no tās pašas virsotnes.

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

Ja trijstūris nav vienādsānu, tad bisektrise atrodas starp mediānu un augstumu.


# <lo-sample/> LV.AMO.1974.9.1

Divas skudras sāk vienlaicīgi kustēties viena otrai pretī pa taisni. Skudras satikās pēc laika, kas, izsacīts sekundēs, vienāds ar skudru ātrumu starpību, kas izsacīta cm/sek. Līdz satikšanās brīdim viena no skudrām norāpoja $a$ cm. Atrast skudru ātrumus, ja sākumā attālums starp tām bija $D$ cm.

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

Apzīmējam 1. skudras ātrumu ar $v_1$ un 2. skudras ātrumu ar $v_2$. Sastādām vienādojumu sistēmu

$$\begin{cases} \frac{\Delta}{v_1+v_2}=v_1-v_2 \\ v_1(v_1-v_2)=a \end{cases}\Rightarrow \begin{cases} v_1^2-v_2^2=\Delta \\ v_1^2-v_1v_2=a \end{cases}\Rightarrow \frac{v_1}{v_2}=\frac{a}{\Delta-a}\Rightarrow v_1=\frac{av_2}{\Delta-a}.$$

Atbilde: $v_1=\sqrt{\frac{\Delta^2-2\Delta a+a^2}{2a-\Delta}}$, $v_2=\sqrt{\frac{\Delta(\Delta^2-2\Delta a+a^2)}{2a-\Delta}}$.


# <lo-sample/> LV.AMO.1974.9.2

Logs sastāv no taisnstūra un regulāra trijstūra, kas konstruēts uz vienas no taisnstūra malām. Kādai jābūt taisnstūra malu attiecībai, lai pie dotā perimetra loga laukums būtu vislielākais?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmēsim taisnstūra malas ar $x$ un $y$. Tad tā perimetrs ir $2x+3y$, bet loga laukums ir $xy+\frac{y^2\sqrt{3}}{4}$. Tātad jāatrod šīs funkcijas maksimums, ja $2x+3y=c$. Ievietojot, iegūstam, ka jāatrod funkcijas $\left(\frac{c-3y}{2}\right)y+\frac{y^2\sqrt{3}}{4}$ maksimālā vērtība. Tā atrodas punktā $y=\frac{-c}{\sqrt{3}-6}$. Malu attiecība šajā punktā ir $\frac{2}{3-\sqrt{3}}$.


# <lo-sample/> LV.AMO.1974.9.3

Izliektā četrstūrī pastāv sakarība $\angle BAD+\angle CDA=90^{\circ}$. Malu $AD$ un $BC$ viduspunkti ir $M$ un $N$. Pierādīt, ka $MN\geq \frac{1}{2}(AD-BC)$.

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

Pagarināsim malas $AB$ un $DC$ līdz to krustpunktam $K$. Tad $AKD$ ir taisnleņķa trijstūris, un $MK=\frac{1}{2}AD$, $NK=\frac{1}{2}BC$. No trijstūra nevienādības seko, ka

$$MN\geq MK-NK=\frac{1}{2}(AD-BC).$$


# <lo-sample/> LV.AMO.1974.9.4

Atrisināt vienādojumu sistēmu

$$\begin{cases} \sqrt{a-x}-\sqrt{y-x}=\sqrt{y} \\ \sqrt{b-x}+\sqrt{y-x}=\sqrt{y}. \end{cases}$$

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

Pārrakstīsim vienādojumu sistēmu šādā formā:

$$\begin{cases} \sqrt{a-x}=\sqrt{y}+\sqrt{y-x} \\ \sqrt{b-x}=\sqrt{y}-\sqrt{y-x} \end{cases}\quad \text{d.a. } a-x\geq 0,\ b-x\geq 0,\ y\geq 0,\ y-x\geq 0.$$

No nevienādības $\sqrt{y}-\sqrt{y-x}\geq 0$ seko, ka $x\geq 0$. Tātad sistēmai var būt atrisinājumi tikai, ja $a\geq 0$ un $b\geq 0$. Aplūkosim šo gadījumu un sareizināsim abus vienādojumus. Iegūsim

$$\sqrt{(a-x)(b-x)}=x\Rightarrow x=\frac{ab}{a+b}.$$

Ievietojot $x$ vērtību abos vienādojumos un tos saskaitot, iegūsim

$$\sqrt{\frac{a^2}{a+b}}+\sqrt{\frac{b^2}{a+b}}=2\sqrt{y}\Rightarrow y=\frac{a+b}{4}.$$

Pārbaude parāda, ka šī atbilde ir derīga.


# <lo-sample/> LV.AMO.1974.9.5

Koordinātu sākumpunktā atrodas prožektors. No punkta $(a,\ b)$ izrāpo gliemezis un rāpo $1$ vienību uz augšu, $1$ vienību pa labi, $1$ vienību uz augšu, $1$ vienību pa labi u.t.t. Dots, ka $a\geq 0$ un $b\geq 0$. Kādu mazāko leņķi jāapgaismo prožektoram, lai gliemezis paliktu apgaismots bezgalīgi ilgi?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $b\geq a$, tad jāapgaismo leņķis $\operatorname{arctg}\frac{b+1}{a}-45^{\circ}$; ja $b<a$, tad $45^{\circ}-\operatorname{arctg}\frac{b}{a}$.


# <lo-sample/> LV.AMO.1974.10.1

Aprēķināt $\sin 54^{\circ}-\sin 18^{\circ}$.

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

Aplūkosim vienādsānu trijstūri $ABC$ ar leņķiem $\angle A=36^{\circ}$, $\angle B=72^{\circ}$, $\angle C=72^{\circ}$, un novilksim bisektrisi $BD$. Apzīmēsim $DC=1$ un $BC=x$. Tad no trijstūru $ABC$ un $BCD$ līdzības seko vienādība $\frac{x+1}{x}=\frac{x}{1}$, jo $BC=BD=AD$. No šejienes seko, ka $x=\frac{1+\sqrt{5}}{2}$ un $\sin 18^{\circ}=\frac{1}{2}DC:BC=\frac{\sqrt{5}-1}{4}$. Tad

$\sin 54^{\circ}=\cos 36^{\circ}=1-2\sin^2 18^{\circ}=\frac{\sqrt{5}+1}{4}$. Līdz ar to iegūstam, ka

$$\sin 54^{\circ}-\sin 18^{\circ}=\frac{1}{2}.$$


# <lo-sample/> LV.AMO.1974.10.2

Rindā atrodas $1974$ monētas. Viena no tām atrodas ar ciparu, citas - ar ģērboni uz augšu. Ar vienu gājienu atļauts apgriezt otrādi jebkuras $3$ blakus esošās monētas. Vai var panākt, lai visas monētas būtu ar ģērboni uz augšu?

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

Rindā atrodas $3k$ monētas. Sākumā ar ciparu uz augšu atrodas viena monēta. Var pārbaudīt, ka pēc katra pārveidojuma monētu skaits, kas atrodas ar ģerboni uz augšu nedalās ar $3$. Tātad nevar panākt lai visas monētas būtu ar ģerboni uz augšu.


# <lo-sample/> LV.AMO.1974.10.3

Vai eksistē $4$ atsvari, ar kuriem var nosvērt (ne līdzsvarot !) jebkuru veselu kilogramu skaitu no $1$ līdz $42$?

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

Nē tāds svaru komplekts neeksistē. Ja tāds svaru komplekts eksistētu, tad būtu iespējams panākt atsvaru starpību no $-42$ līdz $+42$ - tātad $85$ dažādas vērtības. Taču maksimālais iespējamais atsvaru kombināciju skaits ir $3^4=81$, jo jebkuru no četriem atsvariem var likt vai nu kreisajā pusē, vai labajā, vai neizmantot.


# <lo-sample/> LV.AMO.1974.10.4

Pierādīt, ka $6$ kuba šķautņu viduspunkti atrodas vienā plaknē.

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

Var pierādīt, ka kuba $ABCDA_1B_1C_1D_1$ šķautņu $AB$, $AD$, $BB_1$, $DD_1$, $B_1C_1$, $D_1C_1$ viduspunkti atrodas vienā plaknē.


# <lo-sample/> LV.AMO.1974.10.5

Konstruēt trijstūri, ja dots tā pamats, augstums un divu pamata pieleņķu starpība.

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

Mums jākonstruē trijstūris $ABC$, kuram $AB=a$, augstums $CH=h$ un $\angle CBA-\angle CAB=\alpha$. Caur punktu $C$ vilksim taisni $l$, kas paralēla $AB$, un aplūkosim punktu $B_1$, kas ir simetrisks punktam $B$ attiecībā pret taisni $l$. Tad $\angle B_1CA=180^{\circ}-\alpha$. No šejienes seko konstrukcijas gaita.


# <lo-sample/> LV.AMO.1974.11.1

Trijstūra piramīdā visu šķautņu garumi ir $a$. Sfēra pieskaras visām šķautnēm. Atrast tās sfēras daļas tilpumu, kas atrodas ārpus piramīdas.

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

Prasītais tilpums sastāv no četriem lodes segmentiem. Apzīmēsim ar $R$ lodes rādiusu, ar $d$ attālumu no lodes centra līdz piramīdas skaldnei, ar $H$ nošķeltā segmenta augstumu, ar $r$ šķēluma riņķa rādiusu. Izmantojot Pitagora teorēmu, pakāpeniski aprēķinām

$$R=\frac{1}{\sqrt{8}}a,\quad d=\frac{1}{\sqrt{24}}a,\quad H=\left(\frac{1}{\sqrt{8}}-\frac{1}{\sqrt{24}}\right)a,\quad r=\frac{1}{2\sqrt{3}}a.$$

Izmantojot lodes segmenta tilpuma formulu $V=\frac{\pi H}{6}\left(3r^2+H^2\right)$, aprēķinām prasīto.

Atbilde: prasītais tilpums ir $\frac{3\sqrt{3}-4}{18\sqrt{6}}\pi a^3$.


# <lo-sample/> LV.AMO.1974.11.2

Trijstūra iekšpusē atrodas $k$ punkti. Tie un trijstūra virsotnes neatrodas pa $3$ uz vienas taisnes. Sākam savienot šos $k+3$ punktus ar taisnes nogriežņiem, nepieļaujot nogriežņu krustošanos. To turpinām, kamēr vien iespējams.

**(A)** Pierādīt, ka novilkto nogriežņu skaits nav atkarīgs no vilkšanas kārtības,

**(B)** atrast šo skaitu,

**(C)** vispārināt uzdevumu $n$-stūrim.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindValue
* _questionType:C: QTY_ProveUniversal,QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A), (B)** Procesa beigās viss trijstūris būs sadalīts $s$ trijstūros. Šo trijstūru leņķi atrodas vai nu atzīmētajos $k$ punktos, vai trijstūra virsotnēs. Summējot šos leņķus, iegūstam vienādību $s\cdot 180^{\circ}=k\cdot 360^{\circ}+180^{\circ}$, jeb $s=2k+1$. Apzīmēsim ar $m$ novilkto nogriežņu skaitu; tad, saskaitot visu trijstūru malu skaitu, iegūstam vienādību $3s=2m+3$, no kurienes seko, ka novilkto nogriežņu skaits ir $3k$.

**(C)** Patvaļīga $n$-stūra gadījumā novilkto nogriežņu skaits ir $3k+n-3$.


# <lo-sample/> LV.AMO.1974.11.3

Vai funkciju, kuras grafiks attēlots zīmējumā, var izsacīt kā funkcijas $y=ax$ un periodiskas funkcijas summu, kur $a$ - vesels skaitlis?

![](LV.AMO.1974.11.3.png){ width=250px }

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

Nē, nevar. Funkcijai $f(x)-ax$ būtu jābūt periodiskai, taču tā pieņem vērtību $0$ punktā $0$, bet nepieņems vērtību $0$, ja $x>2$.


# <lo-sample/> LV.AMO.1974.11.4

Plaknē novilktas trīs dažādas riņķa līnijas bez kopīgiem punktiem viena otras ārpusē. Katram pārim novilktas ārējās pieskares. Pierādīt, ka to krustpunkti atrodas uz vienas taisnes.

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

Aplūkojam sfēras, kurām šīs riņķa līnijas ir ekvatori, un novilksim plakni, kas pieskaras visām šīm sfērām. Šī plakne krusto doto plakni pa taisni, uz kuras atrodas visi norādītie krustpunkti.


# <lo-sample/> LV.AMO.1974.11.5

Kāds ir mazākais operāciju skaits $3$ Hanojas torņu gadījumā ar $n$ diskiem uz pirmā torņa?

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

Apzīmēsim nepieciešamo gājienu skaitu, lai pārkrāmētu $n$ diskus, ar $f(n)$. Lai pārkrāmētu $n+1$ disku no pirmā torņa uz otro, mēs vispirms pārkrāmējam $n$ diskus no pirmā torņa uz trešo, tad pārliekam apakšējo disku no pirmā torņa uz otro, un pēc tam pārkrāmējam $n$ diskus no trešā torņa uz otro. Rezultātā iegūstam sakarību

$$f(1)=1,\quad f(n+1)=2f(n)+1.$$

Apzīmēsim $g(n)=f(n)+1$; tad $g(1)=1$ un $g(n+1)=2g(n)$. Tātad $g(n)=2^n$, un prasītais soļu skaits $f(n)$ ir vienāds ar $2^n-1$.
