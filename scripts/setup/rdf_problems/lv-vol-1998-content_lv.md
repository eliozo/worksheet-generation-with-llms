# <lo-sample/> LV.VOL.1998.9.1

Zināms, ka zīmējumā attēlots funkcijas $y=ax^2+bx+c$ grafiks. Noskaidrojiet, vai skaitļi $a$; $b$; $c$; $a+b+c$; $a+b$ ir pozitīvi, negatīvi vai $0$.

![](LV.VOL.1998.9.1.png){ width=200px }

48.1. zīm.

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

Tā kā grafika parabolas zari vērsti uz augšu, tad koeficientam pie $x^2$ jābūt pozitīvam, t.i., $a>0$. Pēc grafika arī redzams, ka $f(0)=c>0$. Tā kā $a>0$ un $c>0$, tad, lai pie pozitīvām $x$ vērtībām varētu gadīties $y<0$, nepieciešams, lai $b<0$. Tā kā $f(1)=a+b+c<0$ un $c>0$, tad arī $a+b<0$.


# <lo-sample/> LV.VOL.1998.9.2

Kā zīmējumā parādītajā tabulā tukšajās rūtiņās ierakstīt pa skaitlim tā, lai visās rindās, visās kolonnās un abās diagonālēs ierakstīto skaitļu summas būtu savā starpā vienādas?

![](LV.VOL.1998.9.2.png){ width=100px }

48.2. zīm.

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

Apzīmējam skaitli labējā augšējā rindiņā ar $x$. Tad no labējās kolonnas redzam, ka katrā līnijā summa ir $x+28$. Tagad tabulu var aizpildīt viennozīmīgi; turklāt tabulas diagonālē (no kreisā apakšējā stūra uz labo augšējo stūri) atradīsies skaitļi $x-8$, $x-4$, $x$. Tātad $(x-8)+(x-4)+x=x+28$, un $x=20$. Tātad tabula ir

| $17$ | $11$ | $20$ |
|---|---|---|
| $19$ | $16$ | $13$ |
| $12$ | $21$ | $15$ |


# <lo-sample/> LV.VOL.1998.9.3

Atrast mazāko naturālo skaitli, kam vienlaicīgi piemīt trīs īpašības: tas dalās ar $28$, tā ciparu summa ir $28$ un tā divi pēdējie cipari veido skaitli $28$.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apzīmējam meklējamo skaitli ar $100\cdot n+28$; tad skaitļa $n$ ciparu summa ir $28-10=18$, tātad $n$ dalās ar $9$. Bez tam $100\cdot n$ jādalās ar $28$, tātad $n$ jādalās ar $7$. Tāpēc $n$ dalās ar $9\cdot 7=63$. Mazākais naturālais skaitlis $n$, kas dalās ar $63$ un kura ciparu summa ir $18$, ir $63\cdot 3=189$. Tam atbilst meklējamais skaitlis $18928$.


# <lo-sample/> LV.VOL.1998.9.4

Uz kvadrāta $ABCD$ malas $AD$ ņemts punkts $M$, bet uz malas $CD$ – punkts $N$ tā, ka $DM=DN$. No $D$ novilkts perpendikuls pret $MC$; perpendikula pamats ir $K$. Pierādīt, ka $\angle BKN=90^{\circ}$.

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

Atliekam $AL=DM=DN$ (skat. zīm.)

![](LV.VOL.1998.9.4A.png){ width=200px }

48.4. zīm.

Tad trijstūri $LAD$ un $MDC$ ir vienādi (pēc divām katetēm). Tātad $\angle CKD=\angle LDM+\angle CMD=90^{\circ}$; un $CM$ un $DL$ krustpunkts ir minētais punkts $K$. Tā kā $BCNL$ ir taisnstūris, tad ap to var apvilkt riņķa līniju ar centru diagonāļu krustpunktā $O$. Tā kā $\angle LKC=90^{\circ}$, tad šī riņķa līnija iet caur punktu $K$. Tātad $\angle BKN=90^{\circ}$.


# <lo-sample/> LV.VOL.1998.9.5

Fizkultūras stundā klasei bija jāsadalās komandās. Vispirms skolotājs nozīmēja komandu vadītājus, starp kuriem nebija draugu; pēc tam katrs vadītājs uzaicināja savā komandā visus savus draugus. Laimīgā kārtā izrādījās, ka skolotāja plāns bija veiksmīgs: neviens bērns netika uzaicināts divās komandās, un neviens nepalika ārpus komandām.

