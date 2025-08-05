from fastapi import FastAPI
from langchain.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from langserve import add_routes
import uvicorn
from langchain_community.llms import Ollama

# Load environment variables
load_dotenv()

# Validate required keys
gemini_key = os.getenv("GEMINI_API_KEY")
langchain_key = os.getenv("LANGCHAIN_API_KEY")

if not gemini_key:
    raise EnvironmentError("❌ GEMINI_API_KEY not found in environment.")
if not langchain_key:
    print("⚠️ LANGCHAIN_API_KEY not found. LangChain tracking may not work.")

# Initialize FastAPI app
app = FastAPI(
    title="LangChain Server",
    description="API for LangChain applications",
    version="0.1.0"
)

# Models
gemini_model = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=gemini_key
)

ollama_model = Ollama(
    model="gemma3:4b"
)

# Prompts
prompt_essay = ChatPromptTemplate.from_template("Write me an essay about {input} with 100 words")
prompt_poem = ChatPromptTemplate.from_template("Write me a poem about {input} with 100 words")

# Add LangServe routes
add_routes(app, gemini_model, path="/gemini")  # raw model usage
add_routes(app, prompt_essay | gemini_model, path="/essay")
add_routes(app, prompt_poem | ollama_model, path="/poem")

# Run server
if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
