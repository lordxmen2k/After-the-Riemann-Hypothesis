# After the Riemann Hypothesis

**The Jacobian Conjecture, Two Thirds of the Zeta Zeros, Navier-Stokes, and the
Euler Singularity: Levent Alpöge's Other Problems, Read from the Lean**

Gerald Enrique Nelson Mc Kenzie — Tico Internet LLC — 2026 First Edition

DOI [10.5281/zenodo.24963300](https://doi.org/10.5281/zenodo.24963300) —
Licence [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)

## What this is

An audit of four machine-checked results, read from the Lean 4 source and from
the primary records. The organising question is what a kernel check licenses and
what it does not: the statement actually proved, the definitions it depends on,
the hypotheses left undischarged, the numerical certificates released or not,
and whether any person has read the proof.

This volume continues [*Is the Riemann Hypothesis
Solved?*](https://doi.org/10.5281/zenodo.24408811), which covers the Riemann
hypothesis and the generalised Riemann hypothesis for Dirichlet L-functions.
Those two are deliberately not repeated here.

## The four results, and where each one stands

| Result | Status | What is outstanding |
|---|---|---|
| Jacobian conjecture | Disproved | Nothing. Two independent Lean developments and an Isabelle/HOL entry agree. |
| Two thirds of the zeta zeros | Formally verified | Nothing in the headline statements. Six further statements on the zeros of xi' are checked but not submitted. |
| Euler singularity | Kernel-checked | Not human-reviewed. The repository says so itself. |
| Navier-Stokes blow-up | Claimed | The central hypothesis depends on a numerical certificate that has not been released. |

A fifth chapter covers the open frontier: what the verified Dirichlet result
does and does not imply, measured against what Mathlib currently contains.

## Layout

```
source/          LaTeX source of the book
  preamble.tex     identity macros, palette, type scale, environments
  frontmatter.tex  half-title, title, copyright, dedication, epigraph, contents
  body.tex         chapter order
  backmatter.tex   what's next, glossary, notes, further reading, colophon
  chapters/        ch01.tex .. ch16.tex
figures/         figure set and the generator that draws it
research/        the source ledger, corrections, and research log
  source_ledger.md  the only source of truth for identifiers and constants
lean/            Lean developments (gitignored; see below)
output/          the built PDF
```

## Building the book

Requires XeLaTeX with `fontspec` and `unicode-math`, plus the fonts in
`fonts/`.

```bash
xelatex -interaction=nonstopmode -output-directory=output source/main.tex
makeindex output/main
xelatex -interaction=nonstopmode -output-directory=output source/main.tex
xelatex -interaction=nonstopmode -output-directory=output source/main.tex
```

The cover is a separate document and is not rebuilt by the command above:
`xelatex -interaction=nonstopmode -output-directory=output source/cover.tex`,
twice.

Figures are regenerated with `python3 figures/make_figures.py`, which also
rewrites `figures/MANIFEST.md`. Every figure is drawn from computed data; the
script verifies in exact rational arithmetic the identities it plots.

## Building the Lean

The Lean developments are not vendored here; each is cloned from its own
repository and built with its own pinned toolchain.

```bash
# The two-thirds formalisation
cd lean/formal-math/zeta23
lake exe cache get      # fetch the Mathlib oleans; do not compile Mathlib
lake build               # defaultTargets: Zeta23, Challenge, Solution

# The Jacobian counterexample
cd lean/alpoge-lean
lake exe cache get && lake build
```

The Navier-Stokes development is roughly 2,270 files and 600,000 lines. Its own
documentation says a full build needs a great deal of memory and time; it is
not built here, and Chapter 11 rests on the repository's own records plus close
reading.

## A note on sources

`research/source_ledger.md` is the single source of truth. Every identifier in
the book was checked against the publisher record or the live artefact rather
than recalled, and `research/corrections.md` records what had to be corrected,
including this author's own wrong assumptions. Where two sources disagree, the
disagreement is stated in the text rather than resolved silently.

## Licence

Apache-2.0. The Lean developments discussed are the work of their own authors
and carry their own licences. Nothing here is an official statement of those
authors, of Anthropic, or of any institution.
