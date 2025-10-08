from typing import Any, Dict, List, Optional
from datetime import datetime, timezone
import re
import hashlib
import secrets
import string

def generate_random_string(length: int = 32) -> str:
    """Generate a random string of specified length"""
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))

def generate_uuid() -> str:
    """Generate a UUID-like string"""
    return secrets.token_hex(16)

def hash_string(text: str, salt: str = "") -> str:
    """Hash a string using SHA-256"""
    return hashlib.sha256((text + salt).encode()).hexdigest()

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def sanitize_input(text: str) -> str:
    """Sanitize user input by removing potentially harmful characters"""
    # Remove HTML tags
    text = re.sub(r'<[^>]*>', '', text)
    # Remove script tags and their content
    text = re.sub(r'<script.*?</script>', '', text, flags=re.IGNORECASE | re.DOTALL)
    # Remove potentially dangerous characters
    text = re.sub(r'[<>&"\'()]', '', text)
    return text.strip()

def format_datetime(dt: datetime) -> str:
    """Format datetime to ISO string"""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.isoformat()

def parse_datetime(dt_str: str) -> datetime:
    """Parse ISO datetime string"""
    return datetime.fromisoformat(dt_str.replace('Z', '+00:00'))

def paginate_results(items: List[Any], page: int = 1, per_page: int = 10) -> Dict[str, Any]:
    """Paginate a list of items"""
    total = len(items)
    start = (page - 1) * per_page
    end = start + per_page
    
    return {
        'items': items[start:end],
        'total': total,
        'pages': (total + per_page - 1) // per_page,
        'current_page': page,
        'per_page': per_page,
        'has_next': end < total,
        'has_prev': page > 1
    }

def clean_text(text: str) -> str:
    """Clean text by removing extra whitespace and normalizing"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove leading/trailing whitespace
    text = text.strip()
    return text

def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """Truncate text to specified length"""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix

def is_valid_password(password: str) -> tuple[bool, str]:
    """
    Validate password strength
    
    Returns:
        tuple: (is_valid, error_message)
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    
    if not re.search(r'\d', password):
        return False, "Password must contain at least one digit"
    
    return True, ""

def convert_objectid_to_str(obj: Any) -> Any:
    """Convert MongoDB ObjectId to string in nested objects"""
    if hasattr(obj, '__dict__'):
        for key, value in obj.__dict__.items():
            if hasattr(value, 'binary'):  # ObjectId check
                setattr(obj, key, str(value))
            elif isinstance(value, list):
                for item in value:
                    convert_objectid_to_str(item)
            elif hasattr(value, '__dict__'):
                convert_objectid_to_str(value)
    elif isinstance(obj, dict):
        for key, value in obj.items():
            if hasattr(value, 'binary'):  # ObjectId check
                obj[key] = str(value)
            elif isinstance(value, (list, dict)):
                convert_objectid_to_str(value)
    elif isinstance(obj, list):
        for item in obj:
            convert_objectid_to_str(item)
    
    return obj

def create_response(
    data: Any = None,
    message: str = "Success",
    status_code: int = 200,
    errors: Optional[List[str]] = None
) -> Dict[str, Any]:
    """Create standardized API response"""
    response = {
        "success": status_code < 400,
        "message": message,
        "status_code": status_code
    }
    
    if data is not None:
        response["data"] = data
    
    if errors:
        response["errors"] = errors
    
    return response