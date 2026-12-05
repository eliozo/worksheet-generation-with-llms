# <lo-sample/> LV.VOL.1976.8.1

Aritmētiskajā progresijā $a_p=q^2$, $a_q=p^2$, $p$, $q$ -- dotie naturālie skaitļi, $a_n$ -- progresijas $n$-tais loceklis.

**(A)** Aprēķināt $a_{50}$, ja $p=5$, $q=9$.

**(B)** Izteikt vispārīgajā veidā $a_n$ atkarībā no $p$, $q$, $n$.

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

**(A)** No vienādībām $a_p=a_1+(p-1)d$, $a_q=a_1+(q-1)d$ seko, ka

$$d=\frac{a_q-a_p}{q-p}=-(p+q),\quad a_n=p^2+pq+q^2-n(p+q).$$

Ja $n=50$, $p=5$, $q=9$, tad $a_{50}=-549$.

**(B)** Vispārīgajā veidā
$$a_n=p^2+pq+q^2-n(p+q).$$


# <lo-sample/> LV.VOL.1976.8.2

Krava iesaiņota vairākās kastēs. Tās svars kopā ar taru ir $13{,}5$ t. Katras pilnas kastes svars nepārsniedz $350$ kg. Pierādīt, ka šo kravu var pārvest ar $11$ pusotras tonnas mašīnām, veicot ar katru tikai vienu reisu.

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

Vispirms piekrauj $8$ mašīnas, pie kam, tiklīdz kastu kopsvars mašīnā pārsniedz $1{,}5$ t, tā $1$ kasti noceļ un atstāj pie mašīnas. Iekrauto kastu svars kopā ar tām, kas noliktas pie mašīnas, ir ne mazāks par $12$ t. Atlikušās kastes, kuru kopsvars nepārsniedz $1{,}5$ t, iekrauj $9$. mašīnā, bet pie mašīnām atstāto $8$ kastu svars nepārsniedz $2{,}8$ t, tādēļ tās pa $4$ iekrauj atlikušās $2$ mašīnās.


# <lo-sample/> LV.VOL.1976.8.3

Trijstūrī $ABC$ dotas malas $AC=b$, $AB=c$ un zināms, ka $\angle A=2\angle B$. Aprēķināt $BC$.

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

Leņķa $A$ bisektrise $AD$ atšķeļ trijstūri $DAC$, līdzīgu dotajam. Apzīmē $BC=a$, $AD=x$. No trijstūru līdzības seko $a:b=c:x=b:(a-x)$, no kurienes $x=\frac{bc}{a}$ un $a=\sqrt{b(b+c)}$.


# <lo-sample/> LV.VOL.1976.8.4

Atrast un attēlot koordinātu plaknē visu to punktu kopu, kuru koordinātas apmierina nevienādību $|x+1|-|y-1|<1$.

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

Atrisinājums parādīts 26.1. zīmējumā.

![](LV.VOL.1976.8.4A.png){ width=300px }

26.1. zīm.


# <lo-sample/> LV.VOL.1976.8.5

Šaurleņķa trijstūrī $ABC$ dots tāds punkts $P$, ka

$\angle APB=\angle ACB+60^{\circ}$, $\angle BPC=\angle BAC+60^{\circ}$, $\angle CPA=\angle CBA+60^{\circ}$.

Pierādīt, ka punkti, kuros nogriežņu $AP$, $BP$, $CP$ pagarinājumi aiz punkta $P$ krustojas ar trijstūrim $ABC$ apvilkto riņķa līniju, ir vienādmalu trijstūra virsotnes.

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

Apzīmēsim trijstūrim $ABC$ apvilktās riņķa līnijas krustpunktus ar stariem $AP$, $BP$, $CP$ atbilstoši ar $A_1$, $B_1$, $C_1$. No ievilkto leņķu īpašības seko vienādības:
$$
\angle B_1A_1C_1=\angle ABB_1+\angle ACC_1=(180^{\circ}-\angle APB-\angle BAP)+(180^{\circ}-\angle APC-\angle PAC)=
$$
$$
=360^{\circ}-(\angle ACB+60^{\circ})-(\angle ABC+60^{\circ})-\angle BAC=240^{\circ}-(\angle ACB+\angle ABC+\angle BAC)=60^{\circ}.
$$
Analogi pierāda, ka $\angle A_1B_1C_1=\angle A_1C_1B_1=60^{\circ}$. Tātad aplūkojamais trijstūris ir vienādmalu trijstūris.


