# Source ledger

One row per source. Identifiers verified against the publisher record or the live
artifact on 8 December 2026. Prose is written from this file, not the other way round.

## A. Primary papers

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 1 | L. Alpöge, R. Furman, "More than two thirds of the zeta zeros are simple and on the critical line" | arXiv:2608.13637, submitted 13 Aug 2026, v2 19 Aug 2026 | The two-thirds theorem: statements, constants, method (Montgomery's 1973 deduction made unconditional via a rank-trace inequality on a finite compression of Weil's Hermitian form, Sylvester's law of inertia for off-line pairs) |
| 2 | S. Gao, "Counterexamples to the Jacobian conjecture in dimensions greater than two" | arXiv:2608.00222, submitted 31 Jul 2026, v2 4 Nov 2026 | The tangent-sweep mechanism behind Alpöge's counterexample; generalisation to direction fields on hypersurfaces; counterexamples in every dimension > 2 |
| 3 | L. Alpöge, T. Buckmaster, M. P. Coiculescu, "Finite-Time Singularity Formation for the Three-Dimensional Euler Equations" | arXiv:2611.26772, submitted 19 Nov 2026, 55 pp, 3 figures, "LLM-assisted and Lean formalized" | The Euler singularity: smooth periodic data, velocity bounded, vorticity at origin diverges, Craik-Criminale waves as multi-scale building blocks |
| 4 | L. Alpöge, T. Buckmaster, "Finite-time blow-up for the Navier-Stokes equations" | paper/finite-time-blow-up-navier-stokes.pdf in tristanbuckmaster/navier-stokes, 79 pp, version of 20 Nov 2026 | The Navier-Stokes blow-up claim; Theorem 1.1, Theorem 7.1, Corollary 7.2, Appendix B |

## B. Lean artefacts

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 5 | anthropics/formal-math, zeta23 | github.com/anthropics/formal-math/tree/main/zeta23; Lean v4.33.0-rc2; Mathlib 51e6992efd06126df61a496bebf8f49482a4e129 | The 17 trusted statements (Theorems A-E) in Challenge.lean; Solution.lean proofs; comparator.json; sorry-free; axioms propext, Classical.choice, Quot.sound |
| 6 | alerad/alpoge-lean | github.com/alerad/alpoge-lean; Lean v4.32.0, Mathlib v4.32.0; Apache-2.0; DOI 10.5281/zenodo.21461528 | 11 files, no sorry. Jacobian det = -2; three-point fibre; missed curve; fibre cubic and its discriminant; incidence-space structure theorem; wall stratification; fibre cardinality 0/1/3 |
| 7 | KitaKen1/jacobian-conjecture-counterexample-lean | github.com/KitaKen1/jacobian-conjecture-counterexample-lean; Apache-2.0 | Minimal single-file formalisation; the explicit map and the two-point collision |
| 8 | mcoiculescu/EulerBlowupPublic | github.com/mcoiculescu/EulerBlowupPublic; Lean v4.34.0-rc2 | Euler formalisation in one-to-one correspondence with the paper; spine.json ledger; VerifySpine.lean; TorusEuler.Paper.Statement.theorem_1_1 / TorusEuler.theorem11 |
| 9 | tristanbuckmaster/navier-stokes | github.com/tristanbuckmaster/navier-stokes; Lean v4.33.1 | Navier-Stokes formalisation, ~2,270 files, ~600,000 lines; statement files + Solution.lean + comparator*.json |

## C. Announcements and commentary

| # | Source | Identifier / locator | What it supports |
|---|---|---|---|
| 10 | L. Alpöge, X post announcing the Jacobian counterexample | x.com/__alpoge__/status/2079028340955197566 | The announcement and its date |
| 11 | AFP entry "Formal Verification of an Explicit Counterexample to the Jacobian Conjecture" | isa-afp.org/browser_info/current/AFP/Jacobian_Counterexample | Independent Isabelle/HOL verification; date discrepancy note |
| 12 | T. Tao, "Unforced Euler singularity, unforced Navier-Stokes singularity, and the Generalized Riemann Hypothesis" | terrytao.wordpress.com/tag/ai/ | Independent assessment of the Euler and Navier-Stokes claims |
| 13 | isitsolved.com/people/levent-alpoge | retrieval 8 Dec 2026 | The five-problem list and status labels |
| 14 | isitsolved.com/navier-stokes | retrieval 8 Dec 2026 | Navier-Stokes status: claimed, Lean-checked, certificate not released |
| 15 | M. Rubinstein, "Alpöge's 41 Lean files described", Draft 0.5, 7 Dec 2026 | math.uwaterloo.ca/~mrubinst/alpoge_41_statements/ | File-by-file description of the statements-only archive; the constants (Ackermann, iterated exponentials) |

## D. Excluded by scope

| Source | Reason |
|---|---|
| Hadwiger's covering conjecture in 3D, arXiv:2611.32334 | Author is Dror Aiger (Google), credited to Gemini 4 Carbon. Not Alpöge. |
| Invariant subspace counterexample on l^2, anthropics/formal-math/isp-hilbert-spaces | Paper credited to Claude (Anthropic), not Alpöge. |
| Extended Riemann hypothesis for totally real and CM fields | Axiom Math, conditional on three published theorems. Not Alpöge. |
| The 41 statements-only files (alpo.ge/statements_only.tar.gz) | Every file ends in sorry; no proofs exist. Out of scope per owner decision. |
| Riemann hypothesis; GRH for Dirichlet L-functions | Already covered by "Is the Riemann Hypothesis Solved?", DOI 10.5281/zenodo.24408811 |

## E. Verified constants and statements

### E.1 Alpöge's Keller map (source 6, Alpoge/Basic.lean)

    F(x,y,z) = ( (1+xy)^3 z + y^2 (1+xy)(4+3xy),
                 y + 3x (1+xy)^2 z + 3x y^2 (4+3xy),
                 2x - 3x^2 y - x^3 z )

- formal Jacobian determinant identically -2 over Z
- identifies (0, 0, -1/4), (1, -3/2, 13/2), (-1, 3/2, 13/2)
- fibre cubic: cT^3 - 2T^2 + bT - 2a, discriminant exactly -4W
- W = 27a^2c^2 - 18abc + 16a + b^3c - b^2
- missed curve s -> (s^2/12, s, 4/(3s)); triple-root stratum {12a = b^2, 3bc = 4}
- every rational fibre over a field with 2 != 0 has cardinality 0, 1 or 3

### E.2 zeta23 constants (source 5, Challenge.lean)

- cMT = sqrt(2) * tan(1/sqrt 2) / (1 + (1/sqrt 2) * tan(1/sqrt 2)) = 0.7532960...
- 1/cMT = 1/2 + 2^(-1/2) * cot(2^(-1/2)) is the Montgomery-Taylor constant
- Theorem D proportions: 2 - 1/cMT = 0.67250..., (3 - 1/cMT)/2 = 0.83625...
- Theorem A: N0*/N >= 2/3; Theorem B: N0s/N >= 2/3; Theorem C: Nd/N >= 5/6
- previous unconditional records: 5/12 and 0.6603
- liminf formalised as the epsilon-form: for all eps > 0, exists T0, for all T >= T0, (c - eps) N(T) <= X(T)

### E.3 Labelling mismatch between repository and paper (source 5, README)

The repository's labels A-E are not the paper's. In the arXiv version, B and C are
Theorem A(i) and A(ii); D is the Montgomery-Taylor improvement stated alongside them;
E is Theorem B; and repository-A (N0* >= N0s) is the companion in the paper's Appendix A.

### E.4 Divergent derivations of the same constant (source 5, README)

The 5/6 of Theorem C is obtained in the repository from the rank-trace inequality of
section 3 with parameter c = 3 (Zeta23.ZeroSide.ZeroBlockData.mult_three), while the
paper's text derives the same 5/6 from Proposition 4.5(iii) with c = 2.

### E.5 Results proved beyond the paper's statements (source 5, README)

The rank-trace certificate ("Lemma R") is proved tight: for on-line atoms with integer
multiplicities m_j <= c on orthonormal vectors together with b pair-blocks of eigenvalue c,
2c tr(P+Q) - ||P+Q||_F^2 = sum_j k_c(m_j) + c^2 b. The inequality cannot be improved
using only these quantities. A second topic, the zeros of xi', carries six further
statements, checked with Comparator but not part of the Palomar submission.
