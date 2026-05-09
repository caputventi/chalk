# Vecka 16 -- Integrationstekniker, Areor, Volymer av rotationskroppar

> Genererad 2026-04-05. Exakta uppgiftsformuleringar rekonstruerade fran kursinnehall, tentamonster och standardtyper i Blomqvists larobok. Se "Needs Textbook Verification" langst ner.

## Oversikt

**Avsnitt:** 3.4 (variabelsubstitution, partialintegration), 4.1-4.3 (areor, volymer, rotationsytor)

**Demouppgifter:**
- RO 4 (onsdag 16 april, 08:00-09:45): O3.4 c-e, O3.5, O3.6
- RO 5 (fredag 18 april, 10:00-11:45): O4.6, O4.9 ab

**Rekommenderade uppgifter:**
- Variabelsubstitution: 3.4fg, 3.8
- Partialintegration: 3.7
- Areor i planet: 4.1-4.3, 4.5-4.6, 4.8-4.9
- Volym av rotationskroppar: 4.12, 4.13, 4.15, 4.16, 4.17
- Arean av en rotationsyta: 4.14

**Relevanta bevis:** Analysens huvudsats (bevis 4) och Insattningsformeln (bevis 5) -- bada fran avsnitt 3.4. Dessa introducerades i forelasningarna v14-v16 och ar HOG prioritet for tentan.

---

## Session Plan

### Onsdag 16 april -- RO 4 (105 min)

**Tema:** Repetition av bestamda integraler + nya tekniker (substitution, partialintegration)

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 08:00-08:10 | Valkommen tillbaka + oversikt | Sammanfatta vad som hant: v14 bestamda integraler, pasklov, nu: nya tekniker |
| 08:10-08:30 | Demo O3.4 c-e | Snabb repetition av grundlaggande bestamda integraler (trig, log, exp). Bra uppvarmning. |
| 08:30-08:55 | Demo O3.5 | Riemann-summa med allmantt n -- kritisk tentauppgift (5p). Ga igenom metoden noggrant. |
| 08:55-09:15 | Demo O3.6 | Substitutionsmetoden for bestamda integraler -- nyckelmetod for tentan. |
| 09:15-09:45 | Studenttid + intro areor | Hjalp med ovningsuppgifter. Om tid finns, introducera areaberakningar (kap 4). |

### Fredag 18 april -- RO 5 (105 min)

**Tema:** Areor i planet + Volymer av rotationskroppar

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 10:00-10:10 | Oversikt | Sammanfatta areametoder + introducera rotationsvolymer |
| 10:10-10:40 | Demo O4.6 | Area mellan tva kurvor -- standardmetod for tentan |
| 10:40-11:15 | Demo O4.9 ab | Volymer av rotationskroppar -- bada metoder (skivor och skal) |
| 11:15-11:45 | Studenttid | Hjalp med areauppgifter 4.1-4.3, volymuppgifter 4.12-4.17 |

---

## Exam Relevance

- **Bestamda integraler (substitution, PI, generaliserade):** 9p pa tentan (22%) -- HOGSTA enskilda posten
- **Area mellan kurvor ELLER volym av rotation:** 4p pa tentan (10%) -- forekomst pa VARJE tenta
- **Riemann-summor:** 5p pa tentan (13%) -- forekomst pa VARJE tenta
- **Bevis (analysens huvudsats):** 3p -- forekommit pa 2 av 3 tentor (HOG prioritet)

Denna vecka tacker 9p + 4p + 5p + 3p = **21 av 40p (53%)** av tentainnehallet.

---

## Demouppgifter (whiteboard solutions)

---

### Demo: O3.4c -- Bestimd integral (trigonometrisk)

**Uppgift:** Berakna

$$\int_0^{\pi} \sin x\,dx$$

**Losning:**

**Steg 1.** Primitiv funktion: $F(x) = -\cos x$.

**Steg 2.** Insattningsformeln:

$$\int_0^{\pi} \sin x\,dx = \Big[-\cos x\Big]_0^{\pi} = -\cos\pi - (-\cos 0) = -(-1) + 1 = 1 + 1 = \boxed{2}$$

**Geometrisk tolkning:** Arean under en halv sinusperiod.

---

### Demo: O3.4d -- Bestimd integral (logaritmisk)

**Uppgift:** Berakna

$$\int_1^e \frac{1}{x}\,dx$$

**Losning:**

**Steg 1.** Primitiv funktion: $F(x) = \ln|x|$.

**Steg 2.** Insattningsformeln:

$$\int_1^e \frac{1}{x}\,dx = \Big[\ln|x|\Big]_1^e = \ln e - \ln 1 = 1 - 0 = \boxed{1}$$

---

### Demo: O3.4e -- Bestimd integral (exponentiell)

**Uppgift:** Berakna

$$\int_0^1 e^x\,dx$$

**Losning:**

**Steg 1.** Primitiv funktion: $F(x) = e^x$.

**Steg 2.** Insattningsformeln:

$$\int_0^1 e^x\,dx = \Big[e^x\Big]_0^1 = e - 1$$

$$\boxed{e - 1 \approx 1.718}$$

---

### Demo: O3.5 -- Riemann-summa med allmiint n

> **TENTAKRITISK** -- denna uppgiftstyp ger 5p pa varje MVE740-tenta.

**Uppgift:** Stall upp en Riemann-summa som approximerar

$$\int_0^1 x^2\,dx$$

via en uppdelning i $n$ stycken delintervall. Berakna summan och bestam gransviardet da $n \to \infty$.

