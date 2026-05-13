from pydantic import BaseModel
from typing import List, Dict

class SkillPerformance(BaseModel):
    skill: str
    average_score: float
    questions_attempted: int

class DashboardData(BaseModel):
    user_id: str
    total_sessions: int
    total_questions: int
    overall_average: float
    skill_breakdown: List[SkillPerformance]
    recent_sessions: List[dict]
    progress_trend: List[Dict[str, float]]  # date -> score
    strong_areas: List[str]
    weak_areas: List[str]
