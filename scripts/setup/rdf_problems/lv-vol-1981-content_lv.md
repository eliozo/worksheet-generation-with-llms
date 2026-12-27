# <lo-sample/> LV.VOL.1981.8.1

Ar $[x]$ apzīmēsim lielāko veselo skaitli, kas nepārsniedz $x$.

**(A)** pierādīt, ka katram naturālam skaitlim $n$ izteiksme $n-10\cdot\left[\frac{n}{10}\right]$ vienāda ar skaitļa $n$ pēdējo ciparu;

**(B)** izmantojot aritmētiskās operācijas un simbolu $[\,]$, uzrakstīt formulu, kas izsaka skaitļa $n$ priekšpēdējo ciparu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja $n = 10A + B$, kur $B$ – skaitļa $n$ pēdējais cipars, tātad

$$
\left[\frac{n}{10}\right] = \left[\frac{10A + B}{10}\right] = \left[A + \frac{B}{10}\right] = A
$$

un

$$
n - 10\left[\frac{n}{10}\right] = (10A + B) - 10A = B
$$

ir skaitļa $n$ pēdējais cipars.

**(B)** Skaitļa $n$ priekšpēdējo ciparu izsaka arī šāda izteiksme:

$$
\left[\frac{n - 100 \cdot \left[\frac{n}{100}\right]}{10}\right].
$$

Pierādiet to patstāvīgi!


# <lo-sample/> LV.VOL.1981.8.2

Ap trijstūri $ABC$ apvilkta riņķa līnija. Virsotnē $B$ tai novilkta pieskare. Taisne $t$, kas paralēla šai pieskarei, krusto malas $AB$ un $BC$ attiecīgi punktos $M$ un $N$. Pierādīt, ka ap četrstūri $AMNC$ var apvilkt riņķa līniju.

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

![](LV.VOL.1981.8.2A.png){ width=150px }

31.3. zīm.

Mums jāpierāda, ka $\angle AMN + \angle ACN = 180^{\circ}$. Tā kā $\angle AMN + \angle BMN = 180^{\circ}$, tad pietiks pierādīt, ka $\angle ACN = \angle BMN$.

Tā kā $\angle KBA = \angle BMN$ kā iekšējie šķērsleņķi pie divām paralēlām taisnēm, kuras krusto trešā taisne, tad pietiks pierādīt, ka $\angle ACN = \angle KBA$. Tā kā $\angle ACN = \frac{1}{2}\overset{\frown}{AB}$, tad pietiks pierādīt, ka $\angle KBA = \frac{1}{2}\overset{\frown}{AB}$.

![](LV.VOL.1981.8.2B.png){ width=150px }

31.4. zīm.

Novelkam diametru $[BD]$. Tad $KB\perp BD$ pēc pieskares īpašības, $BA\perp AD$, jo $\angle BAD$ ir ievilkts leņķis, kas balstās uz diametra. Tāpēc $\angle KBA=\angle BDA$ kā leņķi ar savstarpēji perpendikulārām malām. Bet $\angle BDA=\frac{1}{2}\overset{\frown}{AB}$ pēc ievilkta leņķa īpašības.


# <lo-sample/> LV.VOL.1981.8.3

Četrstūrī $ABCD$ ievilkta riņķa līnija. Tās iekšpusē izvēlēts punkts $M$, kas savienots ar visām četrstūra virsotnēm un visiem pieskaršanās punktiem. Katrs otrais no iegūtajiem astoņiem trijstūriem iekrāsots (skat. 31.1. zīm.). Pierādīt, ka iekrāsoto trijstūru laukumu reizinājums vienāds ar neiekrāsoto trijstūru laukumu reizinājumu.

![](LV.VOL.1981.8.3.png){ width=200px }

31.1. zīm.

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

![](LV.VOL.1981.8.3A.png){ width=200px }

31.5. zīm.

