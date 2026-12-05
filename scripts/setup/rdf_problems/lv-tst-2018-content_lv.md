# <lo-sample/> LV.TST.2018.9_12.1

Pierādīt, ka $\sqrt[3]{99}<\sqrt[3]{5}+\sqrt[3]{25}<\sqrt[3]{100}$.

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Ievērojam, ka $(\sqrt[3]{5}+\sqrt[3]{25})^{3}=30+15(\sqrt[3]{5}+\sqrt[3]{25})$.

Tātad $\sqrt[3]{5}+\sqrt[3]{25}$ ir vienādojuma $x^{3}-15x-30=0$ reālā sakne.

Aplūkojam nepārtrauktu funkciju $f(x)=x^{3}-15x-30$. Apskatām funkcijas $f(x)$ vērtību punktā $\sqrt[3]{99}$:

$$
f(\sqrt[3]{99})=99-15\sqrt[3]{99}-30=69-15\sqrt[3]{99}=3(23-5\sqrt[3]{99})
$$

Tā kā $23^{3}=12167<12375=(5\sqrt[3]{99})^{3}$, tad $f(\sqrt[3]{99})<0$.

Apskatām funkcijas $f(x)$ vērtību punktā $\sqrt[3]{100}$:

$$
f(\sqrt[3]{100})=100-15\sqrt[3]{100}-30=70-15\sqrt[3]{100}=5(14-3\sqrt[3]{100})
$$

Tā kā $14^{3}=2744>2700=(3\sqrt[3]{100})^{3}$, tad $f(\sqrt[3]{100})>0$.

Pierādīsim, ka funkcija $f(x)$ ir augoša, ja $x>3$. Ja $x_1>x_2$, tad

$$
f(x_1)-f(x_2)=x_1^{3}-15x_1-30-x_2^{3}+15x_2+30=(x_1-x_2)(x_1^{2}+x_1x_2+x_2^{2}-15)
$$

Ievērojam, ka $x_1-x_2>0$ un $x_1^{2}+x_1x_2+x_2^{2}-15>0$, ja $x_1>x_2>3$. Tātad $f(x_1)>f(x_2)$ un funkcija $f(x)$ ir augoša, ja $x>3$.

Visas trīs dotās vērtības atrodas funkcijas augšanas apgabalā:

$$
\sqrt[3]{100}>\sqrt[3]{99}>\sqrt[3]{64}=4>3;
$$

$$
\sqrt[3]{5}+\sqrt[3]{25}>1+2=3
$$

Tā kā funkcija $f(x)$ ir nepārtraukta un augoša, turklāt $f(\sqrt[3]{99})<0$, $f(\sqrt[3]{5}+\sqrt[3]{25})=0$, $f(\sqrt[3]{100})>0$, tad esam pierādījuši nepieciešamo nevienādību $\sqrt[3]{99}<\sqrt[3]{5}+\sqrt[3]{25}<\sqrt[3]{100}$.


# <lo-sample/> LV.TST.2018.9_12.2

Divas vienādas riņķa līnijas $\omega_1$ un $\omega_2$ iekšēji pieskaras trešajai riņķa līnijai $\omega_3$ attiecīgi punktos $A$ un $B$. Caur $\omega_3$ brīvi izraudzītu punktu $M$ novilktas taisnes $MA$ un $MB$, kuras krusto $\omega_1$ un $\omega_2$ attiecīgi punktos $C$ un $D$. Pierādīt, ka $AB\parallel CD$.

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Riņķa līnijas $\omega_3$ diametrs $KL$, kas perpendikulārs pret taisni, kas savieno $\omega_1$ un $\omega_2$ centrus, ir visas figūras simetrijas ass. Tātad punkti $A$ un $B$ arī ir simetriski pret šo diametru (skat. 17. att.). Punkts $M_1$ ir punkta $M$ simetriskais punkts attiecībā pret taisni $KL$.

Nogriezņi $BM_1$ un $AM$ ir simetriski pret $KL$ un nogrieznis $BM_1$ krusto riņķa līniju $\omega_2$ punktā $C_1$, kas ir simetrisks punktam $C$. Taisnes $MM_1$ un $CC_1$ ir perpendikulāras pret simetrijas asi $KL$, tāpēc $MM_1\parallel CC_1$.

