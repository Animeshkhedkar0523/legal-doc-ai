"""Document upload and processing routes"""
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
import os
from datetime import datetime

# Import utilities
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.document_processor import DocumentProcessor
from utils.ai_analyzer import AIAnalyzer
from models.document_model import DocumentModel, DocumentStore
from config import Config

doc_blueprint = Blueprint('documents', __name__, url_prefix='/api/documents')
doc_store = DocumentStore('backend/documents')

@doc_blueprint.route('/upload', methods=['POST'])
def upload_document():
    """Upload and process a legal document"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Validate file
        if not DocumentProcessor.validate_file(file.filename, Config.ALLOWED_EXTENSIONS):
            return jsonify({'error': f'File type not allowed. Allowed types: {", ".join(Config.ALLOWED_EXTENSIONS)}'}), 400
        
        # Create upload directory if it doesn't exist
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_")
        filename = timestamp + filename
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        # Extract text from document
        try:
            extracted_text = DocumentProcessor.process_document(filepath, filename)
            extracted_text = DocumentProcessor.truncate_text(extracted_text)
        except Exception as e:
            return jsonify({'error': f'Failed to process document: {str(e)}'}), 500
        
        # Create document model
        file_size = os.path.getsize(filepath)
        doc_model = DocumentModel(file.filename, file_size, extracted_text)
        
        # Perform AI analysis
        if not Config.GOOGLE_API_KEY:
            return jsonify({'error': 'Google API key not configured. Please set GOOGLE_API_KEY environment variable.'}), 500
        
        try:
            analyzer = AIAnalyzer(Config.GOOGLE_API_KEY, Config.GEMINI_MODEL)
            
            # Generate summary
            summary = analyzer.generate_summary(extracted_text)
            doc_model.add_summary(summary)
            
            # Analyze risks
            risk_analysis = analyzer.analyze_risks(extracted_text)
            doc_model.add_risk_analysis(risk_analysis)
            
            # Explain terms
            term_explanations = analyzer.explain_terms(extracted_text)
            doc_model.add_term_explanations(term_explanations)
            
            # Generate action items
            action_items = analyzer.generate_action_items(extracted_text)
            doc_model.add_action_items(action_items)
            
        except Exception as e:
            return jsonify({'error': f'AI analysis failed: {str(e)}'}), 500
        
        # Save document to store
        doc_store.save_document(doc_model)
        
        return jsonify({
            'success': True,
            'document_id': doc_model.id,
            'filename': file.filename,
            'summary': doc_model.summary,
            'risk_analysis': doc_model.risk_analysis,
            'action_items': doc_model.action_items
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@doc_blueprint.route('/list', methods=['GET'])
def list_documents():
    """List all uploaded documents"""
    try:
        documents = doc_store.get_all_documents()
        return jsonify({'documents': documents}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@doc_blueprint.route('/<doc_id>', methods=['GET'])
def get_document(doc_id):
    """Get detailed document information"""
    try:
        doc_data = doc_store.load_document(doc_id)
        if not doc_data:
            return jsonify({'error': 'Document not found'}), 404
        
        return jsonify(doc_data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@doc_blueprint.route('/<doc_id>/delete', methods=['DELETE'])
def delete_document(doc_id):
    """Delete a document"""
    try:
        if doc_store.delete_document(doc_id):
            return jsonify({'success': True, 'message': 'Document deleted'}), 200
        else:
            return jsonify({'error': 'Failed to delete document'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@doc_blueprint.route('/<doc_id>/ask', methods=['POST'])
def ask_question(doc_id):
    """Answer a question about the document"""
    try:
        doc_data = doc_store.load_document(doc_id)
        if not doc_data:
            return jsonify({'error': 'Document not found'}), 404
        
        data = request.get_json()
        if not data or 'question' not in data:
            return jsonify({'error': 'No question provided'}), 400
        
        question = data['question']
        
        if not Config.GOOGLE_API_KEY:
            return jsonify({'error': 'Google API key not configured'}), 500
        
        # Get original text from stored document
        doc_model = DocumentModel(doc_data['filename'], doc_data['file_size'])
        doc_model.original_text = doc_data.get('original_text', '')  # This would need to be stored
        
        try:
            analyzer = AIAnalyzer(Config.GOOGLE_API_KEY, Config.GEMINI_MODEL)
            answer = analyzer.answer_question(doc_data.get('original_text', ''), question)
            
            # Store chat history
            doc_data['chat_history'].append({
                'timestamp': datetime.now().isoformat(),
                'question': question,
                'answer': answer
            })
            doc_store.save_document(DocumentModel(doc_data['filename'], doc_data['file_size']))
            
            return jsonify({
                'success': True,
                'question': question,
                'answer': answer
            }), 200
            
        except Exception as e:
            return jsonify({'error': f'Failed to process question: {str(e)}'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
