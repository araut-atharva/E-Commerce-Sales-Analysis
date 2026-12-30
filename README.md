# E-Commerce Sales Analysis

Which countries generated the most sales, which products sold the most units, and how much did customers spend per order? I used pandas to clean the UCI Online Retail dataset, SQLite to answer eight business questions, and Matplotlib to plot the results.

## Results

The workbook covers 1 December 2010 through 9 December 2011. Each row represents one invoice line.

| Metric | Result |
| --- | ---: |
| Original invoice lines | 541,909 |
| Lines included in the analysis | 530,104 |
| Gross sales | £10,666,684.54 |
| Distinct invoices | 19,960 |
| Customers with known IDs | 4,338 |
| Average order value | £534.40 |

- **The UK accounted for 84.61% of gross sales**, or £9,025,222.08.
- **November 2011 had the highest gross sales of any complete month** at £1,509,496.33. The monthly comparison excludes December 2011 because the data ends on 9 December. The overall totals include those nine days.
- **Customer coverage.** 135,080 original rows had no customer ID. I kept eligible sales in the overall totals and excluded unidentified buyers from the customer ranking.

![Top five countries by gross sales in pounds](charts/top_countries.png)

## How I calculated the figures

- [Exploration](src/01_explore.py) checks data types, missing values and repeated rows.
- [Cleaning](src/02_clean.py) keeps positive quantities and prices, excludes invoices starting with `C`, and labels missing descriptions `Unknown`.
- [SQL queries 8–15](sql/queries.sql) use line sales calculated as `Quantity × UnitPrice`. Products are ranked by total units sold.

**Why count distinct invoices?** An invoice with three products can appear on three rows. I divided gross sales by distinct invoice numbers so each order counts once.

**Limitations.** The figures measure gross sales before returns. A purchase that was later cancelled can still contribute to the product ranking because the original positive line remains. The cleaning script also retains repeated rows, so any accidental duplicates would affect the totals.

## Run locally

Use a fresh project folder with Python 3 installed. Run the commands from the repository root.

1. Download [Online Retail from UCI](https://archive.ics.uci.edu/dataset/352/online+retail), extract the workbook and place it at `data/raw/Online Retail.xlsx`.
2. Install the packages and create the database.

```bash
python -m pip install pandas openpyxl matplotlib
python src/01_explore.py
python src/02_clean.py
```

The cleaning script creates `ecommerce.db`. It stops if `sales_transactions` already exists. To rebuild, move the existing database to a backup location first.

3. Open `ecommerce.db` in a SQLite client and run [queries.sql](sql/queries.sql) one statement at a time. Query 7 should return 530,104 rows.
4. Run the chart scripts individually.

```bash
python src/visualization/01_top_customers.py
python src/visualization/02_monthly_revenue.py
python src/visualization/03_top_countries.py
python src/visualization/04_top_products.py
```

The [charts folder](charts/) contains the saved figures. The country chart opens in a plot window. Use its save button to export a new copy.

## Dataset

Chen, D. (2015). [Online Retail](https://doi.org/10.24432/C5BW33). UCI Machine Learning Repository. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The filtering and calculations are described above.
