# PDE old-exam topic analysis (TMA026/MMA430)

11 exams analyzed: 2021-06-01, 2021-08-18, 2022-05-31, 2022-08-18, 2023-05-30, 2024-05-28, 2024-08-26, 2025-01-07, 2025-06-03, 2025-08-25, 2026-01-07.

Each exam has 5 problems × ~3 sub-parts = ~15 question fragments. Below is the count of how many of the 11 exams contained at least one question on each topic.

## Tier S — appears in (almost) every exam (★★★★★)

| Topic                                                             | 11/11 exams |
|-------------------------------------------------------------------|-------------|
| Derive a weak / variational formulation                           | 11          |
| Show coercivity + boundedness of a bilinear form                  | 11          |
| Heat-equation analysis (E(t), eigenfunction expansion, smoothing) | 11          |
| Stability bound ‖u‖_H1 ≤ C·data                                   |  9          |
| FEM formulation + a priori error in H¹/energy norm                |  9          |
| Linear elasticity (problem 5 fixture: rigid motions / Korn / weak) | 10          |
| Eigenvalue properties (orthogonality, real, positive)             | 10          |

## Tier A — frequent, expect at least one (★★★★)

| Topic                                                              | count |
|--------------------------------------------------------------------|-------|
| Heat: BE-Galerkin or CN-Galerkin discrete scheme                   |  7    |
| Heat smoothing  ‖E(t)v‖_H1 ≤ C·t^(-1/2)·‖v‖                        |  5    |
| Friedrichs / Poincaré inequality (state and prove or use)          |  6    |
| Galerkin orthogonality / Pythagorean identity                      |  4    |
| λ_1 ≤ C·κ for Robin eigenvalue                                     |  3    |

## Tier B — recurring "state and prove" theorems (★★★)

| Topic                                                              | count |
|--------------------------------------------------------------------|-------|
| Parabolic maximum principle (state and prove)                      |  4    |
| Trace theorem on unit square (state and prove)                     |  3    |
| Min-max principle for the n-th eigenvalue (state and prove)        |  3    |
| Wave equation energy conservation / decay                          |  3    |
| Neumann compatibility ∫f + ∫g = 0 / singular stiffness matrix      |  3    |
| Eigenvalue domain / boundary-condition comparison                  |  3    |

## Tier C — niche but seen (★★)

| Topic                                                              | count |
|--------------------------------------------------------------------|-------|
| L² error estimate via Aubin-Nitsche duality                        |  2    |
| Sobolev embedding / Hölder bound on ‖∇u‖                           |  2    |
| Lifting non-homogeneous Dirichlet (u = u_0 + g)                    |  1    |
| Quadrature error f − f_h in FEM                                    |  1    |
| Reference triangle: local mass matrix, P2 basis                    |  1    |

## Per-exam topic tags (problem.subproblem → topic)

