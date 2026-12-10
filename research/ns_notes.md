# Navier–Stokes finite-time blow-up: verified primary-source research note

**Scope.** Raw material for chapters 9–11 of *After the Riemann Hypothesis* on the Alpöge–Buckmaster
Navier–Stokes finite-time blow-up claim and its Lean formalisation. This is a source note, not book
prose. Every factual claim below is either a verbatim quotation with a file path and line number, or a
PDF page number. Anything I could not verify is quarantined under **NOT VERIFIED** or in
Section 10 *OPEN ITEMS FOR THE AUTHOR*.

## 0. How this note was produced (provenance)

- **Repository snapshot.** The on-disk checkout at `lean/navier-stokes` did **not** complete: `research/raw/checkout.log`
  never printed `ALL_DONE`, and at the time of writing the working tree still contained only 410 files with
  2285 files staged as deleted (`git status --porcelain` → `2285 D`, `3 ??`). The detached script
  `research/raw/checkout_detached.sh` had only reached its first iteration (`=== euler 06:20:11 ===`), stuck in
  `git checkout -f HEAD -- .`.
  I therefore worked from a **read-only git snapshot** of the single commit `ad53419`, produced with
  `git archive HEAD | tar -x` into a scratch directory. This is byte-identical to the committed tree and
  contains the complete 2285-file repository including the paper PDF. **All paths below refer to that
  committed tree** (`lean/README.md:68` = `lean/README.md` line 68 of commit `ad53419`).
- **Paper text.** `paper/finite-time-blow-up-navier-stokes.pdf` extracted with `pdftotext` (both
  `-layout` and plain modes). PDF metadata: 79 pages, `pdfTeX-1.40.22`, CreationDate `Fri Nov 20 13:22:26 2026 UTC`,
  not encrypted. Printed page number = PDF page number throughout (verified: the running header
  "50 LEVENT ALPÖGE AND TRISTAN BUCKMASTER" sits on PDF page 50).
- **Not done, deliberately.** No `lake build`, no `lake exe cache get`, no Lean compilation (per the
  standing constraint on this host). No file under `/workspace/alpoge-book/source/` was written or read. Nothing under
  `lean/formal-math/zeta23` was touched.
- **Text extraction caveat.** `pdftotext` flattens super/subscripts. In particular `κ ∈ (0, 4¹)` in the
  extracted text is `κ ∈ (0, 4^{-1}) = (0, 1/4)`, and `c(1 − t)^{-1/4}` appears as `c (1 − t)− 4`. Quotations below
  preserve the extracted characters, and where the reading matters I give the intended mathematics in
  brackets.

---

## 1. Repository inventory

### 1.1 Size, and how it was counted

Counted on the `git archive HEAD` snapshot (2,285 files).

| Measure | Value | Method |
|---|---|---|
| Total files | **2,285** | `find . -type f ¦ wc -l` |
| `.lean` files | **2,271** | `find . -type f -name '*.lean' ¦ wc -l` |
| Total lines, all files | **624,233** | `find . -type f -print0 ¦ xargs -0 cat ¦ wc -l` |
| Total lines, `.lean` only | **616,060** | same, restricted to `-name '*.lean'` |
| Total lines, all files (cross-check) | **624,233** | `find . -type f -print0 ¦ xargs -0 wc -l ¦ tail -1` — identical to the `cat¦wc -l` figure |

By extension: 2271 `.lean`, 7 `.json`, 2 `.md`, 2 no-extension files (`lean/NOTICE`, `lean/lean-toolchain`),
1 `.toml`, 1 `.pdf`, 1 `.gitignore`.

The README's own claim matches the Lean-only count:

> The library is large (about 2,270 files and 600,000 lines), and a full build needs a great deal of memory and
> time.
>
> — `README.md:31-32`

### 1.2 Directory layout

**Repository root** (2 directories + `README.md` + `.gitignore`):

| Path | Purpose (one line) |
|---|---|
| `paper/` | The paper itself: `paper/finite-time-blow-up-navier-stokes.pdf` (79 pp., version of 20 Nov 2026). |
| `lean/` | The Lean 4 package: the statement layer (`*Challenge.lean`, `CellLayerTheorems.lean`, `Solution.lean`) plus the proof library `Breakdown/`. |
| `README.md` | Root README: contents, build instructions, "What is and is not here", state of the Lean text. |
| `.gitignore` | `.lake/`, `.DS_Store`, `build/`. |

**Package root `lean/`** — the *statement layer*: 12 `.lean` files outside `Breakdown/` (10 statement files with `sorry`, `Solution.lean`, `scripts/PrintAxioms.lean`), 14,675 lines in total. Then:

