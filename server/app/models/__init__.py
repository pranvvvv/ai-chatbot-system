from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from bson import ObjectId

class User(BaseModel):
    """User model for MongoDB"""
    id: Optional[str] = None
    name: str
    email: str
    password: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class ChatMessage(BaseModel):
    """Chat message model for MongoDB"""
    id: Optional[str] = None
    user_id: str
    query: str
    response: str
    timestamp: datetime
    metadata: Optional[dict] = None
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}