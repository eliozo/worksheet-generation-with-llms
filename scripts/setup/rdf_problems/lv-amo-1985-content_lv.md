# <lo-sample/> LV.AMO.1985.4.1

Kurš skaitlis lielāks: $93875632+4365$ vai $93875637+4361$?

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

Otrais skaitlis par $1$ lielāks nekā pirmais skaitlis.


# <lo-sample/> LV.AMO.1985.4.2

Atrast mazāko veselo pozitīvo skaitli, kas satur ciparus $1$, $9$, $8$ un $5$ (un varbūt vēl citus) un dalās ar $9$.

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

Ciparu $1$, $9$, $8$ un $5$ summa ir $23$. Lai skaitļa ciparu summa dalītos ar $9$, tai jāpieskaita vēl cipars $4$. Mazākais skaitlis, ko var izveidot no šiem cipariem ir $14589$. Ja cipara $4$ vietā ņemtu vairākus ciparus, tad iegūtajam skaitlim būtu vairāk ciparu par uzrakstīto, un tas būtu lielāks.


# <lo-sample/> LV.AMO.1985.4.3

No kubiņiem, kur izmēri ir $1 \times 1 \times 1$, salikts taisnstūra paralēlskaldnis, kura izmēri ir $10 \times 11 \times 12$. Paralēlskaldņa kreisā skaldne, priekšējā un virsējā skaldne nokrāsotas. Cik ir tādu kubiņu, kuriem nokrāsota kaut viena skaldne?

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

Ja atmetīsim nokrāsotās skaldnes, tad iegūsim paralēlskaldni ar izmēriem $9 \times 10 \times 11$. Tātad nokrāsoti ir $10 \cdot 11 \cdot 12 - 9 \cdot 10 \cdot 11 = 330$ kubiņi.


# <lo-sample/> LV.AMO.1985.4.4

Cik veidos skaitli $7$ var izsacīt kā vieninieku un divnieku summu? (Veidi, kas atšķiras tikai ar saskaitāmo kārtību, tiek uzskatīti par dažādiem.)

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

Ar $a_n$ apzīmēsim cik veidos var skaitli $n$ izsacīt kā vieninieku un divnieku summu. Tad $a_1=1$, $a_2=2$, $a_n=a_{n-1}+a_{n-2}$, jo katra summa, kas izsaka $n$ sākas ar $1$ vai $2$; pirmo summu skaits ir $a_{n-1}$, otro summu skaits ir $a_{n-2}$.

Tālāk aprēķinām $a_3=a_1+a_2=3$, $a_4=5$, $a_5=8$, $a_6=13$, $a_7=21$. Tātad meklējamais veidu skaits ir $21$.


# <lo-sample/> LV.AMO.1985.4.5

Divpadsmit draugi katrs uzzinājuši pa vienam jaunumam (katrs citu). Katru vakaru viņi sapulcējās pa trim četrās dažādās vietās, un visi trīs, kas sapulcējušies vienā vietā, apmainās jaunumiem. Kāds ir mazākais vakaru skaits, pēc kura visi draugi var uzzināt jaunumus? (Citas iespējas nodot informāciju viņiem nav.) Draugu “trijnieki” dažādos vakaros var būt dažādi.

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

Vispirms atzīmēsim, ka $2$ dienās draugi nevar noskaidrot visus jaunumus, jo pirmajā dienā katrs no viņiem uzzina $3$ jaunumus (ieskaitot savu), bet otrajā var uzzināt vēl ne vairāk kā $6$ jaunumus.

Parādīsim kā $3$ dienu laikā tie var uzzināt visus jaunumus. Pirmajā dienā tie apvienojas grupās $(1,\ 2,\ 3)$, $(4,\ 5,\ 6)$, $(7,\ 8,\ 9)$, $(10,\ 11,\ 12)$, otrajā dienā - grupās $(1,\ 5,\ 9)$, $(2,\ 6,\ 10)$, $(3,\ 7,\ 11)$, $(4,\ 8,\ 12)$, bet trešajā atkal tādās pašās grupās kā pirmajā dienā. Tādā veidā viņi uzzinās visus jaunumus. Piemēram, pirmās grupas pārstāvji otrajā dienā uzzināja visus jaunumus no pārējām grupām: pirmais no grupas $(4,\ 5,\ 6)$, otrais no grupas $(10,\ 11,\ 12)$, trešais no grupas $(7,\ 8,\ 9)$. Trešajā dienā tie dalījās savstarpēji ar visiem jaunumiem. Līdzīgi notika arī citās grupās.


