import streamlit as st
from core.parser import extract_text_from_pdf
from core.jd_processor import extract_jd_data
from core.llm_pipeline import generate_cv
from utils.pdf_generator import create_pdf

st.set_page_config(page_title="CV Enhancer", layout="wide")

st.title("🚀 ATS CV Enhancer")

uploaded_file = st.file_uploader("Upload Master CV (PDF)", type=["pdf"])
jd_text = st.text_area("Paste Job Description")

if st.button("Generate CV"):
    if uploaded_file and jd_text:
        with st.spinner("Processing..."):
            # Step 1: Extract CV text
            cv_text = extract_text_from_pdf(uploaded_file)

            # Step 2: Process JD
            jd_data = extract_jd_data(jd_text)

            # Step 3: Generate optimized CV
            final_cv = generate_cv(cv_text, jd_data)

            # Step 4: Generate PDF
            pdf_file = create_pdf(final_cv)

        st.success("CV Generated!")

        st.text_area("Generated CV", final_cv, height=400)

        with open(pdf_file, "rb") as f:
            st.download_button("Download PDF", f, file_name="optimized_cv.pdf")
    else:
        st.error("Please upload CV and paste Job Description")