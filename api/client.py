import requests
import streamlit as st

st.set_page_config(page_title="LangServe Client", layout="centered")

st.title("LangServe API Client")

input_text = st.text_input("Enter a topic for an Essay for 5 years old kid (Gemini):")
input_text2 = st.text_input("Enter a topic for a Poem (Ollama):")

def get_gemini_response(input_text):
    try:
        response = requests.post(
            "http://localhost:8000/essay/invoke", 
            json={"input": {"input": input_text}}
        )
        response.raise_for_status()
        return response.json()['output']['content']
    except Exception as e:
        return f"❌ Gemini API Error: {str(e)}"

def get_ollama_response(input_text):
    try:
        response = requests.post(
            "http://localhost:8000/poem/invoke", 
            json={"input": {"input": input_text}}
        )
        response.raise_for_status()
        return response.json()['output']['content']
    except Exception as e:
        return f"❌ Ollama API Error: {str(e)}"

# Essay
if input_text:
    st.subheader("📝 Essay (Gemini)")
    st.write(get_gemini_response(input_text))

# Poem
if input_text2:
    st.subheader("🎭 Poem (Ollama)")
    st.write(get_ollama_response(input_text2))
