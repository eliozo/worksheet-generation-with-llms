# <lo-sample/> LV.VOL.1983.8.1

Cik ir tādu veselu pozitīvu skaitļu $x$, ka $3x+5$ dalās ar $7$ un $x \le 1983$?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā $(3x+5)+7=3(x+4)$, tad skaitlis $3x+5$ dalās ar $7$ tad un tikai tad, kad ar $7$ dalās skaitlis $x+4$. Mums ir jānoskaidro, cik intervālā $[1, 1983]$ ir skaitļu $x$, kuriem $x+4$ dalās ar $7$. Tas nozīmē, ka mums ir jānoskaidro, cik intervālā $[5, 1987]$ ir skaitļu $y$, kuri dalās ar $7$.

Tādu skaitļu ir $\left[\frac{1987}{7}\right]-\left[\frac{4}{7}\right]=283$.


# <lo-sample/> LV.VOL.1983.8.2

Dots, ka $ABCD$ – kvadrāts, $M$ – malas $BC$ viduspunkts, $N$ – malas $CD$ viduspunkts; $AM$ un $BN$ krustojas punktā $O$. Dots, ka trijstūra $\triangle BOM$ laukums ir $1\ \mathrm{cm}^2$. Atrast kvadrāta $ABCD$ laukumu.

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

Trijstūris $ABM$ ir līdzīgs trijstūrim $BOM$ ar līdzības koeficientu $\frac{AM}{BM}=\sqrt{5}$. Tātad $S_{ABM}=5\cdot S_{BOM}$. Tā kā $S_{ABCD}=4S_{ABM}$ un $S_{ABM}=5$, tad dotā kvadrāta laukums ir $20\ \mathrm{cm}^2$.


# <lo-sample/> LV.VOL.1983.8.3

Dota skaitļu virkne $(a_n)$, kurai $a_1=2$, bet katram naturālam $n$ pastāv vienādība $a_{n+1}=3a_n-1$. Aprēķināt

**(A)** $a_{1983}$,

**(B)** $a_1+a_2+a_3+\cdots+a_{1983}$.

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

Ievērosim, ka pastāv vienādība $a_{n+1}-\frac{1}{2}=3\left(a_n-\frac{1}{2}\right)$. Tātad virkne $b_n=a_n-\frac{1}{2}$ veido ģeometrisku progresiju: $b_1=\frac{3}{2}$, $b_{n+1}=3b_n$.

**(A)** No šejienes

$$b_{1983}=\frac{3}{2}\cdot 3^{1982}=\frac{3^{1983}}{2},\quad a_{1983}=\frac{3^{1983}+1}{2}.$$

**(B)** Izmantojot ģeometriskās progresijas summas formulu un to, ka $b_n=a_n-\frac{1}{2}$, aprēķina arī prasīto summu. Tā ir $\frac{3^{1984}+3963}{4}$.


# <lo-sample/> LV.VOL.1983.8.4

Taisnstūris sadalīts kvadrātos tā, kā parādīts zīmējumā. Zināms, ka iekrāsotā kvadrāta laukums ir $1\ \mathrm{mm}^2$. Atrast taisnstūra malu garumus.

![](LV.VOL.1983.8.4.png){ width=150px }

33.1. zīm.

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

Apzīmēsim katra kvadrāta malas garumu ar tādu burtu, kā parādīts 33.2. zīm. Neatzīmētā kvadrāta malas garums ir viens. Iegūstam

![](LV.VOL.1983.8.4A.png){ width=150px }

33.2. zīm.

$$a_1=x+1,$$

$$a_2=a_1+1=x+2,$$

$$a_3=a_2+1=x+3,$$

$$a_4=(a_3+1)-x=x+3+1-x=4,$$

$$a_5=a_3+a_4=x+7,$$

$$a_6=a_5+a_4=x+11,$$

$$a_7=a_1+x=2x+1.$$

Tā kā lielā taisnstūra kreisās un labās malas garumi ir vienādi, tad

$$a_5+a_6=a_2+a_1+a_7 \quad \Longleftrightarrow \quad x+7+x+11=x+2+x+1+2x+1 \quad \Longleftrightarrow \quad x=7.$$

Taisnstūra malu garumi ir $33$ un $32$ milimetri.


# <lo-sample/> LV.VOL.1983.8.5

Uz galda atrodas $64$ konfektes, kas kaut kā sadalītas vairākās kaudzītēs. Ar vienu gājienu atļauts izvēlēties $2$ kaudzītes un

**(A)** ja konfekšu skaits tajās ir vienāds, apvienot abas vienā kaudzītē;

**(B)** ja konfekšu skaits abās izraudzītajās kaudzītēs nav vienāds, pārlikt no lielākās kaudzītes mazākajā tik konfekšu, cik mazākajā jau ir.

Pierādīt, ka, vairākas reizes atkārtojot šādus gājienus, visas konfektes var savākt vienā kaudzītē neatkarīgi no to sākotnējā sadalījuma. Vai šis apgalvojums ir spēkā, ja uz galda sākumā atrodas $56$ konfektes?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tā kā konfekšu skaits ir pāra skaitlis, tad vienmēr būs pāra skaits kaudzīšu, kurās ir nepāra skaits konfekšu. Izpildot jebkuru no operācijām ar šīm kaudzītēm, samazinās kaudzīšu skaits, kurās ir nepāra skaits konfekšu. Rezultātā iegūsim kaudzītes ar pāra skaitu konfekšu.

