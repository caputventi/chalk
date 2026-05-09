# Vecka 20 -- Sista sessionen: Fullstandig tentarepetition

> Genererad 2026-05-03. Detta ar **sista sessionen** -- RO 12, onsdag 14 maj, 08:00-09:45.
> Tentan ar lordag 16 maj (2 dagar senare).
>
> **DUGGA-DEADLINE AR IDAG (14 maj).** Paminn studenter i borjan av sessionen.
>
> Uppgiftstexter for Uppg 1, 2, 3, 5 ar rekonstruerade fran kursmonster. Uppg 4, 6, 7, 8 ar
> bekraftade fran Tenta 2025-05-17 (se week-19.md). Se "Needs Textbook Verification" langst ner.

---

## Oversikt

**Avsnitt:** Repetition av hela kursen via gammal tenta (komplett genomgang)

**Sessionens demo:**
- RO 12 (onsdag 14 maj, 08:00-09:45): Komplett tenta-genomgang (alla 8 uppgifter)

**Rekommenderade uppgifter:** Studenter bor ha tagit en hel gammal tenta under tidspress sedan
foreg session. Denna sista session anvands for att ratta och diskutera losningarna.

**Alla 6 bevis:** Kortversion for snabb repetition finns sist i detta dokument.

**Pedagogisk anda:** Studenter har sett allt. Nu handlar det om att bygga sjalvfortroende, losa
tekniska osakheter, och ge dem en konkret strategi for lordag.

**Viktigaste paminnelserna for 14 maj:**
1. Dugga-deadline I DAG -- Mobius stanger. Sista chansen for bonuspoang.
2. Tentan ar lordag 16 maj, 08:30 (bekrafta lokal via studentportalen).
3. Inga hjalpadel pa tentan.

---

## Session Plan

### Onsdag 14 maj -- RO 12 (105 min)

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 08:00-08:05 | Dugga-deadline paminnelse | "Stanger IDAG. Har alla klorat klart? Logga in nu om ni inte gjort det." |
| 08:05-08:15 | Tentastrategi pa 4 timmar | Rita tidplan pa tavlan. Betona: las hela tentan forst, boja med det latta. |
| 08:15-09:20 | Demo -- Komplett tenta (alla 8 uppgifter) | Se losningarna nedan. Ca 8-9 min per uppgift. |
| 09:20-09:40 | Fragor + bevistid | Lat studenter stalla fragor. Visa minst ett bevis fran grunden (Insattningsformeln eller Analysens huvudsats -- de som HAR testats och INTE testats). |
| 09:40-09:45 | Avslutning + tentadag-tips | Se "Tentadag-checklista" nedan. Lycka till! |

**Prioritetsordning om tiden ar knapp:**
1. Uppg 4 (ODE, 9p) -- MASTE goras, alla tre deluppgifter
2. Uppg 1 (integraler, 9p) -- MASTE goras minst 2 av 3
3. Uppg 3 (Riemannsumma, 5p) -- Hog prioritet, dyker alltid upp
4. Uppg 7+8 (bevis, 6p) -- Visa minst Analysens huvudsats och Insattningsformeln
5. Uppg 6 (tillimpad ODE, 4p) -- Kan passheras snabbt
6. Uppg 2+5 (serier, area, 7p) -- Kan hoppa om ont om tid

---

## Demo -- Komplett Tenta (RO 12, 14 maj)

> **Format:** Tenta 2025-05-17 (bekraftade delar) med rekonstruerade komplement.
> Uppg 4, 6, 7, 8: bekraftade fran MVE740 tenta 2025-05-17.
> Uppg 1, 2, 3, 5: rekonstruerade fran tentamonster (se "Needs Textbook Verification").

---

### Uppg 1 -- Integraler (9p, ca 9-10 min pa tavlan)

**1a (3p):** Berakna $\displaystyle\int_0^1 x\,e^{x^2}\,dx$.

**Losning:**

**Steg 1.** Variabelsubstitution: lat $u = x^2$, da ar $du = 2x\,dx$, alltsa $x\,dx = \tfrac{1}{2}du$.

