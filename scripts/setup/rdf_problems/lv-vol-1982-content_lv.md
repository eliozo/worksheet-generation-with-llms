# <lo-sample/> LV.VOL.1982.8.1

Pierādīt, ka neviens no skaitļiem

**(A)** $10101010101010101$;

**(B)** $101010101010\ldots101$ ($1982$ vieninieki un $1981$ nulle)

nav pirmskaitlis.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pirmā apskatāmā skaitļa ciparu summa ir $9$. Tāpēc tas dalās ar $9$ un nevar būt pirmskaitlis.

**(B)** Otrais skaitlis dalās ar $101$ un tāpēc nav pirmskaitlis.


# <lo-sample/> LV.VOL.1982.8.2

Izliektā četrstūrī $ABCD$ punkti $M$, $N$, $K$ un $L$ ir attiecīgi malu $AB$, $BC$, $CD$, $DA$ viduspunkti. Dots, ka $MK \perp NL$. Pierādīt, ka $AC=BD$.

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

No trijstūra viduslīnijas īpašības seko, ka $MN \parallel AC \parallel LK$, $ML \parallel BD \parallel NK$. Tātad $MNKL$ ir paralelograms, kuram pēc dotā diagonāles ir perpendikulāras; tātad tas ir rombs. No šejienes $AC = 2MN = 2NK = BD$.


# <lo-sample/> LV.VOL.1982.8.3

Ar cipariem $1; 9; 8; 2$, izmantojot tos katru tieši vienu reizi, kā arī vajadzīgajā daudzumā izmantojot kvadrātsaknes, saskaitīšanas, atņemšanas, reizināšanas, dalīšanas zīmes un iekavas, izsacīt visus naturālos skaitļus no $1$ līdz $12$ ieskaitot. Piemēram, $1+9+8+2=20$.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Prasīto var izdarīt, piemēram, šādi:

$$
1 = 2 - \frac{8+1}{9};\quad 2 = 1 - 9 + 8 + 2;\quad 3 = 2 + \frac{8+1}{9};\quad 4 = 1 + 9 - 8 + 2;
$$

$$
5 = 8 - \frac{9}{1+2};\quad 6 = 9 + 1 - \frac{8}{2};\quad 7 = 2 \cdot 8 \cdot 1 - 9;\quad 8 = 8 \cdot 2 - 9 + 1;
$$

$$
9 = 2 \cdot 9 - 8 - 1;\quad 10 = 2 \cdot 9 - 1 \cdot 8;\quad 11 = 2 \cdot 9 - 8 + 1;\quad 12 = (1+9) \cdot 2 - 8.
$$


# <lo-sample/> LV.VOL.1982.8.4

Trijstūrī $\triangle ABC$ novilkta leņķa $\angle A$ bisektrise $AK$. Dots, ka ap trijstūri $\triangle ABC$ apvilktās riņķa līnijas un trijstūrī $\triangle ABK$ ievilktās riņķa līnijas centri sakrīt. Aprēķināt trijstūra $\triangle ABC$ leņķus.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ap trijstūri $ABC$ apvilktās riņķa līnijas centrs atrodas uz leņķa $ABC$ bisektrises. Tātad tas atrodas vienādā attālumā no trijstūra $ABC$ malām $AB$ un $BC$. Šīs malas ir apvilktās riņķa līnijas hordas; tāpēc tām jābūt vienādām, un trijstūris $ABC$ ir vienādsānu. Tālāk, izmantojot teorēmu par ievilkto leņķi, atrodam trijstūra leņķus. Tie ir $72^{\circ}$, $72^{\circ}$, $36^{\circ}$.


# <lo-sample/> LV.VOL.1982.8.5

Virkni $(a_n)$ definē ar nosacījumiem $a_1=a_2=a_3=1$ un $a_{k+3}=2\cdot a_k+a_{k+1}+a_{k+2}$ katram naturālam $k$. Aprēķināt $a_1+a_2+\cdots+a_{98}+a_{99}$.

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

Pēc dotā pakāpeniski aprēķinām:

$$
a_{n+3} = 2a_n + a_{n+1} + a_{n+2},
$$

$$
a_{n+4} = 2a_{n+1} + a_{n+2} + (2a_n + a_{n+1} + a_{n+2}) = 2a_n + 3a_{n+1} + 2a_{n+2},
$$

$$
a_{n+5} = 4a_n + 4a_{n+1} + 5a_{n+2}.
$$

Saskaitot vienādības, iegūstam sakarību $a_{n+3}+a_{n+4}+a_{n+5}=8(a_n+a_{n+1}+a_{n+2})$, kas nozīmē, ka katru nākošo $3$ locekļu summa ir $8$ reizes lielāka par iepriekšējo. Tāpēc

$$
a_1+a_2+a_3+\cdots+a_{99}=(a_1+a_2+a_3)+(a_4+a_5+a_6)+\cdots+(a_{97}+a_{98}+a_{99})=
$$

