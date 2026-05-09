---
name: "Partial Differential Equations II"
code: "TMA026"
slug: "pde"
role: "student"
period:
  start: "2026-03-23"
  end: "2026-05-22"
exam:
  date: "2026-05-30"
  duration: "4h"
  total_points: 50
  pass_threshold: 20
schedule:
  - day: "Mon"
    time: "10:00-11:45"
    type: "lecture"
  - day: "Wed"
    time: "10:00-11:45"
    type: "lecture"
  - day: "Fri"
    time: "08:00-09:45"
    type: "exercises"
topics:
  - week: 13
    name: "Classification of PDEs"
    dates: "Mar 24-28"
  - week: 14
    name: "Heat equation"
    dates: "Mar 31 - Apr 4"
  - week: 15
    name: "EASTER BREAK"
    dates: "Apr 7-11"
    holiday: true
  - week: 16
    name: "Wave equation"
    dates: "Apr 14-18"
  - week: 17
    name: "Laplace equation"
    dates: "Apr 21-25"
  - week: 18
    name: "Fourier series and transforms"
    dates: "Apr 28 - May 2"
  - week: 19
    name: "Green's functions, FEM"
    dates: "May 5-9"
  - week: 20
    name: "Variational formulation"
    dates: "May 12-16"
  - week: 21
    name: "Review"
    dates: "May 19-22"
widgets:
  - materials-shelf
  - study-plan
  - proof-tracker
  - old-exams
  - book-reader
