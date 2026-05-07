import streamlit as st
from core.parser import extract_text_from_pdf
from core.jd_processor import extract_jd_data
from core.llm_pipeline import generate_cv
from utils.pdf_generator import create_pdf
import os

st.set_page_config(
    page_title="CV Enhancer", 
    layout="wide",
    page_icon="🚀"
)

# Header
st.title("🚀 ATS CV Enhancer")
st.markdown("Transform your CV into an ATS-optimized resume tailored to any job description")

# Sidebar with instructions
with st.sidebar:
    st.header("📖 How to Use")
    st.markdown("""
    1. **Upload** your master CV (PDF format)
    2. **Paste** the complete job description
    3. **Click** Generate CV button
    4. **Review** the optimized CV
    5. **Download** as PDF
    
    ---
    
    ### 💡 Tips
    - Use a comprehensive master CV
    - Include full job description
    - Review and customize output
    - Generate multiple versions
    """)
    
    st.header("⚙️ Settings")
    show_jd_analysis = st.checkbox("Show JD Analysis", value=False)

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📄 Upload Master CV")
    uploaded_file = st.file_uploader(
        "Upload your comprehensive CV",
        type=["pdf"],
        help="Upload a PDF file containing your complete work history"
    )

with col2:
    st.subheader("📋 Job Description")
    jd_text = st.text_area(
        "Paste the job description here",
        height=200,
        placeholder="Copy and paste the complete job description including requirements, responsibilities, and qualifications..."
    )

# Generate button
col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
with col_btn2:
    generate_btn = st.button("🎯 Generate Optimized CV", use_container_width=True, type="primary")

# Processing
if generate_btn:
    if not uploaded_file:
        st.error("⚠️ Please upload your master CV (PDF)")
    elif not jd_text or len(jd_text.strip()) < 50:
        st.error("⚠️ Please provide a complete job description (at least 50 characters)")
    else:
        try:
            # Progress tracking
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Step 1: Extract CV text
            status_text.text("📖 Extracting text from your CV...")
            progress_bar.progress(20)
            cv_text = extract_text_from_pdf(uploaded_file)
            
            if not cv_text or len(cv_text.strip()) < 100:
                st.error("❌ Could not extract sufficient text from the PDF. Please ensure the PDF is not scanned or corrupted.")
                st.stop()

            # Step 2: Process JD
            status_text.text("🔍 Analyzing job description...")
            progress_bar.progress(40)
            jd_data = extract_jd_data(jd_text)
            
            # Show JD analysis if enabled
            if show_jd_analysis:
                with st.expander("📊 Job Description Analysis"):
                    st.json(jd_data)

            # Step 3: Generate optimized CV
            status_text.text("✨ Generating your optimized CV...")
            progress_bar.progress(60)
            final_cv = generate_cv(cv_text, jd_data)

            # Step 4: Generate PDF
            status_text.text("📝 Creating PDF...")
            progress_bar.progress(80)
            pdf_file = create_pdf(final_cv)
            
            progress_bar.progress(100)
            status_text.text("✅ Complete!")
            
            st.success("🎉 Your ATS-optimized CV has been generated!")
            
            # Display results
            st.markdown("---")
            
            col_result1, col_result2 = st.columns([2, 1])
            
            with col_result1:
                st.subheader("📄 Generated CV")
                st.text_area(
                    "Review your optimized CV",
                    final_cv,
                    height=500,
                    label_visibility="collapsed"
                )
            
            with col_result2:
                st.subheader("📥 Download")
                
                # Read the PDF file
                with open(pdf_file, "rb") as f:
                    pdf_data = f.read()
                
                st.download_button(
                    label="⬇️ Download PDF",
                    data=pdf_data,
                    file_name="optimized_cv.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
                
                st.info("""
                **Next Steps:**
                1. Review the generated CV
                2. Customize as needed
                3. Proofread carefully
                4. Save and apply!
                """)
                
                # Cleanup
                if os.path.exists(pdf_file):
                    os.remove(pdf_file)
            
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
            st.info("Please check your API key and try again.")
            
else:
    # Welcome state
    st.info("👆 Upload your CV and paste a job description to get started!")
    
    # Example/Demo section
    with st.expander("🎬 See Example"):
        st.markdown("""
        **Example Job Description Input:**
        ```
        Senior Software Engineer
        
        We are seeking an experienced Software Engineer with 5+ years of experience
        in Python, React, and AWS. The ideal candidate will have strong experience
        in building scalable web applications, RESTful APIs, and cloud infrastructure.
        
        Requirements:
        - 5+ years of software development experience
        - Proficiency in Python, JavaScript, React
        - Experience with AWS (EC2, S3, Lambda)
        - Strong understanding of database design (PostgreSQL, MongoDB)
        - Experience with CI/CD pipelines
        ```
        
        The tool will extract key requirements and tailor your CV to match!
        """)

# Footer
st.markdown("---")
st.caption("💼 CV Enhancer | Powered by AI | Made with ❤️")