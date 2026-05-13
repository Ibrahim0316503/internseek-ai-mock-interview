# 🚀 Quick Start Guide

Get your AI Mock Interview System running in 5 minutes!

## Prerequisites Check

```bash
# Check Python (need 3.8+)
python --version

# Check Node.js (need 16+)
node --version

# Check pip
pip --version

# Check npm
npm --version
```

If any are missing, install them first:
- Python: https://www.python.org/downloads/
- Node.js: https://nodejs.org/

## Installation

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup (3 steps)

**Step 1: Backend**
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux/Mac
pip install -r requirements.txt
cp .env.example .env
cd ..
```

**Step 2: Frontend**
```bash
cd frontend
npm install
cd ..
```

**Step 3: Verify Dataset**
- Ensure `mock_interview_dataset_2000.xlsx` is in root directory

## Running the Application

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux/Mac
python main.py
```

**Expected Output:**
```
🚀 Initializing AI Mock Interview System...
==================================================
✓ Dataset loaded: 2000 questions
Loading AI model: all-MiniLM-L6-v2...
✓ AI model loaded successfully
==================================================
✓ All services initialized successfully
✓ Server ready on http://0.0.0.0:8000
==================================================
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

**Expected Output:**
```
  VITE v5.0.11  ready in 500 ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

## Access the Application

Open your browser and go to:
```
http://localhost:3000
```

## First Interview

1. **Select Role** - Choose from dropdown (e.g., "Frontend Developer Intern")
2. **Select Level** - Click Beginner, Intermediate, or Expert
3. **Set Questions** - Use slider (5-20 questions)
4. **Start Interview** - Click "Start Interview" button
5. **Answer Questions** - Type your answers
6. **Get Feedback** - See instant AI evaluation
7. **View Results** - Check your performance summary
8. **Dashboard** - Track your progress over time

## Verify Installation

### Check Backend
```bash
curl http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "dataset_loaded": true,
  "total_questions": 2000,
  "ai_model": "all-MiniLM-L6-v2"
}
```

### Check Frontend
Open browser to `http://localhost:3000` - should see landing page

### Check API Docs
Visit `http://localhost:8000/docs` - should see Swagger UI

## Common Issues

### Issue: "Python not found"
**Solution:** Install Python 3.8+ from python.org

### Issue: "Node not found"
**Solution:** Install Node.js 16+ from nodejs.org

### Issue: "Dataset not found"
**Solution:** Ensure `mock_interview_dataset_2000.xlsx` is in root directory

### Issue: "Port 8000 already in use"
**Solution:** 
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Issue: "Port 3000 already in use"
**Solution:** Vite will automatically use next available port (3001, 3002, etc.)

### Issue: "Module not found"
**Solution:** 
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### Issue: "CORS error"
**Solution:** Ensure both backend and frontend are running

### Issue: "Slow first request"
**Solution:** Normal - AI model loads on first request (~5 seconds)

## Testing the System

### Test 1: Create Session
```bash
curl -X POST http://localhost:8000/api/sessions \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user",
    "role": "Frontend Developer Intern",
    "level": "Beginner",
    "num_questions": 5
  }'
```

### Test 2: Get Roles
```bash
curl http://localhost:8000/api/roles
```

### Test 3: Get Questions
```bash
curl "http://localhost:8000/api/questions?role=Frontend%20Developer%20Intern&level=Beginner&limit=5"
```

## File Structure Overview

```
mock-interview-ai/
├── backend/              # Python FastAPI backend
│   ├── app/             # Application code
│   ├── data/            # Session storage
│   └── main.py          # Entry point
├── frontend/            # React frontend
│   └── src/             # Source code
├── mock_interview_dataset_2000.xlsx  # Questions
└── setup.bat/sh         # Setup scripts
```

## Next Steps

1. ✅ Complete setup
2. ✅ Run both servers
3. ✅ Take your first interview
4. 📖 Read [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API details
5. 🏗️ Read [ARCHITECTURE.md](ARCHITECTURE.md) for system design
6. 📚 Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for complete overview

## Development Mode

Both servers support hot reload:
- **Backend:** Auto-reloads on Python file changes
- **Frontend:** Instant HMR on React file changes

## Production Build

### Backend
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend
```bash
cd frontend
npm run build
npm run preview
```

## Stopping the Application

Press `Ctrl+C` in both terminal windows

## Getting Help

1. Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup
2. Check [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for API reference
3. Check terminal error messages
4. Verify all prerequisites are installed

## Success Indicators

✅ Backend shows "Server ready" message
✅ Frontend shows "ready in X ms" message
✅ Browser opens to landing page
✅ Can select role and level
✅ Can start interview
✅ Can submit answers and see feedback

## Performance Tips

- First API call takes ~5 seconds (model loading)
- Subsequent calls are fast (~50ms)
- Keep both terminals open while using
- Use Chrome/Firefox for best experience

## Keyboard Shortcuts

- `Ctrl+C` - Stop server
- `Ctrl+Shift+R` - Hard refresh browser
- `F12` - Open browser dev tools

---

**🎉 You're all set! Start your first mock interview now!**

For detailed documentation, see:
- [README.md](README.md) - Project overview
- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Detailed setup
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference
- [ARCHITECTURE.md](ARCHITECTURE.md) - System architecture
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Complete summary