# <lo-sample/> LV.AMO.1985.5.1

Vai var uzzīmēt $7$ nogriežņus tā, lai būtu $12$ pāri savstarpēji perpendikulāru nogriežņu? Vai šādu pāru skaits var pārsniegt $12$?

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

Jā, var. Jāuzzīmē trīs paralēli nogriežņi un četri tiem perpendikulāri nogriežņi. Skaidrs, ka tas ir lielākais iespējamais pāru skaits.


# <lo-sample/> LV.AMO.1985.5.2

Dots, ka $a+b>0$ un $ab>0$. Pierādīt, ka $a>0$ un $b>0$.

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

No nevienādības $ab>0$ seko, ka skaitļiem $a$ un $b$ ir vienādas zīmes. Ja tie abi būtu negatīvi, tad neizpildītos nevienādība $a+b>0$. Tātad tie abi ir pozitīvi.


# <lo-sample/> LV.AMO.1985.5.3

$17$ no klases skolēniem dejo, $17$ skolēni dzied, $20$ skolēni zīmē. Ir $3$ skolēni, kas gan dejo, gan dzied. Ir $4$ skolēni, kas gan dzied, gan zīmē. Ir $5$ skolēni, kas gan dejo, gan zīmē. Ir tikai viens skolēns, kas gan dejo, gan dzied, gan zīmē.

Cik skolēnu ir klasē? (Zināms, ka katrs skolēns nodarbojas ar vismaz vienu no trim minētajiem vaļaspriekiem.)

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

Klasē ir $17+17-3=31$ skolēns, kas dejo vai dzied. Atradīsim cik ir skolēnu, kas zīmē, bet nedejo un nedzied. Tādu ir $20-5-4+1=12$. Kopā klasē ir $43$ skolēni.


# <lo-sample/> LV.AMO.1985.5.4

Plaknē atrodas divu izliektu četrstūru kontūras. Cik daļās tās var sadalīt plakni?

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Daļu skaits var būt no $3$ līdz $10$.


# <lo-sample/> LV.AMO.1985.5.5

Doti četri veseli skaitļi $a$, $b$, $c$ un $d$. Ar vienu gājienu no tiem iegūst skaitļus $|a-b|,\ |b-c|,\ |c-d|,\ |d-a|$. Ar jaunajiem četriem skaitļiem izdara to pašu, utt. Pierādīt, ka pēc kāda laika noteikti iegūsim četras nulles.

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

Uzskatīsim, ka visi dotie skaitļi ir nenegatīvi (pēc pirmā soļa tā noteikti būs). Ar $s$ apzīmēsim lielāko no grupas skaitļiem. Ja grupā nav skaitļa $0$, tad pēc viena gājiena lielums $s$ samazinās. Ja kaut viens no skaitļiem ir $0$, tad lielums $s$ samazinās vismaz pēc $4$ gājieniem (pārbaudiet to). Tātad rezultātā visi skaitļi kļūs vienādi ar $0$.


# <lo-sample/> LV.AMO.1985.6.1

Kādu leņķi veido pulksteņa minūšu un stundu rādītājs plkst. $13.40$?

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

Tie veido $80^{\circ}$ leņķi.


# <lo-sample/> LV.AMO.1985.6.2

**(A)** Dots, ka daļa $\frac{a}{b}$ ir saīsināma. Pierādīt, ka daļa $\frac{a-b}{a+b}$ arī ir saīsināma.

**(B)** Vai no tā, ka $\frac{a-b}{a+b}$ ir saīsināma daļa, var secināt, ka $\frac{a}{b}$ arī noteikti ir saīsināma?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Ja daļa $\frac{a}{b}$ ir saīsināma ar skaitli $k$, tad arī daļa $\frac{a-b}{a+b}$ ir saīsināma ar skaitli $k$.

