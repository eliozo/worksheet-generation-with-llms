# <lo-sample/> LV.VOL.1994.9.1

Dota kvadrātfunkcija $y=x^2+px+q$, kur $p$ un $q$ ir pāra skaitļi. Zināms, ka visiem veseliem $x$ pastāv nevienādība $y\geq 0$.

Pierādīt, ka nevienādība $y\geq 0$ pastāv visiem $x$ (ne tikai veseliem).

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

Pārveidojot iegūstam

$$
x^2+px+q=\left(x+\frac{p}{2}\right)^2+\left(q-\frac{p^2}{4}\right).
$$

Tā kā $p$ ir pāra skaitlis, tad $\frac{p}{2}$ ir vesels skaitlis. Tāpēc pie $x=-\frac{p}{2}$ $y$ jābūt lielākam vai vienādam ar $0$. Tas nozīmē, ka $\left(q-\frac{p^2}{4}\right)\ge 0$.

Visiem $x$ izpildās $\left(x+\frac{p}{2}\right)^2\ge 0$. Tāpēc visiem $x$ arī $\left(x+\frac{p}{2}\right)^2+\left(q-\frac{p^2}{4}\right)\ge 0$, t.i.,

$$x^2+px+q\ge 0.$$


# <lo-sample/> LV.VOL.1994.9.2

Uz izliekta četrstūra $ABCD$ malām $AB$, $BC$, $CD$, $DA$ ņemti atbilstoši punkti $M$, $N$, $K$, $L$. Riņķa līnijas, kas apvilktas ap trijstūriem $AML$, $BNM$, $CNK$, krustojas punktā $O$ četrstūra iekšpusē.

Pierādīt, ka punkti $D$, $L$, $K$, $O$ atrodas uz vienas riņķa līnijas.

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

Tā kā četrstūris $AMOL$ ir ievilkts riņķa līnijā, tad $\angle A+\angle MOL=180^{\circ}$,

$$\angle MOL=180^{\circ}-\angle A.$$

Līdzīgi $\angle MON=180^{\circ}-\angle B$ un $\angle NOK=180^{\circ}-\angle C$.

![](LV.VOL.1994.9.2A.png){ width=250px }

44.3. zīm.

Tātad

$$
\angle KOL+\angle D=\left[360^{\circ}-(180^{\circ}-\angle A)-(180^{\circ}-\angle B)-(180^{\circ}-\angle C)\right]+\angle D=
$$

$$
=(\angle A+\angle B+\angle C+\angle D)-180^{\circ}=360^{\circ}-180^{\circ}=180^{\circ}
$$

un ap četrstūri $LOKD$ var apvilkt riņķa līniju.


# <lo-sample/> LV.VOL.1994.9.3

Pierādīt, ka visiem naturāliem $n$ skaitlis $n^5-n$ dalās ar $30$. Kādiem naturāliem $n$ skaitlis $n^5-n$ dalās ar $120$?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pārbaudot pēc moduļiem $2$, $3$, $5$, redzam, ka $n^5-n$ vienmēr dalās ar šiem skaitļiem. Piemēram, pēc moduļa $3$:

$$0^5-0=0\pmod{3},\quad 1^5-1\equiv 0\pmod{3},\quad 2^5-2=30\equiv 0\pmod{3}.$$

Tātad skaitlis vienmēr dalās ar $30$.

$120=8\cdot 15$, $8$ un $15$ ir savstarpēji pirmskaitļi.

Tā kā $n^5-n$ dalās ar $30$, tad $n^5-n$ vienmēr dalās ar $15$. Atliek noskaidrot, kad $n^5-n$ dalās ar $8$.

Uzrakstām $n^5-n$ vērtību tabulu pēc moduļa $8$:

$$n\equiv 0\pmod{8},\quad n^5-n\equiv 0\pmod{8};$$

$$n\equiv 1\pmod{8},\quad n^5-n\equiv 0\pmod{8};$$

$$n\equiv 2\pmod{8},\quad n^5-n\equiv 6\pmod{8};$$

$$n\equiv 3\pmod{8},\quad n^5-n\equiv 0\pmod{8};$$