widget_data:
  book-reader:
    file: "978-3-540-88706-5.pdf"
    title: "Partial Differential Equations with Numerical Methods"
    author: "S. Larsson & V. Thomée"
    edition: "Springer TAM 45, 2003 (corrected 2nd printing 2005)"
    page: 1
    height: 1000
    open: false
  materials-shelf:
    - file: "Course PM_ TMA026 _ MMA430 Partial differential equations - second course Spring 26.pdf"
      title: "Course PM"
      note: "Aim, examiner, literature, grading"
      category: "syllabus"
    - file: "TMA026 _ MMA430 Partial differential equations - second course Spring 26.pdf"
      title: "Course homepage snapshot"
      note: "Canvas course page export"
      category: "syllabus"
    - file: "assignment.pdf"
      title: "Computer assignment"
      note: "+4 bonus points on exam"
      category: "assignment"
    - file: "Documents/notes2526.pdf"
      title: "Lecture notes 2025/26"
      note: "Axel Målqvist"
      category: "general"
    - file: "Documents/exercises_X.pdf"
      title: "Exercise booklet"
      category: "general"
    - file: "Documents/sol_X.pdf"
      title: "Exercise solutions"
      category: "general"
    - file: "Documents/solutions.pdf"
      title: "Extra solutions"
      category: "general"
    - file: "Documents/pres.pdf"
      title: "All slides combined"
      note: "Single file, ~14 MB"
      category: "general"
  proof-tracker:
    proofs:
      - name: "Coercivity + boundedness for Poisson / Robin / elasticity (Lax-Milgram)"
        ref: "Ch. 4"
        status: "not-started"
        priority: true
      - name: "Galerkin orthogonality + Céa's lemma → H¹ error"
        ref: "Ch. 5.4"
        status: "not-started"
        priority: true
      - name: "Aubin-Nitsche L² duality → O(h²) error"
        ref: "Ch. 5.5"
        status: "not-started"
      - name: "Eigenfunction orthogonality, real and positive eigenvalues"
        ref: "Ch. 6.2"
        status: "not-started"
        priority: true
      - name: "λ₁ ≤ Cκ for Robin eigenvalue problem"
        ref: "Ch. 6.3"
        status: "not-started"
      - name: "Min-max characterization of n-th eigenvalue"
        ref: "Ch. 6.4"
        status: "not-started"
      - name: "Heat equation: stability ‖E(t)v‖ ≤ ‖v‖"
        ref: "Ch. 8.2"
        status: "not-started"
        priority: true
      - name: "Heat smoothing: ‖∂ₜE(t)v‖ ≤ Ct⁻¹‖v‖"
        ref: "Ch. 8.2"
        status: "not-started"
        priority: true
      - name: "Parabolic maximum principle"
        ref: "Ch. 8.4"
        status: "not-started"
        priority: true
      - name: "Trace theorem on the unit square"
        ref: "Ch. 7.2"
        status: "not-started"
      - name: "Friedrichs / Poincaré inequality"
        ref: "Ch. 4.2"
        status: "not-started"
      - name: "Wave equation energy conservation"
        ref: "Ch. 9.2"
        status: "not-started"
      - name: "Korn's inequality → coercivity of elasticity bilinear form"
        ref: "Ch. 11"
        status: "not-started"
        priority: true
  study-plan:
    exam_total: 11
    items:
      - id: weak-formulation
        title: "Set up a weak / variational formulation"
        type: method
        ref: "Ch. 4.1, L07-L08"
        slides: ["Slides/L07.pdf"]
        exam_count: 11
        appearances: ["2026-01-07", "2025-08-25", "2025-06-03", "2025-01-07", "2024-08-26", "2024-05-28", "2023-05-30", "2022-08-18", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "Multiply by test fn, integrate by parts, identify the right space (H¹₀, H¹, mixed). Lift if non-zero Dirichlet."
      - id: coercivity-boundedness
        title: "Show coercivity + boundedness of bilinear form"
        type: proof
        ref: "Ch. 4.2"
        slides: ["Slides/L07.pdf"]
        exam_count: 11
        appearances: ["2026-01-07", "2025-08-25", "2025-06-03", "2025-01-07", "2024-08-26", "2024-05-28", "2023-05-30", "2022-08-18", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "Use Cauchy-Schwarz for boundedness; Friedrichs/Poincaré + parameter combination for coercivity."
      - id: stability-bound-h1
        title: "Bound ‖u‖_H¹ in terms of data"
        type: technique
        ref: "Ch. 4.3"
        exam_count: 9
        appearances: ["2026-01-07", "2025-01-07", "2024-05-28", "2022-05-31", "2021-08-18", "2021-06-01", "2024-08-26", "2025-06-03", "2025-08-25"]
        note: "Test with v = u, use coercivity + Cauchy-Schwarz on RHS, absorb."
      - id: heat-eigenfunction-expansion
        title: "Heat equation via eigenfunction expansion E(t)v = Σ e^(-λ_i t)(v,φ_i)φ_i"
        type: method
        ref: "Ch. 8.1"
        slides: ["Slides/L03.pdf", "Slides/L04.pdf"]
        exam_count: 11
        appearances: ["2026-01-07", "2025-08-25", "2025-06-03", "2025-01-07", "2024-08-26", "2024-05-28", "2023-05-30", "2022-08-18", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "Always one parabolic problem; usually wants stability, smoothing, or decay estimate."
      - id: heat-smoothing
        title: "Smoothing estimate ‖∂ₜE(t)v‖_L² ≤ Ct⁻¹‖v‖_L²"
        type: proof
        ref: "Ch. 8.2"
        exam_count: 5
        appearances: ["2025-08-25", "2025-06-03", "2024-05-28", "2022-08-18", "2022-05-31"]
        note: "Use spectral expansion: ‖∂ₜu‖² = Σ λ²ᵢe^(-2λᵢt)|cᵢ|² ≤ (sup x²e^(-2xt)) ‖v‖² with sup at x = 1/t."
      - id: heat-stability
        title: "L² stability ‖E(t)v‖ ≤ ‖v‖"
        type: proof
        ref: "Ch. 8.2"
        exam_count: 6
        appearances: ["2025-06-03", "2025-01-07", "2024-08-26", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "Energy method: test with u, get d/dt ‖u‖² ≤ 0."
      - id: fem-galerkin
        title: "Formulate Galerkin FEM (Vh ⊂ V, restrict trial+test)"
        type: method
        ref: "Ch. 5.1"
        slides: ["Slides/L09.pdf"]
        exam_count: 9
        appearances: ["2025-08-25", "2025-06-03", "2024-08-26", "2024-05-28", "2023-05-30", "2022-08-18", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "Replace V with Vh in weak form; mass + stiffness matrix."
      - id: fem-error-h1
        title: "A priori H¹/energy error: Céa + interpolation → O(h)"
        type: proof
        ref: "Ch. 5.4"
        slides: ["Slides/L09.pdf"]
        exam_count: 9
        appearances: ["2025-08-25", "2025-06-03", "2024-08-26", "2024-05-28", "2023-05-30", "2022-08-18", "2022-05-31", "2025-01-07", "2026-01-07"]
        note: "‖∇(u-uh)‖ ≤ inf vh∈Vh ‖∇(u-vh)‖ ≤ Ch‖u‖_H². Need u ∈ H²."
      - id: fem-error-l2-aubin-nitsche
        title: "L² error via Aubin-Nitsche duality → O(h²)"
        type: proof
        ref: "Ch. 5.5"
        exam_count: 2
        appearances: ["2025-08-25", "2024-08-26"]
        note: "Set up dual problem with RHS = u - uh, exploit Galerkin orthogonality."
      - id: eigenvalue-orthogonality
        title: "Eigenfunction orthogonality + real positive eigenvalues"
        type: proof
        ref: "Ch. 6.2"
        exam_count: 6
        appearances: ["2026-01-07", "2025-01-07", "2023-05-30", "2022-08-18", "2021-06-01", "2021-08-18"]
        note: "Test with another eigenfunction; positivity from Rayleigh quotient ≥ 0."
      - id: lax-milgram
        title: "Lax-Milgram conditions for unique solvability"
        type: concept
        ref: "Ch. 4.2"
        exam_count: 11
        appearances: ["2026-01-07", "2025-08-25", "2025-06-03", "2025-01-07", "2024-08-26", "2024-05-28", "2023-05-30", "2022-08-18", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "V Hilbert; a(·,·) bilinear bounded coercive; ℓ ∈ V*. Then ∃! u ∈ V."
      - id: friedrichs-poincare
        title: "Friedrichs / Poincaré inequality"
        type: proof
        ref: "Ch. 4.2"
        exam_count: 6
        appearances: ["2025-06-03", "2024-08-26", "2024-05-28", "2022-05-31", "2021-08-18", "2021-06-01"]
        note: "Hint usually given: ‖v‖² = ∫v²Δφ dx for φ = |x|²/(2d), then IBP."
      - id: parabolic-max-principle
        title: "Parabolic maximum principle (state and prove)"
        type: proof
        ref: "Ch. 8.4"
        slides: ["Slides/L04.pdf"]
        exam_count: 4
        appearances: ["2026-01-07", "2024-08-26", "2022-05-31", "2024-05-28"]
        note: "Standard 'state and prove' classic. Typically proved via interior critical point + boundary argument."
      - id: trace-theorem
        title: "Trace theorem γ: H¹(Ω) → L²(Γ)"
        type: proof
        ref: "Ch. 7.2"
        exam_count: 4
        appearances: ["2025-01-07", "2023-05-30", "2022-08-18", "2024-05-28"]
        note: "Set Ω = unit square. Density of C¹ in H¹ + integration along grid lines."
      - id: min-max-principle
        title: "Min-max principle for n-th eigenvalue"
        type: proof
        ref: "Ch. 6.4"
        exam_count: 3
        appearances: ["2025-06-03", "2024-05-28", "2022-05-31"]
        note: "λ_n = min over n-dim subspaces V_n ⊂ H¹₀ of max Rayleigh quotient over v ∈ V_n."
      - id: heat-be-galerkin
        title: "Backward Euler-Galerkin / Crank-Nicolson scheme for heat eq"
        type: method
        ref: "Ch. 10"
        slides: ["Slides/L09.pdf"]
        exam_count: 7
        appearances: ["2025-01-07", "2024-05-28", "2023-05-30", "2022-08-18", "2021-08-18", "2024-08-26", "2025-06-03"]
        note: "Mass + stiffness matrix; show discrete L² stability ‖U^n‖ ≤ ‖U⁰‖."
      - id: elasticity-rigid-motions
        title: "ε(v)=0 for rigid motions; Korn for coercivity"
        type: proof
        ref: "Ch. 11.1"
        exam_count: 10
        appearances: ["2026-01-07", "2025-08-25", "2025-06-03", "2025-01-07", "2024-08-26", "2024-05-28", "2022-05-31", "2022-08-18", "2021-08-18", "2021-06-01"]
        note: "Problem 5 fixture in nearly every exam. Memorize: rigid v = α + Mx with M antisymmetric. Korn: C‖∇v‖ ≤ ‖ε(v)‖."
      - id: wave-energy-conservation
        title: "Wave equation energy conservation / decay"
        type: proof
        ref: "Ch. 9.2"
        slides: ["Slides/L05.pdf", "Slides/L06.pdf"]
        exam_count: 3
        appearances: ["2025-06-03", "2023-05-30", "2022-05-30"]
        note: "Test with u̇, get d/dt[½‖u̇‖² + ½|u|²_H¹] = 0."
      - id: neumann-compatibility
        title: "Neumann compatibility ∫f + ∫g = 0; singular stiffness"
        type: concept
        ref: "Ch. 4.4"
        exam_count: 3
        appearances: ["2023-05-30", "2022-08-18", "2025-08-25"]
        note: "Test with v = 1 to derive necessary condition; constant in null space of stiffness matrix."
      - id: sobolev-embedding
        title: "Sobolev embedding & Hölder argument for L^p bounds"
        type: technique
        ref: "Ch. 7.1"
        exam_count: 2
        appearances: ["2025-06-03", "2021-06-01"]
        note: "‖v‖_L^p ≤ C‖∇v‖_L² in 2D/3D; combine with Hölder to bound ‖∇u‖ in terms of ‖f‖_L^q for q < 2."
      - id: ref-element-fem
        title: "Reference triangle: local mass matrix, P2 basis"
        type: technique
        ref: "Ch. 5.2"
        exam_count: 1
        appearances: ["2021-08-18"]
        note: "Open-book / online exam type problem. Compute Mij = ∫_T φᵢφⱼ dx by exact integration."
weekly_plans:
  13:
    book: "Ch. 1 Introduction, classification"
    slides:
      - "Slides/L01.pdf"
      - "Slides/L02.pdf"
  14:
    book: "Ch. 8 Parabolic (heat) equation"
    slides:
      - "Slides/L03.pdf"
      - "Slides/L04.pdf"
  16:
    book: "Ch. 9 Hyperbolic (wave) equation"
    slides:
      - "Slides/L05.pdf"
      - "Slides/L06.pdf"
  17:
    book: "Ch. 3 Elliptic (Laplace/Poisson) equation"
    slides:
      - "Slides/L07.pdf"
  18:
    book: "Ch. 7 Fourier series and transforms (best guess)"
    slides:
      - "Slides/L08.pdf"
  19:
    book: "Ch. 5 Green's functions, FEM intro"
    slides:
      - "Slides/L09.pdf"
  20:
    book: "Ch. 4 Variational formulation, Lax-Milgram"
    slides:
      - "Slides/L10.pdf"
  21:
    book: "Review"
    slides:
      - "Slides/L11.pdf"
---
