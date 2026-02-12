from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import notes
import models
import database

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Notes API",
    description="A simple notes management API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(notes.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Notes API. Visit /docs for documentation."}
