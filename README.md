# Pulse  – LLM Conversational Chatbot

An AI-powered conversational chatbot built using **Python, FastAPI, LangChain, and Groq LLM**.

Pulse enables natural language interactions with context-aware responses by maintaining conversation history.

## Features

- AI-powered conversational responses
- Conversation history management
- Context-aware follow-up questions
- FastAPI REST API integration
- Groq-hosted GPT-OSS-120B model
- Interactive web interface

## Technologies Used

- Python
- FastAPI
- LangChain
- Groq API
- GPT-OSS-120B
- Pydantic
- HTML, CSS, JavaScript
- Python-dotenv

## Architecture

```text
User
  ↓
Frontend (HTML/CSS/JS)
  ↓
FastAPI Backend
  ↓
LangChain Prompt Template
  ↓
Conversation History
  ↓
Groq LLM (GPT-OSS-120B)
  ↓
AI Response
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/Indunil-Udayanga/llm-chatbot-fastapi-langchain.git
cd llm-chatbot-fastapi-langchain
```

**2. Install dependencies**

```bash
pip install fastapi uvicorn langchain langchain-core langchain-groq python-dotenv
```

**3. Configure environment variables**

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

**4. Run the application**

```bash
uvicorn backend:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Future Improvements

- PDF document upload
- Retrieval-Augmented Generation (RAG)
- Persistent conversation history
- Streaming AI responses

## Author

**Indunil Udayanga**

Aspiring AI & Machine Learning Engineer | Computer Science Undergraduate

---

⭐ If you find this project interesting, consider giving it a star!
