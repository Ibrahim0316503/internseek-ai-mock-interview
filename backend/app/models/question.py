from pydantic import BaseModel
from typing import List, Optional

class Question(BaseModel):
    id: int
    role: str
    domain: str
    subdomain: str
    topic: str
    level: str
    difficulty_score: float
    question_type: str
    question: str
    expected_answer: str
    keywords: List[str]
    skills: List[str]
    time_limit_sec: int

class QuestionFilter(BaseModel):
    role: Optional[str] = None
    level: Optional[str] = None
    domain: Optional[str] = None
    question_type: Optional[str] = None
    limit: int = 10
