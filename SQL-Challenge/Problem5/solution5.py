import sys
sys.path.append(".")

from sqlalchemy import text
from db import engine

connection = None

try:
    connection = engine.connect()

    connection.execute(text("DROP TABLE IF EXISTS job_skills;"))
    connection.commit()

    with open("SQL-Challenge/Problem5/schema5.sql", "r") as file:
        connection.execute(text(file.read()))
    connection.commit()

    with open("SQL-Challenge/Problem5/solution5.sql", "r") as file:
        result = connection.execute(text(file.read()))

    rows = result.fetchall()
    print(f"{'ROW_ID':<10} {'JOB_ROLE':<20} {'SKILLS':<20}")
    print("-" * 50)
    for row in rows:
        print(f"{str(row[0]):<10} {str(row[1]):<20} {str(row[2]):<20}")

except Exception as error:
    print(error)
finally:
    if connection is not None:
        connection.close()