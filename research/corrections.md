# Corrections

What had to be corrected, including this writer's own initial assumptions.

## C1. "T_q is undefined" was the wrong frame

The owner's first question about the previous book was what `T_q` meant. The symbol was
introduced only by the clause around it. The general rule the owner then stated - any
introduced term needs a formal definition - was recorded to memory and applied to the
whole paper, not just to that symbol.

## C2. A subscript made a symbol unfindable

In the previous book, `T_q` was changed to a real subscript for typographic quality.
That made it render as "Tq", invisible both to a reader scanning the page and to a text
search of the PDF. The owner downloaded the PDF and could not find the symbol. Reverted
to a literal `T_q`, which is also consistent with the paper's house style (it writes
2^(2n/5) and 10^-3 in plain text).

## C3. Date of the Jacobian announcement

Gao's abstract (source 2) says the conjecture "was refuted in dimension three by Alpöge
on July 19, 2026". The AFP entry (source 11) dates the X post "July 20, 2026".
isitsolved (source 13) says "announcement 2026-07-19". Both dates are recorded; neither
is silently preferred. The book must state the discrepancy rather than pick one.

## C4. zeta23 labels do not match the paper

The repository's Theorems A-E are not the paper's. See source ledger E.3. Any
cross-reference between the Lean names and the arXiv numbering needs the mapping table.

## C5. The same 5/6 constant has two derivations

The repository obtains the 5/6 of Theorem C from the rank-trace inequality with
parameter c = 3; the paper's text derives it from Proposition 4.5(iii) with c = 2. Both
are correct; they are different routes to the same constant. See source ledger E.4.

## C6. "No sorry" is not "verified" for Navier-Stokes

The repository README states three separate gaps: the certificate the paper's hash refers
to is not released; the interval-arithmetic check (128-bit, Arb via FLINT) is not part of
the formalization and not in the repository; and "the patched package was not rebuilt when
this repository was assembled". The whole chain is conditional on
`PeriodicSimilarityProfileExists`, whose discharge depends on the unreleased
certificate.

## C7. The Navier-Stokes formal statement is weaker than the paper's Theorem 7.1

The repository's own README: "here the formal statement leaves out a step that the paper
takes." The paper's Theorem 1.1 also gives a blow-up rate (T-t)^(-1/4) and convergence to
the profile in self-similar variables; the README states these "are not part of the
formal statements".

## C8. Euler formalizations are not human-reviewed

The Euler formalization README states: "Both are checked by the Lean kernel relative to
the statements encoded; neither is human-reviewed." It also records that "Lake exited
with code 133 on the host used for the original checkpoint", with a `check.py` fallback
for hosts where Lake fails.

## C9. Scope assumption corrected before writing

The owner's phrase "the Riemann where he was the primary" was initially read as covering
only RH. It covers GRH for Dirichlet L-functions as well, because the existing book
already treats it. Confirmed by reading the existing book's own text.
