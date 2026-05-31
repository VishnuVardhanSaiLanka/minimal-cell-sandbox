from minimal_cell_sandbox.model import Simulator
from minimal_cell_sandbox.presets import MINIMAL_TOY
from minimal_cell_sandbox.schema import Experiment, Perturbation


def test_rich_nutrients_increase_growth() -> None:
    simulator = Simulator(MINIMAL_TOY)
    baseline = simulator.run(Experiment())
    rich = simulator.run(
        Experiment(
            perturbations=[
                Perturbation(type="nutrient", nutrient="glucose", availability=1.25),
                Perturbation(type="nutrient", nutrient="amino_acids", availability=1.15),
            ]
        )
    )

    assert rich.growth_rate_per_hour > baseline.growth_rate_per_hour
    assert rich.division_time_minutes < baseline.division_time_minutes


def test_core_translation_knockout_is_severe() -> None:
    result = Simulator(MINIMAL_TOY).run(
        Experiment(perturbations=[Perturbation(type="knockout", gene="ribosomal_core")])
    )

    assert result.limiting_pathway == "translation"
    assert result.transcript_proxies["ribosome_stress"] > 1


def test_unknown_gene_applies_mild_penalty() -> None:
    baseline = Simulator(MINIMAL_TOY).run(Experiment())
    perturbed = Simulator(MINIMAL_TOY).run(
        Experiment(perturbations=[Perturbation(type="knockout", gene="not_in_preset")])
    )

    assert perturbed.growth_rate_per_hour < baseline.growth_rate_per_hour
    assert perturbed.viable
