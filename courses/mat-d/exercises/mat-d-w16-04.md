---
id: "mat-d-w16-04"
course: "mat-d"
title: "Bestämda integraler — resterande från Ö3.4 (a, b, f, g, h)"
topic: "Bestämda integraler"
methods:
  - "Insättningsformeln"
  - "Variabelsubstitution"
  - "Symmetri (udda integrand)"
  - "Uppdelning av integrationsintervall (absolutbelopp)"
week: 16
source: "Blomqvist kap 3, övning 3.4 a, b, f, g, h"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö3.4.** Beräkna

- **a)** $\displaystyle\int_0^2 x\,dx$
- **b)** $\displaystyle\int_{-2}^0 x\,dx$
- **f)** $\displaystyle\int_0^1 \frac{x}{x^2 + 1}\,dx$
- **g)** $\displaystyle\int_{-1}^1 \frac{x^3}{x^4 + 1}\,dx$
- **h)** $\displaystyle\int_0^{2\pi} |\sin x|\,dx$

## Solution

### a) $\displaystyle\int_0^2 x\,dx$

$$\int_0^2 x\,dx = \left[\frac{x^2}{2}\right]_0^2 = 2 - 0 = \boxed{2}$$

Geometrisk tolkning: triangel med bas 2 och höjd 2, area $= 2$.

### b) $\displaystyle\int_{-2}^0 x\,dx$

$$\int_{-2}^0 x\,dx = \left[\frac{x^2}{2}\right]_{-2}^0 = 0 - \frac{4}{2} = \boxed{-2}$$

Negativt eftersom $f(x) = x < 0$ på hela intervallet.

### f) $\displaystyle\int_0^1 \frac{x}{x^2 + 1}\,dx$

Substitution $u = x^2 + 1$, $du = 2x\,dx$, alltså $x\,dx = \tfrac{1}{2}\,du$. Gränser: $x = 0 \Rightarrow u = 1$, $x = 1 \Rightarrow u = 2$.

$$\int_0^1 \frac{x}{x^2 + 1}\,dx = \frac{1}{2}\int_1^2 \frac{du}{u} = \frac{1}{2}\bigl[\ln u\bigr]_1^2 = \frac{1}{2}\ln 2 = \boxed{\tfrac{1}{2}\ln 2}$$

### g) $\displaystyle\int_{-1}^1 \frac{x^3}{x^4 + 1}\,dx$

Integranden är **udda**: täljaren $x^3$ är udda, nämnaren $x^4 + 1$ är jämn, alltså är kvoten udda. Symmetriskt intervall kring 0 ger

$$\int_{-1}^1 \frac{x^3}{x^4 + 1}\,dx = \boxed{0}$$

### h) $\displaystyle\int_0^{2\pi} |\sin x|\,dx$

$\sin x \ge 0$ på $[0, \pi]$ och $\sin x \le 0$ på $[\pi, 2\pi]$. Dela:

$$\int_0^{2\pi} |\sin x|\,dx = \int_0^\pi \sin x\,dx + \int_\pi^{2\pi}(-\sin x)\,dx$$

Båda termerna är lika eftersom $|\sin x|$ har period $\pi$:

$$= 2\int_0^\pi \sin x\,dx = 2\bigl[-\cos x\bigr]_0^\pi = 2(1 + 1) = \boxed{4}$$

**Facit:** a) 2, b) -2, f) (1/2) ln 2, g) 0, h) 4. Alla matchar.

## Method Notes

- **a, b** är ren tillämpning av insättningsformeln. Värda att göra först eftersom de bygger teckenkänslan inför c, d.
- **f** är första gången substitution dyker upp i kap 3. Mönstret "täljaren = derivatan av nämnaren (upp till konstant)" är klassiskt och ger alltid en logaritm.
- **g** repeterar tricket från c: udda integrand på symmetriskt intervall ger 0 utan räkning.
- **h** är den enda i Ö3.4 som kräver uppdelning av intervallet. Absolutbelopp i integranden blir nästan alltid en stickwise-uppdelning. Värt att betona: $|sin x|$ har period $\pi$, inte $2\pi$.
- **Tentrelevans:** Substitution är en grundpelare i 9p "integraler"-blocket. h-typen (absolutbelopp eller styckvis funktion) återkommer också i flera tentor.
- **Pedagogisk ordning på tavlan om tid finns:** snabbgenomgång a, b (tecken), substitution i f (mönstret), symmetri i g (samma trick som c), och h som "längre" exempel på styckvis integration.
