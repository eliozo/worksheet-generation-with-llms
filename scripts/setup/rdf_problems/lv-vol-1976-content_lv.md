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
