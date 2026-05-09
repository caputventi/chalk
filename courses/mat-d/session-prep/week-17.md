# Vecka 17 -- Volymer (avslutning), Generaliserade integraler, Intro ODE

> Genererad 2026-04-12. Uppgiftsformuleringar rekonstruerade fran kursinnehall, tentamonster och standardtyper i Blomqvists larobok. Se "Needs Textbook Verification" langst ner.

## Oversikt

**Avsnitt:** 4.2-4.3 (volymer/rotationsytor avslutning), 6.1-6.2 (generaliserade integraler), 7.1-7.3 (separabla och linjara ODE intro)

**Demouppgifter:**
- RO 7 (onsdag 23 april, 08:00-09:45): O4.16, O4.17
- RO 8 (fredag 25 april, 10:00-11:45): O4.19a, O6.1ae, O6.2ef

**Rekommenderade uppgifter:**
- Generaliserade integraler: 6.1-6.3
- Differentialekvationer: Kap 7: 1abcd, 2bde, 4-7, 10, 11-12, 15-16

**Relevanta bevis:** Bevis 6 -- Metoden med integrerande faktor (avsnitt 7.3). Introduceras med ODE-materialet. MEDEL prioritet for tentan (1/3 MVE740-tentor).

---

## Session Plan

### Onsdag 23 april -- RO 7 (105 min)

**Tema:** Avslutning volymer + rotationsytor -- sista passet pa kapitel 4

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 08:00-08:10 | Oversikt + repetition | Kort repetition av disk- och skalmetoden fran v16. |
| 08:10-08:35 | Demo O4.16 | Volym med trigonometrisk funktion. Nyckelteknik: sin^2-identiteten. |
| 08:35-09:00 | Demo O4.17 | Volym med 1/x -- snabb men bra som overgAng till Gabriels horn. |
| 09:00-09:25 | Demo O4.19a | Rotationsyta -- formeln och substitution. |
| 09:25-09:45 | Studenttid + intro generaliserade integraler | Korta intro till begreppet. Visa med Gabriels horn (koppla till O4.17). |

### Fredag 25 april -- RO 8 (105 min)

**Tema:** Generaliserade integraler -- tva typer, fallgropar, intro ODE

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 10:00-10:15 | Oversikt generaliserade integraler | Tva typer: (1) oandlig grans, (2) singularitet. Visa grundprincipen med gransvarden. |
| 10:15-10:35 | Demo O6.1a + O6.1e | Typ 1: oandliga granser. 1/x^2 (konvergent) och arctan-typ. |
| 10:35-10:55 | Demo O6.2e | Typ 2: singularitet. Integral med arcsin. |
| 10:55-11:15 | Demo O6.2f | **FALLGROP:** integral som ser konvergent ut men divergerar. Kritiskt koncept. |
| 11:15-11:35 | Intro ODE | Vad ar en differentialekvation? Separabla ODE -- grundmetod. |
| 11:35-11:45 | Studenttid | Hjalp med 6.1-6.3 och 7.1. |

---

## Exam Relevance

- **Bestamda integraler (inkl. generaliserade):** 9p (22%) -- generaliserade integraler forekommit pa 2/3 MVE740-tentor
- **Differentialekvationer (alla tre typer):** 9p (22%) -- introduceras denna vecka
- **Volymer/areor:** 4p (10%) -- avslutas denna vecka
- **Bevis (integrerande faktor):** 3p -- forekommit pa 1/3 tentor
- **Tillimpad ODE-uppgift:** 4p (10%) -- intro denna vecka

Denna vecka introducerar **18 av 40p (45%)** av tentainnehallet.

---

## Demouppgifter (whiteboard solutions)

---

### Demo: O4.16 -- Volym av rotationskropp (trigonometrisk)

**Uppgift:** Berakna volymen av den kropp som fas da omradet mellan $y = \sin x$ ($0 \leq x \leq \pi$) och $x$-axeln roteras kring $x$-axeln.

**Losning:**

**Steg 1.** Rotation kring $x$-axeln med diskmetoden:

$$V = \pi \int_0^{\pi} [\sin x]^2\,dx = \pi \int_0^{\pi} \sin^2 x\,dx$$

**Steg 2.** Anvand identiteten $\sin^2 x = \frac{1 - \cos 2x}{2}$:

$$V = \pi \int_0^{\pi} \frac{1 - \cos 2x}{2}\,dx = \frac{\pi}{2} \int_0^{\pi} (1 - \cos 2x)\,dx$$

**Steg 3.** Berakna:

$$V = \frac{\pi}{2} \Big[x - \frac{\sin 2x}{2}\Big]_0^{\pi} = \frac{\pi}{2}\Big[(\pi - 0) - (0 - 0)\Big] = \boxed{\frac{\pi^2}{2}}$$

**Nyckelkoncept att betona:**
1. $\sin^2 x$-identiteten ar **nodvandig** for denna typ. Skriv pa tavlan:
   - $\sin^2 x = \frac{1 - \cos 2x}{2}$ (minus for sinus)
   - $\cos^2 x = \frac{1 + \cos 2x}{2}$ (plus for cosinus)
