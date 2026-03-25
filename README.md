# 🧠 AI-Powered NL2SQL Chatbot

## 🚀 Overview

This project is an end-to-end **Natural Language to SQL (NL2SQL)** system that allows users to query a relational database using plain English.

The system converts user queries into SQL using **Google Gemini (LLM)**, validates them, executes them on a **SQLite database**, and returns structured results via a **FastAPI backend** and an optional **Streamlit UI**.

---

## 🎯 Key Features

- 🔤 Natural Language → SQL conversion
- 🗄️ SQLite database execution
- ⚡ FastAPI backend (REST API)
- 🧠 Gemini LLM integration
- 🔒 SQL safety validation (SELECT-only)
- 📊 Structured JSON responses
- 🖥️ Optional Streamlit UI for live demo

---

## 🧱 Architecture


User Input (Natural Language)
↓
Streamlit UI (optional)
↓
FastAPI Backend (/chat)
↓
Gemini LLM (SQL Generation)
↓
SQL Validation Layer
↓
SQLite Database Execution
↓
Results Returned (JSON/Table)


---

## 🧠 Tech Stack

| Component | Technology |
|----------|----------|
| Backend | FastAPI |
| LLM | Google Gemini (gemini-2.5-flash) |
| Database | SQLite |
| UI (Optional) | Streamlit |
| Language | Python 3.10+ |

---

## 📂 Project Structure


project/
│
├── main.py # FastAPI backend
├── setup_database.py # Database creation script
├── app.py # Streamlit UI (optional)
├── requirements.txt # Dependencies
├── README.md # Documentation
├── RESULTS.md # Evaluation results
├── clinic.db # SQLite database


---

## ⚙️ Setup Instructions

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
2️⃣ Create Database
python setup_database.py
3️⃣ Add API Key

Create a .env file:

GOOGLE_API_KEY=your_api_key_here
4️⃣ Run FastAPI Server
uvicorn main:app --reload
5️⃣ Open API Docs
http://127.0.0.1:8000/docs
📡 API Usage
🔹 POST /chat
Request:
{
  "question": "How many patients do we have?"
}
Response:
{
  "sql_query": "SELECT COUNT(id) FROM patients;",
  "columns": ["COUNT(id)"],
  "rows": [[200]],
  "row_count": 1
}
🖥️ Streamlit UI (Optional)

Run UI:

streamlit run app.py

Open:

http://localhost:8501
🔒 SQL Safety

The system enforces strict validation:

✅ Only SELECT queries allowed
❌ Blocks DROP, DELETE, UPDATE, etc.
❌ Prevents unsafe execution
📊 Example Queries
"How many patients do we have?"
"Show appointments for last month"
"Top 5 patients by spending"
"Which city has the most patients?"
⚠️ Design Decision

Due to version inconsistencies in Vanna 2.0 APIs, the system uses a stable fallback architecture:

Gemini handles SQL generation
SQLite handles execution directly

This ensures:

Reliability
Better control over outputs
No runtime tool failures
📌 Limitations
Complex JOIN queries may require improved prompting
No query caching
No authentication layer
Charts not implemented (optional enhancement)
🚀 Future Improvements
📊 Add Plotly visualizations
⚡ Implement caching for repeated queries
🔐 Add authentication & rate limiting
🧠 Improve prompt engineering for complex queries
🧪 Evaluation Summary
Total Questions Tested: 20
Correct: ~14
Accuracy: ~70%

See RESULTS.md for detailed breakdown.

💡 Key Insight

The project demonstrates how LLMs can be integrated into backend systems to enable intelligent querying over structured data.