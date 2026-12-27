# <lo-sample/> LV.VOL.1988.8.1

Vai eksistē tāda kvadrātfunkcija $y=ax^2+bx+c$, kurai vienlaikus ir spēkā šādi trīs nosacījumi: ja $x=1$, tad $y=7$; ja $x=5$, tad $y=8$; ja $x=9$, tad $y=9$?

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

Nē, neeksistē. Ja tāda funkcija eksistētu, tad
$$
\begin{cases}
a+b+c=7,\\
25a+5b+c=8,\\
81a+9b+c=9.
\end{cases}
$$

Atņemot no $2.$ un $3.$ vienādojuma pirmo, iegūstam
$$
\begin{cases}
24a+4b=1,\\
80a+8b=2.
\end{cases}
$$

Pareizinot šīs sistēmas $1.$ vienādojumu ar $2$ un atņemot no otrā, iegūstam $32a=0$, tātad $a=0$. Bet, ja $a=0$, tad apskatāmā funkcija nav kvadrātfunkcija.


# <lo-sample/> LV.VOL.1988.8.2

Dotās $4$ aritmētiskās progresijas. To diferences ir attiecīgi $3$, $4$, $5$ un $6$. Pierādīt, ka var atrast tādu naturālu skaitli, kas nepieder nevienai no šīm progresijām.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim visus naturālos skaitļus no $1$ līdz $60$. Pirmā progresija šajā intervālā satur ne vairāk kā $60:3=20$ skaitļus, otrā – ne vairāk kā $60:4=15$ skaitļus, trešā – ne vairāk kā $60:5=12$ skaitļus, ceturtā – ne vairāk kā $60:6=10$ skaitļus. Tātad visas kopā tās šajā intervālā satur ne vairāk kā $20+15+12+10=57$ skaitļus. Tāpēc starp pirmajiem $60$ naturālajiem skaitļiem vismaz $3$ skaitļi nepieder nevienai no dotajām progresijām.


# <lo-sample/> LV.VOL.1988.8.3

**(A)** Vai var atrast tādu naturālu skaitli, kas vienāds ar sešu dažādu savu dalītāju summu?

**(B)** Vai var atrast tādu naturālu skaitli, kas vienāds ar $1988$ dažādu savu dalītāju summu?

Apskatām tikai pozitīvus dalītājus; punktos **(A)** un **(B)** runa iet par dažādiem skaitļiem.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, der, piemēram, skaitlis $48$, jo
$$48=24+12+6+3+2+1.$$

**(B)** Jā, der, piemēram, skaitlis $3\cdot 2^{1986}$, jo
$$
1+2+3+3\cdot 2^1+3\cdot 2^2+\cdots+3\cdot 2^{1985}
=3+3\left(1+2+2^2+\cdots+2^{1985}\right)=3\cdot 2^{1986}.
$$


# <lo-sample/> LV.VOL.1988.8.4

Sauksim divus trijstūrus par gandrīz vienādiem, ja viena trijstūra divas malas un leņķis pret pirmo no tām attiecīgi vienādi ar otra trijstūra divām malām un leņķi pret pirmo no tām. Doti $n$ trijstūri. Zināms, ka pirmais gandrīz vienāds ar otru, otrais gandrīz vienāds ar trešo, ... , $(n-1)$-ais gandrīz vienāds ar $n$-to. Bez tam zināms, ka pirmais trijstūris līdzīgs $n$-tajam. Vai pirmais trijstūris noteikti vienāds ar $n$-to?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka divi trijstūri $A_1B_1C_1$ un $A_2B_2C_2$ ir gandrīz vienādi. Tad leņķi $\angle A_1$ un $\angle A_2$ ir vienādi; kā arī vienādas ir šo leņķu pretmalas. No sinusu teorēmas seko, ka vienādi ir ap šiem trijstūriem apvilkto riņķa līniju rādiusi. Tātad arī pirmajam un $n$-tajam trijstūrim ir vienādi apvilktās riņķa līnijas rādiusi. Bet, ja diviem līdzīgiem trijstūriem ir vienādi kaut kādi lineārie izmēri (šajā gadījumā apvilkto riņķa līniju rādiusi), tad tie ir vienādi. Tātad pirmais trijstūris ir vienāds ar $n$-to.


