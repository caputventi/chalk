---
id: "mat-d-w16-02"
course: "mat-d"
title: "Trigonometriska integraler med dubbla vinkeln (Ö3.5 a, b)"
topic: "Bestämda integraler"
methods:
  - "Dubbla vinkelns formler"
  - "Halvvinkelformel"
  - "Bestämd integral"
week: 16
source: "Blomqvist kap 3, övning 3.5 a, b"
date: "2026-04-15"
type: "demo"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö3.5.** Beräkna

- **a)** $\displaystyle\int_0^{\pi/2} \sin v \cos v\,dv$
- **b)** $\displaystyle\int_0^{\pi/2} \cos^2 v\,dv$

*Skriv om integranderna med hjälp av formlerna för dubbla vinklar.*

## Solution

### a) $\displaystyle\int_0^{\pi/2} \sin v \cos v\,dv$

Dubbla vinkeln: $\sin(2v) = 2\sin v \cos v$, alltså $\sin v \cos v = \tfrac{1}{2}\sin(2v)$.

$$\int_0^{\pi/2} \sin v \cos v\,dv = \frac{1}{2}\int_0^{\pi/2} \sin(2v)\,dv = \frac{1}{2}\left[-\frac{\cos(2v)}{2}\right]_0^{\pi/2}$$

$$= -\frac{1}{4}(\cos\pi - \cos 0) = -\frac{1}{4}(-1 - 1) = \boxed{\frac{1}{2}}$$

### b) $\displaystyle\int_0^{\pi/2} \cos^2 v\,dv$

Halvvinkelformeln: $\cos^2 v = \dfrac{1 + \cos(2v)}{2}$.

$$\int_0^{\pi/2} \cos^2 v\,dv = \frac{1}{2}\int_0^{\pi/2}\bigl(1 + \cos(2v)\bigr)\,dv = \frac{1}{2}\left[v + \frac{\sin(2v)}{2}\right]_0^{\pi/2}$$

Insättning:

$$= \frac{1}{2}\left[\left(\frac{\pi}{2} + \frac{\sin\pi}{2}\right) - 0\right] = \frac{1}{2}\left(\frac{\pi}{2} + 0\right) = \boxed{\frac{\pi}{4}}$$

**Facit:** a) 1/2, b) π/4. Båda matchar.

## Method Notes

- **Teknik:** Skriv om trigonometriska kvadrater och produkter med dubbla vinklar innan integration. Utan omskrivning är $\cos^2 v$ och $\sin v\cos v$ svåra att integrera direkt.
- **Formler att kunna utantill:**
  - $\sin(2v) = 2\sin v\cos v$
  - $\cos^2 v = \tfrac{1 + \cos(2v)}{2}$
  - $\sin^2 v = \tfrac{1 - \cos(2v)}{2}$
- **Fallgrop:** Glöm inte kedjeregeln vid integration av $\sin(2v)$. Primitiv är $-\tfrac{1}{2}\cos(2v)$, inte $-\cos(2v)$.
- **Geometrisk kontroll för b):** Medelvärdet av $\cos^2 v$ över en kvartsperiod är 1/2, och intervallet har längd $\pi/2$, så svaret ska vara $\tfrac{1}{2}\cdot\tfrac{\pi}{2} = \tfrac{\pi}{4}$. Checkar.
- **Alternativ för a):** Substitution $u = \sin v$, $du = \cos v\,dv$ ger $\int_0^1 u\,du = 1/2$. Båda metoderna fungerar men dubbla vinkeln är vad uppgiften efterfrågar.