$$n\equiv 4\pmod{8},\quad n^5-n\equiv 4\pmod{8};$$

$$n\equiv 5\pmod{8},\quad n^5-n\equiv 0\pmod{8};$$

$$n\equiv 6\pmod{8},\quad n^5-n\equiv 2\pmod{8};$$

$$n\equiv 7\pmod{8},\quad n^5-n\equiv 0\pmod{8}.$$

Redzam, ka prasītais izpildās, ja $n$, dalot ar $8$, dod atlikumus $0$, $1$, $3$, $5$, $7$.


# <lo-sample/> LV.VOL.1994.9.4

Pierādīt, ka katru daudzstūri var sagriezt platleņķa trijstūros.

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

Katru daudzstūri sagriežam trijstūros. Katru no šiem trijstūriem sagriežam platleņķa trijstūros, savienojot tajā ievilktās riņķa līnijas centru ar trijstūra virsotnēm. Pierādiet, ka visi leņķi pie ievilktās riņķa līnijas centra ir plati.


# <lo-sample/> LV.VOL.1994.9.5

Sešos grozos atrodas attiecīgi $31$, $32$, $33$, $34$, $35$, $36$ konfektes. Ar vienu gājienu atļauts no pieciem groziem paņemt pa vienai konfektei un ielikt tās sestajā. Vai var panākt, lai visas konfektes vienlaikus atrastos vienā vai divos grozos?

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

Nē, nevar. Katrs gājiens izmaina konfekšu skaita paritāti visos grozos. Tātad vienmēr nepāra skaits konfekšu būs $3$ grozos (kā sākumā).

Ja visas konfektes atrastos vienā grozā, tad tikai vienā grozā būtu nepāra skaits konfekšu. Ja visas konfektes atrastos divos grozos, tad, tā kā kopējais konfekšu skaits ir nepāra, tieši vienā no šiem diviem groziem būtu nepāra skaits konfekšu. Tātad arī šajā gadījumā nepāra skaits konfekšu būtu tikai vienā grozā. Pretruna.


# <lo-sample/> LV.VOL.1994.10.1

Vienādojuma $x^2+px+q=0$ saknes ir $2p$ un $2q$. Atrast $p$ un $q$.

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

No Vjeta teorēmas iegūstam:

$$
\begin{cases}
2p+2q=-p,\\
4pq=q.
\end{cases}
$$

No pirmās vienādības seko, ka $p=-\frac{2}{3}q$.

No otrās vienādības seko, ka $q=0$ vai $p=\frac{1}{4}$.

Pirmajā gadījumā iegūstam $p=q=0$, otrajā — $p=\frac{1}{4}$, $q=-\frac{3}{8}$.

Pārbaude rāda, ka atrisinājumi der.


# <lo-sample/> LV.VOL.1994.10.2

Četras riņķa līnijas krustojas, kā parādīts 44.1. zīmējumā.

![](LV.VOL.1994.10.2.png){ width=250px }

44.1. zīm.

Zināms, ka ap četrstūri $ABCD$ var apvilkt riņķa līniju. Pierādīt, ka arī ap četrstūri $MNKL$ var apvilkt riņķa līniju.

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

Skat. 44.4. zīm.

![](LV.VOL.1994.10.2A.png){ width=250px }

44.4. zīm.

Ievērojam, ka

$$
\angle MNK + \angle MLK = 360^{\circ} - (\angle BNM + \angle BNK) + 360^{\circ} - (\angle DLM + \angle DLK) =
$$

$$
720^{\circ} - (180^{\circ} - \angle BAM + 180^{\circ} - \angle BCK) - (180^{\circ} - \angle DAM + 180^{\circ} - \angle DCK) =
$$

$$
\angle BAM + \angle BCK + \angle DAM + \angle DCK = \angle BAD + \angle BCD .
$$

Līdzīgi pierāda, ka

$$
\angle NML + \angle NKL = \angle ABC + \angle ADC .
$$

Tā kā ap četrstūri $ABCD$ var apvilkt riņķa līniju, tad

