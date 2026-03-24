"""Document processing utilities for handling various document formats"""
import os
import PyPDF2
from PIL import Image
import io
from typing import Tuple, Optional

class DocumentProcessor:
    """Handles document processing and text extraction"""
    
    @staticmethod
    def extract_text_from_pdf(file_path: str) -> str:
        """Extract text from PDF files"""
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                num_pages = len(pdf_reader.pages)
                
                for page_num in range(min(num_pages, 50)):  # Limit to first 50 pages
                    page = pdf_reader.pages[page_num]
                    text += f"\n--- Page {page_num + 1} ---\n"
                    text += page.extract_text()
            
            return text
        except Exception as e:
            raise Exception(f"Error extracting PDF text: {str(e)}")
    
    @staticmethod
    def extract_text_from_docx(file_path: str) -> str:
        """Extract text from DOCX files"""
        try:
            from docx import Document
            doc = Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs])
            return text
        except ImportError:
            # Fallback if python-docx not installed
            return "DOCX support requires python-docx installation"
        except Exception as e:
            raise Exception(f"Error extracting DOCX text: {str(e)}")
    
    @staticmethod
    def extract_text_from_txt(file_path: str) -> str:
        """Extract text from TXT files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            raise Exception(f"Error extracting TXT text: {str(e)}")
    
    @staticmethod
    def extract_text_from_image(file_path: str) -> str:
        """
        Extract text from image files using Tesseract OCR
        Fallback: return placeholder for API-based OCR
        """
        try:
            # For demo: using pytesseract if available, otherwise return placeholder
            try:
                import pytesseract
                image = Image.open(file_path)
                return pytesseract.image_to_string(image)
            except ImportError:
                # Placeholder for actual OCR (requires API integration)
                return "[Image text extraction requires pytesseract or Google Cloud Vision API]"
        except Exception as e:
            raise Exception(f"Error extracting image text: {str(e)}")
    
    @staticmethod
    def process_document(file_path: str, filename: str) -> str:
        """
        Process document based on file type and extract text
        
        Args:
            file_path: Full path to the uploaded file
            filename: Original filename
            
        Returns:
            Extracted text from the document
        """
        _, file_extension = os.path.splitext(filename)
        file_extension = file_extension.lower()
        
        if file_extension == '.pdf':
            return DocumentProcessor.extract_text_from_pdf(file_path)
        elif file_extension == '.docx':
            return DocumentProcessor.extract_text_from_docx(file_path)
        elif file_extension in ['.doc']:
            # Basic support - would need python-docx
            return DocumentProcessor.extract_text_from_docx(file_path)
        elif file_extension == '.txt':
            return DocumentProcessor.extract_text_from_txt(file_path)
        elif file_extension in ['.png', '.jpg', '.jpeg']:
            return DocumentProcessor.extract_text_from_image(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
    
    @staticmethod
    def validate_file(filename: str, allowed_extensions: set) -> bool:
        """Validate if file extension is allowed"""
        if '.' not in filename:
            return False
        ext = filename.rsplit('.', 1)[1].lower()
        return ext in allowed_extensions
    
    @staticmethod
    def truncate_text(text: str, max_chars: int = 100000) -> str:
        """Truncate text to maximum character limit for API"""
        if len(text) > max_chars:
            return text[:max_chars] + f"\n\n[Document truncated. Original length: {len(text)} characters]"
        return text
