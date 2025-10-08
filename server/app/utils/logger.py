import logging
import sys
from typing import Optional
from datetime import datetime
import os

from app.core.config import settings

def setup_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    """
    Setup logger with specified configuration
    
    Args:
        name (str): Logger name
        level (str, optional): Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    
    Returns:
        logging.Logger: Configured logger
    """
    
    # Create logger
    logger = logging.getLogger(name)
    
    # Set log level
    log_level = level or settings.LOG_LEVEL
    logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))
    
    # Check if logger already has handlers (avoid duplicate handlers)
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, log_level.upper(), logging.INFO))
    console_handler.setFormatter(formatter)
    
    # Add console handler to logger
    logger.addHandler(console_handler)
    
    # Create file handler if in production
    if settings.ENVIRONMENT == "production":
        try:
            # Create logs directory if it doesn't exist
            log_dir = "logs"
            if not os.path.exists(log_dir):
                os.makedirs(log_dir)
            
            # Create file handler
            log_file = os.path.join(log_dir, f"app_{datetime.now().strftime('%Y%m%d')}.log")
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.INFO)
            file_handler.setFormatter(formatter)
            
            # Add file handler to logger
            logger.addHandler(file_handler)
            
        except Exception as e:
            logger.warning(f"Could not create file handler: {e}")
    
    return logger

def log_request(logger: logging.Logger, method: str, url: str, status_code: int = None):
    """Log HTTP request information"""
    if status_code:
        logger.info(f"{method} {url} - Status: {status_code}")
    else:
        logger.info(f"{method} {url}")

def log_error(logger: logging.Logger, error: Exception, context: str = ""):
    """Log error with context"""
    if context:
        logger.error(f"{context}: {str(error)}", exc_info=True)
    else:
        logger.error(str(error), exc_info=True)

def log_performance(logger: logging.Logger, operation: str, duration_ms: float):
    """Log performance metrics"""
    logger.info(f"Performance - {operation}: {duration_ms:.2f}ms")

# Create application logger
app_logger = setup_logger("ai_support_chatbot")