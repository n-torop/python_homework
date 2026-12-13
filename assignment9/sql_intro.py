###Task 1

import sqlite3 

# with  sqlite3.connect("../db/magazines.db") as conn:
#     print("Database created and connected successfully.")

#     cursor=conn.cursor()
#     try:
#         cursor.execute ("""
#         CREATE TABLE IF NOT EXISTS Customers (
#             customer_id INTEGER PRIMARY KEY,
#             name TEXT NOT NULL UNIQUE,
#             age INTEGER,
#             product TEXT
#         )
#         """)
#         print("Table created successfully.")
#     except sqlite3.IntegrityError:
#         print ("IntegrityError occured")
    

# conn.close()

####Task 2

import sqlite3 

# conn=None

# with  sqlite3.connect("../db/magazines.db") as conn:
#     print("Database created and connected successfully.")

#     cursor=conn.cursor()
#     cursor.execute("PRAGMA foreign_keys = 1")
#     try:
#         cursor.execute("""
#     CREATE TABLE IF NOT EXISTS publishers (
#         publisher_id INTEGER PRIMARY KEY,
#         name TEXT UNIQUE NOT NULL
#     )
#     """)
#         cursor.execute ("""
#         CREATE TABLE IF NOT EXISTS magazines (
#             magazine_id INTEGER PRIMARY KEY,
#             name TEXT NOT NULL UNIQUE,
#             publisher_id INTEGER NOT NULL,
            
#             FOREIGN KEY (publisher_id)
#                 REFERENCES publishers(publisher_id)
            
#         )
#         """)
#         cursor.execute("""
#         CREATE TABLE IF NOT EXISTS subscribers (
#             subscriber_id INTEGER PRIMARY KEY,
#             name TEXT NOT NULL, 
#             address TEXT NOT NULL
#         )
#         """)
#         cursor.execute("""
#         CREATE TABLE IF NOT EXISTS subscriptions (
#             subscriber_id INTEGER NOT NULL,
#             magazine_id INTEGER NOT NULL,
#             expiration_date TEXT NOT NULL, 
#             PRIMARY KEY (subscriber_id, magazine_id), 
#             FOREIGN KEY (subscriber_id)
#                 REFERENCES subscribers(subscriber_id),
#             FOREIGN KEY (magazine_id)
#                 REFERENCES magazines(magazine_id)
#         )
#         """)


#         print("Tables created successfully.")
#     except sqlite3.Error as e:
#         print (f"Error occured: {e}")

# conn.close()

####Task 3


# def add_publishers(cursor, publisher_id, name):
#     try: 
#         cursor.execute("INSERT INTO publishers (publisher_id, name) VALUES (?, ?)", (publisher_id, name))
#     except sqlite3.IntegrityError:
#         print(f"{publisher_id} is already in the database.")



# def add_magazines(cursor, magazine_id, name, publisher_id):
#     try: 
#         cursor.execute("INSERT INTO magazines (magazine_id, name, publisher_id) VALUES (?, ?, ?)", (magazine_id, name, publisher_id))
#     except sqlite3.IntegrityError:
#         print(f"{magazine_id} is already in the database.")

# def add_subscribers(cursor, subscriber_id, name, address):
#     try: 
#         cursor.execute("INSERT INTO subscribers (subscriber_id, name, address) VALUES (?, ?, ?)", (subscriber_id, name, address))
#     except sqlite3.IntegrityError:
#         print(f"{subscriber_id} is already in the database.")


# def add_subscriptions(cursor, subscriber_id, magazine_id, expiration_date):
#     try: 
#         cursor.execute("INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?)", (subscriber_id, magazine_id, expiration_date))
#     except sqlite3.IntegrityError:
#         print(f"{subscriber_id, magazine_id} is already in the database.")



# with sqlite3.connect("../db/magazines.db") as conn:
#     conn.execute("PRAGMA foreign_keys = 1") # This turns on the foreign key constraint
#     cursor = conn.cursor()
    

#     add_publishers(cursor, 111,  "Hearst Magazines")
#     add_publishers(cursor, 112,  "Condé Nast")
#     add_publishers(cursor, 113,  "Ziff Davis")
    
#     add_magazines(cursor, 2333, "ELLE", 111)
#     add_magazines(cursor, 2334, "Bon Appétit", 112)
#     add_magazines(cursor, 2335, "Popular Electronics", 113)

#     add_subscribers(cursor, 3400, "Ann Barley", "5430 Second St, Apt 936, Fort Worth, CT, 14598, US")
#     add_subscribers(cursor, 3401, "Pete Davidson", "9298 Hill ST, Apt 22, Chicago, IN, 96700, US")
#     add_subscribers(cursor, 3402, "Brinley Smith", "8262 Jefferson St, APt 414, Austin, PA, 16367, US")

#     add_subscriptions(cursor, 3400, 2333, '2027-12-12')
#     add_subscriptions(cursor, 3401, 2334, '2026-12-05')
#     add_subscriptions(cursor, 3402, 2335, '2027-03-10')

#     conn.commit()

    
#     print("Sample data inserted successfully.")



###Delete tables created for Task 1
db_path="../db/magazines.db"

# tables_to_drop=["Customers", "Students"]

# with sqlite3.connect(db_path) as conn:
#     cursor = conn.cursor()
    
#     for table in tables_to_drop:
#         cursor.execute(f'DROP TABLE IF EXISTS "{table}"')
        
#     conn.commit()

###Task 4
# Write a query to retrieve all information from the subscribers table.
# Write a query to retrieve all magazines sorted by name.
# Write a query to find magazines for a particular publisher, one of the publishers you created. This requires a JOIN.
# Add these queries to your script. For each, print out all the rows returned by the query.
with sqlite3.connect(db_path) as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM subscribers")
    result_subs = cursor.fetchall()
    for row in result_subs:
        print(row)


    cursor.execute("SELECT * FROM magazines ORDER BY name")
    result_mag = cursor.fetchall()
    for row in result_mag:
        print(row)

    cursor.execute("SELECT magazines.name, publishers.name FROM magazines JOIN publishers ON magazines.publisher_id=publishers.publisher_id WHERE publishers.name='Hearst Magazines'")
    result_magazines = cursor.fetchall()
    for row in result_magazines:
        print(row)


