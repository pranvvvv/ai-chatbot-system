from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from dotenv import load_dotenv

from app.routes import auth_routes, chat_routes, user_routes
from app.database.connection import connect_to_mongo, close_mongo_connection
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
app.include_router(user_routes.router, prefix="/api/user", tags=["user"])

# Startup and shutdown events
@app.on_event("startup")
async def startup_db_client():
    """Initialize database connection on startup"""
    logger.info("Starting up AI Support Chatbot API...")
    await connect_to_mongo()
    logger.info("Database connection established")

@app.on_event("shutdown")
async def shutdown_db_client():
    """Close database connection on shutdown"""
    logger.info("Shutting down AI Support Chatbot API...")
    await close_mongo_connection()
    logger.info("Database connection closed")

# Health check endpoint
@app.get("/")
async def root():
    return {"message": "AI Support Chatbot API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ai-support-chatbot"}

# Exception handlers
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Global exception handler caught: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=True if os.getenv("ENVIRONMENT") == "development" else False
    )