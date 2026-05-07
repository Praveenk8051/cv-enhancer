"""
CV Enhancer - Main Application Entry Point
Run this file to start the Streamlit application
"""
import os
import sys

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

if __name__ == "__main__":
    import subprocess
    
    # Run the Streamlit app
    subprocess.run([
        "streamlit", "run", 
        os.path.join("app", "streamlit_app.py"),
        "--server.port=8501",
        "--server.address=localhost"
    ])
