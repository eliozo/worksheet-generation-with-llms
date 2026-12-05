# <lo-sample/> LV.AMO.1975.7.1

Vienkāršot izteiksmi $\frac{|x-1|+|x|+x}{3x^2-4x+1}$ atkarībā no reālā skaitļa $x$ vērtības.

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

Aplūkosim trīs gadījumus (doto izteiksmi apzīmējam ar $f$):

- ja $x \in (-\infty,0]$, tad $f=\frac{1}{1-x}$;

- ja $x \in (0,\frac{1}{3}) \cup (\frac{1}{3},1]$, tad $f=\frac{1}{3x-1}$;

- ja $x \in (1,\infty)$, tad $f=\frac{1}{x-1}$.


# <lo-sample/> LV.AMO.1975.7.2

Atrast divciparu skaitli, ja zināms, ka tas ir piecas reizes lielāks par savu ciparu summu.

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

Dotais skaitlis $x$ dalās ar $5$; tātad tā pēdējais cipars ir $0$ vai $5$.

Ja $x=\overline{a0}$, tad prasītā vienādība $10a=5(a+0)$ neizpildās.

Ja $x=\overline{a5}$, tad iegūstam $10a+5=5(a+5)$, $a=4$. Tātad meklējamais skaitlis ir $45$.


# <lo-sample/> LV.AMO.1975.7.3

Dots regulārs sešstūris $ABCDEF$. Izteikt ar vektoriem $\overline{AB}=\overline{a}$ un $\overline{BC}=\overline{b}$ vektorus $\overline{FC}$, $\overline{CD}$, $\overline{EF}$, $\overline{CE}$.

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

$\overline{FC}=2\overline{a}$, $\overline{CD}=\overline{b}-\overline{a}$, $\overline{EF}=-\overline{b}$, $\overline{CE}=\overline{b}-2\overline{a}$.


# <lo-sample/> LV.AMO.1975.7.4

Modinātājs atpaliek par $4$ minūtēm stundā. Trīs ar pusi stundas atpakaļ tas tika nostādīts pareizi. Pašlaik pareizs laiks ir $12.00$. Pēc cik minūtēm modinātājs rādīs $12.00$?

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

Noskaidrosim cik ilgā laikā nepareizais pulkstenis noies $3,5$ stundas. Paies $\frac{210}{56}=3\frac{3}{4}$ stundas. Tātad modinātājs rādīs $12.00$ pēc $15$ minūtēm.


# <lo-sample/> LV.AMO.1975.7.5

Vai var uz apaļa šķīvja ar rādiusu $10$ cm novietot taisnstūrveida torti ar izmēriem $8$ cm x $28$ cm, iepriekš sadalot to ar vienu taisni divās daļās? Apgriezt tortes gabalus ar virskārtu uz leju aizliegts.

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

Sagriezīsim torti divās trapecēs, kuru augstumi ir $8$ cm, bet pamati $16$ un $12$ cm kā parādīts $2.1.$ zīmējumā un novietosim šos gabalus riņķī.

![](LV.AMO.1975.7.5A.png){ width=300px }


# <lo-sample/> LV.AMO.1975.8.1

Dodoties ceļojumā, tūrists paredzēja ceļa izdevumiem $72$ rbļ. Pirmo $5$ dienu laikā tūrista faktiskie izdevumi sakrita ar paredzētajiem, bet tad viņa izdevumi palielinājās vidēji par $1$ rbļ. dienā, un tūrists atgriezās mājās, iztērējis visā ceļojumā par $23$ rbļ. vairāk nekā bija paredzēts. Cik dienu ilga ceļojums, ja zināms, ka tūrists atgriezās par $1$ dienu vēlāk, nekā bija paredzēts?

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

Ar $x$ apzīmēsim ceļojumam paredzēto dienu skaitu un sastādām vienādojumu

$$5 \cdot \frac{72}{x}+(x-4)\left(\frac{72}{x}+1\right)=95.$$

To atrisinot, iegūstam $x=3$ vai $x=24$. Der tikai otrā vērtība.

