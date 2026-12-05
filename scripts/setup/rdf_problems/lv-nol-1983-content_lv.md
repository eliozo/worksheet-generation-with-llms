# <lo-sample/> LV.NOL.1983.4.1

Ievietot dotajā izteiksmē iekavas, lai iegūtu pareizu vienādību:

$$1+2\cdot 3+4-5\cdot 6+7=78.$$

(Pietiek parādīt vienu veidu, kā to izdarīt.)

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

Piemēram, tā:

$$(1+2)\cdot(3+4-5)\cdot(6+7)=78.$$


# <lo-sample/> LV.NOL.1983.4.2

Vai naturāla skaitļa ciparu reizinājums var būt $4620$?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

$4620=2\cdot2\cdot3\cdot5\cdot7\cdot11$. Tā kā $11$ tālāk reizinātājos nesadalās, tad tāds naturāls skaitlis nav iespējams, jo vienam no šī skaitļa cipariem būtu jābūt skaitļa $11$ daudzkārtnim, bet tas nevar būt.


# <lo-sample/> LV.NOL.1983.4.3

**(A)** Uzrakstīt rindā citu aiz cita divus vieniniekus, divus divniekus un divus trijniekus tā, lai starp abiem vieniniekiem būtu uzrakstīts tieši viens cits cipars, starp abiem divniekiem – tieši divi citi cipari, starp abiem trijniekiem – tieši trīs citi cipari.

(Pietiek parādīt vienu veidu, kā to izdarīt.)

**(B)** Uzrakstīt rindā citu aiz cita divus vieniniekus, divus divniekus, divus trijniekus un divus četriniekus tā, lai starp abiem vieniniekiem būtu uzrakstīts tieši viens cits cipars, starp abiem divniekiem – tieši divi citi cipari, starp abiem trijniekiem – tieši trīs citi cipari, starp abiem četriniekiem – tieši četri citi cipari.

(Pietiek parādīt vienu veidu, kā to izdarīt.)

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** To var izdarīt, piemēram, šādi:

$$3,\ 1,\ 2,\ 1,\ 3,\ 2.$$

**(B)** To var izdarīt, piemēram, šādi:

$$2,\ 3,\ 4,\ 2,\ 1,\ 3,\ 1,\ 4.$$


# <lo-sample/> LV.NOL.1983.4.4

Kvadrāta laukums ir $100\ cm^2$.

**(A)** Vai var šajā kvadrātā nokrāsot $90\ cm^2$ zaļā krāsā, $80\ cm^2$ -- zilā krāsā, $70\ cm^2$ -- sarkanā krāsā un $60\ cm^2$ melnā krāsā tā, lai neviens kvadrāta punkts nebūtu nokrāsots visās četrās krāsās?

**(B)** Vai var šajā kvadrātā nokrāsot $91\ cm^2$ zaļā krāsā, $81\ cm^2$ -- zilā krāsā, $71\ cm^2$ -- sarkanā krāsā un $61\ cm^2$ melnā krāsā tā, lai neviens kvadrāta punkts nebūtu nokrāsots visās četrās krāsās?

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

**(A)** Jā, var, sadalām kvadrātu četrās daļās ar šādiem laukumiem:

daļa $A$ -- $10\ \mathrm{cm}^2$,

daļa $B$ -- $20\ \mathrm{cm}^2$,

daļa $C$ -- $30\ \mathrm{cm}^2$,

daļa $D$ -- $40\ \mathrm{cm}^2$.

Uzdevuma prasības apmierina šāds krāsojums:

zaļā krāsa -- daļas $B,\ C,\ D$,

zilā krāsa -- daļas $A,\ C,\ D$,

sarkanā krāsa -- daļas $A,\ B,\ D$,

melnā krāsa -- daļas $A,\ B,\ C$.

**(B)** Nē, nevar. Pieņemsim pretējo, ka tas ir izdarīts. Tad zaļā krāsā <u>nav</u> nokrāsoti $9\ \mathrm{cm}^2$, zilā krāsā <u>nav</u> nokrāsoti $19\ \mathrm{cm}^2$, sarkanā krāsā <u>nav</u> nokrāsoti $29\ \mathrm{cm}^2$, melnā krāsā <u>nav</u> nokrāsoti $39\ \mathrm{cm}^2$.

Tātad punkti, kas nav nokrāsoti kaut vai vienā krāsā aizņem ne lielāku laukumu kā

$$9+19+29+39=96\ \mathrm{cm}^2.$$

Tāpēc vismaz $4\ \mathrm{cm}^2$ nokrāsoti visās četrās krāsās.


# <lo-sample/> LV.NOL.1983.4.5

Sauksim divas rūtiņas par blakus rūtiņām, ja tām ir kopīga mala vai kopīga virsotne. Nokrāsot burtnīcas lapā galīgu skaitu rūtiņu melnā krāsā tā, lai katrai melnai rūtiņai būtu vismaz četras melnas blakus rūtiņas. (Pietiek parādīt vienu veidu, kā to izdarīt.)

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

To var izdarīt, piemēram, tā, kā parādīts 33.6. zīm.

![](LV.NOL.1983.4.5A.png){ width=150px }
33.6. zīm


# <lo-sample/> LV.NOL.1983.5.1

Atrast naturālu skaitli, kura ciparu summa dalās ar $27$, bet pats ar $27$ nedalās.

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

Piemēram, tāds ir skaitlis $9981$.


