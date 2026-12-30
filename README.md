# Customer Shopping Behavior & Revenue Analytics

An end-to-end **Data Analytics portfolio project** built with Python, SQL, and Streamlit. It explores a retail orders dataset to answer practical business questions about revenue, customers, products, returns, and sales channels.

> **Dataset note:** `data/orders.csv` is a synthetic dataset created for learning and portfolio demonstration. It does not contain real customer or company data.

## Business questions
1. How much net revenue and how many orders were generated?
2. Which product categories and products contribute the most revenue?
3. Which cities and sales channels perform best?
4. What is the return rate, and how does it vary by category?
5. How do monthly sales change over time?
6. Which payment methods are most commonly used?

## Tools
- Python: pandas, NumPy
- Visualization: Plotly
- SQL: SQLite-compatible analysis queries
- Dashboard: Streamlit

## Project structure
```text
customer-shopping-analytics/
├── app.py
├── data/orders.csv
├── reports/charts/              # generated charts
├── sql/analysis_queries.sql
├── src/analysis.py
├── src/generate_report.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended):
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `python -m pip install -r requirements.txt`
5. Launch the dashboard: `streamlit run app.py`

## Run the analysis report
```bash
python src/generate_report.py
```
The script creates PNG charts in `reports/charts/` and a text summary at `reports/summary.txt`.

## SQL practice
Open `sql/analysis_queries.sql` in DB Browser for SQLite, SQLiteStudio, or adapt the queries to MySQL. The queries cover KPIs, category performance, monthly trends, returns, cities, and channels.

## Key definitions
- **Net revenue:** revenue after discount and excluding returned orders.
- **Return rate:** returned orders divided by all orders.
- **Average order value (AOV):** net revenue divided by all orders. This is a simple portfolio KPI; in a production business, the denominator may be completed non-returned orders.
- **Order count:** number of order records.

## Portfolio note
When presenting this project, explain that the data is synthetic, describe the business questions, show 2–3 insights you verified from the dashboard, and discuss one recommendation supported by the analysis. Do not present generated example data as actual company performance.
