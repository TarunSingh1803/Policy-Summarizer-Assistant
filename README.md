# Policy Summary Assistant

A GenAI tool that reads insurance policy documents and generates concise, plain-language summaries using Google's Gemini API and Streamlit.

## Features

- Upload PDF insurance policy documents
- Generate 200-word summaries covering:
  - Key coverage points
  - Important exclusions
  - Coverage limits and deductibles
  - Key terms and conditions
- View original policy text alongside the summary

## Setup

1. Clone this repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the project root with your Google API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```
4. Run the Streamlit app:
   ```
   streamlit run app.py
   ```

## Usage

1. Open the app in your web browser (default: http://localhost:8501)
2. Upload your insurance policy PDF
3. Wait for the analysis to complete
4. View the generated summary
5. Optionally, expand to view the original policy text

## Technologies Used

- Streamlit
- Google Gemini API
- PyPDF2
- Python-dotenv

## Note

Make sure to replace `your_api_key_here` in the `.env` file with your actual Google API key. You can get one from the [Google AI Studio](https://makersuite.google.com/app/apikey).