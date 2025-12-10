# Natural Language CRUD System

A fully functional Natural Language CRUD System built using **LangGraph**, **FastAPI**, and **Streamlit**, supporting both **OpenAI** and **Ollama** models. This project allows users to perform CRUD operations on an in-memory people table using natural language commands.

---

# 🧱 1. Create Virtual Environment

### **Windows (PowerShell)**

```
python -m venv venv
venv\Scripts\activate
```

### **macOS/Linux**

```
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 2. Install Dependencies

```
pip install -r requirements.txt
```

Dependencies include:

* fastapi
* uvicorn
* langgraph
* langchain-openai
* langchain-ollama
* pydantic
* streamlit
* requests
* python-dotenv

---

# 🔑 3. Configure OpenAI Key (.env)

1. In the **backend** folder, create a file named `.env`:

```
backend/.env
```

2. Add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

3. Backend will automatically load the key when started.

---

# ⚙️ 4. Backend Setup (FastAPI)

Navigate to backend folder:

```
cd backend
```

Run the backend:

```
python main.py
```

This will start the FastAPI server at:

```
http://localhost:8000
```

Available API Endpoints:

* `POST /query` — Process natural language command
* `GET /table` — Fetch the people table
* `POST /config/update` — Update model provider (OpenAI/Ollama)
* `GET /config` — Get current model config

---

# 🖥️ 5. Frontend Setup (Streamlit UI)

Open another terminal and navigate to frontend folder:

```
cd frontend
```

Run the UI:

```
streamlit run app.py
```

This opens the UI at:

```
http://localhost:8501
```

---

# 🎨 6. Frontend Features

### **✔ Model Dropdown**

Choose between:

* OpenAI
* Ollama (local LLM)

### **✔ Model Name Input**

Enter any valid model name:

* `llama3.1`
* `phi3`
* `gpt-4o-mini`
* etc.

### **✔ Adjustable Table Refresh Interval**

Options:

* Off
* 2 seconds
* 5 seconds
* 10 seconds

### ✔ Real-time CRUD Execution

Use natural language like:

* "Add a person Rohan age 30"
* "Delete person with id 1"
* "Update person with id 2 age 35"
* "Show all people"

---

# 🧠 7. How the System Works

1. User enters a natural language command.
2. Streamlit sends it to FastAPI `/query`.
3. LangGraph executes workflow:

   * **LLM Node** converts text → structured JSON
   * **CRUD Node** performs database operation
4. Updated table is returned.
5. UI refreshes table automatically based on selected interval.

---

# 🔧 8. Changing Model Provider

You can switch between OpenAI and Ollama directly from the UI. Backend dynamically reloads the new LLM without restarting the server.

---

# 🚀 9. Running the Entire System

### Step-by-step:

1. Create virtual environment
2. Install dependencies
3. Create `.env` file with OpenAI key
4. Start backend
5. Start frontend
6. Open browser → `localhost:8501`
7. Choose model provider and name
8. Enter natural language commands
9. Watch table auto-refresh and update in real time

---

# 📚 10. Example Commands

```
Add a new person Rahul age 25
Show table
Update person with id 2 age 40
Delete person with id 3
```

---

# ❤️ Credits

Developed using **LangGraph**, **FastAPI**, **Streamlit**, **OpenAI**, and **Ollama**.

This project fulfills the complete assignment requirement with backend, frontend, LangGraph workflow, and