# <lo-sample/> LV.VOL.1988.8.5

Divi spēlētāji pēc kārtas iekrāso rūtiņas kvadrātā, kas sastāv no $8 \times 8$ rūtiņām. Pirmais spēlētājs ar katru savu gājienu nokrāso melnā krāsā divas rūtiņas ar kopēju malu, bet otrais ar katru savu gājienu nokrāso baltā krāsā vienu rūtiņu (vienu un to pašu rūtiņu spēles gaitā var nokrāsot vairākas reizes). Sākumā visas rūtiņas ir baltas. Vai otrais spēlētājs var panākt, lai pēc katra viņa gājiena katrā kvadrātā ar izmēriem $5 \times 5$ rūtiņas vismaz viena stūra rūtiņa būtu balta?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apskatīsim 38.1. zīmējumā iekrāsotās rūtiņas.

![](LV.VOL.1988.8.5A.png){ width=150px }

38.1. zīm.

Katram kvadrātam ar izmēriem $5 \cdot 5$ rūtiņas vismaz viena virsotne ir atzīmēta. Pirmais spēlētājs ar vienu gājienu var nokrāsot melnu augstākais vienu atzīmēto virsotni. Gadījumā, ja pirmais spēlētājs to dara, otrais spēlētājs ar savu nākošo gājienu pārkrāso to atpakaļ par baltu. Tātad pēc otrā spēlētāja gājiena vienmēr visas atzīmētās rūtiņas būs baltas un katram kvadrātam $5 \cdot 5$ vismaz viena rūtiņa būs balta.


# <lo-sample/> LV.VOL.1988.9.1

Skaitļu virknē $a_1, a_2, a_3, \ldots$ pastāv sakarība $a_{n+1}=a_n-a_{n-1}$ $(n=2, 3, 4, \ldots)$. Zināms, ka tās pirmie $m$ locekļi ir pozitīvi. Kāda ir lielākā iespējamā $m$ vērtība?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var būt, ka $m=5$. Piemēram, virkne var sākties šādi: $1, 2, 3, 1, 1$.

Pierādīsim, ka vienmēr $m \leq 5$. Tiešām, apskatīsim patvaļīgas šādas virknes sākuma fragmentu:

$a_1, a_2, a_3, a_4=a_2-a_1, a_5=a_3-a_2, a_6=a_2-a_1-a_3$.

Redzam, ka $a_1+a_5+a_6=0$. Bet tas nozīmē, ka visi skaitļi $a_1$, $a_5$ un $a_6$ nevar būt pozitīvi.


# <lo-sample/> LV.VOL.1988.9.2

Dots, ka $ABCD$ ir izliekts četrstūris. Paralelograma divas virsotnes atrodas malu $AB$ un $CD$ viduspunktos, bet divas citas virsotnes — uz malām $BC$ un $AD$. Pierādīt, ka paralelograma laukums ir divas reizes mazāks par $ABCD$ laukumu.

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

Aplūkosim doto zīmējumu. Dotā paralelograma virsotnes apzīmēsim ar $KLMN$, bet malu $BC$ un $AD$ viduspunktus $E$ un $F$.

![](LV.VOL.1988.9.2A.png){ width=250px }

38.2. zīm.

No trijstūra viduslīniju īpašībām seko, ka $KEMF$ ir paralelograms. Viegli pierādīt, ka paralelograma $KEMF$ laukums ir puse no dotā četrstūra laukuma. Tā kā $KLMN$ ir paralelograms, tad $KM$ un $LN$ viduspunkti sakrīt. Tā kā $KEMF$ ir paralelograms, tad $KM$ un $EF$ viduspunkti sakrīt. Tātad sakrīt arī $LN$ un $EF$ viduspunkti. Tas iespējams divos gadījumos.

**(A)** $E$ sakrīt ar $L$ un $N$ sakrīt ar $F$. Šajā gadījumā prasītais jau pierādīts.