$$
3+3\cdot 8+3\cdot 8^2+\cdots+3\cdot 8^{32}=\frac{3}{7}(8^{33}-1).
$$


# <lo-sample/> LV.VOL.1982.9.1

Dots, ka $A$ un $B$ – naturāli skaitļi. Zināms, ka $A\cdot B$ ir trīsciparu skaitlis, kura visi cipari vienādi, bet $A+B$ ir divciparu skaitlis, kura abi cipari vienādi. Atrast $A$ un $B$.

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

Tā kā doto skaitļu reizinājums dalās ar $111$, tātad arī ar pirmskaitli $37$, tad viens no dotajiem skaitļiem dalās ar $37$. Šis skaitlis var būt $37$ vai $74$. Ar pārlasi, izmantojot to, ka skaitļu summa ir divciparu skaitlis ar vienādiem cipariem, atrodam meklējamos pārus. Tie ir $(74,3)$, $(3,74)$, $(37,18)$, $(18,37)$.


# <lo-sample/> LV.VOL.1982.9.2

Pierādīt, ka kvadrātu var sagriezt $n$ kvadrātos (to izmēri var būt gan dažādi, gan vienādi), ja $n \geq 6$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kā redzams no zīmējuma, kvadrātu var sagriezt $6$, $7$ un $8$ kvadrātos.

![](LV.VOL.1982.9.2A.png){ width=300px }

32.1. zīm.

Ievērosim, ka jebkurā zīmējumā, sagriežot jebkuru no kvadrātiem četros kvadrātos, kvadrātu skaits palielinās par $3$. Tātad no sadalījuma $6$ kvadrātos var iegūt sadalījumu $9$ kvadrātos;

no sadalījuma $7$ kvadrātos – sadalījumu $10$ kvadrātos,

no sadalījuma $8$ kvadrātos – sadalījumu $11$ kvadrātos,

no sadalījuma $9$ kvadrātos – sadalījumu $12$ kvadrātos, utt.

Redzam, ka varēsim iegūt sadalījumu $n$ kvadrātos jebkuram naturālam skaitlim $n \geq 6$.


# <lo-sample/> LV.VOL.1982.9.3

Vai eksistē tāda virkne $(a_n)$, ka vienlaikus ir spēkā šādi divi nosacījumi:

**(A)** $\lim_{t\to\infty} a_{6t+1}=1$;

**(B)** $\lim_{k\to\infty} a_{5k}=2$? ($k$ un $t$ — naturāli skaitļi).

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, neeksistē. Tā kā jebkurš skaitlis $30m+25$ ir izsakāms gan formā $6t+1$, gan formā $5k$, tad virkne $a_{30m+25}$ ir gan virknes $a_{6t+1}$, gan virknes $a_{5k}$ apakšvirkne. Tādā gadījumā pēc dotā tās robežai būtu vienlaicīgi jābūt vienādai ar $1$ un $2$, bet tas nav iespējams.


# <lo-sample/> LV.VOL.1982.9.4

Plaknē doti $n$ punkti, kas nokrāsoti sarkanā krāsā. No katra šī punkta ar paralēlu pārnesumu par vektoru $\vec a$ iegūts viens zils punkts (neviens zilais punkts nesakrīt ne ar vienu sarkano, un nekādi $3$ no $2n$ punktiem neatrodas uz vienas taisnes); katru sarkano punktu savieno ar vienu zilo punktu, novelkot taisnes nogriezni (dažādus sarkanos punktus savieno ar dažiem zilajiem). Pierādīt, ka iegūto $n$ taisnes nogriežņu garumu summa ir vismazākā tad, ja katrs sarkanais punkts savienots ar zilo punktu, kas no sarkanā iegūts ar paralēlo pārnesi.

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

Jāaplūko vektori, kas savieno sarkanos punktus ar zilajiem, un to projekcijas uz taisni, kas paralēla vektoram $\vec a$.


# <lo-sample/> LV.VOL.1982.9.5

Riņķis sadalīts $10$ sektoros, katra sektora centra leņķa lielums ir $36^{\circ}$. Katrā sektorā atrodas pa vienai figūriņai. Ar vienu gājienu atļauts vienu figūriņu pārbīdīt vai nu uz blakus sektoru, vai arī uz pretējo sektoru. Vai šādā ceļā var savākt visas figūriņas vienā sektorā, izdarot tieši $1982$ gājienus?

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