**Steg 2.** Byt granser: $x = 0 \Rightarrow u = 0$; $x = 1 \Rightarrow u = 1$.

**Steg 3.** Byt ut:

$$\int_0^1 x\,e^{x^2}\,dx = \int_0^1 e^u \cdot \frac{1}{2}\,du = \frac{1}{2}\Big[e^u\Big]_0^1 = \frac{1}{2}(e - 1)$$

$$\boxed{\frac{e-1}{2} \approx 0{,}859}$$

**Nyckelteknik:** Substitution kanner man igen genom att derivatan av $x^2$ ar $2x$, som redan finns som faktor i integranden.

---

**1b (3p):** Berakna $\displaystyle\int_0^2 \frac{1}{\sqrt{4 - x^2}}\,dx$.

**Losning:**

**Steg 1.** Kanner igen formen $\dfrac{1}{\sqrt{a^2 - x^2}}$ med $a = 2$.

Primitiv funktion: $\displaystyle\int \frac{dx}{\sqrt{a^2 - x^2}} = \arcsin\!\left(\frac{x}{a}\right) + C$.

**Steg 2.** Satt in granserna:

$$\int_0^2 \frac{dx}{\sqrt{4 - x^2}} = \Big[\arcsin\!\left(\tfrac{x}{2}\right)\Big]_0^2 = \arcsin(1) - \arcsin(0) = \frac{\pi}{2} - 0$$

$$\boxed{\frac{\pi}{2}}$$

**Nyckelkoncept:** Memorera $\displaystyle\int \frac{dx}{\sqrt{a^2-x^2}} = \arcsin\!\left(\frac{x}{a}\right) + C$. Analogt galler $\displaystyle\int \frac{dx}{a^2+x^2} = \frac{1}{a}\arctan\!\left(\frac{x}{a}\right) + C$.

---

**1c (3p):** Avgor om den generaliserade integralen $\displaystyle\int_1^{\infty} \frac{1}{x^2}\,dx$ konvergerar, och berakna i sa fall dess varde.

**Losning:**

**Steg 1.** Definiera som grans:

$$\int_1^{\infty} \frac{dx}{x^2} = \lim_{t \to \infty} \int_1^t x^{-2}\,dx$$

**Steg 2.** Berakna:

$$\lim_{t \to \infty} \Big[-x^{-1}\Big]_1^t = \lim_{t \to \infty} \left(-\frac{1}{t} + 1\right) = 0 + 1 = 1$$

**Steg 3.** Gransen existerar och ar andlig, sa integralen **konvergerar**.

$$\boxed{\int_1^{\infty} \frac{dx}{x^2} = 1}$$

**Nyckelkoncept:** For $\displaystyle\int_1^\infty x^{-p}\,dx$: konvergerar om $p > 1$, divergerar om $p \leq 1$. Memorera: $p = 2 > 1$ ger konvergens; $p = 1$ (harmoniska) divergerar.

---

### Uppg 2 -- Talfoljder och serier (3p, ca 4 min pa tavlan)

**Uppgift:** En aritmetisk talfoljd har $a_1 = 4$ och $a_8 = 25$.

(a) Bestam den gemensamma differensen $d$.

(b) Berakna summan $S_{15} = \sum_{k=1}^{15} a_k$.

**Losning:**

**(a)** Aritmetisk talfoljd: $a_n = a_1 + (n-1)d$.

$$a_8 = 4 + 7d = 25 \implies 7d = 21 \implies \boxed{d = 3}$$

**(b)** Aritmetisk summaformel:

$$S_{15} = 15 \cdot \frac{a_1 + a_{15}}{2}$$

Berakna $a_{15}$:

$$a_{15} = 4 + 14 \cdot 3 = 4 + 42 = 46$$

$$S_{15} = 15 \cdot \frac{4 + 46}{2} = 15 \cdot 25 = \boxed{375}$$