Tagad varam uzskatīt, ka mums ir kaudzītes, kurās atrodas $32$ dubultkonfektes (t.i., pa pāriem apvienotas konfektes), un atkārtot iepriekšējo spriedumu. Rezultātā visas kaudzītes apvienosies.

Ja konfektes ir $56$, tad to apvienošana ne vienmēr ir iespējama. Ņemsim $7$ kaudzītes ar $8$ konfektēm katrā. Visu laiku jebkurā no kaudzītēm konfekšu skaits dalīsies ar $8$, bet, lai tās varētu apvienot vienā, jāņem divas kaudzītes pa $28$ konfektēm katrā. Taču $28$ nedalās ar $8$. Tātad tas nav iespējams.


# <lo-sample/> LV.VOL.1983.9.1

Trijstūra piramīdā $ABCD$ skaldņu $ABC$, $BCD$, $ACD$, $ABD$ mediānu krustpunktus apzīmējam attiecīgi ar $D_1$, $A_1$, $B_1$ un $C_1$. Pierādīt, ka $\overrightarrow{AA_1}+\overrightarrow{BB_1}+\overrightarrow{CC_1}+\overrightarrow{DD_1}=\vec{0}$.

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

Apgalvojumu pierāda, izmantojot sekojošu apgalvojumu: ja $M$ ir trijstūra $ABC$ mediānu krustpunkts un $O$ – patvaļīgs punkts telpā, tad

$$\overrightarrow{OM}=\frac{1}{3}\left(\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC}\right).$$

To pierāda, izmantojot vektoru summas definīciju.

Tāpēc

$$\overrightarrow{OA_1}=\frac{1}{3}\left(\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD}\right),$$

un līdzīgi pārējiem skaldņu mediānu krustpunktiem. Tad

$$
\overrightarrow{AA_1}
=\overrightarrow{OA_1}-\overrightarrow{OA}
=\frac{1}{3}\left(\overrightarrow{OB}+\overrightarrow{OC}+\overrightarrow{OD}-3\overrightarrow{OA}\right),
$$

un analogi iegūstam izteiksmes vektoriem $\overrightarrow{BB_1}$, $\overrightarrow{CC_1}$ un $\overrightarrow{DD_1}$. Saskaitot šīs četras vienādības, katrs no vektoriem $\overrightarrow{OA}$, $\overrightarrow{OB}$, $\overrightarrow{OC}$, $\overrightarrow{OD}$ ar koeficientu $+1$ parādās trīs reizes un ar koeficientu $-3$ — vienu reizi, tāpēc summa ir $\vec{0}$.


# <lo-sample/> LV.VOL.1983.9.2

Vai eksistē tāda desmitstūra piramīda, ka var novilkt plakni, kura krusto $15$ no šīs piramīdas šķautnēm? Vai plakne var krustot $16$ no desmitstūra piramīdas šķautnēm?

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

Jā, eksistē. Apskatīsim desmitstūri, kas attēlots 33.3. zīm. Taisne $L$ krusto visas tā malas.

![](LV.VOL.1983.9.2A.png){ width=400px }

33.3. zīm.

Ja piramīdas pamatā ņemam šādu desmitstūri, caur taisni $L$ novelkam pamata plaknei perpendikulāru plakni $\alpha$ un piramīdas virsotni $S$ izvēlamies ārpus šīm abām plaknēm, tad $\alpha$ krusto visas pamata šķautnes un tās $5$ sānu šķautnes, kas iet caur virsotni $S$ uz tām pamata virsotnēm, kuras atrodas otrā pusē no plaknes $\alpha$ nekā $S$.

Pierādīsim, ka $16$ šķautnes plakne krustot nevar. Pieņemsim, ka $k$ pamata virsotnes atrodas otrā pusē no plaknes nekā piramīdas virsotne $S$. Tad plakne krusto tieši $k$ sānu šķautnes.

Pamata šķautni plakne krusto tikai tad, ja tās galapunkti atrodas dažādās plaknes pusēs. Tā kā pamata virsotnes veido ciklu ar $10$ virsotnēm, šādu pamata šķautņu skaits nepārsniedz $2\min(k,10-k)$. Tātad kopējais krustoto šķautņu skaits nepārsniedz

$$k+2\min(k,10-k).$$

Ja $k\le 5$, tad šis skaits nepārsniedz $3k\le 15$; ja $k\ge 5$, tad tas nepārsniedz $k+2(10-k)=20-k\le 15$. Tātad $16$ šķautnes plakne krustot nevar.


# <lo-sample/> LV.VOL.1983.9.3

Atrast pirmos $3$ ciparus aiz komata skaitļa

$$\frac{1}{1\cdot 3}+\frac{1}{3\cdot 5}+\frac{1}{5\cdot 7}+\cdots+\frac{1}{1979\cdot 1981}+\frac{1}{1981\cdot 1983}$$

decimālajā pierakstā.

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

Vispirms ievērosim, ka

$$
\frac{1}{(2k-1)(2k+1)}=\frac{1}{2}\cdot\left(\frac{1}{2k-1}-\frac{1}{2k+1}\right).
$$

Izmantojot šo vienādību, iegūstam

$$
\frac{1}{1\cdot 3}+\frac{1}{3\cdot 5}+\frac{1}{5\cdot 7}+\cdots+\frac{1}{1979\cdot 1981}+\frac{1}{1981\cdot 1983}=
$$

$$
\frac{1}{2}\cdot\left(\frac{1}{1}-\frac{1}{3}+\frac{1}{3}-\frac{1}{5}+\frac{1}{5}-\frac{1}{7}+\cdots+\frac{1}{1979}-\frac{1}{1981}+\frac{1}{1981}-\frac{1}{1983}\right)=
$$

