from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional
import asyncio

from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class Database:
    client: Optional[AsyncIOMotorClient] = None
    database = None

# Database instance
db = Database()

async def get_database():
    """Get database instance"""
    return db.database

async def connect_to_mongo():
    """Create database connection"""
    try:
        db.client = AsyncIOMotorClient(settings.MONGO_URI)
        db.database = db.client[settings.DATABASE_NAME]
        
        # Test the connection
        await db.client.admin.command('ping')
        logger.info(f"Connected to MongoDB at {settings.MONGO_URI}")
        
        # Create indexes
        await create_indexes()
        
    except Exception as e:
        logger.error(f"Error connecting to MongoDB: {e}")
        raise

async def close_mongo_connection():
    """Close database connection"""
    try:
        if db.client:
            db.client.close()
            logger.info("Disconnected from MongoDB")
    except Exception as e:
        logger.error(f"Error disconnecting from MongoDB: {e}")

async def create_indexes():
    """Create database indexes for better performance"""
    try:
        database = db.database
        
        # Create index on users collection
        await database.users.create_index("email", unique=True)
        await database.users.create_index("created_at")
        
        # Create indexes on chat_history collection
        await database.chat_history.create_index("user_id")
        await database.chat_history.create_index("timestamp")
        await database.chat_history.create_index([("user_id", 1), ("timestamp", -1)])
        
        logger.info("Database indexes created successfully")
        
    except Exception as e:
        logger.error(f"Error creating database indexes: {e}")

# Utility functions for database operations
async def ping_database():
    """Check if database is accessible"""
    try:
        await db.client.admin.command('ping')
        return True
    except Exception as e:
        logger.error(f"Database ping failed: {e}")
        return False

async def get_database_stats():
    """Get database statistics"""
    try:
        database = db.database
        stats = await database.command("dbStats")
        return stats
    except Exception as e:
        logger.error(f"Error getting database stats: {e}")
        return None