# <lo-sample/> LV.NOL.1990.5.1

Kopā saliktas divas skalas. Iezīmes, kas uz pirmās skalas atbilst skaitļiem $10$ un $20$, atrodas pretī iezīmēm, kas uz otras skalas atbilst skaitļiem $15$ un $40$. Kādam skaitlim atbilst tā otrās skalas iezīme, kas atrodas pretī pirmās skalas iezīmei, kura attēlo skaitli $1000$? (Skat. 40.1. zīm.)

![](LV.NOL.1990.5.1.png){ width=250px }

40.1. zīm.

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

Ir jāaprēķina $100$-ais loceklis aritmētiskā progresijā, kuras pirmais loceklis ir $15$ un otrais $40$. Tātad diference ir $25$. Tas nozīmē, ka $100$-ais loceklis būs vienāds ar $15+(100-1)\cdot 25=2490$.


# <lo-sample/> LV.NOL.1990.5.2

Kādu skaitļu no $1$ līdz $100$ ieskaitot ir vairāk: tādu, kam ciparu summa ir pāra skaitlis, vai tādu, kam ciparu summa ir nepāra skaitlis?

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

Skaitļus sagrupēsim grupās: no $1$ līdz $9$, no $10$ līdz $19$, no $20$ līdz $29$, ..., no $90$ līdz $99$ un skaitlis $100$.

Visās grupās, izņemot pirmo un pēdējo ir vienāds skaits skaitļu, kuriem ciparu summa ir pāra vai nepāra; bet pirmajā un pēdējā grupās skaitļu, kuriem ciparu summa ir nepāra skaitlis ir par vienu lielāka, nekā skaitļu, kuriem ciparu summa ir pāra. Tātad kopīgais skaits skaitļu, kam ciparu summa ir nepāra skaitlis ir par $2$ lielāka, nekā skaitļu, kam ciparu summa ir pāra skaitlis.


# <lo-sample/> LV.NOL.1990.5.3

Ierakstīt tukšajās vietās pa viencipara skaitlim tā, lai visās trīs rindiņās un visās trīs kolonnās iegūtu pareizas vienādības. Pietiek parādīt vienu veidu, kā to izdarīt.

$$
\begin{array}{ccccccc}
[\ ] & - & [\ ] & + & [\ ] & = & 8 \\
+ & & \cdot & & : & & \\
[\ ] & \cdot & [2] & + & [\ ] & = & 7 \\
\cdot & & + & & + & & \\
[\ ] & \cdot & [\ ] & - & [\ ] & = & 4 \\
=8 & & =7 & & =2 & &
\end{array}
$$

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

To var izdarīt, piemēram, tā kā parādīts 40.4. zīmējumā.

![](LV.NOL.1990.5.3A.png){ width=150px }

40.4. zīm.


# <lo-sample/> LV.NOL.1990.5.4

Uzzīmēt $5$ nogriežņus tā, lai katram no tiem viens galapunkts atrastos kāda cita nogriežņa vidū, bet otrs galapunkts nepiederētu nevienam citam nogrieznim.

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

To var izdarīt, piemēram, tā, kā parādīts 40.5. zīmējumā.

![](LV.NOL.1990.5.4A.png){ width=200px }

40.5. zīm.


# <lo-sample/> LV.NOL.1990.5.5

Glāzē atradās melna kafija. Jānis nodzēra $1$ karoti un pielēja glāzē $1$ karoti piena, glāzi rūpīgi samaisot. Pēc tam viņš nodzēra $2$ karotes maisījuma un pielēja klāt $2$ karotes piena, glāzi rūpīgi samaisot; pēc tam -- nodzēra $3$ karotes maisījuma un pielēja klāt $3$ karotes piena. Pēc tam Jānis izdzēra visu glāzes saturu -- $7$ karotes. Ko Jānis izdzēra vairāk -- pienu vai kafiju? Par cik vairāk? Pamatojiet savu atbildi.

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

Kopējā glāzes ietilpība ir $7$ karotes. Jānis izdzēra $7$ karotes kafijas un $1+2+3=6$ karotes piena; tātad izdzēra vairāk kafiju, par $1$ karoti.


# <lo-sample/> LV.NOL.1990.6.1

Jānis izvēlējās $2$ skaitļus $a$ un $b$ un attēloja koordinātu plaknē punktus ar koordinātēm  
$(a,b),(a,-b),(-a,b),(-a,-b),(b,a),(b,-a),(-b,a),(-b,-a)$.

Cik dažādus punktus viņš ieguva?

Atbildiet uz jautājumu atkarībā no $a$ un $b$ vērtībām.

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

Ja $a=b=0$, tad tiek atzīmēts $1$ punkts.

Ja $a=0$, $b\ne 0$ vai $b=0$, $a\ne 0$, tad tiek atzīmēti $4$ punkti.

Ja $a=\pm b$, tad tiek atzīmēti $4$ punkti.

Pārējos gadījumos tiek atzīmēti $8$ punkti.


