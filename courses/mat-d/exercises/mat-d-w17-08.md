---
id: "mat-d-w17-08"
course: "mat-d"
title: "Typ 1-integraler med exp/log-substitution (Ö6.2 a, b, c)"
topic: "Generaliserade integraler"
methods:
  - "Substitution $t = \\ln x$"
  - "Substitution $t = e^x$ + partialbråk"
  - "Kvadratkomplettering i nämnare"
week: 17
source: "Blomqvist kap 6, övning 6.2 a, b, c (IMG_5077 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.2.**

- **a)** $\displaystyle\int_e^{\infty}\dfrac{1}{x\ln^2 x}\,dx$ &nbsp; [Sätt: $t = \ln x$]
- **b)** $\displaystyle\int_0^{\infty}\dfrac{1}{e^{2x} + e^x + 1}\,dx$ &nbsp; [Sätt: $t = e^x$]
- **c)** $\displaystyle\int_0^{\infty}\dfrac{1}{e^{3x} + e^x}\,dx$ &nbsp; [Sätt: $t = e^x$]

## Solution

### a) $t = \ln x$

$dt = dx/x$. Gränser $x=e \to t=1$, $x=\infty \to t=\infty$.

$$\int_e^{\infty}\frac{1}{x\ln^2 x}\,dx = \int_1^{\infty}\frac{dt}{t^2} = \bigl[-1/t\bigr]_1^{\infty} = 0 - (-1) = \boxed{1}$$

Facit: $1$ ✓

### b) $t = e^x$

$dt = e^x\,dx = t\,dx$, så $dx = dt/t$. Gränser $x=0 \to t=1$, $x=\infty \to t=\infty$. Notera $e^{2x} = t^2$.

$$\int_0^{\infty}\frac{dx}{t^2+t+1} = \int_1^{\infty}\frac{1}{t(t^2+t+1)}\,dt$$

Partialbråk: $\dfrac{1}{t(t^2+t+1)} = \dfrac{1}{t} - \dfrac{t+1}{t^2+t+1}$.

För $(t+1)/(t^2+t+1)$, skriv $t+1 = \tfrac{1}{2}(2t+1) + \tfrac{1}{2}$:

$$\int\frac{t+1}{t^2+t+1}\,dt = \tfrac{1}{2}\ln(t^2+t+1) + \tfrac{1}{2}\int\frac{dt}{t^2+t+1}$$

Kvadratkomplettera: $t^2+t+1 = (t+1/2)^2 + 3/4$. Sub $u = t + 1/2$:

$$\int\frac{dt}{t^2+t+1} = \frac{2}{\sqrt 3}\arctan\frac{2t+1}{\sqrt 3}$$

Total primitiv:

$$\ln t - \tfrac{1}{2}\ln(t^2+t+1) - \tfrac{1}{\sqrt 3}\arctan\frac{2t+1}{\sqrt 3} = \ln\frac{t}{\sqrt{t^2+t+1}} - \tfrac{1}{\sqrt 3}\arctan\frac{2t+1}{\sqrt 3}$$

Vid $t = \infty$: $\ln 1 - (1/\sqrt 3)(\pi/2) = -\pi\sqrt 3/6$

Vid $t = 1$: $\ln(1/\sqrt 3) - (1/\sqrt 3)\arctan(\sqrt 3) = -\tfrac{1}{2}\ln 3 - (1/\sqrt 3)(\pi/3) = -\tfrac{1}{2}\ln 3 - \pi\sqrt 3/9$

Differens:

$$-\frac{\pi\sqrt 3}{6} + \tfrac{1}{2}\ln 3 + \frac{\pi\sqrt 3}{9} = \boxed{-\frac{\pi\sqrt 3}{18} + \tfrac{1}{2}\ln 3}$$

Facit: $-\pi\sqrt 3/18 + (1/2)\ln 3$ ✓

### c) $t = e^x$

Samma sub som b). Notera $e^{3x} + e^x = t^3 + t = t(t^2+1)$. Med $dx = dt/t$:

$$\int_0^{\infty}\frac{dx}{t(t^2+1)} = \int_1^{\infty}\frac{1}{t^2(t^2+1)}\,dt$$

Partialbråk: $\dfrac{1}{t^2(t^2+1)} = \dfrac{1}{t^2} - \dfrac{1}{t^2+1}$.

Primitiv: $-1/t - \arctan t$.

$$\bigl[-1/t - \arctan t\bigr]_1^{\infty} = (0 - \pi/2) - (-1 - \pi/4) = \boxed{1 - \tfrac{\pi}{4}}$$

Facit: $1 - \pi/4$ ✓

## Method Notes

- **a) minnesregel:** $\int 1/(x\ln^p x)\,dx$ konvergerar/divergerar på samma sätt som $\int 1/t^p\,dt$. p-test transporteras genom $t = \ln x$.
- **b) är tyngst:** kvadratkomplettering krävs eftersom $t^2+t+1$ inte faktoriserar över $\mathbb{R}$. Standard-trick: dela upp täljaren i derivatan av nämnaren plus konstant.
- **c) är renare:** $e^{3x}+e^x = e^x(e^{2x}+1)$ faktoriseras direkt, ger enklare partialbråk.
- **Generellt:** $t = e^x$ förvandlar "exponenter i exponenter" till polynom i $t$, vilket är partialbråkbart.