**(B)** Nē, nevar. Piemēram, daļa $\frac{5}{3}$ nav saīsināma, bet daļa $\frac{5-3}{5+3}=\frac{2}{8}$ ir saīsināma.


# <lo-sample/> LV.AMO.1985.6.3

Izteikt reizinājumu $(a^2+b^2)(x^2+y^2)$ kā divu tādu izteiksmju kvadrātu summu, kas izveidotas no burtiem $a$, $b$, $x$ un $y$, izmantojot reizināšanas, saskaitīšanas un atņemšanas operācijas.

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

$(a^2+b^2)(x^2+y^2)=a^2x^2+b^2x^2+a^2y^2+b^2y^2=$

$(a^2x^2-2abxy+b^2y^2)+(a^2y^2+2abxy+b^2x^2)=(ax-by)^2+(ay+bx)^2$.


# <lo-sample/> LV.AMO.1985.6.4

Kvadrāts sastāv no $6 \times 6$ rūtiņām. Vai var katrā rūtiņā ierakstīt veselu skaitli no $1$ līdz $36$ tā, lai visi skaitļi būtu dažādi un katrā $22.$ zīmējumā parādītajā figūriņā ierakstīto skaitļu summa dalītos ar $9$?

![](LV.AMO.1985.6.4.png){ width=50px }

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Aplūkojot divas figūras (skat. $12.1.$ zīm.), secinām, ka skaitļi, kas ierakstīti atzīmētajās rūtiņās dod vienādus atlikumus dalot ar $9$. Līdzīgi pierāda, ka visi $5$ atzīmētie skaitļi dod vienādus atlikumus dalot ar $9$. Bet tā nevar būt, jo starp skaitļiem no $1$ līdz $36$ var atrast lielākais $4$ skaitļus, kas dod vienādus atlikumus dalot ar $9$.

![](LV.AMO.1985.6.4A.png){ width=350px }


# <lo-sample/> LV.AMO.1985.6.5

Kādu lielāko dambretes dāmu skaitu var novietot uz $8 \times 8$ dambretes galdiņa melnajiem laukumiņiem tā, lai katru dāmu apdraudētu vismaz viena cita?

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

Vispirms atzīmēsim, ka dāma var būt apdraudēta, ja atrodas uz kāda no $18$ atzīmētajiem lauciņiem (skat. $12.2.$ zīm.). Katrā no diviem apvilktajiem kvadrātiem vismaz viena dāma ir jāizmet, citādi vidējā nebūs apdraudēta. Tātad var būt ne vairāk kā $16$ dāmu. Izvietot $16$ dāmas var, ja izmetam divas dāmas no centrālajiem atzīmētajiem lauciņiem.

![](LV.AMO.1985.6.5A.png){ width=150px }


# <lo-sample/> LV.AMO.1985.7.1

Atrisināt nevienādību $(3x - 1985)(7x - 4624) < 0$.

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

Atbilde $x \in \left(660\frac{4}{7}, 661\frac{2}{3}\right)$.


# <lo-sample/> LV.AMO.1985.7.2

Vai skaitlis, kura pierakstā ir $101$ vieninieks un nav nekādu citu ciparu, dalās ar $101$?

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

Nē, nedalās. Tā kā skaitlis $1111$ dalās ar $101$, tad arī skaitlis $\underbrace{11\ldots 1}_{100}0$ dalās ar $101$. Skaidrs, ka sekojošais aiz viņa skaitlis nevar dalīties ar $101$.


# <lo-sample/> LV.AMO.1985.7.3

**(A)** Doti trijstūra malu viduspunkti. Kā konstruēt trijstūri?

**(B)** Doti izliekta piecstūra malu viduspunkti. Kā konstruēt piecstūri?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ConstructProcedure
* _questionType:B: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Pieņemsim, ka doti trijstūra $ABC$ malu viduspunkti $A_1$, $B_1$, $C_1$. Tad taisni $AB$ konstruē, velkot taisni caur $C_1$ paralēli $A_1B_1$. Līdzīgi konstruē pārējās malas.