# <lo-sample/> LV.NOL.1990.6.2

Dots, ka
$$|x|=|y+z|,\ |y|=|x+z|,\ |z|=|x+y|.$$

Pierādīt, ka $x+y+z=0$.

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

Ja kaut vienā no vienādībām (piemēram $\left|x\right|=\left|y+z\right|$) skaitļu zīmes ir pretējas, tad uzreiz iegūstam prasīto vienādību: $-x=y+z \Rightarrow x+y+z=0$.

Ja visās vienādībās skaitļu zīmes ir vienādas, tad $x=y+z$, $y=x+z$, $z=x+y$; saskaitot šīs vienādības, iegūstam prasīto.


# <lo-sample/> LV.NOL.1990.6.3

Kādā mājā dzīvo tikai ģimenes. Katrā ģimenē ir tēvs, māte un vismaz viens bērns. Zināms, ka katrai meitenei ir brālis, un meiteņu nav mazāk kā zēnu. Vai pieaugušo šajā mājā var būt vairāk nekā bērnu?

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

Pieņemsim, ka ģimeņu skaits ir $n$. Katrā ģimenē ir vismaz viens dēls. Tātad zēnu skaits ir vismaz $n$. Tā kā meiteņu ir ne mazāk kā zēnu, tad kopā bērnu ir vismaz $2n$, bet vecāku ir tieši $2n$. Tātad pieaugušo mājā nav vairāk par bērniem.


# <lo-sample/> LV.NOL.1990.6.4

Atrodiet, pa kādām līnijām var salocīt 40.2. zīmējumā attēloto figūru, lai iegūtu kuba virsmu. Salokot daļas nedrīkst pārklāties. Locījuma līnijām nav noteikti jāsakrīt ar zīmējumā redzamajām.

![](LV.NOL.1990.6.4.png){ width=100px }

40.2. zīm.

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

Locījuma līnijas attēlotas 40.6. zīmējumā.

![](LV.NOL.1990.6.4A.png){ width=100px }

40.6. zīm.


# <lo-sample/> LV.NOL.1990.6.5

Plaknē novilktas $5$ taisnes. Katras divas no tām krustojas, un nekādas trīs neiet caur vienu punktu. Katrā no apgabaliem, kuros taisnes sadala plakni, ierakstām naturālu skaitli -- šī apgabala stūru skaitu. (Piemēram, 40.3. zīmējumā parādīts, kādi skaitļi būtu jāieraksta $3$ taišņu gadījumā.)

![](LV.NOL.1990.6.5.png){ width=200px }

40.3. zīm.

Vai var gadīties, ka, dažādos veidos izvēloties šīs $5$ taisnes, visu ierakstīto skaitļu summas atšķiras viena no otras?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Kopējais piecu taisņu krustpunktu skaits ir $10$. Katrs krustpunkts tiek ieskaitīts četros apgabalos. Tātad jebkurā gadījumā prasītā summa būs vienāda ar $40$.


# <lo-sample/> LV.NOL.1990.7.1

Dots, ka $a^2=b^2(b-c)$. Zināms, ka no skaitļiem $a$, $b$ un $c$ viens ir pozitīvs, viens negatīvs, bet viens -- nulle. Kurš skaitlis ir pozitīvs, kurš -- negatīvs, bet kurš -- nulle?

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

Ja $a=0$, tad $b=0$ vai $b=c$; bet tā ir pretruna.

Ja $b=0$, tad $a=0$; un atkal iegūta pretruna.

Tātad $c=0$; tagad no vienādības $a^2=b^3$ seko, ka $b>0$; līdz ar to $a<0$.


# <lo-sample/> LV.NOL.1990.7.2

Pierādīt, ka formula $\frac{1}{2}(x+y+|x-y|)$ izsaka lielāko no skaitļiem $x$ un $y$. Uzrakstīt formulu, kura izsaka mazāko no skaitļiem $x$ un $y$.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveUniversal,QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja $x\ge y$, tad $\frac{1}{2}\left(x+y+\left|x-y\right|\right)=\frac{1}{2}\left(x+y+x-y\right)=x=\max(x,y)$.

Ja $x<y$, tad $\frac{1}{2}\left(x+y+\left|x-y\right|\right)=\frac{1}{2}\left(x+y-x+y\right)=y=\max(x,y)$.

Formula, kas izsaka mazāko no skaitļiem, ir šāda: $\frac{1}{2}\left(x+y-\left|x-y\right|\right)$. Pierādījums ir analoģisks iepriekšējam.


# <lo-sample/> LV.NOL.1990.7.3

Vai kādam desmitstūrim $6$ diagonāles var krustoties vienā punktā?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Nē, nevar. Ja šīs diagonāles krustotos vienā punktā, tad tām būtu $12$ galapunktu, kas ir daudzstūra virsotnes; bet desmitstūrim ir tikai $10$ virsotnes.


# <lo-sample/> LV.NOL.1990.7.4

