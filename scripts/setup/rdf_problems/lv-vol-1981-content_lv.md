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


# <lo-sample/> LV.TST.1981.8_9.1

Uz trijstūra $ABC$ malām kā uz pamatiem ārpus trijstūra $ABC$ konstruēti trijstūri $AMB$, $BNC$ un $CKA$; turklāt $\angle AMB+\angle BNC+\angle CKA=180^{\circ}$.

Pierādīt, ka riņķa līnijas, kas apvilktas ap trijstūriem $AMB$, $BNC$ un $CKA$, krustojas vienā punktā.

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

Apvilksim riņķa līnijas ap trijstūriem $\triangle AMB$ un $\triangle BNC$. Tās krustojas punktā $B$; otru krustpunktu apzīmēsim ar $E$. Pierādīsim, ka ap trijstūri $\triangle CKA$ apvilktā riņķa līnija arī iet caur punktu $E$. Lai to pierādītu, pierādīsim, ka ap četrstūri $AECK$ var apvilkt riņķa līniju. Tātad jāpierāda, ka $\angle AKC+\angle AEC=180^{\circ}$. Tiešām

$$
\begin{aligned}
\angle AKC+\angle AEC&=(180^{\circ}-\angle AMB-\angle BNC)+\angle AEC=\\
&(180^{\circ}-(180^{\circ}-\angle AEB)-(180^{\circ}-\angle BEC))+{}+\angle AEC=\\
&\angle AEB+\angle BEC+\angle AEC-180^{\circ}=360^{\circ}-180^{\circ}=180^{\circ}.
\end{aligned}
$$


# <lo-sample/> LV.TST.1981.8_9.2

Aplūkojam visus naturālos skaitļus no $1$ līdz $2\ 000\ 000$ ieskaitot. Izvēlēsimies no tiem kaut kādus $1\ 000\ 001$ skaitļus.

Pierādīt, ka starp izvēlētajiem skaitļiem noteikti atradīsies divi tādi, kas ir savstarpēji pirmskaitļi.

Vai to noteikti var apgalvot, ja tiek izvēlēti $1\ 000\ 000$ skaitļi?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms pierādīsim, ka divi viens otram sekojoši naturāli skaitļi ir savstarpēji pirmskaitļi. Tiešām $(n,(n+1))=(n,(n+1)-n)=(n,1)=1$.

Sadalīsim visus dotos skaitļus pāros: $(1,2)$, $(3,4)$, $\ldots$, $(1999999,2000000)$. Tādu pāru ir $1000000$. Mums ir jāizvēlas $1000001$ skaitlis; tātad vismaz divi skaitļi būs no viena pāra – tie būs savstarpēji pirmskaitļi.

$1000000$ skaitļus izvēlēties var: jāņem visi pāra skaitļi; jebkuri divi no tiem nav savstarpēji pirmskaitļi, jo tie abi dalās ar $2$.


# <lo-sample/> LV.TST.1981.8_9.3

Vai no vienādsānu trapeces, kuru pamatu garumi ir $3\ \mathrm{cm}$ un $1\ \mathrm{cm}$, bet augstums ir $1\ \mathrm{cm}$, var salikt

**(A)** taisnstūri, kura malu garumi izsakās ar veselu skaitu centimetru,

**(B)** kaut kādu taisnstūri?

Trapeces nedrīkst pārklāties; taisnstūra iekšpusē nedrīkst palikt tukšas vietas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nē, to nav iespējams izdarīt.

**(B)** Nē, to nav iespējams izdarīt.


# <lo-sample/> LV.TST.1981.8_9.4

Tabula sastāv no $m \times n$ rūtiņām. Dažās rūtiņās iezīmēts pa zvaigznītei, citas ir tukšas. Ja izdodas atrast četras rūtiņas, kas novietotas tāda taisnstūra virsotnēs, kura malas paralēlas tabulas malām, un ja trijās no šīm rūtiņām iezīmētas zvaigznītes, bet ceturtajā nē, tad drīkst iezīmēt zvaigznīti arī ceturtajā rūtiņā; šādu operāciju sauc par vienu gājienu.

