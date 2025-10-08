from langchain_openai import OpenAIEmbeddings
from typing import List
import numpy as np

from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class EmbeddingService:
    """Service for generating text embeddings"""
    
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=settings.OPENAI_API_KEY,
            model="text-embedding-ada-002"
        )
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for a single text"""
        try:
            embedding = await self.embeddings.aembed_query(text)
            logger.info(f"Generated embedding for text: {text[:50]}...")
            return embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return []
    
    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        try:
            embeddings = await self.embeddings.aembed_documents(texts)
            logger.info(f"Generated {len(embeddings)} embeddings")
            return embeddings
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            return []
    
    def cosine_similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """Calculate cosine similarity between two embeddings"""
        try:
            vec1 = np.array(embedding1)
            vec2 = np.array(embedding2)
            
            cosine_sim = np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
            return float(cosine_sim)
        except Exception as e:
            logger.error(f"Error calculating cosine similarity: {e}")
            return 0.0
    
    async def find_most_similar(self, query_text: str, candidate_texts: List[str]) -> tuple:
        """Find the most similar text to the query"""
        try:
            # Generate embeddings
            query_embedding = await self.generate_embedding(query_text)
            candidate_embeddings = await self.generate_embeddings(candidate_texts)
            
            if not query_embedding or not candidate_embeddings:
                return None, 0.0
            
            # Calculate similarities
            similarities = []
            for candidate_embedding in candidate_embeddings:
                similarity = self.cosine_similarity(query_embedding, candidate_embedding)
                similarities.append(similarity)
            
            # Find the best match
            best_index = np.argmax(similarities)
            best_similarity = similarities[best_index]
            best_text = candidate_texts[best_index]
            
            logger.info(f"Found best match with similarity: {best_similarity:.4f}")
            
            return best_text, best_similarity
            
        except Exception as e:
            logger.error(f"Error finding most similar text: {e}")
            return None, 0.0

# Global embedding service instance
embedding_service = EmbeddingService()