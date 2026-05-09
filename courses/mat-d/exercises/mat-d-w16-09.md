---
id: "mat-d-w16-09"
course: "mat-d"
title: "Area under kurva (Ö4.1)"
topic: "Areor i planet"
methods:
  - "Area som bestämd integral"
  - "Primitiv till tan x"
week: 16
source: "Blomqvist kap 4, övning 4.1"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.1.** Beräkna arean av det område som begränsas av kurvan $y = \tan x$, positiva $x$-axeln och de vertikala linjerna $x = \pi/4$ och $x = \pi/3$.

## Solution

På $[\pi/4, \pi/3]$ är $\tan x > 0$, så arean är

$$A = \int_{\pi/4}^{\pi/3} \tan x\,dx = \int_{\pi/4}^{\pi/3} \frac{\sin x}{\cos x}\,dx$$

Substitution $u = \cos x$, $du = -\sin x\,dx$:

$$A = -\bigl[\ln|\cos x|\bigr]_{\pi/4}^{\pi/3} = -\ln\frac{1}{2} + \ln\frac{\sqrt{2}}{2} = \ln 2 + \ln\frac{\sqrt 2}{2} = \ln\sqrt 2 = \boxed{\tfrac{1}{2}\ln 2}$$

## Method Notes

- **Primitiv till $\tan x$:** $\int \tan x\,dx = -\ln|\cos x| + C$. Lär utantill.
- **Area under graf:** När $f(x) \ge 0$ på $[a, b]$ är arean = $\int_a^b f(x)\,dx$. Om kurvan skär x-axeln, dela upp och ta absolutbelopp.
- **Tentrelevans:** Grundläggande areatyp. Ofta i flervalsdelen eller som uppvärmning.
