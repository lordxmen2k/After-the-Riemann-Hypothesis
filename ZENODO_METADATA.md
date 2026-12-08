# Zenodo deposit metadata

Fields for the Zenodo record for this book. The DOI below is the identifier
assigned to this work; it is recorded here and in `source/preamble.tex` as the
single source of truth for the book's own DOI (`\bookDOI`).

## Identity

| Field | Value |
|---|---|
| Title | After the Riemann Hypothesis |
| Subtitle | The Jacobian Conjecture, Two Thirds of the Zeta Zeros, Navier-Stokes, and the Euler Singularity: Levent Alpöge's Other Problems, Read from the Lean |
| Authors | Gerald Enrique Nelson Mc Kenzie |
| Affiliation | Tico Internet LLC |
| DOI | 10.5281/zenodo.24963300 |
| Publication date | 2026 |
| Version | 2026 First Edition |
| Language | English |
| Resource type | Book |

## Licence

Apache License, Version 2.0. `https://www.apache.org/licenses/LICENSE-2.0`

## Abstract

An audit of four machine-checked results by Levent Alpöge and collaborators,
read from the Lean 4 source and from the primary records: an explicit
counterexample to the Jacobian conjecture; the theorem that more than two
thirds of the nontrivial zeros of the Riemann zeta function are simple and on
the critical line; a claimed finite-time blow-up for the three-dimensional
Navier-Stokes equations; and a claimed finite-time singularity for the
three-dimensional Euler equations. A fifth chapter states what the
machine-checked generalised Riemann hypothesis for Dirichlet L-functions does
and does not settle.

The book is organised around a single methodological question: what does a
kernel check license, and what does it not? Each result is examined for the
statement that was actually proved, the definitions that statement depends on,
the hypotheses that remain undischarged, the numerical certificates that have
or have not been released, and whether any person has reviewed the proof. The
four results sit in four different places on that spectrum, and the book is
arranged from the most settled to the least.

## Keywords

Levent Alpöge; Jacobian conjecture; Keller map; Riemann zeta function;
critical line; Montgomery-Taylor constant; Navier-Stokes equations; Euler
equations; finite-time blow-up; self-similar profile; Craik-Criminale wave;
Lean 4; Mathlib; formal verification; machine-checked proof; comparator;
generalised Riemann hypothesis; Dirichlet L-function; Artin L-function

## Subject classifications

- Mathematics: Number theory
- Mathematics: Analysis of PDEs
- Mathematics: Algebraic geometry
- Computer science: Formal methods and theorem proving

## Related works

| Relation | Identifier |
|---|---|
| Is a continuation of | Is the Riemann Hypothesis Solved?, DOI 10.5281/zenodo.24408811 |
| Source code | https://github.com/lordxmen2k/After-the-Riemann-Hypothesis |
| Audits | arXiv:2608.00222 (Gao, Jacobian counterexamples) |
| Audits | arXiv:2608.13637 (Alpöge-Furman, two thirds of the zeta zeros) |
| Audits | arXiv:2611.26772 (Alpöge-Buckmaster-Coiculescu, Euler singularity) |
| Audits | github.com/alerad/alpoge-lean, DOI 10.5281/zenodo.21461528 |
| Audits | github.com/anthropics/formal-math (zeta23) |
| Audits | github.com/mcoiculescu/EulerBlowupPublic |
| Audits | github.com/tristanbuckmaster/navier-stokes |

## Notes

The Lean developments discussed in this book are the work of their own authors
and are distributed under their own licences. Nothing in this book is an
official statement of those authors, of Anthropic, or of any institution. The
book is not a peer review and does not certify any of the results it examines.
Where a formalisation is unverified, unreviewed, or conditional on an artefact
that has not been released, the book says so.

Facts current as of 8 December 2026.