# <lo-sample/> LV.VOL.1976.9.1

Jānītim jārisina vienādojums, kuram labajā pusē ir sešu ciparu skaitlis. Nejauši uz šī skaitļa uzkrīt tintes traips, tādēļ divi vidējie cipari kļuva nesalasāmi. Palīdziet Jānītim noskaidrot, kādiem jābūt šiem cipariem, ja zināms, ka vienādojuma atrisinājums ir vesels skaitlis un vienādojums ir $37(72+3x)=14{\ast}{\ast}45$.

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

No dotā seko, ka $14{\ast}{\ast}45=111y$. Redzam, ka $y$ ir četrciparu skaitlis $1z95$, ($z=2$ vai $z=3$). Pārbaudot redzam, ka der vienīgi vērtība $z=2$. Nesalasāmie cipari ir $3$ un $7$.


# <lo-sample/> LV.VOL.1976.9.2

No daļas $\frac{a}{b}$ atļauts iegūt jebkuru no trim daļām $\frac{a+b}{b}$, $\frac{a-b}{b}$ un $\frac{b}{a}$. Vai ir iespējams ar šīm operācijām no daļas $\frac{1}{2}$ iegūt $\frac{67}{91}$? Ja iespējams, tad parādīt, kā to izdarīt.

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

Tas ir iespējams. Piemēram,
$$
\frac{1}{2}\to\frac{2}{1}\to\frac{3}{1}\to\frac{4}{1}\to\frac{1}{4}\to\frac{5}{4}\to\frac{4}{5}\to\frac{9}{5}\to\frac{14}{5}\to\frac{19}{5}\to\frac{5}{19}\to\frac{24}{19}\to\frac{19}{24}\to\frac{43}{24}\to
$$
$$
\frac{67}{24}\to\frac{24}{67}\to\frac{91}{67}\to\frac{67}{91}.
$$
Pārveidojumu gaitu iegūst, izdarot attiecīgās operācijas pretējā kārtībā.


# <lo-sample/> LV.VOL.1976.9.3

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
\left(x^2+y^2\right)\frac{x}{y}=6,\\
\left(x^2-y^2\right)\frac{y}{x}=1.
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

Apzīmējam $\frac{x}{y}=z$. No sistēmas $x^2+y^2=\frac{6}{z}$, $x^2-y^2=z$ iegūstam $x^2=\frac{3}{z}+\frac{z}{2}$, $y^2=\frac{3}{z}-\frac{z}{2}$. Izdalot pirmo vienādojumu ar otro, iegūstam vienādojumu $z^4-5z^2+6=0$. Tā kā $z>0$, tad $z\in\{\sqrt{2},\sqrt{3}\}$. No šejienes iegūstam sistēmas atrisinājumus.

Atbilde: $\left\{\left(\sqrt[4]{8},\sqrt[4]{2}\right),\left(-\sqrt[4]{8},-\sqrt[4]{2}\right),\left(0{,}5\sqrt[4]{108},0{,}5\sqrt[4]{12}\right),\left(-0{,}5\sqrt[4]{108},-0{,}5\sqrt[4]{12}\right)\right\}$.


# <lo-sample/> LV.VOL.1976.9.4

Izliekta četrstūra nogriežņu garumu summa, kuri savieno četrstūra pretējo malu viduspunktus, ir vienāda ar pusperimetru. Pierādīt, ka šis četrstūris ir paralelograms.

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

