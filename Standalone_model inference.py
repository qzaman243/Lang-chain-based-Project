import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

# You MUST give Groq API Key for llama-3.1-8b-instant
os.environ["OPENAI_API_KEY"] = "dummy"   # required placeholder
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

model = init_chat_model(
    model="llama-3.1-8b-instant",
    temperature=0.1,
    base_url="https://api.groq.com/openai/v1",   # IMPORTANT
    api_key=os.environ["GROQ_API_KEY"]
)

response = model.invoke("hello, what is python?")
print(response)
print(response.content)