Apzīmējam $BP=BT=a$, $CP=CR=b$, $DR=DS=c$, $AS=AT=d$, bet punkta $M$ attālumus līdz malām $AB$, $BC$, $CD$ un $DA$ attiecīgi ar $h_1,h_2,h_3,h_4$. Tad

$$
S_{TMB}\cdot S_{PMC}\cdot S_{RMD}\cdot S_{SMA}
=\frac{1}{2}ah_1\cdot\frac{1}{2}bh_2\cdot\frac{1}{2}ch_3\cdot\frac{1}{2}dh_4
=\frac{1}{16}abcdh_1h_2h_3h_4,
$$

bet

$$
S_{BMP}\cdot S_{CMR}\cdot S_{DMS}\cdot S_{AMT}
=\frac{1}{2}ah_2\cdot\frac{1}{2}bh_3\cdot\frac{1}{2}ch_4\cdot\frac{1}{2}dh_1
=\frac{1}{16}abcdh_1h_2h_3h_4.
$$

Redzam, ka abi reizinājumi ir vienādi.


# <lo-sample/> LV.VOL.1981.8.4

Vienādojuma $x^2+ax+b=0$ koeficienti pēc moduļa nepārsniedz $1980$. Vai šim vienādojumam var būt sakne, kas ir lielāka par $1981$?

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

Nē, nevar.

Pieņemsim pretējo, ka šim vienādojumam ir sakne $c$. Tad

$$
c^2+ac+b=0.
$$

Bet, no otras puses,

$$
c^2+ac+b=c(a+c)+b>1981(1981-1980)-1980=1,
$$

jo $c>1981$, $a\ge -1980$, $b\ge -1980$; iegūta pretruna, tātad prasītais apgalvojums pierādīts.


# <lo-sample/> LV.VOL.1981.8.5

Kvadrātveida tabula, kas satur $5\times 5$ rūtiņas, katrā rūtiņā ierakstīts “$+1$”, “$-1$” vai $0$. Vai var gadīties, ka skaitļu summas rindiņās, kolonnās un abās diagonālēs ir dažādas?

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

Nē, nevar.

Šajā tabulā ir $5$ rindiņas, $5$ kolonnas un $2$ diagonāles; tātad pavisam izveidojas $12$ summas. Šīs summas var pieņemt vērtības no $-5$ līdz $+5$ (pavisam $11$ vērtības). Tātad vismaz divas summas ir vienādas.


# <lo-sample/> LV.VOL.1981.9.1

Aprēķināt robežas

**(A)** $\lim\limits_{n\to\infty}\left(\sqrt{n+1}-\sqrt{n}\right)$,

**(B)** $\lim\limits_{n\to\infty}\left(\sqrt{n+1}+\sqrt{n}-2\sqrt{n+2}\right)$.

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

**(A)** Pārveidojot, iegūstam

$$
\lim_{n\to\infty}(\sqrt{n+1}-\sqrt{n})=\lim_{n\to\infty}\left(\frac{1}{\sqrt{n+1}+\sqrt{n}}\right)=0.
$$

**(B)** Līdzīgi iegūstam

$$
\lim_{n\to\infty}(\sqrt{n}+\sqrt{n+1}-2\cdot\sqrt{n+2})=\lim_{n\to\infty}(\sqrt{n}-\sqrt{n+2})+\lim_{n\to\infty}(\sqrt{n+1}-\sqrt{n+2})=0+0=0.
$$


# <lo-sample/> LV.VOL.1981.9.2

Divas laivas brauc pa jūru ar konstantiem (ne noteikti vienādiem) ātrumiem taisnos virzienos.

Vai var būt, ka plkst. $9^{00}$ attālums starp tām bija $36$ km, plkst. $10^{00}$ – $40$ km un plkst. $11^{00}$ $37$ km? Atbildi pamatot.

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

Nē, nevar būt.