Apzīmēsim doto četrstūri ar $ABCD$ un tā malu viduspunktus ar $E$, $F$, $G$, $H$ ($E\in AB$, $F\in CD$, $G\in BC$, $H\in DA$). Pēc vektoru saskaitīšanas likuma
$$
\overline{EF}=\overline{EB}+\overline{BC}+\overline{CF}=\overline{EA}+\overline{AD}+\overline{DF},
$$
vai
$$
\overline{EF}=0{,}5\left(\overline{EB}+\overline{BC}+\overline{CF}+\overline{EA}+\overline{AD}+\overline{DF}\right)=0{,}5\left(\overline{BC}+\overline{AD}\right).
$$
Analogi $\overline{GH}=0{,}5\left(\overline{BA}+\overline{CD}\right)$. Tā kā vektoru summas modulis ir mazāks vai vienāds ar vektoru moduļu summu, tad
$$
\left|\overline{EF}\right|\le 0{,}5\left(\left|\overline{BC}\right|+\left|\overline{AD}\right|\right),\quad \left|\overline{GH}\right|\le 0{,}5\left(\left|\overline{BA}\right|+\left|\overline{CD}\right|\right),
$$
pie kam vienādība ir tad un tikai tad, ja $\overline{BC}\uparrow\uparrow\overline{AD}$ un $\overline{BA}\uparrow\uparrow\overline{CD}$. Abas nevienādības saskaitot dabū
$$
|EF|+|GH|\le 0{,}5(|AB|+|BC|+|CD|+|DA|)=0{,}5P,
$$
kur $P$ -- četrstūra perimetrs. Uzdevumā dots, ka $|EF|+|GH|=0{,}5P$, tātad dotais četrstūris ir paralelograms.


# <lo-sample/> LV.VOL.1976.9.5

Plaknē doti pieci punkti, no kuriem nekādi trīs neatrodas uz vienas taisnes. Jebkuri divi no šiem punktiem savienoti viens ar otru vai nu ar sarkanu, vai zilu nogriezni tā, ka nekādi trīs vienas krāsas nogriežņi neveido trijstūri. Pierādīt, ka no katra punkta iziet tieši divi zili nogriežņi, turklāt vienas krāsas nogriežņi veido slēgtu līniju, kura satur visus piecus punktus. Parādīt, kādā veidā šī savienošana ir iespējama.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka no viena punkta $A$ iziet vairāk par diviem vienas (sarkanas) krāsas nogriežņiem $AB$, $AC$, $AD$. Tad, vai nu trijstūrim $BCD$ visas malas ir zilas, vai nu veidojas sarkans trijstūris ar virsotni punktā $A$.

Tātad no katra punkta iziet ne vairāk kā divi vienas krāsas nogriežņi. Tā kā no katra punkta pavisam iziet četri nogriežņi, tad no katra punkta iziet tieši divi zili un tieši divi sarkani nogriežņi. Līdz ar to vienas krāsas nogriežņi veido slēgtu līniju, kura satur visus piecus punktus.

Norādītā savienošana ir iespējama, ja regulāra piecstūra malas nokrāso zilas, bet diagonāles sarkanas.


# <lo-sample/> LV.VOL.1976.10.1

Aprēķināt izteiksmes $2^{\sqrt{\log_2 3}}-3^{\sqrt{\log_3 2}}$ skaitlisko vērtību, nelietojot tabulas.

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

Izdarot identiskus pārveidojumus, iegūstam

$$
2^{\sqrt{\log_2 3}}-3^{\sqrt{\log_3 2}}
=
2^{\sqrt{\log_2 3}}-\left(2^{\log_2 3}\right)^{\sqrt{\log_3 2}}
=
2^{\sqrt{\log_2 3}}-2^{\log_2 3\cdot\sqrt{\frac{1}{\log_2 3}}}
=
2^{\sqrt{\log_2 3}}-2^{\sqrt{\log_2 3}}=0.
$$


# <lo-sample/> LV.VOL.1976.10.2

Dota kaste ar pūdercukuru, svari un $1\text{ g}$ atsvars. Kā ar vismazāko svēršanu skaitu var nosvērt $1\text{ kg}$ cukura?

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

To var izdarīt ar desmit svēršanām, atsverot pakāpeniski $1\text{ g}$, $2\text{ g}$, $4\text{ g}$, $8\text{ g}$, $16\text{ g}$, $31\text{ g}$, $63\text{ g}$, $125\text{ g}$, $250\text{ g}$, $500\text{ g}$. Kopā tas dod $1\text{ kg}$ cukura.