# <lo-sample/> LV.NOL.1983.5.2

Jānim ir $44$ rieksti un $10$ kabatas. Vai viņš var izvietot riekstus kabatās tā, lai katrā kabatā būtu vismaz viens rieksts un nekādās divās kabatās nebūtu vienāds riekstu skaits?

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

Nē, nevar. Pieņemsim, ka mazākais riekstu skaits vienā kabatā ir $a_1$, otrs mazākais riekstu skaits vienā kabatā -- $a_2$, $\ldots$, lielākais riekstu skaits vienā kabatā -- $a_{10}$. Tad $a_1\geq 1$, $a_2\geq 2,\ldots, a_{10}\geq 10$. Tātad

$$a_1+a_2+\cdots+a_{10}\geq 1+2+\cdots+10=45,$$

bet Jānim ir tikai $44$ rieksti.


# <lo-sample/> LV.NOL.1983.5.3

Kvadrāts sadalīts $36$ rūtiņās ar malas garumu $1$, dažas no tām nokrāsotas melnas (skat. 33.1. zīm.).

![](LV.NOL.1983.5.3.png){ width=100px }

33.1. zīm.

Kā novilkt taisni, kas dala uz pusēm gan nokrāsoto, gan nenokrāsoto laukumu?

Pietiek parādīt, kā novilkt vienu šādu taisni.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

![](LV.NOL.1983.5.3A.png){ width=100px }
33.7. zīm.

Taisne, kas iet caur kvadrāta centru, dala kvadrāta laukumu uz pusēm. Tāpēc 33.7. zīm. novilktā taisne dala uz pusēm gan visa kvadrāta laukumu, gan arī melnā kvadrāta laukumu; tāpēc tā dala uz pusēm arī nenokrāsoto laukumu.


# <lo-sample/> LV.NOL.1983.5.4

Pa apli ierakstīti $7$ skaitļi (skatīt 33.2. zīm.)

![](LV.NOL.1983.5.4.png){ width=200px }

33.2. zīm.

Zināms, ka katru triju pēc kārtas ierakstītu skaitļu summa ir $0$. Pierādīt, ka visi ierakstītie skaitļi ir nulles.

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

Apzīmēsim visu uzrakstīto skaitļu summu ar $S$. Tad

$$S=a+(b+c+d)+(e+f+g)=a+0+0.$$

Līdzīgi pierāda, ka $S=a=b=c=d=e=f=g$. No šejienes

$$0=a+b+c=3a\quad\Rightarrow\quad a=0.$$

Protams arī pārējie skaitļi ir vienādi ar $0$.


# <lo-sample/> LV.NOL.1983.5.5

Sešstūrim, kas parādīts 33.3. zīm., visas $6$ malas izvietotas uz $5$ taisnēm.

![](LV.NOL.1983.5.5.png){ width=150px }

33.3. zīm.

**(A)** Uzzīmēt divpadsmitstūri, kura visas $12$ malas novietotas uz $6$ taisnēm.

**(B)** Vai daudzstūrim, kuram ir vairāk nekā $12$ malas, visas malas var būt novietotas uz $6$ taisnēm?

Katrā daudzstūra virsotnē sanāk kopā tikai divas malas.

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructExample
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Skat. 33.8. zīm.

![](LV.NOL.1983.5.5A.png){ width=200px }

33.8. zīm

**(B)** Katru taisni krusto ne vairāk kā $5$ citas taisnes; tātad uz tās veidojas ne vairāk kā $4$ nogriežņi. Ne vairāk kā divi no tiem var būt viena un tā paša daudzstūra malas (jo daudzstūra malām nevar būt kopīgu punktu); tāpēc daudzstūra malu skaits nepārsniedz $2 \cdot 6 = 12$.


# <lo-sample/> LV.NOL.1983.6.1

Ķieģelim visas skaldnes ir taisnstūri. Tā visu šķautņu garumu summa ir $120$ cm. Pierādīt, ka $|AB|+|AC|+|AD|<60$ cm. (skat. 33.4. zīm.)

![](LV.NOL.1983.6.1.png){ width=200px }

33.4. zīm.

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

Apzīmēsim šķautņu garumus ar $x$, $y$, $z$, kā parādīts 33.9. zīmējumā.

![](LV.NOL.1983.6.1A.png){ width=200px }

33.9. zīm.

Tad $4x + 4y + 4z = 120 \ \Rightarrow \ x + y + z = 30$.

No trijstūra nevienādības iegūstam:
$$
AB + AC + AD < (y + z) + (x + z) + (x + y) = 2 \cdot (x + y + z) = 60,
$$
kas arī bija jāpierāda.


# <lo-sample/> LV.NOL.1983.6.2

Kurš no diviem skaitļiem lielāks: $5^{100}+6^{100}$ vai $7^{100}$?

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

Ievērosim, ka $5^3 + 6^3 = 125 + 216 = 341 < 343 = 7^3$.

Tālāk iegūstam
$$
\begin{aligned}
5^{100} + 6^{100} &= 5^{97} \cdot 5^3 + 6^{97} \cdot 6^3 < 7^{97} \cdot 5^3 + 7^{97} \cdot 6^3 = \\
&= 7^{97}(5^3 + 6^3) < 7^{97} \cdot 7^3 = 7^{100}.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1983.6.3

