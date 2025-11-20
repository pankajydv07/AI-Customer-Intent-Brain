# AI Customer Intent Brain - Deployment Guide

## Deployment Options

### Option 1: Local Development

See `QUICKSTART.md` for local setup instructions.

### Option 2: Docker Deployment

#### Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY backend/ ./backend/
COPY ml/ ./ml/
COPY .env .env

# Train model
RUN python -m ml.intent_classifier.train_intent_model

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Build and Run

```bash
docker build -t ai-intent-brain .
docker run -p 8000:8000 --env-file .env ai-intent-brain
```

### Option 3: Cloud Deployment (AWS/GCP/Azure)

#### AWS Elastic Beanstalk

1. Install EB CLI:
```bash
pip install awsebcli
```

2. Initialize:
```bash
eb init -p python-3.9 ai-intent-brain
```

3. Create environment:
```bash
eb create ai-intent-brain-env
```

4. Deploy:
```bash
eb deploy
```

#### Google Cloud Run

1. Build container:
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/ai-intent-brain
```

2. Deploy:
```bash
gcloud run deploy ai-intent-brain \
  --image gcr.io/PROJECT_ID/ai-intent-brain \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

#### Azure App Service

1. Create web app:
```bash
az webapp create --resource-group myResourceGroup \
  --plan myAppServicePlan \
  --name ai-intent-brain \
  --runtime "PYTHON|3.9"
```

2. Deploy:
```bash
az webapp up --name ai-intent-brain
```

### Option 4: Kubernetes

#### Create Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-intent-brain
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ai-intent-brain
  template:
    metadata:
      labels:
        app: ai-intent-brain
    spec:
      containers:
      - name: api
        image: ai-intent-brain:latest
        ports:
        - containerPort: 8000
        env:
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: api-secrets
              key: openai-key
---
apiVersion: v1
kind: Service
metadata:
  name: ai-intent-brain
spec:
  selector:
    app: ai-intent-brain
  ports:
  - port: 80
    targetPort: 8000
  type: LoadBalancer
```

## Environment Configuration

### Production .env

```env
# Production settings
ENVIRONMENT=production
DEBUG=false
LOG_LEVEL=INFO

# API Keys (use secrets manager in production)
OPENAI_API_KEY=${OPENAI_API_KEY}
SUPABASE_URL=${SUPABASE_URL}
SUPABASE_KEY=${SUPABASE_KEY}

# Server settings
API_HOST=0.0.0.0
API_PORT=8000
```

### Using Secrets Manager

**AWS Secrets Manager:**
```python
import boto3
import json

def get_secret(secret_name):
    client = boto3.client('secretsmanager')
    response = client.get_secret_value(SecretId=secret_name)
    return json.loads(response['SecretString'])
```

**Google Secret Manager:**
```python
from google.cloud import secretmanager

def get_secret(project_id, secret_id):
    client = secretmanager.SecretManagerServiceClient()
    name = f"projects/{project_id}/secrets/{secret_id}/versions/latest"
    response = client.access_secret_version(request={"name": name})
    return response.payload.data.decode("UTF-8")
```

## Database Setup (Supabase)

### 1. Create Supabase Project

1. Go to https://supabase.com
2. Create new project
3. Copy URL and keys to `.env`

### 2. Enable pgvector Extension

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

### 3. Create Tables

```sql
-- Documents table with vector embeddings
CREATE TABLE knowledge_base (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content TEXT NOT NULL,
    embedding VECTOR(1536),
    metadata JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Create index for vector similarity search
CREATE INDEX ON knowledge_base 
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);

-- Conversations table
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Messages table
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID REFERENCES conversations(id),
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    intent TEXT,
    confidence FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

## Monitoring & Logging

### Add Structured Logging

```python
import logging
import json
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_data = {
            'timestamp': datetime.utcnow().isoformat(),
            'level': record.levelname,
            'message': record.getMessage(),
            'module': record.module,
        }
        return json.dumps(log_data)
```

### Health Check Endpoint

Already implemented at `/health` and per-service at:
- `/api/chat/health`
- `/api/intent/health`
- `/api/rag/health`
- `/api/tools/health`

### Use Application Monitoring

**New Relic:**
```bash
pip install newrelic
newrelic-admin run-program uvicorn backend.app.main:app
```

**Datadog:**
```bash
pip install ddtrace
ddtrace-run uvicorn backend.app.main:app
```

## Performance Optimization

### 1. Enable Response Caching

```python
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost")
    FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
```

### 2. Use Connection Pooling

Already implemented in Supabase client.

### 3. Rate Limiting

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/api/chat/")
@limiter.limit("10/minute")
async def chat(request: Request, chat_request: ChatRequest):
    ...
```

## Security Best Practices

1. **Never commit .env file** - Use `.gitignore`
2. **Use HTTPS in production** - Configure SSL/TLS
3. **Enable CORS properly** - Whitelist specific domains
4. **Rate limiting** - Prevent abuse
5. **Input validation** - Already implemented with Pydantic
6. **API authentication** - Add JWT tokens for production
7. **Secrets rotation** - Rotate API keys regularly

## Scaling Considerations

1. **Horizontal Scaling**: Run multiple instances behind load balancer
2. **Database**: Use Supabase connection pooling (pooler.supabase.com)
3. **Caching**: Implement Redis for frequently accessed data
4. **CDN**: Serve static frontend files via CDN
5. **Async Processing**: Use Celery for background tasks

## Maintenance

### Backup Strategy

1. **Database**: Automated Supabase backups
2. **Models**: Version control ML models
3. **Logs**: Archive to S3/GCS

### Monitoring Checklist

- [ ] API response times
- [ ] Error rates
- [ ] LLM API costs
- [ ] Database performance
- [ ] System resources (CPU, memory)

---

**Ready for production deployment!** 🚀