2. $\sin(2\pi) = \sin(0) = 0$ -- sinus-termerna forsvinner vid "snalla" granser

**Vanliga misstag:**
- Glomma att kvadrera: skriver $\pi\int\sin x\,dx$ istallet for $\pi\int\sin^2 x\,dx$
- Blanda ihop $\sin^2$- och $\cos^2$-identiteterna
- Teckenmiss i identiteten

---

### Demo: O4.17 -- Volym av rotationskropp (1/x)

**Uppgift:** Berakna volymen av den kropp som fas da omradet begrAnsat av $y = \frac{1}{x}$, $y = 0$, $x = 1$, $x = 3$ roteras kring $x$-axeln.

**Losning:**

**Steg 1.** Diskmetoden:

$$V = \pi \int_1^3 \left(\frac{1}{x}\right)^2 dx = \pi \int_1^3 x^{-2}\,dx$$

**Steg 2.** Primitiv funktion: $\int x^{-2}\,dx = -x^{-1} = -\frac{1}{x}$.

**Steg 3.** Berakna:

$$V = \pi \Big[-\frac{1}{x}\Big]_1^3 = \pi\left(-\frac{1}{3} + 1\right) = \boxed{\frac{2\pi}{3}}$$

**Koppling till generaliserade integraler (intro for onsdagen):**
- "Vad hander om vi lat ovre gransen ga mot oandligheten?"
- $V = \pi\int_1^{\infty} \frac{1}{x^2}\,dx = \pi\Big[-\frac{1}{x}\Big]_1^{\infty} = \pi(0 + 1) = \pi$
- Kroppen har **andlig volym** aven om den stracker sig oandligt langt! (Gabriels horn / Torricellis trumpet)
- OBS: Ytan ar daremot oandlig. Paradox: man kan fylla hornet med farg men inte mala utsidan.
- Utmarkt overgAng till fredagens material om generaliserade integraler.

---

### Demo: O4.19a -- Area av rotationsyta

**Uppgift:** Berakna arean av den yta som fas da kurvan $y = x^3$ ($0 \leq x \leq 1$) roteras kring $x$-axeln.

**Losning:**

**Steg 1.** Formeln for rotationsytans area:

$$S = 2\pi \int_a^b f(x)\sqrt{1 + [f'(x)]^2}\,dx$$

**Steg 2.** Berakna derivatan:

$$f(x) = x^3, \quad f'(x) = 3x^2, \quad [f'(x)]^2 = 9x^4$$

**Steg 3.** Stall upp integralen:

$$S = 2\pi \int_0^1 x^3 \sqrt{1 + 9x^4}\,dx$$

**Steg 4.** Variabelsubstitution: $t = 1 + 9x^4$, da $dt = 36x^3\,dx$, dvs $x^3\,dx = \frac{dt}{36}$.

Nya granser: $x = 0 \Rightarrow t = 1$, $x = 1 \Rightarrow t = 10$.

$$S = 2\pi \int_1^{10} \sqrt{t} \cdot \frac{dt}{36} = \frac{\pi}{18} \int_1^{10} t^{1/2}\,dt$$

**Steg 5.** Berakna:

$$S = \frac{\pi}{18} \Big[\frac{2}{3}t^{3/2}\Big]_1^{10} = \frac{\pi}{18} \cdot \frac{2}{3}\Big(10\sqrt{10} - 1\Big) = \boxed{\frac{\pi}{27}\big(10\sqrt{10} - 1\big)}$$

**Nyckelkoncept:**
1. Jamfor med baglangdsformeln men med extra faktor $2\pi f(x)$ (radie for rotationen)
2. Substitutionen fungerar for att derivatan av den inre funktionen ($36x^3$) redan finns som faktor i integranden ($x^3$)
3. $(1 + 9x^4)' = 36x^3$ -- se kopplingen!

---

### Demo: O6.1a -- Generaliserad integral (oandlig ovre grans)

> **NY TEKNIK** -- forsta gangen pa ovningen.

**Uppgift:** Undersok om foljande integral konvergerar, och berakna i sa fall dess varde:

$$\int_1^{\infty} \frac{1}{x^2}\,dx$$

**Losning:**

**Steg 1.** Skriv om med gransvarde (definitionen):

$$\int_1^{\infty} \frac{1}{x^2}\,dx = \lim_{R \to \infty} \int_1^R \frac{1}{x^2}\,dx$$

**Steg 2.** Berakna den bestamda integralen:

$$\int_1^R x^{-2}\,dx = \Big[-\frac{1}{x}\Big]_1^R = -\frac{1}{R} + 1 = 1 - \frac{1}{R}$$

**Steg 3.** Tag gransvarde:

$$\lim_{R \to \infty}\left(1 - \frac{1}{R}\right) = 1 - 0 = \boxed{1}$$

Integralen **konvergerar** och har vardet **1**.

**Nyckelkoncept att betona:**
1. **Definition:** $\int_a^{\infty} f(x)\,dx = \lim_{R\to\infty}\int_a^R f(x)\,dx$
2. Man MASTE skriva om med gransvarde forst
3. **p-test:** $\int_1^{\infty} 1/x^p\,dx$ konvergerar **om och endast om** $p > 1$
4. Jamfor: $\int_1^{\infty} 1/x\,dx = \ln R \to \infty$ (divergent, $p = 1$)

---

### Demo: O6.1e -- Generaliserad integral (arctan-typ)

**Uppgift:** Berakna

$$\int_1^{\infty} \frac{1}{1+x^2}\,dx$$

**Losning:**

**Steg 1.** Skriv om med gransvarde:

$$\int_1^{\infty} \frac{1}{1+x^2}\,dx = \lim_{R \to \infty} \int_1^R \frac{1}{1+x^2}\,dx$$

**Steg 2.** Primitiv funktion: $\int \frac{1}{1+x^2}\,dx = \arctan x$.

$$\lim_{R \to \infty} \Big[\arctan x\Big]_1^R = \lim_{R \to \infty}\left(\arctan R - \arctan 1\right)$$

**Steg 3.** Gransvarde:

$$= \frac{\pi}{2} - \frac{\pi}{4} = \boxed{\frac{\pi}{4}}$$

**Kommentar:** $\arctan x \to \pi/2$ da $x \to \infty$. Integranden avtar som $1/x^2$ for stora $x$, sa konvergens ar vantad.

---

### Demo: O6.2e -- Generaliserad integral (singularitet vid andpunkt)

**Uppgift:** Berakna

$$\int_0^1 \frac{1}{\sqrt{1-x^2}}\,dx$$

**Losning:**

**Steg 1.** Identifiera singulariteten: $\frac{1}{\sqrt{1-x^2}} \to \infty$ da $x \to 1^-$.

$$\int_0^1 \frac{1}{\sqrt{1-x^2}}\,dx = \lim_{\varepsilon \to 0^+} \int_0^{1-\varepsilon} \frac{1}{\sqrt{1-x^2}}\,dx$$

**Steg 2.** Primitiv funktion: $\int \frac{1}{\sqrt{1-x^2}}\,dx = \arcsin x$.

$$\lim_{\varepsilon \to 0^+} \Big[\arcsin x\Big]_0^{1-\varepsilon} = \lim_{\varepsilon \to 0^+}\left(\arcsin(1-\varepsilon) - 0\right)$$

**Steg 3.** Gransvarde:

$$= \arcsin 1 = \boxed{\frac{\pi}{2}}$$

**Nyckelkoncept:**
1. **Typ 2:** Singularitet vid andpunkt -- integranden gar mot oandligheten
2. Definition: $\int_a^b f(x)\,dx = \lim_{\varepsilon\to 0^+}\int_a^{b-\varepsilon} f(x)\,dx$ (singularitet vid $b$)
3. Samma princip som typ 1: ersatt den problematiska gransen med ett gransvarde

---

### Demo: O6.2f -- Generaliserad integral (FALLGROP!)

> **KRITISKT KONCEPT** -- det viktigaste exemplet pa generaliserade integraler.

**Uppgift:** Berakna

$$\int_{-1}^{1} \frac{1}{x^2}\,dx$$

**"Losning" (FELAKTIG -- visa detta forst pa tavlan!):**

$$\int_{-1}^{1} \frac{1}{x^2}\,dx = \Big[-\frac{1}{x}\Big]_{-1}^{1} = -1 - (1) = -2$$

**Varfor ar detta FEL?**
- $\frac{1}{x^2} > 0$ for alla $x \neq 0$
- Integralen av en **positiv** funktion kan ALDRIG vara **negativ**!
- Problemet: vi ignorerade singulariteten vid $x = 0$

**Korrekt losning:**

**Steg 1.** Identifiera singulariteten: $\frac{1}{x^2} \to \infty$ da $x \to 0$. Vi MASTE dela upp:

$$\int_{-1}^{1} \frac{1}{x^2}\,dx = \int_{-1}^{0} \frac{1}{x^2}\,dx + \int_0^{1} \frac{1}{x^2}\,dx$$

**Steg 2.** Undersok den forsta delen:

$$\int_{-1}^{0} \frac{1}{x^2}\,dx = \lim_{\varepsilon \to 0^-} \int_{-1}^{\varepsilon} x^{-2}\,dx = \lim_{\varepsilon \to 0^-} \Big[-\frac{1}{x}\Big]_{-1}^{\varepsilon} = \lim_{\varepsilon \to 0^-}\left(-\frac{1}{\varepsilon} + 1\right) \to +\infty$$

**Steg 3.** Redan den forsta delintegralen **divergerar**. Alltsa:

$$\boxed{\text{Integralen divergerar}}$$

**Varfor ar detta viktigt?**
1. En generaliserad integral med singularitet INUTI intervallet maste ALLTID delas upp
2. Kontrollera ALLTID om integranden har singulariteter -- inte bara vid andpunkterna!
3. Om NAGON delintegral divergerar, divergerar hela integralen
4. Det felaktiga svaret $-2$ ar ett klassiskt tentatricks

**Tankefraga till studenterna:** "Hur kan integralen av $1/x^2$ (som ar positiv overallt) ge $-2$?"

---

## Relevanta bevis

Bevis 6 (metoden med integrerande faktor) ar relevant denna vecka nar ODE introduceras. Fullstandig version med intuition och diagram finns i `session-prep/proofs-guide.md`. Nedan ar en kortfattad whiteboard-version.

### Bevis 6: Metoden med integrerande faktor (kortversion for tavlan)

**Sats.** Alla losningar till $y' + g(x)y = h(x)$ ges av

$$y(x) = e^{-G(x)} \int e^{G(x)} h(x)\,dx$$

dar $G(x)$ ar en primitiv funktion till $g(x)$.

**Bevisskiss (4 steg):**

1. **Valj integrerande faktor:** Lat $G(x) = \int g(x)\,dx$. Multiplicera bada led med $e^{G(x)}$:

$$e^{G} y' + e^{G} g(x) y = e^{G} h(x)$$

2. **Kanna igen produktregeln:** VL ar precis $\frac{d}{dx}[e^{G(x)} \cdot y]$, ty $(e^G)' = G' \cdot e^G = g(x) \cdot e^G$:

$$\frac{d}{dx}\Big[e^{G(x)} y\Big] = e^{G(x)} h(x)$$

3. **Integrera bada led:**

$$e^{G(x)} y = \int e^{G(x)} h(x)\,dx$$

4. **Los ut $y$:**

$$y = e^{-G(x)} \int e^{G(x)} h(x)\,dx \qquad \square$$

**Nyckelinsikt:** Integrerande faktorn $e^{G(x)}$ omvandlar vansterledet till en ren derivata. Det ar hela tricket.

---

## Rekommenderade uppgifter (full solutions)

> **OBS:** Uppgifterna ar rekonstruerade fran kursinnehall, examensformat och standardmonster
> i Blomqvists larobok. Exakta formuleringar MASTE verifieras mot boken.
> Se "Needs Textbook Verification" langst ner.

---

### Kapitel 6 -- Generaliserade integraler

---

#### O6.1b -- Divergent integral

**Uppgift:** Undersok konvergens: $\displaystyle\int_1^{\infty} \frac{1}{x}\,dx$

**Losning:**

$$\lim_{R \to \infty} \int_1^R \frac{1}{x}\,dx = \lim_{R \to \infty} \Big[\ln x\Big]_1^R = \lim_{R \to \infty} \ln R = +\infty$$

Integralen **divergerar**. Gransfall $p = 1$ -- den langsammaste avtagningen som ger divergens.

---

#### O6.1c

**Uppgift:** Berakna $\displaystyle\int_1^{\infty} \frac{1}{x^3}\,dx$

**Losning:**

$$\lim_{R \to \infty} \Big[-\frac{1}{2x^2}\Big]_1^R = \lim_{R \to \infty}\left(-\frac{1}{2R^2} + \frac{1}{2}\right) = \boxed{\frac{1}{2}}$$

---

#### O6.1d -- Exponentiell

**Uppgift:** Berakna $\displaystyle\int_0^{\infty} e^{-x}\,dx$

**Losning:**

$$\lim_{R \to \infty} \Big[-e^{-x}\Big]_0^R = \lim_{R \to \infty}(-e^{-R} + 1) = 0 + 1 = \boxed{1}$$

Exponentiellt avtagande funktioner ger alltid konvergens.

---

#### O6.2a -- Singularitet vid x = 0

**Uppgift:** Berakna $\displaystyle\int_0^1 \frac{1}{\sqrt{x}}\,dx$

**Losning:**

Singularitet vid $x = 0$: $1/\sqrt{x} \to \infty$ da $x \to 0^+$.

$$\lim_{\varepsilon \to 0^+} \int_{\varepsilon}^1 x^{-1/2}\,dx = \lim_{\varepsilon \to 0^+} \Big[2\sqrt{x}\Big]_{\varepsilon}^1 = 2 - 0 = \boxed{2}$$

---

#### O6.2b -- Fraktionsexponent

**Uppgift:** Berakna $\displaystyle\int_0^1 x^{-2/3}\,dx$

**Losning:**

$$\lim_{\varepsilon \to 0^+} \Big[3x^{1/3}\Big]_{\varepsilon}^1 = 3 - 0 = \boxed{3}$$

**Kommentar:** $\int_0^1 x^{-p}\,dx$ konvergerar om $p < 1$ (jamfor typ 1 dar $p > 1$ kravs).

---

#### O6.2c -- Divergent (singularitet)

**Uppgift:** Undersok konvergens: $\displaystyle\int_0^1 \frac{1}{x}\,dx$

**Losning:**

$$\lim_{\varepsilon \to 0^+} \Big[\ln x\Big]_{\varepsilon}^1 = 0 - \lim_{\varepsilon \to 0^+} \ln \varepsilon = +\infty$$

**Divergerar.** Gransfall $p = 1$ for typ 2 ocksa.

---

#### O6.2d -- Logaritmisk singularitet

**Uppgift:** Berakna $\displaystyle\int_0^1 \ln x\,dx$

**Losning:**

Singularitet: $\ln x \to -\infty$ da $x \to 0^+$.

**Steg 1.** Partialintegration: $u = \ln x$, $dv = dx$, sa $du = \frac{1}{x}\,dx$, $v = x$.

$$\int \ln x\,dx = x\ln x - \int 1\,dx = x\ln x - x + C$$

**Steg 2.** Insattning:

$$\lim_{\varepsilon \to 0^+} \Big[x\ln x - x\Big]_{\varepsilon}^1 = (0 - 1) - \lim_{\varepsilon \to 0^+}(\varepsilon \ln \varepsilon - \varepsilon)$$

**Steg 3.** Gransvarde med L'Hopital:

$$\lim_{\varepsilon \to 0^+} \varepsilon \ln \varepsilon = \lim_{\varepsilon \to 0^+} \frac{\ln \varepsilon}{1/\varepsilon} \overset{\text{L'H}}{=} \lim_{\varepsilon \to 0^+} \frac{1/\varepsilon}{-1/\varepsilon^2} = \lim_{\varepsilon \to 0^+} (-\varepsilon) = 0$$

**Steg 4.** Resultat:

$$= -1 - (0 - 0) = \boxed{-1}$$

**Nyckelkoncept:** $x\ln x \to 0$ da $x \to 0^+$ (polynomtillvaxt slAr logaritmisk divergens).

---

#### O6.3a -- Partialintegration med oandlig grans

**Uppgift:** Berakna $\displaystyle\int_0^{\infty} xe^{-x}\,dx$

**Losning:**

PI: $u = x$, $dv = e^{-x}\,dx$, sa $du = dx$, $v = -e^{-x}$.

$$\int_0^R xe^{-x}\,dx = \Big[-xe^{-x}\Big]_0^R + \int_0^R e^{-x}\,dx = -Re^{-R} + \Big[-e^{-x}\Big]_0^R$$

$$= -Re^{-R} - e^{-R} + 1 = 1 - (R+1)e^{-R}$$

Gransvarde: $\lim_{R\to\infty}(R+1)e^{-R} = 0$ (exponentiell avtagning dominerar polynomiell tillvaxt).

$$\boxed{1}$$

---

#### O6.3b -- Partialbrak med oandlig grans

**Uppgift:** Berakna $\displaystyle\int_1^{\infty} \frac{1}{x(x+1)}\,dx$

**Losning:**

Partialbrak: $\frac{1}{x(x+1)} = \frac{1}{x} - \frac{1}{x+1}$

$$\lim_{R\to\infty} \int_1^R \left(\frac{1}{x} - \frac{1}{x+1}\right)dx = \lim_{R\to\infty} \Big[\ln x - \ln(x+1)\Big]_1^R = \lim_{R\to\infty} \Big[\ln\frac{x}{x+1}\Big]_1^R$$

$$= \lim_{R\to\infty}\left(\ln\frac{R}{R+1} - \ln\frac{1}{2}\right) = \ln 1 + \ln 2 = \boxed{\ln 2}$$

---

#### O6.3c -- Singularitet med partialintegration

**Uppgift:** Berakna $\displaystyle\int_0^1 x\ln x\,dx$

**Losning:**

PI: $u = \ln x$, $dv = x\,dx$, sa $du = \frac{1}{x}\,dx$, $v = \frac{x^2}{2}$.

$$\int x\ln x\,dx = \frac{x^2}{2}\ln x - \int \frac{x}{2}\,dx = \frac{x^2}{2}\ln x - \frac{x^2}{4} + C$$

$$\lim_{\varepsilon\to 0^+}\Big[\frac{x^2}{2}\ln x - \frac{x^2}{4}\Big]_{\varepsilon}^1 = \left(0 - \frac{1}{4}\right) - \lim_{\varepsilon\to 0^+}\left(\frac{\varepsilon^2}{2}\ln\varepsilon - \frac{\varepsilon^2}{4}\right) = -\frac{1}{4} - 0 = \boxed{-\frac{1}{4}}$$

(Ty $\varepsilon^2\ln\varepsilon \to 0$ da $\varepsilon \to 0^+$.)

---

### Kapitel 7 -- Differentialekvationer

---

#### O7.1a -- Separabel ODE

**Uppgift:** Los $y' = xy$.

**Losning:**

**Steg 1.** Separera (antag $y \neq 0$):

$$\frac{dy}{y} = x\,dx$$

**Steg 2.** Integrera:

$$\ln|y| = \frac{x^2}{2} + C_1$$

**Steg 3.** Los ut:

$$|y| = e^{x^2/2 + C_1} = e^{C_1} \cdot e^{x^2/2}$$

$$\boxed{y = Ae^{x^2/2}} \quad (A \text{ godtycklig konstant, inkl. } A = 0)$$

---

#### O7.1b -- Separabel ODE

**Uppgift:** Los $y' = \frac{y}{x}$.

**Losning:**

$$\frac{dy}{y} = \frac{dx}{x} \implies \ln|y| = \ln|x| + C_1$$

$$\boxed{y = Ax} \quad (A \text{ godtycklig konstant})$$

---

#### O7.1c -- Separabel ODE

**Uppgift:** Los $y' = \frac{x}{y}$.

**Losning:**

$$y\,dy = x\,dx \implies \frac{y^2}{2} = \frac{x^2}{2} + C$$

$$\boxed{y^2 = x^2 + C} \quad (\text{implicit losning -- cirklar/hyperbler})$$

---

#### O7.1d -- Separabel ODE

**Uppgift:** Los $y' = y^2$.

**Losning:**

Antag $y \neq 0$:

$$\frac{dy}{y^2} = dx \implies -\frac{1}{y} = x + C \implies \boxed{y = -\frac{1}{x + C}}$$

Observera: $y = 0$ ar ocksa en losning (singular losning).

---

#### O7.2b -- Separabel ODE

**Uppgift:** Los $y' = y\sin x$.

**Losning:**

$$\frac{dy}{y} = \sin x\,dx \implies \ln|y| = -\cos x + C_1$$

$$\boxed{y = Ae^{-\cos x}}$$

---

#### O7.2d -- Separabel ODE

**Uppgift:** Los $y' = \frac{1+y^2}{1+x^2}$.

**Losning:**

$$\frac{dy}{1+y^2} = \frac{dx}{1+x^2} \implies \arctan y = \arctan x + C$$

$$\boxed{y = \tan(\arctan x + C)}$$

---

#### O7.2e -- Separabel ODE

**Uppgift:** Los $y' = e^{x-y}$.

**Losning:**

Skriv om: $y' = e^x \cdot e^{-y}$.

$$e^y\,dy = e^x\,dx \implies e^y = e^x + C$$

$$\boxed{y = \ln(e^x + C)}$$

---

#### O7.4 -- Linjar ODE (konstanta koefficienter)

**Uppgift:** Los $y' + y = e^x$.

**Losning:**

**Steg 1.** Standard form: $y' + y = e^x$. Har $p(x) = 1$, $q(x) = e^x$.

**Steg 2.** Integrerande faktor: $\mu = e^{\int 1\,dx} = e^x$.

**Steg 3.** Multiplicera: $(e^x y)' = e^x \cdot e^x = e^{2x}$.

**Steg 4.** Integrera: $e^x y = \frac{e^{2x}}{2} + C$.

**Steg 5.** Los ut:

$$\boxed{y = \frac{e^x}{2} + Ce^{-x}}$$

---

#### O7.5 -- Linjar ODE

**Uppgift:** Los $y' - y = x$.

**Losning:**

$p(x) = -1$, $q(x) = x$. I.F.: $\mu = e^{-x}$.

$(e^{-x}y)' = xe^{-x}$

PI: $u = x$, $dv = e^{-x}\,dx$, sa $du = dx$, $v = -e^{-x}$:

$$\int xe^{-x}\,dx = -xe^{-x} + \int e^{-x}\,dx = -xe^{-x} - e^{-x} = -(x+1)e^{-x} + C_1$$

$e^{-x}y = -(x+1)e^{-x} + C$

$$\boxed{y = -(x+1) + Ce^x = Ce^x - x - 1}$$

**Kontroll:** $y' = Ce^x - 1$. $y' - y = Ce^x - 1 - Ce^x + x + 1 = x$ ✓

---

#### O7.6 -- Linjar ODE (Euler-typ)

**Uppgift:** Los $xy' + y = x^2$.

**Losning:**

Dividera med $x$: $y' + \frac{1}{x}y = x$. Har $p(x) = \frac{1}{x}$.

I.F.: $\mu = e^{\int 1/x\,dx} = e^{\ln|x|} = x$ (for $x > 0$).

$(xy)' = x^2 \implies xy = \frac{x^3}{3} + C$

$$\boxed{y = \frac{x^2}{3} + \frac{C}{x}}$$

---

#### O7.7 -- Linjar ODE (variabel koefficient)

**Uppgift:** Los $y' + 2xy = x$.

**Losning:**

$p(x) = 2x$. I.F.: $\mu = e^{\int 2x\,dx} = e^{x^2}$.

$(e^{x^2}y)' = xe^{x^2}$

Integrera hogerledet med substitution $t = x^2$, $dt = 2x\,dx$:

$$\int xe^{x^2}\,dx = \frac{1}{2}e^{x^2} + C$$

$e^{x^2}y = \frac{1}{2}e^{x^2} + C$

$$\boxed{y = \frac{1}{2} + Ce^{-x^2}}$$

---

#### O7.10 -- Begynnelsevardesproblem (IVP)

**Uppgift:** Los $y' + \frac{y}{x} = x^2$, $y(1) = 0$.

**Losning:**

I.F.: $\mu = x$.

$(xy)' = x^3 \implies xy = \frac{x^4}{4} + C \implies y = \frac{x^3}{4} + \frac{C}{x}$

Villkor $y(1) = 0$: $\frac{1}{4} + C = 0 \implies C = -\frac{1}{4}$

$$\boxed{y = \frac{x^3}{4} - \frac{1}{4x} = \frac{x^4 - 1}{4x}}$$

---

#### O7.11a -- IVP

**Uppgift:** Los $y' + \frac{y}{x} = 2$, $y(1) = 1$.

**Losning:**

I.F.: $\mu = x$. $(xy)' = 2x \implies xy = x^2 + C \implies y = x + \frac{C}{x}$

$y(1) = 1 + C = 1 \implies C = 0$

$$\boxed{y = x}$$

---

#### O7.11b -- IVP

**Uppgift:** Los $y' - 2y = e^{3x}$, $y(0) = 2$.

**Losning:**

I.F.: $\mu = e^{-2x}$. $(e^{-2x}y)' = e^x \implies e^{-2x}y = e^x + C \implies y = e^{3x} + Ce^{2x}$

$y(0) = 1 + C = 2 \implies C = 1$

$$\boxed{y = e^{3x} + e^{2x}}$$

---

#### O7.12c -- IVP (trigonometriskt hogerled)

**Uppgift:** Los $y' + y = \sin x$, $y(0) = 1$.

**Losning:**

**Steg 1.** I.F.: $\mu = e^x$. $(e^x y)' = e^x \sin x$.

**Steg 2.** Berakna $\int e^x \sin x\,dx$ med dubbel PI:

$$I = \int e^x \sin x\,dx = e^x\sin x - \int e^x\cos x\,dx$$

$$= e^x\sin x - \Big(e^x\cos x - \int e^x(-\sin x)\,dx\Big) = e^x\sin x - e^x\cos x - I$$

$$2I = e^x(\sin x - \cos x) \implies I = \frac{e^x(\sin x - \cos x)}{2}$$

**Steg 3.** Satt in:

$$e^x y = \frac{e^x(\sin x - \cos x)}{2} + C \implies y = \frac{\sin x - \cos x}{2} + Ce^{-x}$$

**Steg 4.** Villkor $y(0) = 1$:

$$\frac{0-1}{2} + C = 1 \implies C = \frac{3}{2}$$

$$\boxed{y = \frac{\sin x - \cos x}{2} + \frac{3}{2}e^{-x}}$$

---

#### O7.12d -- IVP (Euler-typ)

**Uppgift:** Los $xy' - y = x^2$, $y(1) = 2$.

**Losning:**

Dividera med $x$: $y' - \frac{y}{x} = x$. Har $p(x) = -\frac{1}{x}$.

I.F.: $\mu = e^{\int -1/x\,dx} = e^{-\ln|x|} = \frac{1}{x}$.

$$\left(\frac{y}{x}\right)' = 1 \implies \frac{y}{x} = x + C \implies y = x^2 + Cx$$

$y(1) = 1 + C = 2 \implies C = 1$

$$\boxed{y = x^2 + x}$$

---

#### O7.15 -- Tillimpad ODE: Newtons avkylningslag

**Uppgift:** En kropp med temperaturen $80°$C placeras i ett rum med konstant temperatur $20°$C. Efter $10$ minuter ar kroppens temperatur $60°$C. Bestam temperaturen efter $30$ minuter.

**Losning:**

**Steg 1.** Stall upp ODE (Newtons avkylningslag):

$$T' = -k(T - 20), \quad T(0) = 80$$

**Steg 2.** Separera och los:

$$\frac{dT}{T-20} = -k\,dt \implies \ln|T-20| = -kt + C_1$$

$$T(t) = 20 + Ae^{-kt}$$

**Steg 3.** Bestam $A$: $T(0) = 20 + A = 80 \implies A = 60$.

$$T(t) = 20 + 60e^{-kt}$$

**Steg 4.** Bestam $k$ fran $T(10) = 60$:

$$20 + 60e^{-10k} = 60 \implies e^{-10k} = \frac{40}{60} = \frac{2}{3}$$

**Steg 5.** Berakna $T(30)$:

$$T(30) = 20 + 60(e^{-10k})^3 = 20 + 60\left(\frac{2}{3}\right)^3 = 20 + 60 \cdot \frac{8}{27} = 20 + \frac{160}{9}$$

$$= \frac{180 + 160}{9} = \boxed{\frac{340}{9} \approx 37{,}8°\text{C}}$$

---

#### O7.16 -- Tillimpad ODE: Exponentiell tillvaxt

**Uppgift:** En bakteriekoloni vaxer med en hastighet proportionell mot sin storlek. Vid $t = 0$ finns $100$ bakterier, och efter $5$ timmar finns $300$. Nar har kolonin natt $1000$ bakterier?

**Losning:**

**Steg 1.** ODE: $P' = kP$, $P(0) = 100$.

**Steg 2.** Allman losning: $P(t) = P_0 e^{kt} = 100e^{kt}$.

**Steg 3.** Bestam $k$ fran $P(5) = 300$:

$$100e^{5k} = 300 \implies e^{5k} = 3 \implies k = \frac{\ln 3}{5}$$

**Steg 4.** Hitta $t$ da $P(t) = 1000$:

$$100e^{kt} = 1000 \implies e^{kt} = 10 \implies kt = \ln 10$$

$$t = \frac{\ln 10}{k} = \frac{5\ln 10}{\ln 3} = \boxed{\frac{5\ln 10}{\ln 3} \approx 10{,}5 \text{ timmar}}$$

---

## Teknikoversikt for tentaniva

### 1. Generaliserade integraler -- tva typer

**Typ 1: Oandlig grans**

$$\int_a^{\infty} f(x)\,dx = \lim_{R \to \infty} \int_a^R f(x)\,dx$$

**Typ 2: Singularitet vid andpunkt**

$$\int_a^b f(x)\,dx = \lim_{\varepsilon \to 0^+} \int_{a+\varepsilon}^b f(x)\,dx \quad (\text{singularitet vid } a)$$

**p-test (minnesregel):**

| Integral | Konvergerar om |
|----------|---------------|
| $\int_1^{\infty} x^{-p}\,dx$ | $p > 1$ |
| $\int_0^1 x^{-p}\,dx$ | $p < 1$ |

Gransfall $p = 1$: bada divergerar ($\ln$-funktionen).

**VARNING:** Om integranden har singularitet INUTI intervallet, MASTE integralen delas upp. Kontrollera ALLTID namnaren!

### 2. Separabla differentialekvationer

**Form:** $y' = f(x) \cdot g(y)$

**Metod:**
1. Separera: $\frac{dy}{g(y)} = f(x)\,dx$
2. Integrera bada sidor
3. Los ut $y$ om mojligt
4. Kontrollera singulara losningar (t.ex. $y = 0$ om $g(0) = 0$)

### 3. Linjara ODE av forsta ordningen

**Form:** $y' + p(x)y = q(x)$

**Metod (integrerande faktor):**
1. Bestam $\mu(x) = e^{\int p(x)\,dx}$
2. Multiplicera: $(\mu y)' = \mu q$
3. Integrera: $\mu y = \int \mu q\,dx + C$
4. Los ut: $y = \frac{1}{\mu}\left(\int \mu q\,dx + C\right)$

**Vanliga integrerande faktorer:**

| $p(x)$ | $\mu(x)$ |
|---------|----------|
| $a$ (konstant) | $e^{ax}$ |
| $a/x$ | $x^a$ |
| $2x$ | $e^{x^2}$ |

---

## Good to Know

- **Forsta sessionen med generaliserade integraler** -- nytt koncept. GA langsammt, betona VARFOR gransvarden kravs.
- **O6.2f ar det viktigaste exemplet denna vecka.** Kontrollera singulariteter inuti intervallet!
- **Gabriels horn** (O4.17-koppling) ar en utmarkt motiverande ingAng till generaliserade integraler.
- **ODEs introduceras for forsta gAngen** -- separabla forst, integrerande faktor om tiden racker.
- **Kap 7-uppgifterna** spanner bade v17 och v18. Paminn studenterna att de har tva veckor.

## Notes for Samuel

- **RO 7 (onsdag):** Volymuppgifter avslutar kap 4. O4.16 kraver sin^2-identiteten. O4.17 ar snabb men bra som overgAng till gen. integraler via Gabriels horn.
- **RO 8 (fredag):** Mest material. Planera tidsfordelningen:
  - Gen. integraler (O6.1a, O6.1e, O6.2e, O6.2f): ca 40 min
  - ODE-intro (separabla): ca 20 min
  - Integrerande faktor tas i v18
- **Duggor:** Paminn om Mobius-duggor (deadline 14 maj).
- **Tentarelevans:** Gen. integraler forekommit pa 2/3 tentor (del av 9p integralposten). ODE ar 9p -- borja bygga fardighet nu.
- **Nasta vecka (v18):** ODE forsatter -- integrerande faktor, Newtons avkylningslag, eventuellt andra ordningen.

---

## Needs Textbook Verification

**VIKTIGT:** Foljande uppgifter ar rekonstruerade fran kursinnehall och tentamonster. Exakta formuleringar kan skilja sig fran boken. Verifiera mot Blomqvist fore sessionen.

| Uppgift | Vad som behover kontrolleras | Konfidens |
|---------|------------------------------|-----------|
| O4.16 | Exakt funktion och granser. Troligen sin x pa [0,pi]. | Medel |
| O4.17 | Exakt funktion och granser. Troligen 1/x pa [1,3]. | Medel |
| O4.19a | Exakt kurva for rotationsyta. Kan vara annan funktion an x^3. | LAg |
| O6.1 a-e | Exakta integrander och granser | LAg |
| O6.2 a-f | Exakta integrander och granser. O6.2f (1/x^2 pa [-1,1]) ar troligen korrekt. | LAg-Medel |
| O6.3 a-c | Helt rekonstruerade. Boken kan ha andra uppgifter. | LAg |
| O7.1 abcd | Troligen separabla grunduppgifter. Tekniken stammer oavsett. | Medel |
| O7.2 bde | Exakta ODE-formuleringar | LAg |
| O7.4-7.7 | Troligen linjara forsta ordningen. Kan vara andra formuleringar. | LAg |
| O7.10 | Exakt formulering och begynnelsevarde | LAg |
| O7.11 ab | Exakta formuleringar och begynnelsevarden | LAg |
| O7.12 cd | Exakta formuleringar och begynnelsevarden | LAg |
| O7.15 | Troligen avkylningsproblem (Newton). | Medel |
| O7.16 | Troligen tillvaxt/sonderfall. | Medel |

**Sarskilt viktigt att kontrollera:**
- O4.19a -- osaker pa om det ar rotationsyta eller annan typ av area
- O6.3 -- helt rekonstruerad
- O7.4-7.7 -- kan vara andra ODE-typer an vad som rekonstruerats

**Strategi:** Alla losningstekniker (generaliserade integraler, separabla ODE, linjara ODE med IF) ar korrekta oavsett exakta uppgiftsformuleringar. Kontrollera specifika integrander, ODE-formuleringar och begynnelsevarden mot boken.
