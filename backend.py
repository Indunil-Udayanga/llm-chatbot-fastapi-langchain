from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    groq_api_key  = groq_api_key,
    model = "openai/gpt-oss-120b",
    temperature = 0
)

prompt = ChatPromptTemplate.from_messages(
    [
    SystemMessage(content = "You are an intelligent chatbot. Answer the following questions."),
    MessagesPlaceholder(variable_name="history"),
    ("user", "{question}")

    ]
)

chain = prompt | llm | StrOutputParser()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

history = []

class Question(BaseModel):
    question: str

@app.post("/chat")
def chat(q: Question):
    response = chain.invoke({"history": history, "question": q.question})
    history.extend([HumanMessage(content=q.question), AIMessage(content=response)])
    return {"response": response}

from fastapi.responses import FileResponse
@app.get("/")
def home():
    return FileResponse("index.html")


