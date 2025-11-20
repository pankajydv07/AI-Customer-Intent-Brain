# Quick Start Guide

## Prerequisites Check

Before running the application, ensure you have:

1. **Python 3.9+** installed
2. **pip** package manager
3. **API Keys** ready:
   - OpenAI API key (required)
   - Supabase credentials (optional for RAG)

## Step-by-Step Setup

### 1. Install Dependencies

```powershell
cd d:\MLProject
pip install fastapi uvicorn pydantic pydantic-settings python-dotenv openai httpx
pip install numpy scikit-learn pandas
pip install supabase sentence-transformers
```

Or install all at once:

```powershell
pip install -r requirements.txt
```

If you encounter errors, install core packages first:

```powershell
pip install fastapi uvicorn pydantic openai scikit-learn numpy
```

### 2. Configure API Keys

Edit the `.env` file in `d:\MLProject\.env`:

```env
OPENAI_API_KEY=sk-your-actual-openai-key-here
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
```

**IMPORTANT:** Replace placeholder values with your actual API keys!

### 3. Train Intent Model

```powershell
cd d:\MLProject
python -m ml.intent_classifier.train_intent_model
```

You should see output like:
```
Training on 40 examples...
Training completed. Accuracy: 0.8750
Model saved to ml\intent_classifier\model
```

### 4. Start Backend Server

Option A - Using Python directly:
```powershell
cd d:\MLProject\backend
python -m app.main
```

Option B - Using uvicorn:
```powershell
cd d:\MLProject
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### 5. Test the API

Open browser: http://localhost:8000/docs

You'll see the Swagger UI with all API endpoints.

### 6. Open Frontend

**Chat Interface:**
- Open `d:\MLProject\frontend\chat\index.html` in your browser
- Type a message and interact with the AI

**Admin Dashboard:**
- Open `d:\MLProject\frontend\admin\dashboard\index.html`
- Monitor system status, test intents, manage knowledge base

## Common Issues & Solutions

### Issue: Import Error for numpy/scikit-learn

**Solution:**
```powershell
pip install numpy scikit-learn --upgrade
```

### Issue: OpenAI API Error

**Solution:** Check that `.env` file has valid API key:
```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
```

### Issue: CORS Error in Frontend

**Solution:** Make sure backend is running on http://localhost:8000

### Issue: Intent Model Not Found

**Solution:** Run the training script first:
```powershell
python -m ml.intent_classifier.train_intent_model
```

## Testing Endpoints

### 1. Test Health
```powershell
curl http://localhost:8000/health
```

### 2. Test Intent Classification
```powershell
curl -X POST http://localhost:8000/api/intent/classify `
  -H "Content-Type: application/json" `
  -d '{"text": "What is my balance?"}'
```

### 3. Test Chat
```powershell
curl -X POST http://localhost:8000/api/chat/ `
  -H "Content-Type: application/json" `
  -d '{"message": "Show me my transactions", "user_id": "test_user"}'
```

## Running in Production

1. Set environment to production in `.env`:
```env
ENVIRONMENT=production
DEBUG=false
```

2. Use a production server like gunicorn:
```powershell
pip install gunicorn
gunicorn backend.app.main:app --workers 4 --bind 0.0.0.0:8000
```

3. Configure CORS for your frontend domain in `backend/app/main.py`

## Next Steps

1. ✅ Train the intent model
2. ✅ Start the backend server
3. ✅ Open the chat interface
4. ✅ Test with example queries
5. ✅ Use admin dashboard to monitor

## Support

- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health
- Chat Interface: `frontend/chat/index.html`
- Admin Dashboard: `frontend/admin/dashboard/index.html`

---

**Ready to run!** Follow the steps above and your AI Customer Intent Brain will be operational. 🚀
