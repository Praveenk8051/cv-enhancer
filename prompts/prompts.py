"""
Prompt templates for LLM interactions
"""

JD_EXTRACTION_PROMPT = """
Analyze the following job description and extract key information in JSON format.

Extract:
1. Required Skills (technical and soft skills)
2. Tools & Technologies (programming languages, frameworks, software)
3. Key Responsibilities (main duties and tasks)
4. Important Keywords (terms that should appear in an ATS-optimized CV)
5. Experience Level (entry/mid/senior)
6. Education Requirements

Return the data in valid JSON format with the following structure:
{{
  "skills": ["skill1", "skill2", ...],
  "tools": ["tool1", "tool2", ...],
  "responsibilities": ["responsibility1", "responsibility2", ...],
  "keywords": ["keyword1", "keyword2", ...],
  "experience_level": "mid",
  "education": ["degree requirement"]
}}

Job Description:
{jd_text}
"""

CV_OPTIMIZATION_PROMPT = """
You are an expert resume optimizer and career consultant specializing in ATS (Applicant Tracking System) optimization.

**Your Task:**
Create an ATS-optimized CV that maximizes the candidate's chances of passing automated screening and impressing human recruiters.

**Requirements:**
1. **Relevance**: Use ONLY the most relevant experience, skills, and achievements from the Master CV that align with the job description
2. **ATS Optimization**: 
   - Include keywords from the job description naturally
   - Use standard section headings (Summary, Experience, Skills, Education)
   - Avoid tables, graphics, or complex formatting
3. **Length**: Keep the CV within 2 pages maximum
4. **Impact**: 
   - Start bullet points with strong action verbs
   - Quantify achievements with metrics where possible
   - Focus on results and impact, not just duties
5. **Structure**:
   - Professional Summary (3-4 lines highlighting key qualifications)
   - Work Experience (reverse chronological, relevant positions)
   - Skills (organized by category, matching job requirements)
   - Education
   - Certifications (if relevant)

**Formatting Guidelines:**
- Use clear section headers
- Write in third person or implied first person (no "I")
- Use bullet points for easy scanning
- Keep descriptions concise and impactful

**Master CV:**
{cv_text}

**Job Description Insights:**
{jd_data}

Generate a complete, ATS-optimized CV that positions this candidate as an ideal match for the role.
"""

SUMMARY_GENERATION_PROMPT = """
Create a compelling professional summary (3-4 sentences) for a CV based on:

**Candidate Background:**
{cv_text}

**Target Role:**
{jd_data}

The summary should:
1. Highlight years of experience and key expertise
2. Mention 2-3 most relevant skills or achievements
3. Show alignment with the target role
4. Be written in third person or implied first person
5. Be ATS-friendly (include relevant keywords)

Return only the summary text, no additional explanation.
"""

SKILLS_MATCHING_PROMPT = """
Compare the candidate's skills with job requirements and return a relevance score.

**Candidate Skills:**
{candidate_skills}

**Job Requirements:**
{job_requirements}

Return a JSON object with:
{{
  "matching_skills": ["skill1", "skill2", ...],
  "missing_skills": ["skill1", "skill2", ...],
  "relevance_score": 85,
  "recommendations": ["Add X to your skills section", ...]
}}
"""
