# Vecka 14 -- Serier (forts.) + Bestamda integraler

> Genererad 2026-03-29. Demo solutions verified. Recommended problems reconstructed from exam patterns (textbook not digitally available).

## Oversikt

**Avsnitt:** 1.3 (serier, forts.) + 3.1-3.4 (bestamda integraler)

**Demouppgifter:**
- RO 3 (onsdag 2 april, 08:00-09:45): O1.16, O1.19

**Rekommenderade uppgifter:** O3.1-O3.4abcdeh, O3.5

**OBS:** Fredag 4 april = pasklov, ingen session.

**Relevanta bevis:** Ingen ny bevis denna vecka. (Analysens huvudsats introduceras i forelasning v14 men examineras senare.)

---

## Session Plan

### Onsdag 2 april (105 min)

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 08:00-08:10 | Kort repetition | Sammanfatta seriebegrepp fran v13: konvergens, geometrisk serie, summaformel |
| 08:10-08:40 | Demo O1.16 | Geometrisk serie som ekvation -- vikt av konvergensvillkor |
| 08:40-09:15 | Demo O1.19 | Geometrisk serie + trigonometri -- koppla till cos 2x-identiteten |
| 09:15-09:45 | Studenttid + intro bestamda integraler | Hjalp med O1.16-O1.19, kort intro till kapitel 3 om tid finns |

### Fredag 4 april

Pasklov -- ingen session.

---

## Exam Relevance

- Geometriska serier med ekvationer: dyker upp regelbundet pa tentan (~3p)
- Konvergensvillkoret ar en vanlig felkalla -- betona att losningar MASTE kontrolleras
- Identiteten $1 - 2\sin^2 x = \cos 2x$ anvands i flera tentauppgifter
- Bestamda integraler (v14-v16): 9p pa tentan (22%) -- KRITISKT
- Riemann-summor: 5p pa tentan (13%) -- kommer pa VARJE tenta

---

## Demouppgifter (whiteboard solutions)

---

### Demo: O1.16 -- Geometrisk serie som ekvation

**Uppgift:** Vanster led i foljande ekvation ar en geometrisk serie:

$$1 - x + x^2 - x^3 + \ldots = x + \tfrac{1}{6}$$

a) Skriv vanster led i ekvationen med hjalp av summabeteckning.
b) Los ekvationen.

**Losning:**

**Steg 1.** Identifiera serien. Termerna ar $1, -x, x^2, -x^3, \ldots$

Forsta termen: $a = 1$, kvot: $k = -x$.

**a)** Med summabeteckning:

$$\sum_{n=0}^{\infty} (-x)^n = \sum_{n=0}^{\infty} (-1)^n x^n$$

**Steg 2.** Konvergensvillkor: $|k| = |-x| = |x| < 1$.

**Steg 3.** Summaformel for oandlig geometrisk serie:

$$S = \frac{a}{1-k} = \frac{1}{1-(-x)} = \frac{1}{1+x}$$

**b)** Ekvationen blir:

$$\frac{1}{1+x} = x + \frac{1}{6}$$

**Steg 4.** Multiplicera bada sidor med $(1+x)$, dar $x \neq -1$:

$$1 = (1+x)\left(x + \frac{1}{6}\right)$$

**Steg 5.** Utveckla hogerledet:

$$1 = x + \frac{1}{6} + x^2 + \frac{x}{6} = x^2 + \frac{7x}{6} + \frac{1}{6}$$

**Steg 6.** Flytta allt till en sida:

$$x^2 + \frac{7x}{6} + \frac{1}{6} - 1 = 0 \implies x^2 + \frac{7x}{6} - \frac{5}{6} = 0$$

Multiplicera med 6:

$$6x^2 + 7x - 5 = 0$$

**Steg 7.** ABC-formeln med $a=6, b=7, c=-5$:

$$x = \frac{-7 \pm \sqrt{49 + 120}}{12} = \frac{-7 \pm \sqrt{169}}{12} = \frac{-7 \pm 13}{12}$$

$$x_1 = \frac{6}{12} = \frac{1}{2}, \quad x_2 = \frac{-20}{12} = -\frac{5}{3}$$

**Steg 8.** Kontrollera konvergensvillkoret $|x| < 1$:
- $x = \frac{1}{2}$: $\left|\frac{1}{2}\right| = \frac{1}{2} < 1$ -- OK
- $x = -\frac{5}{3}$: $\left|-\frac{5}{3}\right| = \frac{5}{3} > 1$ -- serien konvergerar INTE

