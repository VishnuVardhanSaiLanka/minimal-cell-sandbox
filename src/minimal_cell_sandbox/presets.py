from __future__ import annotations

from minimal_cell_sandbox.schema import OrganismPreset


MINIMAL_TOY = OrganismPreset(
    name="minimal_toy",
    max_growth_rate_per_hour=0.42,
    viability_growth_floor_per_hour=0.035,
    baseline_capacities={
        "metabolism": 1.0,
        "translation": 1.0,
        "replication": 1.0,
        "membrane": 1.0,
        "division": 1.0,
    },
    pathway_weights={
        "metabolism": 0.28,
        "translation": 0.28,
        "replication": 0.16,
        "membrane": 0.14,
        "division": 0.14,
    },
    nutrient_to_pathway={
        "glucose": "metabolism",
        "amino_acids": "translation",
        "phosphate": "replication",
        "lipids": "membrane",
    },
    gene_effects={
        "glycolysis_core": {"metabolism": 0.2},
        "ribosomal_core": {"translation": 0.15},
        "dna_polymerase": {"replication": 0.1},
        "lipid_synthesis": {"membrane": 0.25},
        "ftsZ_like": {"division": 0.18},
        "unknown_nonessential": {"metabolism": 0.95, "translation": 0.98},
    },
)


ECOLI_TOY = OrganismPreset(
    name="ecoli_toy",
    max_growth_rate_per_hour=1.1,
    viability_growth_floor_per_hour=0.08,
    baseline_capacities={
        "metabolism": 1.0,
        "translation": 1.0,
        "replication": 1.0,
        "membrane": 1.0,
        "division": 1.0,
    },
    pathway_weights={
        "metabolism": 0.34,
        "translation": 0.26,
        "replication": 0.14,
        "membrane": 0.13,
        "division": 0.13,
    },
    nutrient_to_pathway={
        "glucose": "metabolism",
        "amino_acids": "translation",
        "phosphate": "replication",
        "fatty_acids": "membrane",
    },
    gene_effects={
        "pfkA": {"metabolism": 0.55},
        "rplA": {"translation": 0.2},
        "dnaE": {"replication": 0.12},
        "fabI": {"membrane": 0.25},
        "ftsZ": {"division": 0.12},
    },
)


PRESETS = {preset.name: preset for preset in (MINIMAL_TOY, ECOLI_TOY)}