$$
\angle ABC + \angle ADC = \angle BAD + \angle BCD = 180^{\circ}.
$$

No šejienes

$$
\angle NML + \angle NKL = \angle MNK + \angle MLK = 180^{\circ},
$$

un ap četrstūri $MNKL$ var apvilkt riņķa līniju.


# <lo-sample/> LV.VOL.1994.10.3

Pierādīt, ka skaitli $2n$ var izsacīt kā divu veselu skaitļu kvadrātu summu tad un tikai tad, kad skaitli $n$ var izsacīt kā divu veselu skaitļu kvadrātu summu ($n$ — patvaļīgs naturāls skaitlis).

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

Ja skaitli $n$ var izsacīt kā divu veselu skaitļu kvadrātu summu, tad $n = x^2 + y^2$. Tad

$$
(x + y)^2 + (x - y)^2 = 2(x^2 + y^2) = 2n.
$$

Ja skaitli $2n$ var izsacīt kā divu veselu skaitļu kvadrātu summu, tad $2n = x^2 + y^2$.

Redzams, ka $x$ un $y$ ir vienādas paritātes skaitļi. Iegūstam vienādību

$$
n = \left(\frac{x + y}{2}\right)^2 + \left(\frac{x - y}{2}\right)^2,
$$

kurā abās iekavās ierakstīti veseli skaitļi.


# <lo-sample/> LV.VOL.1994.10.4

Pierādīt, ka nevienu izliektu daudzstūri nevar sagriezt gabalos tā, lai visi gabali būtu ieliekti četrstūri.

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

Pieņemsim pretējo, ka izliektu daudzstūri var sagriezt $n$ ieliektos četrstūros. Sauksim ieliekta četrstūra atvērtā leņķa (tā leņķa, kas lielāks par $180^{\circ}$) virsotni par īpašo punktu. Visi īpašie punkti atrodas daudzstūra iekšienē. Tad ir $n$ atvērtie leņķi un $n$ īpašie punkti. Ar katru īpašo punktu pilnais leņķis ir pilnībā nosegts ar ieliekto četrstūru leņķiem. Šo leņķu summa ir vienāda ar pilno leņķi, t.i., $360^{\circ}$. Tas nozīmē, ka $n$ pilno leņķu nosegšanai vajag ieliekto četrstūru leņķus ar lielumu summu $360^{\circ}\cdot n$, t.i., visus $n$ ieliekto četrstūru leņķus.

Bet daži četrstūru leņķi ir vajadzīgi arī sākotnējā daudzstūra leņķu nosegšanai.


# <lo-sample/> LV.VOL.1994.10.5

Tabula sastāv no $2n \cdot 2n$ rūtiņām. Tieši $3n$ rūtiņās ierakstīts pa vienai zvaigznītei.

**(A)** Pierādīt, ka var nokrāsot melnā krāsā $n$ kolonnas un $n$ rindiņas tā, lai visas zvaigznītes būtu aizkrāsotas.

**(B)** Vai iespējams izvietot $6 \cdot 6$ rūtiņu tabulā $10$ zvaigznītes tā, lai tās visas nevarētu aizkrāsot, nokrāsojot $3$ rindiņas un $3$ kolonnas?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Aplūkojam $n$ rindiņas, kurās ir visvairāk zvaigznīšu. Tajās kopā ir vismaz $2n$ zvaigznīšu. Tiešām, ja tā nebūtu, tad vismazāk aizpildītajā rindiņā būtu ne vairāk par $1$ zvaigznīti. Tad arī atlikušajās rindiņās ir ne vairāk par $1$ zvaigznīti. Tādā gadījumā kopējais zvaigznīšu skaits nepārsniedz $(2n-1)+n=3n-1$ zvaigznītes; iegūta pretruna.

Atzīmēsim šīs $n$ rindiņas, un pārējās zvaigznītes nosegsim ar kolonnām.

**(B)** Jā, var (skat. 44.5. zīm.).

![](LV.VOL.1994.10.5A.png){ width=100px }

44.5. zīm.


# <lo-sample/> LV.VOL.1994.11.1

