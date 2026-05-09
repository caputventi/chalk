# Vecka 13 -- Talföljder, summor och serier

> Genererad 2026-03-23.

## Översikt

**Avsnitt:** 1.1-1.3 i boken

**Demouppgifter:**
- RO 1 (onsdag 26 mars, 08:00-09:45): O1.3, O1.5, O1.7
- RO 2 (fredag 28 mars, 10:00-11:45): O1.8, O1.12

**Rekommenderade uppgifter:** O1.1-O1.5, O1.6-O1.11, O1.12-O1.19

**Relevanta bevis:**
- Aritmetisk summaformel (avsnitt 1.2)
- Geometrisk summaformel (avsnitt 1.2)
- Konvergent serie => a_k -> 0 (avsnitt 1.3)

---

## Session Plan

### Onsdag 26 mars (105 min)

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 08:00-08:10 | Kort repetition av forelasningen | Definiera aritmetisk/geometrisk talföljd, formler |
| 08:10-08:30 | Demo O1.3 | Aritmetisk talföljd -- hitta term, avgora om tal ingar |
| 08:30-08:55 | Demo O1.5 | Geometrisk talföljd -- hitta term, avgora om tal ingar |
| 08:55-09:25 | Demo O1.7 | Summabeteckning -- skriva summor med sigma |
| 09:25-09:45 | Studenttid | Hjalp med O1.1-O1.6 |

### Fredag 28 mars (105 min)

| Tid | Aktivitet | Anteckningar |
|-----|-----------|--------------|
| 10:00-10:10 | Fragor fran onsdag | Vanliga fragor kring notation |
| 10:10-10:35 | Demo O1.8 | Aritmetisk summa -- formel for S_n |
| 10:35-11:15 | Demo O1.12 | Serier -- konvergens och summa (manga deluppgifter) |
| 11:15-11:45 | Studenttid | Fokus pa O1.9-O1.15 |

---

## Exam Relevance

- Geometriska/aritmetiska talföljder och serier: 3p pa varje MVE740-tenta
- Typisk tentauppgift: skriv med summabeteckning, berakna summa
- Bevis: aritmetisk/geometrisk summaformel kan komma som tentafråga (3p)

---

## Demouppgifter (whiteboard solutions)

---

### Demo: O1.3 -- Aritmetisk talföljd

**Uppgift:** Talföljden 4, 8, 12, ... ar aritmetisk.
a) Bestam det 40:e talet i talföljden.
b) Ingar talet 5000 i talföljden?
c) Ingar talet 402 i talföljden?

**Losning:**

**Steg 1.** Identifiera a_1 och d:

$$a_1 = 4, \quad d = 8 - 4 = 4$$

**Steg 2.** Allman formel:

$$a_n = a_1 + (n-1)d = 4 + (n-1) \cdot 4 = 4n$$

**a)** Det 40:e talet:

$$a_{40} = 4 \cdot 40 = \boxed{160}$$

**b)** Ingar 5000?

$$4n = 5000 \implies n = 1250$$

n ar ett positivt heltal, sa **ja, 5000 ar det 1250:e talet**.

**c)** Ingar 402?

$$4n = 402 \implies n = 100{,}5$$

n ar inte ett heltal, sa **nej, 402 ingar inte i talföljden**.

**Nyckelkoncept:** For att avgora om ett tal ingar i en aritmetisk talföljd, los a_n = talet och kontrollera om n blir ett positivt heltal.

**Vanliga misstag:**
- Glommer kontrollera att n ar ett *positivt heltal*
- Skriver a_n = a_1 + nd istallet for a_1 + (n-1)d

---

### Demo: O1.5 -- Geometrisk talföljd

**Uppgift:** Talföljden 1/2, -1/4, 1/8, ... ar geometrisk.
a) Bestam det 7:e talet i talföljden.
b) Ingar talet 1/64 i talföljden?

**Losning:**

**Steg 1.** Identifiera a_1 och kvot q:

$$a_1 = \frac{1}{2}, \quad q = \frac{-1/4}{1/2} = -\frac{1}{2}$$

**Steg 2.** Allman formel:

$$a_n = a_1 \cdot q^{n-1} = \frac{1}{2} \cdot \left(-\frac{1}{2}\right)^{n-1}$$

**a)** Det 7:e talet:

$$a_7 = \frac{1}{2} \cdot \left(-\frac{1}{2}\right)^6 = \frac{1}{2} \cdot \frac{1}{64} = \boxed{\frac{1}{128}}$$

