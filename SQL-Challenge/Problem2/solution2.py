import sys

sys.path.append(".")

from sqlalchemy import text
from db import engine

connection = None

try:
    connection = engine.connect()

    with open("SQL-Challenge/Problem2/schema2.sql","r") as file:
        connection.execute(text(file.read()))
    connection.commit()

    with open("SQL-Challenge/Problem2/solution2.sql","r") as file:
        result = connection.execute(text(file.read()))

    rows = result.fetchall()
    headers = ["EMPLOYEE", "BASIC", "ALLOWANCE", "OTHERS", "GROSS", "INSURANCE", "HEALTH", "HOUSE", "TOTAL_DED", "NET_PAY"]
    print(f"{'EMPLOYEE':<10} {'BASIC':<8} {'ALLOWANCE':<10} {'OTHERS':<8} {'GROSS':<8} {'INSURANCE':<10} {'HEALTH':<8} {'HOUSE':<8} {'TOTAL_DED':<10} {'NET_PAY':<8}")
    print("-" * 90)
    for row in rows:
        print(f"{str(row[0]):<10} {str(row[1]):<8} {str(row[2]):<10} {str(row[3]):<8} {str(row[4]):<8} {str(row[5]):<10} {str(row[6]):<8} {str(row[7]):<8} {str(row[8]):<10} {str(row[9]):<8}")
except Exception as error:
    print(error)
finally:
    if connection is not None:
        connection.close()