Ar indukciju pierāda, ka ar $n$ svēršanām var nosvērt ne vairāk kā $2^n-1\text{ g}$ cukura. Tātad ar $9$ svēršanām $1\text{ kg}$ cukura nosvērt nevar.


# <lo-sample/> LV.VOL.1976.10.3

No daļu pāra $\left(\frac{a}{b},\frac{c}{d}\right)$ ir iespējams iegūt jebkuru no trijiem daļu pāriem $\left(\frac{a+b}{b},\frac{c+d}{d}\right)$, $\left(\frac{a-b}{b},\frac{c-d}{d}\right)$ un $\left(\frac{b}{a},\frac{d}{c}\right)$. Vai iespējams no pāra $\left(\frac{1}{2},\frac{3}{4}\right)$ iegūt pāri $\left(\frac{5}{6},\frac{7}{8}\right)$?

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

Jā, var. Piemēram, var rīkoties šādi:

$$
\left(\frac{1}{2},\frac{3}{4}\right)\to
\left(\frac{2}{1},\frac{4}{3}\right)\to
\left(\frac{1}{1},\frac{1}{3}\right)\to
\left(\frac{1}{1},\frac{3}{1}\right)\to
\left(\frac{2}{1},\frac{4}{1}\right)\to
\left(\frac{3}{1},\frac{5}{1}\right)\to
\left(\frac{4}{1},\frac{6}{1}\right)\to
\left(\frac{5}{1},\frac{7}{1}\right)\to
\left(\frac{1}{5},\frac{1}{7}\right)\to
\left(\frac{6}{5},\frac{8}{7}\right)\to
\left(\frac{5}{6},\frac{7}{8}\right).
$$


# <lo-sample/> LV.VOL.1976.10.4

Vienādsānu trijstūra pamata leņķis ir $2\alpha$. Caur sānu malas viduspunktu vilkta taisne, kas veido ar to leņķi $\alpha$. Aprēķināt trijstūra daļu laukumu attiecību, kādos to sadala šī taisne. Kādam jābūt $\alpha$, lai šī attiecība būtu $7:1$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue,QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Atkarībā no novilktās taisnes virziena un tā, kuru trijstūra malu tā krusto, iespējami trīs gadījumi. Trijstūra daļu laukumu attiecība šajos gadījumos ir

$$
\frac{\sin\alpha}{4\sin3\alpha-\sin\alpha},\quad
\frac{\sin\alpha\sin2\alpha}{4\sin4\alpha\sin3\alpha-\sin2\alpha\sin\alpha},\quad
\frac{\sin\alpha}{4\sin5\alpha+\sin\alpha}.
$$

Laukumu attiecība ir $7:1$, ja $\alpha=\frac{\pi}{6}$.


# <lo-sample/> LV.VOL.1976.10.5

Vai kubu ar izmēriem $6\cdot6\cdot6$ var uzbūvēt no $27$ ķieģeļiem, kuriem ir taisnstūra paralēlskaldņa forma, bet izmēri ir $1\cdot2\cdot4$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pierādīsim, ka to nevar izdarīt. Pieņemsim no pretējā, ka kubu $6\times6\times6$ no norādītajiem ķieģeļiem var uzbūvēt. Sadalīsim šo kubu kubiņos ar izmēriem $1\times1\times1$.

Pieņemsim, ka sākumā visi kubiņi ir balti. Nokrāsosim dažus no tiem melnus šādā veidā:

**(A)** nokrāsojam melnus visus kubiņus, kas atrodas $1.$, $3.$ un $5.$ slānī, skatoties no apakšas,

**(B)** nokrāsojam melnus visus kubiņus, kas atrodas $1.$, $3.$ un $5.$ slānī, skatoties no kreisās puses,

**(C)** nokrāsojam melnus visus kubiņus, kas atrodas $1.$, $3.$ un $5.$ slānī, skatoties no priekšas.

