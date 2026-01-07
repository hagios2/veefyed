from fastapi import FastAPI
from app.routers import upload, analyze
from app.utils.logger import logger

app = FastAPI(title="Image Analysis Backend")

app.include_router(upload.router)
app.include_router(analyze.router)

@app.on_event("startup")
async def startup_event():
    logger.info("Application starting up...")

@app.get("/")
async def health_check():
    return {"status": "ok", "message": "Service is running"}
