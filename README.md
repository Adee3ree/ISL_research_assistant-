# ISL Research Assistant

A RAG-powered research assistant for Indian Sign Language papers built with LlamaIndex, Groq, and Streamlit.

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuration

Add your API keys to `.env`:
```
GROQ_API_KEY=your_key_here
COHERE_API_KEY=your_key_here
```

## Add Papers

Place PDF research papers inside the `data/` folder.

## Run
```bash
streamlit run app.py
```

## Project Structure
```
isl-research-assistant/
├── config.py      constants, API keys, model settings
├── indexer.py     PDF loading and vector index management
├── engine.py      LLM, embeddings, reranker, chat engine setup
├── app.py         Streamlit UI
└── data/          research papers (not tracked by git)
```

## Stack

- LlamaIndex   RAG framework
- Groq         LLM inference (LLaMA 3.3 70B)
- Cohere       reranking
- HuggingFace  local embeddings
- Streamlit    UI