Iekrāsosim sektorus melnā un baltā krāsā tā, ka blakusstāvošie sektori iekrāsoti dažādās krāsās (tad arī pretējie sektori iekrāsoti dažādi). Ievērosim, ka katrā gājienā figūra pārvietojas uz pretējās krāsas sektoru. Sākotnēji melnajos sektoros atrodas $5$, t.i., nepāra skaits figūru. Katrā gājienā mainās figūru skaita paritāte, kuras atrodas melnajos sektoros. Tātad pēc $1982$ gājieniem melnajos sektoros atradīsies nepāra skaits figūru. Ja tās atrastos visas vienā sektorā, tad melnajos sektoros atrastos $0$ vai $10$, t.i., pāra skaits figūru. Tātad prasīto izdarīt nav iespējams.


# <lo-sample/> LV.VOL.1982.10.1

Pierādīt identitāti

$$
\sin^2(\alpha+\beta)+\cos^2(\alpha-\beta)=1+\sin 2\alpha \sin 2\beta.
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

Pakāpeniski pārveidojot izteiksmi vienādības kreisajā pusē, iegūstam

$$
\sin^2(\alpha+\beta)+\cos^2(\alpha-\beta)=\frac{1-\cos(2\alpha+2\beta)}{2}+\frac{1+\cos(2\alpha-2\beta)}{2}=
$$

$$
1+\frac{1}{2}(-\cos(2\alpha+2\beta)+\cos(2\alpha-2\beta))=
$$

$$
1+\frac{1}{2}(\sin 2\alpha\cdot\sin 2\beta-\cos 2\alpha\cdot\cos 2\beta+\cos 2\alpha\cdot\cos 2\beta+\sin 2\alpha\cdot\sin 2\beta)=
$$

$$
1+\sin 2\alpha\cdot\sin 2\beta.
$$

Prasītais pierādīts.


# <lo-sample/> LV.VOL.1982.10.2

Atrast visus tos $x$, kas vienlaikus apmierina nevienādības $0^{\circ}<x<90^{\circ}$ un $\sin 2x>\sin 3x$.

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

Izmantojot formulas, doto nevienādību pārveidojam formā

$$
2\cdot\sin x\cdot\cos x>3\cdot\sin x-4\cdot\sin^3 x \quad \Leftrightarrow \quad \sin x(2\cdot\cos x-3+4\cdot\sin^2 x)>0.
$$

Tā kā pie $0^{\circ}<x<90^{\circ}$ pastāv nevienādība $\sin x>0$, iegūstam

$$
2\cdot\cos x-3+4\cdot\sin^2 x>0 \quad \Leftrightarrow \quad 4\cdot\cos^2 x-2\cdot\cos x-1<0.
$$

Tātad

$$
\frac{1-\sqrt{5}}{4}<\cos x<\frac{1+\sqrt{5}}{4}.
$$

Ievērojot, ka $0^{\circ}<x<90^{\circ}$, iegūstam atbildi.

Atbilde: $\arccos\frac{\sqrt{5}+1}{4}<x<90^{\circ}$.


# <lo-sample/> LV.VOL.1982.10.3

Dota trijstūra piramīda $ABCD$.

**(A)** Pierādīt, ka piramīdas šķēlums ar plakni, kas paralēla šķautnēm $AB$ un $CD$, ir paralelograms (dots, ka šķēlums ir četrstūris).

**(B)** Dots, ka piramīdas šķēlums ar plakni, kas paralēla $AB$ un $CD$, ir taisnstūris, un arī šķēlums ar plakni, kas paralēla $AC$ un $BD$, ir taisnstūris.

Pierādīt, ka arī šķēlums ar plakni, kas paralēla $AD$ un $BC$, ir taisnstūris.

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

**(A)** Apzīmēsim šo šķēlumu ar $KLMN$, bet šķēlējplakni ar $\alpha$. Ja $LM$ krustotos ar $AB$, tad $AB$ krustotos ar $\alpha$, bet dots, ka $AB \parallel \alpha$. Tāpēc $LM \parallel AB$. Līdzīgi pierāda, ka $KN \parallel AB$, $KL \parallel CD$, $NM \parallel CD$. No šejienes seko, ka $KLMN$ ir paralelograms.

![](LV.VOL.1982.10.3A.png){ width=200px }

32.2. zīm.

**(B)** Pierādīsim otro apgalvojumu. No pirmās daļas risinājuma seko, ka $AB \perp CD$ un $AC \perp BD$. Pamatojoties uz vektoru skalārā reizinājuma īpašībām, tas nozīmē, ka $(\overline{AB}, \overline{CD})=0$ un $(\overline{AC}, \overline{BD})=0$. No šejienes iegūstam

$$
(\overline{AD}, \overline{BC})=(\overline{AB}+\overline{BD}, \overline{BD}+\overline{DC})=(\overline{AB}, \overline{DC})+(\overline{BD}, \overline{AB}+\overline{BD}+\overline{DC})=
$$

$$
(\overline{AB}, \overline{DC})+(\overline{BD}, \overline{AC})=0.
$$

Tas nozīmē, ka $AD \perp BC$. No šejienes, pamatojoties uz pirmās daļas atrisinājumu, iegūstam prasīto.


