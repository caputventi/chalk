---
id: "mat-d-w19-04"
course: "mat-d"
title: "Homogena 2:a ord. ODE med begynnelsevillkor (Ö7.18 a, b)"
topic: "Differentialekvationer"
methods:
  - "Karakteristisk ekvation"
  - "Linjärkombination av $e^{r_1 x}, e^{r_2 x}$"
  - "Anpassning av konstanter via $y(0), y'(0)$"
week: 19
source: "Blomqvist kap 7, övning 7.18 a-b (IMG_5204 verifierad)"
date: "2026-05-05"
type: "recommended"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö7.18.** Lös följande homogena differentialekvationer med begynnelsevillkor.

- a) $y'' - 4y' - 5y = 0$, $\;y(0) = 0,\; y'(0) = 1$
- b) $y'' = y'$, $\;y(0) = 1,\; y'(0) = 2$

## Solution

### a) $y'' - 4y' - 5y = 0$, $y(0)=0, y'(0)=1$

**Karakteristisk ekvation:** $r^2 - 4r - 5 = 0$ → $r = \frac{4\pm\sqrt{16+20}}{2} = \frac{4\pm 6}{2}$ → $r = 5$ eller $r = -1$.

**Allmän lösning:** $y = C_1 e^{5x} + C_2 e^{-x}$.

**Begynnelsevillkor:**
- $y(0) = C_1 + C_2 = 0 \Rightarrow C_2 = -C_1$.
- $y'(x) = 5C_1 e^{5x} - C_2 e^{-x}$, $y'(0) = 5C_1 - C_2 = 5C_1 + C_1 = 6C_1 = 1 \Rightarrow C_1 = \tfrac{1}{6}, C_2 = -\tfrac{1}{6}$.

$$\boxed{y = \tfrac{1}{6}\bigl(e^{5x} - e^{-x}\bigr)}$$

Facit: $y = (1/6)(e^{5x} - e^{-x})$ ✓

### b) $y'' = y'$, $y(0)=1, y'(0)=2$

Skriv om: $y'' - y' = 0$. **Karakteristisk:** $r^2 - r = 0$ → $r(r-1) = 0$ → $r = 0, 1$.

**Allmän lösning:** $y = C_1 + C_2 e^{x}$ (notera: $e^{0\cdot x} = 1$).

**Begynnelsevillkor:**
- $y(0) = C_1 + C_2 = 1$.
- $y'(x) = C_2 e^x$, $y'(0) = C_2 = 2 \Rightarrow C_1 = -1$.

$$\boxed{y = 2 e^{x} - 1}$$

Facit: $y = 2e^x - 1$ ✓

## Method Notes

- **Recept:** karakteristisk ekvation → rötter → bygg lösning enligt fall (reella distinkta, dubbel, komplexa).
- **Reella distinkta** $r_1, r_2$: $y = C_1 e^{r_1 x} + C_2 e^{r_2 x}$.
- **När $r=0$ är en rot** (som i b): bidraget blir konstant ($e^{0x}=1$). Detta är vanligt när ODE:n inte innehåller $y$ själv (bara $y', y''$).
- **2 villkor → 2 ekvationer**: $y(0)$ ger en, $y'(0)$ den andra. Lös linjärt system för $C_1, C_2$.
- **Tentrelevans:** 2:a ord. homogen + IV är standardfråga (3-5p).
