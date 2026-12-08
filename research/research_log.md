# Research log

Chronological decision record. 8 December 2026.

## Scope

The owner's standing instruction was: cover the Alpöge problems other than the one
already written up. The canonical list is the five problems on
isitsolved.com/people/levent-alpoge (source 13):

1. The Jacobian conjecture - Disproved
2. The Riemann hypothesis - Formally verified
3. GRH for Dirichlet L-functions - Formally verified
4. GRH beyond Dirichlet L-functions - Open
5. Navier-Stokes existence and smoothness - Claimed

**Decision: exclude 2 and 3.** The existing book "Is the Riemann Hypothesis Solved?"
(DOI 10.5281/zenodo.24408811) already covers both. Its own text states: "The second -
a proof of GRH for Dirichlet L-functions - is stronger and, as the Lean artifact's own
export list shows, is what the code actually delivers." So both are done.

**Decision: exclude the 7 December statements-only batch.** 41 Lean files, 7,424 lines,
every one ending in sorry (source 15; archive downloaded and confirmed). There is no
proof code, so the owner's requirement - human-readable explanations of how each result
was arrived at, derived from running the Lean - cannot be met for them. Confirmed with
the owner.

**Decision: exclude three adjacent results that are not Alpöge's.**
- Hadwiger's covering conjecture in 3D (arXiv:2611.32334) is Dror Aiger, Google, credited
  to Gemini 4 Carbon.
- The invariant subspace counterexample on l^2 is credited to Claude (Anthropic).
- The extended Riemann hypothesis for totally real and CM fields is Axiom Math's, and is
  conditional on three published theorems.

Owner confirmed: machine-checked proofs only; compile what is feasible; name the
problems in the subtitle.

## Title

Proposed: "After the Riemann Hypothesis" with subtitle naming the Jacobian conjecture,
two thirds of the zeta zeros, Navier-Stokes, and the Euler singularity. Owner chose
"problems named in the subtitle" over a short title with cover type.

## Verification approach

Every identifier was checked against the publisher record or the live artifact, not
recalled. This mattered: the repository labels and the paper labels for zeta23 do not
agree (see source ledger E.3), and the same constant is derived two different ways in
the two (E.4).

## Builds

Lean is not preinstalled. elan 4.5.0 installed; toolchain leanprover/lean4:v4.33.0-rc2
installed and verified (lean 4.33.0-rc2, lake 5.0.0, leanchecker present).

Two infrastructure failures, recorded because they cost time:
- An aborted `elan toolchain install` left an orphaned process holding the elan lock
  file. The next `elan toolchain uninstall` blocked on that lock indefinitely. Diagnosis
  was `ps aux` showing the "aborted" process still alive in state D.
- Stopping the blocked task killed the install mid-extraction, leaving a toolchain
  directory with `lib/` and `src/` but no `bin/`. `lake` was therefore missing.
  Fixed by removing the directory and the lock, then reinstalling.

Host limits: 2 CPUs, 5 GB RAM. Mathlib is obtained with `lake exe cache get` rather than
compiled. Navier-Stokes (~2,270 files, ~600,000 lines) is not buildable here in any case.