**b)** Ingar 1/64?

$$\frac{1}{2} \cdot \left(-\frac{1}{2}\right)^{n-1} = \frac{1}{64}$$

$$\left(-\frac{1}{2}\right)^{n-1} = \frac{1}{32}$$

Vansterledet: $\left(-\frac{1}{2}\right)^{n-1} = (-1)^{n-1} \cdot \left(\frac{1}{2}\right)^{n-1}$

For att hogerledet ska vara positivt (1/32 > 0) kravs $(-1)^{n-1} = 1$, dvs n-1 jamnt.

Beloppet ger: $(1/2)^{n-1} = 1/32 = (1/2)^5$, sa $n-1 = 5$, dvs $n = 6$.

Men $n-1 = 5$ ar udda, sa $(-1)^5 = -1 \neq 1$. Motsagelse!

Kontroll: $a_6 = \frac{1}{2} \cdot (-\frac{1}{2})^5 = -\frac{1}{64}$

**Nej, 1/64 ingar inte i talföljden** (dáremot ingar -1/64 som det 6:e talet).

**Nyckelkoncept:** I geometriska talföljder med negativt q alternerar tecknen. Nar man undersöker om ett tal ingar maste man kontrollera bade belopp OCH tecken.

**Vanliga misstag:**
- Glommer teckenkontrollen -- bara loser beloppsekvationen
- Forvirring kring q^(n-1) vs q^n i formeln

---

### Demo: O1.7 -- Summabeteckning

**Uppgift:** Skriv följande summor med summabeteckning:
a) 2+4+6+...+2k+...+20
b) 1+5+9+...+(4k-3)+...+41
c) -1+2-3+...+(-1)^k * k+...+14
d) 0+2-4+...+(-1)^(k+1) * 2k+...+18
e) 1+3+5+...+75 (aritmetisk)
f) 1+2+4+...+256 (geometrisk)

**Losning:**

**a)** Termerna ar 2k for k = 1, 2, ..., 10 (since 2*10 = 20):

$$\sum_{k=1}^{10} 2k$$

**b)** Termerna ar 4k-3. Sista termen: 4k-3 = 41 => k = 11:

$$\sum_{k=1}^{11} (4k-3)$$

**c)** Termerna ar $(-1)^k \cdot k$. Sista termen: $(-1)^{14} \cdot 14 = 14$ ✓:

$$\sum_{k=1}^{14} (-1)^k \cdot k$$

**d)** Termerna ar $(-1)^{k+1} \cdot 2k$. Sista termen: 2k = 18 => k = 9, $(-1)^{10} = 1$ ✓:

$$\sum_{k=0}^{9} (-1)^{k+1} \cdot 2k$$

(Termen for k=0 ar 0, sa den paverkar inte summan.)

**e)** Aritmetisk: a_1 = 1, d = 2, allman term 2k-1. Sista: 2k-1 = 75 => k = 38:

$$\sum_{k=1}^{38} (2k-1)$$

**f)** Geometrisk: a_1 = 1, q = 2, allman term $2^{k-1}$. Sista: $2^{k-1} = 256 = 2^8$ => k = 9:

$$\sum_{k=1}^{9} 2^{k-1} \quad \text{eller} \quad \sum_{k=0}^{8} 2^k$$

**Nyckelkoncept:** Identifiera den allmanna termen, bestam start- och slutvarde for index.

**Vanliga misstag:**
- Fel pa ovre grans (off-by-one)
- Blandar ihop startindex k=0 vs k=1
- Glommer kontrollera att formeln ger ratt forsta OCH sista term

**Om studenter fragar:**
- "Spelar det nagon roll om man borjar pa k=0 eller k=1?" -- Nej, sa lange formeln och granserna stammer. Visa att f) kan skrivas pa bada satt.

---

### Demo: O1.8 -- Aritmetisk summa

**Uppgift:** Talföljden 2, 5, 8, ... ar aritmetisk. Berakna summan av
a) de 15 forsta termerna
b) de n forsta termerna

**Losning:**

**Steg 1.** Identifiera: $a_1 = 2$, $d = 3$.

**Steg 2.** Formeln for aritmetisk summa:

$$S_n = \frac{n}{2}(2a_1 + (n-1)d)$$

**a)** $S_{15}$:

$$S_{15} = \frac{15}{2}(2 \cdot 2 + 14 \cdot 3) = \frac{15}{2}(4 + 42) = \frac{15}{2} \cdot 46 = 15 \cdot 23 = \boxed{345}$$

**b)** $S_n$:

$$S_n = \frac{n}{2}(2 \cdot 2 + (n-1) \cdot 3) = \frac{n}{2}(4 + 3n - 3) = \frac{n}{2}(3n + 1) = \boxed{\frac{n(3n+1)}{2}}$$

**Nyckelkoncept:** Aritmetisk summaformel. Kan ocksa skrivas $S_n = n(a_1 + a_n)/2$ om man kanner sista termen.

**Vanliga misstag:**
- Skriver (n-1) istallet for n i formeln
- Raknef nar man forenklar -- betona att ta ut faktor steg for steg

---

### Demo: O1.12 -- Konvergens av serier

**Uppgift:** Undersök om följande serier ar konvergenta och berakna, om möjligt, deras summa.

**a)** $\frac{1}{3} + \frac{1}{2} + \frac{3}{5} + \ldots + \frac{n}{n+2} + \ldots$

$a_n = \frac{n}{n+2} \to 1 \neq 0$ nar $n \to \infty$.

Eftersom termerna inte gar mot 0 ar serien **divergent**.

---

**b)** $-\frac{1}{1001} + \frac{2}{1002} - \frac{3}{1003} + \ldots + (-1)^n \frac{n}{n+1000} + \ldots$

$|a_n| = \frac{n}{n+1000} \to 1 \neq 0$.

Termerna gar inte mot 0, sa serien ar **divergent**.

---

**c)** $\displaystyle\sum_{k=2}^{\infty} 5^k$

Geometrisk serie med $|q| = 5 > 1$. **Divergent.**

---

**d)** $\displaystyle\sum_{k=2}^{\infty} 5^{-k}$

Geometrisk serie med $a = (1/5)^2 = 1/25$ och $q = 1/5$:

$$S = \frac{1/25}{1 - 1/5} = \frac{1/25}{4/5} = \frac{1}{25} \cdot \frac{5}{4} = \boxed{\frac{1}{20}}$$

---

**e)** $\displaystyle\sum_{k=0}^{\infty} (x+1)^k$

Geometrisk serie med $q = x+1$. Konvergerar nar $|x+1| < 1$, dvs $-2 < x < 0$:

$$S = \frac{1}{1-(x+1)} = \boxed{-\frac{1}{x}}, \quad -2 < x < 0$$

---

**f)** $\displaystyle\sum_{k=1}^{\infty} \left(\frac{x+3}{x-2}\right)^k$

Geometrisk med $q = \frac{x+3}{x-2}$. Konvergerar nar $|q| < 1$:

$$\left|\frac{x+3}{x-2}\right| < 1 \implies |x+3| < |x-2|$$

Kvadrera: $(x+3)^2 < (x-2)^2 \implies x^2+6x+9 < x^2-4x+4 \implies 10x < -5 \implies x < -\frac{1}{2}$

Forsta termen $a_1 = q$, sa:

$$S = \frac{q}{1-q} = \frac{(x+3)/(x-2)}{1-(x+3)/(x-2)} = \frac{x+3}{x-2-(x+3)} = \boxed{-\frac{x+3}{5}}, \quad x < -\frac{1}{2}$$

---

**g)** $\displaystyle\sum_{k=0}^{\infty} \cos(k\pi)$

$\cos(k\pi) = (-1)^k$, sa detta ar $\sum (-1)^k$ med $|q| = 1$. **Divergent.**

---

**h)** $\displaystyle\sum_{k=1}^{\infty} (-1)^k \left(\frac{1}{3}\right)^k = \sum_{k=1}^{\infty} \left(-\frac{1}{3}\right)^k$

Geometrisk med $a_1 = -1/3$, $q = -1/3$, $|q| < 1$:

$$S = \frac{-1/3}{1-(-1/3)} = \frac{-1/3}{4/3} = \boxed{-\frac{1}{4}}$$

---

**i)** $\displaystyle\sum_{k=1}^{\infty} (-3)^k$

$|q| = 3 > 1$. **Divergent.**

---

**j)** $\displaystyle\sum_{k=1}^{\infty} (2k-1)$

$a_k = 2k - 1 \to \infty \neq 0$. **Divergent.**

---

