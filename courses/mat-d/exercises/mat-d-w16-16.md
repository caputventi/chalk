---
id: "mat-d-w16-16"
course: "mat-d"
title: "Bevis: konens volym (Ö4.13)"
topic: "Rotationsvolymer"
methods:
  - "Rotationsvolym (skivmetoden)"
  - "Härledning"
week: 16
source: "Blomqvist kap 4, övning 4.13"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: true
---

## Problem

**Ö4.13.** En rät cirkulär kon genereras genom att låta det område som ligger mellan linjestycket $y = \dfrac{R}{h} x$, $0 \le x \le h$, och $x$-axeln rotera kring $x$-axeln. Bevisa med integralräkning att en rät cirkulär kon har volymen $V = \tfrac{1}{3}\pi R^2 h$.

## Solution

Använd skivmetoden kring $x$-axeln:

$$V = \pi \int_0^h \left(\frac{R}{h} x\right)^2 dx = \pi \cdot \frac{R^2}{h^2} \int_0^h x^2\,dx = \pi \cdot \frac{R^2}{h^2} \cdot \frac{h^3}{3} = \boxed{\tfrac{1}{3}\pi R^2 h}$$

## Method Notes

- **Klassisk härledning:** Visar att kalkylen reproducerar den välkända geometriska formeln.
- **Motsvarande för cylinder:** $y = R$, konstant. $V = \pi R^2 h$. Konen är exakt $1/3$ av omskrivande cylinder.
- **Dimensionell kontroll:** $R^2 \cdot h$ har dimension volym. Enheterna stämmer.
- **Tentrelevans:** Klassiskt bevisproblem. Studenter bör kunna producera det på minnet.
