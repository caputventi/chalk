---
id: "mat-d-w16-03"
course: "mat-d"
title: "Arbete mot gravitation, generaliserad integral (Ö3.6 a, b)"
topic: "Bestämda integraler"
methods:
  - "Primitiv funktion"
  - "Bestämd integral i tillämpning"
  - "Gränsvärde av integral"
week: 16
source: "Blomqvist kap 3, övning 3.6 a, b"
date: "2026-04-15"
type: "demo"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö3.6.** Jordens dragningskraft på en kropp på avståndet $x$ från jordens medelpunkt är

$$f(x) = \frac{mgR^2}{x^2}$$

där $m$ [kg] är massan, $g$ tyngdaccelerationen [m/s²], och $R$ jordens radie [m]. Antag $x \geq R$ och ingen luftmotstånd.

- **a)** Beräkna arbetet för att sända kroppen till höjden $h$ över jordytan, alltså $\displaystyle\int_R^{R+h} f(x)\,dx$.
- **b)** Med $R \approx 6{,}37\cdot 10^6$ m, $g \approx 9{,}82$ m/s², och $m = 10^3$ kg, beräkna $\displaystyle\lim_{h\to\infty}\int_R^{R+h} f(x)\,dx$.

## Solution

### a) Arbetet upp till höjden $h$

Primitiv av $\dfrac{1}{x^2}$ är $-\dfrac{1}{x}$, alltså primitiv av $\dfrac{mgR^2}{x^2}$ är $-\dfrac{mgR^2}{x}$.

$$\int_R^{R+h} \frac{mgR^2}{x^2}\,dx = \left[-\frac{mgR^2}{x}\right]_R^{R+h} = -\frac{mgR^2}{R+h} + \frac{mgR^2}{R}$$

Faktorisera och förenkla:

$$= mgR^2\left(\frac{1}{R} - \frac{1}{R+h}\right) = mgR^2 \cdot \frac{(R+h) - R}{R(R+h)} = mgR^2 \cdot \frac{h}{R(R+h)}$$

$$\boxed{W(h) = \frac{mgRh}{R+h}}$$

### b) Gränsvärde då $h \to \infty$ (rymdflykt)

$$\lim_{h\to\infty} \frac{mgRh}{R+h} = mgR \cdot \lim_{h\to\infty} \frac{h}{R+h} = mgR \cdot 1 = mgR$$

Insätt värden med $m = 10^3$ kg:

$$W_\infty = mgR = 10^3 \cdot 9{,}82 \cdot 6{,}37\cdot 10^6 = 9{,}82 \cdot 6{,}37 \cdot 10^9 \approx 6{,}255 \cdot 10^{10}\,\text{J}$$

$$\boxed{W_\infty \approx 6{,}26 \cdot 10^{10}\,\text{J}}$$

## Method Notes

- **Fysikalisk tolkning:** $W(h)$ är arbetet som krävs för att lyfta massan $m$ från jordytan till höjden $h$. Gränsvärdet är rymdflyktens energi (escape energy).
- **Teknik:** Identifiera konstanter ($mgR^2$ kan brytas ut). Primitiv av $1/x^2$ är det viktigaste att komma ihåg. Gör gemensamma nämnare vid förenkling.
- **Varför konvergerar gränsvärdet?** Integranden $1/x^2$ avtar tillräckligt snabbt. Detta är ett exempel på generaliserad integral $\int_R^\infty \tfrac{dx}{x^2}$ som konvergerar. Kommer upp igen i kap 6.
- **Fallgrop:** Häng inte upp sig på ekvivalensen $\lim_{h\to\infty} \tfrac{h}{R+h} = 1$. Dela täljare och nämnare med $h$: $\tfrac{1}{R/h + 1} \to 1$.
- **Tentrelevans:** Tillämpad integral (4p = 10% av tentan). Kopplar direkt till generaliserade integraler (kap 6) och ODE-tillämpningar (kap 7).
