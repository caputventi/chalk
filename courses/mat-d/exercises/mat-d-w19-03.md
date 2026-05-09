---
id: "mat-d-w19-03"
course: "mat-d"
title: "Saltbehållare — linjär 1:a ord. ODE med inflöde (Ö7.15)"
topic: "Tillämpningar av ODE"
methods:
  - "Massbalans"
  - "Linjär 1:a ordning, integrerande faktor"
  - "Steady state-analys"
week: 19
source: "Blomqvist kap 7, övning 7.15 a-c (IMG_5204 verifierad)"
date: "2026-05-05"
type: "recommended"
status: "finalized"
verified_against_answer_key: "delvis — facit (~81 kg) gäller del b efter 4h, inte del a; del a beräknad direkt"
---

## Problem

**Ö7.15.** En tank innehåller 100 kg salt löst i 10 m³ vatten. Tanken fylls på med en hastighet av 1,2 m³/h. Saltlösningen, som genom omrörning kan antas vara fullständigt blandad, rinner ut med samma hastighet som inflödet. Hur mycket salt finns kvar i tanken efter 4 h om

- a) tanken fylls på med rent vatten,
- b) tanken fylls på med en saltlösning som innehåller 5 kg salt per m³ vatten?
- c) Hur mycket salt innehåller tanken efter lång tid?

## Solution

**Setup.** Volymen är konstant 10 m³ (in = ut = 1,2 m³/h). Låt $y(t)$ = salt (kg) i tanken vid tid $t$ (h).

Massbalans: $\dfrac{dy}{dt} = (\text{in-flöde salt}) - (\text{ut-flöde salt})$.

- In-flöde: $1{,}2 \cdot c_{in}$ kg/h, där $c_{in}$ är inkommande saltkoncentration.
- Ut-flöde: $1{,}2 \cdot \dfrac{y}{10} = 0{,}12\, y$ kg/h.

### a) Rent vatten in ($c_{in} = 0$)

$$\frac{dy}{dt} = -0{,}12\, y, \qquad y(0) = 100$$

Separabel/linjär: $y(t) = 100\, e^{-0{,}12\, t}$.

$$y(4) = 100\, e^{-0{,}48} \approx 100 \cdot 0{,}6188 \approx \boxed{61{,}9\text{ kg}}$$

### b) 5 kg/m³ in ($c_{in} = 5$)

$$\frac{dy}{dt} = 1{,}2 \cdot 5 - 0{,}12\, y = 6 - 0{,}12\, y, \qquad y(0) = 100$$

Linjär: skriv $y' + 0{,}12\, y = 6$, IF $e^{0{,}12 t}$.

$$\frac{d}{dt}\bigl(e^{0{,}12 t} y\bigr) = 6 e^{0{,}12 t} \;\Longrightarrow\; e^{0{,}12 t} y = 50 e^{0{,}12 t} + C$$

$$y(t) = 50 + C e^{-0{,}12 t}$$

$y(0) = 100$: $100 = 50 + C \Rightarrow C = 50$.

$$y(t) = 50\bigl(1 + e^{-0{,}12\, t}\bigr) \;\Longrightarrow\; y(4) = 50\bigl(1 + e^{-0{,}48}\bigr) \approx 50 \cdot 1{,}6188 \approx \boxed{80{,}9\text{ kg}}$$

### c) Lång tid: $t \to \infty$

- a) $\displaystyle\lim_{t\to\infty} 100 e^{-0{,}12 t} = \boxed{0\text{ kg}}$ (allt salt sköljs ut).
- b) $\displaystyle\lim_{t\to\infty} 50(1 + e^{-0{,}12 t}) = \boxed{50\text{ kg}}$ (jämvikt: in = ut).

**Steady-state check (b):** sätt $dy/dt = 0$ → $6 = 0{,}12\, y_{ss}$ → $y_{ss} = 50$. ✓

## Cross-check vs facit

Answer-key-kap7.md flaggar denna uppgift som "siffrorna är osäkra" och listar:
- a) ≈ 81 kg → matchar **del b** efter 4h (~80,9 kg), inte del a. Sannolik feletikett i facit-transkriptionen.
- b) "0 kg för a respektive 50 kg för b" → matchar **del c** (långa tiden), inte del b efter 4h. Återigen feletikett.

Lösningen ovan följer korrekt fysisk uppställning (volym konstant, koncentration $y/V$). Resultaten:
- Del a, $t=4$: ~61,9 kg
- Del b, $t=4$: ~80,9 kg ← det facit kallar "a) 81 kg"
- Del c: 0 kg (a), 50 kg (b) ← det facit kallar "b)"

## Method Notes

- **Massbalans-mantra:** $\dfrac{dy}{dt} = $ in − ut. Koncentration i tanken = $y/V$ (om $V$ konstant).
- **Linjär 1:a ord.** mall: $y' + ky = q$ → $y(t) = q/k + Ce^{-kt}$. Här $k=0{,}12$, $q$ = $1{,}2 c_{in}$.
- **Steady state**: lös $dy/dt = 0$ direkt; sparar tid om frågan bara är "lång tid".
- **Tentrelevans:** klassisk 4p-uppgift (massbalans + linjär ODE).
