# <lo-sample/> LV.TST.1999.9_12.1

Atrast vislielāko tādu konstanti $C$, ka visiem pozitīviem $x_1, x_2, \ldots, x_{10}$ izpildās nevienādība

$$
\frac{x_1}{x_{10}+x_2}+\frac{x_2}{x_1+x_3}+\frac{x_3}{x_2+x_4}+\cdots+\frac{x_9}{x_8+x_{10}}+\frac{x_{10}}{x_9+x_1}\ge C.
$$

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

Palielinot daļu saucējus līdz $x_1+x_3+x_5+x_7+x_9$ vai $x_2+x_4+x_6+x_8+x_{10}$, iegūstam

$$
\frac{x_1}{x_{10}+x_2}+\frac{x_2}{x_1+x_3}+\frac{x_3}{x_2+x_4}+\cdots+\frac{x_9}{x_8+x_{10}}+\frac{x_{10}}{x_9+x_1}>
$$

$$
\frac{x_1+x_3+x_5+x_7+x_9}{x_2+x_4+x_6+x_8+x_{10}}+\frac{x_2+x_4+x_6+x_8+x_{10}}{x_1+x_3+x_5+x_7+x_9}=
$$

$$
\frac{N}{P}+\frac{P}{N}\ge 2.
$$

Tātad par skaitli $C$ var izvēlēties $2$. Pierādīsim, ka izteiksme var kļūt cik patīk tuva skaitlim $2$; skaidrs, ka tādā gadījumā $C$ nevar būt lielāks par $2$.

Izvēlēsimies lielu skaitli $M$ un

$x_1=1$, $x_2=M$, $x_3=M^2$, $\ldots$, $x_8=M^7$, $x_9=M^8$, $x_{10}=M^8$. Tad vajadzīgais tiek sasniegts.


# <lo-sample/> LV.TST.1999.9_12.2

Uz trijstūra $ABC$ malām $AB$, $BC$, $CA$ ņemti atbilstoši punkti $K$, $L$, $M$ tā, ka

$$
\frac{AK}{KB}=\frac{BL}{LC}=\frac{CM}{MA}=\frac{1}{2}.
$$

Ap trijstūriem $AKM$, $BLK$, $CML$ apvilkto riņķu rādiusi ir vienādi. Pierādīt, ka arī tajos ievilkto riņķu rādiusi ir vienādi.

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

Pierādām, ka trijstūris $ABC$ ir regulārs, no kā seko uzdevuma apgalvojums.

![](LV.TST.1999.9_12.2A.png){ width=200px }

49.10. zīm.

Ja minēto rādiusu garums ir $R$, tad

$$
KM=2R\sin A
$$

$$
KL=2R\sin B
$$

$$
LM=2R\sin C;
$$

tāpēc $KM:KL:LM=\sin A:\sin B:\sin C=a:b:c$. Tad $\triangle LMK$ līdzīgs ar $\triangle ABC$.

Tā kā saskaņā ar formulu $S=\frac{1}{2}ab\sin\gamma$, tad $S_{AMK}=S_{CLM}=S_{BKL}=\frac{2}{9}S_{ACB}$, un $S_{LMK}=\frac{1}{3}S_{ABC}$. Tāpēc līdzības koeficients ir $\frac{1}{\sqrt{3}}$.

No kosinusu teorēmas trijstūrim $ABC$ $a^2=b^2+c^2-2bc\cos A$.

No kosinusu teorēmas trijstūrim $AKM$ $\left(\frac{1}{\sqrt{3}}a\right)^2=\left(\frac{2b}{3}\right)^2+\left(\frac{c}{3}\right)^2-2\cdot\frac{2b}{3}\cdot\frac{c}{3}\cdot\cos A$.

Tātad $2bc\cos A=b^2+c^2-a^2$ un $2bc\cos A=\frac{1}{2}\left(4b^2+c^2-3a^2\right)$. Tāpēc $2b^2+2c^2-2a^2=4b^2+c^2-3a^2$ un $a^2+c^2=2b^2$. Līdzīgi iegūstam $a^2+b^2=2c^2$ un $b^2+c^2=2a^2$. No šīm vienādībām seko, ka $a=b=c$.


# <lo-sample/> LV.TST.1999.9_12.3

Funkcija $f(x)$ definēta visiem $x\ne 0$, tās vērtības ir reāli skaitļi. Zināms, ka

$$
f(x)=x\cdot f\left(\frac{1}{x}\right), \text{ ja } x\ne 0 \text{ un}
$$