# <lo-sample/> LV.VOL.1982.10.4

Apskatām $25$ vektorus, kas savieno regulāra $25$-stūra centru ar tā virsotnēm.

Cik un kādi no šiem vektoriem jāizvēlas, lai izraudzīto vektoru summas garums būtu lielākais iespējamais?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Izvēlēsimies vektoru sistēmu $S$, kuras summa ir visgarākā. Šo summu apzīmēsim ar $\vec{s}$. Caur $25$-stūra centru $O$ novilksim taisni perpendikulāri $\vec{s}$. Taisne $t$ sadala plakni divās pusplaknēs. To, kura satur vektoru $\vec{s}$, sauksim par pozitīvo. Pierādīsim divas lemmas.

*Lemma.* Sistēma $S$ satur visus vektorus, kuru galapunkti atrodas pozitīvajā pusplaknē.

*Lemma.* Sistēma $S$ nesatur nevienu vektoru, kuru galapunkti atrodas negatīvajā pusplaknē.

Pierādījums seko no tā, ka pirmajā gadījumā, pievienojot vektoru ar galapunktu pozitīvajā pusplaknē, mēs palielinātu vektoru summas garumu; bet otrajā gadījumā, atmetot vektoru ar galapunktu negatīvajā pusplaknē, mēs palielinātu vektoru summas garumu.

No šīm lemmām seko, ka sistēma $S$ satur $12$ vai $13$ pēc kārtas ņemtus vektorus. Jebkuras šādas vektoru sistēmas summas garums ir konstants lielums.


# <lo-sample/> LV.VOL.1982.10.5

Dots, ka $a$, $b$, $c$, $d$ – naturāli skaitļi. Pierādīt, ka $(a-b)(a-c)(a-d)(b-c)(b-d)(c-d)$ dalās ar $12$.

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

No četriem skaitļiem $a, b, c, d$ vismaz divi dod vienādus atlikumus, dalot ar $3$. Šo skaitļu starpība dalās ar $3$, tātad arī apskatāmais reizinājums dalās ar $3$.

Ja starp dotajiem skaitļiem ir vismaz $3$ vienādas paritātes skaitļi, tad to savstarpējās starpības dalās ar $2$, un viss reizinājums dalās ar $8$.

Pretējā gadījumā ir divi pāra skaitļi, kuru starpība dalās ar $2$, un divi nepāra skaitļi, kuru starpība dalās ar $2$. Arī šajā gadījumā reizinājums dalās ar $4$.

Tātad reizinājums dalās gan ar $3$, gan ar $4$, tāpēc tas dalās ar $12$.


# <lo-sample/> LV.VOL.1982.11.1

Atrisināt vienādojumu $\cos^2 x+\cos^2 2x=1$.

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

Vienādojumu pārveidojam formā

$$2\cos^2 2x+\cos 2x-1=0.$$

Apzīmējot $y=\cos 2x$, atrisinām vienādojumu.

Atbilde: $x \in \left\{\dfrac{\pi}{2}+\pi n,\ \pm\dfrac{\pi}{6}+\pi n\right\}, \quad n \in \mathbb{Z}$.


# <lo-sample/> LV.VOL.1982.11.2

Izliektā četrstūrī $ABCD$ malu $AB$ un $CD$ pagarinājumi krustojas punktā $E$, bet malu $AD$ un $BC$ pagarinājumi – punktā $F$. Dots, ka trijstūru $ADE$ un $ABF$ laukumi ir vienādi. Pierādīt, ka $BD\parallel EF$. (Abi trijstūri $ADE$ un $ABF$ satur četrstūri $ABCD$.)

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

Tā kā $S_{ADE}=S_{ABF}$, tad, atņemot no abām vienādības pusēm $S_{ABCD}$ un pieskaitot abām vienādības pusēm $S_{ECF}$, iegūstam $S_{EBF}=S_{EDF}$. Tā kā abiem trijstūriem $EBF$ un $EDF$ ir kopīgs pamats, tad arī to augstumi $BX$ un $DY$ ir vienādi. Bet tas nozīmē, ka $EF \parallel BD$.

![](LV.VOL.1982.11.2A.png){ width=250px }

32.3. zīm.


# <lo-sample/> LV.VOL.1982.11.3

Divi trijstūri $\triangle ABC$ un $\triangle A_1B_1C_1$ novietoti telpā tā, ka taisnes $AA_1$, $BB_1$ un $CC_1$ ir paralēlas un neatrodas visas vienā plaknē. Pierādīt, ka piramīdu $ABCA_1$ un $A_1B_1C_1A$ tilpumi ir vienādi.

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

Šīm trijstūra piramīdām ir vienāda laukuma pamata trijstūri: $AA_1B$ -- pirmajai piramīdai, $AA_1B_1$ -- otrajai piramīdai (tiem ir kopīgs pamats $AA_1$ un vienādi augstumi, kā perpendikuli starp paralēlām taisnēm $AA_1$ un $BB_1$). Tāpat šīm piramīdām ir vienādi augstumi – attālums no taisnes $CC_1$ līdz plaknei $AA_1B_1B$. Tātad to tilpumi ir vienādi.


# <lo-sample/> LV.VOL.1982.11.4

Funkcija $f(x)$ definēta visos nogriežņa $[0;\ 1]$ punktos. Zināms, ka $f(0)=f(1)=0$, un katriem $a$ un $b$ no $[0;\ 1]$ pastāv nevienādība

$$
f\left(\frac{a+b}{2}\right)\le f(a)+f(b).
$$

**(A)** Pierādīt, ka $f(x)=0$ bezgalīgi daudziem $x$ no nogriežņa $[0;\ 1]$.

**(B)** Vai eksistē tāda funkcija $f(x)$, kas apmierina uzdevuma nosacījumus un ne visos nogriežņa $[0;\ 1]$ punktos ir $0$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ievietojot dotajā nevienādībā $a=b$, iegūstam, ka $f(a)\geq 0$ visiem $a$. Ņemot $a=0$ un $b=1$, iegūstam

$$
f\left(\dfrac{1}{2}\right)=f\left(\dfrac{0+1}{2}\right)\leq f(0)+f(1)=0.
$$

Tātad $f\left(\dfrac{1}{2}\right)=0$. Līdzīgi pierāda, ka $f\left(\dfrac{1}{2^n}\right)=0$. Tātad pirmais uzdevuma punkts pierādīts.

**(B)** Uzdevuma nosacījumus apmierina, piemēram, funkcija, kura ir vienāda ar $0$, ja $x=\dfrac{m}{2^k}$, kur $m$, $k$ – veseli skaitļi, un vienāda ar $1$ pārējām $x$ vērtībām. Pārbaudiet, ka šī funkcija apmierina uzdevuma nosacījumus.


# <lo-sample/> LV.VOL.1982.11.5

Plaknē doti $n$ punkti. Katri divi no tiem savienoti ar vienu līniju, kas nokrāsota balta, melna vai sarkana. Ir dots, ka ne no viena punkta neiziet visu triju krāsu līnijas, un nav tādu triju punktu, kurus visus pa pāriem savienotu vienas un tās pašas krāsas līnijas. Kāda ir lielākā iespējamā $n$ vērtība?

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

Pierādīsim, ka punktu nevar būt vairāk par pieciem.

Pieņemsim, ka ir $6$ punkti. Aplūkosim vienu punktu $A$. No tā iziet tikai divu krāsu līnijas. Tāpēc var atrast $3$ tādus punktus $B$, $C$, $D$, kurus ar $A$ savieno vienas krāsas (melnas) līnija. Nekādus divus no punktiem $B$, $C$, $D$ nevar savienot melna līnija, jo citādi veidotos melns trijstūris.

Pieņemsim, ka līnija $BC$ ir sarkana. Tad līnijas $BD$ un $CD$ nevar būt baltas, jo tad no vienas virsotnes izietu trīs krāsu līnijas. Tātad līnijas $BD$ un $CD$ ir sarkanas, bet tas nozīmē, ka $3$ punkti $B$, $C$, $D$ savienoti ar vienas krāsas līnijām. Tātad punktu ir ne vairāk kā $5$.

Piemērs ar $5$ punktiem ir šāds: regulāra piecstūra malas nokrāsojam melnas, bet diagonāles baltas.


# <lo-sample/> LV.TST.1982.8_9.1

Atrisināt naturālos skaitļos vienādojumu sistēmu
$$
\begin{cases}
x^3-y^3-z^3=3xyz,\\
x^2=2(y+z).
\end{cases}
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

No pirmā vienādojuma seko, ka $x>y$ un $x>z$. No otrā vienādojuma iegūstam

$$x^2=2\cdot(y+z)<2\cdot(x+x)\quad\Longleftrightarrow\quad x\cdot(x-4)<0.$$

Tā kā $x$ ir naturāls skaitlis, tad der tikai vērtības $x=1$, $x=2$, $x=3$. No otrā vienādojuma seko, ka $x$ ir pāra skaitlis; tātad $x=2$, $x^2=4=2\cdot(y+z)$, $y=z=1$. Pārbaude parāda, ka atrisinājums $(2,1,1)$ apmierina arī pirmo vienādojumu.


# <lo-sample/> LV.TST.1982.8_9.2

$A, B, C, D, E, F$ ir izliekta sešstūra pēc kārtas ņemtu malu viduspunkti. Pierādīt, ka slēgtās lauztās līnijas $ABCDEFA$ garums ir lielāks par šī sešstūra pusperimetru.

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

Skat. 32.4. zīm.

![](LV.TST.1982.8_9.2A.png){ width=300px }

