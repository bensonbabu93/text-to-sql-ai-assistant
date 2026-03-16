# AI Text-to-SQL Analytics Assistant

This project demonstrates an AI-powered system that converts natural language questions into executable SQL queries and retrieves answers from a relational database.

The application allows users to query structured data without writing SQL, simulating how modern AI analytics tools enable non-technical users to explore databases using natural language.

---

# Project Demo

![Application Demo](screenshots/app_demo.png)

---

# Key Features

• Natural language → SQL query generation using an LLM
• Automatic database schema detection from SQLite
• SQL safety guardrails to block destructive queries
• Real-time SQL execution on a structured dataset
• Interactive Streamlit interface for data exploration

---

# Example Workflow

User Question

```
Which product generated the highest revenue?
```

AI Generated SQL

```
SELECT product_name,
SUM(price * quantity) AS revenue
FROM sales
GROUP BY product_name
ORDER BY revenue DESC
LIMIT 1;
```

Query Result

| product_name | revenue |
| ------------ | ------- |
| Laptop       | 2400    |

---

# Architecture

Natural Language Question
↓
LLM generates SQL query
↓
SQL validation and safety checks
↓
SQLite query execution
↓
Results displayed in Streamlit UI

---

# Tech Stack

Python
SQLite
Pandas
Streamlit
Groq LLM API

---

# Project Structure

```
text-to-sql-ai-assistant
│
├── data
│   └── sales_data.csv
│
├── database
│   ├── init_db.py
│   └── sales.db
│
├── src
│   ├── database.py
│   └── sql_generator.py
│
├── screenshots
│   └── app_demo.png
│
├── streamlit_app.py
├── requirements.txt
├── .env
└── .gitignore
```

---

# Setup Instructions

## 1. Clone the repository

```
git clone https://github.com/bensonbabu93/text-to-sql-ai-assistant.git
cd text-to-sql-ai-assistant
```

---

## 2. Create virtual environment

```
python -m venv venv
```

Activate:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

---

## 3. Install dependencies

```
pip install -r requirements.txt
```

---

## 4. Add API key

Create a `.env` file in the root directory.

```
GROQ_API_KEY=your_api_key_here
```

---

## 5. Initialize the database

```
python database/init_db.py
```

This loads the sample sales dataset into SQLite.

---

## 6. Run the application

```
streamlit run streamlit_app.py
```

The application will open in your browser.

---

# Example Queries

Try asking questions such as:

```
Which product generated the highest revenue?

Total revenue per product

Which category sold the most units?

Average price by category

Show total sales by category
```

---

# Safety Features

To prevent unintended database modifications, the application blocks SQL statements containing:

```
DROP
DELETE
UPDATE
INSERT
ALTER
TRUNCATE
CREATE
```

Only read-only SELECT queries are allowed.

---

# Future Improvements

• Multi-table database support
• Automatic schema summarization for large databases
• Query result visualizations (charts)
• Support for PostgreSQL / MySQL databases

---

# Author

Developed as part of an AI project portfolio demonstrating natural language interfaces for structured data querying.
