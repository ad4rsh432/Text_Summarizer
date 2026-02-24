# SBERT Text Summarizer (Flask)

This project is a Flask web app that summarizes user-provided text using Sentence-BERT embeddings.

## Tech Stack

- Python
- Flask
- Sentence-BERT (`sentence-transformers`)

## How It Works

1. Input text is split into sentences.
2. SBERT generates a semantic embedding for each sentence.
3. Pairwise sentence similarity is computed with cosine similarity.
4. The highest-scoring sentences are selected and returned in original order.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open: `http://127.0.0.1:5000`

## Notes

- First run may take longer while the SBERT model is downloaded.
- Summary length is controlled by the ratio slider in the UI.