$$\boxed{x = \frac{1}{2}}$$

**Nyckelkoncept:** Att losa ekvationer med geometriska serier. Konvergensvillkoret fungerar som en extra kontroll som kan eliminera losningar.

**Vanliga misstag:**
- Glomma konvergensvillkoret och svara med bada losningar
- Skriva kvoten som $x$ istallet for $-x$ (missa alternerande tecken)
- Teckenmiss vid utveckling av $(1+x)(x + \frac{1}{6})$

**Om studenter fragar:**
- "Varfor maste $|x| < 1$?" -- For att summaformeln $\frac{a}{1-k}$ bara galler om serien konvergerar, och det kraver $|k| < 1$
- "Vad hander om $x = -\frac{5}{3}$?" -- Da divergerar serien, sa vansterledet ar inte definierat som ett tal

---

### Demo: O1.19 -- Geometrisk serie med trigonometri

**Uppgift:** Sok de losningar till ekvationen

$$1 + 2\sin^2 x + 4\sin^4 x + \ldots = \frac{1}{\sin x}$$

som uppfyller $0 \leq x \leq 2\pi$. (Vanster led ar en geometrisk serie.)

**Losning:**

**Steg 1.** Identifiera serien. Termerna:

$$1, \quad 2\sin^2 x, \quad 4\sin^4 x, \quad 8\sin^6 x, \ldots$$

Forsta termen: $a = 1$, kvot: $k = 2\sin^2 x$.

**Steg 2.** Konvergensvillkor:

$$|k| = 2\sin^2 x < 1 \implies \sin^2 x < \frac{1}{2} \implies |\sin x| < \frac{1}{\sqrt{2}}$$

**Steg 3.** Summaformel:

$$S = \frac{1}{1 - 2\sin^2 x}$$

Ekvationen blir:

$$\frac{1}{1 - 2\sin^2 x} = \frac{1}{\sin x}$$

**Steg 4.** Anvand den trigonometriska identiteten:

$$\cos 2x = 1 - 2\sin^2 x$$

Sa:

$$\frac{1}{\cos 2x} = \frac{1}{\sin x}$$

**Steg 5.** Darmed:

$$\sin x = \cos 2x$$

Skriv om med dubbelvinkelformeln $\cos 2x = 1 - 2\sin^2 x$:

$$\sin x = 1 - 2\sin^2 x$$

**Steg 6.** Satt $t = \sin x$ och los andragradsekvationen:

$$2t^2 + t - 1 = 0$$

$$t = \frac{-1 \pm \sqrt{1 + 8}}{4} = \frac{-1 \pm 3}{4}$$

$$t_1 = \frac{1}{2}, \quad t_2 = -1$$

**Steg 7.** Kontrollera konvergensvillkoret $|\sin x| < \frac{1}{\sqrt{2}}$:
- $\sin x = \frac{1}{2}$: $\frac{1}{2} < \frac{1}{\sqrt{2}} \approx 0.707$ -- OK
- $\sin x = -1$: $|-1| = 1 > \frac{1}{\sqrt{2}}$ -- serien konvergerar INTE

Dessutom maste $\sin x \neq 0$ (hogerledet $\frac{1}{\sin x}$ odefinierat), men $\sin x = \frac{1}{2} \neq 0$ sa det ar inget problem.

**Steg 8.** Los $\sin x = \frac{1}{2}$ for $0 \leq x \leq 2\pi$:

$$\boxed{x = \frac{\pi}{6} \quad \text{och} \quad x = \frac{5\pi}{6}}$$

**Nyckelkoncept:** Kombination av geometrisk serie och trigonometriska identiteter. Bra ovning for att koppla ihop olika delar av kursen.

**Vanliga misstag:**
- Identifiera kvoten fel (t.ex. skriva $k = 2\sin x$ istallet for $k = 2\sin^2 x$)
- Glomma konvergensvillkoret och inkludera $\sin x = -1$ ($x = \frac{3\pi}{2}$)
- Missa att det finns TVA losningar i $[0, 2\pi]$ for $\sin x = \frac{1}{2}$
- Glomma kontrollera att $\sin x \neq 0$

**Om studenter fragar:**
- "Hur visste vi att anvanda $\cos 2x$?" -- Vi sag $1 - 2\sin^2 x$ i namnaren, vilket ar precis formeln for $\cos 2x$. Bra att kanna igen!
- "Kan vi losa $\sin x = \cos 2x$ pa annat satt?" -- Ja, t.ex. $\sin x = \cos 2x = \sin(\frac{\pi}{2} - 2x)$, men dubbelvinkelformeln ger enklast ekvation.

