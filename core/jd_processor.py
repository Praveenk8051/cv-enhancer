from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_jd_data(jd_text):
    prompt = f"""
    Extract:
    - Skills
    - Tools
    - Key responsibilities
    - Important keywords

    Return JSON.

    Job Description:
    {jd_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content