**(B)** Pieņemsim, ka $A$, $B$, $C$, $D$, $E$ ir dotā piecstūra malu viduspunkti. Ņemsim patvaļīgu punktu $X$ un konstruēsim punktus $Y = S_A(X)$, $Z = S_B(Y)$, $U = S_C(Z)$, $V = S_D(U)$, $W = S_E(U)$ (Ar $S_A(X)$ apzīmējam punktam $X$ simetrisku punktu pret punktu $A$). Tad nogriežņa $XW$ viduspunkts ir dotā piecstūra virsotne. Pārējās virsotnes atrod, izmantojot šīs pašas simetrijas.


# <lo-sample/> LV.AMO.1985.7.4

Plaknē atzīmēti $5$ dažādi punkti, kuru abas koordinātas ir veseli skaitļi. Pierādīt, ka starp šiem punktiem var atrast tādus divus punktus, ka to veidotā nogriežņa viduspunkta abas koordinātas arī ir veseli skaitļi.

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

No dotajiem $5$ punktiem atradīsim divus punktus $A$ un $B$, kuriem ir vienādas abu koordinātu paritātes (tādus var atrast, jo paritāšu kombinācijas ir $4$, bet punkti ir $5$). Tad nogriežņa $AB$ viduspunkta $M$ koordinātas ir veseli skaitļi, jo $x_M = \frac{x_A + x_B}{2}$ un $y_M = \frac{y_A + y_B}{2}$ ir veseli skaitļi.


# <lo-sample/> LV.AMO.1985.7.5

Izliektā astoņstūrī katra mala un katra diagonāle jānokrāso vienā krāsā. Turklāt nogriežņiem, kas nokrāsoti vienādās krāsās, nedrīkst būt kopīgu punktu. Ar kādu mazāko krāsu skaitu to var izdarīt?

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

Tā kā no vienas virsotnes $A$ izejošajiem $7$ nogriežņiem (malām un diagonālēm) ir jābūt vienādi nokrāsotiem, tad nepieciešamas vismaz $7$ krāsas. Ar $7$ krāsām pietiek, ja vienādā krāsā krāsojam tās $8$-stūra malas un diagonāles, kas ir savā starpā paralēlas (ir $7$ šādu paralēlu nogriežņu grupas).


# <lo-sample/> LV.AMO.1985.8.1

Atrisināt vienādojumu sistēmu

$$\begin{cases} x^2+y^2=82, \\ 3x+4y=31. \end{cases}$$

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

Atbilde: $\left\{\left(-\frac{14}{25},\frac{223}{25}\right),(9,1)\right\}$.


# <lo-sample/> LV.AMO.1985.8.2

Pierādīt, ka izteiksmes

$\left(x^4+x^3+x^2+x+1+\frac{2}{x-1}\right)\left(x^4-x^3+x^2-x+1-\frac{2}{x+1}\right)$

vērtība nemainās, ja abās iekavās nosvītro daļas (apskatām tikai gadījumu $x \geq 2$).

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

Nosvītrojot daļas, dotais reizinājums palielinās par

$$-\frac{2(x^4+x^3+x^2+x+1)}{x+1}+\frac{2(x^4-x^3+x^2-x+1)}{x-1}-\frac{4}{(x-1)(x+1)}=$$

$$-2x^3-2x+2x^3+2x-\frac{2}{x+1}+\frac{2}{x-1}-\frac{4}{(x-1)(x+1)}=0,$$

tātad nemainās.


# <lo-sample/> LV.AMO.1985.8.3

Doti $6$ kvadrātvienādojumi $x^2+p_i x+q_i=0$ ($i=1;\ 2;\ldots;\ 6$). Visi skaitļi $p_1$, $p_2,\ldots,\ p_6$ ir dažādi. Katram vienādojumam ir $2$ dažādas saknes. Pavisam visiem vienādojumiem kopā ir $4$ dažādas saknes. Atrast šo dažādo sakņu summu.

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

Tā kā no $4$ skaitļiem var izvēlēties tieši $6$ pārus, un katrs skaitlis ieiet tieši $3$ pāros, tad katra no vienādojumu saknēm $3$ reizes pieņem katru no norādītajām $4$ vērtībām. Tātad šo $4$ vērtību ($4$ dažādo sakņu) summa ir $-\frac{1}{3}(p_1+p_2+p_3+p_4+p_5+p_6)$.


