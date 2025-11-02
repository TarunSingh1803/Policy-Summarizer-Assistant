import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Google Gemini API
api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    raise ValueError("Please set GOOGLE_API_KEY in your .env file")

genai.configure(api_key=api_key)

# List available models to verify access
available_models = []
try:
    models = genai.list_models()
    for m in models:
        if 'generateContent' in m.supported_generation_methods:
            available_models.append(m.name)
            print(f"Available Model: {m.name}")
    print(f"All models: {available_models}")
except Exception as e:
    print(f"Error listing models: {e}")

def get_pdf_text(pdf_file):
    """Extract text from PDF file"""
    text = ""
    pdf_reader = PdfReader(pdf_file)
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def get_policy_summary(text):
    """Generate summary using Gemini API"""
    try:
        # Initialize Gemini Pro model
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Create prompt for policy summary
        prompt = f"""
        Please analyze this insurance policy and provide a concise summary (around 200 words) covering:
        1. Key coverage points
        2. Important exclusions
        3. Coverage limits and deductibles
        4. Key terms and conditions
        
        Here's the policy text:
        {text}
        """
        
        # Generate response
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        st.error(f"Error generating summary: {str(e)}")
        return None

def main():
    st.set_page_config(page_title="Policy Summary Assistant", layout="wide")
    
    st.title("📄 Policy Summary Assistant")
    st.markdown("""
    Upload your insurance policy document (PDF) to get a concise summary of coverage, 
    exclusions, and limits in plain language.
    """)
    
    uploaded_file = st.file_uploader("Choose your policy document", type=['pdf'])
    
    if uploaded_file is not None:
        try:
            with st.spinner('Reading and analyzing the policy...'):
                # Extract text from PDF
                text = get_pdf_text(uploaded_file)
                
                # Generate summary
                summary = get_policy_summary(text)
                
                if summary:
                    # Display summary
                    st.subheader("Policy Summary")
                    st.write(summary)
                    
                    # Optional: Display original text in expander
                    with st.expander("View Original Policy Text"):
                        st.text(text)
                else:
                    st.error("Failed to generate summary. Please check your API key and try again.")
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")

if __name__ == "__main__":
    main()