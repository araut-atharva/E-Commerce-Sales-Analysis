import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

with open('sql/monthly_revenue.sql', 'r') as file:
    sql_query = file.read()

with sqlite3.connect('ecommerce.db') as conn:
    df = pd.read_sql_query(sql_query, conn)

print(df)
year_month = df["year_month"]
monthly_revenue = df['top_month']
plt.plot(year_month,monthly_revenue, marker="o")

plt.title('Monthly Revenue Trend — Dec 2010 to Nov 2011', fontsize=17, fontweight='bold')
plt.xlabel('Date', color='#1E293B', fontsize=12)
plt.ylabel('Monthly Revenue (£)', color='#1E293B', fontsize=12)
plt.grid(axis='both', color='black', linestyle=':')

plt.savefig("monthly_revenue", dpi=300)

plt.show()