Koordinātu plaknē uzzīmēti funkciju $y=x^2+px+q$ un $y=x^2+ax+b$ grafiki. Cik daļās var tikt sadalīta koordinātu plakne?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ir iespējami $3$ gadījumi:

**(A)** parabolas sakrīt. Tad plakne tiek sadalīta $2$ daļās;

**(B)** parabolas nekrustojas. Tad viena parabola sadala plakni $2$ daļās. Otra parabola sadala vienu no šīm daļām $2$ daļās. Kopā veidojas $3$ daļas;

**(C)** parabolas krustojas vienā punktā. Tad viena parabola sadala plakni $2$ daļās. Otra parabola sadala katru no šīm daļām $2$ daļās. Veidojas $4$ daļas.

Parabolas nevar krustoties vairāk nekā $1$ punktā, jo tad vienādojumam
$$x^2+px+q=x^2+ax+b$$
jeb
$$px+q=ax+b$$
būtu vairāk par $1$ atrisinājumu, bet tas ir iespējams tikai, ja $p=a$ un $q=b$, t.i., ja parabolas sakrīt.


# <lo-sample/> LV.VOL.1994.11.2

Divas kuba virsotnes sauc par blakus virsotnēm, ja tās savieno šķautne.

**(A)** Parādīt, ka kuba virsotnēs var ierakstīt pa naturālam skaitlim tā, lai $7$ virsotnēs ierakstītie skaitļi katrs būtu mazāks par savu triju kaimiņu vidējo aritmētisko.

**(B)** Vai var panākt, lai šī īpašība izpildītos visās $8$ virsotnēs ierakstītajiem skaitļiem?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Piemēram tā, kā parādīts zīmējumā.

![](LV.VOL.1994.11.2A.png){ width=200px }

44.6. zīm.

Var arī aprakstīt šādu piemēru: vienā virsotnē ierakstām $26$, tās trijās kaimiņu virsotnēs — $15$, nākamajās trijās virsotnēs — $10$, bet pretējā virsotnē — $1$. Tad visās virsotnēs, izņemot virsotni ar skaitli $26$, ierakstītais skaitlis ir mazāks par triju kaimiņu vidējo aritmētisko.

**(B)** Nē, nevar. Pieņemsim, ka katrā kuba virsotnē ierakstīts skaitlis $x_i$ un katrs no tiem ir mazāks par savu triju kaimiņu vidējo aritmētisko. Tad katrai virsotnei
$$3x_i<\text{triju kaimiņu skaitļu summa}.$$

Saskaitot šīs $8$ nevienādības, kreisajā pusē iegūstam $3(x_1+\cdots+x_8)$. Arī labajā pusē katrs skaitlis parādās tieši $3$ reizes, jo katrai kuba virsotnei ir tieši $3$ kaimiņi. Tātad labajā pusē arī ir $3(x_1+\cdots+x_8)$.

Iegūstam pretrunu
$$3(x_1+\cdots+x_8)<3(x_1+\cdots+x_8).$$

Tāpēc prasīto visās $8$ virsotnēs panākt nevar.


# <lo-sample/> LV.VOL.1994.11.3

Atrisināt naturālos skaitļos vienādojumu

$$3^x+3^y=z^2.$$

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

Pieņemsim, ka $x\le y$, un apzīmēsim $d=y-x$. Tad
$$z^2=3^x(1+3^d).$$

Tā kā $3$ nedala $1+3^d$, tad skaitļa $3$ kāpinātājam labajā pusē jābūt pāra skaitlim. Tāpēc $x$ ir pāra skaitlis; rakstām $x=2k$.

Tad
$$z^2=3^{2k}(1+3^d),$$
tātad skaitlim $1+3^d$ jābūt pilnam kvadrātam. Rakstām
$$t^2=1+3^d.$$

Ja $d$ būtu pāra skaitlis, tad $3^d\equiv 1\pmod 4$, un tāpēc
$$t^2=1+3^d\equiv 2\pmod 4,$$
kas nav iespējams. Tātad $d$ ir nepāra skaitlis.

