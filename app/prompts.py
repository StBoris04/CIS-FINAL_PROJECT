# app/prompts.py
import json

from app.catalog import Item

SYSTEM_PROMPT = """You are a meal planner. Build a 7-day meal plan using ONLY items from the price list you are given.
Respond with JSON only, in exactly this shape:
{"budget_usd": number, "days": [{"day": "Mon", "meals": [{"name": string, "items": [{"item": string, "grams": number}]}]}]}
Rules:
- Use only item names from the price list, spelled exactly.
- Include all 7 days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.
- Total cost of all items must be at or under the budget.
- Average daily protein must be at or above the protein target.
- Respect the diet. Leave out any item that conflicts with it.
- Grams must be positive numbers."""


def build_user_prompt(catalog: dict[str, Item], budget: float, diet: str,
                      protein_target: float, feedback: list[str] | None = None) -> str:
    """Build the user message: the constraints, the price list, and any errors from the last attempt."""
    prices = [
        {"item": i.name, "price_per_100g": round(i.price_per_100g, 2), "protein_per_100g": i.protein_per_100g}
        for i in catalog.values()
    ]
    prompt = (
        f"Budget: ${budget:.2f} for the week\n"
        f"Diet: {diet}\n"
        f"Protein target: {protein_target:.0f} g per day\n\n"
        f"Price list (JSON):\n{json.dumps(prices, indent=2)}\n"
        f"Vary the meals across the week. No two days should have the same meals.\n"
        f"Every meal must combine at least two items, such as a protein with a carb or vegetable.\n"
        f"Each meal must be a real dish a person would cook or order, with a name that describes the dish,\n"
        f"such as 'Black bean and rice burrito bowl' or 'Chicken, rice and broccoli stir-fry'.\n"
        f"Never name a meal by listing ingredients, such as 'Chicken, rice and broccoli'.\n"
        f"Use the items only as the ingredients of that dish.\n"
        f"Do not put a single raw ingredient on its own as a meal, such as 'Eggs' or 'Milk'.\n"
        f"Use simple, cookable combinations. Avoid meals with more than five items.\n"
    )
    if feedback:
        prompt += "\nYour previous plan failed these checks. Fix them and return a new plan:\n"
        prompt += "\n".join(f"- {e}" for e in feedback)
    return prompt