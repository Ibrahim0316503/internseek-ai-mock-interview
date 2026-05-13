# AI-Powered Mock Interview System

A full-stack intelligent interview simulation platform that evaluates candidates using semantic AI analysis and keyword matching.

## 🎯 Features

- **Role-Based Interviews**: Select from various tech roles (Frontend, Backend, ML, etc.)
- **Adaptive Difficulty**: Beginner, Intermediate, and Expert levels
- **AI-Powered Evaluation**: Semantic similarity + keyword matching
- **Real-Time Feedback**: Instant scoring with strengths/weaknesses analysis
- **Performance Dashboard**: Track progress and skill development
- **Timer-Based Questions**: Realistic interview pressure simulation

## 🏗️ Architecture

```
mock-interview-ai/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   ├── routes/         # API endpoints
│   │   └── utils/          # Helper functions
│   ├── data/               # Dataset storage
│   └── requirements.txt
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # UI components
│   │   ├── pages/         # Page views
│   │   ├── services/      # API calls
│   │   └── utils/         # Helpers
│   └── package.json
└── README.md
```

## 🚀 Quick Start

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python main.py
```

Backend runs on: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs on: `http://localhost:3000`

## 📊 Evaluation Algorithm

**Final Score = (Semantic Score × 0.7) + (Keyword Score × 0.3)**

- **Semantic Analysis**: Uses Sentence Transformers for meaning comparison
- **Keyword Matching**: Checks presence of key technical terms
- **Feedback Generation**: AI-powered strengths/weaknesses analysis

## 🛠️ Tech Stack

- **Backend**: Python, FastAPI, Sentence Transformers
- **Frontend**: React, Axios, TailwindCSS
- **AI Model**: all-MiniLM-L6-v2 (local semantic similarity)
- **Data**: Excel dataset with 2000+ questions

## 📈 API Endpoints

- `GET /api/roles` - Get available roles
- `GET /api/questions` - Fetch filtered questions
- `POST /api/evaluate` - Evaluate user answer
- `POST /api/sessions` - Create interview session
- `GET /api/sessions/{id}` - Get session results
- `GET /api/dashboard/{user_id}` - User performance dashboard

## 🎓 Dataset Structure

Each question includes:
- Role, Domain, Subdomain, Topic
- Difficulty level and score
- Expected answer and keywords
- Skills tested
- Time limit

## 📝 License

MIT License - Free for educational and commercial use
