# System Architecture

## Overview

The AI Mock Interview System is a full-stack application with a Python FastAPI backend and React frontend, featuring AI-powered answer evaluation using Sentence Transformers.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend (React)                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │   Home   │  │Interview │  │ Results  │  │Dashboard │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│                         │                                    │
│                    API Service                               │
└────────────────────────┼────────────────────────────────────┘
                         │ HTTP/REST
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                   API Routes                          │  │
│  │  /roles  /questions  /sessions  /evaluate /dashboard │  │
│  └──────────────────────────────────────────────────────┘  │
│                         │                                    │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                Business Logic Layer                   │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐     │  │
│  │  │  Dataset   │  │ Evaluation │  │  Session   │     │  │
│  │  │  Loader    │  │   Engine   │  │  Manager   │     │  │
│  │  └────────────┘  └────────────┘  └────────────┘     │  │
│  │                                                        │  │
│  │  ┌────────────────────────────────────────────────┐  │  │
│  │  │         Dashboard Service                      │  │  │
│  │  └────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
│                         │                                    │
│  ┌──────────────────────────────────────────────────────┐  │
│  │                  Data Layer                           │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐     │  │
│  │  │   Excel    │  │   JSON     │  │     AI     │     │  │
│  │  │  Dataset   │  │  Sessions  │  │   Model    │     │  │
│  │  └────────────┘  └────────────┘  └────────────┘     │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### Frontend Architecture

#### Technology Stack
- **React 18** - UI framework
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **TailwindCSS** - Styling
- **Recharts** - Data visualization
- **Vite** - Build tool

#### Component Structure

```
frontend/src/
├── pages/
│   ├── Home.jsx           # Landing page, session creation
│   ├── Interview.jsx      # Question display, answer submission
│   ├── Results.jsx        # Session results, performance summary
│   └── Dashboard.jsx      # User analytics, progress tracking
├── components/
│   └── Navigation.jsx     # App navigation bar
├── services/
│   └── api.js            # API client, all backend calls
└── App.jsx               # Main app, routing setup
```

#### State Management
- **Local State** - React useState for component-level state
- **URL State** - React Router params for session/user IDs
- **Local Storage** - User ID persistence

### Backend Architecture

#### Technology Stack
- **FastAPI** - Web framework
- **Pandas** - Data manipulation
- **Sentence Transformers** - AI model
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

#### Module Structure

```
backend/
├── app/
│   ├── models/           # Pydantic models
│   │   ├── question.py
│   │   ├── session.py
│   │   ├── evaluation.py
│   │   └── dashboard.py
│   ├── routes/           # API endpoints
│   │   ├── roles.py
│   │   ├── questions.py
│   │   ├── sessions.py
│   │   ├── evaluation.py
│   │   └── dashboard.py
│   └── services/         # Business logic
│       ├── dataset_loader.py
│       ├── evaluation_engine.py
│       ├── session_manager.py
│       └── dashboard_service.py
├── data/                 # Runtime data
│   ├── sessions/         # Session JSON files
│   └── users/            # User data
├── config.py            # Configuration
└── main.py              # Application entry point
```

## Core Services

### 1. Dataset Loader

**Responsibility:** Load and filter questions from Excel dataset

**Key Methods:**
- `load_dataset()` - Load Excel into memory
- `filter_questions()` - Filter by role, level, domain
- `get_question_by_id()` - Retrieve specific question
- `get_stats()` - Dataset statistics

**Data Flow:**
```
Excel File → Pandas DataFrame → Question Objects → API Response
```

### 2. Evaluation Engine

**Responsibility:** AI-powered answer evaluation

**Key Methods:**
- `evaluate_answer()` - Main evaluation function
- `_calculate_semantic_similarity()` - AI-based scoring
- `_calculate_keyword_score()` - Keyword matching
- `_generate_feedback()` - Create feedback messages

**Algorithm:**
```python
# Semantic Similarity (70% weight)
user_embedding = model.encode(user_answer)
expected_embedding = model.encode(expected_answer)
semantic_score = cosine_similarity(user_embedding, expected_embedding) * 10

# Keyword Matching (30% weight)
matched = count_matched_keywords(user_answer, keywords)
keyword_score = (matched / total_keywords) * 10

# Final Score
final_score = (semantic_score * 0.7) + (keyword_score * 0.3)
```

**AI Model:**
- **Model:** all-MiniLM-L6-v2
- **Type:** Sentence Transformer
- **Size:** ~80MB
- **Speed:** ~50ms per evaluation
- **Accuracy:** High semantic understanding

