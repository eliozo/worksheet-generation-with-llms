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
