---
id: "mat-d-w16-12"
course: "mat-d"
title: "Jämna/udda funktioner på symmetriskt intervall (Ö4.5)"
topic: "Areor i planet"
methods:
  - "Symmetriegenskaper för integraler"
  - "Jämna/udda funktioner"
week: 16
source: "Blomqvist kap 4, övning 4.5"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.5.** Beräkna, med hjälp av egenskaperna hos jämna och udda funktioner,

$$\int_{-1}^{1} (a + bx + cx^2 + dx^3 + px^4 + qx^5)\,dx$$

## Solution

På ett symmetriskt intervall $[-L, L]$ gäller:

$$\int_{-L}^{L} f(x)\,dx = \begin{cases} 2\int_0^L f(x)\,dx, & f \text{ jämn} \\ 0, & f \text{ udda}\end{cases}$$

Termerna $bx$, $dx^3$, $qx^5$ är **udda** (bidrar 0). Termerna $a$, $cx^2$, $px^4$ är **jämna** (bidrar dubbelt upp från 0 till 1).

$$\int_{-1}^{1} a\,dx = 2a, \quad \int_{-1}^{1} cx^2\,dx = 2 \cdot \tfrac{1}{3} c = \tfrac{2c}{3}, \quad \int_{-1}^{1} px^4\,dx = 2 \cdot \tfrac{1}{5} p = \tfrac{2p}{5}$$

$$\boxed{\int_{-1}^{1} (a + bx + cx^2 + dx^3 + px^4 + qx^5)\,dx = 2a + \tfrac{2c}{3} + \tfrac{2p}{5}}$$

## Method Notes

- **Symmetriregel:** Känn igen $[-L, L]$ direkt. Udda potenser ($x, x^3, x^5, \ldots$) försvinner, jämna potenser ($1, x^2, x^4, \ldots$) fördubblas.
- **Poängbesparing på tenta:** Skriver man ut alla primitiva funktioner tar det tid och man riskerar räknefel. Symmetri ger svaret på en rad per term.
- **Tentrelevans:** Dyker upp som 2p-uppgift eller inbakad i ett areaproblem. Lär sig regeln så väl att den används automatiskt.
