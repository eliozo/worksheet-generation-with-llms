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
