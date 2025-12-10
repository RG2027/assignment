from langgraph.graph import StateGraph, END
from pydantic import BaseModel
from typing import Literal
from llm_service import run_llm
from database import people
from guardrails import validate_crud_output

class State(BaseModel):
    query: str = ""
    action: Literal["create", "read", "update", "delete", "unknown"] = "unknown"
    payload: dict = {}

# ---- Nodes ----

async def llm_node(state: State):
    raw_output = await run_llm(state.query)
    validated = validate_crud_output(raw_output)

    state.action = validated["action"]
    state.payload = validated["payload"]
    return state


async def crud_node(state: State):
    """
    Supports:
    - create (name, age)
    - read
    - update (by id OR name)
    - delete (by id OR name)
    """
    global people
    action = state.action
    payload = state.payload

    # -----------------------------
    # CREATE
    # -----------------------------
    if action == "create":
        new_id = max(p["id"] for p in people) + 1
        new_person = {"id": new_id, **payload}
        people.append(new_person)
        return {"status": "created", "person": new_person, "people": people}

    # -----------------------------
    # READ
    # -----------------------------
    if action == "read":
        return {"status": "read", "people": people}

    # -----------------------------
    # UPDATE (by id OR name)
    # -----------------------------
    if action == "update":
        pid = payload.get("id")
        pname = payload.get("name")

        for p in people:
            if (pid and p["id"] == pid) or (pname and p["name"].lower() == pname.lower()):
                p.update(payload)
                return {"status": "updated", "person": p, "people": people}

        return {"status": "not_found", "people": people}

    # -----------------------------
    # DELETE (by id OR name)
    # -----------------------------
    if action == "delete":
        pid = payload.get("id")
        pname = payload.get("name")

        before = len(people)

        people[:] = [
            p for p in people
            if not (
                (pid and p["id"] == pid) or 
                (pname and p["name"].lower() == pname.lower())
            )
        ]

        if len(people) < before:
            return {"status": "deleted", "people": people}
        return {"status": "not_found", "people": people}

    # -----------------------------
    # UNKNOWN
    # -----------------------------
    return {"status": "unknown", "people": people}


# ---- Build Graph ----

graph = StateGraph(State)

graph.add_node("llm", llm_node)
graph.add_node("crud", crud_node)

graph.set_entry_point("llm")
graph.add_edge("llm", "crud")
graph.add_edge("crud", END)

workflow = graph.compile()

print(workflow.get_graph().draw_ascii())