$$
\frac{1}{2}\cdot\left(1-\frac{1}{1983}\right)=0{,}4997\ldots
$$

Tātad pirmie cipari aiz komata ir $499$.


# <lo-sample/> LV.VOL.1983.9.4

Ar $R(n)$ apzīmējam naturāla skaitļa $n$ visu ciparu reizinājumu. Piemēram, $R(6)=6$, $R(24)=8$.

**(A)** Aprēķināt robežu $\lim_{n\to\infty}\frac{R(n)}{n}$, ja ir dots, ka tā eksistē.

**(B)** Pierādīt, ka minētā robeža eksistē.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Naturālo skaitļu virknē ir bezgalīgi daudz tādu naturālu skaitļu $m$, kas savā pierakstā satur ciparu $0$. Tādiem $m$ izpildās vienādība $\frac{R(m)}{m}=0$. Tātad eksistē dotās virknes apakšvirkne, kuras robeža ir $0$. Ja pašai virknei eksistē robeža, tai jābūt vienādai ar $0$.

**(B)** Robežas eksistenci pierāda, izmantojot to, ka $k$-ciparu skaitlim izpildās nevienādība

$$
0\leq \frac{R(n)}{n}\leq \frac{9^k}{10^{k-1}}.
$$

Tā kā

$$\frac{9^k}{10^{k-1}}=10\left(\frac{9}{10}\right)^k\to 0,$$

tad pēc saspiešanas principa

$$\lim_{n\to\infty}\frac{R(n)}{n}=0.$$

Tātad minētā robeža eksistē un ir vienāda ar $0$.


# <lo-sample/> LV.VOL.1983.9.5

Atrisināt naturālos skaitļos vienādojumu

$$x(x+2)(x+4)(x+6)-5^y=1983.$$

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

Aplūkosim vienādojumu pēc moduļa $5$. Tā kā $y$ ir naturāls skaitlis, tad $5^y\equiv 0\pmod 5$.

Reizinājums

$$x(x+2)(x+4)(x+6)$$

pēc moduļa $5$ var dot tikai atlikumus $0$ un $4$. Tiešām, pārbaudot $x$ atlikumus pēc moduļa $5$, iegūstam: ja $x\equiv 0,1,3,4\pmod 5$, tad viens no reizinātājiem dalās ar $5$, bet, ja $x\equiv 2\pmod 5$, tad reizinājums dod atlikumu $4$.

Tātad vienādojuma kreisā puse pēc moduļa $5$ var dot tikai atlikumus $0$ un $4$, bet

$$1983\equiv 3\pmod 5.$$

Iegūta pretruna. Tātad vienādojumam naturālos skaitļos atrisinājumu nav.


# <lo-sample/> LV.VOL.1983.10.1

Pierādīt identitāti

$$\cos^6\alpha-\sin^6\alpha=\cos 2\alpha\left(1-\frac{1}{4}\sin^2 2\alpha\right).$$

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

Pierādījums seko no trigonometrisko funkciju pamatidentitātēm.


# <lo-sample/> LV.VOL.1983.10.2

(Šajā uzdevumā visi garumi ir izsacīti centimetros.)

Četrstūra visu malu garumi ir veseli skaitļi, bet tā perimetrs dalās ar katras malas garumu bez atlikuma. Pierādīt, ka vismaz divas šī četrstūra malas ir vienādas.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka eksistē šāds četrstūris ar dažādiem malu garumiem. Apzīmēsim tā perimetra attiecības pret četrstūra malām ar $a,b,c,d$. Tie ir veseli dažādi skaitļi, visi lielāki par $2$. No daudzstūra perimetra definīcijas seko, ka

$$
\frac{p}{a}+\frac{p}{b}+\frac{p}{c}+\frac{p}{d}=p.
$$

Taču

$$
\frac{p}{a}+\frac{p}{b}+\frac{p}{c}+\frac{p}{d}\leq \frac{p}{3}+\frac{p}{4}+\frac{p}{5}+\frac{p}{6}=\frac{57}{60}p<p.
$$

Iegūta pretruna, kas pierāda, ka šāds četrstūris neeksistē.


# <lo-sample/> LV.VOL.1983.10.3

Dots, ka $ABCD$ – paralelograms, $MN \parallel AD$, $KL \parallel AB$. Bez tam $S$ ir $ML$ viduspunkts, $T$ ir $KN$ viduspunkts, $O$ – paralelograma $ABCD$ diagonāļu krustpunkts, $P$ – $MN$ un $LK$ krustpunkts. Pierādīt, ka $PO$ un $ST$ krustojoties dalās uz pusēm.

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

Izmantojot vektorus pierāda, ka četrstūris $SPTO$ ir paralelograms. Lai to pierādītu, pierāda, ka $\overline{SP}=\overline{OT}$.


# <lo-sample/> LV.VOL.1983.10.4

Caur trijstūra piramīdas $ABCD$ katras šķautnes viduspunktu perpendikulāri šai šķautnei novilkta plakne. Pierādīt, ka visas sešas novilktās plaknes krustojas vienā punktā.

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

Trijstūra piramīdas apvilktās lodes centrs ir punkts, kas atrodas vienādā attālumā no visām piramīdas virsotnēm, tātad šo punktu satur visas $6$ aplūkojamās plaknes; tātad, tās krustojas vienā punktā.


# <lo-sample/> LV.VOL.1983.10.5

Dots, ka $n$ un $k$ – naturāli skaitļi. Atrisināt pozitīvos skaitļos vienādojumu sistēmu