Nākošajā stundā skolotājs nozīmēja par vienu vadītāju vairāk (starp vadītājiem atkal nav draugu). Vai var gadīties, ka klase atkal veiksmīgi sadalīsies komandās? (Pieņemam, ka visas draudzības ir abpusējas un nemainās.)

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

Nē, nevar. Pieņemsim, ka pirmajā reizē bija $n$ vadītāji, otrajā – $n+1$; pieņemsim pretējo, ka arī otrā sadale bija veiksmīga. Tad divi otrā sadalījuma kapteiņi $A$ un $B$ nonāca vienā komandā pirmajā sadalījumā; tās kapteinis bija kāds trešais skolēns $C$, jo $A$ un $B$ saskaņā ar doto nav draugi. Tātad $C$ draudzējas gan ar $A$, gan ar $B$; tāpēc otrajā sadalījumā gan $A$, gan $B$ gribēs iekļaut savā komandā $C$, bet tas nav iespējams.


# <lo-sample/> LV.VOL.1998.10.1

Atrisināt vienādojumu sistēmu:
$$
\begin{cases}
x^2 = y + 1,\\
y^2 = x + 1.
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

No pirmā vienādojuma izsakām $y=x^2-1$; iegūto izteiksmi ievietojam otrajā vienādojumā:
$$(x^2-1)^2=x+1\Rightarrow x^4-2x^2+1=x+1\Rightarrow x(x+1)(x^2-x-1)=0.$$
Dotajai vienādojumu sistēmai ir četri atrisinājumi:
$$(0;-1),\ (-1;0),\ \left(\frac{1+\sqrt5}{2};\frac{1+\sqrt5}{2}\right)\ \text{un}\ \left(\frac{1-\sqrt5}{2};\frac{1-\sqrt5}{2}\right).$$


# <lo-sample/> LV.VOL.1998.10.2

Dots, ka $p$ un $q$ ir dažādi naturāli skaitļi. Pierādīt, ka vismaz vienam no vienādojumiem $x^2 + px + q = 0$ un $x^2 + qx + p = 0$ ir reāla sakne.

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

Pieņemsim no pretējā, ka nevienam no dotajiem vienādojumiem reālu sakņu nav. Tādā gadījumā to diskriminantiem jābūt mazākiem par nulli, t.i.,
$$p^2-4q<0\ \text{ un }\ q^2-4p<0.$$
Līdz ar to iegūstam nevienādību sistēmu
$$\begin{cases}
p^2<4q,\\
q^2<4p.
\end{cases}$$

Tā kā nevienādību sistēma ir simetriska pret $p$ un $q$, tad varam pieņemt, ka $p<q$.

Sareizinot nevienādības, iegūstam $p^2q^2<16pq$, jeb $pq<16$.

Tātad $p^2<16$ un $p\in\{1,2,3\}$. Viegli pārbaudīt, ka visos šajos gadījumos $q^2-4p\geq 0$, tātad vienādojumam $x^2+qx+p=0$ ir reāla sakne, kas arī bija jāpierāda.


# <lo-sample/> LV.VOL.1998.10.3

Naturālu skaitli sauc par <u>īpatnēju</u>, ja tam ir nepāra skaits dalītāju (apskatām tikai pozitīvus dalītājus, ieskaitot $1$ un pašu skaitli).

Zināms, ka gan $n$, gan $n + 24$ ir īpatnēji skaitļi. Atrast $n$.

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

Katram naturāla skaitļa $n$ dalītājam $d$ atbilst otrs dalītājs $\frac{n}{d}$. Tātad visi dalītāji sadalās pāros. Lai dalītāju skaits būtu nepāra skaitlis, nepieciešams, lai vienā pārī abi dalītāji būtu vienādi, t.i., $d=\frac{n}{d}\Rightarrow n=d^2$.

Tādējādi skaidrs, ka īpatnējie skaitļi ir naturālo skaitļu kvadrāti.

Tātad $n=y^2$, $n+24=x^2$; no šejienes $24=x^2-y^2=(x+y)(x-y)$. Tā kā skaitļu $(x+y)$ un $(x-y)$ paritātes ir vienādas, tad skaitli $24$ ir jāsadala divu pāra skaitļu reizinājumā; to var izdarīt divos veidos $24=12\cdot 2=6\cdot 4$. Iegūstam vienādojumu sistēmas

