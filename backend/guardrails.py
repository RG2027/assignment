from pydantic import BaseModel, Field, ValidationError
from typing import Literal, Optional

ALLOWED_ACTIONS = {"create", "read", "update", "delete", "unknown"}

class CrudPayload(BaseModel):
    id: Optional[int] = None
    name: Optional[str] = None
    age: Optional[int] = None

    class Config:
        extra = "forbid" 
        
class CrudResponse(BaseModel):
    action: Literal["create", "read", "update", "delete", "unknown"]
    payload: CrudPayload


def validate_crud_output(raw: dict) -> dict:
    """
    Strict validation layer ensuring LLM output is correct.
    Prevents malformed JSON or invalid CRUD commands.
    """

    if "action" not in raw:
        return {"action": "unknown", "payload": {}}

    if raw["action"] not in ALLOWED_ACTIONS:
        raw["action"] = "unknown"

    try:
        validated = CrudResponse(**raw)
    except ValidationError:
        return {"action": "unknown", "payload": {}}

    payload = validated.payload.dict(exclude_none=True)

    if "name" in payload and isinstance(payload["name"], str):
        payload["name"] = payload["name"].strip().title()

    if validated.action == "create":
        if "name" not in payload or "age" not in payload:
            return {"action": "unknown", "payload": {}}

    if validated.action in ("update", "delete"):
        if ("id" not in payload) and ("name" not in payload):
            return {"action": "unknown", "payload": {}}

    if validated.action == "read":
        payload = {}

    return {"action": validated.action, "payload": payload}