$$
\begin{cases}
x_1^k+x_2^k+\cdots+x_n^k=1,\\
(1+x_1)(1+x_2)\cdots(1+x_n)=2.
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

No pirmā vienādojuma seko, ka $x_i\leq 1$. Tāpēc $x_i\geq x_i^k$. No šejienes seko, ka

$$
(1+x_1)(1+x_2)\cdots(1+x_n)\geq 1+x_1+x_2+\cdots+x_n+\cdots \geq 1+x_1^k+x_2^k+\cdots+x_n^k=2,
$$

pie kam vienādība iespējama tikai, ja $n=1$ un $x_1=1$.

Tātad, ja $n=1$, vienīgais atrisinājums ir $x_1=1$; ja $n>1$, atrisinājumu nav.


# <lo-sample/> LV.VOL.1983.11.1

Dots, ka $f(t)$ ir tāda funkcija, ka $\cos 5x=f(\cos x)$. Pierādīt, ka $\sin 5x=f(\sin x)$.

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

Apgalvojums seko no vienādībām

$$
f(\sin x)=f\left(\cos\left(\frac{\pi}{2}-x\right)\right)=\cos\left(5\left(\frac{\pi}{2}-x\right)\right)=\cos\left(\frac{\pi}{2}-5x\right)=\sin 5x.
$$


# <lo-sample/> LV.VOL.1983.11.2

Regulāra $9$-stūra centrs ir punkts $O$. Cik ir tādu trijstūru, kas pārklāj centru $O$ un kuriem visas virsotnes ir dotā $9$-stūra virsotnēs?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pavisam no $9$-stūra virsotnēm var izvēlēties $\binom{9}{3}=84$ trijstūrus.

Saskaitīsim tos trijstūrus, kas centru $O$ nepārklāj. Šāds trijstūris atrodas kādā atvērtā pusplaknē, kuras robeža iet caur centru $O$, tātad tā trīs virsotnes atrodas kādās $5$ pēc kārtas ņemtās $9$-stūra virsotnēs, turklāt vienu no malējām var izvēlēties kā pirmo virsotni pēc lielākā tukšā loka. Tāpēc šādus trijstūrus var saskaitīt šādi: izvēlamies šo pirmo virsotni $9$ veidos un vēl divas virsotnes no nākamajām $4$ virsotnēm. Iegūstam

$$9\binom{4}{2}=54$$

trijstūrus, kas centru $O$ nepārklāj.

Tātad centru $O$ pārklāj

$$84-54=30$$

trijstūri.


# <lo-sample/> LV.VOL.1983.11.3

Caur sfēras centru novilktas vairākas plaknes. Tām šķeļoties ar sfēras virsmu, rodas riņķa līnijas; šīs riņķa līnijas sadala sfēras virsmu apgabalos. Apgabalu sauksim par trijstūri, ja to norobežo dažādu riņķa līniju trīs loki un tā iekšpusē nav citu riņķa līniju loku. Vai sākumā minētās plaknes var novilkt tā, lai veidotos

**(A)** tieši $1983$ trijstūri un nebūtu neviena cita veida apgabala;

**(B)** tieši $1984$ trijstūri un nebūtu neviena cita veida apgabala?

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** tieši $1983$ trijstūri un nekādi citi apgabali rasties nevar. Ievērosim, ka sfēra ar centru $O$ un plaknes, kas vilktas caur šīs sfēras centru, ir centrāli simetriskas figūras ar simetrijas centru $O$. Tāpēc katram apgabalam simetriski attiecībā pret $O$ veidojas tāds pats apgabals. Tātad trijstūru skaitam ir jābūt pāra skaitlim.

**(B)** $1984$ trijstūri un nekādi citi apgabali var rasties. Novilksim $496$ plaknes, kas visas iet caur vienu sfēras diametru, un vienu plakni, kas perpendikulāra šim diametram. Tā rodas vajadzīgā konfigurācija.


# <lo-sample/> LV.VOL.1983.11.4

Starp skaitļiem $a_1, a_2, a_3, \ldots, a_n$ pa reizei sastopami skaitļi $1;\ 2;\ 3;\ \ldots;\ n$. Pierādīt, ka
$$
\frac{a_1}{1^3}+\frac{a_2}{2^3}+\frac{a_3}{3^3}+\cdots+\frac{a_n}{n^3}\ge \frac{1}{1^2}+\frac{1}{2^2}+\frac{1}{3^2}+\cdots+\frac{1}{n^2}.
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

Apskatīsim patvaļīgu norādītā tipa summu

$$
\frac{a_1}{1^3}+\frac{a_2}{2^3}+\frac{a_3}{3^3}+\cdots+\frac{a_n}{n^3}.
$$

Pieņemsim, ka nav taisnība, ka $a_1<a_2<\cdots<a_n$. Tad eksistē tādi $i$ un $j$, ka $i<j$, bet $a_i>a_j$. Apmainīsim $a_i$ un $a_j$ vietām un parādīsim, ka izteiksmes vērtība samazinās. Pietiek pierādīt, ka

$$
\frac{a_i}{i^3}+\frac{a_j}{j^3}>\frac{a_j}{i^3}+\frac{a_i}{j^3}.
$$

Patiešām, pēdējā nevienādība ir ekvivalenta nevienādībai

$$
(a_i-a_j)\left(\frac{1}{i^3}-\frac{1}{j^3}\right)>0,
$$

kas ir pareiza, jo $i<j$ un $a_i>a_j$.

Pakāpeniski izdarot šādas maiņas, nonākam līdz summai

