import sys
import sqlite3
import pandas as pd

con = sqlite3.connect('data/retail.db')
for query in open(sys.argv[1]).read().split(';'):
    query = query.strip()
    if not query:
        continue
    if query.upper().startswith('SELECT'):
        print(pd.read_sql(query, con).to_string(index=False), '\n')
    else:
        con.execute(query)
con.commit()
con.close()