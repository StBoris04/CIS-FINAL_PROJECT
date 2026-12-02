# app/validator.py
from app.catalog import Item


def check_plan(plan: dict, catalog: dict[str, Item], budget: float, protein_target: float) -> list[str]:
    """Return human-readable errors. An empty list means the plan passes."""
    days = plan.get("days", [])
    if not days:
        return ["Plan has no days."]

    errors: list[str] = []
    total_cost = 0.0
    total_protein = 0.0

    for day in days:
        day_name = day.get("day", "?")
        for meal in day.get("meals", []):
            for entry in meal.get("items", []):
                name = entry.get("item")
                grams = entry.get("grams")

                if name not in catalog:
                    errors.append(f"{day_name}: unknown item '{name}'")
                    continue
                if not isinstance(grams, (int, float)) or grams <= 0:
                    errors.append(f"{day_name}: '{name}' has invalid amount {grams!r}")
                    continue

                item = catalog[name]
                # Everything is priced and measured per 100g, so convert first.
                total_cost += grams / 100 * item.price_per_100g
                total_protein += grams / 100 * item.protein_per_100g

    if total_cost > budget:
        errors.append(f"Total cost ${total_cost:.2f} exceeds budget ${budget:.2f}")

    avg_protein = total_protein / len(days)
    if avg_protein < protein_target:
        errors.append(f"Average protein {avg_protein:.0f}g/day is below target {protein_target:.0f}g")

    return errors