# Retail Sales & Business Performance Analysis

A beginner-friendly data analytics case study using Python, Pandas, SQLite SQL and Matplotlib. It explores sales, profitability, product and regional performance, repeat purchases and discounts using **synthetic retail data**. No real customer information is included.

![Retail performance dashboard](results/dashboard.png)

## Business questions
- How much revenue and gross profit did the sample business generate?
- Which categories, products and regions perform best?
- How do monthly sales and margins vary?
- What share of customers purchase repeatedly?
- How does gross margin vary with discount levels?

## Run locally
Requires Python 3.10+.
```bash
python -m pip install -r requirements.txt
python analysis.py
```
The sample CSV is included. To regenerate it reproducibly, run `python generate_data.py` first.

## Files
- `data/sales.csv` — 502 synthetic rows with intentional data quality issues.
- `generate_data.py` — reproducible sample generator.
- `analysis.py` — cleaning, KPI calculations, SQL execution and visualization.
- `queries.sql` — seven business analysis queries.
- `results/` — cleaned data, query summaries, SQLite database, dashboard and findings.

## Methods
Remove exact duplicates, reject incomplete and invalid rows, calculate net sales revenue and gross profit, aggregate with SQL, and visualize findings using Matplotlib. Each order contains one product.
- Revenue = quantity × unit price × (1 − discount)
- Gross profit = revenue − quantity × unit cost
- Gross margin = gross profit / revenue × 100
- Repeat customer rate = customers with multiple orders / unique customers × 100

The full findings and recommendations are in [results/findings.md](results/findings.md).

## Limitations
The data is generated for educational purposes. Results do not describe a real business. Costs exclude overhead, tax, delivery and returns. Discount comparisons are descriptive and do not establish causation.

## Development note
This starter project was generated with AI assistance; review, run and adapt the analysis before presenting it as your own portfolio work.
