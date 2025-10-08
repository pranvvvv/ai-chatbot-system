from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

from app.core.security import verify_token, get_current_user
from app.database.connection import get_database
from app.ai.chain import get_ai_response
from app.schemas.chat_schema import ChatMessage, ChatResponse, ChatHistory
from app.utils.logger import setup_logger

router = APIRouter()
security = HTTPBearer()
logger = setup_logger(__name__)

class MessageRequest(BaseModel):
    message: str

class MessageResponse(BaseModel):
    response: str
    message_id: str
    timestamp: datetime

@router.post("/message", response_model=MessageResponse)
async def send_message(
    request: MessageRequest,
    current_user: dict = Depends(get_current_user)
):
    """Send a message to AI and get response"""
    try:
        user_id = current_user["_id"]
        
        # Get AI response
        ai_response = await get_ai_response(request.message)
        
        # Save chat to database
        db = await get_database()
        chat_document = {
            "user_id": ObjectId(user_id),
            "query": request.message,
            "response": ai_response,
            "timestamp": datetime.utcnow()
        }
        
        result = await db.chat_history.insert_one(chat_document)
        
        logger.info(f"Chat message processed for user: {user_id}")
        
        return MessageResponse(
            response=ai_response,
            message_id=str(result.inserted_id),
            timestamp=chat_document["timestamp"]
        )
        
    except Exception as e:
        logger.error(f"Error processing chat message: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process message"
        )

@router.get("/history", response_model=List[ChatHistory])
async def get_chat_history(
    limit: int = 50,
    current_user: dict = Depends(get_current_user)
):
    """Get user's chat history"""
    try:
        user_id = current_user["_id"]
        db = await get_database()
        
        cursor = db.chat_history.find(
            {"user_id": ObjectId(user_id)}
        ).sort("timestamp", -1).limit(limit)
        
        chat_history = []
        async for chat in cursor:
            chat_history.append(ChatHistory(
                id=str(chat["_id"]),
                query=chat["query"],
                response=chat["response"],
                timestamp=chat["timestamp"]
            ))
        
        logger.info(f"Retrieved {len(chat_history)} chat messages for user: {user_id}")
        
        return chat_history
        
    except Exception as e:
        logger.error(f"Error retrieving chat history: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve chat history"
        )

@router.delete("/history/{message_id}")
async def delete_chat_message(
    message_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete a specific chat message"""
    try:
        user_id = current_user["_id"]
        db = await get_database()
        
        result = await db.chat_history.delete_one({
            "_id": ObjectId(message_id),
            "user_id": ObjectId(user_id)
        })
        
        if result.deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Chat message not found"
            )
        
        logger.info(f"Chat message deleted: {message_id} for user: {user_id}")
        
        return {"message": "Chat message deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting chat message: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete chat message"
        )

@router.delete("/history")
async def clear_chat_history(
    current_user: dict = Depends(get_current_user)
):
    """Clear all chat history for the user"""
    try:
        user_id = current_user["_id"]
        db = await get_database()
        
        result = await db.chat_history.delete_many({
            "user_id": ObjectId(user_id)
        })
        
        logger.info(f"Cleared {result.deleted_count} chat messages for user: {user_id}")
        
        return {"message": f"Cleared {result.deleted_count} chat messages"}
        
    except Exception as e:
        logger.error(f"Error clearing chat history: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to clear chat history"
        )