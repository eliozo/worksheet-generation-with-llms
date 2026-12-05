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


# <lo-sample/> LV.TST.1992.9.1

Dots, ka $n$ – naturāls skaitlis un $n+1$ dalās ar $24$. Pierādīt, ka skaitļa $n$ visu naturālo dalītāju summa arī dalās ar $24$.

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

Vispirms pierādīsim apgalvojumu: ja $n=3t+2$, tad skaitļa $n$ visu dalītāju summa dalās ar $3$.

Tā kā $n$ nav naturāla skaitļa kvadrāts, tad visi tā dalītāji sadalās pāros $\left(d,\frac{n}{d}\right)$, kuru summa dalās ar $3$; tiešām, ja $d\equiv 1\pmod{3}$, tad $\frac{n}{d}\equiv\frac{2}{1}\equiv 2\pmod{3}$ un otrādi, ja $d\equiv 2\pmod{3}$, tad $\frac{n}{d}\equiv\frac{2}{2}\equiv 1\pmod{3}$. Apgalvojums pierādīts.

Līdzīgi pierāda, ka skaitļa $n=8t+7$ visu dalītāju summa dalās ar $8$.

Tā kā $n+1$ dalās ar $24$, tad $n=3t+2$ un $n=8k+7$; tātad $n$ dalītāju summa dalās ar $3$ un $8$, t.i., arī ar $24$.


# <lo-sample/> LV.TST.1992.9.2

Vai var plaknē izvēlēties $17$ taisnes tā, lai tām kopā būtu tieši $101$ krustpunktu un nekādas $3$ taisnes nekrustotos vienā punktā?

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

Jā, var. Apskatīsim šādu taisņu sistēmu:

**(A)** $5$ savstarpēji paralēlas taisnes,

**(B)** $5$ savstarpēji paralēlas taisnes, kas nav paralēlas iepriekšējām,

**(C)** $6$ savstarpēji paralēlas taisnes, kas nav paralēlas iepriekšējām,

**(D)** $1$ taisne, kas nav paralēla iepriekšējām.

Skaidrs, ka krustojas jebkuras divas taisnes no dažādām grupām. Tātad krustpunktu skaits ir $5\cdot 5+5\cdot 6+5\cdot 1+5\cdot 6+5\cdot 1+6\cdot 1=101$.


# <lo-sample/> LV.TST.1992.9.3

Dots, ka $x$ un $y$ – pozitīvi skaitļi un $x^2+y^2=1$. Pierādīt, ka $x^3+y^3\ge\sqrt{2}xy$.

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

Ievērosim, ka $(x-y)(x^2-y^2)\ge 0$ (abu reizinātāju zīmes ir vienādas). Tāpēc

$$
x^3+y^3\ge x^3+y^3-\frac{(x-y)(x^2-y^2)}{2}=\frac{(x+y)(x^2+y^2)}{2}=\frac{x+y}{2}\ge \sqrt{xy}=
$$

$$
\sqrt{xy}\cdot\sqrt{x^2+y^2}\ge \sqrt{xy}\cdot\sqrt{2xy}=\sqrt{2}\cdot xy.
$$

Prasītais pierādīts.


# <lo-sample/> LV.TST.1992.9.4

Paralelograma $ABCD$ iekšpusē ņemts punkts $P$. Zināms, ka $\angle ABP=2\angle ADP$ un $\angle DCP=2\angle DAP$. Pierādīt, ka $AB=PB=PC$.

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

Apzīmējam $\angle ADP=\alpha$ un $\angle DAP=\beta$. Novelkam $PK \parallel AB$, atliekam $PO=AB=CD$ (skat. 42.9. zīm.).

![](LV.TST.1992.9.4A.png){ width=400px }

42.9. zīm.

Tad $ABPO$ un $CDOP$ ir paralelogrami, tātad $\angle AOP=2\alpha$ un $\angle DOP=2\beta$. Atliekam $OS=OA$. Tad no ārējā leņķa īpašības $\angle OSA=\angle OAS=\frac{1}{2}\angle AOP=\alpha$, tātad $\angle ASP=\angle ADP$ un ap $ASDP$ var apvilkt riņķa līniju.

Tāpēc $\angle PSD=\angle PAD=\beta$ un $\angle ODS=\angle DOP-\angle DSP=2\beta-\beta=\beta$. Tātad $\angle DSO=\angle SDO$ un $OS=OD$. Tātad ap $ASDP$ apvilktā riņķa centrs ir $O$. No šejienes seko prasītās vienādības.


