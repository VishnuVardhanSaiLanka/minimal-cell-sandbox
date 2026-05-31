from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from minimal_cell_sandbox.io import load_experiment
from minimal_cell_sandbox.model import Simulator
from minimal_cell_sandbox.presets import PRESETS

app = typer.Typer(help="Run interpretable minimal-cell sandbox simulations.")
console = Console()


@app.callback()
def main() -> None:
    """Minimal Cell Sandbox command line interface."""


@app.command()
def run(path: Path) -> None:
    """Run a YAML experiment file."""
    experiment = load_experiment(path)
    preset = PRESETS.get(experiment.organism)
    if preset is None:
        known = ", ".join(sorted(PRESETS))
        raise typer.BadParameter(f"Unknown organism {experiment.organism!r}. Known presets: {known}")

    result = Simulator(preset).run(experiment)
    result_data = asdict(result)

    table = Table(title=f"Simulation: {path.name}")
    table.add_column("Output")
    table.add_column("Value")
    for key in ("growth_rate_per_hour", "division_time_minutes", "viable", "limiting_pathway"):
        table.add_row(key, str(result_data[key]))
    console.print(table)

    console.print("\n[bold]Pathway capacities[/bold]")
    for pathway, value in result.pathway_capacities.items():
        console.print(f"{pathway}: {value}")

    console.print("\n[bold]Transcript proxies[/bold]")
    for proxy, value in result.transcript_proxies.items():
        console.print(f"{proxy}: {value}")

    if result.notes:
        console.print("\n[bold]Notes[/bold]")
        for note in result.notes:
            console.print(f"- {note}")


if __name__ == "__main__":
    app()