$$
\frac{1}{1^3}+\frac{2}{2^3}+\cdots+\frac{n}{n^3}=\frac{1}{1^2}+\frac{1}{2^2}+\cdots+\frac{1}{n^2},
$$

kas ir mazāka par sākotnējo. Tātad sākotnējā summa apmierina prasīto nevienādību.


# <lo-sample/> LV.VOL.1983.11.5

Divas dažādas riņķa līnijas savstarpēji pieskaras punktā $P$, pie tam viena no tām atrodas otras iekšpusē. Caur mazākās riņķa līnijas $\omega$ punktu $A$, kas atšķiras no $P$, novilkta šīs riņķa līnijas $\omega$ pieskare, tā krusto lielāko riņķa līniju punktos $B$ un $C$. Pierādīt, ka $\angle BPA=\angle CPA$.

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

Apzīmējam $\angle CPS=\beta$; tad arī $\angle SCP=\beta$, $SCP$ ir vienādsānu trijstūris. Tad $\angle PSC=180^{\circ}-2\beta$. Tātad ievilktais leņķis $\angle PBC=90^{\circ}-\beta$.

Apzīmēsim $\angle OPA=\angle OAP=\alpha$. Tad $\angle BAP=90^{\circ}-\angle PAO=90^{\circ}-\alpha$ un

$$
\angle BPA=180^{\circ}-\angle PBA-\angle PAB=180^{\circ}-(90^{\circ}-\beta)-(90^{\circ}-\alpha)=\alpha+\beta=\angle APO+\angle OPC=\angle APC,
$$

ko arī vajadzēja pierādīt.

![](LV.VOL.1983.11.5A.png){ width=200px }

33.4. zīm.


# <lo-sample/> LV.TST.1983.8_9.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
x+\frac{2}{x}=2y,\\
y+\frac{2}{y}=2z,\\
z+\frac{2}{z}=2x.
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

Visu skaitļu zīmes ir vienādas. Aplūkosim gadījumu, kad visi skaitļi ir pozitīvi. Vispirms atzīmēsim, ka $2y=x+\frac{2}{x}\geq 2\sqrt{x\cdot\frac{2}{x}}=2\sqrt{2}$. Ievērojot arī pārējās nevienādības, iegūstam, ka $x\geq\sqrt{2}$, $y\geq\sqrt{2}$, $z\geq\sqrt{2}$. Izvēlēsimies lielāko no dotajiem skaitļiem; uzskatīsim, ka tas ir $x$. Pierādīsim, ka $x=\sqrt{2}$; tad arī pārējie skaitļi ir vienādi ar $\sqrt{2}$.

Pieņemsim pretējo, ka $x>\sqrt{2}$. Tā kā $z\leq x$ un $\frac{2}{z}\leq\frac{2}{\sqrt{2}}=\sqrt{2}$, tad

$$
z+\frac{2}{z}\leq x+\sqrt{2}<x+x=2x.
$$

Iegūta pretruna, tātad $x=y=z=\sqrt{2}$.

Ir arī otrs atrisinājums $x=y=z=-\sqrt{2}$.


# <lo-sample/> LV.TST.1983.8_9.2

Caur trijstūra $ABC$ virsotnēm $A$, $B$ un $C$ attiecīgi novilktas paralēlas taisnes $t_A$, $t_B$ un $t_C$. Taisne $t_A$ krusto malu $BC$ iekšējā punktā $A_1$, taisne $t_B$ krusto malas $AC$ pagarinājumu punktā $B_1$, bet taisne $t_C$ krusto malas $AB$ pagarinājumu punktā $C_1$. Pierādīt, ka trijstūra $A_1B_1C_1$ laukums ir divas reizes lielāks par trijstūra $ABC$ laukumu.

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

Tā kā $AA_1BB_1$ -- trapece, tad $S_{AA_1B_1}=S_{AA_1B}$. Līdzīgi pierāda, ka $S_{AA_1C_1}=S_{AA_1C}$. Tāpēc $S_{AA_1B_1}+S_{AA_1C_1}=S_{AA_1B}+S_{AA_1C}=S_{ABC}$. Tā kā $CC_1B_1B$ -- trapece, tad $S_{CC_1B_1}=S_{CC_1B}$. Atņemot no šīs vienādības abām pusēm $S_{CAC_1}$, iegūstam $S_{AB_1C_1}=S_{ABC}$. Tāpēc $S_{A_1B_1C_1}=\left(S_{AA_1C_1}+S_{AA_1B}\right)+S_{AB_1C_1}=S_{ABC}+S_{ABC}=2S_{ABC}$, ko arī vajadzēja pierādīt.

![](LV.TST.1983.8_9.2A.png){ width=250px }

33.5. zīm.


# <lo-sample/> LV.TST.1983.8_9.3

Dots, ka $n$-ciparu skaitlis $\overline{a_1a_2a_3\ldots a_{n-1}a_n}$, starp kura cipariem nav nuļļu, ir pirmskaitlis. Ne visi tā cipari ir vienādi. Pierādīt, ka visi $n$ skaitļi $\overline{a_1a_2\ldots a_{n-1}a_n}$, $\overline{a_2a_3\ldots a_{n-1}a_na_1}$, $\overline{a_3\ldots a_{n-1}a_na_1a_2},\ldots,\overline{a_{n-1}a_na_1a_2\ldots a_{n-2}}$, $\overline{a_na_1a_2\ldots a_{n-1}}$ ir dažādi.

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

Ja kādi divi no dotajiem skaitļiem ir vienādi, tad dotais skaitlis sastāv no periodiski atkārtojošām ciparu grupām $\overline{AA\cdots A}$ ($A$ – ciparu grupa). Šāds skaitlis dalās ar $A$ un nav pirmskaitlis.