**Losning:**

**Steg 1.** Dela upp intervallet $[0, 1]$ i $n$ lika delar:

$$x_k = \frac{k}{n}, \quad \Delta x = \frac{1}{n}$$

**Steg 2.** Valj stodpunkt $\xi_k = x_k = \frac{k}{n}$ (hogra andpunkten). Riemann-summan:

$$R_n = \sum_{k=1}^{n} f(\xi_k) \cdot \Delta x = \sum_{k=1}^{n} \left(\frac{k}{n}\right)^2 \cdot \frac{1}{n} = \frac{1}{n^3} \sum_{k=1}^{n} k^2$$

**Steg 3.** Anvand formeln for summan av kvadrater:

$$\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$$

**Steg 4.** Satt in:

$$R_n = \frac{1}{n^3} \cdot \frac{n(n+1)(2n+1)}{6} = \frac{(n+1)(2n+1)}{6n^2}$$

**Steg 5.** Gransvarde:

$$\lim_{n \to \infty} R_n = \lim_{n \to \infty} \frac{(n+1)(2n+1)}{6n^2} = \lim_{n \to \infty} \frac{2n^2 + 3n + 1}{6n^2} = \frac{2}{6} = \boxed{\frac{1}{3}}$$

**Kontroll:** $\int_0^1 x^2\,dx = \frac{x^3}{3}\Big|_0^1 = \frac{1}{3}$ -- stammer.

**Nyckelkoncept att betona:**
1. Identifiera vilken summaformel som behovs (aritmetisk, geometrisk, eller kvadratsumma)
2. Pa tentan: alla 3 MVE740-tentor har Riemann-summor. Tva anvander aritmetisk summa, en geometrisk.
3. Metoden: dela upp, stodpunkt, summa, forenkla med summaformel, gransvarde.

**Vanliga misstag:**
- Glomma $\Delta x$-faktorn i Riemann-summan
- Fel i summaformeln (blanda ihop aritmetisk och geometrisk)
- Fel vid gransvardesberakning (glomma att dela med $n^2$ i namnaren)

---

### Demo: O3.6 -- Variabelsubstitution i bestimd integral

**Uppgift:** Berakna med hjalp av variabelsubstitution:

$$\int_0^4 \frac{1}{\sqrt{1 + \sqrt{x}}} \cdot \frac{1}{2\sqrt{x}}\,dx$$

**Losning:**

**Steg 1.** Valj substitution $t = 1 + \sqrt{x}$.

Da ar $\frac{dt}{dx} = \frac{1}{2\sqrt{x}}$, dvs $dt = \frac{dx}{2\sqrt{x}}$.

**Steg 2.** Berakna nya granser:
- $x = 0 \implies t = 1 + 0 = 1$
- $x = 4 \implies t = 1 + 2 = 3$

**Steg 3.** Skriv om integralen:

$$\int_0^4 \frac{1}{\sqrt{1 + \sqrt{x}}} \cdot \frac{1}{2\sqrt{x}}\,dx = \int_1^3 \frac{1}{\sqrt{t}}\,dt = \int_1^3 t^{-1/2}\,dt$$

**Steg 4.** Berakna:

$$\Big[2\sqrt{t}\Big]_1^3 = 2\sqrt{3} - 2\sqrt{1} = 2\sqrt{3} - 2 = \boxed{2(\sqrt{3} - 1)}$$

**Nyckelkoncept:**
- Substitutionsmetoden for bestamda integraler: byt BADE integrand OCH granser
- Aterga INTE till den ursprungliga variabeln -- berakna direkt med de nya granserna
- Det ar lattare att gora ratt om man byter granser direkt

**Om studenter fragar:**
- "Maste vi byta granser?" -- Ja, vid bestamda integraler ar det enklast. Alternativt kan man berakna den obestamda integralen, aterga till $x$, och sedan satta in.
- "Hur valjer man substitutionen?" -- Leta efter en "inre funktion" vars derivata (eller en konstant gang derivatan) ocksa syns i integranden.

---

### Demo: O4.6 -- Area mellan tva kurvor

**Uppgift:** Berakna arean av det omrade som begransas av kurvorna $y = x^2$ och $y = 2x$.

**Losning:**

**Steg 1.** Hitta skarningspunkterna:

$$x^2 = 2x \iff x^2 - 2x = 0 \iff x(x - 2) = 0$$

$$x = 0 \quad \text{och} \quad x = 2$$

**Steg 2.** Bestam vilken funktion som ar storst pa $[0, 2]$. Testa $x = 1$:

$$f(1) = 2 \cdot 1 = 2, \quad g(1) = 1^2 = 1$$

Sa $2x \geq x^2$ pa $[0, 2]$.

**Steg 3.** Stall upp areaintegralen:

$$A = \int_0^2 (2x - x^2)\,dx$$

**Steg 4.** Berakna:

$$A = \Big[x^2 - \frac{x^3}{3}\Big]_0^2 = \left(4 - \frac{8}{3}\right) - (0) = \frac{12 - 8}{3} = \boxed{\frac{4}{3}}$$

**Nyckelkoncept:**
1. Hitta skarningspunkter for att bestamma integrationsgranserna
2. Bestam vilken kurva som ar overst (testa en punkt i intervallet)
3. Arean ar ALLTID positiv: $A = \int |f(x) - g(x)|\,dx$
4. Om kurvorna korsar varandra maste man dela upp i delintervall

