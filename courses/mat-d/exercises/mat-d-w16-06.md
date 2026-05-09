---
id: "mat-d-w16-06"
course: "mat-d"
title: "Area mellan kurvor — parabel mot räta linjer (Ö4.9 a, b)"
topic: "Areor i planet"
methods:
  - "Area mellan två kurvor"
  - "Symmetri (jämna funktioner)"
  - "Skärningspunkter"
week: 16
source: "Blomqvist kap 4, övning 4.9 a, b"
date: "2026-04-17"
type: "demo"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.9.** Beräkna arean av de ändliga områden som begränsas av parabeln $y = x^2$ och kurvorna

- **a)** $y = 4$
- **b)** $y = |x|$

## Solution

### a) Mellan $y = x^2$ och $y = 4$

**Skärningspunkter:** $x^2 = 4 \Rightarrow x = \pm 2$.

På $[-2, 2]$ ligger linjen $y = 4$ ovanför parabeln $y = x^2$. Arean:

$$A = \int_{-2}^{2} (4 - x^2)\,dx$$

Integranden är jämn, så

$$A = 2\int_0^2 (4 - x^2)\,dx = 2\left[4x - \frac{x^3}{3}\right]_0^2 = 2\left(8 - \frac{8}{3}\right) = 2 \cdot \frac{16}{3} = \boxed{\frac{32}{3}}$$

### b) Mellan $y = x^2$ och $y = |x|$

**Skärningspunkter:** $x^2 = |x| \Rightarrow |x|(|x| - 1) = 0 \Rightarrow x = 0, \pm 1$.

På $[-1, 1]$ ligger $y = |x|$ ovanför $y = x^2$ (testa $x = 1/2$: $|x| = 1/2$, $x^2 = 1/4$). Arean:

$$A = \int_{-1}^{1} (|x| - x^2)\,dx$$

Båda funktionerna är jämna, så

$$A = 2\int_0^1 (x - x^2)\,dx = 2\left[\frac{x^2}{2} - \frac{x^3}{3}\right]_0^1 = 2\left(\frac{1}{2} - \frac{1}{3}\right) = 2 \cdot \frac{1}{6} = \boxed{\frac{1}{3}}$$

**Facit:** a) 32/3, b) 1/3. Båda matchar.

## Method Notes

- **Standardrecept för "area mellan två kurvor $f$ och $g$":**
  1. Hitta skärningspunkterna ($f = g$).
  2. Avgör vilken som är "över" på det aktuella intervallet (testa en punkt).
  3. Integrera $|\text{över} - \text{under}|$ över intervallet.
- **Symmetri:** Om båda kurvorna är jämna i $x$ och området är symmetriskt kring $y$-axeln, integrera bara från 0 till positiva skärningspunkten och multiplicera med 2. Sparar tid och minskar teckenfel.
- **Absolutbelopp i b):** $|x|$ är jämn men inte deriverbar i origo. När du integrerar måste du dela vid 0, eller utnyttja symmetri som ovan. Båda metoderna fungerar.
- **Vanligt fel på a):** Att integrera $x^2 - 4$ i stället för $4 - x^2$ ger fel tecken ($-32/3$). Areor är alltid positiva — alltid "övre minus undre".
- **Tentrelevans:** "Area och volym av rotation" är 4p (10%). Area mellan kurvor är förstapasset i det blocket.
- **Pedagogisk poäng:** Eleverna missar ofta att $|x|$-skärningen sker i $\pm 1$, inte $\pm 2$. Tryck på att man måste lösa $x^2 = |x|$ ordentligt, inte gissa.
