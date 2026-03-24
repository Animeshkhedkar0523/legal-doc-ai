# Legal Buddy - AI-Powered Legal Document Analysis

## 🎯 Project Overview

**Legal Buddy** is an AI-powered solution that demystifies complex legal documents using Google's free Gemini AI API. The platform analyzes legal documents and provides:

- **Smart Summaries**: Plain-language overview of complex documents
- **Risk Analysis**: Identification of unfavorable clauses and hidden fees
- **Term Explanations**: Clear definitions of legal jargon
- **Action Items**: Prioritized tasks based on document content
- **Interactive Q&A**: Chat interface to ask specific questions about documents

## ⚠️ Current Status: Free API Foundation

This version uses **free Google APIs** without authentication:
- Google Generative AI (Gemini 1.5 Flash - included in free tier)
- Document text extraction from PDFs, DOCX, and images
- No API key required setup initially (uses generative-ai package)

## 🏗️ Project Structure

```
.
├── backend/
│   ├── app.py                 # Flask main application
│   ├── config.py              # Configuration settings
│   ├── requirements.txt        # Python dependencies
│   ├── models/
│   │   └── document_model.py   # Document data model & storage
│   ├── routes/
│   │   ├── documents.py        # Document upload & analysis routes
│   │   └── utils.py            # Utility routes
│   └── utils/
│       ├── document_processor.py # Text extraction from various formats
│       └── ai_analyzer.py       # AI analysis using Gemini
├── frontend/
│   ├── templates/
│   │   ├── index.html          # Dashboard
│   │   ├── upload.html         # Upload page
│   │   └── document.html       # Analysis & Q&A page
│   └── static/
│       ├── style.css           # Styling
│       ├── dashboard.js        # Dashboard functionality
│       ├── upload.js           # Upload handling
│       └── document.js         # Analysis & Q&A interactions
├── .env                        # Environment variables (create this)
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Google API Key (free tier)
- pip (Python package manager)

### 1. Get Google API Key (Free)

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 2. Set Up Environment

```bash
# Navigate to project directory
cd "c:\Users\khedk\major project 110"

# Create .env file
echo GOOGLE_API_KEY=your_api_key_here > .env
echo FLASK_ENV=development >> .env

# Or on Windows PowerShell:
# @"
# GOOGLE_API_KEY=your_api_key_here
# FLASK_ENV=development
# "@ | Out-File -FilePath .env -Encoding UTF8
```

### 3. Install Dependencies

```bash
# Navigate to backend
cd backend

# Install Python dependencies
pip install -r requirements.txt
```

### 4. Run the Application

```bash
# From backend directory
python app.py
```

Application will be available at: **http://localhost:5000**

## 📋 API Endpoints

### Document Management
- `POST /api/documents/upload` - Upload and analyze a document
- `GET /api/documents/list` - List all uploaded documents
- `GET /api/documents/<doc_id>` - Get detailed document analysis
- `DELETE /api/documents/<doc_id>/delete` - Delete a document
- `POST /api/documents/<doc_id>/ask` - Ask a question about document

### Utilities
- `GET /api/utils/health` - Health check
- `GET /api/utils/config` - Get configuration info
- `GET /api/utils/info` - Service information

## 🔑 Key Features

### 1. Document Upload
- Supports: PDF, DOCX, DOC, TXT, PNG, JPG, JPEG
- Max file size: 50MB
- Automatic text extraction and processing

### 2. AI-Powered Analysis
Uses Google's Gemini API to provide:
- **Summary**: 1-line overview and detailed explanation
- **Risk Analysis**: Identifies unfair clauses and hidden fees
- **Term Glossary**: Explains legal terminology in plain language
- **Action Items**: Prioritized list of required actions

### 3. Interactive Q&A
- Ask specific questions about uploaded documents
- Get contextual answers based on document content
- Full chat history maintained

### 4. Document Management
- Upload multiple documents
- View analysis for any document
- Delete documents when no longer needed

## 🛠️ Configuration

### Environment Variables
Create a `.env` file in the project root:

```
# Required
GOOGLE_API_KEY=your_api_key_here

