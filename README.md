# Retail Sales & Business Performance Analysis

A data analytics project focused on retail sales,
profitability, customer purchasing behaviour and
business decision-making using synthetic retail data.

## Dashboard

- [View Power BI Dashboard (PDF)](Retail_Sales_Dashboard.pdf)
- [Download Interactive Power BI Report](Retail_Sales_Dashboard.pbix)

## Technologies Used

- Python
- Pandas
- SQL (SQLite)
- Matplotlib
- Microsoft Power BI

## Project Objectives

- Clean and preprocess retail sales data.
- Calculate key business performance indicators.
- Analyze monthly sales and profitability trends.
- Identify top-performing products and categories.
- Explore regional performance and repeat purchases.

## Key Performance Indicators

| Metric | Value |
|---|---:|
| Valid Orders | 498 |
| Total Revenue | INR 13,88,292.50 |
| Gross Profit | INR 4,92,712.50 |
| Gross Profit Margin | 35.49% |
| Average Order Value | INR 2,787.74 |

## Key Findings

- Electronics generated the highest revenue.
- Backpack was the most profitable product.
- June recorded the highest monthly revenue.
- The West region generated the highest regional revenue.
- Higher discounts were associated with lower margins.

## Project Structure

- data/ - Synthetic retail sales dataset
- results/ - Cleaned data and analytical findings
- analysis.py - Data cleaning and analysis
- generate_data.py - Sample data generation
- queries.sql - Business analysis queries
- Retail_Sales_Dashboard.pbix - Interactive report
- Retail_Sales_Dashboard.pdf - Dashboard preview
- requirements.txt - Python dependencies

## How to Run

Install the required libraries:

    pip install -r requirements.txt

Execute the analysis:

    python analysis.py

Open the PBIX file using Power BI Desktop
to explore the interactive dashboard.

## Note

This is an educational project using synthetic data.
The findings do not represent an actual business.
The Python starter code was developed with AI
assistance, and the Power BI dashboard was created
manually.
