
from langchain_openrouter import ChatOpenRouter
import os
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(
     model = os.getenv("MODEL_NAME")
)

response = model.invoke("What is the capital of India")

print(response.content)