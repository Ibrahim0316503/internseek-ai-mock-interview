import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Server
    PORT = int(os.getenv("PORT", 8000))
    HOST = os.getenv("HOST", "0.0.0.0")
    
    # Dataset
    DATASET_PATH = os.getenv("DATASET_PATH", os.path.join(os.path.dirname(__file__), "..", "mock_interview_dataset_2000.xlsx"))
    
    # AI Model
    MODEL_NAME = os.getenv("MODEL_NAME", "all-MiniLM-L6-v2")
    
    # Evaluation weights
    SEMANTIC_WEIGHT = float(os.getenv("SEMANTIC_WEIGHT", 0.7))
    KEYWORD_WEIGHT = float(os.getenv("KEYWORD_WEIGHT", 0.3))
    
    # Data directories
    SESSIONS_DIR = "data/sessions"
    USERS_DIR = "data/users"
    
    # CORS
    CORS_ORIGINS = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
    ]

config = Config()
