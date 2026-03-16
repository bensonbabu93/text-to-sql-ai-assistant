import requests
import os
from dotenv import load_dotenv
from src.database import get_schema

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL = "llama-3.3-70b-versatile"

SCHEMA = """
Table: sales

Columns:
order_id INTEGER
product_name TEXT
category TEXT
price FLOAT
quantity INTEGER
order_date TEXT
"""

def generate_sql(question):

    prompt = f"""
You are an expert data analyst that writes precise SQLite SQL queries.

Convert the user's question into a valid SQLite SQL query.

Database schema:
{get_schema()}

Guidelines:
- Only generate valid SQLite SELECT queries
- Use aggregation when needed (SUM, AVG, COUNT)
- When ranking results, always use ORDER BY
- When the user asks for "highest", "top", or "best", use:
  ORDER BY ... DESC LIMIT 1
- When calculating revenue use:
  price * quantity
- Always include clear column aliases when using aggregations
- Return ONLY the SQL query
- Do not include explanations
- Do not use markdown

Examples:

Question: Which product generated the highest revenue?
SQL:
SELECT product_name,
SUM(price * quantity) AS revenue
FROM sales
GROUP BY product_name
ORDER BY revenue DESC
LIMIT 1;

Question: Total revenue per product
SQL:
SELECT product_name,
SUM(price * quantity) AS revenue
FROM sales
GROUP BY product_name;

Question:
{question}

SQL:
"""

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    result = response.json()

    sql = result["choices"][0]["message"]["content"]

    return sql.strip()