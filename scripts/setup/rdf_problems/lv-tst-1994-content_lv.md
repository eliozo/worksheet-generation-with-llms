# <lo-sample/> LV.TST.1994.9_12.1

Dots, ka $x$ un $y$ ir naturāli skaitļi un

$$3x^2+x=4y^2+y.$$

Pierādīt, ka $x-y$, $3x+3y+1$ un $4x+4y+1$ ir naturālu skaitļu kvadrāti.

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

Pārveidojam vienādojumu formā

$$(x-y)(3x+3y+1)=y^2.$$

Viegli pierādīt, ka $(x-y)$ un $(3x+3y+1)$ ir savstarpēji pirmskaitļi.

Tāpēc $(x-y)$ un $(3x+3y+1)$ ir pilni kvadrāti.

Pārveidojot vienādojumu formā

$$(x-y)(4x+4y+1)=x^2,$$

iegūstam, ka $(4x+4y+1)$ arī ir naturāla skaitļa kvadrāts.


# <lo-sample/> LV.TST.1994.9_12.2

Vai var atrast tādus $2^{1994}$ dažādus naturālu skaitļu pārus $(a_i,b_i)$, ka vienlaikus izpildās šādas prasības:

**(A)** $$\frac{1}{a_1b_1}+\frac{1}{a_2b_2}+\cdots+\frac{1}{a_{2^{1994}}b_{2^{1994}}}=1;$$

**(B)** $$(a_1+a_2+\cdots+a_{2^{1994}})+(b_1+b_2+\cdots+b_{2^{1994}})=3^{1995}.$$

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

Apskatām skaitļu pārus $(1,2)$, $(1,3)$, $(1,12)$, $(3,4)$. Tiem izpildās vienādības

$$\frac{1}{1\cdot 2}+\frac{1}{1\cdot 3}+\frac{1}{1\cdot 12}+\frac{1}{3\cdot 4}=1 \text{ un}$$

$$(1+1+1+3)+(2+3+12+4)=27.$$

Tātad ir $2^2$ pāri ar summu $3^3$.

Aizstājam pāri $(a,b)$ ar diviem: $(a,a+b)$ un $(b,a+b)$. Tad

$$\frac{1}{a(a+b)}+\frac{1}{b(a+b)}=\frac{b+a}{ab(b+a)}=\frac{1}{ab} \text{ un}$$

$$a+(a+b)+b+(a+b)=3(a+b),$$

t.i., apgriezto lielumu summa nemainās, bet skaitļu summa palielinās $3$ reizes. Šādā veidā no $2^2$ pāriem ar summu $3^3$ var iegūt $2^3$ pārus ar summu $3^4$, pēc tam — $2^4$ pārus ar summu $3^5$, utt.

Var pierādīt, ka vienādi pāri var rasties tikai no vienādiem. Tādēļ visi iegūtie pāri būs dažādi.


# <lo-sample/> LV.TST.1994.9_12.3

Plaknē dots riņķis ar rādiusu $1$. Sauksim nogriežņu sistēmu par nosedzošu, ja katrai taisnei, kam ir kopīgs punkts ar riņķi, ir kopīgs punkts arī ar kādu sistēmas nogriezni.

**(A)** Pierādīt, ka nosedzošas sistēmas nogriežņu garumu summa ir lielāka par $3$.

**(B)** Vai eksistē tāda nosedzoša sistēma, kuras nogriežņu garumu summa mazāka par $5$?

<small>

* questionType:
* domain:
* _questionType:A: QTY_ProveUniversal
* _questionType:B: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Izvēlamies kādu taisni un ortogonāli projicējam visus nogriežņus uz šo taisni. Lai nogriežņu sistēma būtu nosedzoša, nepieciešams, lai nogriežņu projekcijas nosegtu nogriezni ar garumu $2$.

Izvēlamies vienu taisni, nosaucam to par asi. Ar $P(\alpha)$ apzīmējam nogriežņu projekciju uz taisni, kas veido leņķi $\alpha$ ar asi, kopējo garumu. Jebkuram $\alpha$ jābūt $P(\alpha)\ge 2$. Tāpēc, ja nogriežņu sistēma ir nosedzoša, tad

$$
\int_0^\pi P(\alpha)d\alpha \ge 2\cdot \pi=2\pi.
$$

Ar $\ell_i$ apzīmējam $i$-tā nogriežņa garumu. Ar $P_i(\alpha)$ apzīmējam $i$-tā nogriežņa projekcijas garumu uz taisnes, kas veido leņķi $\alpha$ ar asi. Tad

$$
2\pi \le \int_0^\pi P(\alpha)d\alpha=\int_0^\pi P_1(\alpha)d\alpha+\int_0^\pi P_2(\alpha)d\alpha+\cdots+\int_0^\pi P_n(\alpha)d\alpha.
$$

Bet

$$
\int_0^\pi P_i(\alpha)d\alpha=\int_0^\pi |\ell_i\cdot \cos\alpha|d\alpha=2\ell_i.
$$