# <lo-sample/> LV.AMO.1985.8.4

Plakne sadalīta regulāru trijstūru režģī. Par attālumu starp diviem trijstūriem sauksim mazāko gājienu skaitu, kāds vajadzīgs, lai no viena trijstūra aizietu uz otru, ar katru gājienu šķērsojot vienu malu (bet neejot caur virsotni). Katrs trijstūris nokrāsots vienā no trim dažādām krāsām. Pierādīt, ka var atrast divus trijstūrus attālumā $4$, kas nokrāsoti vienā un tajā pašā krāsā.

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

Aplūkojot $12.3.$ zīmējumā atzīmētos trijstūrus, redzam, ka tie nevar būt nokrāsoti trīs krāsās tā, lai attālumā $4$ neatrastos vienādi nokrāsoti trijstūri.

![](LV.AMO.1985.8.4A.png){ width=100px }


# <lo-sample/> LV.AMO.1985.8.5

Šaurleņķa trijstūrī no katras malas viduspunkta novilkti perpendikuli pret abām pārējām malām. Pierādīt, ka tā sešstūra laukums, kuru ierobežo šie perpendikuli, vienāds ar pusi no trijstūra laukuma.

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

Ar $O$ apzīmēsim trijstūra $DEF$ augstumu krustpunktu (skat. $12.4.$ zīm.) un novilksim nogriežņus $OD$, $OE$, $OF$. Aplūkojamais sešstūris ir sadalīts trīs paralelogramos; šo paralelogramu puses veido trijstūri $DEF$. Tātad aplūkojamā sešstūra laukums ir $2S_{DEF}=2 \cdot \frac{1}{4}S_{ABC}=\frac{1}{2}S_{ABC}$ (trijstūri $DEF$ un $ABC$ ir līdzīgi ar līdzības koeficientu $2$).

![](LV.AMO.1985.8.5A.png){ width=200px }


# <lo-sample/> LV.AMO.1985.9.1

Vienā un tajā pašā riņķa līnijā ievilkts regulārs trijstūris un regulārs deviņstūris. Kuram no tiem visu malu kvadrātu summa ir lielāka?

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

Aplūkosim trīs deviņstūra malas $AB=BC=CD=a$ un trijstūra malu $AD$ (skat. $12.5.$ zīm.). Tā kā leņķi $\angle ACD$ un $\angle ABD$ ir plati, tad no kosinusu teorēmas seko nevienādības $AD^2>AC^2+DC^2>AB^2+BC^2+CD^2=3a^2$; t.i. vienas regulārā trijstūra malas kvadrāts ir lielāks par $3$ regulārā $9$-stūra malu kvadrātu summu. Tātad arī visu $3$ trijstūra malu kvadrātu summa ir lielāka par visu $9$ $9$-stūra malu kvadrātu summu.

![](LV.AMO.1985.9.1A.png){ width=150px }


# <lo-sample/> LV.AMO.1985.9.2

Pierādīt, ka skaitļiem $a$, $b$ un $c$ ir vienādas zīmes tad un tikai tad, ja pastāv nevienādības $ab+bc+ac>0$ un $\frac{1}{ab}+\frac{1}{bc}+\frac{1}{ac}>0$.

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

Ja doto skaitļu zīmes ir vienādas, tad $ab>0$, $ac>0$, $bc>0$, un prasītās nevienādības izpildās.

Apzīmējot $ab=x$, $ac=y$ un $bc=z$, pierāda, ka no dotajām nevienādībām seko, ka $ab>0$, $ac>0$, $bc>0$; tātad visu skaitļu $a$, $b$, $c$ zīmes ir vienādas.


# <lo-sample/> LV.AMO.1985.9.3

Ar kādu vislielāko divnieka pakāpi dalās reizinājums $(n+1)(n+2)\ldots(2n-1)(2n)$, $n\in\mathbb{N}$?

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