| Path | Purpose |
|---|---|
| `lean/Breakdown/` | The proof library: 2,259 `.lean` files, 601,385 lines — the actual mathematics. |
| `lean/Challenge.lean` | **The headline statement file.** Definitions + `breakdown_on_space`, `breakdown_on_torus`, `breakdown_on_space_of_weak`, all with `sorry`. |
| `lean/CertificateChallenge.lean` | Earlier certificate definition (`IsCertificate`) + `certificate_orbit`. |
| `lean/ExtendedCertificateChallenge.lean` | Extended certificate definition (`IsExtendedCertificate`) + `extended_certificate_orbit`. |
| `lean/CoerciveChallenge.lean` | Sufficient conditions for the certificate's coercive estimate (mode weights). |
| `lean/ExtendedCoerciveChallenge.lean` | Same for the *extended* certificate; contains `PieceMultiplierDensityWeakHolds` (paper's Prop. B.1). |
| `lean/CellLayerChallenge.lean` | 7,086 lines: the Appendix-B-shaped data and the 15-condition `CellSystemCondition`. |
| `lean/CellLayerTheorems.lean` | The same three theorems stated on top of `Breakdown/CertCell/StatementDefs.lean` (the comparator's target module). |
| `lean/FractionalChallenge.lean`, `FractionalCertificateChallenge.lean`, `FractionalCellSystemChallenge.lean` | Fractional-dissipation (`1 < α < 5/4`) variants — **not used by the paper**. |
| `lean/Solution.lean` | 361 lines: the proof layer; proves every `sorry` from `Breakdown/`. |
| `lean/scripts/PrintAxioms.lean` | 27 `#print axioms` commands for the headline theorems. |
| `lean/NOTICE`, `lean/README.md` | Prose documentation (Section 4 quotes from these verbatim). |
| `lean/comparator*.json` (6) | Statement/proof pairing with permitted-axiom lists (Section 1.4). |
| `lean/lakefile.toml`, `lean/lake-manifest.json`, `lean/lean-toolchain` | Build configuration. |

**`lean/Breakdown/` subdirectories** (file counts / line counts):

| Subdir | Files | Lines | Purpose (inferred from file names + role) |
|---|---|---|---|
| `Base/` | 2 | 151 | `Framework.lean`, `Realization.lean` — generic abstract framework (realizations). |
| `Profile/` | 23 | 1,563 | Self-similar profile machinery: dilations, change of variables, decay. |
| `Cert/` | 354 | 111,836 | The certificate: assembly, fixed point, coercive estimates, mode/piece weights. |
| `CertCell/` | 462 | 123,030 | The cell-layer ("Appendix B") data, cell calculus, cell matrix trees. |
| `CertTorus/` | 94 | 16,160 | Weak ⇒ smooth profile on the torus; far-field decay; torus blow-up. |
| `CellReduction/` | 127 | 31,237 | Reduction from cell-layer data to a certificate in the formal sense. |
| `Torus/` | 94 | 22,606 | Blow-up on T³ (period-1 data, dilation of the R³ solution). |
| `Uniqueness/` | 139 | 21,226 | Uniqueness of the solution from its datum; the blow-up argument. |
| `Weak/` | 28 | 3,987 | Weak-profile ⇒ `BreakdownOnSpace` directly (no smooth profile). |
| `Held/` | 5 | 344 | Fixed-point/adjoint-enclosure auxiliary statements (test set, convex compact fixed point, adjoint enclosure). |
| `Spectral/` | 12 | 1,452 | Spectral decomposition of the linearised operator (compact part, dichotomy). |
| `Transfer/` | 25 | 3,612 | Compact/contraction transfer theorems and dichotomies. |
| `FreqTr/` | 47 | 10,979 | Frequency-split treatment of the bilinear term. |
| `Frac/` | 194 | 37,475 | Fractional-dissipation equations (not used by the paper). |
| `FracCell/` | 488 | 172,293 | Fractional cell-layer analogue (not used by the paper). |
| `FracCert/` | 164 | 43,333 | Fractional certificate (not used by the paper). |
| `Defs.lean` | 1 | — | Core definitions (`IsSmoothSolution`, `BreakdownOnSpace`, `PeriodicSimilarityProfileExists`, …). |

### 1.3 Toolchain, Mathlib revision, licence

- **Lean toolchain** — `lean/lean-toolchain`, verbatim:
  > `leanprover/lean4:v4.33.1`
- **Mathlib revision** — `lean/lakefile.toml`:
  > `rev = "0df444a360eaa60ab8c11dca51a86af692955474"`
  and `lean/lake-manifest.json` agrees:
  > `"rev": "0df444a360eaa60ab8c11dca51a86af692955474"` / `"inputRev": "0df444a360eaa60ab8c11dca51a86af692955474"`
  Other pinned dependencies in the manifest: `plausible` (`b7eb3304aeae834b12dda98993a37f6a41f6f0bb`),
  `LeanSearchClient` (`5f4d51b81cbd3f6b32b156bfad9056621a040404`).
- **Licence: none.** There is no `LICENSE`/`COPYING` file anywhere in the tree (the complete non-`.lean`, non-PDF
  file list is: `.gitignore`, `README.md`, `lean/NOTICE`, `lean/README.md`, 6 `comparator*.json`,
  `lean/lake-manifest.json`, `lean/lakefile.toml`, `lean/lean-toolchain`). The GitHub API reports
  `"license": null`. An open issue asks for this: issue #5, *"Please add a LICENSE file"* (open,
  Daniel-Mietchen, 2026-11-21).
- **Repository metadata** (GitHub API, `tristanbuckmaster/navier-stokes`): created 2026-11-20T10:40:33Z, last
  push 2026-11-20T13:33:18Z, default branch `main`, 477 stars, 35 forks, 9 open issues, single commit
  `ad53419`, not archived, not private.

### 1.4 The six `comparator*.json` files

All six have the identical schema: `challenge_module`, `solution_module`, `theorem_names`,
`permitted_axioms`, `enable_nanoda`. Every one lists exactly
`["propext", "Quot.sound", "Classical.choice"]` as permitted axioms and `"enable_nanoda": false`.

| File | `challenge_module` | `solution_module` | Theorems covered |
|---|---|---|---|
| `lean/comparator.json` | `Challenge` | `Solution` | `Breakdown.breakdown_on_space`, `Breakdown.breakdown_on_torus`, `Breakdown.breakdown_on_space_of_weak` |
| `lean/comparator-certificate.json` | `ExtendedCoerciveChallenge` | `Solution` | `Breakdown.certificate_orbit`, `Breakdown.ModeWeights.multiplier_density`, `Breakdown.ModeWeights.mode_azimuthal_gain`, `Breakdown.ModeWeights.stretch_mean_bound`, `Breakdown.ModeWeights.multiplierInequality_of_density`, `Breakdown.PieceWeights.piece_multiplier_density`, `Breakdown.PieceWeights.multiplierInequality_of_pieceDensity`, `Breakdown.extended_certificate_orbit`, `Breakdown.CoerciveWeak.extendedCoerciveClause_of_pieceData` (9) |
| `lean/comparator-cell-layer.json` | `CellLayerTheorems` | `Solution` | `Breakdown.CellLayerSystem.breakdownOnSpace_of_cell_system_condition`, `…breakdownOnTorus_of_cell_system_condition`, `…breakdownOnSpaceAndTorus_of_cell_system_condition` (3) |
| `lean/comparator-fractional.json` | `FractionalChallenge` | `Solution` | `Breakdown.fractional_breakdown_on_space`, `Breakdown.fractional_breakdown_on_torus` (2) |
| `lean/comparator-fractional-certificate.json` | `FractionalCertificateChallenge` | `Solution` | `Breakdown.SteadyCert.fracCertificate_profile` (1) |
| `lean/comparator-fractional-cell-system.json` | `FractionalCellSystemChallenge` | `Solution` | `Breakdown.CellCert.CellSystem.fractional_breakdown_of_cell_system` (1) |

Note the **coverage gap** the NOTICE itself admits: five auxiliary facts and three consequences are listed in
no comparator file (see Section 8.3).

### 1.5 Occurrences of `sorry` and `axiom`

**`sorry` — 24 occurrences, in 10 files. All 10 are statement-layer files; none is in `Breakdown/` or in
`Solution.lean`.** (Counted with `grep -ro "sorry" --include=*.lean . ¦ wc -l`; the root `README.md` contains the
word once in prose, which is not Lean source.)

| File | Lines | Count |
|---|---|---|
| `lean/Challenge.lean` | 102, 105, 108 | 3 |
| `lean/CertificateChallenge.lean` | 220 | 1 |
| `lean/ExtendedCertificateChallenge.lean` | 259, 263, 267 | 3 |
| `lean/CoerciveChallenge.lean` | 530, 582, 601, 959 | 4 |
| `lean/ExtendedCoerciveChallenge.lean` | 213, 232, 368 | 3 |
| `lean/CellLayerChallenge.lean` | 7052, 7073, 7080 | 3 |
| `lean/CellLayerTheorems.lean` | 16, 22, 29 | 3 |
| `lean/FractionalChallenge.lean` | 76, 80 | 2 |
| `lean/FractionalCertificateChallenge.lean` | 337 | 1 |
| `lean/FractionalCellSystemChallenge.lean` | 4449 | 1 |

**`axiom` — 27 occurrences, in exactly one file: `lean/scripts/PrintAxioms.lean`** (the `#print axioms`
commands). **There is not a single `axiom` declaration in the repository** — i.e. no axiom is introduced
anywhere; the 27 hits are all the string "axioms" inside `#print axioms`. This is the strongest available
evidence for the trust surface (Section 8).

---

## 2. The paper's statements, verbatim

Source: `paper/finite-time-blow-up-navier-stokes.pdf`. Page numbers are the printed page numbers (= PDF page).

### 2.1 The profile, and the hypotheses of Theorem 1.1 — p. 2

> 1.1. Main results. Let S > 0, and let R ∈ O(3) be a linear isometry of R3 . A profile with
> period S and isometry R is a pair (W, q) of smooth functions W : R × R3 → R3 , not identically
> zero, and q : R × R3 → R such that, on R × R3 ,
>            ∂s W + 21 W + 21 (y · ∇)W − ∆W + (W · ∇)W + ∇q = 0,                 div W = 0,
> (1.2)                                       −1
>                                   W (s + S, y) = R W (s, R        y),
> and, for a constant CW and all (s, y) ∈ R × R3 ,
> (1.3)            |W (s, y)| ≤ CW (1 + |y|)−1 ,     |∇W (s, y)| ≤ CW (1 + |y|)−2 .

i.e. (1.2) is `∂_s W + ½W + ½(y·∇)W − ∆W + (W·∇)W + ∇q = 0`, `div W = 0`, and
`W(s+S, y) = R W(s, R^{-1}y)`; (1.3) is `|W| ≤ C_W(1+|y|)^{-1}` and `|∇W| ≤ C_W(1+|y|)^{-2}`.

The Eulerian profile field (1.4), p. 2:

> (1.4)          u∗T (t, x) = (T − t)−1/2 W log   T/(T−t),  x/√(T−t)   (t < T, x ∈ R3 )

### 2.2 Theorem 1.1 — p. 3 (verbatim)

> Theorem 1.1. Let S > 0, and let R be a linear isometry of R3 , that is, a rotation or a rotation
> composed with a reflection. Suppose that there exists a profile (W, q) with period S and isometry
> R, and let u∗T be the field (1.4). Then there exist a divergence-free u0 ∈ Cc∞ (R3 ; R3 ) and a
> smooth solution u of (1.1) on [0, 1) × R3 with datum u0 and finite energy which blows up at
> time 1: there exist κ ∈ (0, 41 ) and constants 0 < c ≤ C such that
>                                1                                 1
>                    c (1 − t)− 4 ≤ k∇u(t)kL2 ≤ C (1 − t)− 4 ,
> (1.6)                                                        1
>                                                                             (0 ≤ t < 1).
>                      k∇(u(t) − u∗1 (t))kL2 ≤ C (1 − t)κ− 4
> Moreover, there exist T ∈ (0, 1], a divergence-free datum in C ∞ (T3 ; R3 ) and a smooth solution
> uper of (1.1) on [0, T ) × T3 with this datum which blows up at time T at the same rate:
>                            1                                             1
>                 c (T − t)− 4 ≤ kuper (t)kH 1 (T3 ) ≤ C (T − t)− 4 ,
> (1.7)                                                                1         (0 ≤ t < T ).
>                   kuper (t) − u∗T (t)kH 1 (B1/16 ) ≤ C (T − t)κ− 4

Reading of the flattened superscripts: `κ ∈ (0, 4^{-1}) = (0, 1/4)`;
(1.6) is `c(1−t)^{-1/4} ≤ ‖∇u(t)‖_{L²} ≤ C(1−t)^{-1/4}` and `‖∇(u(t) − u*₁(t))‖_{L²} ≤ C(1−t)^{κ−1/4}`;
(1.7) is the same with `(T−t)` and `‖uper(t)‖_{H¹(T³)}` / `‖uper(t) − u*_T(t)‖_{H¹(B_{1/16})}`.

Immediately after (p. 3):

> The rate (T − t)−1/4 is that of u∗T : we have k∇u∗T (t)kL2 = (T − t)−1/4 k∇W (s, ·)kL2 , and
> k∇W (s, ·)kL2 is bounded above and below, uniformly in s (Lemma 4.2). … In self-similar variables, u(t, x) = (1 − t)−1/2 U (s, y), the second bound of (1.6)
> reads k∇(U (s, ·) − W (s, ·))kL2 ≤ C e−κs , so that u converges to the profile.

**Remark 1.2 (p. 3)** — the estimate the formalisation leans on:

> Remark 1.2. The bound on ∇W in (1.3) is a consequence of the bound on W and of the first two
> equations of (1.2), with a constant that depends only on CW , and so is the bound |∇2 W (s, y)| ≤
> C (1 + |y|)−3 . This follows, as in [79, Lemma 9.2 and Corollary 9.3], from the interior estimate
> for bounded smooth solutions of the Navier–Stokes equations [79, Lemma 9.1], which requires
> no bound on the pressure, … Thus the hypothesis of Theorem 1.1 is that of a nonzero smooth solution of (1.2) with
> the first bound of (1.3).

### 2.3 Section 1.5 "Formalization" — pp. 9–10 (the paper's own account of the gap)

> 1.5. Formalization. Theorems 1.1 and 7.1 have been formalized in the Lean 4 proof assis-
> tant [41], using its mathematical library Mathlib [73], in the form in which an earlier version
> of this paper stated them. The formal Theorem 1.1 has no rate: for every positive viscosity
> it gives a smooth, compactly supported, divergence-free datum on R3 from which no smooth
> solution of bounded energy exists for all time, and a smooth, periodic, divergence-free datum
> from which no smooth solution with periodic velocity exists for all time. The formal Theo-
> rem 7.1 obtains from a certificate a weak solution of the equation of a profile. For another
> recent use of Lean in fluid mechanics, the verification of a certified computation of water waves,
> see [82].
>
>    The formalization also derives the conclusion of the formal Theorem 1.1, on R3 and on T3 ,
> from conditions on finitely many functions and numbers, which do not include the estimates
> that a certificate assumes for every perturbation. We describe these conditions in Appendix B.
> The formalization contains no data: that the certificate of Subsection 1.1 satisfies them is
> verified by a rigorous computation, involving interval arithmetic, which is not part of the
> formalization.

### 2.4 Theorem 7.1 and Corollary 7.2 — p. 35 (verbatim)

> Theorem 7.1. Suppose that a certificate is given. Then there exist α ∈ K and a profile (W, q)
> with period S = S(α) and isometry I, in the sense of (1.2) and (1.3), such that the field
> v(θ, y) = W (Sθ, y) − Wαa (θ, y) belongs to DSΓ and satisfies
> (7.38)        kvk2 + ω 2 |β a (α)|2 ≤ 4 ε2 ,   sup kv(θ)k 1 ≤ M,          ¯
>                                                                   `(v) = `(α).
>                   w                                         Ḣ
>                                                θ∈R
> Moreover,
> (7.39)    W (s + θ0 S, y) = R W (s, R−1 y)       for all (s, y) ∈ R × R3 and every (R, θ0 ) ∈ Γ.
> Corollary 7.2. If there exists a certificate, then the conclusions of Theorem 1.1 hold, on R3
> and on T3 , with the profile (W, q) of Theorem 7.1, the period S(α) and the isometry I.

(7.38) reads `‖v‖_w² + ω²|β^a(α)|² ≤ 4ε²`, `sup_θ ‖v(θ)‖_{Ḣ¹} ≤ M`, and `ℓ(v) = ℓ̄(α)`.

Supporting propositions, for the method section:

**Proposition 7.10 (p. 42):**

> Proposition 7.10. There exist α ∈ K and a pair (v, β) ∈ DS(α) × Rn which solves (7.12) at
> α and satisfies
> (7.59)                      k(v, β)kw,ω ≤ 2 ε,     sup kv(θ)kḢ 1 ≤ M
>                                                    θ∈R
> and
> (7.60)                                   β a (α) + β = 0.

**Proposition 7.11 (p. 44):**

> Proposition 7.11. Let S > 0, and let W : R×R3 → R3 be a field such that the map θ 7→ W(θ)
> is continuous from R to X, has period 1 and is not identically zero. Suppose that every term
> of TS W + (W · ∇)W is a locally integrable function on R × R3 , with TS as in (7.1), and that
>                                        TS W + (W · ∇)W ' 0
> in the sense of (7.2). Then there exist smooth functions W : R × R3 → R3 and q : R × R3 → R
> such that (W, q) is a profile with period S and isometry I and
>                             W (s, ·) = W Ss
>                                               `
> (7.62)                                            in X       for every s ∈ R.

### 2.5 Appendix B — pp. 49–69

The appendix header, p. 49:

> **Appendix B. Certificates in the formalization**
>
>    In this appendix we describe the form that the formalization (Subsection 1.5) prescribes for
> the data of a certificate, and we derive, from conditions on finitely many functions and numbers
> attached to data of this form, the estimates (7.18), (7.19) and (7.22) and the bounds (7.32)
> to (7.34). The result is Proposition B.14: data of this form that satisfy these conditions
> are a certificate in the sense of Section 7. We prove it here except for two statements, whose
> proofs are in the formalization and which we only describe: Proposition B.1, the inequality for a
> multiplier with which the a priori estimate (7.18) begins (Subsection B.2), and Proposition B.4,
> the inequalities for the cells of a mesh of the meridian plane, from which the rest of this estimate
> is assembled along a tree of matrices (Subsection B.3). In the formalization the two are stated
> for larger classes of perturbations and of right-hand sides. By the conditions of this appendix
> we mean those of Subsections B.1 to B.4 together with the further ones that are named after
> Proposition B.14; together they are the hypothesis of the formal statement. The radial phase
> of Subsection B.1 and the weights of Subsection B.2 are explained in Appendix C.

**Structure of Appendix B** (sub-section start pages, from the PDF): B.1 *The form of the data of a
certificate* p. 50; B.2 p. 53; B.3 p. 56; B.4 p. 59; B.5 p. 60; B.6 p. 61; B.7 p. 62; B.8 p. 63.
Proposition B.1 is on p. 55, Proposition B.4 on p. 59, Proposition B.14 on p. 69.

**Proposition B.14 (p. 69), verbatim:**

> Proposition B.14. Let data of the form of Subsection B.1 be given, with the weights, bounds,
> matrices and numbers of Subsections B.2 to B.4, and suppose that they satisfy the conditions
> of this appendix. Then the set Γ, the set K of (7.29), the periods S(α), the fields Wαa , W r , bi ,
> Fαa , Ξi , ek and ψj , the maps β a and `¯ ≡ 0, the weight w ≡ w∗ , the matrices V and Y , and
> the numbers of the conditions are a certificate in the sense of Section 7.

**The certificate-to-theorem bridge, immediately after (p. 70):**

> By Theorem 7.1 and Corollary 7.2, data as in Proposition B.14 therefore give a profile, and
> the conclusions of Theorem 1.1 on R3 and on T3 . The certificate that will be released consists
> of data of the form of Subsection B.1 that satisfy the conditions of this appendix.

**The un-rewritten conditions, p. 70:**

>    The conditions that we have not written out are of the same kinds as those above. Besides
> the expressions of the coefficients of (B.16) and lower bounds for them, they concern the
> normalization of the pressure in the cells, under which the matrix of a cell is invariant when a
> constant is added to its pressure; the rules by which the unknowns of the cells are expressed
> through the global ones; the parts of W r and of its derivatives that the polynomial models
> leave out, and the groups of harmonics that they couple; the bounds for the errors that are
> absorbed in each cell; the rectangles near the plane y3 = 0; and the symmetry of these data
> under ι 7→ −ι. Apart from inequalities between finitely many numbers, the conditions comprise
> identities between polynomials, bounds for given functions at every point of a cell or of a region,
> uniformly in time and angle, bounds for integrals over a period and R3 , and comparisons of
> matrices.

**Fixed constants, p. 70:**

>    The conditions fix few constants: the weight w∗ = 39/50, the numbers 3/50, 1/1000 and 400 (1+2−18 )
> of (B.21) and (B.22), and the constants 7/2 and 9/2 of the bounds for the stretching term,

**Other Appendix B facts used below:**
- p. 50: *"The weight of (7.14) is constant: w ≡ w∗ = 39/50."*
- p. 50, symmetry group (B.1): `Γ` contains `(R_{π/κ}, 1/2)` and `(R∗, 0)`, where `R∗` is the rotation by π
  about the y1 axis and κ ≥ 3 is an integer; hence `m = 2` in (7.6). For the released certificate κ = 19 (Section 1.1).
- p. 50, harmonics (B.2): `E_ι(θ, φ) = exp i[2π(2ι₂ − ι₁)θ + (π/κ)ι₁φ]`.
- p. 70 (end of Appendix B): the numerical constants.

### 2.6 Appendix C — pp. 70–74

Appendix C is titled *"The computation of the approximate profile"* (p. 70). It describes the **floating-point**
computation that produced the field `W̄`: C.1 the radial phase and its form; C.2 the discretization and
Newton's method; C.3 continuation and refinement; C.4 further fields of the certificate.

Verbatim from C.2 (p. 73), the key sentence separating the two computations:

> The discrete equations are solved by Newton's method. The derivative of the equations with
> respect to the coefficients is the weak form of the linearized operator
> (C.2)          v 7→ ∂s v + 12 v + 12 (y · ∇)v + curl W × v + curl v × W + curl curl v
> at the current field W ; its matrix is not formed, only applied to vectors. … Newton's iteration is stopped after at most five steps.

And, on the *rigorous* verification (p. 73):

> The bounds (7.23) for the residuals (7.10) of a certificate are
> among the conditions that the rigorous computation verifies.

Numerical facts about `W̄` (p. 4): *"it is periodic in s, with the computed period S̄ ≈ 0.36"*; *"The norm of
its gradient in L2 is of order 104 at every time"*; *"By (7.38) and the conditions of Appendix B it differs
from one of the approximate profiles of the certificate by less than 0.017 in Ḣ1 at every time."*; and
(p. 72) *"in the computation the constant that they require is of order 105"* (the decay constant in (7.8)).

---

## 3. The formal statements, verbatim

### 3.1 `lean/Challenge.lean` — the headline statement file (110 lines, `sorry` at 102/105/108)

Namespace `Breakdown`, file `lean/Challenge.lean`.

**Definitions (`lean/Challenge.lean:8-46`), verbatim:**

```lean
structure IsSmoothSolution (ν : ℝ) (u₀ : Space → Space)
    (u : ℝ → Space → Space) (p : ℝ → Space → ℝ) : Prop where
  smooth_velocity : ContDiffOn ℝ ∞ (fun z : ℝ × Space => u z.1 z.2) (Set.Ici 0 ×ˢ Set.univ)
  smooth_pressure : ContDiffOn ℝ ∞ (fun z : ℝ × Space => p z.1 z.2) (Set.Ici 0 ×ˢ Set.univ)
  initial : ∀ x, u 0 x = u₀ x
  momentum : ∀ t > 0, ∀ x,
    deriv (fun τ => u τ x) t + advectionAt (u t) x = ν • sumSecondPartialsAt (u t) x - gradientAt (p t) x
  incompressible : ∀ t > 0, ∀ x, divergenceAt (u t) x = 0

def BreakdownOnSpace : Prop :=
  ∀ ν > 0, ∃ u₀ : Space → Space, ContDiff ℝ ∞ u₀ ∧ HasCompactSupport u₀ ∧
    (∀ x, divergenceAt u₀ x = 0) ∧
    ¬ ∃ (u : ℝ → Space → Space) (p : ℝ → Space → ℝ), IsSmoothSolution ν u₀ u p ∧
      ∃ C : ℝ, ∀ t ≥ 0, ∫⁻ x, ENNReal.ofReal (‖u t x‖ ^ 2) ≤ ENNReal.ofReal C

def BreakdownOnTorus : Prop :=
  ∀ ν > 0, ∃ u₀ : Space → Space, ContDiff ℝ ∞ u₀ ∧
    (∀ i x, u₀ (x + unitVector i) = u₀ x) ∧ (∀ x, divergenceAt u₀ x = 0) ∧
    ¬ ∃ (u : ℝ → Space → Space) (p : ℝ → Space → ℝ), IsSmoothSolution ν u₀ u p ∧
      ∀ t ≥ 0, ∀ i x, u t (x + unitVector i) = u t x

def SimilarityResidual (W : ℝ → Space → Space) (q : ℝ → Space → ℝ) (s : ℝ) (y : Space) : Space :=
  deriv (fun σ => W σ y) s + (1 / 2 : ℝ) • W s y + (1 / 2 : ℝ) • fderiv ℝ (W s) y y
    - sumSecondPartialsAt (W s) y + advectionAt (W s) y + gradientAt (q s) y
```

Note `Space := EuclideanSpace ℝ (Fin 3)` (`lean/Challenge.lean:9`) — i.e. ℝ³ — and `abbrev`-level use of
`unitVector i` for the coordinate derivatives.

**`PeriodicSimilarityProfileExists` — `lean/Challenge.lean:51-61`, verbatim, complete:**

```lean
def PeriodicSimilarityProfileExists : Prop :=
  ∃ (W : ℝ → Space → Space) (q : ℝ → Space → ℝ) (P : ℝ) (R : Space ≃ₗᵢ[ℝ] Space) (C : ℝ),
    0 < P ∧
    ContDiff ℝ ∞ (fun z : ℝ × Space => W z.1 z.2) ∧
    ContDiff ℝ ∞ (fun z : ℝ × Space => q z.1 z.2) ∧
    (∀ s y, SimilarityResidual W q s y = 0) ∧
    (∀ s y, divergenceAt (W s) y = 0) ∧
    (∀ s y, W (s + P) y = R (W s (R.symm y))) ∧
    (∃ s y, W s y ≠ 0) ∧
    (∀ s y, ∀ j ≤ 2, ‖iteratedFDeriv ℝ j (W s) y‖ ≤ C / (1 + ‖y‖) ^ (j + 1)) ∧
    (∀ s y, ‖fderiv ℝ (q s) y‖ ≤ C / (1 + ‖y‖) ^ 3)
```

**The three headline theorems — `lean/Challenge.lean:101-108`, verbatim:**

```lean
theorem breakdown_on_space (h : PeriodicSimilarityProfileExists) : BreakdownOnSpace := by
  sorry

theorem breakdown_on_torus (h : PeriodicSimilarityProfileExists) : BreakdownOnTorus := by
  sorry

theorem breakdown_on_space_of_weak (h : WeakPeriodicSimilarityProfileExists) : BreakdownOnSpace := by
  sorry
```

**The weak counterpart — `lean/Challenge.lean:82-99`, verbatim:**

```lean
def WeakPeriodicSimilarityProfileExists : Prop :=
  ∃ (W : ℝ → Space → Space) (G : ℝ → Space → (Space →L[ℝ] Space))
    (H : ℝ → Space → (Space →L[ℝ] Space →L[ℝ] Space)) (P : ℝ) (R : Space ≃ₗᵢ[ℝ] Space) (C : ℝ),
    0 < P ∧
    AEStronglyMeasurable (fun z : ℝ × Space => W z.1 z.2) volume ∧
    AEStronglyMeasurable (fun z : ℝ × Space => G z.1 z.2) volume ∧
    AEStronglyMeasurable (fun z : ℝ × Space => H z.1 z.2) volume ∧
    (∀ s y, W (s + P) y = R (W s (R.symm y))) ∧
    (∀ s, IsWeakGradient (W s) (G s)) ∧
    (∀ᵐ s, ∀ j : Fin 3, IsWeakGradient (fun y => G s y (unitVector j))
      (fun y => (H s y).flip (unitVector j))) ∧
    (∀ s, ∀ᵐ y, ∑ i : Fin 3, (G s y (unitVector i)) i = 0) ∧
    (∀ s, ∫⁻ y, ENNReal.ofReal (‖W s y‖ ^ 6) ≤ ENNReal.ofReal C) ∧
    (∀ s, ∫⁻ y, ENNReal.ofReal (‖G s y‖ ^ 2) ≤ ENNReal.ofReal C) ∧
    (∫⁻ s in Set.Icc 0 P, ∫⁻ y, ENNReal.ofReal (‖H s y‖ ^ 2)) < ⊤ ∧
    (∀ φ, IsSpaceTimeTestField φ →
      Integrable (weakSimilarityIntegrand W G φ) ∧ ∫ z, weakSimilarityIntegrand W G φ z = 0) ∧
    ¬ (∀ᵐ z : ℝ × Space, W z.1 z.2 = 0)
```

### 3.2 Where `PeriodicSimilarityProfileExists` is declared and used as a hypothesis

**Declared twice, identically:**
- `lean/Challenge.lean:51` — the *statement* copy (with `sorry` theorems).
- `lean/Breakdown/Defs.lean:51` — the *library* copy. Lines 51–61 are character-for-character the same as
  `Challenge.lean:51-61` (verified by reading both).

**Used as a hypothesis (exhaustive list of the call sites):**

| Location | Use |
|---|---|
| `lean/Breakdown/Base/Realization.lean:61` | `(Rlz : Realization X), PeriodicSimilarityProfileExists →` |
| `lean/Breakdown/CertTorus/TopStatements.lean:22,29,38,55` | torus route: weak ⇒ profile ⇒ `BreakdownOnTorus` |
| `lean/Breakdown/CertTorus/Main.lean:9` | `Breakdown.FarField.periodicLerayProfileExists_of_weak : WeakPeriodicSimilarityProfileExists → PeriodicSimilarityProfileExists` |
| `lean/Breakdown/Torus/Assembly.lean:197` | `(hP : PeriodicSimilarityProfileExists) : TorusBlowup` |
| `lean/Breakdown/Torus/Main.lean:70` | `PeriodicSimilarityProfileExists → BreakdownOnTorus` |
| `lean/Breakdown/Uniqueness/Main.lean:14` | `PeriodicSimilarityProfileExists → BreakdownOnSpace` |
| `lean/Breakdown/Uniqueness/Blowup.lean:36` | `(hW : PeriodicSimilarityProfileExists)` |
| `lean/Breakdown/Uniqueness/Restrict.lean:55` | `(hW : PeriodicSimilarityProfileExists)` |
| `lean/Breakdown/Uniqueness/Space.lean:24` | `breakdownOnSpace_of_profile : PeriodicSimilarityProfileExists → BreakdownOnSpace` |
| `lean/Solution.lean:17,20` | the two headline theorems |
| `lean/Challenge.lean:101,104` | the two headline theorems (statement side) |

**The routes to `BreakdownOnSpace` / `BreakdownOnTorus`:**

1. `lean/Breakdown/Uniqueness/Space.lean:24` — `breakdownOnSpace_of_profile : PeriodicSimilarityProfileExists → BreakdownOnSpace`
   (used by `Solution.lean:17`).
2. `lean/Breakdown/Weak/Main.lean:31-40` — `breakdownOnSpace_of_weak : WeakPeriodicSimilarityProfileExists → BreakdownOnSpace`,
   built from 23 named hypotheses (`pairingVelocity_holds`, `velocityWeakGradient_holds`,
   `zeroGradientSix_holds`, `gradientFreqTr_holds`, `sliceEmbedding_holds`, `advectionByParts_holds`,
   `pairingDilate_holds`, `trilinearDilate_holds`, `sliceMeasurable_holds`, `scaledTestField_holds`,
   `sliceIntegrand_holds`, `similarityIdentity_holds`, `physicalIdentity_of_parts`,
   `constOfWeakDeriv_holds`, `goodTimes_holds`, `bilinIntegrable_holds`, `varConstInner_holds`,
   `varConstGood_holds`, `continuousVarConst_holds`, `mildFromGood_holds`, `globalRepresentative_holds`,
   `timeChangeNull_holds`, `physicalCurveMeasurable_holds`).
3. `lean/Breakdown/CertTorus/Main.lean:8-15` — `periodicLerayProfileExists_of_weak` and
   `breakdownOnTorus_of_weak`, both from three parts: `smoothFieldOfOrbit_holds`,
   `integralEquationOfOrbit_holds`, `farFieldDecay_holds`.

### 3.3 `lean/Solution.lean` — the proof side, verbatim (head)

```lean
theorem breakdown_on_space (h : PeriodicSimilarityProfileExists) : BreakdownOnSpace :=
  breakdownOnSpace_of_profile h

theorem breakdown_on_torus (h : PeriodicSimilarityProfileExists) : BreakdownOnTorus :=
  Periodic.breakdownOnTorus_of_profile h

theorem breakdown_on_space_of_weak (h : WeakPeriodicSimilarityProfileExists) : BreakdownOnSpace :=
  breakdownOnSpace_of_weak h
```
(`lean/Solution.lean:17-24`.)

### 3.4 The certificate statements

**`lean/ExtendedCertificateChallenge.lean`** — `IsExtendedCertificate` is a `structure … : Prop` with **66 fields**
(`lean/ExtendedCertificateChallenge.lean:100-236`), on `ExtendedCertificateData k` (56 fields,
lines 21-77). The hypothesis and the theorem:

```lean
def ExtendedCertificateHypothesis : Prop :=
  ∃ (k : ℕ) (d : ExtendedCertificateData k), IsExtendedCertificate d
```
(`lean/ExtendedCertificateChallenge.lean:239-240`)

```lean
theorem extended_certificate_orbit (h : ExtendedCertificateHypothesis) :
    WeakPeriodicSimilarityProfileExists := by
  sorry
```
(`lean/ExtendedCertificateChallenge.lean:265-267`)

Selected fields of `IsExtendedCertificate` verbatim (the ones that encode the paper's conditions):

```lean
  profile_smooth : ContDiff ℝ 1 (fun z : (Fin k → ℝ) × ℝ × Space => d.profile z.1 z.2.1 z.2.2)
  profile_decay : ∀ q ∈ d.params, ∀ σ y, ‖d.profile q σ y‖ ≤ d.decay / (1 + ‖y‖) ∧
    ‖fderiv ℝ (d.profile q σ) y‖ ≤ d.decay / (1 + ‖y‖) ^ 2 ∧
    ‖d.profileSecondDeriv q σ y‖ ≤ d.decay / (1 + ‖y‖) ^ 3
  profileSecondDeriv_weak : ∀ q ∈ d.params, ∀ σ, ∀ j : Fin 3,
    IsWeakGradient (fun y => fderiv ℝ (d.profile q σ) y (unitVector j))
      (fun y => (d.profileSecondDeriv q σ y).flip (unitVector j))
  pressureGrad_orthogonal : ∀ q ∈ d.params, ∀ φ, IsSpaceTimeTestField φ →
    ∫ z : ℝ × Space, inner ℝ (d.pressureGrad q z.1 z.2) (φ z.1 z.2) = 0
  rowField_orthonormal : ∀ a b, periodPairing (d.rowField a) (d.rowField b) = if a = b then 1 else 0
  twist_mem : d.twist = 1 ∨ (d.twist = 2 ∧ ∃ Q, (Q, (1 / 2 : ℝ)) ∈ d.symmetries)
  frame_unit : IsUnit d.frame
  nontrivial : ∀ q ∈ d.params, 4 * d.sizeBound ^ 2 / d.weight <
    (periodLIntegral (fun σ y => matSq (fderiv ℝ (d.profile q σ) y))).toReal
```

**`lean/CertificateChallenge.lean:219-221`:**

```lean
theorem certificate_orbit (h : CertificateHypothesis) : WeakPeriodicSimilarityProfileExists := by
  sorry
```
with `CertificateHypothesis : Prop := ∃ (k : ℕ) (d : CertificateData k), IsCertificate d` (line 217).

**`lean/CellLayerTheorems.lean` (35 lines, complete):**

```lean
import Breakdown.CertCell.StatementDefs
…
namespace Breakdown
namespace CellLayerSystem

theorem breakdownOnSpace_of_cell_system_condition {k : ℕ} {C : Type} {nE nM : ℕ} (D : CellLayerData k C nE nM)
    (X : Instance.InstanceData k C nE nM) (R : CellCalculus.CellCalculusEntry D) (T : TreeEntry D R)
    (Y : CellLayerEntries D R T) (N : CoerciveNumbers) (B : ReductionEntries k)
    (h : CellSystemCondition D X R T Y N B) : BreakdownOnSpace := by
  sorry

theorem breakdownOnTorus_of_cell_system_condition {k : ℕ} {C : Type} {nE nM : ℕ} (D : CellLayerData k C nE nM)
    (X : Instance.InstanceData k C nE nM) (R : CellCalculus.CellCalculusEntry D) (T : TreeEntry D R)
    (Y : CellLayerEntries D R T) (N : CoerciveNumbers) (B : ReductionEntries k)
    (h : CellSystemCondition D X R T Y N B) : BreakdownOnTorus := by
  sorry

theorem breakdownOnSpaceAndTorus_of_cell_system_condition {k : ℕ} {C : Type} {nE nM : ℕ} (D : CellLayerData k C nE nM)
    (X : Instance.InstanceData k C nE nM) (R : CellCalculus.CellCalculusEntry D) (T : TreeEntry D R)
    (Y : CellLayerEntries D R T) (N : CoerciveNumbers) (B : ReductionEntries k)
    (h : CellSystemCondition D X R T Y N B) :
    BreakdownOnSpace ∧ BreakdownOnTorus := by
  sorry

end CellLayerSystem
end Breakdown
end
```

**`CellSystemCondition` — `lean/CellLayerChallenge.lean:7027-7046`, the 15 fields, verbatim:**

```lean
structure CellSystemCondition {k : ℕ} {C : Type} {nE nM : ℕ} (D : CellLayerData k C nE nM)
    (X : Instance.InstanceData k C nE nM) (R : CellCalculus.CellCalculusEntry D) (T : TreeEntry D R)
    (Y : CellLayerEntries D R T) (N : CoerciveNumbers) (B : ReductionEntries k) : Prop where
  cell : CellHypothesis D X R T N.globalError
  shape_valueSets : GivenShape.ShapeValuesFacts D
  entry_conditions : CellLayerEntryConditions D R T N.globalError Y
  enclosure_numbers : ∀ q ∈ D.cert.params, InstanceSplit.EnclosureAdmissibleClauses (D.pieces q) (D.cert.period q)
    (D.bounds q) D.given D.givenHess N.epsSup N.epsGradSup N.ratio
  coerciveL2_ge : Real.sqrt ((1 + N.epsSup + N.epsGradSup / Real.sqrt D.cert.weight) ^ 2 / D.coercivity
    + N.ratio / (D.pieces 0).cμ) / Real.sqrt D.coercivity ≤ D.cert.coerciveL2
  coercivePin_ge : Real.sqrt (D.pinWeight / D.coercivity) ≤ D.cert.coercivePin
  certificate : CertificateClauses D.cert
  instantiation : CellReduction.Instantiation.InstantiationBounded D B.profile B.pressure B.adjointFields
  offset_expansion : CellReduction.Instantiation.IsOffsetExpansionEntry D B.profile B.pressure B.adjointFields B.offset
  shift_numbers : ShiftNumbersBounded D B.profile B.shift
  frozen_form : CertReduction.FrozenFormBounded D.cert B.modelForm
  adjoint_quadratic : CertReduction.AdjointQuadraticBounded D.cert B.adjointQuad
  adjoint_links : CellReduction.Instantiation.AdjointEntryLinks D B.profile B.adjointFields B.offset B.adjointDefect
  potential_entries : PotentialEntriesBounded D B.potentials B.adjointDefect
  adjoint_defect : ∀ j ∈ D.cert.adjointSet, AdjointDefect.AdjointDefectBounded D.cert j (B.adjointDefect j)
```

Count: **exactly 15 fields** — matching the README's "fifteen conditions on finitely many functions and
numbers" (`lean/README.md:88`).

### 3.5 The two propositions the paper says live only in the formalisation

- **Paper's Proposition B.1** ("the inequality for a multiplier") ⇒ `PieceMultiplierDensityWeakHolds`,
  declared in `lean/ExtendedCoerciveChallenge.lean:342`, proved in
  `lean/Breakdown/Cert/ExtendedCoerciveMain.lean:51` (`pieceMultiplierDensityWeakHolds_proof`).
- **Paper's Proposition B.4** ("the inequalities for one cell") ⇒ `IsCellFormBound`, declared in
  `lean/Breakdown/CertCell/CellCalculusStatements.lean:851`.

(`lean/README.md:93-97`: *"Proposition B.1, the inequality for a multiplier (`PieceMultiplierDensityWeakHolds` in
`ExtendedCoerciveChallenge.lean`, proved in `Breakdown/Cert/ExtendedCoerciveMain.lean`), and Proposition B.4, the
inequalities for one cell (`IsCellFormBound` in `Breakdown/CertCell/CellCalculusStatements.lean`). The paper
names no Lean declaration."*)

---

## 4. The gap between paper and formal statement — the README passages, verbatim

### 4.1 Certificate not released; interval arithmetic not in the repository

**Root `README.md:34-41`:**

> ## What is and is not here
>
> The formalization contains no data. The certificate whose hash the paper gives is not in this repository; the
> paper says that it will be released. That the certificate satisfies the conditions of Appendix B is verified by
> a rigorous computation, involving interval arithmetic (128 bits of precision, with the Arb library through
> FLINT), which is not part of the formalization and is not in this repository either.
>
> The source of the paper is not in this repository.

**`lean/README.md:99-101`:**

> The formalization contains no data. The certificate whose hash the paper gives consists of data of the form of
> Appendix B. That these data satisfy the conditions is verified by a rigorous computation, involving interval
> arithmetic, which is not part of the formalization.

**Paper, Section 1.1, p. 4:**

> The certificate from which we obtain the profile is not
> printed in this paper: it will be released soon, and its hash is 3f7a335b84b6c7631742cacc
> 5343dfcd11cf72f5221ff79b2b9268790b4b22c5. It consists of data of the form described in
> Appendix B.1 that satisfy the conditions of Appendix B. These are conditions on finitely many
> functions and numbers, from which the estimates for every perturbation are derived in that
> appendix; two steps of the derivation are proved in the formalization (Subsection 1.5) and not
> in this paper. That the certificate satisfies the conditions is verified by a rigorous computation,
> involving interval arithmetic, which is not part of the formalization. The interval arithmetic
> has 128 bits of precision and uses the Arb library [66], through FLINT.

**Paper, Section 1.5, p. 10:**

> The formalization contains no data: that the certificate of Subsection 1.1 satisfies them is
> verified by a rigorous computation, involving interval arithmetic, which is not part of the
> formalization.

### 4.2 The patched package was not rebuilt

**Root `README.md:43-49`:**

> ## State of the Lean text
>
> The package is the one of the paper's working repository, with one patch of 20 November 2026 applied to the
> cell-layer statements and to the library proofs that depend on them: the weight of one bound becomes
> $(|m|+	frac12)^2$ in place of $m^2+	frac14$, one constant of a cell may be zero, and the set of the harmonics
> of the model in a cell is restricted to those that do not vanish there. Appendix B of the paper states the
> conditions in this patched form. The patched package was not rebuilt when this repository was assembled.

This is the single most consequential sentence in the repository for a book chapter: **the code as shipped
was never compiled.** There is no CI (no `.github/` directory, no `*.yml`/`*.yaml` anywhere in the tree), so
there is no machine-checked evidence that the patched package builds.

### 4.3 The formal statement is weaker than the paper's Theorem 7.1

**`lean/README.md:71-79`:**

> The second is in the conclusions, and here the formal statement leaves out a step that the paper takes.
> Theorem 7.1 states that the solution found near the approximate profile is a smooth profile, with the identity as
> its isometry, with explicit bounds on its distance to the approximate profile, and with the symmetries that the
> certificate prescribes. The formal statement stops at a weak profile: it records neither that the solution is
> close to the candidate nor that it is smooth. The paper proves the smoothness in Proposition 7.11, by standard
> regularity theory for the Navier–Stokes equations: the solution satisfies the integral formulation of the
> equations, it is smooth by the regularity theory of Koch, Nadirashvili, Seregin and Šverák, and it has the decay
> of a profile by the theorem of Chae and Wolf. In the formalization this step is not part of any statement
> file.

**Paper, Section 1.5, p. 9:**

> The formal Theo-
> rem 7.1 obtains from a certificate a weak solution of the equation of a profile.

### 4.4 The blow-up rate and self-similar convergence are not in the formal statements

**`lean/README.md:51-53`:**

> The paper does not write out this passage; the formal
> proof contains it. Conversely, the rate and the convergence to the profile, which Theorem 1.1 gives, are not
> part of the formal statements.

**`lean/README.md:39-41`:**

> Theorem 1.1 of
> the paper is stated for viscosity one and for the solutions that it constructs: they are smooth up to a finite
> time, at which they blow up at the rate $(T-t)^{-1/4}$ and converge to the profile in self-similar variables.

**Paper, Section 1.5, p. 9:**

> The formal Theorem 1.1 has no rate: for every positive viscosity
> it gives a smooth, compactly supported, divergence-free datum on R3 from which no smooth
> solution of bounded energy exists for all time, and a smooth, periodic, divergence-free datum
> from which no smooth solution with periodic velocity exists for all time.

### 4.5 The formalisation came first; a first draft of the paper came from the Lean proof

**`lean/README.md:3-10`:**

> This folder contains a Lean 4 formalization (Lean v4.33.1, with Mathlib) of the results of the paper *Finite-time
> blow-up for the Navier–Stokes equations* by L. Alpöge and T. Buckmaster (`../paper/finite-time-blow-up-navier-stokes.pdf`). The
> formalization came first: a first draft of the paper was obtained from the Lean proof, and the paper was then
> rewritten, with standard results cited in place of proofs and with simpler arguments in several places. The
> proofs here therefore do not follow the proofs of the paper. What the two have in common is their statements.
> The theorems proved here are those of the paper, once the passage between the two forms is made by standard
> facts, which are recalled below. In each case the formal statement and the paper's differ in what they write,
> not in mathematical content.

**Paper, Acknowledgments, p. 74:**

> We thank Scott Armstrong for his enslopification skills [10], with which a draft
> of this paper was created from an initial Lean proof. We thank Anthropic for supporting the
> collaboration from which this paper grew.

**Paper, Section 1.6 "AI statement", p. 10:**

> 1.6. AI statement. We used Anthropic models (Claude) throughout this work, and no others.

### 4.6 Where the proofs differ

**`lean/README.md:103-112`:**

> ## Where the proofs differ
>
> The formalization follows an earlier version of the argument, and the present paper differs from it in many
> places. Two examples. In Section 7 the paper proves Proposition 7.10 with the Schauder–Tychonoff fixed point theorem, applied
> to the parameter and the quadratic term together in a weak topology. The formalization uses a contraction for
> each value of the parameter and a fixed point theorem for a box in $mathbb R^k$
> (`Breakdown/Cert/FixedPointBox.lean`). Throughout, the paper cites standard results that the formalization proves
> from Mathlib, among them the smoothing estimates of the heat flow, the local theory of the equations, the
> equivalence of the differential and the integral formulations, and the passage from blow-up to the statements
> above.

### 4.7 The passage from the paper's form to the formal form

**`lean/README.md:43-53`** — the three standard facts: the viscosity scaling; Tao's uniqueness for compactly
supported finite-energy data; Tao's torus pressure lemma plus the Galilean change of frame.

---

## 5. The "differences" list — what actually exists

### 5.1 Direct answer

**A "thirteen differences" claim exists in the repository. A *list* of thirteen does not.**

The phrase traces to exactly one place in the whole repository — `lean/README.md:68` — and it appears nowhere in
the paper (`grep -i "thirteen"` over the extracted PDF returns nothing).

**`lean/README.md:63-69`, verbatim, complete:**

> identically zero. There are two differences with the paper.
>
> The first is in the definitions. The formal certificate asks at least as much as the definition of the paper
> (Subsections 7.1 to 7.3). Among other things, it asks that the approximate profiles be continuously
> differentiable in all variables with a weak second derivative that satisfies a third decay bound, that the
> residual be one explicit field, and that the fields $e_k$ be orthonormal with weights. There are thirteen such differences. This is a comparison of two
> definitions, made by reading them, and not a formal statement.

Note carefully what this says and does not say:
- The README claims **two** differences with the paper, of two different kinds: (i) differences in the
  *definitions* — thirteen of them, between the formal `IsExtendedCertificate` and the paper's certificate
  (Sections 7.1–7.3); and (ii) a difference in the *conclusions* (the weak-vs-smooth step).
- It names **three examples** of the thirteen ("Among other things …"), not thirteen items.
- It explicitly disclaims formal status: *"This is a comparison of two definitions, made by reading them, and
  not a formal statement."*

**Nothing in the repository enumerates them.** Exhaustive search performed:
- `grep -rn -i "thirteen" .` over the entire tree → **one hit only**, `lean/README.md:68`.
- `grep -rn -i "differences"` over `*.md`, `*.json`, `*.txt` → **two hits**, both in `lean/README.md`
  (lines 63 and 68, quoted above).
- `grep -rn -i "difference"` over all `*.lean` → **no prose list**; every hit is a Lean identifier
  (`multiplier_difference_test`, `difference_frequency_converges`, `Internal.DifferenceQuotient`, …).
- The paper: no occurrence of "thirteen"; "differences" appears only in unrelated technical senses
  ("the differences Iι − Iι◦ absorb", p. 56; "differences between the two sides of the inequalities", p. 74).
- `lean/NOTICE` contains no count of differences; it describes the extended certificate's divergences from the
  earlier certificate, not from the paper.

### 5.2 What the outline title should say

The section title *"Thirteen differences between the formal and the paper's certificate"* is **substantively
correct as a claim** but is not a list that exists in the sources. For a published chapter it must be:

> attributed to `lean/README.md:68`;
> prefaced by the README's own caveat that the comparison is *"made by reading them, and not a formal statement"*;
> and supplied with an enumeration that the author has reconstructed (below), because the repository does not
> provide one.

The README's "thirteen" also counts only the *definition* differences. The conclusion difference is separate
(`lean/README.md:71-79`) and, per the README, the formal statement is *weaker* there, not stronger.

### 5.3 The differences I can support from the sources

These are **my** enumeration, reconstructed by reading `lean/ExtendedCertificateChallenge.lean`,
`lean/CellLayerChallenge.lean`, `lean/NOTICE` and the paper's Section 7 side by side. They are **not**
"the thirteen" — I cannot certify that this list coincides with the authors' thirteen, and I have no way to
check, because the authors' list is not written down anywhere.

**A. Differences in the certificate *definition* (formal `IsExtendedCertificate` vs paper Section 7):**

1. **Smoothness of the candidate profile.** Formal: `profile_smooth : ContDiff ℝ 1 (…)` — C¹ in all variables —
   plus a *weak* second derivative `profileSecondDeriv_weak` and `profileSecondDeriv_measurable`.
   Paper Section 7.2 (p. 30): the approximate profile `W_α^a` has only continuous `∂θ W` and `∇W`; "its second
   derivatives in y, in the sense of distributions … are locally integrable functions".
2. **A third decay bound.** Formal `profile_decay` requires `‖profileSecondDeriv‖ ≤ decay/(1+‖y‖)^3` in addition
   to the `(1+|y|)^{-1}` and `(1+|y|)^{-2}` bounds. The paper's (7.8) has only the first two. (README:66-67
   names this one explicitly.)
3. **Pressure replaced by an orthogonal field.** Formal `pressureGrad_orthogonal`: `∫⟨pressureGrad, φ⟩ = 0` for all
   smooth compactly supported divergence-free test fields `φ`. NOTICE: *"its pressure is replaced by a field
   orthogonal, in time and space, to smooth compactly supported divergence-free fields."* The paper has an actual
   pressure `q` in the profile equation (1.2).
4. **The residual is one explicit field.** Formal `d.defect q` is a single explicitly constructed field
   (`weakDefectField`, `lean/ExtendedCertificateChallenge.lean:13-18`), with its own `defect_l2` and
   `defect_rows` bounds. The paper's (7.10) states `TS(α)W_α^a + (W_α^a·∇)W_α^a + Σβ_i^a b_i ' F_α^a` as an
   equality *modulo gradients* (`' `), i.e. `F_α^a` is defined only up to a gradient and need not be
   `Γ`-invariant. README:67-68 names this one explicitly.
5. **The `e_k` are orthonormal *with weights*.** Formal `rowField_orthonormal`: `⟨e_a, e_b⟩ = δ_ab` exactly,
   plus `rowWeight_nonneg`, `rowWeight_le`, `rowBound`. The paper's (7.17) only requires the `e_k` to be
   *pairwise orthogonal* with `‖e_k‖_H ≤ c_0`, and the seminorm `[F] = (Σ_k ⟨F,e_k⟩²)^{1/2}` is unweighted.
   README:68 names this one explicitly.
6. **The coercive estimate is about a *model* profile, not the candidate.** Formal `coercive`: the estimate is
   stated for perturbations about `d.model q`, with `gap_transfer` and `form_shift` controlling the distance
   between `d.profile q` and `d.model q`. The paper states (7.18) about the *reference* profile `W_α^r` with
   the closeness estimate (7.19); the formalisation keeps `model` and `profile` distinct and adds
   `atProfile`/`withUnitWeight` normalisation lemmas.
7. **The right-hand-side seminorm term is replaced.** NOTICE: *"its term with the norm of the right-hand side on
   a ball is replaced by the square root of a weighted sum of squared pairings of the right-hand side with
   finitely many orthonormal fields"*. Formally: the paper's `c_2|ℓ(v)|` / `[F]` structure becomes
   `d.rows F` (= `rowNorm`), and the `c K² ballNorm²` term becomes `d.coerciveL2 · d.rows F`.
8. **The multipliers carry a weight.** Formal: `multiplierWeight : ℝ`, `multiplierWeight_pos`, and the
   `withUnitWeight` normalisation. The paper has no multiplier weight.
9. **Slope/inclusion replaced by adjoint-field conditions.** NOTICE: *"The slope and inclusion conditions are
   replaced by other conditions, involving finitely many adjoint fields and a frame matrix."* Formally:
   `adjoint_quadratic`, `adjoint_defect`, `adjoint_offset`, `adjoint_inclusion`, `stiff_norm`,
   `stiff_offset`, `stiff_inclusion`, `frame_unit : IsUnit d.frame` replace the paper's
   `slope_inverse`/`slope_offset`/`inclusion` conditions (compare `CertificateChallenge.lean:211-214`).
10. **The parameter set is a box-and-ball hybrid.** NOTICE: *"The parameters range over a box in some coordinates
    and a ball in rescaled coordinates in the others."* Formally `d.params`: `(|q j| ≤ radius j)` for
    `j ∈ adjointSet` and `Σ_{j ∉ adjointSet} (scale j · q j)² ≤ stiffRadius²` otherwise.
11. **The weight function is required to be measurable, bounded above and symmetry-invariant.** Formal
    `weightFn_measurable`, `weightFn_upper`, `weightFn_invariant`. The paper's (7.14) requires only a
    bounded measurable `w` with `w ≥ w*` — no symmetry invariance. (Appendix B.1 fixes `w ≡ w* = 39/50`
    for the released certificate, so the extra freedom is unused there.)
12. **An explicit "twist" condition.** Formal `twist_pos`/`twist_mem`: `d.twist = 1 ∨ (d.twist = 2 ∧ ∃ Q, (Q, 1/2) ∈ d.symmetries)`.
    This is the formal form of the paper's (7.6) (`m = 2` iff `(R, 1/2) ∈ Γ`).
13. **Explicit "nontriviality".** Formal `nontrivial`: `4·sizeBound²/weight < ∫‖∇W‖²`. The paper's counterpart
    is (7.28), used in the proof of Theorem 7.1.
14. **The formal certificate additionally requires `transfer_lt : d.transferLoss < 1` and
    `coerciveTotal_ge`** — the whole *transfer* bookkeeping of the certificate (the `(1 − transferLoss)`
    factors) has no analogue as a separate condition in the paper's Section 7; it is implicit there in the
    chain of estimates.

**B. The difference in the *conclusions* (formal vs paper's Theorem 7.1):**

15. The formal statement yields only `WeakPeriodicSimilarityProfileExists`. It records **neither** that the
    resulting solution is smooth, **nor** that it is close to the candidate profile, **nor** that it has the
    symmetries `Γ`. The paper's Theorem 7.1 yields a *smooth* profile with isometry `I`, the bound (7.38), and
    the symmetry relation (7.39). See `lean/README.md:71-79` (quoted verbatim in Section 4.3) and paper p. 35.

**C. Differences in the *paper's* Theorem 1.1 vs the formal statement (not part of the "thirteen"):**

16. **No rate.** The formal `BreakdownOnSpace`/`BreakdownOnTorus` assert *no global smooth solution exists*;
    they assert nothing about a rate. The paper's (1.6)/(1.7) give `(T−t)^{-1/4}` in Ḣ¹.
17. **No self-similar convergence.** The paper's second bound in (1.6) (`‖∇(u(t) − u*₁(t))‖_{L²} ≤ C(1−t)^{κ−1/4}`,
    equivalently `e^{−κs}` convergence in self-similar variables) has no formal counterpart.
18. **Every viscosity, not viscosity one.** The formal statement quantifies over `ν > 0`; the paper normalises to
    viscosity one and rescales.
19. **The hypothesis is stronger.** `PeriodicSimilarityProfileExists` asks for `|∇^j W| ≤ C(1+|y|)^{-1-j}` for
    `j = 0,1,2` and `|∇q| ≤ C(1+|y|)^{-3}`, i.e. more than the paper's display (1.3) — by Remark 1.2 (p. 3) and
    the standard pressure-gradient estimate (`lean/README.md:29-33`).
20. **The conclusions are of a different kind.** The formal statement is an *existence* statement about data for
    which no global smooth bounded-energy solution exists; the paper's Theorem 1.1 *constructs* the solution
    and shows it blows up at time 1 (resp. T). The paper's construction (Prop. 2.1/2.2, p. 11) and the
    stability-in-finite-codimension remark are **not** in the formalisation.

---

## 6. The certificate

### 6.1 What it certifies

The certificate is **data of the form prescribed by Appendix B.1 that satisfy the conditions of Appendix B**.
Its logical role:

```
Appendix-B-shaped data  --satisfy-->  CellSystemCondition (15 conditions)
        (paper Prop. B.14)   ==>        (formal: Breakdown.CellLayerSystem)
                   |                                 |
                   |  Prop. B.14                     |  library: CertCell/CellReduction
                   v                                 v
        certificate in the sense of Section 7  ==>  IsExtendedCertificate
                   |                                 |
                   |  Theorem 7.1                    |  extended_certificate_orbit
                   v                                 v
        smooth profile (W,q)                  WeakPeriodicSimilarityProfileExists
                   |                                 |
                   |  Corollary 7.2 / Theorem 1.1    |  breakdown_on_space_of_weak
                   v                                 v
        blow-up on R3 and T3  <======================  BreakdownOnSpace / BreakdownOnTorus
```

Paper, p. 70 (verbatim): *"By Theorem 7.1 and Corollary 7.2, data as in Proposition B.14 therefore give a profile,
and the conclusions of Theorem 1.1 on R3 and on T3 . The certificate that will be released consists of data of
the form of Subsection B.1 that satisfy the conditions of this appendix."*

### 6.2 Its hash

> 3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5

Appears twice in the paper (Abstract, p. 1; Section 1.1, p. 4) and nowhere in the repository's code or prose.

### 6.3 What depends on it

**Everything load-bearing.** The Lean package proves only *conditional* statements: profile ⇒ blow-up,
certificate ⇒ weak profile, Appendix-B data ⇒ blow-up. The data are the one missing ingredient.
`lean/NOTICE`: *"No certificate is given in this package."* Root `README.md:36`: *"The formalization contains
no data."* Paper Section 1.5, p. 10: *"The formalization contains no data."*

### 6.4 Is any part of it in the repository?

**No.** The complete set of non-`.lean`, non-PDF files is: `.gitignore`, `README.md`, `lean/NOTICE`,
`lean/README.md`, six `comparator*.json`, `lean/lake-manifest.json`, `lean/lakefile.toml`,
`lean/lean-toolchain`. There are no data files, no JSON/CSV/binary certificate artefacts, no
`*.npy`/`*.arb`/`*.dat`. The only artefact of the certificate anywhere near the repository is the
**picture** in the paper: Figure 1, *"The computed approximate profile W̄ at s = 0: the surfaces | curl W̄ | = 50
(left) and | curl W̄ | = 85 (right) in the self-similar variable y, coloured by the height y3 ."* (p. 4), and
Figures 2–4 in Appendix C (pp. 71–72).

### 6.5 What the interval-arithmetic computation actually computes

**Verified claims (all three sources agree):**
- The computation is *not* part of the formalisation and *not* in the repository (root `README.md:36-39`;
  `lean/README.md:99-101`; paper Section 1.1 p. 4 and Section 1.5 p. 10).
- It is *not* the computation that produced `W̄`. Appendix C (pp. 70–74) documents a **floating-point**
  Newton iteration on an adaptive discretization, started by continuation, with a flexible-GMRES linear solve
  and a nested-dissection block preconditioner — and it says so explicitly: *"The discrete equations are
  solved by Newton's method."* The *rigorous* verification is a separate artefact.
- The rigorous computation **verifies the conditions of Appendix B on the given data**, and in particular the
  residual bounds: *"The bounds (7.23) for the residuals (7.10) of a certificate are among the conditions that
  the rigorous computation verifies."* (p. 73)
- Precision and library: *"The interval arithmetic has 128 bits of precision and uses the Arb library [66],
> through FLINT."* (p. 4). Reference [66] = F. Johansson, *"Arb: efficient arbitrary-precision midpoint-radius
> interval arithmetic"*, IEEE Trans. Comput. (p. 78).

**NOT VERIFIED — and this is a gap the author must handle.** The paper **never specifies** what the interval
computation actually checks: not which inequality, not on which function, not over what domain, not what
tolerance. The entire description of the rigorous verification in the paper is the single sentence quoted
above. There is no appendix, no table of conditions, no description of the enclosure scheme for the
C²-joins, the splines, the cell integrals, or the discrete Fourier/Hankel sums. Consequently:

- "the interval-arithmetic computation actually computes (which inequality, on what function, over what
  domain)" → **cannot be answered from these sources**. The best available statement is: it verifies the
  Appendix-B conditions (including the residual bounds (7.23)) on the certificate data, using 128-bit Arb/FLINT
  interval arithmetic.
