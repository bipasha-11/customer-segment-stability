import sqlite3
from pathlib import Path
import pandas as pd

COLS = ['Recency', 'Frequency', 'Monetary']

def load_clean(db_path='data/retail.db'):
    con = sqlite3.connect(db_path)
    tx = pd.read_sql('SELECT * FROM clean_transactions', con, parse_dates=['InvoiceDate'])
    con.close()
    return tx

def build_rfm(tx, ref_date):
    g = tx.groupby('CustomerID')
    return pd.DataFrame({
        'Recency': (pd.Timestamp(ref_date) - g['InvoiceDate'].max().dt.normalize()).dt.days,
        'Frequency': g['Invoice'].nunique(),
        'Monetary': g['LineTotal'].sum(),
    })

if __name__ == '__main__':
    tx = load_clean()
    y1 = build_rfm(tx[tx['Period'] == 'Y1'], '2010-12-01')
    y2 = build_rfm(tx[tx['Period'] == 'Y2'], '2011-12-01')
    Path('results').mkdir(exist_ok=True)
    y1.to_csv('results/rfm_y1.csv')
    y2.to_csv('results/rfm_y2.csv')
    print(len(y1), 'customers in year 1,', len(y2), 'in year 2')