Ar $\operatorname{ord}_{2}k$ apzīmēsim, ar kādu lielāko divnieka pakāpi dalās skaitlis $k$. Iegūstam

$$\operatorname{ord}_{2}((n+1)(n+2)\cdot\ldots\cdot(2n))=\operatorname{ord}_{2}(2n)!-\operatorname{ord}_{2}n!=$$

$$\left(\left[\frac{2n}{2}\right]+\left[\frac{2n}{2^2}\right]+\left[\frac{2n}{2^3}\right]+\ldots\right)-\left(\left[\frac{n}{2}\right]+\left[\frac{n}{2^2}\right]+\left[\frac{n}{2^3}\right]+\ldots\right)=$$

$$\left(n+\left[\frac{n}{2}\right]+\left[\frac{n}{2^2}\right]+\left[\frac{n}{2^3}\right]+\ldots\right)-\left(\left[\frac{n}{2}\right]+\left[\frac{n}{2^2}\right]+\left[\frac{n}{2^3}\right]+\ldots\right)=n.$$


# <lo-sample/> LV.AMO.1985.9.4

Pa apli izrakstīti vairāki skaitļi, viens no tiem ir $1$, citi $0$. Ar vienu gājienu atļauts izvēlēties trīs pēc kārtas uzrakstītus skaitļus, no kuriem vidējais ir $1$, un mainīt tos visus trīs: $1$ aizstāt ar $0$, bet $0$ ar $1$. Atkārtojot šādus gājienus, gribam panākt, lai uz apļa būtu tikai nulles. Vai to var izdarīt, ja sākumā ir

**(A)** $1985$ skaitļi;

**(B)** $1986$ skaitļi?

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

**(A)** Jā, var. Parādiet kā !

**(B)** Nē, nevar. Visu skaitļu vietas uz riņķa līnijas sadalīsim trīs grupās periodiski: $1\ 2\ 3\ 1\ 2\ 3\ 1\ 2\ 3\ \ldots$. Pēc katra gājiena vieninieku skaits katrā grupā maina paritāti, jo mainās pa vienam skaitlim no katras grupas. Sākumā vienā grupā ir nepāra skaits vieninieku (viens), bet divās citās pāra skaits vieninieku (nulle). Tātad arī beigās visās grupās vieninieku skaita paritātes nebūs vienādas, un visas nulles iegūt nevarēs.


# <lo-sample/> LV.AMO.1985.9.5

Dzelzceļa mezgla shēma redzama $23.$ zīmējumā. No kreisās puses mezglam tuvojas $8$ lokomotīves, kas var kustēties tikai no kreisās uz labo pusi (kustības ātrums var mainīties). Pierādīt, ka lokomotīves var pārkārtoties jebkurā kārtībā. (Katrs posms ir pietiekoši garš, lai uzņemtu kaut visas lokomotīves reizē.)

![](LV.AMO.1985.9.5.png){ width=250px }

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

Apzīmēsim lokomotīves ar cipariem no $1$ līdz $8$, kas norāda kādā secībā tām jāpienāk galapunktā. Pirmajā posmā lokomotīves ar numuriem $5$, $6$, $7$, $8$ laidīsim pa augšējo līniju un aizturēsim, panākot, ka lokomotīvju grupa $(5,\ 6,\ 7,\ 8)$ (patvaļīgā secībā) brauc aiz grupas $(1,\ 2,\ 3,\ 4)$ (patvaļīgā secībā). Otrajā posmā, aizturot lokomotīves $(3,\ 4)$ no pirmās grupas un $(7,\ 8)$ no otrās grupas, panāksim ka tās virzās secībā $(1,\ 2)$, $(3,\ 4)$, $(5,\ 6)$, $(7,\ 8)$ (pāros secība nav noteikta). Pēdējā pārbrauktuvē sakārtojam pārus pareizā secībā.


# <lo-sample/> LV.AMO.1985.10.1

Vai eksistē tāds $a$, ka vienlaikus izpildās nevienādības $\sin a>0$, $\sin 2a<0$, $\sin 3a>0$, $\sin 4a<0$, $\sin 5a>0$?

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

Der, piemēram, $a=150^{\circ}$.


# <lo-sample/> LV.AMO.1985.10.2

