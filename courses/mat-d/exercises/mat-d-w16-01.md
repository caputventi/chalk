---
id: "mat-d-w16-01"
course: "mat-d"
title: "Bestämda integraler av polynom (Ö3.4 c, d, e)"
topic: "Bestämda integraler"
methods:
  - "Insättningsformeln"
  - "Primitiv funktion"
  - "Symmetri och omvänd riktning"
week: 16
source: "Blomqvist kap 3, övning 3.4 c, d, e"
date: "2026-04-15"
type: "demo"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö3.4.** Beräkna

- **c)** $\displaystyle\int_{-2}^{2} x\,dx$
- **d)** $\displaystyle\int_{2}^{0} x\,dx$
- **e)** $\displaystyle\int_{-3}^{6} (2x^2 - 4x - 3)\,dx$

## Solution

### c) $\displaystyle\int_{-2}^{2} x\,dx$

Symmetriskt intervall kring 0, och $f(x) = x$ är en **udda funktion** ($f(-x) = -f(x)$). Då är integralen 0 utan räkning. Formellt:

$$\int_{-2}^{2} x\,dx = \left[\frac{x^2}{2}\right]_{-2}^{2} = \frac{4}{2} - \frac{4}{2} = \boxed{0}$$

### d) $\displaystyle\int_{2}^{0} x\,dx$

Omvänd integrationsriktning: övre gräns mindre än undre ger tecknet minus.

$$\int_{2}^{0} x\,dx = \left[\frac{x^2}{2}\right]_{2}^{0} = \frac{0^2}{2} - \frac{2^2}{2} = 0 - 2 = \boxed{-2}$$

Jämförelse: $\int_{0}^{2} x\,dx = 2$ (triangel med area 2). Omvänd riktning ger $-2$.

### e) $\displaystyle\int_{-3}^{6} (2x^2 - 4x - 3)\,dx$

Primitiv: $F(x) = \dfrac{2x^3}{3} - 2x^2 - 3x$.

- $F(6) = \dfrac{2\cdot 216}{3} - 2\cdot 36 - 18 = 144 - 72 - 18 = 54$
- $F(-3) = \dfrac{2\cdot(-27)}{3} - 2\cdot 9 + 9 = -18 - 18 + 9 = -27$

$$\int_{-3}^{6}(2x^2 - 4x - 3)\,dx = 54 - (-27) = \boxed{81}$$

**Facit:** c) 0, d) -2, e) 81. Alla matchar.

## Method Notes

- **c är viktigast pedagogiskt:** Symmetri runt origo + udda integrand = 0. Detta sparar tid på tentan och kommer igen i senare övningar (t.ex. Ö3.4 g).
- **d tränar teckenkänslan:** $\int_b^a = -\int_a^b$. Vanlig tentafälla när man slarvar med gränser.
- **e är polynomträning:** Linjäritet term för term. Teckenfel i $F(-3)$ är det vanligaste felet.
- **Tentrelevans:** Grundtyp, del av 9p "integraler" (22% av tentan).
- **Pedagogisk ordning på tavlan:** Gör c först (fin poäng om symmetri), sedan d (tecken), sedan e (teknik).
