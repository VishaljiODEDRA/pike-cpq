from datetime import date, timedelta

from app.schemas import QuoteRequest
from app.repositories.config_repository import (
    get_configuration
)
from app.engines.configuration_engine import (
    validate_configuration
)
from app.engines.complexity_engine import (
    calculate_complexity
)
from app.engines.costing_engine import (
    calculate_cost
)


def generate_quotation(
    request: QuoteRequest,
    today: date | None = None
) -> dict:

    today = today or date.today()

    config = get_configuration()

    materials = config["materials"]["materials"]
    rules = config["rules"]

    issues = validate_configuration(
        request,
        rules,
        materials,
        today
    )

    errors = [
        issue for issue in issues
        if issue.severity == "error"
    ]

    if errors:
        return {
            "valid": False,
            "status": "invalid",
            "issues": issues,
            "quotation": None
        }

    complexity = calculate_complexity(
        request,
        materials,
        rules
    )

    quotation = calculate_cost(
        request,
        materials,
        config["production"],
        config["shipping"],
        complexity
    )

    requires_review = any(
        issue.severity == "warning"
        for issue in issues
    )

    return {
        "valid": True,
        "status": (
            "review_required"
            if requires_review
            else "proposed"
        ),
        "issues": issues,
        "quotation": quotation,
        "generated_on": today,
        "valid_until": today + timedelta(
            days=rules["quote_validity_days"]
        ),
        "versions": {
            key: value["version"]
            for key, value in config.items()
        },
        "configuration_snapshot": config
    }