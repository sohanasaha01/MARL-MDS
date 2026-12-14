
from pathlib import Path
import sys
import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def check_python():
    print("\n1. PYTHON ENVIRONMENT")

    print("Python version:", sys.version)
    print("Python executable:", sys.executable)

    if not (sys.version_info.major == 3 and
            sys.version_info.minor in [10, 11, 12]):
        print("WARNING: Recommended Python versions are 3.10-3.12.")
    else:
        print("Python version is compatible with the project.")


def check_project_folders():
    print("\n2. PROJECT FOLDERS")

    required_folders = [
        "configs",
        "data/raw",
        "data/processed",
        "data/splits",
        "notebooks",
        "marl_mds/agents",
        "marl_mds/models",
        "marl_mds/rewards",
        "marl_mds/training",
        "marl_mds/evaluation",
        "outputs/checkpoints",
        "outputs/summaries",
        "outputs/metrics",
        "outputs/logs",
    ]

    for folder in required_folders:
        path = PROJECT_ROOT / folder

        if path.exists():
            print(f"[OK] {folder}")
        else:
            print(f"[MISSING] {folder}")


def check_configuration():
    print("\n3. PROJECT CONFIGURATION")

    config_path = PROJECT_ROOT / "configs" / "project.yaml"

    if not config_path.exists():
        print("[ERROR] project.yaml not found.")
        return

    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    print("Project:", config["project"]["name"])
    print("Dataset:", config["dataset"]["name"])
    print("Training environment:",
          config["environment"]["training"])


def main():
    print("===================================")
    print("       MARL-MDS SETUP CHECK")
    print("===================================")

    check_python()
    check_project_folders()
    check_configuration()

    print("\nSETUP CHECK FINISHED.")


if __name__ == "__main__":
    main()
