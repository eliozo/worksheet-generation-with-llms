# <lo-sample/> LV.NOL.1985.4.1

Kurus no sekojošiem skaitļiem var uzrakstīt kā divu veselu skaitļu kvadrātu summu?

$$13;\ 74;\ 83;\ 36;\ 145.$$

Atbildes pamatot.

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

$13=2^2+3^2$, $74=7^2+5^2$, $36=6^2+0^2$, $145=9^2+8^2$, bet skaitli $83$ prasītajā veidā izteikt nevar. Jāpārbauda tikai skaitļu kvadrāti no $0$ līdz $9$.


# <lo-sample/> LV.NOL.1985.4.2

Ierakstīt kvadrātiņos dažādus nenulles ciparus tā, lai iegūtu pareizas vienādības (pietiek parādīt vienu veidu kā to izdarīt):

![](LV.NOL.1985.4.2.png){ width=150px }

35.1. zīm.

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

To var izdarīt, piemēram, šādi:

$$
\begin{array}{ccccc}
9 & - & 5 & = & 4\\
  &   &   &   & \cdot\\
6 & : & 3 & = & 2\\
  &   &   &   & =\\
1 & + & 7 & = & 8
\end{array}
$$


# <lo-sample/> LV.NOL.1985.4.3

Piecus taisnes nogriežņus var novilkt tā, ka veidojas $5$ trijstūri (sk. 35.2. zīm.).

![](LV.NOL.1985.4.3.png){ width=200px }

35.2. zīm.

<u>Piezīme.</u> Mēs uzskaitām tikai tādus trijstūrus, kas paši nesastāv no vairākām daļām. Pierādiet, kā novilkt $7$ taisnes nogriežņus tā, lai veidotos

**(A)** $10$ trijstūri,

**(B)** $11$ trijstūri.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Piemēram, tā, kā parādīts 35.4. zīmējumā.

![](LV.NOL.1985.4.3A.png){ width=150px }

35.4. zīm.

**(B)** Piemēram, tā, kā parādīts 35.5. zīmējumā.

![](LV.NOL.1985.4.3B.png){ width=200px }

35.5. zīm.


# <lo-sample/> LV.NOL.1985.4.4

Skaitļa $n$ pierakstā izmantoti tikai cipari $1$ un $2$. Vieninieku ir $7$ reizes vairāk nekā divnieku. Pierādīt, ka $n+199$ nedalās ar $3$.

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

Ja skaitļa $n$ pierakstā ir $k$ divnieku, tātad arī $7k$ vieninieki, tad tā ciparu summa ir $2k+7k=9k$; tātad šis skaitlis dalās ar $3$. Tā kā $199$ ar $3$ nedalās, tad arī $n+199$ ar $3$ nedalās.


# <lo-sample/> LV.NOL.1985.4.5

Astoņstāvu mājā ir $3$ lifti. Visi lifti apstājas pirmajā stāvā un astotajā stāvā; katrs lifts bez tam var apstāties vēl četros no šiem pārējiem stāviem. Kā iekārtot liftu apstāšanos, lai no katra stāva varētu nokļūt uz katru citu, lietojot tikai vienu liftu?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Piemēram, tā, kā parādīts 35.6. zīm.

![](LV.NOL.1985.4.5A.png){ width=100px }

35.6. zīm.


# <lo-sample/> LV.NOL.1985.5.1

Atrodiet visus trijstūrus, kuriem katras malas garums izsakās ar veselu skaitu centimetru, bet visu malu garumu summa ir $20$ cm.

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Garākā mala nav īsāka par $7$ (citādi perimetrs nepārsniegtu $18$) un nav garāka par $9$ (citādi perimetrs būtu lielāks par $20$). Iegūstam šādus variantus (pirmo rakstām garākās malas garumu):

$7+7+6$,

$8+8+4$,

$8+7+5$,

$8+6+6$,

$9+9+2$,

$9+8+3$,

$9+7+4$,

$9+6+5$.


# <lo-sample/> LV.NOL.1985.5.2

Rūtiņu lapā uzzīmēts taisnstūris, kura malas iet pa rūtiņu līnijām, bet izmēri ir $640 \times 360$ rūtiņas. Novilkta tā diagonāle. Caur cik rūtiņām iet šī diagonāle? (Diagonāle iet caur rūtiņu, ja tā satur šīs rūtiņas iekšējus punktus.)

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

Tā kā $\frac{640}{360}=\frac{16}{9}$, un $\frac{16}{9}$ ir nesaīsināma daļa, tad novilktā diagonāle sastāv no $40$ taisnstūru $16\cdot 9$ diagonālēm.

Katra šāda taisnstūra diagonāle tā iekšpusē neiet caur rūtiņu virsotnēm. Krustojot katru vertikāli (tādu ir $15$) un katru horizontālo līniju (tādu ir $8$), tā ieiet jaunā rūtiņā; tātad tā krusto $1+15+8=24$ rūtiņas. Tātad kopējais šķērsoto rūtiņu skaits ir $24\cdot 40=960$.


# <lo-sample/> LV.NOL.1985.5.3

