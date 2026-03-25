import streamlit as st
import requests

st.set_page_config(page_title="NL2SQL Chatbot", layout="centered")

st.title("🧠 NL2SQL Chatbot")
st.write("Ask questions in plain English and get SQL results!")

# Input
question = st.text_input("Enter your question:")

if st.button("Run Query"):
    if question:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"question": question}
            )

            data = response.json()

            if "error" in data:
                st.error(data["error"])
            else:
                st.subheader("📜 SQL Query")
                st.code(data["sql_query"], language="sql")

                st.subheader("📊 Results")
                import pandas as pd
                df = pd.DataFrame(data["rows"], columns=data["columns"])
                st.dataframe(df)

                st.success(f"Rows returned: {data['row_count']}")

        except Exception as e:
            st.error(f"Connection error: {e}")
    else:
        st.warning("Please enter a question")