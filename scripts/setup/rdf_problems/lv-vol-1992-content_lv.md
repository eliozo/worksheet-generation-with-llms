# <lo-sample/> LV.VOL.1992.9.1

Atrisināt vienādojumu

$$x^2+x=\frac{2}{x^2+x+1}.$$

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

Apzīmējam $x^2+x=y$; iegūstam vienādojumu $y=\frac{2}{y+1}$, no kurienes seko $y_1=-2$ un $y_2=1$. Risinot vienādojumu $x^2+x=-2$, atrisinājumu nav; risinot vienādojumu $x^2+x=1$, iegūstam atrisinājumus $x_{1,2}=\frac{-1\pm\sqrt{5}}{2}$.


# <lo-sample/> LV.VOL.1992.9.2

Pirmajā martā $10$ veikalos šokolādi “Ezis” pārdeva par vienādu cenu. Pēc tam katru dienu katrā veikalā cenu paaugstināja vai nu divas, vai trīs reizes. Šodien visas cenas ir dažādas. Pierādīt, ka šodien lielākā cena vismaz $27$ reizes pārsniedz mazāko.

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

Pieņemsim, ka $1.$ martā šokolādes cena bija $1$, un cenas tika paaugstinātas $n$ dienas. Ja kādā veikalā cena $x$ dienas paaugstinājās $2$ reizes, bet $n-x$ dienas – $3$ reizes, tad šokolādes cena šajā veikalā pašreiz ir $2^x\cdot 3^{n-x}=\left(\frac{2}{3}\right)^x\cdot 3^n$. Reizinātājs $3^n$ visiem $10$ veikaliem ir kopīgs, tātad reizinātājiem $\left(\frac{2}{3}\right)^x$ jāatšķiras. Tātad jāatšķiras atbilstošajiem kāpinātājiem $x$, kas ir veseli nenegatīvi skaitļi. Tā kā to pavisam ir $10$, tad lielākais kāpinātājs pārsniedz mazāko vismaz par $9$. Atbilstošo cenu attiecība ir vismaz $\left(\frac{3}{2}\right)^9=\left(\frac{27}{8}\right)^3>3^3=27$.


# <lo-sample/> LV.VOL.1992.9.3

Jānim ir vairākas apaļas senlaiku monētas; nevienas monētas diametrs nepārsniedz $10\ \mathrm{cm}$. Viņš tās glabā plakanā taisnstūra kastītē ar izmēriem $30\ \mathrm{cm}\times70\ \mathrm{cm}$; monētas novietotas vienā slānī. Andris uzdāvināja viņam vienu monētu ar diametru $25\ \mathrm{cm}$. Pierādīt, ka tagad Jānis monētas var novietot vienā slānī kastītē ar izmēriem $55\ \mathrm{cm}\times55\ \mathrm{cm}$.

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

Apskatām 42.1. zīmējumu.

![](LV.VOL.1992.9.3A.png){ width=300px }

42.1. zīm.

Sākotnējā kastīte ir $ACDG$, jaunā – $ABLJ$. Monētas tiek pārvietotas uz jauno kastīti šādi:

**(A)** Tās monētas, kas vecajā kastītē neiziet ārpus $ABEG$, atstājam uz vietas.

**(B)** Pārējās monētas atrodas taisnstūrī $XCDY$, jo to diametrs nepārsniedz $10$ cm. Tās pārvietojam uz tāda paša izmēra taisnstūra $ELKF$.

**(C)** Jauno monētu ievietojam kvadrātā $GFKJ$.


# <lo-sample/> LV.VOL.1992.9.4

Pusriņķa diametrs ir $AB$; uz tā pagarinājuma aiz punkta $B$ ņemts punkts $C$ un no tā novilkta pieskare $CN$. Pierādīt, ka leņķa $\angle CAN$ bisektrise atšķeļ no $\triangle ANB$ vienādsānu taisnleņķa trijstūri.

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

Aplūkojam 42.2. zīmējumu.

![](LV.VOL.1992.9.4A.png){ width=350px }

