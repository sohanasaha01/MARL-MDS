
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_project_configuration_exists():
    config = PROJECT_ROOT / "configs" / "project.yaml"
    assert config.exists()


def test_required_directories_exist():
    folders = [
        "data/raw",
        "data/processed",
        "data/splits",
        "marl_mds/agents",
        "marl_mds/models",
        "marl_mds/rewards",
        "marl_mds/training",
        "marl_mds/evaluation",
        "outputs/checkpoints",
    ]

    for folder in folders:
        assert (PROJECT_ROOT / folder).exists()
