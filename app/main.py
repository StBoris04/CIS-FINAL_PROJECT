# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.planner import make_plan

app = FastAPI(title="Budget Meal Planner")


class PlanRequest(BaseModel):
    budget: float = Field(gt=0, description="Weekly budget in USD")
    diet: str = Field(min_length=1, max_length=100)
    protein_target: float = Field(gt=0, le=400, description="Grams of protein per day")


@app.post("/plan")
def create_plan(req: PlanRequest):
    try:
        result = make_plan(req.budget, req.diet, req.protein_target)
    except Exception as exc:
        # Model or network failure: return a clear message instead of a 500.
        raise HTTPException(status_code=503, detail=f"Plan generation failed: {exc}")
    if not result["ok"]:
        raise HTTPException(
            status_code=422,
            detail={"errors": result["errors"], "attempts": result["attempts"]},
        )
    return result


# Mounted last so /plan takes priority over the static files.
app.mount("/", StaticFiles(directory="static", html=True), name="static")