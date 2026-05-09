# Vecka 18 -- Differentialekvationer (fortsattning): 2a ordningen + tillampade problem

> Genererad 2026-04-19. Uppgiftsformuleringar rekonstruerade fran kursinnehall, tentamonster och standardtyper i Blomqvists larobok. Se "Needs Textbook Verification" langst ner.

## Oversikt

**Avsnitt:** 7.3 (linjara 1:a ordningen avslutning), 7.4 (2:a ordningen med konstanta koefficienter), 7.5 (tillampade ODE-problem)

**Demouppgifter:**
- RO 9 (onsdag 30 april, 08:00-09:45): O7.1 a-c

**Rekommenderade uppgifter:**
- Kap 7: 17-20 (tillimpade 1:a ordningen / integrerande faktor)
- Kap 7: 21ab (2:a ordningen homogena)
- Kap 7: 22abcd (2:a ordningen inhomogena -- olika hogerled)
- Kap 7: 23 (tillimpad 2:a ordningen)

**Relevanta bevis:** **Bevis 6 -- Metoden med integrerande faktor** (avsnitt 7.3). Detta ar den enda ODE-relaterade beviset pa Bevislistan. MEDEL prioritet (forekommit 1/3 MVE740-tentor, 2025-06-04).

**Viktigt:** Detta ar sista "nya material"-veckan innan repetition. **2:a ordningen ODE introduceras denna vecka.** Forekommer pa ALLA 3 MVE740-tentor.

**Observera:** Fredag 2 maj ar inte pa schemat (Valborg/1:a maj-period). Vecka 18 har bara EN session.

---

## Session Plan

### Onsdag 30 april -- RO 9 (105 min)

**Tema:** Warm-up separabla ODE (demo) -> integrerande faktor -> 2:a ordningen const. koeff. -> tillampning

**OBS Valborgsdag:** Kontrollera att onsdag 30/4 08:00-sessionen verkligen kors (kan vara halvdag).

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 08:00-08:10 | Oversikt vecka 18 + kort repetition | ODE-typer for tentan: separabel, linjar 1:a ord., 2:a ord. konstanta koeff. Gor karta pa tavlan. |
| 08:10-08:35 | Demo O7.1 a-c | Warm-up: tre separabla ODE. Snabbt tempo. Betona metoden, inte resultaten. |
| 08:35-08:55 | Genomgang integrerande faktor (Bevis 6) | Visa beviset i 4 steg. Koppla till 1/3 tentor har detta som bevisfraga. |
| 08:55-09:20 | Demo 2:a ord. ODE (ny teknik) | Anvand O7.22a som exempel pa tavlan. Karakteristisk ekvation + ansats. |
| 09:20-09:35 | Demo tillampad ODE | O7.23 -- pendel eller Newton avkylning. Vikt fran tentan. |
| 09:35-09:45 | Studenttid + fragor | Hjalp med O7.17-23. Duggor-paminnelse. |

**Backup om tiden racker:** Demo O7.22c (trigonometriskt hogerled -- klassiskt tentatricks).

---

## Exam Relevance

- **Differentialekvationer:** 9p (22%) -- forekommit pa ALLA 3 MVE740-tentor (sep, lin 1:a ord, 2:a ord)
- **Tillimpad ODE:** 4p (10%) -- forekommit pa ALLA 3 MVE740-tentor (Newton-avkylning x2, pendel x1, bakterier x1)
- **Bevis 6 (Integrerande faktor):** 3p -- forekommit pa 1/3 MVE740-tentor (2025-06-04)

**Denna vecka introducerar eller avslutar 16p (40%) av tentainnehallet.**

**Viktigt tentamonster:**
- ALLA 3 MVE740-tentor har uppgift 4 med TRE delar: (a) sep/lin 1:a ord, (b) lin 1:a ord med IVP, (c) 2:a ord konst. koeff.
- Tentan 2025-06-04: y'' - 4y' + 3y = 10 sin x (trigonometriskt HL)
- Tentan 2025-05-17: y'' - 2y' + y = x (polynomiellt HL, DUBBELROT)
- Tentan 2025-08-22: y'' - 4y' + 5y = 2e^{2x} (exponentiellt HL, KOMPLEXA ROTTER)

**Varje tenta har dessutom uppgift 6: tillimpad ODE:**
- 2025-06-04: Pendel (2:a ord homogen med randvillkor)
- 2025-05-17: Bakteriekultur (1:a ord linjar)
- 2025-08-22: Newtons avkylningslag (1:a ord separabel)

---

## Demouppgifter (whiteboard solutions)

---

### Demo: O7.1a -- Separabel ODE

**Uppgift:** Los differentialekvationen $y' = xy$.

**Losning:**

**Steg 1.** Identifiera typen: separabel (HL kan faktoriseras som $f(x) \cdot g(y) = x \cdot y$).

**Steg 2.** Separera variablerna (antag $y \neq 0$):

$$\frac{dy}{y} = x\,dx$$

**Steg 3.** Integrera bada led:

