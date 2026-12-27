import os
import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# 1. Load environment variables from .env
load_dotenv()

# 2. Configure the Streamlit page and title
st.set_page_config(page_title="ChatBot🤖", page_icon="🤖")
st.title("ChatBot")

# 3. Verify the API key is present
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY is not set. Add it in your .env file or Streamlit Secrets.")
    st.stop()

# 4. Initialize the LangChain chat model via Groq
model_name = os.getenv("MODEL_NAME", "openai/gpt-oss-20b")
model = init_chat_model(model_name, model_provider="groq")

# 5. Initialize conversation history in Streamlit session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a helpful assistant.")
    ]

# 6. Render previous chat messages (skip the SystemMessage)
for msg in st.session_state.messages[1:]:
    role = "user" if isinstance(msg, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(msg.content)

# 7. Handle new user input, invoke the model, and update history
if prompt := st.chat_input("Ask something..."):
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = model.invoke(st.session_state.messages)
        st.markdown(response.content)
        st.session_state.messages.append(AIMessage(content=response.content))
