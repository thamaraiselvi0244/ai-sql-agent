# 🤖 Agentic AI SQL & Data Analyst (`ai-sql-agent`)
🔗 **Live Demo:** https://ai-sql-agent-cxh8msywhe8vwlz7vialdb.streamlit.app/

An Agentic AI web application...

An Agentic AI web application built with **Python**, **Google Gemini API**, **SQLite**, **Pandas**, and **Streamlit** that translates plain-English questions into safe SQL queries, executes them on a relational database, and generates automated insights and interactive charts.

---

## 🧠 How It Works (Architecture Flow)

```text
User Question (Plain English)
       │
       ▼
Gemini AI Agent (Function Calling + Schema Context)
       │
       ▼
SQL Guardrails (Blocks DROP, DELETE, UPDATE, INSERT, ALTER, TRUNCATE)
       │
       ▼
SQLite3 Execution ──► Pandas DataFrame & Interactive Charts
       │
       ▼
AI-Generated Plain-English Business Insights
```

---

## 🚀 Key Features

* **Natural Language to SQL (Function Calling):** Uses Gemini tool-calling to automatically generate valid SQLite `SELECT` queries from everyday English prompts.
* **Built-In SQL Guardrails:** Blocks destructive commands (`DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`, `TRUNCATE`) before execution so the database remains strictly read-only.
* **Automated Data Insights:** Summarizes query results into clear, actionable takeaways using generative AI.
* **Interactive Tables & Visuals:** Displays structured results via Pandas DataFrames alongside automatic bar charts for aggregated data.
* **Transparent Execution:** Includes an expandable SQL viewer so users and recruiters can inspect the exact query written by the AI agent.

---

## 🛠️ Tech Stack

* **AI & Agent Orchestration:** Google GenAI SDK (`google-genai`), Function Calling
* **Backend & Database:** Python, SQLite3
* **Data Processing & Visualization:** Pandas, Streamlit
* **Deployment:** Streamlit Community Cloud

---

## 💬 Sample Prompts to Try

* *"Show all students with attendance below 75%"*
* *"What is the average CGPA by department?"*
* *"List the top 3 students in the IT department"*
* *"How many students are placed in each department?"*

---

## ⚙️ Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/thamaraiselvi0244/ai-sql-agent.git
   cd ai-sql-agent
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```
   *(Enter your Google Gemini API key in the sidebar when prompted.)*
