from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from datetime import datetime
from dotenv import load_dotenv

from app.routes import auth_sqlite as auth_routes, chat_sqlite as chat_routes
from app.database.sqlite_connection import db
from app.utils.logger import setup_logger

# Load environment variables
load_dotenv()

# Setup logger
logger = setup_logger(__name__)

# Create FastAPI instance
app = FastAPI(
    title="AI Support Chatbot API",
    description="Backend API for AI-powered support chatbot",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_routes.router, prefix="/api/auth", tags=["authentication"])
app.include_router(chat_routes.router, prefix="/api/chat", tags=["chat"])

# Startup and shutdown events
@app.on_event("startup")
async def startup_db_client():
    """Initialize database connection on startup"""
    logger.info("Starting up AI Support Chatbot API...")
    await db.connect()
    logger.info("Database connection established")

@app.on_event("shutdown")
async def shutdown_db_client():
    """Close database connection on shutdown"""
    logger.info("Shutting down AI Support Chatbot API...")
    await db.disconnect()

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "AI Support Chatbot API is running!"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "API is working properly"}

@app.get("/test")
async def test_endpoint():
    """Test endpoint for debugging"""
    return {
        "message": "Backend API is working!",
        "timestamp": datetime.now().isoformat(),
        "database": "SQLite connected",
        "cors": "enabled for localhost:3000"
    }

if __name__ == "__main__":
    uvicorn.run(
        "app.main_sqlite:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )