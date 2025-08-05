from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

# Optionally show warnings if keys are missing
if not os.getenv("GEMINI_API_KEY"):
    st.error("❌ GEMINI_API_KEY not found in environment.")
if not os.getenv("LANGCHAIN_API_KEY"):
    st.warning("⚠️ LANGCHAIN_API_KEY not found. LangChain tracking may not work.")

# LangSmith tracking
os.environ["LANGCHAIN_TRACING_V2"] = "true"

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please answer the following question."),
    ("human", "{input}"),
])

# Streamlit UI
st.title("💬 Chatbot using Gemini API")
input_text = st.text_input("Ask something:")

# LLM and chain setup
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY")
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