**(B)** $ELFN$ ir paralelograms. Tad $BC \parallel AD$. Šajā gadījumā

$$S_{ABCD}=KM\cdot h=2\cdot \frac{1}{2}h\cdot KM=2\cdot S_{KLMN},$$

kur $h$ ir attālums starp taisnēm $BC$ un $AD$.


# <lo-sample/> LV.VOL.1988.9.3

Skaitļu virknes $x_1; x_2; x_3; \ldots$ un $y_1; y_2; y_3; \ldots$ tiek veidotas šādi:

$$x_1=\frac{3}{5}; \quad y_1=\frac{4}{5}; \quad x_{n+1}=2x_n \cdot y_n; \quad y_{n+1}=2y_n^2-1,\ \text{ja } n=1, 2, 3, \ldots$$

Pierādīt, ka neviens no šo virkņu locekļiem nav lielāks par $1$.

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

Eksistē tāds leņķis $\varphi$, ka $\sin\varphi=\frac{3}{5}$ un $\cos\varphi=\frac{4}{5}$. No dotajām sakarībām seko

$$
\begin{aligned}
x_2&=\sin 2\varphi, & y_2&=\cos 2\varphi,\\
x_3&=\sin 4\varphi, & y_3&=\cos 4\varphi,\\
&\ldots\\
x_n&=\sin 2^{n-1}\varphi, & y_n&=\cos 2^{n-1}\varphi.
\end{aligned}
$$

No šejienes seko uzdevuma apgalvojums.


# <lo-sample/> LV.VOL.1988.9.4

Dots, ka $n$ — naturāls skaitlis. Pierādīt, ka kvadrātu var sadalīt $3 \cdot 2^{n-1}-2$ kvadrātos tā, lai neviena taisne, kas paralēla kvadrāta malām, nekrustotu vairāk nekā $n$ dalījumā iegūtos kvadrātus. (Saka, ka taisne krusto kvadrātu, ja tā iet caur šī kvadrāta iekšēju punktu.)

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

Veiksim induktīvu konstrukciju.

Ja $n=1$, tad ir tikai $1$ kvadrāts; skaidrs, ka katra taisne krusto ne vairāk kā vienu kvadrātu.

Ja $n=2$, ir $4$ kvadrāti; skaidrs, ka katra taisne krusto ne vairāk kā $2$ kvadrātus.

Pieņemsim, ka konfigurācija $K_m$ sastāv no $3\cdot 2^{m-1}-2$ kvadrātiem, un katra taisne, kas paralēla to malām, krusto ne vairāk kā $m$ kvadrātus. Aplūkosim konfigurāciju, kas parādīta 38.3. zīmējumā.

![](LV.VOL.1988.9.4A.png){ width=150px }

38.3. zīm.

Uzzīmētā konfigurācija satur $2 \cdot (3 \cdot 2^{m-1} - 2) + 2 = 3 \cdot 2^{(m+1)-1} - 2$ kvadrātus, un katra apskatāmā taisne krusto ne vairāk kā $m+1$ no tiem (vienu lielo kvadrātu un ne vairāk kā $m$ no konfigurācijas $K_m$).


# <lo-sample/> LV.VOL.1988.9.5

Nuļļu un vieninieku virkni sauc par $k$-universālu, ja tā satur kā fragmentus visas iespējamās nuļļu un vieninieku virknes garumā $k$ (varbūt dažas no tām vairākas reizes). Piemēram, virkne $00110$ ir $2$-universāla, jo tā satur fragmentus $00$, $01$, $10$, $11$.

**(A)** Kāds ir mazākais iespējamais $4$-universālas virknes garums?

**(B)** Kāds ir mazākais iespējamais $k$-universālas virknes garums?

(Virknes garums ir tajā ietilpstošo ciparu skaits.)

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindOptimal
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Mazākais iespējamais $4$-universālas virknes garums ir $2^4+4-1=19$.

**(B)** Tā kā nuļļu un vieninieku virkņu ar garumu $k$ skaits ir $2^k$, tad katrā universālā virknē jābūt vismaz $2^k$ vietām, no kurām šie $2^k$ fragmenti var sākties. Tā kā pēdējam fragmentam jāturpinās vēl $k-1$ ciparus pēc sava sākuma, tad $k$-universālai virknei jāsatur vismaz $2^k+k-1$ locekļus.

