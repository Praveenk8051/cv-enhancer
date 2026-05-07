# 🚀 CV Enhancer - ATS-Optimized Resume Generator

An intelligent CV optimization tool that uses LLM (Large Language Models) to create ATS-friendly resumes tailored to specific job descriptions.

## 📋 Overview

CV Enhancer analyzes your master CV and a target job description to automatically generate an optimized resume that:
- Passes Applicant Tracking Systems (ATS)
- Highlights relevant experience and skills
- Matches job requirements
- Maintains professional formatting
- Stays within 2 pages

## ✨ Features

- **PDF Upload**: Upload your master CV in PDF format
- **Smart Extraction**: Automatic text extraction from PDF documents
- **JD Analysis**: Intelligent job description parsing to extract:
  - Required skills and tools
  - Key responsibilities
  - Important keywords
- **LLM-Powered Optimization**: Uses OpenAI GPT-4o-mini for intelligent CV tailoring
- **ATS-Friendly Output**: Generates resumes optimized for Applicant Tracking Systems
- **PDF Export**: Download your optimized CV as a PDF
- **User-Friendly Interface**: Clean Streamlit web interface

## 🔄 High-Level Flow

```
User Uploads:
- Master CV (PDF)
- Job Description
        ↓
1. Extract CV text from PDF
        ↓
2. Analyze Job Description
   - Extract skills, tools, responsibilities, keywords
        ↓
3. Generate optimized CV using LLM
   - Match relevant experience
   - Align with job requirements
   - Create strong summary
   - Format with impact-focused bullet points
        ↓
4. Convert generated CV to PDF
        ↓
5. Return downloadable ATS-friendly CV
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **LLM**: OpenAI GPT-4o-mini
- **PDF Processing**: pdfplumber
- **PDF Generation**: ReportLab
- **Language**: Python 3.8+

## 📁 Project Structure

```
cv-enhancer/
├── app/
│   └── streamlit_app.py      # Main Streamlit application
├── core/
│   ├── parser.py              # PDF text extraction
│   ├── jd_processor.py        # Job description analysis
│   ├── llm_pipeline.py        # LLM-based CV generation
│   └── formatter.py           # CV formatting utilities
├── prompts/
│   └── prompts.py             # LLM prompt templates
├── utils/
│   └── pdf_generator.py       # PDF creation utilities
├── app.py                      # Application entry point
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- (Optional) Docker for containerized deployment

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cv-enhancer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

### 🐳 Docker Deployment (Recommended)

```bash
# Build and run with Docker Compose
docker-compose up -d

# Or build manually
docker build -t cv-enhancer .
docker run -p 8501:8501 -e OPENAI_API_KEY=your_key cv-enhancer
```

Access at `http://localhost:8501`

## 💻 Usage

### Running the Application

```bash
streamlit run app/streamlit_app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the CV Enhancer

1. **Upload Master CV**: Click "Upload Master CV (PDF)" and select your comprehensive CV
2. **Paste Job Description**: Copy and paste the job description into the text area
3. **Generate CV**: Click "Generate CV" button
4. **Review**: Check the generated CV in the preview area
5. **Download**: Click "Download PDF" to save your optimized CV

## 🔑 Key Components

### Parser (`core/parser.py`)
Extracts text content from PDF files using pdfplumber.

### JD Processor (`core/jd_processor.py`)
Analyzes job descriptions using LLM to extract:
- Technical skills required
- Tools and technologies
- Key responsibilities
- Important keywords for ATS

### LLM Pipeline (`core/llm_pipeline.py`)
Generates optimized CVs by:
- Matching relevant experience from master CV
- Aligning content with job requirements
- Creating impactful summaries
- Formatting for ATS compatibility

### PDF Generator (`utils/pdf_generator.py`)
Converts the generated CV text into a professionally formatted PDF document.

## ⚙️ Configuration

### Model Selection
The application uses `gpt-4o-mini` by default. You can modify the model in:
- `core/llm_pipeline.py` (line 26)
- `core/jd_processor.py` (line 22)

### Temperature Settings
- JD Processor: `temperature=0` (deterministic output)
- CV Generator: `temperature=0.7` (creative optimization)

## 📝 Best Practices

1. **Master CV**: Upload a comprehensive CV with all your experience
2. **Job Description**: Include the complete job posting for best results
3. **Review Output**: Always review and customize the generated CV
4. **Multiple Iterations**: Generate multiple versions for different job applications

## 🔒 Privacy & Security

- All processing happens via OpenAI API
- No data is stored permanently on the server
- Uploaded files are processed in memory only
- Ensure your OpenAI API key is kept secure

## 🐛 Troubleshooting

### Common Issues

**Issue**: PDF upload fails
- **Solution**: Ensure the PDF is not password-protected or corrupted

**Issue**: API key error
- **Solution**: Verify your `.env` file contains a valid OpenAI API key

**Issue**: Poor CV quality
- **Solution**: Provide more detailed job description and comprehensive master CV

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenAI for GPT models
- Streamlit for the web framework
- pdfplumber for PDF processing
- ReportLab for PDF generation

---

**Note**: This tool is designed to assist in CV optimization. Always review and customize the generated content before submitting to employers.