**(A)** Vai var atrast $9$ skaitļus tā, lai starp visiem $36$ iespējamajiem to reizinājumiem pa divi tieši $14$ būtu negatīvi, bet citi -- pozitīvi?

**(B)** Bet tā, lai tieši $17$ reizinājumi būtu pozitīvi un $19$ reizinājumi -- negatīvi?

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

**(A)** Jā, var; ņemam $2$ negatīvus skaitļus un $7$ pozitīvus skaitļus. Tad negatīvo reizinājumu skaits būs $2\cdot 7=14$.

**(B)** Nē, nevar. Ja mēs ņemsim $x$ negatīvus skaitļus un $(9-x)$ pozitīvus skaitļus, tad iegūsim $x\cdot(9-x)$ negatīvus reizinājumus. Tas nozīmē, ka būtu jāizpildās vienādībai

$$x\cdot(9-x)=19.$$

Tā kā $19$ ir pirmskaitlis, tad $x=1$ vai $x=19$. Abi gadījumi neder.


# <lo-sample/> LV.NOL.1985.5.4

Uz kuba skaldnēm uzrakstīti skaitļi no $1$ līdz $6$ (uz katras skaldnes -- cits skaitlis). Par blakus skaldnēm saucamas divas tādas skaldnes, kurām ir kopīga mala.

**(A)** parādīt, ka skaitļus var uzrakstīt tā, ka ir tikai divi pāri blakus skaldņu, uz kurām uzrakstītie skaitļi atšķiras par $1$,

**(B)** pierādīt, ka vismaz divi tādi pāri noteikti ir.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Piemēram, tā, kā parādīts 35.7. zīm. (kuba virsmas izklātnē).

![](LV.NOL.1985.5.4A.png){ width=100px }

35.7. zīm.

Blakus pāri būs $(4;5)$ un $(2;3)$.

**(B)** Katrai skaldnei ir tikai viena cita skaldne -- pretējā -- ar kuru tai nav kopējas šķautnes. Tātad skaitļiem $2$, $3$, $4$, $5$, kam ir pa diviem skaitļiem, kas no katra atšķiras par $1$, noteikti vismaz uz vienas kaimiņu skaldnes būs skaitlis, kas no tā atšķiras par $1$. Tā kā ir četri šādi skaitļi, tad būs vismaz divi tādu skaldņu pāri.


# <lo-sample/> LV.NOL.1985.5.5

Jānis, Pēteris un Andris spēlē galda tenisu. Katrā spēlē piedalās divi no viņiem, bet trešais stāv malā un vēro. Tas, kurš kādā spēlē zaudējis, iet malā un dod vietu tam zēnam, kurš šīs spēles laikā skatījies.

Zināms, ka Jānis piedalījies $7$ spēlēs, bet Pēteris -- $15$ spēlēs

Cik spēļu pavisam izspēlēja?

Kas uzvarēja un kas zaudēja septītajā spēlē?

<small>

* questionType:
* domain:
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

No katrām divām pēc kārtas ņemtām spēlēm Jānis vismaz vienā piedalījās. Tāpēc spēļu skaits nepārsniedz $2\cdot 7+1=15$ un var būt tikai tad, ja Jānis piedalījies $2.$, $4.$, $6.$, $8.$, $10.$, $12.$, $14.$ spēlēs un visās zaudējis. Tā kā Pēteris piedalījies $15$ spēlēs, tad pavisam notika $15$ spēles. Tātad spēļu skaits ir $15$, un Pēteris uzvarējis vismaz pirmajās četrpadsmit no tām (citādi viņš nebūtu piedalījies visās spēlēs). Tātad septītajā spēlē Pēteris uzvarēja Andri.


# <lo-sample/> LV.NOL.1985.6.1

Trijstūrī $ABC$ leņķa $B$ lielums ir $60^{\circ}$. Kādā leņķī krustojas leņķu $A$ un $C$ bisektrises?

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

Novelkam bisektrises $AL$ un $CK$; skat. 35.8. zīm.

![](LV.NOL.1985.6.1A.png){ width=150px }

35.8. zīm.

Tad iegūstam:

$$
\begin{aligned}
\angle AOC &= 180^{\circ}-(\angle OAC+\angle OCA)=\\
&=180^{\circ}-\frac{1}{2}(\angle BAC+\angle BCA)=\\
&=180^{\circ}-\frac{1}{2}(180^{\circ}-\angle ABC)=\\
&=180^{\circ}-\frac{1}{2}(180^{\circ}-60^{\circ})=120^{\circ}.
\end{aligned}
$$

Atbilde: leņķis starp bisektrisēm ir $120^{\circ}$.


# <lo-sample/> LV.NOL.1985.6.2

Pildspalva maksāja $50$ kapeikas. Tās cenu pazemināja ne vairāk kā divas reizes. Pēc tam visas kioskā esošās pildspalvas pārdeva par $31$ rubli $93$ kapeikām. Kāda bija pildspalvas jaunā cena?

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

