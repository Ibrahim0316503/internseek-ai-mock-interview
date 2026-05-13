from typing import List
from app.models.dashboard import DashboardData, SkillPerformance
from app.services.session_manager import SessionManager
from app.services.dataset_loader import DatasetLoader
from collections import defaultdict
from datetime import datetime

class DashboardService:
    def __init__(self, session_manager: SessionManager, dataset_loader: DatasetLoader):
        self.session_manager = session_manager
        self.dataset_loader = dataset_loader
    
    def get_dashboard_data(self, user_id: str) -> DashboardData:
        """Generate comprehensive dashboard data for a user"""
        sessions = self.session_manager.get_user_sessions(user_id)
        
        if not sessions:
            return DashboardData(
                user_id=user_id,
                total_sessions=0,
                total_questions=0,
                overall_average=0.0,
                skill_breakdown=[],
                recent_sessions=[],
                progress_trend=[],
                strong_areas=[],
                weak_areas=[]
            )
        
        # Calculate statistics
        total_questions = sum(len(s.results) for s in sessions)
        all_scores = [r.score for s in sessions for r in s.results]
        overall_average = sum(all_scores) / len(all_scores) if all_scores else 0.0
        
        # Skill breakdown
        skill_scores = defaultdict(list)
        for session in sessions:
            for result in session.results:
                question = self.dataset_loader.get_question_by_id(result.question_id)
                for skill in question.skills:
                    skill_scores[skill].append(result.score)
        
        skill_breakdown = [
            SkillPerformance(
                skill=skill,
                average_score=round(sum(scores) / len(scores), 2),
                questions_attempted=len(scores)
            )
            for skill, scores in skill_scores.items()
        ]
        skill_breakdown.sort(key=lambda x: x.average_score, reverse=True)
        
        # Recent sessions
        recent_sessions = [
            {
                "session_id": s.session_id,
                "role": s.role,
                "level": s.level,
                "date": s.created_at,
                "score": round(s.average_score, 2),
                "questions": len(s.results)
            }
            for s in sessions[:5]  # Last 5 sessions
        ]
        
        # Progress trend
        progress_trend = []
        for session in sessions:
            if session.results:
                progress_trend.append({
                    "date": session.created_at[:10],  # Just the date part
                    "score": round(session.average_score, 2)
                })
        progress_trend.reverse()  # Oldest to newest
        
        # Strong and weak areas
        strong_areas = [sp.skill for sp in skill_breakdown if sp.average_score >= 7][:5]
        weak_areas = [sp.skill for sp in skill_breakdown if sp.average_score < 5][:5]
        
        return DashboardData(
            user_id=user_id,
            total_sessions=len(sessions),
            total_questions=total_questions,
            overall_average=round(overall_average, 2),
            skill_breakdown=skill_breakdown,
            recent_sessions=recent_sessions,
            progress_trend=progress_trend,
            strong_areas=strong_areas,
            weak_areas=weak_areas
        )
