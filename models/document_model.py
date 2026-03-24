"""Data models for document storage and management"""
from datetime import datetime
from typing import Optional, Dict, List
import json
import os

class DocumentModel:
    """Model for storing document metadata and analysis results"""
    
    def __init__(self, filename: str, file_size: int, original_text: str = ""):
        self.id = self._generate_id()
        self.filename = filename
        self.file_size = file_size
        self.upload_date = datetime.now().isoformat()
        self.original_text = original_text
        self.summary = {}
        self.risk_analysis = {}
        self.term_explanations = {}
        self.action_items = []
        self.chat_history = []
    
    def _generate_id(self) -> str:
        """Generate unique document ID"""
        import uuid
        return str(uuid.uuid4())[:12]
    
    def to_dict(self) -> Dict:
        """Convert model to dictionary"""
        return {
            'id': self.id,
            'filename': self.filename,
            'file_size': self.file_size,
            'upload_date': self.upload_date,
            'summary': self.summary,
            'risk_analysis': self.risk_analysis,
            'term_explanations': self.term_explanations,
            'action_items': self.action_items,
            'chat_history': self.chat_history
        }
    
    def add_summary(self, summary: Dict) -> None:
        """Add analysis summary"""
        self.summary = summary
    
    def add_risk_analysis(self, analysis: Dict) -> None:
        """Add risk analysis results"""
        self.risk_analysis = analysis
    
    def add_term_explanations(self, explanations: Dict) -> None:
        """Add term explanations"""
        self.term_explanations = explanations
    
    def add_action_items(self, items: List[Dict]) -> None:
        """Add action items"""
        self.action_items = items
    
    def add_chat_message(self, question: str, answer: str) -> None:
        """Add Q&A pair to chat history"""
        self.chat_history.append({
            'timestamp': datetime.now().isoformat(),
            'question': question,
            'answer': answer
        })

class DocumentStore:
    """Simple file-based document storage"""
    
    def __init__(self, storage_dir: str = "documents"):
        self.storage_dir = storage_dir
        os.makedirs(storage_dir, exist_ok=True)
    
    def save_document(self, doc: DocumentModel) -> bool:
        """Save document to storage"""
        try:
            file_path = os.path.join(self.storage_dir, f"{doc.id}.json")
            with open(file_path, 'w') as f:
                json.dump(doc.to_dict(), f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving document: {str(e)}")
            return False
    
    def load_document(self, doc_id: str) -> Optional[Dict]:
        """Load document from storage"""
        try:
            file_path = os.path.join(self.storage_dir, f"{doc_id}.json")
            with open(file_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading document: {str(e)}")
            return None
    
    def get_all_documents(self) -> List[Dict]:
        """Get metadata for all documents"""
        documents = []
        try:
            for filename in os.listdir(self.storage_dir):
                if filename.endswith('.json'):
                    with open(os.path.join(self.storage_dir, filename), 'r') as f:
                        doc = json.load(f)
                        documents.append({
                            'id': doc['id'],
                            'filename': doc['filename'],
                            'upload_date': doc['upload_date'],
                            'file_size': doc['file_size']
                        })
        except Exception as e:
            print(f"Error listing documents: {str(e)}")
        
        return sorted(documents, key=lambda x: x['upload_date'], reverse=True)
    
    def delete_document(self, doc_id: str) -> bool:
        """Delete document from storage"""
        try:
            file_path = os.path.join(self.storage_dir, f"{doc_id}.json")
            if os.path.exists(file_path):
                os.remove(file_path)
            return True
        except Exception as e:
            print(f"Error deleting document: {str(e)}")
            return False