- The verification *code* is not in the repository and is not announced as released either. Open issue #6
  (gl33mer, 2026-11-28) asks exactly for *"the 128-bit Arb/FLINT interval arithmetic verification code (for
  Appendix B)"*; issue #9 (JCMax1A1, 2026-12-01) offers an independent verifier and asks *"Is the certificate
  format documented beyond Appendix B (JSON schema, field names, units)?"*. Both remain **open**.
- Even the **hash is underspecified**. Issue #8 (universe2explorer, 2026-11-30, open) notes that the string
  "SHA-256" occurs nowhere in the paper or the repository, and that neither the serialisation nor the file
  list is given, so *"even a correct release cannot be matched unambiguously against the committed hash."*

---

## 7. Method, at the level a chapter needs

### 7.1 The self-similar profile equation

Paper (1.2), p. 2, with `s` the self-similar time and `y` the self-similar position:

```
∂_s W + ½W + ½(y·∇)W − ∆W + (W·∇)W + ∇q = 0,      div W = 0,
W(s + S, y) = R W(s, R^{-1} y),
|W(s,y)| ≤ C_W (1+|y|)^{-1},   |∇W(s,y)| ≤ C_W (1+|y|)^{-2}.
```

The corresponding Eulerian field (1.4): `u*_T(t,x) = (T−t)^{-1/2} W(log(T/(T−t)), x/√(T−t))`.