32.4. zīm.

Tā kā $AB$ ir trijstūra $\triangle MKN$ viduslīnija, tad $AB=\frac{1}{2}\cdot MN$. Tāpēc, lai uzdevums būtu atrisināts, pietiek pierādīt, ka sešstūra $MKNLST$ perimetrs mazāks par tā sešu diagonāļu $MN$, $KL$, $NS$, $LT$, $SM$, $TK$ garumu summu. Katrai no diagonālēm aplūkojam divus tās malējos nogriežņus. Piemēram, diagonālei $MN$ tie ir nogriežņi $MA_1$ un $B_1N$. No trijstūra nevienādības seko, ka jau šo diagonāļu daļu summa lielāka par sešstūra perimetru. Tiešām, summējot nevienādības

$$MA_1 + A_1K > MK,\quad KB_1 + B_1N > KN,\quad NC_1 + C_1L > NL,$$

$$LD_1 + D_1S > LS,\quad SE_1 + E_1T > ST,\quad TF_1 + F_1M > TM,$$

iegūsim prasīto nevienādību.


# <lo-sample/> LV.TST.1982.8_9.3

Vai iespējams ar šaha zirdziņu apiet visus lauciņus uz galdiņa ar izmēriem $4\cdot 1982$ lauciņi tā, lai uz katra lauciņa zirdziņš nonāktu tieši vienu reizi un ar pēdējo gājienu atgrieztos uz tā lauciņa, uz kura atrodas sākumā?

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

Vispirms iekrāsosim galdiņu šahveida kārtībā. Skaidrs, ka zirdziņa kustības laikā krāsas mainīsies šādi: $m, b, m, b, m, b, \ldots$. Augšējo un apakšējo galdiņa rindas sauksim par ārējām. Ārējo un iekšējo lauciņu skaits ir vienāds. No katra ārēja lauciņa zirdziņš nonāk iekšējā lauciņā. Tā kā ārējo un iekšējo lauciņu skaits ir vienāds un zirdziņš apiet visus lauciņus, tad no katra iekšēja lauciņa tam jāiet uz ārējo lauciņu. Tas nozīmē, ka apgaitas laikā ārējie un iekšējie lauciņi arī mainīsies šādi: $\text{ā}, \text{ie}, \text{ā}, \text{ie}, \text{ā}, \text{ie}, \ldots$. Tā kā arī lauciņu krāsas mainās pamīšus, tad visu ārējo lauciņu krāsām ir jābūt vienādām. Iegūta pretruna, kas nozīmē, ka apiet šādu galdiņu zirdziņš nevarēs.


# <lo-sample/> LV.TST.1982.8_9.4

Riņķa līnijā ievilkts regulārs $10$-stūris un regulārs $9$-stūris, pie tam neviena $10$-stūra virsotne nesakrīt ne ar vienu $9$-stūra virsotni. Pierādīt, ka starp lokiem, kuros daudzstūru virsotnes sadala riņķa līniju, vismaz viena loka lielums nepārsniedz $2^{\circ}$.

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

Deviņstūra virsotnes sadala riņķa līniju $9$ lokos. Vismaz vienam no šiem lokiem pieder divas no desmitstūra virsotnēm. Tātad uz riņķa līnijas secīgi izvietoti punkti $A$, $B$, $C$, $D$, kur $A$ un $D$ — deviņstūra virsotnes, bet $B$ un $C$ — desmitstūra virsotnes.

Tā kā $\cup AD = 40^{\circ}$ un $\cup BC = 36^{\circ}$, tad $\cup AB + \cup CD = 4^{\circ}$. Tātad viens no šiem lokiem nepārsniedz $2^{\circ}$.


# <lo-sample/> LV.TST.1982.8_9.5

Vai var izrakstīt rindā

**(A)** naturālos skaitļus no $1$ līdz $4$,

**(B)** naturālos skaitļus no $1$ līdz $8$,

**(C)** naturālos skaitļus no $1$ līdz $16$ tādā kārtībā, lai nekādu divu uzrakstīto skaitļu vidējais aritmētiskais nebūtu vienāds ar kādu no skaitļiem, kas uzrakstīts starp tiem?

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

Jā, var.

**(A)** $1, 3, 4, 2$.

**(B)** $2, 6, 8, 4, 1, 5, 7, 3$.

**(C)** $4, 12, 16, 8, 2, 10, 14, 6, 3, 11, 15, 7, 1, 9, 13, 5$.

Šos sakārtojumus iegūst induktīvi. Ja skaitļi $a_1, a_2, \ldots, a_n$ apmierina uzdevuma prasības, tad arī $2n$ skaitļi $2a_1, 2a_2, \ldots, 2a_n, 2a_1 - 1, 2a_2 - 1, \ldots, 2a_n - 1$ apmierina uzdevuma prasības.


# <lo-sample/> LV.TST.1982.10.1

