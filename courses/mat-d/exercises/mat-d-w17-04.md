---
id: "mat-d-w17-04"
course: "mat-d"
title: "Generaliserade integraler typ 1: $\\int_0^\\infty e^{-x}\\,dx$ och $\\int_{-\\infty}^\\infty |x-1|e^{-|x|}\\,dx$ (Ö6.1 a, e)"
topic: "Generaliserade integraler"
methods:
  - "Gränsvärde för obegränsat intervall"
  - "Uppdelning vid absolutbelopp"
  - "Polynomtillväxt slås av exponentialavtagning"
week: 17
source: "Blomqvist kap 6, övning 6.1 a och e (IMG_5077 verifierad)"
date: "2026-04-20"
type: "demo"
session: "RÖ 8 (Fri Apr 25)"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.1.** Beräkna följande generaliserade integraler.

- **a)** $\displaystyle\int_0^{\infty} e^{-x}\,dx$
- **e)** $\displaystyle\int_{-\infty}^{\infty} |x - 1|\,e^{-|x|}\,dx$

## Solution

### a)

Definition: skriv om med gränsvärde.

$$\int_0^{\infty} e^{-x}\,dx = \lim_{R\to\infty}\int_0^R e^{-x}\,dx = \lim_{R\to\infty}\bigl[-e^{-x}\bigr]_0^R = \lim_{R\to\infty}(1 - e^{-R}) = \boxed{1}$$

Facit: 1 ✓

### e)

Absolutbeloppen byter tecken vid $x = 0$ och $x = 1$. Dela upp:

| Intervall | $\|x\|$ | $\|x-1\|$ | Integrand |
|-----------|-------|-------|-----------|
| $(-\infty, 0]$ | $-x$ | $1-x$ | $(1-x)e^{x}$ |
| $[0, 1]$ | $x$ | $1-x$ | $(1-x)e^{-x}$ |
| $[1, \infty)$ | $x$ | $x-1$ | $(x-1)e^{-x}$ |

**Del 1:** $\displaystyle\int_{-\infty}^0 (1-x)e^x\,dx$

Primitiv $(2-x)e^x$ (kontroll: derivata ger $(1-x)e^x$ ✓).

$$\bigl[(2-x)e^x\bigr]_{-\infty}^0 = 2\cdot 1 - \lim_{x\to -\infty}(2-x)e^x = 2 - 0 = 2$$

(Gränsvärdet 0: exponential dominerar polynom.)

**Del 2:** $\displaystyle\int_0^1 (1-x)e^{-x}\,dx$

Primitiv $xe^{-x}$ (kontroll: $e^{-x} - xe^{-x} = (1-x)e^{-x}$ ✓).

$$\bigl[xe^{-x}\bigr]_0^1 = 1\cdot e^{-1} - 0 = \frac{1}{e}$$

**Del 3:** $\displaystyle\int_1^{\infty} (x-1)e^{-x}\,dx$

Primitiv $-xe^{-x}$ (kontroll: $-e^{-x} + xe^{-x} = (x-1)e^{-x}$ ✓).

$$\bigl[-xe^{-x}\bigr]_1^{\infty} = 0 - (-e^{-1}) = \frac{1}{e}$$

**Summera:**

$$\boxed{2 + \frac{1}{e} + \frac{1}{e} = 2 + \frac{2}{e}}$$

Facit: $2 + 2/e$ ✓

## Method Notes

- **a) är den första typ 1-integralen.** Betona definitionen: skriv ALLTID om med gränsvärde. Studenter som hoppar över detta steg tappar poäng.
- **Fallgrop på a):** skriver $-e^{-x} \to 0$ men glömmer konstanten 1 vid nedre gränsen.
- **e) övar tre tekniker:** (1) uppdelning vid nollställen i absolutbelopp, (2) finna primitiv via "produktregeln baklänges" ($(uv)' = u'v + uv'$), (3) gränsvärde $\lim_{x\to-\infty} x e^x = 0$.
- **Primitiv-trick:** vid $\int p(x) e^{ax}\,dx$ med linjär $p(x)$ kan svaret gissas som $q(x)e^{ax}$ där $q$ också är linjär. Snabbare än partiell integration.
- **Sanity check:** integranden i e) är $\ge 0$ överallt och går mot 0 exponentiellt — svaret måste vara positivt och ändligt. $2 + 2/e \approx 2{,}74$ ✓
- **Tentrelevans:** typ 1-integraler är centrala i 9p-integralposten.
