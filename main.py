import os
import streamlit as st
from dotenv import load_dotenv
from ollama import Client
from streamlit.errors import StreamlitSecretNotFoundError

load_dotenv()


def get_setting(name: str) -> str | None:
    try:
        value = st.secrets.get(name)
    except StreamlitSecretNotFoundError as error:
        if error.error_id != "no-secrets-found":
            raise
        value = None
    return value or os.getenv(name)


API_KEY = get_setting("OLLAMA_API_KEY")
MODEL_NAME = get_setting("OLLAMA_MODEL")

if not API_KEY:
    st.error("Set OLLAMA_API_KEY in Streamlit Secrets or your environment/.env file.")
    st.stop()
if not MODEL_NAME:
    st.error("Set OLLAMA_MODEL in Streamlit Secrets or your environment/.env file.")
    st.stop()

client = Client(
    host = "https://ollama.com",
    headers={
        "Authorization": f"Bearer {API_KEY}"
    }
)

st.title("VediX: Ollama chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []  

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Enter your prompt here...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("assistant"):
        response_container = st.empty()
        full_response = ""

        for chunk in client.chat(
            model=MODEL_NAME, 
            messages=[{"role": "user", "content": prompt}],
            stream=True
        ):
            token = chunk["message"]["content"]
            full_response += token
            response_container.markdown(full_response + "▌")  # Show typing indicator  
        
        st.session_state.messages.append(
            {"role": "assistant", "content": full_response}
        )