Skaitļa $1982^{1982}+1$ ciparu summa ir $A$. Skaitļa $A$ ciparu summa ir $B$. Skaitļa $B$ ciparu summa ir $C$. Skaitļa $C$ ciparu summa $D$. Atrast $D$.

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

Tā kā $1982^{1982} + 1 < 10000^{2000} = 10^{8000}$, tad sākotnējam skaitlim ir ne vairāk kā $8000$ ciparu. Tāpēc tā ciparu summa $A$ nepārsniedz $9 \cdot 8000 = 72000$. Līdzīgi iegūstam $B \leq 45$, $C \leq 12$, $D \leq 9$. Tā kā skaitlis un tā ciparu summa dod vienādus atlikumus pēc moduļa $9$, tad $1982^{1982} + 1 \equiv D \pmod 9$.

Tālāk veicam aprēķinus pēc moduļa $9$.

$$1982^{1982}+1=2^{6\cdot330+2}+1=64^{330}\cdot2^2+1=1^{330}\cdot4+1=5\pmod{9}.$$

Tātad $D=5$.


# <lo-sample/> LV.TST.1982.10.2

Tenisa turnīrā piedalījās $n$ vīrieši $2n$ jaunieši. Katrs dalībnieks ar katru citu spēlēja tieši vienu reizi (neizšķirtu nebija). Kopējais vīriešu uzvaru skaits attiecas pret kopējo jauniešu uzvaru skaitu kā $7:5$. Atrast $n$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Turnīrā vīrieši savā starpā izspēlēja $\frac{n(n-1)}{2}$ spēles un izcīnīja tikpat uzvaras. Jaunieši izspēlēja $n(2n-1)$ spēles un izcīnīja tikpat uzvaras. Vīrieši pret jauniešiem nospēlēja $2n^2$ spēles. Ja $x$ spēlēs uzvarēja vīrieši, tad kopējais vīriešu uzvaru skaits ir $\frac{n(n-1)}{2}+x$, bet kopējais jauniešu uzvaru skaits ir $n(2n-1)+(2n^2-x)$. Iegūstam vienādojumu

$$\frac{\frac{n(n-1)}{2}+x}{n(2n-1)+2n^2-x}=\frac{7}{5}.$$

To var pārveidot formā $24x=51n^2-9n$. Tā kā $x\leq2n^2$, tad $51n^2-9n\leq48n^2$, t.i. $n(n-3)\leq0$. Tā kā $n\ne0$, tad atliek pārbaudīt tikai vērtības $1$, $2$ un $3$. Izrādās, ka der tikai vērtība $n=3$. Tādā gadījumā $x=18$.

Šī $n$ vērtība der. Ja turnīrā piedalās $3$ vīrieši un $6$ jaunieši un visi vīrieši spēlēs pret jauniešiem izcīna uzvaras, tad kopā vīrieši izcīna $21$ uzvaru, bet jaunieši — $15$ uzvaras.


# <lo-sample/> LV.TST.1982.10.3

Dots, ka $0<x_1,\ x_2,\ x_3,\ x_4<1$. Pierādīt nevienādību
$$
x_1+x_2+x_3+x_4-x_1x_2-x_2x_3-x_3x_4-x_4x_1<2.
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

Pārveidojot doto izteiksmi, iegūstam

$$
\begin{aligned}
x_1+x_2+x_3+x_4-x_1x_2-x_2x_3-x_3x_4-x_4x_1={}&\\
x_1(1-x_2)+x_2(1-x_3)+x_3(1-x_4)+x_4(1-x_1)<{}&\\
(1-x_2)+x_2+(1-x_4)+x_4=2.
\end{aligned}
$$


# <lo-sample/> LV.TST.1982.10.4

Vai plaknē var izvietot galīga skaita punktu sistēmu tā, lai katram punktam starp izvietotajiem punktiem būtu tieši $3$ vistuvākie?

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

Jā, to var izdarīt, piemēram, tā kā parādīts 32.5. zīmējumā. Zīmējumā uzzīmētie nogriežņi visi ir vienādi; to galapunkti atrodas prasītās punktu sistēmas punktos.

![](LV.TST.1982.10.4A.png){ width=250px }

32.5.zīm.


# <lo-sample/> LV.TST.1982.10.5

Dota kvadrātveida tabula, kas sastāv no $5 \cdot 5$ rūtiņām. Katrā rūtiņā ierakstīts naturāls skaitlis. Ar vienu gājienu atļauts izvēlēties jebkuru kvadrātu, kas satur $2 \cdot 2$ vai $3 \cdot 3$ rūtiņas, un katrā šī kvadrāta rūtiņā ierakstītajam skaitlim pieskaitīt vieninieku.

Vai noteikti var panākt, lai visās $25$ rūtiņās ierakstītie skaitļi vienlaikus dalītos ar $5$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, ne noteikti.