42.2. zīm.

Tā kā $AB$ ir pusriņķa diametrs, tad $\angle ANB=90^{\circ}$. Apzīmējam $\angle NCS=\angle SCA=\alpha$; tad $\angle NOC=90^{\circ}-2\alpha$, $\angle AON=90^{\circ}+2\alpha$ un, tā kā $AON$ ir vienādsānu trijstūris, tad $\angle ANO=45^{\circ}-\alpha$. Savukārt $\angle NTC=90^{\circ}-\alpha$ un $\angle STN=90^{\circ}+\alpha$. Tāpēc no $\triangle RTN$ iegūstam $\angle NRT=180^{\circ}-\angle STN-\angle ANO=180^{\circ}-(90^{\circ}+\alpha)-(45^{\circ}-\alpha)=45^{\circ}$.

Tātad taisnleņķa trijstūrī $RNV$ viens no šaurajiem leņķiem ir $45^{\circ}$; tātad tas ir vienādsānu trijstūris.


# <lo-sample/> LV.VOL.1992.9.5

Doti $n$ akmeņi ar masām $1\ \mathrm{kg}$, $2\ \mathrm{kg}$, $3\ \mathrm{kg}$, $\ldots$, $n\ \mathrm{kg}$. Kādām $n$ vērtībām tos var sadalīt divās kaudzēs ar vienādām masām? (Akmeņus skaldīt nedrīkst)

<small>

* questionType:
* domain:
* _questionType: QTY_FindAll
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Masu summa ir $1+2+\cdots+n=\frac{n(n+1)}{2}$. Acīmredzot nepieciešamais nosacījums ir, lai šī summa būtu pāra skaitlis. $\frac{n(n+1)}{2}$ ir pāra skaitlis, ja $n=4t$ vai $n=4t+3$.

Pierādīsim, ka minētais nosacījums ir arī pietiekamais.

To viegli pierādīt ar matemātisko indukciju, parādot bāzes piemērus, ja $t=0$, un pievienojot pa $4$ akmeņiem: $k$ un $(k+3)$ pievienojot vienai kaudzei, bet $(k+1)$ un $(k+2)$ -- otrai kaudzei.


# <lo-sample/> LV.VOL.1992.10.1

Trīs skaitļi veido aritmētisku progresiju, un to kvadrāti arī veido aritmētisku progresiju (tai pašā kārtībā). Pierādīt, ka visi skaitļi ir vienādi savā starpā.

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

Apzīmējam skaitļus ar $a, a+d, a+2d$. No vienādības $a^2+(a+2d)^2=2(a+d)^2$ viegli seko, ka $d=0$.


# <lo-sample/> LV.VOL.1992.10.2

Dots izliekts četrstūris $ABCD$. Caur diagonāļu $AC$ un $BD$ viduspunktiem vilktas taisnes paralēli attiecīgi $BD$ un $AC$; tās krustojas punktā $O$. Pierādīt, ka nogriežņi, kas savieno $O$ ar $ABCD$ malu viduspunktiem, sadala $ABCD$ četrās daļās ar vienādiem laukumiem.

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

Apzīmēsim figūras $F$ laukumu ar $[F]$.

![](LV.VOL.1992.10.2A.png){ width=350px }

42.3. zīm.

Tā kā trijstūri $\triangle KLD$ un $\triangle CAD$ ir homotētiski ar centru $D$ un koeficientu $2$, tad

$$
[KLD]=\frac{1}{4}[CAD].
$$

Tā kā $OM \parallel CA$ un $KL \parallel CA$, tad $OM \parallel KL$. No šejienes $[KLO]=[KLM]$.

Trijstūri $\triangle KLM$ un $\triangle CAB$ ir homotētiski (centrs $D$, koeficients $2$). Tātad

$$
[KLO]=[KLM]=\frac{1}{4}[CAB].
$$

No šejienes $[OKDL]=[KLD]+[KLO]=\frac{1}{4}([CAD]+[CAB])=\frac{1}{4}[ABCD]$.

Apgalvojumus par citām četrstūra daļām pierāda līdzīgi.