Skaitli $A$ pareizinot ar $3$, tā ciparu summa nemainās. Pierādīt, ka $A$ dalās ar $9$.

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

Apzīmēsim $3A=B$. Tā kā $B$ dalās ar $3$, tad arī $B$ ciparu summa $S(B)$ dalās ar $3$. Tā kā skaitļu $A$ un $B$ ciparu summas ir vienādas, tad arī skaitļa $A$ ciparu summa dalās ar $3$; tātad $A$ dalās ar $3$. Tas nozīmē, ka $B$ dalās ar $9$; tātad $B$ ciparu summa $S(B)$ dalās ar $9$ un arī skaitļa $A$ ciparu summa dalās ar $9$. Tātad $A$ dalās ar $9$.


# <lo-sample/> LV.NOL.1990.7.5

Kvadrāts sastāv no $13\times 13$ rūtiņām. Sagriezt to $5$ taisnstūros tā, lai iegūto taisnstūru visu $10$ malu garumi būtu dažādi. Griezumiem jāiet pa rūtiņu līnijām. Pietiek parādīt vienu veidu, kā to izdarīt.

<small>

* questionType:
* domain:
* _questionType: QTY_ConstructExample
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

To var izdarīt, piemēram, tā, kā parādīts 40.7. zīmējumā.

![](LV.NOL.1990.7.5A.png){ width=200px }

40.7. zīm.


# <lo-sample/> LV.NOL.1990.8.1

Dots četrstūris $ABCD$, kura diagonāles krustojas punktā $O$. Dots, ka trijstūri $AOB$ un $COD$ ir vienādi (pirmā virsotne atbilst pirmajai, otrā -- otrajai, trešā -- trešajai). Pierādīt, ka trijstūri $BOC$ un $DOA$ ir vienādi.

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

Skat. 40.8. zīmējumu.

![](LV.NOL.1990.8.1A.png){ width=250px }

40.8. zīm

No dotā seko, ka $\angle OAB=\angle OCD$; tātad nogriežņi $AB$ un $CD$ ir paralēli. Tāpat pierāda, ka nogriežņi $AD$ un $BC$ ir paralēli. Tātad $ABCD$ ir paralelograms. Tāpēc $BC=AD$, $\angle OAD=\angle OCB$, $\angle ODA=\angle OBC$; no šejienes seko trijstūru $BOC$ un $DOA$ vienādība.


# <lo-sample/> LV.NOL.1990.8.2

Vai no $12$ divniekiem, $14$ trijniekiem un $16$ pieciniekiem var izveidot vairākus reizinājumus, katrs no kuriem ir vesela skaitļa kvadrāts? Bet ja trijnieku būtu $13$? Reizinājumos jāizmanto visi skaitļi.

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

Jā, var; piemēram, $2^{12}=\left(2^6\right)^2$, $3^{14}=\left(3^7\right)^2$, $5^{16}=\left(5^8\right)^2$.

Ja trijnieku skaits būtu $13$, tad to izdarīt nevar, jo šo skaitļu reizinājumam jābūt kvadrātam, bet $2^{12}\cdot 3^{13}\cdot 5^{16}$ nav kvadrāts, jo pirmskaitlis $3$ ieiet šajā skaitlī nepāra pakāpē.


# <lo-sample/> LV.NOL.1990.8.3

Taisnleņķa trijstūrī $ABC$ punkti $P$ un $Q$ dala hipotenūzu $AB$ trijās vienādās daļās. Pierādīt, ka

$$CP^2+PQ^2+CQ^2=\frac{2}{3}AB^2.$$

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

Aplūkosim 40.9. zīmējumu.

![](LV.NOL.1990.8.3A.png){ width=250px }

40.9. zīm.

Novilksim perpendikulus $PY$ un $QX$ pret trijstūra katešu malām. Tad no Talesa teorēmas seko, ka $CY=\frac{2}{3}\cdot CA=\frac{2}{3}\cdot b$, $YP=\frac{1}{3}\cdot CB=\frac{1}{3}\cdot a$, $CX=\frac{2}{3}\cdot CB=\frac{2}{3}\cdot a$, $QX=\frac{1}{3}\cdot AC=\frac{1}{3}\cdot b$.

Tālāk, izmantojot Pitagora teorēmu, iegūstam:

$$
\begin{aligned}
CP^2+PQ^2+CQ^2
&=\left(\frac{2}{3}\cdot a\right)^2+\left(\frac{1}{3}\cdot b\right)^2+\left(\frac{1}{3}\cdot c\right)^2+\left(\frac{1}{3}\cdot a\right)^2+\left(\frac{2}{3}\cdot b\right)^2=\\
&=\frac{5}{9}\cdot\left(a^2+b^2\right)+\frac{1}{9}\cdot c^2=\frac{2}{3}\cdot c^2.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1990.8.4

