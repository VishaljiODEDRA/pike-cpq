from decimal import Decimal, ROUND_HALF_UP

from app.schemas import QuoteRequest
from app.services.shipping_service import (
    calculate_shipping
)


D = Decimal


def money(value: Decimal) -> Decimal:
    return value.quantize(
        D("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_cost(
    request: QuoteRequest,
    materials: list[dict],
    production: dict,
    shipping: dict,
    complexity: dict
) -> dict:

    catalogue = {
        material["id"]: material
        for material in materials
    }

    books = D(request.number_of_books)

    area_per_swatch = (
        D(request.swatch_width_mm)
        * D(request.swatch_height_mm)
        / D("1000000")
    )

    multiplier = complexity["multiplier"]

    material_cost = D("0")
    material_area = D("0")
    finished_weight = D("0")
    weighted_swatches = D("0")

    material_breakdown = []

    distinct_swatches = sum(
        len(item.colour_ids)
        for item in request.materials
    )

    total_swatches = (
        distinct_swatches
        * request.number_of_books
    )

    for selection in request.materials:

        material = catalogue[
            selection.material_id
        ]

        quantity = (
            books
            * D(len(selection.colour_ids))
        )

        net_area = (
            quantity * area_per_swatch
        )

        gross_area = net_area * (
            D("1")
            + D(material["wastage_rate"])
        )

        cost = money(
            gross_area
            * D(material["cost_per_m2"])
        )

        material_cost += cost
        material_area += gross_area

        finished_weight += (
            net_area
            * D(material["weight_kg_per_m2"])
        )

        weighted_swatches += (
            quantity
            * D(material["handling_multiplier"])
        )

        material_breakdown.append({
            "material_id": material["id"],
            "material_name": material["name"],
            "swatch_quantity": int(quantity),
            "net_area_m2": net_area,
            "gross_area_m2": gross_area,
            "cost": cost
        })

    labour = production["labour"]
    machine = production["machine"]

    labour_setup_hours = (
        D(labour["setup_minutes"]) / D("60")
    )

    cutting_hours = (
        weighted_swatches
        * D(labour["cutting_minutes_per_swatch"])
        * multiplier
        / D("60")
    )

    assembly_hours = (
        D(total_swatches)
        * D(labour["assembly_minutes_per_swatch"])
        * multiplier
        / D("60")
    )

    quality_hours = (
        books
        * D(labour[
            "quality_control_minutes_per_book"
        ])
        / D("60")
    )

    labour_cost = money(
        (labour_setup_hours + cutting_hours)
        * D(labour["cutting_hourly_rate"])
        + assembly_hours
        * D(labour["assembly_hourly_rate"])
        + quality_hours
        * D(labour[
            "quality_control_hourly_rate"
        ])
    )

    machine_setup_hours = (
        D(machine["setup_minutes"]) / D("60")
    )

    cutting_machine_hours = (
        weighted_swatches
        * D(machine["cutting_minutes_per_swatch"])
        * multiplier
        / D("60")
    )

    binding_machine_hours = (
        books
        * D(machine["binding_minutes_per_book"])
        * multiplier
        / D("60")
    )

    machine_cost = money(
        (
            machine_setup_hours
            + cutting_machine_hours
        )
        * D(machine["cutting_hourly_rate"])
        + binding_machine_hours
        * D(machine["binding_hourly_rate"])
    )

    binding = production["binding"][
        request.binding_type
    ]

    binding_cost = money(
        books * D(binding["cost_per_book"])
    )

    packaging_cost = money(
        books
        * D(production["packaging"]["cost_per_book"])
    )

    finished_weight += books * (
        D(binding["weight_kg"])
        + D(production["packaging"][
            "weight_kg_per_book"
        ])
    )

    shipping_cost = money(
        calculate_shipping(
            finished_weight,
            request.shipping_method,
            shipping
        )
    )

    production_cost = (
        material_cost
        + labour_cost
        + machine_cost
        + binding_cost
        + packaging_cost
    )

    total_cost = (
        production_cost + shipping_cost
    )

    if shipping["apply_margin_to_shipping"]:
        quote_total = money(
            total_cost / (D("1") - request.margin)
        )
    else:
        quote_total = money(
            production_cost
            / (D("1") - request.margin)
            + shipping_cost
        )

    profit = quote_total - total_cost

    return {
        "currency": "GBP",
        "distinct_swatches": distinct_swatches,
        "total_swatches": total_swatches,
        "material_area_m2": material_area,
        "material_breakdown": material_breakdown,
        "material_cost": material_cost,
        "labour_hours": (
            labour_setup_hours
            + cutting_hours
            + assembly_hours
            + quality_hours
        ),
        "labour_cost": labour_cost,
        "machine_hours": (
            machine_setup_hours
            + cutting_machine_hours
            + binding_machine_hours
        ),
        "machine_cost": machine_cost,
        "binding_cost": binding_cost,
        "packaging_cost": packaging_cost,
        "shipping_weight_kg": finished_weight,
        "shipping_cost": shipping_cost,
        "production_cost": production_cost,
        "total_cost": total_cost,
        "target_margin": request.margin,
        "profit": profit,
        "effective_margin": profit / quote_total,
        "quote_total": quote_total,
        "price_per_book": money(
            quote_total / books
        ),
        "complexity": complexity,
        "vat_included": False
    }