Pierādīt, ka, dalot pirmskaitli ar $30$, atlikumā atkal iegūst pirmskaitli vai $1$.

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

Ja $p<30$, tad, dalot ar $30$, tas dod atlikumā $p$, un apgalvojums pierādīts. Uzskatīsim, ka $p \geq 30$. Dalot ar $30$, tas nevar dot atlikumā pāra skaitli (citādi tas pats būtu pāra skaitlis un nebūtu pirmskaitlis). Līdzīgi pamato, ka tas nevar dot atlikumā skaitli, kas dalās ar $3$ vai $5$. Atlikumi, kas nedalās ar $2$, $3$ vai $5$ ir šādi: $1$, $7$, $11$, $13$, $17$, $19$, $23$, $29$. Tie visi ir pirmskaitļi vai $1$.


# <lo-sample/> LV.AMO.1985.10.3

Caur punktu $O$ trijstūra $ABC$ iekšpusē novilktas trīs taisnes paralēli trijstūra malām (skat. $24$. zīm.). Pierādiet, ka trijstūra $MNK$ laukums nepārsniedz trešdaļu no trijstūra $ABC$ laukuma.

![](LV.AMO.1985.10.3.png){ width=200px }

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

Apzīmēsim attālumu no punkta $O$ līdz taisnei $AB$ ar $r(O, AB)$. Ievedam apzīmējumus $x=\frac{r(O, BC)}{r(A, BC)}$, $y=\frac{r(O, AC)}{r(B, AC)}$, $z=\frac{r(O, AB)}{r(C, AB)}$. Ar šiem lielumiem izsakām trijstūra $MNK$ laukumu, un, ņemot vērā vienādību $x+y+z=1$, algebriski pierāda prasīto nevienādību.


# <lo-sample/> LV.AMO.1985.10.4

Izsacīt skaitli $1985$ formā $1985=a_0+a_1 \cdot 2^1+a_2 \cdot 2^2+\ldots+a_n \cdot 2^n$, kur katrs no skaitļiem $a_0$, $a_1$, $a_2$, $\ldots$, $a_n$ ir $0$, $1$ vai $-1$, turklāt $a_0a_1=a_1a_2=a_2a_3=\ldots=a_{n-1}a_n=0$.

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

$1985=2^{11}-2^6+2^0$.


# <lo-sample/> LV.AMO.1985.10.5

Plakne sadalīta kvadrātiņos kā rūtiņu lapa. Divi spēlētāji spēlē šādu spēli. Vispirms $A$ nokrāso vienu rūtiņu zilu, pēc tam $B$ - kādu vēl nenokrāsotu rūtiņu sarkanu. Arī turpmāk viņi pēc kārtas krāso pa vienai vēl nenokrāsotai rūtiņai ($A$ - zilā krāsā, $B$ - sarkanā), turklāt $A$ drīkst krāsot tikai tādu rūtiņu, kurai ar kādu zilu rūtiņu ir kopīga mala, bet $B$ drīkst krāsot jebkuru rūtiņu. Vai $B$ var panākt, lai $A$ pietrūktu gājienu?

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

Iezīmēsim rūtiņu, ko $A$ pirmajā gājienā iekrāsoja zilu, un aplūkosim kvadrātu, kura centrs ir šī rūtiņa (skat. $12.6$. zīm.).

![](LV.AMO.1985.10.5A.png){ width=100px }

Nākošajos $4$ gājienos $B$ nokrāso sarkanas kvadrāta stūra rūtiņas. Ar savu $5$ gājienu $A$ vēl nevar iziet ārpus iezīmētā kvadrāta robežām. Tālākā $B$ stratēģija ir šāda. Tiklīdz $A$ iekrāso kvadrāta malējo rūtiņu, $B$ krāso blakus esošo ārējo rūtiņu. Skaidrs, ka $B$ neizlaidīs $A$ no uzzīmētā kvadrāta.


# <lo-sample/> LV.AMO.1985.11.1

Kvadrātā $ABCD$ punkts $M$ ir malas $AB$ viduspunkts. Aprēķināt trijstūra $BMO$ laukumu, ja $AB=1$ ($25.$ zīm.).

