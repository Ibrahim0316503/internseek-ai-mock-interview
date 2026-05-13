# Setup Guide - AI Mock Interview System

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **pip** (comes with Python)
- **npm** (comes with Node.js)

## Quick Setup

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

### Option 2: Manual Setup

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
- **Windows:** `venv\Scripts\activate`
- **Linux/Mac:** `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create environment file:
```bash
cp .env.example .env
```

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

### Start Backend Server

1. Open Terminal 1
2. Navigate to backend:
```bash
cd backend
```

3. Activate virtual environment:
- **Windows:** `venv\Scripts\activate`
- **Linux/Mac:** `source venv/bin/activate`

4. Start server:
```bash
python main.py
```

Backend will run on: `http://localhost:8000`

### Start Frontend Server

1. Open Terminal 2
2. Navigate to frontend:
```bash
cd frontend
```

3. Start development server:
```bash
npm run dev
```

Frontend will run on: `http://localhost:3000`

### Access Application

Open your browser and navigate to: `http://localhost:3000`

## First Time Setup Notes

### AI Model Download

On first run, the backend will automatically download the Sentence Transformer model (~80MB). This is a one-time process and may take a few minutes depending on your internet connection.

### Dataset

Ensure `mock_interview_dataset_2000.xlsx` is in the root directory. The backend will load this on startup.

## Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError`
- **Solution:** Ensure virtual environment is activated and dependencies are installed

**Problem:** Dataset not found
- **Solution:** Check that `mock_interview_dataset_2000.xlsx` exists in root directory
- Update `DATASET_PATH` in `backend/.env` if needed

**Problem:** Port 8000 already in use
- **Solution:** Change `PORT` in `backend/.env` to another port (e.g., 8001)

### Frontend Issues

**Problem:** `Cannot find module`
- **Solution:** Run `npm install` in frontend directory

**Problem:** Port 3000 already in use
- **Solution:** The dev server will automatically use the next available port

**Problem:** API connection failed
- **Solution:** Ensure backend is running on `http://localhost:8000`

### Common Issues

**CORS Errors:**
- Ensure both frontend and backend are running
- Check that frontend URL is in `CORS_ORIGINS` in `backend/config.py`

**Slow First Request:**
- First API call loads the AI model (one-time delay)
- Subsequent requests will be fast

## Development Mode

### Backend Hot Reload

The backend uses `uvicorn` with `reload=True` for automatic reloading on code changes.

### Frontend Hot Reload

Vite provides instant hot module replacement (HMR) for React components.

## Production Build

### Backend

```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm run build
npm run preview
```

## Environment Variables

### Backend (.env)

```env
PORT=8000
HOST=0.0.0.0
DATASET_PATH=../mock_interview_dataset_2000.xlsx
MODEL_NAME=all-MiniLM-L6-v2
SEMANTIC_WEIGHT=0.7
KEYWORD_WEIGHT=0.3
```

## API Documentation

Once backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Support

For issues or questions:
1. Check this guide
2. Review error messages in terminal
3. Check API documentation at `/docs`
4. Verify all prerequisites are installed

## Next Steps

1. Complete setup
2. Start both servers
3. Open `http://localhost:3000`
4. Select a role and level
5. Start your first mock interview!
