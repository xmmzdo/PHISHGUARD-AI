from fastapi import FastAPI
from app.routes.email import router as email_router

app = FastAPI(
    title="PHISHGUARD AI",
    description="AI-Powered Phishing Detection & Threat Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "PHISHGUARD AI Backend is running!",
        "status": "Online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


app.include_router(email_router)