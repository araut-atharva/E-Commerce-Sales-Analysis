import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

with open('sql/top_products.sql', 'r') as file:
    sql_query = file.read()

with sqlite3.connect('ecommerce.db') as conn:
    df = pd.read_sql_query(sql_query, conn)



product = df['StockCode']
quantity = df['most_sold']
plt.barh(product,quantity, color='#2563EB')


plt.title('Top 5 Best-Selling Products by Units Sold', fontsize=17, fontweight='bold')
plt.xlabel('Units Sold', color='#1E293B', fontsize=12)
plt.ylabel('Stock Code', color='#1E293B', fontsize=12)
plt.gca().invert_yaxis()

plt.savefig('top_products', dpi=300)
plt.show()

