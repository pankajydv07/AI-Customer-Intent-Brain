# AI Customer Intent Brain

> Intelligent customer support system with intent classification, RAG-powered knowledge retrieval, and automated tool execution.

## 🧠 Overview

AI Customer Intent Brain is a comprehensive AI-powered customer service platform that combines:

- **Intent Classification**: Automatically identifies customer intent from messages
- **RAG (Retrieval Augmented Generation)**: Retrieves relevant context from knowledge base
- **Tool Execution**: Executes fintech operations (balance checks, transactions, payments, etc.)
- **LLM Orchestration**: Generates intelligent responses using GPT models

## 🚀 Features

### Core Capabilities

- ✅ **8 Intent Categories**: Account inquiry, transactions, payments, loans, card management, complaints, and more
- ✅ **5 Fintech Tools**: Balance check, transaction history, payment processing, loan eligibility, card blocking
- ✅ **Vector Search**: Semantic search using OpenAI embeddings + Supabase pgvector
- ✅ **Real-time Chat**: Modern web interface with typing indicators and intent visualization
- ✅ **Admin Dashboard**: Monitor system health, test intents, manage knowledge base
- ✅ **RESTful API**: Fully documented FastAPI backend with Swagger UI

### Technologies

**Backend:**
- FastAPI (Python web framework)
- OpenAI GPT-3.5 (LLM)
- scikit-learn (Intent classification)
- Supabase (Vector database with pgvector)
- OpenAI Embeddings (text-embedding-3-small)

**Frontend:**
- HTML5 + CSS3 (Modern responsive design)
- Vanilla JavaScript (No frameworks)
- Dark theme with glassmorphism effects

## 📁 Project Structure

```
MLProject/
├── backend/
│   └── app/
│       ├── main.py              # FastAPI application
│       ├── config.py            # Configuration & environment
│       ├── db.py                # Supabase database interface
│       ├── models/
│       │   └── schemas.py       # Pydantic models
│       ├── routers/
│       │   ├── chat.py          # Chat endpoints
│       │   ├── intent.py        # Intent classification
│       │   ├── rag.py           # RAG endpoints
│       │   └── tools.py         # Tool execution
│       └── services/
│           ├── intent_service.py    # Intent classification
│           ├── embedding_service.py # OpenAI embeddings
│           ├── rag_service.py       # RAG operations
│           ├── fintech_tools.py     # Fintech tools
│           └── orchestrator.py      # LLM orchestration
├── ml/
│   └── intent_classifier/
│       ├── train_intent_model.py    # Training script
│       └── model/                   # Trained models
├── frontend/
│   ├── chat/
│   │   ├── index.html           # Chat interface
│   │   ├── styles.css           # Modern CSS
│   │   └── chat.js              # Chat logic
│   └── admin/
│       └── dashboard/
│           ├── index.html       # Admin dashboard
│           ├── dashboard.css    # Dashboard styles
│           └── dashboard.js     # Dashboard logic
├── .env                         # Environment variables
├── .env.example                 # Environment template
└── requirements.txt             # Python dependencies
```

## ⚙️ Setup Instructions

### Prerequisites

- Python 3.9+
- pip
- OpenAI API key
- Supabase account (optional, for vector database)

### 1. Clone & Install

```bash
cd d:\MLProject
pip install -r requirements.txt
```

### 2. Configure Environment

Edit `.env` file with your API keys:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Supabase Configuration (for RAG)
SUPABASE_URL=your_supabase_url_here
SUPABASE_KEY=your_supabase_key_here
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key_here

# Application Settings
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=INFO
API_HOST=0.0.0.0
API_PORT=8000
```

**Note:** User should fill in real values before running.

### 3. Train Intent Model

```bash
cd d:\MLProject
python -m ml.intent_classifier.train_intent_model
```

This will:
- Create sample training data
- Train the intent classifier
- Save model to `ml/intent_classifier/model/`

### 4. Run Backend Server

```bash
cd d:\MLProject\backend
python -m app.main
```

Or using uvicorn:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Server will start at: `http://localhost:8000`

API documentation: `http://localhost:8000/docs`

### 5. Open Frontend

