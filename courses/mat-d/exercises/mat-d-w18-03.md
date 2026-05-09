---
id: "mat-d-w18-03"
course: "mat-d"
title: "Homogena 2:a ord. — komplexa rötter — Ö7.19 a, b, c"
topic: "Differentialekvationer"
methods:
  - "Karakteristisk ekvation"
  - "Komplexa rötter"
  - "Eulerformeln"
week: 18
source: "Blomqvist kap 7, Ö7.19 a–c (IMG_5204)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.19.** Lös följande homogena differentialekvationer.

- **a)** $y'' - 4y' + 5y = 0$
- **b)** $y'' + 9y = 0$
- **c)** $2y'' + 4y' + 12y = 0$

## Solution

### a) $y'' - 4y' + 5y = 0$

$r^2 - 4r + 5 = 0 \Rightarrow r = \dfrac{4 \pm \sqrt{16-20}}{2} = 2 \pm i$. Alltså $\alpha = 2,\ \beta = 1$.

$$\boxed{\,y = e^{2x}(A\cos x + B\sin x)\,}$$

Facit: $y = e^{2x}(A\cos x + B\sin x)$ ✓

### b) $y'' + 9y = 0$

$r^2 + 9 = 0 \Rightarrow r = \pm 3i$. Alltså $\alpha = 0,\ \beta = 3$.

$$\boxed{\,y = A\cos 3x + B\sin 3x\,}$$

Facit: $y = A\cos(3x) + B\sin(3x)$ ✓

### c) $2y'' + 4y' + 12y = 0 \Leftrightarrow y'' + 2y' + 6y = 0$

$r^2 + 2r + 6 = 0 \Rightarrow r = \dfrac{-2 \pm \sqrt{4-24}}{2} = -1 \pm i\sqrt{5}$.

$$\boxed{\,y = e^{-x}\bigl(A\cos\sqrt{5}\,x + B\sin\sqrt{5}\,x\bigr)\,}$$

Facit: $y = e^{-x}(A\cos(\sqrt{5}\,x) + B\sin(\sqrt{5}\,x))$ ✓

## Method Notes

- **Komplexa rötter $r = \alpha \pm i\beta$** ger allmän lösning $y = e^{\alpha x}(A\cos\beta x + B\sin\beta x)$. Det följer av att $e^{(\alpha + i\beta)x} = e^{\alpha x}(\cos\beta x + i\sin\beta x)$.
- **Förenkla först:** dela med ledande koefficient (som i c) för att slippa onödiga faktorer i karakteristiska ekvationen.
- **Vanlig fälla:** glömma att $\beta$ kan vara icke-heltal — t.ex. $\sqrt{5}$ är helt OK som vinkelfrekvens.
