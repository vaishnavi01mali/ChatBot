import os
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()



model = init_chat_model("openai/gpt-oss-20b", model_provider="groq")

messages = [SystemMessage(content="You are a helpful assistant.")]
print("Welcome to KIT college - type 0 to exit")

while True:
    prompt = input("you: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot:", response.content)
