---
id: "mat-d-w16-18"
course: "mat-d"
title: "Rotationsellipsoidens volym (Ö4.15)"
topic: "Rotationsvolymer"
methods:
  - "Rotationsvolym (skivmetoden)"
  - "Implicita kurvor"
week: 16
source: "Blomqvist kap 4, övning 4.15"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.15.**

- **a)** Lös ut $y$ ur ekvationen för ellipsen $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ ($a, b > 0$).
- **b)** Då området som begränsas av kurvan $y = \dfrac{b}{a}\sqrt{a^2 - x^2}$ och $x$-axeln roterar kring $x$-axeln bildas en rotationsellipsoid. Beräkna dess volym.

## Solution

### a)

$$\frac{y^2}{b^2} = 1 - \frac{x^2}{a^2} \Rightarrow y^2 = b^2 \cdot \frac{a^2 - x^2}{a^2} \Rightarrow y = \pm\tfrac{b}{a}\sqrt{a^2 - x^2}$$

Övre halvan: $y = \tfrac{b}{a}\sqrt{a^2 - x^2}$.

### b)

Skivmetoden kring $x$-axeln, $-a \le x \le a$:

$$V = \pi \int_{-a}^{a} \left(\tfrac{b}{a}\sqrt{a^2 - x^2}\right)^2 dx = \pi \cdot \frac{b^2}{a^2} \int_{-a}^{a} (a^2 - x^2)\,dx$$

Integranden är jämn, så $\int_{-a}^{a} = 2\int_0^a$:

$$\int_0^a (a^2 - x^2)\,dx = a^3 - \tfrac{a^3}{3} = \tfrac{2a^3}{3}$$

$$V = \pi \cdot \frac{b^2}{a^2} \cdot 2 \cdot \tfrac{2a^3}{3} = \boxed{\tfrac{4\pi}{3} a b^2}$$

## Method Notes

- **Specialfall:** Om $a = b$ får vi $V = \tfrac{4\pi}{3}a^3$ — sfärens volym. Bra sanity check.
- **Symmetri:** $(a^2 - x^2)$ är jämn, så vi kan dubbla från $0$ till $a$.
- **Tentrelevans:** Ellipsoid-volymen är klassisk — kan dyka upp som 4p-uppgift med härledning.
