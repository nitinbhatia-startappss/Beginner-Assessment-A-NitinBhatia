import sys
sys.path.append(".")

from sqlalchemy import text
from db import engine

connection = None

try:
    connection = engine.connect()

    # Drop table if exists before creating
    connection.execute(text("DROP TABLE IF EXISTS day_indicator;"))
    connection.commit()

    with open("SQL-Challenge/Problem4/schema4.sql", "r") as file:
        connection.execute(text(file.read()))
    connection.commit()

    with open("SQL-Challenge/Problem4/solution4.sql", "r") as file:
        result = connection.execute(text(file.read()))

    rows = result.fetchall()
    print(f"{'PRODUCT_ID':<12} {'DAY_INDICATOR':<15} {'DATES':<12}")
    print("-" * 40)
    for row in rows:
        print(f"{str(row[0]):<12} {str(row[1]):<15} {str(row[2]):<12}")

except Exception as error:
    print(error)
finally:
    if connection is not None:
        connection.close()