Ievērosim, ka $3193=31\cdot 103$, un $31$ un $103$ ir pirmskaitļi. Pildspalvas jaunā cena ir skaitļa $3193$ dalītājs, kas ir ne mazāks par $25$ un mazāks par $50$. Vienīgais šāds skaitļa $3193$ dalītājs ir skaitlis $31$. Tātad pildspalvas jaunā cena ir $31$ kap.


# <lo-sample/> LV.NOL.1985.6.3

Pierādiet, ka vienādmalu trijstūri var sagriezt

**(A)** četros,

**(B)** sešos,

**(C)** septiņos,

**(D)** $1985$ vienādmalu trijstūros.

<u>Piezīme.</u> Starp griežot iegūtajiem trijstūriem var būt gan dažādi, gan vienādi.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionType:D: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Zīmējumā parādīts, kā trijstūri sagriezt četros trijstūros.

**(B)** Zīmējumā parādīts, kā trijstūri sagriezt sešos trijstūros.

**(C)** Zīmējumā parādīts, kā trijstūri sagriezt septiņos trijstūros.

**(D)** Zīmējumā parādīts arī, kā trijstūri sagriezt astoņos trijstūros.

![](LV.NOL.1985.6.3A.png){ width=300px }

35.9. zīm.

Tā kā vienu vienādmalu trijstūri var sagriezt četros un tādējādi to skaitu palielināt par $3$, tad no $8$ trijstūriem var pakāpeniski iegūt $11$, $14$, $17$, $\ldots$, $1985$ trijstūros (jo $1985-8=1977$ dalās ar $3$).


# <lo-sample/> LV.NOL.1985.6.4

Apskatām visus veselos un pozitīvos skaitļus, kas nesatur citus ciparus kā $1$; $2$; $3$; $4$ un $5$. Sakārtosim tos augošā secībā un ar $n$ apzīmējam skaitli, kas šajā sarakstā atrodas $1985$-ajā vietā.

**(A)** cik ciparu ir skaitlim $n$?

**(B)** atrast skaitli $n$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Apskatāmo viencipara skaitļu ir $5$, divciparu skaitļu ir $5^2=25$, trīsciparu skaitļu ir $5^3=125$, četrciparu skaitļi ir $5^4=625$, piecciparu skaitļu ir $5^5=3125$. Tā kā $5+25+125+625=780<1985$, tad $n$ ir piecciparu skaitlis.

**(B)** Starp piecciparu skaitļiem tas ir ar kārtas numuru $1985-780=1205$. Piecciparu skaitļu, kas sākas ar $1$, ir $5^4=625$, tātad $n$ sākas ar $2$, un starp šiem skaitļiem tā kārtas numurs ir $1205-625=580$. Tādu skaitļu ar otro ciparu $1$ ir $5^3=125$; tāpat skaitļu ar otro ciparu $2$, $3$ un $4$ ir pa $125$. Tā kā $4\cdot 125=500<580$, tad $n$ otrais cipars ir $5$, un starp šiem skaitļiem tā kārtas numurs ir $580-500=80$. Līdzīgi turpinot, iegūstam, ka $n=25415$.


# <lo-sample/> LV.NOL.1985.6.5

Atrast $1000$ veselus skaitļus, kuri reizinājums ir $1000$, bet summa ir $0$. Pietiek atrast vienu tādu skaitļu komplektu.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tādi skaitļi ir, piemēram,

$$
-2, -500, \underbrace{1,1,\ldots,1}_{750}, \underbrace{-1,-1,\ldots,-1}_{248}.
$$


# <lo-sample/> LV.NOL.1985.7.1

Aprēķināt izteiksmes vērtību:

$$
\frac{2^2-1}{2^2}\cdot \frac{3^2-1}{3^2}\cdot \frac{4^2-1}{4^2}\cdot \frac{5^2-1}{5^2}\cdot \ldots \cdot \frac{9^2-1}{9^2}.
$$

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

Izmantojot skaitļu kvadrātu starpības formulu, iegūstam

$$
\frac{2^2-1}{2^2}\cdot \frac{3^2-1}{3^2}\cdot \frac{4^2-1}{4^2}\cdot \frac{5^2-1}{5^2}\cdot \ldots \cdot \frac{9^2-1}{9^2}=
$$

$$
\frac{1\cdot 3\cdot 2\cdot 4\cdot 3\cdot 5\cdot 4\cdot 6\cdot 5\cdot 7\cdot 6\cdot 8\cdot 7\cdot 9\cdot 8\cdot 10}{2^2\cdot 3^2\cdot 4^2\cdot 5^2\cdot 6^2\cdot 7^2\cdot 8^2\cdot 9^2}=\frac{5}{9}.
$$


# <lo-sample/> LV.NOL.1985.7.2

Dots, ka $a$, $b$ un $c$ -- pozitīvi skaitļi, kas mazāki par $1$.

**(A)** pierādīt, ka $1-(1-a)\cdot(1-b)>b$,

**(B)** pierādīt, ka $1-(1-a)\cdot(1-b)\cdot(1-c)>c$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Apgalvojums seko no nevienādības

$$
1-(1-a)\cdot(1-b)=1-(1-a-b+ab)=
$$

