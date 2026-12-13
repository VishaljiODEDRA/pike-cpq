from decimal import Decimal

from app.schemas import QuoteRequest


def calculate_complexity(
    request: QuoteRequest,
    materials: list[dict],
    rules: dict,
) -> dict:

    config = rules["complexity"]
    score = 0
    reasons = []

    catalogue = {
        material["id"]: material
        for material in materials
    }

    swatch_count = sum(
        len(item.colour_ids)
        for item in request.materials
    )

    if len(request.materials) > 1:
        score += config["multiple_materials_score"]
        reasons.append("Multiple textile materials")

    if swatch_count > config[
        "high_swatch_count_threshold"
    ]:
        score += config["high_swatch_count_score"]
        reasons.append("High distinct swatch count")

    if any(
        catalogue[item.material_id][
            "specialist_handling"
        ]
        for item in request.materials
    ):
        score += config["specialist_material_score"]
        reasons.append("Specialist material handling")

    if request.binding_type == "premium":
        score += config["premium_binding_score"]
        reasons.append("Premium binding")

    if (
        request.swatch_width_mm
        != rules["standard_width_mm"]
        or request.swatch_height_mm
        != rules["standard_height_mm"]
    ):
        score += config[
            "non_standard_dimensions_score"
        ]
        reasons.append("Non-standard swatch dimensions")

    for level in config["levels"]:
        if score <= level["maximum_score"]:
            return {
                "score": score,
                "level": level["name"],
                "multiplier": Decimal(
                    level["multiplier"]
                ),
                "reasons": reasons
            }

    raise ValueError(
        "Complexity configuration is incomplete."
    )