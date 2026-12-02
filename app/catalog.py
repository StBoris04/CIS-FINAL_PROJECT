# app/catalog.py
import csv
import logging
from dataclasses import dataclass
from pathlib import Path

log = logging.getLogger(__name__)
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "prices.csv"


@dataclass(frozen=True)
class Item:
    name: str
    price_per_100g: float
    kcal_per_100g: float
    protein_per_100g: float
    date_checked: str


def load_catalog(path: Path = DATA_FILE) -> dict[str, Item]:
    """Return {item name: Item}. Rows with missing or invalid values are skipped."""
    catalog: dict[str, Item] = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            name = (row.get("item") or "").strip()
            try:
                price = float(row["price_usd"])
                size = float(row["package_size_g"])
                kcal = float(row["calories_per_100g"])
                protein = float(row["protein_g_per_100g"])
            except (KeyError, ValueError):
                log.warning("Skipping %s: missing or invalid values", name or "<blank row>")
                continue
            if not name or size <= 0:
                log.warning("Skipping %s: bad name or package size", name or "<blank row>")
                continue
            catalog[name] = Item(
                name=name,
                price_per_100g=price / size * 100,  # normalize to per 100g
                kcal_per_100g=kcal,
                protein_per_100g=protein,
                date_checked=row.get("date_checked", ""),
            )
    return catalog