# <lo-sample/> LV.TST.1992.9.5

Kādā pilsētā dzīvo $n$ pļāpas; katrai mājās ir telefons. Pļāpas vienlaicīgi uzzina katra vienu jaunumu (katra citu). Viņas sāk zvanīt viena otrai un apmainīties jaunumiem; turklāt katras sarunas laikā abas tās dalībnieces izstāsta viena otrai visus sev zināmos jaunumus. Pļāpas grib organizēt sarunas tā, lai katra uzzinātu visus jaunumus, turklāt katru jaunumu katra pļāpa grib dzirdēt tikai vienreiz. Vai tas iespējams, ja

**(A)** $n=11$,

**(B)** $n=12$?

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

**(A)** Nē, nevar. Sauksim par pļāpai $A$ vissvešāko pļāpu to pļāpu $B$, ar kuru pļāpa $A$ runā kā ar pēdējo, un apzīmēsim $B=S(A)$.

*Lemma.* Ja $B=S(A)$, tad $A=S(B)$.

Tiešām, ja pļāpa $B$ pēc sarunas ar $A$ runātu vēl ar kādu pļāpu $C$, tad viņa šīs sarunas laikā uzzinātu $C$ jaunumu, ko saskaņā ar nosacījumu viņa vēl nezināja, runājot ar $A$, un arī neuzzināja, runājot ar $A$. Bet tā kā $A$ pēc sarunas ar $B$ vispār vairs nerunāja, tad $A$ neuzzināja $C$ jaunumu. Iegūtā pretruna pierāda lemmu.

No lemmas seko: pļāpas sadalās “savstarpēji vissvešāko” pļāpu pāros, tātad to skaits nevar būt nepāra skaitlis.

**(B)** Jā, var. Vispirms sadala pļāpas grupās pa $4$ un katras grupas ietvaros panāk pilnīgu informētību.

Piemēram, tā:

$1.$ stundā $A_1$ ar $A_2$, $A_3$ ar $A_4$

$2.$ stundā $A_1$ ar $A_3$, $A_4$ ar $A_2$.

Tagad apzīmēsim pļāpas no $3$ grupām ar $A_i$, $B_i$, $C_i$, $i=1,2,3,4$, un izveidojam trīs jaunus “kolektīvus”; katrā no tiem ietilpst $2$ pļāpas no vienas grupas un pa vienai no pārējām grupām:  
$K_1:$ $A_1$, $A_2$, $B_1$, $C_1$;  
$K_2:$ $A_3$, $B_2$, $B_3$, $C_2$;  
$K_3:$ $A_4$, $B_4$, $C_3$, $C_4$.

“Kolektīva” $K_1$ ietvaros pilnīgu informētību var panākt, piemēram, šādi:  
$1.$ stundā $B_1$ ar $C_1$  
$2.$ stundā $A_1$ ar $B_1$ un $A_2$ ar $C_1$.

Līdzīgi rīkojas pārējos “kolektīvos”.


# <lo-sample/> LV.TST.1992.10.1

Izsakiet skaitli $1992$ kā naturālu skaitļu summu tā, lai to reizinājums būtu vislielākais iespējamais.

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

Vispirms atzīmēsim, ka maksimālā summa eksistē, jo dažādu sadalījumu skaits ir galīgs. Aplūkojam maksimālo sadalījumu un pierādām, ka

**(A)** tajā nav skaitļu $n\geq 5$; jo $n$ var aizstāt ar skaitļiem $2$ un $n-2$, kuru reizinājums lielāks par $n$;

**(B)** tajā nav skaitļa $1$, jo vieninieku var pievienot jebkuram reizinātājam, un reizinājums palielināsies;

**(C)** var iztikt bez skaitļa $4$, aizvietojot to ar $2$ un $2$;

**(D)** sadalījumā nav vairāk par diviem skaitļiem $2$, jo trīs divniekus var aizvietot ar diviem trijniekiem; reizinājums palielināsies, jo $2\cdot 2\cdot 2<3\cdot 3$.

Tātad maksimālajā sadalījumā ir tikai skaitļi $3$ un $2$, turklāt divnieku ir ne vairāk par diviem. Tā kā $1992=3\cdot 664$, tad maksimālais sadalījums sastāv no $664$ trijniekiem.


# <lo-sample/> LV.TST.1992.10.2

Kādiem naturāliem $n$ vienādojumam

$$
x^n+(2+x)^n+(2-x)^n=0
$$