# <lo-sample/> LV.VOL.1992.10.3

Skaitļu virkni veido šādi:  
$a_1=1,\quad a_{n+1}=3a_n+1,\quad (n=1,2,3,\ldots).$  
Noskaidrot, vai $a_{1000}$ dalās ar $11$.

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

Uzrakstām šo virkni pēc moduļa $11$: $1, 4, 2, 7, 0, 1, \ldots$. Šī virkne ir periodiska ar perioda garumu $5$. Redzam, ka $a_{1000}=a_{5n}$ dalās ar $11$.


# <lo-sample/> LV.VOL.1992.10.4

Dots fiksēts leņķis ar virsotni $O$. Uz tā malām izvēlamies pa punktam $A$ un $B$ tā, ka $OA+OB=1$. Pierādīt, ka visas ap šādi iegūtiem trijstūriem $AOB$ apvilktās riņķa līnijas iet caur vienu fiksētu punktu, kas atšķiras no $O$.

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

Atliekam uz leņķa malām $OA_0=OB_0=\frac{1}{2}$. Novelkam punktos $A_0$ un $B_0$ perpendikulus pret leņķa malām, uz kurām tie atrodas; to krustpunkts $R$ atrodas uz leņķa $\angle A_0OB_0$ bisektrises (skat. 42.4. zīm.).

![](LV.VOL.1992.10.4A.png){ width=300px }

42.4.zīm.

No vienādībām $OA+OB=1$ un $OA_0+OB_0=1$ seko, ka $AA_0=BB_0$. Tātad trijstūri $\triangle ARA_0$ un $\triangle BRB_0$ ir vienādi. No šejienes seko, ka $\angle OAR+\angle OBR=180^{\circ}$. Tātad ap četrstūri $OARB$ var apvilkt riņķa līniju. Tas nozīmē, ka visas aplūkojamās riņķa līnijas iet caur fiksētu punktu $R$.


# <lo-sample/> LV.VOL.1992.10.5

Apskatām plaknē slēgtu lauztu līniju, kurai katri divi blakus posmi ir savstarpēji perpendikulāri un posmu garumi ir $1,2,3,\ldots,n$ (tieši šādā secībā). Vai tāda lauzta līnija iespējama, ja

**(A)** $n=8$,

**(B)** $n=13$,

**(C)** $n=14$,

**(D)** $n=12$.

<small>

* questionType:
* domain:
* _questionType:A: QTY_DecideExistence
* _questionType:B: QTY_DecideExistence
* _questionType:C: QTY_DecideExistence
* _questionType:D: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

**(A)** Jā, skat. 42.5. zīmējumu.

![](LV.VOL.1992.10.5A.png){ width=150px }

42.5. zīm.

**(B)** Nē. Tā kā horizontālie un vertikālie posmi novietojas pamīšus, tad to skaitiem jābūt vienādiem, tātad posmu skaitam jābūt pāra skaitlim.

**(C)** Nē. Kopīgajai ceļu summai ir jābūt pāra skaitlim, bet $1+2+\ldots+14$ nav pāra skaitlis.

**(D)** Nē. Paralēlo posmu algebriskā summa ir $0$. Tātad jābūt $\pm 2\pm 4\pm 6\pm 8\pm 10\pm 12=0$; saīsinot ar $2$, iegūstam $\pm 1\pm 2\pm 3\pm 4\pm 5\pm 6=0$, taču vienādības kreisā puse ir nepāra skaitlis, t.i., nav $0$.


# <lo-sample/> LV.VOL.1992.11.1

Kuros skaitļu ass punktos funkcijai

$$
f(x)=
\begin{cases}
x^2, & \text{ja } x\le 1,\\
x^3-x+1, & \text{ja } x>1
\end{cases}
$$

eksistē atvasinājums?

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

Skaidrs, ka jāpārbauda tikai punkts $1$. Funkcijas $x^2$ atvasinājums punktā $1$ ir $2$; funkcijas $x^3-x+1$ atvasinājums punktā $1$ arī ir $2$. Ievērojot arī, ka funkcija ir nepārtraukta, secinām, ka tai eksistē atvasinājums visos skaitļu ass punktos.


