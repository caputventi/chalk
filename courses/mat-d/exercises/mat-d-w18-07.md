---
id: "mat-d-w18-07"
course: "mat-d"
title: "Inhomogena 2:a ord. — trigonometriskt HL — Ö7.23 a, b, c, d"
topic: "Differentialekvationer"
methods:
  - "Partikulärlösning, trigonometrisk ansats"
  - "Superposition"
  - "Begynnelsevärdesproblem"
week: 18
source: "Blomqvist kap 7, Ö7.23 a–d (IMG_5205)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.23.** Lös följande inhomogena differentialekvationer.

- **a)** $y'' + 6y' + 5y = 17\sin(3x)$
- **b)** $y'' - 3y' = 2\cos x - 5\sin x$
- **c)** $y'' + 4y = \sin x,\ \ y(\pi/2) = 0,\ y'(\pi/2) = 1$
- **d)** $y'' + 2y' + y = x - 1 + \sin(2x)$

## Solution

### a) $y'' + 6y' + 5y = 17\sin 3x$

$y_h = C_1 e^{-x} + C_2 e^{-5x}$. Ansats $y_p = a\cos 3x + b\sin 3x$. Räknar $y_p'' + 6y_p' + 5y_p$:
$$(-9a + 18b + 5a)\cos 3x + (-9b - 18a + 5b)\sin 3x = (-4a + 18b)\cos 3x + (-18a - 4b)\sin 3x$$
Sätt lika med $17\sin 3x$:
- $-4a + 18b = 0 \Rightarrow a = 9b/2$
- $-18a - 4b = 17 \Rightarrow -81b - 4b = 17 \Rightarrow b = -1/5$, alltså $a = -9/10$.

$$\boxed{\,y = C_1 e^{-x} + C_2 e^{-5x} - \tfrac{9}{10}\cos 3x - \tfrac{1}{5}\sin 3x\,}$$

Facit ✓

### b) $y'' - 3y' = 2\cos x - 5\sin x$

$y_h = C_1 + C_2 e^{3x}$. Ansats $y_p = a\cos x + b\sin x$:
$$y_p'' - 3y_p' = (-a - 3b)\cos x + (-b + 3a)\sin x = 2\cos x - 5\sin x$$
- $-a - 3b = 2$
- $3a - b = -5$ → $b = 3a + 5$

Insättning: $-a - 3(3a + 5) = 2 \Rightarrow -10a = 17 \Rightarrow a = -17/10$, $b = -1/10$.

$$\boxed{\,y = C_1 + C_2 e^{3x} - \tfrac{17}{10}\cos x - \tfrac{1}{10}\sin x\,}$$

Facit ✓

### c) $y'' + 4y = \sin x,\ y(\pi/2) = 0,\ y'(\pi/2) = 1$

$y_h = A\cos 2x + B\sin 2x$. Ansats $y_p = a\cos x + b\sin x$ (frekvensen är 1, inte 2 → ingen resonans):
$$y_p'' + 4y_p = 3a\cos x + 3b\sin x = \sin x \Rightarrow a = 0,\ b = 1/3$$
Allmän: $y = A\cos 2x + B\sin 2x + \tfrac{1}{3}\sin x$.

$y(\pi/2) = A(-1) + B \cdot 0 + \tfrac{1}{3}\cdot 1 = -A + 1/3 = 0 \Rightarrow A = 1/3$.
$y'(x) = -2A\sin 2x + 2B\cos 2x + \tfrac{1}{3}\cos x$. Vid $\pi/2$: $0 - 2B + 0 = 1 \Rightarrow B = -1/2$.

$$\boxed{\,y = \tfrac{1}{3}\cos 2x - \tfrac{1}{2}\sin 2x + \tfrac{1}{3}\sin x\,}$$

Facit ✓

### d) $y'' + 2y' + y = x - 1 + \sin 2x$ — **superposition**

$y_h = (C_1 + C_2 x)e^{-x}$.
- **Del 1**, HL = $x - 1$: ansats $y_{p,1} = ax + b$. $2a + ax + b = x - 1 \Rightarrow a = 1, b = -3$. $y_{p,1} = x - 3$.
- **Del 2**, HL = $\sin 2x$: ansats $y_{p,2} = c\cos 2x + d\sin 2x$:
  $$y_{p,2}'' + 2y_{p,2}' + y_{p,2} = (-3c + 4d)\cos 2x + (-4c - 3d)\sin 2x = \sin 2x$$
  $-3c + 4d = 0$ och $-4c - 3d = 1$ → $c = 4d/3$, sätt in: $-16d/3 - 3d = 1 \Rightarrow -25d/3 = 1 \Rightarrow d = -3/25$, $c = -4/25$.

$$\boxed{\,y = (C_1 + C_2 x)e^{-x} + x - 3 - \tfrac{4}{25}\cos 2x - \tfrac{3}{25}\sin 2x\,}$$

Facit ✓

## Method Notes

- **Trigonometrisk ansats:** även om HL bara innehåller $\sin$, ta med både $\cos$ och $\sin$ i ansatsen — de blandas via derivering.
- **Resonans-check:** är frekvensen i HL samma som någon imaginärdel av homogena rötter? Om ja, multiplicera ansatsen med $x$ (eller $x^2$). Här är ingen del resonant.
- **Superposition (d):** lös en del i taget, addera. Fungerar tack vare linjäritet.
- **Tentmönster:** Ö7.23-typ förekommer som uppgift 4c på MVE740-tentor (2025-06-04 hade $y'' - 4y' + 3y = 10\sin x$ — exakt samma teknik).
