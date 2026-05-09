---
id: "mat-d-w19-01"
course: "mat-d"
title: "Linjära 1:a ord. ODE — integrerande faktor (Ö7.11 a, b)"
topic: "Differentialekvationer"
methods:
  - "Linjär 1:a ordning"
  - "Integrerande faktor $\\mu = e^{\\int P\\,dx}$"
week: 19
source: "Blomqvist kap 7, övning 7.11 a-b (IMG_5251 verifierad)"
date: "2026-05-05"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.11.** Lös följande differentialekvationer:

- a) $y' + 2y = e^x$
- b) $y' = 2xy + x$

## Solution

### a) $y' + 2y = e^x$

Standardform: $P(x) = 2$, $Q(x) = e^x$. IF: $\mu = e^{\int 2\,dx} = e^{2x}$.

$$\frac{d}{dx}\bigl(e^{2x} y\bigr) = e^{2x}\cdot e^x = e^{3x}$$

$$e^{2x} y = \tfrac{1}{3}e^{3x} + C \;\Longrightarrow\; \boxed{y = \tfrac{1}{3}e^{x} + Ce^{-2x}}$$

Facit: $y = \tfrac{1}{3}e^{x} + Ce^{-2x}$ ✓

### b) $y' = 2xy + x$

Skriv om: $y' - 2xy = x$. $P(x) = -2x$, $Q(x) = x$. IF: $\mu = e^{\int -2x\,dx} = e^{-x^2}$.

$$\frac{d}{dx}\bigl(e^{-x^2} y\bigr) = x e^{-x^2}$$

$$e^{-x^2} y = -\tfrac{1}{2} e^{-x^2} + C \;\Longrightarrow\; \boxed{y = Ce^{x^2} - \tfrac{1}{2}}$$

Facit: $y = Ce^{x^2} - \tfrac{1}{2}$ ✓

## Method Notes

- **Mall:** $y' + P(x)y = Q(x)$ → $\mu = e^{\int P\,dx}$ → $(\mu y)' = \mu Q$ → integrera → dela med $\mu$.
- **Trick:** kontrollera alltid att produktregeln stämmer: $(\mu y)' = \mu' y + \mu y' = P\mu y + \mu y' = \mu(y' + Py)$.
- **Tentrelevans:** linjär 1:a ord. dyker upp i nästan varje tenta. Snabb teknik, 2-3p.
