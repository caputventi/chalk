---
id: "mat-d-w17-02"
course: "mat-d"
title: "Rotationsvolym av $y = \\sin x$ kring x- och y-axeln (Ö4.17)"
topic: "Rotationsvolymer"
methods:
  - "Skivmetoden"
  - "Skalmetoden"
  - "Trig-identitet $\\sin^2 x = (1 - \\cos 2x)/2$"
  - "Partialintegration ($\\int x\\sin x\\,dx$)"
week: 17
source: "Blomqvist kap 4, övning 4.17 (problemtext IMG_5076, facit IMG_5030 delvis)"
date: "2026-04-20"
type: "demo"
session: "RÖ 7 (Wed Apr 23)"
status: "finalized"
verified_against_answer_key: "a) matchar facit ($\\pi^2/2$); b) facit saknas i transkriberat utsnitt men standardresultat $2\\pi^2$"
---

## Problem

**Ö4.17.** Ett ändligt område begränsas av x-axeln och kurvan $y = \sin x$, $0 \le x \le \pi$. Beräkna volymerna av de kroppar som genereras då området roterar kring

- **a)** x-axeln
- **b)** y-axeln.

## Solution

### a) Rotation kring x-axeln — skivmetoden

$$V_x = \pi\int_0^\pi \sin^2 x\,dx$$

Identiteten $\sin^2 x = \dfrac{1 - \cos 2x}{2}$:

$$V_x = \frac{\pi}{2}\int_0^\pi (1 - \cos 2x)\,dx = \frac{\pi}{2}\left[x - \frac{\sin 2x}{2}\right]_0^\pi = \frac{\pi}{2}\cdot\pi = \boxed{\dfrac{\pi^2}{2}\text{ ve}}$$

Numeriskt: $\approx 4{,}93$. Stämmer med facit.

### b) Rotation kring y-axeln — skalmetoden

$$V_y = 2\pi\int_0^\pi x\sin x\,dx$$

Partialintegration: $u = x$, $du = dx$; $dv = \sin x\,dx$, $v = -\cos x$.

$$\int x\sin x\,dx = -x\cos x + \int \cos x\,dx = -x\cos x + \sin x$$

$$\int_0^\pi x\sin x\,dx = [-x\cos x + \sin x]_0^\pi = (\pi + 0) - (0 + 0) = \pi$$

$$V_y = 2\pi\cdot\pi = \boxed{2\pi^2\text{ ve}}$$

Numeriskt: $\approx 19{,}74$.

## Method Notes

- **a) sin²-identiteten är nödvändig.** Skriv båda varianterna på tavlan:
  - $\sin^2 x = (1 - \cos 2x)/2$  (minus)
  - $\cos^2 x = (1 + \cos 2x)/2$  (plus)
  - "Snälla gränser": $\sin(2\pi) = \sin 0 = 0$.

- **b) Klassisk PI.** Välj $u$ = polynomdelen ($x$) enligt LIATE (Algebraisk före Trigonometrisk).

- **Sanity-check a):** kroppen är citronformad, max bredd 2 vid $x = \pi/2$. Area ≈ π, medelbredd ≈ 1 → volym ≈ π²/2 känns rimlig.

- **Sanity-check b):** rotation kring y-axeln ger större volym (större radie från axeln). $V_y = 4V_x$ är rimligt eftersom max-radien kring y-axeln är π (större än max-bredden 2 kring x-axeln).

- **Tentrelevans:** 4p-posten "volymer och areor". Två-axlig rotation kombinerar trig-identitet (a) med PI (b) — typiskt för 4-5p.

- **Pedagogisk ordning:** a) först (sätter upp skivmetoden + trig-identitet), b) sedan (introducerar skalmetod + PI). Tidsbudget: ca 20 min total.
