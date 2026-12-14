import sqlite3 
import pandas as pd


db_path="../db/lesson.db"

with sqlite3.connect(db_path) as conn:
    sql_statement = """SELECT l.line_item_id, l.quantity, l.product_id, p.product_name, p.price FROM products AS p JOIN line_items AS l ON l.product_id = p.product_id"""
    df = pd.read_sql_query(sql_statement, conn)
    print(df)

print(df.head(5))

df["total"]=df['quantity'] * df['price']
print(df.head(5))


result = df.groupby('product_id', as_index=False).agg(
    line_item_count=('line_item_id', "count"),
    total_sum=('total', 'sum'),
    product_name=('product_name', 'first'),
)
print(result.head(5))
result=result.sort_values("product_name")
print (result.head(5))

result.to_csv("order_summary.csv", index=False)




conn.close()