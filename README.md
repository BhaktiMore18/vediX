# vediX

This project, *vediX*, creates a user-friendly **Streamlit chatbot** that allows you to have real-time conversations with a **Gemini model**. It provides an intuitive interface where you can type your questions, see previous messages, and watch the AI's responses appear word by word, making the interaction feel highly responsive and engaging.


## Visual Overview

```mermaid
flowchart TD
    A0["Streamlit Chat Interface
"]
    A1["Gemini API Client
"]
    A2["Chat Session State
"]
    A3["Real-time Response Streaming
"]
    A4["Environment Variable Configuration
"]
    A0 -- "Manages state" --> A2
    A0 -- "Sends prompts" --> A1
    A0 -- "Orchestrates display" --> A3
    A4 -- "Configures client" --> A1
    A1 -- "Streams response" --> A3
```

## Start locally

1. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey).
2. In the project folder, create a `.env` file with:

   ```env
   GEMINI_API_KEY=your-gemini-api-key
   GEMINI_MODEL=gemini-3.8-flash
   ```

3. Install dependencies and start the app:

   ```bash
   python -m pip install -r requirements.txt
   streamlit run main.py
   ```

No Ollama installation or local model is needed. The Gemini API free tier has
usage limits and only includes certain models; check Google's current
[pricing](https://ai.google.dev/gemini-api/docs/pricing) and
[rate limits](https://ai.google.dev/gemini-api/docs/rate-limits).
If your selected model returns a temporary `503 UNAVAILABLE`, the app
automatically retries with `gemini-3.6-flash`. You can also change
`GEMINI_MODEL` in `.env` to select another model.

For Streamlit Cloud, add these values in the app's **Manage app > Settings > Secrets**:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
GEMINI_MODEL = "gemini-3.8-flash"
```

The app reads Streamlit Secrets first, then falls back to environment variables.
Do not commit real API keys to the repository.

## Chapters

1. [Chat Session State](Chat_Session_State.md)
2. [Streamlit Chat Interface
](02_streamlit_chat_interface_.md)
3. [Ollama Model Client
](03_ollama_model_client_.md)
4. [Real-time Response Streaming
](04_real_time_response_streaming_.md)
5. [Environment Variable Configuration
](05_environment_variable_configuration_.md)

---
