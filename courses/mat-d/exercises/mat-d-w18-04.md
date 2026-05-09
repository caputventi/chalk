---
id: "mat-d-w18-04"
course: "mat-d"
title: "Homogena 2:a ord. med IVP — komplexa rötter — Ö7.20 a, b"
topic: "Differentialekvationer"
methods:
  - "Komplexa rötter"
  - "Begynnelsevärdesproblem"
  - "Trigonometrisk algebra"
week: 18
source: "Blomqvist kap 7, Ö7.20 a–b (IMG_5204)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.20.** Lös följande homogena differentialekvationer med begynnelsevillkor.

- **a)** $y'' + 4y = 0,\ \ y(\pi/2) = 0,\ y'(\pi/2) = 1$
- **b)** $y'' + 4y' + 5y = 0,\ \ y(0) = 0,\ y'(0) = 1$

## Solution

### a)

$r^2 + 4 = 0 \Rightarrow r = \pm 2i$. Allmän: $y = A\cos 2x + B\sin 2x$.

$y(\pi/2) = A\cos\pi + B\sin\pi = -A + 0 = -A = 0 \Rightarrow A = 0$.
$y'(x) = -2A\sin 2x + 2B\cos 2x$, så $y'(\pi/2) = 0 + 2B\cos\pi = -2B = 1 \Rightarrow B = -1/2$.

$$\boxed{\,y = -\tfrac{1}{2}\sin 2x\,}$$

*(Facit listar inte detta delsvar separat.)*

### b)

$r^2 + 4r + 5 = 0 \Rightarrow r = -2 \pm i$. Allmän: $y = e^{-2x}(A\cos x + B\sin x)$.

$y(0) = A = 0$.
$y'(x) = e^{-2x}\bigl((B - 2A)\cos x - (A + 2B)\sin x\bigr)$, så $y'(0) = B - 2A = B = 1$.

$$\boxed{\,y = e^{-2x}\sin x\,}$$

Facit: $y = e^{-2x}\sin x$ ✓

## Method Notes

- **Värden vid $x = \pi/2$:** $\cos\pi = -1$, $\sin\pi = 0$, $\cos(\pi/2) = 0$, $\sin(\pi/2) = 1$ — ha dessa redo.
- **Derivatan av $e^{\alpha x}(A\cos\beta x + B\sin\beta x)$:** lättare att räkna med produktregeln direkt än att utveckla — låt sin/cos-koefficienterna stå kvar tills sista steget.
- **Vid IVP med komplexa rötter** är det vanligt att $A = 0$ eller $B = 0$ vid "snälla" begynnelsevärden — dubbelkolla algebran om du får ett rörigt uttryck.
