---
id: "mat-d-w16-08"
course: "mat-d"
title: "Substitutioner (Ö3.8 a, b, c)"
topic: "Integrationstekniker"
methods:
  - "Variabelsubstitution"
  - "Byte av integrationsgränser"
week: 16
source: "Blomqvist kap 3, övning 3.8"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö3.8.** Beräkna med hjälp av lämpliga substitutioner.

- **a)** $\displaystyle\int_1^2 \frac{x + 4}{(1 - 2x)^4}\,dx$
- **b)** $\displaystyle\int_0^2 \frac{u^5}{u^6 + 6}\,du$
- **c)** $\displaystyle\int_4^{16} \frac{\sqrt{z}}{1 + \sqrt{z}}\,dz$

## Solution

### a) $\displaystyle\int_1^2 \frac{x + 4}{(1 - 2x)^4}\,dx$

Sätt $t = 1 - 2x$, så $dt = -2\,dx$ och $x = (1 - t)/2$. Alltså $x + 4 = (9 - t)/2$.

Gränser: $x = 1 \Rightarrow t = -1$, $x = 2 \Rightarrow t = -3$.

$$\int_1^2 \frac{x + 4}{(1 - 2x)^4}\,dx = \int_{-1}^{-3} \frac{(9 - t)/2}{t^4}\cdot\left(-\frac{dt}{2}\right) = \frac{1}{4}\int_{-3}^{-1}\left(\frac{9}{t^4} - \frac{1}{t^3}\right)dt$$

$$= \frac{1}{4}\left[-\frac{3}{t^3} + \frac{1}{2t^2}\right]_{-3}^{-1} = \frac{1}{4}\left[\left(3 + \tfrac{1}{2}\right) - \left(\tfrac{1}{9} + \tfrac{1}{18}\right)\right] = \frac{1}{4}\left[\tfrac{7}{2} - \tfrac{1}{6}\right] = \frac{1}{4}\cdot\frac{20}{6} = \boxed{\tfrac{5}{6}}$$

### b) $\displaystyle\int_0^2 \frac{u^5}{u^6 + 6}\,du$

Sätt $v = u^6 + 6$, så $dv = 6u^5\,du$, alltså $u^5\,du = dv/6$.

Gränser: $u = 0 \Rightarrow v = 6$, $u = 2 \Rightarrow v = 70$.

$$\int_0^2 \frac{u^5}{u^6 + 6}\,du = \frac{1}{6}\int_6^{70}\frac{dv}{v} = \frac{1}{6}\bigl[\ln v\bigr]_6^{70} = \frac{1}{6}\ln\frac{70}{6} = \boxed{\tfrac{1}{6}\ln\tfrac{35}{3}}$$

### c) $\displaystyle\int_4^{16} \frac{\sqrt{z}}{1 + \sqrt{z}}\,dz$

Sätt $t = \sqrt{z}$, så $z = t^2$ och $dz = 2t\,dt$.

Gränser: $z = 4 \Rightarrow t = 2$, $z = 16 \Rightarrow t = 4$.

$$\int_4^{16} \frac{\sqrt{z}}{1 + \sqrt{z}}\,dz = \int_2^4 \frac{t}{1 + t}\cdot 2t\,dt = 2\int_2^4 \frac{t^2}{1 + t}\,dt$$

Polynomdivision: $\dfrac{t^2}{1 + t} = t - 1 + \dfrac{1}{1 + t}$.

$$= 2\int_2^4\left(t - 1 + \frac{1}{1+t}\right)dt = 2\left[\frac{t^2}{2} - t + \ln(1+t)\right]_2^4 = 2[4 + \ln 5 - \ln 3] = \boxed{8 + 2\ln\tfrac{5}{3}}$$

**Facit:** a) 5/6, b) (1/6) ln(35/3), c) 8 + 2 ln(5/3). Alla matchar.

## Method Notes

- **Grundrecept:** välj $t = g(x)$ där $g(x)$ dyker upp naturligt (nämnare, argument under rot, inre funktion i composition). Kolla att $dt$ "blir av med" resten.
- **Glöm inte byta gränser.** Annars måste du substituera tillbaka i slutet — tidskrävande och felkälla på tentan.
- **Ö3.8 a:** Nämnaren är $(1-2x)^4$ — sätt $t$ = den inre. Täljaren $x + 4$ får uttryckas i $t$.
- **Ö3.8 b:** Exponenten 6 i nämnaren, exponent 5 i täljaren — klassiskt $t = u^6 + \text{konst}$.
- **Ö3.8 c:** Rot i integranden → substituera $t = \sqrt{z}$ så roten försvinner. Därefter polynomdivision för rationell funktion.
- **Tentrelevans:** Substitution är ett av två obligatoriska recept (andra är partialintegration). ≈ 3–5p per tenta.