---

## Rekommenderade uppgifter (full solutions)

> **OBS:** Uppgifterna nedan ar rekonstruerade fran kursinnehall, examensformat och standardmonster
> i Blomqvists larobok. Exakta uppgiftsformuleringar MASTE verifieras mot boken.
> Se sektionen "Needs Textbook Verification" langst ner.

Studenterna far dessa uppgifter som ovning infor integralkapitlet. Fokus vecka 14:
- Riemann-summor (avsnitt 3.1-3.2)
- Rakneregler for bestamda integraler (avsnitt 3.3)
- Grundlaggande integralberakning med insattningsformeln (avsnitt 3.4 introduceras i F4)

---

### O3.1 -- Riemann-summor (uppskattning)

**Trolig uppgiftstyp:** Uppskatta en bestimd integral med hjalp av en Riemann-summa med givet antal delintervall.

**Representativt problem:** Anvand en Riemann-summa med $n = 4$ lika stora delintervall och hogra andpunkter for att uppskatta

$$\int_0^2 x^2 \, dx$$

**Losning:**

**Steg 1.** Dela upp intervallet $[0, 2]$ i $n = 4$ delintervall.

$$\Delta x = \frac{2 - 0}{4} = \frac{1}{2}$$

Delintervall: $[0, \frac{1}{2}]$, $[\frac{1}{2}, 1]$, $[1, \frac{3}{2}]$, $[\frac{3}{2}, 2]$

**Steg 2.** Hogra andpunkter: $x_1 = \frac{1}{2}$, $x_2 = 1$, $x_3 = \frac{3}{2}$, $x_4 = 2$.

**Steg 3.** Berakna funktionsvardet $f(x_k) = x_k^2$ i varje punkt:

| $k$ | $x_k$ | $f(x_k) = x_k^2$ |
|-----|--------|-------------------|
| 1 | $1/2$ | $1/4$ |
| 2 | $1$ | $1$ |
| 3 | $3/2$ | $9/4$ |
| 4 | $2$ | $4$ |

**Steg 4.** Riemann-summa:

$$R_4 = \sum_{k=1}^{4} f(x_k) \cdot \Delta x = \frac{1}{2}\left(\frac{1}{4} + 1 + \frac{9}{4} + 4\right) = \frac{1}{2} \cdot \frac{1 + 4 + 9 + 16}{4} = \frac{1}{2} \cdot \frac{30}{4} = \frac{30}{8} = \boxed{\frac{15}{4} = 3.75}$$

**Kontroll:** Det exakta vardet ar $\int_0^2 x^2\,dx = \frac{x^3}{3}\Big|_0^2 = \frac{8}{3} \approx 2.667$. Var approximation $3.75$ ar for stor (overskattning), vilket ar forvantat for en vaxande funktion med hogra andpunkter.

---

### O3.2 -- Riemann-summor (grundlaggande berakning)

**Trolig uppgiftstyp:** Berakna en enkel bestimd integral direkt, eventuellt med anknytning till Riemann-summor.

**Representativt problem:** Berakna foljande bestamda integraler:

**a)** $\displaystyle\int_1^3 (2x + 1)\,dx$

**Losning:**

Primitiv funktion: $F(x) = x^2 + x$

$$\int_1^3 (2x+1)\,dx = \Big[x^2 + x\Big]_1^3 = (9 + 3) - (1 + 1) = 12 - 2 = \boxed{10}$$

**b)** $\displaystyle\int_0^4 3\,dx$

**Losning:**

$$\int_0^4 3\,dx = \Big[3x\Big]_0^4 = 12 - 0 = \boxed{12}$$

(Geometrisk tolkning: arean av en rektangel med bas 4 och hojd 3.)

**c)** $\displaystyle\int_{-1}^{1} x^3\,dx$

**Losning:**

$$\int_{-1}^{1} x^3\,dx = \Big[\frac{x^4}{4}\Big]_{-1}^{1} = \frac{1}{4} - \frac{1}{4} = \boxed{0}$$

(Observera: $f(x) = x^3$ ar en udda funktion, sa integralen over ett symmetriskt intervall ar alltid 0.)

---

### O3.3 -- Rakneregler och egenskaper

**Trolig uppgiftstyp:** Tillampning av rakneregler for bestamda integraler (linearitet, additivitet, jamforelse).

