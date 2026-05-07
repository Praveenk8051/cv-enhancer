import pdfplumber

def extract_text_from_pdf(uploaded_file):
    """
    Extract text content from a PDF file.
    
    Args:
        uploaded_file: File object or path to PDF file
    
    Returns:
        str: Extracted text from all pages
    
    Raises:
        Exception: If PDF cannot be read or is empty
    """
    text = ""
    
    try:
        with pdfplumber.open(uploaded_file) as pdf:
            for page_num, page in enumerate(pdf.pages, 1):
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
        
        # Check if any text was extracted
        if not text.strip():
            raise ValueError("No text could be extracted from the PDF. It may be scanned or image-based.")
        
        return text.strip()
    
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")