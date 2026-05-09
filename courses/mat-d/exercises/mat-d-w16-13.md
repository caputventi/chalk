---
id: "mat-d-w16-13"
course: "mat-d"
title: "Area mellan parabel och kurva (Ö4.8 a, b)"
topic: "Areor i planet"
methods:
  - "Area mellan två kurvor"
  - "Skärningspunkter mellan parabler"
week: 16
source: "Blomqvist kap 4, övning 4.8"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.8.** Beräkna arean av det ändliga område som begränsas av parabeln $y = x^2 - 1$ och

- **a)** $x$-axeln
- **b)** parabeln $y = 2x^2 - 5$.

## Solution

### a) $y = x^2 - 1$ och $x$-axeln

Skärningspunkter: $x^2 - 1 = 0 \Rightarrow x = \pm 1$. På $[-1, 1]$ är $x^2 - 1 \le 0$, så $x$-axeln ligger ovanför. Integranden är jämn, så vi kan använda symmetri:

$$A = \int_{-1}^{1} (0 - (x^2 - 1))\,dx = \int_{-1}^{1} (1 - x^2)\,dx = 2\bigl[x - \tfrac{x^3}{3}\bigr]_0^1 = 2 \cdot \tfrac{2}{3} = \boxed{\tfrac{4}{3}}$$

### b) $y = x^2 - 1$ och $y = 2x^2 - 5$

Skärningspunkter: $x^2 - 1 = 2x^2 - 5 \Rightarrow x^2 = 4 \Rightarrow x = \pm 2$. På $[-2, 2]$:

$$(x^2 - 1) - (2x^2 - 5) = 4 - x^2 \ge 0$$

så $y = x^2 - 1$ ligger ovanför. Integranden är jämn:

$$A = \int_{-2}^{2} (4 - x^2)\,dx = 2\bigl[4x - \tfrac{x^3}{3}\bigr]_0^2 = 2\bigl(8 - \tfrac{8}{3}\bigr) = 2 \cdot \tfrac{16}{3} = \boxed{\tfrac{32}{3}}$$

## Method Notes

- **Standardmönster:** Hitta skärningar, avgör vilken kurva är över/under, integrera differensen.
- **Symmetri:** Båda integranderna här ($1 - x^2$ och $4 - x^2$) är jämna på symmetriska intervall. Halvera räknearbetet.
- **Tentrelevans:** Area mellan två kurvor är standard — brukar ge 3p.
