# Bevisguide -- MVE740 Matematik del D, VT25

> Komplett guide till alla 6 bevis pa Bevislistan.
> Varje bevis presenteras med intuition, visuellt diagram, minnessteg och formellt bevis.

---

## Innehall

| # | Bevis | Avsnitt | Tentafrekvens |
|---|-------|---------|---------------|
| 1 | [Formeln for en aritmetisk summa](#1-formeln-for-en-aritmetisk-summa) | 1.2, s.8 | Medel |
| 2 | [Formeln for en geometrisk summa](#2-formeln-for-en-geometrisk-summa) | 1.2, s.10 | Medel |
| 3 | [Konvergent serie => termerna -> 0](#3-satsen-om-termerna-i-en-konvergent-serie) | 1.3, s.16 | Medel |
| 4 | [Analysens huvudsats](#4-analysens-huvudsats) | 3.4, s.75 | **HOG (2/3 tentor)** |
| 5 | [Insattningsformeln](#5-insattningsformeln) | 3.4, s.76 | Medel-hog |
| 6 | [Metoden med integrerande faktor](#6-metoden-med-integrerande-faktor) | 7.3, s.171 | Medel |

---

## 1. Formeln for en aritmetisk summa

**Kallfil:** `course_files_export/MVE740 VT25/Bevislista MVE740 VT25.pdf`, bevis 1
**Bokref:** Avsnitt 1.2, sida 8
**Tentafrekvens:** Medel

---

### Intuition -- "Varfor fungerar det?"

Tank dig att du ska lagga ihop talen 1 + 2 + 3 + ... + 100. Istallet for att rakna fran borjan, skriv summan tva ganger -- en gang framlanges och en gang baklanges. Da bildar varje par (forsta + sista, andra + nast sista, osv.) *exakt samma summa*. Du far n sadana par, sa totalsumman ar dubbla vad du soker. Dela med 2 och du ar klar. Det ar som att "vika" en tallinje pa mitten -- varje vikning ger samma varde.

---

### Visuellt diagram

```
  FRAMLANGES:    a1      a1+d    a1+2d   ...   a1+(n-2)d   a1+(n-1)d = an
                 |        |        |               |            |
  BAKLANGES:     an      an-d    an-2d   ...   an-(n-2)d   an-(n-1)d = a1
                 |        |        |               |            |
                 v        v        v               v            v
  SUMMA:       a1+an   a1+an    a1+an   ...     a1+an        a1+an
               '--------------------------------------------'
                           n stycken (a1 + an)

  Vikning:
                a1 ---- a2 ---- a3 ---- ... ---- an
                 \                                /
                  \          VIKER               /
                   \                            /
                    +---> varje par = a1 + an
                          antal par = n
                          2 * sn = n(a1 + an)
```

---

### Minnessteg

```
STEG 1: Skriv summan tva ganger      "Dubbelskrivning"
  sn = a1 + (a1+d) + ... + an
  sn = an + (an-d) + ... + a1

STEG 2: Addera rad for rad            "Varje par = a1 + an"
  2sn = (a1+an) + (a1+an) + ... + (a1+an)  =  n(a1 + an)

STEG 3: Dela med 2                    "Halva dubbelkakan"
  sn = n * (a1 + an) / 2

STEG 4: Satt in an = a1 + (n-1)d      "Skriv om med d"
  sn = n * (2a1 + (n-1)d) / 2
```

---

### Formellt bevis

**Sats.** *Om $(a_n)_{n=1}^{\infty}$ ar en aritmetisk talfoljd med differens $d$ sa ar*

$$\sum_{k=1}^{n} a_k = n \cdot \frac{a_1 + a_n}{2} = n \cdot \frac{2a_1 + (n-1)d}{2}.$$

**Bevis.** Eftersom $(a_n)$ ar aritmetisk galler $a_k = a_1 + (k-1)d$ for alla $k$.

Lat $s_n$ beteckna summan. Skriv den framlanges och baklanges och addera:

$$s_n = a_1 + (a_1 + d) + (a_1 + 2d) + \dots + (a_1 + (n-1)d)$$

$$s_n = a_n + (a_n - d) + (a_n - 2d) + \dots + (a_n - (n-1)d)$$

$$2s_n = (a_1 + a_n) + (a_1 + a_n) + \dots + (a_1 + a_n) = n(a_1 + a_n)$$

Darfor ar $s_n = n \cdot \frac{a_1 + a_n}{2}$. Insattning av $a_n = a_1 + (n-1)d$ ger

$$s_n = \frac{n}{2}(a_1 + a_1 + (n-1)d) = n \cdot \frac{2a_1 + (n-1)d}{2}. \quad \square$$

---

### Ovningsprompt

> Skriv upp summan $s_n = \sum_{k=1}^{n} a_k$ for en aritmetisk talfoljd. Borja med att skriva summan tva ganger (framlanges och baklanges). Harifran -- kan du harleda formeln?

---

## 2. Formeln for en geometrisk summa

**Kallfil:** `course_files_export/MVE740 VT25/Bevislista MVE740 VT25.pdf`, bevis 2
**Bokref:** Avsnitt 1.2, sida 10
**Tentafrekvens:** Medel

---

### Intuition -- "Varfor fungerar det?"

Tank dig att du multiplicerar hela summan med $(1 - q)$. Da far varje term en "tvillingterm" med negativt tecken som ar *exakt nasta term* i summan. Nastan allt tar ut varandra som dominobrickor -- det enda som overlever ar den forsta termen och den sista (med negativt tecken). Det ar som en teleskoperande kikare: allt i mitten kollapsar.

---

### Visuellt diagram

```
  Summan:       a1    + a1*q   + a1*q^2  + a1*q^3  + ... + a1*q^(n-1)

  Multiplicera med (1-q):

  +1 * summa:   a1    + a1*q   + a1*q^2  + a1*q^3  + ... + a1*q^(n-1)
  -q * summa:        - a1*q   - a1*q^2  - a1*q^3  - ... - a1*q^(n-1) - a1*q^n
               -------|--------|---------|---------|------|-----------|--------
  Resultat:     a1    |   0    |    0    |    0    | ...  |     0     | -a1*q^n

  TELESKOPERING:
      +a1*q   och  -a1*q    => 0   (tar ut varandra!)
      +a1*q^2 och  -a1*q^2  => 0   (tar ut varandra!)
      ...alla mellantermer forsvinner...

      Kvar:  a1 - a1*q^n  =  a1(1 - q^n)

  Darfor:  (1-q) * sn = a1(1-q^n)
           sn = a1 * (1-q^n) / (1-q)
```

---

### Minnessteg

```
STEG 1: Bryt ut a1                       "Faktorisera"
  sn = a1(1 + q + q^2 + ... + q^(n-1))

STEG 2: Multiplicera med (1-q)/(1-q)     "Smart etta"
  sn = a1 * (1-q)/(1-q) * (1 + q + ... + q^(n-1))

STEG 3: Distribuera (1-q) over summan    "Teleskopera"
  (1-q)(1 + q + ... + q^(n-1)) = 1 - q^n

STEG 4: Skriv svaret                     "Allt som ar kvar"
  sn = a1 * (1 - q^n) / (1 - q)
```

---

### Formellt bevis

**Sats.** *Om $(a_n)_{n=1}^{\infty}$ ar en geometrisk talfoljd med kvoten $q \neq 1$ sa ar*

$$\sum_{k=1}^{n} a_k = \sum_{k=1}^{n} a_1 q^{k-1} = \frac{a_1 - a_{n+1}}{1-q} = a_1 \cdot \frac{1 - q^n}{1 - q}.$$

**Bevis.** Skriv ut summan och multiplicera med $1 = \frac{1-q}{1-q}$:

$$\sum_{k=1}^{n} a_1 q^{k-1} = a_1(1 + q + q^2 + \dots + q^{n-1})$$

$$= a_1 \cdot \frac{1-q}{1-q} \cdot (1 + q + q^2 + \dots + q^{n-1})$$

$$= a_1 \cdot \frac{1}{1-q} \cdot (1 + q + q^2 + \dots + q^{n-1} - q - q^2 - \dots - q^n)$$

$$= a_1 \cdot \frac{1}{1-q} \cdot (1 - q^n) = a_1 \cdot \frac{1 - q^n}{1 - q} = \frac{a_1 - a_{n+1}}{1-q},$$

dar vi i sista steget anvant att $a_k = a_1 q^{k-1}$ ger $a_{n+1} = a_1 q^n$. $\square$

---

### Ovningsprompt

> Skriv den geometriska summan $s_n = a_1 + a_1 q + \dots + a_1 q^{n-1}$. Multiplicera med "den smarta ettan" $(1-q)/(1-q)$ och visa att alla mellantermer tar ut varandra.

---

## 3. Satsen om termerna i en konvergent serie

**Kallfil:** `course_files_export/MVE740 VT25/Bevislista MVE740 VT25.pdf`, bevis 3
**Bokref:** Avsnitt 1.3, sida 16
**Tentafrekvens:** Medel

---

### Intuition -- "Varfor fungerar det?"

Om en oandlig serie konvergerar mot ett tal $s$, sa narmar sig delsummorna $s_n$ och $s_{n-1}$ *bada* samma varde $s$ nar $n$ blir stort. Men skillnaden mellan tva pa varandra foljande delsummor ar ju precis den n:te termen! Sa $a_n = s_n - s_{n-1} \to s - s = 0$. Tank pa det som att om du narmar dig ett mal, sa maste dina steg bli allt kortare.

---

### Visuellt diagram

```
  Delsummor narmar sig gransen s:

  s1          s2       s3    s4  s5 s6      s
  |-----------|--------|-----|---|--|---->   *
  |           |        |     |   |  |
  |<-- a1 --->|        |     |   |  |
              |<- a2 ->|     |   |  |
                       |<a3->|   |  |
                             |a4>|  |
                                 |a5|
                                    ~0

  Stegen (= termerna) maste krympa mot 0:

  a1  ████████████
  a2  ████████
  a3  █████
  a4  ███
  a5  ██
  a6  █
  ...  -> 0

  Algebraiskt:
      an  =  sn  -  s(n-1)
       |      |        |
       v      v        v
       0  =   s   -    s         (nar n -> oo)
```

---

### Minnessteg

```
STEG 1: Definiera delsumman          "sn = summan av de n forsta"
  sn = a1 + a2 + ... + an

STEG 2: Skriv an som skillnad        "Plocka ut sista termen"
  an = sn - s(n-1)

STEG 3: Tag gransen                  "Bada -> s"
  lim an = lim sn - lim s(n-1) = s - s = 0
```

---

### Formellt bevis

**Sats.** *Om serien $\sum_{k=1}^{\infty} a_k$ ar konvergent sa galler att $\lim_{n \to \infty} a_n = 0$.*

**Bevis.** Lat $s_n = \sum_{k=1}^{n} a_k$ beteckna seriens $n$:te delsumma. Da ar

$$s_n = a_1 + a_2 + \dots + a_{n-1} + a_n = s_{n-1} + a_n \iff a_n = s_n - s_{n-1}.$$

Att serien ar konvergent betyder att $\lim_{n \to \infty} s_n = s$ for nagot tal $s \in \mathbb{R}$. Da galler aven att $\lim_{n \to \infty} s_{n-1} = s$, och alltsa blir

$$\lim_{n \to \infty} a_n = \lim_{n \to \infty} (s_n - s_{n-1}) = s - s = 0,$$

vilket skulle visas. $\square$

---

### Ovningsprompt

> Borja med definitionen $s_n = \sum_{k=1}^n a_k$. Uttryck $a_n$ som en skillnad av tva delsummor. Vad hander nar du tar gransen om serien konvergerar?

---

## 4. Analysens huvudsats

**Kallfil:** `course_files_export/MVE740 VT25/Bevislista MVE740 VT25.pdf`, bevis 4
**Bokref:** Avsnitt 3.4, sida 75
**Tentafrekvens:** **HOG -- forekommit pa ca 2 av 3 tentor. PRIORITERA DETTA BEVIS.**

---

### Intuition -- "Varfor fungerar det?"

Funktionen $F(x)$ mater arean under kurvan $f$ fran $a$ till $x$. Nar du okar $x$ med ett litet $h$, laggs det till en tunn remsa med bredd $h$ och ungefar hojd $f(x)$. Alltsa ar okningen $F(x+h) - F(x) \approx h \cdot f(x)$. Dela med $h$ och lat $h \to 0$, sa far du att $F'(x) = f(x)$. Derivatan av areafunktionen ar den ursprungliga funktionen -- arean vaxer med hastigheten $f(x)$.

---

### Visuellt diagram

```
        f(t)
        ^
        |        .......*****.
        |      **       |    |***
        |    **         |    |   **
        |   *           | f(x)    *
        |  *            |    |     *
        | *    AREA     |    |      *
        |*   = F(x)     | h  |       *
        *///////////////|////|        *
        +------|--------|----|---------+---> t
               a        x  x+h        b

                         |<->|
                          Tunn remsa:
                          area ~= h * f(x)

        F(x+h) - F(x) = integr. fran x till x+h av f(t)dt
                       = h * f(xi)      (medelv.satsen, xi i [x, x+h])

        F'(x) = lim    F(x+h) - F(x)   = lim  h*f(xi)  = lim f(xi) = f(x)
                h->0        h             h->0    h       h->0
                                                           (xi -> x, f kont.)
```

---

### Minnessteg

```
STEG 1: Derivatans definition               "Borja med definitionen"
  F'(x) = lim [F(x+h) - F(x)] / h
          h->0

STEG 2: Berakna taljaren                    "Dela upp integralen"
  F(x+h) - F(x) = int_a^{x+h} f(t)dt - int_a^x f(t)dt = int_x^{x+h} f(t)dt

STEG 3: Anvand medelvardesatsen             "Medelvardesatsen raddare"
  int_x^{x+h} f(t)dt = f(xi) * h    dar xi i [x, x+h]

STEG 4: Satt in och forenkla                "h forkortas, xi -> x"
  F'(x) = lim h*f(xi)/h = lim f(xi) = f(x)
          h->0             h->0
  (xi -> x nar h -> 0, och f kontinuerlig => f(xi) -> f(x))
```

---

### Formellt bevis

**Sats.** *Antag att $f$ ar en kontinuerlig funktion pa det slutna intervallet $[a,b]$, och definiera funktionen $F$ pa $[a,b]$ genom*

$$F(x) = \int_a^x f(t)\,dt.$$

*Da ar $F$ deriverbar och en primitiv funktion till $f$, det vill saga $F'(x) = f(x)$.*

**Bevis.** Enligt definitionen av derivata ar

$$F'(x) = \lim_{h \to 0} \frac{F(x+h) - F(x)}{h}.$$

Vi studerar taljaren:

$$F(x+h) - F(x) = \int_a^{x+h} f(t)\,dt - \int_a^x f(t)\,dt = \int_a^x f(t)\,dt + \int_x^{x+h} f(t)\,dt - \int_a^x f(t)\,dt = \int_x^{x+h} f(t)\,dt.$$

Enligt integralkalkylens medelvardesats finns det ett tal $\xi \in [x, x+h]$ (som beror pa $h$) sadant att

$$\int_x^{x+h} f(t)\,dt = f(\xi) \cdot ((x+h) - x) = h \cdot f(\xi),$$

och eftersom $x \leq \xi \leq x+h$ maste $\xi \to x$ da $h \to 0$. Eftersom $f$ ar kontinuerlig medfor detta att $f(\xi) \to f(x)$ da $h \to 0$. Vi far

$$F'(x) = \lim_{h \to 0} \frac{F(x+h) - F(x)}{h} = \lim_{h \to 0} \frac{h \cdot f(\xi)}{h} = \lim_{h \to 0} f(\xi) = f(x),$$

vilket skulle visas. $\square$

---

### Ovningsprompt

> Definiera $F(x) = \int_a^x f(t)\,dt$. Borja med derivatans definition. Visa att taljaren $F(x+h)-F(x)$ kan skrivas som en integral over $[x, x+h]$. Anvand sedan integralkalkylens medelvardesats for att fa $F'(x) = f(x)$.

---

## 5. Insattningsformeln

**Kallfil:** `course_files_export/MVE740 VT25/Bevislista MVE740 VT25.pdf`, bevis 5
**Bokref:** Avsnitt 3.4, sida 76
**Tentafrekvens:** Medel-hog

---

### Intuition -- "Varfor fungerar det?"

Fran analysens huvudsats vet vi att $\int_a^x f(t)\,dt$ ar EN primitiv funktion till $f$. Men om $F(x)$ ar nagon ANNAN primitiv funktion, sa kan de bara skilja sig med en konstant $C$. Satt in $x = a$ for att ta reda pa vad $C$ ar (integralen fran $a$ till $a$ ar 0!). Sedan satter du in $x = b$ och far svaret. Det ar som att du har tva klockor som gar lika snabbt -- skillnaden mellan dem ar alltid densamma.

---

### Visuellt diagram

```
  Tva primitiva funktioner till f(x):

        ^
        |     int_a^x f(t)dt          F(x)
        |         /                    /
        |        /       C            /     <- skiljer sig med konstant C
        |       /    <------->       /
        |      /                    /
        |     /                    /
        |    /                    /
        +---|----|-----------|---------+---> x
            a    |           b

  Vid x = a:
      F(a) + C = int_a^a f(t)dt = 0
      => C = -F(a)

  Vid x = b:
      int_a^b f(t)dt = F(b) + C = F(b) - F(a)

  SLUTSATS:
  +------------------------------------------+
  |  int_a^b f(x)dx  =  F(b) - F(a)         |
  +------------------------------------------+
```

---

### Minnessteg

```
STEG 1: Huvudsatsen ger en primitiv        "Vi har redan en"
  int_a^x f(t)dt  ar en primitiv funktion till f(x)

STEG 2: Tva primitiver skiljer en konstant  "Plussa pa C"
  F(x) + C = int_a^x f(t)dt

STEG 3: Bestam C genom x = a               "Integral fran a till a = 0"
  F(a) + C = 0  =>  C = -F(a)

STEG 4: Satt in x = b                      "Slutresultatet"
  int_a^b f(t)dt = F(b) - F(a)
```

---

### Formellt bevis

**Sats.** *Antag att funktionen $f$ ar kontinuerlig i $[a,b]$ och att $F(x)$ ar en primitiv funktion till $f(x)$. Da galler att*

$$\int_a^b f(x)\,dx = F(b) - F(a).$$

**Bevis.** Enligt analysens huvudsats ar $\int_a^x f(t)\,dt$ en primitiv funktion till $f(x)$. Eftersom tva primitiva funktioner enbart kan skilja sig at med en konstant galler att

$$F(x) + C = \int_a^x f(t)\,dt$$

for nagon konstant $C$. Insattning av $x = a$ ger

$$F(a) + C = \int_a^a f(t)\,dt = 0 \iff C = -F(a),$$

vilket ger att

$$\int_a^x f(t)\,dt = F(x) + C = F(x) - F(a).$$

Insattning av $x = b$ ger darefter att

$$\int_a^b f(t)\,dt = F(b) - F(a) \iff \int_a^b f(x)\,dx = F(b) - F(a). \quad \square$$

---

### Ovningsprompt

> Du vet fran analysens huvudsats att $\int_a^x f(t)dt$ ar en primitiv till $f$. Om $F(x)$ ar en annan primitiv, hur skiljer de sig? Bestam konstanten genom att satta $x = a$, sedan $x = b$.

---

## 6. Metoden med integrerande faktor

**Kallfil:** `course_files_export/MVE740 VT25/Bevislista MVE740 VT25.pdf`, bevis 6
**Bokref:** Avsnitt 7.3, sida 171
**Tentafrekvens:** Medel

---

### Intuition -- "Varfor fungerar det?"

Vi har ekvationen $y' + g(x)y = h(x)$ och vill losa den, men vansterledet ar brokigt. Tricket ar att multiplicera bada led med en speciellt vald funktion $e^{G(x)}$ (dar $G$ ar en primitiv till $g$). Da omvandlas vansterledet pa magiskt vis till derivatan av en enda produkt: $\frac{d}{dx}[e^{G(x)} \cdot y]$. Nar vansterledet ar en ren derivata kan vi bara integrera bada sidor och losa ut $y$. Det ar som att hitta ratt "nyckel" ($e^{G(x)}$) som laser upp ekvationen.

---

### Visuellt diagram

```
  PROBLEMET:     y' + g(x)*y = h(x)        (rorig vansterleds-form)

  NYCKELN:       Multiplicera med e^{G(x)}  dar G'(x) = g(x)

                 e^G * y'  +  e^G * g(x) * y  =  e^G * h(x)
                 '--------v---------'
                          |
                 PRODUKTREGELN BAKLANGES:
                 d/dx [e^G * y] = e^G * y' + e^G * G' * y
                                = e^G * y' + e^G * g(x) * y   (ty G'=g)

  RESULTAT:      d/dx [e^G * y]  =  e^G * h(x)     (ren derivata = ngt)

  INTEGRERA:     e^G * y = int e^G * h(x) dx

  LOS UT y:      y = e^{-G} * int e^G * h(x) dx


  Schematiskt:
  +------------------+       +------------------+       +------------------+
  | y' + g(x)y = h(x)| --*-->| d/dx[e^G * y]    | ---->| y = e^{-G} *     |
  | (svart att losa) |  |    | = e^G * h(x)     |  int | int e^G*h(x) dx  |
  +------------------+  |    | (ren derivata!)  |       +------------------+
                         |    +------------------+
                   Multiplicera
                   med e^{G(x)}
```

---

### Minnessteg

```
STEG 1: Identifiera g(x) och hitta G(x)       "Primitivet till g"
  G(x) = int g(x) dx

STEG 2: Multiplicera med e^{G(x)}              "Integrerande faktorn"
  e^G * y' + e^G * g(x) * y = e^G * h(x)

STEG 3: Kanna igen vansterledet                "Produktregeln baklanges"
  d/dx [e^G * y] = e^G * h(x)

STEG 4: Integrera bada led och los ut y        "Integrera + dela"
  e^G * y = int e^G * h(x) dx
  y = e^{-G} * int e^G * h(x) dx
```

---

### Formellt bevis

**Sats.** *Alla losningar till den linjara differentialekvationen*

$$y' + g(x)y = h(x)$$

*ges av*

$$y(x) = e^{-G(x)} \int e^{G(x)} h(x)\,dx,$$

*dar $G(x)$ ar en primitiv funktion till $g(x)$.*

**Bevis.** Lat $G(x)$ vara en primitiv funktion till $g(x)$, och multiplicera bada leden i differentialekvationen med den integrerande faktorn $e^{G(x)}$:

$$\underbrace{e^{G(x)} y' + e^{G(x)} g(x) y}_{= \frac{d}{dx}[e^{G(x)} y]} = e^{G(x)} h(x).$$

Vansterledet ar precis derivatan av $e^{G(x)} y$ (enligt produktregeln, ty $(e^{G(x)})' = G'(x) e^{G(x)} = g(x) e^{G(x)}$). Genom att integrera bada leden och sedan losa ut $y$ far vi

$$e^{G(x)} y = \int e^{G(x)} h(x)\,dx \iff y(x) = e^{-G(x)} \int e^{G(x)} h(x)\,dx,$$

vilket skulle visas. $\square$

---

### Ovningsprompt

> Du har $y' + g(x)y = h(x)$. Multiplicera bada led med $e^{G(x)}$ dar $G' = g$. Visa att vansterledet blir $\frac{d}{dx}[e^{G(x)} y]$ och los sedan ekvationen.

---

## Snabbreferens -- Alla 6 bevis i ett ogonkast

| # | Bevis | Karnide | Nyckelsteg |
|---|-------|---------|------------|
| 1 | Aritmetisk summa | Skriv framlanges + baklanges | Varje par = $a_1 + a_n$, $n$ par, dela med 2 |
| 2 | Geometrisk summa | Multiplicera med $(1-q)/(1-q)$ | Teleskopering: allt utom $1 - q^n$ tar ut sig |
| 3 | Konvergent => $a_n \to 0$ | $a_n = s_n - s_{n-1}$ | Bada delsummor $\to s$, sa skillnaden $\to 0$ |
| 4 | **Analysens huvudsats** | Tunn remsa med area $\approx h \cdot f(x)$ | Medelvardesatsen + kontinuitet |
| 5 | Insattningsformeln | Tva primitiver skiljer en konstant | Bestam $C$ med $x = a$, satt in $x = b$ |
| 6 | Integrerande faktor | Multiplicera sa VL = derivata av produkt | $e^{G(x)}$ gor VL = $\frac{d}{dx}[e^G y]$ |

---

*Skapad for MVE740 VT25. Kalla: Bevislista MVE740 VT25.pdf*
