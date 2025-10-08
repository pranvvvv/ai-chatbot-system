from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List
import aiosqlite
from datetime import datetime

from app.routes.auth_sqlite import get_current_user
from app.ai.simple_chatbot import AIAssistant
from app.utils.logger import setup_logger

router = APIRouter()
logger = setup_logger(__name__)

class MessageRequest(BaseModel):
    message: str

class MessageResponse(BaseModel):
    response: str
    
class ChatMessage(BaseModel):
    id: int
    message: str
    response: str
    created_at: str

class ChatHistoryResponse(BaseModel):
    messages: List[ChatMessage]

# Initialize AI Assistant
ai_assistant = AIAssistant()

@router.post("/message", response_model=MessageResponse)
async def send_message(
    message_data: MessageRequest,
    current_user = Depends(get_current_user)
):
    """Send a message to AI and get response"""
    try:
        # Generate AI response
        ai_response = await ai_assistant.generate_response(message_data.message)
        
        # Save to database
        async with aiosqlite.connect("app/database/chatbot.db") as db:
            await db.execute(
                "INSERT INTO chat_history (user_id, message, response) VALUES (?, ?, ?)",
                (current_user["id"], message_data.message, ai_response)
            )
            await db.commit()
        
        logger.info(f"Message processed for user: {current_user['email']}")
        
        return MessageResponse(response=ai_response)
        
    except Exception as e:
        logger.error(f"Error processing message: {e}")
        # Return a helpful error message instead of crashing
        return MessageResponse(response="I apologize, but I'm having trouble processing your request right now. Please try again in a moment.")

@router.get("/history", response_model=ChatHistoryResponse)
async def get_chat_history(current_user = Depends(get_current_user)):
    """Get chat history for current user"""
    try:
        async with aiosqlite.connect("app/database/chatbot.db") as db:
            cursor = await db.execute(
                "SELECT id, message, response, created_at FROM chat_history WHERE user_id = ? ORDER BY created_at DESC LIMIT 50",
                (current_user["id"],)
            )
            history = await cursor.fetchall()
            
        messages = [
            ChatMessage(
                id=row[0],
                message=row[1],
                response=row[2],
                created_at=row[3]
            )
            for row in history
        ]
        
        return ChatHistoryResponse(messages=messages)
        
    except Exception as e:
        logger.error(f"Error getting chat history: {e}")
        return ChatHistoryResponse(messages=[])

@router.delete("/history")
async def clear_chat_history(current_user = Depends(get_current_user)):
    """Clear chat history for current user"""
    try:
        async with aiosqlite.connect("app/database/chatbot.db") as db:
            await db.execute(
                "DELETE FROM chat_history WHERE user_id = ?",
                (current_user["id"],)
            )
            await db.commit()
            
        logger.info(f"Chat history cleared for user: {current_user['email']}")
        return {"message": "Chat history cleared successfully"}
        
    except Exception as e:
        logger.error(f"Error clearing chat history: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to clear chat history"
        )