# <lo-sample/> LV.TST.1983.8_9.4

Kvadrātveida tabula sastāv no $n\times n$ rūtiņām ($n\ge 2$). Katrā rūtiņā ierakstīts pozitīvs skaitlis. Zināms, ka ne visi ierakstītie skaitļi savā starpā vienādi. Zināms arī, ka katrā rindiņā ierakstīto skaitļu summa ir $1$ un katrā kolonnā ierakstīto skaitļu summa arī ir $1$. Pierādīt, ka var tā izvēlēties divas rindiņas un divas kolonnas, kas krustojoties veido “taisnstūra virsotnes”, lai katrs no skaitļiem, kas ierakstīti vienas “diagonāles” galos, būtu lielāks par katru no skaitļiem, kas ierakstīti otras “diagonāles” galos.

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

Tabulā ierakstītos skaitļus apzīmēsim ar $a_{st}$. Pieņemsim, ka $a_{st}$ -- lielākais no tabulas skaitļiem. Tad $a_{st}>\frac{1}{n}$. Apzīmēsim ar $x$ mazāko no skaitļiem, kas atrodas vienā kolonnā vai vienā rindiņā ar izvēlēto skaitli. Uzskatīsim, ka tas ir $a_{sm}$ un atrodas vienā rindiņā ar izvēlēto skaitli. Skaidrs, ka $a_{sm}<\frac{1}{n}$.

Eksistē tāds $i$, ka $a_{it}<a_{im}$; pretējā gadījumā $t$-tajā kolonnā skaitļu summa būtu lielāka nekā $m$-tajā kolonnā.

Izvēloties rindiņas ar numuriem $s$ un $i$ un kolonnas ar numuriem $t$ un $m$, uzdevuma prasības izpildīsies.


# <lo-sample/> LV.TST.1983.8_9.5

Riņķa līnijā novilkta horda $AB$. Atrast uz riņķa līnijas tādu punktu $P$, lai $PA+PB$ būtu ar lielāko iespējamo vērtību.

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

Pierādīsim, ka vienam izvēlētam lokam no tiem diviem, kuros $AB$ sadala riņķa līniju, maksimums tiek sasniegts šī loka viduspunktā $O$.

Novelkam ar centru $O$ un rādiusu $OA=OB$ jaunu riņķa līniju $r$. $P$ – patvaļīgs dotās riņķa līnijas apskatāmā loka punkts, kas atšķiras no $O$; $C$ un $Q$ konstruēti kā $AO$ un $AP$ krustpunkti ar $r$.

Apzīmēsim $\angle ACB=\angle AQB=\alpha$. Tad $\angle AOB=2\alpha$, tātad arī $\angle APB=2\alpha$. No trijstūra $PQB$ ārējā leņķa īpašībām seko, ka $2\alpha=\angle APB=\angle PQB+\angle PBQ=\alpha+\angle PBQ$, tātad $\alpha=\angle PBQ$. No šejienes seko, ka $QPB$ ir vienādsānu trijstūris, un $PQ=PB$.

Tāpēc $AP+PB=AP+PQ=AQ<AC=AO+OB$.


# <lo-sample/> LV.TST.1983.10.1

Dots, ka $a, b, c$ ir kāda trijstūra malu garumi, kas izteikti centimetros, bet $n$ – naturāls skaitlis. Pierādīt, ka arī $\sqrt[n]{a}, \sqrt[n]{b}$ un $\sqrt[n]{c}$ ir kāda trijstūra malu garumi, kas izteikti centimetros.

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

Pieņemsim, ka $c$ ir garākā mala sākotnējā trijstūrī. Tad $\sqrt[n]{c}$ ir lielākais no skaitļiem $\sqrt[n]{a}, \sqrt[n]{b}, \sqrt[n]{c}$. Lai trīs nogriežņi varētu būt trijstūra malas, ir pietiekami, lai garākais no tiem būtu īsāks par pārējo divu summu.

Tāpēc pietiek pierādīt, ka $\sqrt[n]{c}<\sqrt[n]{a}+\sqrt[n]{b}$.

Kāpinot abas puses $n$-tajā pakāpē, iegūstam

$$c<\left(\sqrt[n]{a}+\sqrt[n]{b}\right)^n=a+b+Q,$$

kur $Q$ – pozitīvs skaitlis. Tā kā $c<a+b$, tad vajadzīgais ir pierādīts.


# <lo-sample/> LV.TST.1983.10.2

Izliektā daudzskaldnī katrai skaldnei ir pāra skaits malu. Pierādīt, ka katrai slēgtai lauztai līnijai, kas iet pa daudzskaldņa šķautnēm, ir pāra skaits posmu.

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

Apskatīsim patvaļīgu slēgtu lauztu līniju, kas iet pa daudzskaldņa šķautnēm. Katra šāda slēgta lauzta līnija sadala daudzskaldņa virsmu divās daļās. Apskatīsim skaldnes, kuras veido vienu no tām; to šķautņu skaitus apzīmēsim ar $s_1,s_2,\ldots,s_n$. Tad apskatāmās lauztās līnijas posmu skaits ir $N=s_1+s_2+\cdots+s_n-2k$, kur $k$ – to šķautņu skaits, kas atrodas apskatāmā apgabala iekšpusē (lai iegūtu lauztās līnijas posmu skaitu, t.i., kontūra posmu skaitu, no summas $s_1+s_2+\cdots+s_n$ jāatņem visas apgabala iekšējās šķautnes, katra divas reizes). Tā kā visi $s_i$ ir pāra skaitļi, tad arī $N$ ir pāra skaitlis.