Pieņemsim, ka dota kaut kāda tabula, kurā citu pēc cita sāk izdarīt gājienus. Kāds ir lielākais gājienu skaits, kādu var izdoties izdarīt?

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

Acīmredzot, zvaigznītes var atzīmēt tā, lai varētu izdarīt $(n-1)\cdot(m-1)$ gājienus (skat. 31.10. zīm.).

![](LV.TST.1981.8_9.4A.png){ width=150px }

31.10. zīm.

Ar matemātisko indukciju pierāda, ka tabulā ar $n$ rindiņām un $m$ kolonnām var izdarīt ne vairāk kā $(n-1)\cdot(m-1)$ gājienus.


# <lo-sample/> LV.TST.1981.8_9.5

Vai $n$-stūra virsotnēs var ierakstīt skaitļus no kopas $\{1, 2, 3, \ldots, n+1\}$ — katrā virsotnē citu skaitli — tā, lai, katrai malai aprēķinot tās galapunktos ierakstīto skaitļu starpības moduli, visi šie $n$ moduļi iznāktu dažādi?

(Viens skaitlis netiek ierakstīts nevienā virsotnē.)

Atbildiet uz šo jautājumu, ja

**(A)** $n=7$,

**(B)** $n=8$,

**(C)** $n=9$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Var (skat. 31.11. zīm.).

![](LV.TST.1981.8_9.5A.png){ width=150px }

31.11. zīm.

**(B)** Var (skat. 31.12. zīm.).

![](LV.TST.1981.8_9.5B.png){ width=200px }

31.12. zīm.

**(C)** Nevar.

Pieņemsim pretējo, ka skaitļi $9$-stūra virsotnēs ierakstīti tā, ka izpildās uzdevuma prasības. Tad

$$
|a_1-a_2|+|a_2-a_3|+\cdots+|a_9-a_1|=1+2+3+\cdots+9=45;
$$

bet

$$
|a_1-a_2|+|a_2-a_3|+\cdots+|a_9-a_1|=(a_1-a_2)+(a_2-a_3)+\cdots+(a_9-a_1)=0\pmod{2}.
$$

Tā kā $45$ nav pāra skaitlis, tad iegūta pretruna.


# <lo-sample/> LV.TST.1981.10.1

Skaitļu virknes $(a_n)$ un $(b_n)$ tiek definētas šādi:

$$a_1=a>0,$$

$$b_1=b>0,$$

$$a_{n+1}=\frac{a_n+b_n}{2}, \qquad b_{n+1}=\sqrt{\frac{a_n^2+b_n^2}{2}} \qquad (n=1,2,\ldots).$$

Pierādīt, ka katram naturālam $n$

$$|b_{n+1}-a_{n+1}| \leq \frac{|b-a|}{2^n}.$$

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

*Lemma.* Ja $u\ge 0$, $v\ge 0$ un $u<v$, tad ir spēkā nevienādība

$$
u\le \sqrt{\frac{u^2+v^2}{2}}\le v.
$$

Pierādījumu iegūstam, kāpinot nevienādības kvadrātā.

Tā kā $b_{n+1}=\sqrt{\frac{a_n^2+b_n^2}{2}}$, tad punkts $b_{n+1}$ atrodas starp punktiem $a_n$ un $b_n$. Tā kā $a_{n+1}$ ir nogriežņa $[a_n,b_n]$ viduspunkts, tad $|b_{n+1}-a_{n+1}|\le \frac{1}{2}|b_n-a_n|$. No šejienes seko prasītā nevienādība.


# <lo-sample/> LV.TST.1981.10.2

Izliektā $1981$-stūra piramīdā

**(A)** visas sānu šķautnes ir vienādas savā starpā,

**(B)** visi divplakņu kaktu leņķi pie sānu šķautnēm ir vienādi savā starpā.

Pierādīt, ka piramīda ir regulāra.

Vai izliekta $1980$-stūra piramīda, kurai piemīt īpašības **(A)** un **(B)**, noteikti ir regulāra?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piramīdas virsotni apzīmēsim ar $S$, un tās projekciju pamata plaknē ar $O$. Tā kā visas sānu skaldnes ir vienādas un divplakņu kaktu leņķi pie sānu šķautnēm ir vienādi, tad arī šo skaldņu projekcijas ir vienādi trijstūri $(OA_iA_{i+1})$. Dots, ka visi nogriežņi $A_iA_{i+1}$ ir vienādi. No trijstūru $OA_1A_2$ un $OA_2A_3$ vienādības seko, ka $OA_1=OA_3$; līdzīgi pierāda, ka $OA_3=OA_5$, utt. Iegūstam

$$
OA_1=OA_3=\cdots=OA_{1981}=OA_0=OA_2.
$$

Tātad visi nogriežņi $OA_i$ ir vienādi un $A_1A_2\ldots A_{1981}$ ir regulārs daudzstūris; no šejienes seko, ka piramīda ir regulāra.

Ja aplūkojam $1980$-stūra piramīdu, tad tā var nebūt regulāra; vienādiem jābūt tikai nogriežņiem $OA_i$ un $OA_j$ ar vienādām $i$ un $j$ paritātēm.


# <lo-sample/> LV.TST.1981.10.3

Visur definēta funkcija $f(x)$ patvaļīgiem $a$ un $b$ apmierina sakarību

$$
f(a\cdot b)=f(a)\cdot f(b)-f(a+b)+1.
$$

Aprēķināt $f(x)$, ja

**(A)** $x$ – vesels skaitlis,

**(B)** $x$ – racionāls skaitlis.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** $f(1)=2$, $f(ab)=f(a)\cdot f(b)-f(a+b)+1$. Ņemot $b=1$, iegūstam
$$
f(a)=2f(a)-f(a+1)+1;
$$
$$
f(a+1)=f(a)+1.
$$
No šejienes seko, ka visiem naturāliem $n$ izpildās vienādība $f(n)=n+1$.

Izmantojot vienādību $f(a)=f(a+1)-1$, viegli pierādīt, ka $f(n)=n+1$ visiem veseliem skaitļiem $n$.

**(B)** No vienādības $f(a+1)=f(a)+1$ varam iegūt, ka $f(a+n)=f(a)+n$.

Atradīsim $f\left(\frac{1}{n}\right)$:
$$
\begin{aligned}
f(1)&=f\left(n\cdot\frac{1}{n}\right)=f(n)\cdot f\left(\frac{1}{n}\right)-f\left(n+\frac{1}{n}\right)+1 \Leftrightarrow\\
2&=(n+1)\cdot f\left(\frac{1}{n}\right)-\left(n+f\left(\frac{1}{n}\right)\right)+1 \Leftrightarrow\\
f\left(\frac{1}{n}\right)&=1+\frac{1}{n},
\end{aligned}
$$

Tagad aplūkosim patvaļīgu racionālu skaitli $\frac{m}{n}$:
$$
\begin{aligned}
f\left(\frac{m}{n}\right)&=f\left(m\cdot\frac{1}{n}\right)=f(m)\cdot f\left(\frac{1}{n}\right)-f\left(m+\frac{1}{n}\right)+1=\\
&=(m+1)\cdot f\left(\frac{1}{n}\right)-\left(f\left(\frac{1}{n}\right)+m\right)+1=m\cdot f\left(\frac{1}{n}\right)-m+1=\\
&=m\cdot\frac{n+1}{n}-m+1=\frac{m}{n}+1.
\end{aligned}
$$
Tāpēc arī racionāliem skaitļiem izpildās vienādība $f(x)=x+1$.


# <lo-sample/> LV.TST.1981.10.4

Doti $n$ vektori $a_1, a_2, \ldots, a_n$; dots, ka visiem $i$ $|a_i|\le 1$. Visi vektori atrodas vienā plaknē. Pierādīt, ka izteiksmē

$$
s=\pm a_1\pm a_2\pm\cdots\pm a_n
$$

var tā izvēlēties “$+$” un “$-$” zīmes, ka $|s|\le \sqrt{2}$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izmantosim matemātisko indukciju.

Ja $n=1$, apgalvojums pareizs.

