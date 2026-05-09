---
id: "mat-d-w18-00"
course: "mat-d"
title: "DEMO RÖ 9 — Separabla ODE-uppvärmning — Ö7.1 a, b, c"
topic: "Differentialekvationer"
methods:
  - "Separation av variabler"
  - "Integration av $1/y$, $1/y^2$, $y^2$"
week: 18
source: "Blomqvist kap 7, Ö7.1 a–c (IMG_5079 verifierad)"
date: "2026-04-27"
type: "demo"
session: "RÖ 9 — onsdag 30 april 2026, 08:00–09:45"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.1.** Lös differentialekvationerna.

- **a)** $\dfrac{1}{y}\,y' = 1$
- **b)** $\dfrac{1}{y^2}\,y' = x$
- **c)** $y' = \dfrac{x^2}{y^2}$

> *Demo-uppgifter för RÖ 9. Snabbt tempo (≈25 min totalt) — fungerar som uppvärmning för 2:a ordningens ODE som introduceras senare i passet. Studenterna har redan sett dessa i veckorekommendationen för v17, men det är pedagogiskt värdefullt att repetera separationsmetoden tydligt på tavlan innan vi går in på inhomogena 2:a ord.*

## Solution

### a) $(1/y)\,y' = 1$

Redan separerad. Integrera båda sidor:

$$\int \frac{dy}{y} = \int 1\,dx \Rightarrow \ln|y| = x + C_1$$

Exponentiera, sätt $C = \pm e^{C_1}$:

$$\boxed{\,y = Ce^{x},\quad C \neq 0\,}$$

(Singulärlösningen $y \equiv 0$ kan inkluderas genom $C = 0$.)

Facit: $y = Ce^x,\ C \ne 0$ ✓

### b) $(1/y^2)\,y' = x$

Redan separerad. Integrera:

$$\int \frac{dy}{y^2} = \int x\,dx \Rightarrow -\frac{1}{y} = \frac{x^2}{2} + C_1$$

Lös ut $y$. Multiplicera med $-2$ och absorbera konstanten ($C = -2C_1$):

$$\boxed{\,y = -\dfrac{2}{x^2 + C}\,}$$

Facit: $y = -2/(x^2 + C)$ ✓

### c) $y' = x^2/y^2$

Separera:

$$y^2\,dy = x^2\,dx \Rightarrow \frac{y^3}{3} = \frac{x^3}{3} + C_1$$

Multiplicera med 3, absorbera konstanten:

$$\boxed{\,y = \sqrt[3]{x^3 + C}\,}$$

Facit: $y = \sqrt[3]{x^3 + C}$ ✓

## Method Notes

### Pedagogisk struktur (för tavlan)

1. **Skriv ner metoden i tre steg först** — innan första uppgiften:
   1. Separera ($g(y)\,dy = f(x)\,dx$)
   2. Integrera båda sidor
   3. Lös ut $y$
2. **Lös a snabbt** (3 min) — etablera mönstret. Betona absolutbeloppet $\ln|y|$.
3. **Lös b** (5 min) — ny primitiv ($-1/y$). Visa hur konstanten absorberas.
4. **Lös c** (7 min) — ny algebraisk komplexitet ($y^3/3$, kubikrot). Visa kontroll genom implicit derivering om tiden räcker.
5. **Sammanfatta** (3 min): "samma mönster, olika primitiva".

### Vanliga misstag att flagga

- **Glömt absolutbelopp** i $\ln|y|$ — leder till tappad halvfamilj av lösningar.
- **Additiv vs multiplikativ konstant** — $y = e^{x^2/2} + C$ är fel, rätt är $y = Ce^{x^2/2}$.
- **Glömt singulär lösning** — i (a) försvinner $y \equiv 0$ när vi delar med $y$, men ingår sedan via $C = 0$.

### Övergång till resten av passet

Efter Ö7.1 a–c (≈25 min) på tavlan, rita ODE-kartan:

```
ODE 1:a ordningen ─┬── Separabel:           y' = f(x)g(y)        [Ö7.1]
                   ├── Linjär:              y' + p(x)y = q(x)    [Bevis 6]
                   └── Annat
ODE 2:a ordningen ─┬── Konstanta koeff.:    ay'' + by' + cy = f(x)
                   │     - Homogen (f=0):   karakt. ekv.
                   │     - Inhomogen:       ansats efter f(x)
                   └── (ej i denna kurs)
```

Ta sedan resten av passet på 2:a ordningens ODE (Ö7.17, Ö7.22, Ö7.23) och eventuellt Bevis 6 (integrerande faktor) — se `mat-d-w18-01` och framåt.

### Tentrelevans

- Separabel ODE förekommer på 3/3 MVE740-tentor som del av uppgift 4a — 2–3 poäng.
- Demo-uppgifterna här är *enklast möjliga* separabla — använd dem som golv, inte som tentanivå.
