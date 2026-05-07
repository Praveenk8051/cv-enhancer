# Quick Start Guide - CV Enhancer

Get your ATS-optimized CV in 5 minutes!

## ⚡ Installation

```bash
# 1. Clone the repository
git clone <repository-url>
cd cv-enhancer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up API key
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=your_key_here

# 4. Run the app
streamlit run app/streamlit_app.py
```

## 🎯 Usage

### Step 1: Prepare Your Documents
- **Master CV**: A comprehensive PDF with ALL your experience
- **Job Description**: Complete job posting text

### Step 2: Upload & Generate
1. Open http://localhost:8501 in your browser
2. Upload your master CV (PDF)
3. Paste the job description
4. Click "Generate Optimized CV"
5. Download your ATS-optimized CV!

## 💡 Tips for Best Results

### Master CV Should Include:
- ✅ All work experience (even old jobs)
- ✅ Complete skills list
- ✅ All certifications and education
- ✅ Detailed achievements with metrics
- ✅ Full project descriptions

### Job Description Should Include:
- ✅ Complete requirements section
- ✅ Responsibilities and duties
- ✅ Required skills and tools
- ✅ Qualifications
- ✅ Company information (helps with tone)

### Don't Include:
- ❌ Generic job boards summaries
- ❌ Shortened or partial descriptions
- ❌ Multiple job descriptions at once

## 🔧 Troubleshooting

### PDF Upload Fails
```
Problem: "Could not extract text from PDF"
Solution: 
- Ensure PDF is not password-protected
- Avoid scanned/image-based PDFs
- Try re-saving the PDF from your editor
```

### API Key Error
```
Problem: "OpenAI API key error"
Solution:
1. Check .env file exists in root directory
2. Verify API key is correct (no extra spaces)
3. Ensure you have OpenAI API credits
```

### Short or Poor Output
```
Problem: Generated CV is too short or low quality
Solution:
- Provide more detailed master CV
- Include complete job description
- Make sure PDF text extracted properly
```

## 🎨 Customization

### Change OpenAI Model
Edit `core/llm_pipeline.py`:
```python
model="gpt-4o-mini"  # Change to "gpt-4" for better quality
```

### Adjust Creativity
Edit `core/llm_pipeline.py`:
```python
temperature=0.7  # Lower (0.3) = conservative, Higher (0.9) = creative
```

### Modify Prompts
Edit files in `prompts/prompts.py` to customize how the CV is generated

## 📊 Understanding the Output

The generated CV includes:

1. **Professional Summary**: 3-4 lines highlighting your fit for the role
2. **Work Experience**: Relevant positions with impact-focused bullets
3. **Skills**: Categorized technical and soft skills
4. **Education**: Academic background
5. **Certifications**: Relevant certifications (if any)

## 🚀 Advanced Usage

### Generate Multiple Versions
```python
# Run the app multiple times with different settings
# Compare outputs and pick the best
# Combine elements from multiple versions
```

### Combine with Manual Editing
1. Generate base CV with the tool
2. Download PDF
3. Edit in your preferred editor
4. Final proofread and customization

## 📈 ATS Best Practices

The tool follows these ATS best practices:

✅ **Standard section headers** (Experience, Education, Skills)  
✅ **No tables or graphics**  
✅ **Simple bullet points**  
✅ **Keyword optimization**  
✅ **Chronological order**  
✅ **Standard fonts**  
✅ **No headers/footers**  

## 🔐 Privacy & Security

- Files processed in memory only
- No permanent storage
- Data sent to OpenAI API (see their privacy policy)
- Delete generated PDFs after download

## 📞 Need Help?

- 📖 Read the full [README.md](README.md)
- 🐛 Report issues on GitHub
- 💬 Check [CONTRIBUTING.md](CONTRIBUTING.md)
- 📚 Review example outputs in `examples/` folder

---

**Happy job hunting! 🎉**
