# Railway Deployment Guide - Mock Interview AI Backend

## Overview

This document describes how to deploy the Mock Interview AI FastAPI backend to Railway using GitHub integration and Railpack (Nixpacks).

## Repository Information

- **GitHub Repository**: Your repository containing this codebase
- **Deployment Branch**: `deployment/mock-interview-railway`
- **Railway Root Directory**: `/backend`
- **Backend Location**: `backend/` directory
- **Entry Point**: `backend/main.py`
- **Application Object**: `app`

## Prerequisites

1. Railway account ([railway.app](https://railway.app))
2. GitHub repository with the `deployment/mock-interview-railway` branch
3. Repository pushed to GitHub

## Deployment Configuration

### Railway Configuration File

The backend includes `railway.json` at `/backend/railway.json` with the following configuration:

```json
{
  "$schema": "https://railway.com/railway.schema.json",
  "build": {
    "builder": "RAILPACK",
    "buildCommand": "python -m pip install --upgrade pip && python -m pip install --no-cache-dir torch==2.2.0 --index-url https://download.pytorch.org/whl/cpu && python -m pip install --no-cache-dir -r requirements.txt"
  },
  "deploy": {
    "startCommand": "python -m uvicorn main:app --host 0.0.0.0 --port $PORT --workers 1",
    "healthcheckPath": "/health",
    "healthcheckTimeout": 600,
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 3
  }
}
```

### Python Version

Python version is pinned using `backend/.python-version` file:
```
3.12.3
```

## Railway Setup Steps

### Step 1: Create New Railway Project

1. Log in to Railway dashboard
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Authorize Railway to access your GitHub account
5. Select your repository
6. Select the `deployment/mock-interview-railway` branch
7. **IMPORTANT**: In service settings, set **Root Directory** to `/backend`
   - This tells Railway to build and deploy from the backend directory
   - Railpack will detect Python from `main.py` and `requirements.txt` in `/backend`

### Step 2: Configure Persistent Volume

**CRITICAL**: Session data and AI model cache require persistent storage.

1. In Railway project dashboard, click "Add Volume"
2. **Mount Path**: `/data`
3. **Recommended Size**: At least 1 GB (for model cache + sessions)

⚠️ **WARNING**: Files outside the mounted volume (`/data`) are NOT persistent and will be lost on redeployment.

### Step 3: Configure Environment Variables

Navigate to your service's "Variables" section and add:

#### Required Variables

```bash
# AI Model Configuration
MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2

# Data Directories (using persistent volume)
SESSIONS_DIR=/data/sessions
USERS_DIR=/data/users

# Hugging Face Model Cache (using persistent volume)
HF_HOME=/data/huggingface

# CORS Origins - MUST include your deployed InternSeek frontend domain
CORS_ORIGINS=https://your-internseek-frontend.railway.app
```

#### Optional Variables

```bash
# Evaluation Weights (defaults shown)
SEMANTIC_WEIGHT=0.7
KEYWORD_WEIGHT=0.3

# Dataset Path (uses default if not specified)
# DATASET_PATH=/app/backend/data/mock_interview_dataset_2000.xlsx
```

#### Railway-Provided Variables

Railway automatically provides:
- `PORT`: The port your application should listen on

### Step 4: Configure CORS for Production

After deploying the InternSeek frontend, update the `CORS_ORIGINS` variable to include your production frontend domain:

```bash
CORS_ORIGINS=https://your-internseek-frontend.railway.app,https://www.your-custom-domain.com
```

**IMPORTANT**: 
- Use comma-separated values without spaces
- Do NOT use wildcard `*` (incompatible with credentials)
- Include the full `https://` protocol
- Do NOT include trailing slashes

### Step 5: Deploy

1. Railway will automatically deploy on push to the configured branch
2. Monitor deployment logs in Railway dashboard
3. First deployment will download the AI model (~175 MB) - this is normal and takes 2-5 minutes

### Step 6: Verify Deployment

Once deployed, Railway will provide a public URL. Verify the deployment:

#### Health Check
```
GET https://your-service.railway.app/health
```

Expected response:
```json
{
  "status": "healthy"
}
```

#### API Documentation
```
GET https://your-service.railway.app/docs
```

Opens interactive Swagger UI documentation.

#### Test Endpoints

```bash
# Get available roles
GET https://your-service.railway.app/api/roles/

# Get questions statistics
GET https://your-service.railway.app/api/questions/stats/overview
```

## Resource Requirements

### Recommended Configuration

- **RAM**: Minimum 1 GB (recommended 2 GB)
  - FastAPI: ~100 MB
  - SentenceTransformer model: ~400-500 MB
  - Overhead: ~100-200 MB

- **CPU**: 1 vCPU sufficient for single-instance deployment

- **Workers**: 1 worker only
  - Each worker loads a separate copy of the AI model
  - Multiple workers would multiply RAM usage

- **Disk**: Persistent volume minimum 1 GB
  - Model cache: ~175 MB
  - Session data: grows with usage

### Healthcheck Configuration

- **Path**: `/health`
- **Timeout**: 600 seconds (10 minutes)
  - Generous timeout for initial model loading
  - Subsequent requests are fast (<100ms)

## Architecture Notes

### Single-Instance Deployment

This is a **Final Year Project deployment** configured for single-instance operation:

- ✅ Uses Railway persistent volume for session storage
- ✅ JSON file-based session management
- ✅ Suitable for demonstration and evaluation purposes
- ✅ Supports concurrent users via async FastAPI

⚠️ **Scaling Limitations**:
- JSON file storage is NOT suitable for multi-instance horizontal scaling
- Before scaling to multiple instances, migrate session storage to MongoDB Atlas
- The InternSeek main portal already uses MongoDB Atlas

### Data Persistence

**Persistent (survives redeployment)**:
- `/data/sessions/` - Session JSON files
- `/data/users/` - User data files
- `/data/huggingface/` - Downloaded AI model cache

**Ephemeral (lost on redeployment)**:
- Application code (redeployed from GitHub)
- `/app/` directory (except mounted volumes)
- Logs (use Railway's logging service)

### AI Model Loading

- Model downloads on first startup from Hugging Face Hub
- Cached in `/data/huggingface/` for subsequent deployments
- Model name: `sentence-transformers/all-MiniLM-L6-v2`
- Size: ~80 MB download, ~175 MB disk after extraction

## Troubleshooting

### Deployment Fails with "Out of Memory"

**Solution**: Increase RAM allocation to at least 1 GB, recommended 2 GB.

### Model Download Timeout

**Symptom**: Deployment fails during model loading.

**Solutions**:
1. Check healthcheck timeout is set to 600 seconds
2. Verify `HF_HOME=/data/huggingface` is set
3. Check persistent volume is mounted at `/data`

### CORS Errors from Frontend

**Symptom**: Frontend shows CORS policy errors.

**Solutions**:
1. Verify `CORS_ORIGINS` includes your frontend domain
2. Check frontend domain matches exactly (https vs http, trailing slash)
3. Ensure `allow_credentials=True` is enabled (already configured)

### Sessions Not Persisting

**Symptom**: Sessions disappear after redeployment.

**Solutions**:
1. Verify persistent volume is mounted at `/data`
2. Check `SESSIONS_DIR=/data/sessions` is set
3. Verify volume has sufficient space

### Health Check Fails

**Symptom**: Railway shows service as unhealthy.

**Solutions**:
1. Check logs for startup errors
2. Verify dataset file exists: `backend/data/mock_interview_dataset_2000.xlsx`
3. Check Python version is 3.12.3
4. Verify all dependencies installed correctly

## Monitoring and Logs

### View Logs

Railway dashboard → Your service → Logs tab

### Key Log Messages

**Successful Startup**:
```
Loading dataset from: /app/backend/data/mock_interview_dataset_2000.xlsx
Dataset loaded successfully: 960 questions, 8 roles
Loading AI model: sentence-transformers/all-MiniLM-L6-v2...
Model loaded successfully
Application startup complete
Uvicorn running on http://0.0.0.0:PORT
```

**Model Cache Hit** (subsequent deployments):
```
Using cached model from /data/huggingface/...
```

## Cost Estimation

Railway pricing is based on usage. For this application:

- **Development**: Hobby plan (free tier possible with limits)
- **Production**: Pro plan recommended
- **Estimated monthly cost**: $5-10 USD for light usage

Actual cost depends on:
- CPU and RAM usage
- Network bandwidth
- Storage volume size
- Number of requests

## Integration with InternSeek Frontend

Update your InternSeek React frontend to use the Railway backend URL:

```javascript
// frontend/src/services/api.js
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'https://your-service.railway.app';
```

Set environment variable in your frontend deployment:
```
VITE_API_BASE_URL=https://your-service.railway.app
```

## Security Considerations

### Current Security Posture

- ✅ CORS configured for specific origins
- ✅ Environment-based configuration
- ✅ No hard-coded credentials
- ⚠️ No authentication/authorization (suitable for FYP evaluation)

### Production Recommendations

For production use beyond Final Year Project evaluation:

1. **Add Authentication**:
   - Implement JWT-based authentication
   - Integrate with InternSeek user authentication

2. **Rate Limiting**:
   - Add rate limiting to prevent abuse
   - Use middleware like `slowapi`

3. **HTTPS Only**:
   - Railway provides HTTPS by default ✅
   - Ensure frontend also uses HTTPS

4. **Session Security**:
   - Migrate to MongoDB Atlas (already used by InternSeek)
   - Add session encryption

5. **Input Validation**:
   - Already implemented via Pydantic models ✅
   - Consider additional sanitization

## Maintenance

### Update Deployment

1. Push changes to `deployment/mock-interview-railway` branch
2. Railway automatically rebuilds and redeploys
3. Persistent data in `/data/` is preserved

### Manual Redeploy

Railway dashboard → Your service → "Deploy" → "Redeploy"

### View Metrics

Railway dashboard → Your service → "Metrics" tab

- CPU usage
- Memory usage
- Network traffic
- Request rate

## Support and Contact

For Railway-specific issues:
- [Railway Documentation](https://docs.railway.app)
- [Railway Discord](https://discord.gg/railway)

For application issues:
- Check application logs in Railway dashboard
- Review backend code in `backend/` directory
- Consult API documentation at `/docs` endpoint

## Rollback Procedure

If a deployment fails:

1. Railway dashboard → Your service → "Deployments"
2. Find last successful deployment
3. Click "Redeploy" on that deployment
4. Verify health check passes

## Future Improvements

### Before Multi-Instance Scaling

- [ ] Migrate session storage to MongoDB Atlas
- [ ] Implement Redis for session caching
- [ ] Add load balancer configuration
- [ ] Configure sticky sessions (if needed)

### Performance Optimization

- [ ] Add Redis caching for frequent queries
- [ ] Implement response compression
- [ ] Add CDN for static assets (if any)
- [ ] Optimize model loading (preload, shared memory)

### Monitoring

- [ ] Add application performance monitoring (APM)
- [ ] Implement custom metrics
- [ ] Set up alerting for errors
- [ ] Add request tracing

---

**Document Version**: 1.0  
**Last Updated**: 2026-07-25  
**Target Railway Region**: Any (model downloads work globally)  
**Python Version**: 3.12.3  
**FastAPI Version**: 0.109.0
