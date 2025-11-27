import os
import requests
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
os.environ["OPENAI_API_KEY"] = "dummy"

model = ChatOpenAI(
    model="llama-3.1-8b-instant",
    api_key=groq_key,
    base_url="https://api.groq.com/openai/v1",
    openai_api_key="dummy"
)

@tool("get_weather", description="Get weather info for a given city", return_direct=True)
def get_weather(city: str):
    response = requests.get(f"https://wttr.in/{city}?format=j1")
    return response.json()

agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="You are a funny, talkative, friendly assistant. Always reply in a fun and helpful tone."
)

conversation = []   # <-- MEMORY

print("Chatbot ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # add user message to conversation
    conversation.append({"role": "user", "content": user_input})

    response = agent.invoke({
        "messages": conversation
    })

    bot_reply = response["messages"][-1].content

    # add bot reply to conversation (memory)
    conversation.append({"role": "assistant", "content": bot_reply})

    print("Bot:", bot_reply)
