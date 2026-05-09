---
id: "mat-d-w16-20"
course: "mat-d"
title: "Rotation av $y = \\sin x$ kring båda axlarna (Ö4.17)"
topic: "Rotationsvolymer"
methods:
  - "Rotationsvolym (skivmetoden)"
  - "Rotationsvolym (skalmetoden)"
  - "Partiell integration"
week: 16
source: "Blomqvist kap 4, övning 4.17"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.17.** Ett ändligt område begränsas av $x$-axeln och kurvan $y = \sin x$, $0 \le x \le \pi$. Beräkna volymerna av de kroppar som genereras då området roterar kring

- **a)** $x$-axeln
- **b)** $y$-axeln.

## Solution

### a) Rotation kring $x$-axeln (skivmetoden)

$$V_x = \pi \int_0^\pi \sin^2 x\,dx$$

Använd $\sin^2 x = \tfrac{1 - \cos 2x}{2}$:

$$V_x = \pi \int_0^\pi \tfrac{1 - \cos 2x}{2}\,dx = \tfrac{\pi}{2}\bigl[x - \tfrac{\sin 2x}{2}\bigr]_0^\pi = \tfrac{\pi}{2}\cdot \pi = \boxed{\tfrac{\pi^2}{2}}$$

### b) Rotation kring $y$-axeln (skalmetoden)

$$V_y = 2\pi \int_0^\pi x \sin x\,dx$$

Partiell integration: $u = x$, $du = dx$; $dv = \sin x\,dx$, $v = -\cos x$.

$$\int x \sin x\,dx = -x\cos x + \int \cos x\,dx = -x\cos x + \sin x$$

$$\int_0^\pi x \sin x\,dx = \bigl[-x\cos x + \sin x\bigr]_0^\pi = (\pi + 0) - (0 + 0) = \pi$$

$$V_y = 2\pi \cdot \pi = \boxed{2\pi^2}$$

## Method Notes

- **Potens av sin/cos:** $\sin^2 x = (1 - \cos 2x)/2$ är standard. Memorera.
- **$\int x \sin x\,dx$:** Klassisk partiell integration, välj $u = x$ (LIATE: Algebraisk före Trigonometrisk).
- **Kontroll a):** $V_x = \pi^2/2 \approx 4{,}93$. Kroppen är citronformad, max bredd $2$ vid $x = \pi/2$ — rimligt.
- **Kontroll b):** $V_y = 2\pi^2 \approx 19{,}74$. Rotation kring $y$-axeln ger större volym (större radie från axeln). ✓
- **Tentrelevans:** Båda metoderna måste sitta. 4–5p om frågan kräver båda.