$$
\begin{cases}
x-y=2,\\
x+y=12
\end{cases}
\quad \text{un} \quad
\begin{cases}
x-y=4,\\
x+y=6.
\end{cases}
$$

To atrisinājumi ir $(7,5)$ un $(5,1)$. Atbilstošās $n$ vērtības ir $25$ un $1$.


# <lo-sample/> LV.VOL.1998.10.4

Dots, ka $\triangle ACB$ ir vienādsānu ($AC = CB$). Uz malām $AB$, $BC$, $CA$ atbilstoši ņemti punkti $E$, $F$ un $G$ tā, ka $EFCG$ ir paralelograms, pie tam $AE < EB$. Leņķa $C$ bisektrise krusto nogriezni $EF$ punktā $N$. Perpendikulu, kas caur punktu $A$ vilkts pret $AC$, šī bisektrise krusto punktā $O$.

**(A)** Pierādīt, ka $AN \parallel GF$.

**(B)** Pierādīt, ka $OE \perp FG$.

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

Apzīmēsim $\angle C$ bisektrises un trijstūra pamata krustpunktu ar $M$ (sk. 48.5. zīm.). Tā kā $\triangle ACB$ ir vienādsānu, tad $\angle C$ bisektrise ir arī augstums, tāpēc $\angle AMC=90^{\circ}$.

![](LV.VOL.1998.10.4A.png){ width=150px }

48.5. zīm.

**(A)** Tā kā $CN$ – bisektrise, tad

$$
\angle FCN=\angle GCN. \qquad (1)
$$

Tā kā pēc konstrukcijas $GC\parallel FN$ (kā paralelograma $CFEG$ pretējās malas), tad

$$
\angle GCN=\angle CNF. \qquad (2)
$$

No $(1)$ un $(2)$ seko, ka $\angle FCN=\angle CNF$, bet tas nozīmē, ka $\triangle CFN$ ir vienādsānu, t.i.,

$$
CF=FN. \tag{3}
$$

Tā kā $CF$ un $GE$ ir paralelograma $CFEG$ pretējās malas, tad

$$
CF=GE. \tag{4}
$$

No tā, ka paralelograma $CFEG$ pretējās malas ir paralēlas, t.i., $CF\parallel GE$, izriet, ka arī $CB\parallel GE$.

Līdz ar to $\triangle ACB$ un $\triangle AGE$ ir līdzīgi ($AE$ un $AB$ atrodas uz vienas taisnes; tāpat $AG$ un $AC$, bet $CB\parallel GE$, kā tikko pierādīts). No tā seko, ka arī $\triangle AGE$ ir vienādsānu trijstūris un tāpēc

$$
AG=GE. \tag{5}
$$

No $(3)$, $(4)$ un $(5)$ izriet, ka

$$
FN=CF=GE=AG. \tag{6}
$$

No tā, ka paralelograma $CFEG$ pretējās malas ir paralēlas, izriet, ka arī

$$
FN\parallel AG. \tag{7}
$$

No $(6)$ un $(7)$ seko, ka $FNAG$ ir paralelograms; no tā, savukārt, seko, ka

$$
AN\parallel GF. \tag{8}
$$

Līdz ar to uzdevuma **(A)** daļa ir pierādīta.

**(B)** No tā, ka paralelograma $CFEG$ pretējās malas $CG$ un $FE$ ir paralēlas, izriet, ka arī

$$
CG\parallel NE. \tag{9}
$$

No dotā seko, ka $CG\perp AO$. No tā un no $(9)$ izriet, ka

$$
NE\perp AO. \tag{10}
$$

Zināms, ka $CM$ ir $\triangle ACB$ augstums, tāpēc arī

$$
AM\perp NO. \tag{11}
$$

Aplūkosim $\triangle AON$. No $(10)$ un $(11)$ seko, ka punkts $E$ ir $\triangle AON$ augstumu krustpunkts. Bet tādējādi arī augstums pret malu $AN$ iet caur punktu $E$, t.i.,

$$
OE\perp AN. \tag{12}
$$

No $(8)$ un $(12)$ seko, ka

$$
OE\perp GF.
$$

Līdz ar to arī uzdevuma **(B)** daļa ir pierādīta.


# <lo-sample/> LV.VOL.1998.10.5

