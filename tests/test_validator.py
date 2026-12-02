# tests/test_validator.py
from app.catalog import Item
from app.validator import check_plan

CATALOG = {
    "chicken": Item("chicken", price_per_100g=1.0, kcal_per_100g=120, protein_per_100g=22.5, date_checked="TEST"),
    "rice": Item("rice", price_per_100g=0.5, kcal_per_100g=365, protein_per_100g=7.1, date_checked="TEST"),
}


def make_plan(items):
    return {"days": [{"day": "Mon", "meals": [{"name": "bowl", "items": items}]}]}


def test_passing_plan():
    # Cost: 300g chicken ($3.00) + 200g rice ($1.00) = $4.00, under the $10 budget.
    # Protein: 67.5g + 14.2g = 81.7g, above the 60g target.
    plan = make_plan([{"item": "chicken", "grams": 300}, {"item": "rice", "grams": 200}])
    assert check_plan(plan, CATALOG, budget=10, protein_target=60) == []


def test_over_budget():
    plan = make_plan([{"item": "chicken", "grams": 1000}])
    errors = check_plan(plan, CATALOG, budget=5, protein_target=0)
    assert any("exceeds budget" in e for e in errors)


def test_unknown_item():
    plan = make_plan([{"item": "unicorn", "grams": 100}])
    errors = check_plan(plan, CATALOG, budget=10, protein_target=0)
    assert any("unknown item" in e for e in errors)