# <lo-sample/> LV.VOL.1992.11.2

Pierādīt, ka eksistē izliekts sešstūris, kuru var sagriezt tieši $1992$ vienādos trijstūros.

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom,Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Tāds ir, piemēram, 42.6. zīmējumā parādītais sešstūris.

![](LV.VOL.1992.11.2A.png){ width=300px }

42.6. zīm.


# <lo-sample/> LV.VOL.1992.11.3

Telpā dotas $3$ pa pāriem šķērsas taisnes. Pierādīt, ka var novilkt taisni, kas krusto tās visas.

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

Caur pirmo taisni novelkam plakni $\alpha$, kas krusto otro un trešo taisni punktos $A$ un $B$. Skaidrs, ka taisne $AB$ krusto visas šķērsās taisnes.


# <lo-sample/> LV.VOL.1992.11.4

Funkcijas $f(x)$ argumenti un vērtības ir naturāli skaitļi. Zināms, ka tā ir augoša, un $f(2)>2$. Bez tam visiem naturāliem $m$ un $n$ pastāv vienādība $f(m\cdot n)=f(m)\cdot f(n)$. Kāda ir mazākā iespējamā $f(2)$ vērtība?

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

Pierādīsim, ka mazākā iespējamā $f(2)$ vērtība ir $4$. Tā kā funkcija $f(x)=x^2$ apmierina uzdevuma nosacījumus, tad vērtība $4$ realizējas. Pieņemsim, ka $f(2)$ vērtība var būt mazāka par $4$; tā kā dots, ka tā ir lielāka par $2$, tad $f(2)=3$.

Apzīmēsim $f(3)=a$. Tad $a^2=f(3)^2=f(3^2)=f(9)>f(8)=f(2^3)=f(2)^3=27$; tātad $a\ge 6$. Līdzīgi $a^5=f(3^5)=f(243)<f(256)=f(2^8)=3^8$. Tātad jābūt $6^5<3^8$, jeb, saīsinot ar $3^5$, $2^5<3^3$, bet šī nevienādība ir nepareiza. Tātad $f(2)$ nevar pieņemt mazāku vērtību par $4$.


# <lo-sample/> LV.VOL.1992.11.5

Divas riņķa līnijas krustojas punktos $M$ un $N$. Uz vienas riņķa līnijas loka, kas atrodas ārpus otras riņķa līnijas, izvēlas patvaļīgu punktu $A$; stari $AM$ un $AN$ krusto otru riņķa līniju vēl punktos $B$ un $C$. Pierādīt, ka visi šādi iegūto trijstūru $ABC$ apvilkto riņķa līniju centri atrodas uz vienas riņķa līnijas.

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

Skat. 42.7. zīm.

![](LV.VOL.1992.11.5A.png){ width=200px }

42.7. zīm.

Ievērosim, ka leņķis $BAC$ ir fiksēts lielums $\alpha$, jo “mazajā” riņķa līnijā balstās uz fiksētu loku. Tā kā $\alpha=\frac{1}{2}(\overset{\frown}{BC}-\overset{\frown}{MN})$ (loki aplūkoti “lielajā” riņķa līnijā), tad loka $BC$ garums ir fiksēts; tātad arī horda $BC$ ir fiksēta garuma. Apzīmēsim “lielās” riņķa līnijas centru ar $O$, $BC$ viduspunktu – ar $T$, ap trijstūri $ABC$ apvilktās riņķa līnijas centru ar $S$. Tā kā $BC$ ir fiksēta garuma, tad $OT$ garums arī ir fiksēts. Tā kā $\angle BSC=2\alpha$, tad arī $TS$ garums ir fiksēts. Tātad arī $OS$ ir fiksēta garuma, un $S$ atrodas uz riņķa līnijas ar centru punktā $O$.


# <lo-sample/> LV.VOL.1992.12.1

Atrisināt vienādojumu

