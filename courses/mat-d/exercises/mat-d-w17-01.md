---
id: "mat-d-w17-01"
course: "mat-d"
title: "Rotationsvolym av $y = 1/(x+2)$ kring x- och y-axeln (Ö4.16)"
topic: "Rotationsvolymer"
methods:
  - "Skivmetoden (rotation kring x-axeln)"
  - "Skalmetoden (rotation kring y-axeln)"
  - "Pappus sats (kontroll)"
week: 17
source: "Blomqvist kap 4, övning 4.16 (problemtext IMG_5076, facit IMG_5030)"
date: "2026-04-20"
type: "demo"
session: "RÖ 7 (Wed Apr 23)"
status: "finalized"
verified_against_answer_key: "partial — V_x matchar, V_y avviker med π/3 från facit, se noteringar"
---

## Problem

**Ö4.16.** Ett område begränsas av kurvan $y = \dfrac{1}{x+2}$, positiva x-axeln, positiva y-axeln och linjen $x = 1$. Beräkna volymerna av de kroppar som alstras då området roterar kring

- **a)** x-axeln
- **b)** y-axeln.

## Solution

### a) Rotation kring x-axeln — skivmetoden

$$V_x = \pi\int_0^1 \left(\frac{1}{x+2}\right)^2 dx = \pi\int_0^1 (x+2)^{-2}\,dx$$

Primitiv $F(x) = -(x+2)^{-1}$:

$$V_x = \pi\left[-\frac{1}{x+2}\right]_0^1 = \pi\left(-\frac{1}{3} + \frac{1}{2}\right) = \boxed{\dfrac{\pi}{6}\text{ ve}}$$

Stämmer med facit.

### b) Rotation kring y-axeln — skalmetoden

$$V_y = 2\pi\int_0^1 x\cdot \frac{1}{x+2}\,dx$$

Skriv om integranden: $\dfrac{x}{x+2} = \dfrac{(x+2)-2}{x+2} = 1 - \dfrac{2}{x+2}$.

$$\int_0^1 \left(1 - \frac{2}{x+2}\right)dx = [x - 2\ln(x+2)]_0^1 = (1 - 2\ln 3) - (-2\ln 2) = 1 - 2\ln(3/2)$$

$$V_y = 2\pi(1 - 2\ln(3/2)) = \boxed{\pi(2 + 4\ln(2/3))\text{ ve}}$$

Numeriskt: $\approx 1{,}19$.

### Kontroll via skivmetoden kring y-axeln

Splittra i två zonyttor vid $y = 1/3$ (där kurvan möter $x = 1$):

- $y \in [0, 1/3]$: $x$-radien är 1 (begränsad av $x = 1$).
- $y \in [1/3, 1/2]$: $x$-radien är $1/y - 2$ (begränsad av kurvan).

$$V_y = \pi\int_0^{1/3} 1\,dy + \pi\int_{1/3}^{1/2}\left(\frac{1}{y} - 2\right)^2 dy$$

Första delen: $\pi/3$. Andra delen: expandera $(1/y - 2)^2 = 1/y^2 - 4/y + 4$, primitiv $-1/y - 4\ln y + 4y$, differens $5/3 - 4\ln(3/2) = 5/3 + 4\ln(2/3)$.

Total: $\pi/3 + \pi(5/3 + 4\ln(2/3)) = \pi(2 + 4\ln(2/3))$ ✓

## Konflikt med facit

- Mitt svar: $V_y = \pi(2 + 4\ln(2/3)) \approx 1{,}19$
- Facit (IMG_5030): $V_y = \pi(5/3 + 4\ln(2/3)) \approx 0{,}14$
- Skillnad: exakt $\pi/3$ — motsvarar "del 1" i skivmetoden (disken $y \in [0, 1/3]$).

Facit verkar ha tappat bort cylinderdelen under $y = 1/3$. Alternativt är problemet formulerat med en annan region (t.ex. endast området ovanför $y = 1/3$). **Verifiera mot bokens figur innan lektionen.**

## Method Notes

- **a) Standardsskivmetod.** $(x+2)^{-2}$ integreras till $-(x+2)^{-1}$.
- **b) Tre tekniker i en uppgift:**
  1. Skalmetod: direktintegration efter omskrivning $x/(x+2) = 1 - 2/(x+2)$.
  2. Skivmetod kring y-axeln: splittra vid brytpunkten $y = 1/3$ där vertikal linje $x = 1$ tar över som radiebegränsning.
  3. Pappus som sanity-check: $V = 2\pi\bar{x}A$ med $A = \ln(3/2)$ och $\bar{x} = (1 - 2\ln(3/2))/\ln(3/2) \approx 0{,}47$.
- **Geometrisk insikt:** kurvan möter $x = 1$ vid $y = 1/3$. Detta skapar en "hylla" där skivmetoden byter karaktär.
- **Tentrelevans:** 4p "volymer och areor". Två-axlig rotation är en klassisk dubbel-uppgift.
- **Fallgrop för studenterna:** glömma splittringen i skivmetoden (inte inse att $x = 1$-linjen begränsar nedtill). Skalmetoden är säkrare här.
