---
id: "mat-d-w17-09"
course: "mat-d"
title: "Integral med tangens-substitution (Ö6.2 d)"
topic: "Generaliserade integraler"
methods:
  - "Substitution $t = \\tan v$"
  - "Partialbråksuppdelning $1/(t^3(t^2+1))$"
week: 17
source: "Blomqvist kap 6, övning 6.2 d (IMG_5077 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.2 d.** Beräkna $\displaystyle\int_{\pi/4}^{\pi/2}\dfrac{6 + 4\tan v}{\tan^3 v}\,dv$.

*Hint (facit):* sätt $t = \tan v$.

## Solution

$dt = \sec^2 v\,dv = (1 + \tan^2 v)\,dv = (1 + t^2)\,dv$, så $dv = dt/(1+t^2)$.

Gränser: $v = \pi/4 \to t = 1$, $v = \pi/2 \to t \to \infty$.

$$\int_{\pi/4}^{\pi/2}\frac{6+4\tan v}{\tan^3 v}\,dv = \int_1^{\infty}\frac{6+4t}{t^3(1+t^2)}\,dt$$

**Partialbråk.** Ansats:

$$\frac{6+4t}{t^3(t^2+1)} = \frac{A}{t} + \frac{B}{t^2} + \frac{C}{t^3} + \frac{Dt+E}{t^2+1}$$

Efter uppmultiplicering och koefficientjämförelse: $A = -6$, $B = 4$, $C = 6$, $D = 6$, $E = -4$.

$$\frac{6+4t}{t^3(t^2+1)} = -\frac{6}{t} + \frac{4}{t^2} + \frac{6}{t^3} + \frac{6t - 4}{t^2+1}$$

**Primitiv (termvis):**

$$-6\ln t - \frac{4}{t} - \frac{3}{t^2} + 3\ln(t^2+1) - 4\arctan t$$

$$= 3\ln\frac{t^2+1}{t^2} - \frac{4}{t} - \frac{3}{t^2} - 4\arctan t$$

**Vid $t = \infty$:** $3\ln 1 - 0 - 0 - 4\cdot\pi/2 = -2\pi$.

**Vid $t = 1$:** $3\ln 2 - 4 - 3 - \pi = 3\ln 2 - 7 - \pi$.

**Differens:**

$$-2\pi - (3\ln 2 - 7 - \pi) = \boxed{7 - \pi - 3\ln 2}$$

Facit: $7 - \pi - 3\ln 2$ ✓

## Method Notes

- **Standardsub för rationella uttryck i $\tan$/sin/cos:** $t = \tan v$ omvandlar allt till rationell integrand i $t$. Sekansen i $dv$ absorberas av $1/(1+t^2)$.
- **Lös utställningsdiagrammet:** med $t^3$ i nämnaren behövs termer $1/t, 1/t^2, 1/t^3$ i ansatsen.
- **Kombinering:** $-6\ln t + 3\ln(t^2+1) = 3\ln((t^2+1)/t^2)$ — alltid slå ihop för att undvika $\infty-\infty$.
- **Fallgrop:** glömma att $\tan(\pi/2)$ inte är definierat, så integralen är generaliserad (singularitet vid $v = \pi/2$). Detta motiverar gränsvärdet via $t \to \infty$.
