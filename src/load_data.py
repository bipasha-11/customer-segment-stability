import pandas as pd
import sqlite3

path = 'data/raw/online_retail_II.xlsx'   # use the actual file name
sheets = pd.read_excel(path, sheet_name=None, dtype={'Invoice': str, 'StockCode': str})
raw = pd.concat(sheets.values(), ignore_index=True)

raw = raw.rename(columns={'Customer ID': 'CustomerID'})
raw['CustomerID'] = raw['CustomerID'].astype('Int64')
raw['InvoiceDate'] = pd.to_datetime(raw['InvoiceDate']).dt.strftime('%Y-%m-%d %H:%M:%S')

con = sqlite3.connect('data/retail.db')
raw.to_sql('raw_transactions', con, if_exists='replace', index=False)
print(len(raw), 'rows loaded')   # expect 1,067,371
con.close()