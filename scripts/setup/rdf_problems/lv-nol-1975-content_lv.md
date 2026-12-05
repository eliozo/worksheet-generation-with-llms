# <lo-sample/> LV.NOL.1975.8.1

Pierādīt, ka $x^3+y^3+z^3=3xyz$, ja $x+y+z=0$.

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

Apgalvojums seko no identitātes

$$
x^3+y^3+z^3-3xyz=(x+y+z)\cdot(x^2+y^2+z^2-xy-xz-yz).
$$


# <lo-sample/> LV.NOL.1975.8.2

Atrisināt vienādojumu:
$$
\sqrt{x^2+6x+9}-2\sqrt{x^2-2x+1}=3.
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

Ievērojot, ka $\sqrt{a^2}=|a|$, vienādojums pārveidojas formā

$$
|x+3|-2\cdot|x-1|=3.
$$

Risinot to ar intervālu metodi, iegūstam atrisinājumus $x_1=\frac{2}{3}$, $x_2=2$.


# <lo-sample/> LV.NOL.1975.8.3

Ilzei tagad ir divas reizes vairāk gadu nekā Dacei bija tad, kad Ilzei bija tik gadu, cik Dacei ir tagad. Kad Dacei būs tik gadu, cik Ilzei ir tagad, tad abām kopā būs $63$ gadu. Cik gadu tagad ir Dacei un cik Ilzei?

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

Ja Ilzei ir $x$ gadu, bet Dacei $y$ gadu, tad pirms $x-y$ gadiem Ilzei bija $y$, bet Dacei $2y-x$ gadi; tātad

$$
x=2\cdot(2y-x).
$$

Pēc $x-y$ gadiem Ilzei būs $2x-y$, bet Dacei $x$ gadi; tātad

$$
2x-y+x=63.
$$

No šiem diviem vienādojumiem iegūstam $x=28$, $y=21$.


# <lo-sample/> LV.NOL.1975.8.4

Paralelograma leņķu bisektrises krustojoties veido četrstūri. Noskaidrot, kāda ir šī četrstūra forma un aprēķināt tā diagonāles, ja paralelograma malas ir $a$ un $b$ (skat. 25.1. zīm.).

![](LV.NOL.1975.8.4.png){ width=250px }

25.1. zīm.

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

Skat. 25.3. zīm.

![](LV.NOL.1975.8.4A.png){ width=250px }

25.3. zīm.

$$
\angle YXV=\angle AXD=180^{\circ}-(\angle XAD+\angle XDA)=
$$

$$
180^{\circ}-\frac{1}{2}(\angle DAB+\angle ADC)=180^{\circ}-\frac{1}{2}\cdot 180^{\circ}=90^{\circ}.
$$

Līdzīgi pierāda, ka arī pārējie četrstūra $XYZV$ leņķi ir taisni; tātad aplūkojamais četrstūris ir taisnstūris.

Tā kā $AX$ ir trijstūra $\triangle DAL$ bisektrise un augstums, tad $DAL$ ir vienādsānu trijstūris un $\triangle DAX=\triangle LAX$.

Līdzīgi pierāda, ka $\triangle BZC=\triangle BZP$ un $\triangle BZC=\triangle SZC$.

No simetrijas seko, ka $\triangle LAX=\triangle SZC$.

Apvienojot šīs vienādības, iegūstam

$$
\triangle LAX=\triangle BZP.
$$

Tātad šo trijstūru augstumi ir vienādi, un $XZ\parallel LB$. Tā kā arī $LX\parallel BZ$, tad četrstūris $LXZB$ ir paralelograms. Tas nozīmē, ka

$$
XZ=LB=AB-AL=AB-AD=a-b.
$$


# <lo-sample/> LV.NOL.1975.8.5

Riņķī novilkta horda $AB$, kas neiet caur centru. Hordas gala punkts $A$ savienots ar riņķa centru $O$, bet otrā gala punktā $B$ novilkta pieskare. No riņķa centra $O$ pret rādiusu $OA$ novilkts perpendikuls, kas krusto hordu punktā $C$, bet pieskari punktā $D$. Pierādīt, ka trijstūris $CDB$ ir vienādsānu (skat. 25.2. zīm.).

![](LV.NOL.1975.8.5.png){ width=150px }

25.2. zīm.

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

Skat. 25.4. zīm.

![](LV.NOL.1975.8.5A.png){ width=150px }

25.4. zīm.

Tā kā $BD$ ir pieskare, tad $OBD$ ir taisnleņķa trijstūris. Tāpēc

$$
\angle DBC=90^{\circ}-\angle ABO=90^{\circ}-\angle OAC=\angle ACO=\angle BCD.
$$

