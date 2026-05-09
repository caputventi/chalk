---
id: "mat-d-w17-06"
course: "mat-d"
title: "Typ 1-integraler: gaussisk, rationell, symmetri (Ö6.1 b, c, d)"
topic: "Generaliserade integraler"
methods:
  - "Substitution $u = x^2$"
  - "arctan-primitiv"
  - "Symmetri (jämn integrand)"
week: 17
source: "Blomqvist kap 6, övning 6.1 b, c, d (IMG_5077 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.1.** Beräkna följande generaliserade integraler.

- **b)** $\displaystyle\int_0^{\infty} xe^{-x^2}\,dx$
- **c)** $\displaystyle\int_0^{\infty}\dfrac{1}{2x^2 + 32}\,dx$
- **d)** $\displaystyle\int_{-\infty}^{\infty}\dfrac{1}{2x^2 + 32}\,dx$

## Solution

### b) Substitution $u = x^2$

$du = 2x\,dx$, så $x\,dx = du/2$. Gränser $x=0 \to u=0$, $x=\infty \to u=\infty$.

$$\int_0^{\infty} xe^{-x^2}\,dx = \tfrac{1}{2}\int_0^{\infty} e^{-u}\,du = \tfrac{1}{2}\bigl[-e^{-u}\bigr]_0^{\infty} = \boxed{\tfrac{1}{2}}$$

Facit: $1/2$ ✓

### c) Faktorisera + arctan

$2x^2 + 32 = 2(x^2 + 16)$, så

$$\int_0^{\infty}\frac{1}{2(x^2+16)}\,dx = \tfrac{1}{2}\cdot \tfrac{1}{4}\bigl[\arctan(x/4)\bigr]_0^{\infty} = \tfrac{1}{8}\cdot \tfrac{\pi}{2} = \boxed{\tfrac{\pi}{16}}$$

Facit: $\pi/16$ ✓

### d) Symmetri

Integranden är **jämn** (beror på $x^2$), så

$$\int_{-\infty}^{\infty}\frac{dx}{2x^2+32} = 2\cdot \frac{\pi}{16} = \boxed{\tfrac{\pi}{8}}$$

Facit: $\pi/8$ ✓

## Method Notes

- **b) är mönstret "derivatan finns som faktor":** $(e^{-x^2})' = -2x e^{-x^2}$, så $xe^{-x^2}$ är nära derivatan. Sub $u = x^2$ utnyttjar detta.
- **c) primitiv-trick:** $\int 1/(x^2 + a^2)\,dx = (1/a)\arctan(x/a)$. Memorera.
- **d) från c via symmetri:** alltid kolla om integranden är jämn eller udda — sparar arbete.
- **Tentrelevans:** alla tre är standardtyp. arctan-primitiv är oundviklig.
