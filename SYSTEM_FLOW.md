# System Flow Diagrams

## 1. User Journey Flow

```
┌─────────────────────────────────────────────────────────────┐
│                      START APPLICATION                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      HOME PAGE                               │
│  • Select Role (Frontend, Backend, ML, etc.)                │
│  • Select Level (Beginner/Intermediate/Expert)              │
│  • Choose Number of Questions (5-20)                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼ [Click "Start Interview"]
┌─────────────────────────────────────────────────────────────┐
│                  CREATE SESSION (API)                        │
│  • Generate Session ID                                       │
│  • Fetch Random Questions                                    │
│  • Initialize Session State                                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   INTERVIEW PAGE                             │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Question 1 of 10                    Timer: 2:00      │  │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  │  │
│  │                                                         │  │
│  │  Q: What is useState in React?                        │  │
│  │                                                         │  │
│  │  [Answer Textarea]                                     │  │
│  │                                                         │  │
│  │  [Submit Answer]                                       │  │
│  └───────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼ [Submit Answer]
┌─────────────────────────────────────────────────────────────┐
│                  AI EVALUATION (API)                         │
│  • Semantic Analysis (Sentence Transformers)                │
│  • Keyword Matching                                          │
│  • Score Calculation (70% + 30%)                            │
│  • Feedback Generation                                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   FEEDBACK DISPLAY                           │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Your Score: 8.5/10                                   │  │
│  │  Semantic: 8.7  |  Keywords: 8.0                      │  │
│  │                                                         │  │
│  │  ✓ Strengths: Excellent understanding...              │  │
│  │  ⚠ Weaknesses: Missing some concepts...               │  │
│  │  💡 Suggestions: Study these topics...                │  │
│  │                                                         │  │
│  │  [Next Question]                                       │  │
│  └───────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼ [Repeat for all questions]
┌─────────────────────────────────────────────────────────────┐
│                    RESULTS PAGE                              │
│  • Overall Grade (A, B, C, etc.)                            │
│  • Average Score                                             │
│  • Time Spent                                                │
│  • Strong Skills                                             │
│  • Weak Skills                                               │
│  • Question Breakdown                                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼ [View Dashboard]
┌─────────────────────────────────────────────────────────────┐
│                   DASHBOARD PAGE                             │
│  • Total Sessions                                            │
│  • Overall Average                                           │
│  • Progress Chart                                            │
│  • Skills Breakdown                                          │
│  • Strong/Weak Areas                                         │
│  • Recent Sessions                                           │
└─────────────────────────────────────────────────────────────┘
```

## 2. Data Flow Architecture

```
┌──────────────┐
│   Browser    │
│  (React UI)  │
└──────┬───────┘
       │ HTTP Request
       ▼
┌──────────────────────────────────────────────────────────┐
│                    FastAPI Backend                        │
│                                                            │
│  ┌────────────────────────────────────────────────────┐  │
│  │              API Routes Layer                       │  │
│  │  /roles  /questions  /sessions  /evaluate          │  │
│  └────────────────┬───────────────────────────────────┘  │
│                   │                                        │
│  ┌────────────────▼───────────────────────────────────┐  │
│  │           Business Logic Layer                      │  │
│  │                                                      │  │
│  │  ┌──────────────┐  ┌──────────────┐               │  │
│  │  │   Dataset    │  │  Evaluation  │               │  │
│  │  │   Loader     │  │   Engine     │               │  │
│  │  │              │  │              │               │  │
│  │  │ • Filter     │  │ • Semantic   │               │  │
│  │  │ • Search     │  │ • Keywords   │               │  │
│  │  │ • Stats      │  │ • Feedback   │               │  │
│  │  └──────────────┘  └──────────────┘               │  │
│  │                                                      │  │
│  │  ┌──────────────┐  ┌──────────────┐               │  │
│  │  │   Session    │  │  Dashboard   │               │  │
│  │  │   Manager    │  │   Service    │               │  │
│  │  │              │  │              │               │  │
│  │  │ • Create     │  │ • Analytics  │               │  │
│  │  │ • Submit     │  │ • Trends     │               │  │
│  │  │ • Summary    │  │ • Skills     │               │  │
│  │  └──────────────┘  └──────────────┘               │  │
│  └────────────────┬───────────────────────────────────┘  │
│                   │                                        │
│  ┌────────────────▼───────────────────────────────────┐  │
│  │              Data Layer                             │  │
│  │                                                      │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐         │  │
│  │  │  Excel   │  │   JSON   │  │    AI    │         │  │
│  │  │ Dataset  │  │ Sessions │  │  Model   │         │  │
│  │  │          │  │          │  │          │         │  │
│  │  │ 2000+    │  │  File    │  │ Sentence │         │  │
│  │  │Questions │  │  Based   │  │Transform │         │  │
│  │  └──────────┘  └──────────┘  └──────────┘         │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
       │ JSON Response
       ▼
┌──────────────┐
│   Browser    │
│  (React UI)  │
└──────────────┘
```