No šejienes seko, ka $CDB$ ir vienādsānu trijstūris.


# <lo-sample/> LV.NOL.1975.9.1

Atrisināt vienādojumu:
$$x^2+\frac{4}{x^2}+6\left(x+\frac{2}{x}\right)=23.$$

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

Ieviesīsim jaunu mainīgo $t=x+\frac{2}{x}$. Tad $x^2+\frac{4}{x^2}=t^2-4$, un iegūstam vienādojumu

$$t^2+6t-27=0\quad\Rightarrow\quad t_1=3,\ t_2=-9.$$

Atbilde: $x\in\left\{1,2,\frac{-9\pm\sqrt{73}}{2}\right\}$.


# <lo-sample/> LV.NOL.1975.9.2

Atrisināt nevienādību:
$$\left|x^2-2x-3\right|<3x-3.$$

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

Risinot nevienādību ar intervālu metodi, iegūstam atbildi

$$x\in(2,5).$$


# <lo-sample/> LV.NOL.1975.9.3

Divas motorlaivas, kuru ātrumi stāvošā ūdenī ir vienādi, divās upēs ar dažādiem straumes ātrumiem nobrauca vienādus attālumus pa straumi, bet pēc tam atgriezās atpakaļ, braucot pret straumi. Kura motorlaiva šo braucienu veic īsāka laikā?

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

Ja motorlaivas ātrums ir $v$, attālums pa upi vienā virzienā — $s$, pirmās upes ātrums — $x$, bet otrās — $y$, tad pirmā motorlaiva brauc

$$\frac{s}{v-x}+\frac{s}{v+x}=\frac{2vs}{v^2-x^2}\ \text{stundas},$$

bet otrā motorlaiva $\frac{2vs}{v^2-y^2}$ stundas.

Ja $x>y$, tad $v^2-x^2<v^2-y^2$ un $\frac{2vs}{v^2-x^2}>\frac{2vs}{v^2-y^2}$.

Tātad ceļu īsākā laikā veica motorlaiva upē ar mazāku straumes ātrumu.


# <lo-sample/> LV.NOL.1975.9.4

Trijstūra divu malu garumi ir $10$ cm un $15$ cm. Pierādīt, ka tā leņķa bisektrise, kuru ietver šīs malas, ir mazāka par $12$ cm.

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

Skat. 25.5. zīm.

![](LV.NOL.1975.9.4A.png){ width=250px }

25.5. zīm.

Pieņemam, ka trijstūrī $ABC$ mala $AB=10$ un mala $BC=15$; $BD$ ir bisektrise. Novelkam $DE\parallel AB$. Tad $\angle BDE=\angle DAB=\angle DBE$; tātad $DEB$ ir vienādsānu trijstūris.

No trijstūra bisektrises īpašības seko vienādība $\dfrac{AD}{DC}=\dfrac{AB}{BC}=\dfrac{2}{3}$.

No Talesa teorēmas $\dfrac{AD}{DC}=\dfrac{BE}{EC}$. Apzīmēsim $BE=x$, tad $EC=15-x$ un

$$
\frac{x}{15-x}=\frac{2}{3}\quad \Rightarrow \quad x=6.
$$

Tātad $BD<BE+EB=6+6=12$.


# <lo-sample/> LV.NOL.1975.9.5

Regulāra trijstūra centrs sakrīt ar centru riņķim, kura rādiuss ir $3$ reizes mazāks par trijstūra malu. Noskaidrot, kādās daļās sadala riņķa līniju tās krustpunkti ar trijstūra malām un aprēķināt trijstūra un riņķa kopīgās daļas laukumu; trijstūra mala ir $a$.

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

Skat. 25.6. zīm.

![](LV.NOL.1975.9.5A.png){ width=250px }

25.6. zīm.

Novelkam perpendikulu $OD$ pret trijstūra malu $AB$. Tad

$$
OD=\frac{1}{3}\cdot DC=\frac{1}{3}\cdot \frac{a\sqrt{3}}{2}=\frac{a\sqrt{3}}{6}.
$$

No dotā $OE=\frac{a}{3}$; tātad $DE=\sqrt{\left(\frac{a}{3}\right)^2-\left(\frac{a\sqrt{3}}{6}\right)^2}=\frac{a}{6}$ un $FE=\frac{a}{3}$.

No šejienes redzams, ka riņķa līnija trijstūra malu sadala $3$ vienādās daļās un arī riņķa līnijas loki ir vienādi.