Katrs no deviņiem rūķīšiem šogad četras reizes ciemojies pie Sniegbaltītes, katru reizi pavadot tur kādu laika sprīdi. Ir zināms, ka katri divi rūķīši ir satikušies pie Sniegbaltītes. Pierādīt, ka kādu brīdi pie Sniegbaltītes vienlaicīgi ciemojās vismaz trīs rūķīši.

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

Pieņemsim pretējo: nav tāda brīža, kad pie Sniegbaltītes vienlaicīgi būtu ciemojušies vismaz trīs rūķīši.

Tā kā ir zināms, ka pie Sniegbaltītes ir satikušies katri divi rūķīši (un nekad trīs reizē), tad var aprēķināt, cik dažādu pāru (dažādos laikos) bijuši; šādu pāru ir $36$.

No uzdevuma nosacījumiem seko, ka notikušas $9\cdot 4=36$ rūķīšu ierašanās. Aplūkosim tos momentus, kad kāds rūķīšu pāris pirmo reizi ir pie Sniegbaltītes. Skaidrs, ka jebkurā tādā momentā ir notikusi vismaz viena rūķīša ierašanās.

Acīmredzot, pirms pirmā posma bija jāierodas diviem rūķīšiem un pirms katra nākošā posma jāierodas vēl vismaz vienam rūķītim. Tātad jānotiek vismaz $37$ rūķīšu atnākšanām, bet to ir tikai $36$; iegūta pretruna.


# <lo-sample/> LV.VOL.1998.11.1

Dots, ka $a + b + c = 0$. Pierādīt, ka $a^3 + b^3 + c^3 = 3abc$.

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
$$a^3+b^3+c^3-3abc=(a+b+c)(a^2+b^2+c^2-ab-ac-bc).$$


# <lo-sample/> LV.VOL.1998.11.2

Dots, ka $n$ – naturāls skaitlis, bet $5^n+3^n+1$ ir pirmskaitlis. Pierādīt, ka

**(A)** $n$ dalās ar $2$,

**(B)** $n$ dalās ar $4$,

**(C)** $n$ dalās ar $12$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja $n$ ir nepāra skaitlis, tad
$$5^n+3^n+1\equiv(-1)^n+0^n+1\equiv0\pmod{3},$$
un nevar būt pirmskaitlis (jo dalās ar $3$ un ir lielāks par $3$).

**(B)** Tātad $n$ ir pāra skaitlis. Pierādīsim, ka tas nevar būt skaitlis $4k+2$. Tiešām,
$$5^{4k+2}+3^{4k+2}+1\equiv0+\left(3^4\right)^k\cdot3^2+1\equiv9+1\equiv0\pmod{5}.$$
Tas nozīmē, ka dotais skaitlis dalās ar $5$, un nevar būt pirmskaitlis.

**(C)** Analoģiski kā iepriekšējos gadījumos pārbaudām, ka, gadījumā, ja $n=4k$ nedalās ar $3$, tad dotā izteiksme dalās ar $7$, un nevar būt pirmskaitlis.


# <lo-sample/> LV.VOL.1998.11.3

Divas riņķa līnijas $\omega_1$ un $\omega_2$ ārēji pieskaras viena otrai punktā $A$, bet iekšēji – trešajai riņķa līnijai $\omega$ atbilstoši punktos $B_1$ un $B_2$. Abu pirmo riņķa līniju kopējā iekšējā pieskare krusto riņķa līniju $\omega$ divos punktos; viens no tiem ir $M$. Nogriežnis $MB_1$ krusto $\omega_1$ punktā $C_1$, bet nogrieznis $MB_2$ krusto $\omega_2$ punktā $C_2$. Pierādīt, ka $C_1C_2$ ir riņķa līniju $\omega_1$ un $\omega_2$ kopējā ārējā pieskare.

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

Skat. 48.6. zīm.

![](LV.VOL.1998.11.3A.png){ width=250px }

48.6. zīm.

Savienojam $C_1$ ar $C_2$; novelkam punktā $B_1$ kopējo pieskari $l$ riņķa līnijām $\omega$ un $\omega_1$.

No teorēmas par pieskares kvadrātu iegūstam:
$$MC_1\cdot MB_1=MA^2=MC_2\cdot MB_2;$$
un

$$
\frac{MC_1}{MC_2}=\frac{MB_2}{MB_1}.
$$