Ekskursijā piedalījās $15$ skolēni. Visiem kopā līdzi bija ne mazāk kā $122$ rubļi. Turklāt sīknauda bija tikai diviem skolēniem; visiem pārējiem bija tikai papīra nauda. Pierādīt, ka vismaz vienam skolēnam līdzi bija ne mazāk kā $9$ rubļi.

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

Pieņemsim pretējo, ka katram skolēnam līdzi bija mazāk par $9$ rubļiem. Tad tiem $13$ skolēniem, kam bija tikai papīra nauda, katram bija ne vairāk par $8$ rubļiem (papīra nauda sākas no viena rubļa), bet abiem pārējiem katram ne vairāk par $8$ rubļiem un $99$ kapeikām. Tāpēc kopējā naudas summa nebūtu lielāka par

$13\cdot 8+2\cdot 8{,}99=121{,}98$ rbl. Pretruna.


# <lo-sample/> LV.NOL.1983.6.4

Pierādīt, ka eksistē $40$-ciparu skaitlis, kas dalās ar $7$ un kura cipari ir $38$ vieninieki un divas nulles.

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

Ievērosim, ka $111111$ dalās ar $7$ un arī $1001$ dalās ar $7$. Tāpēc ar $7$ dalās arī skaitlis $\underbrace{111\ldots111}_{6\cdot 6\ \text{reizes}}001$.


# <lo-sample/> LV.NOL.1983.6.5

No sākuma uz papīra lapas uzrakstīts skaitlis $16$. Ja uz lapas uzrakstīts skaitlis $x$, tad uz tās atļauts uzrakstīt arī skaitli $x^2$, ja uz lapas uzrakstīti skaitļi $x$ un $y$, tad uz tās atļauts uzrakstīt arī skaitli $|x-y|+1$.

Vai var panākt, lai uz lapas būtu uzrakstīts skaitlis $1983$ (un varbūt vēl kādi citi skaitļi)?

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

Dotais skaitlis $16$ dod atlikumu $1$, dalot ar $3$. Viegli pārbaudīt, ka:

a) ja $x$ dod atlikumu $1$, dalot ar $3$, tad arī $x^2$ dod atlikumu $1$, dalot ar $3$,

b) ja $x$ un $y$ dod atlikumus $1$, dalot ar $3$, tad arī skaitlis $|x-y|+1$ dod atlikumu $1$, dalot ar $3$.

Tas nozīmē, ka uz lapas var iegūt tikai skaitļus, kas dod atlikumu $1$, dalot ar $3$. Tā kā $1983$ dalās ar $3$ bez atlikuma, tad to iegūt uz lapas norādītajā veidā nevar.


# <lo-sample/> LV.NOL.1983.7.1

Dots, ka $a$ un $b$ – veseli pozitīvi skaitļi. Apskatām daļu $\frac{a}{b}$. Jānis pieskaitīja tās saucējam un skaitītājam vienu un to pašu veselu pozitīvu skaitli $x$ un ieguva daļu, kas lielāka par sākotnējo. Juris pieskaitīja daļas $\frac{a}{b}$ saucējam un skaitītājam vienu un to pašu veselu pozitīvu skaitli $y$ un ieguva daļu, kas mazāka par sākotnējo. Pierādīt, ka vismaz viens no zēniem aprēķinos kļūdījās.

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

Aplūkosim starpības

$$
\frac{a+x}{b+x}-\frac{a}{b}=\frac{x(b-a)}{b(b+x)}
\quad\text{un}\quad
\frac{a+y}{b+y}-\frac{a}{b}=\frac{y(b-a)}{b(b+y)}.
$$

Tā kā $a,b,x,y$ ir pozitīvi skaitļi, tad abas starpības ir vai nu vienlaicīgi pozitīvas, negatīvas, vai nulles (atkarībā no skaitļu $a$ un $b$ starpības). Tas nozīmē, ka viens no zēniem aprēķinos kļūdījās.


# <lo-sample/> LV.NOL.1983.7.2

Dots, ka $a^2-a-1=0$ un $b^2-b-1=0$.  
Pierādīt, ka $a^3+b^3=2(a+b+1)$.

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

Pēc dotā $a^2=a+1$ un $b^2=b+1$; tāpēc $a^2+b^2=(a+b)+2$.

Pareizinot dotās vienādības attiecīgi ar $a$ un $b$, iegūstam

$a^3=a^2+a$ un $b^3=b^2+b$; tāpēc

$$
a^3+b^3=(a^2+b^2)+(a+b)=(a+b)+2+(a+b)=2(a+b+1).
$$


# <lo-sample/> LV.NOL.1983.7.3

Izliektā piecstūrī visu malu garumi ir $1\,\mathrm{cm}$. Pierādīt, ka piecstūra laukums mazāks par $2\,\mathrm{cm}^2$.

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

![](LV.NOL.1983.7.3A.png){ width=250px }

33.10. zīm.

Skat. 33.10. zīm.

Tā kā $AB=BC=1$, tad $S_{ABC}\le \frac{1}{2}\cdot AB\cdot BC=\frac{1}{2}$, līdzīgi $S_{AED}\le \frac{1}{2}$.

No trijstūru nevienādības $AC<AB+BC=2$. Tātad $S_{ACD}\le \frac{1}{2}\cdot AC\cdot CD<\frac{1}{2}\cdot 2\cdot 1=1$.

Tāpēc $S_{ABCDE}=S_{ABC}+S_{ACD}+S_{ADE}<\frac{1}{2}+1+\frac{1}{2}=2$.


