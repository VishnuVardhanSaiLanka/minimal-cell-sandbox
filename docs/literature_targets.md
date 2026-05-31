# Literature Targets

These are initial comparison targets for turning the sandbox from a toy model into a benchmarked research artifact.

## Minimal Cell

- Breuer et al., 2019, "Essential metabolism for a minimal cell." This reconstructed JCVI-syn3A metabolism and compared model predictions with transposon essentiality and proteomics data. The JCVI summary reports JCVI-syn3A as a 543 kbp, 493 gene minimal cell and describes an FBA-style metabolic reconstruction.  
  https://www.jcvi.org/publications/essential-metabolism-minimal-cell

- Thornburg et al., 2022, "Fundamental behaviors emerge from simulations of a living minimal cell." This is a whole-cell dynamical model of JCVI-syn3A over a cell cycle, useful as a long-term comparison target for division timing, resource allocation, and growth-coupled molecular behavior.  
  https://www.jcvi.org/publications/fundamental-behaviors-emerge-simulations-living-minimal-cell

- Lachance et al., 2019, "Kinetic Modeling of the Genetic Information Processes in a Minimal Cell." This is relevant for replacing transcript proxies with a more mechanistic transcription, translation, and degradation layer.  
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6892953/

## E. coli

- Mahadevan et al., 2002, "Dynamic flux balance analysis of diauxic growth in Escherichia coli." This is a natural metabolism-backend milestone because it extends steady-state FBA into time-dependent substrate use and growth behavior.  
  https://pmc.ncbi.nlm.nih.gov/articles/PMC1302231/

- Si et al., 2021, "Threshold accumulation of a constitutive protein explains E. coli cell-division behavior in nutrient upshifts." This is a useful target for testing whether nutrient changes affect growth and division timing in separable ways.  
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8106335/

## How To Use These

The first benchmark table should avoid overclaiming. Start with qualitative rows:

- perturbation type;
- expected direction of growth change;
- expected direction of division-time change;
- essentiality or viability expectation;
- source paper;
- confidence level;
- notes on why the toy model should or should not capture the behavior.