```
2026-01-07:
  1.a  variational-minimization
  1.b  fem-galerkin-orthogonality
  2.a  weak-formulation (anisotropic Poisson)
  2.b  coercivity-boundedness
  2.c  stability-bound-h1
  3.a  eigenvalue-orthogonality
  3.b  eigenvalue-bound-robin
  4    parabolic-max-principle
  5.a  elasticity-rigid-motions
  5.b  elasticity-kernel

2025-08-25:
  1.a  weak-formulation-lifting
  1.b  max-principle-elliptic
  1.c  fem-error-h1
  2.a  heat-eigenfunction-expansion
  2.b  heat-l2-decay
  2.c  heat-smoothing
  3.a  h10-closed-subspace
  3.b  lax-milgram-conditions
  3.c  abstract-bilinear-example
  4    parabolic-fem-l2-error (Aubin-Nitsche)
  5    elasticity-thermo

2025-06-03:
  1.a  fem-galerkin-pythagorean
  1.b  sobolev-embedding-bound
  1.c  friedrichs-inequality
  2    fem-error-perturbed-coefficient
  3    heat-stability + heat-smoothing + heat-regularity
  4.a  wave-eigenfunction-expansion
  4.b  wave-energy-conservation
  4.c  elastic-wave-formulation
  5    min-max-principle

2025-01-07:
  1    trace-theorem
  2    weak-formulation-robin + coercivity-boundedness + stability-bound-h1
  3    eigenvalue-orthogonality + eigenvalue-bound
  4    heat-stability + heat-be-galerkin + heat-discrete-decay
  5    elasticity-rigid-motions + elasticity-kernel

2024-08-26:
  1    friedrichs-inequality
  2.a  fem-formulation-robin
  2.b  fem-error-h1
  2.c  fem-error-l2-aubin-nitsche
  3    heat-stability-with-source (Robin)
  4    parabolic-max-principle
  5    elasticity-weak-form + elasticity-coercivity-korn

2024-05-28:
  1    sobolev-spaces-radial
  2    weak-formulation-robin + stability-bound-h1 + fem-error-h1
  3    min-max-principle
  4    heat-smoothing + heat-max-norm + heat-galerkin-semi
  5    elasticity-weak-form + elasticity-coercivity-korn

2023-05-30:
  1    trace-theorem
  2    weak-formulation-neumann + neumann-compatibility + fem-neumann-singular
  3    eigenvalue-weak-form-robin + eigenvalue-positivity + eigenvalue-comparison
  4    heat-galerkin-semi + discrete-laplacian + heat-stability-with-source
  5    wave-damped-weak + wave-damped-energy + wave-ode-coeffs

2022-08-18:
  1    weak-formulation-neumann + fem-formulation + fem-error-h1 + neumann-compatibility
  2    eigenvalue-orthogonality + eigenvalue-parseval-h1 + eigenvalue-parseval-laplacian
  3    heat-smoothing + heat-smoothing-higher-order
  4    heat-cn-galerkin + heat-cn-stability
  5    trace-inequality

2022-05-31:
  1    weak-formulation + fem-formulation + fem-error-h1 + fem-quadrature-error
  2    poincare-inequality-sharp + eigenvalue-domain-monotonicity + eigenvalue-neumann-dirichlet
  3    heat-semigroup + heat-smoothing-exp
  4    parabolic-max-principle
  5    elasticity-rigid-motions + elasticity-kernel

2021-08-18 (online, all aids):
  1    poincare-mixed-bc + stability-bound-h1
  2    fem-local-mass + fem-p2-basis
  3    eigenvalue-steklov-weak + eigenvalue-positivity
  4    heat-max-norm + heat-cn-galerkin
  5    elasticity-rigid-motions + korn-inequality-proof

2021-06-01 (home, all aids):
  1    fem-galerkin-pythagorean + sobolev-embedding-bound + poincare-inequality
  2    weak-formulation + coercivity-boundedness + stability-bound-h1
  3    eigenvalue-orthogonality + eigenvalue-bound-robin
  4    heat-fem-ode-matrix + heat-fem-discrete-eigen
  5    elasticity-thermo
```

## Take-aways for exam strategy

1. **Always-asked machinery** — drilling these is the highest expected value:
   - Set up a weak form (lift if non-zero Dirichlet, use Friedrichs/Poincaré for the bound).
   - Prove coercivity + boundedness on the stated space; cite Lax-Milgram.
   - Galerkin FEM + Céa's lemma + interpolation → H¹ error in `O(h)` (or H² if available).
   - Spectral analysis of −Δ: orthogonality, real-positive eigenvalues, expansions.
   - Heat equation via E(t): stability ‖E(t)v‖ ≤ ‖v‖, smoothing ‖∂_t E(t)v‖ ≤ C/t·‖v‖, regularity ‖E(t)v − v‖ ≤ t·‖Δv‖.

2. **Problem-5 fixture: linear elasticity** appears in 10/11 exams. Memorize:
   - ε(v) = 0 ⇒ rigid motions (translation + infinitesimal rotation).
   - Weak form on (H¹_0)^d, symmetric/bounded/coercive via Korn.
   - Stationary thermo-elasticity coupling (when θ appears).

3. **Re-curring "state and prove" classics** (rotate every 2-3 years):
   - Trace theorem on unit square.
   - Min-max for n-th eigenvalue.
   - Parabolic max principle.
   - Friedrichs / Poincaré.

4. **Discrete schemes**: be ready for backward Euler-Galerkin and Crank-Nicolson-Galerkin matrix forms, and stability of the discrete L² norm.
