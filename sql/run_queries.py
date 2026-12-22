import sqlite3
import os

project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

database_file = os.path.join(project_folder, "data", "bluestock_mf.db")
query_file = os.path.join(os.path.dirname(__file__), "queries.sql")

conn = sqlite3.connect(database_file)
cursor = conn.cursor()

with open(query_file, "r") as file:
    queries = file.read().split(";")

for i, query in enumerate(queries, 1):

    if query.strip():
        print("\nQUERY", i)
        print("-" * 50)

        cursor.execute(query)
        rows = cursor.fetchall()

        if cursor.description:
            columns = [column[0] for column in cursor.description]
            print(columns)

        for row in rows[:10]:
            print(row)

        print("Total rows:", len(rows))

conn.close()

print("\nALL SQL QUERIES EXECUTED SUCCESSFULLY!")