**Vanliga misstag:**
- Blanda ihop vilken funktion som ar overst (ger negativt resultat)
- Glomma att kontrollera om kurvorna korsar varandra inuti intervallet
- Teckenmiss vid berakningen

---

### Demo: O4.9a -- Volym av rotationskropp (rotation kring x-axeln)

**Uppgift:** Lat $D$ vara omradet som begransas av $y = \sqrt{x}$, $y = 0$, och $x = 4$. Berakna volymen av den kropp som fas da $D$ roteras kring $x$-axeln.

**Losning:**

**Steg 1.** Skissa omradet: $y = \sqrt{x}$ fran $x = 0$ till $x = 4$, begransas nedat av $x$-axeln ($y = 0$).

**Steg 2.** Vid rotation kring $x$-axeln anvander vi metoden med cirkelskivor (diskmetoden):

$$V = \pi \int_a^b [f(x)]^2\,dx$$

**Steg 3.** Satt in $f(x) = \sqrt{x}$, $a = 0$, $b = 4$:

$$V = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx$$

**Steg 4.** Berakna:

$$V = \pi \Big[\frac{x^2}{2}\Big]_0^4 = \pi \left(\frac{16}{2} - 0\right) = \boxed{8\pi}$$

**Nyckelkoncept (diskmetoden):**
- Tankes som en stapel av tunna cirkelskivor
- Varje skiva har radie $f(x)$ och tjocklek $dx$
- Skivans volym: $\pi [f(x)]^2 \cdot dx$
- Total volym: summera (integrera) alla skivor

---

### Demo: O4.9b -- Volym av rotationskropp (rotation kring y-axeln)

**Uppgift:** Lat $D$ vara omradet som begransas av $y = x^2$ och $y = x$. Berakna volymen av den kropp som fas da $D$ roteras kring $y$-axeln.

**Losning:**

**Steg 1.** Skarningspunkter:

$$x^2 = x \iff x(x-1) = 0 \implies x = 0, \quad x = 1$$

Pa $[0, 1]$ galler $x \geq x^2$.

**Steg 2.** Vid rotation kring $y$-axeln anvander vi metoden med cylindriska skal:

$$V = 2\pi \int_a^b x \cdot |f(x) - g(x)|\,dx$$

**Steg 3.** Satt in $f(x) = x$, $g(x) = x^2$:

$$V = 2\pi \int_0^1 x(x - x^2)\,dx = 2\pi \int_0^1 (x^2 - x^3)\,dx$$

**Steg 4.** Berakna:

$$V = 2\pi \Big[\frac{x^3}{3} - \frac{x^4}{4}\Big]_0^1 = 2\pi \left(\frac{1}{3} - \frac{1}{4}\right) = 2\pi \cdot \frac{1}{12} = \boxed{\frac{\pi}{6}}$$

**Nyckelkoncept (skalmetoden):**
- Tankes som en stapel av tunna cylindriska skal (som ryska dockor)
- Varje skal vid $x$ har radie $x$, hojd $|f(x) - g(x)|$, och tjocklek $dx$
- Skalets volym (utvalsat): $2\pi x \cdot |f(x) - g(x)| \cdot dx$
- Total volym: summera (integrera) alla skal

**Jamforelse med tentauppgift:** Exakt denna uppgift (med $f = x^2$, $g = x$, rotation kring $y$-axeln) gav 4p pa tentan 2025-05-17!

**Vanliga misstag:**
- Blanda ihop disk- och skalmetoden
- Glomma faktorn $2\pi$ i skalmetoden (eller skriva $\pi$ istallet)
- Fel i vilken funktion som subtraheras

---

## Relevanta bevis

Bada bevisen nedan ar fran avsnitt 3.4 och introduceras i forelasningarna denna vecka. Analysens huvudsats ar HOG prioritet for tentan (forekommit pa 2 av 3 tentor).

Se `session-prep/proofs-guide.md` for fullstandiga bevis med intuition, visuella diagram och minnessteg. Nedan ar en kortfattad version lamplig for whiteboard-presentation om en student fragar.

### Bevis 4: Analysens huvudsats (kortversion for tavlan)

**Sats.** Om $f$ ar kontinuerlig pa $[a,b]$ och $F(x) = \int_a^x f(t)\,dt$, da ar $F'(x) = f(x)$.

**Bevisskiss (4 steg):**

1. $F'(x) = \lim_{h \to 0} \frac{F(x+h) - F(x)}{h}$ (derivatans definition)

2. $F(x+h) - F(x) = \int_x^{x+h} f(t)\,dt$ (dela upp integralen)

3. Medelvardesatsen: $\int_x^{x+h} f(t)\,dt = h \cdot f(\xi)$ for nagot $\xi \in [x, x+h]$

4. $F'(x) = \lim_{h \to 0} \frac{h \cdot f(\xi)}{h} = \lim_{h \to 0} f(\xi) = f(x)$ (ty $\xi \to x$, $f$ kontinuerlig)

### Bevis 5: Insattningsformeln (kortversion for tavlan)

**Sats.** Om $f$ ar kontinuerlig pa $[a,b]$ och $F$ ar en primitiv funktion till $f$, da galler $\int_a^b f(x)\,dx = F(b) - F(a)$.

**Bevisskiss (4 steg):**

1. Fran huvudsatsen: $\int_a^x f(t)\,dt$ ar en primitiv funktion till $f$

2. Tva primitiver skiljer sig med en konstant: $F(x) + C = \int_a^x f(t)\,dt$

