# API Documentation - AI Customer Intent Brain

## Base URL

```
http://localhost:8000
```

## Authentication

Currently no authentication required for development.

For production, implement JWT tokens:

```python
Authorization: Bearer {token}
```

---

## Endpoints

### General

#### GET /

Health check and API information.

**Response:**
```json
{
  "message": "AI Customer Intent Brain API",
  "status": "running",
  "version": "1.0.0",
  "environment": "development"
}
```

#### GET /health

System health check.

**Response:**
```json
{
  "status": "healthy",
  "environment": "development",
  "debug": true
}
```

---

### Chat Endpoints

#### POST /api/chat/

Main chat endpoint for customer interactions.

**Request:**
```json
{
  "message": "What is my account balance?",
  "conversation_id": "optional-uuid",
  "user_id": "user123",
  "metadata": {}
}
```

**Response:**
```json
{
  "message": "Your current account balance is $5,432.76 USD...",
  "intent": {
    "intent": "balance_check",
    "confidence": 0.95,
    "metadata": {}
  },
  "rag_context": {
    "documents": ["Balance inquiry information..."],
    "sources": ["doc-uuid-1"],
    "relevance_scores": [0.87]
  },
  "tool_results": [
    {
      "tool_name": "get_account_balance",
      "success": true,
      "result": {
        "balance": 5432.76,
        "currency": "USD",
        "account_id": "ACC123"
      }
    }
  ],
  "conversation_id": "conv-uuid",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### GET /api/chat/health

Chat service health check.

**Response:**
```json
{
  "status": "healthy",
  "intent_service": true,
  "rag_service": true,
  "llm_client": true
}
```

---

### Intent Classification

#### POST /api/intent/classify

Classify intent of text.

**Request:**
```json
{
  "text": "I want to make a payment"
}
```

**Response:**
```json
{
  "intent": "payment_request",
  "confidence": 0.92,
  "metadata": {}
}
```

#### GET /api/intent/intents

List all available intent categories.

**Response:**
```json
{
  "intents": [
    "account_inquiry",
    "transaction_history",
    "payment_request",
    "balance_check",
    "loan_inquiry",
    "card_management",
    "complaint",
    "general_question"
  ],
  "count": 8
}
```

#### GET /api/intent/health

Intent service health.

---

### RAG (Retrieval Augmented Generation)

#### POST /api/rag/ingest

Ingest documents into knowledge base.

**Request:**
```json
{
  "documents": [
    "Our bank offers personal loans with rates from 3.5% to 12.5%...",
    "To block a card, call customer service or use the mobile app..."
  ],
  "metadata": [
    {"category": "loans", "source": "policy_doc"},
    {"category": "cards", "source": "help_center"}
  ],
  "collection_name": "knowledge_base"
}
```

**Response:**
```json
{
  "num_documents": 2,
  "collection_name": "knowledge_base",
  "success": true,
  "message": "Successfully ingested 2 documents"
}
```

#### POST /api/rag/search

Search knowledge base for similar documents.

**Query Parameters:**
- `query` (string, required): Search query
- `limit` (int, optional): Max results (default: 5)
- `collection` (string, optional): Collection name (default: "knowledge_base")

**Example:**
```
GET /api/rag/search?query=loan%20rates&limit=3
```

**Response:**
```json
{
  "documents": [
    "Our bank offers personal loans with rates from 3.5%...",
    "Loan eligibility depends on credit score..."
  ],
  "sources": ["doc-uuid-1", "doc-uuid-2"],
  "relevance_scores": [0.89, 0.76]
}
```

#### POST /api/rag/embeddings

Generate embeddings for texts (utility endpoint).

**Request:**
```json
{
  "texts": [
    "What is my balance?",
    "Show transactions"
  ]
}
```

**Response:**
```json
{
  "embeddings": [
    [0.12, -0.34, 0.56, ...],
    [0.23, -0.45, 0.67, ...]
  ],
  "model": "text-embedding-3-small"
}
```

---

### Tools

#### POST /api/tools/execute

Execute a fintech tool directly.

**Request:**
```json
{
  "tool_name": "get_account_balance",
  "parameters": {
    "user_id": "user123",
    "account_id": "ACC123"
  },
  "user_id": "user123"
}
```

**Response:**
```json
{
  "tool_name": "get_account_balance",
  "success": true,
  "result": {
    "user_id": "user123",
    "account_id": "ACC123",
    "balance": 5432.76,
    "currency": "USD",
    "available_balance": 5432.76,
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

#### Available Tools:

1. **get_account_balance**
   - Parameters: `user_id`, `account_id` (optional)
   
2. **get_transaction_history**
   - Parameters: `user_id`, `account_id` (optional), `limit` (optional)
   
3. **process_payment**
   - Parameters: `user_id`, `recipient`, `amount`, `currency`, `description` (optional)
   
4. **check_loan_eligibility**
   - Parameters: `user_id`, `loan_amount`, `loan_type`
   
5. **block_card**
   - Parameters: `user_id`, `card_id`, `reason`

#### GET /api/tools/list

List all available tools.

**Response:**
```json
{
  "tools": [
    "get_account_balance",
    "get_transaction_history",
    "process_payment",
    "check_loan_eligibility",
    "block_card"
  ],
  "count": 5
}
```

---

## Intent Types

| Intent | Description | Example Queries |
|--------|-------------|----------------|
| `account_inquiry` | Account information requests | "What is my account status?" |
| `transaction_history` | Transaction inquiries | "Show my recent transactions" |
| `payment_request` | Payment processing | "I want to make a payment" |
| `balance_check` | Balance inquiries | "Check my balance" |
| `loan_inquiry` | Loan information | "I need a personal loan" |
| `card_management` | Card operations | "I lost my credit card" |
| `complaint` | Customer complaints | "I have a complaint" |
| `general_question` | General inquiries | "What are your hours?" |

---

## Error Responses

### 400 Bad Request

```json
{
  "detail": "Validation error: message field is required"
}
```

### 404 Not Found

```json
{
  "detail": "Tool 'unknown_tool' not found"
}
```

### 500 Internal Server Error

```json
{
  "detail": "Error processing request: ..."
}
```

---

## Rate Limits

Development: No limits

Production (recommended):
- Chat: 10 requests/minute per user
- Intent: 100 requests/minute
- RAG Ingest: 10 documents/minute
- Tools: 20 requests/minute

---

## Interactive Documentation

Visit http://localhost:8000/docs for Swagger UI with:
- Interactive API testing
- Request/response schemas
- Authentication testing
- Code examples

---

## Code Examples

### Python

```python
import requests

# Chat
response = requests.post(
    "http://localhost:8000/api/chat/",
    json={
        "message": "What is my balance?",
        "user_id": "user123"
    }
)
print(response.json())

# Classify Intent
response = requests.post(
    "http://localhost:8000/api/intent/classify",
    json={"text": "Show my transactions"}
)
print(response.json())
```

### JavaScript

```javascript
// Chat
const response = await fetch('http://localhost:8000/api/chat/', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        message: 'What is my balance?',
        user_id: 'user123'
    })
});
const data = await response.json();
console.log(data);
```

### cURL

```bash
# Chat
curl -X POST http://localhost:8000/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{"message": "What is my balance?", "user_id": "user123"}'

# Intent Classification
curl -X POST http://localhost:8000/api/intent/classify \
  -H "Content-Type: application/json" \
  -d '{"text": "Show my transactions"}'
```

---

**Complete API Reference** ✅
