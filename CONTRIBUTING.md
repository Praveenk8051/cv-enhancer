# Contributing to CV Enhancer

Thank you for your interest in contributing to CV Enhancer! This guide will help you get started.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- OpenAI API key

### Setup Development Environment

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/yourusername/cv-enhancer.git
   cd cv-enhancer
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

5. **Run the application**
   ```bash
   streamlit run app/streamlit_app.py
   ```

## 📝 Code Standards

### Python Style
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to all functions
- Keep functions small and focused

### Example Function
```python
def process_cv(cv_text, jd_text):
    """
    Process CV text and job description.
    
    Args:
        cv_text (str): Extracted CV content
        jd_text (str): Job description content
    
    Returns:
        dict: Processed CV data
    
    Raises:
        ValueError: If inputs are invalid
    """
    # Implementation
    pass
```

## 🔧 Project Structure

```
cv-enhancer/
├── app/                    # Streamlit UI
├── core/                   # Core business logic
│   ├── parser.py          # PDF parsing
│   ├── jd_processor.py    # Job description analysis
│   ├── llm_pipeline.py    # LLM integration
│   └── formatter.py       # CV formatting utilities
├── prompts/               # LLM prompt templates
├── utils/                 # Utility functions
└── tests/                 # Unit tests (TODO)
```

## 🎯 Areas for Contribution

### High Priority
- [ ] Add unit tests for all modules
- [ ] Support for DOCX and TXT file uploads
- [ ] Multiple LLM provider support (Anthropic, Gemini)
- [ ] CV templates and styling options
- [ ] Batch processing multiple job descriptions

### Medium Priority
- [ ] ATS keyword highlighting
- [ ] CV comparison tool
- [ ] Export to multiple formats (DOCX, TXT)
- [ ] Cover letter generation
- [ ] Analytics dashboard

### Low Priority
- [ ] User accounts and CV history
- [ ] Mobile app version
- [ ] Integration with job boards
- [ ] Multi-language support

## 🐛 Bug Reports

When reporting bugs, please include:
1. Description of the issue
2. Steps to reproduce
3. Expected vs actual behavior
4. Error messages (if any)
5. Environment details (OS, Python version)

Use the issue template on GitHub.

## ✨ Feature Requests

For new features:
1. Check existing issues first
2. Describe the feature clearly
3. Explain the use case
4. Provide examples if possible

## 🔄 Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clean, documented code
   - Follow existing patterns
   - Test your changes thoroughly

3. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: brief description of changes"
   ```
   
   Use conventional commits:
   - `Add:` for new features
   - `Fix:` for bug fixes
   - `Update:` for updates to existing features
   - `Refactor:` for code refactoring
   - `Docs:` for documentation changes

4. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create a Pull Request**
   - Provide a clear title and description
   - Reference any related issues
   - Include screenshots if applicable

## 🧪 Testing

Before submitting a PR:
```bash
# Run the app locally
streamlit run app/streamlit_app.py

# Test with different PDF files
# Verify error handling
# Check UI responsiveness
```

## 📚 Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [pdfplumber Documentation](https://github.com/jsvine/pdfplumber)
- [ReportLab Documentation](https://www.reportlab.com/docs/)

## 💬 Questions?

- Open an issue for questions
- Join discussions on GitHub
- Check existing documentation

## 📜 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

**Thank you for contributing to CV Enhancer! 🎉**