Atbilde: ceļojums ilga $25$ dienas.


# <lo-sample/> LV.AMO.1975.8.2

Dots $\angle MON=60^{\circ}$. $A \in OM$. Uz tā malas $OM$ ņemts punkts $A$ un vilkts $AB \perp ON$ ($B \in ON$). Savukārt no punkta $B$ vilkts $BA_1 \perp OM$, kur $A_1 \in OM$, u.t.t. Dots, ka $AB=a$. Aprēķināt $A_{15}B_{15}$ un $A_{20}A_{21}$.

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

Aplūkosim divus pēc kārtas vilktus nogriežņus $AB$ un $BA_1$. $AA_1B$ ir taisnleņķa trijstūris ar leņķi $A=30^{\circ}$; tātad $\frac{A_1B}{AB}=\frac{1}{2}$. Iegūstam, ka $A_{15}B_{15}=\frac{1}{2^{30}}$ un $A_{20}A_{21}=\frac{\sqrt{3}}{2}A_{20}B_{20}=\frac{\sqrt{3}}{2^{41}}$.


# <lo-sample/> LV.AMO.1975.8.3

Atrisināt vienādojumu sistēmu

$$\begin{cases}x^2+2xy+y^2+7z=0,\\(x-y-6)^2-4z=0.\end{cases}$$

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

No dotajiem vienādojumiem iegūstam

$$\begin{cases}z=-\frac{1}{7}(x+y)^2 \leq 0,\\z=\frac{1}{4}(x-y-6)^2 \geq 0.\end{cases}$$

Tātad $z=0$, $x+y=0$, $x-y-6=0$.

Atbilde: $x=3$, $y=-3$, $z=0$.


# <lo-sample/> LV.AMO.1975.8.4

Atrast skaitļa $3^{1975}+6^{1975}+8^{1975}$ pēdējo ciparu.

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

Virknes $3^n$ pēdējie cipari veido periodisku virkni ar periodu $(3, 9, 7, 1)$. Skaitļa $6^n$ pēdējais cipars vienmēr ir $6$. Virknes $8^n$ pēdējie cipari veido periodisku virkni ar periodu $(8, 4, 2, 6)$. Tā kā $1975=4 \cdot 493+3$, tad dotā skaitļa pēdējais cipars ir skaitļa $7+6+2$ pēdējais cipars, tātad cipars $5$.


# <lo-sample/> LV.AMO.1975.8.5

Vai var uz apaļa šķīvja ar rādiusu $10$ cm novietot taisnstūrveida torti ar izmēriem $8$ cm $\times$ $28$ cm, iepriekš sadalot to ar vienu taisni divās daļās? Apgriezt tortes gabalus ar virskārtu uz leju aizliegts.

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

Sagriezīsim torti divās trapecēs, kuru augstumi ir $8$ cm, bet pamati $16$ un $12$ cm kā parādīts $2.1.$ zīmē un novietosim šos gabalus riņķī.


# <lo-sample/> LV.AMO.1975.9.1

Konstruēt trijstūri, ja dota tā virsotne un apvilktās un ievilktās riņķa līniju centri.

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

Pieņemsim, ka dotais trijstūris $ABC$ konstruēts (skat. 2.2. zīm.).

![](LV.AMO.1975.9.1A.png){ width=150px }

$O$ ir ievilktās riņķa līnijas centrs, $AD$ un $BE$ bisektrises. Tad

$$\angle AOE=\angle ABE+\angle BAD=\angle EBC+\angle DAC=\angle EAC+\angle DAC=\angle EAO.$$

Tātad $AEO$ ir vienādsānu trijstūris. No šejienes seko konstrukcijas gaita.

Konstruējam apvilkto riņķa līniju un velkam bisektrisi $AO$ līdz tās krustpunktam $D$ ar riņķa līniju. Punktu $E$ konstruējam kā nogriežņa $AO$ vidusperpendikula krustpunktu ar riņķa līniju. Velkam taisni $EO$ līdz tās krustpunktam $B$ ar riņķa līniju. Līdzīgi konstruē punktu $C$.


