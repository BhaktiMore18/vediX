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
FALLBACK_MODEL = "gemini-3.6-flash"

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
        model_names = [MODEL_NAME]
        if MODEL_NAME != FALLBACK_MODEL:
            model_names.append(FALLBACK_MODEL)

        try:
            for model_index, model_name in enumerate(model_names):
                try:
                    for chunk in client.models.generate_content_stream(
                        model=model_name,
                        contents=prompt,
                    ):
                        token = chunk.text or ""
                        full_response += token
                        response_container.markdown(full_response + "▌")
                except errors.ServerError as error:
                    if (
                        error.code == 503
                        and model_index == 0
                        and len(model_names) > 1
                        and not full_response
                    ):
                        st.info(
                            f"{model_name} is busy. Trying {FALLBACK_MODEL} instead."
                        )
                        continue
                    raise
                break
        except errors.APIError as error:
            if full_response:
                response_container.markdown(full_response)
            if error.code == 429:
                st.error(
                    "Gemini rate limit or free-tier quota reached. Please try "
                    "again later or check your Google AI Studio usage."
                )
            elif error.code == 503:
                st.error(
                    "Gemini is temporarily unavailable. Please try again shortly."
                )
            else:
                st.error(
                    f"Gemini request failed (HTTP {error.code}, {error.status})."
                )
        else:
            if full_response.strip():
                response_container.markdown(full_response)
                st.session_state.messages.append(
                    {"role": "assistant", "content": full_response}
                )
            else:
                st.error("Gemini returned an empty response. Please try again.")