import sys
sys.path.append(".")

from sqlalchemy import text
from db import engine

connection = None

try:
    connection = engine.connect()

    with open("SQL-Challenge/Problem1/schema1.sql", "r") as file:
        connection.execute(text(file.read()))
    connection.commit()

    with open("SQL-Challenge/Problem1/solution1.sql", "r") as file:
        result = connection.execute(text(file.read()))

    rows = result.fetchall()
    print(f"{'CAR':<20} {'LENGTH':<10} {'WIDTH':<10} {'HEIGHT':<10}")
    print("-" * 50)
    for row in rows:
        print(f"{str(row[0]):<20} {str(row[1]):<10} {str(row[2]):<10} {str(row[3]):<10}")

except Exception as error:
    print(error)
finally:
    if connection is not None:
        connection.close()