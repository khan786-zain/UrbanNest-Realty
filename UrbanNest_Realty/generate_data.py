#!/usr/bin/env python3
"""
Generate reproducible fictional real-estate listings and demand data for UrbanNest Realty.

Usage:
    python generate_data.py

Outputs:
    data/listings.csv       (400 rows)
    data/demand_records.csv (2,000 rows)

All records are synthetic. Coordinates are approximate points within a fictional city;
they do not identify real properties, people, or addresses.
"""

from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
NUM_LISTINGS = 400
NUM_DEMAND_RECORDS = 2000
OUTPUT_DIR = Path(__file__).resolve().parent / "data"

# Fictional city: Northbridge. Coordinates are synthetic and intended only for demos.
AREAS = [
    {"name": "Rivergate", "lat": 34.012, "lon": 71.482, "price_factor": 1.18},
    {"name": "Maple Heights", "lat": 34.026, "lon": 71.501, "price_factor": 1.12},
    {"name": "Old Market", "lat": 34.004, "lon": 71.515, "price_factor": 0.88},
    {"name": "Cedar Park", "lat": 34.039, "lon": 71.474, "price_factor": 1.05},
    {"name": "Westbrook", "lat": 34.018, "lon": 71.453, "price_factor": 0.92},
    {"name": "Sunrise Colony", "lat": 33.993, "lon": 71.491, "price_factor": 0.82},
    {"name": "Lakeview", "lat": 34.045, "lon": 71.522, "price_factor": 1.22},
    {"name": "Pine Residency", "lat": 34.031, "lon": 71.536, "price_factor": 1.10},
    {"name": "Greenfield", "lat": 33.987, "lon": 71.526, "price_factor": 0.90},
    {"name": "Hillcrest", "lat": 34.052, "lon": 71.493, "price_factor": 1.15},
]

PROPERTY_TYPES = ["Apartment", "House", "Plot", "Commercial"]
TYPE_WEIGHTS = [0.38, 0.34, 0.20, 0.08]
SIZE_RANGES = {
    "Apartment": (600, 2200),       # square feet
    "House": (900, 5000),
    "Plot": (90, 1000),             # square yards
    "Commercial": (300, 3500),     # square feet
}
BASE_PRICE_PER_UNIT = {
    "Apartment": 8500,
    "House": 10500,
    "Plot": 32000,
    "Commercial": 14500,
}
BUDGET_BANDS = [
    "Under 5 million",
    "5–10 million",
    "10–20 million",
    "20–40 million",
    "40–70 million",
    "70 million+",
]
BUDGET_WEIGHTS = [0.12, 0.22, 0.27, 0.20, 0.12, 0.07]


def generate_listings(rng: random.Random) -> list[dict]:
    rows = []
    for listing_id in range(1, NUM_LISTINGS + 1):
        area = rng.choice(AREAS)
        property_type = rng.choices(PROPERTY_TYPES, weights=TYPE_WEIGHTS, k=1)[0]
        low, high = SIZE_RANGES[property_type]
        size = int(rng.randrange(low // 10, high // 10 + 1) * 10)

        # Price is in Pakistani rupees (PKR); add modest variation around area/type pricing.
        price = int(
            size
            * BASE_PRICE_PER_UNIT[property_type]
            * area["price_factor"]
            * rng.uniform(0.82, 1.22)
        )
        # Keep generated coordinates clustered around each fictional area center.
        latitude = round(area["lat"] + rng.uniform(-0.0035, 0.0035), 6)
        longitude = round(area["lon"] + rng.uniform(-0.0035, 0.0035), 6)

        rows.append({
            "listing_id": f"UN-{listing_id:04d}",
            "area_name": area["name"],
            "latitude": latitude,
            "longitude": longitude,
            "price_pkr": price,
            "size": size,
            "property_type": property_type,
        })
    return rows


def generate_demand_records(rng: random.Random) -> list[dict]:
    rows = []
    start_date = date(2025, 1, 1)
    date_range_days = 364
    # Areas with more listings receive slightly more enquiries, but every area is represented.
    area_weights = [a["price_factor"] ** 0.7 for a in AREAS]

    for enquiry_id in range(1, NUM_DEMAND_RECORDS + 1):
        area = rng.choices(AREAS, weights=area_weights, k=1)[0]
        enquiry_date = start_date + timedelta(days=rng.randint(0, date_range_days))
        budget_band = rng.choices(BUDGET_BANDS, weights=BUDGET_WEIGHTS, k=1)[0]

        rows.append({
            "enquiry_id": f"DEM-{enquiry_id:05d}",
            "area": area["name"],
            "enquiry_date": enquiry_date.isoformat(),
            "budget_band": budget_band,
        })
    return rows


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        raise ValueError(f"No data generated for {path.name}")
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    rng = random.Random(SEED)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    listings = generate_listings(rng)
    demand_records = generate_demand_records(rng)

    listings_path = OUTPUT_DIR / "listings.csv"
    demand_path = OUTPUT_DIR / "demand_records.csv"
    write_csv(listings_path, listings)
    write_csv(demand_path, demand_records)

    print(f"Created {len(listings):,} listings: {listings_path}")
    print(f"Created {len(demand_records):,} demand records: {demand_path}")
    print("Data is synthetic and generated for demonstration only.")


if __name__ == "__main__":
    main()
