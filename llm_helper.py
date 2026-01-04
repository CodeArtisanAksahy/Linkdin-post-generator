import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from config import MODEL_NAME

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name=MODEL_NAME
)