Ja $n=2$, izvēlamies zīmes tā, lai leņķis starp vektoriem būtu $\geq 90^{\circ}$.

Ja $n\geq 3$, pietiek pierādīt, ka no vektoriem $\vec{a}_1,\vec{a}_2,\ldots,\vec{a}_n$ var atrast divus tādus $\vec{b}$ un $\vec{c}$ un izvēlēties zīmes to priekšā, lai $\left|\pm\vec{b}\pm\vec{c}\right|\leq 1$. $(*)$

(Patiešām, ja šis apgalvojums ir pareizs, tad no $k+1$ vektoriem varam atrast divus, kuru summas garums, attiecīgi pieliekot zīmes, nepārsniedz $1$, un tātad, aizstājot šos divus vektorus ar to summu, reducēt gadījumu ar $k+1$ vektoriem uz gadījumu ar $k$ vektoriem. Tāpēc, ja $k$ vektoriem apgalvojums ir pareizs, tas būs pareizs arī $k+1$ vektoram. Līdz ar to būs arī pierādīts visiem $n$.)

Iepriekšminēto apgalvojumu $(*)$ pietiek pierādīt gadījumam ar trim vektoriem, jo pie $k+1\geq 3$ no $k+1$ vektoriem var izvēlēties $3$ vektorus. Atliekam visus $3$ vektorus no viena punkta un uzzīmējam taisnes, pa kurām tie iet. Varēs tā izvēlēties divas no šīm taisnēm, lai viens no leņķiem $\alpha$ starp tām būtu vismaz $120^{\circ}$. Ņemsim attiecīgos vektorus ar tādām zīmēm, lai tie ietu pa $\alpha$ malām.

Pierādīsim, ka to summas garums nepārsniedz $1$.

Pirmkārt, $\angle ADB=\angle DBC$, tātad $\angle ABD+\angle ADB\geq 120^{\circ}$ un $\angle BAD\leq 60^{\circ}$. Tātad trijstūrī $\triangle ABD$ mala $BD$ nav mazākā no malām; tā kā $AB\leq 1$, $AD\leq 1$, tad arī $BD\leq 1$.

![](LV.TST.1981.10.4A.png){ width=150px }

31.6. zīm.


# <lo-sample/> LV.TST.1981.10.5

Dots kvadrāts $ABCD$ (virsotnes apzīmētas pretēji pulksteņa rādītāja kustības virzienam). Uz katras tā malas atzīmēts pāra skaits punktu; šie punkti apzīmēti ar burtiem, kas uzrakstīti attiecīgās malas galos tā, ka uz katras malas burti izvietoti pamīšus. Bez tam vairāki punkti atzīmēti kvadrāta iekšpusē. Novilkti vairāki nekrustojošies nogriežņi, kas savieno iekšienē atzīmētos punktus savā starpā, ar kvadrāta virsotnēm un ar uz malām atzīmētajiem punktiem tā, ka kvadrāts sadalīts četrstūros (trīs četrstūra virsotnes var atrasties uz vienas taisnes). Šādas konstrukcijas piemērs dots 31.2. zīmējumā.

![](LV.TST.1981.10.5.png){ width=300px }

31.2. zīm.

Iekšējie punkti katrs apzīmēti ar vienu no burtiem $A$, $B$, $C$, $D$ tā, ka nav nogriežņa, kura abi gali apzīmēti vienādi.

Pierādīt, ka vismaz vienam no četrstūriem, kuros sadalīts kvadrāts, virsotnes apzīmētas ar burtiem $A$, $B$, $C$, $D$ pretēji pulksteņa rādītāja kustības virzienam.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Katriem $4$ burtiem $a,b,c,d$ ar $N(abcd)$ apzīmēsim to mazo četrstūru skaitu, kam virsotnes apzīmētas ar burtiem $a,b,c,d$ pretēji pulksteņa rādītāja kustības virzienam.

Uzdevums būs atrisināts, ja pierādīsim, ka vienmēr
$$
N(ABCD)-N(ADCB)=1.
$$

