import pandas as pd

data = pd.read_excel("data/raw/Online Retail.xlsx")

data['Description'] = data['Description'].fillna('Unknown')

data['Revenue'] = data['Quantity'] * data['UnitPrice']

data['CustomerID'] = data['CustomerID'].astype('Int64')
data['InvoiceNo'] = data['InvoiceNo'].astype(str)



data_sales = data.query("Quantity > 0 and UnitPrice > 0 and not InvoiceNo.str.startswith('C')")



data_sales.to_sql


#SQL QUERIES

import sqlite3
import pandas as pd


connection = sqlite3.connect("ecommerce.db")

data_sales.to_sql(name='sales_transactions', con=connection, index=False)

connection.close()