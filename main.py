from fastapi import FastAPI
from api.routes import api_router

app = FastAPI(
    title="BI Assistant API",
    description="API для работы с корпоративной базой знаний и SQL-генератором",
    version="1.0.0"
)

app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)