Paliek $27$ balti kubiņi. Viegli redzēt, ka katrs ķieģelis, no kuriem uzbūvēts lielais kubs, satur $0$, $2$ vai $4$ baltos kubiņus; tātad kopējam skaitam jābūt pāra skaitlim. Iegūtā pretruna pierāda, ka kubu no norādītajiem ķieģeļiem uzbūvēt nevar.


# <lo-sample/> LV.VOL.1976.11.1

Plaknē dotas divas vienādas riņķa līnijas ar rādiusu $R$, kas savstarpēji pieskaras. Katrā riņķa līnijā ievilkts regulārs sešstūris. Atrast visu to nogriežņu kvadrātu summu, kas savieno viena sešstūra virsotnes ar otra sešstūra virsotnēm.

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

*Lemma.* Ja $O$ ir nogriežņa $AB$ viduspunkts, tad $MA^2+MB^2=2\cdot MO^2+\frac{1}{2}AB^2$.

Pierādījums seko no teorēmas par paralelograma diagonāļu kvadrātu summu.

Izmantojot lemmu, aprēķinām, ka visu nogriežņu kvadrātu summa ir vienāda ar $216R^2$.


# <lo-sample/> LV.VOL.1976.11.2

Taisnstūra paralēlskaldnī $ABCDA_1B_1C_1D_1$ ir zināms, ka $AB=a$, $AD=b$, $AA_1=c$. Atrast divplakņu kakta leņķi starp plaknēm $AB_1D_1$ un $ABC_1D_1$.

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

Atbilde: $\alpha=\operatorname{arctg}\frac{bc}{a\sqrt{b^2+c^2}}$.


# <lo-sample/> LV.VOL.1976.11.3

Atrast visus naturālos skaitļus $n$, kuriem skaitļa $2^n$ ciparu summa ir $5$.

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

Ja skaitļa $2^n$ ciparu summa ir $5$, tad tā pēdējais cipars var būt $2$ vai $4$. Ja pēdējais cipars ir $4$, tad skaitlis uzrakstāms formā $10\ldots04$. Šāds skaitlis nedalās ar $8$ un nav divnieka pakāpe. Ja skaitļa pēdējais cipars ir $2$, tad jāaplūko vairāki gadījumi, atkarībā no priekšpēdējā cipara.

Atbilde: $n=5$; $2^n=32$.


# <lo-sample/> LV.VOL.1976.11.4

Kādām $x$ un $y$ vērtībām izteiksme

$$
\left(2\cos t+\frac{1}{2}\cos x\cos y\right)\cos x\cos y+\cos x-\cos y+\cos 2t
$$

ir lielāka par $-1$ visām $t$ vērtībām? Attēlot koordinātu plaknē atbilstošos punktus $(x,y)$.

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

Doto izteiksmi var pārveidot formā: $S=\frac{1}{2}(2\cos t+\cos x\cos y)^2+\cos x-\cos y-1$. Tā kā vienmēr iespējams atrast $t$ vērtību, lai $2\cos t+\cos x\cos y$ būtu vienāda ar nulli, tad uzdevuma nosacījumi izpildīsies visiem $(x,y)$, kuriem izpildās nevienādība $\cos x-\cos y>0$.


# <lo-sample/> LV.VOL.1976.11.5

Pierādīt nevienādību $2^{\sin x}+2^{\cos x}\ge 2^{1-\frac{1}{\sqrt{2}}}$.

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

No nevienādības starp vidējo aritmētisko un vidējo ģeometrisko seko, ka

$$2^{\sin x}+2^{\cos x}\ge 2\sqrt{2^{\sin x}2^{\cos x}}=2^{1+\frac{\sin x+\cos x}{2}}.$$

Tātad mums ir jāpierāda, ka

$$1+\frac{\sin x+\cos x}{2}\ge 1-\frac{1}{\sqrt{2}},\ \text{jeb}\ \sin x+\cos x\ge -\sqrt{2}.$$

Bet $\sin x+\cos x=\sqrt{2}\left(\frac{1}{\sqrt{2}}\sin x+\frac{1}{\sqrt{2}}\cos x\right)=\sqrt{2}\sin\left(x+\frac{\pi}{4}\right)\ge -\sqrt{2}$,

ko arī vajadzēja pierādīt.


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
