import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

with open('sql/top_customers.sql', 'r') as file:
    sql_query = file.read()

with sqlite3.connect('ecommerce.db') as conn:
    df = pd.read_sql_query(sql_query, conn)

customer = df['CustomerID']
spending = df['total_spending']
customerx = customer.astype(str)

plt.barh(customerx,spending)

plt.title('Top 5 Customers by Total Spending', fontsize=17, fontweight='bold')
plt.xlabel('Total Spending (£)', color='#1E293B', fontsize=12)
plt.ylabel('Customer ID', color='#1E293B', fontsize=12)
plt.gca().invert_yaxis()

plt.savefig("top_customers", dpi=300)
plt.show()