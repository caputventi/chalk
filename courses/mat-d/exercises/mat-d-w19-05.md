---
id: "mat-d-w19-05"
course: "mat-d"
title: "Inhomogena ODE — ansatsmetoden (Ö7.22 c, d)"
topic: "Differentialekvationer"
methods:
  - "Karakteristisk ekvation (homogen del)"
  - "Ansats för partikulärlösning"
  - "Modifierad ansats vid resonans (multiplicitet av rot 0)"
week: 19
source: "Blomqvist kap 7, övning 7.22 c-d (IMG_5205 verifierad)"
date: "2026-05-05"
type: "recommended"
status: "finalized"
verified_against_answer_key: "c: facit saknas (osäker); härlett direkt och verifierat. d: matchar facit"
---

## Problem

**Ö7.22.** Lös följande inhomogena differentialekvationer.

- c) $y'' + 2y' = x + 1$
- d) $4y'' + 4y' + 5y = x^2 + 2x - 4$

## Solution

### c) $y'' + 2y' = x + 1$

**Homogen del.** Karakteristisk: $r^2 + 2r = 0$ → $r(r+2) = 0$ → $r = 0, -2$.
$$y_h = C_1 + C_2 e^{-2x}$$

**Partikulär.** Höger led är polynom grad 1. Eftersom $r=0$ är rot (multiplicitet 1) och konstant-delen redan ingår i $y_h$, måste ansatsen multipliceras med $x$:
$$y_p = x(Ax + B) = Ax^2 + Bx$$

Räkna ut: $y_p' = 2Ax + B$, $y_p'' = 2A$. Sätt in:
$$y_p'' + 2y_p' = 2A + 2(2Ax + B) = 4Ax + (2A + 2B)$$

Matcha mot $x + 1$:
- $4A = 1 \Rightarrow A = \tfrac{1}{4}$
- $2A + 2B = 1 \Rightarrow \tfrac{1}{2} + 2B = 1 \Rightarrow B = \tfrac{1}{4}$

$$\boxed{y = C_1 + C_2 e^{-2x} + \tfrac{1}{4}(x^2 + x)}$$

**Verifiering:** $y_p = (x^2+x)/4$, $y_p' = (2x+1)/4$, $y_p'' = 1/2$.
$y_p'' + 2y_p' = 1/2 + (2x+1)/2 = (2x+2)/2 = x+1$ ✓

**Facit-not:** answer-key-kap7.md anger Ö7.22 c som "(osäker)"; ovanstående härleds direkt och verifieras.

### d) $4y'' + 4y' + 5y = x^2 + 2x - 4$

**Homogen del.** Karakteristisk: $4r^2 + 4r + 5 = 0$ → $r = \dfrac{-4 \pm \sqrt{16 - 80}}{8} = \dfrac{-4 \pm 8i}{8} = -\tfrac{1}{2} \pm i$.
$$y_h = e^{-x/2}\bigl(A\cos x + B\sin x\bigr)$$

**Partikulär.** Höger led är polynom grad 2; $r=0$ inte rot, så ansats $y_p = ax^2 + bx + c$.

$y_p' = 2ax + b$, $y_p'' = 2a$. Sätt in:
$$4(2a) + 4(2ax + b) + 5(ax^2 + bx + c) = 5ax^2 + (8a + 5b)x + (8a + 4b + 5c)$$

Matcha mot $x^2 + 2x - 4$:
- $5a = 1 \Rightarrow a = \tfrac{1}{5}$
- $8a + 5b = 2 \Rightarrow \tfrac{8}{5} + 5b = 2 \Rightarrow 5b = \tfrac{2}{5} \Rightarrow b = \tfrac{2}{25}$
- $8a + 4b + 5c = -4 \Rightarrow \tfrac{8}{5} + \tfrac{8}{25} + 5c = -4 \Rightarrow \tfrac{48}{25} + 5c = -4 \Rightarrow 5c = -\tfrac{148}{25} \Rightarrow c = -\tfrac{148}{125}$

$$\boxed{y = e^{-x/2}\bigl(A\cos x + B\sin x\bigr) + \tfrac{1}{5}x^2 + \tfrac{2}{25}x - \tfrac{148}{125}}$$

Facit: $y = e^{-x/2}(A\cos x + B\sin x) + (1/5)x^2 + (2/25)x - 148/125$ ✓

## Method Notes

- **Strategi:** $y = y_h + y_p$. Hitta $y_h$ via karakteristisk ekvation; gissa $y_p$ baserat på höger leds form.
- **Polynom-ansats grad $n$:** $y_p = a_n x^n + \dots + a_0$. Antal okända = $n+1$, antal villkor = $n+1$.
- **Resonans-regeln:** om $r=0$ är rot med multiplicitet $k$, multiplicera ansatsen med $x^k$. I Ö7.22 c: $r=0$ enkel rot → ansats $\times x$.
- **Komplexa rötter $\alpha \pm \beta i$:** $y_h = e^{\alpha x}(A\cos\beta x + B\sin\beta x)$.
- **Tentrelevans:** inhomogen 2:a ord. ger 4-5p, ofta i kombination med begynnelsevillkor.
