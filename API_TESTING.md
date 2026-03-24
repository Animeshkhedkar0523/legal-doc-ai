# Legal Buddy - API Testing Guide

## Quick API Test

After starting the application, test these endpoints in your browser or with curl:

### 1. Health Check
```
http://localhost:5000/api/utils/health
```
Expected response:
```json
{
  "status": "healthy",
  "service": "Legal Buddy API"
}
```

### 2. Get Configuration
```
http://localhost:5000/api/utils/config
```
Expected response:
```json
{
  "max_file_size_mb": 50,
  "supported_formats": ["pdf", "docx", "doc", "txt", "png", "jpg", "jpeg"],
  "model": "gemini-1.5-flash"
}
```

### 3. Get Service Info
```
http://localhost:5000/api/utils/info
```
Expected response:
```json
{
  "name": "Legal Buddy",
  "version": "1.0.0",
  "description": "AI-powered legal document analysis and Q&A platform",
  "features": [...]
}
```

### 4. List Documents
```
http://localhost:5000/api/documents/list
```
Expected response:
```json
{
  "documents": [
    {
      "id": "abc123",
      "filename": "contract.pdf",
      "upload_date": "2024-03-24T10:00:00",
      "file_size": 102400
    }
  ]
}
```

## Using cURL

### Test Health Endpoint
```bash
curl http://localhost:5000/api/utils/health
```

### Upload Document
```bash
curl -X POST http://localhost:5000/api/documents/upload \
  -F "file=@/path/to/document.pdf"
```

### List Documents
```bash
curl http://localhost:5000/api/documents/list
```

### Get Document Details
```bash
curl http://localhost:5000/api/documents/ABC123
```

### Ask Question
```bash
curl -X POST http://localhost:5000/api/documents/ABC123/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the notice period?"}'
```

### Delete Document
```bash
curl -X DELETE http://localhost:5000/api/documents/ABC123/delete
```

## Using Python

```python
import requests
import json

BASE_URL = "http://localhost:5000/api"

# Health check
response = requests.get(f"{BASE_URL}/utils/health")
print(response.json())

# List documents
response = requests.get(f"{BASE_URL}/documents/list")
documents = response.json()

# Upload document
with open("contract.pdf", "rb") as f:
    files = {"file": f}
    response = requests.post(f"{BASE_URL}/documents/upload", files=files)
    doc_id = response.json()["document_id"]

# Ask question
question = {"question": "What is the termination clause?"}
response = requests.post(
    f"{BASE_URL}/documents/{doc_id}/ask",
    json=question
)
print(response.json())
```

## Expected Responses

### Success Response (201/200)
```json
{
  "success": true,
  "document_id": "abc123",
  "summary": {...},
  "risk_analysis": {...},
  "action_items": [...]
}
```

### Error Response (400/500)
```json
{
  "error": "File type not allowed"
}
```

## Response Codes

| Code | Meaning |
|------|---------|
| 200  | OK - Request succeeded |
| 201  | Created - Resource created |
| 400  | Bad Request - Invalid input |
| 404  | Not Found - Document doesn't exist |
| 413  | File Too Large - File exceeds limit |
| 500  | Server Error - Backend error |

## Test Checklist

- [ ] Health endpoint returns healthy status
- [ ] Config endpoint shows correct settings
- [ ] Can list documents (empty at first)
- [ ] Can upload a PDF
- [ ] Upload returns document_id
- [ ] Can list documents (now shows uploaded)
- [ ] Can get document details
- [ ] Can ask question about document
- [ ] Q&A returns answer
- [ ] Can delete document

## Using Postman (GUI Tool)

1. Download Postman: https://www.postman.com/downloads/
2. Create collection: "Legal Buddy"
3. Add requests:
   - GET /api/utils/health
   - GET /api/documents/list
   - POST /api/documents/upload
   - POST /api/documents/{id}/ask
   - etc.
4. Test and save

## Common Issues

**Issue**: "Connection refused"
- Solution: Ensure Flask app is running

**Issue**: "GOOGLE_API_KEY not configured"
- Solution: Check .env file has API key

**Issue**: "File type not allowed"
- Solution: Only PDF, DOCX, TXT, PNG, JPG, JPEG allowed

**Issue**: "File too large"
- Solution: Max 50MB per file

## Performance Testing

Average response times:
- Health check: <100ms
- List documents: 100-500ms
- Upload: 5-10s
- Analysis: 30-60s
- Q&A: 5-15s

## Rate Limiting

Free tier limits:
- ~60 requests per minute
- Per API key limits apply
- Check Google API quota

## Next Steps

1. Test all endpoints
2. Try with sample documents
3. Review API responses
4. Implement in your app
5. Deploy to production

---

Enjoy testing Legal Buddy API! 🚀