**Nyckelkoncept for O1.12:**
1. Forsta testet alltid: gar termerna mot 0? Om inte => divergent.
2. Om det ar en geometrisk serie: kolla |q| < 1, anvand S = a/(1-q).
3. For serier med x: ange for vilka x serien konvergerar.

**Vanliga misstag:**
- Att termerna gar mot 0 betyder INTE att serien konvergerar (det ar ett nodvandigt men inte tillrackligt villkor)
- Glommer att ange konvergensvillkoret for e) och f)
- Blandar ihop forsta termen med kvoten i formeln S = a/(1-q)

---

## Rekommenderade uppgifter (full solutions)

---

### O1.1 -- Skriv upp de sex forsta talen

**Uppgift:** Skriv upp de sex forsta talen i talföljderna.

**a)** $1, 3, 5, \ldots, 2n-1, \ldots$ (n = 1, 2, 3, ...)

**Svar:** 1, 3, 5, 7, 9, 11

**b)** $2, 4, 6, \ldots, 2n, \ldots$

**Svar:** 2, 4, 6, 8, 10, 12

**c)** $-2, 4, -6, \ldots, (-1)^n \cdot 2n, \ldots$

**Svar:** -2, 4, -6, 8, -10, 12

**d)** $(n^2)_1^\infty$

**Svar:** 1, 4, 9, 16, 25, 36

**e)** $(1/n)_1^\infty$

**Svar:** 1, 1/2, 1/3, 1/4, 1/5, 1/6

**f)** $((-1)^n / n)_1^\infty$

**Svar:** -1, 1/2, -1/3, 1/4, -1/5, 1/6

**g)** $((-1)^{n+1} / 2^n)_1^\infty$

**Svar:** 1/2, -1/4, 1/8, -1/16, 1/32, -1/64

**h)** $(\cos(n\pi))_1^\infty$

$\cos(n\pi) = (-1)^n$, sa: **-1, 1, -1, 1, -1, 1**

**i)** $((2/3)^n)_1^\infty$

**Svar:** 2/3, 4/9, 8/27, 16/81, 32/243, 64/729

**j)** $a_n = a_{n-1} - 2$, $a_0 = 1$

$a_0=1, a_1=-1, a_2=-3, a_3=-5, a_4=-7, a_5=-9$

**Svar:** 1, -1, -3, -5, -7, -9

**k)** $s_{n+2} = 2s_{n+1} + s_n$, $s_0 = 0$, $s_1 = 1$

$s_2 = 2(1)+0 = 2$, $s_3 = 2(2)+1 = 5$, $s_4 = 2(5)+2 = 12$, $s_5 = 2(12)+5 = 29$

**Svar:** 0, 1, 2, 5, 12, 29

---

### O1.2 -- Vilka talföljder i O1.1 ar aritmetiska/geometriska?

**a) Aritmetiska** (konstant differens):
- a) $d = 2$
- b) $d = 2$
- j) $d = -2$

**b) Geometriska** (konstant kvot):
- g) $q = -1/2$
- h) $q = -1$ (ty $\cos(n\pi) = (-1)^n$)
- i) $q = 2/3$

---

### O1.3 -- se demo ovan

---

### O1.4 -- Aritmetisk talföljd, bestam tionde talet

**Uppgift:** I en aritmetisk talföljd ar andra talet 6 och femte talet -6. Bestam det tionde talet.

**Losning:**

$a_2 = a_1 + d = 6$ och $a_5 = a_1 + 4d = -6$.

Subtrahera: $3d = -12 \implies d = -4$

$a_1 = 6 - (-4) = 10$

$a_{10} = a_1 + 9d = 10 + 9(-4) = 10 - 36 = \boxed{-26}$

---

### O1.5 -- se demo ovan

---

### O1.6 -- Skriv utan summabeteckning

**Uppgift:** Skriv ut termerna.

**a)** $\displaystyle\sum_{k=1}^{4} (2k-1) = 1 + 3 + 5 + 7 = \boxed{16}$

**b)** $\displaystyle\sum_{i=0}^{4} (i-1) = -1 + 0 + 1 + 2 + 3 = \boxed{5}$

**c)** $\displaystyle\sum_{k=2}^{5} 2k = 4 + 6 + 8 + 10 = \boxed{28}$

**e)** $\displaystyle\sum_{k=1}^{4} x^k = x + x^2 + x^3 + x^4$

