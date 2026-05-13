from sentence_transformers import SentenceTransformer, util
from typing import List, Tuple
import re

class EvaluationEngine:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        print(f"Loading AI model: {model_name}...")
        self.model = SentenceTransformer(model_name)
        print("✓ AI model loaded successfully")
        
        self.semantic_weight = 0.7
        self.keyword_weight = 0.3
    
    def evaluate_answer(self, user_answer: str, expected_answer: str, 
                       keywords: List[str]) -> dict:
        """
        Evaluate user answer using semantic similarity and keyword matching
        Returns comprehensive feedback
        """
        # Calculate semantic similarity
        semantic_score = self._calculate_semantic_similarity(user_answer, expected_answer)
        
        # Calculate keyword match score
        keyword_score, matched, missing = self._calculate_keyword_score(user_answer, keywords)
        
        # Calculate final score
        final_score = (semantic_score * self.semantic_weight) + (keyword_score * self.keyword_weight)
        
        # Generate feedback
        strengths = self._generate_strengths(semantic_score, matched)
        weaknesses = self._generate_weaknesses(semantic_score, missing)
        suggestions = self._generate_suggestions(missing, semantic_score)
        
        return {
            "score": round(final_score, 2),
            "semantic_score": round(semantic_score, 2),
            "keyword_score": round(keyword_score, 2),
            "matched_keywords": matched,
            "missing_keywords": missing,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "improvement_suggestions": suggestions
        }
    
    def _calculate_semantic_similarity(self, user_answer: str, expected_answer: str) -> float:
        """Calculate semantic similarity using sentence transformers"""
        if not user_answer.strip():
            return 0.0
        
        # Encode sentences
        user_embedding = self.model.encode(user_answer, convert_to_tensor=True)
        expected_embedding = self.model.encode(expected_answer, convert_to_tensor=True)
        
        # Calculate cosine similarity
        similarity = util.cos_sim(user_embedding, expected_embedding).item()
        
        # Convert to 0-10 scale
        score = max(0, min(10, similarity * 10))
        return score
    
    def _calculate_keyword_score(self, user_answer: str, keywords: List[str]) -> Tuple[float, List[str], List[str]]:
        """Calculate keyword matching score"""
        if not keywords:
            return 10.0, [], []
        
        user_answer_lower = user_answer.lower()
        matched = []
        missing = []
        
        for keyword in keywords:
            keyword_lower = keyword.lower()
            # Check for exact match or word boundary match
            if re.search(r'\b' + re.escape(keyword_lower) + r'\b', user_answer_lower):
                matched.append(keyword)
            else:
                missing.append(keyword)
        
        # Calculate score based on percentage of keywords matched
        if len(keywords) > 0:
            score = (len(matched) / len(keywords)) * 10
        else:
            score = 10.0
        
        return score, matched, missing
    
    def _generate_strengths(self, semantic_score: float, matched_keywords: List[str]) -> str:
        """Generate strengths feedback"""
        strengths = []
        
        if semantic_score >= 8:
            strengths.append("Excellent understanding of the concept")
        elif semantic_score >= 6:
            strengths.append("Good grasp of the main ideas")
        elif semantic_score >= 4:
            strengths.append("Basic understanding demonstrated")
        
        if len(matched_keywords) > 0:
            strengths.append(f"Correctly mentioned key terms: {', '.join(matched_keywords[:3])}")
        
        if not strengths:
            strengths.append("Keep practicing to improve your understanding")
        
        return " | ".join(strengths)
    
    def _generate_weaknesses(self, semantic_score: float, missing_keywords: List[str]) -> str:
        """Generate weaknesses feedback"""
        weaknesses = []
        
        if semantic_score < 5:
            weaknesses.append("Answer lacks depth and accuracy")
        elif semantic_score < 7:
            weaknesses.append("Some important concepts are missing")
        
        if len(missing_keywords) > 0:
            weaknesses.append(f"Missing key terms: {', '.join(missing_keywords[:3])}")
        
        if not weaknesses:
            return "No major weaknesses identified"
        
        return " | ".join(weaknesses)
    
    def _generate_suggestions(self, missing_keywords: List[str], semantic_score: float) -> str:
        """Generate improvement suggestions"""
        suggestions = []
        
        if semantic_score < 7:
            suggestions.append("Review the core concepts and try to explain in your own words")
        
        if len(missing_keywords) > 0:
            suggestions.append(f"Study these topics: {', '.join(missing_keywords[:3])}")
        
        suggestions.append("Practice explaining concepts with examples")
        
        return " | ".join(suggestions)
    
    def set_weights(self, semantic_weight: float, keyword_weight: float):
        """Update evaluation weights"""
        total = semantic_weight + keyword_weight
        self.semantic_weight = semantic_weight / total
        self.keyword_weight = keyword_weight / total