**Chat Interface:**
```
file:///d:/MLProject/frontend/chat/index.html
```

**Admin Dashboard:**
```
file:///d:/MLProject/frontend/admin/dashboard/index.html
```

## 🎯 Usage

### Chat Interface

1. Open `frontend/chat/index.html`
2. Type a message or use quick actions
3. View detected intent and confidence
4. See AI response with tool results

**Example queries:**
- "What is my account balance?"
- "Show me my recent transactions"
- "I want to make a payment"
- "I lost my credit card"

### Admin Dashboard

1. Open `frontend/admin/dashboard/index.html`
2. View system status and metrics
3. Test intent classification
4. Manage knowledge base (ingest/search documents)

## 🔌 API Endpoints

### Chat
- `POST /api/chat/` - Main chat endpoint
- `GET /api/chat/health` - Chat service health

### Intent
- `POST /api/intent/classify` - Classify intent
- `GET /api/intent/intents` - List all intents
- `GET /api/intent/health` - Intent service health

### RAG
- `POST /api/rag/ingest` - Ingest documents
- `POST /api/rag/search` - Search documents
- `POST /api/rag/embeddings` - Generate embeddings
- `GET /api/rag/health` - RAG service health

### Tools
- `POST /api/tools/execute` - Execute tool
- `GET /api/tools/list` - List all tools
- `GET /api/tools/health` - Tools service health

### General
- `GET /` - API info
- `GET /health` - System health

Full API documentation: http://localhost:8000/docs

## 🧪 Testing

### Test Intent Classification

```bash
curl -X POST "http://localhost:8000/api/intent/classify" \
  -H "Content-Type: application/json" \
  -d '{"text": "What is my balance?"}'
```

### Test Chat

```bash
curl -X POST "http://localhost:8000/api/chat/" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Show me my recent transactions",
    "user_id": "test_user"
  }'
```

### Test Tool Execution

```bash
curl -X POST "http://localhost:8000/api/tools/execute" \
  -H "Content-Type: application/json" \
  -d '{
    "tool_name": "get_account_balance",
    "parameters": {"user_id": "test_user"}
  }'
```

## 🎨 Design Principles

1. **Modular Architecture**: Clear separation of routers, services, and models
2. **Production-Ready**: Proper error handling, logging, and configuration
3. **Security**: No hardcoded secrets, environment-based configuration
4. **Supabase MCP**: All database operations via MCP protocol
5. **Modern UI**: Dark theme, gradients, animations, responsive design

## 📊 Intent Categories

- `account_inquiry` - Account information requests
- `transaction_history` - Transaction inquiries
- `payment_request` - Payment processing
- `balance_check` - Balance inquiries
- `loan_inquiry` - Loan information
- `card_management` - Card operations
- `complaint` - Customer complaints
- `general_question` - General inquiries

## 🔧 Available Tools

1. **get_account_balance** - Retrieve account balance
2. **get_transaction_history** - Fetch recent transactions
3. **process_payment** - Execute payments
4. **check_loan_eligibility** - Check loan eligibility
5. **block_card** - Block credit/debit card

## 🚧 Next Steps

- [ ] Add conversation history storage
- [ ] Implement authentication
- [ ] Add email interface
- [ ] Create analytics dashboard
- [ ] Deploy to production
- [ ] Add more fintech tools
- [ ] Expand intent categories
- [ ] Improve RAG retrieval

## 📝 License

This project is built autonomously as a demonstration of AI-powered customer service.

## 👨‍💻 Architecture

```
User Message
    ↓
Intent Classification (scikit-learn)
    ↓
RAG Retrieval (OpenAI Embeddings + Supabase pgvector)
    ↓
Tool Execution (Fintech APIs)
    ↓
LLM Response Generation (GPT-3.5)
    ↓
Response to User
```

## 🎯 Key Files

- `backend/app/main.py` - FastAPI application entry
- `backend/app/services/orchestrator.py` - Main orchestration logic
- `ml/intent_classifier/train_intent_model.py` - Intent training
- `frontend/chat/index.html` - Chat UI
- `frontend/admin/dashboard/index.html` - Admin UI

---

**Built autonomously with production-level code quality** 🚀
