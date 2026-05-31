from __future__ import annotations

from dataclasses import dataclass
from math import log

from minimal_cell_sandbox.schema import Experiment, OrganismPreset, Perturbation


PATHWAYS = ("metabolism", "translation", "replication", "membrane", "division")


@dataclass(frozen=True)
class SimulationResult:
    growth_rate_per_hour: float
    division_time_minutes: float | None
    viable: bool
    limiting_pathway: str
    pathway_capacities: dict[str, float]
    transcript_proxies: dict[str, float]
    notes: list[str]


class Simulator:
    """Small interpretable growth simulator.

    The model is intentionally simple. Each perturbation changes pathway capacities
    between 0 and 1. Growth is limited by a weighted geometric mean and by the most
    constrained pathway. Transcript proxies are stress-like readouts derived from
    pathway capacity loss.
    """

    def __init__(self, preset: OrganismPreset) -> None:
        self.preset = preset

    def run(self, experiment: Experiment) -> SimulationResult:
        capacities = dict(self.preset.baseline_capacities)
        notes: list[str] = []

        for perturbation in experiment.perturbations:
            self._apply_perturbation(capacities, perturbation, notes)

        limiting_pathway = min(capacities, key=capacities.get)
        weighted_capacity = self._weighted_capacity(capacities)
        bottleneck = capacities[limiting_pathway]
        growth_rate = self.preset.max_growth_rate_per_hour * weighted_capacity * (0.55 + 0.45 * bottleneck)

        viable = growth_rate >= self.preset.viability_growth_floor_per_hour
        division_time = log(2) / growth_rate * 60 if viable and growth_rate > 0 else None
        transcript_proxies = self._transcript_proxies(capacities)

        if not viable:
            notes.append("Predicted non-viable because growth is below the configured floor.")

        return SimulationResult(
            growth_rate_per_hour=round(growth_rate, 4),
            division_time_minutes=round(division_time, 1) if division_time is not None else None,
            viable=viable,
            limiting_pathway=limiting_pathway,
            pathway_capacities={key: round(value, 4) for key, value in capacities.items()},
            transcript_proxies=transcript_proxies,
            notes=notes,
        )

    def _apply_perturbation(
        self,
        capacities: dict[str, float],
        perturbation: Perturbation,
        notes: list[str],
    ) -> None:
        if perturbation.type == "nutrient":
            target = self.preset.nutrient_to_pathway.get(perturbation.nutrient, "metabolism")
            factor = perturbation.availability
            notes.append(f"Nutrient {perturbation.nutrient} scales {target} by {factor}.")
            capacities[target] *= factor
            return

        if perturbation.type == "knockout":
            effect = self.preset.gene_effects.get(perturbation.gene)
            if effect is None:
                notes.append(f"Unknown gene {perturbation.gene}; applying mild global uncertainty penalty.")
                for pathway in PATHWAYS:
                    capacities[pathway] *= 0.97
                return
            for pathway, factor in effect.items():
                notes.append(f"Knockout {perturbation.gene} scales {pathway} by {factor}.")
                capacities[pathway] *= factor
            return

        if perturbation.type == "synthetic":
            notes.append(f"Synthetic perturbation scales {perturbation.target} by {perturbation.factor}.")
            capacities[perturbation.target] *= perturbation.factor
            return

        raise ValueError(f"Unsupported perturbation type: {perturbation.type}")

    def _weighted_capacity(self, capacities: dict[str, float]) -> float:
        product = 1.0
        for pathway, weight in self.preset.pathway_weights.items():
            product *= max(capacities[pathway], 0.001) ** weight
        return product

    @staticmethod
    def _transcript_proxies(capacities: dict[str, float]) -> dict[str, float]:
        return {
            "metabolic_stress": round(1 / max(capacities["metabolism"], 0.05), 3),
            "ribosome_stress": round(1 / max(capacities["translation"], 0.05), 3),
            "dna_stress": round(1 / max(capacities["replication"], 0.05), 3),
            "envelope_stress": round(1 / max(capacities["membrane"], 0.05), 3),
            "division_stress": round(1 / max(capacities["division"], 0.05), 3),
        }