Pierādīsim, ka punkti $C,C_1,D$ atrodas uz vienas taisnes. Aplūkojam homotētiju ar centru punktā $B$. Šajā homotētijā punkts $C_1$ attēlojas par $M_1$ un punkts $D$ – par $M$, tātad $\omega_2$, kas apvilkta ap $BC_1D$, attēlojas par riņķa līniju $\omega_3$, kas apvilkta ap $BM_1M$. Tātad $MM_1\parallel C_1D$. Līdz ar to punkti $C$, $C_1$ un $D$ atrodas uz vienas taisnes, tāpēc $CD\parallel MM_1\parallel AB$.

![](LV.TST.2018.9_12.2A.png){ width=150px }

17. att.


# <lo-sample/> LV.TST.2018.9_12.3

Pierādīt, ka vienādojumam $5m^{2}-6mn+7n^{2}=20182018$ nav atrisinājuma naturālos skaitļos!

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Dotā vienādojuma abas puses reizinot ar $5$, iegūstam $25m^{2}-30mn+35n^{2}=100910090$ jeb $(5m-3n)^{2}+26n^{2}=100910090$.

Apskatām, ar ko var būt kongruents skaitļa kvadrāts pēc moduļa $13$:

| $k\pmod{13}$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $k^{2}\pmod{13}$ | $0$ | $1$ | $4$ | $9$ | $3$ | $12$ | $10$ | $10$ | $12$ | $3$ | $9$ | $4$ | $1$ |

Tā kā $26n^{2}\equiv 0\pmod{13}$ un $(5m-3n)^{2}$ pēc moduļa $13$ var pieņemt tikai vērtības $\{0;1;3;4;9;10;12\}$, tad vienādojuma kreisā puse nevar būt vienāda ar labo, jo $100910090\equiv 8\pmod{13}$.


# <lo-sample/> LV.TST.2018.9_12.4

Dota tukšu rūtiņu lenta garumā $n$. Divi spēlētāji pamīšus veic gājienus, pirmais spēlētājs sāk. Vienā gājienā spēlētājs izvēlas tukšu rūtiņu un nokrāso to vienā no trim krāsām: dzeltenu, sarkanu vai melnu. Spēle beidzas, kad visas rūtiņas ir nokrāsotas. Pirmais spēlētājs uzvar, ja beigās var atrast trīs secīgas rūtiņas, kuras nokrāsotas trīs dažādās krāsās, pretējā gadījumā uzvar otrais spēlētājs. Kādām $n$ vērtībām, pareizi spēlējot, uzvar pirmais spēlētājs un kādām – otrais?

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Krāsas apzīmējam attiecīgi ar $D$ – dzeltena, $S$ – sarkana, $M$ – melna.

1) Ja $n$ ir pāra skaitlis, tad otrais spēlētājs uzvarēs, jo var sadalīt rūtiņas pāros $(1;2),(3;4),\ldots,(n-1;n)$ un vienmēr otru rūtiņu pārī iekrāsot tieši tādā pašā krāsā kā tikko iekrāsojis pirmais spēlētājs. Līdz ar to nekādas trīs pēc kārtas esošas rūtiņas nebūs nokrāsotas trīs dažādās krāsās.

2) Ja $n=1$, tad uzvar otrais spēlētājs.

3) Ja $n=3$, tad uzvar otrais spēlētājs. Viņam jānokrāso kāda rūtiņa tādā pašā krāsā, kā to izdarīja pirmais spēlētājs.

4) Ja $n=5$, tad uzvar pirmais spēlētājs. Pirmajam spēlētājam pirmā rūtiņa jānokrāso dzeltenā krāsā.

- Ja otrais spēlētājs savā gājienā nokrāso $2.$ vai $5.$ rūtiņu, tad pirmais spēlētājs attiecīgi nokrāso $5.$ vai $2.$ rūtiņu citā krāsā. Veidojas situācija $D\ X\ \_\ \_\ Y$, kur $X$ un $Y$ ir dažādas krāsas. Lai kur arī gājienu veiktu otrais spēlētājs, pirmajam spēlētājam paliks viena tukša rūtiņa, kuru nokrāsojot, viņš var izveidot trīs secīgas rūtiņas trīs dažādās krāsās.
- Ja otrais spēlētājs savā gājienā nokrāso $3.$ vai $4.$ rūtiņu, tad pirmais spēlētājs attiecīgi nokrāso $4.$ vai $3.$ rūtiņu citā krāsā. Veidojas situācija $D\ \_\ X\ Y\ \_$, kur $X$ un $Y$ ir dažādas krāsas. Lai kur arī gājienu veiktu otrais spēlētājs, pirmajam spēlētājam paliks viena tukša rūtiņa, kuru nokrāsojot, viņš var izveidot trīs secīgas rūtiņas trīs dažādās krāsās.