Tad $t^2=1+3^d$ ir pāra skaitlis, tāpēc $t$ ir pāra skaitlis. No
$$t^2-1=3^d$$
iegūstam
$$(t-1)(t+1)=3^d.$$

Abi reizinātāji $t-1$ un $t+1$ ir nepāra pozitīvi skaitļi, un to reizinājums ir skaitļa $3$ pakāpe, tāpēc abi ir skaitļa $3$ pakāpes. Tā kā tie atšķiras par $2$, vienīgā iespēja ir
$$t-1=1,\qquad t+1=3.$$

Tātad $t=2$ un $d=1$. Līdz ar to $y=x+1$, turklāt $x=2k$. Tad
$$z^2=3^{2k}+3^{2k+1}=4\cdot 3^{2k},$$
tātad
$$z=2\cdot 3^k.$$

Ņemot vērā arī iespēju $y<x$, visi atrisinājumi ir
$$
(x,y,z)=(2k,2k+1,2\cdot 3^k)
$$
vai
$$
(x,y,z)=(2k+1,2k,2\cdot 3^k),
$$
kur $k=1,2,3,\ldots$.


# <lo-sample/> LV.VOL.1994.11.4

Divas vienādas riņķa līnijas krustojas punktos $A$ un $B$. Taisne $MN$ iet caur punktu $A$. Taisne, kas iet caur $B$ perpendikulāri $MN$, krusto riņķa līnijas punktos $K$ un $L$ (skat. 44.2. zīm.).

![](LV.VOL.1994.11.4.png){ width=250px }

44.2. zīm.

Pierādīt, ka $MKNL$ ir rombs.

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

Pierādījums izmanto faktu, ka divas vienādas riņķa līnijas, krustojoties, atšķeļ vienādus lokus.

Sniegsim arī analītisku pierādījumu. Izvēlamies koordinātu sistēmu tā, lai punkts $A$ būtu koordinātu sākumpunkts un taisne $MN$ būtu $x$ ass. Lai punkta $B$ koordinātas būtu $(u,v)$.

Apzīmēsim abu riņķa līniju centrus ar $O_1(c,d)$ un $O_2(c',d')$. Tā kā abas riņķa līnijas ir vienādas un iet caur punktiem $A$ un $B$, to centri atrodas uz nogriežņa $AB$ vidusperpendikula un ir simetriski attiecībā pret nogriežņa $AB$ viduspunktu. Tāpēc
$$c+c'=u,\qquad d+d'=v.$$