Tādēļ $\ell_1+\ell_2+\cdots+\ell_n\ge \pi>3$.

**(B)** Jā, eksistē (skat. 44.7. zīm.).

![](LV.TST.1994.9_12.3A.png){ width=150px }

44.7. zīm.

Tumšo nogriežņu sistēmas kopējais garums ir $4\frac{1}{2}<5$, un tie veido nosedzošu sistēmu.


# <lo-sample/> LV.TST.1994.9_12.4

Uz tāfeles uzrakstīts naturāls skaitlis $a$. Divi spēlētāji izdara gājienus pēc kārtas. Pirmais spēlētājs ar savu gājienu nodzēš uz tāfeles esošo skaitli un vietā uzraksta tā dalījumu ar $2$, dalījumu ar $4$ vai reizinājumu ar $3$ (kādu no dalījumiem drīkst rakstīt tikai tad, ja tas ir naturāls skaitlis). Otrais spēlētājs ar savu gājienu nodzēš uz tāfeles esošo skaitli un tā vietā uzraksta par $1$ lielāku vai par $1$ mazāku skaitli. Pirmais spēlētājs grib panākt, lai uz tāfeles kādreiz parādītos skaitlis $3$ (viņam vienalga, kurš to uzraksta).

Vai pirmais spēlētājs noteikti var sasniegt savu mērķi, pat ja otrais cenšas viņam traucēt?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideWinner
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Vispirms, uzzīmējot atbilstošu shēmu, parāda, ka $1.$ spēlētājs, sākot ar jebkuru no skaitļiem $1$, $2$, $3$, $\ldots$, $8$, var panākt, lai virknē būtu trijnieks. Tālāk, uzzīmējot atbilstošas shēmas, parāda, kā $1.$ spēlētājs, sākot ar skaitļiem $4k+1$, $4k+2$, $4k+3$, $4k+4$, $(k\ge 2)$, var nonākt pie mazāka skaitļa. Izmantojot matemātisko indukciju, no šejienes seko uzdevuma apgalvojums.


# <lo-sample/> LV.TST.1994.9_12.5

Trīs vienādas riņķa līnijas krustojas vienā punktā $O$. To otrie krustpunkti (pa divām) ir $A$, $B$, $C$. Ar $\triangle$ apzīmējam trijstūri, kura malas katra pieskaras divām riņķa līnijām un kura iekšpusē atrodas visas trīs riņķa līnijas.

Pierādīt, ka $\triangle$ laukums ir vismaz $9$ reizes lielāks par trijstūra $ABC$ laukumu.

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

*Lemma 1.* Ja riņķa līniju centrus apzīmē ar $O_1$, $O_2$, $O_3$, tad $\triangle O_1O_2O_3=\triangle ABC$ (skat. 44.8. zīm.).

![](LV.TST.1994.9_12.5A.png){ width=200px }

44.8. zīm.

Tā kā $AO_3OO_2$ ir rombs, tad $AO_2=O_3O$ un $AO_2 \parallel O_3O$. Līdzīgi $BO_1=O_3O$ un $BO_1 \parallel O_3O$. Tāpēc $AO_2=BO_1$ un $AO_2 \parallel BO_1$; no šejienes $ABO_1O_2$ — paralelograms, un $AB$ ir paralēls un vienāds ar $O_2O_1$. Līdzīgi pierāda, ka $AC$ ir paralēls un vienāds ar $O_3O_1$ un $BC$ ir vienāds un paralēls ar $O_3O_2$.

*Lemma 2.* Ja $r$ ir kaut kāda trijstūra ievilktās riņķa līnijas rādiuss, bet $R$ — apvilktās riņķa līnijas rādiuss, tad $R \geq 2r$.

Apskatām trijstūri, ko veido malu viduspunkti. Tas ir līdzīgs sākotnējam trijstūrim ar līdzības koeficientu $\frac{1}{2}$. Tādēļ tā apvilktās riņķa līnijas rādiuss ir $\frac{R}{2}$. Ievilktā riņķa līnija ir mazākā no tām riņķa līnijām, kam ar katru malu ir kopējs punkts. Tādēļ $\frac{R}{2} \geq r$. Lemma pierādīta.

Var ievērot, ka trijstūris $\triangle$ ir līdzīgs trijstūrim $\triangle O_1O_2O_3$. To atbilstošās malas ir paralēlas. Tādēļ šo trijstūru laukumu attiecību var gūt kā to ievilkto riņķu rādiusu kvadrātu attiecību. Apzīmējam trijstūra $O_1O_2O_3$ ievilktās un apvilktās riņķa līnijas rādiusus ar $r$ un $R$.

Trijstūra $\triangle$ ievilktās riņķa līnijas rādiuss ir $r+R$. Tāpēc laukumu attiecība ir

$$
\left(\frac{R+r}{r}\right)^2 \geq \left(\frac{3r}{r}\right)^2=9.
$$