$$
a+b-ab=b+a\cdot(1-b)>b.
$$

**(B)** Apgalvojums seko no nevienādības

$$
1-(1-a)\cdot(1-b)\cdot(1-c)>1-1\cdot(1-c)=c.
$$


# <lo-sample/> LV.NOL.1985.7.3

Nogriežņi $AM$, $BN$ un $CK$ krustojas vienā punktā $O$. Pierādīt, ka

$$
AM+BN+CK>\frac{1}{2}\cdot(AB+BC+CA)
$$

(skatīt 35.3. zīm.).

![](LV.NOL.1985.7.3.png){ width=250px }

35.3. zīm.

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

Skat. 35.10. zīm.

![](LV.NOL.1985.7.3A.png){ width=250px }

35.10. zīm.

Summējot trijstūra nevienādības

$$
AO+ON>AN,\quad CO+OM>CM,\quad BO+OK>BK,
$$

iegūstam

$$
AM+BN+CK>AN+CM+BK.
$$

Līdzīgi pierādām, ka

$$
AM+BN+CK>NC+MB+KA.
$$

Tātad

$$
AM+BN+CK>\frac{1}{2}\big((AN+CM+BK)+(NC+MB+KA)\big)=
$$

$$
\frac{1}{2}(AB+BC+CA).
$$


# <lo-sample/> LV.NOL.1985.7.4

Pierādīt, ka

**(A)** $1111$ nav vesela skaitļa kvadrāts,

**(B)** neviens skaitlis, kas sastāv tikai no vieniniekiem un satur vairāk par vienu ciparu, nav vesela skaitļa kvadrāts.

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

**(A)** Skaitlis $1111$, dalot ar $4$, dod atlikumu $3$. Taču naturāla skaitļa kvadrāts, dalot ar $4$, var dot tikai atlikumus $0$ vai $1$.

Tiešām, ja $n=2\cdot k$, tad $n^2=4\cdot k^2$ dalās ar $4$.

Ja $n=2\cdot k+1$, tad $n^2=4\cdot k^2+4\cdot k+1$, dalot ar $4$, dod atlikumā $1$.

**(B)** Skaitlis $\underbrace{11\ldots1}_{n}$, kuram ir vairāk nekā viens cipars, dalot ar $4$, dod atlikumu $3$. Taču naturāla skaitļa kvadrāts, dalot ar $4$, var dot tikai atlikumus $0$ vai $1$.

Tiešām, ja $n=2\cdot k$, tad $n^2=4\cdot k^2$ dalās ar $4$.

Ja $n=2\cdot k+1$, tad $n^2=4\cdot k^2+4\cdot k+1$, dalot ar $4$, dod atlikumā $1$.


# <lo-sample/> LV.NOL.1985.7.5

Katru no dotajiem kubiņiem var nokrāsot baltu vai melnu.

**(A)** Doti $64$ kubiņi. Pierādīt, ka daļu no tiem var nokrāsot baltus, bet daļu -- melnus un izveidot no tiem kubu ar izmēriem $4 \cdot 4 \cdot 4$ tā, ka katram izmantotajam kubiņam tieši $2$ kaimiņi ir tādā pašā krāsā kā viņš. (Divus kubiņus saucam par kaimiņiem, ja tiem ir kopīga skaldne.)

**(B)** Doti $27$ kubiņi. Vai tos var nokrāsot un pēc tam sastādīt no tiem kubu ar izmēriem $3 \cdot 3 \cdot 3$ tā, lai izpildītos tāda pati prasība kā **(A)** variantā?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, var; piemēram, ja kubiņus pa slāņiem izvietojam tā, kā parādīts 35.11. zīmējumā.

![](LV.NOL.1985.7.5A.png){ width=200px }

35.11. zīm.

**(B)** Nē, nevar. Pieņemsim no pretējā, ka to var izdarīt. Aplūkosim vienu baltu kubiņu. Ejam, sākot no tā, pa baltajiem kubiņiem. Tā kā katram kubiņam ir tieši $2$ kaimiņi tādā pašā krāsā kā viņš, tad mēs atgriezīsimies atpakaļ sākotnējā kubiņā. Šajā brīdī paralēli katrai kuba šķautnei esam pavirzījušies vienā virzienā tikpat, cik otrā, tātad esam apstaigājuši pāra skaitu kubiņu. Līdzīgu spriedumu var izdarīt par jebkuru vēl neapstaigāto kubiņu, utt. Tātad visi $27$ kubiņi sadalās galīgā skaitā kontūru, un katrā kontūrā kubiņu ir pāra skaits -- pretruna.


# <lo-sample/> LV.NOL.1985.8.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
x+y=8,\\
x^2+3xy+y^2=79.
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

Ievietojot $x=8-y$ otrajā vienādojumā, iegūstam vienādojumu $y^2-8\cdot y+15=0$. Sistēmas atrisinājumi ir $(3,5),(5,3)$.


# <lo-sample/> LV.NOL.1985.8.2

Aritmētiska progresija sastāv no naturāliem skaitļiem. Tās divu pirmo locekļu summa ir $7$, bet divu pēdējo locekļu summa ir $685$. Noteikt šīs progresijas pirmo locekli un diferenci.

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

