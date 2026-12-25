# FinBase – AI-Powered FinTech Customer Support Assistant

## Project Overview
FinBase is an AI-powered customer support assistant built using Retrieval-Augmented Generation (RAG). It helps users get answers to FinTech-related questions using company documents.

## Key Features
- AI-powered customer support chatbot.
- PDF document processing.
- Text extraction using PyMuPDF.
- Text chunking using LangChain.
- Vector storage using ChromaDB.
- Context-based answers using Google Gemini.
- Source citations with document name and page number.
- Conversation history support.

## Technology Stack
- Python
- FastAPI
- React
- Google Gemini API
- ChromaDB
- LangChain
- PyMuPDF
- Render

## Project Structure
```text
finbase-customer-support-assistant/
├── backend/
│   ├── main.py
│   ├── index.py
│   ├── load.py
│   ├── answer.py
│   └── requirements.txt
├── frontend/
├── data/
└── README.md
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/rish8434/finbase-customer-support-assistant.git
```

2. Install dependencies:
```bash
pip install -r backend/requirements.txt
```

3. Configure your environment variables:
```text
GEMINI_API_KEY=your_api_key
```

4. Add company PDF documents to the data folder.

5. Build the vector database and start the backend using the project's indexing and startup scripts.

## Live Demo
https://finbase-customer-support-assistant.onrender.com

## GitHub Repository
https://github.com/rish8434/finbase-customer-support-assistant

## Author
Rishav Kumar

M.Sc. Data Science and Analytics