*Lemma* $1$. Ja $q$ – kaut kāds mazais četrstūris, apiesim to vienu reizi pretēji pulksteņa rādītāja kustības virzienam. Saskaitīsim, cik reizes šādā kustībā noieta mala, kuras galapunkti apzīmēti ar $A$ un $B$, un no šī skaitļa atņemsim to reižu skaitu, cik reizes šādā kustībā noieta mala, kuras galapunkti apzīmēti ar $B$ un $A$. Iegūto starpību apzīmēsim ar $\delta(AB)$.

Tad $\sum_{n}\delta_n(AB)=1$. ($n$ ir mazo četrstūru numuri).

Tiešām, katru iekšējo nogriezni pieskaita vienreiz ar “$+$” zīmi, otrreiz ar “$-$” zīmi, bet uz kvadrāta malām nogriežņu $[AB]$ ir par vienu vairāk, nekā $[BA]$.

*Lemma* $2$. Ja $q$ – mazais četrstūris, tad
$$
\delta_q(AB)=
\begin{cases}
1, \text{ ja } q \text{ ir } ABCD \text{ vai } ABDC,\\
-1, \text{ ja } q \text{ ir } BACD \text{ vai } BADC,\\
0, \text{ citos gadījumos.}
\end{cases}
$$

Lemmu pierāda, pārbaudot visus gadījumus.

No lemmām seko, ka
$$
\sum_{n}\delta_n(AB)=N(ABCD)+N(ABDC)-N(BACD)-N(BADC)=1.
$$

Līdzīgi, ņemot $AB$ vietā $CD$, iegūstam
$$
N(ABCD)+N(BACD)-N(ABDC)-N(BADC)=1.
$$

Saskaitot šīs vienādības, iegūstam vajadzīgo vienādību.


# <lo-sample/> LV.TST.1981.11.1

Kādiem $a$ un $b$ sistēmai

$$
\begin{cases}
\cos x+\cos y+\cos z=a,\\
\sin x+\sin y+\sin z=b,\\
0\le x<2\pi,\\
0\le y<2\pi,\\
0\le z<2\pi
\end{cases}
$$

ir tieši viens atrisinājums?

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

Apzīmēsim $x$, $y$ un $z$ ar vienības vektoriem
$$
a_1=(\cos x,\sin x),\ a_2=(\cos y,\sin y),\ a_3=(\cos z,\sin z).
$$
Saskaņā ar nevienādībām vektori viennozīmīgi atbilst skaitļiem $x$, $y$ un $z$. Iegūstam vienādību $a_1+a_2+a_3=(a,b)$.

Vektoru $(a,b)$ var viennozīmīgi izteikt kā trīs vienības vektoru summu tad un tikai tad, kad tā garums ir $3$; tātad, ja $a^2+b^2=9$.


# <lo-sample/> LV.TST.1981.11.2

Pa trim nekomplanāriem stariem ar kopīgu virsotni $O$ rāpo trīs vaboles $A$, $B$, $C$ (katra rāpo pa savu staru). Jebkurā laika momentā izpildās vienādības

$$
\frac{1}{OB}-\frac{1}{OA}=1 \quad \text{un} \quad \frac{1}{OC}-\frac{1}{OB}=1.
$$

Pierādīt, ka plakne $ABC$ visu laiku iet caur vienu fiksētu taisni.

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

Apgalvojums seko no analoģiskas teorēmas planimetrijā.

Ja pa nekolineāriem stariem ar kopīgu sākuma punktu $O$ kustas divas vaboles $A$ un $B$ tā, ka visu laiku pastāv sakarība $\frac{1}{OB}-\frac{1}{OA}=1$, tad taisne $AB$ visu laiku iet caur fiksētu punktu.


# <lo-sample/> LV.TST.1981.11.3

$a$ un $b$ ir konstantes – naturāli skaitļi; $a>b$. Aplūkosim visus skaitļus, kas izsakāmi formā $ax+by$, kur $x\ge 0$ un $y\ge 0$ – veseli skaitļi. Dots, ka ir tieši $35$ veseli pozitīvi skaitļi, kas nav izsakāmi šādā formā, un viens no tiem ir $58$.

Atrast $a$ un $b$.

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