# <lo-sample/> LV.AMO.1975.9.2

Pierādīt, ka $4^n+15n-1$ dalās ar $9$, ja $n$ ir naturāls skaitlis.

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

Apgalvojumu pierādīsim ar indukciju, apzīmējot $4^n+15n-1$ ar $x_n$.

Tad $x_1=18$ dalās ar $9$.

Lai pierādītu induktīvo pāreju no $n$ uz $n+1$, mums ir jāpierāda, ka $x_{n+1}-x_n=3\cdot 4^n+15=3(4^n+5)$ dalās ar $9$, jeb $4^n+5$ dalās ar $3$. Pēdējā īpašība seko no tā, ka $4^n+5\equiv 1^n+5\equiv 0\pmod 3$.


# <lo-sample/> LV.AMO.1975.9.3

Atrast funkcijas $y=\sqrt{x+2(1+\sqrt{x+1})}+\sqrt{x+2(1-\sqrt{x+1})}$ mazāko vērtību.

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

Ievērosim, ka zemsaknes izteiksmes ir pilni kvadrāti, un tāpēc

$$y=(\sqrt{x+1}+1)+|\sqrt{x+1}-1|.$$

Aplūkojot gadījumus $x\in(-1,0]$ un $x>0$, redzam, ka $y\geq 2$ visām $x$ vērtībām. Vērtību $y=2$ mēs varam iegūt, ja $x\leq 0$.


# <lo-sample/> LV.AMO.1975.9.4

Atrast regulāra $10$-stūra malas garumu, ja ap to apvilktās riņķa līnijas rādiuss ir $1$. Atbildi izteikt bez trigonometrisko funkciju palīdzības.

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

Šāda daudzstūra malas garums ir $2r\cdot\sin 18^{\circ}=r\frac{\sqrt{5}-1}{2}$. (Skat. 1.16. uzd. atrisinājumu).


# <lo-sample/> LV.AMO.1975.9.5

Plkst. $7.00$ no punkta $A$ uz punktu $B$ pa straumi izbrauca kuteris un laiva. Kuteris, nonācis punktā $B$, pagriežas atpakaļ, sastop laivu ne vēlāk par $15.00$, nonāk atkal punktā $A$ ne ātrāk kā $23.00$. Cikos kuteris nonāca punktā $B$, ja zināms, ka stāvošā ūdenī kutera ātrums divas reizes lielāks par laivas ātrumu? Visi laiki attiecas uz vienu un to pašu dienu. Laiva nonāk punktā $B$ plkst. $17.00$.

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

Kuteris nonāca punktā $B$ plkst. $13.00$.


# <lo-sample/> LV.AMO.1975.10.1

Atrast $a$ un $b$, ja zināms, ka polinoms $x^4 - 3x^3 + 2(a - b)x^2 - a^2x + b^2$ dalās ar trinomu $x^2 - 3x + 4$.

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

Atlikumā iegūsim polinomu $\left(-a^2 + 3(2a - 2b - 4)\right)x + \left(b^2 - (2a - 2b - 4)\right)$, kura koeficienti jāpielīdzina nullei.


# <lo-sample/> LV.AMO.1975.10.2

Pierādīt, ka $11^{n+2} + 12^{2n+1}$ dalās ar $133$, ja $n$ ir naturāls skaitlis.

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

Apgalvojumu pierādīsim ar indukciju.

Ja $n=0$, tad $11^2 + 12 = 133$ dalās ar $133$.

Pieņemsim, ka $11^{k+2} + 12^{2k+1}$ dalās ar $133$. Tad

$$11^{k+3} + 12^{2k+3} = 11\left(11^{k+2} + 12^{2k+1}\right) - 11 \cdot 12^{2k+1} + 12^{2k+3} = 11\left(11^{k+2} + 12^{2k+1}\right) + 133 \cdot 12^{2k+1}$$

arī dalās ar $133$. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1975.10.3

