# Minimal Cell Sandbox

Minimal Cell Sandbox is a small, interpretable simulator for asking:

- What happens to growth when a gene is knocked out?
- How do nutrient changes alter division timing?
- Which transcript-like stress proxies move after synthetic perturbations?

The project is deliberately modest at first. It is not a whole-cell model. It is a transparent sandbox that can later be calibrated against published minimal-cell and *E. coli* mechanistic results.

## Project Shape

The simulator has three layers:

1. **State:** pathway capacities for metabolism, translation, replication, membrane synthesis, and division.
2. **Perturbations:** gene knockouts, nutrient changes, and synthetic pathway modifiers.
3. **Outputs:** growth rate, division time, viability, and transcript proxies.

The first implementation uses a low-parameter heuristic model so every behavior can be inspected. Later milestones can add flux balance analysis, literature-derived parameters, and benchmark datasets.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
minimal-cell run examples/rich_media.yaml
pytest
```

You can also run without installing the CLI:

```bash
python -m minimal_cell_sandbox.cli run examples/knockout_translation.yaml
```

## Example

```yaml
organism: minimal_toy
perturbations:
  - type: nutrient
    nutrient: glucose
    availability: 0.55
  - type: knockout
    gene: ribosomal_core
  - type: synthetic
    target: membrane
    factor: 0.8
```

## Near-Term Research Targets

- Reproduce qualitative nutrient upshift/downshift behavior reported by expanded *E. coli* whole-cell modeling.
- Compare essential versus non-essential pathway knockouts against JCVI-syn3A essential-metabolism studies.
- Track whether division perturbations mainly affect division timing rather than bulk biomass growth.

See [docs/research_plan.md](docs/research_plan.md) and [docs/assumptions.md](docs/assumptions.md).
The first literature targets are listed in [docs/literature_targets.md](docs/literature_targets.md).

## Repository Status

This is a bootstrap version intended for learning and iteration. The current model is useful for project framing, examples, and tests, not for biological claims.
