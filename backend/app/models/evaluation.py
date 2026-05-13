from pydantic import BaseModel, field_validator
from typing import List, Optional

class EvaluationRequest(BaseModel):
    # Option 1: Provide question_id (fetches from dataset)
    question_id: Optional[int] = None
    
    # Option 2: Provide direct question data
    question: Optional[str] = None
    expected_answer: Optional[str] = None
    keywords: Optional[List[str]] = None
    
    # Required in both cases
    user_answer: str
    
    @field_validator('question_id', 'question', 'expected_answer', 'keywords')
    @classmethod
    def validate_request_format(cls, v, info):
        """Ensure either question_id OR (question + expected_answer + keywords) is provided"""
        return v
    
    def model_post_init(self, __context):
        """Validate that we have either format 1 or format 2"""
        has_question_id = self.question_id is not None
        has_direct_data = (
            self.question is not None and 
            self.expected_answer is not None and 
            self.keywords is not None
        )
        
        if not has_question_id and not has_direct_data:
            raise ValueError(
                "Must provide either 'question_id' OR ('question', 'expected_answer', 'keywords')"
            )
        
        if has_question_id and has_direct_data:
            # If both provided, prefer question_id (backward compatibility)
            pass

class EvaluationResponse(BaseModel):
    score: float
    semantic_score: float
    keyword_score: float
    matched_keywords: List[str]
    missing_keywords: List[str]
    strengths: str
    weaknesses: str
    improvement_suggestions: str
    
class AnswerSubmission(BaseModel):
    session_id: str
    question_id: int
    user_answer: str
    time_taken: int