Kādu mazāko daudzumu pirmskaitļu var izveidot no cipariem $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$, $9$, katru no tiem lietojot tieši vienu reizi? Atļauts lietot viencipara vai vairākciparu skaitļus, bet nedrīkst lietot darbības zīmes.

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Var izveidot $6$ pirmskaitļus: $2$, $3$, $5$, $41$, $67$, $89$.

Vairāk par $6$ pirmskaitļiem izveidot nevar. Ja pirmskaitļu būtu ne mazāk par $7$, tad vismaz $6$ no tiem būtu nepāra skaitļi (jo ir tikai viens pāra pirmskaitlis $2$). Bet mums ir tikai $5$ nepāra cipari, ar kuriem būtu jābeidzas nepāra skaitļiem.


# <lo-sample/> LV.NOL.1990.8.5

Uz tāfeles uzrakstīti $10$ skaitļi. Ar vienu gājienu atļauts nodzēst jebkurus $3$ no tiem (apzīmēsim nodzēstos skaitļus ar $a$, $b$ un $c$) un to vietā uzrakstīt skaitļus $2a-b+1$, $2b-c-1$, $2c-a+1$. Vai, daudzkārt atkārtojot šādus gājienus, var panākt, lai uz tāfeles būtu uzrakstīti tādi paši skaitļi kā sākumā?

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

Aplūkosim visu uzrakstīto skaitļu summu. Ievērosim, ka

$$
(2a-b+1)+(2b-c-1)+(2c-a+1)=(a+b+c)+1.
$$

Tāpēc katrā gājienā uzrakstīto skaitļu summa palielinās par $1$. Tas nozīmē, ka mēs nekad neiegūsim sākotnējo skaitļu komplektu.


# <lo-sample/> LV.NOL.1990.9.1

Atrisināt vienādojumu sistēmu

$$
\begin{cases}
x^2+y^2+x+y=50,\\
x^2+y^2+2x+3y=64.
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

Atņemot no otrā vienādojuma pirmo, iegūstam $x+2y=14$. Ievietojot $x=14-2y$ pirmajā vienādojumā, iegūstam $5y^2-57y+160=0$, no kurienes iegūstam atbildes: $x_1=4$, $y_1=5$ un $x_2=1,2$, $y_2=6,4$. Atbildes jāpārbauda.


# <lo-sample/> LV.NOL.1990.9.2

Izliekta četrstūra diagonāles sadala to četros trijstūros. Trijiem no tiem laukumi ir vienādi. Pierādīt, ka četrstūris ir paralelograms.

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

Aplūkosim 40.3. zīmējumu.

![](LV.NOL.1990.9.2A.png){ width=250px }

40.3. zīm.

Pieņemsim, ka $S_{AOB}=S_{BOC}=S_{COD}$. No trijstūru $AOB$ un $BOC$ laukumu vienādības seko, ka $AO=OC$. Trijstūriem $AOB$ un $BOC$ ir kopīgs augstums un vienādi laukumi; tātad arī vienādi pamati. Līdzīgi pierāda, ka $BO=OD$. Tas nozīmē, ka četrstūra $ABCD$ diagonāles krustojoties dalās uz pusēm; tātad tas ir paralelograms.


# <lo-sample/> LV.NOL.1990.9.3

Trīs pirmskaitļi veido aritmētisku progresiju ar diferenci $20$. Atrast šos pirmskaitļus.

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

Skaitļi $3$, $23$, $43$ apmierina uzdevuma nosacījumus. Pierādīsim, ka citu atrisinājumu nav.

Apzīmēsim dotos skaitļus ar $n$, $n+20$, $n+40$.

**(A)** Ja $n\equiv 0\pmod 3$, tad $n$ var būt pirmskaitlis tikai, ja $n=3$.

**(B)** Ja $n\equiv 1\pmod 3$, tad $n+20$ dalās ar $3$, un nav pirmskaitlis.

**(C)** Ja $n\equiv 2\pmod 3$, tad $n+40$ dalās ar $3$, un nav pirmskaitlis.


# <lo-sample/> LV.NOL.1990.9.4

Doti $69$ dažādi naturāli skaitļi, kas nepārsniedz $100$. Pierādīt, ka vienādojumam

$$
x+y+z=t
$$

eksistē tāds atrisinājums, kura visu mainīgo vērtības ir dotie skaitļi.

(Divu vai vairāku mainīgo vērtības var būt arī vienādas).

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

Apzīmēsim dotos skaitļus ar $x_1<x_2<\cdots<x_{69}$. No uzdevuma nosacījumiem seko, ka $x_1\le 32$. (Ja $x_1\ge 33$, tad $x_2\ge 34$, $x_3\ge 35,\ldots,x_{69}\ge 101$; tā ir pretruna).

Apskatīsim $67$ savā starpā atšķirīgus skaitļus $x_1+x_2,x_1+x_3,\ldots,x_1+x_{68}$ un $67$ savā starpā atšķirīgus skaitļus $x_{69}-x_2,x_{69}-x_3,\ldots,x_{69}-x_{68}$.