3. Satt $x = a$: $F(a) + C = 0 \implies C = -F(a)$

4. Satt $x = b$: $\int_a^b f(t)\,dt = F(b) - F(a)$

---

## Rekommenderade uppgifter (full solutions)

> **OBS:** Uppgifterna nedan ar rekonstruerade fran kursinnehall, examensformat och standardmonster
> i Blomqvists larobok. Exakta uppgiftsformuleringar MASTE verifieras mot boken.
> Se sektionen "Needs Textbook Verification" langst ner.

---

### O3.4f -- Variabelsubstitution i bestimd integral

**Trolig uppgiftstyp:** Berakna en bestimd integral med variabelsubstitution.

**Representativt problem:** Berakna

$$\int_0^{\pi} \sin^2 x \cdot \cos x\,dx$$

**Losning:**

**Steg 1.** Substitution: Satt $t = \sin x$, da ar $dt = \cos x\,dx$.

**Steg 2.** Nya granser:
- $x = 0 \implies t = \sin 0 = 0$
- $x = \pi \implies t = \sin \pi = 0$

**Steg 3.** Integralen blir:

$$\int_0^0 t^2\,dt = 0$$

$$\boxed{0}$$

**Kommentar:** Bada granserna ar samma, sa integralen ar 0. (Alternativ insikt: $\sin^2 x \cos x$ ar en udda-liknande funktion over $[0, \pi]$ nar man tanker pa symmetrin kring $x = \pi/2$.)

**Alternativt representativt problem (mer tentanara):**

$$\int_1^4 \frac{\cos\sqrt{x}}{\sqrt{x}}\,dx$$

**Losning:**

**Steg 1.** Substitution: $t = \sqrt{x}$, da $dt = \frac{1}{2\sqrt{x}}\,dx$, dvs $\frac{dx}{\sqrt{x}} = 2\,dt$.

**Steg 2.** Nya granser: $x = 1 \implies t = 1$, $x = 4 \implies t = 2$.

**Steg 3.**

$$\int_1^4 \frac{\cos\sqrt{x}}{\sqrt{x}}\,dx = 2\int_1^2 \cos t\,dt = 2\Big[\sin t\Big]_1^2 = 2(\sin 2 - \sin 1)$$

$$\boxed{2(\sin 2 - \sin 1)}$$

---

### O3.4g -- Partialintegration i bestimd integral

**Trolig uppgiftstyp:** Berakna en bestimd integral med partialintegration.

**Representativt problem:** Berakna

$$\int_0^1 x \cdot e^x\,dx$$

**Losning:**

**Steg 1.** Partialintegration: $\int u\,dv = [uv] - \int v\,du$.

Valj $u = x$ och $dv = e^x\,dx$. Da ar $du = dx$ och $v = e^x$.

**Steg 2.** Tillimpa:

$$\int_0^1 x \cdot e^x\,dx = \Big[x \cdot e^x\Big]_0^1 - \int_0^1 e^x\,dx$$

**Steg 3.** Berakna:

$$= (1 \cdot e^1 - 0 \cdot e^0) - \Big[e^x\Big]_0^1 = e - (e - 1) = e - e + 1 = \boxed{1}$$

**Nyckelregel for partialintegration:**
- Valj $u$ som det som blir enklare vid derivering (polynom, ln, arctan)
- Valj $dv$ som det som gar att integrera (exp, trig)
- Minnesregel: LIATE (Logarithm, Inverse trig, Algebraic, Trig, Exponential) -- valj $u$ fran vanster i listan

---

### O3.7 -- Partialintegration (ovning)

**Trolig uppgiftstyp:** Flera deluppgifter pa partialintegration.

**a)** $\displaystyle\int_0^{\pi} x \cdot \sin x\,dx$

**Losning:** Valj $u = x$, $dv = \sin x\,dx$. Da $du = dx$, $v = -\cos x$.

$$\int_0^{\pi} x\sin x\,dx = \Big[-x\cos x\Big]_0^{\pi} + \int_0^{\pi} \cos x\,dx$$

$$= (-\pi\cos\pi + 0) + \Big[\sin x\Big]_0^{\pi} = (-\pi \cdot (-1)) + (0 - 0) = \boxed{\pi}$$

---

**b)** $\displaystyle\int_1^e \ln x\,dx$

**Losning:** Valj $u = \ln x$, $dv = dx$. Da $du = \frac{1}{x}\,dx$, $v = x$.

$$\int_1^e \ln x\,dx = \Big[x\ln x\Big]_1^e - \int_1^e \frac{x}{x}\,dx = (e \cdot 1 - 1 \cdot 0) - \int_1^e 1\,dx$$

$$= e - \Big[x\Big]_1^e = e - (e - 1) = \boxed{1}$$

---

**c)** $\displaystyle\int_0^1 x^2 e^x\,dx$

**Losning:** Kraver TVA partialintegrationer.

**Forsta PI:** $u = x^2$, $dv = e^x\,dx$. Da $du = 2x\,dx$, $v = e^x$.

$$\int_0^1 x^2 e^x\,dx = \Big[x^2 e^x\Big]_0^1 - 2\int_0^1 x e^x\,dx = e - 2\int_0^1 x e^x\,dx$$

**Andra PI:** $u = x$, $dv = e^x\,dx$. Da $du = dx$, $v = e^x$.

$$\int_0^1 x e^x\,dx = \Big[xe^x\Big]_0^1 - \int_0^1 e^x\,dx = e - (e - 1) = 1$$

**Satt ihop:**