Pirmās laivas stāvokļus dotajos laika momentos apzīmēsim ar $A_1$, $A_2$, $A_3$, bet otrās laivas stāvokļus ar $B_1$, $B_2$, $B_3$. No vektoru saskaitīšanas likumiem iegūstam

$$
\overline{2A_2B_2}=\overline{A_1B_1}+\overline{A_3B_3}.
$$

Tātad $80=\left|\overline{2A_2B_2}\right|\le \left|\overline{A_1B_1}\right|+\left|\overline{A_3B_3}\right|=36+37=73$, bet tā ir pretruna.


# <lo-sample/> LV.VOL.1981.9.3

Skaitļu virkni $(a_n)$ definē šādi:

**(A)** $a_1=1$,

**(B)** $a_{n+1}=a_n\pm\dfrac{1}{2^n}$, $(n=1,2,\ldots)$,

kur “$+$” vai “$-$” zīmi katram konkrētam $n$ var brīvi izvēlēties. Pierādīt, ka šīs zīmes var izvēlēties tā, ka $\lim\limits_{n\to\infty} a_n=\sqrt{2}$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var iegūt, izvēloties zīmes pēc sekojoša likuma

$$
a_{n+1}=
\begin{cases}
a_n+\dfrac{1}{2^n}, \text{ ja } a_n<\sqrt{2},\\
a_n-\dfrac{1}{2^n}, \text{ ja } a_n>\sqrt{2}.
\end{cases}
$$


# <lo-sample/> LV.VOL.1981.9.4

$9$-stūra piramīdā katra sānu šķautne un katra pamata diagonāle nokrāsota vai nu sarkanā, vai zilā krāsā.

Pierādīt, ka no nokrāsotajiem nogriežņiem var izvēlēties trīs, kas nokrāsoti vienā un tajā pašā krāsā un veido trijstūri ar visām virsotnēm piramīdas virsotnēs.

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

Aplūkosim visas $9$ piramīdas sānu šķautnes. Vismaz $5$ no tām nokrāsotas vienā (teiksim zilā) krāsā (skat. 31.6. zīm.).

![](LV.VOL.1981.9.4A.png){ width=200px }

31.6. zīm.

No šīm $5$ šķautnēm vismaz trīs (teiksim $SA_1$, $SA_2$ un $SA_4$) ir tādas, ka nekādas divas no tām nav piramīdas blakus šķautnes. Tad $A_1A_2$, $A_1A_4$ un $A_2A_4$ ir piramīdas pamata diagonāles. Ja kāda no tām ir zila, veidojas zils trijstūris; ja tās visas ir sarkanas, veidojas sarkans trijstūris.


# <lo-sample/> LV.VOL.1981.9.5

Telpā doti $3$ paralēli nogriežņi $AA_1$, $BB_1$ un $CC_1$, kas neatrodas visi vienā plaknē; turklāt vektori $\overline{AA_1}$, $\overline{BB_1}$, $\overline{CC_1}$ ir vienādi vērsti. Ar $M$ apzīmējam plakņu $ABC_1$, $ACB_1$ un $BCA_1$ krustpunktu, ar $M_1$ -- plakņu $A_1B_1C$, $B_1C_1A$ un $A_1C_1B$ krustpunktu.

Pierādīt, ka nogrieznis $MM_1$ paralēls trim dotajiem nogriežņiem.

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

Zīmējumu projicējam plaknē paralēli vektoram $AA_1$. Pierāda, ka $M$ un $M_1$ ir punktu $A$, $B$, $C$ projekciju trijstūra smaguma centrs (mediānu krustpunkts).


# <lo-sample/> LV.VOL.1981.10.1

Dots, ka $\sin x+\cos x=a$. Aprēķināt

**(A)** $\sin^3 x+\cos^3 x$,

**(B)** $\sin^4 x+\cos^4 x$.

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

No vienādības $(\sin x+\cos x)^2=1+2\sin x\cos x=a^2$ iegūstam
$$
\sin x\cos x=\frac{1}{2}(a^2-1).
$$

