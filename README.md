# 🚀 JobMatch AI

Simple Resume Screening Agent using Agentic AI (ReAct Pattern)

---

## 🎯 Features

- Web search using Tavily API
- Fallback search (works without API)
- JD-based scoring (0–100)
- SQLite database (INSERT, SELECT, LIST, TOP, DELETE)
- Streamlit UI

---

## ⚙️ Setup

### 1. Clone repo
git clone <your-repo-link>

### 2. Install dependencies
pip install -r requirements.txt

### 3. (Optional) Add Tavily API key

Create `.env` file:

TAVILY_API_KEY=your_key_here

---



## ▶️ Run

streamlit run app.py

---

## command
Score Rahul for backend role and python developer
Score Priya for backend role
Score Kavya for backend role


## 💡 Note

- If API key is not provided → fallback search is used
- System still works without API

---

## 🔄 Agent Flow (ReAct)

1. web_search → fetch candidate info
2. jd_scorer → score candidate
3. db_tool INSERT → save
4. db_tool SELECT → verify
5. FINAL RESULT → recommendation

---

## 🧪 Example Commands

- Score Rahul Sharma for backend role
- Evaluate Kavya for backend role she knows FastAPI and SQL
- Show all evaluated candidates
- Who are the top 3 candidates
- Delete Rahul Sharma

---

## 🧠 Design Decisions

- Used Tavily API for real-time search
- Added fallback for reliability
- Implemented ReAct reasoning loop
- Used SQLite for persistence