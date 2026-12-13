import json
from pathlib import Path


CONFIG_DIR = (
    Path(__file__).resolve().parents[2] / "config"
)


def load_config(filename: str) -> dict:
    path = CONFIG_DIR / filename

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def get_configuration() -> dict:
    return {
        "materials": load_config("materials.json"),
        "rules": load_config("business_rules.json"),
        "production": load_config(
            "production_rates.json"
        ),
        "shipping": load_config(
            "shipping_rates.json"
        ),
    }