Aritmētiskās progresijas pirmie divi locekļi var būt vienādi ar

**(A)** $a_1=1\quad a_2=6,\quad d=5$. Tātad

$a_n+a_{n+1}=1+5\cdot(n-1)+1+5\cdot n=10\cdot n-3=685$. No šejienes $n=68{,}8$, kas nav naturāls skaitlis.

**(B)** $a_1=2,\quad a_2=5,\quad d=3$. Tātad

$a_n+a_{n+1}=2+3\cdot(n-1)+2+3\cdot n=6\cdot n+1=685$. No šejienes $n=114$.

**(C)** $a_1=3,\quad a_2=4,\quad d=1$. Tātad

$a_n+a_{n+1}=3+(n-1)+3+n=2\cdot n+5=685$. No šejienes $n=340$.

Atbilde: Aritmētiskās progresijas pirmais loceklis $a_1=2$, $d=3$, vai $a_1=3$, $d=1$.


# <lo-sample/> LV.NOL.1985.8.3

Caur punktu $A$ riņķa līnijas iekšpusē, kas nav tās centrs, novilktas divas savstarpēji perpendikulāras hordas. Pierādīt, ka to garumu kvadrātu summa nav atkarīga no tā, kurš savstarpēji perpendikulāru hordu pāris tiek aplūkots. (Piezīme: varam pieņemt par zināmu faktu, ka nogrieznis, kas savieno riņķa līnijas centru ar hordas viduspunktu, ir perpendikulārs šai hordai.)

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

Skat. 35.2.zīm.

![](LV.NOL.1985.8.3A.png){ width=250px }

35.2. zīm.

No punkta $O$ velkam perpendikulus $OX$ un $OY$.

No Pitagora teorēmas seko ka,
$$
\begin{aligned}
SQ^2+PR^2&=4(SX^2+PY^2)=\\
&=4(SO^2-OX^2+OP^2-OY^2)=\\
&=8r^2-4(OX^2+OY^2)=\\
&=8r^2-4\cdot OA^2,
\end{aligned}
$$
kas ir fiksēts lielums.


# <lo-sample/> LV.NOL.1985.8.4

Regulāra trijstūra $ABC$ iekšpusē ņemts punkts $M$. Ar $R$, $S$, $T$ apzīmējam trijstūru $AMB$, $BMC$, $CMA$ mediānu krustpunktus. Pierādīt, ka $RST$ ir regulārs trijstūris.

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

Skat.35.3.zīm.

![](LV.NOL.1985.8.4A.png){ width=250px }

35.3. zīm.

Ar $A_1$, $B_1$, $C_1$ apzīmēsim malu viduspunktus. No mediānu krustpunktu īpašībām seko, ka $\overrightarrow{RS}=\overrightarrow{MS}-\overrightarrow{MR}=\frac{2}{3}\left(\overrightarrow{MA_1}-\overrightarrow{MC_1}\right)=\frac{2}{3}\overrightarrow{C_1A_1}=\frac{1}{3}\overrightarrow{AC}$.

Līdzīgi $\overrightarrow{TS}=\frac{1}{3}\overrightarrow{AB}$ un $\overrightarrow{RT}=\frac{1}{3}\overrightarrow{BC}$

Tas nozīmē, ka trijstūris $RST$ ir līdzīgs trijstūrim $CAB$ ar līdzības koeficientu $\frac{1}{3}$, tātad tas ir regulārs.


# <lo-sample/> LV.NOL.1985.8.5

Kvadrātveida tabula sastāv no $3 \cdot 3$ rūtiņām. Katrā rūtiņā ierakstīts skaitlis (ne obligāti vesels) tā, ka katrā rindiņā un katrā kolonnā ierakstīto skaitļu summa ir vesels skaitlis. Pierādīt, ka tabulā ierakstītos skaitļus var aizvietot ar veseliem skaitļiem tā, lai rindiņās un kolonnās ierakstīto skaitļu summas nemainītos.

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

Ierakstīsim tabulas pirmajā rindā tādus veselus skaitļus $a$, $b$, $c$, lai summa būtu prasītais skaitlis. Otrajā rindā ierakstām skaitļus $d$, $e$, $f$ tādus, ka rindiņā ierakstīto skaitļu summa būtu prasītais skaitlis. Skat. 35.4. zīm.

![](LV.NOL.1985.8.5A.png){ width=100px }

35.4. zīm.

Skaitļus $g$ un $h$ izvēlamies tādus, lai pirmās un otrās kolonnas summas būtu prasītās. Zvaigznītes vietā ierakstām skaitli, kurš summā ar $g$ un $h$ dod prasīto summu; tad arī summa trešajā kolonnā būs prasītais.


# <lo-sample/> LV.NOL.1985.9.1

Kuba $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir paralēlas; $ABCD$ ir kuba skaldne. Konstruēt zīmējumā kuba šķēlumu ar plakni, kas iet caur šķautņu $AD$ un $CC_1$ viduspunktiem un skaldnes $AA_1B_1B$ centru.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 35.5. zīm.

