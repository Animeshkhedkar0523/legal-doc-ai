# Legal Buddy - Developer Quick Reference

## 🚀 Quick Start Commands

### First Time Setup
```bash
# 1. Navigate to project
cd "c:\Users\khedk\major project 110"

# 2. Update .env with API key
# Edit .env and add: GOOGLE_API_KEY=your_key_here

# 3. Install dependencies
cd backend
pip install -r requirements.txt

# 4. Run application
python app.py

# 5. Open browser
# URL: http://localhost:5000
```

### Windows Users - Just Double-click
```
run.bat
```

### Linux/Mac Users
```bash
chmod +x run.sh
./run.sh
```

## 📁 File Locations

```
app.py               → Main Flask application
config.py            → Settings and configuration
requirements.txt     → Python dependencies

routes/
  └─ documents.py    → API endpoints
  └─ utils.py        → Health checks

utils/
  └─ ai_analyzer.py  → Gemini AI logic
  └─ document_processor.py → File processing

models/
  └─ document_model.py → Data models

../frontend/templates/
  └─ index.html      → Dashboard
  └─ upload.html     → Upload page
  └─ document.html   → Analysis viewer

../frontend/static/
  └─ style.css       → Styling
  └─ *.js            → JavaScript logic
```

## 🔧 Common Tasks

### Add New API Endpoint

**File:** `backend/routes/documents.py`

```python
@doc_blueprint.route('/new-endpoint', methods=['GET', 'POST'])
def new_endpoint():
    """Your endpoint description"""
    try:
        # Your logic here
        return jsonify({'result': 'success'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

### Modify AI Analysis

**File:** `backend/utils/ai_analyzer.py`

```python
def custom_analysis(self, document_text: str):
    """Your custom analysis"""
    prompt = """Your prompt here"""
    response = self.model.generate_content(prompt)
    return response.text
```

### Update Frontend UI

**File:** `frontend/static/style.css`

Edit colors, fonts, spacing:
```css
:root {
    --primary-color: #3b6fc6;      /* Change this */
    --secondary-color: #f39c12;    /* Or this */
}
```

### Add Support for New File Type

**File:** `backend/utils/document_processor.py`

```python
elif file_extension == '.new_format':
    return process_new_format(file_path)
```

## 📡 API Endpoints Reference

### Documents
```
POST   /api/documents/upload          Upload file
GET    /api/documents/list            List all
GET    /api/documents/{id}            Get details
POST   /api/documents/{id}/ask        Ask question
DELETE /api/documents/{id}/delete     Delete
```

### Utils
```
GET    /api/utils/health              Status check
GET    /api/utils/config              Configuration
GET    /api/utils/info                Service info
```

## 🧪 Testing Endpoints

### Using cURL (Command Line)
```bash
# Upload document
curl -X POST http://localhost:5000/api/documents/upload \
  -F "file=@document.pdf"

# List documents
curl http://localhost:5000/api/documents/list

# Ask question
curl -X POST http://localhost:5000/api/documents/abc123/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is this?"}'

# Health check
curl http://localhost:5000/api/utils/health
```

### Using Python
```python
import requests

# Upload
files = {'file': open('document.pdf', 'rb')}
r = requests.post('http://localhost:5000/api/documents/upload', 
                   files=files)
print(r.json())

# Ask
r = requests.post('http://localhost:5000/api/documents/abc/ask',
                   json={'question': 'What is this?'})
print(r.json())
```

## 🐛 Debugging Tips

### Check Flask Logs
Look at terminal where `app.py` runs for errors

### Browser Console
Press `F12` to open developer tools > Console tab

### Check Network
`F12` > Network tab > See API requests/responses

### Print Debugging
```python
print(f"Debug: {variable_name}")
# Shows in Flask terminal
```

### Add Breakpoints
```python
import pdb; pdb.set_trace()
# Pauses execution for debugging
```

## ⚙️ Environment Variables

File: `.env`

```
GOOGLE_API_KEY=your_api_key_here
FLASK_ENV=development              # or 'production'
SECRET_KEY=your-secret-key        # Change in production
```

## 📊 Project Structure

```
Legal Buddy/
├── backend/                    # Python Flask API
│   ├── app.py                 # Main app
│   ├── config.py              # Configuration
│   ├── requirements.txt        # Dependencies
│   ├── models/                # Data models
│   ├── routes/                # API endpoints
│   └── utils/                 # Helper functions
├── frontend/                   # Web interface
│   ├── templates/             # HTML pages
│   └── static/                # CSS, JS, assets
├── .env                       # Configuration
├── README.md                  # Full documentation
├── SETUP.md                   # Setup guide
└── DEPLOYMENT.md              # Deployment guide
```

## 🎯 Key Technologies

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **AI**: Google Generative AI (Gemini)
- **Database**: JSON files (upgrade to SQL if needed)
- **Server**: Flask dev server or Gunicorn

## 📦 Python Package Info

```bash
# See what's installed
pip list

# Show specific package info
pip show flask

# Upgrade a package
pip install --upgrade flask

# Install from requirements
pip install -r requirements.txt

# Export current packages
pip freeze > requirements.txt
```

## 🚀 Performance Tips

1. **Caching**: Cache API responses for frequently used data
2. **Compression**: Enable gzip compression for responses
3. **Database**: Use indexing on frequently queried fields
4. **Frontend**: Minimize CSS/JS, use CDN for static files
5. **API**: Add pagination for large lists

## 🔐 Security Checklist

- [ ] Never commit `.env` file
- [ ] Use HTTPS in production
- [ ] Validate all user inputs
- [ ] Sanitize error messages
- [ ] Add rate limiting
- [ ] Keep dependencies updated
- [ ] Use strong SECRET_KEY
- [ ] Add authentication for production

## 📝 Code Style

### Python
- Use descriptive variable names
- Add docstrings to functions
- Follow PEP 8 style guide
- Add error handling

### JavaScript
- Use camelCase for variables
- Add comments for complex logic
- Use const/let not var
- Test in multiple browsers

### CSS
- Use variables for colors
- Organize by component
- Use meaningful class names
- Test on mobile devices

## 🧩 Adding Dependencies

```bash
# Add new package
pip install package_name

# Update requirements.txt
pip freeze > backend/requirements.txt

# Others can install same versions
pip install -r requirements.txt
```

## 📞 Need Help?

1. Check `README.md` for full documentation
2. Review `SETUP.md` for installation help
3. Look at `DEPLOYMENT.md` for production
4. Check Flask documentation online
5. Review Google Generative AI docs

## 🎓 Learning Resources

- **Flask**: https://flask.palletsprojects.com/
- **Python**: https://www.python.org/doc/
- **JavaScript**: https://developer.mozilla.org/
- **CSS**: https://developer.mozilla.org/en-US/docs/Web/CSS/
- **Google AI**: https://ai.google.dev/

## Hotkeys & Shortcuts

- **F12**: Open developer tools
- **Ctrl+Shift+K**: Clear browser console
- **Ctrl+Shift+I**: Inspect element
- **Ctrl+C**: Stop running process
- **Ctrl+L**: Clear terminal

---

**Happy coding! Feel free to customize and extend Legal Buddy! 🚀**
