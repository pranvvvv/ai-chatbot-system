from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from bson import ObjectId

from app.core.security import get_current_user
from app.database.connection import get_database
from app.schemas.user_schema import UserResponse, UserUpdate
from app.utils.logger import setup_logger

router = APIRouter()
security = HTTPBearer()
logger = setup_logger(__name__)

class ProfileUpdateResponse(BaseModel):
    user: UserResponse
    message: str

@router.get("/profile", response_model=UserResponse)
async def get_user_profile(
    current_user: dict = Depends(get_current_user)
):
    """Get current user's profile"""
    try:
        user_response = UserResponse(
            id=str(current_user["_id"]),
            name=current_user["name"],
            email=current_user["email"],
            created_at=current_user["created_at"]
        )
        
        logger.info(f"Profile retrieved for user: {current_user['email']}")
        
        return user_response
        
    except Exception as e:
        logger.error(f"Error retrieving user profile: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve user profile"
        )

@router.put("/profile", response_model=ProfileUpdateResponse)
async def update_user_profile(
    user_update: UserUpdate,
    current_user: dict = Depends(get_current_user)
):
    """Update current user's profile"""
    try:
        user_id = current_user["_id"]
        db = await get_database()
        
        # Prepare update data
        update_data = {}
        if user_update.name:
            update_data["name"] = user_update.name
        if user_update.email:
            # Check if email is already taken by another user
            existing_user = await db.users.find_one({
                "email": user_update.email,
                "_id": {"$ne": ObjectId(user_id)}
            })
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )
            update_data["email"] = user_update.email
        
        update_data["updated_at"] = datetime.utcnow()
        
        # Update user in database
        result = await db.users.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": update_data}
        )
        
        if result.modified_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Get updated user
        updated_user = await db.users.find_one({"_id": ObjectId(user_id)})
        
        user_response = UserResponse(
            id=str(updated_user["_id"]),
            name=updated_user["name"],
            email=updated_user["email"],
            created_at=updated_user["created_at"]
        )
        
        logger.info(f"Profile updated for user: {updated_user['email']}")
        
        return ProfileUpdateResponse(
            user=user_response,
            message="Profile updated successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating user profile: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update user profile"
        )

@router.delete("/profile")
async def delete_user_account(
    current_user: dict = Depends(get_current_user)
):
    """Delete current user's account"""
    try:
        user_id = current_user["_id"]
        db = await get_database()
        
        # Delete user's chat history
        await db.chat_history.delete_many({"user_id": ObjectId(user_id)})
        
        # Delete user account
        result = await db.users.delete_one({"_id": ObjectId(user_id)})
        
        if result.deleted_count == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        logger.info(f"Account deleted for user: {current_user['email']}")
        
        return {"message": "Account deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting user account: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete user account"
        )