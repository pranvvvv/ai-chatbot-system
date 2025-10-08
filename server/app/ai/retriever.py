from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from typing import List, Optional
import os

from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class DocumentRetriever:
    """Document retriever for RAG (Retrieval Augmented Generation)"""
    
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(openai_api_key=settings.OPENAI_API_KEY)
        self.vector_store = None
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
    
    async def load_documents(self, file_paths: List[str]):
        """Load documents and create vector store"""
        try:
            documents = []
            
            for file_path in file_paths:
                if os.path.exists(file_path):
                    loader = TextLoader(file_path)
                    docs = loader.load()
                    documents.extend(docs)
            
            if documents:
                # Split documents into chunks
                texts = self.text_splitter.split_documents(documents)
                
                # Create vector store
                self.vector_store = FAISS.from_documents(texts, self.embeddings)
                
                logger.info(f"Loaded {len(documents)} documents into vector store")
            else:
                logger.warning("No documents found to load")
                
        except Exception as e:
            logger.error(f"Error loading documents: {e}")
    
    async def search_similar_documents(self, query: str, k: int = 3) -> List[str]:
        """Search for similar documents"""
        try:
            if not self.vector_store:
                logger.warning("Vector store not initialized")
                return []
            
            # Perform similarity search
            similar_docs = self.vector_store.similarity_search(query, k=k)
            
            # Extract content from documents
            results = [doc.page_content for doc in similar_docs]
            
            logger.info(f"Found {len(results)} similar documents for query: {query[:50]}...")
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching similar documents: {e}")
            return []
    
    async def add_document(self, text: str, metadata: Optional[dict] = None):
        """Add a new document to the vector store"""
        try:
            if not self.vector_store:
                # Initialize vector store if not exists
                texts = self.text_splitter.split_text(text)
                self.vector_store = FAISS.from_texts(texts, self.embeddings)
            else:
                # Add to existing vector store
                texts = self.text_splitter.split_text(text)
                self.vector_store.add_texts(texts)
            
            logger.info("Document added to vector store")
            
        except Exception as e:
            logger.error(f"Error adding document: {e}")
    
    async def save_vector_store(self, file_path: str):
        """Save vector store to disk"""
        try:
            if self.vector_store:
                self.vector_store.save_local(file_path)
                logger.info(f"Vector store saved to {file_path}")
        except Exception as e:
            logger.error(f"Error saving vector store: {e}")
    
    async def load_vector_store(self, file_path: str):
        """Load vector store from disk"""
        try:
            if os.path.exists(file_path):
                self.vector_store = FAISS.load_local(file_path, self.embeddings)
                logger.info(f"Vector store loaded from {file_path}")
        except Exception as e:
            logger.error(f"Error loading vector store: {e}")

# Global retriever instance
retriever = DocumentRetriever()