Tātad trijstūri $MC_1C_2$ un $MB_2B_1$ ir līdzīgi; no šejienes $\angle MC_1C_2=\angle MB_2B_1$. Savukārt $\angle MB_2B_1=\angle lB_1M$ kā ievilkts un hordas pieskares leņķi. Tātad $\angle C_2C_1B_1=\angle lB_1C_1$; bet $l$ ir riņķa līnijas $\omega_1$ pieskare punktā $B_1$, tāpēc arī $C_1C_2$ ir riņķa līnijas $\omega_1$ pieskare punktā $C_1$.

Līdzīgi pierāda, ka $C_1C_2$ pieskaras arī riņķa līnijai $\omega_2$.


# <lo-sample/> LV.VOL.1998.11.4

Dots, ka $a>1$ un $\left(x+\sqrt{1+x^2}\right)\left(y+\sqrt{1+y^2}\right)=a$.

Atrast mazāko iespējamo $x+y$ vērtību.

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

Apzīmējam $x+\sqrt{1+x^2}=t$. Tad $t>0$ un

$$
\sqrt{1+x^2}=t-x \quad \Rightarrow \quad 1+x^2=t^2-2tx+x^2;
$$

no šejienes izsakām

$$
x=\frac{t^2-1}{2t};
$$

līdzīgi iegūstam

$$
y=\frac{a^2-t^2}{2at}.
$$

Tāpēc

$$
x+y=\frac{t^2-1}{2t}+\frac{a^2-t^2}{2at}=\frac{at^2-a+a^2-t^2}{2at}=
$$

$$
=\frac{(a-1)(t^2+a)}{2at}=\frac{a-1}{2a}\cdot\left(t+\frac{a}{t}\right)\geq \frac{a-1}{2a}\cdot 2\sqrt{t\cdot\frac{a}{t}}=\frac{a-1}{\sqrt a}.
$$

Vienādība pastāv tad un tikai tad, kad $x=y=\frac{a-1}{2\sqrt a}$.


# <lo-sample/> LV.VOL.1998.11.5

Vienādmalu trijstūra katra mala sadalīta $n$ vienādos nogriežņos; dalījuma punkti savienoti ar nogriežņiem, kas paralēli trijstūra malām. Sākotnējais trijstūris tādējādi sadalās $n^2$ mazos vienādmalu trijstūros (skat. 48.3.zīm., kur $n=4$). Šo trijstūrīšu virsotnes saucam par režģa virsotnēm.

![](LV.VOL.1998.11.5.png){ width=150px }

48.3. zīm.

Katrā iegūtā režģa virsotnē atrodas pa skudrai. Skudras vienlaicīgi sāk ar vienādiem un nemainīgiem ātrumiem rāpot pa režģa līnijām. Skudras maina kustības virzienu tikai režģa virsotnēs. Nonākot kādā režģa virsotnē, katra skudra pagriežas par $60^{\circ}$ vai $120^{\circ}$ (vienalga uz kuru pusi) un turpina ceļu pa režģa līnijām.

**(A)** pierādiet: ja $n=6$, tad dažas skudras kādreiz noteikti satiksies,

**(B)** vai tas noteikti notiks, ja $n=7$?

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

**(A)** Aplūkosim $10$ melnos punktus (skat. 48.7. zīm.).

![](LV.VOL.1998.11.5A.png){ width=150px }

48.7. zīm.

Pieņemsim, ka skudras nesatiekas. Aplūkosim $10$ skudras, kas sākotnēji atradās melnajos punktos. Tad pēc viena gājiena tās atradīsies baltajos punktos. Aplūkosim vēl $10$ skudras, kas pēc pirmā gājiena atradās melnajos punktos. Pēc otrā gājiena tās atradīsies baltajos punktos; arī pirmās $10$ skudras atradīsies baltajos punktos (jo divos gājienos nevar aiziet no melnā punkta uz melno). Tātad vismaz $20$ skudras atradīsies baltajos punktos, taču šādu punktu ir tikai $18$. Iegūta pretruna.

**(B)** Nē, ne noteikti. Piemēram, skudras var kustēties cikliski apkārt 48.8. zīmējumā iekrāsotajiem trijstūriem vai rombiem.

![](LV.VOL.1998.11.5B.png){ width=150px }

48.8. zīm.


# <lo-sample/> LV.VOL.1998.12.1

Kādiem naturāliem $n$ pastāv nevienādība
$$2^n < n+1998\ ?$$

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

