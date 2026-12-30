import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

with open('sql/top_countries.sql', 'r') as file:
    sql_query = file.read()

with sqlite3.connect('ecommerce.db') as conn:
    df = pd.read_sql_query(sql_query, conn)

country = df['Country']
total_revenue = df['total_revenue']

plt.bar(country,total_revenue, color='#0F766E')

plt.title('Top 5 Countries by Gross Revenue', fontsize=18, fontweight='bold')
plt.xlabel('Country', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue', fontsize=12, fontweight='bold')

plt.show()