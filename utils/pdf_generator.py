from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import os

def create_pdf(text, filename="optimized_cv.pdf"):
    """
    Generate a professionally formatted PDF from CV text.
    
    Args:
        text (str): Generated CV content
        filename (str): Output PDF filename
    
    Returns:
        str: Path to the generated PDF file
    """
    # Create document
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    # Get default styles
    styles = getSampleStyleSheet()
    
    # Custom styles for better formatting
    styles.add(ParagraphStyle(
        name='CVHeading',
        parent=styles['Heading1'],
        fontSize=16,
        textColor='#2C3E50',
        spaceAfter=12,
        spaceBefore=12,
        bold=True
    ))
    
    styles.add(ParagraphStyle(
        name='CVSubheading',
        parent=styles['Heading2'],
        fontSize=12,
        textColor='#34495E',
        spaceAfter=6,
        spaceBefore=10,
        bold=True
    ))
    
    styles.add(ParagraphStyle(
        name='CVNormal',
        parent=styles['Normal'],
        fontSize=10,
        textColor='#000000',
        spaceAfter=6,
        alignment=TA_LEFT
    ))
    
    # Build content
    content = []
    lines = text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            content.append(Spacer(1, 0.1*inch))
            continue
        
        # Detect section headings (all caps or title case important sections)
        if line.isupper() or any(header in line for header in [
            'PROFESSIONAL SUMMARY', 'EXPERIENCE', 'EDUCATION', 
            'SKILLS', 'CERTIFICATIONS', 'Professional Summary',
            'Work Experience', 'Technical Skills'
        ]):
            content.append(Paragraph(line, styles['CVHeading']))
        # Detect subheadings (job titles, company names)
        elif line.endswith(':') or (len(line) < 100 and line[0].isupper() and '•' not in line):
            content.append(Paragraph(line, styles['CVSubheading']))
        else:
            # Normal text and bullet points
            content.append(Paragraph(line, styles['CVNormal']))
    
    # Build PDF
    doc.build(content)
    
    return filename