from datetime import date
from decimal import Decimal

from app.schemas import QuoteRequest, ValidationIssue


def validate_configuration(
    request: QuoteRequest,
    rules: dict,
    materials: list[dict],
    today: date,
) -> list[ValidationIssue]:

    issues = []

    def add_issue(
        rule_id,
        field,
        message,
        severity="error"
    ):
        issues.append(
            ValidationIssue(
                rule_id=rule_id,
                field=field,
                message=message,
                severity=severity
            )
        )

    catalogue = {
        item["id"]: item for item in materials
    }

    if request.number_of_books < rules["minimum_books"]:
        add_issue(
            "BR01",
            "number_of_books",
            f"Minimum order is {rules['minimum_books']} books."
        )

    if request.number_of_books > rules["maximum_books"]:
        add_issue(
            "BR02",
            "number_of_books",
            "Order exceeds the maximum supported quantity."
        )

    total_swatches = 0
    seen_materials = set()

    for selection in request.materials:

        if selection.material_id in seen_materials:
            add_issue(
                "BR03",
                "materials",
                "Duplicate material selection."
            )

        seen_materials.add(selection.material_id)

        material = catalogue.get(
            selection.material_id
        )

        if material is None:
            add_issue(
                "BR04",
                "materials",
                "Selected material is not available."
            )
            continue

        allowed_colours = {
            colour["id"]
            for colour in material["colours"]
        }

        selected_colours = set(
            selection.colour_ids
        )

        if len(selected_colours) != len(
            selection.colour_ids
        ):
            add_issue(
                "BR05",
                "materials",
                "Duplicate colour selection."
            )

        if not selected_colours.issubset(
            allowed_colours
        ):
            add_issue(
                "BR06",
                "materials",
                "Selected colour is unavailable "
                "for this material."
            )

        total_swatches += len(selected_colours)

    if not (
        rules["minimum_swatches_per_book"]
        <= total_swatches
        <= rules["maximum_swatches_per_book"]
    ):
        add_issue(
            "BR07",
            "materials",
            "The number of distinct swatches "
            "exceeds sample book capacity "
            "or is below the minimum."
        )

    for field in [
        "swatch_width_mm",
        "swatch_height_mm"
    ]:
        value = getattr(request, field)

        if not (
            rules["minimum_swatch_dimension_mm"]
            <= value
            <= rules["maximum_swatch_dimension_mm"]
        ):
            add_issue(
                "BR08",
                field,
                "Swatch dimensions are outside "
                "the supported range."
            )

    lead_days = (
        request.required_date - today
    ).days

    if lead_days < rules["minimum_lead_time_days"]:
        add_issue(
            "BR09",
            "required_date",
            "Insufficient time to complete the order."
        )

    elif lead_days < rules["standard_lead_time_days"]:
        add_issue(
            "BR10",
            "required_date",
            "Short lead time requires manual review.",
            "warning"
        )

    if not (
        Decimal(rules["minimum_margin"])
        <= request.margin
        <= Decimal(rules["maximum_margin"])
    ):
        add_issue(
            "BR11",
            "margin",
            "Margin is outside the permitted range."
        )

    if request.number_of_books > rules[
        "manual_review_quantity"
    ]:
        add_issue(
            "BR12",
            "number_of_books",
            "Large order requires capacity review.",
            "warning"
        )

    if request.additional_requirements.strip():
        add_issue(
            "BR13",
            "additional_requirements",
            "Additional requirements must be "
            "reviewed before quotation approval.",
            "warning"
        )

    return issues