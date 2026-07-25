import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Server
    PORT = int(os.getenv("PORT", 8000))
    HOST = os.getenv("HOST", "0.0.0.0")

    # Dataset - absolute path based on config.py location
    _config_dir = Path(__file__).parent.resolve()
    DATASET_PATH = os.getenv(
        "DATASET_PATH",
        str(_config_dir / "data" / "mock_interview_dataset_2000.xlsx")
    )

    # AI Model
    MODEL_NAME = os.getenv("MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")

    # Evaluation weights
    SEMANTIC_WEIGHT = float(os.getenv("SEMANTIC_WEIGHT", 0.7))
    KEYWORD_WEIGHT = float(os.getenv("KEYWORD_WEIGHT", 0.3))

    # Data directories - absolute paths for local, environment-driven for production
    SESSIONS_DIR = os.getenv(
        "SESSIONS_DIR",
        str(_config_dir / "data" / "sessions")
    )
    USERS_DIR = os.getenv(
        "USERS_DIR",
        str(_config_dir / "data" / "users")
    )

    # CORS - environment-driven with local defaults
    _cors_env = os.getenv("CORS_ORIGINS", "")
    _cors_from_env = [
        origin.strip()
        for origin in _cors_env.split(",")
        if origin.strip()
    ] if _cors_env else []

    _default_cors = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
    ]

    CORS_ORIGINS = _cors_from_env if _cors_from_env else _default_cors

config = Config()
