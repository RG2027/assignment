import streamlit as st
import requests
import time

API = "http://localhost:8000"

# PAGE CONFIG
st.set_page_config(
    page_title="Natural Language CRUD",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<h2 style='text-align:center;'>🧠 Natural Language CRUD System</h2>
<p style='text-align:center;color:gray;'>Powered by LangGraph • FastAPI • Streamlit</p>
""", unsafe_allow_html=True)

# -------------------------------------
# SIDEBAR SETTINGS
# -------------------------------------
st.sidebar.header("⚙️ Model Settings")

provider = st.sidebar.selectbox(
    "Select Model Provider",
    ["ollama", "openai"]
)

model_name_default = "deepseek-r1:8b" if provider == "ollama" else "gpt-4o-mini"

model_name = st.sidebar.text_input(
    "Model Name",
    value=model_name_default
)

if st.sidebar.button("Apply Model Config"):
    res = requests.post(f"{API}/config/update", json={
        "model_provider": provider,
        "model_name": model_name
    })
    st.sidebar.success("✔ Model configuration updated")
    st.sidebar.json(res.json())

refresh_rate = st.sidebar.selectbox(
    "Table Refresh Interval",
    [0, 2, 5, 10],
    format_func=lambda x: "Off" if x == 0 else f"{x} seconds"
)

# -------------------------------------
# COMMAND INPUT
# -------------------------------------
st.subheader("💬 Enter a Natural Language Command")

query = st.text_input(
    "Example: Add a person Rohan age 30",
    placeholder="Type here..."
)

if st.button("Run Command", use_container_width=True):
    with st.spinner("Processing..."):
        res = requests.post(f"{API}/query", json={"query": query})
        st.success("✔ Command executed")
        st.json(res.json())

# -------------------------------------
# TABLE DISPLAY
# -------------------------------------
st.subheader("📋 People Table")
table_placeholder = st.empty()

def load_table():
    data = requests.get(f"{API}/table").json()
    table_placeholder.table(data["people"])

load_table()

# Auto-refresh table
if refresh_rate > 0:
    while True:
        time.sleep(refresh_rate)
        load_table()
