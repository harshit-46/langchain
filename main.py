from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

chatModel = ChatOpenAI(model = "gpt-4.1")

response = chatModel.invoke("What is langchain?")

print(response)