---
id: "mat-d-w16-11"
course: "mat-d"
title: "Triangelarea + jämndelning (Ö4.3 a, b)"
topic: "Areor i planet"
methods:
  - "Area mellan två kurvor"
  - "Ekvationslösning för jämndelning"
week: 16
source: "Blomqvist kap 4, övning 4.3"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.3.** Ett ändligt område i första kvadranten begränsas av kurvorna $y = x$ och $y = 2$ samt $y$-axeln.

- **a)** Beräkna, med integralräkning, arean av detta område.
- **b)** Linjen $x = c$, $0 < c < 2$, delar området i två delar. Bestäm talet $c$ så att linjen $x = c$ delar området i två delområden med lika stora areor.

## Solution

Området är triangeln med hörn $(0, 0)$, $(0, 2)$ och $(2, 2)$. För $0 \le x \le 2$ sträcker sig området vertikalt från $y = x$ (undre gräns) till $y = 2$ (övre gräns).

### a) Arean

$$A = \int_0^2 (2 - x)\,dx = \bigl[2x - \tfrac{x^2}{2}\bigr]_0^2 = 4 - 2 = \boxed{2}$$

### b) Jämndelning

Låt $A_L(c)$ vara arean av vänster del ($0 \le x \le c$):

$$A_L(c) = \int_0^c (2 - x)\,dx = 2c - \tfrac{c^2}{2}$$

Kräv $A_L(c) = 1$ (halva arean):

$$2c - \tfrac{c^2}{2} = 1 \;\Leftrightarrow\; c^2 - 4c + 2 = 0 \;\Leftrightarrow\; c = 2 \pm \sqrt{2}$$

Endast $c = 2 - \sqrt 2 \approx 0{,}586$ ligger i $(0, 2)$:

$$\boxed{c = 2 - \sqrt{2}}$$

**Facit:** a) 2 ae, b) $c = 2 - \sqrt 2$. Båda matchar.

## Method Notes

- **Steg 1 vid areaberäkning:** rita området och identifiera övre/undre gräns. Här är det ren geometri, integralen bekräftar svaret.
- **Jämndelning:** ställ upp arean som funktion av delningsparametern, sätt = halva totalarean, lös ekvation.
- **Andragradsekvationens två rötter:** välj den som ligger i definitionsområdet ($0 < c < 2$). Studenter glömmer ofta att bortse från den andra roten.
- **Tentrelevans:** Arean + parametersökning är ett vanligt mönster. Ofta ca 3–4p.