Trijstūra un riņķa kopīgā daļa sastāv no $3$ regulāriem trijstūriem ar malu $\frac{a}{3}$ un $3$ sektoriem, ar centra leņķi $\frac{\pi}{3}$ (kopā tie veido pusriņķi ar rādiusu $\frac{a}{3}$). Kopīgais laukums ir $\frac{a^2\left(2\pi+3\sqrt{3}\right)}{36}$.


# <lo-sample/> LV.NOL.1975.10.1

Atrisināt vienādojumu sistēmu:
$$
\begin{cases}
\sqrt{\frac{x}{y}}+\sqrt{\frac{y}{x}}=\frac{7}{\sqrt{xy}}+1,\\
\sqrt{x^3y}+\sqrt{xy^3}=78.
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

Pirmo vienādojumu pareizinām ar $\left(\sqrt{xy}\right)^2$ un atņemam otro vienādojumu; iegūstam

$$
xy+7\sqrt{xy}-78=0 \quad \Rightarrow \quad \sqrt{xy}=6.
$$

Izdalot otro vienādojumu ar $\sqrt{xy}$, iegūstam

$$
|x|+|y|=13.
$$

No šejienes ar ievietošanas metodi (un ievērojot, ka skaitļu $x$ un $y$ zīmes ir vienādas) iegūstam atrisinājumus: $\{(-9,-4),(-4,-9),(4,9),(9,4)\}$.


# <lo-sample/> LV.NOL.1975.10.2

Nelietojot tabulas, aprēķināt
$$\sin 10^{\circ}\cdot \sin 50^{\circ}\cdot \sin 70^{\circ}.$$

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

Izpildot pārveidojumus, iegūstam

$$
\sin 10^{\circ}\cdot \sin 50^{\circ}\cdot \sin 70^{\circ}
=\frac{1}{2}\left(\cos 40^{\circ}-\cos 60^{\circ}\right)\sin 70^{\circ}=
$$

$$
\frac{1}{2}\cos 40^{\circ}\sin 70^{\circ}-\frac{1}{4}\sin 70^{\circ}
=\frac{1}{4}\left(\sin 30^{\circ}+\sin 110^{\circ}-\sin 70^{\circ}\right)=
$$

$$
\frac{1}{4}\cdot \sin 30^{\circ}=\frac{1}{8}.
$$


# <lo-sample/> LV.NOL.1975.10.3

Ģeometriskās progresijas pirmo trīs locekļu summa ir $3{,}5$, bet šo locekļu kvadrātu summa ir $5{,}25$. Atrast progresijas pirmo locekli un kvocientu.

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

Dotās progresijas pirmo locekli apzīmējam ar $a$, bet tās kvocientu ar $q$. Iegūstam vienādojumu sistēmu

$$
\begin{cases}
a\cdot \left(1+q+q^2\right)=3{,}5,\\
a^2\cdot \left(1+q^2+q^4\right)=5{,}25.
\end{cases}
$$

Pirmo vienādojumu kāpinām kvadrātā un atņemam no tā otro; iegūstam

$$
2a^2q\left(1+q+q^2\right)=7.
$$

Izdalot šo vienādību ar pirmo vienādojumu, iegūstam,

$$
2aq=2.
$$

Ievietojot $a=\frac{1}{q}$ pirmajā vienādojumā, iegūstam

$$
1+q+q^2=3{,}5\cdot q \quad \Rightarrow \quad q\in\left\{\frac{1}{2},2\right\}.
$$

Atbilde: $a_1=2, q_1=\frac{1}{2};\quad a_2=\frac{1}{2}, q_2=2.$


# <lo-sample/> LV.NOL.1975.10.4

Pierādīt, ka jebkuru izliektu četrplakņu kaktu var šķelt ar plakni tā, ka šķēlumā izveidojas paralelograms.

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

Skat. 25.7. zīm.

![](LV.NOL.1975.10.4A.png){ width=200px }

25.7. zīm.

Četrplakņu kakta virsotni apzīmēsim ar $S$ un kakta šķautnes ar $a, b, c, d$.

Plakņu $Sab$ un $Scd$ šķēluma taisni apzīmēsim ar $l$, bet plakņu $Sad$ un $Sbc$ šķēluma taisni ar $t$.

Caur patvaļīgu taisnes $a$ punktu $A$ vilksim plakni, kas paralēla taisnēm $l$ un $t$. Tās krustpunkti ar pārējiem četrplakņu kakta stariem apzīmēti ar $B, C$ un $D$.

Tad $AB\parallel l\parallel CD$ un $AD\parallel t\parallel BC$. Tātad $ABCD$ ir paralelograms.


# <lo-sample/> LV.NOL.1975.10.5

