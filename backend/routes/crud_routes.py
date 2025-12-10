from fastapi import APIRouter
from pydantic import BaseModel
from workflow import workflow

router = APIRouter()

class QueryInput(BaseModel):
    query: str

@router.post("/query")
async def run_query(body: QueryInput):
    result = await workflow.ainvoke({"query": body.query})
    return result

@router.get("/table")
async def get_table():
    from database import people
    return {"people": people}
