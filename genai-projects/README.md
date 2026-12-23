# Two Generative AI projects

1. `pdf_qa_bot`: ask questions about a PDF and get answers with page numbers (RAG).
2. `expense_agent`: an agent that calls tools to answer spending questions.

## Run (Python 3.10 or newer), inside either folder
    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    copy .env.example .env          (Mac/Linux: cp .env.example .env)
Put your key from Google AI Studio in `.env`, then:

    streamlit run app.py

The PDF bot downloads a small embedding model on first run.
Free-tier data may be used by Google to improve its products, so use no private documents.
Never upload `.env` to GitHub.

## Make it yours
Replace the sample data in `tools.py` with calls to your Expense Tracker's REST API.
Test 10 questions, check every answer by hand, and note the results here.
