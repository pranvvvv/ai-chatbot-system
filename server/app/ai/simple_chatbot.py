import os
from typing import Optional
import random
from datetime import datetime

class AIAssistant:
    """Simple AI Assistant implementation without external dependencies"""
    
    def __init__(self):
        self.responses = {
            "greeting": [
                "Hello! How can I help you today?",
                "Hi there! What can I assist you with?", 
                "Welcome! I'm here to help you with any questions.",
                "Greetings! How may I be of service?"
            ],
            "help": [
                "I'm here to help! You can ask me about our services, technical support, or general questions.",
                "I can assist you with various topics including technical issues, account questions, and general support.",
                "Feel free to ask me anything! I'm designed to help with customer support and general inquiries."
            ],
            "technical": [
                "I'd be happy to help with your technical issue. Can you provide more details about the problem?",
                "Let me assist you with that technical question. What specific issue are you experiencing?",
                "Technical support is one of my specialties. Please describe the problem in detail."
            ],
            "account": [
                "I can help with account-related questions. What would you like to know?",
                "Account support is available. Please let me know what you need assistance with.",
                "I'm here to help with your account. What specific information do you need?"
            ],
            "default": [
                "That's an interesting question! Let me help you with that.",
                "I understand you're looking for information. How can I best assist you?",
                "Thank you for your question. I'm here to provide the support you need.",
                "I appreciate you reaching out. Let me see how I can help you today."
            ],
            "goodbye": [
                "Thank you for using our support service! Have a great day!",
                "It was my pleasure helping you today. Feel free to reach out anytime!",
                "Goodbye! Don't hesitate to contact us if you need further assistance.",
                "Take care! I'm always here if you need more help."
            ]
        }
        
        self.keywords = {
            "greeting": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "greetings"],
            "help": ["help", "assist", "support", "can you", "how to", "need help"],
            "technical": ["technical", "bug", "error", "problem", "issue", "not working", "broken", "fix"],
            "account": ["account", "login", "password", "profile", "settings", "billing", "subscription"],
            "goodbye": ["bye", "goodbye", "see you", "thanks", "thank you", "that's all"]
        }
    
    async def generate_response(self, message: str) -> str:
        """Generate AI response based on message content"""
        try:
            message_lower = message.lower().strip()
            
            # Check for specific keywords to determine response category
            for category, keywords in self.keywords.items():
                if any(keyword in message_lower for keyword in keywords):
                    response = random.choice(self.responses[category])
                    return f"{response}\n\n*Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*"
            
            # Default response if no specific category matched
            response = random.choice(self.responses["default"])
            return f"{response}\n\n*Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*"
            
        except Exception as e:
            return "I apologize, but I'm experiencing some technical difficulties. Please try again in a moment."
    
    def get_system_info(self) -> str:
        """Get system information"""
        return "AI Support Assistant v1.0 - Ready to help!"