Tālāk aprēķinām prasītos lielumus.

**(A)**
$$
\sin^3 x+\cos^3 x=(\sin x+\cos x)(\sin^2 x+\cos^2 x-\sin x\cos x)=
$$
$$
=(\sin x+\cos x)(1-\sin x\cos x)=a\cdot\left(1-\frac{1}{2}(a^2-1)\right)=\frac{a(3-a^2)}{2}.
$$

**(B)**
$$
\sin^4 x+\cos^4 x=(\sin^2 x+\cos^2 x)^2-2\sin^2 x\cos^2 x=
$$
$$
=1-2\sin^2 x\cos^2 x=1-2\cdot\left(\frac{1}{2}(a^2-1)\right)^2=\frac{1+2a^2-a^4}{2}.
$$


# <lo-sample/> LV.VOL.1981.10.2

Pierādīt, ka trijstūra piramīdā visu sešu divplakņu kaktu bisektorālās plaknes krustojas vienā punktā.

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

Atzīmēsim sekojošu īpašību: punkts pieder divplakņu kakta bisektora plaknei tad un tikai tad, kad atrodas vienādā attālumā no abām kakta plaknēm.

Aplūkosim dotajā trijstūra piramīdā ievilktās lodes centru $O$. Tas atrodas vienādos attālumos no visām piramīdas skaldnēm, tātad pieder visām $6$ bisektorālajām plaknēm. Tas nozīmē, ka šīs plaknes krustojas vienā punktā $O$.


# <lo-sample/> LV.VOL.1981.10.3

Plaknē uzzīmēti divi izliekti četrstūri, kas nekrustojas. Katra četrstūra iekšpusē ierakstīti $6$ skaitļi — tā visu malu un diagonāļu garumi centimetros. Nav dots, kurš skaitlis kuru garumu izsaka.

Vai var gadīties tā, ka abos četrstūros ierakstīti vieni un tie paši skaitļi, bet četrstūri nav vienādi?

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

Jā, var. Skat. 31.7. zīm.

![](LV.VOL.1981.10.3A.png){ width=250px }

31.7. zīm.

$ECDF$ ir kvadrāts; $AB$ — diametrs, kas paralēls kvadrāta malai.

Viegli pārbaudīt, ka četrstūri $ACDB$ un $ADBF$ apmierina uzdevuma nosacījumus (protams, viens no tiem ir jāpārbīda tā, lai četrstūri nekrustotos).


# <lo-sample/> LV.VOL.1981.10.4

Naturālā skaitlī pārlika ciparus citā kārtībā un iegūto skaitli atņēma no sākotnējā.

Pierādīt, ka starpība nevarēja būt $123451$.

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

Ja $A$ ir dotais skaitlis un $B$ iegūts no $A$, samainot vietām tā ciparus, tad $A$ un $B$ dod vienādus atlikumus, dalot ar $3$. Tātad $A-B$ dalās ar $3$; taču $123451$ ar $3$ nedalās, un šādu starpību iegūt nevar.


# <lo-sample/> LV.VOL.1981.10.5

Vai var izrakstīt ciparus no $0$ līdz $9$ (katru ciparu vienu reizi) pa riņķa līniju tā, lai

**(A)** nekādu triju blakus izrakstīto ciparu summa nepārsniegtu $14$,

**(B)** nekādu triju blakus izrakstīto ciparu summa nepārsniegtu $15$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, nevar.

Kādā vietā uz riņķa līnijas atradīsies $0$; šo vietu ignorēsim, bet pārējos skaitļus pēc kārtas uz riņķa līnijas sagrupēsim pa $3$; iegūsim
$$
a_1+a_2+a_3\leq 14,\quad a_4+a_5+a_6\leq 14,\quad a_7+a_8+a_9\leq 14.
$$
Saskaitot šīs nevienādības, iegūstam, ka visu doto skaitļu summa nepārsniedz $42$, bet šo skaitļu summa ir $1+2+\cdots+9=45$. Iegūta pretruna.

**(B)** To var izdarīt, piemēram, šādi: pa riņķa līniju ierakstām skaitļus šādā secībā:
$$
0,\ 9,\ 5,\ 1,\ 8,\ 4,\ 3,\ 2,\ 7,\ 6.
$$


# <lo-sample/> LV.VOL.1981.11.1

Atrisināt vienādojumu $\sin^2 x+\sin^2 2x=1$.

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

Pakāpeniski pārveidojot vienādojumu, iegūstam

$$\sin^2 x+\sin^2 2x=1 \quad \Leftrightarrow$$

$$\sin^2 2x=1-\sin^2 x \quad \Leftrightarrow$$

$$\sin^2 2x=\cos^2 x \quad \Leftrightarrow$$

$$4\sin^2 x\cdot \cos^2 x-\cos^2 x=0 \quad \Leftrightarrow$$

$$\cos^2 x\cdot(4\sin^2 x-1)=0.$$

Atbilde: $x=\dfrac{\pi}{2}+\pi n,\quad n\in \mathbb{Z};\quad x=\pm\dfrac{\pi}{6}+\pi n,\quad n\in \mathbb{Z}$.


# <lo-sample/> LV.VOL.1981.11.2

Vai eksistē trijstūra piramīda, kurai

$AB=CD=10\ \mathrm{cm}$, $AC=BD=11\ \mathrm{cm}$, $AD=BC=15\ \mathrm{cm}$?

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

Nē, neeksistē.

Aplūkosim patvaļīgu piramīdu $ABCD$, kurai

$$AB=CD=10,\quad AC=BD=11,\quad AD=15.$$

![](LV.VOL.1981.11.2A.png){ width=250px }

31.8. zīm.

Apzīmējam ar $M$ šķautnes $AD$ viduspunktu. Tad $BC<CM+MB$ pēc trijstūra nevienādības. Tā kā trijstūri $ACD$ un $ABD$ ir vienādi, tad $CM=BM$, tāpēc $BC<2\cdot CM$.

Papildināsim trijstūri $ACD$ līdz paralelogramam $ACDN$. No sakarības starp paralelograma malām un diagonālēm seko
$CN^2=2\cdot(AC^2+CD^2)-AD^2=2\cdot(100+121)-225=217<225$.

Tāpēc $CN<15$, un $BC<2\cdot CM=CN<15$.

Tātad tāda piramīda, kāda prasīta uzdevumā, nav iespējama.


# <lo-sample/> LV.VOL.1981.11.3

Apskatām rūtiņu papīra lapu, kurā rūtiņas malas garums ir $1$ vienība. Uzzīmēts trijstūris, kura visas virsotnes atrodas rūtiņu virsotnēs. Šī trijstūra malu garumi ir $a$, $b$ un $c$, bet apvilktās riņķa līnijas rādiusa garums ir $R$.

Pierādīt, ka $abc\ge 2R$.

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

Izmantosim to, ka katra trijstūra laukums ir izsakāms formā $S=\frac{abc}{4R}$, kur $a$, $b$, $c$ trijstūra malu garumi, $R$ – apvilktās riņķa līnijas rādiuss.

Pierādāmo nevienādību var pārrakstīt formā $S=\frac{abc}{4R}\geq\frac{1}{2}$.

Tagad mums ir jāpierāda, ka tāda trijstūra laukums, kura virsotnes atrodas rūtiņu virsotnēs, nav mazāks par $\frac{1}{2}$. Tas seko no lemmas.

*Lemma.* Ja trijstūra virsotnes atrodas rūtiņu virsotnēs, tad trijstūra laukums ir vesels skaitlis dalīts ar $2$.

