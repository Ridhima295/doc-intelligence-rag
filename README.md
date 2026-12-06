# AI-Powered Document Intelligence Assistant (RAG)

A full-stack **Retrieval-Augmented Generation (RAG)** web application built with **Python, Django, NumPy, PyPDF, and Google Gemini API**. Users can upload `.pdf` or `.txt` documents and ask natural-language questions, receiving strictly context-grounded answers alongside verified page-level source citations.

## Live Demo Preview
![AI Document Intelligence Assistant Demo](screenshots/demo.png)

## Key Features
- **Document Ingestion & Chunking:** Extracts text page-by-page from `.pdf` and `.txt` files while preserving page metadata.
- **Semantic Vector Search:** Converts document chunks and queries into dense vector embeddings (`gemini-embedding-001`) and retrieves top matches using cosine similarity.
- **Hallucination Guardrails:** Uses `gemini-3.5-flash-lite` with strict system prompting so answers rely *only* on uploaded document excerpts.
- **Verifiable Citations:** Displays the exact source passages and page numbers behind every generated response.

## Tech Stack
- **Backend:** Python 3.12, Django
- **AI & Embeddings:** Google GenAI SDK (`gemini-3.5-flash-lite`, `gemini-embedding-001`)
- **Document Parsing & Math:** PyPDF, NumPy
- **Frontend:** HTML5, Bootstrap 5

## Setup & Local Installation
1. Clone the repository:
   ```bash
   git clone https://github.com<your-username>/doc-intelligence-rag.git
   cd doc-intelligence-rag
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   python -m pip install -r requirements.txt
   ```
3. Create a `.env` file in the root directory and add your free Google AI Studio key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
4. Run migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```