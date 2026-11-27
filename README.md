# 🤖 Chat Model - LangChain FAQ Chatbot

A beginner-friendly LangChain project that demonstrates how to build a document-based FAQ chatbot using Google Gemini, BM25 retrieval, and LangChain runnables/chains.

## 📌 Project Overview

This project is a hands-on learning implementation of core LangChain concepts:

- **LLM Integration** – Connecting to Google Gemini (`gemini-3.1-flash-lite`) via `langchain-google-genai`
- **Output Parsing** – Using `StrOutputParser` to convert model responses into clean strings
- **Runnables & Chains** – Building pipelines with `RunnableLambda` and the `|` (pipe) operator
- **Document Loading** – Loading FAQ text files with `TextLoader`
- **Retrieval** – Splitting documents into chunks and retrieving relevant answers with `BM25Retriever`

The project uses a real-world **Academy FAQ** dataset (course fee, certificate, placement help, etc.) as the knowledge base.



## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/chat-model.git
cd chat-model




2. Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate


3. Install dependencies
pip install -r requirements.txt


4. Create your .env file
GOOGLE_API_KEY=your_google_api_key_here


5. Run any script
python main.py
python output_parser.py
python retriever_py.py