# <lo-sample/> LV.NOL.1983.7.4

**(A)** Pierādīt, ka izliektā piecstūrī katra diagonāle īsāka par visu pārējo diagonāļu garumu summu.

**(B)** Vai var apgalvot, ka katrā izliektā piecstūrī katra diagonāle īsāka par $\frac{9}{10}$ no visu pārējo diagonāļu garumu summas?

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

![](LV.NOL.1983.7.4A.png){ width=200px }

33.11. zīm.

Aplūkosim piecstūri $ABCDE$ (skat. 33.11. zīm.).

**(A)** Izmantojot trijstūra nevienādību, iegūstam:

$$
AC=AM+MN+NC<(AK+KM)+(MB+BN)+(NL+LC)=
$$

$$
AK+(KM+MB)+(BN+NL)+LC<AD+BE+BD+CE.
$$

**(B)** Nē, nevar apgalvot. Aplūkosim piecstūri, kura diagonāles $AD$ un $AC$ ir “ļoti garas” (piemēram, $100$ cm), bet pārējās diagonāles – “ļoti īsas” (piemēram, īsākas par $1$ cm). Viegli pārbaudīt, ka šajā gadījumā prasītā nevienādība neizpildās diagonālei $AD$.


# <lo-sample/> LV.NOL.1983.7.5

Pa apļa šoseju no dažādiem punktiem $A$, $B$ un $C$ vienlaicīgi vienā virzienā sāk braukt trīs automašīnas.

![](LV.NOL.1983.7.5.png){ width=150px }

33.5. zīm.

Pēc stundas visas automašīnas vienlaicīgi apstājās tajā punktā, no kura sāka kustību. Šīs stundas laikā notika vairākas apdzīšanas (varbūt automašīnas pat neveica vienādu apļu skaitu), bet “divkāršu” apdzīšanu nebija, t.i. nevienu brīdi visas trīs automašīnas neatradās blakus.

Pierādīt, ka kopējais apdzīšanu skaits bija pāra skaitlis.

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

Viegli pārbaudīt, ka, ja mašīnas $x,y,z$ pirms apdzīšanas šādā kārtībā novietotas pulksteņa rādītāja virzienā, tad pēc apdzīšanas tās šādā kārtībā novietotas pretēji pulksteņa rādītāja kustības virzienam, un otrādi. Tā kā beigu izvietojums ir tāds pats, kā sākotnējais, tad “orientācija” mainījusies pāra skaitu reižu; tāpēc noticis pāra skaits apdzīšanu.


# <lo-sample/> LV.NOL.1983.8.1

Sakārtot pēc lieluma skaitļus
$$\sqrt{2},\sqrt[3]{3},\sqrt[4]{4},\sqrt[5]{5}.$$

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

Acīmredzot $\sqrt{2}=\sqrt[4]{4}$. Nevienādība $\sqrt[5]{5}<\sqrt{2}$ seko no šādiem pārveidojumiem:

$$
\sqrt[5]{5}<\sqrt{2}\quad \Longleftrightarrow \quad
\left(\sqrt[5]{5}\right)^{10}<\left(\sqrt{2}\right)^{10}\quad \Longleftrightarrow \quad
5^2<2^5\quad \Longleftrightarrow \quad 25<32.
$$

Līdzīgi iegūstam

$$
\sqrt{2}<\sqrt[3]{3}\quad \Longleftrightarrow \quad
\left(\sqrt{2}\right)^6<\left(\sqrt[3]{3}\right)^6\quad \Longleftrightarrow \quad
2^3<3^2\quad \Longleftrightarrow \quad 8<9.
$$

Tātad $\sqrt[5]{5}<\sqrt{2}=\sqrt[4]{4}<\sqrt[3]{3}$.


# <lo-sample/> LV.NOL.1983.8.2

Trīs no aritmētiskās progresijas locekļiem ir $41$, $113$, $193$. Atrast lielāko iespējamo diferences vērtību, ja zināms, ka tā ir vesels skaitlis.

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

Aritmētiskās progresijas locekļu starpības ir tās diferences $d$ daudzkārtņi. Tātad $113-41=72$ un $193-113=80$ dalās ar $d$. Tātad arī $80-72=8$ dalās ar $d$. Tas nozīmē, ka $d\le 8$. Vērtība $d=8$ ir iespējama; aritmētiskā progresija $a_k=8k+1$ ar diferenci $8$ satur visus norādītos skaitļus.


# <lo-sample/> LV.NOL.1983.8.3

$ABCD$ -- taisnstūris, $P$ -- punkts tā iekšpusē. Pierādīt, ka
$$PA^2+PC^2=PB^2+PD^2.$$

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

Caur punktu $P$ novelkam taisni $KL$ paralēli $AB$ un taisni $MN$ paralēli $BC$ (skat. 33.2. zīm.).

![](LV.NOL.1983.8.3A.png){ width=250px }

33.2. zīm.

Taisnstūris sadalās četros taisnstūros. No Pitagora teorēmas seko vienādības

$$
AP^2+CP^2=(PK^2+AK^2)+(PL^2+LC^2)=
$$

$$
(PK^2+PM^2)+(PL^2+PN^2)=
$$

$$
(PK^2+PN^2)+(PL^2+PM^2)=DP^2+BP^2.
$$


# <lo-sample/> LV.NOL.1983.8.4

