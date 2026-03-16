import sqlite3
import pandas as pd

DB_PATH = "database/sales.db"

FORBIDDEN_KEYWORDS = [
    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "ALTER",
    "TRUNCATE",
    "CREATE"
]

def is_safe_query(query):
    query_upper = query.upper()

    for keyword in FORBIDDEN_KEYWORDS:
        if keyword in query_upper:
            return False

    return True


def run_sql_query(query):

    if not is_safe_query(query):
        return "Query blocked: Only SELECT statements are allowed."

    conn = sqlite3.connect(DB_PATH)

    try:
        df = pd.read_sql_query(query, conn)
    except Exception as e:
        conn.close()
        return f"SQL Error: {str(e)}"

    conn.close()

    return df


def get_schema():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(sales);")

    columns = cursor.fetchall()

    conn.close()

    schema = "Table: sales\nColumns:\n"

    for col in columns:
        schema += f"{col[1]}\n"

    return schema