Trijstūri ievietojam mazākajā rūtiņu taisnstūrī, kas to satur. Iespējami dažādi gadījumi; aplūkosim vienu no tiem (skat. 31.8. zīm.).

![](LV.VOL.1981.11.3A.png){ width=150px }

31.8. zīm.

Redzam, ka $S=ab-\frac{ax}{2}-\frac{yu}{2}-\frac{by}{2}$ ir vesels skaitlis dalīts ar $2$. Lemma pierādīta.

Tātad, ja trijstūra virsotnes atrodas rūtiņu virsotnēs, tā laukums ir ne mazāks par $\frac{1}{2}$.


# <lo-sample/> LV.VOL.1981.11.4

Dots naturāls skaitlis $n>1$. Pierādīt, ka

$$
\frac{\sqrt{n^2-1}+\sqrt{n^2-4}+\cdots+\sqrt{n^2-(n-1)^2}}{n^2}<\frac{\pi}{4}.
$$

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

Uzdevums ir viegli risināms, ja izdodas atrast tā ģeometrisko interpretāciju.

Aplūkosim riņķa līniju ar rādiusu $n$ (skat. 31.9. zīm.). Nogriezni $OA$ sadalām $n$ vienības nogriežņos un caur šiem punktiem velkam taisnes perpendikulāri $OA$; izveidojam $n$ taisnstūrus, kuri atrodas uzzīmētā riņķa ceturtdaļas iekšienē.

![](LV.VOL.1981.11.4A.png){ width=250px }

31.9. zīm.

Viegli redzēt, ka iesvītroto taisnstūru laukumi ir $\sqrt{n^2-1}, \sqrt{n^2-4}, \ldots, \sqrt{n^2-(n-1)^2}$.

To summa ir mazāka par $\frac{\pi n^2}{4}$, no kurienes arī izriet pierādāmā nevienādība.


# <lo-sample/> LV.VOL.1981.11.5

Naturālu skaitļu virkni $(a_n)$ definē šādi:

1. $a_1$ -- patvaļīgs naturāls skaitlis,
2. $a_{n+1}=a_n+2^{a_n}$, ja $n=1,2,\ldots$.

Pierādīt, ka šajā virknē

**(A)** bezgalīgi daudzi locekļi nedalās ar $3$,
**(B)** bezgalīgi daudzi locekļi dalās ar $3$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim, ka virknē ir tikai galīgs skaits locekļu, kas nedalās ar $3$. Tad eksistē pēdējais loceklis $a_m$, kas nedalās ar $3$.
Bet tad $a_{m+2}=a_{m+1}+2^{a_{m+1}}$ nedalās ar $3$, jo $a_{m+1}$ dalās ar $3$, bet $2^{a_{m+1}}$ nedalās ar $3$.
Iegūta pretruna, kas pierāda, ka virknē ir bezgalīgi daudz locekļu, kas nedalās ar $3$.

**(B)** Aplūkosim divus gadījumus:

1) $a_1$ ir pāra skaitlis; tad arī visi virknes locekļi ir pāra skaitļi.
Ievērosim, ka $2^{2k}=4^k\equiv 1^k\equiv 1 \pmod{3}$. Tātad $a_{m+1}\equiv a_m+1 \pmod{3}$; virknes locekļi pēc kārtas pieņems vērtības $0$, $1$, $2$ pēc moduļa $3$; tas nozīmē, ka katrs trešais loceklis dalīsies ar $3$.

2) $a_1$ ir nepāra skaitlis; tad arī visi virknes locekļi ir nepāra skaitļi. Šajā gadījumā $2^{2k+1}=2\cdot 4^k\equiv 2\cdot 1^k\equiv 2 \pmod{3}$, un virknes locekļi pēc moduļa $3$ mainīsies šādi: $0$, $2$, $1$, $0$, $\ldots$. Arī šajā gadījumā katrs trešais virknes loceklis dalīsies ar $3$.

Apgalvojums pierādīts.
