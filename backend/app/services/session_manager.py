import json
import os
from datetime import datetime
from typing import List, Optional
from app.models.session import Session, SessionCreate, QuestionResult, SessionSummary
from app.services.dataset_loader import DatasetLoader
from app.services.evaluation_engine import EvaluationEngine
import uuid


class SessionManager:
    def __init__(
        self,
        sessions_dir: str,
        dataset_loader: DatasetLoader,
        evaluation_engine: EvaluationEngine
    ):
        self.sessions_dir = sessions_dir
        self.dataset_loader = dataset_loader
        self.evaluation_engine = evaluation_engine
        os.makedirs(sessions_dir, exist_ok=True)

    def create_session(self, session_data: SessionCreate) -> Session:
        """Create a new interview session"""
        session_id = str(uuid.uuid4())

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
            completed_at=None,
            questions=question_ids,
            results=[],
            average_score=0.0,
            status="in_progress"
        )

        self._save_session(session)
        return session

    def get_session(self, session_id: str) -> Optional[Session]:
        """Retrieve a session by ID"""
        session_path = os.path.join(self.sessions_dir, f"{session_id}.json")

        if not os.path.exists(session_path):
            return None

        with open(session_path, "r") as f:
            data = json.load(f)

        return Session(**data)

    def submit_answer(
        self,
        session_id: str,
        question_id: int,
        user_answer: str,
        time_taken: int
    ) -> QuestionResult:
        """Submit and evaluate an answer"""
        session = self.get_session(session_id)

        if not session:
            raise ValueError("Session not found")

        if question_id not in session.questions:
            raise ValueError("Question does not belong to this session")

        question = self.dataset_loader.get_question_by_id(question_id)

        evaluation = self.evaluation_engine.evaluate_answer(
            user_answer=user_answer,
            expected_answer=question.expected_answer,
            keywords=question.keywords
        )

        result = QuestionResult(
            question_id=question_id,
            question=question.question,
            user_answer=user_answer,
            score=evaluation["score"],
            time_taken=time_taken,
            feedback=evaluation
        )

        # Prevent duplicate submissions for the same question.
        # If user submits same question again, replace old answer instead of appending.
        existing_index = None

        for index, old_result in enumerate(session.results):
            if old_result.question_id == question_id:
                existing_index = index
                break

        if existing_index is not None:
            session.results[existing_index] = result
        else:
            session.results.append(result)

        # Keep only answers that belong to this session
        session.results = [
            r for r in session.results
            if r.question_id in session.questions
        ]

        # Update average score
        if session.results:
            session.average_score = round(
                sum(r.score for r in session.results) / len(session.results),
                2
            )
        else:
            session.average_score = 0.0

        # Complete only when all unique session questions are answered
        answered_question_ids = {r.question_id for r in session.results}

        if len(answered_question_ids) >= len(session.questions):
            session.status = "completed"
            session.completed_at = datetime.now().isoformat()
        else:
            session.status = "in_progress"
            session.completed_at = None

        self._save_session(session)
        return result

    def get_session_summary(self, session_id: str) -> SessionSummary:
        """Get summary of a session"""
        session = self.get_session(session_id)

        if not session:
            raise ValueError("Session not found")

        skill_scores = {}

        for result in session.results:
            question = self.dataset_loader.get_question_by_id(result.question_id)

            for skill in question.skills:
                if skill not in skill_scores:
                    skill_scores[skill] = []

                skill_scores[skill].append(result.score)

        skill_averages = {
            skill: sum(scores) / len(scores)
            for skill, scores in skill_scores.items()
            if scores
        }

        strong_skills = [
            skill for skill, avg in skill_averages.items()
            if avg >= 7
        ]

        weak_skills = [
            skill for skill, avg in skill_averages.items()
            if avg < 5
        ]

        total_time = sum(r.time_taken for r in session.results)

        return SessionSummary(
            session_id=session_id,
            average_score=round(session.average_score, 2),
            total_questions=len(session.questions),
            completed_questions=len({r.question_id for r in session.results}),
            strong_skills=strong_skills,
            weak_skills=weak_skills,
            time_spent=total_time
        )

    def get_user_sessions(self, user_id: str) -> List[Session]:
        """Get all sessions for a user"""
        sessions = []

        for filename in os.listdir(self.sessions_dir):
            if filename.endswith(".json"):
                path = os.path.join(self.sessions_dir, filename)

                try:
                    with open(path, "r") as f:
                        data = json.load(f)

                    session = Session(**data)

                    if session.user_id == user_id:
                        sessions.append(session)

                except Exception:
                    continue

        sessions.sort(key=lambda x: x.created_at, reverse=True)
        return sessions

    def _save_session(self, session: Session):
        """Save session to file"""
        session_path = os.path.join(self.sessions_dir, f"{session.session_id}.json")

        with open(session_path, "w") as f:
            json.dump(session.dict(), f, indent=2)