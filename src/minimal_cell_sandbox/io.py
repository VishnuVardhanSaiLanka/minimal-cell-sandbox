from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from minimal_cell_sandbox.schema import Experiment


def load_experiment(path: Path) -> Experiment:
    with path.open("r", encoding="utf-8") as handle:
        data: dict[str, Any] = yaml.safe_load(handle) or {}
    return Experiment.model_validate(data)
