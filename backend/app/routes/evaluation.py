from fastapi import APIRouter, Depends, HTTPException
from app.models.evaluation import EvaluationRequest, EvaluationResponse
from app.services.evaluation_engine import EvaluationEngine
from app.services.dataset_loader import DatasetLoader

router = APIRouter(prefix="/api/evaluate", tags=["evaluation"])

def get_evaluation_engine():
    from main import evaluation_engine
    return evaluation_engine

def get_dataset_loader():
    from main import dataset_loader
    return dataset_loader

@router.post("/", response_model=EvaluationResponse)
async def evaluate_answer(
    request: EvaluationRequest,
    engine: EvaluationEngine = Depends(get_evaluation_engine),
    dataset: DatasetLoader = Depends(get_dataset_loader)
):
    """
    Evaluate a user answer (standalone evaluation)
    
    Supports two formats:
    
    FORMAT 1 - Using question_id (fetches from dataset):
    {
        "question_id": 1,
        "user_answer": "my answer"
    }
    
    FORMAT 2 - Direct payload (manual testing):
    {
        "question": "What is React useState?",
        "expected_answer": "useState is a React Hook...",
        "user_answer": "my answer",
        "keywords": ["react", "hook", "state"]
    }
    """
    
    # Determine which format is being used
    if request.question_id is not None:
        # FORMAT 1: Fetch question from dataset
        try:
            question = dataset.get_question_by_id(request.question_id)
            expected_answer = question.expected_answer
            keywords = question.keywords
        except Exception as e:
            raise HTTPException(
                status_code=404,
                detail=f"Question with id {request.question_id} not found"
            )
    else:
        # FORMAT 2: Use provided data directly
        expected_answer = request.expected_answer
        keywords = request.keywords if request.keywords else []
    
    # Evaluate the answer
    result = engine.evaluate_answer(
        user_answer=request.user_answer,
        expected_answer=expected_answer,
        keywords=keywords
    )
    
    return EvaluationResponse(**result)
