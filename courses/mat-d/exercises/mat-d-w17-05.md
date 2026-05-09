---
id: "mat-d-w17-05"
course: "mat-d"
title: "Generaliserade integraler med substitution (Ö6.2 e, f)"
topic: "Generaliserade integraler"
methods:
  - "Substitution $t = \\sqrt{(1-u)/u}$"
  - "Substitution $t = e^{-x}$"
  - "arcsin som primitiv"
  - "Omskrivning $t^2/(t^2+1)^2 = 1/(t^2+1) - 1/(t^2+1)^2$"
week: 17
source: "Blomqvist kap 6, övning 6.2 e och f (IMG_5077 verifierad)"
date: "2026-04-20"
type: "demo"
session: "RÖ 8 (Fri Apr 25)"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö6.2.** Beräkna följande generaliserade integraler, med hjälp av lämpliga substitutioner.

- **e)** $\displaystyle\int_0^1 \sqrt{\dfrac{1-u}{u}}\,du$   [Sätt: $t = \sqrt{(1-u)/u}$]
- **f)** $\displaystyle\int_0^{\infty}\dfrac{e^{-x}}{\sqrt{1 - e^{-2x}}}\,dx$   [Sätt: $t = e^{-x}$]

## Solution

### e) Substitution $t = \sqrt{(1-u)/u}$

**Steg 1. Lös ut $u$ och $du$.**

$$t^2 = \frac{1-u}{u} = \frac{1}{u} - 1 \Rightarrow \frac{1}{u} = t^2 + 1 \Rightarrow u = \frac{1}{t^2 + 1}$$

$$du = -\frac{2t}{(t^2 + 1)^2}\,dt$$

**Steg 2. Byt gränser.**

- $u = 0 \Rightarrow t^2 \to \infty \Rightarrow t = \infty$
- $u = 1 \Rightarrow t^2 = 0 \Rightarrow t = 0$

**Steg 3. Substituera.**

$$\int_0^1 t\,du = \int_{\infty}^0 t\cdot \left(-\frac{2t}{(t^2+1)^2}\right)dt = \int_0^{\infty}\frac{2t^2}{(t^2+1)^2}\,dt$$

**Steg 4. Skriv om integranden.** Trick: $2t^2 = 2(t^2 + 1) - 2$.

$$\frac{2t^2}{(t^2+1)^2} = \frac{2(t^2+1)}{(t^2+1)^2} - \frac{2}{(t^2+1)^2} = \frac{2}{t^2+1} - \frac{2}{(t^2+1)^2}$$

**Steg 5. Integrera båda termer.**

- $\displaystyle\int_0^{\infty}\frac{2}{t^2+1}\,dt = 2\bigl[\arctan t\bigr]_0^{\infty} = 2\cdot\frac{\pi}{2} = \pi$
- $\displaystyle\int_0^{\infty}\frac{2}{(t^2+1)^2}\,dt = 2\cdot \frac{\pi}{4} = \frac{\pi}{2}$

  (Standardformel: $\displaystyle\int_0^{\infty}\frac{dt}{(t^2+1)^2} = \frac{\pi}{4}$; primitiv $\dfrac{t}{2(t^2+1)} + \dfrac{\arctan t}{2}$.)

**Steg 6. Differens.**

$$\pi - \frac{\pi}{2} = \boxed{\frac{\pi}{2}}$$

Facit: $\pi/2$ ✓

### f) Substitution $t = e^{-x}$

**Steg 1.** $t = e^{-x} \Rightarrow dt = -e^{-x}\,dx \Rightarrow e^{-x}\,dx = -dt$.

**Steg 2. Notera också $e^{-2x} = t^2$.**

**Steg 3. Byt gränser.**

- $x = 0 \Rightarrow t = 1$
- $x = \infty \Rightarrow t = 0$

**Steg 4. Substituera.**

$$\int_0^{\infty}\frac{e^{-x}}{\sqrt{1 - e^{-2x}}}\,dx = \int_1^0 \frac{1}{\sqrt{1 - t^2}}\cdot (-dt) = \int_0^1 \frac{1}{\sqrt{1 - t^2}}\,dt$$

**Steg 5.** Primitiv $\arcsin t$.

$$\bigl[\arcsin t\bigr]_0^1 = \frac{\pi}{2} - 0 = \boxed{\frac{\pi}{2}}$$

Facit: $\pi/2$ ✓

## Method Notes

- **Rollen av substitution:** förvandla en generaliserad integral (obegränsat intervall eller singularitet i integranden) till en vanlig bestämd integral som är lätt att räkna ut.
- **e) kräver två standardtrick:**
  1. Omvandla kvadratrotsuttryck via kvadrering: $t = \sqrt{\cdot}$ ger $t^2 = \cdot$, lös ut variabeln.
  2. Omskrivning $2t^2/(t^2+1)^2$: addera och dra ifrån för att få termer man kan integrera.
- **f) är mycket renare:** en direkt substitution ger arcsin-integralen. Känn igen $\sqrt{1 - t^2}$ i nämnaren → arcsin.
- **Båda ger $\pi/2$:** inte en slump — båda integraler är omklädda versioner av $\int_0^1 1/\sqrt{1-t^2}\,dt = \arcsin 1$.
- **Fallgropar:**
  - Byta gränser fel ordning → negativt svar. Kontrollera alltid tecknet.
  - Glömma att $\int_{\infty}^0 = -\int_0^{\infty}$.
- **Tentrelevans:** substitutionsbaserade generaliserade integraler förekommer på 2/3 av MVE740-tentor. Kombinerar två tekniker i samma uppgift.