Dots trijstūris $ABC$. No viena punkta $O$ atliekam vektorus $\overline{OK}=\overline{AB}$, $\overline{OM}=\overline{BC}$, $\overline{ON}=\overline{CA}$.

Pierādīt, ka trijstūra $KMN$ laukums ir $3$ reizes lielāks par trijstūra $ABC$ laukumu.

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

Atliekam vektoru $\overrightarrow{BB_1}=\overrightarrow{AB}$ (skat. 33.3. zīm.).

![](LV.NOL.1983.8.4A.png){ width=500px }

33.3. zīm.

Tad trijstūri $CBB_1$ un $MOK$ ir vienādi (pēc divām malām un leņķa starp tām). Bet trijstūru $ABC$ un $CBB_1$ laukumi ir vienādi, jo tiem ir vienādi pamati un kopīgs augstums. Tātad trijstūru $MOK$ un $ABC$ laukumi ir vienādi. Līdzīgi pierāda, ka $S_{MON}=S_{NOK}=S_{ABC}$. No šejienes seko, ka trijstūra $KMN$ laukums ir $3$ reizes lielāks par trijstūra $ABC$ laukumu.


# <lo-sample/> LV.NOL.1983.8.5

Plaknē dota slēgta lauzta līnija. Tās visi posmi ir vienāda garuma, un ik divi blakus posmi ir savstarpēji perpendikulāri.

Vai šādai līnijai var būt tieši

**(A)** $7$ posmi,

**(B)** $1983$ posmi,

**(C)** $1982$ posmi.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Nevar. Apiesim slēgto lauzto līniju sākot ar kādu tās virsotni $A$ un atgriezīsimies atpakaļ. Katrā solī apgaitas virziens mainās no vertikālā uz horizontālo, un otrādi. Tā kā izejas un ieejas virzieni arī ir pretēji, lai tas būtu iespējams, posmu skaitam jābūt pāra skaitlim. Tātad līnijai nevar būt $7$ posmi.

**(B)** Nevar. Tas pats spriedums rāda, ka līnijai nevar būt $1983$ posmi.

**(C)** Nevar. Horizontālā virzienā mēs virzāmies pa labi vai pa kreisi. Lai atgrieztos sākuma punktā jāizdara tikpat soļus pa labi cik pa kreisi. Tātad soļu skaits horizontālajā virzienā ir pāra skaitlis $2k$. Pēc katra soļa horizontālajā virzienā seko tieši viens solis vertikālajā virzienā; tas nozīmē, ka arī vertikālajā virzienā mēs izpildīsim $2k$ soļus. Kopā iznāks $4k$ soļi -- lauztās līnijas posmi. Tā kā $1982$ ar $4$ nedalās, tad prasītā lauztā līnija ar $1982$ posmiem neeksistē.


# <lo-sample/> LV.NOL.1983.9.1

Kuba $ABCDA_1B_1C_1D_1$ šķautnes $AA_1$, $BB_1$, $CC_1$, $DD_1$ ir paralēlas; $ABCD$ ir kuba skaldne. Konstruēt šķēlumu, kas iet caur $B_1$ un šķautņu $AA_1$ un $CD$ viduspunktiem. Skat. 33.1. zīm.

![](LV.NOL.1983.9.1.png){ width=200px }

33.1. zīm.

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

Skat. 33.4. zīm.

![](LV.NOL.1983.9.1A.png){ width=300px }

33.4. zīm.

Konstrukcijas gaita:

1) $K=(NS)\cap(AB)$;

punkts $K$ pieder šķēluma plaknei, jo punkti $N$ un $S$ pieder šķēluma plaknei;

2) $M=(KB_1)\cap(AA_1)$;

punkts $M$ pieder šķēluma plaknei, jo punkti $K$ un $B_1$ pieder šķēluma plaknei;

3) $T=(NS)\cap(BC)$;

punkts $T$ pieder šķēluma plaknei, jo punkti $N$ un $S$ pieder šķēluma plaknei;

4) $L=(TB_1)\cap(CC_1)$;

punkts $L$ pieder šķēluma plaknei, jo punkti $T$ un $B_1$ pieder šķēluma plaknei.

Meklētais šķēlums ir piecstūris $B_1LSNM$.


# <lo-sample/> LV.NOL.1983.9.2

Funkcija $f(t)$ ir visur definēta. Dots, ka $f(1)=1$ un visiem $x$ un visiem $y$ izpildās vienādība
$$
f(x+y)+f(x-y)=2f(x)+2f(y).
$$

**(A)** Aprēķināt $f(0)$,

**(B)** pierādīt, ka $f(2x)=4f(x)$,

**(C)** aprēķināt $f(81)$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_FindValue
* _questionType:B: QTY_ProveUniversal
* _questionType:C: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ievietojot dotajā vienādībā $x=y=0$, iegūstam

$$f(0)+f(0)=2f(0)+2f(0),$$

no kurienes $f(0)=0$.

**(B)** Ievietojot dotajā vienādībā $x=y$, iegūstam

$$f(2x)+f(0)=2f(x)+2f(x).$$

Tā kā $f(0)=0$, tad $f(2x)=4f(x)$.

**(C)** Ievietojot dotajā vienādībā $x=2y$, iegūstam

$$f(3y)+f(y)=2f(2y)+2f(y), \text{ no kurienes}$$