Ja $a$ un $b$ nav savstarpēji pirmskaitļi, tad formā $ax+by$ nevar izteikt bezgalīgi daudzus naturālus skaitļus (visus, kas nedalās ar $(a,b)$). Tātad $a$ un $b$ ir savstarpēji pirmskaitļi.

Var pierādīt, ka formā $ax+by$ nevar izteikt tieši $\frac{1}{2}(a-1)(b-1)$ skaitļus. Iegūstam vienādību $(a-1)(b-1)=70$.

Aplūkojot visus gadījumus, iegūstam, ka $a=11$, $b=8$.


# <lo-sample/> LV.TST.1981.11.4

Ar $[x]$ apzīmējam lielāko veselo skaitli, kas nepārsniedz $x$. Izmantojot četru aritmētisko operāciju darbību zīmes, kā arī simbolus $[\,]$ un $\sqrt{\ }$, uzrakstīt vispārīgā locekļa formulu tādai skaitļu virknei $(a_n)$, kas katru naturālu skaitli satur kā savu locekli bezgalīgi daudzas reizes.

Vai var uzrakstīt tādu formulu, neizmantojot simbolu $[\,]$?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample,QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tāda formula ir, piemēram,
$$
a_n=n-[\sqrt{n}]\cdot[\sqrt{n}].
$$
Tiešām, kad $n$ pieņems vērtības $k^2$, $k^2+1,\ldots,k^2+2k$, $a_n$ pieņems vērtības $0,1,2,\ldots,2k$; tātad katru veselu nenegatīvu vērtību – bezgalīgi daudz reižu.

Ja neizmantojam operāciju $[\,]$, tad $a_n=f(n)$ ir algebriska funkcija; var pierādīt, ka šādā gadījumā vienādojumam $f(x)=c$ atrisinājumu skaits ir galīgs.


# <lo-sample/> LV.TST.1981.11.5

Kādā valstī ir $n$ pilsētas. Starp dažām no tām nodibināta tieša gaisa satiksme (pie tam, ja ir reiss no $A$ un $B$, tad ir arī reiss no $B$ uz $A$). Katrai pilsētai ir tieši aviosakari ar vismaz $\frac{n}{2}$ citām šīs zemes pilsētām.

Pierādīt, ka, izmantojot tikai gaisa satiksmi, ceļotājs var apmeklēt katru pilsētu tieši vienu reizi un ar pēdējo reisu atgriezties tajā pilsētā, no kuras viņš sācis ceļojumu.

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

Apskatām atbilstošo grafu.

Pieņemsim pretējo, ka meklējamā cikla nav. Aplūkosim pēc kārtas visas trūkstošās šķautnes. Ja, kādu trūkstošo šķautni ievietojot, meklējamais cikls nerodas, tad ievietojam to un atstājam. Ja, kādu trūkstošo šķautni ievietojot, meklējamais cikls rodas, tad šo šķautni neievietojam. Pēc galīga skaita soļu radīsies grafs, kurā

a) joprojām no katras virsotnes iziet $\geq \frac{n}{2}$ šķautnēm,

b) nav meklējamā cikla,

c) ievietojot jebkuru trūkstošo šķautni, cikls rodas.

Ievietojam jebkuru šķautni, kuras nav -- $A_1A_n$. Tad rodas cikls $A_1A_2 \ldots A_nA_1$. Tas nozīmē, ka pirms $A_1A_n$ ievietošanas grafā pastāvēja ceļš $A_1A_2 \ldots A_n$.

Paņemam šķautni $A_1A_n$ atpakaļ. Pieņemsim, ka $A_1$ un $A_i$ savienoti ar šķautni; tad $A_n$ nevar būt savienots ar šķautni $A_{i-1}$. (Pretējā gadījumā veidotos cikls.)

$A_1$ ir savienots vismaz ar $\frac{n}{2}$ virsotnēm $A_i$. Tātad $A_n$ nav savienota vismaz ar $\frac{n}{2}$ virsotnēm. Tātad $A_n$ ir savienota ar ne vairāk kā $\left(n-\frac{n}{2}-1\right)<\frac{n}{2}$ virsotnēm. Iegūta pretruna.
