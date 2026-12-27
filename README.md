# 🤖 ChatBot

A lightweight, fast conversational AI web app built with **LangChain**, **Groq**, and **Streamlit**. It maintains multi-turn conversation memory in the browser session and deploys easily on **Streamlit Community Cloud**.

---

## ✨ Features

- **Fast LLM responses** powered by Groq (`openai/gpt-oss-20b` by default, configurable via environment variable).
- **Multi-turn conversation memory** using Streamlit `st.session_state` and LangChain message types (`SystemMessage`, `HumanMessage`, `AIMessage`).
- **Clean web UI** built with Streamlit's native chat components (`st.chat_message` and `st.chat_input`).
- **Secure secret management** via `.env` locally and Streamlit Secrets in production (no hardcoded API keys).
- **Fast environment setup** using `uv`.

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Package Manager:** [uv](https://docs.astral.sh/uv/)
- **LLM Orchestration:** LangChain (`langchain`, `langchain-core`, `langchain-groq`)
- **Inference Provider:** [Groq](https://console.groq.com/)
- **Web Interface:** [Streamlit](https://streamlit.io/)
- **Config / Secrets:** `python-dotenv`

---

## 📁 Project Structure

```text
Chatbot/
├── app.py              # Main Streamlit web application
├── requirements.txt    # Python dependencies for deployment
├── pyproject.toml      # Project metadata
├── .gitignore          # Excludes .env, virtual env, and cache files
├── .env                # Local environment variables (not committed)
└── README.md           # Project documentation