$$\int \frac{dy}{y} = \int x\,dx \implies \ln|y| = \frac{x^2}{2} + C_1$$

**Steg 4.** Los ut $y$:

$$|y| = e^{x^2/2 + C_1} = e^{C_1} \cdot e^{x^2/2}$$

Sat $A = \pm e^{C_1}$ (godtycklig konstant, kan vara positiv eller negativ):

$$\boxed{y = Ae^{x^2/2}, \quad A \in \mathbb{R}}$$

**Kontroll:** $y = 0$ ar en singular losning som ingar i $A = 0$.

**Nyckelkoncept att betona:**
1. "Separabel" = hogerled kan skrivas som $f(x) \cdot g(y)$
2. Efter integration: konstanten $C_1$ blir **additiv**, darefter **multiplikativ** efter exponentiering
3. Absolutbeloppet forsvinner nar vi tillater $A$ vara bade positiv och negativ

**Vanliga misstag:**
- Glomma absolutbeloppet i $\ln|y|$ (stor bortastucka pa tentan!)
- Skriva $y = e^{x^2/2} + C$ istallet for $y = Ce^{x^2/2}$ (additiv vs multiplikativ!)
- Glomma kontrollera singulara losningar ($y = 0$)

---

### Demo: O7.1b -- Separabel ODE (enkel faktorisering)

**Uppgift:** Los differentialekvationen $y' = \dfrac{y}{x}$ (for $x > 0$).

**Losning:**

**Steg 1.** Separera:

$$\frac{dy}{y} = \frac{dx}{x}$$

**Steg 2.** Integrera:

$$\ln|y| = \ln|x| + C_1$$

**Steg 3.** Los ut med exponentialfunktionen:

$$|y| = e^{\ln|x| + C_1} = e^{C_1} \cdot |x|$$

Med $A = \pm e^{C_1}$ godtycklig (inkl. $A = 0$):

$$\boxed{y = Ax, \quad A \in \mathbb{R}}$$

**Kontroll:** $y' = A$, och $\frac{y}{x} = \frac{Ax}{x} = A$. ✓

**Nyckelkoncept:**
1. Detta ar en **linjar** losning -- intressant resultat fran en separabel ekvation
2. Geometrisk tolkning: kurvorna som uppfyller $y' = y/x$ ar linjer genom origo (lutning $A$)
3. Notera att $y \equiv 0$ ocksa ar en losning ($A = 0$)

---

### Demo: O7.1c -- Separabel ODE (implicit losning)

**Uppgift:** Los differentialekvationen $y' = \dfrac{x}{y}$.

**Losning:**

**Steg 1.** Separera:

$$y\,dy = x\,dx$$

**Steg 2.** Integrera:

$$\int y\,dy = \int x\,dx \implies \frac{y^2}{2} = \frac{x^2}{2} + C$$

**Steg 3.** Forenkla (multiplicera med 2, absorbera konstanten):

$$y^2 = x^2 + 2C$$

Sat $K = 2C$ (godtycklig konstant):

$$\boxed{y^2 - x^2 = K, \quad K \in \mathbb{R}}$$

Alternativ form: $y = \pm\sqrt{x^2 + K}$ (for $K \geq -x^2$).

**Kontroll (implicit derivering):** $2y \cdot y' - 2x = 0 \implies y' = \frac{x}{y}$. ✓

**Geometrisk tolkning:**
- $K > 0$: Hyperbler med $y$-axeln som langsta axel
- $K = 0$: $y = \pm x$ (linjer genom origo)
- $K < 0$: Hyperbler med $x$-axeln som langsta axel

**Nyckelkoncept:**
1. **Implicit losning** -- ibland gar det inte att losa ut $y$ explicit som funktion av $x$
2. Kontrollera genom **implicit derivering** istallet for insattning
3. Geometrisk bild hjalper for att forsta losningsfamiljens struktur

---

### (Tavlan: overgang till 2:a ordningen)

Efter demo O7.1 a-c, rita denna "ODE-karta" pa tavlan:

```
                  +--- Separabel:         y' = f(x)g(y)     [O7.1]
  ODE            |
  1:a ordningen -+--- Linjar:             y' + p(x)y = q(x) [Bevis 6]
                  |
                  +--- Exakt / annat

  ODE 2:a ord.  -+--- Konstanta koeff:    ay'' + by' + cy = f(x)
                  |     - Homogen (f=0): karakteristisk ekv.
                  |     - Inhomogen: ansats baserat pa f(x)
                  |
                  +--- (ej i denna kurs)
```

Betona: **For tentan behover ni bade separabel, linjar 1:a ord (integrerande faktor) och 2:a ord konstanta koefficienter.**

---

## Bevis 6: Metoden med integrerande faktor

> **Tentarelevans:** Forekommit 1/3 MVE740-tentor (2025-06-04). Enda ODE-beviset pa listan.

### Formellt bevis (tavlan)

**Sats.** Alla losningar till differentialekvationen

$$y' + g(x)y = h(x)$$

ges av

$$y(x) = e^{-G(x)}\int e^{G(x)} h(x)\,dx$$