# <lo-sample/> LV.TST.1982.11.1

Plaknē doti $1982$ punkti, no kuriem nekādi trīs neatrodas uz vienas taisnes. Pierādīt, ka var novilkt $991$ taisni tā, lai tās sadalītu plakni tādos apgabalos, ka neviens apgabals nesatur vairāk par vienu doto punktu. Vai novelkamo taišņu skaitu, t.i., $991$, nevar samazināt?

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms parādīsim, ka taišņu skaitu nevar samazināt.

Apskatīsim regulāra $1982$-stūra virsotnes. Lai tās visas atdalītu vienu no otras, katra $1982$-stūra mala ir jākrusto ar vismaz vienu novilkto taisni; ja malu $MN$ nekrusto neviena novilktā taisne, tad virsotnes $M$ un $N$ nebūs atdalītas. Pavisam ir $1982$ malas, bet viena taisne var krustot ne vairāk kā $2$ malas. Tātad nepieciešamas vismaz $\frac{1982}{2}=991$ taisnes.

Vispirms izvēlēsimies virzienu tā, lai šajā virzienā neietu neviena no taisnēm, kas savieno dotos punktus. Izvēloties taisni šajā virzienā un paralēli to pārvietojot, novietosim to tā, ka taisnes $t$ abās pusēs atrodas vienāds skaits (t.i. $991$) punktu. Pēc tam izvēlamies taisni $l_1$, kas savieno divus punktus $M$ un $N$ taisnes $t$ dažādās pusēs un visi pārējie punkti atrodas vienā pusē no $l_1$. To nedaudz paralēli pārbīdot, punkti $M$ un $N$ būs atdalīti no citiem punktiem, kā arī savstarpēji ar taisni $t$. Turpinot šo procesu, katra nākošā taisne atdalīs $2$ punktus no visiem pārējiem. Skaidrs, ka pēdējie $2$ punkti atdalīsies automātiski. Tātad kopā būs vajadzīgas $1+\frac{1982-2}{2}=991$ taisnes.


# <lo-sample/> LV.TST.1982.11.2

Kāds ir mazākais šaurlenķa trijstūru skaits, kādā var sagriezt kvadrātu? Neviena dalījuma trijstūra virsotne nedrīkst atrasties cita trijstūra malas iekšējā punktā.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kvadrātu var sagriezt $8$ šaurleņķa trijstūros tā kā parādīts zīmējumā.

![](LV.TST.1982.11.2A.png){ width=200px }

32.6. zīm.


# <lo-sample/> LV.TST.1982.11.3

Taisne $t$ krusto trīs trijstūra piramīdas augstumus. Pierādīt, ka $t$ krusto arī ceturto šīs piramīdas augstumu. (Ar piramīdas augstumu šeit saprotam taisni, kas iet caur virsotni perpendikulāri pretējai skaldnei.)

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

Apgalvojumu pierāda, izmantojot spēka momenta jēdziena matemātisko interpretāciju.


# <lo-sample/> LV.TST.1982.11.4

Dots, ka vienādojumam $x^4+ax^3+bx+c=0$ ir četras dažādas reālas saknes. Pierādīt, ka $ab<0$.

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

Uzdevuma pierādījums balstās uz faktu, ka taisne izliektas funkcijas grafiku var krustot ne vairāk kā divos punktos.


# <lo-sample/> LV.TST.1982.11.5

Katrā no trim valstīm dzīvo tieši $n$ zinātnieki. Katrs no viņiem sarakstās ar tieši $n+1$ zinātniekiem no abām pārējām valstīm kopā. Pierādīt, ka var izvēlēties katrā valstī pa vienam zinātniekam tā, ka visi trīs izraudzītie zinātnieki savā starpā sarakstās.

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

Aprēķināsim katra zinātnieka korespondentu skaitu gan vienā ārvalstī, gan otrā ārvalstī. Starp šiem $6n$ skaitļiem eksistē vismazākais (vai arī vairāki vismazākie); pieņemsim, ka tas ir $x$, un valsts $A$ zinātniekam $a$ valstī $B$ ir $x$ korespondentu. Tad valstī $C$ zinātniekam $a$ ir $n+1-x$ korespondentu.

Pieņemsim, ka $b$ ir viens no zinātnieka $a$ korespondentiem valstī $B$. Saskaņā ar skaitļa $x$ izvēli zinātniekam $b$ valstī $C$ ir vismaz $x$ korespondenti. Tātad zinātniekiem $a$ un $b$ valstī $C$ kopā ir vismaz $n+1-x+x=n+1$ korespondentu. Tā kā valstī $C$ ir tikai $n$ zinātnieku, tad tajā atradīsies tāds zinātnieks $c$, kas sarakstās gan ar $a$, gan ar $b$. Zinātniekus $a$, $b$, $c$ var pieņemt par meklētajiem zinātniekiem.