## 3. Evaluation Algorithm Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    USER SUBMITS ANSWER                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              EVALUATION ENGINE RECEIVES                      │
│  • User Answer                                               │
│  • Expected Answer                                           │
│  • Keywords List                                             │
└────────────────────────┬────────────────────────────────────┘
                         │
         ┌───────────────┴───────────────┐
         │                               │
         ▼                               ▼
┌──────────────────────┐      ┌──────────────────────┐
│  SEMANTIC ANALYSIS   │      │  KEYWORD MATCHING    │
│  (70% Weight)        │      │  (30% Weight)        │
│                      │      │                      │
│  1. Encode User      │      │  1. Normalize Text   │
│     Answer           │      │  2. Find Keywords    │
│  2. Encode Expected  │      │  3. Count Matches    │
│     Answer           │      │  4. Calculate %      │
│  3. Calculate        │      │  5. Scale to 0-10    │
│     Cosine Similarity│      │                      │
│  4. Scale to 0-10    │      │  Matched: [...]      │
│                      │      │  Missing: [...]      │
│  Score: 8.7          │      │  Score: 8.0          │
└──────────┬───────────┘      └──────────┬───────────┘
           │                             │
           └──────────────┬──────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  CALCULATE FINAL SCORE                       │
│                                                               │
│  Final = (Semantic × 0.7) + (Keyword × 0.3)                 │
│  Final = (8.7 × 0.7) + (8.0 × 0.3)                          │
│  Final = 6.09 + 2.4 = 8.49 ≈ 8.5                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  GENERATE FEEDBACK                           │
│                                                               │
│  IF score >= 8:                                              │
│    Strengths = "Excellent understanding..."                  │
│  ELSE IF score >= 6:                                         │
│    Strengths = "Good grasp of main ideas..."                │
│                                                               │
│  IF missing_keywords:                                        │
│    Weaknesses = "Missing key terms: ..."                    │
│                                                               │
│  Suggestions = "Study these topics: ..."                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   RETURN EVALUATION                          │
│  {                                                            │
│    "score": 8.5,                                             │
│    "semantic_score": 8.7,                                    │
│    "keyword_score": 8.0,                                     │
│    "matched_keywords": ["hook", "state"],                   │
│    "missing_keywords": [],                                   │
│    "strengths": "Excellent understanding...",               │
│    "weaknesses": "No major weaknesses",                     │
│    "improvement_suggestions": "Practice with examples..."   │
│  }                                                            │
└─────────────────────────────────────────────────────────────┘
```

## 4. Session Lifecycle

```
┌─────────────────────────────────────────────────────────────┐
│                    SESSION CREATION                          │
│                                                               │
│  POST /api/sessions                                          │
│  {                                                            │
│    "user_id": "user_123",                                    │
│    "role": "Frontend Developer",                            │
│    "level": "Beginner",                                      │
│    "num_questions": 10                                       │
│  }                                                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              GENERATE SESSION ID (UUID)                      │
│              session_id = "abc-123-def-456"                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              FETCH RANDOM QUESTIONS                          │
│  • Filter by role: "Frontend Developer"                     │
│  • Filter by level: "Beginner"                              │
│  • Random sample: 10 questions                              │
│  • Question IDs: [1, 5, 12, 23, ...]                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              CREATE SESSION OBJECT                           │
│  {                                                            │
│    "session_id": "abc-123-def-456",                         │
│    "user_id": "user_123",                                    │
│    "role": "Frontend Developer",                            │
│    "level": "Beginner",                                      │
│    "created_at": "2024-01-15T10:30:00",                     │
│    "questions": [1, 5, 12, 23, ...],                        │
│    "results": [],                                            │
│    "average_score": 0.0,                                     │
│    "status": "in_progress"                                   │
│  }                                                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│         SAVE TO FILE: sessions/abc-123-def-456.json         │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  RETURN SESSION TO USER                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              USER ANSWERS QUESTIONS                          │
│  For each question:                                          │
│    1. Display question                                       │
│    2. User types answer                                      │
│    3. Submit answer                                          │
│    4. Evaluate answer                                        │
│    5. Show feedback                                          │
│    6. Store result                                           │
│    7. Update average_score                                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              ALL QUESTIONS COMPLETED                         │
│  • status = "completed"                                      │
│  • completed_at = current timestamp                          │
│  • Save session                                              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              GENERATE SESSION SUMMARY                        │
│  • Calculate skill performance                               │
│  • Identify strong skills (score >= 7)                      │
│  • Identify weak skills (score < 5)                         │
│  • Calculate total time                                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              DISPLAY RESULTS PAGE                            │
└─────────────────────────────────────────────────────────────┘
```

## 5. Dashboard Data Aggregation

```
┌─────────────────────────────────────────────────────────────┐
│              GET /api/dashboard/{user_id}                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              FETCH ALL USER SESSIONS                         │
│  • Read all JSON files in sessions/                         │
│  • Filter by user_id                                         │
│  • Sort by created_at (newest first)                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              CALCULATE STATISTICS                            │
│                                                               │
│  Total Sessions: count(sessions)                            │
│  Total Questions: sum(len(session.results))                 │
│  Overall Average: mean(all scores)                          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              SKILL BREAKDOWN                                 │
│                                                               │
│  For each result in all sessions:                           │
│    1. Get question by ID                                     │
│    2. Extract skills                                         │
│    3. Group scores by skill                                  │
│    4. Calculate average per skill                           │
│    5. Count questions per skill                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              IDENTIFY STRONG/WEAK AREAS                      │
│                                                               │
│  Strong: skills with average >= 7                           │
│  Weak: skills with average < 5                              │
│  Sort by average score                                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              GENERATE PROGRESS TREND                         │
│                                                               │
│  For each session:                                           │
│    Extract date and average_score                           │
│    Create data point: {date, score}                         │
│  Sort chronologically                                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              COMPILE DASHBOARD DATA                          │
│  {                                                            │
│    "total_sessions": 5,                                      │
│    "total_questions": 50,                                    │
│    "overall_average": 7.5,                                   │
│    "skill_breakdown": [...],                                │
│    "strong_areas": ["React", "JavaScript"],                 │
│    "weak_areas": ["CSS"],                                    │
│    "progress_trend": [...],                                  │
│    "recent_sessions": [...]                                  │
│  }                                                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              RETURN TO FRONTEND                              │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              RENDER CHARTS & STATISTICS                      │
│  • Line chart (progress over time)                          │
│  • Bar chart (skill performance)                            │
│  • Statistics cards                                          │
│  • Strong/weak areas lists                                   │
└─────────────────────────────────────────────────────────────┘
```

## 6. Technology Stack Flow

```
┌─────────────────────────────────────────────────────────────┐
│                      FRONTEND STACK                          │
│                                                               │
│  React 18 ──────────► Component-based UI                    │
│     │                                                         │
│     ├─► React Router ──► Client-side routing                │
│     ├─► TailwindCSS ───► Styling & design                   │
│     ├─► Recharts ──────► Data visualization                 │
│     ├─► Axios ─────────► HTTP requests                      │
│     └─► Lucide React ──► Icons                              │
│                                                               │
│  Vite ──────────────► Build tool & dev server               │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/REST
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      BACKEND STACK                           │
│                                                               │
│  FastAPI ───────────► Web framework                         │
│     │                                                         │
│     ├─► Pydantic ──────► Data validation                    │
│     ├─► Uvicorn ───────► ASGI server                        │
│     └─► CORS ──────────► Cross-origin requests              │
│                                                               │
│  Pandas ────────────► Data manipulation                     │
│  Sentence Transformers ► AI evaluation                      │
│     │                                                         │
│     └─► all-MiniLM-L6-v2 ► Semantic similarity              │
│                                                               │
│  Python 3.8+ ───────► Runtime environment                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                              │
│                                                               │
│  Excel (.xlsx) ─────► Question dataset                      │
│  JSON Files ────────► Session storage                       │
│  LocalStorage ──────► User ID persistence                   │
└─────────────────────────────────────────────────────────────┘
```

---

These diagrams provide a comprehensive visual understanding of how the AI Mock Interview System works from user interaction to data processing and evaluation.
