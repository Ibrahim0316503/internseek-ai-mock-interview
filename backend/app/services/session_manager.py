import json
import os
from datetime import datetime
from typing import List, Optional
from app.models.session import Session, SessionCreate, QuestionResult, SessionSummary
from app.services.dataset_loader import DatasetLoader
from app.services.evaluation_engine import EvaluationEngine
import uuid

class SessionManager:
    def __init__(self, sessions_dir: str, dataset_loader: DatasetLoader, 
                 evaluation_engine: EvaluationEngine):
        self.sessions_dir = sessions_dir
        self.dataset_loader = dataset_loader
        self.evaluation_engine = evaluation_engine
        
        # Create sessions directory if not exists
        os.makedirs(sessions_dir, exist_ok=True)
    
    def create_session(self, session_data: SessionCreate) -> Session:
        """Create a new interview session"""
        session_id = str(uuid.uuid4())
        
        # Fetch questions for this session
        questions = self.dataset_loader.filter_questions(
            role=session_data.role,
            level=session_data.level,
            limit=session_data.num_questions
        )
        
        question_ids = [q.id for q in questions]
        
        session = Session(
            session_id=session_id,
            user_id=session_data.user_id,
            role=session_data.role,
            level=session_data.level,
            created_at=datetime.now().isoformat(),
            questions=question_ids,
            results=[],
            status="in_progress"
        )
        
        # Save session
        self._save_session(session)
        
        return session
    
    def get_session(self, session_id: str) -> Optional[Session]:
        """Retrieve a session by ID"""
        session_path = os.path.join(self.sessions_dir, f"{session_id}.json")
        
        if not os.path.exists(session_path):
            return None
        
        with open(session_path, 'r') as f:
            data = json.load(f)
            return Session(**data)
    
    def submit_answer(self, session_id: str, question_id: int, 
                     user_answer: str, time_taken: int) -> QuestionResult:
        """Submit and evaluate an answer"""
        session = self.get_session(session_id)
        if not session:
            raise ValueError("Session not found")
        
        # Get question details
        question = self.dataset_loader.get_question_by_id(question_id)
        
        # Evaluate answer
        evaluation = self.evaluation_engine.evaluate_answer(
            user_answer=user_answer,
            expected_answer=question.expected_answer,
            keywords=question.keywords
        )
        
        # Create result
        result = QuestionResult(
            question_id=question_id,
            question=question.question,
            user_answer=user_answer,
            score=evaluation['score'],
            time_taken=time_taken,
            feedback=evaluation
        )
        
        # Add result to session
        session.results.append(result)
        
        # Update average score
        if session.results:
            session.average_score = sum(r.score for r in session.results) / len(session.results)
        
        # Check if session is complete
        if len(session.results) >= len(session.questions):
            session.status = "completed"
            session.completed_at = datetime.now().isoformat()
        
        # Save updated session
        self._save_session(session)
        
        return result
    
    def get_session_summary(self, session_id: str) -> SessionSummary:
        """Get summary of a completed session"""
        session = self.get_session(session_id)
        if not session:
            raise ValueError("Session not found")
        
        # Calculate skill performance
        skill_scores = {}
        for result in session.results:
            question = self.dataset_loader.get_question_by_id(result.question_id)
            for skill in question.skills:
                if skill not in skill_scores:
                    skill_scores[skill] = []
                skill_scores[skill].append(result.score)
        
        # Identify strong and weak skills
        skill_averages = {skill: sum(scores)/len(scores) 
                         for skill, scores in skill_scores.items()}
        
        strong_skills = [skill for skill, avg in skill_averages.items() if avg >= 7]
        weak_skills = [skill for skill, avg in skill_averages.items() if avg < 5]
        
        # Calculate total time
        total_time = sum(r.time_taken for r in session.results)
        
        return SessionSummary(
            session_id=session_id,
            average_score=round(session.average_score, 2),
            total_questions=len(session.questions),
            completed_questions=len(session.results),
            strong_skills=strong_skills,
            weak_skills=weak_skills,
            time_spent=total_time
        )
    
    def get_user_sessions(self, user_id: str) -> List[Session]:
        """Get all sessions for a user"""
        sessions = []
        
        for filename in os.listdir(self.sessions_dir):
            if filename.endswith('.json'):
                with open(os.path.join(self.sessions_dir, filename), 'r') as f:
                    data = json.load(f)
                    session = Session(**data)
                    if session.user_id == user_id:
                        sessions.append(session)
        
        # Sort by creation date (newest first)
        sessions.sort(key=lambda x: x.created_at, reverse=True)
        
        return sessions
    
    def _save_session(self, session: Session):
        """Save session to file"""
        session_path = os.path.join(self.sessions_dir, f"{session.session_id}.json")
        with open(session_path, 'w') as f:
            json.dump(session.dict(), f, indent=2)
