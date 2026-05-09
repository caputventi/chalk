---
id: "mat-d-w17-03"
course: "mat-d"
title: "Båglängd och rotationsyta för rät linje (Ö4.19 a)"
topic: "Båglängd och rotationsyta"
methods:
  - "Båglängdsformeln $L = \\int \\sqrt{1 + (y')^2}\\,dx$"
  - "Rotationsyteformeln $S = 2\\pi\\int y\\sqrt{1 + (y')^2}\\,dx$"
  - "Jämförelse med klassisk konmantel $\\pi r s$"
week: 17
source: "Blomqvist kap 4, övning 4.19 a (IMG_5076)"
date: "2026-04-20"
type: "demo"
session: "RÖ 8 (Fri Apr 25)"
status: "finalized"
verified_against_answer_key: "ej tillgängligt — facit för Ö4.19 saknas i transkriberat utsnitt. Formlerna är klassiska (hög konfidens)."
---

## Problem

**Ö4.19 a.** Beräkna, för följande kurva, längden av kurvan och arean av rotationsytan som genereras då kurvan roterar kring x-axeln:

$$y = \frac{R}{h}x, \quad 0 \le x \le h.$$

## Solution

Kurvan är rät linje från $(0, 0)$ till $(h, R)$. Derivata $y' = R/h$ (konstant).

### (i) Båglängd

$$L = \int_0^h \sqrt{1 + (y')^2}\,dx = \int_0^h \sqrt{1 + \frac{R^2}{h^2}}\,dx$$

Integranden konstant:

$$L = h\sqrt{1 + \frac{R^2}{h^2}} = h\cdot \frac{\sqrt{h^2 + R^2}}{h} = \boxed{\sqrt{h^2 + R^2}}$$

Pythagoras direkt: sträckan mellan $(0, 0)$ och $(h, R)$ ✓

### (ii) Rotationsyta

$$S = 2\pi\int_0^h y\sqrt{1 + (y')^2}\,dx = 2\pi\int_0^h \frac{R}{h}x \cdot \frac{\sqrt{h^2 + R^2}}{h}\,dx$$

Bryt ut konstanterna:

$$S = \frac{2\pi R\sqrt{h^2 + R^2}}{h^2}\int_0^h x\,dx = \frac{2\pi R\sqrt{h^2 + R^2}}{h^2}\cdot \frac{h^2}{2}$$

$$\boxed{S = \pi R\sqrt{h^2 + R^2}\text{ ae}}$$

Klassisk formel för konmantel $\pi r s$ med basradie $r = R$ och sidlängd $s = \sqrt{h^2 + R^2}$ ✓

## Method Notes

- **Konceptuell kontroll:** uppgiften visar att integralformlerna reproducerar klassiska geometriska formler. Inte ny teknik, utan validering.
- **Jämför båda formler:** båglängdsformeln har $\sqrt{1 + (y')^2}$. Rotationsyteformeln har **samma faktor plus extra $y$**. Detta är den enda strukturella skillnaden.
- **Vanlig fallgrop:** glömma sätta in $y$ i ytformeln → man får bara $L \cdot$ konstant, inte korrekt yta.
- **Tentrelevans:** rotationsyta förekommer regelbundet. Formeln måste memoreras.
- **Bygge inför Ö4.19 b:** (parametriserad kurva $x = e^t\cos t$, $y = e^t\sin t$) — samma formler men med parametriska versioner.