Izteiksme nevienādības kreisajā pusē, palielinoties argumenta vērtībai par $1$, palielinās vairāk kā par $1$, bet izteiksme nevienādības labajā pusē, palielinoties argumenta vērtībai par $1$, palielinās par $1$. Tā kā $2^{10}<10+1998$, bet $2^{11}>11+1998$, tad der $n$ vērtības, kas nepārsniedz $10$.


# <lo-sample/> LV.VOL.1998.12.2

Atrisināt naturālos skaitļos vienādojumu
$$2^x - 3^y = 7.$$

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

Pēc moduļa $3$ iegūstam kongruenci
$$
2^x-3^y=7 \quad \Rightarrow \quad (-1)^x\equiv 1 \pmod{3}.
$$

Tātad $x$ ir pāra skaitlis $2k$.

Līdzīgi, pēc moduļa $4$ iegūstam
$$
2^{2k}-3^y=7 \quad \Rightarrow \quad 0-(-1)^y\equiv -1 \pmod{4} \quad \Leftrightarrow \quad (-1)^y=1 \pmod{4};
$$

tātad arī $y$ ir pāra skaitlis $2m$.

Iegūstam
$$
4^k-9^m=(2^k-3^m)(2^k+3^m)=7.
$$
No šejienes
$$
\begin{cases}
2^k-3^m=1,\\
2^k+3^m=7
\end{cases}
\Rightarrow
\begin{cases}
2^k=4,\\
3^m=3
\end{cases}
\Rightarrow k=2,\ m=1 \Rightarrow x=4,\ y=2.
$$


# <lo-sample/> LV.VOL.1998.12.3

Sauksim izliektu daudzskaldni par daudzpusīgu, ja nekādām trim tā skaldnēm nav vienāds šķautņu skaits.

**(A)** atrast kaut vienu daudzpusīgu daudzskaldni,

**(B)** kāds ir mazākais iespējamais virsotņu skaits daudzpusīgam daudzskaldnim?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Daudzskaldnis ar $8$ virsotnēm parādīts 48.9. zīmējumā.

![](LV.VOL.1998.12.3A.png){ width=200px }

48.9. zīm.

**(B)** Pierādīsim, ka daudzskaldnim nevar būt mazāk par $8$ virsotnēm. Vienīgais daudzskaldnis ar $4$ skaldnēm ir tetraedrs, tas mums neder. Tāpēc jābūt vismaz $5$ skaldnēm. Tad minimālie šķautņu skaiti tam ir $3,\ 3,\ 4,\ 4,\ 5$; tātad ir vismaz viena skaldne ar vismaz $5$ šķautnēm; tai ir vismaz $5$ blakus skaldnes (kopā $6$ skaldnes). Minimālie šķautņu skaiti tam ir $3,\ 3,\ 4,\ 4,\ 5,\ 5$. Apskatām abas skaldnes, kurām ir ne mazāk par $5$ virsotnēm; tām ir ne vairāk par $2$ kopīgām virsotnēm. Tātad kopīgais virsotņu skaits ir ne mazāks par $5+5-2=8$.


# <lo-sample/> LV.VOL.1998.12.4

Pieņemsim, ka $n$ – naturāls skaitlis. Funkcijas $f(x,y)$ argumenti un vērtības ir naturāli skaitļi, kas nepārsniedz $n$. Dots, ka katriem naturāliem $x$ un $y$, kas nepārsniedz $n$, pastāv vienādības
$$f(f(x,y),y)=x \text{ un } f(x,f(x,y))=y.$$

**(A)** pierādīt, ka visiem naturāliem $x$ un $y$, kas nepārsniedz $n$, pastāv vienādība
$$f(x,y)=f(y,x);$$

**(B)** kādiem naturāliem $n$ šāda funkcija $f$ eksistē?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Vienādību $f(a,b)=c$ pierakstīsim šādi: $a\ast b=c$. Tad dotās aksiomas var pierakstīt šādi:

$$(x\ast y)\ast y=x \text{ un } x\ast(x\ast y)=y.$$

Saskaņā ar pirmo aksiomu

$$[x\ast(x\ast y)]\ast(x\ast y)=x.$$

Saskaņā ar otro aksiomu kvadrātiekavās ierakstītā izteiksme ir vienāda ar $y$. Tātad $y\ast(x\ast y)=x$; no šejienes