Tie visi atrodas intervālā no $1$ līdz $132$. Tā kā aplūkojamo skaitļu kopskaits ir $134$, tad kaut kādi divi no tiem ir vienādi; t.i. $x_1+x_i=x_{69}-x_j$. No šejienes iegūstam prasīto atrisinājumu $x_1+x_i+x_j=x_{69}$.


# <lo-sample/> LV.NOL.1990.9.5

Šaurleņķa trijstūrī $ABC$ punkts $O$ ir apvilktās riņķa līnijas centrs, bet $AA_1$ un $CC_1$ -- augstumi. Pierādiet, ka nogriežņi $OB$ un $A_1C_1$ ir savstarpēji perpendikulāri.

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

Skat. zīm. 40.4. zīm.

![](LV.NOL.1990.9.5A.png){ width=300px }

40.4. zīm.

No trijstūru $BAC$ un $BA_1C_1$ līdzības seko, ka $\angle BC_1A_1=\angle BCA$.

Novilksim perpendikulu $OY$ no punkta $O$ pret taisni $AB$. Tā kā $\angle BCA$ ir ievilktais leņķis, tad $\angle BOY=\frac{1}{2}\angle BOA=\angle BCA=\angle BC_1X$.

Tā kā leņķis $B$ trijstūriem $BYO$ un $BXC_1$ ir kopīgs, tad no divu leņķu vienādības seko, ka tie ir līdzīgi. Tātad $90^{\circ}=\angle BYO=\angle BXC_1$, no kurienes seko prasītais.


# <lo-sample/> LV.NOL.1990.10.1

Konstruēt zīmējumā 40.1. kuba $ABCDA_1B_1C_1D_1$ šķēlumu ar plakni, kas iet caur skaldņu $AA_1B_1B$ un $ABCD$ centriem un šķautnes $B_1C_1$ viduspunktu. Konstrukcijas gaitu pamatot.

![](LV.NOL.1990.10.1.png){ width=150px }

40.1. zīm.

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

Skat. 40.5. zīm.

![](LV.NOL.1990.10.1A.png){ width=200px }

40.5. zīm.

Viegli redzēt, ka taisne $XY$ paralēla plaknei $BB_1C_1C$. Tātad šķēluma līnija $PQ$ jāvelk paralēli $XY$ (t.i. paralēli $CB_1$). Apzīmējam $M=PQ\cap BC$. Velkam taisni $MY$. Tā pieder šķēluma plaknei. Tās krustpunktus ar nogriežņiem $AB$ un $CD$ apzīmējam atbilstoši ar $S$ un $R$. Velkam taisni $SX$. Tās krustpunktu ar nogriezni $A_1B_1$ apzīmējam ar $T$.

Prasītais šķēlums ir piecstūris $PQRST$.


# <lo-sample/> LV.NOL.1990.10.2

Dots, ka $\sin 17x=0$ un $\sin 3x=0$.

**(A)** Pierādīt, ka $\sin 4x=0$;

**(B)** Pierādīt, ka $\sin 1990x=0$.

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

**(A)** Tā kā $\sin 17x=0$ un $\sin 3x=0$, tad $17x=m\pi$ un $3x=n\pi$, kur $m$ un $n$ ir veseli skaitļi. No vienādības $3m=17n$ seko, ka $n$ dalās ar $3$, tātad $x$ ir vesels skaitlis, reizināts ar $\pi$. Tāpēc $\sin 4x=0$.

**(B)** Tā kā $x$ ir vesels skaitlis, reizināts ar $\pi$, tad $\sin nx=0$ visiem naturāliem $n$. Tāpēc arī $\sin 1990x=0$.


# <lo-sample/> LV.NOL.1990.10.3

Skaitļu virkne $(a_i)$ tiek definēta šādi:

$$a_1=19,\ a_2=90;\quad a_{n+2}=a_n+a_{n+1},\ \text{ja } n=1,\ 2,\ 3,\ldots.$$

Atrast skaitļu $a_{1989}$ un $a_{1990}$ lielāko kopīgo dalītāju.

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

Atzīmēsim lielākā kopīgā dalītāja pamatīpašību:

$$(a,b)=(a,b+ka),$$

kur $k$ -- patvaļīgs vesels skaitlis. Tātad

$$
\begin{aligned}
(a_{1989},a_{1990})&=(a_{1989},a_{1990}-a_{1989})=(a_{1989},a_{1988})=(a_{1989}-a_{1988},a_{1988})=\\
&(a_{1987},a_{1988})=\cdots=(a_1,a_2)=(19,90)=1.
\end{aligned}
$$


# <lo-sample/> LV.NOL.1990.10.4

Trijstūra $ABC$ iekšpusē ņemts punkts $P$. Taisņu $AP$, $BP$ un $CP$ krustpunkti ar malām $BC$, $AC$ un $AB$ ir attiecīgi $M$, $N$ un $K$.

