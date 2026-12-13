from decimal import Decimal


def calculate_shipping(
    weight_kg: Decimal,
    method: str,
    shipping_config: dict
) -> Decimal:

    service = shipping_config["services"][method]

    return (
        Decimal(service["base_cost"])
        + weight_kg
        * Decimal(service["cost_per_kg"])
    )