**g)** $\displaystyle\sum_{k=1}^{4} (-1)^k y^{k+1} = -y^2 + y^3 - y^4 + y^5$

**h)** $\displaystyle\sum_{k=1}^{4} (-1)^{k+1} y^k = y - y^2 + y^3 - y^4$

**j)** $\displaystyle\sum_{k=0}^{4} \cos(k\pi) = 1 + (-1) + 1 + (-1) + 1 = \boxed{1}$

(Notera: deluppgifter d, f, i behover verifieras mot boken -- delvis svarlasta fran bild.)

---

### O1.7 -- se demo ovan

---

### O1.8 -- se demo ovan

---

### O1.9 -- Geometrisk summa

**Uppgift:** Talföljden 3, -2, 4/3, ... ar geometrisk. Berakna summan av
a) de 5 forsta termerna
b) de n forsta termerna

**Losning:**

$a_1 = 3$, $q = -2/3$.

Geometrisk summa: $S_n = a_1 \cdot \frac{1 - q^n}{1 - q}$

**a)** $S_5 = 3 \cdot \frac{1 - (-2/3)^5}{1 - (-2/3)} = 3 \cdot \frac{1 + 32/243}{5/3} = 3 \cdot \frac{275/243}{5/3} = 3 \cdot \frac{275}{243} \cdot \frac{3}{5} = \frac{3 \cdot 275 \cdot 3}{243 \cdot 5} = \frac{2475}{1215} = \boxed{\frac{55}{27}}$

Kontroll: $3 - 2 + \frac{4}{3} - \frac{8}{9} + \frac{16}{27} = \frac{81 - 54 + 36 - 24 + 16}{27} = \frac{55}{27}$ ✓

**b)** $S_n = 3 \cdot \frac{1 - (-2/3)^n}{1 - (-2/3)} = 3 \cdot \frac{1 - (-2/3)^n}{5/3} = \boxed{\frac{9}{5}\left(1 - \left(-\frac{2}{3}\right)^n\right)}$

---

### O1.10 -- Berakna summor

**a)** $\displaystyle\sum_{k=1}^{4} (2k-1) = 1 + 3 + 5 + 7 = \boxed{16}$

**b)** $\displaystyle\sum_{k=1}^{n} (2k-1) = 2 \cdot \frac{n(n+1)}{2} - n = n^2 + n - n = \boxed{n^2}$

(Summan av de n forsta udda talen ar alltid $n^2$.)

**c)** $\displaystyle\sum_{k=0}^{3} 2 \cdot 3^k = 2(1 + 3 + 9 + 27) = 2 \cdot 40 = \boxed{80}$

**d)** $\displaystyle\sum_{k=1}^{n} 2 \cdot 3^k = 2(3 + 3^2 + \ldots + 3^n) = 2 \cdot \frac{3(3^n - 1)}{3 - 1} = \boxed{3(3^n - 1)}$

---

### O1.11 -- Geometrisk talföljd, bestam andra talet

**Uppgift:** En geometrisk talföljd har kvoten $-1/2$. Summan av de fem forsta termerna ar 33/8. Bestam det andra talet.

**Losning:**

$S_5 = a_1 \cdot \frac{1 - (-1/2)^5}{1 - (-1/2)} = a_1 \cdot \frac{1 + 1/32}{3/2} = a_1 \cdot \frac{33/32}{3/2} = a_1 \cdot \frac{33}{32} \cdot \frac{2}{3} = a_1 \cdot \frac{11}{16}$

$\frac{11}{16} a_1 = \frac{33}{8} \implies a_1 = \frac{33}{8} \cdot \frac{16}{11} = \frac{33 \cdot 16}{88} = 6$

$a_2 = a_1 \cdot q = 6 \cdot (-1/2) = \boxed{-3}$

---

### O1.12 -- se demo ovan

---

### O1.13 -- Berakna

**a)** $-\frac{2}{3} + \frac{4}{9} - \frac{8}{27} + \ldots + (-2/3)^n + \ldots$

Geometrisk serie med $a_1 = -2/3$, $q = -2/3$, $|q| < 1$:

$$S = \frac{-2/3}{1-(-2/3)} = \frac{-2/3}{5/3} = \boxed{-\frac{2}{5}}$$

**b)** $\displaystyle\sum_{n=1}^{\infty} 3 \cdot 4^{-n} = 3 \sum_{n=1}^{\infty} (1/4)^n = 3 \cdot \frac{1/4}{1-1/4} = 3 \cdot \frac{1/4}{3/4} = 3 \cdot \frac{1}{3} = \boxed{1}$