**The formalisation's version of the same equation** (`lean/Challenge.lean:47-49`) is the *residual*:

```lean
def SimilarityResidual (W : ℝ → Space → Space) (q : ℝ → Space → ℝ) (s : ℝ) (y : Space) : Space :=
  deriv (fun σ => W σ y) s + (1 / 2 : ℝ) • W s y + (1 / 2 : ℝ) • fderiv ℝ (W s) y y
    - sumSecondPartialsAt (W s) y + advectionAt (W s) y + gradientAt (q s) y
```

with `sumSecondPartialsAt v x = Σ_i iteratedFDeriv ℝ 2 v x ![unitVector i, unitVector i]` (the Laplacian, since
the cross terms are absent — the fields are divergence-free), `advectionAt v x = fderiv ℝ v x (v x)` (the
quadratic term), and `gradientAt p x = Σ_i fderiv ℝ p x (unitVector i) • unitVector i`. Note `fderiv ℝ (W s) y y`
is `(y·∇)W`, i.e. the directional derivative along `y` itself.

### 7.2 What `PeriodicSimilarityProfileExists` asserts, in words

It asserts the existence of `W : ℝ → ℝ³ → ℝ³`, `q : ℝ → ℝ³ → ℝ`, a period `P > 0`, a linear isometry
`R : ℝ³ ≃ₗᵢ[ℝ] ℝ³`, and a constant `C`, such that:

1. `W` and `q` are C^∞ in `(s,y)`;
2. the self-similar residual (1.2) vanishes identically;
3. `div W = 0`;
4. `W(s+P, y) = R(W(s, R^{-1}y))` — periodicity in `s` up to the isometry `R` (with `R^{-1}` written as
   `R.symm`);
5. `W` is not identically zero;
6. `|∇^j W| ≤ C (1+|y|)^{-1-j}` for `j = 0,1,2`;
7. `|∇q| ≤ C (1+|y|)^{-3}`.

Points 6 and 7 are **stronger than the paper's display (1.3)**; the README explains why they are harmless
(Remark 1.2 of the paper gives `|∇W| ≤ C(1+|y|)^{-2}` and `|∇²W| ≤ C(1+|y|)^{-3}` from `|W| ≤ C(1+|y|)^{-1}`;
the pressure gradient bound is a standard consequence of the equation).

### 7.3 The role of the computer-assisted interval arithmetic

It appears at exactly **one** place in the logical chain: **discharging the hypothesis of the formal statement**.

```
Certificate data  --[ interval-arithmetic verification of the Appendix-B conditions ]-->  CellSystemCondition
```

Everything upstream (the Newton computation of `W̄`, the certificate's auxiliary fields) is *floating point*
and feeds the data; everything downstream (the Lean theorems) is *exact*. The interval arithmetic is the only
bridge, and it is outside the Lean kernel and outside the repository. The paper frames this as the standard
computer-assisted-proof architecture (p. 6):

> Several results in fluid mechanics have computer-assisted proofs, in which an analytic argument reduces the statement to finitely many conditions and a computation with rigorous
> bounds for its errors verifies them; see the survey [58].

and (p. 6) contrasts the direction of travel with the non-uniqueness literature:

> Here we follow the stable directions toward the blow-up time, and
> the solution converges to the profile.

### 7.4 How Theorem 7.1 leads to Theorem 1.1

The chain in the paper:

1. **Certificate ⇒ profile.** Theorem 7.1 (p. 35): a certificate gives a *smooth* profile `(W,q)` with period
   `S = S(α)` and isometry `I`, close to an approximate profile (7.38), with the symmetries `Γ` (7.39).
   Internally: Prop. 7.10 (p. 42) finds `(v, β)` solving the perturbation problem (7.12) with
   `‖(v,β)‖_{w,ω} ≤ 2ε`, `sup‖v‖_{Ḣ¹} ≤ M` and `β^a(α) + β = 0`; Prop. 7.11 (p. 44) then turns the
   weak solution `W = W_α^a + v` into a *smooth* profile by standard regularity theory.
2. **Profile ⇒ blow-up.** Theorem 1.1 (p. 3): a profile gives compactly supported smooth data on ℝ³ and
   periodic smooth data on T³ whose solutions blow up at `(T−t)^{-1/4}`. Internally: Prop. 2.1/2.2 and
   Lemma 2.3 (p. 11) build the mild solution and show it is smooth; the finite-codimension stability remark
   follows from the same construction.
3. **Corollary 7.2 (p. 35)** is the bridge: *"If there exists a certificate, then the conclusions of
   Theorem 1.1 hold, on R3 and on T3, with the profile (W, q) of Theorem 7.1, the period S(α) and the isometry I."*
4. **Appendix B** makes the hypothesis *checkable in principle*: Prop. B.14 (p. 69) says data of the
   prescribed form satisfying the appendix's conditions **are** a certificate. That is precisely the formal
   statement `breakdownOnSpace_of_cell_system_condition` etc.

The formalisation follows the same chain but **stops one rung earlier** (weak profile) and **starts one rung
lower** (data of the Appendix-B form rather than a certificate):

```
CellSystemCondition (15 conditions, Lean)  ==>  IsExtendedCertificate  ==>  WeakPeriodicSimilarityProfileExists
    ==>  BreakdownOnSpace / BreakdownOnTorus
```

with the two documented routes of Section 3.2 (via a smooth profile on the torus; directly from a weak profile on
ℝ³).

---

## 8. Axioms and trust surface

### 8.1 `#print axioms` output

**There is no `#print axioms` *output* anywhere in the repository** — only the commands.
`lean/scripts/PrintAxioms.lean` (the full file, 29 lines) is:

```lean
import Solution

#print axioms Breakdown.breakdown_on_space
#print axioms Breakdown.breakdown_on_torus
#print axioms Breakdown.breakdown_on_space_of_weak
#print axioms Breakdown.fractional_breakdown_on_space
#print axioms Breakdown.fractional_breakdown_on_torus
#print axioms Breakdown.certificate_orbit
#print axioms Breakdown.ModeWeights.multiplier_density
#print axioms Breakdown.ModeWeights.mode_azimuthal_gain
#print axioms Breakdown.ModeWeights.stretch_mean_bound
#print axioms Breakdown.ModeWeights.multiplierInequality_of_density
#print axioms Breakdown.PieceWeights.piece_multiplier_density
#print axioms Breakdown.PieceWeights.multiplierInequality_of_pieceDensity
#print axioms Breakdown.isExtendedCertificate_withUnitWeight
#print axioms Breakdown.isExtendedCertificate_atProfile
#print axioms Breakdown.extended_certificate_orbit
#print axioms Breakdown.CoerciveWeak.IsWeakSecondDerivState.secondDeriv_symm
#print axioms Breakdown.CoerciveWeak.vortGradMap_secondDerivField
#print axioms Breakdown.CoerciveWeak.pieceMultiplierDensityWeak
#print axioms Breakdown.CoerciveWeak.extendedCoerciveClause_of_pieceData
#print axioms Breakdown.SteadyCert.fracCertificate_profile
#print axioms Breakdown.certificate_breakdown_on_space
#print axioms Breakdown.extended_certificate_breakdown_on_space
#print axioms Breakdown.fractional_certificate_breakdown
#print axioms Breakdown.CellCert.CellSystem.fractional_breakdown_of_cell_system
#print axioms Breakdown.CellLayerSystem.breakdownOnSpace_of_cell_system_condition
#print axioms Breakdown.CellLayerSystem.breakdownOnTorus_of_cell_system_condition
#print axioms Breakdown.CellLayerSystem.breakdownOnSpaceAndTorus_of_cell_system_condition
```

**27 theorems** are covered. I did **not** execute this (no Lean build permitted on this host), so the actual
axiom lists are **NOT VERIFIED**. The *declared* expectation is in all six comparator files:

```json
"permitted_axioms": [
  "propext",
  "Quot.sound",
  "Classical.choice"
]
```

i.e. no `sorryAx`, no user-declared axiom. Consistent with the source scan: **zero `axiom` declarations in the
entire repository** (Section 1.5), and the only `sorry`s are the 24 in the statement layer, all of which are
replaced by `Solution.lean`.

> Note for the author: the README **does not mention `scripts/PrintAxioms.lean` at all** — neither the root
> `README.md` nor `lean/README.md`. Open issue #4 (nick4fake, 2026-11-21, open) asks for exactly this:
> *"The repository ships `lean/scripts/PrintAxioms.lean`, which prints the axioms behind the 27 theorems proved in
> `Solution.lean`, but neither README mentions it. This adds the command to the build section of the root README."*

### 8.2 The "challenge"/statement layer — yes, this repo uses that pattern

It does, and it is explicit. Root `README.md:16-19`:

> The statement files at the top of `lean/` give the definitions and state the theorems with `sorry` in
> place of their proofs; `Solution.lean` proves them from the library `lean/Breakdown/`. Each
> `comparator*.json` pairs a statement file with `Solution.lean`, names the theorems whose statements must agree,
> and permits only the axioms `propext`, `Quot.sound` and `Classical.choice`.

`lean/README.md:14-21`:

> The statement files at the top of this folder (`Challenge.lean`, `CertificateChallenge.lean`,
> `ExtendedCertificateChallenge.lean`, `CoerciveChallenge.lean`, `ExtendedCoerciveChallenge.lean`,
> `CellLayerChallenge.lean` with `CellLayerTheorems.lean`) give the definitions and state the theorems, with `sorry`
> in place of their proofs. `Solution.lean` proves these theorems from the library in `Breakdown/`. Each file
> `comparator*.json` pairs a statement file with `Solution.lean`, names the theorems whose statements must agree,
> and permits only the axioms `propext`, `Quot.sound` and `Classical.choice`. `NOTICE` says in words what is
> proved. The files whose names begin with `Fractional` concern equations with fractional dissipation and are not
> used by the paper.

The "comparator" is the mechanism that makes the pattern checkable: a `comparator*.json` names the
statement-module and the solution-module, the theorems whose *statements* must be literally identical, the
permitted axiom set, and `"enable_nanoda": false` (the certificate-condition checker is switched **off** in
every comparator).

### 8.3 The exact set of files a sceptical reader must audit

**Tier 0 — the four documents that make the claims** (all in the repository):
`README.md`, `lean/README.md`, `lean/NOTICE`, and the paper PDF.

**Tier 1 — the statement layer** (what is claimed, with `sorry`s):
`lean/Challenge.lean` (110 l.), `lean/CertificateChallenge.lean` (222 l.),
`lean/ExtendedCertificateChallenge.lean` (269 l.), `lean/CoerciveChallenge.lean` (1,025 l.),
`lean/ExtendedCoerciveChallenge.lean` (657 l.), `lean/CellLayerChallenge.lean` (7,086 l.),
`lean/CellLayerTheorems.lean` (35 l.), plus the three `Fractional*` files (not used by the paper).

**Tier 2 — the proof layer**: `lean/Solution.lean` (361 l.) and `lean/Breakdown/` (2,259 files,
601,385 lines). A sceptic cannot audit this in full; the practical shortlist for the paper's claims is:
- `Breakdown/Uniqueness/` (139 files) — profile ⇒ blow-up on ℝ³;
- `Breakdown/Torus/` (94 files) — blow-up on T³;
- `Breakdown/Weak/` (28 files) — weak profile ⇒ blow-up;
- `Breakdown/CertTorus/` (94 files) — weak ⇒ smooth profile on the torus;
- `Breakdown/Cert/` (354 files) — certificate ⇒ weak profile (incl. `Breakdown/Cert/FixedPointBox.lean`);
- `Breakdown/CertCell/` (462 files) + `Breakdown/CellReduction/` (127 files) — Appendix-B data ⇒ certificate;
- `Breakdown/Held/` (5 files) — the fixed-point and adjoint-enclosure lemmas the certificate depends on.

**Tier 3 — the machine-checkable contract**: the six `comparator*.json` files plus
`lean/scripts/PrintAxioms.lean`.

**Known hole in Tier 3.** `lean/NOTICE` states it outright:

> The file comparator-certificate.json lists certificate_orbit, extended_certificate_orbit and the seven theorems about the coercive estimate named above (multiplier_density, mode_azimuthal_gain, stretch_mean_bound, multiplierInequality_of_density, piece_multiplier_density, multiplierInequality_of_pieceDensity and extendedCoerciveClause_of_pieceData), and comparator-fractional-certificate.json lists fracCertificate_profile; the five auxiliary facts and the three consequences are listed in no comparator file.

The un-compared set is: the five auxiliary facts (`isExtendedCertificate_withUnitWeight`,
`isExtendedCertificate_atProfile`, `IsWeakSecondDerivState.secondDeriv_symm`, `vortGradMap_secondDerivField`,
`pieceMultiplierDensityWeak`) and the three consequences (`certificate_breakdown_on_space`,
`extended_certificate_breakdown_on_space`, `fractional_certificate_breakdown`). The *paper-relevant* gap is
`certificate_breakdown_on_space` and `extended_certificate_breakdown_on_space` — the theorems that actually
connect a certificate to the paper's conclusion.

---

## 9. Contradictions, complications, and the hostile-reviewer's objections

### 9.1 What the repository itself admits

1. **The shipped package was never compiled.** `README.md:49`: *"The patched package was not rebuilt when this
   repository was assembled."* With no CI in the tree, there is no machine-checked evidence that the patched
   Lean code compiles at all. This is the first thing a reviewer will say, and it is fatal to any claim that
   "the Lean proof has been verified" as of 20 Nov 2026.
2. **No data.** `README.md:36`, `lean/README.md:99`, `NOTICE` ("No certificate is given in this package"),
   paper Section 1.5. The published theorem is therefore **conditional on an unreleased artefact**.
3. **The formal statement is weaker than the paper's Theorem 7.1** (`lean/README.md:71-79`): no smoothness, no
   closeness to the candidate, no symmetries.
4. **The paper's rate and self-similar convergence are not formalised** (`lean/README.md:51-53`; paper Section 1.5).
5. **The formal hypothesis is stronger than the paper's** (`lean/README.md:29-33`), and the paper's own
   Remark 1.2 (p. 3) is the bridge — a *cited* estimate, not a formalised one.
6. **The paper's Prop. 7.11 step (weak ⇒ smooth profile) is not in any statement file** (`lean/README.md:78-79`).
   It is proved in the library for the torus (`Breakdown.FarField.periodicLerayProfileExists_of_weak`) and
   bypassed entirely on ℝ³ (`breakdown_on_space_of_weak`).
7. **The proofs differ** (`lean/README.md:103-112`): the paper uses Schauder–Tychonoff on parameter and
   quadratic term together; the formalisation uses a per-parameter contraction plus a fixed point on a box.
8. **The paper cites results the formalisation proves** (`lean/README.md:109-112`). This is a *feature*
   (the Lean is more self-contained) but it means **the two documents do not check each other** in the way a
   reader might assume. The formalised proof of, e.g., Koch–Nadirashvili–Seregin–Šverák regularity is
   *not* the paper's Prop. 7.11, and is not cross-referenced.
9. **"Thirteen differences" is an unformalised prose claim** (`lean/README.md:68`) that no artefact supports
   or checks.
10. **No licence** (issue #5), **no CI** (issue #4 notes `PrintAxioms.lean` is undocumented), and **no
    instruction anywhere for how to run the axiom check**.

### 9.2 Open GitHub issues that a hostile reviewer would quote

The repository has **9 open issues**; the substantive ones are:

- **Issue #2 (manvirjaswal, 2026-11-20, open) — "Proposition B.1 (p. 55) is stated without the joins across
  y₃ = 0".** This is the single most serious technical objection on the record. The reporter constructs an
  explicit counterexample (κ = 3, a specific piecewise-polynomial weight `Z = c·P(σ)|η|` with a kink on the
  plane `y₃ = 0`, a specific test field `v`) and computes, by interval arithmetic, that the two sides of
  (B.20) differ by `674.176·c > 0`. The complaint: the PDF's Appendix B (p. 53) gives the weights "separately
  for y₃ ≥ 0 and y₃ < 0" and says nothing about the join; the Lean statement *does* require it
  (`IsJoinedScalar.same_t` and `plane_joins`, `CellLayerChallenge.lean` 2372–2378, at order 2 for `D` and
  `Z` and order 0 for `λ_p`, `µ_p`, lines 2505–2519; and `ContDiff ℝ 2` + `LipschitzWith` in
  `ExtendedCoerciveChallenge.lean` 298–299, 322–323). The reporter's assessment: *"the appendix says that its
  conditions are the hypothesis of the formal statement (pp. 49–50), so the conclusion of Theorem 1.1 is not
  affected."* **But the paper's Appendix B as printed is not the hypothesis of the formal statement** — that is
  exactly the gap.
- **Issue #3 (LingYi-Liang, 2026-11-20, open) — "An axisymmetric test of the D term in (B.20)".** A second,
  independent counterexample, isolating the `D` term: with `[∂_z D] = 1/(2r)` on the circle `r = 1, z = 0`,
  integration by parts picks up a surface term that makes the right side of (B.20) exceed the left for small
  ε. Concludes: *"The order-one case of `plane_joins` in Lean rules out this D."* Again: the Lean is right,
  the printed appendix is silent.
- **Issue #8 (universe2explorer, 2026-11-30, open) — the hash is unusable.** The hash algorithm is never named
  ("SHA-256" appears nowhere in paper or repo), the serialisation is unspecified, the file list is unspecified.
  *"Until the hash is specified, even a correct release cannot be matched unambiguously against the committed
  hash, so independent verification cannot start on the day the data land."*
- **Issue #6 (gl33mer) and #9 (JCMax1A1)** — repeated requests for the certificate and the 128-bit Arb/FLINT
  verification code; #9 reports a third-party verifier already built against the described format and asks for
  the schema and a release date.
- **Issue #1 (marco-david)** — asks for every paper lemma to be linked to its formal counterpart, so that
  "semantic alignment of the formalization, not just of the top-level theorem" can be assessed. **Unanswered**,
  and directly relevant to the "differences" question of Section 5.
- **Issue #5** — no LICENSE; **Issue #4** — the axiom-check script is undocumented.
- Closed issues #10–#25 are *not* author responses; they are third-party research notes by an outside
  contributor (MatthewUtzig) posted on 2026-12-05/07. They are all explicitly scoped as *"conditional identity"*,
  *"not a blow-up proof"*, *"not a verification of the missing numerical certificate"*. They should not be cited
  as evidence for or against the main claim, but they are evidence that the certificate's absence is being
  worked around by outsiders.

### 9.3 What a PDE specialist would attack

- **The load-bearing hypothesis is a numerical artefact that nobody can check.** The theorem is *proved* in
  Lean; the *hypothesis* is a finite-dimensional data set whose existence is certified only by an
  unpublished interval computation over an unpublished serialisation. The formalisation proves
  `CellSystemCondition → blow-up`; it does not prove `∃ data. CellSystemCondition`. **Nobody has yet
  verified the existence of the certificate** — and by the repository's own admission, the data do not exist
  publicly. Until they do, the mathematical claim "3D Navier–Stokes blows up" is *not* established; what is
  established is a reduction.
- **Weak vs smooth.** The formal theorem stops at a weak solution of the profile equation
  (L⁶ in `W`, L² in `∇W`, second derivatives L² over a period, distributional equation). Turning
  that into a *smooth* profile is a regularity theorem (Koch–Nadirashvili–Seregin–Šverák + Chae–Wolf), which
  the paper does by citation and the formalisation does by a library lemma — but only on the torus; on ℝ³
  the formalisation sidesteps it. A reader of the Lean `Challenge.lean` alone sees a statement about weak
  profiles, and could reasonably doubt that the bridge to Theorem 1.1 is airtight.
- **The rate is not formalised.** The `(T−t)^{-1/4}` rate is the paper's most striking quantitative claim and
  it is *not* in Lean. A formalist would say the Lean formalisation proves "there exist data for which no
  global smooth bounded-energy solution exists", which is a much weaker (and much less interesting) statement
  than "here is a solution that blows up at rate (T−t)^{-1/4}".
- **Finite-codimension stability is not formalised either** — the "stable in finite codimension" remark after
  Theorem 1.1 (p. 3, Prop. 2.1 + Lemma 2.3) is absent from the Lean package.
- **Appendix B is a statement in prose.** Prop. B.14 (p. 69) says the appendix's conditions *are* a certificate;
  the appendix's conditions are described in prose with a list of conditions "we have not written out"
  (p. 70). The formal `CellSystemCondition` has 15 named fields; the paper's Appendix B has an unspecified
  number of conditions plus un-written ones. The identification between the two is asserted, not proved —
  and issues #2 and #3 show the printed appendix and the Lean statement **do not coincide** on at least the
  `y₃ = 0` joins.
- **The "thirteen differences" claim itself is a liability.** It asserts a specific count in prose, names three
  examples, and is explicitly "not a formal statement". If a reviewer checks and finds a fourteenth, the
  authors' prose comparison is shown to be unreliable — and it is the authors' own comparison, in their own
  README, about the central formal-vs-paper question.
- **Provenance oddity worth a footnote.** The paper's acknowledgments credit an AI-assisted process
  (Section 1.6 "AI statement"; the "enslopification" reference [10]), and the Lean proof is stated to predate the
  paper (`lean/README.md:5-6`). For a chapter this is context worth stating plainly, not hiding.

### 9.4 Where the two sources *disagree*

1. **Number of conditions.** Paper Appendix B: "the conditions of this appendix", including conditions "we
   have not written out" (p. 70), plus the "further ones that are named after Proposition B.14" (pp. 49–50).
   Lean: `CellSystemCondition` has exactly **15** named fields. Not a contradiction, but not a match either.
2. **The `y₃ = 0` joins.** Paper p. 53 (weights "separately for y₃ ≥ 0 and y₃ < 0", no join stated) vs Lean
   `plane_joins`/`IsJoinedScalar.same_t` (`CellLayerChallenge.lean` 2372–2378, 2505–2519) and
   `ContDiff ℝ 2`/`LipschitzWith` (`ExtendedCoerciveChallenge.lean` 298–299, 322–323). Issues #2, #3
   demonstrate the printed version is false as stated.
3. **Index order in a matrix formula.** Issue #2, second half: in (B.10) the factor `e_b·(e_a·∇)v` makes `a`
   the direction of differentiation and `b` the component, whereas the Lean's `CellMatField.frameMap`
   (`CellLayerChallenge.lean` 1833–1834) puts the component first, so `comp K ι a b` is the paper's
   `Ξ^{Q,ι}_{i,ba}`. *"I mention it because it'll matter for anyone reading the certificate's arrays against
   the paper."* A concrete, checkable discrepancy between the paper's notation and the code.
4. **Weight.** Paper (7.14) allows a general bounded measurable `w ≥ w*`; Appendix B.1 (p. 50) fixes
   `w ≡ w* = 39/50`; the Lean `IsExtendedCertificate` allows a non-constant `weightFn` but requires symmetry
   invariance. Not contradictory, but three different statements of the same object.
5. **Strength of the hypothesis.** Paper's (1.3) is two bounds; the formal hypothesis has three derivative
   levels plus a pressure-gradient bound. The README calls the formal statement "stronger" here and the paper's
   *conclusions* "stronger" there — so the two directions differ, and the overall relation is not "the paper is
   stronger" or "the formalisation is stronger" but statement-specific.

---

## 10. OPEN ITEMS FOR THE AUTHOR

**Unverified because the constraint forbids building Lean (and the repo has no pre-built artefacts):**

1. The actual `#print axioms` output for the 27 theorems in `lean/scripts/PrintAxioms.lean`. I verified
   only that (a) the file exists with those 27 commands, (b) no `axiom` declaration exists anywhere in the
   repository, (c) all six comparators *permit* only `propext`, `Quot.sound`, `Classical.choice`. The
   *actual* axiom lists remain unverified.
2. Whether the patched package compiles. The README says it was not rebuilt; I could not check. (Also
   unresolved: whether the detached checkout script ever finished — as of writing, `checkout.log` had not
   printed `ALL_DONE` and the working tree still held 410 of 2285 files.)
3. Whether `lean/Breakdown/Cert/FixedPointBox.lean` exists (named in `lean/README.md:108`) — I did not
   individually open it, though the `Cert/` subtree is present and non-empty.

**Unverifiable from the repository + paper (genuine gaps in the sources, not in my reading):**

4. **What the interval arithmetic computes.** No inequality, no function, no domain, no tolerance is specified
   anywhere. The paper's total description is one sentence (p. 4). If the chapter needs to say "the
   verification checks inequality X on function Y over Z", it cannot be sourced.
5. **Whether the certificate has been released since 20 Nov 2026.** The paper says "will be released soon"; the
   repo's last push is 2026-11-20 and the certificate is still absent as of the repository state I examined.
   Issues #6/#9 ask about a timeline; no author answer is on the record.
6. **The hash algorithm and serialisation** (issue #8). Not specified by the authors.
7. **The authors' actual list of thirteen differences.** It is not written down. My Section 5.3 enumeration is a
   reconstruction; it should be presented as such, or the chapter should simply quote the README's claim with
   its caveat.
8. **Whether the certificate's `e_k`, weights and splines satisfy the printed Appendix B conditions**, given
   issues #2 and #3's demonstration that the printed appendix is not equivalent to the Lean statement.

**Two-source disagreements to flag to the reader (details in Section 9.4):** the `y₃ = 0` joins; the matrix index
order in (B.10); the weight; the number/identity of the Appendix-B conditions; and the relative strength of
hypothesis vs conclusion in the two documents.

**One thing to fix in the outline.** The section title *"Thirteen differences between the formal and the
paper's certificate"* should be changed to something like *"Thirteen differences between the formal and the
paper's certificate: the authors' own unformalised comparison"*, with the `lean/README.md:68` attribution
inline, because as written the title implies a list exists that a reader can go and check.

---

*Prepared by primary-source extraction only. All quotations are from commit `ad53419` of
`github.com/tristanbuckmaster/navier-stokes` and from the paper PDF in that commit. No Lean code was executed.*