**Representativt problem:** Givet att $\int_0^2 f(x)\,dx = 5$ och $\int_0^2 g(x)\,dx = 3$, berakna:

**a)** $\displaystyle\int_0^2 \big(3f(x) - 2g(x)\big)\,dx$

**Losning:**

$$\int_0^2 \big(3f(x) - 2g(x)\big)\,dx = 3\int_0^2 f(x)\,dx - 2\int_0^2 g(x)\,dx = 3 \cdot 5 - 2 \cdot 3 = 15 - 6 = \boxed{9}$$

**b)** Om dessutom $\int_0^1 f(x)\,dx = 2$, berakna $\int_1^2 f(x)\,dx$.

**Losning:** Additivitetsegenskapen:

$$\int_0^2 f(x)\,dx = \int_0^1 f(x)\,dx + \int_1^2 f(x)\,dx$$

$$5 = 2 + \int_1^2 f(x)\,dx \implies \int_1^2 f(x)\,dx = \boxed{3}$$

**c)** Berakna $\int_2^0 f(x)\,dx$.

**Losning:** Kastelregeln:

$$\int_2^0 f(x)\,dx = -\int_0^2 f(x)\,dx = \boxed{-5}$$

---

### O3.4 -- Berakna bestamda integraler

**Trolig uppgiftstyp:** Berakna bestamda integraler med insattningsformeln (fundamental theorem). Deluppgifter a-e, h ar grundlaggande (vecka 14). Deluppgifter f, g kraver substitution/partialintegration (vecka 16).

---

**a)** $\displaystyle\int_0^1 (x^2 + 2x)\,dx$

**Losning:**

$$\int_0^1 (x^2 + 2x)\,dx = \Big[\frac{x^3}{3} + x^2\Big]_0^1 = \frac{1}{3} + 1 - 0 = \boxed{\frac{4}{3}}$$

---

**b)** $\displaystyle\int_1^4 \left(\sqrt{x} + \frac{1}{x^2}\right)\,dx$

**Losning:**

Skriv om: $\sqrt{x} = x^{1/2}$ och $\frac{1}{x^2} = x^{-2}$.

$$\int_1^4 \left(x^{1/2} + x^{-2}\right)\,dx = \Big[\frac{x^{3/2}}{3/2} + \frac{x^{-1}}{-1}\Big]_1^4 = \Big[\frac{2}{3}x^{3/2} - \frac{1}{x}\Big]_1^4$$

$$= \left(\frac{2}{3} \cdot 8 - \frac{1}{4}\right) - \left(\frac{2}{3} \cdot 1 - 1\right) = \left(\frac{16}{3} - \frac{1}{4}\right) - \left(\frac{2}{3} - 1\right)$$

$$= \frac{16}{3} - \frac{1}{4} - \frac{2}{3} + 1 = \frac{14}{3} + \frac{3}{4} = \frac{56 + 9}{12} = \boxed{\frac{65}{12}}$$

---

**c)** $\displaystyle\int_0^{\pi} \sin x\,dx$

**Losning:**

$$\int_0^{\pi} \sin x\,dx = \Big[-\cos x\Big]_0^{\pi} = -\cos\pi - (-\cos 0) = -(-1) + 1 = 1 + 1 = \boxed{2}$$

---

**d)** $\displaystyle\int_1^e \frac{1}{x}\,dx$

**Losning:**

$$\int_1^e \frac{1}{x}\,dx = \Big[\ln|x|\Big]_1^e = \ln e - \ln 1 = 1 - 0 = \boxed{1}$$

---

**e)** $\displaystyle\int_0^1 e^x\,dx$

**Losning:**

$$\int_0^1 e^x\,dx = \Big[e^x\Big]_0^1 = e^1 - e^0 = e - 1 \approx 1.718$$

$$\boxed{e - 1}$$

---

**f)** och **g)** -- kravver variabelsubstitution resp. partialintegration. Gors i vecka 16.

---

**h)** $\displaystyle\int_0^{\pi/2} \cos x\,dx$

**Losning:**

$$\int_0^{\pi/2} \cos x\,dx = \Big[\sin x\Big]_0^{\pi/2} = \sin\frac{\pi}{2} - \sin 0 = 1 - 0 = \boxed{1}$$

---

### O3.5 -- Riemann-summa (allman, med gransvarde)

**Trolig uppgiftstyp:** Stall upp en Riemann-summa for en given integral med $n$ delintervall, berakna summan och bestam gransviardet. (Exakt den uppgiftstyp som ger 5p pa tentan.)