$$\int_0^1 x^2 e^x\,dx = e - 2 \cdot 1 = \boxed{e - 2}$$

---

### O3.8 -- Variabelsubstitution (ovning)

**Trolig uppgiftstyp:** Flera deluppgifter pa variabelsubstitution.

**a)** $\displaystyle\int_0^2 x\sqrt{x^2 + 1}\,dx$

**Losning:** Satt $t = x^2 + 1$, da $dt = 2x\,dx$, dvs $x\,dx = \frac{dt}{2}$.

Nya granser: $x = 0 \implies t = 1$, $x = 2 \implies t = 5$.

$$\int_0^2 x\sqrt{x^2 + 1}\,dx = \frac{1}{2}\int_1^5 \sqrt{t}\,dt = \frac{1}{2}\Big[\frac{2}{3}t^{3/2}\Big]_1^5 = \frac{1}{3}(5^{3/2} - 1)$$

$$= \frac{1}{3}(5\sqrt{5} - 1) = \boxed{\frac{5\sqrt{5} - 1}{3}}$$

---

**b)** $\displaystyle\int_0^{\pi/2} \sin x \cdot \cos^3 x\,dx$

**Losning:** Satt $t = \cos x$, da $dt = -\sin x\,dx$.

Nya granser: $x = 0 \implies t = 1$, $x = \pi/2 \implies t = 0$.

$$\int_0^{\pi/2} \sin x \cdot \cos^3 x\,dx = -\int_1^0 t^3\,dt = \int_0^1 t^3\,dt = \Big[\frac{t^4}{4}\Big]_0^1 = \boxed{\frac{1}{4}}$$

---

**c)** $\displaystyle\int_0^1 \frac{e^x}{1 + e^x}\,dx$

**Losning:** Satt $t = 1 + e^x$, da $dt = e^x\,dx$.

Nya granser: $x = 0 \implies t = 2$, $x = 1 \implies t = 1 + e$.

$$\int_0^1 \frac{e^x}{1 + e^x}\,dx = \int_2^{1+e} \frac{1}{t}\,dt = \Big[\ln|t|\Big]_2^{1+e} = \ln(1 + e) - \ln 2 = \boxed{\ln\frac{1+e}{2}}$$

---

### O4.1 -- Area mellan kurvor (grundlaggande)

**Trolig uppgiftstyp:** Berakna arean mellan tva givna kurvor.

**Representativt problem:** Berakna arean av omradet begriansat av $y = x^2$ och $y = x + 2$.

**Losning:**

**Steg 1.** Skarningspunkter:

$$x^2 = x + 2 \iff x^2 - x - 2 = 0 \iff (x-2)(x+1) = 0 \implies x = -1, \quad x = 2$$

**Steg 2.** Pa $[-1, 2]$: testa $x = 0$. $f(0) = 0 + 2 = 2$ och $g(0) = 0$. Sa $x + 2 \geq x^2$.

**Steg 3.** Area:

$$A = \int_{-1}^{2} (x + 2 - x^2)\,dx = \Big[\frac{x^2}{2} + 2x - \frac{x^3}{3}\Big]_{-1}^{2}$$

$$= \left(2 + 4 - \frac{8}{3}\right) - \left(\frac{1}{2} - 2 + \frac{1}{3}\right) = \frac{10}{3} - \left(-\frac{7}{6}\right) = \frac{20}{6} + \frac{7}{6} = \boxed{\frac{9}{2}}$$

---

### O4.2 -- Area mellan kurvor (med uppdelning)

**Trolig uppgiftstyp:** Area dar kurvorna korsar varandra inuti intervallet.

**Representativt problem:** Berakna arean av omradet begriansat av $y = x^3$ och $y = x$ for $-1 \leq x \leq 1$.

**Losning:**

**Steg 1.** Skarningspunkter: $x^3 = x \iff x(x^2 - 1) = 0 \implies x = -1, 0, 1$.

**Steg 2.** Kontrollera tecken:
- Pa $[-1, 0]$: $x^3 \geq x$ (testa $x = -0.5$: $-0.125 \geq -0.5$)
- Pa $[0, 1]$: $x \geq x^3$ (testa $x = 0.5$: $0.5 \geq 0.125$)

**Steg 3.** Dela upp integralen:

$$A = \int_{-1}^{0} (x^3 - x)\,dx + \int_0^1 (x - x^3)\,dx$$

**Steg 4.** Berakna:

$$\int_{-1}^{0} (x^3 - x)\,dx = \Big[\frac{x^4}{4} - \frac{x^2}{2}\Big]_{-1}^{0} = 0 - \left(\frac{1}{4} - \frac{1}{2}\right) = \frac{1}{4}$$

$$\int_0^1 (x - x^3)\,dx = \Big[\frac{x^2}{2} - \frac{x^4}{4}\Big]_0^1 = \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$$

$$A = \frac{1}{4} + \frac{1}{4} = \boxed{\frac{1}{2}}$$

**Nyckelkoncept:** Nar kurvorna korsar varandra MASTE man dela upp i delintervall.

---

### O4.3 -- Area (trigonometriska kurvor)

**Trolig uppgiftstyp:** Area begriansat av trigonometriska funktioner.

**Representativt problem:** Berakna arean av omradet begriansat av $y = \sin x$ och $y = \cos x$ for $0 \leq x \leq \pi/2$.

**Losning:**

**Steg 1.** Skarningspunkt: $\sin x = \cos x \iff \tan x = 1 \implies x = \pi/4$.