Pirmā riņķa līnija krusto $x$ asi punktos $A$ un $M$, tāpēc $M=(2c,0)$. Otrā riņķa līnija krusto $x$ asi punktos $A$ un $N$, tāpēc $N=(2c',0)$.

Taisne caur $B$, kas ir perpendikulāra $MN$, ir taisne $x=u$. Pirmā riņķa līnija to krusto punktos $B$ un $K$, tāpēc, izmantojot sakņu summu attiecīgajam kvadrātvienādojumam pēc $y$, iegūstam
$$K=(u,2d-v)=(c+c',d-d').$$
Līdzīgi otrajai riņķa līnijai
$$L=(u,2d'-v)=(c+c',d'-d).$$

Tagad
$$MK^2=(c'-c)^2+(d-d')^2,$$
$$KN^2=(c'-c)^2+(d-d')^2,$$
$$NL^2=(c'-c)^2+(d-d')^2,$$
$$LM^2=(c'-c)^2+(d-d')^2.$$

Tātad
$$MK=KN=NL=LM,$$
un četrstūris $MKNL$ ir rombs.


# <lo-sample/> LV.VOL.1994.11.5

Turnīrā piedalās $22$ komandas. Līdz pārtraukumam turnīrā izspēlētas $10$ kārtas. Katrā kārtā komandas sadalījās $11$ pāros, un viena pāra komandas spēlēja savā starpā. Nekādas divas komandas nespēlēja savā starpā vairāk par vienu reizi. Pierādīt, ka var atrast $3$ komandas, kas savā starpā vēl nav spēlējušas nevienu spēli.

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

Aplūkojam divas komandas, kas nav spēlējušas savā starpā. Apzīmē tās ar $A_1$ un $A_2$.

Ja ir kāda komanda, kas nav spēlējusi ne ar $A_1$, ne ar $A_2$, tad ir $3$ komandas, kas nav spēlējušas savā starpā.

Atliek aplūkot gadījumu, ja šādas komandas nav. Bez $A_1$ un $A_2$ vēl ir $20$ komandas. $A_1$ un $A_2$ katra ir spēlējusi $10$ spēles, abas kopā — $20$. Tādēļ šajā gadījumā katra no pārējām komandām ir spēlējusi tieši ar vienu no $A_1$ un $A_2$.

Apzīmēsim komandas, kas spēlējušas ar $A_1$, ar $A_3,\ldots,A_{12}$, komandas, kas spēlējušas ar $A_2$, ar $A_{13},\ldots,A_{22}$. Apskatām $2$ gadījumus.

**(A)** Starp $A_3,\ldots,A_{12}$ var atrast $2$ komandas, kas nav spēlējušas savā starpā. Tad šīs $2$ komandas un $A_2$ ir $3$ komandas, kas nav spēlējušas savā starpā.

**(B)** Tādu $2$ komandu nav. Tad katra no komandām $A_1,A_3,\ldots,A_{12}$ ir spēlējusi ar katru citu no šīm komandām. Šo komandu ir $11$. Tādēļ katra no tām ir nospēlējusi ar citām komandām no $A_1,A_3,\ldots,A_{12}$ $10$ spēles. Tas nozīmē, ka neviena no tām nav spēlējusi ar nevienu no pārējām komandām ($A_2,A_{13},A_{14},\ldots,A_{22}$).

Aplūkojam komandas, kas spēlēja savā starpā pirmajā dienā. Katra no $A_1,A_3,\ldots,A_{12}$ nospēlēja $1$ spēli ar kādu citu no šīm komandām. Taču tas nav iespējams, jo šo komandu ir nepāra skaits: $11$. Tādēļ **(B)** gadījums nav iespējams.


# <lo-sample/> LV.VOL.1994.12.1

Dots, ka $\cos x=\cos y$ un $\sin x=-\sin y$.

Pierādīt, ka $\sin 1994x+\sin 1994y=0$.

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

No dotā seko, ka $x=-y+2\pi n$.

Tad
$$
\sin 1994x=\sin 1994(-y+2\pi n)=\sin(-1994y)=-\sin 1994y.
$$


# <lo-sample/> LV.VOL.1994.12.2

Plakne sadalīta kvadrātiņos kā rūtiņu lapa; kvadrāta malas garums ir $1$. Uzzīmēts piecstūris, kura visas virsotnes atrodas rūtiņu virsotnēs. Pierādīt:

**(A)** ka tā laukums ir vismaz $3/2$;

**(B)** ja piecstūris ir izliekts, tad tā laukums ir vismaz $5/2$.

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

**(A)** Vispirms atzīmēsim sekojošu faktu: ja trijstūra virsotnes atrodas rūtiņu lapas virsotnēs, tad šī trijstūra laukums ir $\frac{n}{2}$, kur $n$ – naturāls skaitlis.

Katru piecstūri var pa diagonālēm sagriezt $3$ trijstūros, katram no tiem laukums būs $\frac{n}{2}$, t.i., vismaz $\frac{1}{2}$. Tādēļ visa piecstūra laukums būs vismaz $\frac{3}{2}$.

**(B)** Ja varētu pierādīt, ka piecstūra iekšpusē atrodas kāda rūtiņu virsotne, tad, savienojot to ar piecstūra virsotnēm, piecstūris tiktu sadalīts $5$ trijstūros. Katram no tiem laukums ir vismaz $\frac{1}{2}$. Tādēļ piecstūra laukums ir vismaz $\frac{5}{2}$.

Pierādām, ka piecstūra iekšienē noteikti ir vismaz $1$ rūtiņu virsotne. Šo virsotni atrod kā ceturto paralelograma virsotni, kuram $3$ virsotnes ir sekojošas piecstūra virsotnes.


# <lo-sample/> LV.VOL.1994.12.3

Dots, ka $a$, $b$, $c$ ir pozitīvi skaitļi un $a+b+c=abc$.

Pierādīt, ka vismaz viens no skaitļiem $a$, $b$, $c$ ir lielāks par $1{,}7$.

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
$$
a+b+c\ge 3\sqrt[3]{abc}.
$$

Tā kā $a+b+c=abc$, tad
$$
abc\ge 3\sqrt[3]{abc};
$$
no šejienes iegūstam
$$
abc\ge 3\sqrt{3}=\sqrt{3}\cdot\sqrt{3}\cdot\sqrt{3}.
$$

Tādēļ vismaz viens no $a,b,c$ ir lielāks vai vienāds par $\sqrt{3}$. Bet $\sqrt{3}=1{,}73\cdots>1{,}7$.


# <lo-sample/> LV.VOL.1994.12.4

Atrisināt naturālos skaitļos vienādojumu

$$
1!+2!+3!+\cdots+n!=m^3.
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

Vienīgais atrisinājums ir $n=m=1$. Pierādām, ka citu atrisinājumu nav.

Ja $2\le n\le 8$, tad var pārbaudīt, ka $1!+\ldots+n!$ nav naturāla skaitļa kubs.

Ja $n\ge 9$, tad
$$
1!+2!+\ldots+n!=(1!+2!+\ldots+8!)+(9!+\ldots+n!).
$$

$9!+\ldots+n!$ dalās ar $27$, jo katrs no saskaitāmajiem satur reizinātājus $3$ un $9$ un tādēļ dalās ar $27$. Ievērosim, ka
$$
1!+2!+\ldots+8!=46233.
$$

Šis skaitlis dalās ar $3$, bet nedalās ar $27$. Tādēļ
$$
(1!+\ldots+8!)+(9!+\ldots+n!)
$$
dalās ar $3$, bet nedalās ar $27$. Tāpēc skaitlis
$$
(1!+\ldots+8!)+(9!+\ldots+n!)
$$
nevar būt naturāla skaitļa kubs.


# <lo-sample/> LV.VOL.1994.12.5

Iestādē strādā $1994$ cilvēki. Katram no viņiem šajā iestādē ir $1600$ paziņu. Pierādīt, ka var atrast tādus sešus šīs iestādes darbiniekus, kas visi cits citu pazīst.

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

Atrodam divus cilvēkus, kas viens otru pazīst. Apzīmē viņus ar $A$ un $B$.

$A$ pazīst $1600$ cilvēkus: $B$ un vēl $1599$ cilvēkus no pārējiem $1992$. Līdzīgi, $B$ pazīst $1599$ no pārējiem $1992$ cilvēkiem. Kopā $A$ un $B$ ir $2\cdot1599=3198$ pazīšanās ar citiem.

Ievērojam, ka $3198>1992$. Tādēļ dažus no pārējiem $1992$ cilvēkiem pazīst gan $A$, gan $B$. Apzīmē ar $C$ kādu cilvēku, ko pazīst gan $A$, gan $B$.

$A$ pazīst $1600$ cilvēkus: $B$, $C$ un vēl $1598$ no pārējiem $1991$ cilvēkiem. Līdzīgi, $B$ un $C$ pazīst $1598$ no pārējiem $1991$ cilvēkiem. Kopā $A$, $B$ un $C$ pazīst $3\cdot 1598=4794$ cilvēkus. Tā kā $4794>2\cdot 1991$, dažus no pārējiem $1991$ cilvēkiem pazīst visi trīs: gan $A$, gan $B$, gan $C$. Izvēlamies vienu cilvēku, ko pazīst gan $A$, gan $B$, gan $C$, apzīmē viņu ar $D$.

Līdzīgi pierāda, ka var izvēlēties cilvēku $E$, ko pazīst gan $A$, gan $B$, gan $C$, gan $D$, un cilvēku $F$, ko pazīst gan $A$, gan $B$, gan $C$, gan $D$, gan $E$. Prasītais pierādīts.
