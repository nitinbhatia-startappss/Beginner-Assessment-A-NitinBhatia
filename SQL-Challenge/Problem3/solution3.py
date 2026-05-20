import sys
sys.path.append(".")

from sqlalchemy import text
from db import engine

connection = None

try:
    connection = engine.connect()

    with open("SQL-Challenge/Problem3/schema3.sql", "r") as file:
        connection.execute(text(file.read()))
    connection.commit()

    with open("SQL-Challenge/Problem3/solution3.sql", "r") as file:
        queries = file.read().split("---")

    print("── Output 1 (Including First Test) ──")
    print(f"{'TEST_ID':<10} {'MARKS':<10}")
    print("-" * 20)
    rows1 = connection.execute(text(queries[0])).fetchall()
    for row in rows1:
        print(f"{str(row[0]):<10} {str(row[1]):<10}")

    print("\n── Output 2 (Excluding First Test) ──")
    print(f"{'TEST_ID':<10} {'MARKS':<10}")
    print("-" * 20)
    rows2 = connection.execute(text(queries[1])).fetchall()
    for row in rows2:
        print(f"{str(row[0]):<10} {str(row[1]):<10}")

except Exception as error:
    print(error)
finally:
    if connection is not None:
        connection.close()