# ##Task 1

import sqlite3

db_path="../db/lesson.db"

# with sqlite3.connect(db_path) as conn:
#     cursor=conn.cursor()
#     cursor.execute("""
#     SELECT orders.order_id,
#            SUM(line_items.quantity * products.price) AS total_price
#     FROM orders
#     JOIN line_items
#         ON orders.order_id = line_items.order_id
#     JOIN products
#         ON line_items.product_id = products.product_id
#     GROUP BY orders.order_id
#     ORDER BY orders.order_id
#     LIMIT 5;
# """)

#     results=cursor.fetchall()
#     for row in results:
#         print (row)

# ###Task 2
# with sqlite3.connect(db_path) as conn:
#     cursor=conn.cursor()
#     cursor.execute("""
#     SELECT customers.customer_name,
#     AVG(order_totals.total_price) AS average_total_price
#     FROM customers
#     LEFT JOIN(
#         SELECT orders.customer_id AS customer_id_b, orders.order_id,
#             SUM(line_items.quantity * products.price) AS total_price
#         FROM orders
#         JOIN line_items
#             ON orders.order_id = line_items.order_id
                    
#         JOIN products
#             ON line_items.product_id = products.product_id
#         GROUP BY orders.order_id
#     ) AS order_totals
#     ON customers.customer_id = order_totals.customer_id_b
#     GROUP BY customers.customer_id;
# """)

#     results=cursor.fetchall()
#     for row in results:
#         print (row)

# ####Task 3
# quantity=10

# with sqlite3.connect(db_path) as conn:
#     conn.execute("PRAGMA foreign_keys = 1")

#     cursor=conn.cursor()
#     cursor.execute("""
#         SELECT customer_id
#         FROM customers
#         WHERE customer_name=?""", ("Perez and Sons",))
#     customer_id = cursor.fetchone()[0]

#     cursor.execute("""
#         SELECT employee_id
#         FROM employees
#         WHERE first_name=? AND last_name=?""",( "Miranda", "Harris"))
#     employee_id = cursor.fetchone()[0]          

#     cursor.execute("""
#         SELECT product_id
#         FROM products
#         ORDER BY price ASC
#         LIMIT 5""")
#     products = cursor.fetchall()

#     # print (customer_id, employee_id, products)
#     cursor.execute("""
#         INSERT INTO orders (customer_id, employee_id)
#         VALUES (?, ?)
#         RETURNING order_id""", (customer_id, employee_id))

#     order_id = cursor.fetchone()[0] 

#     for product in products:
#         product_id=product[0]
#         cursor.execute("""
#             INSERT INTO line_items (order_id, product_id, quantity)
#             VALUES (?, ?, ?)""", (order_id, product_id, quantity))
#     cursor.execute("""
#         SELECT
#             line_items.line_item_id,
#             line_items.quantity,
#             products.product_name
#         FROM line_items
#         JOIN products
#             ON line_items.product_id = products.product_id
#         WHERE line_items.order_id = ?
# """, (order_id,))

# results = cursor.fetchall()

# for row in results:
#     print(row)                 


# product_id, product_name, price

    # SELECT 
    # FROM 
    # ORDER BY price DESC
    # LIMIT 5;               
    # JOIN line_items
    #     ON orders.order_id = line_items.order_id
    # JOIN products
    #     ON line_items.product_id = products.product_id
    # GROUP BY orders.order_id
    # ORDER BY orders.order_id
    # LIMIT 5;
# """)
    
#     results=cursor.fetchall()
#     for row in results:
#         print (row)


####Task 4
with sqlite3.connect(db_path) as conn:
    conn.execute("PRAGMA foreign_keys = 1")

    cursor=conn.cursor()
    cursor.execute("""
        SELECT employees.employee_id, employees.first_name, employees.last_name, COUNT(orders.order_id) AS order_count
        FROM employees
        JOIN orders
        ON employees.employee_id=orders.employee_id
        GROUP BY employees.employee_id
        HAVING order_count>5""")
 
    results=cursor.fetchall()
    for row in results:
           print (row)




    # Find all employees associated with more than 5 orders.  You want the first_name, the last_name, employee_id, and the count of orders.  You need to do a JOIN on the employees and orders tables, and then use GROUP BY, COUNT, and HAVING.


    cursor.execute("""
        SELECT employee_id
        FROM employees
        WHERE first_name=? AND last_name=?""",( "Miranda", "Harris"))
    employee_id = cursor.fetchone()[0]          