Šādas virknes eksistenci pierāda ar matemātisko indukciju.


# <lo-sample/> LV.VOL.1988.10.1

**(A)** Vai var atrast tādus $x$ un $y$, ka vienlaikus ir spēkā nevienādības $|\sin x|>|\sin y|$ un $|\cos x|>|\cos y|$?

**(B)** Vai var atrast tādus $x$ un $y$, ka vienlaikus ir spēkā nevienādības $\sin x>\sin y$ un $\cos x>\cos y$?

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

**(A)** Nē; jo $|\sin x|^2 + |\cos x|^2 = |\sin y|^2 + |\cos y|^2 = 1$.

**(B)** Jā; piemēram, ja $x$ – pirmā, bet $y$ – trešā kvadranta leņķis.


# <lo-sample/> LV.VOL.1988.10.2

Pierādīt, ka $20^{15}-1$ dalās ar $19 \cdot 31$.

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

Pietiek pierādīt, ka $19 \mid 20^{15}-1$ un $31 \mid 20^{15}-1$. Dotās dalāmības seko no kongruencēm

$$20^{15}-1 \equiv 1^{15}-1 \equiv 0 \pmod{19},$$

$$20^{15}-1 \equiv (20^3)^5 - 1 \equiv 8000^5 - 1 \equiv 2^5 - 1 \equiv 32 - 1 \equiv 0 \pmod{31}.$$


# <lo-sample/> LV.VOL.1988.10.3

Izliektā četrstūrī $ABCD$ punkts $O$ ir diagonāļu krustpunkts. Dots, ka
$AB^2+BC^2+CD^2+DA^2=2(AO^2+BO^2+CO^2+DO^2)$. Pierādīt, ka vai nu četrstūra $ABCD$ diagonāles ir savstarpēji perpendikulāras, vai arī vismaz viena no tām punktā $O$ dalās uz pusēm.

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

Aplūkosim četrstūri $ABCD$ (skat. 38.4. zīm.).

![](LV.VOL.1988.10.3A.png){ width=250px }

38.4. zīm.

Apzīmēsim leņķi $\angle AOB$ ar $\varphi$. Tad no kosinusu teorēmas iegūstam

$$AO^2 + BO^2 - 2AO \cdot BO \cdot \cos \varphi = AB^2,$$

$$BO^2 + CO^2 + 2BO \cdot CO \cdot \cos \varphi = BC^2,$$

$$CO^2 + DO^2 - 2CO \cdot DO \cdot \cos \varphi = CD^2,$$

$$DO^2 + AO^2 + 2DO \cdot AO \cdot \cos \varphi = AD^2.$$

Saskaitot šīs vienādības un ievērojot doto, iegūstam

$$\cos\varphi\cdot(AO-CO)\cdot(DO-BO)=0.$$

No šejienes seko prasītie apgalvojumi.


# <lo-sample/> LV.VOL.1988.10.4

Doti $10$ skaitļi. Neviena skaitļa modulis nav mazāks par visu $9$ pārējo skaitļu summas moduli. Pierādīt, ka visu $10$ skaitļu summa ir $0$.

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

Apzīmēsim visu skaitļu summu ar $S$. Pieņemsim, ka $S>0$. Tad starp $10$ skaitļiem nav nulles, un starp tiem ir gan pozitīvi skaitļi (jo $S>0$), gan negatīvi (ja visi skaitļi būtu pozitīvi, tad mazākais no tiem nepārsniegtu $\frac{S}{10}$ un tātad pēc moduļa būtu mazāks par $9$ pārējo summu).

Apskatīsim pašu mazāko (negatīvu) no dotajiem $10$ skaitļiem; apzīmēsim to ar $a$. Tad pārējo $9$ skaitļu summa ir $S-a=S+|a|>|a|$; iegūta pretruna.

Līdzīgi iegūstam pretrunu, ja $S<0$.


