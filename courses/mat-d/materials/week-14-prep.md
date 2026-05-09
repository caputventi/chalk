# Vecka 14 -- Serier (forts.) + Bestamda integraler

> Genererad 2026-03-28.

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

## Good to Know

- **Konvergensvillkoret ar centralt** -- bada demouppgifterna visar att losningar maste kontrolleras. Pa tentan ger det ocksa poang att visa att man kontrollerar.
- **Identiteten $\cos 2x = 1 - 2\sin^2 x$** -- anvands pa nastan varje tenta. Se till att studenterna kan den utantill.
- **Nasta vecka (v16, efter pask)** borjar bestamda integraler pa allvar. Om tid finns i slutet av sessionen, ge en kort forhandstitt pa Riemann-summor.
- **Duggor i Mobius** oppnade vecka 13 -- paminn studenterna att borja med dem.

## Notes for Samuel

- Bara EN session denna vecka (onsdag). Utnyttja tiden val -- bada uppgifterna ar relativt tunga.
- O1.19 ar den svarare av de tva. Lagg mer tid pa den om O1.16 gar snabbt.
- Studenterna har sett geometriska serier sedan v13, sa de borde vara bekanta med summaformeln. Fokusera pa TILLAMPNINGEN (ekvationslosning + konvergenskontroll).
- Efter pasklovet borjar integralerna -- paminn studenterna att lasa avsnitt 3.1-3.4 under lovet.