### 3. Session Manager

**Responsibility:** Manage interview sessions and results

**Key Methods:**
- `create_session()` - Initialize new interview
- `submit_answer()` - Process and evaluate answer
- `get_session()` - Retrieve session data
- `get_session_summary()` - Generate summary

**Data Storage:**
```
data/sessions/{session_id}.json
```

**Session Lifecycle:**
```
Create → In Progress → Submit Answers → Completed
```

### 4. Dashboard Service

**Responsibility:** Aggregate user performance data

**Key Methods:**
- `get_dashboard_data()` - Compile all analytics
- Calculate skill breakdowns
- Identify strong/weak areas
- Generate progress trends

**Analytics:**
- Overall average score
- Skill-wise performance
- Progress over time
- Strong/weak area identification

## Data Models

### Question Model
```python
{
  "id": int,
  "role": str,
  "domain": str,
  "subdomain": str,
  "topic": str,
  "level": str,
  "difficulty_score": float,
  "question_type": str,
  "question": str,
  "expected_answer": str,
  "keywords": List[str],
  "skills": List[str],
  "time_limit_sec": int
}
```

### Session Model
```python
{
  "session_id": str,
  "user_id": str,
  "role": str,
  "level": str,
  "created_at": str,
  "completed_at": str,
  "questions": List[int],
  "results": List[QuestionResult],
  "average_score": float,
  "status": str
}
```

### Evaluation Response
```python
{
  "score": float,
  "semantic_score": float,
  "keyword_score": float,
  "matched_keywords": List[str],
  "missing_keywords": List[str],
  "strengths": str,
  "weaknesses": str,
  "improvement_suggestions": str
}
```

## API Communication

### Request Flow

```
User Action → React Component → API Service → FastAPI Route
                                                    ↓
                                            Business Logic
                                                    ↓
                                              Data Layer
                                                    ↓
                                            Response JSON
                                                    ↓
React Component ← API Service ← FastAPI Route ←────┘
```

### Error Handling

**Frontend:**
- Try-catch blocks in API calls
- User-friendly error messages
- Fallback UI states

**Backend:**
- HTTPException for API errors
- Validation with Pydantic
- Detailed error logging

## Performance Considerations

### Backend Optimizations
- **Model Loading:** One-time load on startup
- **Dataset Caching:** Pandas DataFrame in memory
- **Async Operations:** FastAPI async endpoints
- **Efficient Filtering:** Pandas vectorized operations

### Frontend Optimizations
- **Code Splitting:** React lazy loading
- **Memoization:** React.memo for components
- **Debouncing:** Input debouncing where needed
- **Lazy Loading:** Charts loaded on demand

## Security Considerations

### Current Implementation
- CORS configuration
- Input validation (Pydantic)
- No sensitive data exposure

### Production Recommendations
- Add authentication (JWT)
- Rate limiting
- Input sanitization
- HTTPS enforcement
- Environment variable protection

## Scalability

### Current Limitations
- File-based session storage
- Single-instance AI model
- No caching layer

### Scaling Strategies
1. **Database:** Replace JSON files with PostgreSQL/MongoDB
2. **Caching:** Add Redis for session/question caching
3. **Load Balancing:** Multiple backend instances
4. **Model Serving:** Separate AI model service
5. **CDN:** Static asset delivery

## Deployment Architecture

### Development
```
Frontend (Vite Dev Server) :3000
Backend (Uvicorn) :8000
```

### Production
```
Frontend (Nginx) → Static Files
Backend (Gunicorn + Uvicorn) → API
Database (PostgreSQL) → Persistent Storage
Redis → Caching
```

## Monitoring & Logging

### Backend Logging
- Request/response logging
- Error tracking
- Performance metrics

### Frontend Logging
- Error boundaries
- Console logging (dev)
- Analytics integration (production)

## Testing Strategy

### Backend Testing
- Unit tests for services
- Integration tests for API
- Model accuracy testing

### Frontend Testing
- Component testing (Jest)
- E2E testing (Playwright)
- Visual regression testing

## Future Enhancements

1. **Voice Interview Mode**
   - Speech-to-text integration
   - Text-to-speech for questions

2. **Adaptive Questioning**
   - Dynamic difficulty adjustment
   - Personalized question selection

3. **Video Recording**
   - Record interview sessions
   - Facial expression analysis

4. **Collaborative Features**
   - Peer review
   - Mentor feedback

5. **Advanced Analytics**
   - ML-based insights
   - Predictive performance modeling