$$y\ast x=y\ast[y\ast(x\ast y)]=(\text{izmantojam }2.\text{ aksiomu})=x\ast y,$$

kas arī bija jāpierāda.

**(B)** Apzīmēsim skaitli $n$ ar $0$; tad atbilstošo operāciju $\ast$ var definēt šādi:

$$x\ast y\equiv -x-y \pmod n.$$

Tātad šāda funkcija eksistē visiem naturāliem $n$.


# <lo-sample/> LV.VOL.1998.12.5

Dots, ka $n$ – nepāra skaitlis, $n \ge 5$. Regulāra $n$-stūra katra mala un katra diagonāle nokrāsota vai nu balta, vai sarkana. Ar vienu gājienu atļauts mainīt krāsojumu visiem nogriežņiem, kas iziet no vienas virsotnes: baltos nogriežņus pārkrāsot sarkanus, bet sarkanos – baltus.

**(A)** pierādīt, ka ar šādiem gājieniem var panākt, lai no katras virsotnes izietu pāra skaits sarkanu nogriežņu (tādu krāsojumu sauksim par labu),

**(B)** pierādīt, ka no katra sākotnējā krāsojuma var iegūt tikai vienu labu krāsojumu.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Viegli pierādīt, ka mērķi var sasniegt, ja izdarām pa vienai izmaiņai virsotnēs, kurās ieiet nepāra skaits sarkano šķautņu.

**(B)** Pieņemsim, ka no kāda laba krāsojuma ar atļautiem gājieniem atkal iegūts labs krāsojums. Aplūkosim tikai tās virsotnes, kurās gājiens izdarīts nepāra skaitu reižu; apzīmēsim šo kopu ar $S$.

Ja virsotne $A$ pieder kopai $S$, tad no tās izejošo sarkano nogriežņu skaita paritāte mainās tik reižu, cik virsotņu ir kopā $S$, neskaitot pašu $A$, t.i., $|S|-1$ reizes. Ja virsotne $A$ nepieder kopai $S$, tad šī paritāte mainās $|S|$ reizes. Tā kā gan sākumā, gan beigās krāsojums ir labs, visām šīm paritātēm jāpaliek nemainīgām.

Ja vienlaikus eksistētu virsotne no $S$ un virsotne ārpus $S$, tad būtu jābūt gan $|S|-1$ pāra skaitlim, gan $|S|$ pāra skaitlim, kas nav iespējams. Tātad $S$ ir vai nu tukša kopa, vai visu virsotņu kopa. Abos gadījumos katrs nogrieznis tiek pārkrāsots pāra skaitu reižu, tātad krāsojums nemainās. Līdz ar to labais krāsojums, ko var iegūt no sākotnējā krāsojuma, ir tikai viens.


# <lo-sample/> LV.TST.1998.9_12.1

Dots, ka $ABCD$ ir paralelograms. Riņķa līnija iet caur virsotni $A$ un krusto malu $AB$ punktā $M$, diagonāli $AC$ punktā $N$ un malu $AD$ punktā $K$. Pierādīt, ka
$$AC \cdot AN = AB \cdot AM + AD \cdot AK.$$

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

Atrodam uz diagonāles $AC$ tādu punktu $S$, ka $\angle AKN=\angle ASD$ (skat. 48.10. zīm.).

![](LV.TST.1998.9_12.1A.png){ width=350px }

48.10. zīm.

Tad trijstūri $AKN$ un $ASD$ ir līdzīgi, un $\frac{AK}{AN}=\frac{AS}{AD}$. No trijstūru $AMN$ un $CSD$ līdzības seko vienādība $\frac{AM}{AN}=\frac{SC}{CD}$. Iegūstam

$AK\cdot AD=AS\cdot AN$ un $AM\cdot CD=AN\cdot SC$, jeb $AM\cdot AB=AN\cdot SC$.

Saskaitot iegūtās vienādības, iegūstam prasīto.


# <lo-sample/> LV.TST.1998.9_12.2

Atrisināt naturālos skaitļos vienādojumu
$$p^x - y^p = 1,$$
ja $p$ ir pirmskaitlis.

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

Aplūkosim divus gadījumus:

**(A)** $p=2$. Iegūstam vienādojumu $2^x=y^2+1$; tātad $y$ ir nepāra skaitlis $y=2n+1$, $2^x=4n^2+4n+2$. Vienādojuma labā puse dalās ar $2$, bet nedalās ar $4$. Tāpēc $x=1$; no šejienes seko, ka $y=1$.