![](LV.NOL.1985.9.1A.png){ width=350px }

35.5. zīm.

Apzīmēsim šķēlējplakni ar $\alpha$, bet plakni, kas iet caur $AA_1$, $BB_1$, $CC_1$, $DD_1$ viduspunktiem -- ar $\beta$. Tā kā $\beta \parallel ABCD$, tad $\alpha$ šķēluma līnijas ar $\beta$ un $ABCD$ ir paralēlas. Bet $\alpha$ šķēluma līnija ar $\beta$ ir taisne $ON$. Tātad taisne $t$, kas vilkta caur $M$ paralēli $ON$, ir $\alpha$ šķēluma līnija ar $ABCD$. Tālākā konstrukcijas gaita:

$$
\begin{aligned}
K &= t \cap CD,\\
L &= t \cap BC,\\
S &= LN \cap BB_1,\\
T &= SO \cap AA_1.
\end{aligned}
$$

Meklējamais šķēlums ir $MKNST$.


# <lo-sample/> LV.NOL.1985.9.2

Atrisināt nevienādību
$$
\frac{(x+1)(x-3)^3\sqrt{5-x}}{x^2-5x+6}\geq 0.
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

Nevienādību pārveidojam formā

$$
\frac{(x+1)(x-3)^3\sqrt{5-x}}{(x-2)(x-3)} \ge 0.
$$

Ievērosim, ka $x \le 5$, $x \ne 2$ un $x \ne 3$. Tālāk nevienādību pārveidojam šādi:

$$
\frac{(x+1)(x-3)^2}{x-2} \ge 0.
$$

Risinot ar intervālu metodi un ievērojot iepriekšējās nevienādības, iegūstam:

$$
x \in (-\infty,-1] \cup (2,3) \cup (3,5].
$$


# <lo-sample/> LV.NOL.1985.9.3

Plaknē bija uzzīmēts paralēlskaldņa attēls paralēlajā projekcijā (skat. 35.1. zīm.).

![](LV.NOL.1985.9.3.png){ width=250px }

35.1. zīm.

Pēc tam nodzēsa visu zīmējumu, atstājot tikai punktus $P$, $R$, $Q_1$, $S_1$. Kā atjaunot visu attēlu?

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 35.6. zīm.

![](LV.NOL.1985.9.3A.png){ width=250px }

35.6. zīm.

Atradīsim skaldņu $PQRS$ un $P_1Q_1R_1S_1$ centrus $O$ un $O_1$ kā nogriežņu $PR$ un $Q_1S_1$ viduspunktus. Tālāk konstruējam $PP_1$, kas vienāds un paralēls nogrieznim $OO_1$, un līdzīgi velkot nogriežņus $SS_1$, $RR_1$, $QQ_1$, iegūstam visa paralēlskaldņa virsotnes.


# <lo-sample/> LV.NOL.1985.9.4

Atrisināt naturālos skaitļos vienādojumus

**(A)** $2^x-1=y^2$,

**(B)** $2^x-1=y^3$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindAll
* _questionType:B: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja $x=1$, tad $y=1$;

ja $x>1$, tad $2^x-1 \equiv 3 \pmod{4}$, un šāds skaitlis nevar būt naturāla skaitļa kvadrāts.

**(B)** Pārveidojam doto vienādību formā $2^x=(y+1)(y^2-y+1)$; tātad katrs reizinātājs ir divnieka pakāpe:

$$
\begin{cases}
y+1=2^t,\\
y^2-y+1=2^u.
\end{cases}
$$

Taču $y^2-y+1$ vienmēr ir nepāra skaitlis, un tas nevar būt vienāds ar divnieka pakāpi; izņēmuma gadījumā, kad $u=0$, $y=1$, iegūstam atrisinājumu $x=1$, $y=1$.


# <lo-sample/> LV.NOL.1985.9.5

Kādu vislielāko un kādu vismazāko vērtību var iegūt, ievietojot iekavas izteiksmē $1:2:3:4:5:6:7:8:9$?

Pamatojiet savu atbildi.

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

Mazākā iespējamā vērtība tiks iegūta, ja visi skaitļi, kas lielāki par $1$, atradīsies daļas saucējā; tas ir iespējams:

$$
(\ldots(((1:2):3):4)\ldots):9=\frac{1}{2\cdot 3\cdot 4\cdot \ldots \cdot 9}.
$$

Ievērosim, ka skaitlis $2$ vienmēr atradīsies daļas saucējā; bet pārējos skaitļus ir iespējams novietot daļas skaitītājā -- tā arī būs maksimālā daļas vērtība:

$$
1:(\ldots(((2:3):4):5)\ldots:9)=\frac{1\cdot 3\cdot 4\cdot 5\cdot \ldots \cdot 9}{2}.
$$


# <lo-sample/> LV.NOL.1985.10.1

Dots, ka $\alpha$ ir pirmā kvadranta leņķis. Pierādīt vienādību
$$
\operatorname{tg}(\alpha-45^{\circ})=\frac{\sin\alpha-\cos\alpha}{\sin\alpha+\cos\alpha}.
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