ir vesela sakne?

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

Skaidrs, ka $n$ nevar būt pāra skaitlis, tad vienādojuma kreisā puse ir pozitīva. Ja $n=1$, tad $x=-4$.

Pieņemsim, ka $n\geq 3$ ir nepāra skaitlis. Izvirzot pēc Ņūtona binoma formulas, kreisajā pusē iegūstam polinomu ar vecāko locekli $x^n$ un brīvo locekli $2^{n+1}$. Tāda vienādojuma veselās saknes var būt tikai skaitļi $x=\pm 2^t$, $t$ – vesels nenegatīvs skaitlis. Pārbaude parāda, ka neder $t=0$ un $t=1$. Ja $t\geq 2$, tad, apzīmējot $t=p+1$, iegūstam

$$
2^n\left(-2^{np}+\left(1+2^p\right)^n+\left(1-2^p\right)^n\right)=0.
$$

Taču izteiksme iekavās pēc moduļa $4$ nav vienāda ar $0$.


# <lo-sample/> LV.TST.1992.10.3

Vienādsānu trapecē ievilkts rombs; tā virsotnes pa vienai atrodas uz visām trapeces malām (ne trapeces virsotnēs). Pierādīt, ka romba virsotnes uz trapeces pamatiem un trapecei apvilktās riņķa līnijas centrs atrodas uz vienas taisnes.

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

Trapecē $ABCD$ ievilkts rombs $PQRS$; $O$ ir ap trapeci apvilktās riņķa līnijas centrs (skat. 42.10. zīm.).

![](LV.TST.1992.10.3A.png){ width=250px }

42.10. zīm.

Apzīmējam ar $M$ un $N$ malu $AB$ un $CD$ viduspunktus. Skaidrs, ka $MN$ iet caur $QS$ viduspunktu (tas ir romba diagonāļu krustpunkts $X$). Novelkam $RT \parallel MN$. Tā kā $PX=XR$, tad $PM=MT$ (Talesa teorēma). Tā kā $MT=RN$, tad $PM=RN$. Tā kā trapece ir vienādsānu, tad $OM=ON$; izmantojot vienādību $\angle OMP=\angle ONR=90^{\circ}$, iegūstam, ka trijstūri $\triangle OMP$ un $\triangle ONR$ ir vienādi. Tātad $OP=OR$, un $O$ atrodas uz $PR$ vidusperpendikula – taisnes $SQ$; ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1992.10.4

Vai naturālos skaitļus no $1$ līdz $1918$ ieskaitot var sadalīt $4$ daļās tā, lai neviena daļa nesaturētu $10$ locekļu aritmētisku progresiju?

<small>

* questionType:
* domain:
* _questionType: QTY_DecideExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb,Alg
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Jā, var. Pierāda, ka sadalījumu skaits, kas satur kādu $10$-locekļu aritmētisku progresiju, ir mazāks par visu sadalījumu skaitu.


# <lo-sample/> LV.TST.1992.10.5

Kādā pilsētā dzīvo $n$ pļāpas; katrai mājās ir telefons. Pļāpas vienlaicīgi uzzina katra vienu jaunumu (katra citu). Viņas sāk zvanīt viena otrai un apmainīties jaunumiem; turklāt katras sarunas laikā abas tās dalībnieces izstāsta viena otrai visus sev zināmos jaunumus. Pļāpas grib organizēt sarunas tā, lai katra uzzinātu visus jaunumus, turklāt katru jaunumu katra pļāpa grib dzirdēt tikai vienreiz. Vai tas iespējams, ja

**(A)** $n=11$,

**(B)** $n=6$?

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

**(A)** Nē, nevar. Sauksim par pļāpai $A$ vissvešāko pļāpu to pļāpu $B$, ar kuru pļāpa $A$ runā kā ar pēdējo, un apzīmēsim $B=S(A)$.

*Lemma.* Ja $B=S(A)$, tad $A=S(B)$.

Tiešām, ja pļāpa $B$ pēc sarunas ar $A$ runātu vēl ar kādu pļāpu $C$, tad viņa šīs sarunas laikā uzzinātu $C$ jaunumu, ko saskaņā ar nosacījumu viņa vēl nezināja, runājot ar $A$, un arī neuzzināja, runājot ar $A$. Bet tā kā $A$ pēc sarunas ar $B$ vispār vairs nerunāja, tad $A$ neuzzināja $C$ jaunumu. Iegūtā pretruna pierāda lemmu.

