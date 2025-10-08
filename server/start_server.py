#!/usr/bin/env python
"""
Startup script for the AI Support Chatbot FastAPI application
"""
import os
import sys
import uvicorn

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    # Change to the server directory
    server_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(server_dir)
    
    print(f"Starting server from directory: {server_dir}")
    print(f"Python path: {sys.path}")
    
    # Start the server
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )