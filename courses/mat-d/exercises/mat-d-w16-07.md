---
id: "mat-d-w16-07"
course: "mat-d"
title: "Partialintegration (Ö3.7 a, b)"
topic: "Integrationstekniker"
methods:
  - "Partiell integration"
week: 16
source: "Blomqvist kap 3, övning 3.7"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö3.7.** Beräkna med hjälp av partiell integration.

- **a)** $\displaystyle\int_1^e \ln x\,dx$
- **b)** $\displaystyle\int_0^{\pi/2} x\sin x\,dx$

## Solution

### a) $\displaystyle\int_1^e \ln x\,dx$

Tricket: $\ln x$ har ingen uppenbar primitiv. Sätt $u = \ln x$ och $dv = dx$:

- $u = \ln x \Rightarrow du = \dfrac{dx}{x}$
- $dv = dx \Rightarrow v = x$

$$\int_1^e \ln x\,dx = \bigl[x\ln x\bigr]_1^e - \int_1^e x \cdot \frac{1}{x}\,dx = (e - 0) - \int_1^e dx = e - (e - 1) = \boxed{1}$$

### b) $\displaystyle\int_0^{\pi/2} x\sin x\,dx$

Sätt $u = x$ (för att försvinna när vi deriverar) och $dv = \sin x\,dx$:

- $u = x \Rightarrow du = dx$
- $dv = \sin x\,dx \Rightarrow v = -\cos x$

$$\int_0^{\pi/2} x\sin x\,dx = \bigl[-x\cos x\bigr]_0^{\pi/2} + \int_0^{\pi/2} \cos x\,dx = 0 + \bigl[\sin x\bigr]_0^{\pi/2} = \boxed{1}$$

**Facit:** a) 1, b) 1. Båda matchar.

## Method Notes

- **Partialintegration:** $\int u\,dv = uv - \int v\,du$.
- **Val av $u$ och $dv$ — LIATE-regel:** välj $u$ i den ordning **L**ogaritm, **I**nvers trig, **A**lgebraisk, **T**rig, **E**xponential. Det du väljer som $u$ ska bli enklare när du deriverar.
- **Ö3.7 a:** Bara en faktor ($\ln x$), men trick: betrakta $dx$ som den andra faktorn.
- **Ö3.7 b:** $x$ blir $1$ vid derivering, så integralen förenklas. Hade du valt $u = \sin x$ istället hade du fått en svårare integral.
- **Tentrelevans:** Partialintegration är ett av få obligatoriska recept för beräkningsdelen (3–4p per tenta). Kommer nästan alltid.