Izpildot identiskus pārveidojumus, iegūstam

$$
\operatorname{tg}(\alpha-45^{\circ})=\frac{\operatorname{tg}\alpha-\operatorname{tg}45^{\circ}}{1+\operatorname{tg}\alpha\cdot \operatorname{tg}45^{\circ}}=\frac{\operatorname{tg}\alpha-1}{1+\operatorname{tg}\alpha}=
$$

$$
\frac{\frac{\sin\alpha}{\cos\alpha}-1}{1+\frac{\sin\alpha}{\cos\alpha}}=\frac{\sin\alpha-\cos\alpha}{\sin\alpha+\cos\alpha}.
$$


# <lo-sample/> LV.NOL.1985.10.2

Telpā dotas divas šķērsas taisnes $t$ un $s$. Uz taisnes $t$ atzīmēti divi punkti $A$ un $B$, kuru attālumi līdz $s$ ir vienādi savā starpā.

Pierādīt, ka punkti $A$ un $B$ ir simetriski novietoti attiecībā pret taišņu $t$ un $s$ kopīgo perpendikulu.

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

Novelkam caur $t$ un $s$ paralēlas plaknes $\alpha$ un $\beta$; ar $OO_1$ apzīmējam $t$ un $s$ kopīgā perpendikula galapunktus, ar $A_1$ un $B_1$ -- punktu $A$ un $B$ ortogonālās projekcijas plaknē $\beta$, ar $A_2$ un $B_2$ -- punktu $A$ un $B$ ortogonālās projekcijas uz taisnes $s$.

Pēc triju perpendikulu teorēmas $A_1A_2\perp s$ un $B_1B_2\perp s$. Taisnleņķa trijstūros $AA_1A_2$ un $BB_1B_2$ ir vienādas hipotenūzas $AA_2$ un $BB_2$, kā arī katetes $AA_1$ un $BB_1$; tāpēc arī $A_1A_2=B_1B_2$. Tāpēc taisnleņķa trijstūri $O_1A_2A_1$ un $O_1B_2B_1$ ir kongruenti (pēc katetes un šaurā leņķa). Tāpēc $O_1A_1=O_1B_1$, bet tad arī $OA=OB$.


# <lo-sample/> LV.NOL.1985.10.3

Punkts $M$ ir punkts uz parabolas -- funkcijas $y=x^2$ grafika. $N$ ir punkts uz taisnes -- funkcijas $y=x-4$ grafika. Atrast $MN$ mazāko iespējamo vērtību.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Skat. 35.7. zīm.

![](LV.NOL.1985.10.3A.png){ width=200px }

35.7. zīm.

Atradīsim pieskari parabolai, kas paralēla taisnei $y=x-4$. Tad attālums starp pieskaršanās punktu $M$ un tā projekciju $N$ uz taisnes $y=x-4$ būs meklētais mazākais attālums.

Lai atrastu punktu $M$, jāatrod punkts, kurā funkcijas atvasinājums ir $1$.

$$
\left(x^2\right)'=2x=1 \quad \Rightarrow \quad x=\frac{1}{2},\ y=\frac{1}{4}.
$$

Rakstām taisnes vienādojumu, kas iet caur punktu $M$ perpendikulāri taisnei $y=x-4$:

$$
y-\frac{1}{4}=-\left(x-\frac{1}{2}\right) \quad \Rightarrow \quad y+x-\frac{3}{4}=0.
$$

Lai atrastu punkta $N$ koordinātes risinām sistēmu

$$
\begin{cases}
y+x-\frac{3}{4}=0,\\
y=x-4
\end{cases}
\quad \Rightarrow \quad x=2\frac{3}{8},\ y=-1\frac{5}{8}.
$$

Tālāk atrodam attālumu starp punktiem $M$ un $N$:

$$
MN=\sqrt{\left(\frac{1}{2}-2\frac{3}{8}\right)^2+\left(\frac{1}{4}+1\frac{5}{8}\right)^2}=\frac{15}{8}\sqrt{2}.
$$


# <lo-sample/> LV.NOL.1985.10.4

Katra no regulāra $11$-stūra virsotnēm nokrāsota vai nu baltā, vai melnā krāsā. Pierādīt, ka var atrast trīs vienādā krāsā nokrāsotus punktus, kas atrodas vienādsānu trijstūra virsotnēs.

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

Pieņemsim, ka vienkrāsains vienādsānu trijstūris neveidojas. Tā kā virsotņu skaits ir nepāra skaitlis, tad atradīsies divas sekojošās virsotnes, kas nokrāsotas vienā krāsā (teiksim melnā); apzīmēsim tās ar $A_1$ un $A_2$. Tad virsotnēm $A_{11}$ un $A_3$ jābūt baltām; pretējā gadījumā veidojas vienkrāsaini trijstūri $A_1A_2A_3$ vai $A_1A_2A_{11}$. Taču neatkarīgi no tā, kādā krāsā būs nokrāsots punkts $A_7$, viens no trijstūriem $A_1A_2A_7$ vai $A_{11}A_3A_7$ būs vienkrāsains.


