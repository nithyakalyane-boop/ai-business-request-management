from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api.routes import router
from app.database.models import create_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    #Initialize the database during startup
    create_tables()
    print("Database Initialized Succesfully!")

    yield

    print("Application shutting down.")

app = FastAPI(
    title = "AI Business Request Management System",
    description = ("An AI-powered application for processing,summarizing and classifying business requests."
    ),
    version = "1.0.0",
    lifespan = lifespan
)



app.include_router(router)

@app.get("/")
def root():
    return {
        "message": "Welcome to. AI Business Request Management Syatem",
        "docs": "/docs"
    }
