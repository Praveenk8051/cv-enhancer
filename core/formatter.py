"""
CV formatting utilities for standardization and cleanup
"""
import re

def clean_text(text):
    """
    Clean and normalize text content.
    
    Args:
        text (str): Raw text to clean
    
    Returns:
        str: Cleaned text
    """
    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters that might break ATS
    text = re.sub(r'[^\w\s\-.,;:()\[\]/@#&+%]', '', text)
    
    # Normalize line breaks
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    
    return text.strip()


def format_bullet_points(text):
    """
    Ensure consistent bullet point formatting.
    
    Args:
        text (str): Text with bullet points
    
    Returns:
        str: Text with standardized bullet points
    """
    # Replace various bullet point characters with standard bullet
    bullet_chars = ['•', '●', '○', '◦', '▪', '▫', '–', '—', '-', '*']
    
    for char in bullet_chars:
        text = text.replace(f'{char} ', '• ')
        text = text.replace(f' {char}', ' •')
    
    return text


def extract_sections(cv_text):
    """
    Extract different sections from CV text.
    
    Args:
        cv_text (str): Full CV text
    
    Returns:
        dict: Dictionary with section names as keys and content as values
    """
    sections = {
        'summary': '',
        'experience': '',
        'education': '',
        'skills': '',
        'certifications': ''
    }
    
    # Common section headers
    patterns = {
        'summary': r'(PROFESSIONAL SUMMARY|SUMMARY|PROFILE|OBJECTIVE)(.*?)(?=EXPERIENCE|SKILLS|EDUCATION|$)',
        'experience': r'(WORK EXPERIENCE|EXPERIENCE|EMPLOYMENT HISTORY)(.*?)(?=EDUCATION|SKILLS|CERTIFICATIONS|$)',
        'education': r'(EDUCATION|ACADEMIC BACKGROUND)(.*?)(?=SKILLS|CERTIFICATIONS|EXPERIENCE|$)',
        'skills': r'(SKILLS|TECHNICAL SKILLS|COMPETENCIES)(.*?)(?=EDUCATION|CERTIFICATIONS|EXPERIENCE|$)',
        'certifications': r'(CERTIFICATIONS|CERTIFICATES|LICENSES)(.*?)(?=EDUCATION|SKILLS|EXPERIENCE|$)'
    }
    
    for section, pattern in patterns.items():
        match = re.search(pattern, cv_text, re.IGNORECASE | re.DOTALL)
        if match:
            sections[section] = match.group(2).strip()
    
    return sections


def calculate_ats_score(cv_text, job_keywords):
    """
    Calculate a basic ATS compatibility score.
    
    Args:
        cv_text (str): CV content
        job_keywords (list): List of important keywords from job description
    
    Returns:
        dict: Score and analysis
    """
    cv_lower = cv_text.lower()
    
    matched_keywords = []
    missing_keywords = []
    
    for keyword in job_keywords:
        if keyword.lower() in cv_lower:
            matched_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)
    
    score = (len(matched_keywords) / len(job_keywords) * 100) if job_keywords else 0
    
    return {
        'score': round(score, 2),
        'matched_keywords': matched_keywords,
        'missing_keywords': missing_keywords,
        'total_keywords': len(job_keywords)
    }


def validate_cv_structure(cv_text):
    """
    Validate if CV has essential sections for ATS.
    
    Args:
        cv_text (str): CV content
    
    Returns:
        dict: Validation results
    """
    required_sections = ['experience', 'education', 'skills']
    found_sections = []
    missing_sections = []
    
    for section in required_sections:
        pattern = re.compile(section, re.IGNORECASE)
        if pattern.search(cv_text):
            found_sections.append(section)
        else:
            missing_sections.append(section)
    
    return {
        'is_valid': len(missing_sections) == 0,
        'found_sections': found_sections,
        'missing_sections': missing_sections
    }