Dots, ka punkti $A$, $K$, $M$ un $C$ atrodas uz vienas riņķa līnijas, un punkti $B$, $K$, $N$ un $C$ arī atrodas uz vienas riņķa līnijas. Pierādīt, ka $AM$, $BN$ un $CK$ ir trijstūra $ABC$ augstumi.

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

Aplūkosim 40.6. zīmējumu.

![](LV.NOL.1990.10.4A.png){ width=250px }

40.6. zīm.

Tā kā $AKMC$ -- ievilkts četrstūris, tad $\angle BKM=180^{\circ}-\angle AKM=\angle ACM$. Līdzīgi pierāda, ka $\angle AKN=\angle ACM$. No ievilkto leņķu īpašības seko, ka $\angle NKC=\angle NBC$ un $\angle MKC=\angle MAC$.

No teorēmas par krustojošos hordu nogriežņu reizinājumiem seko vienādības

$$AP\cdot PM=CP\cdot PK \quad \text{un} \quad CP\cdot PK=BP\cdot PN.$$

Tātad $AP\cdot PM=BP\cdot PN$ un $\dfrac{AP}{PN}=\dfrac{BP}{PM}$; tāpēc trijstūri $\triangle APN$ un $\triangle BPM$ ir līdzīgi un $\angle PAN=\angle PBM$. No šejienes $\angle AKC=\angle BKC=90^{\circ}$ un $CK$ ir augstums.

Tā kā $\angle PAN=\angle PKN$, tad ap četrstūri $AKPN$ var apvilkt riņķa līniju; tāpēc $\angle ANP=180^{\circ}-\angle AKP=90^{\circ}$ un arī $BN$ ir augstums.

Līdzīgi pierāda, ka $AM$ ir augstums.


# <lo-sample/> LV.NOL.1990.10.5

Uz tāfeles uzrakstīti vairāki skaitļi, kas nav nulle. Ar vienu gājienu atļauts izvēlēties jebkurus divus uzrakstītos skaitļus (apzīmēsim tos ar $a$ un $b$), tos nodzēst un to vietā uzrakstīt skaitļus $a+\frac{b}{2}$ un $b-\frac{a}{2}$.

Vai var gadīties, ka pēc vairākkārtējas šādu gājienu izpildes uz tāfeles ir uzrakstīti tie paši skaitļi, kas sākumā?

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

Pēc viena gājiena visu uzrakstīto skaitļu kvadrātu summa palielinās par

$$\left(a+\frac{b}{2}\right)^2+\left(b-\frac{a}{2}\right)^2-a^2-b^2=\frac{1}{4}(a^2+b^2),$$

t.i. par nenegatīvu skaitli. Tā kā sākumā neviens skaitlis nav $0$, tad pirmajā gājienā šī summa pieaug; tālāk tā nesamazinās. Tātad atgriezties pie izejas pozīcijas nav iespējams.


# <lo-sample/> LV.NOL.1990.11.1

Vai eksistē tādi polinomi $P(x)$, $G(x)$ un $F(x)$, kas nav konstantes un kas apmierina sakarības
$$
P'(x)=G(x),\quad G'(x)=F(x),\quad F'(x)=P(x)?
$$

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

Nē, neeksistē. Polinoma $F(x)$ pakāpi apzīmēsim $\deg F(x)$. Ja polinoms $F(x)$ nav konstante, tad tā atvasinājuma pakāpe ir par $1$ mazāka nekā polinoma $F(x)$ pakāpe. Tad no dotajām vienādībām iegūstam

$$\deg P(x)=\deg F(x)-1=\deg G(x)-2=\deg P(x)-3.$$

Iegūta pretruna.


# <lo-sample/> LV.NOL.1990.11.2

Plaknes $\alpha$ un $\beta$ šķeļas pa taisni $t$. Plaknē $\alpha$ dots trijstūris $\triangle A_1B_1C_1$, tā malas $A_1B_1$ iekšējs punkts $Q_1$ un trijstūra iekšējs punkts $P_1$; plaknē $\beta$ dots trijstūris $\triangle A_2B_2C_2$. Ir zināms, ka šie trijstūri iegūti, ortogonāli projicējot plaknēs $\alpha$ un $\beta$ kādu telpā esošu trijstūri $\triangle ABC$, bet $Q_1$ un $P_1$ iegūti, ortogonāli projicējot plaknē $\alpha$ malas $AB$ iekšēju punktu $Q$ un trijstūra $\triangle ABC$ iekšēju punktu $P$.

Kā ar cirkuli un lineālu konstruēt

**(A)** $Q$ ortogonālo projekciju $Q_2$ plaknē $\beta$,

**(B)** $P$ ortogonālo projekciju $P_2$ plaknē $\beta$?

Ne trijstūris $\triangle ABC$, ne punkti $Q$ un $P$ nav mums pieejami. Visas konstrukcijas drīkst izdarīt tikai plaknēs $\alpha$ un $\beta$; tajās drīkst izmantot taisni $t$. Doto trijstūru malas nav perpendikulāras taisnei $t$.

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