# <lo-sample/> LV.NOL.1985.10.5

Sešciparu naturāla skaitļa $N$ pirmais cipars ir $7$, piektais cipars ir $2$; sestais cipars ir nepāra. Dalot skaitli $N$ ar $3, 4, 7, 9, 11, 13$, iegūst vienādus atlikumus. Atrast $N$.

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

Tas ir skaitlis $720721$.


# <lo-sample/> LV.NOL.1985.11.1

Trijstūrī $ABC$ dots, ka $\angle ABC=30^{\circ}$. Caur punktu $A$ novilkta taisne $t$, kas sadala trijstūri $ABC$ divos vienādsānu trijstūros. Atrast $\angle BAC$ un $\angle BCA$.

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

Skat. 35.8. zīm.

![](LV.NOL.1985.11.1A.png){ width=250px }

35.8. zīm.

Tā kā trijstūris $ABD$ ir vienādsānu, tad

$$
\angle BDA=180^{\circ}-(\angle DAB+\angle DBA)=180^{\circ}-(30^{\circ}+30^{\circ})=120^{\circ}.
$$

Tas nozīmē, ka $\angle ADC=60^{\circ}$. Vienādsānu trijstūrī $ADC$ viens no leņķiem ir $60^{\circ}$; tātad tas ir regulārs. No šejienes seko, ka $\angle BCA=60^{\circ}$ un $\angle BAC=90^{\circ}$.


# <lo-sample/> LV.NOL.1985.11.2

Izliektam daudzskaldnim ir $n$ skaldnes, un tās visas ir trijstūri. Kāda var būt $n$ vērtība?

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

Viegli pierādīt, ka $n$ jābūt pāra skaitlim; tiešām, ja daudzskaldnim ir $s$ šķautņu, tad jāizpildās vienādībai $3\cdot n=2\cdot s$. No šejienes seko, ka $n$ ir pāra skaitlis.

Skaidrs, ka $n\ge 4$. Piemēru ar $n=4$ dod trijstūra piramīda.

Ja $n=2\cdot k$, $k\ge 3$, tad ar pamatiem savienojam divas regulāras $k$-stūru piramīdas, un izveidosies $n$-skaldnis, kam visas skaldnes ir trijstūri.

Atbilde: $n$ -- jebkurš pāra skaitlis, kas lielāks par $2$.


# <lo-sample/> LV.NOL.1985.11.3

Pierādīt, ka izteiksmes $\sin 3x\cdot \sin^3 x+\cos 3x\cdot \cos^3 x-\cos^3 2x$ nav atkarīga no mainīgā $x$ lieluma.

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

Izpildot identiskus pārveidojumus, var pārbaudīt, ka šīs izteiksmes vērtība ir vienāda ar $0$.


# <lo-sample/> LV.NOL.1985.11.4

Dots, ka $f(x)=x^2+px+q$ ($p$ un $q$ -- konstanti skaitļi).

Dots, ka vienādojumam $x^2+px+q=0$ ir saknes $x_1$ un $x_2$, pie tam $x_1<x_2$. Pierādīt, ka

$$\int_{x_1}^{x_2} f(x)\cdot dx=\frac{1}{6}\cdot (x_1-x_2)^3.$$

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

Ievērosim, ka $f(x)=(x-x_1)\cdot(x-x_2)=x^2-x\cdot(x_1+x_2)+x_1\cdot x_2$. Tāpēc

$$
\int_{x_1}^{x_2} f(x)\,dx
=
\int_{x_1}^{x_2} x^2\,dx
-
(x_1+x_2)\int_{x_1}^{x_2} x\,dx
+
x_1\cdot x_2\int_{x_1}^{x_2} dx
=
$$

$$
\left.\frac{x^3}{3}\right|_{x_1}^{x_2}
-
(x_1+x_2)\left.\frac{x^2}{2}\right|_{x_1}^{x_2}
+
\left.x_1\cdot x_2\cdot x\right|_{x_1}^{x_2}
=
$$

$$
\frac{x_2^3-x_1^3}{3}
-
(x_1+x_2)\frac{x_2^2-x_1^2}{2}
+
x_1\cdot x_2\cdot(x_2-x_1)
=
$$

$$
\frac{1}{6}(x_1-x_2)^3.
$$


# <lo-sample/> LV.NOL.1985.11.5

Pierādīt, ka naturālu skaitli, kas lielāks par $11$, var izteikt kā divu saliktu naturālu skaitļu summu.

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

Ar matemātisko indukciju pierādīsim, ka jebkuru naturālu skaitli, kas lielāks par $11$, var izteikt formā $n=2\cdot a+3\cdot b$, kur $a$ un $b$ -- naturāli skaitļi, kas lielāki par $1$.

Protams, ka skaitļi $2\cdot a$ un $3\cdot b$ ir salikti.

Indukcijas bāze: $12=2\cdot 3+3\cdot 2$, $13=2\cdot 2+3\cdot 3$.

Induktīvā pāreja: $n\to n+2$.

Ja $n=2\cdot a+3\cdot b$, tad $n+2=2(a+1)+3\cdot b$.
