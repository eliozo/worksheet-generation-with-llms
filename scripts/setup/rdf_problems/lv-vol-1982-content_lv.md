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
