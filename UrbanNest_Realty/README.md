# UrbanNest Realty — Synthetic Real Estate Dataset

This repository contains a small Python data-generation project for an internship task.

> **Important data notice:** Every record in this project is generated sample data. It is
> fictional and synthetic—not real people, customers, properties, addresses, or enquiries.
> The city, area names, property records, and demand records are fictional. Coordinates are
> approximate demo points and must not be used for navigation or real-estate decisions.

## Project contents

```text
UrbanNest_Realty/
├── generate_data.py
├── data/
│   ├── listings.csv
│   └── demand_records.csv
└── README.md
```

## Dataset details

### `data/listings.csv`

Contains **400 synthetic property listings** with these columns:

| Column | Description |
|---|---|
| `listing_id` | Unique generated listing ID |
| `area_name` | Fictional area in Northbridge |
| `latitude` | Synthetic latitude |
| `longitude` | Synthetic longitude |
| `price_pkr` | Generated asking price in Pakistani rupees |
| `size` | Property size; unit depends on property type |
| `property_type` | Apartment, House, Plot, or Commercial |

For Apartments, Houses, and Commercial properties, size is generated in square feet.
For Plots, size is generated in square yards.

### `data/demand_records.csv`

Contains **2,000 synthetic demand/enquiry records**:

| Column | Description |
|---|---|
| `enquiry_id` | Unique generated enquiry ID |
| `area` | Fictional area of interest |
| `enquiry_date` | Generated date in ISO format (`YYYY-MM-DD`) |
| `budget_band` | Approximate customer budget category |

## Requirements

- Python 3.9 or later
- No third-party packages are required; the script uses Python's standard library.

## Generate the CSV files

Open a terminal in this project folder and run:

```bash
python generate_data.py
```

The script creates (or overwrites) both CSV files inside the `data/` folder.
A fixed random seed (`42`) makes the output reproducible.

## Possible analysis tasks

- Count listings by area and property type.
- Compare median asking prices across areas.
- Explore property size and price distributions.
- Count enquiries by area, date, and budget band.
- Compare demand patterns with listing supply.

## Reproducibility and responsible use

The data is intended only for learning, testing, dashboards, and demonstrations.
It must not be represented as verified market information or used to contact real people.
