import streamlit as st
from agent import JobMatchAgent
from db_tool import init_db, db_tool
import pandas as pd

# initialize DB
init_db()

agent = JobMatchAgent()

st.set_page_config(page_title="JobMatch AI", layout="centered")

st.title("🚀 JobMatch AI")
st.write("Simple Resume Screening Agent")

# ---------------- SESSION STATE ----------------
if "command" not in st.session_state:
    st.session_state.command = ""

# ---------------- INPUT ----------------
command = st.text_input("Enter Command", value=st.session_state.command)

if st.button("Run Agent"):

    if command.strip():
        result = agent.run(command)

        st.subheader("Result")
        st.text(result)

        # ✅ Clear input after run
        st.session_state.command = ""

    else:
        st.warning("Please enter a command")

# ---------------- DATABASE ----------------
st.subheader("📊 Database")

# -------- SHOW ALL --------
if st.button("Show All Candidates"):
    data = db_tool("LIST")

    if isinstance(data, list) and len(data) > 0:
        df = pd.DataFrame(data, columns=["Name", "Score", "Created At"])
        df["Name"] = df["Name"].astype(str)
        df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
        df["Created At"] = df["Created At"].astype(str)
        df = df.dropna()
        # ✅ reset index cleanly (no 0,1 column issue)
        df.index = range(1, len(df) + 1)
        st.table(df)

   
    else:
        st.warning("No candidates found")

# -------- TOP CANDIDATES --------
if st.button("Top Candidates"):
    data = db_tool("TOP")

    if data:
        df = pd.DataFrame(data, columns=["Name", "Score"])
        df["Name"] = df["Name"].astype(str)
        df["Score"] = pd.to_numeric(df["Score"], errors="coerce")
        df = df.dropna()
        df.index = range(1, len(df) + 1)
        st.table(df)

    
    else:
        st.warning("No data available")