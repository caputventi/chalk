---
id: "mat-d-w17-07"
course: "mat-d"
title: "Typ 1-integraler via partialbråk (Ö6.1 f, g)"
topic: "Generaliserade integraler"
methods:
  - "Partialbråksuppdelning med kvadratisk nämnare"
  - "Kombination av ln, arctan, och $1/x$-termer"
  - "Sammanslagning av ln-termer innan gränsvärde"
week: 17
source: "Blomqvist kap 6, övning 6.1 f, g (IMG_5077 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.1.**

- **f)** $\displaystyle\int_2^{\infty}\dfrac{8}{x^3 + 4x}\,dx$
- **g)** $\displaystyle\int_2^{\infty}\dfrac{8x + 8}{x^2(x^2 + 4)}\,dx$

## Solution

### f) Partialbråk med $x(x^2+4)$

Faktorisera nämnaren: $x^3 + 4x = x(x^2 + 4)$. Ansats:

$$\frac{8}{x(x^2+4)} = \frac{A}{x} + \frac{Bx + C}{x^2 + 4}$$

Multiplicera ut: $8 = A(x^2+4) + (Bx+C)x = (A+B)x^2 + Cx + 4A$.

Jämförelse: $A+B=0$, $C=0$, $4A=8 \Rightarrow A=2, B=-2, C=0$.

$$\frac{8}{x(x^2+4)} = \frac{2}{x} - \frac{2x}{x^2+4}$$

Primitiv: $2\ln|x| - \ln(x^2+4) = \ln\dfrac{x^2}{x^2+4}$ (slå ihop för att undvika $\infty - \infty$).

$$\left[\ln\frac{x^2}{x^2+4}\right]_2^{\infty} = \ln 1 - \ln\frac{4}{8} = 0 - \ln(1/2) = \boxed{\ln 2}$$

Facit: $\ln 2$ ✓

### g) Partialbråk med $x^2(x^2+4)$

Ansats:

$$\frac{8x+8}{x^2(x^2+4)} = \frac{A}{x} + \frac{B}{x^2} + \frac{Cx+D}{x^2+4}$$

Efter algebra: $A = 2$, $B = 2$, $C = -2$, $D = -2$.

$$\frac{8x+8}{x^2(x^2+4)} = \frac{2}{x} + \frac{2}{x^2} - \frac{2x+2}{x^2+4} = \frac{2}{x} + \frac{2}{x^2} - \frac{2x}{x^2+4} - \frac{2}{x^2+4}$$

Primitiv: $2\ln|x| - \dfrac{2}{x} - \ln(x^2+4) - \arctan(x/2) = \ln\dfrac{x^2}{x^2+4} - \dfrac{2}{x} - \arctan(x/2)$

Vid $x = \infty$: $\ln 1 - 0 - \pi/2 = -\pi/2$

Vid $x = 2$: $\ln(4/8) - 1 - \arctan 1 = -\ln 2 - 1 - \pi/4$

Differens:

$$-\frac{\pi}{2} - (-\ln 2 - 1 - \tfrac{\pi}{4}) = -\frac{\pi}{2} + \ln 2 + 1 + \frac{\pi}{4} = \boxed{1 - \frac{\pi}{4} + \ln 2}$$

Facit: $1 - \pi/4 + \ln 2$ ✓

## Method Notes

- **Partialbråk med kvadratisk faktor:** använd $(Bx+C)/(x^2+a^2)$, inte $B/(x \pm ia)$.
- **$\infty - \infty$-fälla:** $\ln x - \ln(x^2+4) \to \infty - \infty$. Slå ALLTID ihop till $\ln(x/...)$ innan gränsvärdet.
- **Standardprimitiver:** $\int 2x/(x^2+4)\,dx = \ln(x^2+4)$, $\int 1/(x^2+4)\,dx = (1/2)\arctan(x/2)$.
- **Tentrelevans:** partialbråk är en central teknik, särskilt i kombination med generaliserade integraler.
