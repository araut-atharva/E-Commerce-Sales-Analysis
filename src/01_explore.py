import pandas as pd

data = pd.read_excel("data/raw/Online Retail.xlsx")
print(data.head(10))
print(data.tail(10))

print(data.info())
print(data.duplicated().sum())
print(data.isna().sum())

