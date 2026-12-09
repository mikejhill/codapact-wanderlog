"""contracts/wanderlog.yaml must be exactly what scripts/build_contract.py builds."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_contract_matches_builder() -> None:
    spec = importlib.util.spec_from_file_location("build_contract", ROOT / "scripts" / "build_contract.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    built = json.loads(json.dumps(module.build()))
    on_disk = yaml.safe_load((ROOT / "contracts" / "wanderlog.yaml").read_text(encoding="utf-8"))
    assert built == on_disk, "run: uv run python scripts/build_contract.py contracts/wanderlog.yaml"
