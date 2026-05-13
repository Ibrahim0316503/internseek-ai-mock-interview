# API Documentation

## Base URL
```
http://localhost:8000/api
```

## Endpoints

### 1. Roles & Metadata

#### Get All Roles
```http
GET /api/roles
```

**Response:**
```json
[
  "Frontend Developer Intern",
  "Backend Developer",
  "ML Engineer",
  ...
]
```

#### Get All Levels
```http
GET /api/roles/levels
```

**Response:**
```json
["Beginner", "Intermediate", "Expert"]
```

#### Get All Domains
```http
GET /api/roles/domains
```

**Response:**
```json
["Web Development", "AI", "Cyber Security", ...]
```

---

### 2. Questions

#### Get Filtered Questions
```http
GET /api/questions?role={role}&level={level}&limit={limit}
```

**Query Parameters:**
- `role` (optional): Filter by role
- `level` (optional): Filter by difficulty level
- `domain` (optional): Filter by domain
- `question_type` (optional): Filter by question type
- `limit` (optional): Number of questions (default: 10)

**Response:**
```json
[
  {
    "id": 1,
    "role": "Frontend Developer Intern",
    "domain": "Web Development",
    "subdomain": "React",
    "topic": "Hooks",
    "level": "Beginner",
    "difficulty_score": 3.5,
    "question_type": "Conceptual",
    "question": "What is useState in React?",
    "expected_answer": "useState is a Hook that...",
    "keywords": ["hook", "state", "react"],
    "skills": ["React", "JavaScript"],
    "time_limit_sec": 120
  }
]
```

#### Get Question by ID
```http
GET /api/questions/{question_id}
```

**Response:** Single question object

#### Get Dataset Statistics
```http
GET /api/questions/stats/overview
```

**Response:**
```json
{
  "total_questions": 2000,
  "roles": [...],
  "levels": [...],
  "domains": [...],
  "question_types": [...]
}
```

---

### 3. Sessions

#### Create Interview Session
```http
POST /api/sessions
```

**Request Body:**
```json
{
  "user_id": "user_123",
  "role": "Frontend Developer Intern",
  "level": "Beginner",
  "num_questions": 10
}
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "user_id": "user_123",
  "role": "Frontend Developer Intern",
  "level": "Beginner",
  "created_at": "2024-01-15T10:30:00",
  "questions": [1, 5, 12, ...],
  "results": [],
  "average_score": 0.0,
  "status": "in_progress"
}
```

#### Get Session Details
```http
GET /api/sessions/{session_id}
```

**Response:** Session object with all details

#### Submit Answer
```http
POST /api/sessions/{session_id}/submit
```

**Request Body:**
```json
{
  "session_id": "uuid-here",
  "question_id": 1,
  "user_answer": "useState is a React Hook that allows...",
  "time_taken": 85
}
```

**Response:**
```json
{
  "question_id": 1,
  "question": "What is useState in React?",
  "user_answer": "useState is a React Hook that allows...",
  "score": 8.5,
  "time_taken": 85,
  "feedback": {
    "score": 8.5,
    "semantic_score": 8.7,
    "keyword_score": 8.0,
    "matched_keywords": ["hook", "state", "react"],
    "missing_keywords": [],
    "strengths": "Excellent understanding of the concept",
    "weaknesses": "No major weaknesses identified",
    "improvement_suggestions": "Practice explaining concepts with examples"
  }
}
```

#### Get Session Summary
```http
GET /api/sessions/{session_id}/summary
```

**Response:**
```json
{
  "session_id": "uuid-here",
  "average_score": 7.5,
  "total_questions": 10,
  "completed_questions": 10,
  "strong_skills": ["React", "JavaScript"],
  "weak_skills": ["CSS"],
  "time_spent": 850
}
```

#### Get User Sessions
```http
GET /api/sessions/user/{user_id}
```

**Response:** Array of session objects

---

### 4. Evaluation

#### Evaluate Answer (Standalone)
```http
POST /api/evaluate
```

**Request Body:**
```json
{
  "question_id": 1,
  "user_answer": "Your answer here",
  "expected_answer": "Expected answer here",
  "keywords": ["keyword1", "keyword2"]
}
```

**Response:**
```json
{
  "score": 7.5,
  "semantic_score": 7.8,
  "keyword_score": 7.0,
  "matched_keywords": ["keyword1"],
  "missing_keywords": ["keyword2"],
  "strengths": "Good understanding...",
  "weaknesses": "Missing some concepts...",
  "improvement_suggestions": "Study these topics..."
}
```

---

### 5. Dashboard

#### Get User Dashboard
```http
GET /api/dashboard/{user_id}
```

**Response:**
```json
{
  "user_id": "user_123",
  "total_sessions": 5,
  "total_questions": 50,
  "overall_average": 7.5,
  "skill_breakdown": [
    {
      "skill": "React",
      "average_score": 8.5,
      "questions_attempted": 15
    }
  ],
  "recent_sessions": [
    {
      "session_id": "uuid",
      "role": "Frontend Developer",
      "level": "Beginner",
      "date": "2024-01-15T10:30:00",
      "score": 7.5,
      "questions": 10
    }
  ],
  "progress_trend": [
    {"date": "2024-01-15", "score": 7.5}
  ],
  "strong_areas": ["React", "JavaScript"],
  "weak_areas": ["CSS"]
}
```

---

## Error Responses

All endpoints return standard HTTP status codes:

- `200` - Success
- `400` - Bad Request
- `404` - Not Found
- `500` - Internal Server Error

**Error Response Format:**
```json
{
  "detail": "Error message here"
}
```

---

## Evaluation Algorithm

### Score Calculation

```
Final Score = (Semantic Score × 0.7) + (Keyword Score × 0.3)
```

**Semantic Score (0-10):**
- Uses Sentence Transformers (all-MiniLM-L6-v2)
- Calculates cosine similarity between user answer and expected answer
- Converted to 0-10 scale

**Keyword Score (0-10):**
- Percentage of required keywords found in user answer
- Uses word boundary matching for accuracy

### Feedback Generation

**Strengths:**
- Generated based on semantic score and matched keywords
- Highlights what the user did well

**Weaknesses:**
- Identifies missing concepts and keywords
- Points out areas lacking depth

**Improvement Suggestions:**
- Actionable recommendations
- Topics to study based on missing keywords

---

## Rate Limiting

Currently no rate limiting is implemented. For production use, consider adding rate limiting middleware.

---

## Authentication

Currently no authentication is required. User identification is based on `user_id` parameter. For production, implement proper authentication (JWT, OAuth, etc.).

---

## CORS

Allowed origins are configured in `backend/config.py`:
```python
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3000",
]
```

Add your production domain before deployment.
