from openai import OpenAI
import os
import json
from prompts.prompts import JD_EXTRACTION_PROMPT

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_jd_data(jd_text):
    """
    Extract structured data from a job description using LLM.
    
    Args:
        jd_text (str): Raw job description text
    
    Returns:
        str: JSON string containing extracted job requirements
    """
    prompt = JD_EXTRACTION_PROMPT.format(jd_text=jd_text)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format={"type": "json_object"}
    )

    return response.choices[0].message.content