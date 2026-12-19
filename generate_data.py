"""Generate reproducible synthetic retail orders (not real customer data)."""
from pathlib import Path
import random
from datetime import date, timedelta
import pandas as pd

ROOT = Path(__file__).resolve().parent
rng = random.Random(42)
products = [
    ("Headphones", "Electronics", 1600, 1050),
    ("Keyboard", "Electronics", 1100, 760),
    ("Desk Lamp", "Home", 950, 470),
    ("Storage Box", "Home", 650, 300),
    ("T-shirt", "Fashion", 800, 400),
    ("Backpack", "Fashion", 1300, 720),
]
rows = []
for i in range(500):
    product, category, price, cost = rng.choice(products)
    rows.append({
        "order_id": f"O{i+1:04d}",
        "date": (date(2026, 1, 1) + timedelta(days=rng.randrange(334))).isoformat(),
        "customer_id": f"C{rng.randint(1, 180):03d}",
        "region": rng.choice(["North", "South", "East", "West"]),
        "product": product, "category": category,
        "quantity": rng.randint(1, 5),
        "unit_price": price, "unit_cost": cost,
        "discount": rng.choice([0, 0.05, 0.10, 0.15, 0.25]),
    })
# Simulate data quality problems for demonstration.
rows += [rows[0].copy(), rows[1].copy()]
rows[10]["region"] = None
rows[20]["quantity"] = 0
pd.DataFrame(rows).to_csv(ROOT / "data" / "sales.csv", index=False)