**Alternativ formel:** $S_n = \dfrac{n}{2}(2a_1 + (n-1)d) = \dfrac{15}{2}(8 + 42) = \dfrac{15 \cdot 50}{2} = 375$ ✓

---

### Uppg 3 -- Riemannsumma (5p, ca 8 min pa tavlan)

**Uppgift:** Berakna $\displaystyle\int_0^2 (3 - x)\,dx$ som ett gransvarde av Riemannsummor. Anvand en likformig partition med $n$ delintervall och hoger andpunkt som samplingspunkt.

**Losning:**

**Steg 1.** Dela upp $[0, 2]$ i $n$ likformiga delintervall.

$$\Delta x = \frac{2-0}{n} = \frac{2}{n}, \quad x_k = 0 + k \cdot \frac{2}{n} = \frac{2k}{n}, \quad k = 1, 2, \ldots, n$$

**Steg 2.** Stall upp Riemannsumman:

$$R_n = \sum_{k=1}^n f(x_k) \cdot \Delta x = \sum_{k=1}^n \left(3 - \frac{2k}{n}\right) \cdot \frac{2}{n}$$

**Steg 3.** Expandera:

$$R_n = \frac{2}{n} \sum_{k=1}^n \left(3 - \frac{2k}{n}\right) = \frac{2}{n}\left[3n - \frac{2}{n}\sum_{k=1}^n k\right]$$

Anvand $\displaystyle\sum_{k=1}^n k = \frac{n(n+1)}{2}$:

$$R_n = \frac{2}{n}\left[3n - \frac{2}{n} \cdot \frac{n(n+1)}{2}\right] = \frac{2}{n}\left[3n - (n+1)\right] = \frac{2}{n}(2n - 1) = 4 - \frac{2}{n}$$

**Steg 4.** Tag gransvarde:

$$\int_0^2 (3-x)\,dx = \lim_{n \to \infty} R_n = \lim_{n \to \infty} \left(4 - \frac{2}{n}\right) = \boxed{4}$$

**Kontroll:** $\displaystyle\int_0^2 (3-x)\,dx = \Big[3x - \tfrac{x^2}{2}\Big]_0^2 = 6 - 2 = 4$ ✓

**Nyckelsteg (ta med pa tavlan):**
1. Skriv $\Delta x$ och $x_k$ uttryckligen.
2. Faktorisera ut $\Delta x$ ur summan.
3. Dela upp summan -- konstantterm $\sum 1 = n$, lineartterm $\sum k = n(n+1)/2$.
4. Tag gransvarde -- $1/n \to 0$.

---

### Uppg 4 -- Differentialekvationer (9p, ca 12-15 min pa tavlan)

> **Bekraftad fran Tenta 2025-05-17.** HOG konfidens.

---

**4a (3p):** Los $y'' - 2y'(x) + y(x) = x$.

**Losning:**

**Steg 1. Homogen losning.** Karakteristisk ekvation:

$$r^2 - 2r + 1 = 0 \implies (r-1)^2 = 0 \implies r = 1 \text{ (dubbelrot)}$$

Dubbelrot $r = 1$ ger:

$$y_h = (A + Bx)e^x$$

**Steg 2. Partikularlosning.** HL = $x$ (polynom grad 1). Resonanscheck: $r = 0$ ar inte rot. Ansats:

$$y_p = Cx + D$$

Derivator: $y_p' = C$, $y_p'' = 0$.

Satt in:

$$0 - 2C + (Cx + D) = x \implies Cx + (D - 2C) = x$$

Jamfor koefficienter:

- $x$-term: $C = 1$
- Konstant: $D - 2C = 0 \implies D = 2$

$$y_p = x + 2$$

**Allman losning:**

$$\boxed{y(x) = (A + Bx)e^x + x + 2}$$

**Nyckelkoncept:** Polynom-HL med $r = 0$ ej rot => direkt polynom-ansats. Dubbelrotsformen $(A+Bx)e^x$ ar inte resonans har (vore det om HL hade $e^x$-term).

---

**4b (3p):** Los $y' - \dfrac{2}{x}y = x$, $y(1) = e$, $x > 0$.