**(A)** Ja no $Q_1$ un meklējamā punkta $Q_2$ attiecīgi plaknēs $\alpha$ un $\beta$ novilkts perpendikuls pret taisni $t$, tad to pamati atradīsies vienā punktā -- tajā, kur uz taisnes $t$ projicēsies punkts $Q$. Tas seko no trīs perpendikulu teorēmas. Tāpēc konstrukcijas gaita ir sekojoša:

1) velkam no $Q_1$ perpendikulu $Q_1Q_0$ plaknē $\alpha$ pret taisni $t$,

2) no punkta $Q_0$ plaknē $\beta$ velkam perpendikulu pret taisni $t$; tā krustpunkts ar $A_2B_2$ ir $Q_2$.

**(B)** Konstrukcijas gaita ir sekojoša.

1) Plaknē $\alpha$ atrodam $M_1=A_1P_1 \cap C_1B_1$ un $N_1=C_1P_1 \cap A_1B_1$.

2) No $M_1$ un $N_1$ velkam perpendikulus pret taisni $t$; to pamatus apzīmēsim ar $M_0$ un $N_0$.

3) Plaknē $\beta$ no $M_0$ un $N_0$ velkam perpendikulus pret taisni $t$ līdz to krustpunktiem $M_2$ un $N_2$ attiecīgi ar $B_2C_2$ un $A_2B_2$.

4) Tad $P_2=A_2M_2 \cap C_2N_2$.


# <lo-sample/> LV.NOL.1990.11.3

Trijstūra $\triangle ABC$ iekšpusē ņemts punkts $P$. Dots, ka $AC=AP$, $PB=PC$ un $\angle ACB=2\angle ABC$. Pierādīt, ka stars $AP$ dala leņķi $\angle BAC$ divās daļās, no kurām viena ir divas reizes lielāka par otru.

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

Papildinām trijstūri $ABC$ līdz vienādsānu trapecei $ABCD$; tad $P$ atrodas uz tās simetrijas ass (skat. 40.7. zīm.).

![](LV.NOL.1990.11.3A.png){ width=250px }

40.7. zīm.

Apzīmējam $\angle ABC=\alpha$; tad $\angle BCA=2\alpha$, $\angle DAC=180^{\circ}-2\alpha$. Tā kā $\angle DAB=\angle ABC=\alpha$, tad $\angle BAC=180^{\circ}-3\alpha$.

No vienādības $\angle DBA=\angle DBC-\angle ABC=\angle ACB-\angle ABC=2\alpha-\alpha=\alpha=\angle DAB$ seko, ka trijstūris $BDA$ ir vienādsānu; tātad $BD=DA$. No šejienes seko, ka trijstūris $PDA$ ir regulārs ($PA=PD$ no simetrijas; $PA=AC=BD=DA$); tātad $\angle BAP=60^{\circ}-\alpha=\frac{1}{3}\angle BAC$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.NOL.1990.11.4

Atrisināt vienādojumu sistēmu
$$
\begin{cases}
x^{x+y}=y^3,\\
y^{x+y}=x^6\cdot y^3.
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

Vienādojumu sistēmu pārveidojam formā

$$
y=x^{\frac{6}{x+y-3}}.
$$

Tātad $x^{\frac{x+y}{3}}=x^{\frac{6}{x+y-3}}$.

Ja $x=1$, tad no dotās sistēmas seko, ka arī $y=1$.

Ja $x\ne 1$, tad $\frac{x+y}{3}=\frac{6}{x+y-3}$; apzīmējot $x+y=t$ un atrisinot vienādojumu $\frac{t}{3}=\frac{6}{t-3}$, iegūstam $x+y=-3$ vai $x+y=6$.

1) Ja $x+y=-3$, tad atrisinājumu pozitīvos skaitļos nav.

2) Ja $x+y=6$, tad iegūstam vienādojumu sistēmu
$$
\begin{cases}
x^6=y^3,\\
y^6=x^6\cdot y^3,\\
x+y=6
\end{cases}
\Longleftrightarrow
\begin{cases}
x^2=y,\\
x+y=6
\end{cases}
\Longrightarrow
\begin{cases}
y=x^2,\\
x^2+x-6=0.
\end{cases}
$$

Tās atrisinājumi ir $x=2;\ y=4$ un $x=-3;\ y=9$ (neder, jo $x<0$).

Atrisinājumi ir jāpārbauda.

Atbilde: $\{(1,1),(2,4)\}$.


# <lo-sample/> LV.NOL.1990.11.5

Pierādīt, ka starp četriem pēc kārtas ņemtiem naturāliem skaitļiem vismaz viens nav ne vesela skaitļa kvadrāts, ne kubs, ne cita pakāpe, augstāka par pirmo.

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

No četriem pēc kārtas ņemtiem skaitļiem viens, dalot ar $4$, dod atlikumu $2$. Tātad tas dalās ar $2$, bet nedalās ar $4$; tātad nav naturāla skaitļa pakāpe, jo naturāla skaitļa $k$-tā pakāpe satur katru pirmreizinātāju vismaz $k$ reizes.


