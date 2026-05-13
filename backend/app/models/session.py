from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class SessionCreate(BaseModel):
    user_id: str
    role: str
    level: str
    num_questions: int = 10

class QuestionResult(BaseModel):
    question_id: int
    question: str
    user_answer: str
    score: float
    time_taken: int
    feedback: dict

class Session(BaseModel):
    session_id: str
    user_id: str
    role: str
    level: str
    created_at: str
    completed_at: Optional[str] = None
    questions: List[int]
    results: List[QuestionResult] = []
    average_score: float = 0.0
    status: str = "in_progress"  # in_progress, completed

class SessionSummary(BaseModel):
    session_id: str
    average_score: float
    total_questions: int
    completed_questions: int
    strong_skills: List[str]
    weak_skills: List[str]
    time_spent: int