**Losning:**

**Steg 1.** Linjar 1:a ordningen. $p(x) = -2/x$, $q(x) = x$.

**Steg 2.** Integrerande faktor:

$$\mu = e^{\int -2/x\,dx} = e^{-2\ln x} = x^{-2} = \frac{1}{x^2}$$

**Steg 3.** Multiplicera:

$$\frac{d}{dx}\!\left(\frac{y}{x^2}\right) = \frac{x}{x^2} = \frac{1}{x}$$

**Steg 4.** Integrera:

$$\frac{y}{x^2} = \int \frac{dx}{x} = \ln x + C$$

**Steg 5.** Los ut $y$:

$$y = x^2(\ln x + C)$$

**Steg 6.** Villkor $y(1) = e$:

$$1 \cdot (\ln 1 + C) = e \implies 0 + C = e \implies C = e$$

$$\boxed{y(x) = x^2(\ln x + e)}$$

**Kontroll:** $y' = 2x(\ln x + e) + x^2 \cdot (1/x) = 2x\ln x + 2ex + x$. VL: $2x\ln x + 2ex + x - 2/x \cdot x^2(\ln x + e) = 2x\ln x + 2ex + x - 2x\ln x - 2ex = x$ = HL ✓

---

**4c (3p):** Los $y' - y\ln y = 0$, $y > 0$.

**Losning:**

**Steg 1.** Separabel! Skriv om: $y' = y\ln y$.

**Steg 2.** Separera:

$$\frac{dy}{y\ln y} = dx$$

**Steg 3.** Integrera vansterledet. Lat $u = \ln y$, $du = dy/y$:

$$\int \frac{dy}{y\ln y} = \int \frac{du}{u} = \ln|u| = \ln|\ln y|$$

**Steg 4.** Integrera:

$$\ln|\ln y| = x + E \implies |\ln y| = e^{x+E} = e^E \cdot e^x$$

Lat $F = \pm e^E$ (godtycklig nollskild konstant):

$$\ln y = F e^x \implies y = e^{Fe^x}$$

**Allman losning:**

$$\boxed{y(x) = e^{Fe^x}, \quad F \in \mathbb{R}}$$