**(B)** $p$ – nepāra pirmskaitlis. Tad vienādība pārveidojas formā

$$p^x=(y+1)(1-y+y^2-\cdots+y^{p-1}).$$

No tās seko, ka $y+1=p^n$; iegūstam

$$p^x=y^p+1=(p^n-1)^p+1=$$

$$=p^{np}-C_p^1p^{n(p-1)}+C_p^2p^{n(p-2)}-\cdots-C_p^{p-2}p^{2n}+p\cdot p^n.$$

Labās puses izteiksme dalās ar $p^{n+1}$, bet nedalās ar $p^{n+2}$. Tāpēc $x=n+1$. Izmantojot iepriekšējo vienādību, atrodam vienīgo atrisinājumu $p=3$, $x=y=2$.


# <lo-sample/> LV.TST.1998.9_12.3

Pierādīt nevienādību

$$\sqrt[n]{(a_1+b_1)(a_2+b_2)\cdots(a_n+b_n)}\ge \sqrt[n]{a_1\cdot a_2\cdots a_n}+\sqrt[n]{b_1\cdot b_2\cdots b_n},$$

ja visi skaitļi $a_1,a_2,\ldots,a_n,b_1,b_2,\ldots,b_n$ ir pozitīvi.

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

No nevienādības starp vidējo aritmētisko un vidējo ģeometrisko izriet, ka

$$
\sqrt[n]{\prod_{i=1}^{n}\frac{a_i}{a_i+b_i}}\leq \frac{1}{n}\sum_{i=1}^{n}\frac{a_i}{a_i+b_i}
$$

un

$$
\sqrt[n]{\prod_{i=1}^{n}\frac{b_i}{a_i+b_i}}\leq \frac{1}{n}\sum_{i=1}^{n}\frac{b_i}{a_i+b_i}.
$$

Saskaitot šīs nevienādības, iegūstam vajadzīgo, jo labajā pusē iegūstam vieninieku.


# <lo-sample/> LV.TST.1998.9_12.4

Funkciju $f(t)$ un $g(t)$ argumenti un vērtības ir veseli skaitļi, pie tam funkcija $g(t)$ dažādām argumenta vērtībām pieņem dažādas vērtības. Zināms, ka visiem veseliem skaitļiem $x$ un $y$ pastāv vienādība
$$f(g(x)+y)=g(f(y)+x).$$
Atrast funkcijas $f$ un $g$ un pierādīt, ka citu bez jūsu atrastajām nav.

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

Doto vienādību apmierina funkcijas

$$f(x)=x+c \quad \text{un} \quad g(x)=x+d.$$


# <lo-sample/> LV.TST.1998.9_12.5

Plakne sadalīta vienādos kvadrātiņos kā rūtiņu lapa. Uz tās novietoja kubu tā, ka viena kuba skaldne precīzi sakrita ar vienu no rūtiņām. Kubu sāka ripināt pa plakni, pakāpeniski “pārveļot” pāri kādai no atbalsta skaldnes šķautnēm. Kādā brīdī tika konstatēts, ka kubs balstās uz plaknes ar to pašu skaldni, ar kuru sākumā, un atrodas tai pašā vietā, kur sākumā. Vai var gadīties, ka šai brīdī kubs, salīdzinot ar sākotnējo pozīciju, pagriezts par $90^{\circ}$ ap vertikālo asi, kas iet caur atbalsta skaldnes centru?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, tā nevar notikt. Iekrāsosim kuba virsotnes divās krāsās – melnā un baltā tā, ka katra šķautne satur melnu un baltu virsotni; un izkrāsosim arī plaknes režģa virsotnes “šaha galdiņa” kārtībā (skat. 48.11. zīm.).

![](LV.TST.1998.9_12.5A.png){ width=200px }

48.11. zīm.

Saskaņosim krāsojumu tā, lai sākuma pozīcijā melnās kuba virsotnes sakristu ar melnajām režģa virsotnēm. Viegli redzēt, ka šī īpašība saglabājas, kad kubs pārveļas kādai no atbalsta skaldnes šķautnēm. Tātad šī īpašība saglabāsies līdz kustības beigām. Bet, ja kubs būtu pagriezts par $90^{\circ}$ ap vertikālo asi, tā nebūtu saglabājusies.
