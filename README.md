
# handbook-rag


A Retrieval-Augmented Generation (RAG) system for querying handbook PDFs using semantic search and Google's Gemini AI.

## Overview

handbook-rag implements an intelligent question-answering system that:
- Parses PDF handbooks into semantic chunks with section awareness
- Creates vector embeddings using sentence transformers
- Performs semantic search with FAISS for efficient retrieval
- Generates context-aware answers using Google Gemini 2.0 Flash
- Provides both CLI and Streamlit web interfaces

## Features

- **Smart PDF Parsing**: Extracts and chunks content with sliding windows and section detection
- **Semantic Search**: Uses `all-MiniLM-L6-v2` embeddings with cosine similarity
- **RAG Pipeline**: Retrieves relevant chunks and generates grounded answers with page citations
- **Dual Interface**: Command-line tool and interactive Streamlit web app
- **Safety Guardrails**: Configured to answer only from handbook context

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd cv_project

# Install dependencies
pip install -e .
```

## Setup

1. **Place your handbook PDF** in `data/handbook.pdf`

2. **Set Google API Key** (get one from [Google AI Studio](https://aistudio.google.com/)):
   ```bash
   export GOOGLE_API_KEY="your-api-key-here"
   ```

3. **Build the search index**:
   ```bash
   python scripts/build_index.py
   ```

## Usage

### Command Line Interface

```bash
fyp-rag ask "What are the submission deadlines?"
```

### Streamlit Web App

```bash
streamlit run fyp_rag/ui/streamlit_app.py
```

Then open your browser to the displayed URL (typically `http://localhost:8501`).

## Project Structure

```
fyp_rag/
├── config.py          # Configuration (chunk size, model settings, paths)
├── models.py          # Data models (Chunk schema)
├── pdf_parser.py      # PDF extraction with sliding window chunking
├── encoder.py         # Sentence transformer embedding model
├── index.py           # FAISS index building and loading
├── retriever.py       # Semantic search retrieval
├── prompt.py          # RAG pipeline with Gemini integration
└── ui/
    ├── cli.py         # Typer-based CLI
    └── streamlit_app.py  # Streamlit web interface
```

## Configuration

Key parameters in [config.py](fyp_rag/config.py):

- `EMBED_MODEL`: Sentence transformer model (default: `all-MiniLM-L6-v2`)
- `CHUNK_SIZE`: Token window size (default: 350)
- `CHUNK_OVERLAP`: Overlap between chunks (default: 30% of chunk size)
- `TOP_K`: Number of chunks to retrieve (default: 5)
- `SIM_THRESHOLD`: Minimum similarity score (default: 0.25)

## Technical Stack

- **PDF Processing**: pdfplumber
- **Embeddings**: sentence-transformers (all-MiniLM-L6-v2)
- **Vector Search**: FAISS (Facebook AI Similarity Search)
- **LLM**: Google Gemini 2.0 Flash
- **CLI**: Typer
- **Web UI**: Streamlit
- **Data Validation**: Pydantic

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run linting
ruff check .

# Run tests
pytest
```

## License

MIT

## Author

Adeel Haider