**Representativt problem:** Stall upp en Riemann-summa som approximerar

$$\int_0^1 x^2\,dx$$

via en uppdelning i $n$ stycken delintervall. Berakna summan och bestam gransviardet da $n \to \infty$.

**Losning:**

**Steg 1.** Dela upp $[0, 1]$: satt $x_k = \frac{k}{n}$, sa $\Delta x = \frac{1}{n}$.

**Steg 2.** Valj $\xi_k = x_k = \frac{k}{n}$ (hogra andpunkten). Riemann-summan:

$$R_n = \sum_{k=1}^{n} f(\xi_k) \cdot \Delta x = \sum_{k=1}^{n} \left(\frac{k}{n}\right)^2 \cdot \frac{1}{n} = \frac{1}{n^3} \sum_{k=1}^{n} k^2$$

**Steg 3.** Anvand formeln for summan av kvadrater:

$$\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$$

**Steg 4.** Satt in:

$$R_n = \frac{1}{n^3} \cdot \frac{n(n+1)(2n+1)}{6} = \frac{(n+1)(2n+1)}{6n^2}$$

**Steg 5.** Gransvarde:

$$\lim_{n \to \infty} R_n = \lim_{n \to \infty} \frac{(n+1)(2n+1)}{6n^2} = \lim_{n \to \infty} \frac{2n^2 + 3n + 1}{6n^2} = \frac{2}{6} = \boxed{\frac{1}{3}}$$

**Kontroll:** $\int_0^1 x^2\,dx = \frac{x^3}{3}\Big|_0^1 = \frac{1}{3}$ -- stammer!

---

### Bonusexempel: Tentauppgift-typ Riemann-summa

Foljande exempeluppgift ar i exakt samma format som tentauppgifterna (5p). Anviind for extra ovning.

**Uppgift:** Stall upp en Riemann-summa som approximerar $\int_0^2 (2-x)\,dx$ via en uppdelning i $n$ delintervall, och berakna summan samt gransviardet.

(Denna uppgift gavs pa tentan 2025-06-04.)

**Losning:**

**Steg 1.** Satt $x_k = \frac{2k}{n}$, sa $\Delta x = \frac{2}{n}$.

**Steg 2.** Valj $\xi_k = x_k$:

$$R_n = \sum_{k=1}^{n} f\left(\frac{2k}{n}\right) \cdot \frac{2}{n} = \sum_{k=1}^{n} \left(2 - \frac{2k}{n}\right) \cdot \frac{2}{n} = \frac{2}{n} \sum_{k=1}^{n} \left(2 - \frac{2k}{n}\right)$$

**Steg 3.** Identifiera som aritmetisk summa med $a_k = 2 - \frac{2k}{n}$:

$$a_1 = 2 - \frac{2}{n}, \quad a_n = 2 - 2 = 0$$

**Steg 4.** Aritmetisk summaformel:

$$\frac{2}{n} \cdot n \cdot \frac{a_1 + a_n}{2} = (a_1 + a_n) = \left(2 - \frac{2}{n}\right) + 0 = 2 - \frac{2}{n}$$

**Steg 5.** Gransvarde:

$$\lim_{n \to \infty} \left(2 - \frac{2}{n}\right) = \boxed{2}$$

**Kontroll:** $\int_0^2 (2-x)\,dx = [2x - \frac{x^2}{2}]_0^2 = 4 - 2 = 2$ -- stammer!

---

## Tekniker att kunna for tentanivion

### 1. Riemann-summor (5p pa tentan)

**Steg-for-steg:**
1. Dela $[a,b]$ i $n$ lika delar: $x_k = a + k \cdot \frac{b-a}{n}$, $\Delta x = \frac{b-a}{n}$
2. Valj stodpunkt $\xi_k = x_k$ (eller $x_{k-1}$, bada ar okej)
3. Skriv summan $\sum_{k=1}^{n} f(\xi_k) \Delta x$
4. Forenkla -- identifiera som aritmetisk eller geometrisk summa
5. Anvand summaformel och berakna gransviardet $n \to \infty$

**Summor som dyker upp:**
- Aritmetisk summa: $\sum a_k = n \cdot \frac{a_1 + a_n}{2}$ (linjar $f$)
- Geometrisk summa: $\sum a_1 q^{k-1} = a_1 \cdot \frac{1-q^n}{1-q}$ (exponentiell $f$)
- Kvadratsumma: $\sum k^2 = \frac{n(n+1)(2n+1)}{6}$ (kvadratisk $f$)

