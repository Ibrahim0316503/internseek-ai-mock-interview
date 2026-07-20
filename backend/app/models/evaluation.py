from pydantic import BaseModel
from typing import List, Optional


class EvaluationRequest(BaseModel):
    question_id: Optional[int] = None
    question: Optional[str] = None
    expected_answer: Optional[str] = None
    user_answer: str
    keywords: Optional[List[str]] = []


class AnswerSubmission(BaseModel):
    question_id: int
    user_answer: str
    time_taken: int


class EvaluationResponse(BaseModel):
    score: float
    semantic_score: float
    keyword_score: float
    quality_score: Optional[float] = None
    completeness_score: Optional[float] = None
    matched_keywords: List[str]
    missing_keywords: List[str]
    strengths: str
    weaknesses: str
    improvement_suggestions: str