from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.session import Session, SessionCreate, SessionSummary
from app.models.evaluation import AnswerSubmission
from app.services.session_manager import SessionManager

router = APIRouter(prefix="/api/sessions", tags=["sessions"])

def get_session_manager():
    from main import session_manager
    return session_manager

@router.post("/", response_model=Session)
async def create_session(
    session_data: SessionCreate,
    manager: SessionManager = Depends(get_session_manager)
):
    """
    Create a new interview session
    """
    try:
        session = manager.create_session(session_data)
        return session
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{session_id}", response_model=Session)
async def get_session(
    session_id: str,
    manager: SessionManager = Depends(get_session_manager)
):
    """
    Get session details
    """
    session = manager.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.post("/{session_id}/submit")
async def submit_answer(
    session_id: str,
    submission: AnswerSubmission,
    manager: SessionManager = Depends(get_session_manager)
):
    """
    Submit an answer for evaluation
    """
    try:
        result = manager.submit_answer(
            session_id=session_id,
            question_id=submission.question_id,
            user_answer=submission.user_answer,
            time_taken=submission.time_taken
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{session_id}/summary", response_model=SessionSummary)
async def get_session_summary(
    session_id: str,
    manager: SessionManager = Depends(get_session_manager)
):
    """
    Get session summary
    """
    try:
        summary = manager.get_session_summary(session_id)
        return summary
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/user/{user_id}", response_model=List[Session])
async def get_user_sessions(
    user_id: str,
    manager: SessionManager = Depends(get_session_manager)
):
    """
    Get all sessions for a user
    """
    sessions = manager.get_user_sessions(user_id)
    return sessions
