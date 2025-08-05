from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
from dotenv import load_dotenv
import os


load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"] = "true"

if not os.getenv("GEMINI_API_KEY"):
    st.error("❌ GEMINI_API_KEY not found in environment.")
if not os.getenv("LANGCHAIN_API_KEY"):
    st.warning("⚠️ LANGCHAIN_API_KEY not found. LangChain tracking may not work.")
# Prompt template

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please answer the following question."),
    ("human", "{input}"),
])

st.title("💬 Chatbot using Ollama")
input_text = st.text_input("Ask something:")

llm = Ollama(
    model="gemma3:4b"
)
output_parser = StrOutputParser()
chain = prompt | llm | output_parser
# Response
if input_text:
    with st.spinner("Thinking..."):
        try:
            response = chain.invoke({"input": input_text})
            st.success("✅ Response:")
            st.write(response)
        except Exception as e:
            st.error(f"❌ Error: {e}")
# Note: This code uses the Ollama model "gemma3:4b" for demonstration purposes.
# You can replace it with any other model available in your Ollama setup.