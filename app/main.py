from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title = "AI Business Request Management System",
    description = "An AI-powered application for processing,summarizing and classifying business requests.",
    version = "1.0.0"
)

app.include_router(router)

@app.get("/")
def root():
    return {
        "message": "Welcome to. AI Business Request Management Syatem",
        "docs": "/docs"
    }