Konstruēt trijstūri, ja dota tā virsotne un apvilktās un ievilktās riņķa līniju centri.

<small>

* questionType:
* domain:
* sameAs: LV.AMO.1975.9.1
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka dotais trijstūris $ABC$ konstruēts (skat. 2.2. zīm.).

![](LV.AMO.1975.9.1A.png){ width=150px }

$O$ ir ievilktās riņķa līnijas centrs, $AD$ un $BE$ bisektrises. Tad

$$\angle AOE=\angle ABE+\angle BAD=\angle EBC+\angle DAC=\angle EAC+\angle DAC=\angle EAO.$$

Tātad $AEO$ ir vienādsānu trijstūris. No šejienes seko konstrukcijas gaita.

Konstruējam apvilkto riņķa līniju un velkam bisektrisi $AO$ līdz tās krustpunktam $D$ ar riņķa līniju. Punktu $E$ konstruējam kā nogriežņa $AO$ vidusperpendikula krustpunktu ar riņķa līniju. Velkam taisni $EO$ līdz tās krustpunktam $B$ ar riņķa līniju. Līdzīgi konstruē punktu $C$.


# <lo-sample/> LV.AMO.1975.10.4

Katrai trijstūra piramīdai ir $4$ augstumi. Aprakstīt tās piramīdas, kurām nekādi $2$ augstumi nekrustojas savā starpā.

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

Nekādas divas piramīdas pretējās šķautnes nevar būt perpendikulāras.


# <lo-sample/> LV.AMO.1975.10.5

Vienādsānu trapeces sānu mala vienāda ar mazāko pamatu. Tās garums ir $a$. Kādiem jābūt trapeces leņķiem, lai tās laukums būtu maksimālais?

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

Trapeces laukums ir $a^2(1 + \cos \alpha)\sin \alpha = a^2\left(\sin \alpha + \frac{1}{2}\sin 2\alpha\right)$. Tātad jāatrod funkcijas $y = \sin x + \frac{1}{2}\sin 2x$ minimālā vērtība intervālā $[0,\frac{\pi}{2}]$. Jāpārbauda funkcijas vērtības nogriežņa galapunktos un punktos, kuros atvasinājums ir nulle.

$y' = \cos x + \cos 2x = 0$, ja $x = \pi/3$. Tas arī ir meklētais leņķis.


# <lo-sample/> LV.AMO.1975.11.1

Atrisināt vienādojumu $1+\sin^3 x+\cos^3 x=\frac{3}{2}\sin 2x$.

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

Apzīmēsim $t=\sin x+\cos x$. Tad doto vienādojumu var uzrakstīt formā

$$1+t\left(1-\frac{t^2-1}{2}\right)=\frac{3}{2}(t^2-1)\ \Leftrightarrow\ (t+1)(t^2-2t+5)=0.$$

Tā kā izteiksme otrajās iekavās nevar būt vienāda ar $0$, tad jāatrisina vienādojums $\sin x+\cos x+1=0$.

Atbilde: $x=\pi+2\pi k,\ k \in Z;\ x=-\frac{\pi}{2}+2\pi k,\ k \in Z$.


# <lo-sample/> LV.AMO.1975.11.2

Konstruēt trijstūri, ja dota tā virsotne un apvilktās un ievilktās riņķa līniju centri.

<small>

* questionType:
* domain:
* sameAs: LV.AMO.1975.9.1A
* _questionType: QTY_ConstructProcedure
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Pieņemsim, ka dotais trijstūris $ABC$ konstruēts (skat. 2.2. zīm.).

![](LV.AMO.1975.9.1A.png){ width=150px }

$O$ ir ievilktās riņķa līnijas centrs, $AD$ un $BE$ bisektrises. Tad

$$\angle AOE=\angle ABE+\angle BAD=\angle EBC+\angle DAC=\angle EAC+\angle DAC=\angle EAO.$$

Tātad $AEO$ ir vienādsānu trijstūris. No šejienes seko konstrukcijas gaita.