No lemmas seko: pļāpas sadalās “savstarpēji vissvešāko” pļāpu pāros, tātad to skaits nevar būt nepāra skaitlis.

**(B)** Nē, nevar. Pierādījums izmanto lemmu un analogu apgalvojumu par pirmo sarunu biedreni.


# <lo-sample/> LV.TST.1992.11.1

Riņķī ievilkts četrstūris. Tā diagonāļu krustpunkta projekcijas uz četrstūra malām ir $A$, $B$, $C$, $D$. Pierādīt, ka četrstūrī $ABCD$ var ievilkt riņķa līniju.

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

Skat. 42.11. zīmējumu.

![](LV.TST.1992.11.1A.png){ width=200px }

42.11. zīm.

Apzīmējam riņķa diametru ar $d$. Acīmredzot ap $AVBS$ var apvilkt riņķa līniju ar diametru $VS$. Tā kā $\angle V=\angle UVR$ ir ievilkts divās riņķa līnijās, tad iegūstam vienādību $\frac{AB}{VS}=\sin V=\frac{UR}{d}$. Līdzīgi

$$
AB+CD=\frac{VS\cdot UR}{d}+\frac{ST\cdot UR}{d}=\frac{UR}{d}(VS+ST)=\frac{UR\cdot VT}{d}.
$$

Līdzīgi pierāda, ka $AD+BC=\frac{UR\cdot VT}{d}$. Tātad $AB+CD=AD+BC$, un četrstūrī $ABCD$ var ievilkt riņķa līniju.


# <lo-sample/> LV.TST.1992.11.2

Pierādīt, ka, lai kāds būtu naturāls skaitlis $a$, vienādojumam

$$
(a^2-1)(x^2-1)=(y^2-1)
$$

eksistē vismaz $2$ atrisinājumi naturālos skaitļos.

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

Ja $a=1$, der jebkurš $x$ un $y=1$.

Ja $a\ge 2$, var ņemt $x=a+1$, $y=a^2+a-1$ un $x=a-1$, $y=a^2-a-1$.


# <lo-sample/> LV.TST.1992.11.3

Vai plakni var pārklāt ar septiņstūriem, kam visiem vienāds laukums un vienāds perimetrs, tā, lai katrā vietā, kur atrodas kāda septiņstūra virsotne, būtu vēl tieši divu citu septiņstūru virsotnes? Septiņstūri nedrīkst savā starpā pārklāties; plaknē nedrīkst palikt nenosegtas vietas.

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

Nē, nevar. Pretruna rodas no tā, ka $7$-stūra vidējais leņķa lielums ir $180^{\circ}-\frac{360^{\circ}}{7}>120^{\circ}$, bet katrā kopīgajā virsotnē savienojas vismaz $3$ leņķi, tātad to vidējais lielums nepārsniedz $\frac{360^{\circ}}{3}=120^{\circ}$.


# <lo-sample/> LV.TST.1992.11.4

Dots, ka $x_1, x_2, \ldots, x_{100}$ -- pozitīvi skaitļi un $x_1 \cdot x_2 \cdot \ldots \cdot x_{100}=1$. Pierādīt, ka

$$
1<\frac{1}{1+x_1}+\frac{1}{1+x_2}+\cdots+\frac{1}{1+x_{100}}<99.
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

Pierādīsim vispārīgākus apgalvojumus:

**(A)** ja $n\ge 3$, $x_1>0,\ldots,x_n>0$ un $x_1x_2\cdots x_n\ge 1$, tad

$$
S_n=\frac{1}{1+x_1}+\cdots+\frac{1}{1+x_n}<n-1;
$$

**(B)** ja $n\ge 3$, $x_1>0,\ldots,x_n>0$ un $x_1x_2\cdots x_n\le 1$, tad

$$
S_n=\frac{1}{1+x_1}+\cdots+\frac{1}{1+x_n}>1.
$$

Bāzi pie $n=3$ pārbauda tieši.

Induktīvā pāreja **(A)** gadījumā:

Varam pieņemt, ka $x_1\ge x_2\ge \ldots \ge x_n\ge x_{n+1}$.

Tad no $x_1\cdot x_2\cdot \ldots \cdot x_n\cdot x_{n+1}\ge 1$ seko, ka $x_1\cdot x_2\cdot \ldots \cdot x_n\ge 1$. Tāpēc

$$S_{n+1}=S_n+\frac{1}{1+x_{n+1}}<(n-1)+1=(n+1)-1.$$

Induktīvā pāreja **(B)** gadījumā:

Varam pieņemt, ka $x_{n+1}\ge x_n\ge \ldots \ge x_2\ge x_1$.

Tad no $x_1\cdot x_2\cdot \ldots \cdot x_n\cdot x_{n+1}\le 1$ seko $x_1\cdot x_2\cdot \ldots \cdot x_n\le 1$.

Tāpēc $S_{n+1}=S_n+\frac{1}{1+x_{n+1}}>1$, ko arī vajadzēja pierādīt.


# <lo-sample/> LV.TST.1992.11.5

Kādā pilsētā dzīvo $n$ pļāpas; katrai mājās ir telefons. Pļāpas vienlaicīgi uzzina katra vienu jaunumu (katra citu). Viņas sāk zvanīt viena otrai un apmainīties jaunumiem; turklāt katras sarunas laikā abas tās dalībnieces izstāsta viena otrai visus sev zināmos jaunumus. Pļāpas grib organizēt sarunas tā, lai katra uzzinātu visus jaunumus, turklāt katru jaunumu katra pļāpa grib dzirdēt tikai vienreiz. Vai tas iespējams, ja

**(A)** $n=11$,

**(B)** $n=6$?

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

**(A)** Nē, nevar. Sauksim par pļāpai $A$ vissvešāko pļāpu to pļāpu $B$, ar kuru pļāpa $A$ runā kā ar pēdējo, un apzīmēsim $B=S(A)$.

*Lemma.* Ja $B=S(A)$, tad $A=S(B)$.

Tiešām, ja pļāpa $B$ pēc sarunas ar $A$ runātu vēl ar kādu pļāpu $C$, tad viņa šīs sarunas laikā uzzinātu $C$ jaunumu, ko saskaņā ar nosacījumu viņa vēl nezināja, runājot ar $A$, un arī neuzzināja, runājot ar $A$. Bet tā kā $A$ pēc sarunas ar $B$ vispār vairs nerunāja, tad $A$ neuzzināja $C$ jaunumu. Iegūtā pretruna pierāda lemmu.

No lemmas seko: pļāpas sadalās “savstarpēji vissvešāko” pļāpu pāros, tātad to skaits nevar būt nepāra skaitlis.

**(B)** Nē, nevar. Pierādījums izmanto lemmu un analogu apgalvojumu par pirmo sarunu biedreni.


# <lo-sample/> LV.TST.1992.12.1

Pierādīt, ka eksistē bezgalīgi daudz naturālu skaitļu kvadrātu, kurus var iegūt, divas reizes pēc kārtas uzrakstot kādu naturālu skaitli.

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

Viegli pārbaudīt, ka $10^{11}+1$ dalās ar $121$. Tāpēc eksistē bezgalīgi daudzi tādi $k$, ka $10^k+1$ dalās ar $121$ (piemēram $k=11t$, $t$ – nepāra skaitlis). Apzīmējam $10^k+1=121\cdot a$. Tad $10^{k-3}<a<10^{k-2}$; tātad skaitlis $a$ satur $k-2$ ciparus. Apskatām skaitli $100a(10^k+1)=(110a)^2$; tas ir vajadzīgā tipa skaitlis, jo iegūstams, divas reizes pēc kārtas uzrakstot $100a$.


# <lo-sample/> LV.TST.1992.12.2

Savienojot pēc kārtas izliekta piecstūra malu viduspunktus, iegūst jaunu izliektu piecstūri. Kādās robežās var mainīties iekšējā piecstūra laukuma attiecība pret ārējā piecstūra laukumu?

<small>

* questionType:
* domain:
* _questionType: QTY_FindOptimal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Šī attiecība vienmēr ir lielāka par $\frac{1}{2}$ un mazāka par $\frac{3}{4}$.


# <lo-sample/> LV.TST.1992.12.3

Naturālu skaitļu virknes $(a_n)$ locekļi apmierina nosacījumus

$$
a_1=2,\ a_2=7,\ -\frac{1}{2}<a_{n+1}-\frac{a_n^2}{a_{n-1}}\leq \frac{1}{2},\ \text{ja } n\geq 2.
$$

Pierādīt, ka visi locekļi, sākot ar otro, ir nepāra skaitļi.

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

Acīmredzot, nosacījumi viennozīmīgi nosaka $a_{n+1}$, atkarībā no $a_n$ un $a_{n-1}$ (pusslēgtā intervālā ar garumu $1$ vienmēr ir tieši viens naturāls skaitlis). Pierādīsim, ka virkne $x_1=2$, $x_2=7$, $x_{n+1}=3x_n+2x_{n-1}$ apmierina doto nevienādību. Tad $x_n=a_n$, un uzdevuma apgalvojums kļūst acīmredzams.

