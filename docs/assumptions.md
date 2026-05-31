# Assumptions

This project starts with an interpretable heuristic model, not a validated biological simulator.

## Current Model

- A cell is represented by five pathway capacities: metabolism, translation, replication, membrane synthesis, and division.
- Capacities are dimensionless values near 1.0 under the baseline condition.
- Nutrient perturbations scale one pathway capacity.
- Gene knockouts scale one or more pathway capacities based on a preset effect map.
- Synthetic perturbations directly scale a chosen pathway.
- Growth is a weighted capacity score multiplied by a bottleneck penalty.
- Division time is derived from growth rate when the simulated cell remains viable.
- Transcript proxies are stress indicators, not simulated RNA counts.

## What This Can Support

- Teaching the logic of genotype/environment/phenotype models.
- Testing project architecture and interfaces.
- Creating qualitative hypotheses before adding heavier mechanistic machinery.

## What This Cannot Support Yet

- Quantitative claims about JCVI-syn3A, JCVI-syn3.0, or *E. coli*.
- Published biological conclusions from current parameters.
- Genome-scale knockout predictions.

## Calibration Strategy

The next credible step is to replace toy constants with literature-backed tables:

- gene-to-pathway mappings;
- essentiality labels;
- nutrient uptake constraints;
- growth and division timing benchmarks;
- measured RNA or protein abundance changes where available.