Konstruējam apvilkto riņķa līniju un velkam bisektrisi $AO$ līdz tās krustpunktam $D$ ar riņķa līniju. Punktu $E$ konstruējam kā nogriežņa $AO$ vidusperpendikula krustpunktu ar riņķa līniju. Velkam taisni $EO$ līdz tās krustpunktam $B$ ar riņķa līniju. Līdzīgi konstruē punktu $C$.


# <lo-sample/> LV.AMO.1975.11.3

Pierādīt, ka $11^{n+2} + 12^{2n+1}$ dalās ar $133$, ja $n$ ir naturāls skaitlis.

<small>

* questionType:
* domain:
* sameAs: LV.AMO.1975.10.2
* _questionType: QTY_ProveUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Apgalvojumu pierādīsim ar indukciju.

Ja $n=0$, tad $11^2 + 12 = 133$ dalās ar $133$.

Pieņemsim, ka $11^{k+2} + 12^{2k+1}$ dalās ar $133$. Tad

$$11^{k+3} + 12^{2k+3} = 11\left(11^{k+2} + 12^{2k+1}\right) - 11 \cdot 12^{2k+1} + 12^{2k+3} = 11\left(11^{k+2} + 12^{2k+1}\right) + 133 \cdot 12^{2k+1}$$

arī dalās ar $133$. Apgalvojums pierādīts.


# <lo-sample/> LV.AMO.1975.11.4

Ja izliektam daudzskaldnim ir $s$ skaldņu, $n$ virsotņu un $l$ šķautņu, tad ir spēkā sakarība $s+n-l=2$. Izmantojot šo sakarību, atrast visu skaldņu visu leņķu summu izliektam daudzskaldnim, kuram ir $n$ virsotnes.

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

Apzīmēsim daudzskaldņa skaldņu malu skaitus ar $a_1,\ a_2,\ \ldots,\ a_s$. Tad visu leņķu summu var aprēķināt šādi:

$$180^{\circ}\cdot((a_1-2)+(a_2-2)+\ldots+(a_s-2))=180^{\circ}\cdot(a_1+a_2+\ldots+a_s-2s)=$$

$$180^{\circ}\cdot(2l-2s)=360^{\circ}(l-s)=360^{\circ}\cdot(n-2).$$

$a_1+a_2+\ldots+a_s=2l$, jo, skaitot visu skaldņu malas, mēs katru daudzskaldņa šķautni ieskaitām divas reizes.


# <lo-sample/> LV.AMO.1975.11.5

Uz riņķa līnijas atrodas galīgs daudzums loku, kas kopumā pārklāj visu riņķa līniju. Pierādīt, ka no šiem lokiem var atrast dažus tādus, kas kopumā arī pārklāj visu riņķa līniju, bet kuru summa nepārsniedz $720^{\circ}$. Vai uzdevuma apgalvojums paliek spēkā, ja sākumā bija dota bezgalīga loku sistēma? (Piezīme. Vienu punktu par loku neuzskata. Katrs loks mazāks par $360^{\circ}$.)

<small>

* questionType:
* domain:
* _questionType: QTY_ProveExistence,QTY_DecideUniversal
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: Geom
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>

## Atrisinājums-1

Ja no loku kopas ir iespējams izmest kādu loku tā, ka atlikušie loki pārklāj visu riņķa līniju, tad izmetīsim to. Turpināsim šo procesu, kamēr tas ir iespējams. Pierādīsim, ka rezultātā katru punktu pārklāj ne vairāk kā divi loki. No tā, protams, seko, ka šo loku summa nepārsniedz $720^{\circ}$.

Tiešām, ja kādu punktu $A$ pārklāj trīs loki, tad no tiem izvēlēsimies loku ar vistālāko "kreiso" galapunktu un loku ar vistālāko "labo" galapunktu (tas var būt arī viens loks). Atlikušo loku (vai abus atlikušos) var izmest no loku sistēmas, bet tā nevar būt, jo visi šādi loki jau ir izmesti.