# <lo-sample/> LV.VOL.1988.10.5

Dots, ka $0<x<\pi$ un $0<y<1$. Pierādīt, ka $(\sin x)\cdot y<\sin(xy)$.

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

Apskatām funkcijas $f(x)=\sin x$ grafiku intervālā $[0,\pi]$ (skat. 38.5. zīm.).

![](LV.VOL.1988.10.5A.png){ width=300px }

38.5. zīm.

Apskatām punktu $A$ ar koordinātu $x$ un $B$ ar koordinātu $xy$ uz abscisu ass. Tad $BE=\sin(xy)$, $BD=OB\cdot\operatorname{tg}\varphi=xy\frac{AC}{OA}=xy\frac{\sin x}{x}$. Tā kā $\sin x$ ir izliekta funkcija intervālā $[0,\pi]$, tad $BE>BD$. Tātad
$\sin(xy)>xy\frac{\sin x}{x}\Rightarrow \sin(xy)>y\sin x$, kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1988.11.1

Vai tiesa, ka katrā platleņķa trijstūrī pastāv nevienādība $m_1+m_2+m_3\le p\cdot\sqrt{3}$, kur $m_1$, $m_2$, $m_3$ -- mediānu garumi, bet $p$ – pusperimetrs?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, nav taisnība. Apskatīsim platleņķa trijstūri $ABC$ ($\angle ABC>90^{\circ}$), kuram $AC=2$, bet $B$ tiek izvēlēts “ļoti tuvu” punktam $C$.

Tad pie $B\to C$ izpildās $p\to2$ un $m_1+m_2+m_3\to4$. Skaidrs, ka $4>2\sqrt{3}$. Tā kā visi apskatāmie lielumi mainās nepārtraukti, tad nevienādība $m_1+m_2+m_3>p\sqrt{3}$ izpildās, ja punkts $B$ ir pietiekami tuvu punktam $C$.


# <lo-sample/> LV.VOL.1988.11.2

Pierādīt nevienādību $\cos(x+y)+2\cos x+2\cos y+3\ge0$.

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

Ievērosim, ka

$$
\cos(x+y)+2\cos x+2\cos y+3=
$$

$$
2\cos^2\frac{x+y}{2}-1+4\cos\frac{x+y}{2}\cos\frac{x-y}{2}+3=
$$

$$
2t^2+4\cos\frac{x-y}{2}\cdot t+2,\quad \text{kur}\quad t=\cos\frac{x+y}{2}.
$$

Tā kā kvadrāttrinoma diskriminants

$$
\left(4\cos\frac{x-y}{2}\right)^2-4\cdot2\cdot2=-16\sin^2\frac{x-y}{2}
$$

ir nepozitīvs, tad kvadrāttrinoma vērtības nevar būt negatīvas.


# <lo-sample/> LV.VOL.1988.11.3

Dots, ka $2^n$ un $5^n$ sākas ar vienu un to pašu ciparu ($n$ – naturāls skaitlis). Kas tas var būt par ciparu?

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

Tas var būt cipars $3$. Tiešām, $2^5=32$ un $5^5=3125$.

Pierādīsim, ka pirmais cipars $a$ var būt tikai $3$. Tiešām, ja gan $2^n$, gan $5^n$ sākas ar ciparu $a$, tad

$$
a\cdot10^t<2^n<(a+1)\cdot10^t
$$

$$
a\cdot10^s<5^n<(a+1)\cdot10^s,
$$

kur $s$ un $t$ – kaut kādi naturāli skaitļi. Sareizinot šīs nevienādības, iegūstam

$$
a^2\cdot10^{t+s}<10^n<(a+1)^2\cdot10^{t+s}
$$

jeb

$$
a^2<10^{n-t-s}<(a+1)^2.
$$

Tā kā $a+1\leq10$, tad $a^2<10<(a+1)^2$. No šīm nevienādībām seko, ka cipars $a$ ir vienāds ar $3$.


# <lo-sample/> LV.VOL.1988.11.4

