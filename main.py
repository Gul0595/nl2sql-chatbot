from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import os
import re
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

app = FastAPI()

# 🔑 Gemini setup
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")


# 📥 Request schema
class Query(BaseModel):
    question: str


# 🔒 SQL validation
def validate_sql(query: str):
    q = query.lower()

    if not q.strip().startswith("select"):
        return False

    forbidden = ["drop", "delete", "update", "insert", "alter", "exec"]
    for word in forbidden:
        if word in q:
            return False

    return True


# 🚀 Chat endpoint
@app.post("/chat")
def chat(query: Query):
    try:
        # 🧠 Prompt to Gemini
        prompt = f"""
You are an expert SQL generator.

Generate ONLY a valid SQLite SELECT query.
Do NOT explain anything.

Tables:
patients(id, first_name, last_name, city)
doctors(id, name, specialization)
appointments(id, patient_id, doctor_id, appointment_date, status)
treatments(id, appointment_id, cost)
invoices(id, patient_id, total_amount, status)

Question: {query.question}
"""

        response = model.generate_content(prompt)

        # 🧹 Clean response
        raw_output = response.text.strip()

        # Remove markdown if present
        raw_output = raw_output.replace("```sql", "").replace("```", "")

        # Extract SQL using regex
        match = re.search(r"(SELECT .*?;)", raw_output, re.IGNORECASE | re.DOTALL)

        if match:
            sql_query = match.group(1).strip()
        else:
            return {"error": "No valid SQL found"}

        # 🔒 Validate SQL
        if not validate_sql(sql_query):
            return {"error": "Invalid SQL generated"}

        # 🗄️ Execute SQL
        conn = sqlite3.connect("clinic.db")
        cursor = conn.cursor()

        cursor.execute(sql_query)
        rows = cursor.fetchall()

        columns = [desc[0] for desc in cursor.description]

        conn.close()

        return {
            "sql_query": sql_query,
            "columns": columns,
            "rows": rows,
            "row_count": len(rows)
        }

    except Exception as e:
        return {"error": str(e)}


# 🩺 Health check
@app.get("/health")
def health():
    return {"status": "ok"}