$$f(3y)=2f(2y)+f(y)=9f(y).$$

No šejienes pakāpeniski iegūstam

$$
f(3)=9\cdot f(1)=9,\quad f(9)=9\cdot f(3)=81,
$$

$$
f(27)=9\cdot f(9)=729,\quad f(81)=9\cdot f(27)=6561.
$$


# <lo-sample/> LV.NOL.1983.9.3

Dots paralelograms $ABCD$. $P$ -- punkts tā iekšpusē. Pierādīt, ka $AP^2+CP^2-BP^2-DP^2$ vērtība nav atkarīga no $P$ stāvokļa.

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

Caur punktu $P$ novelkam taisni $KL$ paralēli $AB$ un taisni $MN$ paralēli $BC$ (skat. 33.5. zīm.).

![](LV.NOL.1983.9.3A.png){ width=300px }

33.5. zīm.

Tad $ABCD$ sadalās $4$ paralelogramos, kuru šauro leņķi apzīmējam ar $\alpha$. No kosinusu teorēmas iegūstam

$$
\begin{aligned}
AP^2&=PM^2+PK^2+2\cdot PM\cdot PK\cdot \cos\alpha,\\
CP^2&=PN^2+PL^2+2\cdot PN\cdot PL\cdot \cos\alpha,\\
BP^2&=PM^2+PL^2-2\cdot PM\cdot PL\cdot \cos\alpha,\\
DP^2&=PK^2+PN^2-2\cdot PK\cdot PN\cdot \cos\alpha.
\end{aligned}
$$

Tātad

$$
\begin{aligned}
AP^2+CP^2-BP^2-DP^2&=\\
2\cdot \cos\alpha\cdot(PM\cdot PK+PN\cdot PL+PM\cdot PL+PK\cdot PN)&=\\
2\cdot \cos\alpha\cdot(PM+PN)\cdot(PK+PL)=2\cdot \cos\alpha\cdot MN\cdot KL&=\\
2\cdot \cos\alpha\cdot AD\cdot AB.
\end{aligned}
$$

Šis lielums nav atkarīgs no punkta $P$ stāvokļa paralelograma iekšpusē.


# <lo-sample/> LV.NOL.1983.9.4

Pierādīt, ka eksistē tāda sešstūra piramīda, kuru var paralēli projicēt pamata plaknē par trijstūri, četrstūri, piecstūri, sešstūri un septiņstūri.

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

Zīmējumā 33.6. parādīts skats uz piramīdu no augšas.

![](LV.NOL.1983.9.4A.png){ width=300px }

33.6. zīm.

Projicējot piramīdas virsotni $S$ punktā $P_k$ pamata plaknē, iegūstam $k$-stūri ($k=3,4,5,6,7$).


# <lo-sample/> LV.NOL.1983.9.5

Skudra pārvietojas pa skaitļu asi no punkta $O$ pakāpeniski par
$$
\pm \frac{1}{3};\quad \pm \frac{1}{9};\quad \ldots;\quad \frac{1}{3^n};\quad \ldots .
$$
Apzīmēsim skudras koordināti pēc $n$ soļiem ar $x_n$.

**(A)** Vai var būt, ka $\lim\limits_{n\to\infty} x_n=\frac{1}{4}$.

**(B)** Vai var būt, ka kāds no virknes locekļiem ir vienāds ar $\frac{1}{4}$.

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

**(A)** Jā, var. Ja skudra pirmajā gājienā rāpo pa labi, otrajā -- pa kreisi, trešajā -- pa labi utt., tad

$$
\lim_{n \to \infty} x_n=\frac{1}{3}-\frac{1}{9}+\frac{1}{27}-\frac{1}{81}+\cdots=\frac{\frac{1}{3}}{1-\left(-\frac{1}{3}\right)}=\frac{1}{4}.
$$

**(B)** Nē, nevar. Pieņemsim pretējo, ka skudra pēc $n$ gājieniem atrodas punktā ar koordināti $\frac{1}{4}$. Tad izpildās vienādība

$$
\pm \frac{1}{3} \pm \frac{1}{9} \pm \cdots \pm \frac{1}{3^n}=\frac{1}{4}.
$$

Pareizinot šo vienādību ar $3^n$, vienādības kreisajā pusē iegūstam veselu skaitli, bet labajā pusē skaitli $\frac{3^n}{4}$, kas nav vesels skaitlis; iegūta pretruna, kas pierāda, ka skudra nekad neatradīsies punktā ar koordināti $\frac{1}{4}$.


# <lo-sample/> LV.NOL.1983.10.1

Dots, ka $f(x)=(1+x)\cdot(1+x^2)\cdot(1+x^4)\cdot(1+x^8)\cdot(1+x^{16})$. Aprēķināt atvasinājuma $f'(x)$ vērtību, ja $x=2$.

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

Pareizinām $f(x)$ ar $(x-1)$. Iegūstam vienādību

$$
\begin{aligned}
(x-1)\cdot f(x)&=(x-1)\cdot(x+1)\cdot(x^2+1)\cdot(x^4+1)\cdot(x^8+1)\cdot(x^{16}+1)=\\
&=(x^2-1)\cdot(x^2+1)\cdot(x^4+1)\cdot(x^8+1)\cdot(x^{16}+1)=\\
&=(x^4-1)\cdot(x^4+1)\cdot(x^8+1)\cdot(x^{16}+1)=\\
&=(x^8-1)\cdot(x^8+1)\cdot(x^{16}+1)=\\
&=(x^{16}-1)\cdot(x^{16}+1)=\\
&=x^{32}-1.
\end{aligned}
$$

