---
id: "mat-d-w16-05"
course: "mat-d"
title: "Symmetri i integraler — jämna och udda funktioner (Ö4.6 a, b, c)"
topic: "Bestämda integraler"
methods:
  - "Symmetri (jämna och udda funktioner)"
  - "Uppdelning av integrand i jämn + udda del"
  - "Standardprimitiver (arctan, sin)"
week: 16
source: "Blomqvist kap 4, övning 4.6 a, b, c"
date: "2026-04-17"
type: "demo"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.6.** Beräkna med hjälp av egenskaperna hos jämna och udda funktioner.

- **a)** $\displaystyle\int_{-1}^{1} \frac{1 - 10\,z^{107}}{z^2 + 1}\,dz$
- **b)** $\displaystyle\int_{-\pi/4}^{\pi/4} \frac{y^{12}\,\tan^{11} y}{1 + \sin^4 y}\,dy$
- **c)** $\displaystyle\int_{-\pi/4}^{\pi/4} \frac{\cos^3 x + \sin^3 x}{\cos^5 x}\,dx$

## Solution

### a) $\displaystyle\int_{-1}^{1} \frac{1 - 10\,z^{107}}{z^2 + 1}\,dz$

Dela integranden i jämn + udda del:

$$\frac{1 - 10\,z^{107}}{z^2 + 1} = \underbrace{\frac{1}{z^2 + 1}}_{\text{jämn}} - \underbrace{\frac{10\,z^{107}}{z^2 + 1}}_{\text{udda}}$$

På symmetriskt intervall $[-1, 1]$ försvinner den udda delen:

$$\int_{-1}^{1} \frac{10\,z^{107}}{z^2 + 1}\,dz = 0$$

Kvar:

$$\int_{-1}^{1} \frac{dz}{z^2 + 1} = \bigl[\arctan z\bigr]_{-1}^{1} = \frac{\pi}{4} - \left(-\frac{\pi}{4}\right) = \boxed{\frac{\pi}{2}}$$

Konstanten 10 spelar ingen roll alls. Det är pedagogiskt skämt: ser ut svårt, är trivialt.

### b) $\displaystyle\int_{-\pi/4}^{\pi/4} \frac{y^{12}\,\tan^{11} y}{1 + \sin^4 y}\,dy$

Klassificera varje faktor:

- $y^{12}$ jämn
- $\tan^{11} y$ **udda** (udda potens av udda funktion)
- $1 + \sin^4 y$ jämn

Produkt: jämn · udda / jämn = **udda**. Symmetriskt intervall, alltså

$$\int_{-\pi/4}^{\pi/4} \frac{y^{12}\,\tan^{11} y}{1 + \sin^4 y}\,dy = \boxed{0}$$

### c) $\displaystyle\int_{-\pi/4}^{\pi/4} \frac{\cos^3 x + \sin^3 x}{\cos^5 x}\,dx$

Förenkla integranden först:

$$\frac{\cos^3 x + \sin^3 x}{\cos^5 x} = \frac{1}{\cos^2 x} + \frac{\sin^3 x}{\cos^5 x} = \sec^2 x + \frac{\sin^3 x}{\cos^5 x}$$

- $\sec^2 x$ jämn
- $\sin^3 x / \cos^5 x$ udda (udda / jämn = udda)

På symmetriskt intervall försvinner den udda termen:

$$\int_{-\pi/4}^{\pi/4} \sec^2 x\,dx = \bigl[\tan x\bigr]_{-\pi/4}^{\pi/4} = 1 - (-1) = \boxed{2}$$

**Facit:** a) π/2, b) 0, c) 2. Alla matchar.

## Method Notes

- **Receptet i Ö4.6:** Dela integranden i jämn + udda del. Den udda delen försvinner alltid på symmetriskt intervall. Ofta blir den jämna delen mycket enklare än originalet.
- **Hur man känner igen jämn/udda snabbt:**
  - Konstant, $x^{2n}$, $\cos x$, $\cosh x$, $|x|$ — jämna
  - $x^{2n+1}$, $\sin x$, $\tan x$, $\sinh x$ — udda
  - Produkt: jämn · jämn = jämn, udda · udda = jämn, jämn · udda = udda
  - Kvot: samma regler som produkt
- **Standardprimitiver att kunna utantill:** $\int \dfrac{dx}{x^2 + 1} = \arctan x + C$, $\int \cos x\,dx = \sin x + C$.
- **Pedagogiskt poäng:** Eleverna ska inte börja räkna direkt på a). Hela poängen är att se att $10\,z^{107}$-termen är noll utan räkning. På tentan sparar detta tid och förhindrar slarvfel.
- **Tentrelevans:** Symmetri-argumentet hör till "integraler"-blocket (9p, 22%). Kommer i någon form i nästan varje tenta.