# <lo-sample/> LV.TST.1983.10.3

Par skaitļu virkni $(x_n)$ dots, ka $x_1=0$ un katram naturālam $n$ pastāv vienādība

$$
x_{n+1}=5x_n+\sqrt{24x_n^2+1}.
$$

Pierādīt, ka visi šīs virknes locekļi ir veseli skaitļi.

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

Skaidrs, ka $x_1=0$, $x_2=1$. No dotās vienādības iegūstam

$$x_{n+1}-5x_n=\sqrt{24x_n^2+1},$$

$$x_{n+1}^2-10x_{n+1}x_n+25x_n^2=24x_n^2+1,$$

$$(1)\quad x_n^2-10x_{n+1}x_n+\left(x_{n+1}^2-1\right)=0.$$

Ievietojot vienādībā $(1)$ $n$ vietā $n+1$, iegūstam

$$x_{n+1}^{2}-10x_{n+2}x_{n+1}+\left(x_{n+2}^{2}-1\right)=0$$

jeb

$$(2)\quad x_{n+2}^{2}-10x_{n+2}x_{n+1}+\left(x_{n+1}^{2}-1\right)=0.$$

Apskatām kvadrātvienādojumu $t^{2}-10x_{n+1}t+\left(x_{n+1}^{2}-1\right)=0$.

No $(1)$ un $(2)$ redzams, ka gan $x_n$, gan $x_{n+2}$ ir tā saknes. Tā kā $x_{n+2}>x_n$, tad tās ir dažādas, un pēc Vjeta teorēmas

$$x_{n+2}=10x_{n+1}-x_n.$$

Tā kā $x_1$ un $x_2$ -- veseli skaitļi, tad arī $x_3$ un visu citu virknes $(x_n)$ locekļu vērtības būs veseli skaitļi.


# <lo-sample/> LV.TST.1983.10.4

Plakne sadalīta kvadrātos kā rūtiņu lapa. Dots, ka $ABCDE$ ir izliekts piecstūris, kura visas virsotnes atrodas kvadrātu virsotnēs. Pierādīt, ka šī piecstūra iekšpusē (ne uz tā kontūras!) atrodas vismaz viena kvadrāta virsotne.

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

Vispirms pierādīsim palīgrezultātu: vismaz divi no piecstūra $ABCDE$ blakusesošajiem iekšējiem leņķiem ir tādi, ka to lielumu summa pārsniedz $180^{\circ}$. Tiešām, ja pieņemtu pretējo, ka

$$
\begin{aligned}
\angle A+\angle B &\le 180^{\circ}\\
\angle B+\angle C &\le 180^{\circ}\\
\angle C+\angle D &\le 180^{\circ}\\
\angle D+\angle E &\le 180^{\circ}\\
\angle E+\angle A &\le 180^{\circ}
\end{aligned}
$$

tad, saskaitot šīs vienādības, iegūtu $\angle A+\angle B+\angle C+\angle D+\angle E\le 450^{\circ}$, kas ir pretrunā ar to, ka piecstūra iekšējo leņķu lielumu summa ir $540^{\circ}$.

Pieņemsim, ka $\angle A+\angle B>180^{\circ}$. Pieņemsim, ka $C$ atrodas tālāk (vai tādā pašā attālumā) no taisnes $AB$ nekā $E$. Apskatām tad paralelograma ceturto virsotni $F$, kura trīs pēc kārtas ņemtas virsotnes ir $B$, $A$, un $E$. Tā kā piecstūra piektā virsotne $D$ atrodas virs $EF$ – citādi piecstūris nebūtu izliekts – tad $F$ atrodas piecstūra $ABCDE$ iekšpusē; tā kā $A$, $B$ un $E$ ir rūtiņu stūros, tad arī $F$ ir rūtiņas stūrī (nogrieznis $BF$ attiecībā pret rūtiņām ir novietots tāpat kā $AE$ – tie ir paralēli un vienāda garuma, un $B$ tāpat kā $A$ ir rūtiņas virsotnē). Vajadzīgais ir pierādīts.


# <lo-sample/> LV.TST.1983.10.5

Pierādīt, ka visiem reāliem $x$ pastāv nevienādība

$$
1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}+\frac{x^6}{720}>0.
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

Apzīmēsim

$$P(x)=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}+\frac{x^6}{720}.$$

$P(x)$ ir pāra pakāpes polinoms; koeficients pie augstākās pakāpes ir pozitīvs. Tātad $P(x)\to\infty$, ja $x\to\pm\infty$. Tāpēc polinoms $P(x)$ savu mazāko vērtību pieņem kādā no lokālā minimuma punktiem, kur $P'(x)=0$. Bet

$$P'(x)=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120}.$$

Ja kādai $x$ vērtībai $P'(x)=0$ ($x\ne 0$, jo $P'(0)=1$), tad $P(x)=P'(x)+\frac{x^6}{720}>0$.

Tātad arī minimuma punktos $P(x)>0$. Tas nozīmē, ka $P(x)>0$ visiem reāliem $x$.


# <lo-sample/> LV.TST.1983.11.1

Pa apli izrakstīti daži (vismaz trīs) dažādi skaitļi. Katrs skaitlis vienāds ar abu tam blakus uzrakstīto skaitļu reizinājumu. Cik skaitļu uzrakstīts?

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

Skaidrs, ka neviens no uzrakstītajiem skaitļiem nav $0$. Ja $a$, $b$, $c$ – trīs pēc kārtas uzrakstīti skaitļi, tad