---

### O1.14 -- Geometrisk serie med summabeteckning

**Uppgift:** Skriv serien $\frac{1}{5} - \frac{1}{25} + \frac{1}{125} - \frac{1}{625} + \ldots$ med summabeteckning och berakna summan.

**Losning:**

$a_1 = 1/5$, $q = -1/5$:

$$\sum_{k=1}^{\infty} \frac{1}{5} \cdot \left(-\frac{1}{5}\right)^{k-1} = \sum_{k=1}^{\infty} \frac{(-1)^{k-1}}{5^k}$$

$$S = \frac{1/5}{1-(-1/5)} = \frac{1/5}{6/5} = \boxed{\frac{1}{6}}$$

---

### O1.15 -- Geometrisk serie med x

**Uppgift:** For den geometriska serien $x^3 + x^5 + x^7 + \ldots$:
a) Skriv den geometriska serien med summabeteckning.
b) Undersök for vilka x serien ar konvergent och berakna seriens summa for dessa varden pa x.
c) Los ekvationen $x^3 + x^5 + x^7 + \ldots = \frac{8}{3}$.

**Losning:**

**a)** Forsta term $x^3$, kvot $q = x^2$:

$$\sum_{k=0}^{\infty} x^3 \cdot (x^2)^k = \sum_{k=0}^{\infty} x^{2k+3}$$

**b)** Konvergerar nar $|x^2| < 1$, dvs $|x| < 1$:

$$S = \frac{x^3}{1 - x^2}, \quad |x| < 1$$

**c)** $\frac{x^3}{1-x^2} = \frac{8}{3}$

$3x^3 = 8(1-x^2) = 8 - 8x^2$

$3x^3 + 8x^2 - 8 = 0$

Testa $x = -2$: $3(-8) + 8(4) - 8 = -24 + 32 - 8 = 0$ ✓

Polynomdivision: $3x^3 + 8x^2 - 8 = (x+2)(3x^2 + 2x - 4)$

Andragradsekvationen $3x^2 + 2x - 4 = 0$:

$$x = \frac{-2 \pm \sqrt{4 + 48}}{6} = \frac{-2 \pm \sqrt{52}}{6} = \frac{-1 \pm \sqrt{13}}{3}$$

Tre rotter:
- $x = -2$: $|x| > 1$, serien konvergerar inte. Forkastad.
- $x = \frac{-1-\sqrt{13}}{3} \approx -1{,}54$: $|x| > 1$. Forkastad.
- $x = \frac{-1+\sqrt{13}}{3} \approx 0{,}87$: $|x| < 1$ ✓

$$\boxed{x = \frac{-1+\sqrt{13}}{3}}$$

---

### O1.16 -- Geometrisk serie som ekvation

**Uppgift:** Vanster led i följande ekvation ar en geometrisk serie:
$1 - x + x^2 - x^3 + \ldots = x + \frac{1}{6}$

a) Skriv vanster led med hjalp av summabeteckning.
b) Los ekvationen.

**Losning:**

**a)** VL ar geometrisk med $a_1 = 1$, $q = -x$:

$$\sum_{k=0}^{\infty} (-x)^k = \sum_{k=0}^{\infty} (-1)^k x^k$$

Konvergerar nar $|x| < 1$.

**b)** VL = $\frac{1}{1-(-x)} = \frac{1}{1+x}$

Ekvationen: $\frac{1}{1+x} = x + \frac{1}{6}$

Multiplicera med $6(1+x)$:

$6 = 6(1+x)\left(x + \frac{1}{6}\right) = 6(1+x) \cdot x + (1+x) = 6x + 6x^2 + 1 + x$

$6 = 6x^2 + 7x + 1$

$6x^2 + 7x - 5 = 0$

$$x = \frac{-7 \pm \sqrt{49 + 120}}{12} = \frac{-7 \pm \sqrt{169}}{12} = \frac{-7 \pm 13}{12}$$

$x_1 = \frac{6}{12} = \frac{1}{2}$, $x_2 = \frac{-20}{12} = -\frac{5}{3}$

$|x| < 1$ kravs: $x = -5/3$ forkastad.

$$\boxed{x = \frac{1}{2}}$$

---

### O1.17 -- Bestam summan av en geometrisk serie

