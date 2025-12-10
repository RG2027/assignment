from fastapi import APIRouter
from pydantic import BaseModel
from config import AppConfig
from llm_service import load_llm

router = APIRouter()

class ConfigUpdate(BaseModel):
    model_provider: str
    model_name: str

@router.post("/config/update")
async def update_config(body: ConfigUpdate):
    AppConfig.MODEL_PROVIDER = body.model_provider
    if body.model_provider == "ollama":
        AppConfig.OLLAMA_MODEL = body.model_name
    else:
        AppConfig.OPENAI_MODEL = body.model_name

    # Reload LLM instance
    from llm_service import llm
    llm = load_llm()

    return {"status": "updated", "provider": body.model_provider, "model": body.model_name}

@router.get("/config")
async def get_cfg():
    return {
        "provider": AppConfig.MODEL_PROVIDER,
        "model": AppConfig.OLLAMA_MODEL if AppConfig.MODEL_PROVIDER=="ollama" else AppConfig.OPENAI_MODEL
    }
