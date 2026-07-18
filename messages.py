from langchain_openrouter import ChatOpenRouter
import os
from dotenv import load_dotenv

load_dotenv()

from langchain.messages import SystemMessage, AIMessage, HumanMessage, ToolMessage


conv_history = [
    SystemMessage(content = """ You are the AI Assistant which gives the repsonses with the good humor, while giving the responses you can use the emoji's with by keeping the good proefssionalism""")
]

model = ChatOpenRouter(
    model = os.getenv("MODEL_NAME")
)

while True:
    user_input = input("You: ")
    conv_history.append(HumanMessage(content= user_input))
    if user_input.lower() == "exit":
        break
    response = model.invoke(conv_history)
    conv_history.append(AIMessage(content = response.content))
    print(response.content)

print(conv_history)