Konstruēt riņķa līniju, kas pieskaras dotai taisnei dotajā punktā un dotai riņķa līnijai.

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

Skat. 25.8. zīm.

![](LV.NOL.1975.10.5A.png){ width=250px }

25.8. zīm.

Caur doto taisnes punktu $A$ velkam perpendikulāru taisni un uz tās atzīmējam punktu $B$, lai $AB$ būtu vienāds ar dotā riņķa rādiusu. Tālāk savienojam $B$ ar $O$ un velkam nogriežņa $BO$ vidusperpendikulu $XD$. Punkts $D$ būs meklējamās riņķa līnijas centrs.

Tiešām, no konstrukcijas gaitas seko, ka $BDO$ ir vienādsānu trijstūris; tātad

$$DA=DB-AB=DO-r=DY.$$

Tas nozīmē, ka riņķa līnija, kuras centrs ir punkts $D$ un rādiuss $DA$ pieskaras gan dotajai taisnei punktā $A$ gan dotajai riņķa līnijai.


# <lo-sample/> LV.NOL.1975.11.1

Atrast visus četrciparu skaitļus, kas vienādi ar savas ciparu summas 4. pakāpi.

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

Apzīmējam meklējamā skaitļa $x$ ciparu summu ar $S(x)$. Tā kā $5^4=625$ un $10^4=10000$, bet $x$ ir četrciparu skaitlis, tad $6 \le S(x) \le 9$. Pārbaudot skaitļus $6^4, 7^4, 8^4, 9^4$ redzam, ka der tikai skaitlis $7^4=2401=(2+4+0+1)^4$.


# <lo-sample/> LV.NOL.1975.11.2

Pierādīt, ka trijstūra mediānu krustpunkts atrodas vistuvāk trijstūra garākajai malai.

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

Trijstūra mediānu krustpunkta attālums līdz trijstūra malai ir vienāds ar $\frac{1}{3}$ no atbilstošā augstuma; tātad jāpierāda, ka pret garāku trijstūra malu atrodas īsāks augstums. Tiešām, ja $a>b$, tad $h_a=\frac{2S}{a}<\frac{2S}{b}=h_b$.


# <lo-sample/> LV.NOL.1975.11.3

Četrstūra piramīdas pamats ir taisnstūris ar malām $a$ un $b$. Piramīdas augstums ir $H$, un tas iet caur pamata diagonāļu krustpunktu. Atrast attālumu starp piramīdas apotēmu un pamata diagonāli.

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

Skat. 25.9. zīm.

![](LV.NOL.1975.11.3A.png){ width=300px }

25.9. zīm.

Attālumu starp apotēmu $ST$ un pamata diagonāli $CB$ meklē kā augstumu $OY$ trijstūrī $SOX$. Tā kā $OX$ ir puse no trijstūra $ABC$ augstuma, tad

$$
OX=\frac{a \cdot b}{2\sqrt{a^2+b^2}} \text{ un}
$$

$$
OY=\frac{OX \cdot H}{\sqrt{OX^2+H^2}}=\frac{H \cdot a \cdot b}{\sqrt{a^2 \cdot b^2+4 \cdot H^2(a^2+b^2)}}.
$$

Redzam, ka attālums nav atkarīgs no apotēmas un diagonāles izvēles.


# <lo-sample/> LV.NOL.1975.11.4

Dots, ka $\sin 2x=\frac{1}{2}$. Kādas vērtības var pieņemt izteiksme

$$
\sin^3 x+9\sin^2 x\cos x+9\sin x\cos^2 x+\cos^3 x\ ?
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

Dotā izteiksme $S$ pārveidojas formā

$$
(\sin x+\cos x)\cdot(1+4\sin 2x).
$$

Tā kā $(\sin x+\cos x)^2=1+\sin 2x$, tad

$$
S=\pm\sqrt{1+\sin 2x}\cdot(1+4\sin 2x)=\pm 3\sqrt{\frac{3}{2}}.
$$


# <lo-sample/> LV.NOL.1975.11.5

Atrisināt nevienādību:

$$
\frac{x^3+2x}{x-4}>-1.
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

Izpildot ekvivalentus pārveidojumus, iegūstam

$$
\frac{x^3+2x}{x-4}>-1 \Longleftrightarrow \frac{x^3+3x-4}{x-4}>0 \Longleftrightarrow
$$

$$
\frac{(x-1)(x^2+x+4)}{x-4}>0.
$$

Tā kā $x^2+x+4>0$ visiem $x$, tad ar intervālu metodi atrisinām nevienādību

$$
\frac{x-1}{x-4}>0.
$$

Atbilde: $x\in(-\infty,1)\cup(4,\infty)$.
