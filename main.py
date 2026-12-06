import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors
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


API_KEY = get_setting("GEMINI_API_KEY")
MODEL_NAME = get_setting("GEMINI_MODEL")

if not API_KEY:
    st.error("Set GEMINI_API_KEY in Streamlit Secrets or your environment/.env file.")
    st.stop()
if not MODEL_NAME:
    st.error("Set GEMINI_MODEL in Streamlit Secrets or your environment/.env file.")
    st.stop()

client = genai.Client(api_key=API_KEY)

st.title("VediX: Gemini chatbot")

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

        try:
            for chunk in client.models.generate_content_stream(
                model=MODEL_NAME,
                contents=prompt,
            ):
                token = chunk.text or ""
                full_response += token
                response_container.markdown(full_response + "▌")
        except errors.ServerError as error:
            st.error(
                f"Gemini is temporarily unavailable (HTTP {error.status_code}). "
                "Please try again shortly. If this keeps happening, set "
                "GEMINI_MODEL=gemini-3.6-flash in your .env file and restart the app."
            )
        else:
            st.session_state.messages.append(
                {"role": "assistant", "content": full_response}
            )