Izmantojot atvasinājuma formulas, iegūstam

$$
f'(x)=\frac{32x^{31}(x-1)-(x^{32}-1)}{(x-1)^2}.
$$

Ja $x=2$, tad $f'(x)=32\cdot 2^{31}-2^{32}+1=15\cdot 2^{32}+1$.


# <lo-sample/> LV.NOL.1983.10.2

Kvadrāta ortogonāla projekcija ir kvadrāts. Pierādīt, ka kvadrāta plakne paralēla projekciju plaknei.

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

Apzīmēsim kvadrāta projekcijas ar $A_1B_1C_1D_1$. Pieņemsim no pretējā, ka ne visi punkti $A$, $B$, $C$, $D$ atrodas vienādos attālumos no plaknes $\pi$. Pieņemsim, ka $A$ ir tā kvadrāta virsotne, kas atrodas vistuvāk $\pi$ (skat. 33.7. zīm.).

![](LV.NOL.1983.10.2A.png){ width=150px }

33.7. zīm.

Novelkam $AM \perp BB_1$ un $AN \perp DD_1$. Tad $B$ un $D$ atrodas ne zemāk par $M$ un $N$. Tā kā $AB=AD$ un $AM=AN$, tad arī $BM=DN$ un $BB_1=DD_1$. Apzīmēsim $ABCD$ diagonāļu krustpunktu ar $O$ un šķirosim divus gadījumus:

**(A)** $BM=DN=0$. Tad no augstāk pierādītā seko, ka $A$, $B$ un $D$ atrodas vienādā attālumā no $\pi$. Tā kā $O \in BD$, tad arī $O$ atrodas šādā attālumā no $\pi$, bet tad $AO \parallel \pi$. Tā kā $C \in AO$, tad arī $C$ atrodas tādā pašā attālumā no $\pi$.

**(B)** $BM=DN>0$. Tad $B$, $D$ un tāpēc arī $O$ atrodas tālāk no $\pi$ nekā no $A$. Tāpēc $AC$ nav paralēls $\pi$, un $A_1C_1<AC$. Bet $BD \parallel \pi$, tāpēc $B_1D_1=BD=AC$. Tātad $B_1D_1>A_1C_1$, kas nav iespējams. Tātad **(B)** gadījums nevar būt.


# <lo-sample/> LV.NOL.1983.10.3

Dots, ka $\alpha,\beta,\gamma>0$, $\alpha+\beta+\gamma=\pi$. Pierādīt, ka

$$\cos\alpha+\cos\beta+\cos\gamma>0.$$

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

Ja visi leņķi $\alpha$, $\beta$, $\gamma$ ir šauri, tad nevienādības pareizība acīmredzama. Ja viens no tiem ir taisns vai plats, tad pārējie leņķi ir šauri. Pieņemsim, ka šaurie leņķi ir $\alpha$ un $\beta$. Tad iegūstam

$$
\begin{aligned}
\cos\alpha+\cos\beta+\cos\gamma&=\cos\alpha+\cos\beta+\cos(\pi-(\alpha+\beta))=\\
&=\cos\alpha+\cos\beta-\cos(\alpha+\beta)=\\
&=\cos\alpha+\cos\beta-\cos\alpha\cos\beta+\sin\alpha\sin\beta=\\
&=\cos\alpha(1-\cos\beta)+\cos\beta+\sin\alpha\sin\beta>0.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1983.10.4

Cik ciparu kopā izmantoti skaitļu $2^{1983}$ un $5^{1983}$ decimālajos pierakstos?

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

Pieņemsim, ka skaitļa $2^{1983}$ pieraksts satur $n$ ciparus, bet skaitļa $5^{1983}$ pieraksts satur $m$ ciparus. Tā kā šie skaitļi nav veselas desmitnieka pakāpes, tad iegūstam vienādības

$$
\begin{aligned}
10^{n-1}&<2^{1983}<10^n,\\
10^{m-1}&<5^{1983}<10^m.
\end{aligned}
$$

Sareizinot šīs nevienādības, iegūstam

$$
10^{m+n-2}<10^{1983}<10^{m+n},
$$

no kurienes seko $m+n-2<1983<m+n$. Tātad $1983=m+n-1$, un abi skaitļi kopā decimālajā pierakstā satur $1984$ ciparus.


# <lo-sample/> LV.NOL.1983.10.5

Kādu lielāko daudzumu skaitļu var izvēlēties no kopas $\{1,2,3,\ldots,1983\}$ tā, lai starp izvēlētajiem skaitļiem nepastāvētu nekāda vienādība $a+b=c$?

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

Var izvēlēties $992$ skaitļus; piemēram, visus nepāra skaitļus (tad jebkuru divu izvēlēto skaitļu summa ir pāra skaitlis un tātad nav izvēlētais skaitlis). Pierādīsim, ka vairāk skaitļu izvēlēties nevar.

Ar $n$ apzīmēsim lielāko izvēlēto skaitli. Aplūkosim divus gadījumus.

Ja $n=2k+1$ ir nepāra skaitlis, tad aplūkosim skaitļu pārus
$$(1,2k),(2,2k-1),\ldots,(k,k+1).$$

