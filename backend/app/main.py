from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.routes import customers, analytics, ai

app = FastAPI(
    title="AI Customer Intelligence System",
    description="AI-powered customer intelligence and analytics platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(customers.router, prefix="/api")
app.include_router(analytics.router, prefix="/api")
app.include_router(ai.router, prefix="/api")


@app.get("/")
def health_check():
    return {"status": "ok", "message": "AI Customer Intelligence API"}


@app.get("/health")
def health():
    return {"status": "healthy"}
