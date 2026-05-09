---
id: "mat-d-w16-19"
course: "mat-d"
title: "Rotation kring x- och y-axeln, $y = 1/(x+2)$ (Ö4.16)"
topic: "Rotationsvolymer"
methods:
  - "Rotationsvolym kring x-axeln (skivmetoden)"
  - "Rotationsvolym kring y-axeln (skalmetoden)"
week: 16
source: "Blomqvist kap 4, övning 4.16"
date: "2026-04-15"
status: "finalized"
verified_against_answer_key: "partial — V_x matches, V_y discrepancy flagged below"
---

## Problem

**Ö4.16.** Ett område begränsas av kurvan $y = \dfrac{1}{x + 2}$, positiva $x$-axeln, positiva $y$-axeln och linjen $x = 1$. Beräkna volymerna av de kroppar som alstras då området roterar kring

- **a)** $x$-axeln
- **b)** $y$-axeln.

## Solution

Området: $0 \le x \le 1$, $0 \le y \le 1/(x+2)$.

### a) Rotation kring $x$-axeln (skivmetoden)

$$V_x = \pi \int_0^1 \left(\tfrac{1}{x+2}\right)^2 dx = \pi \left[-\tfrac{1}{x+2}\right]_0^1 = \pi\left(-\tfrac{1}{3} + \tfrac{1}{2}\right) = \boxed{\tfrac{\pi}{6}}$$

### b) Rotation kring $y$-axeln (skalmetoden)

$$V_y = 2\pi \int_0^1 x \cdot \tfrac{1}{x+2}\,dx$$

Skriv om integranden: $\dfrac{x}{x+2} = 1 - \dfrac{2}{x+2}$

$$\int_0^1 \left(1 - \tfrac{2}{x+2}\right) dx = \bigl[x - 2\ln(x+2)\bigr]_0^1 = (1 - 2\ln 3) - (0 - 2\ln 2) = 1 - 2\ln\tfrac{3}{2}$$

$$V_y = 2\pi \bigl(1 - 2\ln\tfrac{3}{2}\bigr) = \boxed{\pi\bigl(2 - 4\ln\tfrac{3}{2}\bigr)}$$

**Kontroll via skivmetoden (horisontella skivor):**

- $0 \le y \le 1/3$: skivradie $= 1$
- $1/3 \le y \le 1/2$: skivradie $= 1/y - 2$

$$V_y = \pi \int_0^{1/3} 1\,dy + \pi \int_{1/3}^{1/2} \left(\tfrac{1}{y} - 2\right)^2 dy = \tfrac{\pi}{3} + \pi\bigl(\tfrac{5}{3} - 4\ln\tfrac{3}{2}\bigr) = \pi\bigl(2 - 4\ln\tfrac{3}{2}\bigr) \;\checkmark$$

## Diskrepans mot facit

Facit i Blomqvist anger $V_y = \pi(2/3 + 4\ln(3/2)) \approx 7{,}19$. Båda beräkningsmetoderna ovan ger i stället $V_y = \pi(2 - 4\ln(3/2)) \approx 1{,}19$. Troligen transkriberingsfel i facit (eller handstilsfel: "$2 - 4\ln(3/2)$" misstolkat som "$2/3 + 4\ln(3/2)$"). **Kontrollera originalfacit innan föreläsning.**

## Method Notes

- **Skalmetoden:** $V_y = 2\pi \int_a^b x \cdot f(x)\,dx$ när området under $y = f(x)$, $a \le x \le b$ roterar kring $y$-axeln. Fungerar bra när området är lätt att beskriva i $x$.
- **Skivmetoden (horisontell):** Alternativ som kontrollräkning — dela in $y$-intervallet där den yttre gränsen byter från $x = 1$ till $x = 1/y - 2$.
- **Tentrelevans:** Rotationsvolym kring $y$-axeln kräver val av metod. Bra uppgift att öva både shell- och disc-metod på.