dar $G(x)$ ar en primitiv funktion till $g(x)$.

**Bevis.**

**Steg 1 -- "Multiplicera med integrerande faktor"**

Lat $G(x)$ vara en primitiv funktion till $g(x)$, dvs $G'(x) = g(x)$. Multiplicera bada led i ekvationen med $e^{G(x)}$:

$$e^{G(x)} y' + e^{G(x)} g(x) y = e^{G(x)} h(x)$$

*Varfor?* Vi vill fa vansterledet pa formen "derivata av nagot", sa att vi kan integrera direkt.

**Steg 2 -- "Kann igen produktregeln"**

Observera att

$$\frac{d}{dx}\Big[e^{G(x)} \cdot y(x)\Big] = \underbrace{e^{G(x)} \cdot G'(x)}_{= e^{G(x)} g(x)} \cdot y + e^{G(x)} \cdot y' = e^{G(x)}\Big(y' + g(x)y\Big)$$

Vansterledet i Steg 1 ar alltsa exakt derivatan av $e^{G(x)} y$:

$$\frac{d}{dx}\Big[e^{G(x)} y\Big] = e^{G(x)} h(x)$$

*Varfor funkar det?* Valet $\mu(x) = e^{G(x)}$ ar det som gor $\mu' = \mu g$, dvs $\mu$ "sparar koefficienten".

**Steg 3 -- "Integrera bada led"**

$$e^{G(x)} y = \int e^{G(x)} h(x)\,dx$$

**Steg 4 -- "Los ut $y$"**

Multiplicera med $e^{-G(x)}$:

$$y(x) = e^{-G(x)} \int e^{G(x)} h(x)\,dx \qquad \square$$

### Memoreringsstruktur (for tentan)

```
STEG 1: Multiplicera med e^G            "Integrerande faktor"
STEG 2: VL = d/dx [e^G * y]             "Produktregeln baklanges"
STEG 3: Integrera                       "d/dx forsvinner"
STEG 4: Los ut y                        "Dela med e^G"
```

**Minnesregel:** *"Multiplicera, kann igen, integrera, los ut."*

**Nyckelinsikt for tentan:** Hela tricket ar att **$\mu = e^{G(x)}$ ar valdt sa att $\mu' = \mu g$**, vilket gor VL till en ren produktregel. Utan denna observation fungerar metoden inte.

---

## Rekommenderade uppgifter (full solutions)

> **OBS:** Uppgifterna ar rekonstruerade fran kursinnehall, examensformat och standardmonster
> i Blomqvists larobok. Exakta formuleringar MASTE verifieras mot boken.
> Se "Needs Textbook Verification" langst ner.

---

### Kapitel 7: Tillampade 1:a ordningens ODE (O7.17 - O7.20)

---

#### O7.17 -- Newtons avkylningslag (standardscenario)

**Uppgift:** Ett foremal med temperaturen $T_0 = 100°C$ placeras i ett rum som haller konstant temperatur $20°C$. Efter 5 minuter ar foremalets temperatur $60°C$. Bestam temperaturen som funktion av tiden.

**Losning:**

**Steg 1.** ODE (Newtons avkylningslag):

$$T'(t) = -k(T(t) - 20), \quad T(0) = 100, \quad k > 0$$

**Steg 2.** Separera och los:

$$\frac{dT}{T - 20} = -k\,dt \implies \ln|T - 20| = -kt + C_1$$

$$T(t) - 20 = Ae^{-kt} \implies T(t) = 20 + Ae^{-kt}$$

**Steg 3.** Begynnelsevillkor $T(0) = 100$:

$$20 + A = 100 \implies A = 80$$

$$T(t) = 20 + 80e^{-kt}$$

**Steg 4.** Bestam $k$ fran $T(5) = 60$:

$$60 = 20 + 80e^{-5k} \implies e^{-5k} = \frac{40}{80} = \frac{1}{2}$$

$$-5k = -\ln 2 \implies k = \frac{\ln 2}{5}$$

**Slutsvar:**

$$\boxed{T(t) = 20 + 80e^{-(\ln 2)t/5} = 20 + 80 \cdot 2^{-t/5}}$$

**Kontroll:** $T(0) = 20 + 80 = 100$ ✓, $T(5) = 20 + 80 \cdot 1/2 = 60$ ✓

---

#### O7.18 -- Radioaktivt sonderfall (exponentiell avtagande)

**Uppgift:** En radioaktiv substans har halveringstid 10 ar. Hur manga ar tar det innan endast 10% av den ursprungliga mangden ar kvar?

**Losning:**

**Steg 1.** ODE: $N'(t) = -kN$, $N(0) = N_0$.

**Steg 2.** Losning: $N(t) = N_0 e^{-kt}$.

**Steg 3.** Bestam $k$ fran halveringstiden $N(10) = N_0/2$:

$$N_0 e^{-10k} = \frac{N_0}{2} \implies e^{-10k} = \frac{1}{2} \implies k = \frac{\ln 2}{10}$$

**Steg 4.** Losning med $k$ insatt:

$$N(t) = N_0 e^{-(\ln 2)t/10} = N_0 \cdot 2^{-t/10}$$

**Steg 5.** Hitta $t$ da $N(t) = 0{,}1 \cdot N_0$:

$$N_0 \cdot 2^{-t/10} = 0{,}1 \cdot N_0 \implies 2^{-t/10} = 0{,}1$$

$$-\frac{t}{10}\ln 2 = \ln 0{,}1 = -\ln 10$$

$$\boxed{t = \frac{10 \ln 10}{\ln 2} \approx 33{,}2 \text{ ar}}$$

---

#### O7.19 -- Blandningsproblem (tank-problem)

**Uppgift:** En tank innehaller $100$ liter vatten med $5$ kg salt upplost. Ren vatten tillfors med hastigheten $2$ l/min och vatskan blandas stadigt. Blandningen laker ut ur tanken med samma hastighet. Bestam saltmangden i tanken efter $t$ minuter.

**Losning:**

**Steg 1.** Lat $Q(t)$ = saltmangd (kg) vid tiden $t$.

- Inflode av salt: $0 \text{ (ren vatten)}$
- Saltkoncentration i tanken: $\frac{Q(t)}{100}$ kg/l
- Utflode av salt: $\frac{Q(t)}{100} \cdot 2 = \frac{Q(t)}{50}$ kg/min

**Steg 2.** ODE:

$$Q'(t) = -\frac{Q(t)}{50}, \quad Q(0) = 5$$

**Steg 3.** Separabel: $\frac{dQ}{Q} = -\frac{dt}{50}$

$$\ln Q = -\frac{t}{50} + C \implies Q(t) = Ae^{-t/50}$$

**Steg 4.** Villkor $Q(0) = 5$:

$$A = 5 \implies \boxed{Q(t) = 5e^{-t/50} \text{ kg}}$$

**Kontroll:** Vid $t = 50$: $Q = 5/e \approx 1{,}84$ kg (dvs saltet minskar exponentiellt).

---

#### O7.20 -- Populationstillvaxt med begransning (logistisk ODE, forenklad)

**Uppgift:** En bakteriekultur vaxer proportionellt mot sin storlek. Vid $t = 0$ finns $200$ bakterier, efter $3$ timmar finns $800$. Nar har kulturen natt $10\,000$ bakterier?

**Losning:**

**Steg 1.** ODE: $P'(t) = kP(t)$, $P(0) = 200$.

**Steg 2.** Losning: $P(t) = P_0 e^{kt} = 200 e^{kt}$.

**Steg 3.** Bestam $k$ fran $P(3) = 800$:

$$200 e^{3k} = 800 \implies e^{3k} = 4 \implies k = \frac{\ln 4}{3} = \frac{2\ln 2}{3}$$

**Steg 4.** Hitta $t$ da $P(t) = 10\,000$:

$$200 e^{kt} = 10\,000 \implies e^{kt} = 50 \implies kt = \ln 50$$

$$\boxed{t = \frac{\ln 50}{k} = \frac{3\ln 50}{\ln 4} \approx 8{,}47 \text{ timmar}}$$

**Alternativ form:** $t = \frac{3\ln 50}{2\ln 2}$.

---

### Kapitel 7: 2:a ordningens linjara ODE med konstanta koefficienter (O7.21 - O7.22)

---

#### O7.21a -- Homogen 2:a ordningen (tva reella rotter)

**Uppgift:** Los $y'' - 5y' + 6y = 0$.

**Losning:**

**Steg 1.** Ansats $y = e^{rx}$ ger karakteristisk ekvation:

$$r^2 - 5r + 6 = 0$$

**Steg 2.** Losning:

$$r = \frac{5 \pm \sqrt{25 - 24}}{2} = \frac{5 \pm 1}{2} \implies r_1 = 3, \quad r_2 = 2$$

**Steg 3.** Tva olika reella rotter ger allman losning:

$$\boxed{y(x) = Ae^{3x} + Be^{2x}}$$

dar $A, B$ ar godtyckliga konstanter.

---

#### O7.21b -- Homogen 2:a ordningen (dubbelrot)

**Uppgift:** Los $y'' - 4y' + 4y = 0$.

**Losning:**

**Steg 1.** Karakteristisk ekvation:

$$r^2 - 4r + 4 = 0 \implies (r - 2)^2 = 0 \implies r = 2 \text{ (dubbelrot)}$$

**Steg 2.** Dubbelrot ger allman losning:

$$\boxed{y(x) = (A + Bx)e^{2x}}$$

dar $A, B$ ar godtyckliga konstanter.

**Nyckelkoncept:** Vid dubbelrot $r$ ar BADA $e^{rx}$ och $xe^{rx}$ losningar. Multiplicera med $x$ for den andra losningen.

---

#### O7.22a -- Inhomogen 2:a ordningen (polynomiellt HL)

**Uppgift:** Los $y'' - 3y' + 2y = 4x$.

**Losning:**

**Steg 1. Homogen losning.** Karakteristisk ekvation:

$$r^2 - 3r + 2 = 0 \implies (r-1)(r-2) = 0 \implies r_1 = 1, r_2 = 2$$

$$y_h = Ae^x + Be^{2x}$$

**Steg 2. Partikularlosning.** HL = $4x$ (polynom av grad 1), sa ansats:

$$y_p = Cx + D$$

Derivera: $y_p' = C$, $y_p'' = 0$.

Satt in:

$$0 - 3C + 2(Cx + D) = 4x$$
$$2Cx + (2D - 3C) = 4x$$

**Jamfor koefficienter:**
- $x$-termer: $2C = 4 \implies C = 2$
- Konstanttermer: $2D - 3C = 0 \implies 2D = 6 \implies D = 3$

$$y_p = 2x + 3$$

**Steg 3. Allman losning:**

$$\boxed{y(x) = Ae^x + Be^{2x} + 2x + 3}$$

**Kontroll:** $y_p'' - 3y_p' + 2y_p = 0 - 6 + 4x + 6 = 4x$ ✓

---

#### O7.22b -- Inhomogen 2:a ordningen (exponentiellt HL)

**Uppgift:** Los $y'' - 3y' + 2y = 5e^{3x}$.

**Losning:**

**Steg 1. Homogen losning** (samma karakt. ekv. som O7.22a):

$$y_h = Ae^x + Be^{2x}$$

**Steg 2. Partikularlosning.** HL = $5e^{3x}$. Eftersom $r = 3$ INTE ar rot till karakt. ekv., ansatter vi:

$$y_p = Ce^{3x}$$

$$y_p' = 3Ce^{3x}, \quad y_p'' = 9Ce^{3x}$$

Satt in:

$$9Ce^{3x} - 3(3Ce^{3x}) + 2Ce^{3x} = 5e^{3x}$$
$$(9C - 9C + 2C)e^{3x} = 5e^{3x}$$
$$2C = 5 \implies C = \frac{5}{2}$$

$$y_p = \frac{5}{2}e^{3x}$$

**Steg 3. Allman losning:**

$$\boxed{y(x) = Ae^x + Be^{2x} + \frac{5}{2}e^{3x}}$$

---

#### O7.22c -- Inhomogen 2:a ordningen (trigonometriskt HL)

**Uppgift:** Los $y'' + y = 2\cos x - \sin x$.

**Losning:**

**Steg 1. Homogen losning.** Karakteristisk ekvation:

$$r^2 + 1 = 0 \implies r = \pm i$$

Komplexa rotter $r = 0 \pm i \cdot 1$ ger:

$$y_h = A\cos x + B\sin x$$

**VARNING: RESONANSFALL!** HL innehaller $\cos x$ och $\sin x$ vilka BADE ar homogena losningar. Vi maste anvanda "forhojd ansats":

$$y_p = x(C\cos x + D\sin x)$$

**Steg 2. Partikularlosning:**

$$y_p' = (C\cos x + D\sin x) + x(-C\sin x + D\cos x)$$

$$y_p'' = 2(-C\sin x + D\cos x) + x(-C\cos x - D\sin x)$$

Berakna $y_p'' + y_p$:

$$y_p'' + y_p = 2(-C\sin x + D\cos x) + x(-C\cos x - D\sin x) + x(C\cos x + D\sin x)$$

De $x$-beroende termerna cancellerar:

$$y_p'' + y_p = 2(-C\sin x + D\cos x) = 2D\cos x - 2C\sin x$$

Jamfor med HL = $2\cos x - \sin x$:

$$2D = 2 \implies D = 1, \quad -2C = -1 \implies C = \frac{1}{2}$$

$$y_p = x\left(\frac{1}{2}\cos x + \sin x\right)$$

**Steg 3. Allman losning:**

$$\boxed{y(x) = A\cos x + B\sin x + \frac{x}{2}\cos x + x\sin x}$$

**Nyckelkoncept (RESONANS):** Nar HL innehaller en term som ar homogen losning, multiplicera ansatsen med $x$ (eller $x^2$ vid dubbelrot-resonans).

---

#### O7.22d -- Inhomogen 2:a ordningen (blandad HL -- superposition)

**Uppgift:** Los $y'' - y = x + e^{2x}$.

**Losning:**

**Steg 1. Homogen losning.** Karakteristisk ekvation:

$$r^2 - 1 = 0 \implies r = \pm 1$$

$$y_h = Ae^x + Be^{-x}$$

**Steg 2. Superposition:** HL har tva delar. Los $y_{p,1}$ for $x$ och $y_{p,2}$ for $e^{2x}$, summera.

**Del 1: $y'' - y = x$**. Ansats $y_{p,1} = Cx + D$:
$$y_{p,1}' = C, \quad y_{p,1}'' = 0$$
$$0 - (Cx + D) = x \implies -Cx - D = x$$
$$\implies C = -1, D = 0 \implies y_{p,1} = -x$$

**Del 2: $y'' - y = e^{2x}$**. Ansats $y_{p,2} = Ee^{2x}$ (notera: $r = 2$ ar INTE homogen rot):
$$y_{p,2}'' = 4Ee^{2x}$$
$$4Ee^{2x} - Ee^{2x} = e^{2x} \implies 3E = 1 \implies E = \frac{1}{3}$$
$$y_{p,2} = \frac{1}{3}e^{2x}$$

**Steg 3. Allman losning (superposition):**

$$\boxed{y(x) = Ae^x + Be^{-x} - x + \frac{1}{3}e^{2x}}$$

**Nyckelkoncept (SUPERPOSITION):** Om HL = $f_1(x) + f_2(x)$, los separat for varje del och addera.

---

### Kapitel 7: Tillampad 2:a ordningen (O7.23)

---

#### O7.23 -- Harmonisk svangning / Pendel

**Uppgift:** En matematisk pendel uppfyller (efter linjarisering for sma vinklar)

$$y'' + \omega^2 y = 0, \quad \omega > 0$$

dar $y(t)$ ar vinkeln fran jamviktslaget. Vid $t = 0$ slapps pendeln fran vinkeln $y_0 > 0$ med vinkelhastigheten 0. Bestam $y(t)$.

**Losning:**

**Steg 1.** Karakteristisk ekvation:

$$r^2 + \omega^2 = 0 \implies r = \pm i\omega$$

**Steg 2.** Komplexa rotter $r = 0 \pm i\omega$ ger:

$$y(t) = A\cos(\omega t) + B\sin(\omega t)$$

**Steg 3.** Anvand begynnelsevillkoren:

- $y(0) = y_0$: $A \cdot 1 + B \cdot 0 = y_0 \implies A = y_0$
- $y'(t) = -A\omega\sin(\omega t) + B\omega\cos(\omega t)$
- $y'(0) = 0$: $-A\omega \cdot 0 + B\omega \cdot 1 = 0 \implies B = 0$

**Slutsvar:**

$$\boxed{y(t) = y_0 \cos(\omega t)}$$

**Tolkning:** Pendeln svangar med amplitud $y_0$, vinkelfrekvens $\omega$, och period $T = \frac{2\pi}{\omega}$.

**Alternativ version** (se MVE740 2025-06-04 uppg 6): Om pendeln passerar jamviktslaget ($y(0) = 0$) med vinkelhastigheten $\pi$ rad/s, da blir $A = 0$, $B = \pi/\omega$, och $y(t) = \frac{\pi}{\omega}\sin(\omega t)$.

---

## Teknikoversikt for tentaniva

### 1. Differentialekvationer -- strategikarta for tentan

```
  Ar det 1:a eller 2:a ordningen?
        |
        +--- 1:a (ett y') --> Kan det separeras?
        |                       |
        |                       +--- Ja: separabel, integrera bada sidor
        |                       +--- Nej: linjart? -> integrerande faktor
        |
        +--- 2:a (ett y'') --> Konstanta koefficienter (ay'' + by' + cy = f)?
                                 |
                                 +--- Ja: karakt. ekv. -> y_h, sen ansats -> y_p
                                 +--- Nej: (inte i denna kurs)
```

### 2. Linjara 1:a ordningen (integrerande faktor)

**Form:** $y' + p(x)y = q(x)$

**Algoritm:**
1. Integrerande faktor: $\mu(x) = e^{\int p(x)\,dx}$
2. Multiplicera: $(\mu y)' = \mu q$
3. Integrera: $\mu y = \int \mu q\,dx + C$
4. Los ut: $y = \frac{1}{\mu}\left(\int \mu q\,dx + C\right)$

**Vanliga integrerande faktorer:**

| $p(x)$ | $\mu(x)$ | Exempel |
|---------|----------|---------|
| $a$ (konstant) | $e^{ax}$ | $y' + 3y = \ldots \to \mu = e^{3x}$ |
| $a/x$ | $x^a$ (for $x > 0$) | $y' + 2y/x = \ldots \to \mu = x^2$ |
| $2x$ | $e^{x^2}$ | $y' + 2xy = \ldots \to \mu = e^{x^2}$ |
| $-1/x$ | $1/x$ | $y' - y/x = \ldots \to \mu = 1/x$ |

### 3. 2:a ordningen, konstanta koefficienter (NY TEKNIK)

**Form:** $ay'' + by' + cy = f(x)$

**Algoritm (TVA STEG):**

**Steg A: Los den homogena ($f(x) = 0$):**

Karakteristisk ekvation: $ar^2 + br + c = 0$

Beroende pa diskriminanten $\Delta = b^2 - 4ac$:

| Rotter | $y_h$ |
|---------|-------|
| Tva olika reella ($r_1 \neq r_2$) | $Ae^{r_1 x} + Be^{r_2 x}$ |
| Dubbelrot ($r_1 = r_2 = r$) | $(A + Bx)e^{rx}$ |
| Komplexa ($r = \alpha \pm i\beta$) | $e^{\alpha x}(A\cos\beta x + B\sin\beta x)$ |

**Steg B: Hitta partikularlosning $y_p$ for det inhomogena ledet $f(x)$:**

Ansats baserat pa $f(x)$:

| $f(x)$ | Ansats $y_p$ |
|--------|--------------|
| Polynom av grad $n$ | Polynom av grad $n$ (alla koefficienter) |
| $ae^{kx}$ | $Ce^{kx}$ (om $k$ EJ homogen rot) |
| $a\cos(kx)$ eller $a\sin(kx)$ | $C\cos(kx) + D\sin(kx)$ |
| $ae^{\alpha x}\cos(\beta x)$ | $e^{\alpha x}(C\cos\beta x + D\sin\beta x)$ |

**RESONANSREGEL:** Om ansatsen redan finns i $y_h$, multiplicera med $x$ (eller $x^2$ vid dubbelrot).

**SUPERPOSITIONSPRINCIP:** Om $f = f_1 + f_2$, los separat och addera $y_p = y_{p,1} + y_{p,2}$.

**Slutsvar:** $y = y_h + y_p$.

### 4. Tillampade ODE -- checklista

Nar du moter ett textproblem:
1. **Las noga:** Vilken storhet andras? Vad ar den beroende variabeln?
2. **Formulera ODE:** "Andringshastigheten proportionell mot X" = $y' = kX$. "Proportionell mot skillnaden" = Newton.
3. **Identifiera typ:** Separabel eller linjar?
4. **Los:** Anvand standardmetoden.
5. **Anvand villkoren:** Begynnelsevarden bestammer konstanten.
6. **Svara pa fragan:** Vad soks ursprungligen?

**Vanliga typer:**

| Scenario | ODE | Metod |
|----------|-----|-------|
| Newtons avkylningslag | $T' = -k(T - T_{\infty})$ | Separabel |
| Exponentiell tillvaxt | $P' = kP$ | Separabel |
| Radioaktivt sonderfall | $N' = -kN$ | Separabel |
| Blandningsproblem | $Q' = -cQ$ (vid ren inflode) | Separabel |
| Harmonisk svangning | $y'' + \omega^2 y = 0$ | 2:a ord. konst. koeff. |

---

## Good to Know

### Viktiga observationer for denna vecka

- **Sista "nya material"-veckan!** V19-20 ar repetition och gamla tentor. Detta ar sista chansen att introducera 2:a ordningens ODE.

- **Valborg (30/4):** Kontrollera att 08:00-sessionen verkligen kors. Om inte, fordela innehallet pa repetitionsveckorna.

- **Fredag 2 maj:** Ingen session (1:a maj-effekt).

### Tentarelevanta insikter

- **2:a ordningens ODE ar OUNDVIKLIG pa tentan:** 3/3 MVE740-tentor har en delfraga 4c som testar detta. Alla tre RHS-typer (polynom, exp, trig) har forekommit.

- **Resonansfallet** (O7.22c-typ) ar den viktigaste "fallgropen". Ansatsen $y_p = C\cos x + D\sin x$ fungerar INTE om $\cos x, \sin x \in y_h$. Mastra detta.

- **Komplexa rotter** ar standard -- kom ihag att rot $r = \alpha + i\beta$ ger $e^{\alpha x}(A\cos\beta x + B\sin\beta x)$.

- **Integrerande faktor som bevis** (Bevis 6) har forekommit 1/3 MVE740-tentor. Studenterna bor kunna det strukturellt.

- **Tillampade problem** (Newton, tillvaxt, svangning) ar 4p pa varje tenta. Trana pa att GA FRAN TEXT TILL ODE -- det ar dar studenter snubblar.

### Vanliga fallgropar for studenter

1. **Glomma multiplicera med $x$ vid resonans.** Ansatsen $Ce^{rx}$ ger 0 om $r$ ar homogen rot.
2. **Felplacerade tecken i karakt. ekvationen.** $y'' - 3y' + 2y = 0$ ger $r^2 - 3r + 2 = 0$ (OBS: samma tecken som i ODE).
3. **Blanda ihop separabel och linjar.** Om ekvationen ar BADE separabel och linjar, anvand separabel (snabbare).
4. **Glomma absolutbeloppet i $\ln|y|$** vid separabla ekvationer.
5. **Superposition-missforstand:** Partikularlosningar kan INTE adderas om ODE ar olinjar.

### Kopplingar till tidigare veckor

- **V13:** Aritmetiska/geometriska sekvenser -- anvands inte direkt, men sumformler dyker upp i Riemann-sammanhang.
- **V14-17:** Integraltekniker -- ABSOLUT NODVANDIGT for integrerande faktor-metoden.
- **V16:** Partialintegration -- kommer tillbaka i 2:a ord ODE med $xe^{rx}$-typiska HL.
- **V19-20:** Repetition. Anvand tentafragor pa ODE som repetitionsmaterial.

---

## Notes for Samuel

### Pedagogiska prioriteringar for RO 9

1. **Satsa INTE for mycket tid pa O7.1 a-c** -- de ar bara warm-up. 25 min totalt.
2. **Fokusera pa att introducera 2:a ordningen** -- detta ar nyckeln for tentan.
3. **Visa Bevis 6 om tiden finns** -- 20 min minimum for en ordentlig genomgang.
4. **Avsluta med en tillimpad uppgift** -- studenter lar sig bast genom konkreta exempel.

### Tidsplanering om 2:a ordningen tar langre tid

Om 2:a ordningen kanns svart kan du hoppa bevisgenomgang och istallet:
- 15 min: Demo O7.22a (polynomiellt HL -- enklaste 2:a ord)
- 15 min: Demo O7.22b (exponentiellt HL -- vanligast pa tentan)
- 10 min: Kort visa vad som hander vid trigonometriskt HL (O7.22c)

Beviset kan istallet tas upp i v19 som repetition.

### Duggor-paminnelse

- Deadline 14 maj (sista sessionen)
- 4 duggor ger upp till 3 bonuspoäng
- Paminn studenter att kolla Mobius -- manga saknar fortfarande poang

### Framtida sessioner (v19-20)

- **V19 (RO 10, RO 11):** Repetition, gamla tentor. Demo O7.11 ab, O7.12 cd, O7.15 (v10); O7.18 ab, O7.22 cd (v11). Planera gamla tentor lag.
- **V20 (RO 12):** Gamla tentor. Sista sessionen (14 maj). Fokus pa tentaforberedelse.

### Specifikt for denna session

- Eftersom 30/4 ar Valborg, **forbered ett kortare upplagg (60-75 min)** som kan utokas om sessionen blir full tid. Kortversion:
  - 5 min: Oversikt
  - 20 min: O7.1 a-c (snabbt)
  - 15 min: 2:a ordningen -- enbart homogena (karakt. ekv.)
  - 20 min: Inhomogena med olika HL
  - 5 min: Fragor

- **Demosuppgifter att prioritera om tiden ar knapp:**
  1. O7.1a (separabel med ln|y|)
  2. O7.22a (2:a ord, polynomiellt HL)
  3. O7.22b (2:a ord, exponentiellt HL) -- OM tid finns
  4. Bevis 6 -- OM tid finns

---

## Needs Textbook Verification

**VIKTIGT:** Foljande uppgifter ar rekonstruerade fran kursinnehall och tentamonster. Exakta formuleringar kan skilja sig fran Blomqvists bok. Verifiera mot boken fore sessionen.

| Uppgift | Vad som behover kontrolleras | Konfidens |
|---------|------------------------------|-----------|
| O7.1 a | ODE-formuleringen $y' = xy$ | HOG (losten i v17 ocksa) |
| O7.1 b | ODE-formuleringen $y' = y/x$ | HOG (losten i v17 ocksa) |
| O7.1 c | ODE-formuleringen $y' = x/y$ | HOG (losten i v17 ocksa) |
| **O7.1 a-c vs recommended i v17** | O7.1 abcd var rekommenderade i vecka 17, och O7.1 a-c ar demouppgifter i vecka 18. **Kontrollera om lararen menat Ö7.21 a-c (2:a ord) istallet.** | **LAG / OSAKER** |
| O7.17 | Troligen avkylning eller tillvaxt. Konkreta temperaturer/tider behover verifieras. | Medel |
| O7.18 | Troligen sonderfall eller halveringstid. | Medel |
| O7.19 | Troligen blandningsproblem. Konkreta volymer/flaken behover verifieras. | LAg-Medel |
| O7.20 | Troligen tillvaxt. | Medel |
| O7.21 ab | Troligen homogena 2:a ord ODE. Konkreta koefficienter behover verifieras. | Medel |
| O7.22 abcd | Troligen inhomogena 2:a ord ODE med olika RHS. Konkreta uppgifter maste verifieras. | LAg-Medel |
| O7.23 | Troligen tillampad 2:a ord (svangning, fjader, pendel). | Medel |

**Sarskilt viktigt att kontrollera:**

1. **O7.1 a-c som demouppgifter** -- Detta ar samma problem som var rekommenderade i v17. Troligen ar det antingen:
   - (a) En medveten repetition/formalization med warm-up karaktar
   - (b) En felskrivning i TEACHING-PLAN.md och ska vara Ö7.21 a-c (2:a ordningen)
   - (c) Refererar till en annan numrering/utgava av boken

   **Fraga Samuel att bekrafta med kurs-PM eller direkt i boken fore sessionen.**

2. **Recommended Ö7.17-23** ar alla rekonstruerade. Samuel bor kontrollera boken for exakta formuleringar innan sessionen. Losningsteknikerna (separabel, linjar 1:a ord, 2:a ord konst. koeff., ansats, superposition, resonans) stammer oavsett exakt uppgiftstext.

3. **Bevis 6 (integrerande faktor)** -- Beviset i detta dokument matchar exakt Bevislista MVE740 VT25. HOG konfidens.

**Strategi:** Alla losningstekniker och bevis ar korrekta oavsett exakta uppgiftsformuleringar. Kontrollera specifika ODE-formuleringar, begynnelsevarden och konstanter mot boken. Koncept och metod ar det viktiga.