**Uppgift:** For en geometrisk serie galler att forsta termen ar 2 och att fjarde termen ar $-\frac{1}{4}$. Berakna seriens summa.

**Losning:**

$a_1 = 2$, $a_4 = a_1 q^3 = 2q^3 = -\frac{1}{4}$

$$q^3 = -\frac{1}{8} \implies q = -\frac{1}{2}$$

$|q| = 1/2 < 1$, sa serien konvergerar:

$$S = \frac{a_1}{1-q} = \frac{2}{1-(-1/2)} = \frac{2}{3/2} = \boxed{\frac{4}{3}}$$

---

### O1.18 -- Repeterande decimal som brak

**Uppgift:** Vilket rationellt tal har decimalutvecklingen 0,181818...?

**Losning:**

$$0{,}181818\ldots = \frac{18}{100} + \frac{18}{10000} + \frac{18}{1000000} + \ldots$$

Geometrisk serie med $a_1 = 18/100$, $q = 1/100$:

$$S = \frac{18/100}{1 - 1/100} = \frac{18/100}{99/100} = \frac{18}{99} = \boxed{\frac{2}{11}}$$

---

### O1.19 -- Geometrisk serie med trigonometri

**Uppgift:** Sok de losningar till ekvationen
$$1 + 2\sin^2 x + 4\sin^4 x + \ldots = \frac{1}{\sin x}$$
som uppfyller $0 \leq x \leq 2\pi$. (Vanster led ar en geometrisk serie.)

**Losning:**

**Steg 1.** VL ar geometrisk med $a_1 = 1$, $q = 2\sin^2 x$.

Konvergerar nar $|2\sin^2 x| < 1$, dvs $\sin^2 x < 1/2$.

$$\text{VL} = \frac{1}{1 - 2\sin^2 x}$$

**Steg 2.** Anvand identiteten $\cos(2x) = 1 - 2\sin^2 x$:

$$\frac{1}{\cos(2x)} = \frac{1}{\sin x}$$

$$\sin x = \cos(2x) = 1 - 2\sin^2 x$$

**Steg 3.** Los andragradsekvationen i $\sin x$:

$$2\sin^2 x + \sin x - 1 = 0$$

$$(2\sin x - 1)(\sin x + 1) = 0$$

$\sin x = 1/2$ eller $\sin x = -1$.

**Steg 4.** Kontrollera konvergensvillkoret:

- $\sin x = 1/2$: $\sin^2 x = 1/4$, $q = 1/2 < 1$ ✓. Dessutom $\sin x > 0$ sa HL ar definierat ✓.
- $\sin x = -1$: $\sin^2 x = 1$, $q = 2 > 1$. Serien divergerar. **Forkastad.**

**Steg 5.** $\sin x = 1/2$, $0 \leq x \leq 2\pi$:

$$\boxed{x = \frac{\pi}{6} \quad \text{eller} \quad x = \frac{5\pi}{6}}$$

---

## Bevis

### Bevis 1: Aritmetisk summaformel

**Sats:** $S_n = a_1 + a_2 + \ldots + a_n = \frac{n}{2}(a_1 + a_n) = \frac{n}{2}(2a_1 + (n-1)d)$

**Bevisuppbyggnad:**

**Setup:** Vi vill berakna $S_n = a_1 + (a_1+d) + (a_1+2d) + \ldots + (a_1+(n-1)d)$.

**Steg 1 -- Skriv summan framlänges och baklänges**

$$S_n = a_1 + (a_1+d) + (a_1+2d) + \ldots + a_n$$
$$S_n = a_n + (a_n-d) + (a_n-2d) + \ldots + a_1$$

*Varfor:* Genom att skriva summan i bada ordningar far vi par som forenklas.

**Steg 2 -- Addera termvis**

$$2S_n = (a_1+a_n) + (a_1+a_n) + \ldots + (a_1+a_n) = n(a_1+a_n)$$

*Varfor:* Varje par summerar till samma varde $a_1 + a_n$.

**Steg 3 -- Dela med 2**

$$S_n = \frac{n(a_1 + a_n)}{2}$$

**Minnesregel:** "Skriv summan tva ganger, addera, dela med 2."

**Pa tentan:** Brukar formuleras "Bevisa formeln for summan av en aritmetisk talföljd."

---

### Bevis 2: Geometrisk summaformel

