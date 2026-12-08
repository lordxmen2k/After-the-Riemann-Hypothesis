# Outline

Derived from research/source_ledger.md. Not a template: the part structure follows the
five results and the three verification regimes they sit in.

## Part I - The claim

### 1. What was actually said
- 1.1 Five problems, one already written
- 1.2 The status labels, and what each one is worth
- 1.3 What "machine-checked" does and does not license
- 1.4 The four results this book takes on

### 2. How to read a formalisation
- 2.1 The challenge/solution split, and why the challenge side carries sorry
- 2.2 Comparator, and what statement equality actually checks
- 2.3 #print axioms, and the three axioms that are allowed
- 2.4 What a kernel check cannot see: definitions that were written by hand
- 2.5 The five questions to ask of any formalisation

## Part II - The Jacobian conjecture

### 3. The conjecture, from first principles
- 3.1 Polynomial maps and the Jacobian determinant
- 3.2 Keller's condition, and why it looked like a sufficient condition
- 3.3 What the conjecture would have implied
- 3.4 Why it is false, and why that is not obvious

### 4. The map
- 4.1 The three coordinates, written out
- 4.2 The determinant is -2
- 4.3 The three points that collide
- 4.4 How the map was found: the tangent-sweep mechanism
- 4.5 Gao's generalisation to direction fields on hypersurfaces

### 5. The formalisation
- 5.1 Two independent Lean developments, and an Isabelle check
- 5.2 Reading Alpoge/Basic.lean: jacobian_det
- 5.3 The fibre cubic and its discriminant
- 5.4 The missed curve, and the triple-root stratum
- 5.5 The incidence-space structure theorem, and what "definitionally rfl" buys
- 5.6 The wall stratification
- 5.7 Fibre cardinality is 0, 1 or 3
- 5.8 What the formalisation proves beyond the disproof

## Part III - Two thirds of the zeta zeros

### 6. The theorem
- 6.1 What is counted: N, N0*, N0s, Nd
- 6.2 The previous records, and the gap
- 6.3 The Montgomery-Taylor window, and the constant c1*
- 6.4 The epsilon-form, and why liminf is stated that way

### 7. The method
- 7.1 Montgomery's 1973 deduction, and what it assumed
- 7.2 Replacing RH with a rank-trace inequality
- 7.3 Weil's Hermitian form and its finite compression
- 7.4 Sylvester's law of inertia, and the off-line pairs
- 7.5 The analytic inputs: Aryan; Baluyot-Goldston-Suriajaya-Turnage-Butterbaugh
- 7.6 Why this is unconditional

### 8. The formalisation
- 8.1 Challenge.lean: the trusted surface
- 8.2 Reading the definitions: IsNontrivialZero, zeroMult, Ncount
- 8.3 The mapping table: repository labels A-E versus the paper's numbering
- 8.4 Two derivations of the same 5/6
- 8.5 The library: 316 files, 102,265 lines, and what each directory carries
- 8.6 The tightness of Lemma R, proved beyond the paper
- 8.7 The second topic: the zeros of xi'
- 8.8 Build record: what we compiled, and what the axioms were

## Part IV - Navier-Stokes

### 9. The problem
- 9.1 What the Clay problem asks
- 9.2 Blow-up, and what a counterexample must exhibit
- 9.3 Self-similar profiles

### 10. The claim
- 10.1 Theorem 1.1, as the paper states it
- 10.2 The formal statement, and how it differs
- 10.3 The three standard facts that bridge them
- 10.4 What the paper proves that the formal statement does not
- 10.5 The certificate, and the interval arithmetic behind it

### 11. Reading the formalisation
- 11.1 The formalisation came first
- 11.2 PeriodicSimilarityProfileExists, the hypothesis everything rests on
- 11.3 Thirteen differences: the authors' own unformalised comparison (lean/README.md:68;
  the count is asserted in prose, three examples are named, no list exists, and the
  README disclaims formal status)
- 11.4 Where the formal statement is weaker than the paper's Theorem 7.1
- 11.5 What is not in the repository
- 11.6 The patched package that was never rebuilt

## Part V - The Euler singularity

### 12. The theorem
- 12.1 Smooth periodic data, bounded velocity, diverging vorticity
- 12.2 Craik-Criminale waves as building blocks
- 12.3 The multi-scale construction
- 12.4 Terminal smoothness away from the origin

### 13. The spine
- 13.1 One-to-one correspondence, and what that means
- 13.2 spine.json, and the rule the checker enforces
- 13.3 Reading a spine node: Paper.Statement.R, Paper.Proof.R_of, Paper.R
- 13.4 VerifySpine.lean, and its 42 nodes
- 13.5 The three exceptions
- 13.6 Neither formalisation is human-reviewed
- 13.7 The host that could not run Lake

## Part VI - The remaining frontier

### 14. GRH beyond Dirichlet L-functions
- 14.1 What the Dirichlet result already gives: abelian Dedekind zeta
- 14.2 What it does not give
- 14.3 The Artin and Dedekind conjectures
- 14.4 Why this is listed as open

## Part VII - Assessment

### 15. What the four results have in common
- 15.1 The formalisation-first workflow
- 15.2 What a kernel check buys, and what it does not
- 15.3 The gap between "no sorry" and "checked"
- 15.4 Where the unreviewed parts are

### 16. Open questions
- 16.1 The certificate
- 16.2 The human review
- 16.3 The statements that are true but unproved
