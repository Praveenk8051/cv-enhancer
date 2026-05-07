from openai import OpenAI
import os
from prompts.prompts import CV_OPTIMIZATION_PROMPT

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_cv(cv_text, jd_data):
    """
    Generate an ATS-optimized CV based on master CV and job description.
    
    Args:
        cv_text (str): Extracted text from the master CV
        jd_data (str): Analyzed job description data
    
    Returns:
        str: Generated optimized CV content
    """
    prompt = CV_OPTIMIZATION_PROMPT.format(
        cv_text=cv_text,
        jd_data=jd_data
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content