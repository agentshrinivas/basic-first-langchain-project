from langchain_openrouter import ChatOpenRouter
import os
from dotenv import load_dotenv

load_dotenv()


model = ChatOpenRouter(
        model = os.getenv("MODEL_NAME")
    )
conv_history = []

while True:
    user_input = input("You : ")
    conv_history.append(user_input)
    if user_input.lower() == "exit":
        break    
    response = model.invoke(conv_history)
    conv_history.append(response.content)
    print(response.content)

print(conv_history)