5) Ja $n\geq 7$ un $n$ ir nepāra skaitlis, tad uzvar pirmais spēlētājs. Pirmajam spēlētājam pirmajā gājienā vidējā rūtiņa jānokrāso dzeltenā krāsā. Nezaudējot vispārīgumu, varam pieņemt, ka otrais spēlētājs nokrāso kādu rūtiņu pa kreisi no vidējās rūtiņas. Pirmais spēlētājs izdara gājienu pa labi no vidējās rūtiņas un aizkrāso trešo tukšo rūtiņu no vidus melnā krāsā, tas ir, veidojas situācija $D\ \_\ \_\ M$ – četras rūtiņas, kurām gala rūtiņas ir dažādās krāsās un pa vidu divas tukšas rūtiņas. Līdzko otrais spēlētājs nokrāsos kādu no šīm vidējām divām rūtiņām, tā pirmais spēlētājs var panākt, ka trīs secīgas rūtiņas ir nokrāsotas trīs dažādās krāsās. Līdz tam pirmais spēlētājs veic gājienus citās rūtiņās. Noteikti pienāks tāds brīdis, kad otrais spēlētājs nokrāsos kādu vidējo rūtiņu, jo vienmēr pēc otrā spēlētāja gājiena uz spēles laukuma ir nepāra skaits tukšu rūtiņu, tātad vai nu otrais spēlētājs ir nokrāsojis kādu vidējo rūtiņu, vai arī vēl ir kāda tukša rūtiņa kaut kur citur uz spēles laukuma.


# <lo-sample/> LV.TST.2018.9_12.5

Atrast visas funkcijas $f$, kas definētas reāliem skaitļiem, pieņem reālas vērtības un kurām visiem reāliem $x$ un $y$ izpildās sakarība $f(f(x+y))=f(x+y)+f(x)f(y)-xy$.

<small>

* questionType:
* domain:

</small>

## Atrisinājums-1

Der funkcija $f(x)=x$, jo $x+y=x+y+xy-xy$ jeb $0=0$.

Pierādīsim, ka citu derīgu funkciju nav. Apzīmējam $f(0)=c$. Tad, ievietojot $x=y=0$, iegūstam

$$f(c)=c^{2}+c \tag{1}$$

un tālāk, ievietojot dotajā vienādojumā $x=c$ un $y=-c$, iegūstam, ka

$$f(c)=c+f(c)f(-c)+c^{2}$$

Ievietojot iegūtajā vienādībā sakarību $(1)$, iegūstam, ka $f(c)f(-c)=0$, tātad $f(c)=0$ vai $f(-c)=0$.

Ievietojam sākotnējā vienādojumā $y=0$, tad

$$f(f(x))=f(x)(1+c) \tag{2}$$

Aplūkojam abus gadījumus:

- ja $f(c)=0$, tad $f(f(c))=f(0)=c$, bet no otras puses, ievietojot $x=c$ sakarībā $(2)$, iegūst, ka $f(f(c))=0$, tātad $c=0$;
- ja $f(-c)=0$, tad $f(f(-c))=f(0)=c$, bet no otras puses, ievietojot $x=-c$ sakarībā $(2)$, iegūst, ka $f(f(-c))=0$, tātad $c=0$.

Redzams, ka abos gadījumos $c=0$, tātad no $(2)$ izriet, ka

$$
f(f(x))=f(x) \tag{3}
$$

Ievērojot $(3)$, no sākotnējā vienādojuma iegūstam, ka $f(x)f(y)=xy$ visiem reāliem $x$ un $y$. Ievietojot šeit $y=1$, iegūstam, ka $f(x)=\frac{x}{f(1)}$. Ievietojot šo sakarību $(2)$, iegūstam, ka $\frac{x}{f^{2}(1)}=\frac{x}{f(1)}$, no kurienes izriet, ka $f(1)=1$. Tātad $f(x)=x$ visiem reāliem $x$.