$$\operatorname{tg} x+\operatorname{ctg} x=1.$$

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

Apzīmējot $\operatorname{tg} x=y$, iegūstam vienādojumu

$$
y^2-y+1=0.
$$

Šim vienādojumam nav atrisinājumu, tātad arī sākotnējam vienādojumam nav atrisinājumu.


# <lo-sample/> LV.VOL.1992.12.2

Trapecē $ABCD$ (pamati $AD$ un $BC$) zināms, ka $AC=BC+AD$ un leņķis starp diagonālēm ir $60^{\circ}$. Pierādīt, ka trapece ir vienādsānu.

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

Novelkam $CE\parallel BD$ (skat. 42.8. zīm.).

![](LV.VOL.1992.12.2A.png){ width=200px }

42.8. zīm.

Tad $BCED$ – paralelograms, tāpēc $DE=BC$ un $AE=AD+DE=AD+BC=AC$. Tāpēc $\triangle CAE$ ir vienādsānu trijstūris, kura leņķis $C$ ir $60^{\circ}$ vai $120^{\circ}$; tātad $\angle C=60^{\circ}$ un $\triangle CAE$ ir regulārs. No šejienes seko, ka arī $\triangle AOD$ ir regulārs. No šejienes viegli seko prasītais.


# <lo-sample/> LV.VOL.1992.12.3

Atrisināt naturālos skaitļos vienādojumu

$$(n+1)^k-1=n!.$$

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

Pārrakstīsim vienādojumu šādi: $(n+1)^k=n!+1$. Aplūkosim kādu no $(n+1)$ dalītājiem $p$. Tad $p\le n+1$; tā kā $n!+1$ nevar dalīties ar skaitļiem, kas mazāki par $n+1$, tad $n+1=p$ ir pirmskaitlis. Ja $n+1=2$, tad $n=1$ un $k=1$; ja $n+1=3$, tad $n=2$ un $k=1$; ja $n+1=5$, tad $n=4$ un $k=2$.

Ja $p>5$, tad, izmantojot Ņūtona binoma formulu, iegūstam

$$
n!=(n+1)^k-1=n^k+kn^{k-1}+\cdots+kn.
$$

Tā kā $n!$ dalās ar $n^2$, jo $n!=(2m)!=2m\cdot\ldots\cdot m\cdot\ldots\cdot 2\cdot 1$, tad $k$ dalās ar $n$. Tas nozīmē, ka $k\ge n$. Tādā gadījumā $n!=(n+1)^k-1\ge (n+1)^n-1>n^n$, bet tā nevar būt. Tātad vienīgie atrisinājumi ir tie, kas norādīti sākumā.


# <lo-sample/> LV.VOL.1992.12.4

Sfēra pieskaras visām trijstūra piramīdas šķautnēm. Pierādīt, ka tie trīs nogriežņi, kas savieno pieskaršanās punktus uz pretējām šķautnēm, krustojas vienā punktā.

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

Apgalvojumu pierāda, izmantojot smaguma centra jēdzienu. Katrā virsotnē jāievieto tāda masa, lai sfēras pieskaršanās punkts būtu atbilstošo virsotņu masas centrs. Tad visi dotie nogriežņi krustosies visas sistēmas masas centrā.


# <lo-sample/> LV.VOL.1992.12.5

Vagonā brauc $9$ cilvēki. Katrs no tiem prot ne vairāk kā $3$ valodas. Jebkuri divi no šiem cilvēkiem var saprasties vismaz vienā valodā. Pierādīt, ka var atrast tādus $5$ cilvēkus, kas visi var saprasties vienā valodā.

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

Pieņemam pretējo, ka tādu $5$ cilvēku nav.

Tad vispirms pierāda divus apgalvojumus:

**(A)** Katrs cilvēks runā tieši $3$ valodās.

**(B)** Nevienā valodā nerunā mazāk par $3$ cilvēkiem.

Tātad ir valodas, kurās runā $3$ vai $4$ cilvēki. Aplūkojot dažādus variantus, iegūstam pretrunu.