No katra šāda skaitļu pāra var izvēlēties ne vairāk kā vienu skaitli (pretējā gadījumā šo skaitļu summa būs vienāda ar izvēlēto skaitli $n$).

Tātad izvēlēto skaitļu skaits nepārsniedz
$$k+1=\frac{n+1}{2}\leq \frac{1983+1}{2}=992.$$

Līdzīgi aplūko gadījumu, kad $n$ ir pāra skaitlis.


# <lo-sample/> LV.NOL.1983.11.1

Vai eksistē tāds $x$, ka $0<\sin x<\frac{1}{10}$ un $\sin 3x>\frac{1}{3}$?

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

Izmantojot formulas, iegūstam
$$
\begin{aligned}
\sin 3x&=\sin(2x+x)=\sin 2x\cdot \cos x+\cos 2x\cdot \sin x=\\
&=2\sin x\cdot \cos^2 x+\sin x\cdot (1-2\sin^2 x)=\\
&=2\sin x\cdot (1-\sin^2 x)+\sin x\cdot (1-2\sin^2 x)=\\
&=3\sin x-4\sin^3 x.
\end{aligned}
$$

Ja $0<\sin x<\frac{1}{10}$, tad $\sin 3x<3\sin x$. Tāpēc $\sin 3x<\frac{3}{10}$, un nevar izpildīties nevienādība $\sin 3x>\frac{1}{3}$.


# <lo-sample/> LV.NOL.1983.11.2

Katrai kuba virsotnei apskatām $3$ šķautnes, kas no tās iziet, un plakni, kas iet caur to gala punktiem. Cik daļās šīs plaknes sadala kubu?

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

Šo šķēlumu var iztēloties kā divu trijstūra piramīdu $ACB_1D_1$ un $BDA_1C_1$ šķēlumu. Tām šķeļoties, rodas $9$ daļas ($8$ tetraedri un oktaedrs); pie katra kuba šķautnes vēl paliek viena daļa -- neregulāra trijstūra piramīda. Kopējais daļu skaits ir $9+12=21$.


# <lo-sample/> LV.NOL.1983.11.3

Izliektā četrstūrī $ABCD$ $AC\perp BD$. Dots, ka $AB=10$, $BC=11$, $CD=12$. Aprēķināt $AD$.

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

Aplūkosim 33.8. zīmējumu.

![](LV.NOL.1983.11.3A.png){ width=250px }

33.8. zīm.

Tad no Pitagora teorēmas iegūstam

$$
\begin{aligned}
AB^2&=AO^2+OB^2,\\
BC^2&=BO^2+OC^2,\\
CD^2&=CO^2+OD^2,\\
AD^2&=AO^2+OD^2.
\end{aligned}
$$

No šejienes seko, ka

$$
AB^2+CD^2=BC^2+AD^2.
$$

Tāpēc $AD=\sqrt{100+144-121}=\sqrt{123}$.


# <lo-sample/> LV.NOL.1983.11.4

Dots, ka $a+b+c$, $a\cdot b+a\cdot c+b\cdot c$ un $a\cdot b\cdot c$ ir veseli skaitļi. Pierādīt, ka

$$a^2+b^2+c^2,\quad a^2\cdot b+b^2\cdot a+a^2\cdot c+a\cdot c^2+b^2\cdot c+b\cdot c^2,\quad a^3+b^3+c^3$$

ir veseli skaitļi.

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

Prasītais seko no vairākām identitātēm.

$$
a^2+b^2+c^2=(a+b+c)^2-2(ab+ac+bc);
$$

No šejienes seko, ka $a^2+b^2+c^2$ ir vesels skaitlis. Līdzīgi no identitātes

$$
a^2b+ab^2+ac^2+a^2c+b^2c+bc^2=(a+b+c)\cdot(ab+ac+bc)-3abc
$$

seko, ka $a^2b+ab^2+ac^2+a^2c+b^2c+bc^2$ ir vesels skaitlis.

No identitātes

$$
a^3+b^3+c^3=(a+b+c)\cdot(a^2+b^2+c^2)-(a^2b+ab^2+a^2c+ac^2+b^2c+bc^2)
$$

seko, ka $a^3+b^3+c^3$ ir vesels skaitlis.


# <lo-sample/> LV.NOL.1983.11.5

Telpā dota slēgta lauzta līnija. Tās visi posmi ir vienāda garuma, un ik trīs pēc kārtas ņemti posmi ir savā starpā visi pa pāriem perpendikulāri. Vai šādai līnijai var būt tieši:

**(A)** $1983$ posmi,

**(B)** $1982$ posmi?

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

**(A)** Nē, nevar būt. Telpā ir trīs savstarpēji perpendikulāri virzieni (sauksim tos par $a$, $b$ un $c$). Apiesim šo slēgto lauzto līniju un atgriezīsimies sākotnējā punktā. Lai atgrieztos sākotnējā stāvoklī, katrā no virzieniem jāiet tikpat soļus uz priekšu cik atpakaļ. Tātad katrā virzienā iet pāra skaits līnijas posmu; tātad posmu kopskaits ir pāra skaitlis un nevar būt vienāds ar $1983$.

**(B)** Nē, nevar būt. No dotā seko, ka apgaitas virzieni periodiski atkārtojas $(a,b,c,a,b,c,\ldots)$; tātad lauztās līnijas posmu skaitam ir jādalās ar $3$, bet skaitlis $1982$ ar $3$ nedalās.
