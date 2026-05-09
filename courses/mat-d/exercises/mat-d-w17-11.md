---
id: "mat-d-w17-11"
course: "mat-d"
title: "Area under $y = (2x+1)/(x^5 + x^4)$ på $[1, \\infty)$ (Ö6.3)"
topic: "Generaliserade integraler (area)"
methods:
  - "Partialbråk med femtegradsnämnare"
  - "Sammanslagning av ln-termer"
week: 17
source: "Blomqvist kap 6, övning 6.3 (IMG_5077 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.3.** Beräkna arean av det område som begränsas av kurvan $y = \dfrac{2x+1}{x^5 + x^4}$, den vertikala linjen $x = 1$ och positiva x-axeln.

## Solution

Området sträcker sig från $x = 1$ till $x = \infty$. Kurvan är positiv och avtar mot 0.

$$A = \int_1^{\infty}\frac{2x+1}{x^5 + x^4}\,dx = \int_1^{\infty}\frac{2x+1}{x^4(x+1)}\,dx$$

**Partialbråksansats:**

$$\frac{2x+1}{x^4(x+1)} = \frac{A}{x} + \frac{B}{x^2} + \frac{C}{x^3} + \frac{D}{x^4} + \frac{E}{x+1}$$

Multiplicera med $x^4(x+1)$ och jämför koefficienter:

- $x^0$: $D = 1$
- $x^1$: $C + D = 2 \Rightarrow C = 1$
- $x^2$: $B + C = 0 \Rightarrow B = -1$
- $x^3$: $A + B = 0 \Rightarrow A = 1$
- $x^4$: $A + E = 0 \Rightarrow E = -1$

$$\frac{2x+1}{x^4(x+1)} = \frac{1}{x} - \frac{1}{x^2} + \frac{1}{x^3} + \frac{1}{x^4} - \frac{1}{x+1}$$

**Primitiv:**

$$\ln|x| + \frac{1}{x} - \frac{1}{2x^2} - \frac{1}{3x^3} - \ln|x+1| = \ln\frac{x}{x+1} + \frac{1}{x} - \frac{1}{2x^2} - \frac{1}{3x^3}$$

(Slå ihop logaritmerna för att undvika $\infty - \infty$.)

**Vid $x = \infty$:** $\ln 1 + 0 - 0 - 0 = 0$.

**Vid $x = 1$:** $\ln(1/2) + 1 - 1/2 - 1/3 = -\ln 2 + 1/6$.

**Differens:**

$$A = 0 - (-\ln 2 + 1/6) = \boxed{-\dfrac{1}{6} + \ln 2\text{ ae}}$$

Numeriskt: $\approx 0{,}527$. Facit: $-1/6 + \ln 2$ ae ✓

## Method Notes

- **Partialbråk med hög potens:** en faktor $x^4$ i nämnaren kräver fyra termer $A/x, B/x^2, C/x^3, D/x^4$.
- **Koefficientjämförelse går uppifrån ner:** börja med lägsta potens där bara en konstant finns (här $D$ från konstantterm).
- **Slå ihop logaritmer:** $\ln x - \ln(x+1) = \ln(x/(x+1))$ — undviker att behöva hantera $\infty - \infty$.
- **Gränsvärdet:** $x/(x+1) \to 1$ då $x \to \infty$, så $\ln$-termen försvinner.
- **Tentrelevans:** area-uppgifter med generaliserade integraler förekommer regelbundet.