Ievērosim, ka

$$x_{n+1}\cdot x_{n-1}-x_n^2=(3x_n+2x_{n-1})x_{n-1}-x_n(3x_{n-1}+2x_{n-2})=-2(x_nx_{n-2}-x_{n-1}^2).$$

Tā kā $x_3=25$ un tāpēc $x_3x_1-x_2^2=1$, tad $x_{n+1}\cdot x_{n-1}-x_n^2=(-2)^{n-2}$.

Tā kā $x_{n-1} \geq 2^{n-1}$ (to viegli pārbaudīt, izmantojot matemātisko indukciju), tad $\left|x_{n+1}-\frac{x_n^2}{x_{n-1}}\right| \leq \frac{1}{2}$ un vienādība pastāv tikai pie $n=2$. Prasītais pierādīts.


# <lo-sample/> LV.TST.1992.12.4

Dots, ka $P(x)$ ir $n$-tās pakāpes polinoms, un tam ir $n$ dažādas reālas saknes. Pierādīt, ka visiem $x$ pastāv nevienādība

$$
(P'(x))^2 \geq P(x)\cdot P''(x).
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

Varam uzskatīt, ka $P(x)=(x-x_1)(x-x_2)\cdots(x-x_n)$. Tad

$$
\frac{P'(x)}{P(x)}=\frac{1}{x-x_1}+\frac{1}{x-x_2}+\cdots+\frac{1}{x-x_n}.
$$

Atvasinot, iegūstam

$$
\frac{P''(x)P(x)-(P'(x))^2}{P^2(x)}=-\left(\frac{1}{(x-x_1)^2}+\frac{1}{(x-x_2)^2}+\cdots+\frac{1}{(x-x_n)^2}\right)<0,
$$

no kurienes seko prasītais, ja $x \ne x_i$. Ja $x=x_i$, doto nevienādību pārbauda tieši.


# <lo-sample/> LV.TST.1992.12.5

Kongresā sapulcējušies $101$ zinātnieks: ķīmiķi un alķīmiķi. Ķīmiķi vienmēr runā taisnību, bet alķīmiķi dažreiz runā taisnību, dažreiz melo. Ķīmiķu starp kongresa dalībniekiem ir vairākums. Profesors Cipariņš grib par katru zinātnieku uzzināt, vai tas ir ķīmiķis vai alķīmiķis. Profesors drīkst katram dalībniekam jautāt par katru citu: “Kas viņš ir?” un saņemt atbildi.

Pierādiet, ka profesors Cipariņš var sasniegt savu mērķi, uzdodot ne vairāk kā $150$ jautājumus. (Kongresa dalībnieki viens par otru zina “kurš ir kurš”.)

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Comb
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ar indukciju pierāda, ka $2t+1$ delegātu gadījumā pietiek ar $3t$ jautājumiem. Ja $t=0$, apgalvojums ir acīmredzams. Pieņemam, ka aplūkojam $2n+1$ delegātus un apgalvojums pierādīts visiem mazākiem skaitļiem. Cipariņš pēc kārtas prasa $d_2,d_3,\ldots$: “Kas ir $d_1$?”.

Tas turpinās, kamēr pirmo reizi iestājas viena no situācijām:

**(A)** $n$ aptaujātie saka, ka $d_1$ ir ķīmiķis. Tad $d_1$ tiešām ir ķīmiķis, un ar pārējiem jautājumiem viņš pareizi atbildēs par nenoskaidrotajiem delegātiem. Viegli pārbaudīt, ka kopā vajadzīgi $3n$ jautājumi.

**(B)** Vairāk aptaujāto teikuši, ka $d_1$ ir alķīmiķis, nekā, ka $d_1$ ir ķīmiķis. Šajā gadījumā aptaujāts nepāra skaits delegātu; starp tiem un $d_1$ kopā alķīmiķu ir ne mazāk kā ķīmiķu. Starp atlikušajiem $2k+1$ delegātiem ķīmiķus un alķīmiķus var noskaidrot ar $3k$ jautājumiem pēc induktīvā pieņēmuma. Tagad mums ir zināms ķīmiķis, un pie viņa noskaidrojam visus šaubīgos delegātus. Viegli pārbaudīt, ka kopā vajadzīgi ne vairāk kā $3n$ jautājumi.
