---
id: "mat-d-w16-14"
course: "mat-d"
title: "Area mellan parabel och linje (Ö4.9 c, d)"
topic: "Areor i planet"
methods:
  - "Area mellan två kurvor"
  - "Flera delintervaller — teckenbyte i differensen"
week: 16
source: "Blomqvist kap 4, övning 4.9"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.9.** Beräkna arean av de ändliga områden som begränsas av parabeln $y = x^2$ och kurvorna

- **c)** $y = 2x + 3$
- **d)** $y = 2x + 3$, $x = -3$ och $x = 6$

## Solution

### c) Parabel och linje

Skärningspunkter: $x^2 = 2x + 3 \Rightarrow x^2 - 2x - 3 = 0 \Rightarrow (x - 3)(x + 1) = 0 \Rightarrow x = -1, 3$. Testa $x = 0$: $0 < 3$, så linjen ligger över.

$$A = \int_{-1}^{3} (2x + 3 - x^2)\,dx = \bigl[x^2 + 3x - \tfrac{x^3}{3}\bigr]_{-1}^{3} = 9 - \bigl(-\tfrac{5}{3}\bigr) = \boxed{\tfrac{32}{3}}$$

### d) Samma kurvor plus $x = -3$ och $x = 6$

Här bildas tre delområden, eftersom parabel och linje byter plats utanför $[-1, 3]$:

- $[-3, -1]$: parabel ovan ($x^2 > 2x + 3$)
- $[-1, 3]$: linje ovan
- $[3, 6]$: parabel ovan igen

$$A_1 = \int_{-3}^{-1} (x^2 - 2x - 3)\,dx = \bigl[\tfrac{x^3}{3} - x^2 - 3x\bigr]_{-3}^{-1} = \tfrac{5}{3} - (-9) = \tfrac{32}{3}$$

$$A_2 = \int_{-1}^{3} (2x + 3 - x^2)\,dx = \tfrac{32}{3} \quad \text{(från c)}$$

$$A_3 = \int_{3}^{6} (x^2 - 2x - 3)\,dx = \bigl[\tfrac{x^3}{3} - x^2 - 3x\bigr]_{3}^{6} = 18 - (-9) = 27$$

$$A = A_1 + A_2 + A_3 = \tfrac{32}{3} + \tfrac{32}{3} + 27 = \tfrac{64 + 81}{3} = \boxed{\tfrac{145}{3}}$$

## Method Notes

- **Dela upp:** Om differensen $f - g$ byter tecken på intervallet måste du dela. Integrera absolutvärdet, aldrig rakt av.
- **Systematik:** Testpunkt inom varje delintervall för att avgöra tecken.
- **Kontrollräkning:** $A_1 = 32/3$ hade varit verklig area för ett "symmetriskt motstycke" till c) — bra sanity check.
- **Tentrelevans:** d)-varianten med extra gränser är en typisk överraskning på tentan. Uppgiften testar om studenten kommer ihåg att dela in integralen.
