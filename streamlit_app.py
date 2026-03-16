import streamlit as st
from src.sql_generator import generate_sql
from src.database import run_sql_query, get_schema

st.set_page_config(page_title="AI Text-to-SQL Assistant", layout="wide")

st.title("AI Text-to-SQL Assistant")
st.write("Ask natural language questions about the sales database.")

# Show schema first
st.subheader("Database Schema")
schema = get_schema()
st.code(schema)

st.divider()

# Question input
question = st.text_input("Enter your question")

if st.button("Generate Answer"):

    if question:

        sql_query = generate_sql(question)

        st.subheader("Generated SQL")
        st.code(sql_query, language="sql")

        results = run_sql_query(sql_query)

        st.subheader("Query Results")
        st.dataframe(results)