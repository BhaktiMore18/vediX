# vediX

This project, *vediX*, creates a user-friendly **Streamlit chatbot** that allows you to have real-time conversations with an **Ollama large language model**. It provides an intuitive interface where you can type your questions, see previous messages, and watch the AI's responses appear word by word, making the interaction feel highly responsive and engaging.


## Visual Overview

```mermaid
flowchart TD
    A0["Streamlit Chat Interface
"]
    A1["Ollama Model Client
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

## Configuration

For Streamlit Cloud, add these values in the app's **Manage app > Settings >
Secrets**:

```toml
OLLAMA_API_KEY = "your-ollama-api-key"
OLLAMA_MODEL = "qwen3-coder-next:latest"
```

For local development, set `OLLAMA_API_KEY` and `OLLAMA_MODEL` in the
environment or in a `.env` file in the project directory:

```env
OLLAMA_API_KEY=your-ollama-api-key
OLLAMA_MODEL=your-model-name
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
