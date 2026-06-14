from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.routers.preprocess import router
from src.utils.logger import app_logger

app = FastAPI(title="Multilingual Text Preprocessor")

app.include_router(router, prefix="/api")

app.mount("/static", StaticFiles(directory="src/static"), name="static")

@app.get("/")
def serve_gui():
    return FileResponse("src/static/index.html")

app_logger.info("Application started")