**Obs:** $F = 0$ ger $y \equiv 1$ (singularlosning: $y' = 0$, $y\ln 1 = 0$ ✓). Alltsa $F$ ar ett fritt reellt tal.

**Nyckelkoncept:** $\int \frac{dy}{y\ln y}$ -- man maste kanna igen det som $\int f'/f$ med $f = \ln y$.

---

### Uppg 5 -- Geometrisk tillampning (4p, ca 6 min pa tavlan)

**Uppgift:** Berakna volymen av den rotationskropp som uppstar nar omradet begransat av $y = \sqrt{x}$, $y = 0$ och $x = 4$ roteras kring $x$-axeln.

**Losning:**

**Steg 1.** Skissera omradet: $y = \sqrt{x}$ fran $x = 0$ till $x = 4$. Rotation kring $x$-axeln => diskmetoden.

**Steg 2.** Diskmetoden:

$$V = \pi \int_0^4 [f(x)]^2\,dx = \pi \int_0^4 (\sqrt{x})^2\,dx = \pi \int_0^4 x\,dx$$

**Steg 3.** Berakna:

$$V = \pi \Big[\frac{x^2}{2}\Big]_0^4 = \pi \cdot \frac{16}{2} = 8\pi$$

$$\boxed{V = 8\pi \approx 25{,}1}$$

**Nyckelkoncept:**
- Rotation kring $x$-axeln: $V = \pi\int_a^b [f(x)]^2\,dx$ (diskmetoden).
- Rotation kring $y$-axeln: $V = 2\pi\int_a^b x\,f(x)\,dx$ (skalmetoden).
- **Memorera:** $[f(x)]^2$ i diskmetoden -- INTE $f(x)$!

---

### Uppg 6 -- Tillimpad ODE (4p, ca 6 min pa tavlan)

> **Bekraftad fran Tenta 2025-05-17.** HOG konfidens.

**Uppgift:** I en bakteriekultur fordubblas antalet bakterier varje dag genom delning, och 10 bakterier
dor varje dag pa grund av yttre paverkan. Vid $t = 0$ finns 30 bakterier. Bestam antalet bakterier
$y(t)$ som funktion av tid $t$ (i dagar).

**Losning:**

**Steg 1.** Stall upp ODE.

"Andringshastigheten = tillvaxt (proportionell mot $y$, en dubbling per dag) minus konstant utdod":

$$y'(t) = y - 10, \quad y(0) = 30$$

**Steg 2.** Standardform (linjar 1:a ordningen):

$$y' - y = -10, \quad p = -1, \quad q = -10$$

**Steg 3.** Integrerande faktor:

$$\mu = e^{-t}$$

**Steg 4.** Multiplicera och integrera:

$$\frac{d}{dt}(ye^{-t}) = -10e^{-t} \implies ye^{-t} = 10e^{-t} + C$$

**Steg 5.** Los ut $y$:

$$y = 10 + Ce^t$$

**Steg 6.** Villkor $y(0) = 30$:

$$10 + C = 30 \implies C = 20$$

$$\boxed{y(t) = 20e^t + 10}$$

**Kontroll:** $y' = 20e^t = y - 10 = 20e^t + 10 - 10 = 20e^t$ ✓

**Tolkning:** Jamviktspopulationen (om $y' = 0$) ar $y = 10$. Eftersom $y(0) = 30 > 10$ vaxer kulturen exponentiellt. Logiskt!

---

### Uppg 7 -- Bevis: Analysens huvudsats (3p, ca 7 min pa tavlan)

> **Bekraftad fran Tenta 2025-05-17.** HOG konfidens. Forekommit pa 2/3 MVE740-tentor.

**Sats.** Antag att $f$ ar kontinuerlig pa $[a, b]$. Om $F(x) = \int_a^x f(t)\,dt$, da ar $F'(x) = f(x)$.

**Bevis (4 steg -- skriv ett steg i taget pa tavlan):**

**Steg 1. Derivatans definition:**

$$F'(x) = \lim_{h \to 0} \frac{F(x+h) - F(x)}{h}$$

**Steg 2. Taljaren ar en integral pa ett litet intervall:**

$$F(x+h) - F(x) = \int_a^{x+h} f(t)\,dt - \int_a^x f(t)\,dt = \int_x^{x+h} f(t)\,dt$$

**Steg 3. Integralkalkylens medelvardesats:**

Eftersom $f$ ar kontinuerlig pa $[x, x+h]$ (for litet $h > 0$) finns $\xi \in [x, x+h]$ sa att:

$$\int_x^{x+h} f(t)\,dt = f(\xi) \cdot h$$

**Steg 4. Tag gransvarden:**

$$F'(x) = \lim_{h \to 0} \frac{h \cdot f(\xi)}{h} = \lim_{h \to 0} f(\xi)$$

Eftersom $x \leq \xi \leq x+h$ foljer $\xi \to x$ da $h \to 0$. Kontinuitet ger $f(\xi) \to f(x)$:

$$\boxed{F'(x) = f(x)} \qquad \square$$

**Minnessteg (skriv pa tavlan):**
```
  1. Derivatans def          F'(x) = lim [F(x+h)-F(x)] / h
  2. Taljaren = integral     F(x+h)-F(x) = int_x^{x+h} f(t)dt
  3. Medelvardesatsen        int_x^{x+h} f(t)dt = h*f(xi)
  4. Kontinuitet             f(xi) -> f(x)  nar xi -> x
```

---

### Uppg 8 -- Bevis: Geometrisk summaformel (3p, ca 7 min pa tavlan)

> **Bekraftad fran Tenta 2025-05-17.** HOG konfidens.

**Sats.** Om $(a_n)$ ar geometrisk med $a_1 \neq 0$ och kvot $q \neq 1$:

$$\sum_{k=1}^n a_k = a_1 \cdot \frac{1 - q^n}{1 - q}$$

**Bevis (teleskoperingstricket):**

**Steg 1.** Skriv ut summan:

$$s_n = a_1 + a_1 q + a_1 q^2 + \ldots + a_1 q^{n-1} = a_1(1 + q + q^2 + \ldots + q^{n-1})$$

**Steg 2.** Multiplicera med $\dfrac{1-q}{1-q}$:

$$s_n = a_1 \cdot \frac{1}{1-q} \cdot \Big[(1 + q + \ldots + q^{n-1}) - (q + q^2 + \ldots + q^n)\Big]$$

**Steg 3.** Teleskopering -- alla mellantermer cancellerar:

$$= a_1 \cdot \frac{1}{1-q} \cdot (1 - q^n)$$

**Steg 4:**

$$\boxed{s_n = a_1 \cdot \frac{1 - q^n}{1 - q}} \qquad \square$$

**Minnessteg:**
```
  1. Bryt ut a1
  2. Multiplicera med (1-q)/(1-q)
  3. Teleskopering: allt utom 1 och q^n cancellerar
  4. Svaret skrivs
```

---

## Alla 6 Bevis -- Snabbreferens for Tenta

> Skriv dessa pa tavlan i borjan av bevistiden om studenter verkar osaker.

| # | Sats | Karnide | Tidatgang pa tenta |
|---|------|---------|-------------------|
| 1 | Aritmetisk summa | Skriv framlanges + baklanges, addera | 4-5 min |
| 2 | Geometrisk summa | Multiplicera med $(1-q)/(1-q)$, teleskopera | 4-5 min |
| 3 | Konvergent serie $\Rightarrow a_n \to 0$ | $a_n = s_n - s_{n-1}$, bada $\to s$ | 3-4 min |
| 4 | **Analysens huvudsats** | Def. av derivata + medelvardesats + kontinuitet | 6-7 min |
| 5 | **Insattningsformeln** | Tva primitiver skiljer konstant, bestam med $x=a$ | 5-6 min |
| 6 | Integrerande faktor | Multiplicera $\mu = e^G$, kanna igen produktregeln | 5-6 min |

### Insattningsformeln (Bevis 5) -- har INTE testats pa MVE740 annu. HOG sannolikhet 2026!

**Sats:** Om $F$ ar primitiv till $f$ pa $[a,b]$, da ar $\displaystyle\int_a^b f(x)\,dx = F(b) - F(a)$.

**Bevis:**

**Steg 1.** Analysens huvudsats ger att $G(x) = \int_a^x f(t)\,dt$ ar primitiv till $f$.

**Steg 2.** Tva primitiver skiljer en konstant: $F(x) + C = G(x) = \int_a^x f(t)\,dt$.

**Steg 3.** Satt $x = a$:

$$F(a) + C = \int_a^a f(t)\,dt = 0 \implies C = -F(a)$$

**Steg 4.** Satt $x = b$:

$$\int_a^b f(t)\,dt = F(b) + C = F(b) - F(a) \qquad \square$$

**Varfor detta bevis troligtvis dyker upp 2026:** Av de 6 bevisen har Insattningsformeln testats 0 ganger pa MVE740 (men forekommit pa MVE426). Den logiska kedjan "Bevis 4 $\Rightarrow$ Bevis 5" ar ett elegant tentapar. Forbered studenterna pa BADA.

---

## Tentadag-checklista (dela ut eller skriv pa tavlan)

**Kvallen fore (15 maj):**
- [ ] Genomlas alla 6 bevis en gång till -- inga anteckningar, ren memorering
- [ ] Kolla tentalokal och uppropstid i studentportalen
- [ ] Penna, suddgummi, linjal -- kontrollera inga hjalpmedel
- [ ] Sovtid, inga sena mattesessioner (diminishing returns)

**Pa tentadagen (16 maj):**
- [ ] Las HELA tentan forst (5 min) -- markera vilka uppgifter som ser enkla ut
- [ ] Boja med det enklaste for att samla poang och sjalvfortroende
- [ ] Skriv "ODE-typ:" pa uppgift 4 innan du borjar losa
- [ ] For bevisuppgifter: skriv satsen forst, sedan "Bevis." med tydliga steg
- [ ] Dela aldrig med 0, kontrollera defintionskrav (t.ex. $x > 0$, $q \neq 1$)
- [ ] Om du fastnar: skriv ned allt du vet om uppgiften -- examinatorn ger delpoang

**Tidsdisposition (240 min):**

| Tid | Aktivitet |
|-----|-----------|
| 0-5 min | Las hela tentan, numrera bladen |
| 5-20 min | Uppg 2 (serier, 3p) -- snabb poang |
| 20-60 min | Uppg 1 (integraler, 9p) -- 15 min per del |
| 60-90 min | Uppg 4 (ODE, 9p) -- 10 min per del |
| 90-110 min | Uppg 3 (Riemann, 5p) |
| 110-130 min | Uppg 5 + 6 (area + tillampad ODE, 8p) |
| 130-180 min | Uppg 7 + 8 (bevis, 6p -- ga igenom SAKERT) |
| 180-220 min | Revisit svara uppgifter |
| 220-240 min | Kontrollrakna, blattnumrering, kolla att allt ar ifyllt |

---

## Rekommenderade uppgifter for studenterna (sjalvstudier efter sista sessionen)

> Studenter som vill maximera sina chanser bor ta en hel gammal MVE740-tenta under tidspress
> lordag 10 maj eller sondag 11 maj. Anvand losningarna i week-19.md som facit.

**MVE740 tentor tillgangliga:**
- 2025-05-17 (vartenta, fullstandiga losningar i week-19.md)
- 2025-06-04 (omtenta, fullstandiga losningar i week-19.md)
- 2025-08-22 (sommartenta, fullstandiga losningar i week-19.md)

**Strategi for sjalvstudier:**
1. Ta hela tentan utan hjalp, under 4 timmars tidspress.
2. Ratta mot losningarna.
3. For varje fel: skriv ner vad som gick fel (teknikfel? Kalkylfel? Missad resonansregel?).
4. Trena specifikt pa de tekniker som gav fel.

---

## Notes for Samuel

### Pedagogiska prioriteringar for sista sessionen

1. **Dugga-paminnelsen ar KRITISK.** Deadline ar idag. Lat studenter logga in pa Mobius i
   borjan av sessionen (du kan pausa 2-3 min for detta). Manga glommer duggorna.

2. **Fokusera pa tentastrategin snarare an ny teknik.** Studenter kan inte lara sig nya saker
   nu -- de behover sjalvfortroende och klarhet i vad de REDAN kan.

3. **Insattningsformeln (Bevis 5) ar favoritkandidat for 2026.** Visa den fran grunden pa
   tavlan. Studenter som kan den har en stor fordel.

4. **Resonansregeln sista gangen.** Under Uppg 4a, betona dubbelrot igen. Under Uppg 7-8
   (bevisen), las av klassen -- ser de trygga ut?

5. **Avsluta med uppmuntran.** "Ni har jobbat hela terminen med detta. Nu galler det att lita
   pa det arbetet." (Kanner det genuint -- de har faktiskt fatt genomgang av allt material.)

### Om studenter verkar panikslagna

- Paminn om granskravet: godkant ar 20/40 = 50% av poangen.
- 9p ODE + 9p integraler = 18p. Det racker nastan.
- Att kunna 2 av 6 bevis sakert = 6p extra. Kombinerat = 24p = godkant.
- Prioritetsordningen (ODE, integraler, bevis) ger godkant for de flesta.

### Avslutande kommentar

Tentan ar lordag 16 maj. Sista sessionen ar onsdag 14 maj. Det ar verkligen sista chansen att
pata in fragorna. Var tillganglig under hela sessionen, lat studenter stalla fragor, och avsluta
med "lycka till" pa ett genuint satt.

---

## Needs Textbook Verification

**VIKTIGT:** Foljande delar av detta dokument ar rekonstruerade fran kursmonster och behover
verifieras mot tentan/boken fore sessionen.

| Uppgift | Konfidens | Vad som behover kontrolleras |
|---------|-----------|------------------------------|
| **Uppg 1a** ($\int_0^1 xe^{x^2}dx$) | LAG-MEDEL | Rekonstruerad. Korrekt teknik (substitution), men exakt uppgift fran 2025-05-17 okand. |
| **Uppg 1b** ($\int_0^2 dx/\sqrt{4-x^2}$) | LAG-MEDEL | Rekonstruerad. Korrekt teknik (arcsin), men exakt uppgift fran 2025-05-17 okand. |
| **Uppg 1c** ($\int_1^\infty dx/x^2$) | LAG-MEDEL | Rekonstruerad. Korrekt teknik (generaliserad integral), men exakt uppgift okand. |
| **Uppg 2** (aritmetisk foljd $a_1=4$, $a_8=25$) | LAG | Helt rekonstruerad. Exakt uppgift fran tentan okand. |
| **Uppg 3** ($\int_0^2 (3-x)dx$ som Riemannsumma) | LAG-MEDEL | Rekonstruerad. Riemannsumma-tekniken ar bekraftad som tentaformat (3/3 tentor); funktionen $3-x$ ar plausibel men obekraftad. |
| **Uppg 4a** ($y''-2y'+y=x$) | **HOG** | **Bekraftad fran Tenta 2025-05-17 (week-19.md)** |
| **Uppg 4b** ($y' - 2y/x = x$, $y(1)=e$) | **HOG** | **Bekraftad fran Tenta 2025-05-17 (week-19.md)** |
| **Uppg 4c** ($y' - y\ln y = 0$) | **HOG** | **Bekraftad fran Tenta 2025-05-17 (week-19.md)** |
| **Uppg 5** (volym av rotation $y=\sqrt{x}$) | LAG-MEDEL | Rekonstruerad. Tekniken ar bekraftad (diskmetoden); specifika begransningar ar plausibla men obekraftade. |
| **Uppg 6** (bakteriekultur) | **HOG** | **Bekraftad fran Tenta 2025-05-17 (week-19.md)** |
| **Uppg 7** (Analysens huvudsats) | **HOG** | **Bekraftad fran Tenta 2025-05-17; forekommit 2/3 MVE740-tentor** |
| **Uppg 8** (Geometrisk summaformel) | **HOG** | **Bekraftad fran Tenta 2025-05-17 (week-19.md)** |

### Sarskilt viktigt att kontrollera

1. **Uppg 1, 2, 3, 5 -- exakta uppgiftstexter.** Dessa ar rekonstruerade. Tentamappen fran
   2025-05-17 finns i `course_files_export/Tentor MVE740/MVE740, 20250517, tenta.pdf`. Kolla
   dessa fyra uppgifter dar. Losningstekniken ar korrekt oavsett exakt uppgiftstext.

2. **Uppg 3 -- summationsformler.** Formlarna $\sum k = n(n+1)/2$ och $\sum k^2 = n(n+1)(2n+1)/6$
   ar standardformler. Bekrafta att kursen forvanter att studenter kan dessa utantill (inga
   formelblad pa tentan!).

3. **Bevis 5 (Insattningsformeln).** Beviset ar korrekt och matchar Bevislista MVE740 VT25.
   Prioritera att visa detta bevis pa RO 12 eftersom det ar forutsagd tentakandidat.

### Strategi om de rekonstruerade uppgifterna inte matchar boken

Oavsett exakt uppgiftstext ar losningstekniken densamma:
- Uppg 1: substitution / arcsin-formel / konvergenskontroll for generaliserade integraler
- Uppg 2: summaformel for aritmetisk foljd
- Uppg 3: Riemannsumma-algoritmen (dela upp, stall upp, forenkla med summaformler, tag gransvarde)
- Uppg 5: diskmetoden eller skalmetoden

Fokusera pa tekniken pa tavlan, anvand boken som komplement for exakta varden.