$$
f(x)+f(y)=1+f(x+y), \text{ ja } x\ne 0,\ y\ne 0,\ x+y\ne 0.
$$

Atrast funkciju $f$.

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

Viegli redzēt, ka

$$
\begin{aligned}
2f(x)&=2x f\left(\frac{1}{x}\right)=x\cdot\left(f\left(\frac{1}{x}\right)+f\left(\frac{1}{x}\right)\right)=\\
&=x\cdot\left(1+f\left(\frac{2}{x}\right)\right)=x\cdot\left(1+\frac{2}{x}f\left(\frac{x}{2}\right)\right)=\\
&=x+2f\left(\frac{x}{2}\right)=x+\left(f\left(\frac{x}{2}\right)+f\left(\frac{x}{2}\right)\right)=x+1+f(x).
\end{aligned}
$$

Tātad $f(x)=x+1$. Nepieciešama pārbaude.


# <lo-sample/> LV.TST.1999.9_12.4

Kopā $A$ ir $n$ elementi, $n\ge 6$. Dotas kaut kādas sešas dažādas $A$ apakškopas; katrā no tām ir $3$ elementi. Pierādīt, ka $A$ elementus var nokrāsot baltā un melnā krāsā (katru elementu – vienā krāsā), lai neviens no $6$ dotajām apakškopām nebūtu vienkrāsaina. (Ja vispārīgais gadījums rada grūtības, apskatiet tikai gadījumu, kad $n=6$.)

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

Apskatām gadījumu $n=6$. Kopai $A$ ir $C_6^3=\frac{6\cdot 5\cdot 4}{1\cdot 2\cdot 3}=20$ triju elementu apakškopas. Tā kā $20>6\cdot 2$, tad eksistē tāda triju elementu apakškopa $T$, kas atšķiras gan no visām sešām dotajām apakškopām, gan no to papildinājumiem: tātad šķeļas gan ar katru no $6$ dotajām apakškopām, gan ar katru no to papildinājumiem. Ja $T$ elementus nokrāso baltus, bet $T$ papildinājuma elementus – melnus, vajadzīgais ir iegūts.

Apgalvojumu tālākajām $n$ vērtībām pierādīsim ar matemātisko indukciju.


# <lo-sample/> LV.TST.1999.9_12.5

Skaitļu virkni $a_1, a_2, a_3, \ldots$ veido sekojoši:

$a_1=99$;

$a_{n+1}=a_n+p(a_n)$, kur ar $p(x)$ apzīmēts lielākais pirmskaitlis, ar kuru dalās $x$.

Aprēķināt $a_{1999}$.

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

Viegli pārbaudīt, ka

$$
\begin{aligned}
a_1&=99;\\
a_2&=99+11=110;\\
a_3&=110+11=121=11^2;\\
a_4&=11^2+11=11\cdot 12;\\
a_5&=11\cdot 12+11=11\cdot 13;\\
a_6&=11\cdot 13+13=12\cdot 13;\\
a_7&=12\cdot 13+13=13^2.
\end{aligned}
$$

*Lemma.* Ja $a_x=p^2$, $p$ – pirmskaitlis, un nākamais pirmskaitlis aiz $p$ ir $q$, tad $a_{x+2(q-p)}=q^2$.

*Pierādījums.* Ja $a_x=p^2$, tad $a_{x+1}=p^2+p=p(p+1)$. Skaitļa $p+1$ pirmreizinātāji ir mazāki par $p$, tāpēc $a_{x+2}=p(p+1)+p=p(p+2)$. Skaitļa $p+2$ pirmreizinātāji ir mazāki par $p$, tāpēc $a_{x+3}=p(p+2)+p=p(p+3)$.

Arī tālāk lielākais pieskaitāmais pirmreizinātājs būs $p$, kamēr mēs iegūsim $a_{x+(q-p)}=p\cdot q$. Tālāk $q-p$ reizes tiks pieskaitīts $q$, kamēr iegūsim $a_{x+2(q-p)}=q^2$.

Lemma pierādīta.

No lemmas izriet: ja $p_1<p_2<\ldots<p_k$ ir augoša visu pirmskaitļu virkne (sākot ar kaut kādu $p_1$), un $a_x=p_1^2$, tad $a_{x+2(p_2-p_1)}=p_2^2$, utt.,

$$
a_{x+2(p_k-p_1)}=p_k^2.
$$

Tā kā $a_3=11^2$, $a_{1999}=a_{3+2(1009-11)}$ un gan $11$, gan $1009$ ir pirmskaitļi, iegūstam $a_{1999}=1009^2$.
