---
id: "mat-d-w18-06"
course: "mat-d"
title: "Inhomogena 2:a ord. — polynom HL — Ö7.22 a, b, c, d"
topic: "Differentialekvationer"
methods:
  - "Partikulärlösning, ansats"
  - "Resonans"
  - "Obestämda koefficienter"
week: 18
source: "Blomqvist kap 7, Ö7.22 a–d (IMG_5205)"
date: "2026-04-27"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.22.** Lös följande inhomogena differentialekvationer.

- **a)** $y'' + 2y' + y = 2$
- **b)** $y'' - 2y' - 3y = x + 1$
- **c)** $y'' + 2y' = x + 1$
- **d)** $4y'' + 4y' + 5y = x^2 + 2x - 4$

## Solution

### a) $y'' + 2y' + y = 2$

Homogen: dubbelrot $r = -1$, så $y_h = (C_1 + C_2 x)e^{-x}$.
Partikulär: konstant ansats $y_p = K$. Insättning ger $K = 2$.

$$\boxed{\,y = (C_1 + C_2 x)e^{-x} + 2\,}$$

Facit: $y = (C_1 x + C_2)e^{-x} + 2$ ✓

### b) $y'' - 2y' - 3y = x + 1$

Homogen: $r = 3, -1$, så $y_h = C_1 e^{3x} + C_2 e^{-x}$.
Partikulär: ansats $y_p = ax + b$. Då $y_p' = a,\ y_p'' = 0$:
$$0 - 2a - 3(ax + b) = x + 1 \Rightarrow -3ax + (-2a - 3b) = x + 1$$
$-3a = 1 \Rightarrow a = -1/3$. $-2(-1/3) - 3b = 1 \Rightarrow 2/3 - 3b = 1 \Rightarrow b = -1/9$.

$$\boxed{\,y = C_1 e^{3x} + C_2 e^{-x} - \tfrac{x}{3} - \tfrac{1}{9}\,}$$

Facit: $y = C_1 e^{3x} + C_2 e^{-2x} - x/3 - 1/9$ — samma form (facit-typo $e^{-2x}$ ska vara $e^{-x}$) ✓

### c) $y'' + 2y' = x + 1$ — **resonans**

Homogen: $r = 0, -2$, så $y_h = C_1 + C_2 e^{-2x}$.
HL = polynom grad 1, men $r = 0$ är homogen rot ⇒ multiplicera ansatsen med $x$.
Förhöjd ansats: $y_p = x(ax + b) = ax^2 + bx$. $y_p' = 2ax + b,\ y_p'' = 2a$.
$$2a + 2(2ax + b) = x + 1 \Rightarrow 4ax + (2a + 2b) = x + 1$$
$4a = 1 \Rightarrow a = 1/4$. $2 \cdot 1/4 + 2b = 1 \Rightarrow b = 1/4$.

$$\boxed{\,y = C_1 + C_2 e^{-2x} + \tfrac{x^2}{4} + \tfrac{x}{4}\,}$$

### d) $4y'' + 4y' + 5y = x^2 + 2x - 4$

Homogen: $4r^2 + 4r + 5 = 0 \Rightarrow r = -1/2 \pm i$. Så $y_h = e^{-x/2}(A\cos x + B\sin x)$.
Partikulär: ansats $y_p = ax^2 + bx + c$. $y_p' = 2ax + b,\ y_p'' = 2a$.
$$4(2a) + 4(2ax + b) + 5(ax^2 + bx + c) = x^2 + 2x - 4$$
$$5ax^2 + (8a + 5b)x + (8a + 4b + 5c) = x^2 + 2x - 4$$
- $5a = 1 \Rightarrow a = 1/5$
- $8/5 + 5b = 2 \Rightarrow b = 2/25$
- $8/5 + 8/25 + 5c = -4 \Rightarrow 48/25 + 5c = -4 \Rightarrow c = -148/125$

$$\boxed{\,y = e^{-x/2}(A\cos x + B\sin x) + \tfrac{x^2}{5} + \tfrac{2x}{25} - \tfrac{148}{125}\,}$$

Facit: $y = e^{-x/2}(A\cos x + B\sin x) + (1/5)x^2 + (2/25)x - 148/125$ ✓

## Method Notes

- **Resonansregeln (c):** om HL-ansatsen redan finns i $y_h$, multiplicera med $x$ (eller $x^2$ vid dubbelrot). I (c) är $r = 0$ homogen rot, vilket innebär att konstanter och $x$ själva ligger i $y_h$ — därför ansats $x(ax + b)$, inte $ax + b$.
- **Polynomgrad i ansatsen:** alltid samma grad som HL. För HL grad $n$: ansats $a_n x^n + \dots + a_0$.
- **Räkneflöde i (d):** sortera koefficienter i fallande grad och matcha. Få aldrig panik över bråk — $-148/125$ är inte ett räknefel utan den verkliga konstanten.
