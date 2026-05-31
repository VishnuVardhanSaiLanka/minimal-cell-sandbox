# Research Plan

## Framing

Build a lightweight simulator that sits between education and research. The first paper-shaped artifact should not claim to beat whole-cell models. It should instead show how far a transparent, modular perturbation simulator can go, where it fails, and how those failures guide richer modeling.

## Research Questions

- Which perturbations primarily reduce growth versus delay division?
- How much qualitative behavior can be captured with a small number of pathway capacities?
- Where do minimal-cell and *E. coli* behaviors diverge under the same perturbation interface?
- Which published results are most useful for calibration and validation?

## Milestones

1. **Toy baseline:** stable package, CLI, examples, tests, and documented assumptions.
2. **Benchmark table:** curated literature-derived comparisons for growth, essentiality, and nutrient response.
3. **Calibration:** fit or manually tune pathway weights and perturbation effects against benchmark rows.
4. **Mechanistic extension:** add an optional FBA backend for metabolism while keeping the simple backend.
5. **Paper artifact:** publish code, examples, benchmark results, assumptions, and failure analysis.

## Candidate Comparison Targets

- JCVI-syn3A essential metabolism and essentiality comparisons.
- JCVI-syn3A whole-cell or cell-cycle models for growth and division timing.
- *E. coli* whole-cell growth-rate control under nutrient shifts.
- Dynamic flux balance analysis for *E. coli* diauxic growth as a later metabolism-specific extension.

## Paper Angle

A plausible first manuscript:

> An interpretable perturbation sandbox for minimal-cell growth and division phenotypes.

The contribution would be the clean interface, transparent assumptions, reproducible examples, and benchmark-driven discussion. The key intellectual value is not maximal accuracy; it is making the modeling ladder explicit from toy pathway model to mechanistic model.
