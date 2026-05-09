---
id: "mat-d-w17-10"
course: "mat-d"
title: "Generaliserad integral via kvadratkomplettering (Ö6.2 g)"
topic: "Generaliserade integraler"
methods:
  - "Kvadratkomplettering"
  - "Substitution $u = x - 1$"
  - "arcsin-primitiv"
week: 17
source: "Blomqvist kap 6, övning 6.2 g (IMG_5077 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.2 g.** Beräkna $\displaystyle\int_0^2\dfrac{1}{\sqrt{2x - x^2}}\,dx$.

*Hint (facit):* kvadratkomplettera.

## Solution

**Steg 1. Kvadratkomplettera nämnaren under roten.**

$$2x - x^2 = -(x^2 - 2x) = -((x-1)^2 - 1) = 1 - (x-1)^2$$

**Steg 2. Sub $u = x - 1$** ger $du = dx$, gränser $x = 0 \to u = -1$, $x = 2 \to u = 1$.

$$\int_0^2\frac{dx}{\sqrt{1 - (x-1)^2}} = \int_{-1}^1\frac{du}{\sqrt{1 - u^2}}$$

**Steg 3. Primitiv $\arcsin u$.**

$$\bigl[\arcsin u\bigr]_{-1}^1 = \frac{\pi}{2} - \left(-\frac{\pi}{2}\right) = \boxed{\pi}$$

Facit: $\pi$ ✓

## Method Notes

- **Dubbel singularitet:** integranden är singulär vid BÅDA ändpunkterna ($2x - x^2 = 0$ vid $x = 0$ och $x = 2$). Det är en generaliserad integral av typ 2 med två singulariteter.
- **Kvadratkomplettering:** när man ser $\sqrt{ax - x^2}$ eller $\sqrt{x^2 + bx + c}$, tänk "komplett kvadrat" → arcsin/arctan/sinh-typ.
- **Geometrisk tolkning:** $\int_{-1}^1 1/\sqrt{1-u^2}\,du = \pi$ = halva omkretsen av enhetscirkeln (tänk parametrisering $u = \sin\theta$).
- **Tentrelevans:** kvadratkomplettering är ett måste-verktyg. Dyker upp i minst 1-2 uppgifter på varje tentor som berör integration.
