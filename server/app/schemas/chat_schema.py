from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime

class ChatMessage(BaseModel):
    message: str
    
    @validator('message')
    def validate_message(cls, v):
        if not v or not v.strip():
            raise ValueError('Message cannot be empty')
        if len(v.strip()) > 1000:
            raise ValueError('Message too long (max 1000 characters)')
        return v.strip()

class ChatResponse(BaseModel):
    response: str
    message_id: str
    timestamp: datetime

class ChatHistory(BaseModel):
    id: str
    query: str
    response: str
    timestamp: datetime
    
    class Config:
        from_attributes = True

class ChatMessageInDB(BaseModel):
    id: str
    user_id: str
    query: str
    response: str
    timestamp: datetime
    metadata: Optional[dict] = None

class ChatSessionCreate(BaseModel):
    title: Optional[str] = None

class ChatSession(BaseModel):
    id: str
    user_id: str
    title: str
    created_at: datetime
    updated_at: datetime
    message_count: int = 0
    
    class Config:
        from_attributes = True