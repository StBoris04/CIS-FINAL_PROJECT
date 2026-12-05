# CIS-FINAL_PROJECT

# Budget Meal Planner

Builds a 7-day meal plan and shopping list from a weekly budget and diet goals. The AI proposes meals from a local price list; code checks every plan against the budget and macro targets before showing it.

## Team and roles
- **CEO (Business Lead):** Boris Mino. Research, business model, pitch.
- **CPO (Product Lead):** [name]. Scope, price data, roadmap.
- **CTO (Technical Lead):** [name]. Validator, planner, AI prompts.
- **Builder:** [name]. UI, deployment, demo.

## Demo flow
1. Enter a weekly budget, a diet type, and a protein target.
2. The AI generates a plan.
3. The validator checks budget and macros. If the plan fails, the AI retries with the reason.
4. View the plan and the shopping list.
5. Swap one meal.

## Setup
```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your API key here, never commit .env
pytest
uvicorn app.main:app --reload
```

## Project structure
- `app/llm.py`: the only file that calls the model API
- `app/planner.py`: builds the request and parses the plan
- `app/prompts.py`: prompt templates
- `app/validator.py`: budget and macro checks, no AI
- `app/catalog.py`: loads prices and nutrition data
- `static/`: frontend
- `data/`: prices and nutrition

## Data
- `data/prices.csv`: prices entered by hand from [store] on [date]. Prices are estimates and may be out of date.
- `data/nutrition.csv`: per-100g values from USDA FoodData Central.

## Plan format
[Paste the agreed JSON schema here so the frontend and backend stay in sync.]

## Running the tests
`pytest` runs the validator and catalog tests. These don't need an API key.

## Contributing
- Work on a branch, open a pull request, and get one review before merging.
- Don't commit `.env`, API keys, or competitive or pitch material.

## Roadmap
See the roadmap in the pitch deck. This repo covers the MVP only.
