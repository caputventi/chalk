---
id: "mat-d-w16-15"
course: "mat-d"
title: "Volym och area, parametersökning (Ö4.12)"
topic: "Rotationsvolymer"
methods:
  - "Rotationsvolym (skivmetoden)"
  - "Parametersökning"
week: 16
source: "Blomqvist kap 4, övning 4.12"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.12.** Ett område med arean $A$ begränsas av kurvan $y = x^3$, positiva $x$-axeln och linjen $x = a$, $a > 0$. Då området roterar kring $x$-axeln bildas en rotationskropp med volymen $V$. Bestäm talet $a$ så att $V = 2A$.

## Solution

$$A = \int_0^a x^3\,dx = \tfrac{a^4}{4}$$

$$V = \pi \int_0^a (x^3)^2\,dx = \pi \int_0^a x^6\,dx = \tfrac{\pi a^7}{7}$$

Kräv $V = 2A$:

$$\tfrac{\pi a^7}{7} = 2 \cdot \tfrac{a^4}{4} = \tfrac{a^4}{2} \;\Leftrightarrow\; a^3 = \tfrac{7}{2\pi} \;\Leftrightarrow\; \boxed{a = \sqrt[3]{\tfrac{7}{2\pi}}}$$

## Method Notes

- **Skivmetoden:** $V = \pi \int_a^b [f(x)]^2\,dx$ när området under $y = f(x)$ roterar kring $x$-axeln.
- **Dimensionellt sanity check:** $A$ har enhet ae, $V$ har enhet ve — de kan inte vara "lika" i strikt mening; $V = 2A$ läses som "siffran för V är dubbelt siffran för A".
- **Parametersökning:** Sätt upp båda uttrycken som funktioner av $a$, ställ upp ekvation, lös.
- **Tentrelevans:** Standardkombination — rotationsvolym + ekvationslösning. 3–4p.