Aprēķināt $\lim\limits_{n\to\infty}\int_{\frac{1}{n}}^{n}\left\lfloor \log_a\left|\frac{\lceil x\rceil}{x}\right|\right\rfloor dx$, ja $a>1$, $a$ – naturāls skaitlis. (Paskaidrojums: ar $\lfloor y\rfloor$ apzīmē lielāko veselo skaitli, kas nepārsniedz $y$; ar $\lceil y\rceil$ apzīmē mazāko veselo skaitli, kas nav mazāks par $y$.)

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

Iedomāsimies, ka konstruēts zemintegrāļa funkcijas $f(x)$ grafiks pie $x>0$. Mums jāatrod laukums starp $Ox$ asi un šo grafiku.

Ja $x>1$, tad $1\leq\frac{\lceil x\rceil}{x}\leq\frac{x+1}{x}<2$; tāpēc $0\leq\log_a\frac{\lceil x\rceil}{x}<1$ un zemintegrāļa funkcija ir $0$.

Tāpēc mums jāapskata tikai intervāls $[0,1]$.

Pieņemsim, ka $k\geq1$ -- naturāls skaitlis.

Ja $\frac{1}{k+1}<x<\frac{1}{k}$, tad $\lceil x\rceil=1$, tātad $\frac{\lceil x\rceil}{x}=\frac{1}{x}$ un $\left\lfloor\frac{\lceil x\rceil}{x}\right\rfloor=k$. No šejienes seko:

ja $\frac{1}{a^{m+1}}<x<\frac{1}{a^m}$, tad $\left\lfloor\log_a\frac{\lceil x\rceil}{x}\right\rfloor=m$.

Tagad varam uzzīmēt zemintegrāļa funkcijas grafiku (skat. 38.6. zīm.).

![](LV.VOL.1988.11.4A.png){ width=300px }

38.6. zīm.

Aprēķināmā integrāļa laukums ir iezīmētās figūras laukums. Tas ir vienāds ar

$$
\frac{1}{a}+\frac{1}{a^2}+\frac{1}{a^3}+\cdots=\frac{\frac{1}{a}}{1-\frac{1}{a}}=\frac{1}{a-1}.
$$


# <lo-sample/> LV.VOL.1988.11.5

Dots, ka $\sqrt{a}+\sqrt{b}+\sqrt{c}=\frac{\sqrt{3}}{2}$. Pierādīt, ka vienādojumu sistēmai

$$
\begin{cases}
\sqrt{x-a}+\sqrt{y-a}=1\\
\sqrt{y-b}+\sqrt{z-b}=1\\
\sqrt{z-c}+\sqrt{x-c}=1
\end{cases}
$$

eksistē atrisinājums.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

*Lemma.* Dots, ka $m+n+k=h$, $m\geq 0$, $n\geq 0$, $k\geq 0$. Ja regulāra trijstūra augstums ir $h$, tad tā iekšpusē var atrast tādu punktu, kura attālumi līdz trijstūra malām ir $m$, $n$ un $k$.

*Pierādījums.* Novelkam divas taisnes; pirmo paralēli $AC$ attālumā $m$ no taisnes $AC$, otro paralēli $AB$ attālumā $n$ no $AB$. To krustpunkts $O$ atrodas attālumā $k$ no malas $BC$. Tiešām, apzīmējot šo attālumu ar $x$, iegūstam

$$
\frac{1}{2}ah=S_{ABC}=S_{ABO}+S_{ACO}+S_{BCO}=\frac{1}{2}an+\frac{1}{2}am+\frac{1}{2}ax.
$$

Tātad $h=n+m+x$; tas nozīmē, ka $x=k$.

Apskatām regulāru trijstūri ar malas garumu $1$ (tā augstums ir $\frac{\sqrt{3}}{2}$) un atrodam tā iekšpusē punktu $O$, kura attālumi līdz trijstūra malām ir $\sqrt{a}$, $\sqrt{b}$, $\sqrt{c}$. Izmantojot Pitagora teorēmu, viegli pārbaudīt, ka punkta $O$ attālumu līdz trijstūra virsotnēm kvadrāti ir $x$, $y$ un $z$ vērtības, kas apmierina uzdevumā minēto vienādojumu sistēmu.
