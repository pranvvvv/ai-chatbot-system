from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import bcrypt
from datetime import datetime, timedelta
from typing import Optional
import aiosqlite

from app.core.security import create_access_token, verify_token
from app.database.sqlite_connection import get_database
from app.schemas.user_schema import UserCreate, UserLogin, UserResponse
from app.utils.logger import setup_logger

router = APIRouter()
security = HTTPBearer()
logger = setup_logger(__name__)

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class RegisterResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse
    message: str

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

async def get_user_by_email(email: str):
    """Get user by email from database"""
    async with aiosqlite.connect("app/database/chatbot.db") as db:
        cursor = await db.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = await cursor.fetchone()
        if user:
            return {
                "id": user[0],
                "name": user[1], 
                "email": user[2],
                "password": user[3],
                "created_at": user[4],
                "updated_at": user[5]
            }
        return None

async def create_user(user_data: UserCreate):
    """Create a new user in database"""
    async with aiosqlite.connect("app/database/chatbot.db") as db:
        cursor = await db.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (user_data.name, user_data.email, hash_password(user_data.password))
        )
        await db.commit()
        user_id = cursor.lastrowid
        
        # Get the created user
        cursor = await db.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = await cursor.fetchone()
        return {
            "id": user[0],
            "name": user[1],
            "email": user[2], 
            "password": user[3],
            "created_at": user[4],
            "updated_at": user[5]
        }

@router.post("/register", response_model=RegisterResponse)
async def register(user_data: UserCreate):
    """Register a new user"""
    try:
        # Check if user already exists
        existing_user = await get_user_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create new user
        user = await create_user(user_data)
        
        # Create access token
        access_token = create_access_token(data={"sub": str(user["id"])})
        
        # Return response
        user_response = UserResponse(
            id=str(user["id"]),
            name=user["name"],
            email=user["email"],
            created_at=user["created_at"]
        )
        
        logger.info(f"New user registered: {user['email']}")
        
        return RegisterResponse(
            access_token=access_token,
            token_type="bearer",
            user=user_response,
            message="User registered successfully"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )

@router.post("/login", response_model=LoginResponse)
async def login(user_data: UserLogin):
    """Login user"""
    try:
        # Get user by email
        user = await get_user_by_email(user_data.email)
        if not user or not verify_password(user_data.password, user["password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Create access token
        access_token = create_access_token(data={"sub": str(user["id"])})
        
        # Return response
        user_response = UserResponse(
            id=str(user["id"]),
            name=user["name"],
            email=user["email"],
            created_at=user["created_at"]
        )
        
        logger.info(f"User logged in: {user['email']}")
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer", 
            user=user_response
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed"
        )

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Get current user from JWT token"""
    try:
        payload = verify_token(credentials.credentials)
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials"
            )
        
        async with aiosqlite.connect("app/database/chatbot.db") as db:
            cursor = await db.execute("SELECT * FROM users WHERE id = ?", (int(user_id),))
            user = await cursor.fetchone()
            if user is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="User not found"
                )
            return {
                "id": user[0],
                "name": user[1],
                "email": user[2],
                "created_at": user[4]
            }
            
    except Exception as e:
        logger.error(f"Authentication error: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )

@router.get("/me", response_model=UserResponse)
async def get_me(current_user = Depends(get_current_user)):
    """Get current user profile"""
    return UserResponse(
        id=str(current_user["id"]),
        name=current_user["name"],
        email=current_user["email"], 
        created_at=current_user["created_at"]
    )

@router.post("/refresh")
async def refresh_token(current_user = Depends(get_current_user)):
    """Refresh access token"""
    access_token = create_access_token(data={"sub": str(current_user["id"])})
    return {"access_token": access_token, "token_type": "bearer"}