$$a \cdot c=b \quad \Leftrightarrow \quad c=\frac{b}{a}.$$

Līdzīgi iegūstam, ka nākošie skaitļi būs

$$d=\frac{c}{b}=\frac{1}{a},$$

$$e=\frac{d}{c}=\frac{1}{ac},$$

$$f=\frac{e}{d}=\frac{1}{c},$$

$$g=\frac{f}{e}=a.$$

Tā kā visi uzrakstītie skaitļi ir dažādi, tad skaitlim $g$ jābūt pirmajam uzrakstītajam skaitlim $a$, un vairāk par $6$ skaitļiem uzrakstīt nevar.

Sešus skaitļus var izvēlēties šādi: $2$, $3$, $\frac{3}{2}$, $\frac{1}{2}$, $\frac{1}{3}$, $\frac{2}{3}$.

Atsevišķi aplūkojot gadījumus, kad ir $3$, $4$ vai $5$ skaitļi, iegūstam pretrunu.


# <lo-sample/> LV.TST.1983.11.2

Dots, ka $OA_1B_1C_1D_1$ un $OA_2B_2C_2D_2$ -- divi regulāri piecstūri, kas kaut kā novietoti telpā. Pierādīt, ka taisnes $A_1A_2, B_1B_2, C_1C_2, D_1D_2$ visas ir paralēlas vienai plaknei.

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

Tā kā jebkuri divi nekolineāri vektori plaknē veido bāzi, tad

$$\overrightarrow{OC_1}=\alpha \overrightarrow{OA_1}+\beta \overrightarrow{OB_1},$$

$$\overrightarrow{OC_2}=\alpha \overrightarrow{OA_2}+\beta \overrightarrow{OB_2}.$$

Ievērojot, ka piecstūri ir līdzīgi, koeficienti $\alpha$ un $\beta$ vienādībās ir vienādi. Atņemot no pirmās vienādības otro, iegūstam

$$\overrightarrow{C_1C_2}=\alpha \overrightarrow{A_1A_2}+\beta \overrightarrow{B_1B_2}.$$

Tas nozīmē, ka taisne $C_1C_2$ ir paralēla plaknei, kuru nosaka vektori $\overrightarrow{A_1A_2}$ un $\overrightarrow{B_1B_2}$. To pašu iegūstam arī taisnei $D_1D_2$.


# <lo-sample/> LV.TST.1983.11.3

Dots, ka vienādojumam

$$
x^n+a_1x^{n-1}+a_2x^{n-2}+\cdots+a_{n-1}x+a_n=0
$$

ir $n$ dažādas saknes. Pierādīt, ka starp tām var atrast tādu sakni $r$, ka $|r|\ge \frac{|a_1|}{n}$.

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

No Vjeta teorēmas $n$-tās pakāpes vienādojumam seko, ka $r_1+r_2+\cdots+r_n=-a_1$.

Tātad $|r_1|+|r_2|+\cdots+|r_n|\geq |r_1+r_2+\cdots+r_n|=|a_1|$, un eksistē tāds $i$, ka $|r_i|\geq \frac{|a_1|}{n}$.


# <lo-sample/> LV.TST.1983.11.4

Pierādīt, ka katram pirmskaitlim $p$ var atrast tādus naturālus skaitļus $x$ un $y$, ka $x^2 + y^2 + 1$ dalās ar $p$.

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

Ja $p=2$, var ņemt $x=1$, $y=2$. Pieņemsim, ka $p$ – nepāra skaitlis. Apskatīsim $\frac{p+1}{2}$ skaitļus $0,1,2,\ldots,\frac{p-1}{2}$. Pierādīsim, ka to kvadrāti dod dažādus atlikumus, dalot ar $p$.

Tiešām, ja $x_1^2$ un $x_2^2$ dotu vienādus atlikumus, dalot ar $p$, tad $x_1^2-x_2^2=(x_1+x_2)(x_1-x_2)$ dalās ar $p$. Bet tā nevar būt, jo $0<|x_1+x_2|<p$ un $0<|x_1-x_2|<p$.

Līdzīgi arī $\frac{p+1}{2}$ skaitļi $-0^2-1,-1^2-1,-2^2-1,\ldots,-\left(\frac{p-1}{2}\right)^2-1$ dod dažādus atlikumus, dalot ar $p$.

Abās apskatāmajās skaitļu grupās kopā ir $p+1$ skaitļi. Tāpēc vismaz divi no tiem dod vienādus atlikumus, dalot ar $p$. Viens no šiem skaitļiem ir $x^2$, otrs ir $-y^2-1$. To starpība $x^2+y^2+1$ dalās ar $p$.


# <lo-sample/> LV.TST.1983.11.5

Telpā doti $3n$ punkti. Nekādi $3$ no tiem neatrodas uz vienas taisnes un nekādi $4$ nepieder pie vienas plaknes. Tieši $n$ no šiem punktiem nokrāsoti sarkani, tieši $n$ – zili un tieši $n$ – zaļi. Pierādīt, ka var izveidot $n$ trijstūrus tā, ka katram trijstūrim viena virsotne ir sarkana, viena -- zila un viena – zaļa, un turklāt nekādiem diviem dažādiem trijstūriem nav kopīgu punktu.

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

No visiem sadalījumiem $n$ trijniekos (katrā trijniekā ir dažādu krāsu punkti) izvēlēsimies sadalījumu, kuram trijstūru laukumu summa ir vismazākā. Var pierādīt, ka tādā gadījumā trijstūri nešķeļas.