**Sats:** $S_n = a_1 + a_1 q + a_1 q^2 + \ldots + a_1 q^{n-1} = a_1 \cdot \frac{1 - q^n}{1 - q}$ for $q \neq 1$.

**Bevisuppbyggnad:**

**Steg 1 -- Skriv summan**

$$S_n = a_1(1 + q + q^2 + \ldots + q^{n-1})$$

**Steg 2 -- Multiplicera med q**

$$qS_n = a_1(q + q^2 + q^3 + \ldots + q^n)$$

*Varfor:* Nastan alla termer ar gemensamma -- vi skapar en teleskoperande situation.

**Steg 3 -- Subtrahera**

$$S_n - qS_n = a_1(1 - q^n)$$
$$S_n(1 - q) = a_1(1 - q^n)$$
$$S_n = a_1 \cdot \frac{1 - q^n}{1 - q}$$

**Minnesregel:** "Multiplicera med q, subtrahera, allt utom forsta och sista termen forsvinner."

**For oandliga serier** ($|q| < 1$): $q^n \to 0$ nar $n \to \infty$, sa $S = a_1 / (1-q)$.

---

### Bevis 3: Konvergent serie => a_k -> 0

**Sats:** Om $\sum_{k=1}^{\infty} a_k$ konvergerar, sa $a_k \to 0$ nar $k \to \infty$.

**Bevisuppbyggnad:**

**Setup:** Lat $S_n = a_1 + a_2 + \ldots + a_n$ och anta att $S_n \to S$ nar $n \to \infty$.

**Steg 1 -- Uttryck a_n**

$$a_n = S_n - S_{n-1}$$

*Varfor:* Den n:te termen ar skillnaden mellan tva delsummor.

**Steg 2 -- Tag gransen**

$$\lim_{n \to \infty} a_n = \lim_{n \to \infty} (S_n - S_{n-1}) = S - S = 0$$

**Viktigt:** Omvandningen galler INTE! $a_k \to 0$ betyder inte att serien konvergerar. Klassiskt motexempel: harmoniska serien $\sum 1/n$ divergerar trots att $1/n \to 0$.

**Pa tentan:** Brukar formuleras "Visa att om en serie konvergerar sa gar termerna mot noll."

---

## Good to Know

- **Aritmetisk vs geometrisk:** Aritmetisk = konstant differens, geometrisk = konstant kvot. Manga studenter blandar ihop dessa.
- **Divergenstest ar det enklaste verktyget:** Om $a_n \not\to 0$ sa divergerar serien. Alltid vart att kontrollera forst (som i O1.12 a, b, g, i, j).
- **Geometriska serier med variabler** (O1.12 e-f, O1.15, O1.16): Tentavanligt! Studenterna maste ange konvergensvillkoret for x.
- **Summa av udda tal = n^2** (O1.10b): Snabb kontroll som ar bra att kunna.
- **Startindex spelar roll:** Var noga med om summan borjar fran k=0 eller k=1 -- detta andrar formeln for S.
- **Repeterande decimaler som brak** (O1.18): Klassisk tillampning av geometriska serier. Metoden: identifiera den repeterande delen, skriv som geometrisk serie, berakna summan.
- **Trigonometrisk identitet** $\cos(2x) = 1 - 2\sin^2 x$ (O1.19): Dyker upp nar geometriska serier har $q = 2\sin^2 x$. Bra att kanna till for att forenkla.
- **Konvergensvillkoret som extra krav:** I O1.15, O1.16 och O1.19 maste man forutom att losa ekvationen ocksa kontrollera att losningen uppfyller $|q| < 1$. Manga studenter glommer detta steg.
- **Pa tentan:** Aritmetiska/geometriska serier ar 3p pa varje MVE740-tenta. Brukar vara en av de enklare uppgifterna -- bra att sakra tidigt.

---

## Notes for Samuel

- Forsta sessionen nagonsin -- ta det lugnt, introducera dig
- O1.7 har manga deluppgifter -- valj ut 2-3 att visa pa tavlan, lat studenterna prova resten sjalva
- O1.12 ar stor (10 deluppgifter) -- fokusera pa att visa strategin: (1) gar termerna mot 0? (2) ar det geometriskt? Gör 3-4 pa tavlan, resten far studenterna gora
- Bevisen ar relevanta for tentan men kanske inte for forsta veckan -- namna att de finns pa teorilistan
- Bilder pa O1.16-O1.19 saknas -- komplettera nar de finns