# Optional
FLASK_ENV=development          # development or production
SECRET_KEY=your_secret_key     # Change in production
```

### Backend Configuration (config.py)
- `MAX_CONTENT_LENGTH`: Maximum upload file size (default 50MB)
- `ALLOWED_EXTENSIONS`: Supported file types
- `GEMINI_MODEL`: AI model version (default: gemini-1.5-flash)

## 📦 Dependencies

### Backend
- **Flask 3.0.0**: Web framework
- **google-generativeai**: Gemini API client
- **PyPDF2**: PDF text extraction
- **Pillow**: Image processing
- **python-dotenv**: Environment variable management
- **flask-cors**: Cross-origin resource sharing

### Frontend
- Vanilla JavaScript (no frameworks required)
- CSS3 for responsive design

## 🔍 How It Works

1. **Upload**: User uploads a legal document (PDF, DOCX, etc.)
2. **Process**: Backend extracts text from document
3. **Analyze**: Gemini AI analyzes the text and generates:
   - Comprehensive summary
   - Risk assessment
   - Term explanations
   - Action items
4. **Display**: Frontend shows analysis in interactive dashboard
5. **Q&A**: User can ask specific questions about document
6. **Store**: Document analysis is saved for future reference

## 📝 Example Supported Documents

- Employment Contracts
- Rental Agreements
- Loan Contracts  
- Terms of Service
- Insurance Policies
- Buy/Sell Agreements
- NDA Documents
- Privacy Policies

## ⚙️ Customization

### Add Custom Analysis Prompts
Edit `backend/utils/ai_analyzer.py` to customize:
- Summary generation
- Risk identification criteria
- Term explanations
- Action item generation

### Modify Frontend
- Edit CSS in `frontend/static/style.css`
- Customize HTML templates in `frontend/templates/`
- Enhance JavaScript in `frontend/static/`

### Extend Supported Formats
Add processors in `backend/utils/document_processor.py`:
```python
elif file_extension == '.new_format':
    return process_new_format(file_path)
```

## 🐛 Troubleshooting

### Issue: "API key not configured"
- ✅ Create `.env` file with `GOOGLE_API_KEY`
- ✅ Restart the application

### Issue: "File type not allowed"
- ✅ Check supported formats (PDF, DOCX, DOC, TXT, PNG, JPG, JPEG)
- ✅ Verify file extension

### Issue: UI Not Loading
- ✅ Check Flask is running on localhost:5000
- ✅ Check browser console for JavaScript errors
- ✅ Clear browser cache and refresh

### Issue: Analysis Takes Long
- ✅ Large documents may take 30-60 seconds
- ✅ Network connectivity affects speed
- ✅ Free tier has rate limits; wait between uploads

## 📊 Limitations & Notes

### Free Tier Limitations
- **Rate Limits**: Limited API calls per minute
- **Model**: Using Gemini 1.5 Flash (faster, free tier available)
- **Text Limit**: Documents truncated at 100,000 characters for analysis
- **Storage**: In-memory document storage (not persistent)

### For Production Use
Consider upgrading to:
- Paid Gemini API tier for higher limits
- Database (MongoDB, PostgreSQL) for persistent storage
- AWS S3 or Google Cloud Storage for file storage
- Authentication/authorization

## 🚀 Future Enhancements

- [ ] Database integration for persistent storage
- [ ] User authentication and document sharing
- [ ] Email notifications for important clauses
- [ ] Comparison between multiple documents
- [ ] Export analysis to PDF/DOCX
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Advanced risk scoring algorithm
- [ ] Integration with legal databases

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or create issues for bugs and feature requests.

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review error messages in browser console
3. Check Flask console output for backend errors
4. Ensure .env file is properly configured

## 🙏 Acknowledgments

- Built with [Google Generative AI](https://ai.google.dev/)
- Icons and design inspiration from modern legal tech platforms
- Community feedback and testing

---

**Happy analyzing! 📚⚖️**
