# RAG-Based Customer Support Assistant

## Project Overview
This project is a Retrieval-Augmented Generation (RAG) based Customer Support System that answers user queries using PDF documents such as refund policy and shipping policy.

## Features
- PDF document ingestion
- Text chunking and embeddings
- Vector database using ChromaDB
- Semantic search-based retrieval
- LLM-based response generation
- LangGraph workflow orchestration
- Human-in-the-Loop (HITL) escalation

## Tech Stack
- Python
- LangChain
- LangGraph
- ChromaDB
- Sentence Transformers
- Transformers

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Run the project:
   python main.py

## Project Structure
- data/ → PDF files
- src/ → core modules
- main.py → entry point

## Author
Nirmitha