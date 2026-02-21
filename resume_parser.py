"""
Advanced Resume Parser
Supports PDF, DOCX, and TXT formats with robust text extraction
"""

import io
import re
from typing import Union, BinaryIO
import streamlit as st

# PDF parsing
try:
    from pypdf import PdfReader
    import pdfplumber
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

# DOCX parsing
try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

class ResumeParser:
    """Advanced resume parser with multiple format support"""
    
    def __init__(self):
        self.supported_formats = ['pdf', 'docx', 'txt']
    
    def extract_text(self, file) -> str:
        """
        Extract text from uploaded file
        
        Args:
            file: Streamlit UploadedFile object
            
        Returns:
            Extracted text as string
        """
        file_extension = file.name.split('.')[-1].lower()
        
        if file_extension == 'pdf':
            return self._extract_from_pdf(file)
        elif file_extension == 'docx':
            return self._extract_from_docx(file)
        elif file_extension == 'txt':
            return self._extract_from_txt(file)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
    
    def _extract_from_pdf(self, file) -> str:
        """Extract text from PDF using multiple methods for best results"""
        if not PDF_AVAILABLE:
            raise ImportError("PDF parsing libraries not installed. Run: pip install pypdf pdfplumber")
        
        text = ""
        
        # Method 1: Try pdfplumber first (better for complex layouts)
        try:
            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            
            if text.strip():
                return self._clean_text(text)
        except Exception as e:
            st.warning(f"pdfplumber extraction failed: {e}. Trying pypdf...")
        
        # Method 2: Fallback to pypdf
        try:
            file.seek(0)  # Reset file pointer
            pdf_reader = PdfReader(file)
            for page in pdf_reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            
            if text.strip():
                return self._clean_text(text)
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {e}")
        
        if not text.strip():
            raise ValueError("No text could be extracted from PDF. It might be an image-based PDF.")
        
        return self._clean_text(text)
    
    def _extract_from_docx(self, file) -> str:
        """Extract text from DOCX file"""
        if not DOCX_AVAILABLE:
            raise ImportError("DOCX parsing library not installed. Run: pip install python-docx")
        
        try:
            doc = Document(file)
            text = ""
            
            # Extract from paragraphs
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            
            # Extract from tables
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        text += cell.text + " "
                    text += "\n"
            
            if not text.strip():
                raise ValueError("No text found in DOCX file")
            
            return self._clean_text(text)
        
        except Exception as e:
            raise Exception(f"Failed to extract text from DOCX: {e}")
    
    def _extract_from_txt(self, file) -> str:
        """Extract text from TXT file"""
        try:
            # Try UTF-8 first
            text = file.read().decode('utf-8')
        except UnicodeDecodeError:
            # Fallback to latin-1
            file.seek(0)
            text = file.read().decode('latin-1')
        
        if not text.strip():
            raise ValueError("TXT file is empty")
        
        return self._clean_text(text)
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize extracted text"""
        # Remove excessive whitespace
        text = re.sub(r'\n\s*\n', '\n\n', text)
        text = re.sub(r' +', ' ', text)
        
        # Remove special characters that might cause issues
        text = text.replace('\x00', '')
        text = text.replace('\r', '\n')
        
        # Normalize line endings
        text = text.strip()
        
        return text
    
    def extract_contact_info(self, text: str) -> dict:
        """
        Extract contact information using regex patterns
        This is a bonus feature for enhanced parsing
        """
        contact_info = {
            'email': None,
            'phone': None,
            'linkedin': None,
            'github': None
        }
        
        # Email pattern
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        email_match = re.search(email_pattern, text)
        if email_match:
            contact_info['email'] = email_match.group()
        
        # Phone pattern (various formats)
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phone_match = re.search(phone_pattern, text)
        if phone_match:
            contact_info['phone'] = phone_match.group()
        
        # LinkedIn pattern
        linkedin_pattern = r'linkedin\.com/in/[\w-]+'
        linkedin_match = re.search(linkedin_pattern, text, re.IGNORECASE)
        if linkedin_match:
            contact_info['linkedin'] = linkedin_match.group()
        
        # GitHub pattern
        github_pattern = r'github\.com/[\w-]+'
        github_match = re.search(github_pattern, text, re.IGNORECASE)
        if github_match:
            contact_info['github'] = github_match.group()
        
        return contact_info
    
    def validate_resume(self, text: str) -> dict:
        """
        Validate if the extracted text looks like a resume
        Returns validation results with suggestions
        """
        validation = {
            'is_valid': True,
            'warnings': [],
            'word_count': len(text.split()),
            'has_contact': False,
            'has_experience': False,
            'has_skills': False
        }
        
        # Check minimum length
        if validation['word_count'] < 50:
            validation['is_valid'] = False
            validation['warnings'].append("Text is too short to be a resume")
        
        # Check for contact information
        contact_keywords = ['email', '@', 'phone', 'linkedin', 'github']
        if any(keyword in text.lower() for keyword in contact_keywords):
            validation['has_contact'] = True
        else:
            validation['warnings'].append("No contact information detected")
        
        # Check for experience section
        experience_keywords = ['experience', 'work history', 'employment', 'position', 'role']
        if any(keyword in text.lower() for keyword in experience_keywords):
            validation['has_experience'] = True
        else:
            validation['warnings'].append("No experience section detected")
        
        # Check for skills section
        skills_keywords = ['skills', 'technologies', 'technical', 'proficient', 'expertise']
        if any(keyword in text.lower() for keyword in skills_keywords):
            validation['has_skills'] = True
        else:
            validation['warnings'].append("No skills section detected")
        
        return validation
