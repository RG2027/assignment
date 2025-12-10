from fastapi import FastAPI
from routes.crud_routes import router as crud_router
from routes.config_routes import router as config_router

app = FastAPI(title="Natural Language CRUD API (Async)")

app.include_router(crud_router)
app.include_router(config_router)


import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
