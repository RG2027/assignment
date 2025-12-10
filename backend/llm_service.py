import json
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import JsonOutputParser
from config import AppConfig

parser = JsonOutputParser()

SYSTEM_PROMPT = """
You are a Natural Language → CRUD interpreter. 
Your output must ALWAYS be a JSON object:

{
  "action": "create/read/update/delete",
  "payload": {}
}

If you cannot understand the request:
{"action":"unknown","payload":{}}

----------------------------------------------------
TABLE DETAILS
Table: people
Columns: id, name, age

Current People:
[
  {"id":1,"name":"Rahul","age":25},
  {"id":2,"name":"Sneha","age":30},
  {"id":3,"name":"Amit","age":28}
]

----------------------------------------------------
RULES

1) CREATE
   - Include: name, age
   - Do NOT include id
   - Example:
     "Add John age 40" →
     {"action":"create","payload":{"name":"John","age":40}}

2) READ
   - Used for: show, list, display, fetch, get
   - payload = {}

3) UPDATE
   Allowed ways to identify a person:
   - By id
   - By name (case insensitive)

   Examples:
   "Update age of Amit to 29" →
     {"action":"update","payload":{"name":"Amit","age":29}}

   "Change name of person id 3 to Aman" →
     {"action":"update","payload":{"id":3,"name":"Aman"}}

4) DELETE
   You may delete by:
   - id
   - name

   Examples:
   "Remove Rahul" →
     {"action":"delete","payload":{"name":"Rahul"}}

   "Delete person with id 2" →
     {"action":"delete","payload":{"id":2}}

----------------------------------------------------
NOTES
- Never guess an id.
- Never invent new fields.
- Use only id, name, age.
- Return ONLY JSON (no explanation).

----------------------------------------------------

Now convert the user's message into JSON.
"""


def load_llm():
    if AppConfig.MODEL_PROVIDER == "ollama":
        return ChatOllama(model=AppConfig.OLLAMA_MODEL, temperature=0)
    return ChatOpenAI(
        model=AppConfig.OPENAI_MODEL,
        api_key=AppConfig.OPENAI_API_KEY,
        temperature=0
    )

llm = load_llm()

async def run_llm(query: str):
    try:
        response = await llm.ainvoke([
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ])
        return parser.parse(response.content)
    except:
        return {"action": "unknown", "payload": {}}
