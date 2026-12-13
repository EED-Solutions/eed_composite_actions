from pathlib import Path

import yaml


def test_action_and_workflow_yaml_parses() -> None:
    root = Path(__file__).parents[1]
    yaml_files = list((root / ".github").rglob("*.yml"))

    assert yaml_files
    for path in yaml_files:
        yaml.safe_load(path.read_text(encoding="utf-8"))
