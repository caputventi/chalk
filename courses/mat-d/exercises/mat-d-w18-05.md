---
id: "mat-d-w18-05"
course: "mat-d"
title: "Högre ordningens homogena ODE — Ö7.21 a, b"
topic: "Differentialekvationer"
methods:
  - "Karakteristisk ekvation av högre grad"
  - "Faktorisering"
  - "Rötter med multiplicitet"
week: 18
source: "Blomqvist kap 7, Ö7.21 a, b (IMG_5204)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.21.** Lös följande homogena differentialekvationer av högre ordning.

- **a)** $2y''' + 8y'' = 0$
- **b)** $y''' + y' = 0$

## Solution

### a) $2y''' + 8y'' = 0 \Leftrightarrow y''' + 4y'' = 0$

Karakteristisk ekvation: $r^3 + 4r^2 = r^2(r+4) = 0$, så $r = 0$ (dubbelrot) och $r = -4$.

För dubbelrot $r = 0$: bidrar $C_1 \cdot 1 + C_2 \cdot x = C_1 + C_2 x$.
För enkel rot $r = -4$: bidrar $C_3 e^{-4x}$.

$$\boxed{\,y = C_1 + C_2 x + C_3 e^{-4x}\,}$$

Facit: $y = C_1 x + C_2 + C e^{-4x}$ — samma form ✓

### b) $y''' + y' = 0$

$r^3 + r = r(r^2 + 1) = 0$, så $r = 0$ och $r = \pm i$.

$$\boxed{\,y = C_1 + C_2 \cos x + C_3 \sin x\,}$$

*(Facit-posten Ö7.21 b var flaggad osäker i transkriptionen; min lösning följer den transkriberade ekvationen.)*

## Method Notes

- **Faktoriseringsknep:** för $r^3 + 4r^2$, bryt ut $r^2$. För $r^3 + r$, bryt ut $r$. Nästa faktor blir 2:a-grads och löses som vanligt.
- **Multiplicitet $m$ av rot $r$:** ger lösningar $e^{rx}, x e^{rx}, x^2 e^{rx}, \dots, x^{m-1} e^{rx}$. Antalet linjärt oberoende lösningar ska alltid vara lika med ODE:ns ordning.
- **Snabb sanity-check:** räkna konstanter — för 3:e ordningen ska det finnas 3 godtyckliga konstanter i den allmänna lösningen.