# <lo-sample/> LV.NOL.1990.12.1

Dots, ka $\sin x+\cos x<0$. Pierādīt, ka $\sin^3 x+\cos^3 x<0$.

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

Apzīmēsim $\sin x=a$ un $\cos x=b$. Dots, ka $a+b<0$; jāpierāda, ka $a^3+b^3<0$. Tiešām
$$
a+b<0 \Longrightarrow a<-b \Longrightarrow a^3<(-b)^3 \Longrightarrow a^3+b^3<0.
$$


# <lo-sample/> LV.NOL.1990.12.2

Dots, ka $a+b=c+d$ un $a^2+b^2=c^2+d^2$. Pierādīt, ka $a^{1990}+b^{1990}=c^{1990}+d^{1990}$.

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

Atrisinot vienādojumu sistēmu
$$
\begin{cases}
a+b=c+d,\\
a^2+b^2=c^2+d^2
\end{cases}
$$
(uzskatām $a$ un $b$ par mainīgajiem), iegūstam, ka $a=c$, $b=d$ vai $a=d$, $b=c$.

Abos gadījumos prasītā vienādība izpildās.


# <lo-sample/> LV.NOL.1990.12.3

Divas riņķa līnijas $\omega_1$ un $\omega_2$ atrodas viena ārpus otras. Novilkta taisne caur to centriem; tās krustpunktus ar $\omega_1$ un $\omega_2$, kas atrodas vistālāk viens no otra, apzīmējam attiecīgi ar $M$ un $N$. No $M$ novilktas divas pieskares riņķa līnijai $\omega_2$, no $N$ -- divas pieskares riņķa līnijai $\omega_1$. Riņķa līnijas $\omega_1$ iekšpusē konstruēta riņķa līnija $\omega_3$, kas pieskaras $\omega_1$ un abām no $M$ novilktajām pieskarēm; līdzīgi $\omega_2$ iekšpusē konstruēta riņķa līnija $\omega_4$, kas pieskaras $\omega_2$ un abām no $N$ novilktajām pieskarēm. Pierādīt, ka $\omega_3$ un $\omega_4$ rādiusi ir vienādi (skat. 40.2. zīm.).

![](LV.NOL.1990.12.3.png){ width=300px }

40.2. zīm.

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

![](LV.NOL.1990.12.3A.png){ width=300px }

40.8. zīm.

Riņķa līnijas $\omega_3$ un $\omega_2$ ir homotētiskas ar homotētijas centru punktā $M$. No šejienes seko vienādība
$$
\frac{r_3}{r_2}=\frac{MX}{MN}.
$$
Līdzīgi seko vienādība
$$
\frac{r_1}{r_4}=\frac{MN}{YN}.
$$

Tā kā $YN=2r_2$ un $MX=2r_1$, tad
$$
\frac{MX}{YN}=\frac{r_1}{r_2}.
$$

Sareizinot iegūtās vienādības, iegūstam
$$
\frac{r_3}{r_2}\cdot\frac{r_1}{r_4}
=
\frac{MX}{MN}\cdot\frac{MN}{YN}
=
\frac{MX}{YN}
=
\frac{r_1}{r_2}.
$$
Tātad $r_3=r_4$.


# <lo-sample/> LV.NOL.1990.12.4

Dots, ka $0<\alpha<\frac{\pi}{2}$, $n$ -- naturāls skaitlis. Pierādīt, ka

$$
\frac{\alpha}{n}\cdot\left(\sin\frac{\alpha}{n}+\sin\frac{2\alpha}{n}+\sin\frac{3\alpha}{n}+\cdots+\sin\frac{n\alpha}{n}\right)>1-\cos\alpha.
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

Apskatām funkcijas $y=\sin t$ grafiku intervālā $t\in[0,\alpha]$.

![](LV.NOL.1990.12.4A.png){ width=300px }

40.8. zīm.

Pierādāmā nevienādība izsaka faktu, ka pakāpienveida figūras laukums lielāks par laukumu zem funkcijas grafika, kas ir vienāds ar $\int_0^\alpha \sin t\cdot dt=1-\cos\alpha$. Protams, šeit tiek izmantots fakts, ka funkcija $y=\sin t$ dotajā intervālā ir augoša.


# <lo-sample/> LV.NOL.1990.12.5

Trijstūra piramīdas visas šķautnes ir vienāda garuma. Katra šķautne ar $2$ punktiem sadalīta $3$ vienādās daļās. Caur katru dalījuma punktu novilktas $2$ plaknes, paralēlas tām piramīdas skaldnēm, kuras šo punktu nesatur. Cik daļās šīs plaknes sadala piramīdu? Kas tās ir par daļām?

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

Rodas $11$ regulāras trijstūra piramīdas un $4$ regulāri oktaedri. Visām daļām šķautņu garumi ir trešdaļa no dotās piramīdas šķautnes garuma.
