import sqlite3
import pandas as pd
import streamlit as st
from google import genai
from google.genai import types

# --- 1. PAGE CONFIG (Streamlit UI) ---
st.set_page_config(page_title="Agentic AI Data Analyst", page_icon="🤖", layout="wide")
st.title("🤖 Agentic AI SQL & Data Analyst")
st.caption("Ask questions in plain English! Powered by Agentic AI, SQL & Pandas.")

# Load default API key from Streamlit Secrets if available
default_api_key = ""
try:
    default_api_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    default_api_key = ""

# Sidebar for API Key
with st.sidebar:
    api_key = st.text_input(
        "Enter Google Gemini API Key",
        value=default_api_key,
        type="password",
        help="Loaded automatically from Secrets if configured."
    )
    st.markdown("### 💡 Sample Questions to Try:")
    st.info(
        "- Show all students with attendance below 75%\n"
        "- What is the average CGPA by department?\n"
        "- List top 3 students in IT department\n"
        "- How many students are placed in each department?"
    )

# --- 2. SETUP SAMPLE SQL DATABASE ---
def init_db():
    conn = sqlite3.connect("college.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT,
            cgpa REAL,
            attendance INTEGER,
            placed TEXT
        )
    """)
    cursor.execute("SELECT COUNT(*) FROM students")
    if cursor.fetchone()[0] == 0:
        sample_data = [
            (1, "Arun Kumar", "IT", 8.6, 88, "Yes"),
            (2, "Priya Dharshini", "CSE", 9.1, 92, "Yes"),
            (3, "Karthik Raja", "IT", 7.2, 68, "No"),
            (4, "Divya Bharathi", "ECE", 8.0, 74, "No"),
            (5, "Sanjay V", "IT", 8.9, 85, "Yes"),
            (6, "Meena S", "CSE", 7.8, 71, "No"),
            (7, "Vikram R", "ECE", 8.4, 81, "Yes"),
            (8, "Anitha K", "IT", 9.3, 95, "Yes"),
        ]
        cursor.executemany("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)", sample_data)
        conn.commit()
    conn.close()

init_db()

# --- 3. DEFINE AGENT TOOL WITH GUARDRAILS ---
def run_sql_query(query: str) -> str:
    """Executes a read-only SELECT SQL query on the students database and returns results."""
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
    if any(word in query.upper() for word in forbidden):
        return "ERROR: Guardrail triggered! Only SELECT queries are allowed."
    
    try:
        conn = sqlite3.connect("college.db")
        df = pd.read_sql_query(query, conn)
        conn.close()
        st.session_state["last_df"] = df
        st.session_state["last_query"] = query
        return df.to_string(index=False)
    except Exception as e:
        return f"SQL Error: {str(e)}"

# --- 4. RUN THE AI AGENT ---
user_prompt = st.text_input("Ask your database anything:", placeholder="e.g., Show department-wise average CGPA")

if st.button("Ask AI Agent") and user_prompt:
    if not api_key:
        st.warning("Please enter your Gemini API Key in the sidebar!")
    else:
        # Clear previous query results before running new one
        st.session_state.pop("last_df", None)
        st.session_state.pop("last_query", None)

        with st.spinner("AI Agent is thinking & querying SQL..."):
            try:
                client = genai.Client(api_key=api_key)
                
                system_instruction = """
                You are an expert Data Analyst Agent. You have access to a SQLite database table named 'students' 
                with columns: (id, name, department, cgpa, attendance, placed).
                When the user asks a question, generate a valid SQLite SELECT query and call the 'run_sql_query' tool.
                After getting the data, explain the insights clearly in 2-3 sentences.
                """
                
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        tools=[run_sql_query],
                        temperature=0.1,
                    ),
                )
                
                # Display AI Explanation
                st.subheader("🧠 AI Agent Insights")
                st.write(response.text)
                
                # Display Generated SQL
                if "last_query" in st.session_state:
                    with st.expander("🔍 View SQL Query Executed by Agent"):
                        st.code(st.session_state["last_query"], language="sql")
                
                # Display Data Table & Visual Chart
                if "last_df" in st.session_state and not st.session_state["last_df"].empty:
                    df = st.session_state["last_df"]
                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("📋 Data Table")
                        st.dataframe(df, use_container_width=True)
                    with col2:
                        st.subheader("📊 Visual Chart")
                        numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns.tolist()
                        text_cols = df.select_dtypes(include=["object"]).columns.tolist()
                        if numeric_cols and text_cols:
                            st.bar_chart(df.set_index(text_cols[0])[numeric_cols[0]])
                        elif numeric_cols:
                            st.bar_chart(df[numeric_cols[0]])
            except Exception as e:
                st.error(f"Error: {str(e)}")
