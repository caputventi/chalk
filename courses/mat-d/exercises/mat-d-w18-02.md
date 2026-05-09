---
id: "mat-d-w18-02"
course: "mat-d"
title: "Homogena 2:a ord. med IVP — Ö7.18 a, b, c, d"
topic: "Differentialekvationer"
methods:
  - "Karakteristisk ekvation"
  - "Begynnelsevärdesproblem"
  - "Linjärt ekvationssystem för konstanter"
week: 18
source: "Blomqvist kap 7, Ö7.18 a–d (IMG_5204)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.18.** Lös följande homogena differentialekvationer med begynnelsevillkor.

- **a)** $y'' - 4y' - 5y = 0,\ \ y(0) = 0,\ y'(0) = 1$
- **b)** $y'' = y',\ \ y(0) = 1,\ y'(0) = 2$
- **c)** $y'' + 2y' + y = 0,\ \ y(0) = 0,\ y'(0) = 1$
- **d)** $y'' - y' - 6y = 0,\ \ y(0) = 1,\ \displaystyle\lim_{x\to\infty} y(x) = 0$

## Solution

### a)

Allmän lösning $y = A e^{5x} + B e^{-x}$.
$y(0) = A + B = 0$, $y'(0) = 5A - B = 1$. Adderar ekvationerna: $6A = 1 \Rightarrow A = 1/6,\ B = -1/6$.

$$\boxed{\,y = \tfrac{1}{6}\bigl(e^{5x} - e^{-x}\bigr)\,}$$

Facit: $y = (1/6)(e^{5x} - e^{-x})$ ✓

### b) $y'' = y'$

$r^2 - r = 0 \Rightarrow r = 0, 1$, så $y = A + B e^x$.
$y(0) = A + B = 1$, $y'(0) = B = 2 \Rightarrow A = -1$.

$$\boxed{\,y = 2e^x - 1\,}$$

Facit: $y = 2e^x - 1$ ✓

### c) $y'' + 2y' + y = 0$

Dubbelrot $r = -1$, så $y = (A + Bx)e^{-x}$.
$y(0) = A = 0$. $y'(x) = (B - A - Bx)e^{-x}$, så $y'(0) = B = 1$.

$$\boxed{\,y = x e^{-x}\,}$$

Facit: $y = xe^{-x}$ ✓

### d) $y'' - y' - 6y = 0$ med $y(0)=1,\ \lim_{x\to\infty} y = 0$

$r^2 - r - 6 = 0 \Rightarrow r = 3, -2$. Allmän: $y = A e^{3x} + B e^{-2x}$.
Gränsvillkoret $\lim_{x\to\infty} y = 0$ kräver $A = 0$ (annars exploderar $e^{3x}$). Så $y = B e^{-2x}$ och $y(0) = B = 1$.

$$\boxed{\,y = e^{-2x}\,}$$

Facit: $y = e^{-2x}$ ✓

## Method Notes

- **Standardrecept för IVP:** lös karakteristisk ekvation → skriv allmän lösning → sätt in begynnelsevärden → lös linjärt 2×2-system för konstanterna.
- **Asymptotiska villkor** (som i d) eliminerar vissa rötter direkt — kolla alltid om $\lim_{x\to\infty}$ ger en gratis ekvation.
- **Tentmönster:** 4b-uppgiften är ofta linjär 1:a ord. med IVP, men 4c kan vara 2:a ord. med IVP — träna båda flödena.
