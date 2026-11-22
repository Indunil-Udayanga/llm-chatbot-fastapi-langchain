# LLM Chatbot using FastAPI, LangChain & Groq

## Overview

This project is an AI-powered conversational chatbot built using Python, FastAPI, LangChain, and Groq LLM.

It allows users to interact with an AI assistant through natural language conversations. The chatbot maintains conversation history and uses previous messages to generate context-aware responses.

## Technologies Used

- Python
- FastAPI
- LangChain
- Groq API
- GPT-OSS-120B
- Pydantic
- HTML, CSS, JavaScript
- Python-dotenv

## Features

- AI-powered conversational responses
- Natural language interaction
- Conversation history management
- Context-aware responses using previous messages
- REST API using FastAPI
- Groq LLM integration
- Frontend and backend communication using API endpoints

## Architecture

User Question → FastAPI Backend → LangChain Prompt Template → Groq LLM → Output Parser → AI Response

Conversation history is included in the prompt to provide conversational context.

## How It Works

1. The user sends a question through the chatbot interface.
2. FastAPI receives the question through the `/chat` endpoint.
3. LangChain combines the question with previous conversation history.
4. The Groq LLM generates a response.
5. The output parser extracts the response text.
6. The conversation history is updated.
7. The AI-generated response is returned to the user.

## Installation

```bash
git clone https://github.com/Indunil-Udayanga/llm-chatbot-fastapi-langchain.git

cd llm-chatbot-fastapi-langchain

pip install fastapi uvicorn langchain langchain-groq python-dotenv
```

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

## Run the Application

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

## API Endpoint

**POST** `/chat`

Example request:

```json
{
    "question": "What is Artificial Intelligence?"
}
```

Example response:

```json
{
    "response": "Artificial Intelligence is..."
}
```

## Future Improvements

- User-specific conversation history
- Persistent chat history
- Streaming AI responses
- Conversational RAG integration
- Improved frontend chat interface

## Author

**Indunil Udayanga**

Aspiring AI & Machine Learning Engineer | Computer Science Undergraduate

GitHub: https://github.com/Indunil-Udayanga