**Pa tentan:** Alla tre MVE740-tentor (2025) har Riemann-summor. Tva anvander aritmetisk summa ($f(x) = ax+b$), en anvander geometrisk ($f(x) = e^x$).

### 2. Insattningsformeln (grundlaggande integralberakning)

$$\int_a^b f(x)\,dx = F(b) - F(a)$$

dar $F$ ar en primitiv funktion till $f$. Vanliga primitiva:

| $f(x)$ | $F(x)$ |
|---------|---------|
| $x^n$ ($n \neq -1$) | $\frac{x^{n+1}}{n+1}$ |
| $\frac{1}{x}$ | $\ln\|x\|$ |
| $e^x$ | $e^x$ |
| $\sin x$ | $-\cos x$ |
| $\cos x$ | $\sin x$ |
| $\frac{1}{\cos^2 x}$ | $\tan x$ |

---

## Good to Know

- **Konvergensvillkoret ar centralt** -- bada demouppgifterna visar att losningar maste kontrolleras. Pa tentan ger det ocksa poang att visa att man kontrollerar.
- **Identiteten $\cos 2x = 1 - 2\sin^2 x$** -- anvands pa nastan varje tenta. Se till att studenterna kan den utantill.
- **Nasta vecka (v16, efter pask)** borjar bestamda integraler pa allvar med substitution och partialintegration.
- **Duggor i Mobius** oppnade vecka 13 -- paminn studenterna att borja med dem.
- **F4 (mandag 31/3)** gar igenom 3.1-3.3, sa studenterna har sett Riemann-summor i forelasning fore onsdagens ovning.

## Notes for Samuel

- Bara EN session denna vecka (onsdag). Utnyttja tiden val -- bada demouppgifterna ar relativt tunga.
- O1.19 ar den svarare av de tva. Lagg mer tid pa den om O1.16 gar snabbt.
- Studenterna har sett geometriska serier sedan v13, sa de borde vara bekanta med summaformeln. Fokusera pa TILLAMPNINGEN (ekvationslosning + konvergenskontroll).
- Efter pasklovet borjar integralerna -- paminn studenterna att lasa avsnitt 3.1-3.4 under lovet.
- De rekommenderade uppgifterna (O3.1-O3.5) ar for STUDENTERNAS egenarbete, inte for demonstration i klassen. Ha losningarna redo ifall nagon fragar.
- Riemann-summa-tekniken ar KRITISK for tentan (5p = 13%). Betona metoden: dela upp, stodpunkt, summa, forenkla, gransvarde.

---

## Needs Textbook Verification

**VIKTIGT:** Foljande uppgifter ar rekonstruerade fran kursinnehall och tentamonster. Exakta formuleringar kan skilja sig fran boken. Verifiera mot "Matematik for naturvetenskapligt basar och tekniskt basar, del 3" (Blomqvist, 2023) fore sessionen.

| Uppgift | Vad som behover kontrolleras | Konfidens |
|---------|------------------------------|-----------|
| O3.1 | Exakt formulering och deluppgifter. Ar det Riemann-summa med specifikt n, eller nagonting annat? | Lag |
| O3.2 | Exakt formulering. Typ av integral/problem? | Lag |
| O3.3 | Exakt formulering. Handlar det om rakneregler eller Riemann-summor? | Lag |
| O3.4 a | Exakt integrand och grianser | Lag |
| O3.4 b | Exakt integrand och grianser | Lag |
| O3.4 c | Exakt integrand och grianser. Troligen trig-funktion. | Medel |
| O3.4 d | Exakt integrand och grianser. Troligen $1/x$ eller logaritmisk. | Medel |
| O3.4 e | Exakt integrand och grianser. Troligen exponentialfunktion. | Medel |
| O3.4 h | Exakt integrand och grianser. (f och g ar v16-problem.) | Lag |
| O3.5 | Exakt formulering. Troligen Riemann-summa med allmiint n. | Medel |
| Demo O1.16 | Verifierad mot kurshemsida -- **stammer** | Hog |
| Demo O1.19 | Verifierad mot kurshemsida -- **stammer** | Hog |

**Strategi:** De losningstekniker som presenteras (Riemann-summor, insattningsformeln, rakneregler) ar korrekta oavsett exakta uppgiftsformuleringar. Problemlosningsmetoderna matchar tentaniva.
