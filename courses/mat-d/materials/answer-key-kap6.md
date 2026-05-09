# Svar till övningsuppgifter — Kapitel 6

Source: Blomqvist, Matematik för naturvetenskapligt basår och tekniskt basår, del 3. Answer sheet for Kapitel 6.
Source images: `raw_images/IMG_5059.jpg` and `raw_images/IMG_5060.jpg` (transcribed in `IMG_5059.md`, `IMG_5060.md`).

> **OBS:** Transkriberad 2026-04-20. Verifiera mot bild innan användning som facit (`output/verify-transcriptions.html`).

## Ö6.1
- a) 1
- b) 1/2
- c) π/16
- d) π/8
- e) 2 + 2/e
- f) ln 2  [Partialbråksuppdela!]
- g) 1 − π/4 + ln 2

## Ö6.2
- a) 1  [Sätt: t = ln x]
- b) −π√3/18 + (1/2) ln 3  [Sätt: t = e^x]
- c) 1 − π/4
- d) 7 − π − 3 ln 2  [Sätt: t = tan x]
- e) π/2  [Sätt: t = √((1−u)/u)]
- f) π/2  [Sätt: t = e^(−x)]
- g) π  [Kvadratkomplettera!]

## Ö6.3
−1/6 + ln 2 ae

## Ö6.4
[Sätt: u = (M/(2RT)) v²]  (visa att $\bar{v} = \sqrt{8RT/(\pi M)}$)

## Ö6.5
- a) [Sätt: t = (λx)^β i integralen $\int_0^\infty \beta\lambda(\lambda x)^{\beta-1} e^{-(\lambda x)^\beta} dx$.]
- b) $F(x) = \begin{cases} 1 - e^{-(\lambda x)^\beta} & \text{då } x \ge 0 \\ 0 & \text{då } x < 0 \end{cases}$  [Sätt: $u = (\lambda t)^\beta$ i $\int_0^x \beta\lambda(\lambda t)^{\beta-1} e^{-(\lambda t)^\beta} dt$.]

## Ö6.6
$P(\xi \ge 3) \approx 0{,}05$  [$P(\xi \ge 3) = 1 − P(\xi < 3) = 1 − F(3) = e^{-3^2/3} = e^{-3}$]

## Ö6.7
- a) konvergent  [f(x) ≤ 1/∛x]
- b) konvergent  [f(x) ≤ 1/x^9]
- c) divergent  [Dela upp i två intervall.]
- d) divergent  [lim_{x→∞} f(x) = 1 > 0]
- e) divergent  [Jämför med $x^{3/2-2} = x^{-1/2}$.]
- f) divergent  [Använd att $xe^x \le xe^1$ för $0 \le x \le 1$.]
- g) konvergent  [Använd att $e^{x^3} \ge e^x$ för $x \ge 1$.]
- h) divergent  [$e^x/(x+1) > e/(x+1)$ då $x > 1$.]

## Ö6.8 (omformningar via substitution)
- a) $\int_0^1 \dfrac{3t}{1+t^3}\,dt$  [Sätt: t = ∛x]
- b) $\int_0^{\sqrt{2}} 2e^{1-t^2}\,dt$  [Sätt: t = √(1−x)]
- c) $\int_{-\pi/2}^{\pi/2} e^{\sin v}\,dv$  [Sätt: x = sin v]

## Ö6.9
$\int_0^{1/\sqrt{2}} \dfrac{2}{\sqrt{1-x^2}}\left(\dfrac{1}{\sqrt{1+x^2}} + \dfrac{1}{\sqrt{2-x^2}}\right) dx$

## Ö6.10
- a) [Använd t.ex. att $x^2/(x^5+x+1) \le 1/x^3$ och att $1/(x^3+\sqrt{x}+1) \le 1/x^3$ för $x \ge 1$.]
- b)
  - $\int_1^{\infty} \dfrac{x^2}{x^5+x+1}\,dx = \int_0^1 \dfrac{t}{t^5+t^4+1}\,dt$  [Sätt: t = 1/x]
  - $\int_1^{\infty} \dfrac{1}{x^3+\sqrt{x}+1}\,dx = \int_0^1 \dfrac{2t^3}{t^6+t^5+1}\,dt$  [Sätt: t = 1/√x]
