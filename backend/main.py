from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import config
from app.services.dataset_loader import DatasetLoader
from app.services.evaluation_engine import EvaluationEngine
from app.services.session_manager import SessionManager
from app.services.dashboard_service import DashboardService
from app.routes import questions, sessions, evaluation, dashboard, roles
import os

# Initialize FastAPI app
app = FastAPI(
    title="AI Mock Interview System",
    description="Intelligent interview simulation with AI-powered evaluation",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services (global instances)
print("🚀 Initializing AI Mock Interview System...")
print("=" * 50)

# Create data directories
os.makedirs(config.SESSIONS_DIR, exist_ok=True)
os.makedirs(config.USERS_DIR, exist_ok=True)

# Load dataset
dataset_loader = DatasetLoader(config.DATASET_PATH)

# Initialize AI evaluation engine
evaluation_engine = EvaluationEngine(config.MODEL_NAME)
evaluation_engine.set_weights(config.SEMANTIC_WEIGHT, config.KEYWORD_WEIGHT)

# Initialize session manager
session_manager = SessionManager(
    sessions_dir=config.SESSIONS_DIR,
    dataset_loader=dataset_loader,
    evaluation_engine=evaluation_engine
)

# Initialize dashboard service
dashboard_service = DashboardService(
    session_manager=session_manager,
    dataset_loader=dataset_loader
)

print("=" * 50)
print("✓ All services initialized successfully")
print(f"✓ Server ready on http://{config.HOST}:{config.PORT}")
print("=" * 50)

# Include routers
app.include_router(roles.router)
app.include_router(questions.router)
app.include_router(sessions.router)
app.include_router(evaluation.router)
app.include_router(dashboard.router)

@app.get("/")
async def root():
    return {
        "message": "AI Mock Interview System API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "roles": "/api/roles",
            "questions": "/api/questions",
            "sessions": "/api/sessions",
            "evaluation": "/api/evaluate",
            "dashboard": "/api/dashboard/{user_id}",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "dataset_loaded": dataset_loader.df is not None,
        "total_questions": len(dataset_loader.df) if dataset_loader.df is not None else 0,
        "ai_model": config.MODEL_NAME
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=config.HOST,
        port=config.PORT,
        reload=True
    )
