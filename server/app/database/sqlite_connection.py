import sqlite3
import aiosqlite
import asyncio
import os
from datetime import datetime
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

DATABASE_PATH = os.path.join(os.path.dirname(__file__), "chatbot.db")

async def init_database():
    """Initialize SQLite database with tables"""
    try:
        async with aiosqlite.connect(DATABASE_PATH) as db:
            # Create users table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create chat_history table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    message TEXT NOT NULL,
                    response TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            """)
            
            await db.commit()
            logger.info("SQLite database initialized successfully")
            
    except Exception as e:
        logger.error(f"Error initializing database: {e}")
        raise

async def get_database():
    """Get database connection"""
    return await aiosqlite.connect(DATABASE_PATH)

class Database:
    def __init__(self):
        self.db_path = DATABASE_PATH
    
    async def connect(self):
        """Connect to database"""
        await init_database()
        logger.info("Database connection established")
    
    async def disconnect(self):
        """Disconnect from database"""
        logger.info("Database connection closed")

# Global database instance
db = Database()