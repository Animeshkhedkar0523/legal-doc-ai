# Legal Buddy - Setup & Getting Started Guide

## ✅ Installation Complete!

Your Legal Buddy application has been successfully set up. Here's how to get started:

## 🚀 Quick Start (5 Minutes)

### Step 1: Configure Google API Key

1. **Get Free API Key**: Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. **Create Key**: Click "Create API Key"
3. **Copy Key**: Copy the generated API key
4. **Update .env**: Open `.env` file and replace:
   ```
   GOOGLE_API_KEY=your_actual_free_api_key_here
   ```

### Step 2: Install Dependencies (if not done)

```bash
cd backend
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
cd backend
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 4: Access the Application

Open your browser and visit: **http://localhost:5000**

## 📚 Using Legal Buddy

### Dashboard
- View all uploaded documents
- Upload new documents
- Access previous analyses

### Upload Document
1. Click "Upload Document"
2. Drag-and-drop or click to select a file
3. Supported: PDF, DOCX, DOC, TXT, PNG, JPG, JPEG
4. Wait for AI analysis to complete (~30-60 seconds)

### View Analysis
Once uploaded, you'll see:
- **Summary**: Plain-language overview
- **Risk Analysis**: Problematic clauses and warnings
- **Legal Terms**: Definitions explained simply
- **Action Items**: What you need to do
- **Q&A**: Ask specific questions

### Ask Questions
- Use the Q&A tab to ask about document details
- Examples:
  - "What is the termination clause?"
  - "Are there any hidden fees mentioned?"
  - "What are my obligations?"

## 🔧 Advanced Configuration

### Environment Variables

Edit the `.env` file (in project root):

```bash
# Required - Get from https://aistudio.google.com/app/apikey
GOOGLE_API_KEY=sk-...

# Optional Settings
FLASK_ENV=development              # development or production
SECRET_KEY=your-secret-key        # Change in production
```

### Backend Configuration

Edit `backend/config.py` to customize:
- Maximum file upload size
- Supported file formats
- AI model selection
- Storage locations

## 📁 Project Structure Overview

```
Legal Buddy/
├── backend/
│   ├── app.py                 ← Main Flask application
│   ├── config.py              ← Configuration settings
│   ├── requirements.txt        ← Python dependencies
│   ├── routes/
│   │   ├── documents.py        ← Document upload & API
│   │   └── utils.py            ← Health checks
│   ├── utils/
│   │   ├── ai_analyzer.py      ← Gemini AI integration
│   │   └── document_processor.py ← File text extraction
│   └── models/
│       └── document_model.py    ← Data models
├── frontend/
│   ├── templates/              ← HTML pages
│   │   ├── index.html          ← Dashboard
│   │   ├── upload.html         ← Upload page
│   │   └── document.html       ← Analysis viewer
│   └── static/
│       ├── style.css           ← Styling
│       ├── dashboard.js        ← Dashboard logic
│       ├── upload.js           ← Upload handling
│       └── document.js         ← Analysis display
├── .env                       ← Configuration (create this!)
├── .env.example               ← Configuration template
└── README.md                  ← Full documentation
```

## 🎯 API Reference

### Upload & Analyze
```
POST /api/documents/upload
- Upload a document file
- Returns: document_id, summary, risk_analysis, action_items
```

### View Results
```
GET /api/documents/<doc_id>
- Get full analysis for a document
- Returns: All analysis data
```

### Ask Question
```
POST /api/documents/<doc_id>/ask
- Ask a question about the document
- Body: { "question": "Your question here" }
```

### List Documents
```
GET /api/documents/list
- Get all uploaded documents
- Returns: List with metadata
```

See `README.md` for complete API documentation.

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
cd backend
pip install -r requirements.txt
```

### "GOOGLE_API_KEY not configured"
1. Create `.env` file if it doesn't exist
2. Add your API key: `GOOGLE_API_KEY=your_key_here`
3. Restart the application

### "Port 5000 already in use"
Either:
- Stop the other application using port 5000
- Change port in `backend/app.py`:
  ```python
  app.run(host='0.0.0.0', port=5001, debug=debug)
  ```

### Application won't start
1. Check Python version: `python --version` (should be 3.8+)
2. Look for errors in terminal
3. Verify all files are present
4. Try reinstalling: `pip install --upgrade -r requirements.txt`

### File upload fails
- Check file format is supported (PDF, DOCX, TXT, images)
- Check file size is under 50MB
- Verify network connection
- Try a different file to test

### Analysis shows errors
- Ensure GOOGLE_API_KEY is valid and not expired
- Check API quota on Google AI Studio dashboard
- Verify document has readable text content
- Try with a smaller document

## 📊 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 512MB minimum (1GB recommended)
- **Disk Space**: 500MB for dependencies
- **Internet**: Required for Google API calls
- **Browser**: Any modern browser (Chrome, Firefox, Safari, Edge)

## 🔐 Privacy & Security

- Documents are processed in-memory
- No permanent storage of document content
- API calls go directly to Google's servers
- Free tier data isn't retained by Google after API processing
- Add authentication for multi-user deployment

## 💡 Tips for Best Results

1. **Clear Documents**: Ensure documents have clear, readable text
2. **Recent Documents**: Works best with current legal documents
3. **Complete Documents**: Upload full documents for accurate analysis
4. **Follow-up Questions**: Ask specific follow-up questions for clarity
5. **Legal Review**: Always have a lawyer review critical documents

## 🚀 Next Steps

1. ✅ Set up Google API key
2. ✅ Install dependencies
3. ✅ Run the application
4. ✅ Upload a test document
5. ✅ Review the analysis
6. ✅ Customize colors/styling (optional)

## 📞 Need Help?

1. Check `README.md` for full documentation
2. Review error messages in browser console (F12)
3. Check Flask console output for backend errors
4. Verify `.env` file configuration

## 🎓 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Google Generative AI](https://ai.google.dev/)
- [JavaScript Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

## 📝 Sample Documents to Test

Try analyzing these types of legal documents:

- **Employment Contract**: Identify salary, benefits, obligations
- **Rental Agreement**: Find tenant responsibilities, move-out terms
- **Terms of Service**: Highlight data policies and limitations
- **Insurance Policy**: Identify coverage and exclusions
- **Loan Agreement**: Find interest rates and repayment terms

---

**You're all set! Start Legal Buddy now and upload your first document! 🎉**
