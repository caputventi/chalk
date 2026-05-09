---
id: "mat-d-w17-12"
course: "mat-d"
title: "Separabla ODE — första övningssatsen (Ö7.1 a, b, c, d)"
topic: "Differentialekvationer"
methods:
  - "Separation av variabler"
  - "Integration av $1/y, 1/y^2, y^2, 1/\\sqrt{y}$"
week: 17
source: "Blomqvist kap 7, övning 7.1 a-d (IMG_5079 verifierad)"
date: "2026-04-20"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.1.** Lös differentialekvationerna.

- **a)** $\dfrac{1}{y}y' = 1$
- **b)** $\dfrac{1}{y^2}y' = x$
- **c)** $y' = \dfrac{x^2}{y^2}$
- **d)** $y' = \dfrac{\sqrt x}{\sqrt y}$

## Solution

### a) $(1/y)y' = 1$

Redan separerad. Integrera båda sidor:

$$\int \frac{dy}{y} = \int 1\,dx \Rightarrow \ln|y| = x + C_1 \Rightarrow \boxed{y = Ce^x\ (C \ne 0)}$$

Facit: $y = Ce^x$, $C \ne 0$ ✓

### b) $(1/y^2)y' = x$

Redan separerad. Integrera:

$$\int \frac{dy}{y^2} = \int x\,dx \Rightarrow -\frac{1}{y} = \frac{x^2}{2} + C \Rightarrow \frac{1}{y} = -\frac{x^2 + C'}{2}$$

$$\boxed{y = -\frac{2}{x^2 + C}}$$

Facit: $y = -2/(x^2+C)$ ✓

### c) $y' = x^2/y^2$

Separera:

$$y^2\,dy = x^2\,dx \Rightarrow \frac{y^3}{3} = \frac{x^3}{3} + C \Rightarrow y^3 = x^3 + C'$$

$$\boxed{y = \sqrt[3]{x^3 + C}}$$

Facit: $y = \sqrt[3]{x^3 + C}$ ✓

### d) $y' = \sqrt x/\sqrt y$

Separera:

$$\sqrt y\,dy = \sqrt x\,dx \Rightarrow \frac{2}{3}y^{3/2} = \frac{2}{3}x^{3/2} + C \Rightarrow y^{3/2} = x^{3/2} + C'$$

$$\boxed{y = (x^{3/2} + C)^{2/3}}$$

Facit: $y = (x^{3/2} + C)^{2/3}$ ✓

## Method Notes

- **Separationsmetod i tre steg:**
  1. Sätt allt med $y$ på vänster sida ($\cdot dy$), allt med $x$ på höger ($\cdot dx$).
  2. Integrera båda sidor.
  3. Lös ut $y$ om det går.
- **Konstanten $C$:** en ny konstant dyker upp vid integrering. Vid exponentiering av $\ln|y| = x + C_1$ blir det $y = \pm e^{C_1} e^x = Ce^x$ — absolutbeloppet "absorberas".
- **Singulara lösningar:** i a) förlorade vi $y = 0$ när vi dividerade med $y$. Men bokens facit tillåter $C = 0$ som gränsfall (men skriver $C \ne 0$ för att betona icke-trivial lösning).
- **Pedagogisk ordning:** a → b visar olika primitiv ($\ln$ vs. $-1/y$). c, d visar mer komplexa $y$-uttryck (kvadratrot, kubikrot).
- **Tentrelevans:** separabla ODE är 3-4p på tentan. Grundmetoden är obligatorisk.
