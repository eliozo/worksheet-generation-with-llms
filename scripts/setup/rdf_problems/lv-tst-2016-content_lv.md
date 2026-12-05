# <lo-sample/> LV.TST.2016.9_12.1

Atrast visas funkcijas $f$, kas definētas reālo skaitļu kopā, pieņem reālas vērtības un visiem reāliem skaitļiem $x$, $y$ apmierina vienādību

$$f(x-f(x-y))=f(x+y)-x.$$

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Ievietojot $y=-y$, iegūstam

$$
\begin{aligned}
f(x-f(x+y))&=f(x-y)-x\\
-f(x-f(x+y))&=x-f(x-y)\\
f(-f(x-f(x+y)))&=f(x-f(x-y))=f(x+y)-x
\end{aligned}
$$

Ievietojot $y=C-f(0)$, $x=f(0)-C$, iegūstam $f(f(0)-C-f(2f(0)-2C))=C$. Līdz ar to funkcija $f$ ir sirjektīva. Tā kā funkcija ir sirjektīva, tad katram $x$ var atrast tādu $y$, ka $f(x+y)=0$, ievietojot šo $y$ pēdējā vienādībā, iegūstam

$$f(-f(x))=-x.$$

Dotajā vienādībā ievietojot $x=0$ un $y=-x$, iegūstam $f(-f(x))=f(-x)$.

No pēdējām divām vienādībām secinām, ka $f(x)=x$ visiem reāliem $x$.


# <lo-sample/> LV.TST.2016.9_12.2

Kvadrātu, kura izmēri ir $9\times 9$ rūtiņas, sagrieza tā, ka katra no iegūtajām daļām bija vai nu 1. att., vai 2. att., vai 3. att. redzamā figūra. Kāds ir mazākais skaits 3. att. redzamo figūru, ko varēja iegūt?

![](LV.TST.2016.9_12.2.png){ width=300px }

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Nokrāsojam rūtiņas tā, kā parādīts 4. att. Tā kā pavisam ir $16$ nokrāsotas rūtiņas un gan 1. att., gan 2. att. redzamā figūra pārklāj tieši vienu nokrāsoto rūtiņu, tad kopā šīs figūras neaizņem vairāk kā $16\cdot 4=64$ rūtiņas. Tas nozīmē, ka pārējās $81-64=17$ rūtiņas jāpārklāj ar 3. att. dotajām figūrām. Tātad nebūs mazāk kā $6$ šādas figūras, bet tā kā atlikušo rūtiņu skaitam $81-x\cdot 3$ ir jādalās ar $4$, tad šādām figūrām jābūt vismaz $7$. Skat. 5. att., kurā redzams, ka $7$ šādas figūras varēja iegūt.

![](LV.TST.2016.9_12.2A.png){ width=150px }

4. att.

![](LV.TST.2016.9_12.2B.png){ width=150px }

5. att.


# <lo-sample/> LV.TST.2016.9_12.3

Atrast visus tādus pirmskaitļus $p$, ka $3^{p^{2}-1}+20$ arī ir pirmskaitlis!

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Ja $p=2$, tad skaitlis $3^{3}+20=47$ ir pirmskaitlis. Ja $p=3$, tad skaitlis $3^{8}+20=6581$ arī ir pirmskaitlis (noteikt, vai šis skaitlis ir pirmskaitlis, var pārbaudot dalāmību ar visiem pirmskaitļiem līdz $\sqrt{6581}<82$).

Pieņemsim, ka $p\geq 5$. Tad $p=3k\pm 1$ un $p^{2}-1=9k^{2}\pm 6k$ dalās ar $3$.

Turklāt $p$ ir nepāra, tātad $p^{2}-1$ ir pāra. Secinām, ka $p^{2}-1=6m$ kādam naturālam $m$.

Taču $3^{6}\equiv 729\equiv 1\pmod 7$, līdz ar to

$$3^{p^{2}-1}+20\equiv 3^{6m}+20\equiv (3^{6})^{m}+6\equiv 1^{m}+6\equiv 0\pmod 7$$

un $3^{p^{2}-1}+20$ dalās ar $7$, tātad nevar būt pirmskaitlis (jo acīmredzami $3^{p^{2}-1}+20>7$). Secinām, ka vienīgās derīgās $p$ vērtības ir $p=2$ un $p=3$.


# <lo-sample/> LV.TST.2016.9_12.4

Trijstūrī $ABC$ novilkta mediāna $CM$. Riņķa līnija ar diametru $CM$ krusto nogriežņus $AC$ un $BC$ attiecīgi punktos $P$ un $Q$. Zināms, ka $AB\parallel PQ$ un $\angle CAB=\alpha$. Kādas ir $\angle ACB$ iespējamās vērtības?

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Ar $S$ apzīmējam $CM$ un $PQ$ krustpunktu (skat. 6. att.). Tā kā $\triangle PCS\sim\triangle ACM$ un $\triangle SCQ\sim\triangle MCB$ pēc pazīmes $\ell\ell$, tad $\frac{PS}{AM}=\frac{CS}{CM}=\frac{SQ}{MB}$, tāpēc $PS=SQ$.

Riņķa līniju, kuras diametrs ir $CM$, apzīmējam ar $\omega$. Nogriezņa $PQ$ vidusperpendikula krustpunktus ar $\omega$ apzīmējam ar $U$ un $V$. Tad $UV$ ir diametrs. Šķirojam divus gadījumus.

1. Ja $UV$ sakrīt ar $CM$, tad $PQ\perp CM$, un līdz ar to $AB\perp CM$. Šajā gadījumā $CM$ ir gan mediāna, gan augstums, tāpēc $\triangle ABC$ ir vienādsānu ($AC=BC$) un $\angle ACB=180^{\circ}-2\alpha$.
2. Ja $UV$ un $CM$ ir divi dažādi $\omega$ diametri, tad $S$ ir $\omega$ centrs. Tā kā $PQ$ satur $S$, tad arī $PQ$ ir $\omega$ diametrs, tāpēc $\angle PCQ=90^{\circ}$ un līdz ar to $\angle ACB=90^{\circ}$.

![](LV.TST.2016.9_12.4A.png){ width=250px }

6. att.


# <lo-sample/> LV.TST.2016.9_12.5

Vai eksistē tāda bezgalīga naturālu skaitļu virkne $(a_n)$, ka katram naturālam $n$ skaitļu $a_{n+1},a_{n+2},\ldots,a_{n+a_n}$ vidējais aritmētiskais ir vienāds ar $n$?

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Jā, der, piemēram, virkne $1;1;2;2;4;4;4;4;8;8;8;8;8;8;8;8;16;16;16;\ldots$ (divi vieninieki, divi divnieki, četri četrinieki, astoņi astoņnieki, sešpadsmit sešpadsmitnieki utt.). Pamatosim, ka šī virkne apmierina uzdevuma nosacījumus.

Ja $n=1$, tad $a_n=1$ un vidējais aritmētiskais ir $a_2=1$.

Ja $n>1$, tad $2^k<n\leq 2^{k+1}$. Tādā gadījumā $a_n=a_{n+1}=\cdots=a_{2^{k+1}}=2^k$ un $a_{2^{k+1}+1}=\ldots=a_{n+2^k}=2^{k+1}$.

Tad vidējais aritmētiskais ir $\frac{2^k\cdot(2^{k+1}-n)+2^{k+1}\cdot(n-2^k)}{2^k}=2^{k+1}-n+2n-2^{k+1}=n$.
