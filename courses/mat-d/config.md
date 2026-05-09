---
name: "Matematik del D"
code: "MVE740"
slug: "mat-d"
role: "teaching"
period:
  start: "2026-03-23"
  end: "2026-06-06"
exam:
  date: "2026-05-16"
  duration: "4h"
  total_points: 40
  pass_threshold: 20
schedule:
  - day: "Wed"
    time: "08:00-09:45"
    type: "exercise"
  - day: "Fri"
    time: "10:00-11:45"
    type: "exercise"
topics:
  - week: 13
    name: "Talföljder, summor, serier"
    dates: "Mar 24-28"
  - week: 14
    name: "Bestämda integraler"
    dates: "Mar 31 - Apr 4"
  - week: 15
    name: "PÅSKLOV"
    dates: "Apr 7-11"
    holiday: true
  - week: 16
    name: "Substitution, partialintegration, areor, volymer"
    dates: "Apr 14-18"
  - week: 17
    name: "Generaliserade integraler, diff.ekv intro"
    dates: "Apr 21-25"
  - week: 18
    name: "Differentialekvationer"
    dates: "Apr 28 - May 2"
  - week: 19
    name: "Repetition"
    dates: "May 5-9"
  - week: 20
    name: "Repetition + TENTA"
    dates: "May 12-16"
    exam_week: true
widgets:
  - proof-tracker
widget_data:
  proof-tracker:
    proofs:
      - name: "Aritmetisk summa"
        ref: "1.2"
        status: "not-started"
        viewer: "proof-aritmetisk-summa.html"
      - name: "Geometrisk summa"
        ref: "1.2"
        status: "not-started"
        viewer: "proof-geometrisk-summa.html"
      - name: "Konvergent serie => a_k -> 0"
        ref: "1.3"
        status: "not-started"
        viewer: "proof-konvergent-serie.html"
      - name: "Analysens huvudsats"
        ref: "3.4"
        status: "not-started"
        priority: true
        viewer: "proof-analysens-huvudsats.html"
      - name: "Insättningsformeln"
        ref: "3.4"
        status: "not-started"
        viewer: "proof-insattningsformeln.html"
      - name: "Integrerande faktor (linjär ODE)"
        ref: "7.3"
        status: "not-started"
        viewer: "proof-integrerande-faktor.html"
weekly_plans:
  13:
    demo: ["Ö1.3", "Ö1.5", "Ö1.7", "Ö1.8", "Ö1.12"]
    recommended: "Ö1.1–Ö1.19"
    proofs: ["Aritmetisk summa (1.2)", "Geometrisk summa (1.2)", "Konvergent serie (1.3)"]
    notes: "RO1 (on 26 mars) + RO2 (fre 28 mars). Sektion 1.1–1.3 i boken."
  14:
    demo: ["Ö1.16", "Ö1.19"]
    recommended: "Ö3.1–Ö3.4abcdeh, Ö3.5"
    proofs: []
    notes: "RO3 (on 2 april) — fredag 4 apr är påsklov. Introducerar Analysens huvudsats."
  16:
    demo: ["Ö3.4 c-e", "Ö3.5", "Ö3.6", "Ö4.6", "Ö4.9 ab"]
    recommended: "Ö3.4, 3.5, 3.6, 4.1–4.17 (urval)"
    proofs: ["Analysens huvudsats (3.4)", "Insättningsformeln (3.4)"]
    notes: "Alla 20 övningar materialiserade med fullständiga lösningar."
  17:
    demo: ["Ö4.16", "Ö4.17", "Ö4.19a", "Ö6.1ae", "Ö6.2ef"]
    recommended: "Ö5.1–Ö5.6 (generaliserade integraler), Ö7.1–Ö7.3 (diff.ekv intro)"
    proofs: []
    notes: "Introducerar differentialekvationer i slutet av veckan."
  18:
    demo: ["Ö7.1 a-c"]
    recommended: "Ö7.17–Ö7.20, Ö7.21ab, Ö7.22abcd, Ö7.23 (homogena & inhomogena 2:a ord., högre ordning)"
    proofs: ["Integrerande faktor (7.3)"]
    notes: "RÖ 9 onsdag 30 april (Valborg — kontrollera att 08:00-passet körs). Ingen fredag 2 maj (1:a maj-effekt). Sista nya material-veckan innan repetition."
  19:
    demo: []
    recommended: "RÖ 10: Ö7.11 ab, Ö7.12 cd, Ö7.15. RÖ 11: Ö7.18 ab, Ö7.22 cd."
    proofs: []
    notes: "Repetition och gamla tentor (May 5-9). Lärarens rekommenderade övningar denna vecka."
  20:
    demo: []
    recommended: "RÖ 12: Gamla tentor."
    proofs: []
    notes: "Tentavecka. Repetition + gamla tentor mot tentan. Tentan 16 maj, 4 timmar, 40p (20p för godkänt)."
---
