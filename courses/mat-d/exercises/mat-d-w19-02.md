---
id: "mat-d-w19-02"
course: "mat-d"
title: "Linjära 1:a ord. ODE med begynnelsevillkor (Ö7.12 c, d)"
topic: "Differentialekvationer"
methods:
  - "Linjär 1:a ordning"
  - "Igenkänning av $(uy)' = u'y + uy'$"
week: 19
source: "Blomqvist kap 7, övning 7.12 c-d (IMG_5251 verifierad)"
date: "2026-05-05"
type: "recommended"
status: "finalized"
verified_against_answer_key: "c verified; d verified by direct substitution — facit i answer-key-kap7.md är fel"
---

## Problem

**Ö7.12.** Lös följande differentialekvationer med begynnelsevillkor.

- c) $(x^2 - 1)y' + 2xy = x$, $\;x > 1$, $\;y(2) = 0$
- d) $(x^3 + 2x^2)y' + (x^2 + 2x)y = x$, $\;x > 0$, $\;y(1) = 0$

## Solution

### c) $(x^2 - 1)y' + 2xy = x$, $y(2) = 0$

**Igenkänning:** $\dfrac{d}{dx}\bigl[(x^2-1)y\bigr] = 2xy + (x^2-1)y'$. Vänster sida är redan en derivata, ingen IF behövs.

$$\frac{d}{dx}\bigl[(x^2-1)y\bigr] = x \;\Longrightarrow\; (x^2-1)y = \tfrac{x^2}{2} + C$$

Vid $x=2$, $y=0$: $\;0 = (2 + C)/3 \Rightarrow C = -2$.

$$y = \frac{x^2/2 - 2}{x^2 - 1} = \boxed{\frac{x^2 - 4}{2(x^2 - 1)}}$$

Facit: $y = (x^2-4)/(2(x^2-1))$ ✓

### d) $(x^3 + 2x^2)y' + (x^2 + 2x)y = x$, $y(1) = 0$

Faktorisera: $x^2(x+2) y' + x(x+2) y = x$. Dela med $x(x+2)$ (giltigt för $x>0$):

$$x y' + y = \frac{1}{x+2}$$

Vänster sida är $\dfrac{d}{dx}(xy)$:

$$\frac{d}{dx}(xy) = \frac{1}{x+2} \;\Longrightarrow\; xy = \ln(x+2) + C$$

Vid $x=1$, $y=0$: $\;0 = \ln 3 + C \Rightarrow C = -\ln 3$.

$$\boxed{y = \frac{1}{x}\ln\!\left(\frac{x+2}{3}\right)}$$

**Verifiering vid $x=1$:** $y(1) = (1)\cdot \ln(3/3) = \ln 1 = 0$ ✓

**Verifiering av ODE** (substituera tillbaka):
$y' = -\frac{1}{x^2}\ln\!\bigl(\tfrac{x+2}{3}\bigr) + \frac{1}{x(x+2)}$.
$x^2(x+2) y' + x(x+2) y = -(x+2)\ln(\cdot) + x + (x+2)\ln(\cdot) = x$ ✓

**Facit-flagga:** Boken (via answer-key-kap7.md, IMG_5062 — bilden roterad) anger $y = (1/3)\ln((x+2)/x)$. Det stämmer **inte** vid $x=1$: $(1/3)\ln 3 \neq 0$. Korrekt svar är det vi härlett ovan. Facit-transkriptionen är felaktig på den här punkten — markera i `IMG_5062.md` för omläsning av bilden.

## Method Notes

- **Igenkänningstrick:** om vänster led ser ut som $u(x)y' + u'(x)y$, så är det redan $\frac{d}{dx}(u y)$. Spara IF-jobbet.
- **Faktorisera först:** i d) gjorde gemensam faktor $x(x+2)$ ekvationen reducerbar till en ren $(xy)'$-form.
- **Verifiera mot facit:** stämmer aldrig blint på flaggade `(verifiera)`-svar — gör substitutionskontroll.
- **Tentrelevans:** initialvärdesproblem med igenkänning är klassiska, 3-4p.