**Steg 2.** Pa $[0, \pi/4]$: $\cos x \geq \sin x$. Pa $[\pi/4, \pi/2]$: $\sin x \geq \cos x$.

**Steg 3.** Area:

$$A = \int_0^{\pi/4} (\cos x - \sin x)\,dx + \int_{\pi/4}^{\pi/2} (\sin x - \cos x)\,dx$$

$$= \Big[\sin x + \cos x\Big]_0^{\pi/4} + \Big[-\cos x - \sin x\Big]_{\pi/4}^{\pi/2}$$

$$= \left(\frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2} - 0 - 1\right) + \left(-0 - 1 + \frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2}\right)$$

$$= (\sqrt{2} - 1) + (\sqrt{2} - 1) = \boxed{2\sqrt{2} - 2}$$

---

### O4.5 -- Area (exponentialfunktion)

**Trolig uppgiftstyp:** Area mellan exponentialkurva och en rat linje.

**Representativt problem:** Berakna arean av omradet begriansat av $y = e^x$, $y = 1$, och $x = 1$.

**Losning:**

**Steg 1.** Skarningspunkt $e^x = 1 \iff x = 0$. Sa omradet ar $0 \leq x \leq 1$, och $e^x \geq 1$.

**Steg 2.** Area:

$$A = \int_0^1 (e^x - 1)\,dx = \Big[e^x - x\Big]_0^1 = (e - 1) - (1 - 0) = \boxed{e - 2}$$

---

### O4.6 -- Area mellan polynomkurvor

(Se demouppgift O4.6 ovan: area mellan $y = x^2$ och $y = 2x$.)

**Svar:** $\frac{4}{3}$

---

### O4.8 -- Area (mer komplex)

**Trolig uppgiftstyp:** Area for mer komplexa kurvkombinationer.

**Representativt problem:** Berakna arean av omradet begriansat av $y = x^2 - 1$ och $y = 1 - x^2$.

**Losning:**

**Steg 1.** Skarningspunkter:

$$x^2 - 1 = 1 - x^2 \iff 2x^2 = 2 \iff x = \pm 1$$

**Steg 2.** Pa $[-1, 1]$: $1 - x^2 \geq x^2 - 1$ (testa $x = 0$: $1 \geq -1$).

**Steg 3.** Area:

$$A = \int_{-1}^{1} (1 - x^2 - (x^2 - 1))\,dx = \int_{-1}^{1} (2 - 2x^2)\,dx$$

Integranden ar jamn ($f(-x) = f(x)$), sa:

$$A = 2\int_0^1 (2 - 2x^2)\,dx = 2\Big[2x - \frac{2x^3}{3}\Big]_0^1 = 2\left(2 - \frac{2}{3}\right) = 2 \cdot \frac{4}{3} = \boxed{\frac{8}{3}}$$

---

### O4.9 -- Volymer av rotationskroppar

(Se demouppgifter O4.9a och O4.9b ovan.)

**Svar a):** $8\pi$ (rotation kring $x$-axeln, diskmetoden)

**Svar b):** $\frac{\pi}{6}$ (rotation kring $y$-axeln, skalmetoden)

---

### O4.12 -- Volym av rotationskropp

**Trolig uppgiftstyp:** Rotation kring x-axeln.

**Representativt problem:** Berakna volymen av den kropp som fas da omradet under $y = e^{-x}$ for $0 \leq x \leq 1$ roteras kring $x$-axeln.

**Losning:**

$$V = \pi \int_0^1 (e^{-x})^2\,dx = \pi \int_0^1 e^{-2x}\,dx = \pi \Big[-\frac{1}{2}e^{-2x}\Big]_0^1 = \pi\left(-\frac{1}{2e^2} + \frac{1}{2}\right) = \boxed{\frac{\pi}{2}\left(1 - \frac{1}{e^2}\right)}$$

---

### O4.13 -- Volym av rotationskropp

**Trolig uppgiftstyp:** Rotation av omrade mellan tva kurvor.

**Representativt problem:** Lat $D$ vara omradet begriansat av $y = x$ och $y = x^2$. Berakna volymen da $D$ roteras kring $x$-axeln.

**Losning:**

Skarningspunkter: $x = x^2 \iff x = 0, 1$. Pa $[0,1]$: $x \geq x^2$.

Metoden med cirkelskivor (yttre radie $- $ inre radie):

$$V = \pi \int_0^1 \big(x^2 - (x^2)^2\big)\,dx = \pi \int_0^1 (x^2 - x^4)\,dx$$

$$= \pi \Big[\frac{x^3}{3} - \frac{x^5}{5}\Big]_0^1 = \pi \left(\frac{1}{3} - \frac{1}{5}\right) = \boxed{\frac{2\pi}{15}}$$

---

### O4.14 -- Area av rotationsyta

**Trolig uppgiftstyp:** Berakna arean av en rotationsyta.

**Representativt problem:** Berakna arean av den yta som fas da kurvan $y = \sqrt{x}$ for $0 \leq x \leq 1$ roteras kring $x$-axeln.

**Losning:**

**Formeln for rotationsytans area:**

