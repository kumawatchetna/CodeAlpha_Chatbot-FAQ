# CodeAlpha FAQ Chatbot

A simple FAQ chatbot built with Python, Streamlit, NLTK, TF-IDF, and cosine similarity.
Its sample FAQ dataset is based on the CodeAlpha AI Internship instructions.

## Features
- Chat-style Streamlit interface
- NLTK tokenization and stemming
- TF-IDF question vectorization
- Cosine-similarity FAQ matching
- Fallback response for questions without a close match
- FAQ list and chat reset

## Run in VS Code

1. Open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Create and activate a virtual environment (optional but recommended):

   Windows:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

5. Start the app:
   ```bash
   python -m streamlit run app.py
   ```

6. Streamlit will open the chatbot in your browser. If it does not, open the local URL printed in the terminal (usually http://localhost:8501).

## Add or edit FAQs
Edit `faqs.json`. Each entry must contain:
```json
{
  "question": "Your question?",
  "answer": "Your answer."
}
```

Keep the JSON valid (double quotes and commas between entries).
