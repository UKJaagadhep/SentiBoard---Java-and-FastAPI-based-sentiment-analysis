from fastapi import FastAPI
from api.api import main_router

app = FastAPI(title="SentiBoard Sentiment Analysis API")
app.include_router(main_router)

@app.get("/")
async def root():
    return {"status": "ok"}