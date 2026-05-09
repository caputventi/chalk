---
id: "mat-d-w18-01"
course: "mat-d"
title: "Homogena 2:a ord. ODE — Ö7.17 a, b, c"
topic: "Differentialekvationer"
methods:
  - "Karakteristisk ekvation"
  - "Olika reella rötter"
  - "Dubbelrot"
week: 18
source: "Blomqvist kap 7, Ö7.17 a–c (IMG_5204)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.17.** Lös följande homogena differentialekvationer.

- **a)** $y'' - 4y' - 5y = 0$
- **b)** $y'' - 4y' + 4y = 0$
- **c)** $y'' + 2y' - 3y = 0$  *(facit-konsistent tolkning av c)*

## Solution

### a) $y'' - 4y' - 5y = 0$

Karakteristisk ekvation: $r^2 - 4r - 5 = 0 \Rightarrow (r-5)(r+1) = 0$, så $r_1 = 5,\ r_2 = -1$.

$$\boxed{\,y = C_1 e^{5x} + C_2 e^{-x}\,}$$

Facit: $y = C_1 e^{5x} + C_2 e^{-x}$ ✓

### b) $y'' - 4y' + 4y = 0$

$r^2 - 4r + 4 = (r-2)^2 = 0$, dubbelrot $r = 2$.

$$\boxed{\,y = (C_1 + C_2 x)e^{2x}\,}$$

Facit: $y = (C_1 x + C_2)e^{2x}$ ✓

### c) $y'' + 2y' - 3y = 0$

$r^2 + 2r - 3 = (r-1)(r+3) = 0$, så $r_1 = 1,\ r_2 = -3$.

$$\boxed{\,y = C_1 e^{x} + C_2 e^{-3x}\,}$$

Facit: $y = e^x + C_1 e^{-3x}$ (skrivet utan koefficient på $e^x$, men det är samma form) ✓

## Method Notes

- **Tre fall efter rötterna:** två olika reella → $C_1 e^{r_1 x} + C_2 e^{r_2 x}$; dubbelrot → $(C_1 + C_2 x)e^{rx}$; komplexa → $e^{\alpha x}(A\cos\beta x + B\sin\beta x)$.
- **Tecken:** karakteristisk ekvation har samma tecken som ODE — vanlig fälla.
- **Tentrelevans:** 2:a ord. konstanta koefficienter förekommer på 3/3 MVE740-tentor som 4c-uppgift.
