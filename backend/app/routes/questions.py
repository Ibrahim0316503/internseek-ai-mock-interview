from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.models.question import Question, QuestionFilter
from app.services.dataset_loader import DatasetLoader

router = APIRouter(prefix="/api/questions", tags=["questions"])

# Dependency injection
def get_dataset_loader():
    from main import dataset_loader
    return dataset_loader

@router.get("/", response_model=List[Question])
async def get_questions(
    role: str = None,
    level: str = None,
    domain: str = None,
    question_type: str = None,
    limit: int = 10,
    dataset: DatasetLoader = Depends(get_dataset_loader)
):
    """
    Get filtered questions based on criteria
    """
    try:
        questions = dataset.filter_questions(
            role=role,
            level=level,
            domain=domain,
            question_type=question_type,
            limit=limit
        )
        return questions
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{question_id}", response_model=Question)
async def get_question(
    question_id: int,
    dataset: DatasetLoader = Depends(get_dataset_loader)
):
    """
    Get a specific question by ID
    """
    try:
        question = dataset.get_question_by_id(question_id)
        return question
    except Exception as e:
        raise HTTPException(status_code=404, detail="Question not found")

@router.get("/stats/overview")
async def get_stats(dataset: DatasetLoader = Depends(get_dataset_loader)):
    """
    Get dataset statistics
    """
    return dataset.get_stats()
