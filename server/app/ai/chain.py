from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from typing import Optional

from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

# Create LLM instance
llm = OpenAI(
    model=settings.OPENAI_MODEL,
    temperature=settings.OPENAI_TEMPERATURE,
    max_tokens=settings.OPENAI_MAX_TOKENS,
    openai_api_key=settings.OPENAI_API_KEY
)

# Create prompt template
prompt_template = PromptTemplate(
    input_variables=["question"],
    template="""You are a helpful AI support assistant. Your role is to provide accurate, 
    professional, and friendly customer support responses. Always be polite, concise, and helpful.
    
    Customer Question: {question}
    
    Response:"""
)

# Create conversation memory
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# Create LangChain
chain = LLMChain(
    prompt=prompt_template,
    llm=llm,
    memory=memory,
    verbose=False
)

async def get_ai_response(question: str) -> str:
    """
    Get AI response for a given question using LangChain
    
    Args:
        question (str): User's question
        
    Returns:
        str: AI response
    """
    try:
        # Generate response using LangChain
        response = await chain.arun(question=question)
        
        logger.info(f"AI response generated for question: {question[:50]}...")
        
        return response.strip()
        
    except Exception as e:
        logger.error(f"Error generating AI response: {e}")
        
        # Fallback response
        return "I apologize, but I'm experiencing technical difficulties. Please try again later or contact our support team for assistance."

async def get_ai_response_with_context(question: str, context: Optional[str] = None) -> str:
    """
    Get AI response with additional context
    
    Args:
        question (str): User's question
        context (str, optional): Additional context for the AI
        
    Returns:
        str: AI response
    """
    try:
        # Create context-aware prompt
        if context:
            contextualized_question = f"Context: {context}\n\nQuestion: {question}"
        else:
            contextualized_question = question
        
        response = await chain.arun(question=contextualized_question)
        
        logger.info(f"Contextualized AI response generated")
        
        return response.strip()
        
    except Exception as e:
        logger.error(f"Error generating contextualized AI response: {e}")
        return "I apologize, but I'm experiencing technical difficulties. Please try again later."

def reset_conversation_memory():
    """Reset the conversation memory"""
    try:
        memory.clear()
        logger.info("Conversation memory reset")
    except Exception as e:
        logger.error(f"Error resetting conversation memory: {e}")

async def get_conversation_summary() -> str:
    """Get a summary of the current conversation"""
    try:
        chat_history = memory.chat_memory.messages
        if not chat_history:
            return "No conversation history available."
        
        # Create summary prompt
        summary_prompt = "Summarize the following conversation:\n"
        for message in chat_history[-10:]:  # Last 10 messages
            summary_prompt += f"{message.content}\n"
        
        summary = await chain.arun(question=summary_prompt)
        return summary.strip()
        
    except Exception as e:
        logger.error(f"Error generating conversation summary: {e}")
        return "Unable to generate conversation summary."