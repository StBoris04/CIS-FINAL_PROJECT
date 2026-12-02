# app/planner.py
import json
import logging

from app.catalog import load_catalog
from app.llm import ask_for_json
from app.prompts import SYSTEM_PROMPT, build_user_prompt
from app.validator import check_plan

log = logging.getLogger(__name__)
MAX_ATTEMPTS = 3


def make_plan(budget: float, diet: str, protein_target: float) -> dict:
    """Ask the model for a plan, check it, and retry with the errors if it fails."""
    catalog = load_catalog()
    feedback: list[str] | None = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        user_prompt = build_user_prompt(catalog, budget, diet, protein_target, feedback)
        raw = ask_for_json(SYSTEM_PROMPT, user_prompt)

        try:
            plan = json.loads(raw)
        except json.JSONDecodeError:
            feedback = ["Your response was not valid JSON."]
            log.warning("attempt %d: invalid JSON", attempt)
            continue

        errors = check_plan(plan, catalog, budget, protein_target)
        if not errors:
            return {"ok": True, "plan": plan, "attempts": attempt}

        feedback = errors
        log.warning("attempt %d failed: %s", attempt, errors)

    return {"ok": False, "errors": feedback, "attempts": MAX_ATTEMPTS}