![](LV.AMO.1985.11.1.png){ width=150px }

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

Tā kā trijstūri $BMO$ un $DCO$ ir līdzīgi ar līdzības koeficientu $\frac{DC}{BM}=2$, tad to augstumu $OL$ un $OK$ attiecība ir $2$, bet summa $1$ (skat. $12.7.$ zīm.). Tātad $OK=\frac{1}{3}$, un $S_{BMO}=\frac{1}{2}BM \cdot KO=\frac{1}{2}\cdot\frac{1}{2}\cdot\frac{1}{3}=\frac{1}{12}$.

![](LV.AMO.1985.11.1A.png){ width=150px }


# <lo-sample/> LV.AMO.1985.11.2

Plaknē jānovieto $n$ punkti tā, lai visi attālumi starp tiem būtu pa pāriem dažādi un pieņemtu visas vērtības $1;\ 2;\ 3;\ \ldots;\ \frac{n(n-1)}{2}$. Vai to var izdarīt, ja

**(A)** $n=4$;

**(B)** $n=1985$?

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

**(A)** Jā; piemēram, tā kā parādīts $12.7.$ zīm.

![](LV.AMO.1985.11.2A.png){ width=200px }

**(B)** Nē, nevar. Vispirms pierādīsim, ka visiem punktiem būtu jāatrodas uz vienas taisnes. Tiešām, izvēlēsimies punktus $A$ un $B$, starp kuriem attālums ir $1$. Tad, ņemot jebkuru citu punktu $C$, kas neatrodas uz taisnes $AB$, mēs iegūtu, ka $|AC-BC|<1$. Tā kā $AC$ un $BC$ veseli skaitļi, tad $AC=BC$, bet tā nevar būt. Tālāk pierāda, ka arī uz taisnes nevar izvietot $1985$ punktus, lai izpildītos uzdevuma nosacījumi.


# <lo-sample/> LV.AMO.1985.11.3

Vai $2^{70}+3^{70}$ dalās ar $13$?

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

Jā, dalās. Izmantosim īpašību, ka nepāra skaitlim $n$ $a^n+b^n$ dalās ar $a+b$. Iegūstam, ka $2^{70}+3^{70}=4^{35}+9^{35}$ dalās ar $4+9=13$.


# <lo-sample/> LV.AMO.1985.11.4

Pierādīt, ka nevienādībai $|a+b\cdot\cos x+c\cdot\cos 2x+d\cdot\cos 3x|\geq |b+d|$ eksistē atrisinājums, lai kādi arī būtu skaitļi $a$, $b$, $c$ un $d$.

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

Ja $x=0$, tad dotās izteiksmes vērtība ir $|a+b+c+d|$. Ja $x=\pi$, tad dotās izteiksmes vērtība ir $|a-b+c-d|$. No nevienādības

$$|a+b+c+d|+|a-b+c-d|\geq |(a+b+c+d)-(a-b+c-d)|=2|b+d|$$

seko, ka vismaz viena no dotajām vērtībām ir ne mazāka par $|b+d|$.


# <lo-sample/> LV.AMO.1985.11.5

Pierādīt, ka plaknē var atzīmēt $4$ punktus tā, lai

**(A)** nekādi $3$ no tiem nebūtu uz vienas taisnes;

**(B)** visi attālumi starp tiem būtu pa pāriem dažādi;

**(C)** katrai $4$ posmu slēgtai lauztai līnijai, kuras visas virsotnes atrodas šajos punktos, būtu viens un tas pats garums.

Kā šo rezultātu var vispārināt telpā?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveExistence
* _questionType:B: QTY_ProveExistence
* _questionType:C: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Novilksim plaknē $4$ riņķus ar dažādiem rādiusiem, kas ārēji pieskaras viens otram. Šo četru riņķu centri apmierina uzdevuma nosacījumus. Tiešām, visi attālumi starp punktiem ir dažādi, un katras slēgtas lauztas līnijas garums ir $2(r_1+r_2+r_3+r_4)$, kur $r_1$, $r_2$, $r_3$, $r_4$ ir novilkto riņķu rādiusi.
