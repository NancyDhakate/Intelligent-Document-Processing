# core/extract_optimized.py
from typing import List
import re
import pdfplumber
from pypdf import PdfReader
from concurrent.futures import ThreadPoolExecutor
import io

HEADER_FOOTER_HINTS = [
    r"^\s*Prospectus.*\d{4}\s*$",
    r"^\s*This document.*$",
]

def _clean_block(block: str) -> str:
    text = re.sub(r"[ \t]+", " ", block)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def extract_text_from_pdf_fast(file_bytes: bytes) -> str:
    """Optimized PDF text extraction using bytes directly"""
    try:
        # Try pypdf first (faster)
        reader = PdfReader(io.BytesIO(file_bytes))
        pages_text = []
        
        for page in reader.pages:
            text = (page.extract_text() or "").strip()
            pages_text.append(text)
        
        # Only use pdfplumber for empty pages
        empty_pages = [i for i, text in enumerate(pages_text) if not text]
        
        if empty_pages:
            with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
                for i in empty_pages:
                    if i < len(pdf.pages):
                        pages_text[i] = (pdf.pages[i].extract_text() or "").strip()
        
        # Filter and clean
        filtered_pages = []
        for page_text in pages_text:
            lines = [ln for ln in page_text.splitlines() 
                    if not any(re.match(h, ln) for h in HEADER_FOOTER_HINTS)]
            filtered_pages.append("\n".join(lines))
        
        return _clean_block("\n\n".join(filtered_pages))
    
    except Exception as e:
        return f"Error extracting text: {str(e)}"