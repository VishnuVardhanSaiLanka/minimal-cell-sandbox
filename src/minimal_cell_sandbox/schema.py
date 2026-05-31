from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator


Pathway = Literal["metabolism", "translation", "replication", "membrane", "division"]


class Perturbation(BaseModel):
    type: Literal["knockout", "nutrient", "synthetic"]
    gene: str | None = None
    nutrient: str | None = None
    availability: float | None = Field(default=None, ge=0.0, le=2.0)
    target: Pathway | None = None
    factor: float | None = Field(default=None, ge=0.0, le=2.0)

    @model_validator(mode="after")
    def validate_fields_for_type(self) -> "Perturbation":
        if self.type == "knockout" and not self.gene:
            raise ValueError("knockout perturbations require gene")
        if self.type == "nutrient" and (not self.nutrient or self.availability is None):
            raise ValueError("nutrient perturbations require nutrient and availability")
        if self.type == "synthetic" and (not self.target or self.factor is None):
            raise ValueError("synthetic perturbations require target and factor")
        return self


class Experiment(BaseModel):
    organism: str = "minimal_toy"
    perturbations: list[Perturbation] = Field(default_factory=list)


class OrganismPreset(BaseModel):
    name: str
    max_growth_rate_per_hour: float
    viability_growth_floor_per_hour: float
    baseline_capacities: dict[Pathway, float]
    pathway_weights: dict[Pathway, float]
    nutrient_to_pathway: dict[str, Pathway]
    gene_effects: dict[str, dict[Pathway, float]]
