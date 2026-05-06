from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_cv(cv_text, jd_data):
    prompt = f"""
    You are an expert resume optimizer.

    Task:
    - Create an ATS-optimized CV
    - Use ONLY relevant experience from Master CV
    - Align with Job Description
    - Include strong summary
    - Keep it within 2 pages
    - Use bullet points with impact

    Master CV:
    {cv_text}

    Job Description Insights:
    {jd_data}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content