---
id: "mat-d-w16-17"
course: "mat-d"
title: "Gabriels horn — A(z) och V(z) (Ö4.14)"
topic: "Rotationsvolymer"
methods:
  - "Area och rotationsvolym (skivmetoden)"
  - "Gränsvärden av integraler"
week: 16
source: "Blomqvist kap 4, övning 4.14"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.14.** Låt $A(z)$ vara arean av det område som begränsas av kurvan $y = 1/x$, positiva $x$-axeln, samt linjerna $x = 1$ och $x = z$, $z > 1$. $V(z)$ är volymen av den kropp som alstras då området roterar kring $x$-axeln.

- **a)** Bestäm $A(z)$ och $V(z)$.
- **b)** Beräkna det/de av gränsvärdena $\lim_{z\to\infty} A(z)$ och $\lim_{z\to\infty} V(z)$ som existerar.

## Solution

### a) Arean och volymen

$$A(z) = \int_1^z \tfrac{1}{x}\,dx = \ln z$$

$$V(z) = \pi \int_1^z \tfrac{1}{x^2}\,dx = \pi\bigl[-\tfrac{1}{x}\bigr]_1^z = \pi\bigl(1 - \tfrac{1}{z}\bigr)$$

### b) Gränsvärden

$$\lim_{z\to\infty} A(z) = \lim_{z\to\infty} \ln z = +\infty \;\;\Rightarrow\;\; \text{existerar ej}$$

$$\lim_{z\to\infty} V(z) = \lim_{z\to\infty} \pi\bigl(1 - \tfrac{1}{z}\bigr) = \pi$$

**Gabriels horn:** oändlig area, ändlig volym.

## Method Notes

- **Klassiskt paradoxproblem:** Området under $y = 1/x$ från 1 till $\infty$ har oändlig area, men kroppen som bildas vid rotation har volym $\pi$.
- **Varför?** $\int 1/x$ växer som $\ln z$ (obegränsat). $\int 1/x^2$ konvergerar eftersom $1/x^2$ avtar snabbare.
- **Ser ofta på tenta:** Studenter förväntas förstå skillnaden mellan konvergent och divergent generaliserad integral.
- **Tentrelevans:** Intuitivt överraskande exempel, ofta 4–5p värt.