$$S = 2\pi \int_a^b f(x)\sqrt{1 + [f'(x)]^2}\,dx$$

**Steg 1.** $f(x) = \sqrt{x} = x^{1/2}$, sa $f'(x) = \frac{1}{2}x^{-1/2} = \frac{1}{2\sqrt{x}}$.

**Steg 2.** $[f'(x)]^2 = \frac{1}{4x}$. Alltsa:

$$1 + [f'(x)]^2 = 1 + \frac{1}{4x} = \frac{4x + 1}{4x}$$

**Steg 3.** Integralen:

$$S = 2\pi \int_0^1 \sqrt{x} \cdot \sqrt{\frac{4x + 1}{4x}}\,dx = 2\pi \int_0^1 \sqrt{x} \cdot \frac{\sqrt{4x+1}}{2\sqrt{x}}\,dx = \pi \int_0^1 \sqrt{4x+1}\,dx$$

**Steg 4.** Substitution: $t = 4x + 1$, $dt = 4\,dx$, $dx = \frac{dt}{4}$.

Granser: $x = 0 \implies t = 1$, $x = 1 \implies t = 5$.

$$S = \pi \int_1^5 \sqrt{t} \cdot \frac{dt}{4} = \frac{\pi}{4} \Big[\frac{2}{3}t^{3/2}\Big]_1^5 = \frac{\pi}{6}(5^{3/2} - 1) = \boxed{\frac{\pi}{6}(5\sqrt{5} - 1)}$$

---

### O4.15 -- Volym av rotationskropp

**Trolig uppgiftstyp:** Rotation kring y-axeln med skalmetoden.

**Representativt problem:** Berakna volymen av den kropp som fas da omradet under $y = 4 - x^2$ (ovanfor $x$-axeln) roteras kring $y$-axeln.

**Losning:**

$y = 4 - x^2 = 0 \iff x = \pm 2$. Omradet: $0 \leq x \leq 2$ (anvand symmetri).

Skalmetoden (rotation kring $y$-axeln):

$$V = 2\pi \int_0^2 x(4 - x^2)\,dx = 2\pi \int_0^2 (4x - x^3)\,dx$$

$$= 2\pi \Big[2x^2 - \frac{x^4}{4}\Big]_0^2 = 2\pi (8 - 4) = \boxed{8\pi}$$

---

### O4.16 -- Volym av rotationskropp

**Trolig uppgiftstyp:** Volym med mer komplexa funktioner.

**Representativt problem:** Berakna volymen av den kropp som fas da omradet begriansat av $y = \sin x$ ($0 \leq x \leq \pi$) och $x$-axeln roteras kring $x$-axeln.

**Losning:**

Diskmetoden:

$$V = \pi \int_0^{\pi} \sin^2 x\,dx$$

Anvand identiteten $\sin^2 x = \frac{1 - \cos 2x}{2}$:

$$V = \pi \int_0^{\pi} \frac{1 - \cos 2x}{2}\,dx = \frac{\pi}{2}\Big[x - \frac{\sin 2x}{2}\Big]_0^{\pi} = \frac{\pi}{2}(\pi - 0 - 0 + 0) = \boxed{\frac{\pi^2}{2}}$$

---

### O4.17 -- Volym av rotationskropp

**Trolig uppgiftstyp:** Volym med explicita grinser.

**Representativt problem:** Lat $D$ vara omradet begriansat av $y = \frac{1}{x}$, $y = 0$, $x = 1$, $x = 3$. Berakna volymen da $D$ roteras kring $x$-axeln.

**Losning:**

$$V = \pi \int_1^3 \frac{1}{x^2}\,dx = \pi \Big[-\frac{1}{x}\Big]_1^3 = \pi\left(-\frac{1}{3} + 1\right) = \boxed{\frac{2\pi}{3}}$$

---

## Teknikoversikt for tentaniva

### 1. Variabelsubstitution i bestamda integraler

**Formel:**

$$\int_a^b f(g(x)) \cdot g'(x)\,dx = \int_{g(a)}^{g(b)} f(t)\,dt$$

**Steg-for-steg:**
1. Identifiera en "inre funktion" $g(x)$ vars derivata syns i integranden
2. Satt $t = g(x)$, berakna $dt = g'(x)\,dx$
3. Berakna NYA granser: $t_{under} = g(a)$, $t_{over} = g(b)$
4. Skriv om hela integralen i $t$
5. Berakna integralen (aterga INTE till $x$)

**Vanliga substitutioner pa tentan:**
- $t = \sqrt{x}$ (nar $\frac{1}{\sqrt{x}}$ syns)
- $t = -\cos x$ (nar $\sin x$ syns med nagon $\cos$-funktion)
- $t = x^2 + c$ (nar $x$ syns med $\sqrt{x^2 + c}$)

### 2. Partialintegration i bestamda integraler

**Formel:**

$$\int_a^b u \cdot v'\,dx = \Big[u \cdot v\Big]_a^b - \int_a^b u' \cdot v\,dx$$

**Steg-for-steg:**
1. Valj $u$ (det som deriveras) och $dv$ (det som integreras)
2. Berakna $du$ och $v$
3. Tillimpa formeln med granserna
4. Berakna den nya integralen

**LIATE-regeln** for val av $u$: Logarithm > Inverse trig > Algebraic > Trig > Exponential

**Vanliga typer pa tentan:**
- $\int x e^x\,dx$ (polynom ganger exp)
- $\int x \sin x\,dx$ (polynom ganger trig)
- $\int \ln x\,dx$ (logaritm med $dv = dx$)
- $\int x^2 e^x\,dx$ (kraver TVA PI)

### 3. Area mellan kurvor

$$A = \int_a^b |f(x) - g(x)|\,dx$$

**Steg:** Skarningspunkter, bestam vilken ar overst, integrera (dela upp vid korsningar).

### 4. Volym av rotationskropp

**Diskmetoden** (rotation kring x-axeln):

$$V = \pi \int_a^b [f(x)]^2\,dx$$

**Skalmetoden** (rotation kring y-axeln):

$$V = 2\pi \int_a^b x \cdot f(x)\,dx$$

**Nar tva kurvor:** Byt $[f(x)]^2$ mot $[f(x)]^2 - [g(x)]^2$ (disk), eller $f(x)$ mot $|f(x) - g(x)|$ (skal).

### 5. Area av rotationsyta

$$S = 2\pi \int_a^b f(x)\sqrt{1 + [f'(x)]^2}\,dx$$

---

## Good to Know

- **Forsta sessionen efter pasklovet** -- studenterna kan vara rostiga. Borja med repetition (O3.4 c-e).
- **Riemann-summor ar KRITISKA** (5p = 13% av tentan) -- ga igenom O3.5 grundligt aven om det ar repetition.
- **Substitutionsmetoden** introduceras pa tavlan for forsta gangen denna vecka. Ga langsammt, betona gransbyte.
- **Partialintegration** ar ny -- LIATE-regeln ar ett bra verktyg for studenterna.
- **Areauppgifter** bor vara relativt naturliga for studenterna (geometrisk intuition), men betona UPPSTALNINGEN.
- **Volymuppgifter** ar sviarare konceptuellt -- anvand bilder/skisser.
- **Diskmetod vs skalmetod:** Betona att VALET beror pa vilken axel man roterar kring och vilken variabel funktionen ar uttryckt i.

## Notes for Samuel

- Tva hela sessioner denna vecka -- MYCKET material. Planera tiden noggrant.
- RO 4 (onsdag): Fokusera pa integrationstekniker. O3.4 c-e ar snabb repetition, lagg mesta tiden pa O3.5 (Riemann) och O3.6 (substitution).
- RO 5 (fredag): Fokusera pa areor och volymer. O4.6 visar grundmetoden, O4.9 visar bada volymmetoderna.
- Studenterna har haft pasklov -- paminn om duggor i Mobius (deadline 14 maj).
- Volymuppgiften fran tentan 2025-05-17 (uppgift 5: $f=x^2$, $g=x$, rotation kring $y$-axeln = exakt O4.9b!) ar ett bra motivationsexempel.
- Om tiden ar knapp: prioritera O3.5 (Riemann, 5p pa tentan) och O4.9 (volym, 4p pa tentan) over O3.4 c-e (grundlaggande).
- Nasta vecka (v17) tar vi volym/area-forts. + generaliserade integraler + ODE-intro.

---

## Needs Textbook Verification

**VIKTIGT:** Foljande uppgifter ar rekonstruerade fran kursinnehall och tentamonster. Exakta formuleringar kan skilja sig fran boken. Verifiera mot "Matematik for naturvetenskapligt basar och tekniskt basar, del 3" (Blomqvist, 2023) fore sessionen.

| Uppgift | Vad som behover kontrolleras | Konfidens |
|---------|------------------------------|-----------|
| O3.4 c | Exakt integrand och granser. Troligen trigonometrisk integral. | Medel |
| O3.4 d | Exakt integrand och granser. Troligen logaritmisk integral. | Medel |
| O3.4 e | Exakt integrand och granser. Troligen exponentiell integral. | Medel |
| O3.4 f | Exakt integrand. Verifiera att det ar substitutionstyp. | Lag |
| O3.4 g | Exakt integrand. Verifiera att det ar partialintegrationstyp. | Lag |
| O3.5 | Exakt formulering och given integral. Troligen Riemann-summa med allmiint n. | Medel |
| O3.6 | Exakt formulering. Troligen substitutionsbaserad bestimd integral. | Lag |
| O3.7 | Exakta deluppgifter for partialintegration. | Lag |
| O3.8 | Exakta deluppgifter for variabelsubstitution. | Lag |
| O4.1 | Exakta kurvor for areaberakning. | Lag |
| O4.2 | Exakta kurvor. | Lag |
| O4.3 | Exakta kurvor. | Lag |
| O4.5 | Exakta kurvor/granser. | Lag |
| O4.6 | Exakta kurvor for area. Troligen tva standardfunktioner. | Medel |
| O4.8 | Exakta kurvor. | Lag |
| O4.9 ab | Exakta funktioner, rotationsaxel, deluppgifter. | Medel |
| O4.12 | Exakt funktion och rotationsaxel for volym. | Lag |
| O4.13 | Exakta funktioner och rotationsaxel. | Lag |
| O4.14 | Exakt funktion for rotationsyta. | Lag |
| O4.15 | Exakta funktioner och rotationsaxel. | Lag |
| O4.16 | Exakta funktioner och rotationsaxel. | Lag |
| O4.17 | Exakta funktioner och granser. | Lag |
| Demo O3.4 c-e | Verifierade som standard-integraler fran Blomqvist-monster | Medel |
| Demo O3.5 | Verifierad som Riemann-summa-typ | Medel |
| Demo O3.6 | Okant -- behover kontroll | Lag |
| Demo O4.6 | Verifierad som area-mellan-kurvor-typ | Medel |
| Demo O4.9 ab | Verifierade som volymuppgifter (disk + skal) | Medel |

**Strategi:** Alla losningstekniker (substitution, PI, area, volym, rotationsyta) ar korrekta oavsett exakta uppgiftsformuleringar. Problemlosningsmetoderna matchar tentaniva. Kontrollera specifika integrander och granser mot boken.
